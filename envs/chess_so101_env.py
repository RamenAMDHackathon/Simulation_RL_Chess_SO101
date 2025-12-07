"""
ChessSO101Env: Gymnasium環境実装
SO101ロボットアームでチェスの駒を操作するタスク
"""

import numpy as np
import gymnasium as gym
from gymnasium import spaces
import mujoco
from pathlib import Path
from typing import Optional, Dict, Any, Tuple


class ChessSO101Env(gym.Env):
    """
    SO101ロボットアームでチェスの駒を操作する強化学習環境

    観測空間:
        - pixels: カメラ画像 (480, 640, 3)
        - qpos: ジョイント位置 (6,)
        - qvel: ジョイント速度 (6,)
        - ee_pos: エンドエフェクタ位置 (3,)

    行動空間:
        - ジョイント制御 (6,): 各関節の目標位置

    報酬:
        - 駒への接近: -distance * 0.1
        - 駒の把持成功: +20.0
        - 駒の目標位置配置: +100.0
    """

    metadata = {"render_modes": ["rgb_array"], "render_fps": 30}

    def __init__(
        self,
        render_mode: Optional[str] = None,
        curriculum_level: int = 1,
        episode_length: int = 200,
        camera_id: int = 0,
        camera_width: int = 640,
        camera_height: int = 480,
    ):
        """
        Args:
            render_mode: レンダリングモード
            curriculum_level: カリキュラムレベル (1: 把持, 2: 隣接移動, 3: 任意移動)
            episode_length: エピソードの最大ステップ数
            camera_id: カメラID
            camera_width: カメラ画像の幅
            camera_height: カメラ画像の高さ
        """
        super().__init__()

        self.render_mode = render_mode
        self.curriculum_level = curriculum_level
        self.max_episode_steps = episode_length
        self.camera_id = camera_id
        self.camera_width = camera_width
        self.camera_height = camera_height

        # MuJoCoモデルのロード
        scene_path = Path(__file__).parent / "scenes" / "so101_chess.xml"
        self.model = mujoco.MjModel.from_xml_path(str(scene_path))
        self.data = mujoco.MjData(self.model)

        # レンダラーの初期化（遅延初期化）
        self.renderer = None
        self._renderer_initialized = False

        # 行動空間: 6つの関節制御
        # SO101の関節範囲に基づく
        self.action_space = spaces.Box(
            low=np.array([-2.2, -3.14, 0.0, -2.0, -3.14, -0.2]),
            high=np.array([2.2, 0.2, 3.14, 1.8, 3.14, 2.0]),
            dtype=np.float32,
        )

        # 観測空間
        self.observation_space = spaces.Dict(
            {
                "pixels": spaces.Box(
                    low=0,
                    high=255,
                    shape=(camera_height, camera_width, 3),
                    dtype=np.uint8,
                ),
                "qpos": spaces.Box(
                    low=-np.inf, high=np.inf, shape=(6,), dtype=np.float32
                ),
                "qvel": spaces.Box(
                    low=-np.inf, high=np.inf, shape=(6,), dtype=np.float32
                ),
                "ee_pos": spaces.Box(
                    low=-np.inf, high=np.inf, shape=(3,), dtype=np.float32
                ),
            }
        )

        # 内部状態
        self.step_count = 0
        self.current_piece_name = "pawn_1"  # デフォルトのターゲット駒
        self.target_position = np.array([0.0, 0.35, 0.04])  # 目標位置

        # ボディIDのキャッシュ
        self._ee_body_id = mujoco.mj_name2id(
            self.model, mujoco.mjtObj.mjOBJ_BODY, "Fixed_Jaw"
        )
        self._piece_body_id = mujoco.mj_name2id(
            self.model, mujoco.mjtObj.mjOBJ_BODY, f"{self.current_piece_name}_body"
        )

    def reset(
        self,
        seed: Optional[int] = None,
        options: Optional[Dict[str, Any]] = None,
    ) -> Tuple[Dict[str, np.ndarray], Dict[str, Any]]:
        """環境をリセット"""
        super().reset(seed=seed)

        # MuJoCoデータのリセット
        mujoco.mj_resetData(self.model, self.data)

        # ロボットを初期姿勢に設定
        # ホームポジション: 少し上に持ち上げた状態
        self.data.qpos[:6] = np.array([0.0, -1.0, 1.5, 0.5, 0.0, 1.0])

        # 駒の初期位置を設定 (カリキュラムに応じてランダム化)
        if self.curriculum_level >= 2:
            # Level 2+: 駒の位置をランダム化
            piece_x = np.random.uniform(-0.15, 0.15)
            piece_y = np.random.uniform(0.35, 0.55)
            self.data.qpos[6:9] = np.array([piece_x, piece_y, 0.04])
        else:
            # Level 1: 固定位置
            self.data.qpos[6:9] = np.array([-0.20, 0.35, 0.04])

        # 目標位置の設定
        if self.curriculum_level >= 3:
            # Level 3: 任意の位置
            target_x = np.random.uniform(-0.15, 0.15)
            target_y = np.random.uniform(0.35, 0.55)
            self.target_position = np.array([target_x, target_y, 0.04])
        elif self.curriculum_level >= 2:
            # Level 2: 隣接マス
            piece_pos = self.data.qpos[6:9].copy()
            direction = np.random.choice(8)  # 8方向
            offsets = [
                [0.05, 0.0],
                [-0.05, 0.0],
                [0.0, 0.05],
                [0.0, -0.05],
                [0.05, 0.05],
                [0.05, -0.05],
                [-0.05, 0.05],
                [-0.05, -0.05],
            ]
            offset = offsets[direction]
            self.target_position = piece_pos + np.array([offset[0], offset[1], 0.0])

        # 物理ステップを進める
        mujoco.mj_forward(self.model, self.data)

        self.step_count = 0

        obs = self._get_obs()
        info = self._get_info()

        return obs, info

    def step(
        self, action: np.ndarray
    ) -> Tuple[Dict[str, np.ndarray], float, bool, bool, Dict[str, Any]]:
        """環境を1ステップ進める"""

        # アクションをクリップ
        action = np.clip(action, self.action_space.low, self.action_space.high)

        # アクチュエータに適用
        self.data.ctrl[:] = action

        # 物理シミュレーションを進める
        mujoco.mj_step(self.model, self.data)

        self.step_count += 1

        # 観測
        obs = self._get_obs()

        # 報酬計算
        reward = self._compute_reward()

        # 終了判定
        terminated = self._is_success()
        truncated = self.step_count >= self.max_episode_steps

        # 情報
        info = self._get_info()

        return obs, reward, terminated, truncated, info

    def _get_obs(self) -> Dict[str, np.ndarray]:
        """観測を取得"""

        # カメラ画像の取得（レンダラーが利用可能な場合のみ）
        try:
            if not self._renderer_initialized:
                self.renderer = mujoco.Renderer(self.model, self.camera_height, self.camera_width)
                self._renderer_initialized = True
            self.renderer.update_scene(self.data, camera=self.camera_id)
            pixels = self.renderer.render()
        except Exception:
            # レンダリング失敗時はダミー画像を返す
            pixels = np.zeros((self.camera_height, self.camera_width, 3), dtype=np.uint8)

        # ジョイント状態
        qpos = self.data.qpos[:6].copy().astype(np.float32)
        qvel = self.data.qvel[:6].copy().astype(np.float32)

        # エンドエフェクタ位置
        ee_pos = self.data.xpos[self._ee_body_id].copy().astype(np.float32)

        return {
            "pixels": pixels,
            "qpos": qpos,
            "qvel": qvel,
            "ee_pos": ee_pos,
        }

    def _compute_reward(self) -> float:
        """報酬を計算"""

        reward = 0.0

        # エンドエフェクタと駒の位置
        ee_pos = self.data.xpos[self._ee_body_id]
        piece_pos = self.data.xpos[self._piece_body_id]

        # 1. 駒への接近報酬（密な報酬）
        distance_to_piece = np.linalg.norm(ee_pos - piece_pos)
        reward += -distance_to_piece * 0.5

        # 2. 駒の把持判定（簡易版：距離ベース）
        piece_grasped = distance_to_piece < 0.05  # 5cm以内
        if piece_grasped:
            reward += 20.0

            # 3. 駒が目標位置にあるか（Level 2+）
            if self.curriculum_level >= 2:
                distance_to_target = np.linalg.norm(piece_pos - self.target_position)
                reward += -distance_to_target * 1.0

                if distance_to_target < 0.03:  # 3cm以内
                    reward += 100.0

        # 4. ペナルティ: 駒が落下
        if piece_pos[2] < 0.01:  # Z座標が1cm以下
            reward -= 50.0

        return reward

    def _is_success(self) -> bool:
        """タスク成功判定"""

        piece_pos = self.data.xpos[self._piece_body_id]

        if self.curriculum_level == 1:
            # Level 1: 把持のみ
            ee_pos = self.data.xpos[self._ee_body_id]
            distance = np.linalg.norm(ee_pos - piece_pos)
            return distance < 0.04

        elif self.curriculum_level >= 2:
            # Level 2+: 目標位置への配置
            distance_to_target = np.linalg.norm(piece_pos - self.target_position)
            return distance_to_target < 0.03

        return False

    def _get_info(self) -> Dict[str, Any]:
        """追加情報を取得"""

        ee_pos = self.data.xpos[self._ee_body_id]
        piece_pos = self.data.xpos[self._piece_body_id]
        distance_to_piece = np.linalg.norm(ee_pos - piece_pos)

        info = {
            "step_count": self.step_count,
            "ee_position": ee_pos.copy(),
            "piece_position": piece_pos.copy(),
            "target_position": self.target_position.copy(),
            "distance_to_piece": distance_to_piece,
            "piece_grasped": distance_to_piece < 0.05,
            "is_success": self._is_success(),
        }

        if self.curriculum_level >= 2:
            distance_to_target = np.linalg.norm(piece_pos - self.target_position)
            info["distance_to_target"] = distance_to_target
            info["piece_at_target"] = distance_to_target < 0.03

        return info

    def render(self):
        """環境をレンダリング"""
        if self.render_mode == "rgb_array":
            try:
                if not self._renderer_initialized:
                    self.renderer = mujoco.Renderer(self.model, self.camera_height, self.camera_width)
                    self._renderer_initialized = True
                self.renderer.update_scene(self.data, camera=self.camera_id)
                return self.renderer.render()
            except Exception:
                # レンダリング失敗時はダミー画像を返す
                return np.zeros((self.camera_height, self.camera_width, 3), dtype=np.uint8)
        return None

    def close(self):
        """リソースを解放"""
        if hasattr(self, "renderer") and self.renderer is not None:
            try:
                self.renderer.close()
            except Exception:
                pass


# Gymnasium登録用
if __name__ == "__main__":
    # 簡単なテスト
    env = ChessSO101Env(curriculum_level=1)
    obs, info = env.reset()

    print("Observation keys:", obs.keys())
    print("Observation shapes:")
    for key, value in obs.items():
        print(f"  {key}: {value.shape}")

    print("\nRunning 10 random steps...")
    for i in range(10):
        action = env.action_space.sample()
        obs, reward, terminated, truncated, info = env.step(action)
        print(f"Step {i}: reward={reward:.3f}, distance={info['distance_to_piece']:.3f}")

        if terminated or truncated:
            break

    env.close()
    print("\n✓ Environment test passed!")

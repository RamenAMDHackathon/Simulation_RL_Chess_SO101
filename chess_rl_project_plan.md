# SO101チェスRL環境 実行計画書

**プロジェクト名**: SO101 Chess Reinforcement Learning Environment
**作成日**: 2025年12月6日
**対象環境**: AMD MI300x GPU + ROCm + LeRobot v0.4.1
**アプローチ**: 強化学習（メイン） + 模倣学習（ファインチューニング）

---

## 📋 目次

1. [プロジェクト概要](#プロジェクト概要)
2. [目標と成果物](#目標と成果物)
3. [技術スタック](#技術スタック)
4. [前提条件](#前提条件)
5. [フェーズ別実行計画](#フェーズ別実行計画)
6. [詳細タスクリスト](#詳細タスクリスト)
7. [リスクと対策](#リスクと対策)
8. [評価基準](#評価基準)
9. [参考資料](#参考資料)

---

## 📖 プロジェクト概要

### 背景
SO101ロボットアームを使用して、チェスの駒を把持・移動させるタスクを、シミュレーション環境で強化学習により学習させる。相手の駒を取る動作も含む、段階的なカリキュラム学習を実装する。

### アプローチ
1. **Phase 1-3**: MuJoCo物理シミュレーション環境でSACによる強化学習
2. **Phase 4**: 少量のデモンストレーションデータでACTによるファインチューニング
3. **評価**: シミュレーション内での成功率、動作の滑らかさ、効率性

### スコープ
- ✅ シミュレーション環境での完全実装
- ✅ 強化学習による基礎スキル獲得
- ✅ 模倣学習による動作の洗練
- ❌ 実機での動作検証（将来の拡張として）
- ❌ 完全なチェスゲームの実装（駒の移動のみ）

---

## 🎯 目標と成果物

### 主要目標

#### 短期目標（2週間）
1. MuJoCo環境でSO101がチェスの駒を把持できる
2. 駒を隣接マスに移動できる（成功率 > 70%）
3. Gym環境として実装され、LeRobotに統合される

#### 中期目標（1ヶ月）
1. 駒を任意のマスに移動できる（成功率 > 80%）
2. 相手の駒を取る動作ができる（成功率 > 70%）
3. カリキュラム学習が機能する

#### 長期目標（2ヶ月）
1. 複数種類の駒（ポーン、ルーク、ナイト等）を扱える
2. ACTファインチューニングにより動作が洗練される
3. 学習済みモデルをHugging Face Hubに公開

### 成果物

#### 必須成果物
1. **MuJoCo XMLシーン**
   - SO101ロボットモデル
   - チェス盤と駒の配置
   - カメラ、ライト設定

2. **Gym環境実装**
   - `ChessSO101Env` クラス
   - 観測空間、行動空間の定義
   - 報酬関数（密+スパース）
   - カリキュラム学習機能

3. **強化学習パイプライン**
   - SAC学習スクリプト
   - Wandb統合
   - チェックポイント管理

4. **模倣学習パイプライン**
   - データ収集ツール（ゲームパッド/キーボード）
   - ACTファインチューニングスクリプト

5. **ドキュメント**
   - 環境セットアップガイド
   - 学習手順書
   - 評価レポート

#### オプション成果物
1. 可視化ツール（エピソードリプレイ）
2. デモビデオ
3. ベンチマークデータセット

---

## 🛠️ 技術スタック

### シミュレーション環境
- **MuJoCo 3.x** - 物理エンジン
- **dm_control** - DeepMind Control Suite
- **Gymnasium 1.2.2** - RL環境API（既存）

### ロボット・制御
- **LeRobot v0.4.1** - ロボット学習フレームワーク（既存）
- **SO101 URDF/MJCF** - ロボットモデル（要ダウンロード）

### 強化学習
- **Stable-Baselines3** - SAC実装
- **Tianshou** - 代替RLフレームワーク（オプション）
- **LeRobot SAC** - 既存実装を活用

### 模倣学習
- **LeRobot ACT** - Action Chunking Transformers（既存）
- **PyTorch 2.7.1+rocm7.0** - 深層学習フレームワーク（既存）

### データ・実験管理
- **Weights & Biases** - 実験追跡（既存）
- **Hugging Face Hub** - モデル・データセット公開（既存）

### 3Dモデル処理
- **Trimesh** - メッシュ処理
- **PyWavefront** - OBJ読み込み
- **MeshLab** - メッシュ最適化（オプション）

### 開発ツール
- **Git/GitHub** - バージョン管理
- **Jupyter Notebook** - 実験・可視化
- **VSCode/Claude Code** - 開発環境

---

## ✅ 前提条件

### 既存リソース（確認済み）
- ✅ AMD MI300x GPU
- ✅ PyTorch 2.7.1+rocm7.0
- ✅ Gymnasium 1.2.2
- ✅ LeRobot v0.4.1
- ✅ Weights & Biases
- ✅ FFmpeg 7.x
- ✅ Hugging Face Hub アクセス

### 必要な追加リソース

#### ソフトウェア
```bash
# 物理シミュレーション
mujoco>=3.0.0
dm_control>=1.0.0

# 強化学習
stable-baselines3>=2.0.0
tensorboard>=2.14.0

# 3D処理
trimesh>=4.0.0
pywavefront>=1.3.0
pillow>=10.0.0

# 可視化
matplotlib>=3.7.0
imageio>=2.31.0
moviepy>=1.0.3
```

#### 3Dアセット
1. **SO101ロボットモデル**
   - リポジトリ: https://github.com/TheRobotStudio/SO-ARM100
   - ファイル: `Simulation/SO101/so101_new_calib.urdf`
   - メッシュ: `STL/` ディレクトリ

2. **チェスの駒**
   - ソース: https://www.thingiverse.com/thing:4168753
   - フォーマット: STL
   - 必要な駒: Pawn, Rook, Knight (最小限)

3. **チェス盤**
   - OpenSCADで生成 または
   - 既存モデル使用

#### ハードウェア要件
- **GPU**: AMD MI300x（既存） ✅
- **RAM**: 32GB以上推奨（現状確認必要）
- **ストレージ**: 50GB以上の空き容量（データセット、チェックポイント用）

---

## 📅 フェーズ別実行計画

### 全体スケジュール

```
Week 1-2:   Phase 0 (準備) + Phase 1 (環境構築)
Week 3:     Phase 2 (基礎RL学習)
Week 4-5:   Phase 3 (カリキュラム学習)
Week 6:     Phase 4 (IL ファインチューニング)
Week 7-8:   Phase 5 (評価・公開)
```

---

### Phase 0: 環境準備 ⏱️ 2-3時間

#### 目標
必要なソフトウェアと3Dアセットを準備する

#### タスク

##### 0.1 追加パッケージのインストール
**実行コマンド:**
```bash
pip install mujoco dm_control stable-baselines3
pip install trimesh pywavefront
pip install matplotlib imageio moviepy
pip install tensorboard
```

**確認方法:**
```python
import mujoco
import dm_control
import stable_baselines3
import trimesh
print("All packages installed successfully")
```

**所要時間**: 30分
**依存関係**: なし
**成果物**: インストール済み環境

##### 0.2 SO101モデルのダウンロードと準備
**実行コマンド:**
```bash
cd /workspace
git clone https://github.com/TheRobotStudio/SO-ARM100.git
cd SO-ARM100

# 必要なファイルを確認
ls Simulation/SO101/
ls STL/
```

**ファイル構成:**
```
SO-ARM100/
├── Simulation/
│   └── SO101/
│       ├── so101_new_calib.urdf
│       ├── so101_old_calib.urdf
│       └── *.xml (MuJoCo)
└── STL/
    └── (各パーツのSTLファイル)
```

**所要時間**: 15分
**依存関係**: Git
**成果物**: SO101モデルファイル一式

##### 0.3 チェスの駒モデルのダウンロード
**手順:**
1. https://www.thingiverse.com/thing:4168753 にアクセス
2. STLファイルをダウンロード
3. `/workspace/chess_rl_project/assets/chess_pieces/` に配置

**必要なファイル（最小構成）:**
- `pawn.stl`
- `rook.stl`
- `knight.stl` (オプション)

**STLファイルの加工:**
```bash
# Trimeshでスケール調整（50%に縮小）
# MuJoCoで読み込める形式に変換
```

**所要時間**: 30分
**依存関係**: インターネット接続
**成果物**: チェスの駒STLファイル

##### 0.4 プロジェクトディレクトリ構成
**作成するディレクトリ:**
```bash
mkdir -p /workspace/chess_rl_project/{assets,envs,policies,scripts,data}
mkdir -p /workspace/chess_rl_project/assets/{so101,chess_pieces,chess_board}
mkdir -p /workspace/chess_rl_project/envs/scenes
mkdir -p /workspace/chess_rl_project/data/{rl_checkpoints,il_demos}
```

**所要時間**: 5分
**成果物**: プロジェクトディレクトリ構造

##### 0.5 動作確認
**MuJoCo動作テスト:**
```python
import mujoco
import numpy as np

# 簡単なシーン読み込みテスト
xml = """
<mujoco>
  <worldbody>
    <geom type="plane" size="1 1 0.1"/>
    <body pos="0 0 1">
      <geom type="box" size="0.1 0.1 0.1"/>
    </body>
  </worldbody>
</mujoco>
"""
model = mujoco.MjModel.from_xml_string(xml)
data = mujoco.MjData(model)
print("MuJoCo is working!")
```

**所要時間**: 15分
**成果物**: 動作確認レポート

**Phase 0 完了条件:**
- [ ] すべての依存パッケージがインストールされている
- [ ] SO101 URDFとSTLファイルが取得できている
- [ ] チェスの駒STLファイルが取得できている
- [ ] プロジェクトディレクトリが作成されている
- [ ] MuJoCoが正常に動作する

---

### Phase 1: シミュレーション環境構築 ⏱️ 1-2日

#### 目標
MuJoCoでSO101とチェス環境を統合し、基本的なGym環境を実装する

#### タスク

##### 1.1 SO101モデルのMuJoCo変換・統合
**作業内容:**
1. URDFファイルの読み込み確認
2. MuJoCo XMLへの変換（必要に応じて）
3. メッシュファイルのパス設定
4. 関節範囲、速度制限の確認
5. グリッパーの設定

**技術的検討事項:**
- URDFとMJCFの互換性確認
- メッシュファイルの最適化（ポリゴン削減）
- 衝突検出の設定
- アクチュエータの設定（位置制御 or トルク制御）

**参考ファイル:**
- `SO-ARM100/Simulation/SO101/so101_new_calib.urdf`
- LeRobot既存環境: `lerobot/envs/`

**所要時間**: 4-6時間
**成果物**: `so101_chess.xml` (MuJoCo XML)

##### 1.2 チェス盤・駒のシーン構築
**作業内容:**
1. チェス盤のジオメトリ定義
   - サイズ: 30cm × 30cm（推奨）
   - 各マス: 3.75cm × 3.75cm
   - 高さ: 0.5cm（薄い板）

2. チェスの駒の配置
   - 初期位置の定義
   - 物理プロパティ（質量、摩擦係数）
   - サイズ調整（SO101が把持可能なサイズ）

3. カメラ設定
   - トップビューカメラ（俯瞰）
   - ハンドカメラ（手首、オプション）
   - 解像度: 480×640

4. ライト設定

**XMLスキーマ例:**
```xml
<mujoco>
  <compiler angle="radian"/>

  <worldbody>
    <!-- チェス盤 -->
    <body name="chessboard" pos="0.3 0 0.01">
      <geom type="box" size="0.15 0.15 0.005" rgba="0.8 0.6 0.4 1"/>
      <!-- マス目の定義（繰り返し） -->
    </body>

    <!-- チェスの駒（例：ポーン） -->
    <body name="pawn_w1" pos="0.25 0.0375 0.03">
      <geom type="mesh" mesh="pawn" rgba="1 1 1 1"/>
      <joint type="free"/>
    </body>

    <!-- SO101ロボット -->
    <include file="so101_robot.xml"/>
  </worldbody>

  <asset>
    <mesh name="pawn" file="pawn.stl" scale="0.01 0.01 0.01"/>
  </asset>
</mujoco>
```

**所要時間**: 3-4時間
**成果物**: `chess_scene.xml`

##### 1.3 Gym環境の骨格実装
**ファイル:** `envs/chess_so101_env.py`

**実装すべきメソッド:**
```python
class ChessSO101Env(gym.Env):
    def __init__(self, ...):
        # MuJoCoモデルの読み込み
        # observation_space の定義
        # action_space の定義

    def reset(self, seed=None, options=None):
        # ロボットを初期姿勢に
        # 駒を初期位置に配置
        # 観測を返す

    def step(self, action):
        # アクションを実行
        # 物理シミュレーションを進める
        # 報酬を計算
        # 終了判定
        # (observation, reward, terminated, truncated, info) を返す

    def render(self):
        # カメラ画像の取得

    def close(self):
        # リソースの解放
```

**observation_space 定義:**
```python
observation_space = gym.spaces.Dict({
    "pixels": gym.spaces.Box(0, 255, (480, 640, 3), dtype=np.uint8),
    "qpos": gym.spaces.Box(-np.inf, np.inf, (7,), dtype=np.float32),
    "qvel": gym.spaces.Box(-np.inf, np.inf, (7,), dtype=np.float32),
    "gripper_pos": gym.spaces.Box(0, 1, (1,), dtype=np.float32),
})
```

**action_space 定義:**
```python
action_space = gym.spaces.Box(
    low=np.array([-2.0]*7 + [-1.0]),  # 関節角度 + グリッパー
    high=np.array([2.0]*7 + [1.0]),
    dtype=np.float32
)
```

**所要時間**: 4-5時間
**成果物**: `ChessSO101Env` クラス（基本版）

##### 1.4 報酬関数の初期実装
**報酬設計（v1）:**

```python
def compute_reward(self, achieved, desired, info):
    reward = 0.0

    # 1. エンドエフェクタと駒の距離（密な報酬）
    ee_pos = info['ee_position']
    piece_pos = info['target_piece_position']
    distance = np.linalg.norm(ee_pos - piece_pos)
    reward += -distance * 0.1

    # 2. 駒の把持成功（スパース報酬）
    if info['piece_grasped']:
        reward += 10.0

    # 3. 目標位置への移動成功（スパース報酬）
    if info['piece_at_target']:
        reward += 100.0

    # 4. ペナルティ
    if info['piece_fallen']:
        reward -= 50.0

    return reward
```

**調整項目（後で最適化）:**
- 距離の重み係数
- 把持成功の報酬値
- ペナルティの強さ

**所要時間**: 2-3時間
**成果物**: 報酬関数実装

##### 1.5 環境の動作テスト
**テストスクリプト:** `scripts/test_env.py`

**テスト内容:**
```python
env = ChessSO101Env()

# リセットテスト
obs, info = env.reset()
print("Observation keys:", obs.keys())
print("Observation shapes:", {k: v.shape for k, v in obs.items()})

# ステップテスト（ランダムアクション）
for i in range(100):
    action = env.action_space.sample()
    obs, reward, terminated, truncated, info = env.step(action)
    print(f"Step {i}: reward={reward:.3f}")

    if terminated or truncated:
        obs, info = env.reset()

env.close()
```

**検証項目:**
- [ ] 環境が正常にリセットされる
- [ ] ランダムアクションで100ステップ実行できる
- [ ] 観測が正しい形状で返される
- [ ] 報酬が計算される
- [ ] カメラ画像が取得できる

**所要時間**: 2時間
**成果物**: 動作テストレポート

##### 1.6 LeRobotへの統合
**作業内容:**
1. 環境設定クラスの作成
2. EnvFactoryへの登録
3. LeRobotコマンドからの起動確認

**ファイル:** `lerobot/envs/configs.py`

```python
@EnvConfig.register_subclass("chess_so101")
@dataclass
class ChessSO101Env(EnvConfig):
    task: str = "ChessSO101-v0"
    fps: int = 30
    episode_length: int = 200
    observation_height: int = 480
    observation_width: int = 640
    render_mode: str = "rgb_array"

    # カリキュラム設定
    curriculum_level: int = 1  # 1: 把持のみ, 2: 移動, 3: 取る

    features: dict[str, PolicyFeature] = field(
        default_factory=lambda: {
            "action": PolicyFeature(type=FeatureType.ACTION, shape=(8,)),
            "qpos": PolicyFeature(type=FeatureType.STATE, shape=(7,)),
            "pixels": PolicyFeature(
                type=FeatureType.VISUAL,
                shape=(480, 640, 3)
            ),
        }
    )
```

**確認コマンド:**
```bash
python -c "from lerobot.envs import make_env; env = make_env('chess_so101'); print('Success!')"
```

**所要時間**: 2時間
**成果物**: LeRobot統合済み環境

**Phase 1 完了条件:**
- [ ] MuJoCo XMLシーンが動作する
- [ ] SO101ロボットが正しく読み込まれる
- [ ] チェス盤と駒が配置されている
- [ ] Gym環境として実装されている
- [ ] ランダムアクションで動作する
- [ ] LeRobotから起動できる

---

### Phase 2: 基礎RL学習（Level 1: 把持タスク） ⏱️ 2-3日

#### 目標
SAC（Soft Actor-Critic）を使用して、チェスの駒を把持するスキルを学習する

#### タスク

##### 2.1 SAC学習環境のセットアップ
**選択肢A: Stable-Baselines3を使用（推奨）**

**学習スクリプト:** `scripts/train_sac_grasp.py`

**主要パラメータ:**
```python
from stable_baselines3 import SAC
from stable_baselines3.common.env_util import make_vec_env

# 環境の作成（並列化）
env = make_vec_env("chess_so101", n_envs=4)

# SACモデルの作成
model = SAC(
    "MultiInputPolicy",
    env,
    learning_rate=3e-4,
    buffer_size=100000,
    batch_size=256,
    tau=0.005,
    gamma=0.99,
    train_freq=1,
    gradient_steps=1,
    tensorboard_log="./logs/sac_grasp/",
    verbose=1,
)

# 学習実行
model.learn(
    total_timesteps=100000,  # 10万ステップ
    log_interval=10,
    callback=checkpoint_callback,
)
```

**選択肢B: LeRobot SACを使用**

**参考実装:**
- `/workspace/lerobot/src/lerobot/policies/sac/`
- LeRobotのSACポリシーを活用

**所要時間**: 3-4時間（セットアップ）
**成果物**: 学習スクリプト

##### 2.2 Wandb統合
**設定:**
```python
import wandb
from wandb.integration.sb3 import WandbCallback

wandb.init(
    project="chess-rl-so101",
    entity="amd_hackathon_ramen",
    config={
        "algorithm": "SAC",
        "task": "grasp",
        "curriculum_level": 1,
        "total_timesteps": 100000,
    },
    sync_tensorboard=True,
)

# Wandbコールバック
wandb_callback = WandbCallback(
    model_save_freq=10000,
    model_save_path=f"./models/sac_grasp/",
    verbose=2,
)

model.learn(..., callback=wandb_callback)
```

**所要時間**: 1時間
**成果物**: Wandb統合済み学習スクリプト

##### 2.3 Level 1学習の実行
**タスク定義:**
- **目標**: チェスの駒（ポーン）を把持する
- **初期状態**: 駒は固定位置に配置
- **成功条件**: グリッパーが駒を安定して把持している
- **エピソード長**: 200ステップ（約6.7秒 @ 30fps）

**報酬設計（Level 1特化）:**
```python
# 密な報酬
distance_reward = -distance_to_piece * 0.5

# スパース報酬
grasp_reward = 20.0 if piece_grasped else 0.0

# 総報酬
reward = distance_reward + grasp_reward
```

**学習パラメータ:**
- 総ステップ数: 100,000
- 並列環境数: 4
- バッチサイズ: 256
- 学習率: 3e-4

**実行コマンド:**
```bash
python scripts/train_sac_grasp.py \
  --curriculum-level 1 \
  --total-timesteps 100000 \
  --n-envs 4 \
  --wandb-project chess-rl-so101 \
  --wandb-entity amd_hackathon_ramen
```

**予想学習時間:**
- AMD MI300xの場合: 4-8時間
- 成功率 > 70%が目標

**所要時間**: 4-8時間（学習実行）
**成果物**: 学習済みモデル `sac_grasp_100k.zip`

##### 2.4 学習結果の評価
**評価スクリプト:** `scripts/evaluate_policy.py`

**評価指標:**
```python
def evaluate_policy(model, env, n_episodes=50):
    success_count = 0
    total_rewards = []
    grasp_times = []  # 把持までの時間

    for episode in range(n_episodes):
        obs, info = env.reset()
        episode_reward = 0
        done = False
        step_count = 0
        grasped = False

        while not done:
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, info = env.step(action)
            episode_reward += reward
            step_count += 1

            if info['piece_grasped'] and not grasped:
                grasp_times.append(step_count)
                grasped = True

            done = terminated or truncated

        if info['piece_grasped']:
            success_count += 1

        total_rewards.append(episode_reward)

    return {
        'success_rate': success_count / n_episodes,
        'mean_reward': np.mean(total_rewards),
        'mean_grasp_time': np.mean(grasp_times),
    }
```

**評価基準（Level 1）:**
- 成功率 > 70%
- 平均把持時間 < 100ステップ
- 平均報酬 > 15

**所要時間**: 1時間
**成果物**: 評価レポート

##### 2.5 可視化・デバッグ
**可視化ツール:**
```python
# エピソードのビデオ保存
from stable_baselines3.common.vec_env import VecVideoRecorder

env = VecVideoRecorder(
    env,
    "videos/sac_grasp/",
    record_video_trigger=lambda x: x % 10000 == 0,
    video_length=200
)

# Tensorboardで学習曲線を確認
tensorboard --logdir ./logs/sac_grasp/
```

**デバッグポイント:**
- 報酬が増加しているか
- 成功率が向上しているか
- ロボットが駒に接近しているか
- グリッパーが正しく動作しているか

**所要時間**: 2時間
**成果物**: 学習曲線、デモビデオ

**Phase 2 完了条件:**
- [ ] SAC学習が100Kステップ完了
- [ ] 把持成功率 > 70%
- [ ] 学習曲線が収束傾向
- [ ] Wandbにログが記録されている
- [ ] 評価レポートが作成されている
- [ ] デモビデオが保存されている

---

### Phase 3: カリキュラム学習（Level 2, 3） ⏱️ 1-2週間

#### 目標
段階的に難易度を上げて、駒の移動と相手の駒を取る動作を学習する

#### カリキュラム設計

```
Level 1: 駒の把持
  ↓ (成功率 > 70%)
Level 2: 駒を隣接マスに移動
  ↓ (成功率 > 80%)
Level 3: 駒を任意のマスに移動
  ↓ (成功率 > 80%)
Level 4: 相手の駒を取る動作
```

#### タスク

##### 3.1 Level 2の実装・学習
**タスク定義:**
- **目標**: 駒を把持し、隣接マス（1マス先）に移動する
- **初期状態**: 駒は固定位置、目標マスはランダム（隣接8マスから）
- **成功条件**: 駒が目標マスに配置され、安定している

**報酬設計（Level 2）:**
```python
# Phase 1: 把持まで（ステップ0-100）
if not piece_grasped:
    reward = -distance_to_piece * 0.5 + (20.0 if grasped else 0.0)

# Phase 2: 移動（ステップ101-200）
else:
    distance_to_target = np.linalg.norm(piece_pos - target_pos)
    reward = -distance_to_target * 1.0

    if piece_at_target:
        reward += 100.0

    if piece_dropped:
        reward -= 30.0
```

**学習パラメータ:**
- 初期化: Level 1の学習済みモデル（転移学習）
- 総ステップ数: 200,000
- その他はLevel 1と同様

**実行コマンド:**
```bash
python scripts/train_sac_move.py \
  --curriculum-level 2 \
  --init-model models/sac_grasp_100k.zip \
  --total-timesteps 200000 \
  --n-envs 4
```

**評価基準:**
- 成功率 > 80%
- 平均エピソード報酬 > 80

**所要時間**: 1-2日（実装1日 + 学習8-16時間）
**成果物**: `sac_move_adjacent_200k.zip`

##### 3.2 Level 3の実装・学習
**タスク定義:**
- **目標**: 駒を任意のマス（最大7マス先）に移動する
- **初期状態**: 駒の位置ランダム、目標マスランダム
- **難易度**: 移動距離が長くなる、軌道計画が必要

**報酬設計（Level 3）:**
```python
# 基本はLevel 2と同じだが、重み調整
distance_weight = 0.3  # 移動距離が長いので重み小さく
placement_reward = 150.0  # 成功報酬を増やす
```

**学習パラメータ:**
- 初期化: Level 2の学習済みモデル
- 総ステップ数: 300,000

**所要時間**: 2-3日
**成果物**: `sac_move_any_300k.zip`

##### 3.3 Level 4の実装・学習
**タスク定義:**
- **目標**: 相手の駒がいるマスに自分の駒を移動し、相手の駒を取る
- **初期状態**: 自分の駒、相手の駒（取られる側）がランダム配置
- **難易度最高**: 2つの駒の操作が必要

**追加機能:**
- 相手の駒を盤外に移動させる動作
- または、取った駒を盤の端に置く

**報酬設計（Level 4）:**
```python
# Phase 1: 自分の駒を把持
# Phase 2: 目標マス（相手の駒の位置）に移動
# Phase 3: 相手の駒を取る
if opponent_piece_removed:
    reward += 200.0
```

**学習パラメータ:**
- 初期化: Level 3の学習済みモデル
- 総ステップ数: 500,000

**所要時間**: 3-4日
**成果物**: `sac_capture_500k.zip`

##### 3.4 カリキュラム自動切り替え機能
**実装:**
```python
class CurriculumManager:
    def __init__(self):
        self.current_level = 1
        self.success_threshold = 0.75
        self.evaluation_interval = 10000  # ステップ

    def should_advance(self, eval_results):
        if eval_results['success_rate'] > self.success_threshold:
            self.current_level += 1
            return True
        return False

    def get_env_config(self):
        return {'curriculum_level': self.current_level}
```

**統合:**
学習中に定期的に評価し、成功率が閾値を超えたら次のレベルに自動移行

**所要時間**: 1日
**成果物**: カリキュラム自動切り替え機能

**Phase 3 完了条件:**
- [ ] Level 2: 隣接マス移動成功率 > 80%
- [ ] Level 3: 任意マス移動成功率 > 80%
- [ ] Level 4: 駒を取る成功率 > 70%
- [ ] カリキュラム学習が機能している
- [ ] 各レベルの学習済みモデルが保存されている

---

### Phase 4: 模倣学習ファインチューニング ⏱️ 2-3日

#### 目標
強化学習で獲得した基礎スキルを、少量の人間デモでACTによりファインチューニングし、動作を洗練させる

#### タスク

##### 4.1 デモ収集システムのセットアップ
**テレオペレーション方法の選択:**

**選択肢A: ゲームパッド操作（推奨）**
```bash
pip install pygame
```

**マッピング:**
- 左スティック: エンドエフェクタのX-Y移動
- 右スティック: エンドエフェクタのZ移動 + 回転
- トリガー: グリッパー開閉
- ボタンA: エピソード開始
- ボタンB: エピソード破棄

**選択肢B: キーボード操作**
LeRobotの既存実装を活用
```python
from lerobot.teleoperators.keyboard import KeyboardTeleoperator
```

**所要時間**: 2-3時間（セットアップ）
**成果物**: テレオペレーションスクリプト

##### 4.2 デモデータの収集
**収集スクリプト:** `scripts/collect_demos.py`

**収集手順:**
```python
from lerobot.datasets import LeRobotDataset

env = ChessSO101Env()
teleop = GamepadTeleoperator()

dataset = LeRobotDataset(
    repo_id="amd_hackathon_ramen/chess_so101_demos",
    fps=30,
)

# デモ収集ループ
for episode_idx in range(50):
    obs, info = env.reset()

    print(f"Episode {episode_idx + 1}/50")
    print("Press A to start recording")

    # 記録開始待ち
    while not teleop.is_start_pressed():
        teleop.update()

    # エピソード記録
    for step in range(200):
        action = teleop.get_action()
        obs, reward, terminated, truncated, info = env.step(action)

        # データセットに追加
        dataset.add_frame({
            'observation': obs,
            'action': action,
            'reward': reward,
        })

        if terminated or truncated or teleop.is_cancel_pressed():
            break

    dataset.save_episode(episode_idx)

# Hugging Face Hubにアップロード
dataset.push_to_hub()
```

**収集目標:**
- **最小**: 10エピソード（各タスク）
- **推奨**: 50エピソード
- **最適**: 100エピソード

**収集するタスク:**
- Level 2: 隣接マス移動（20エピソード）
- Level 3: 任意マス移動（20エピソード）
- Level 4: 駒を取る（10エピソード）

**所要時間**: 3-4時間（実際の操作時間）
**成果物**: デモデータセット（Hugging Face Hub）

##### 4.3 ACTファインチューニング
**学習スクリプト:**
```bash
lerobot-train \
  --policy.type act \
  --dataset.repo_id amd_hackathon_ramen/chess_so101_demos \
  --policy.pretrained_path models/sac_move_any_300k.zip \
  --batch_size 32 \
  --steps 5000 \
  --output_dir outputs/train/act_chess_finetune \
  --job_name act_chess_finetune \
  --policy.device cuda \
  --wandb.enable true \
  --wandb.entity amd_hackathon_ramen \
  --wandb.project chess-rl-so101
```

**ACTパラメータ:**
- Chunk size: 50（50ステップ先まで予測）
- Observation steps: 1
- VAE有効化

**ファインチューニング戦略:**
```
1. SAC学習済みモデルを初期化として使用
2. 少量のデモデータでACTを学習
3. 動作の滑らかさ、効率性を向上
```

**所要時間**: 4-6時間（学習実行）
**成果物**: `act_chess_finetune_5k.zip`

##### 4.4 比較評価
**評価項目:**

| メトリック | SAC (RL) | ACT (IL) | 目標 |
|----------|----------|----------|------|
| 成功率 | 80% | 85% | > 80% |
| 平均ステップ数 | 150 | 120 | < 130 |
| 動作の滑らかさ | 中 | 高 | 高 |
| 軌道の効率性 | 中 | 高 | 高 |

**評価スクリプト:**
```python
# SACモデルでの評価
sac_results = evaluate_policy(sac_model, env, n_episodes=50)

# ACTモデルでの評価
act_results = evaluate_policy(act_model, env, n_episodes=50)

# 比較
comparison = {
    'SAC': sac_results,
    'ACT': act_results,
    'improvement': {
        k: act_results[k] - sac_results[k]
        for k in sac_results.keys()
    }
}
```

**所要時間**: 2時間
**成果物**: 比較評価レポート

**Phase 4 完了条件:**
- [ ] デモデータが50エピソード以上収集されている
- [ ] ACTファインチューニングが完了している
- [ ] ACTモデルの成功率 > 85%
- [ ] 動作がSACより滑らかになっている
- [ ] 比較評価レポートが作成されている

---

### Phase 5: 評価・公開 ⏱️ 3-5日

#### 目標
学習済みモデルの包括的な評価を行い、成果物を公開する

#### タスク

##### 5.1 包括的な評価実験
**評価実験設計:**

1. **成功率評価**
   - 各レベルで100エピソード実行
   - 成功率、失敗の種類を記録

2. **汎化性能評価**
   - 駒のサイズを変更（±20%）
   - 駒の種類を変更（ポーン→ルーク）
   - 初期位置のランダム化

3. **ロバスト性評価**
   - ノイズ付きの観測
   - アクチュエータの遅延
   - 外乱（駒を軽く押す）

4. **効率性評価**
   - 平均エピソード長
   - エネルギー効率（関節トルクの合計）

**所要時間**: 1-2日
**成果物**: 評価実験レポート

##### 5.2 デモビデオの作成
**ビデオ内容:**
1. イントロダクション（10秒）
2. Level 1: 把持デモ（20秒）
3. Level 2: 隣接マス移動デモ（30秒）
4. Level 3: 任意マス移動デモ（30秒）
5. Level 4: 駒を取るデモ（40秒）
6. 失敗例（10秒）
7. エンディング（10秒）

**合計**: 2-3分

**作成ツール:**
```bash
pip install moviepy
```

**編集スクリプト:**
```python
from moviepy.editor import VideoFileClip, concatenate_videoclips

clips = [
    VideoFileClip("videos/intro.mp4"),
    VideoFileClip("videos/level1_success.mp4"),
    VideoFileClip("videos/level2_success.mp4"),
    # ...
]

final_video = concatenate_videoclips(clips)
final_video.write_videofile("chess_rl_so101_demo.mp4")
```

**所要時間**: 1日
**成果物**: デモビデオ（MP4）

##### 5.3 ドキュメント作成
**ドキュメント構成:**

1. **README.md**
   - プロジェクト概要
   - 主要結果
   - セットアップ手順
   - 使用方法

2. **SETUP.md**
   - 依存関係のインストール
   - 3Dアセットのダウンロード
   - 環境構築の詳細手順

3. **TRAINING.md**
   - RL学習の手順
   - IL ファインチューニングの手順
   - ハイパーパラメータの説明

4. **EVALUATION.md**
   - 評価方法
   - ベンチマーク結果
   - 比較実験

5. **API.md**
   - Gym環境のAPI仕様
   - 報酬関数の詳細
   - カスタマイズ方法

**所要時間**: 1日
**成果物**: ドキュメント一式

##### 5.4 Hugging Face Hubへの公開
**公開するリソース:**

1. **学習済みモデル**
   - リポジトリ: `amd_hackathon_ramen/chess_so101_sac`
   - リポジトリ: `amd_hackathon_ramen/chess_so101_act`
   - モデルカードの作成

2. **デモデータセット**
   - リポジトリ: `amd_hackathon_ramen/chess_so101_demos`
   - データカードの作成

3. **環境コード**
   - GitHubリポジトリ: `chess-rl-so101`
   - ライセンス: Apache 2.0

**アップロードスクリプト:**
```bash
# モデルのアップロード
huggingface-cli upload amd_hackathon_ramen/chess_so101_sac \
  models/sac_move_any_300k.zip

# データセットのアップロード
huggingface-cli upload amd_hackathon_ramen/chess_so101_demos \
  data/il_demos/
```

**モデルカード作成:**
```markdown
---
license: apache-2.0
tags:
  - reinforcement-learning
  - robotics
  - lerobot
  - chess
  - mujoco
---

# Chess SO101 - SAC Policy

This model was trained using Soft Actor-Critic (SAC) to control a SO101 robot arm for chess piece manipulation tasks.

## Model Details
- **Algorithm**: SAC (Soft Actor-Critic)
- **Environment**: MuJoCo simulation of SO101 + chess board
- **Training Steps**: 300,000
- **Success Rate**: 82%

## Usage
...
```

**所要時間**: 1日
**成果物**: Hugging Face Hub公開済みリソース

##### 5.5 レポート・論文執筆（オプション）
**技術レポート構成:**

1. **Abstract**
2. **Introduction**
   - 背景
   - 目的
   - 貢献

3. **Related Work**
   - ロボット操作の強化学習
   - 模倣学習
   - カリキュラム学習

4. **Method**
   - 環境設計
   - 報酬関数
   - カリキュラム設計
   - RL + IL ハイブリッドアプローチ

5. **Experiments**
   - セットアップ
   - 学習結果
   - 評価結果

6. **Discussion**
   - 成功要因
   - 失敗分析
   - 制限事項

7. **Conclusion & Future Work**

**所要時間**: 2-3日（オプション）
**成果物**: 技術レポート（PDF）

**Phase 5 完了条件:**
- [ ] 包括的な評価実験が完了している
- [ ] デモビデオが作成されている
- [ ] ドキュメントが整備されている
- [ ] モデルがHugging Face Hubに公開されている
- [ ] データセットがHugging Face Hubに公開されている
- [ ] GitHubリポジトリが公開されている

---

## 🚨 リスクと対策

### リスク1: SO101 URDFのMuJoCo互換性問題
**発生確率**: 中
**影響度**: 高
**対策:**
- 事前にURDFの構造を確認
- 必要に応じてMJCFに手動変換
- メッシュファイルの最適化
**代替案:**
- 既存のROS2実装（brukg/SO-100-arm）のURDFを使用
- 簡略化したロボットモデルで開始

### リスク2: 強化学習が収束しない
**発生確率**: 中
**影響度**: 高
**対策:**
- 報酬関数の調整（密な報酬の追加）
- カリキュラムレベルの細分化
- ハイパーパラメータのチューニング
- 専門家軌跡による事前学習（Behavioral Cloning）
**代替案:**
- より単純なタスク（駒を押す）から開始
- 報酬関数の大幅な見直し

### リスク3: GPU メモリ不足
**発生確率**: 低
**影響度**: 中
**対策:**
- バッチサイズの削減
- 並列環境数の削減
- 画像解像度の低下
**代替案:**
- 勾配累積の使用
- メモリ効率の良いモデル（小さいネットワーク）

### リスク4: シミュレーションが遅い
**発生確率**: 中
**影響度**: 中
**対策:**
- MuJoCoの最適化設定
- 並列化の活用
- 不要なレンダリングの無効化
**代替案:**
- より軽量な物理エンジン（PyBullet）の使用
- モデルの簡略化

### リスク5: 3Dモデルの品質問題
**発生確率**: 低
**影響度**: 低
**対策:**
- 複数のモデルソースを準備
- MeshLabで修正
- 必要に応じてBlenderでモデリング
**代替案:**
- プリミティブ形状（円柱、立方体）で代用
- OpenSCADで生成

### リスク6: デモ収集が困難
**発生確率**: 中
**影響度**: 低（ILはオプション）
**対策:**
- テレオペレーションUIの改善
- 複数の操作方法を用意
- デモ数を削減（10エピソード）
**代替案:**
- スクリプトでデモ生成
- ILをスキップ（RLのみ）

---

## 📊 評価基準

### 定量的評価

#### Level 1: 把持タスク
| メトリック | 目標値 | 最小値 |
|-----------|--------|--------|
| 成功率 | > 80% | > 70% |
| 平均把持時間 | < 80ステップ | < 100ステップ |
| 平均報酬 | > 18 | > 15 |

#### Level 2: 隣接マス移動
| メトリック | 目標値 | 最小値 |
|-----------|--------|--------|
| 成功率 | > 85% | > 80% |
| 平均エピソード長 | < 120ステップ | < 150ステップ |
| 平均報酬 | > 90 | > 80 |

#### Level 3: 任意マス移動
| メトリック | 目標値 | 最小値 |
|-----------|--------|--------|
| 成功率 | > 85% | > 80% |
| 平均エピソード長 | < 140ステップ | < 160ステップ |
| 駒の破損率 | < 5% | < 10% |

#### Level 4: 駒を取る
| メトリック | 目標値 | 最小値 |
|-----------|--------|--------|
| 成功率 | > 75% | > 70% |
| 平均エピソード長 | < 180ステップ | < 200ステップ |

### 定性的評価

#### 動作の質
- [ ] 動きが滑らかである
- [ ] 無駄な動きが少ない
- [ ] 駒を丁寧に扱っている
- [ ] 衝突が少ない

#### 汎化性能
- [ ] 異なるサイズの駒に対応できる
- [ ] 異なる種類の駒に対応できる
- [ ] 初期位置のランダム化に対応できる

#### ロバスト性
- [ ] ノイズに対して頑健
- [ ] 小さな外乱に対して回復できる
- [ ] 一時的な失敗から回復できる

---

## 📚 参考資料

### 公式ドキュメント
- [LeRobot Documentation](https://huggingface.co/docs/lerobot)
- [MuJoCo Documentation](https://mujoco.readthedocs.io/)
- [Gymnasium Documentation](https://gymnasium.farama.org/)
- [Stable-Baselines3 Documentation](https://stable-baselines3.readthedocs.io/)

### SO101関連
- [TheRobotStudio/SO-ARM100 - GitHub](https://github.com/TheRobotStudio/SO-ARM100)
- [brukg/SO-100-arm - GitHub](https://github.com/brukg/SO-100-arm)
- [SO101 Assembly Guide](https://huggingface.co/docs/lerobot/hope_jr)

### 3Dモデル
- [3D-Print-Optimized Chess Set - Thingiverse](https://www.thingiverse.com/thing:4168753)
- [Kings Gambit OpenSCAD Chess - GitHub](https://github.com/iamwilhelm/kings_gambit)
- [Chess Pieces - Cults3D](https://cults3d.com/en/tags/chess+pieces?only_free=true)

### 論文・技術資料
- **ACT**: [Action Chunking with Transformers](https://arxiv.org/abs/2304.13705)
- **SAC**: [Soft Actor-Critic Algorithms and Applications](https://arxiv.org/abs/1812.05905)
- **Curriculum Learning**: [Curriculum Learning](https://dl.acm.org/doi/10.1145/1553374.1553380)
- **HIL-SERL**: [Human-in-the-Loop Reinforcement Learning](https://arxiv.org/abs/2304.13705)

### LeRobot参考実装
- ALOHA環境: `/workspace/lerobot/src/lerobot/envs/configs.py`
- SAC実装: `/workspace/lerobot/src/lerobot/policies/sac/`
- ACT実装: `/workspace/lerobot/src/lerobot/policies/act/`

---

## 📝 変更履歴

| 日付 | バージョン | 変更内容 |
|------|-----------|---------|
| 2025-12-06 | 1.0 | 初版作成 |

---

## 👥 連絡先

**プロジェクトチーム**: AMD Hackathon Ramen
**Wandb Entity**: `amd_hackathon_ramen`
**Hugging Face Organization**: `amd_hackathon_ramen`

---

**このプロジェクト計画書は、SO101ロボットでチェスの駒を操作する強化学習環境を構築するための包括的なガイドです。各フェーズを順番に実行し、完了条件を満たしながら進めてください。**

#!/usr/bin/env python3
import mujoco
import mujoco.viewer
import os
import time

# XMLファイルのパス
XML_PATH = os.path.join(os.path.dirname(__file__), "../envs/scenes/so101_chess.xml")

def run_simulation_viewer():
    """MuJoCo Viewerを起動し、ロボットとチェス環境のレンダリングと動作を確認する"""
    print("--- Phase 1.3: レンダリング/動作テスト ---")
    print(f"Loading environment: {XML_PATH}")

    try:
        model = mujoco.MjModel.from_xml_path(XML_PATH)
        data = mujoco.MjData(model)
        
        # viewerを起動
        with mujoco.viewer.launch_passive(model, data) as viewer:
            
            viewer.sync()
            
            print("✅ Viewer起動。3秒間待機します...")
            time.sleep(3)
            
            # ロボットの初期位置（J2, J3を上げておくことで、地面との衝突を避ける）
            j2_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, 'J2')
            j3_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, 'J3')
            
            if j2_id >= 0 and j3_id >= 0:
                # 衝突を避けるための初期姿勢を設定
                data.qpos[j2_id] = 0.5
                data.qpos[j3_id] = -0.5
                mujoco.mj_forward(model, data)

            print("シミュレーションを10秒間実行します。ESCで終了できます。")
            start_time = time.time()
            while viewer.is_running() and time.time() - start_time < 10:
                # 制御入力をゼロにして重力で落下させる（物理確認）
                data.ctrl[:] = 0.0
                mujoco.mj_step(model, data)
                viewer.sync()
                time.sleep(model.opt.timestep)
            
            print("シミュレーション終了。")
            
    except Exception as e:
        # XML関連のエラーもこれでキャッチされるはず
        print(f"❌ エラーが発生しました: {e}")
        print("XMLファイル内の参照パスや構造を確認してください。")

if __name__ == "__main__":
    run_simulation_viewer()
    

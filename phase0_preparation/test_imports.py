#!/usr/bin/env python3
"""Phase 0: パッケージインストール確認スクリプト"""

import sys

def test_imports():
    """全ての必要なパッケージをインポートしてテストする"""

    print("=== パッケージインポートテスト ===\n")

    packages = [
        ("mujoco", "MuJoCo"),
        ("dm_control", "DeepMind Control"),
        ("stable_baselines3", "Stable-Baselines3"),
        ("trimesh", "Trimesh"),
        ("pywavefront", "PyWavefront"),
        ("matplotlib", "Matplotlib"),
        ("imageio", "ImageIO"),
        ("moviepy", "MoviePy"),
        ("tensorboard", "TensorBoard"),
    ]

    success_count = 0
    failed = []

    for module_name, display_name in packages:
        try:
            __import__(module_name)
            print(f"✓ {display_name:20s} - OK")
            success_count += 1
        except ImportError as e:
            print(f"✗ {display_name:20s} - FAILED: {e}")
            failed.append(display_name)

    print(f"\n=== 結果: {success_count}/{len(packages)} パッケージが正常 ===\n")

    if failed:
        print(f"失敗したパッケージ: {', '.join(failed)}")
        return False
    else:
        print("All packages installed successfully!")
        return True

def test_mujoco():
    """MuJoCoの基本動作テスト"""

    print("\n=== MuJoCo 動作テスト ===\n")

    try:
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

        print(f"✓ MuJoCo model created successfully")
        print(f"  - Number of bodies: {model.nbody}")
        print(f"  - Number of geoms: {model.ngeom}")
        print(f"  - MuJoCo version: {mujoco.__version__}")

        # 1ステップシミュレーション
        mujoco.mj_step(model, data)
        print(f"✓ MuJoCo simulation step completed")
        print(f"  - Simulation time: {data.time:.3f}s")

        print("\nMuJoCo is working!")
        return True

    except Exception as e:
        print(f"✗ MuJoCo test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    import_success = test_imports()
    mujoco_success = test_mujoco()

    if import_success and mujoco_success:
        print("\n" + "="*50)
        print("✓ Phase 0.1 完了: 全てのパッケージが正常にインストールされています")
        print("="*50)
        sys.exit(0)
    else:
        print("\n" + "="*50)
        print("✗ Phase 0.1 失敗: いくつかのテストが失敗しました")
        print("="*50)
        sys.exit(1)

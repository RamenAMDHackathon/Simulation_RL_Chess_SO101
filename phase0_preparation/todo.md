# Phase 0: 環境準備 - タスクリスト

**目標**: 必要なソフトウェアと3Dアセットを準備する
**所要時間**: 2-3時間

---

## タスク一覧

### 0.1 追加パッケージのインストール ⏱️ 30分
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

**成果物**: インストール済み環境

---

### 0.2 SO101モデルのダウンロードと準備 ⏱️ 15分
**実行コマンド:**
```bash
cd /workspace/simulation/assets/so101
git clone https://github.com/TheRobotStudio/SO-ARM100.git

# 必要なファイルを確認
ls SO-ARM100/Simulation/SO101/
ls SO-ARM100/STL/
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

**成果物**: SO101モデルファイル一式

---

### 0.3 チェスの駒モデルのダウンロード ⏱️ 30分
**手順:**
1. https://www.thingiverse.com/thing:4168753 にアクセス
2. STLファイルをダウンロード
3. `/workspace/simulation/assets/chess_pieces/` に配置

**必要なファイル（最小構成）:**
- `pawn.stl`
- `rook.stl`
- `knight.stl` (オプション)

**成果物**: チェスの駒STLファイル

---

### 0.4 プロジェクトディレクトリ構成 ⏱️ 5分
**作成するディレクトリ:**
- ✅ assets/{so101,chess_pieces,chess_board}
- ✅ envs/scenes
- ✅ policies
- ✅ scripts
- ✅ data/{rl_checkpoints,il_demos}

**成果物**: プロジェクトディレクトリ構造

---

### 0.5 動作確認 ⏱️ 15分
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

**成果物**: 動作確認レポート

---

## Phase 0 完了条件
- [ ] すべての依存パッケージがインストールされている
- [ ] SO101 URDFとSTLファイルが取得できている
- [ ] チェスの駒STLファイルが取得できている
- [ ] プロジェクトディレクトリが作成されている
- [ ] MuJoCoが正常に動作する

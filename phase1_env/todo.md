# Phase 1: シミュレーション環境構築 - タスクリスト
**目標**: SO101ロボット、チェス盤、チェスの駒を含むMuJoCo環境を構築し、レンダリング・制御テストを行う
**所要時間**: 4-6時間
---
## タスク一覧
### 1.1 SO101モデルのMuJoCo変換・統合 ⏱️ 2時間
- [ ] /workspace/simulation/assets/so101/SO-ARM100/Simulation/SO101/ を参照し、SO101のURDF/STLからMuJoCo XMLを構築開始。
- [ ] SO101のアクチュエータ、ジョイント、慣性プロパティを設定。
- [ ] MuJoCoシーンファイル（e.g., /workspace/simulation/envs/scenes/so101_base.xml）を作成。

### 1.2 チェス環境の統合 ⏱️ 2時間
- [ ] チェス盤モデル（STLs/OpenSCAD）を読み込み、位置合わせ（グリッド設定）。
- [ ] チェスの駒モデル（STLs）を読み込み、正しいスケール（約25-50mm）に調整し、慣性プロパティを設定。
- [ ] SO101とチェス盤・駒を単一のMuJoCo XMLシーンに統合（e.g., /workspace/simulation/envs/scenes/so101_chess.xml）。

### 1.3 動作・レンダリングテスト ⏱️ 1時間
- [ ] MuJoCoで環境をロードし、レンダリングを確認。
- [ ] SO101のジョイント制御テスト（ランダム制御など）。
- [ ] チェスの駒が正しい位置にあるかを確認。

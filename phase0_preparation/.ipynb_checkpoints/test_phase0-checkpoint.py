import mujoco
import trimesh

print('--- パッケージの動作確認 ---')

# Trimeshの動作確認（3Dモデル処理に必須）
try:
    print('✅ trimesh is imported.')
    # ここでTrimeshを使って実際にファイルを読み込むテストをするとより確実ですが、今回はインポートのみ。
except ImportError:
    print('❌ trimeshのインポートに失敗しました。')

# 簡単なMuJoCoシーンをロードしてテスト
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
try:
    model = mujoco.MjModel.from_xml_string(xml)
    data = mujoco.MjData(model)
    mujoco.mj_step(model, data)
    print('✅ MuJoCoが正常に動作しています！（ステップ実行テスト済み）')
except Exception as e:
    print(f'❌ MuJoCoの動作確認に失敗しました: {e}')
    print('MuJoCoの互換性を確認するか、環境設定をデバッグしてください。')
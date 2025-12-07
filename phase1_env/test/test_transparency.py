import numpy as np
import trimesh
from pathlib import Path
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.colors as mcolors

# 1つのSTLファイルをロード
mesh_path = Path("/workspace/simulation/assets/chess_pieces/pawn.stl")
mesh = trimesh.load(str(mesh_path))
mesh.apply_scale(0.001429)

print(f"Loaded mesh:")
print(f"  Vertices: {len(mesh.vertices)}")
print(f"  Faces: {len(mesh.faces)}")

# 簡単なプロット
fig = plt.figure(figsize=(10, 8), facecolor='white')
ax = fig.add_subplot(111, projection='3d', facecolor='white')

# メッシュ描画
vertices = mesh.vertices
faces = mesh.faces[::3]  # subsample
triangles = vertices[faces]

print(f"Triangles to render: {len(triangles)}")

# RGBA色
rgba_color = mcolors.to_rgba('wheat', alpha=1.0)
print(f"RGBA color: {rgba_color}")

# Poly3DCollectionを作成（全パラメータを明示）
collection = Poly3DCollection(
    triangles,
    facecolors=rgba_color,
    edgecolors='black',
    linewidths=0.5,
    alpha=1.0,
    antialiased=True
)

ax.add_collection3d(collection)

# 軸の設定
ax.set_xlim(vertices[:, 0].min(), vertices[:, 0].max())
ax.set_ylim(vertices[:, 1].min(), vertices[:, 1].max())
ax.set_zlim(vertices[:, 2].min(), vertices[:, 2].max())
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Test: Pawn Mesh with Wheat Color')

# 保存
output_path = '/workspace/simulation/phase1_env/test/test_transparency.png'
plt.savefig(output_path, dpi=100, transparent=False, facecolor='white')
print(f"\nSaved test image to: {output_path}")
print("Please check this image to see if the pawn is solid wheat color or transparent")

# facecolorsの実際の値を確認
print(f"\nCollection facecolors shape: {collection.get_facecolors().shape}")
print(f"Collection facecolors (first 3): {collection.get_facecolors()[:3]}")

#!/usr/bin/env python3
import trimesh
import os
import numpy as np

PIECES_DIR = "../assets/chess_pieces"
KING_PATH = os.path.join(PIECES_DIR, "king.stl")
TARGET_HEIGHT_M = 0.080  # 80mm (一般的なキングの高さの目標値)
DEFAULT_DENSITY_KG_M3 = 1200 # kg/m^3 (一般的な硬質プラスチック/PLAの密度)

def analyze_and_scale(path, target_height):
    """STLファイルをロードし、スケーリング係数を計算し、物理パラメータを推定する"""
    try:
        # MuJoCoのアセットパスはassetsフォルダからの相対パスなので、trimeshは直接読み込み
        # ファイルパスを絶対パスに変換してtrimeshに渡す
        abs_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), PIECES_DIR, os.path.basename(path))
        mesh = trimesh.load_mesh(abs_path)
    except Exception as e:
        print(f"❌ エラー: {abs_path}の読み込みに失敗しました: {e}")
        return None, None

    # Z軸方向のバウンディングボックスの範囲を高さとする
    z_min, z_max = mesh.bounds[:, 2].min(), mesh.bounds[:, 2].max()
    current_height = z_max - z_min
    
    # スケーリング係数の計算
    # 計画書でSTLはmm単位、MuJoCoはm単位を想定しているため、まず1/1000する
    initial_scale = 0.001
    scaled_height = current_height * initial_scale
    
    # 目標の高さに合わせるための追加スケーリング
    scale_factor = target_height / scaled_height
    
    # 最終的なメッシュの体積と推定質量を計算
    final_mesh = mesh.copy()
    final_mesh.apply_scale(scale_factor)
    final_mesh.apply_scale(initial_scale) # 最終的なスケールを適用
    
    # 物理パラメータの推定
    volume_m3 = final_mesh.volume
    mass_kg = volume_m3 * DEFAULT_DENSITY_KG_M3
    com_m = final_mesh.center_mass
    
    # 慣性テンソルを計算
    # Trimeshは慣性テンソル (Ixx, Iyy, Izz, Ixy, Ixz, Iyz) を返す
    inertia_tensor_kg_m2 = final_mesh.moment_inertia
    
    # MuJoCo XML形式に合わせた慣性行列（diag 3, offdiag 3）を取得 (ここでは対角要素のみを簡易表示)
    # MuJoCoのinertia属性はIxx, Iyy, Izzの3つ (軸が揃っている場合)
    
    print(f"✅ {os.path.basename(path)} の分析結果:")
    print(f"  - 初期STLの高さ: {current_height:.2f} [mm]")
    # 修正箇所: target_height_m -> target_height
    print(f"  - 目標高さ: {target_height * 1000:.1f} [mm] (MuJoCo単位: {target_height:.4f} [m])") 
    print(f"  - 最終スケーリング係数 (XMLに記載する値): {scale_factor * initial_scale:.6f}")
    print(f"  - 推定質量 (mass): {mass_kg:.5f} [kg]")
    print(f"  - 推定重心 (COM): {com_m}")
    print(f"  - 慣性モーメント (Ixx, Iyy, Izz): ({inertia_tensor_kg_m2[0,0]:.2e}, {inertia_tensor_kg_m2[1,1]:.2e}, {inertia_tensor_kg_m2[2,2]:.2e}) [kg*m^2]")
    
    # XML設定用に必要な値 (スケール, 質量, COM) を返す
    return scale_factor * initial_scale, mass_kg, com_m

if __name__ == "__main__":
    # キングの分析を実行
    king_scale, king_mass, king_com = analyze_and_scale(KING_PATH, TARGET_HEIGHT_M)
    
    if king_scale:
        print("\n=== XML更新用パラメータ ===")
        print(f"KING_SCALE: {king_scale:.6f}")
        print(f"KING_MASS: {king_mass:.5f}")
        print(f"KING_COM_Z: {king_com[2]:.5f} (Z軸重心)")
    

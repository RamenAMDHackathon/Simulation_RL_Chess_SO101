#!/usr/bin/env python3
import trimesh
import os
import numpy as np

# 設定
PIECES_DIR = "../assets/chess_pieces"
TARGET_KING_HEIGHT_M = 0.080  # 80mm (キングの目標高さ)
DEFAULT_DENSITY_KG_M3 = 1200 # kg/m^3 (一般的な硬質プラスチック/PLAの密度)

# 解析対象の駒リスト
PIECE_NAMES = ["king", "queen", "bishop", "knight", "rook", "pawn"]

def analyze_and_scale_all(base_path, piece_names, target_king_height):
    """
    全てのSTLファイルを分析し、統一スケールと物理パラメータを計算する。
    
    1. まずキングをロードし、目標高さに基づき統一スケールを決定する。
    2. そのスケールを全ての駒に適用し、物理パラメータを計算する。
    """
    results = {}
    king_mesh = None
    king_path = os.path.join(base_path, "king.stl")
    
    # 1. キングから統一スケーリング係数を計算
    try:
        king_mesh = trimesh.load_mesh(king_path)
    except Exception as e:
        print(f"❌ エラー: King STLの読み込みに失敗しました: {e}")
        return None

    # Z軸方向のバウンディングボックスの範囲を高さとする
    z_min, z_max = king_mesh.bounds[:, 2].min(), king_mesh.bounds[:, 2].max()
    initial_king_height_mm = z_max - z_min
    
    # スケーリング係数の計算 (mm to m + 80mm目標への調整)
    initial_scale_mm_to_m = 0.001
    scaled_height_m = initial_king_height_mm * initial_scale_mm_to_m
    
    # 最終的なスケーリング係数
    final_scale_factor = target_king_height / scaled_height_m
    unified_scale = final_scale_factor * initial_scale_mm_to_m
    
    print("--- 物理パラメータ分析結果 ---")
    print(f"📏 統一スケール係数: {unified_scale:.6f} (King {initial_king_height_mm:.2f}mm -> {target_king_height * 1000:.1f}mm 基準)")
    print(f"🧱 密度: {DEFAULT_DENSITY_KG_M3} kg/m^3\n")


    # 2. 統一スケールを全ての駒に適用し、物理パラメータを計算
    for name in piece_names:
        piece_path = os.path.join(base_path, f"{name}.stl")
        
        try:
            mesh = trimesh.load_mesh(piece_path)
            
            # 統一スケールを適用したメッシュをコピー
            scaled_mesh = mesh.copy()
            scaled_mesh.apply_scale(unified_scale) 
            
            # 物理パラメータの推定
            volume_m3 = scaled_mesh.volume
            mass_kg = volume_m3 * DEFAULT_DENSITY_KG_M3
            com_m = scaled_mesh.center_mass
            
            # 慣性モーメントの計算 (MuJoCoはI_diagのみサポートすることが多いため、ここでは簡易表示)
            inertia_tensor = scaled_mesh.moment_inertia
            
            # 結果を保存
            results[name] = {
                "scale": unified_scale,
                "mass": mass_kg,
                "com": com_m,
                "inertia_diag": [inertia_tensor[i, i] for i in range(3)]
            }
            
            print(f"✅ {name.upper():<7} | Mass: {mass_kg:.5f} kg | COM Z: {com_m[2]:.5f} m")

        except Exception as e:
            print(f"❌ {name.upper():<7} | エラー: {e}")
            results[name] = {"error": str(e)}

    return unified_scale, results

if __name__ == "__main__":
    # 相対パスを絶対パスに変換 (Trimeshが正常にファイルをロードできるようにするため)
    abs_pieces_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), PIECES_DIR)
    
    # 解析実行
    final_scale, all_results = analyze_and_scale_all(abs_pieces_dir, PIECE_NAMES, TARGET_KING_HEIGHT_M)
    
    if all_results:
        print("\n\n=== 📊 MuJoCo XML設定用テーブル ===")
        print("--------------------------------------------------------------------------------")
        print(f"UNIFIED SCALE: {final_scale:.6f}")
        print("--------------------------------------------------------------------------------")
        print("| Piece | mass (kg) | com (x y z) |")
        print("|-------|-----------|-------------|")
        for name, data in all_results.items():
            if "mass" in data:
                com_str = " ".join(f"{c:.4f}" for c in data['com'])
                print(f"| {name.upper():<5} | {data['mass']:.5f} | {com_str} |")
            else:
                print(f"| {name.upper():<5} | --- ERROR --- | --- ERROR --- |")
        print("--------------------------------------------------------------------------------")

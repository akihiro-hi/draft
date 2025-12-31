import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import colorsys

# 虹の7色の定義 (一般的なWebカラーコード)
rainbow_colors = {
    "Red": "#FF0000",
    "Orange": "#FFA500",
    "Yellow": "#FFFF00",
    "Green": "#008000",
    "Blue": "#0000FF",
    "Indigo": "#4B0082",
    "Purple": "#800080"
}

# 明度を変更する関数
def adjust_lightness(color_code, lightness):
    r, g, b = mcolors.rgb_to_hsv(mcolors.to_rgb(color_code))[:3]
    # HLSモデルに変換してLightnessを変更 (こちらのほうが直感的)
    h, l, s = colorsys.rgb_to_hls(*mcolors.to_rgb(color_code))
    # 明度を強制適用
    new_rgb = colorsys.hls_to_rgb(h, lightness, s)
    return new_rgb

# プロットの設定
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_axis_off()

# 表示する明度のリスト (20%, 50%(参考), 80%)
lightness_levels = [0.2, 0.5, 0.8]
labels = ["Lightness 20%\n(Text/Icon)", "Original/Mid", "Lightness 80%\n(Background)"]

# 描画ループ
for i, (name, hex_code) in enumerate(rainbow_colors.items()):
    # 1. 明度20% (Dark)
    color_20 = adjust_lightness(hex_code, 0.2)
    rect_20 = plt.Rectangle((i, 2), 1, 1, color=color_20)
    ax.add_patch(rect_20)
    
    # 2. 元の色 (Middleとして配置)
    rect_orig = plt.Rectangle((i, 1), 1, 1, color=hex_code)
    ax.add_patch(rect_orig)
    
    # 3. 明度80% (Light)
    color_80 = adjust_lightness(hex_code, 0.8)
    rect_80 = plt.Rectangle((i, 0), 1, 1, color=color_80)
    ax.add_patch(rect_80)
    
    # 色ラベル
    ax.text(i + 0.5, -0.2, name, ha='center', va='top', fontsize=12, fontweight='bold')

# 行ラベル
ax.text(-0.5, 2.5, "Brightness 20%\n(Use for Text)", ha='right', va='center', fontsize=11, fontweight='bold')
ax.text(-0.5, 1.5, "Original Color", ha='right', va='center', fontsize=11)
ax.text(-0.5, 0.5, "Brightness 80%\n(Use for BG)", ha='right', va='center', fontsize=11, fontweight='bold')

# グラフ範囲設定
ax.set_xlim(-1, 7)
ax.set_ylim(-0.5, 3.2)
plt.title("Visibility Check: Brightness 20% vs 80%", fontsize=16, pad=20)
plt.tight_layout()
plt.show()
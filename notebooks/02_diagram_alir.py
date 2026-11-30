# 02_diagram_alir - Gambar 1 flowchart project (simbol baku: terminator, proses, decision)
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon, Rectangle

OUT = Path(__file__).resolve().parents[1] / "output/gambar1_diagram_alir.png"

X_MAIN, X_SIDE = 3.4, 8.0
W_MAIN, W_DIAMOND, W_SIDE = 3.6, 3.4, 3.4
H_PROC, H_DIAMOND, H_TERM = 0.66, 1.10, 0.56
GAP = 0.44

NODES = [
    ("term", "Mulai", ""),
    ("proc", "Pengumpulan Data", "Kaggle: StressLevelDataset.csv (1.100 x 21)"),
    ("proc", "Pemeriksaan Kualitas Data", "missing, duplikat, konstanta, tipe data"),
    ("decision", "Kualitas data\nmemadai?", ""),
    ("proc", "Exploratory Data Analysis", "deskriptif, distribusi target, korelasi"),
    ("proc", "Deteksi Outlier", "IQR 1,5x, z-score, jarak Mahalanobis"),
    ("decision", "Outlier\nditemukan?", ""),
    ("proc", "Pra-pemrosesan", "split 80:20 stratified, standardisasi z-score"),
    ("proc", "Pemodelan", "Random Forest, SVM, Logistic Regression"),
    ("proc", "Evaluasi", "Accuracy, Precision, Recall, F1, 5-fold CV"),
    ("proc", "Interpretasi", "feature importance tiap model"),
    ("term", "Selesai", "kesimpulan dan laporan"),
]

SIDE = {
    3: ("Perbaikan data", "imputasi / hapus duplikat", "Tidak"),
    6: ("Outlier dipertahankan", "kategori ujung ordinal, bukan error", "Ya"),
}

EDGE, FILL = "#1f3a5f", "#eaf1f8"
ACCENT_EDGE, ACCENT_FILL = "#8a5a00", "#fff5e0"


def draw_process(ax, x, y, w, h, title, sub, edge=EDGE, fill=FILL):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, linewidth=1.3, edgecolor=edge, facecolor=fill))
    if sub:
        ax.text(x, y + h * 0.17, title, ha="center", va="center", fontsize=10, fontweight="bold", color="#12263a")
        ax.text(x, y - h * 0.22, sub, ha="center", va="center", fontsize=7.8, color="#3c4a5a")
    else:
        ax.text(x, y, title, ha="center", va="center", fontsize=10, fontweight="bold", color="#12263a")


def draw_terminator(ax, x, y, w, h, title, sub):
    ax.add_patch(Ellipse((x, y), w, h, linewidth=1.3, edgecolor="#0f5132", facecolor="#e3f2e8"))
    if sub:
        ax.text(x, y + h * 0.15, title, ha="center", va="center", fontsize=10, fontweight="bold", color="#0f3d24")
        ax.text(x, y - h * 0.22, sub, ha="center", va="center", fontsize=7.6, color="#2c5340")
    else:
        ax.text(x, y, title, ha="center", va="center", fontsize=10, fontweight="bold", color="#0f3d24")


def draw_diamond(ax, x, y, w, h, text):
    ax.add_patch(Polygon(
        [(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)],
        closed=True, linewidth=1.3, edgecolor=EDGE, facecolor="#dfe9f5",
    ))
    ax.text(x, y, text, ha="center", va="center", fontsize=8.6, fontweight="bold", color="#12263a")


fig, ax = plt.subplots(figsize=(10.2, 13.4))

heights = [H_TERM if k == "term" else H_DIAMOND if k == "decision" else H_PROC for k, _, _ in NODES]
total = sum(heights) + GAP * (len(NODES) - 1)
ax.set_xlim(0, 10.6)
ax.set_ylim(-0.2, total + 0.2)
ax.axis("off")

centers, cursor = [], total
for kind, title, sub in NODES:
    h = H_TERM if kind == "term" else H_DIAMOND if kind == "decision" else H_PROC
    y = cursor - h / 2
    if kind == "term":
        draw_terminator(ax, X_MAIN, y, W_MAIN, h, title, sub)
    elif kind == "decision":
        draw_diamond(ax, X_MAIN, y, W_DIAMOND, h, title)
    else:
        draw_process(ax, X_MAIN, y, W_MAIN, h, title, sub)
    centers.append(y)
    cursor -= h + GAP

for i in range(len(NODES) - 1):
    start = (X_MAIN, centers[i] - heights[i] / 2)
    end = (X_MAIN, centers[i + 1] + heights[i + 1] / 2)
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", mutation_scale=14, linewidth=1.2, color=EDGE))
    if i in SIDE:
        ax.text(X_MAIN - 0.14, (start[1] + end[1]) / 2, "Ya", ha="right", va="center",
                fontsize=8.2, color=EDGE, style="italic")

for idx, (title, sub, branch_label) in SIDE.items():
    y_d = centers[idx]
    draw_process(ax, X_SIDE, y_d, W_SIDE, H_PROC, title, sub, edge=ACCENT_EDGE, fill=ACCENT_FILL)
    ax.annotate("", xy=(X_SIDE - W_SIDE / 2, y_d), xytext=(X_MAIN + W_DIAMOND / 2, y_d),
                arrowprops=dict(arrowstyle="-|>", mutation_scale=14, linewidth=1.2, color=ACCENT_EDGE))
    ax.text((X_MAIN + W_DIAMOND / 2 + X_SIDE - W_SIDE / 2) / 2, y_d + 0.12, branch_label,
            ha="center", va="bottom", fontsize=8.2, color=ACCENT_EDGE, style="italic")

    merge_y = centers[idx + 1] + heights[idx + 1] / 2 + 0.18
    ax.annotate("", xy=(X_MAIN, merge_y), xytext=(X_SIDE, y_d - H_PROC / 2),
                arrowprops=dict(arrowstyle="-|>", mutation_scale=13, linewidth=1.1, color=ACCENT_EDGE,
                                connectionstyle="angle,angleA=-90,angleB=180,rad=0"))

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
print("saved", OUT)

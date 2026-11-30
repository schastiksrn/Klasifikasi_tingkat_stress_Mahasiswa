# 02_diagram_alir - Gambar 1 diagram alir project (output PNG untuk lampiran proposal)
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "output/gambar1_diagram_alir.png"

steps = [
    ("Identifikasi Masalah", "Tingkat stres mahasiswa sulit terdeteksi dini"),
    ("Pengumpulan Data", "Kaggle: StressLevelDataset.csv (1.100 x 21)"),
    ("Pemeriksaan Kualitas Data", "missing, duplikat, konstanta, tipe data"),
    ("Exploratory Data Analysis", "deskriptif, distribusi target, korelasi"),
    ("Deteksi Outlier", "IQR 1,5x, z-score, jarak Mahalanobis"),
    ("Pra-pemrosesan", "split 80:20 stratified, standardisasi"),
    ("Pemodelan", "Random Forest, SVM, Logistic Regression"),
    ("Evaluasi", "Accuracy, Precision, Recall, F1, 5-fold CV"),
    ("Interpretasi", "feature importance tiap model"),
    ("Kesimpulan dan Laporan", "rekomendasi algoritma terbaik"),
]

W, H, GAP = 5.6, 0.72, 0.42
total = len(steps) * H + (len(steps) - 1) * GAP
fig, ax = plt.subplots(figsize=(9.2, 11.2))
ax.set_xlim(0, 10.6)
ax.set_ylim(-0.3, total + 0.3)
ax.axis("off")

cx = 3.5
centers = []
for i, (title, sub) in enumerate(steps):
    y = total - i * (H + GAP) - H
    box = FancyBboxPatch(
        (cx - W / 2, y), W, H,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        linewidth=1.3, edgecolor="#1f3a5f", facecolor="#eaf1f8",
    )
    ax.add_patch(box)
    ax.text(cx, y + H * 0.66, title, ha="center", va="center", fontsize=11, fontweight="bold", color="#12263a")
    ax.text(cx, y + H * 0.28, sub, ha="center", va="center", fontsize=8.8, color="#3c4a5a")
    centers.append((y, y + H))

for i in range(len(steps) - 1):
    ax.add_patch(FancyArrowPatch(
        (cx, centers[i][0] - 0.02), (cx, centers[i + 1][1] + 0.02),
        arrowstyle="-|>", mutation_scale=16, linewidth=1.3, color="#1f3a5f",
    ))

y5 = centers[4][0]
note_w, note_h = 3.5, 1.0
note_x, note_y = 6.85, y5 + H / 2 - note_h / 2
ax.add_patch(FancyBboxPatch(
    (note_x, note_y), note_w, note_h,
    boxstyle="round,pad=0.03,rounding_size=0.12",
    linewidth=1.1, edgecolor="#8a5a00", facecolor="#fff5e0", linestyle="--",
))
ax.text(note_x + note_w / 2, note_y + note_h * 0.68, "Outlier dipertahankan", ha="center", va="center", fontsize=9, fontweight="bold", color="#6b4700")
ax.text(note_x + note_w / 2, note_y + note_h * 0.3, "kategori ujung ordinal, bukan kesalahan", ha="center", va="center", fontsize=7.8, color="#6b4700")
ax.add_patch(FancyArrowPatch(
    (cx + W / 2 + 0.05, y5 + H / 2), (note_x - 0.05, y5 + H / 2),
    arrowstyle="-|>", mutation_scale=13, linewidth=1.1, color="#8a5a00", linestyle="--",
))

fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
print("saved", OUT)

# 01_eda - profil data & deteksi outlier (berhenti sebelum modeling)
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data/datasets/rxnach/student-stress-factors-a-comprehensive-analysis/versions/1/StressLevelDataset.csv"
df = pd.read_csv(DATA)
num = df.select_dtypes("number").columns.drop("stress_level")

print("shape", df.shape)
print("duplikat_baris", df.duplicated().sum())
print("kolom_numerik", len(num), "| kolom_non_numerik", df.shape[1] - len(num) - 1)

na = df.isna().sum()
print("\nmissing", int(na.sum()), "sel | kolom terdampak", int((na > 0).sum()))

print("\ntarget stress_level")
print(df["stress_level"].value_counts().sort_index().to_string())
print("proporsi", (df["stress_level"].value_counts(normalize=True).sort_index().round(3)).to_dict())

print("\ndeskripsi numerik")
desc = df[num].describe().T
desc["skew"] = df[num].skew()
desc["n_unique"] = df[num].nunique()
print(desc[["mean", "std", "min", "50%", "max", "skew", "n_unique"]].round(2).to_string())

print("\nkonstanta", list(df.columns[df.nunique() <= 1]))

print("\nkorelasi dengan target (top 10 by |r|)")
corr = df[num].corrwith(df["stress_level"]).sort_values(key=abs, ascending=False)
print(corr.head(10).round(3).to_string())

print("\nkorelasi antar fitur |r| > 0.7")
cm = df[num].corr().abs()
pairs = [(a, b, round(cm.loc[a, b], 3)) for i, a in enumerate(num) for b in num[i + 1:] if cm.loc[a, b] > 0.7]
print(pairs or "tidak ada")

print("\noutlier univariat IQR (1.5x) per kolom")
rows = []
for c in num:
    q1, q3 = df[c].quantile([0.25, 0.75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    n_out = ((df[c] < lo) | (df[c] > hi)).sum()
    rows.append((c, round(lo, 2), round(hi, 2), int(n_out), round(100 * n_out / len(df), 1)))
out = pd.DataFrame(rows, columns=["kolom", "batas_bawah", "batas_atas", "n_outlier", "pct"]).sort_values("n_outlier", ascending=False)
print(out.to_string(index=False))
print("total_sel_outlier", int(out["n_outlier"].sum()), "| kolom_dengan_outlier", int((out["n_outlier"] > 0).sum()))

z = ((df[num] - df[num].mean()) / df[num].std()).abs()
print("\nbaris dengan |z| > 3 (minimal satu fitur):", int((z > 3).any(axis=1).sum()))

mu, cov = df[num].mean().values, np.cov(df[num].values, rowvar=False)
d2 = np.einsum("ij,jk,ik->i", df[num].values - mu, np.linalg.pinv(cov), df[num].values - mu)
thr = np.quantile(d2, 0.975)
print("mahalanobis d2 > chi2_0.975 proxy:", int((d2 > thr).sum()), "| ambang", round(float(thr), 1), "| max", round(float(d2.max()), 1))
print("sebaran outlier multivariat per kelas")
print(pd.crosstab(df["stress_level"], d2 > thr, colnames=["mahalanobis_out"]).to_string())

print("\nstress_level vs jumlah outlier IQR per baris")
flag = pd.Series(False, index=df.index)
for c in num:
    q1, q3 = df[c].quantile([0.25, 0.75])
    iqr = q3 - q1
    flag |= (df[c] < q1 - 1.5 * iqr) | (df[c] > q3 + 1.5 * iqr)
print(pd.crosstab(df["stress_level"], flag, rownames=["stress_level"], colnames=["ada_outlier"]).to_string())

"""Audit: label quality. Distribution per labeller, lazy 1s/2s, row integrity, anchor agreement, notes duplicates."""
import numpy as np
import pandas as pd
from pathlib import Path
from scipy import stats

M = Path(__file__).resolve().parent.parent
DRV = [f"D{i}" for i in range(1, 13)]
key = pd.read_csv(M / "data/blind_key.csv", keep_default_na=False)
L = []
for b in (1, 2, 3):
    raw = (M / f"labels/labels_batch_{b}.csv").read_text(encoding="utf-8").splitlines()
    print(f"batch {b}: lines {len(raw)} (header + rows)")
    d = pd.read_csv(M / f"labels/labels_batch_{b}.csv", keep_default_na=False)
    d["lab"] = b
    print("  empty cells:", int((d.astype(str) == "").sum().sum()), " dup ids:", int(d.item_id.duplicated().sum()))
    L.append(d)
L = pd.concat(L)
L = L.merge(key[["item_id", "source", "is_anchor", "lr", "group"]], on="item_id")

print("\n== share of each score per driver, per labeller (all rows)")
for c in DRV:
    t = L.groupby("lab")[c].value_counts(normalize=True).unstack(fill_value=0).round(2)
    print(c, t.to_dict("index"))
allv = L[DRV].values.ravel()
print("\noverall share 0/1/2/3:", np.round(np.bincount(allv, minlength=4) / len(allv), 3))
print("share of rows whose 12 drivers are all 1 or 2:", round(float(L[DRV].isin([1, 2]).all(1).mean()), 3))
print("share of rows with zero 3s:", round(float((L[DRV] == 3).sum(1).eq(0).mean()), 3))
print("per-row sd of the 12 drivers, mean by labeller:", L.assign(s=L[DRV].std(1)).groupby("lab").s.mean().round(3).to_dict())
# exact duplicate driver vectors
vec = L[DRV].astype(str).agg("".join, axis=1)
print("distinct driver vectors:", vec.nunique(), "of", len(vec), "; most common:", vec.value_counts().head(3).to_dict())
# fatigue: does score variance drop late in the file?
for b in (1, 2, 3):
    d = L[L.lab == b].reset_index(drop=True)
    q = np.array_split(np.arange(len(d)), 4)
    print(f"lab {b} row-quarter mean total:", [round(float(d.loc[i, DRV].sum(1).mean()), 2) for i in q],
          " mean row sd:", [round(float(d.loc[i, DRV].std(1).mean()), 3) for i in q])
# notes
print("\nnotes duplicated within a labeller:", {b: int(L[L.lab == b].note.duplicated().sum()) for b in (1, 2, 3)})
# NukeIt vs competitor score means (could signal recognition)
W = [11, 12, 9, 14, 12, 8, 6, 6, 5, 9, 3, 5]
L["prior"] = sum(L[d] * w for d, w in zip(DRV, W)) / 3 - 5 * L.tips_or_warning_list
print("\nprior score mean by source:", L.groupby("source").prior.mean().round(1).to_dict())
print("prior score mean by source and group:", L.groupby(["source", "group"]).prior.mean().round(1).to_dict())
# anchors: per-labeller total scores, and exact-agreement rate per driver
A = L[L.is_anchor == 1]
print("\nanchor exact agreement share (all 3 equal) per driver:",
      {c: round(float((A.pivot(index="item_id", columns="lab", values=c).nunique(axis=1) == 1).mean()), 2) for c in DRV})
pv = A.pivot(index="item_id", columns="lab", values="prior")
print("anchor prior total per labeller mean:", pv.mean().round(2).to_dict(), " sd:", pv.std().round(2).to_dict())
print("anchor prior pairwise pearson:", np.round(np.corrcoef(pv.values.T), 3).tolist())
# how much of the anchor score variance is between-item? (ICC) recompute quickly
def icc21(m):
    n, k = m.shape
    gm = m.mean()
    msr = k * ((m.mean(1) - gm) ** 2).sum() / (n - 1)
    msc = n * ((m.mean(0) - gm) ** 2).sum() / (k - 1)
    sse = ((m - m.mean(1, keepdims=True) - m.mean(0, keepdims=True) + gm) ** 2).sum()
    mse = sse / ((n - 1) * (k - 1))
    return (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
print("ICC(2,1) per driver:", {c: round(icc21(A.pivot(index="item_id", columns="lab", values=c).values.astype(float)), 2) for c in DRV})
print("ICC(2,1) prior total:", round(icc21(pv.values), 3))
# Batch content balance: lr quintile mean per batch for non-anchors and the mean prior per batch
NA = L[L.is_anchor == 0]
print("\nnon-anchor prior mean by labeller:", NA.groupby("lab").prior.mean().round(2).to_dict())
print("non-anchor lr mean by labeller (content balance):", NA.groupby("lab").lr.astype(float).mean().round(3).to_dict() if False else NA.assign(l=NA.lr.astype(float)).groupby("lab").l.mean().round(3).to_dict())
for c in DRV:
    t = stats.kruskal(*[NA[NA.lab == b][c] for b in (1, 2, 3)]).pvalue
    print(f"  {c} non-anchor batch means", NA.groupby("lab")[c].mean().round(3).tolist(), "kruskal p", round(t, 4))

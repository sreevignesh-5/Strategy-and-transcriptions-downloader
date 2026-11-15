"""Audit round 2, check 4: label coverage, anchor agreement (recomputed independently), batch effects, lazy labelling."""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

M = Path(__file__).resolve().parents[2]
DRV = [f"D{i}" for i in range(1, 13)]
key = pd.read_csv(M / "data/blind_key.csv", keep_default_na=False)
L = []
for b in (1, 2, 3):
    d = pd.read_csv(M / f"labels/labels_batch_{b}.csv", keep_default_na=False)
    bl = pd.read_csv(M / f"blind/batch_{b}.csv", keep_default_na=False)
    print(f"batch {b}: label rows {len(d)}, blind rows {len(bl)}, missing {len(set(bl.item_id) - set(d.item_id))}, "
          f"extra {len(set(d.item_id) - set(bl.item_id))}, dup {d.item_id.duplicated().sum()}, empty cells {(d == '').sum().sum()}")
    d["lab"] = b
    L.append(d)
L = pd.concat(L, ignore_index=True)
L = L.merge(key[["item_id", "source", "is_anchor", "lr", "channel", "group"]], on="item_id", how="left")
print("items labelled", L.item_id.nunique(), "of key", len(key))

# lazy labelling: share of 1s and 2s per driver per labeller (non-anchor rows), and entropy
print("\nshare of scores in {1,2} by driver and labeller (all rows)")
tab = {}
for c in DRV:
    tab[c] = [round(float(L[L.lab == b][c].isin([1, 2]).mean()), 2) for b in (1, 2, 3)]
print(pd.DataFrame(tab, index=["lab1", "lab2", "lab3"]).to_string())
print("\nfull distribution of each driver (all labels):")
dist = pd.DataFrame({c: L[c].value_counts(normalize=True).reindex([0, 1, 2, 3]).fillna(0).round(3) for c in DRV})
print(dist.to_string())
# share of rows where all 12 drivers are 1 or 2 (no 0 or 3 at all)
L["all_mid"] = L[DRV].isin([1, 2]).all(axis=1)
print("\nrows with every driver at 1 or 2:", round(float(L.all_mid.mean()), 3), L.groupby("lab").all_mid.mean().round(3).to_dict())
# sd of a row's drivers (flat rows)
L["row_sd"] = L[DRV].std(axis=1)
print("mean within-row driver sd by labeller", L.groupby("lab").row_sd.mean().round(3).to_dict())

# anchor agreement, recomputed: exact agreement and within 1 per driver
A = L[L.is_anchor == 1]
print("\nanchors: items", A.item_id.nunique(), "rows", len(A))
rows = []
for c in DRV:
    p = A.pivot(index="item_id", columns="lab", values=c).values.astype(float)
    exact = float(np.mean([(p[:, i] == p[:, j]).mean() for i, j in [(0, 1), (0, 2), (1, 2)]]))
    w1 = float(np.mean([(np.abs(p[:, i] - p[:, j]) <= 1).mean() for i, j in [(0, 1), (0, 2), (1, 2)]]))
    # ICC(2,1)
    n, k = p.shape
    gm = p.mean()
    msr = k * ((p.mean(1) - gm) ** 2).sum() / (n - 1)
    msc = n * ((p.mean(0) - gm) ** 2).sum() / (k - 1)
    sse = ((p - p.mean(1, keepdims=True) - p.mean(0, keepdims=True) + gm) ** 2).sum()
    mse = sse / ((n - 1) * (k - 1))
    icc21 = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    # Krippendorff-free check: variance of anchor item means vs total
    rows.append({"driver": c, "exact_pairwise": round(exact, 3), "within1": round(w1, 3), "icc21": round(icc21, 3),
                 "anchor_sd_items": round(float(p.mean(1).std()), 3), "means": np.round(p.mean(0), 2).tolist()})
print(pd.DataFrame(rows).to_string())
# Are anchors representative? compare anchor-only driver sd to non-anchor driver sd (ICC inflated by spread)
NA = L[L.is_anchor == 0]
print("\nsd of drivers: anchors (mean of 3) vs non-anchors")
print({c: (round(float(A.groupby("item_id")[c].mean().std()), 2), round(float(NA[c].std()), 2)) for c in DRV})

# batch effects on non-anchors: means per labeller, and the same after controlling for source and lr quintile
print("\nnon-anchor batch means")
print(NA.groupby("lab")[DRV].mean().round(3).to_string())
print("kruskal p", {c: round(float(stats.kruskal(*[NA[NA.lab == b][c] for b in (1, 2, 3)]).pvalue), 4) for c in DRV})
# composition balance check of non-anchor batches
print("non-anchor batch composition: source counts", NA.groupby(["lab", "source"]).size().unstack().to_dict())
print("mean lr of competitor non-anchors by batch", NA[NA.source == "competitor_long"].groupby("lab").lr.mean().round(3).to_dict())

# Do labels correlate with outcome differently by labeller (a labeller who 'knew' outcomes)? rho(prior score, lr) per batch
W = [11, 12, 9, 14, 12, 8, 6, 6, 5, 9, 3, 5]
L["prior"] = sum(L[d] * w for d, w in zip(DRV, W)) / 3 - 5 * L.tips_or_warning_list.astype(int)
C = L[(L.source == "competitor_long")]
for b in (1, 2, 3):
    x = C[C.lab == b]
    print(f"labeller {b}: rho(prior, lr) competitor rows n={len(x)}: {stats.spearmanr(x.prior, x.lr)[0]:.3f}")
# NukeIt rows: rho by labeller on anchors only (3 NukeIt long anchors) skip; NukeIt long n=15 (anchors + others)
NKL = L[L.source == "nukeit_long"]
print("NukeIt long label rows", len(NKL), "items", NKL.item_id.nunique(), "labellers", NKL.groupby("lab").size().to_dict())

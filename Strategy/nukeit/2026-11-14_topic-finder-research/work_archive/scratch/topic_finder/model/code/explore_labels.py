"""Quick exploration of anchor agreement and batch effects (not the final script)."""
import numpy as np, pandas as pd
from scipy import stats
M = "<work folder>/model/"
D = [f"D{i}" for i in range(1, 13)]
L = []
for b in (1, 2, 3):
    d = pd.read_csv(M + f"labels/labels_batch_{b}.csv"); d["lab"] = b; L.append(d)
L = pd.concat(L)
key = pd.read_csv(M + "data/blind_key.csv")
L = L.merge(key[["item_id", "is_anchor", "source", "lr", "group"]], on="item_id")
A = L[L.is_anchor == 1]
print("anchor rows", len(A), A.item_id.nunique())

def icc(mat):
    # mat n x k
    n, k = mat.shape
    gm = mat.mean()
    msr = k * ((mat.mean(1) - gm) ** 2).sum() / (n - 1)
    msc = n * ((mat.mean(0) - gm) ** 2).sum() / (k - 1)
    sse = ((mat - mat.mean(1, keepdims=True) - mat.mean(0, keepdims=True) + gm) ** 2).sum()
    mse = sse / ((n - 1) * (k - 1))
    icc21 = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    icc31 = (msr - mse) / (msr + (k - 1) * mse)
    icc2k = (msr - mse) / (msr + (msc - mse) / n)
    return icc21, icc31, icc2k

W_long = dict(zip(D, [11, 12, 9, 14, 12, 8, 6, 6, 5, 9, 3, 5]))
A = A.copy()
A["score"] = sum(A[d] * W_long[d] for d in D) / 3 - 5 * A["tips_or_warning_list"]
for c in D + ["score"]:
    p = A.pivot(index="item_id", columns="lab", values=c).values.astype(float)
    r = [stats.spearmanr(p[:, i], p[:, j])[0] for i, j in [(0, 1), (0, 2), (1, 2)]]
    i21, i31, i2k = icc(p)
    m = p.mean(0)
    # paired tests for offsets
    fr = stats.friedmanchisquare(*p.T).pvalue if c != "score" else np.nan
    print(f"{c:6s} ICC21={i21:.2f} ICC31={i31:.2f} ICC2k={i2k:.2f} sp={np.mean(r):.2f} means={np.round(m,2)} friedman_p={fr:.3f}")
# non-anchor batch means
NA = L[L.is_anchor == 0]
print(NA.groupby("lab")[D].mean().round(2))
for c in ["pillar", "route", "vein"]:
    p = A.pivot(index="item_id", columns="lab", values=c)
    agree3 = (p.nunique(axis=1) == 1).mean(); agree2 = (p.nunique(axis=1) <= 2).mean()
    print(c, "all3 agree", round(agree3, 2), "at least 2 agree", round(agree2, 2))
for c in ["tips_or_warning_list", "forecast", "policy_or_politics_debate", "news_peg", "pity_or_sadness", "fits_in_60_seconds", "unclear"]:
    p = A.pivot(index="item_id", columns="lab", values=c)
    print(c, "all agree", round((p.nunique(axis=1) == 1).mean(), 2), "mean", p.mean().round(2).tolist())
# quick correlation of single drivers with lr on competitor long
C = L[(L.source == "competitor_long")]
C = C.groupby("item_id").agg({**{d: "mean" for d in D}, "lr": "first"})
for d in D:
    print(d, round(stats.spearmanr(C[d], C.lr)[0], 3))
C["score"] = sum(C[d] * W_long[d] for d in D) / 3
print("prior score spearman", stats.spearmanr(C.score, C.lr))

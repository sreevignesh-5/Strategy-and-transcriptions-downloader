"""Sanity checks on step 1 outputs plus the keyword baseline on the new target."""
import os, math
import numpy as np, pandas as pd

M = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = pd.read_csv(os.path.join(M, "data", "train_table.csv"))
s = pd.read_csv(os.path.join(M, "data", "shorts_table.csv"))
k = pd.read_csv(os.path.join(M, "data", "blind_key.csv"), keep_default_na=False)
b = {i: pd.read_csv(os.path.join(M, "blind", f"batch_{i}.csv"), keep_default_na=False) for i in (1, 2, 3)}

print("train rows", len(t), "channels", t.handle.nunique(), "nukeit", t.is_nukeit.sum(), "ids unique", t.id.is_unique)
print("nan lr", t.lr.isna().sum(), "min neighbours (competitor)", t[t.is_nukeit == 0].n_neighbours.min())
print("split counts\n", t.groupby(["is_nukeit", "split_time"]).size())
print("shorts rows", len(s), "est dates", s.date_estimated.sum(), "lt14", s.age_lt14.sum())
print("shorts outlier", round(s.is_outlier_2x.mean(), 3), "flop", round(s.is_flop.mean(), 3))
print("key rows", len(k), "anchors", k.is_anchor.astype(int).sum(), "by source", k.source.value_counts().to_dict())
comp = k[k.source == "competitor_long"]
print("weight sum (competitor)", round(comp.weight.astype(float).sum(), 1))
print("quintile counts", comp.lr_q.value_counts().sort_index().to_dict())
anch = set(k[k.is_anchor.astype(int) == 1].item_id)
seen = {}
for i, x in b.items():
    assert anch <= set(x.item_id), "anchor missing"
    for it in x.item_id:
        seen[it] = seen.get(it, 0) + 1
    print("batch", i, len(x), "cols", list(x.columns))
non = [it for it in k.item_id if it not in anch]
assert all(seen[it] == 1 for it in non), "non-anchor not exactly once"
assert all(seen[it] == 3 for it in anch)
print("every non-anchor once, every anchor three times: OK; union", len(seen))
# leak check: no YouTube ids or numbers of views in blind files
ids = set(k.video_id)
for i, x in b.items():
    txt = " ".join(x.title) + " " + " ".join(x.title_ta)
    assert not any(v in txt for v in ids), "id leak"
print("no video id appears in blind titles: OK")

# keyword baseline on the new target (within-channel R2, competitor rows)
C = t[t.is_nukeit == 0].copy()
kw = [c for c in t.columns if c.startswith("kw_")]
for target in ["lr", "lr_chan"]:
    y = C[target] - C.groupby("handle")[target].transform("mean")
    X = C[kw].astype(float)
    X = X - X.groupby(C.handle).transform("mean")
    beta, *_ = np.linalg.lstsq(X.values, y.values, rcond=None)
    r2 = 1 - ((y.values - X.values @ beta) ** 2).sum() / (y.values ** 2).sum()
    print(f"in-sample within-channel R2 of 15 keyword drivers on {target}: {r2:.4f}")
# out of sample on the time split
tr, te = C[C.split_time == "train"], C[C.split_time == "test"]
mu = tr.groupby("handle").lr.mean()
ytr = tr.lr - tr.handle.map(mu)
Xtr = tr[kw].astype(float)
beta, *_ = np.linalg.lstsq(np.c_[np.ones(len(Xtr)), Xtr.values], ytr.values, rcond=None)
yte = te.lr - te.handle.map(mu)
pred = np.c_[np.ones(len(te)), te[kw].astype(float).values] @ beta
r2o = 1 - ((yte - pred) ** 2).sum() / ((yte - yte.mean()) ** 2).sum()
print(f"time-split test R2 of keyword drivers on lr: {r2o:.4f}")
# naive baseline numbers for step 3
print("test: sd lr", round(te.lr.std(), 3), "MAE predicting 0:", round(te.lr.abs().mean(), 3))
print("test outlier rate", round(te.is_outlier_2x.mean(), 3), "flop rate", round(te.is_flop.mean(), 3))
# share of within-channel variance removed by the local median
v_chan = (C.lr_chan - C.groupby("handle").lr_chan.transform("mean")).var()
v_loc = (C.lr - C.groupby("handle").lr.transform("mean")).var()
print("within-channel var lr_chan", round(v_chan, 3), "lr", round(v_loc, 3), "share removed", round(1 - v_loc / v_chan, 3))
print("NukeIt rows:\n", t[t.is_nukeit == 1][["title", "views", "age_days", "lr", "split_time", "age_lt30"]].round(2).to_string())

"""Audit: is the shipped P(2x) table better than the base rate (a) with a channel cluster bootstrap and
(b) forward in time (table built on older business videos, tested on the newest)?"""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

M = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(M / "audit/rerun"))
import train  # noqa: E402

od = pd.read_csv(M / "data/oof_predictions.csv")
B = od[od.group == "business"].reset_index(drop=True)
y, o2, w, ch = B.lr.values, B.is_outlier_2x.values.astype(float), B.weight.values, B.channel.values
p_tab = B.lco_shipped_p2x_business.values
# base-rate competitor, cross-fitted by channel
p_base = np.array([np.average(o2[ch != c], weights=w[ch != c]) for c in ch])
bt = lambda p, idx: np.average((p[idx] - o2[idx]) ** 2, weights=w[idx])
d0 = bt(p_tab, np.arange(len(B))) - bt(p_base, np.arange(len(B)))
rng = np.random.default_rng(3)
chs = np.unique(ch)
ib = {c: np.where(ch == c)[0] for c in chs}
ds = []
for _ in range(4000):
    idx = np.concatenate([ib[c] for c in rng.choice(chs, len(chs))])
    ds.append(bt(p_tab, idx) - bt(p_base, idx))
print(f"business LCO Brier(table) - Brier(base) = {d0:.4f}; channel-bootstrap 95% CI {np.percentile(ds, [2.5, 97.5]).round(4)};"
      f" share of draws where the table is worse: {np.mean(np.array(ds) > 0):.3f}")
print("Brier skill vs base:", round(-d0 / bt(p_base, np.arange(len(B))), 4))

# forward in time: table from older business rows' OOF lr (P), applied to newest business rows
tr = (B.split_time == "train").values
te = ~tr
rows = train.make_table(B.lco_P.values[tr], y[tr], w[tr])
p_fwd = train.table_lookup(rows, B.lco_P.values[te], "p_2x")
base_fwd = np.average(o2[tr], weights=w[tr])
bf = np.average((p_fwd - o2[te]) ** 2, weights=w[te])
bb = np.average((base_fwd - o2[te]) ** 2, weights=w[te])
print(f"\nforward (older -> newest) business: n test {te.sum()}, actual 2x {np.average(o2[te], weights=w[te]):.3f}, "
      f"base from older {base_fwd:.3f}; Brier table {bf:.4f} vs base {bb:.4f}")
hi = p_fwd >= 0.35
print(f"  newest business items the table calls 'big hit' (p >= 0.35): n {hi.sum()}, weighted 2x rate "
      f"{np.average(o2[te][hi], weights=w[te][hi]) if hi.any() else float('nan'):.3f}; others {np.average(o2[te][~hi], weights=w[te][~hi]):.3f}")
print("  table rows (older business):", [(round(r['pred_lr_mean'], 3), round(r['p_2x'], 3), r['n']) for r in rows])

# the top-bin effective sample size
top = B.lco_P.values >= np.percentile(B.lco_P.values, 0)  # placeholder
tb = train.make_table(B.lco_P.values, y, w)
edge = tb[-1]["pred_lr_lo"]
m = B.lco_P.values >= edge - 1e-12
wk = w[m]
print(f"\nbusiness top bin: n {m.sum()}, Kish effective n {wk.sum() ** 2 / (wk ** 2).sum():.1f}, channels {len(np.unique(ch[m]))}, "
      f"items from the 2 biggest channels: {pd.Series(ch[m]).value_counts().head(2).to_dict()}")
print("weight share of top bin by channel:", (pd.Series(wk, index=ch[m]).groupby(level=0).sum() / wk.sum()).round(3).sort_values(ascending=False).head(5).to_dict())
print("2x hits weight share in top bin by channel:",
      (pd.Series(wk * o2[m], index=ch[m]).groupby(level=0).sum() / (wk * o2[m]).sum()).round(3).sort_values(ascending=False).head(5).to_dict())

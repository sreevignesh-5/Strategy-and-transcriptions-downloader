"""Audit round 2: is the shipped 10th to 90th percentile range honest? Cross-fitted (leave one business channel out)
coverage of the 5-bin centred table on business channels, overall and on the newest videos; NukeIt coverage with a
widen factor estimated without the video being checked (leave-one-out)."""
import math
from pathlib import Path

import numpy as np
import pandas as pd

M = Path(__file__).resolve().parents[2]
od = pd.read_csv(M / "data/oof_predictions.csv")
nk = pd.read_csv(M / "data/nukeit_predictions.csv")
b = od[od.group == "business"].reset_index(drop=True)


def wq(x, w, qs):
    o = np.argsort(x, kind="mergesort")
    xs, ws = x[o], w[o]
    cw = (np.cumsum(ws) - 0.5 * ws) / ws.sum()
    return np.interp(qs, cw, xs)


def table(p, y, w, nb=5):
    e = wq(p, w, np.linspace(0, 1, nb + 1))
    rows = []
    for k in range(nb):
        m = (p >= e[k] - 1e-12) & ((p < e[k + 1]) if k < nb - 1 else (p <= e[k + 1] + 1e-12))
        q = wq(y[m], w[m], [0.1, 0.5, 0.9])
        rows.append((float(np.sum(w[m] * p[m]) / np.sum(w[m])), q[0], q[1], q[2]))
    return rows


inside = np.zeros(len(b), bool)
for c in b.channel.unique():
    te = (b.channel == c).values
    rows = table(b.lco_chosen_centred.values[~te], b.lr.values[~te], b.weight.values[~te])
    xs = [r[0] for r in rows]
    lo = np.interp(b.lco_chosen_centred.values[te], xs, [r[1] for r in rows])
    hi = np.interp(b.lco_chosen_centred.values[te], xs, [r[3] for r in rows])
    inside[te] = (b.lr.values[te] >= lo) & (b.lr.values[te] <= hi)
w = b.weight.values
print(f"business, cross-fitted 80% range coverage: {np.sum(w * inside) / w.sum():.3f} (n {len(b)})")
t = (b.split_time == "test").values
print(f"  newest videos only: {np.sum(w[t] * inside[t]) / w[t].sum():.3f} (n {t.sum()})")
# per channel coverage spread
pc = b.assign(inside=inside).groupby("channel").apply(lambda d: np.sum(d.weight * d.inside) / d.weight.sum(), include_groups=False)
print("  per channel coverage min / median / max:", round(pc.min(), 2), round(pc.median(), 2), round(pc.max(), 2))

# NukeIt: leave-one-out widen factor (business residual sd 0.9929 from weights)
rsd_b = 0.9929083157093478
r = nk.lr.values - np.log(nk.mult_mid.values)
cov_loo = 0
for i in range(len(nk)):
    k = max(1.0, float(np.std(np.delete(r, i), ddof=1)) / rsd_b)
    mid = nk.mult_mid.values[i]
    lo = mid * (nk.mult_p10.values[i] / mid) ** k
    hi = mid * (nk.mult_p90.values[i] / mid) ** k
    cov_loo += int(lo <= math.exp(nk.lr.values[i]) <= hi)
print(f"NukeIt 80% range coverage with leave-one-out widen factor: {cov_loo} of {len(nk)}")

"""Audit round 2: channel-bootstrap interval for the 2x-rate gap between items that pass and fail the gates (competitors)."""
from pathlib import Path
import numpy as np, pandas as pd
M = Path(__file__).resolve().parents[2]
od = pd.read_csv(M / "data/oof_predictions.csv")
lm = pd.read_csv(M / "data/labels_merged.csv")
x = od.merge(lm[["item_id", "D2", "D4", "forecast", "policy_or_politics_debate"]], on="item_id")
D2r, D4r = np.round(x.D2), np.round(x.D4)
fit = ((D2r < 2) | (D4r < 2)).values
saf = ((x.forecast >= 0.5) | ((x.policy_or_politics_debate >= 0.5) & (D4r <= 1))).values
rng = np.random.default_rng(5)
for nm, sub in (("all", np.ones(len(x), bool)), ("business", (x.group == "business").values)):
    for gname, g in (("fit", fit), ("safety", saf), ("any", fit | saf)):
        d = x[sub]; gg = g[sub]; w = d.weight.values; o = d.is_outlier_2x.values; ch = d.channel.values
        chs = np.unique(ch); ib = {c: np.where(ch == c)[0] for c in chs}
        def gap(idx):
            p, f = ~gg[idx], gg[idx]
            if p.sum() == 0 or f.sum() == 0: return np.nan
            return np.average(o[idx][p], weights=w[idx][p]) - np.average(o[idx][f], weights=w[idx][f])
        g0 = gap(np.arange(len(d)))
        bs = [gap(np.concatenate([ib[c] for c in rng.choice(chs, len(chs))])) for _ in range(2000)]
        bs = np.array(bs); bs = bs[np.isfinite(bs)]
        print(f"{nm} {gname}: pass n {int((~gg).sum())}, 2x(pass) - 2x(fail) = {g0:+.3f}, 95% {np.percentile(bs, [2.5, 97.5]).round(3)}")

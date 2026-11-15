"""Audit: is the business top-fifth 2x lift a within-channel topic effect or a between-channel artifact?"""
import math
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression

M = Path(__file__).resolve().parent.parent
od = pd.read_csv(M / "data/oof_predictions.csv")
LN2 = math.log(2)


def wq(x, w, q):
    o = np.argsort(x, kind="mergesort")
    xs, ws = x[o], w[o]
    cw = (np.cumsum(ws) - 0.5 * ws) / ws.sum()
    return np.interp(q, cw, xs)


def top_rate(s, lab, w, q=0.8):
    thr = wq(s, w, q)
    m = s >= thr - 1e-12
    return (w[m] * lab[m]).sum() / w[m].sum(), m


B = od[od.group == "business"].copy().reset_index(drop=True)
s, lab, w, ch = B.prior_score.values, B.is_outlier_2x.values.astype(float), B.weight.values, B.channel.values
base = (w * lab).sum() / w.sum()
r, m = top_rate(s, lab, w)
print(f"business: n {len(B)}, base {base:.3f}, top20 rate {r:.3f}, lift {r / base:.2f}, items in top20 {m.sum()}, weight share {w[m].sum() / w.sum():.3f}")

# per-channel profile
g = []
for c in np.unique(ch):
    k = ch == c
    wk = w[k]
    g.append({"channel": c, "n": int(k.sum()), "weight_share": wk.sum() / w.sum(),
              "mean_prior": (wk * s[k]).sum() / wk.sum(), "rate_2x": (wk * lab[k]).sum() / wk.sum(),
              "lr_sd": float(np.sqrt((wk * (B.lr.values[k] - (wk * B.lr.values[k]).sum() / wk.sum()) ** 2).sum() / wk.sum())),
              "n_in_top20": int(m[k].sum()), "weight_in_top20": w[m & k].sum() / w[m].sum(),
              "hits_in_top20_weight": (w[m & k] * lab[m & k]).sum() / (w[m] * lab[m]).sum()})
G = pd.DataFrame(g).sort_values("weight_in_top20", ascending=False)
pd.set_option("display.width", 250)
print(G.round(3).to_string(index=False))
print("channel-level weighted corr(mean prior, 2x rate):",
      round(float(np.corrcoef(G.mean_prior, G.rate_2x)[0, 1]), 3),
      " corr(mean prior, lr sd):", round(float(np.corrcoef(G.mean_prior, G.lr_sd)[0, 1]), 3))

# within-channel versions
cm = pd.Series(s).groupby(ch).transform(lambda x: x.mean()).values
wcm = np.array([(w[ch == c] * s[ch == c]).sum() / w[ch == c].sum() for c in ch])
s_c = s - wcm
r2, m2 = top_rate(s_c, lab, w)
print(f"\nchannel-centred prior: top20 rate {r2:.3f}, lift {r2 / base:.2f}")
# per-channel top 20%
sel = np.zeros(len(B), bool)
for c in np.unique(ch):
    k = np.where(ch == c)[0]
    thr = wq(s[k], w[k], 0.8)
    sel[k[s[k] >= thr - 1e-12]] = True
r3 = (w[sel] * lab[sel]).sum() / w[sel].sum()
rest = (w[~sel] * lab[~sel]).sum() / w[~sel].sum()
print(f"each channel's own top 20%: rate {r3:.3f} (weight share {w[sel].sum() / w.sum():.3f}) vs rest {rest:.3f}; lift {r3 / base:.2f}")


def boot(fn, nb=2000, seed=1):
    rng = np.random.default_rng(seed)
    chs = np.unique(ch)
    idx_by = {c: np.where(ch == c)[0] for c in chs}
    out = []
    for _ in range(nb):
        idx = np.concatenate([idx_by[c] for c in rng.choice(chs, len(chs))])
        out.append(fn(idx))
    out = np.array(out)
    return np.percentile(out, [2.5, 50, 97.5]).round(3)


def lift_pooled(idx):
    rr, _ = top_rate(s[idx], lab[idx], w[idx])
    return rr / ((w[idx] * lab[idx]).sum() / w[idx].sum())


def lift_centred(idx):
    # recentre within the resample (channel means are per channel, unaffected by duplication)
    rr, _ = top_rate(s_c[idx], lab[idx], w[idx])
    return rr / ((w[idx] * lab[idx]).sum() / w[idx].sum())


def lift_own(idx):
    ss = sel[idx]
    return ((w[idx][ss] * lab[idx][ss]).sum() / w[idx][ss].sum()) / ((w[idx] * lab[idx]).sum() / w[idx].sum())


print("cluster bootstrap 2.5/50/97.5 pooled lift:", boot(lift_pooled))
print("cluster bootstrap 2.5/50/97.5 centred lift:", boot(lift_centred))
print("cluster bootstrap 2.5/50/97.5 own-top20 lift:", boot(lift_own))

# leave one channel out
print("\nleave-one-channel-out pooled top20 lift:")
for c in np.unique(ch):
    k = ch != c
    rr, _ = top_rate(s[k], lab[k], w[k])
    print(f"  without {c:32s} lift {rr / ((w[k] * lab[k]).sum() / w[k].sum()):.2f}")

# fixed-effects logistic: 2x ~ prior/10 + channel dummies, weighted
D = pd.get_dummies(pd.Series(ch)).values.astype(float)
X = np.column_stack([s / 10.0, D])
fe = LogisticRegression(C=1e6, fit_intercept=False, max_iter=10000).fit(X, lab, sample_weight=w / w.mean())
X0 = (s / 10.0)[:, None]
po = LogisticRegression(C=1e6, max_iter=10000).fit(X0, lab, sample_weight=w / w.mean())
print(f"\nlogistic slope per 10 prior points: pooled {po.coef_[0][0]:.3f}, with channel fixed effects {fe.coef_[0][0]:.3f}")


def fe_slope(idx):
    chs_i = ch[idx]
    # relabel duplicated channel draws as separate clusters
    Dd = pd.get_dummies(pd.Series(chs_i)).values.astype(float)
    Xi = np.column_stack([s[idx] / 10.0, Dd])
    return LogisticRegression(C=1e6, fit_intercept=False, max_iter=10000).fit(Xi, lab[idx], sample_weight=w[idx] / w[idx].mean()).coef_[0][0]


print("FE slope cluster bootstrap 2.5/50/97.5:", boot(fe_slope, nb=500))
print("pooled slope cluster bootstrap 2.5/50/97.5:",
      boot(lambda idx: LogisticRegression(C=1e6, max_iter=10000).fit((s[idx] / 10.0)[:, None], lab[idx], sample_weight=w[idx] / w[idx].mean()).coef_[0][0], nb=500))

# unweighted check of the business top20
uw = np.ones(len(B))
ru, mu_ = top_rate(s, lab, uw)
print(f"\nunweighted business top20 rate {ru:.3f} vs unweighted base {lab.mean():.3f}")

# same analysis on ALL channels and on the time-split test rows (P is unfitted, so any subset is honest)
for name, sub in (("ALL", od), ("TIME TEST all", od[od.split_time == "test"]), ("TIME TEST business", od[(od.split_time == "test") & (od.group == "business")]),
                  ("TIME TRAIN business", od[(od.split_time == "train") & (od.group == "business")])):
    ss, ll, ww = sub.prior_score.values, sub.is_outlier_2x.values.astype(float), sub.weight.values
    bb = (ww * ll).sum() / ww.sum()
    rr, mm = top_rate(ss, ll, ww)
    print(f"{name}: n {len(sub)} base {bb:.3f} top20 {rr:.3f} lift {rr / bb:.2f}")

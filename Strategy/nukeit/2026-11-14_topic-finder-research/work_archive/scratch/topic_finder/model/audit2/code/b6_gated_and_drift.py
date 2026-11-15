"""Audit round 2: (a) back-test the ranking the skill actually ships (S2 with gate demotion, rank_score) on the
845 competitor items; (b) how often gates fail and how often Medium is reachable; (c) newest-video target drift:
does lr rise with upload order inside the newest 20% (one-sided neighbours), and do the predictions follow upload order?"""
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

M = Path(__file__).resolve().parents[2]
od = pd.read_csv(M / "data/oof_predictions.csv")
lm = pd.read_csv(M / "data/labels_merged.csv")
W = json.load(open(M / "weights_v1.json", encoding="utf-8"))
x = od.merge(lm[["item_id", "D2", "D4", "forecast", "policy_or_politics_debate", "upload_rank", "unclear"]], on="item_id", how="left")
D2r, D4r = np.round(x.D2), np.round(x.D4)
x["fit_fail"] = ((D2r < 2) | (D4r < 2))
x["saf_fail"] = (x.forecast >= 0.5) | ((x.policy_or_politics_debate >= 0.5) & (D4r <= 1))
x["gate_any"] = x.fit_fail | x.saf_fail
w = x.weight.values
bus = (x.group == "business").values


def wmean(a, ww):
    return float(np.sum(a * ww) / np.sum(ww))


print("weighted share failing fit gate: all", round(wmean(x.fit_fail.values, w), 3), "business", round(wmean(x.fit_fail.values[bus], w[bus]), 3))
print("weighted share failing any gate: all", round(wmean(x.gate_any.values, w), 3), "| items passing both gates:", int((~x.gate_any).sum()),
      "of", len(x), "(business", int((~x.gate_any & bus).sum()), ")")
for g in ("fit_fail", "saf_fail", "gate_any"):
    m = x[g].values
    for nm, mm in (("all", np.ones(len(x), bool)), ("business", bus)):
        a, b = m & mm, ~m & mm
        print(f"  {g} {nm}: 2x rate fail {wmean(x.is_outlier_2x.values[a], w[a]):.3f} (n {a.sum()}) pass {wmean(x.is_outlier_2x.values[b], w[b]):.3f} (n {b.sum()})")


def wauc_within(lab, s, ww, ch):
    num = den = 0.0
    for c in np.unique(ch):
        i = np.where(ch == c)[0]
        pos, neg = i[lab[i] == 1], i[lab[i] == 0]
        if len(pos) == 0 or len(neg) == 0:
            continue
        ds = s[pos][:, None] - s[neg][None, :]
        Wt = ww[pos][:, None] * ww[neg][None, :]
        num += float((Wt * np.where(ds > 1e-12, 1, np.where(abs(ds) <= 1e-12, 0.5, 0))).sum())
        den += float(Wt.sum())
    return num / den


def pairs_within(y, s, ww, ch):
    num = den = 0.0
    for c in np.unique(ch):
        i = np.where(ch == c)[0]
        dy = y[i][:, None] - y[i][None, :]
        dp = s[i][:, None] - s[i][None, :]
        Wt = ww[i][:, None] * ww[i][None, :]
        mask = np.triu(np.abs(dy) > 1e-12, 1)
        conc = np.where(dp * dy > 0, 1.0, np.where(np.abs(dp) < 1e-12, 0.5, 0.0))
        num += float((Wt * conc)[mask].sum())
        den += float(Wt[mask].sum())
    return num / den


def boot(fn, args_idx_fn, ch, nb=1000, seed=1):
    rng = np.random.default_rng(seed)
    chs = np.unique(ch)
    ib = {c: np.where(ch == c)[0] for c in chs}
    out = []
    for _ in range(nb):
        pick = rng.choice(chs, len(chs))
        idx = np.concatenate([ib[c] for c in pick])
        # relabel channels so duplicated clusters stay separate
        lab = np.concatenate([np.full(len(ib[c]), j) for j, c in enumerate(pick)])
        out.append(args_idx_fn(idx, lab))
    return np.percentile(out, [2.5, 97.5]).round(3).tolist()


y = x.lr.values
o2 = x.is_outlier_2x.values.astype(float)
ch = x.channel.values
tem = (x.split_time == "test").values
gate = x.gate_any.values.astype(float)
for test, col, mask in (("LCO", "lco_S2", np.ones(len(x), bool)), ("LCO business", "lco_S2", bus),
                        ("LCO-time", "lcotime_S2", tem), ("LCO-time business", "lcotime_S2", tem & bus)):
    s = x[col].values
    sg = s - 10.0 * gate
    pr = x["prior_score"].values
    m = mask
    r = {"n": int(m.sum())}
    for nm, sc in (("S2", s), ("S2_gated", sg), ("P", pr), ("P_gated", pr - 100 * gate)):
        r[nm] = (round(pairs_within(y[m], sc[m], w[m], ch[m]), 3), round(wauc_within(o2[m], sc[m], w[m], ch[m]), 3))
    ci = boot(None, lambda idx, lab: wauc_within(o2[m][idx], (s - 10 * gate)[m][idx], w[m][idx], lab), ch[m], 500)
    ci2 = boot(None, lambda idx, lab: wauc_within(o2[m][idx], (s - 10 * gate)[m][idx], w[m][idx], lab)
               - wauc_within(o2[m][idx], s[m][idx], w[m][idx], lab), ch[m], 500, seed=2)
    print(f"{test}: (pairs, within-channel 2x AUC) {r} | gated S2 2x AUC ci {ci} | gated minus ungated ci {ci2}")

# (c) drift inside the newest 20%: lr vs upload order within channel (all 7,962 rows), and predictions vs upload order
tt = pd.read_csv(M / "data/train_table.csv")
tt = tt[tt.is_nukeit == 0].copy()
tt["rank_from_newest"] = tt.groupby("handle").upload_rank.transform("max") - tt.upload_rank
tt["n_ch"] = tt.groupby("handle").upload_rank.transform("size")
tt["newest20"] = tt.rank_from_newest < (0.2 * tt.n_ch).round()
for g, xx in tt.groupby("group"):
    a = xx[xx.newest20]
    rs = [stats.spearmanr(-v.rank_from_newest, v.lr)[0] for _, v in a.groupby("handle") if len(v) > 5]
    print(f"{g}: newest-20% rows {len(a)}; 2x rate newest-20% {a.is_outlier_2x.mean():.3f} vs rest {xx[~xx.newest20].is_outlier_2x.mean():.3f}; "
          f"newest 10 per channel 2x rate {xx[xx.rank_from_newest < 10].is_outlier_2x.mean():.3f}; "
          f"median within-channel rho(newer, lr) in newest 20% {np.median(rs):+.3f}")
# predictions vs upload order in the test items (within channel)
te = x[tem].copy()
te = te.merge(tt[["id", "rank_from_newest"]].rename(columns={"id": "video_id"}), on="video_id", how="left")
for col in ("lcotime_S2", "time_S2", "prior_score", "lr"):
    rs = [stats.spearmanr(-v.rank_from_newest, v[col])[0] for _, v in te.groupby("channel") if len(v) >= 4 and v[col].nunique() > 1]
    print(f"test items: median within-channel rho(newer, {col}) = {np.nanmedian(rs):+.3f} over {len(rs)} channels")
# partial check: within-channel 2x AUC of S2 on newest items after removing the upload-order component
te["newer"] = -te.rank_from_newest
res = []
for c, v in te.groupby("channel"):
    if len(v) < 3:
        continue
    b = np.polyfit(v.newer, v.lcotime_S2, 1) if v.newer.nunique() > 1 else [0, v.lcotime_S2.mean()]
    res.append(v.assign(s_res=v.lcotime_S2 - np.polyval(b, v.newer)))
te2 = pd.concat(res)
print("LCO-time all, S2 within-channel 2x AUC raw vs upload-order-removed:",
      round(wauc_within(te2.is_outlier_2x.values, te2.lcotime_S2.values, te2.weight.values, te2.channel.values), 3),
      round(wauc_within(te2.is_outlier_2x.values, te2.s_res.values, te2.weight.values, te2.channel.values), 3),
      "| upload order alone:", round(wauc_within(te2.is_outlier_2x.values, te2.newer.values.astype(float), te2.weight.values, te2.channel.values), 3))

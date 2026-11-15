#!/usr/bin/env python
"""NukeIt topic finder, model step 3: train and honestly back-test the topic prediction model.

Run:  python -X utf8 train.py          (paths are relative to this file's folder)

Reads   data/train_table.csv, data/shorts_table.csv, data/blind_key.csv,
        labels/labels_batch_1..3.csv, blind/batch_1..3.csv, ../inputs/*.csv
Writes  weights_v1.json, backtest_results.json, data/labels_merged.csv, data/oof_predictions.csv,
        data/nukeit_predictions.csv, data/anchor_calibration.csv, data/retrain_reference.csv

Version 1.2 (audit 2 fixes, 14 Nov 2026): NukeIt's target excludes the video itself (code/build_tables.py);
S2 stays shipped and P stays the challenger, but the selection text is honest about how close they are, P's
upper tail (the only one that passed the within-channel rule) is recorded and P's score and centred top-fifth
flag go into the prediction log; the low-ceiling path gives Low with a "leans low" note (no longer Medium);
a "retrain" block and data/retrain_reference.csv say exactly how to retrain on NukeIt's logged videos;
business safety-fail rate for the P(2x) cap; Shorts base rates exclude Shorts under 14 days; range coverage
is also measured cross-fitted (business) and leave-one-out (NukeIt widen factor); gate check with intervals.

Version 1.1 (audit fixes, 14 Nov 2026): within-channel tail checks and P(2x) table; a third back-test
(leave-channel-out AND newer videos, which matches how the skill is used); the stage 2 guard also needs
that no clean test significantly favours the stage 1 pick; gates used in confidence, P(2x) and ranking;
baseline = the target's own definition; offsets from anchors and balanced non-anchor batches.

Leakage rules kept in this script:
- no feature uses views: features come only from the blind labels (and, for B1, title regexes);
- NukeIt rows (long and Shorts) are never in any training set of the long model;
- leave-channel-out: a channel's items (anchors included) are never in the folds that train for it;
- every hyperparameter (ridge alpha, logistic C, blend factor, ridge-to-prior lambda) is chosen by
  an inner grouped cross-validation that sees only the outer training rows;
- batch offsets are estimated from labels only (anchors and non-anchor batch means; no outcomes);
- a channel's "typical topic" centre uses its own predicted scores only, never its views.
Seeded (20261114): a rerun gives identical files (the run time goes to the log, not the JSON).
"""
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression, Ridge
from sklearn.model_selection import GroupKFold

SEED = 20261114
ROOT = Path(__file__).resolve().parent
TF = ROOT.parent
T0 = time.time()

DRV = [f"D{i}" for i in range(1, 13)]
FLAGS = ["tips_or_warning_list", "forecast", "policy_or_politics_debate", "news_peg",
         "pity_or_sadness", "fits_in_60_seconds"]
W_LONG = [11, 12, 9, 14, 12, 8, 6, 6, 5, 9, 3, 5]
W_SHORT = [15, 12, 8, 8, 12, 12, 8, 10, 4, 5, 4, 2]
PENALTY = 5.0
LN2 = math.log(2.0)
PILLARS = ["P1", "P2", "P3", "P4", "none"]
ROUTES = ["R1", "R2", "R3", "none"]
VEINS = ["fmcg_food_retail", "rise_fall", "autos", "local_business_earnings", "tech_startups", "x_vs_y",
         "money_systems", "politics_policy", "history_geopolitics", "cinema_celebrity", "sports",
         "crime_scam", "other"]
VEIN_MIN = 25          # vein levels with fewer labelled competitor items are merged into "other"
ALPHAS = [1, 3, 10, 30, 100, 300, 1000, 3000, 10000]
CS = [0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1.0]
BLEND = [round(0.1 * i, 1) for i in range(11)]
LAMS = [1, 3, 10, 30, 100, 300, 1000, 3000, 10000]
NBOOT = 2000
INNER_K = 5
BATCH_P = 0.05         # correct a labeller offset only if the Friedman test on the anchors gives p < this

PLAIN = {
    "D1": "a clear curiosity question", "D2": "it touches viewers' own life", "D3": "viewers' own money at stake",
    "D4": "a hidden money system (who profits)", "D5": "a mass passion or familiar object",
    "D6": "a surprise flip", "D7": "a strong feeling (awe, anger, worry)", "D8": "a fact people love to share",
    "D9": "Tamil or Indian pride", "D10": "real people and conflict", "D11": "practical use",
    "D12": "staying power", "tips_or_warning_list": "a tips or warning list",
    "forecast": "a forecast that will be settled soon", "policy_or_politics_debate": "a policy or politics debate",
    "news_peg": "tied to one dated news event", "pity_or_sadness": "pity or sadness as the main feeling",
    "fits_in_60_seconds": "the answer fits in 60 seconds", "unclear": "the idea is unclear",
    "gate_fit_fail": "fails the fit gate (D2 or D4 under 2)", "gate_safety_fail": "fails the safety gate",
    "gate_format_short": "the format gate says Short",
}


def log(*a):
    print(f"[{time.time() - T0:6.1f}s]", *a, flush=True)


# ----------------------------------------------------------------------------- weighted helpers
def wmean(x, w):
    return float(np.sum(w * x) / np.sum(w))


def wquantile(x, w, qs):
    o = np.argsort(x, kind="mergesort")
    xs, ws = x[o], w[o]
    cw = (np.cumsum(ws) - 0.5 * ws) / ws.sum()
    return np.interp(qs, cw, xs)


def wrank(x, w):
    u, inv = np.unique(x, return_inverse=True)
    wg = np.bincount(inv, weights=w, minlength=len(u))
    mid = np.cumsum(wg) - wg / 2.0
    return mid[inv]


def wpearson(a, b, w):
    w = w / w.sum()
    ma, mb = (w * a).sum(), (w * b).sum()
    va, vb = (w * (a - ma) ** 2).sum(), (w * (b - mb) ** 2).sum()
    if va <= 1e-15 or vb <= 1e-15:
        return float("nan")
    return float((w * (a - ma) * (b - mb)).sum() / math.sqrt(va * vb))


def wspearman(y, p, w):
    return wpearson(wrank(y, w), wrank(p, w), w)


def wr2(y, p, w):
    ym = wmean(y, w)
    return float(1.0 - np.sum(w * (y - p) ** 2) / np.sum(w * (y - ym) ** 2))


def wauc(lab, s, w):
    lab = lab.astype(bool)
    u, inv = np.unique(s, return_inverse=True)
    wp = np.bincount(inv, weights=w * lab, minlength=len(u))
    wn = np.bincount(inv, weights=w * (~lab), minlength=len(u))
    den = wp.sum() * wn.sum()
    if den <= 0:
        return float("nan")
    below = np.cumsum(wn) - wn
    return float((wp * (below + 0.5 * wn)).sum() / den)


def wbrier(lab, p, w):
    return wmean((p - lab) ** 2, w)


def wlogloss(lab, p, w):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return -wmean(lab * np.log(p) + (1 - lab) * np.log(1 - p), w)


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


def logit(p):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def top_rate(score, lab, w, q=0.9):
    thr = wquantile(score, w, [q])[0]
    m = score >= thr - 1e-12
    if w[m].sum() <= 0:
        return float("nan")
    return wmean(lab[m], w[m])


def concord_parts(y, p, w, ch, gap):
    """Within-channel pairs: weight w_i*w_j; correct if the predicted order matches the real order."""
    out = {}
    for c in np.unique(ch):
        i = np.where(ch == c)[0]
        yy, pp, ww = y[i], p[i], w[i]
        dy = yy[:, None] - yy[None, :]
        dp = pp[:, None] - pp[None, :]
        W = ww[:, None] * ww[None, :]
        if gap > 0:
            mask = np.triu(np.abs(dy) >= gap, 1)
        else:
            mask = np.triu(np.abs(dy) > 1e-12, 1)
        conc = np.where(dp * dy > 0, 1.0, np.where(np.abs(dp) < 1e-12, 0.5, 0.0))
        out[c] = (float((W * conc)[mask].sum()), float(W[mask].sum()))
    return out


def auc_parts(lab, s, w, ch):
    """Within-channel AUC: (hit, non-hit) pairs from the same channel only; immune to fold intercepts."""
    out = {}
    for c in np.unique(ch):
        i = np.where(ch == c)[0]
        pos, neg = i[lab[i] == 1], i[lab[i] == 0]
        if len(pos) == 0 or len(neg) == 0:
            out[c] = (0.0, 0.0)
            continue
        ds = s[pos][:, None] - s[neg][None, :]
        W = w[pos][:, None] * w[neg][None, :]
        conc = np.where(ds > 1e-12, 1.0, np.where(np.abs(ds) <= 1e-12, 0.5, 0.0))
        out[c] = (float((W * conc).sum()), float(W.sum()))
    return out


def concord_from_parts(parts, chans):
    num = sum(parts[c][0] for c in chans)
    den = sum(parts[c][1] for c in chans)
    return num / den if den > 0 else float("nan")


def icc(mat):
    n, k = mat.shape
    gm = mat.mean()
    msr = k * ((mat.mean(1) - gm) ** 2).sum() / (n - 1)
    msc = n * ((mat.mean(0) - gm) ** 2).sum() / (k - 1)
    sse = ((mat - mat.mean(1, keepdims=True) - mat.mean(0, keepdims=True) + gm) ** 2).sum()
    mse = sse / ((n - 1) * (k - 1))
    icc21 = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    icc31 = (msr - mse) / (msr + (k - 1) * mse)
    icc2k = (msr - mse) / (msr + (msc - mse) / n)
    return float(icc21), float(icc31), float(icc2k)


def fleiss_kappa(mat):
    cats = sorted(set(mat.ravel().tolist()))
    n, k = mat.shape
    counts = np.array([[(row == c).sum() for c in cats] for row in mat], dtype=float)
    pj = counts.sum(0) / (n * k)
    Pi = ((counts ** 2).sum(1) - k) / (k * (k - 1))
    Pe = (pj ** 2).sum()
    return float((Pi.mean() - Pe) / (1 - Pe)) if Pe < 1 else float("nan")


def pav(y, w):
    """Weighted pool-adjacent-violators for an increasing fit."""
    blocks = [[float(y[i]), float(w[i]), 1] for i in range(len(y))]
    i = 0
    while i < len(blocks) - 1:
        if blocks[i][0] > blocks[i + 1][0] + 1e-15:
            v = (blocks[i][0] * blocks[i][1] + blocks[i + 1][0] * blocks[i + 1][1]) / (blocks[i][1] + blocks[i + 1][1])
            blocks[i] = [v, blocks[i][1] + blocks[i + 1][1], blocks[i][2] + blocks[i + 1][2]]
            del blocks[i + 1]
            i = max(i - 1, 0)
        else:
            i += 1
    out = []
    for v, _, c in blocks:
        out += [v] * c
    return np.array(out)


def r6(x, nd=6):
    if isinstance(x, (float, np.floating)):
        if not np.isfinite(x):
            return None
        return float(x) if nd is None else round(float(x), nd)
    return x


def jsonable(o, nd=6):
    """JSON-safe copy; nd=None keeps full float precision (used for weights_v1.json)."""
    if isinstance(o, dict):
        return {str(k): jsonable(v, nd) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v, nd) for v in o]
    if isinstance(o, np.ndarray):
        return [jsonable(v, nd) for v in o.tolist()]
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (float, np.floating)):
        return r6(float(o), nd)
    return o


# ----------------------------------------------------------------------------- 1. labels
def load_labels():
    frames = []
    for b in (1, 2, 3):
        d = pd.read_csv(ROOT / f"labels/labels_batch_{b}.csv", keep_default_na=False, dtype={"item_id": str})
        blind = pd.read_csv(ROOT / f"blind/batch_{b}.csv", keep_default_na=False, dtype=str)
        assert len(d) == len(blind) == d.item_id.nunique(), f"batch {b}: row count or duplicates"
        assert set(d.item_id) == set(blind.item_id), f"batch {b}: item ids differ from the blind batch"
        for c in DRV:
            d[c] = d[c].astype(int)
            assert d[c].isin([0, 1, 2, 3]).all(), (b, c)
        for c in FLAGS + ["unclear"]:
            d[c] = d[c].astype(int)
            assert d[c].isin([0, 1]).all(), (b, c)
        assert d.pillar.isin(PILLARS).all() and d.route.isin(ROUTES).all() and d.vein.isin(VEINS).all(), b
        d["lab"] = b
        frames.append(d)
    return pd.concat(frames, ignore_index=True)


def prior_long(df):
    return sum(df[d] * w for d, w in zip(DRV, W_LONG)) / 3.0 - PENALTY * df["tips_or_warning_list"]


def prior_short(df):
    return sum(df[d] * w for d, w in zip(DRV, W_SHORT)) / 3.0 - PENALTY * df["tips_or_warning_list"]


def label_agreement(L, key):
    A = L[L.item_id.isin(key.loc[key.is_anchor == 1, "item_id"])].copy()
    res = {"n_anchor_items": int(A.item_id.nunique()), "n_anchor_rows": int(len(A)), "drivers": {}, "tags": {}}
    A["prior_long"] = prior_long(A)
    A["prior_short"] = prior_short(A)
    offsets = {}
    NA = L[~L.item_id.isin(A.item_id)]
    na_means = NA.groupby("lab")[DRV].mean()
    na_sd = NA.groupby("lab")[DRV].std(ddof=1)
    na_n = NA.groupby("lab").size()
    for c in DRV + ["prior_long", "prior_short"]:
        p = A.pivot(index="item_id", columns="lab", values=c).values.astype(float)
        i21, i31, i2k = icc(p)
        sp = [stats.spearmanr(p[:, i], p[:, j])[0] for i, j in [(0, 1), (0, 2), (1, 2)]]
        means = p.mean(0)
        row = {"icc_2_1_single": i21, "icc_3_1_single": i31, "icc_2_k_mean_of_3": i2k,
               "mean_pairwise_spearman": float(np.mean(sp)), "labeller_means_on_anchors": means.tolist()}
        if c in DRV:
            # v1.1 (audit fix): two estimates of each labeller's offset, both from labels only (no outcomes).
            # (a) anchors: the same 45 items scored by all 3 labellers (paired);
            # (b) non-anchors: each batch is a balanced sample (dealt stratified by source, lr quintile and channel),
            #     about 7 times larger, so a batch mean minus the mean of the 3 batch means estimates the offset.
            # Correct the driver if either test gives p < BATCH_P; the offset is the precision-weighted mean of (a) and (b).
            fr = stats.friedmanchisquare(*p.T).pvalue if np.ptp(p) > 0 else 1.0
            off_a = means - means.mean()
            dev = p - p.mean(1, keepdims=True)
            se_a = np.maximum(dev.std(0, ddof=1) / math.sqrt(len(p)), 0.01)
            nam = na_means[c].values
            off_n = nam - nam.mean()
            v = (na_sd[c].values ** 2) / na_n.values
            se_n = np.sqrt(np.array([v[k] * (2 / 3) ** 2 + sum(v[j] for j in range(3) if j != k) / 9 for k in range(3)]))
            kw = float(stats.kruskal(*[NA[NA.lab == b][c] for b in (1, 2, 3)]).pvalue)
            wa, wb = 1 / se_a ** 2, 1 / se_n ** 2
            comb = (off_a * wa + off_n * wb) / (wa + wb)
            comb = comb - comb.mean()
            row.update({"friedman_p": float(fr), "offset_by_labeller_anchors": off_a.tolist(), "se_anchors": se_a.tolist(),
                        "nonanchor_batch_means": nam.tolist(), "offset_by_labeller_nonanchors": off_n.tolist(),
                        "se_nonanchors": se_n.tolist(), "kruskal_p_nonanchors": kw,
                        "offset_combined": comb.tolist()})
            row["nonanchor_offset_same_sign_for_largest"] = bool(
                np.sign(off_a[np.argmax(np.abs(off_a))]) == np.sign(off_n[np.argmax(np.abs(off_a))]))
            corrected = (fr < BATCH_P) or (kw < BATCH_P)
            row["corrected"] = bool(corrected)
            if corrected:
                for k, lab in enumerate((1, 2, 3)):
                    offsets[(lab, c)] = float(comb[k])
        res["drivers"][c] = row
    res["offset_rule"] = ("correct a driver if the Friedman test on the 45 anchors or the Kruskal-Wallis test on the "
                          "non-anchor batches gives p < 0.05; offset = precision-weighted mean of the anchor estimate and "
                          "the non-anchor batch-mean estimate, centred so the 3 offsets add to 0 (labels only, no outcomes)")
    for c in ["pillar", "route", "vein"] + FLAGS + ["unclear"]:
        p = A.pivot(index="item_id", columns="lab", values=c).values
        res["tags"][c] = {"all_three_agree": float((pd.DataFrame(p).nunique(axis=1) == 1).mean()),
                          "fleiss_kappa": fleiss_kappa(p.astype(str))}
    return res, offsets


def build_items(L, offsets):
    Lc = L.copy()
    for c in DRV:
        Lc[c] = Lc[c].astype(float)
    for (lab, c), off in offsets.items():
        Lc.loc[Lc.lab == lab, c] -= off
    oh = []
    for c, levels in (("pillar", PILLARS), ("route", ROUTES), ("vein", VEINS)):
        for lv in levels:
            Lc[f"{c}_{lv}"] = (Lc[c] == lv).astype(float)
            oh.append(f"{c}_{lv}")
    num = DRV + FLAGS + ["unclear"] + oh
    agg = Lc.groupby("item_id")[num].mean()
    agg["n_labels"] = Lc.groupby("item_id").size()
    for c in ("pillar", "route", "vein"):
        agg[f"{c}_mode"] = Lc.groupby("item_id")[c].agg(lambda s: s.value_counts().index[0])
    agg["note"] = Lc.sort_values("lab").groupby("item_id")["note"].first()
    return agg.reset_index()


# ----------------------------------------------------------------------------- 2. features
def make_features(items, vein_keep):
    F = pd.DataFrame(index=items.index)
    for d in DRV:
        F[d] = items[d].astype(float)
    for f in FLAGS + ["unclear"]:
        F[f] = items[f].astype(float)
    for p in ["P1", "P2", "P3", "P4"]:
        F[f"pillar_{p}"] = items[f"pillar_{p}"]
    for r in ["R1", "R2", "R3"]:
        F[f"route_{r}"] = items[f"route_{r}"]
    for v in vein_keep:
        F[f"vein_{v}"] = items[f"vein_{v}"]
    D2r, D4r = np.round(items.D2), np.round(items.D4)
    F["gate_fit_fail"] = ((D2r < 2) | (D4r < 2)).astype(float)
    F["gate_safety_fail"] = ((items.forecast >= 0.5) | ((items.policy_or_politics_debate >= 0.5) & (D4r <= 1))).astype(float)
    F["gate_format_short"] = ((D4r <= 1) | (items.fits_in_60_seconds >= 0.5)).astype(float)
    return F


def prior_vector(feats, weights):
    v = np.zeros(len(feats))
    for d, w in zip(DRV, weights):
        v[feats.index(d)] = w / 3.0
    v[feats.index("tips_or_warning_list")] = -PENALTY
    return v


# ----------------------------------------------------------------------------- 3. models
def wstats(X, w):
    mu = (w[:, None] * X).sum(0) / w.sum()
    sd = np.sqrt((w[:, None] * (X - mu) ** 2).sum(0) / w.sum())
    sd[sd < 1e-9] = 1.0
    return mu, sd


def wls_1d(x, y, w, nonneg=True):
    xm, ym = wmean(x, w), wmean(y, w)
    vx = np.sum(w * (x - xm) ** 2)
    b = np.sum(w * (x - xm) * (y - ym)) / vx if vx > 0 else 0.0
    if nonneg and b < 0:
        b = 0.0
    return ym - b * xm, b


def logit_1d(x, lab, w, sign):
    """Logistic on one score; the slope sign is fixed by theory (+1 for 2x, -1 for flop), else flat."""
    base = wmean(lab, w)
    if np.ptp(x) == 0 or base in (0, 1):
        return float(logit(np.array([base]))[0]), 0.0
    mu, sd = wmean(x, w), math.sqrt(wmean((x - wmean(x, w)) ** 2, w))
    m = LogisticRegression(C=1e6, max_iter=5000).fit(((x - mu) / sd)[:, None], lab, sample_weight=w)
    d = m.coef_[0][0] / sd
    c = m.intercept_[0] - m.coef_[0][0] * mu / sd
    if np.sign(d) != sign and d != 0:
        return float(logit(np.array([base]))[0]), 0.0
    return float(c), float(d)


def ridge_to_prior(Xs, y, w, lam, beta0):
    wn = w / w.mean()
    mx = (wn[:, None] * Xs).sum(0) / wn.sum()
    my = (wn * y).sum() / wn.sum()
    Xc, yc = Xs - mx, y - my
    A = Xc.T @ (wn[:, None] * Xc) + lam * np.eye(Xs.shape[1])
    beta = np.linalg.solve(A, Xc.T @ (wn * yc) + lam * beta0)
    return my - mx @ beta, beta


class Bundle:
    pass


def fit_bundle(X, y, o2, of, w, wprior, hp, gbm=False):
    """Fit every model on one training set with the given hyperparameters. Returns raw-scale coefficients."""
    b = Bundle()
    wn = w / w.mean()
    mu, sd = wstats(X, wn)
    Xs = (X - mu) / sd
    b.mu, b.sd = mu, sd
    r = Ridge(alpha=hp["alpha"]).fit(Xs, y, sample_weight=wn)
    b.ridge = r
    b.L_coef = r.coef_ / sd
    b.L_int = float(r.intercept_ - np.sum(r.coef_ * mu / sd))
    P = X @ wprior
    b.P_a, b.P_b = wls_1d(P, y, wn, nonneg=True)
    lin = LinearRegression().fit(P[:, None], y, sample_weight=wn)   # same numbers through sklearn when the slope is >= 0
    if lin.coef_[0] >= 0:
        assert abs(lin.coef_[0] - b.P_b) < 1e-8 and abs(lin.intercept_ - b.P_a) < 1e-8
    b.Plin = lin if lin.coef_[0] >= 0 else None
    b.S_coef = hp["blend"] * b.L_coef + (1 - hp["blend"]) * b.P_b * wprior
    b.S_int = hp["blend"] * b.L_int + (1 - hp["blend"]) * b.P_a
    # S2 = ridge pulled toward the scaled prior. Fitted through sklearn on the shifted target
    # (y - Xs.beta0) so the shipped numbers are sklearn's; checked against the closed form.
    beta0_std = b.P_b * wprior * sd
    r2m = Ridge(alpha=hp["lam"]).fit(Xs, y - Xs @ beta0_std, sample_weight=wn)
    beta = r2m.coef_ + beta0_std
    c0_chk, beta_chk = ridge_to_prior(Xs, y, wn, hp["lam"], beta0_std)
    assert np.allclose(beta, beta_chk, atol=1e-6) and abs(r2m.intercept_ - c0_chk) < 1e-6
    b.ridge2, b.beta0_std = r2m, beta0_std
    b.S2_coef = beta / sd
    b.S2_int = float(r2m.intercept_ - np.sum(beta * mu / sd))
    b.lg = {}
    b.lgm = {}
    for tgt, lab, C, bl, sign in (("2x", o2, hp["C2"], hp["blend2"], 1), ("flop", of, hp["Cf"], hp["blendf"], -1)):
        m = LogisticRegression(C=C, max_iter=5000).fit(Xs, lab, sample_weight=wn)
        Lc, Li = m.coef_[0] / sd, float(m.intercept_[0] - np.sum(m.coef_[0] * mu / sd))
        pc, pd_ = logit_1d(P, lab, wn, sign)
        b.lgm[tgt] = (m, bl, pc, pd_)
        b.lg[tgt] = {"L": (Li, Lc), "P": (pc, pd_ * wprior), "S": (bl * Li + (1 - bl) * pc, bl * Lc + (1 - bl) * pd_ * wprior)}
    if gbm:
        g = HistGradientBoostingRegressor(max_iter=150, learning_rate=0.05, max_depth=3, min_samples_leaf=25,
                                          l2_regularization=1.0, random_state=SEED)
        b.gbm = g.fit(X, y, sample_weight=wn)
    else:
        b.gbm = None
    b.wprior = wprior
    b.hp = hp
    return b


def predict_bundle(b, X):
    P = X @ b.wprior
    out = {
        "P": {"lr": b.P_a + b.P_b * P, "rank": P},
        "L": {"lr": b.L_int + X @ b.L_coef},
        "S": {"lr": b.S_int + X @ b.S_coef},
        "S2": {"lr": b.S2_int + X @ b.S2_coef},
    }
    for k in ("P", "L", "S"):
        out[k]["p2x"] = sigmoid(b.lg["2x"][k][0] + X @ b.lg["2x"][k][1])
        out[k]["pflop"] = sigmoid(b.lg["flop"][k][0] + X @ b.lg["flop"][k][1])
    if b.gbm is not None:
        out["G"] = {"lr": b.gbm.predict(X)}
    return out


def choose_hp(X, y, o2, of, w, groups, wprior):
    """Inner grouped CV on the outer training rows only."""
    wn = w / w.mean()
    gkf = GroupKFold(n_splits=min(INNER_K, len(np.unique(groups))))
    n = len(y)
    R = np.zeros((len(ALPHAS), n))
    S2 = np.zeros((len(LAMS), n))
    PL = np.zeros(n)
    LG = {"2x": np.zeros((len(CS), n)), "flop": np.zeros((len(CS), n))}
    PG = {"2x": np.zeros(n), "flop": np.zeros(n)}
    for itr, iva in gkf.split(X, y, groups):
        mu, sd = wstats(X[itr], wn[itr])
        Xs_tr, Xs_va = (X[itr] - mu) / sd, (X[iva] - mu) / sd
        for k, a in enumerate(ALPHAS):
            R[k, iva] = Ridge(alpha=a).fit(Xs_tr, y[itr], sample_weight=wn[itr]).predict(Xs_va)
        P_tr, P_va = X[itr] @ wprior, X[iva] @ wprior
        a0, b0 = wls_1d(P_tr, y[itr], wn[itr])
        PL[iva] = a0 + b0 * P_va
        for k, lam in enumerate(LAMS):
            c0, beta = ridge_to_prior(Xs_tr, y[itr], wn[itr], lam, b0 * wprior * sd)
            S2[k, iva] = c0 + Xs_va @ beta
        for tgt, lab, sign in (("2x", o2, 1), ("flop", of, -1)):
            for k, C in enumerate(CS):
                m = LogisticRegression(C=C, max_iter=5000).fit(Xs_tr, lab[itr], sample_weight=wn[itr])
                LG[tgt][k, iva] = m.decision_function(Xs_va)
            pc, pd_ = logit_1d(P_tr, lab[itr], wn[itr], sign)
            PG[tgt][iva] = pc + pd_ * P_va
    mse = lambda p: float(np.sum(wn * (y - p) ** 2) / wn.sum())
    ka = int(np.argmin([mse(R[k]) for k in range(len(ALPHAS))]))
    kl = int(np.argmin([mse(S2[k]) for k in range(len(LAMS))]))
    blend = BLEND[int(np.argmin([mse(a * R[ka] + (1 - a) * PL) for a in BLEND]))]
    hp = {"alpha": ALPHAS[ka], "lam": LAMS[kl], "blend": blend,
          "inner_mse": {"L": mse(R[ka]), "P": mse(PL), "S": mse(blend * R[ka] + (1 - blend) * PL), "S2": mse(S2[kl]),
                        "B0": mse(np.zeros(n))}}
    for tgt, lab, key_c, key_b in (("2x", o2, "C2", "blend2"), ("flop", of, "Cf", "blendf")):
        kc = int(np.argmin([wlogloss(lab, sigmoid(LG[tgt][k]), wn) for k in range(len(CS))]))
        hp[key_c] = CS[kc]
        hp[key_b] = BLEND[int(np.argmin([wlogloss(lab, sigmoid(a * LG[tgt][kc] + (1 - a) * PG[tgt]), wn) for a in BLEND]))]
    return hp


def fit_b1(K, y, groups):
    """Keyword baseline: ridge on the 15 keyword drivers, alpha by inner grouped CV, unweighted (population rows)."""
    gkf = GroupKFold(n_splits=min(INNER_K, len(np.unique(groups))))
    errs = np.zeros(len(ALPHAS))
    for itr, iva in gkf.split(K, y, groups):
        for k, a in enumerate(ALPHAS):
            p = Ridge(alpha=a).fit(K[itr], y[itr]).predict(K[iva])
            errs[k] += np.sum((y[iva] - p) ** 2)
    a = ALPHAS[int(np.argmin(errs))]
    return Ridge(alpha=a).fit(K, y), a


# ----------------------------------------------------------------------------- 4. metrics
def point_metrics(y, o2, of, w, ch, pr):
    lr = pr["lr"]
    rank = pr.get("rank", lr)
    m = {"spearman": wspearman(y, rank, w), "r2": wr2(y, lr, w), "mae": wmean(np.abs(y - lr), w),
         "auc_2x_from_score": wauc(o2, rank, w), "auc_flop_from_score": wauc(of, -rank, w),
         "pair_concordance": concord_from_parts(concord_parts(y, rank, w, ch, 0), np.unique(ch)),
         "pair_concordance_clear_2x_gap": concord_from_parts(concord_parts(y, rank, w, ch, LN2), np.unique(ch)),
         "top10pct_2x_rate": top_rate(rank, o2, w), "bottom10pct_flop_rate": top_rate(-rank, of, w),
         "within_channel_auc_2x": concord_from_parts(auc_parts(o2, rank, w, ch), np.unique(ch)),
         "within_channel_auc_flop": concord_from_parts(auc_parts(of, -rank, w, ch), np.unique(ch))}
    if "p2x" in pr:
        m.update({"auc_2x_prob": wauc(o2, pr["p2x"], w), "auc_flop_prob": wauc(of, pr["pflop"], w),
                  "brier_2x": wbrier(o2, pr["p2x"], w), "brier_flop": wbrier(of, pr["pflop"], w),
                  "top10pct_2x_rate_by_prob": top_rate(pr["p2x"], o2, w),
                  "bottom10pct_flop_rate_by_prob": top_rate(pr["pflop"], of, w)})
    if np.ptp(rank) == 0:
        m["spearman"] = float("nan")
    return m


BOOT_KEYS = ["spearman", "r2", "auc_2x_from_score", "auc_flop_from_score", "pair_concordance",
             "pair_concordance_clear_2x_gap", "top10pct_2x_rate", "bottom10pct_flop_rate",
             "within_channel_auc_2x", "within_channel_auc_flop"]


def boot_metrics(y, o2, of, w, ch, preds, cluster=True, ref_models=("B1", "P"), nboot=NBOOT, seed=SEED):
    """Cluster bootstrap (by channel) of the main metrics; also paired differences vs reference models."""
    rng = np.random.default_rng(seed)
    chans = np.unique(ch)
    idx_by = {c: np.where(ch == c)[0] for c in chans}
    parts = {}
    for mname, pr in preds.items():
        rank = pr.get("rank", pr["lr"])
        parts[mname] = (concord_parts(y, rank, w, ch, 0), concord_parts(y, rank, w, ch, LN2),
                        auc_parts(o2, rank, w, ch), auc_parts(of, -rank, w, ch))
    draws = {m: {k: [] for k in BOOT_KEYS} for m in preds}
    for _ in range(nboot):
        if cluster:
            pick = rng.choice(chans, size=len(chans), replace=True)
            idx = np.concatenate([idx_by[c] for c in pick])
        else:
            idx = rng.integers(0, len(y), len(y))
            pick = None
        yy, oo2, oof, ww = y[idx], o2[idx], of[idx], w[idx]
        for mname, pr in preds.items():
            rank = pr.get("rank", pr["lr"])[idx]
            lr = pr["lr"][idx]
            d = draws[mname]
            d["spearman"].append(wspearman(yy, rank, ww) if np.ptp(rank) > 0 else np.nan)
            d["r2"].append(wr2(yy, lr, ww))
            d["auc_2x_from_score"].append(wauc(oo2, rank, ww))
            d["auc_flop_from_score"].append(wauc(oof, -rank, ww))
            if cluster:
                d["pair_concordance"].append(concord_from_parts(parts[mname][0], pick))
                d["pair_concordance_clear_2x_gap"].append(concord_from_parts(parts[mname][1], pick))
                d["within_channel_auc_2x"].append(concord_from_parts(parts[mname][2], pick))
                d["within_channel_auc_flop"].append(concord_from_parts(parts[mname][3], pick))
            else:
                for k_ in ("pair_concordance", "pair_concordance_clear_2x_gap", "within_channel_auc_2x", "within_channel_auc_flop"):
                    d[k_].append(np.nan)
            d["top10pct_2x_rate"].append(top_rate(rank, oo2, ww))
            d["bottom10pct_flop_rate"].append(top_rate(-rank, oof, ww))
    ci = {}
    for mname in preds:
        ci[mname] = {}
        for k in BOOT_KEYS:
            a = np.array(draws[mname][k], dtype=float)
            a = a[np.isfinite(a)]
            ci[mname][k] = [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))] if len(a) > 50 else None
        for ref in ref_models:
            if ref in preds and ref != mname:
                for k in ("spearman", "pair_concordance", "auc_2x_from_score", "r2", "within_channel_auc_2x"):
                    a = np.array(draws[mname][k], dtype=float) - np.array(draws[ref][k], dtype=float)
                    a = a[np.isfinite(a)]
                    if len(a) > 50:
                        ci[mname][f"diff_vs_{ref}_{k}"] = [float(np.mean(a)), float(np.percentile(a, 2.5)),
                                                           float(np.percentile(a, 97.5))]
    return ci


def calib_bins(p, lab, w, nb=5):
    edges = wquantile(p, w, np.linspace(0, 1, nb + 1))
    out = []
    for k in range(nb):
        m = (p >= edges[k] - 1e-12) & ((p < edges[k + 1]) if k < nb - 1 else (p <= edges[k + 1] + 1e-12))
        if m.sum() == 0:
            continue
        ww = w[m]
        rate = wmean(lab[m], ww)
        neff = ww.sum() ** 2 / np.sum(ww ** 2)
        se = math.sqrt(max(rate * (1 - rate), 1e-9) / neff)
        out.append({"bin": k + 1, "n": int(m.sum()), "pred_mean": wmean(p[m], ww), "actual_rate": rate,
                    "actual_95ci": [max(0.0, rate - 1.96 * se), min(1.0, rate + 1.96 * se)]})
    return out


def make_table(pred_lr, y, w, nb=5):
    """Calibration table: predicted lr bin -> P(2x), P(flop), 10/50/90th percentile multiples (PAV-monotone rates)."""
    edges = wquantile(pred_lr, w, np.linspace(0, 1, nb + 1))
    rows = []
    for k in range(nb):
        m = (pred_lr >= edges[k] - 1e-12) & ((pred_lr < edges[k + 1]) if k < nb - 1 else (pred_lr <= edges[k + 1] + 1e-12))
        ww = w[m]
        q = wquantile(y[m], ww, [0.1, 0.5, 0.9])
        rows.append({"pred_lr_lo": float(edges[k]), "pred_lr_hi": float(edges[k + 1]),
                     "pred_lr_mean": wmean(pred_lr[m], ww), "n": int(m.sum()), "weight": float(ww.sum()),
                     "kish_n": float(ww.sum() ** 2 / np.sum(ww ** 2)),
                     "p_2x_raw": wmean((y[m] >= LN2 - 1e-12).astype(float), ww),
                     "p_flop_raw": wmean((y[m] <= -LN2 + 1e-12).astype(float), ww),
                     "mult_p10": float(np.exp(q[0])), "mult_p50": float(np.exp(q[1])), "mult_p90": float(np.exp(q[2]))})
    wts = np.array([r["weight"] for r in rows])
    p2 = pav(np.array([r["p_2x_raw"] for r in rows]), wts)
    pf = -pav(-np.array([r["p_flop_raw"] for r in rows]), wts)
    mid = pav(np.log(np.array([r["mult_p50"] for r in rows])), wts)   # v1.1: monotone middle multiple
    for r, a, b, c in zip(rows, p2, pf, mid):
        r["p_2x"], r["p_flop"], r["mult_mid"] = float(a), float(b), float(np.exp(c))
    return rows


def table_lookup(rows, lr, key):
    xs = [r["pred_lr_mean"] for r in rows]
    ys = [r[key] for r in rows]
    return np.interp(lr, xs, ys)


def logit_shift(p, lab, w):
    """Shift on the logit scale so the weighted mean probability equals the weighted base rate."""
    target = wmean(lab, w)
    lo, hi = -6.0, 6.0
    z = logit(p)
    for _ in range(80):
        mid = (lo + hi) / 2
        if wmean(sigmoid(z + mid), w) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def fast_spearman(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if np.ptp(a) == 0 or np.ptp(b) == 0:
        return float("nan")
    return float(np.corrcoef(stats.rankdata(a), stats.rankdata(b))[0, 1])


def sp_ci(a, b, nboot=NBOOT, seed=SEED + 2, nperm=5000):
    """Spearman with an item-bootstrap 95% interval and a one-sided permutation p (H1: positive)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    r = fast_spearman(a, b)
    rng_ = np.random.default_rng(seed)
    bs = []
    for _ in range(nboot):
        i = rng_.integers(0, len(a), len(a))
        v = fast_spearman(a[i], b[i])
        if np.isfinite(v):
            bs.append(v)
    ra, rb = stats.rankdata(a), stats.rankdata(b)
    perm = np.array([np.corrcoef(ra, rb[rng_.permutation(len(b))])[0, 1] for _ in range(nperm)])
    return {"n": int(len(a)), "spearman": r, "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
            "perm_p_one_sided": float((1 + np.sum(perm >= r - 1e-12)) / (nperm + 1))}


def sp_diff_ci(a1, a2, b, nboot=NBOOT, seed=SEED + 4):
    """Difference of two Spearman correlations with the same outcome, paired item bootstrap."""
    a1, a2, b = np.asarray(a1, float), np.asarray(a2, float), np.asarray(b, float)
    rng_ = np.random.default_rng(seed)
    d = []
    for _ in range(nboot):
        i = rng_.integers(0, len(b), len(b))
        v = fast_spearman(a1[i], b[i]) - fast_spearman(a2[i], b[i])
        if np.isfinite(v):
            d.append(v)
    return {"diff": fast_spearman(a1, b) - fast_spearman(a2, b),
            "ci95": [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]}


# ----------------------------------------------------------------------------- main
def main():
    res = {"generated": "2026-11-14", "seed": SEED, "script": "train.py"}
    key = pd.read_csv(ROOT / "data/blind_key.csv", keep_default_na=False, dtype={"item_id": str})
    for c in ("lr", "lr_chan", "weight", "is_outlier_2x", "is_flop", "is_anchor", "fold_channel", "batch"):
        key[c] = pd.to_numeric(key[c])
    tt = pd.read_csv(ROOT / "data/train_table.csv")
    sh = pd.read_csv(ROOT / "data/shorts_table.csv")
    KW = [c for c in tt.columns if c.startswith("kw_")]
    assert len(KW) == 15

    # ---- 1. labels, coverage, agreement, batch effects
    L = load_labels()
    cov = {"rows_per_batch": L.groupby("lab").size().tolist(), "unique_items": int(L.item_id.nunique()),
           "key_items": int(len(key)), "all_key_items_labelled": bool(set(key.item_id) == set(L.item_id))}
    cnt = L.groupby("item_id").size()
    anchors = set(key.loc[key.is_anchor == 1, "item_id"])
    cov["anchors_with_3_labels"] = int(sum(cnt.get(a, 0) == 3 for a in anchors))
    cov["nonanchors_with_1_label"] = int(sum(cnt.get(i, 0) == 1 for i in set(key.item_id) - anchors))
    lab_batch_ok = L.merge(key[["item_id", "batch", "is_anchor"]], on="item_id")
    cov["nonanchor_label_batch_matches_key"] = bool(
        (lab_batch_ok[lab_batch_ok.is_anchor == 0].lab == lab_batch_ok[lab_batch_ok.is_anchor == 0].batch).all())
    assert cov["all_key_items_labelled"] and cov["anchors_with_3_labels"] == 45
    res["coverage"] = cov
    log("labels", cov)
    agree, offsets = label_agreement(L, key)
    res["anchor_agreement"] = agree
    res["batch_offsets_applied"] = {f"labeller{lab}_{c}": o for (lab, c), o in offsets.items()}
    log("offsets applied", res["batch_offsets_applied"])
    items = build_items(L, offsets)
    items = items.merge(key, on="item_id", how="left", validate="1:1")
    items = items.merge(tt[["id"] + KW + ["upload_rank", "age_lt30"]].rename(columns={"id": "video_id"}),
                        on="video_id", how="left")
    items.to_csv(ROOT / "data/labels_merged.csv", index=False)

    comp = items[items.source == "competitor_long"].reset_index(drop=True)
    nuk = items[items.source == "nukeit_long"].reset_index(drop=True)
    sho = items[items.source == "nukeit_short"].reset_index(drop=True)
    assert len(comp) == 845 and len(nuk) == 15 and len(sho) == 130
    assert comp[KW].notna().all().all() and nuk[KW].notna().all().all()

    # ---- 2. features (vein merge decided from label counts only, no outcomes)
    vc = comp.vein_mode.value_counts()
    vein_keep = [v for v in VEINS if v != "other" and vc.get(v, 0) >= VEIN_MIN]
    vein_merged = [v for v in VEINS if v != "other" and v not in vein_keep]
    res["features"] = {"vein_counts_competitor": vc.to_dict(), "vein_kept": vein_keep,
                       "vein_merged_into_other": vein_merged,
                       "pillar_counts": comp.pillar_mode.value_counts().to_dict(),
                       "route_counts": comp.route_mode.value_counts().to_dict()}
    Fc = make_features(comp, vein_keep)
    FEATS = list(Fc.columns)
    Xc = Fc.values.astype(float)
    Xn = make_features(nuk, vein_keep).values.astype(float)
    Xs_ = make_features(sho, vein_keep).values.astype(float)
    wprior = prior_vector(FEATS, W_LONG)
    wprior_s = prior_vector(FEATS, W_SHORT)
    y, o2, of = comp.lr.values, comp.is_outlier_2x.values.astype(float), comp.is_flop.values.astype(float)
    w = comp.weight.values.astype(float)
    ch = comp.channel.values
    grp = comp.group.values
    res["features"]["names"] = FEATS
    res["features"]["n_features"] = len(FEATS)
    # descriptive: prior score and gates vs outcome (population-weighted), no fitting
    Pc = Xc @ wprior
    desc = {"prior_score_mean": wmean(Pc, w), "prior_score_sd": math.sqrt(wmean((Pc - wmean(Pc, w)) ** 2, w)),
            "prior_score_quantiles_p10_p50_p90": wquantile(Pc, w, [0.1, 0.5, 0.9]).tolist()}
    for g in ("gate_fit_fail", "gate_safety_fail", "gate_format_short", "tips_or_warning_list"):
        m = Fc[g].values >= 0.5
        desc[g] = {"share": wmean(m.astype(float), w), "mean_lr_fail": wmean(y[m], w[m]) if m.any() else None,
                   "mean_lr_pass": wmean(y[~m], w[~m]), "2x_rate_fail": wmean(o2[m], w[m]) if m.any() else None,
                   "2x_rate_pass": wmean(o2[~m], w[~m])}
    desc["single_feature_weighted_spearman"] = {f: wspearman(y, Xc[:, j], w) if np.ptp(Xc[:, j]) > 0 else None
                                                for j, f in enumerate(FEATS)}
    res["descriptive"] = desc
    log("features", len(FEATS), "vein kept", vein_keep)

    # ---- 3/4. leave-channel-out CV
    chans = np.unique(ch)
    pop = tt[tt.is_nukeit == 0].reset_index(drop=True)
    Kpop, ypop, chpop = pop[KW].values.astype(float), pop.lr.values, pop.channel.values
    Kc = comp[KW].values.astype(float)
    oof = {m: {"lr": np.zeros(len(y))} for m in ["B0", "B1", "B1lab", "P", "Pgate", "L", "S", "S2", "G"]}
    for m in ("P", "L", "S", "B0"):
        oof[m]["p2x"] = np.zeros(len(y))
        oof[m]["pflop"] = np.zeros(len(y))
    oof["P"]["rank"] = Pc.copy()
    gate_any = ((Fc.gate_fit_fail.values >= 0.5) | (Fc.gate_safety_fail.values >= 0.5)).astype(float)
    oof["Pgate"]["rank"] = Pc - 100.0 * gate_any
    hps = {}
    pop_oof = np.zeros(len(ypop))
    for c in chans:
        te = ch == c
        tr = ~te
        hp = choose_hp(Xc[tr], y[tr], o2[tr], of[tr], w[tr], ch[tr], wprior)
        hps[c] = hp
        b = fit_bundle(Xc[tr], y[tr], o2[tr], of[tr], w[tr], wprior, hp, gbm=True)
        pr = predict_bundle(b, Xc[te])
        for m in ("P", "L", "S", "S2", "G"):
            oof[m]["lr"][te] = pr[m]["lr"]
        for m in ("P", "L", "S"):
            oof[m]["p2x"][te] = pr[m]["p2x"]
            oof[m]["pflop"][te] = pr[m]["pflop"]
        oof["B0"]["p2x"][te] = wmean(o2[tr], w[tr])
        oof["B0"]["pflop"][te] = wmean(of[tr], w[tr])
        a_, b_ = wls_1d(oof["Pgate"]["rank"][tr], y[tr], w[tr])
        oof["Pgate"]["lr"][te] = a_ + b_ * oof["Pgate"]["rank"][te]
        ptr = chpop != c
        b1, _ = fit_b1(Kpop[ptr], ypop[ptr], chpop[ptr])
        oof["B1"]["lr"][te] = b1.predict(Kc[te])
        pop_oof[~ptr] = b1.predict(Kpop[~ptr])
        b1l, _ = fit_b1(Kc[tr], y[tr], ch[tr])
        oof["B1lab"]["lr"][te] = b1l.predict(Kc[te])
        log("LCO", c, {k: v for k, v in hp.items() if k != "inner_mse"})
    # table probabilities, cross-fitted by channel (honest): built from the other channels' OOF predictions
    for m in ("L", "S", "S2", "P"):
        oof[m]["p2x_table"] = np.zeros(len(y))
        oof[m]["pflop_table"] = np.zeros(len(y))
        for c in chans:
            te = ch == c
            rows = make_table(oof[m]["lr"][~te], y[~te], w[~te])
            oof[m]["p2x_table"][te] = table_lookup(rows, oof[m]["lr"][te], "p_2x")
            oof[m]["pflop_table"][te] = table_lookup(rows, oof[m]["lr"][te], "p_flop")
    res["lco_hyperparameters"] = {c: {k: v for k, v in hp.items() if k != "inner_mse"} for c, hp in hps.items()}
    res["lco_hp_summary"] = {k: pd.Series([hp[k] for hp in hps.values()]).value_counts().to_dict()
                             for k in ("alpha", "lam", "blend", "C2", "Cf", "blend2", "blendf")}
    res["lco_inner_mse_mean"] = {k: float(np.mean([hp["inner_mse"][k] for hp in hps.values()]))
                                 for k in ("B0", "P", "L", "S", "S2")}
    res["population_keyword_baseline_lco"] = {
        "n_rows": int(len(ypop)), "r2_oos": wr2(ypop, pop_oof, np.ones(len(ypop))),
        "spearman": float(stats.spearmanr(ypop, pop_oof)[0]),
        "note": "B1 ridge on the 15 keyword drivers, leave-channel-out over all 7,962 competitor rows"}
    log("LCO done; population keyword R2", res["population_keyword_baseline_lco"])

    def evaluate(mask, preds, label, cluster=True, nboot=NBOOT):
        yy, oo2, oof_, ww, cc = y[mask], o2[mask], of[mask], w[mask], ch[mask]
        sub = {m: {k: v[mask] for k, v in pr.items()} for m, pr in preds.items()}
        out = {"n": int(mask.sum()), "n_channels": int(len(np.unique(cc))),
               "base_rate_2x_weighted": wmean(oo2, ww), "base_rate_flop_weighted": wmean(oof_, ww),
               "weighted": {}, "unweighted": {}}
        for m, pr in sub.items():
            out["weighted"][m] = point_metrics(yy, oo2, oof_, ww, cc, pr)
            out["unweighted"][m] = point_metrics(yy, oo2, oof_, np.ones(len(yy)), cc, pr)
            for tk in ("p2x_table", "pflop_table"):
                if tk in pr:
                    lab_ = oo2 if tk == "p2x_table" else oof_
                    out["weighted"][m][f"brier_{tk}"] = wbrier(lab_, pr[tk], ww)
                    out["weighted"][m][f"auc_{tk}"] = wauc(lab_, pr[tk], ww)
        bpreds = {m: pr for m, pr in sub.items() if m != "B0"}
        bpreds["B0"] = {"lr": np.zeros(int(mask.sum()))}
        out["ci95_weighted"] = boot_metrics(yy, oo2, oof_, ww, cc, bpreds, cluster=cluster, nboot=nboot)
        log("evaluated", label)
        return out

    allm = np.ones(len(y), bool)
    res["lco"] = {"all": evaluate(allm, oof, "lco all"), "business": evaluate(grp == "business", oof, "lco business"),
                  "general": evaluate(grp == "general", oof, "lco general", nboot=500)}

    # ---- time split
    trm = (comp.split_time == "train").values
    tem = ~trm
    hp_t = choose_hp(Xc[trm], y[trm], o2[trm], of[trm], w[trm], ch[trm], wprior)
    bt = fit_bundle(Xc[trm], y[trm], o2[trm], of[trm], w[trm], wprior, hp_t, gbm=True)
    prt = predict_bundle(bt, Xc)
    tpred = {m: {k: np.asarray(v) for k, v in prt[m].items()} for m in ("P", "L", "S", "S2", "G")}
    tpred["P"]["rank"] = Pc.copy()
    tpred["B0"] = {"lr": np.zeros(len(y)), "p2x": np.full(len(y), wmean(o2[trm], w[trm])),
                   "pflop": np.full(len(y), wmean(of[trm], w[trm]))}
    a_, b_ = wls_1d(oof["Pgate"]["rank"][trm], y[trm], w[trm])
    tpred["Pgate"] = {"lr": a_ + b_ * oof["Pgate"]["rank"], "rank": oof["Pgate"]["rank"]}
    ptr = (pop.split_time == "train").values
    b1, a1 = fit_b1(Kpop[ptr], ypop[ptr], chpop[ptr])
    tpred["B1"] = {"lr": b1.predict(Kc)}
    b1l, _ = fit_b1(Kc[trm], y[trm], ch[trm])
    tpred["B1lab"] = {"lr": b1l.predict(Kc)}
    for m in ("L", "S", "S2", "P"):
        rows = make_table(tpred[m]["lr"][trm], y[trm], w[trm])  # in-sample on train for the time split
        tpred[m]["p2x_table"] = table_lookup(rows, tpred[m]["lr"], "p_2x")
        tpred[m]["pflop_table"] = table_lookup(rows, tpred[m]["lr"], "p_flop")
    res["time_split"] = {"hyperparameters": {k: v for k, v in hp_t.items() if k != "inner_mse"},
                         "train_n": int(trm.sum()),
                         "all": evaluate(tem, tpred, "time all"),
                         "business": evaluate(tem & (grp == "business"), tpred, "time business", nboot=1000)}
    pop_te = ~ptr
    res["time_split"]["population_keyword_baseline"] = {
        "n_test_rows": int(pop_te.sum()), "alpha": a1,
        "r2_oos": wr2(ypop[pop_te], b1.predict(Kpop[pop_te]), np.ones(int(pop_te.sum()))),
        "spearman": float(stats.spearmanr(ypop[pop_te], b1.predict(Kpop[pop_te]))[0])}

    # ---- unweighted-fit sensitivity for L (LCO, weighted metrics)
    sens = np.zeros(len(y))
    for c in chans:
        te = ch == c
        tr = ~te
        hp = dict(hps[c])
        bb = fit_bundle(Xc[tr], y[tr], o2[tr], of[tr], np.ones(int(tr.sum())), wprior, hp)
        sens[te] = predict_bundle(bb, Xc[te])["S"]["lr"]
    res["sensitivity_unweighted_fit_S"] = point_metrics(y, o2, of, w, ch, {"lr": sens})

    # ---- 4b. third back-test (v1.1): leave-channel-out AND newer videos. Each fold trains on the OTHER channels'
    #      older 80% and predicts every row of the held-out channel; only its newest rows are scored. This matches how
    #      the skill is used: NukeIt is never in training, and we score its future topics.
    lt = {m: {"lr": np.full(len(y), np.nan)} for m in ("P", "L", "S", "S2")}
    lt["P"]["rank"] = Pc.copy()
    lt_hp = {}
    for c in chans:
        tr = (ch != c) & trm
        cm = ch == c
        hp = choose_hp(Xc[tr], y[tr], o2[tr], of[tr], w[tr], ch[tr], wprior)
        lt_hp[c] = {k: v for k, v in hp.items() if k != "inner_mse"}
        b = fit_bundle(Xc[tr], y[tr], o2[tr], of[tr], w[tr], wprior, hp)
        pr = predict_bundle(b, Xc[cm])
        for m in ("P", "L", "S", "S2"):
            lt[m]["lr"][cm] = pr[m]["lr"]
    assert all(np.isfinite(lt[m]["lr"]).all() for m in lt)
    res["lco_time"] = {
        "design": "28 folds: train on the other 27 channels' older videos (split_time = train), predict the held-out "
                  "channel; score only its newest videos (split_time = test). Hyperparameters by inner grouped CV per fold.",
        "hyperparameters": lt_hp,
        "all": evaluate(tem, lt, "lco-time all"),
        "business": evaluate(tem & (grp == "business"), lt, "lco-time business", nboot=1000)}
    res["bootstrap_draws"] = {"lco_all": NBOOT, "lco_business": NBOOT, "lco_general": 500, "time_split_all": NBOOT,
                              "time_split_business": 1000, "lco_time_all": NBOOT, "lco_time_business": 1000,
                              "within_channel_tails_lco_business": NBOOT, "within_channel_tails_other": 1000,
                              "fixed_effects_slope": NBOOT_FE, "brier_difference": 4000,
                              "nukeit_item_bootstrap": NBOOT, "nukeit_permutations": 5000}

    # ---- 5. choose the shipped model.
    # Stage 1 (rule fixed before the first run): mean of LCO and time-split weighted Spearman; within 0.01 of the best
    # prefer P, then S, then S2, then L.
    order = ["P", "S", "S2", "L"]
    sc = {m: float(np.nanmean([res["lco"]["all"]["weighted"][m]["spearman"],
                               res["time_split"]["all"]["weighted"][m]["spearman"]])) for m in order}
    best = max(sc.values())
    rule_pick = [m for m in order if sc[m] >= best - 0.01][0]

    # ---- final fit of every candidate on all 845 competitor items (hyperparameters by grouped CV on them)
    hp_f = choose_hp(Xc, y, o2, of, w, ch, wprior)
    bf = fit_bundle(Xc, y, o2, of, w, wprior, hp_f, gbm=True)
    res["final_hyperparameters"] = {k: v for k, v in hp_f.items() if k != "inner_mse"}
    coefs = {"P": (bf.P_a, bf.P_b * wprior), "L": (bf.L_int, bf.L_coef), "S": (bf.S_int, bf.S_coef),
             "S2": (bf.S2_int, bf.S2_coef)}

    # Stage 2 guard (added after the first v1.0 run; post hoc, documented as such). v1.1 adds condition (iii), as the
    # audit asked: ship P instead of the stage 1 pick only if (i) the pick ranks NukeIt's 15 long videos worse than P
    # (paired bootstrap interval below 0), (ii) the LCO Spearman difference vs P includes 0, and (iii) no clean held-out
    # test (LCO, time split, LCO-time; Spearman, pairs, within-channel 2x AUC) significantly favours the pick.
    nk_lr = nuk.lr.values
    nk_rule = coefs[rule_pick][0] + Xn @ coefs[rule_pick][1]
    guard_nk = sp_diff_ci(nk_rule, Xn @ wprior, nk_lr) if rule_pick != "P" else None
    lco_diff = res["lco"]["all"]["ci95_weighted"][rule_pick].get("diff_vs_P_spearman") if rule_pick != "P" else None
    paired = {}
    favour = []
    for tname, blk in (("lco", res["lco"]["all"]), ("time_split", res["time_split"]["all"]), ("lco_time", res["lco_time"]["all"])):
        paired[tname] = {}
        for m in ("S", "S2", "L"):
            paired[tname][m] = {k: blk["ci95_weighted"][m].get(f"diff_vs_P_{k}")
                                for k in ("spearman", "pair_concordance", "within_channel_auc_2x")}
        if rule_pick != "P":
            for k, d in paired[tname][rule_pick].items():
                if d is not None and d[1] > 0:
                    favour.append({"test": tname, "metric": k, "diff_mean_lo_hi": d})
    cond = {"i_nukeit_worse": bool(guard_nk is not None and guard_nk["ci95"][1] < 0),
            "ii_lco_spearman_diff_includes_0": bool(lco_diff is not None and lco_diff[1] <= 0 <= lco_diff[2]),
            "iii_no_clean_test_favours_pick": bool(len(favour) == 0)}
    guard_fires = bool(rule_pick != "P" and all(cond.values()))
    chosen = "P" if guard_fires else rule_pick
    challenger = rule_pick if chosen == "P" else "P"
    # v1.2 (audit 2, medium issue 1): count the 9 paired checks honestly (3 tests x 3 metrics; the time split and
    # LCO-time score the same newest items, and the time split also fed stage 1), in either direction, and the same 9
    # on business channels alone. Report only: the rule itself is unchanged (no change without a rule set before a rerun).
    PAIR_K = ("spearman", "pair_concordance", "within_channel_auc_2x")
    sig_all = {"favour_pick": [], "favour_P": []}
    paired_bus, sig_bus = {}, {"favour_pick": [], "favour_P": []}
    for tname, blk_a, blk_b in (("lco", res["lco"]["all"], res["lco"]["business"]),
                                ("time_split", res["time_split"]["all"], res["time_split"]["business"]),
                                ("lco_time", res["lco_time"]["all"], res["lco_time"]["business"])):
        paired_bus[tname] = {m: {k: blk_b["ci95_weighted"][m].get(f"diff_vs_P_{k}") for k in PAIR_K} for m in ("S2", "L")}
        if rule_pick == "P":
            continue
        for sig, blk in ((sig_all, blk_a), (sig_bus, blk_b)):
            for k in PAIR_K:
                d = blk["ci95_weighted"][rule_pick].get(f"diff_vs_P_{k}")
                if d is not None and d[1] > 0:
                    sig["favour_pick"].append({"test": tname, "metric": k, "diff_mean_lo_hi": d})
                if d is not None and d[2] < 0:
                    sig["favour_P"].append({"test": tname, "metric": k, "diff_mean_lo_hi": d})
    n_items_newest = {"time_split": res["time_split"]["all"]["n"], "lco_time": res["lco_time"]["all"]["n"]}
    lco_sig = [f for f in sig_all["favour_pick"] + sig_all["favour_P"] if f["test"] == "lco"]
    if chosen == "P":
        why_txt = "stage 2 guard fired"
    else:
        p_beat = f" and P beat it on {len(sig_all['favour_P'])}" if sig_all["favour_P"] else ""
        lco_txt = "no difference is significant" if not lco_sig else f"{len(lco_sig)} difference(s) are significant"
        if not (sig_bus["favour_pick"] or sig_bus["favour_P"]):
            bus_txt = "no difference is significant"
        else:
            bus_txt = f"{len(sig_bus['favour_pick'])} favour {rule_pick} and {len(sig_bus['favour_P'])} favour P"
        why_txt = (f"On the newest {n_items_newest['lco_time']} videos (one test set, scored twice, and the time split also "
                   f"fed the stage 1 rule), {rule_pick} beat P on {len(sig_all['favour_pick'])} of 9 paired checks{p_beat}. "
                   f"On LCO ({res['lco']['all']['n']} items) {lco_txt}; on business channels alone {bus_txt}. "
                   f"{rule_pick} and P are close. {rule_pick} ships because the stage 1 rule picked it and P's NukeIt edge "
                   "is in-sample (its weights were tuned on those videos).")
    res["selection"] = {
        "stage1_rule": "highest mean of LCO and time-split weighted Spearman among P, S, S2, L; within 0.01 of the best "
                       "prefer P, then S, then S2, then L (set before the first run)",
        "stage1_scores": sc, "stage1_pick": rule_pick,
        "stage2_guard": "post hoc (added after the first v1.0 run): ship P only if (i) the stage 1 pick ranks NukeIt's 15 "
                        "long videos worse than P (paired bootstrap 95% interval below 0), (ii) the LCO Spearman difference "
                        "vs P includes 0, and (iii, added in v1.1 at the audit's request) no clean held-out test significantly "
                        "favours the stage 1 pick",
        "stage2_conditions": cond, "clean_tests_favouring_pick": favour,
        "stage2_nukeit_diff_vs_P": guard_nk, "stage2_lco_spearman_diff_vs_P": lco_diff,
        "paired_differences_vs_P": paired,
        "stage2_fired": guard_fires, "chosen": chosen, "challenger": challenger,
        "caveat": "the prior weights were tuned by agent 2 on NukeIt hits (02 section 1.0), so the NukeIt check is not "
                  "independent evidence for P",
        "v12_honest_count": {
            "n_checks": 9, "checks": "3 tests (LCO, time split, LCO-time) x 3 metrics (Spearman, pairs, within-channel 2x AUC)",
            "favour_pick_all_channels": sig_all["favour_pick"], "favour_P_all_channels": sig_all["favour_P"],
            "favour_pick_business": sig_bus["favour_pick"], "favour_P_business": sig_bus["favour_P"],
            "paired_differences_vs_P_business": paired_bus,
            "newest_items_scored": n_items_newest,
            "not_independent": "the time split and LCO-time score the same newest items, and the time split also fed the "
                               "stage 1 rule (stage1_scores average LCO and time-split Spearman), so it is not clean for "
                               "confirming the pick; 9 one-sided checks, no multiplicity adjustment",
            "condition_iii_is_lenient": "condition (iii) blocks the guard if any 1 of the 9 correlated checks favours the "
                                        "stage 1 pick, so it leans toward keeping the pick",
            "summary": why_txt},
        "rule_change": "none in v1.2 (lead choice a): S2 stays shipped and P the challenger; a new rule must be set before a rerun"}
    rule = res["selection"]["stage1_rule"]
    coef = coefs[chosen]
    log("stage1", rule_pick, sc, "guard", cond, "chosen", chosen)

    # ---- 6. within-channel tail checks (v1.1). "Centred" = score minus the channel's typical (weighted mean) score;
    #      that is how the skill uses it for NukeIt (an idea vs NukeIt's own typical topic).
    bus = grp == "business"
    bus_ch = np.unique(ch[bus])
    every = np.ones(len(y), bool)

    def score_of(src, m):
        return src[m].get("rank", src[m]["lr"])

    tails = {}
    for m in sorted({"P", "S2", "L", chosen}):
        tails[m] = {
            "lco_business": within_tail_checks(score_of(oof, m), bus, every, o2, of, w, ch, NBOOT, fe=m in ("P", chosen)),
            "lco_all": within_tail_checks(score_of(oof, m), every, every, o2, of, w, ch, 1000, fe=m in ("P", chosen)),
            "time_split_business": within_tail_checks(score_of(tpred, m), tem & bus, trm, o2, of, w, ch, 1000),
            "time_split_all": within_tail_checks(score_of(tpred, m), tem, trm, o2, of, w, ch, 1000),
            "lco_time_business": within_tail_checks(score_of(lt, m), tem & bus, trm, o2, of, w, ch, 1000),
            "lco_time_all": within_tail_checks(score_of(lt, m), tem, trm, o2, of, w, ch, 1000)}
        log("within-channel tails", m, {k: round(v["centred"]["top20_2x"]["lift"], 2) for k, v in tails[m].items()})
    res["within_channel_tails"] = tails
    tc = tails[chosen]

    def upper_tail_ok(tm):
        return bool(tm["lco_business"]["centred"]["top20_2x"]["ci95"][0] > 1.0
                    and tm["time_split_business"]["centred"]["top20_2x"]["lift"] >= 1.0
                    and tm["lco_time_business"]["centred"]["top20_2x"]["lift"] >= 1.0)
    up_ok = upper_tail_ok(tc)
    # v1.2 (audit 2, medium issue 2): the same upside rule applied to the challenger, recorded with its numbers.
    tch = tails[challenger]

    def tail_numbers(tm):
        cb = tm["lco_business"]["centred"]["top20_2x"]
        return {"lco_business_top_fifth_2x_rate": cb["rate"], "lco_business_base_2x": tm["lco_business"]["base_2x"],
                "lco_business_top_fifth_lift": cb["lift"], "lco_business_top_fifth_lift_ci95": cb["ci95"],
                "time_split_business_top_fifth_lift": tm["time_split_business"]["centred"]["top20_2x"]["lift"],
                "lco_time_business_top_fifth_lift": tm["lco_time_business"]["centred"]["top20_2x"]["lift"],
                "own_top_fifth_lco_business": tm["lco_business"]["own_top20_2x"],
                "own_top_fifth_time_split_business": tm["time_split_business"]["own_top20_2x"],
                "own_top_fifth_lco_time_business": tm["lco_time_business"]["own_top20_2x"]}
    ch_up_ok = upper_tail_ok(tch)
    ch_up_numbers = tail_numbers(tch)
    pick_up_numbers = tail_numbers(tc)
    low_ceiling_ok = bool(tc["lco_business"]["centred"]["bottom20_2x"]["ci95"][1] < 1.0
                          and tc["time_split_business"]["centred"]["bottom20_2x"]["lift"] <= 1.0
                          and tc["lco_time_business"]["centred"]["bottom20_2x"]["lift"] <= 1.0)
    flop_tail_ok = bool(tc["lco_business"]["centred"]["bottom20_flop"]["ci95"][0] > 1.0
                        and tc["time_split_business"]["centred"]["bottom20_flop"]["lift"] >= 1.0
                        and tc["lco_time_business"]["centred"]["bottom20_flop"]["lift"] >= 1.0)

    # ---- 7. probabilities on BUSINESS channels (NukeIt is one), within channel, cross-fitted by channel.
    oof_c, _ = centre_by_channel(oof[chosen]["lr"], w, ch, every)
    cands = ("tail_table_within_business", "table_within_business", "base_business", "table_business_pooled", "table_all_pooled")
    cand = {k: {"p2x": np.full(len(y), np.nan), "pflop": np.full(len(y), np.nan)} for k in cands}
    mid_cf = np.full(len(y), np.nan)
    lo_cf, hi_cf = np.full(len(y), np.nan), np.full(len(y), np.nan)
    tail_use = {"p2x": (low_ceiling_ok, up_ok), "pflop": (flop_tail_ok, False)}
    for c in bus_ch:
        te = ch == c
        oth_b = bus & ~te
        rows = make_table(oof_c[oth_b], y[oth_b], w[oth_b])
        rows_p = make_table(oof[chosen]["lr"][oth_b], y[oth_b], w[oth_b])
        mid_cf[te] = table_lookup(rows, oof_c[te], "mult_mid")
        lo_cf[te] = table_lookup(rows, oof_c[te], "mult_p10")   # v1.2: cross-fitted range, as the proto looks it up
        hi_cf[te] = table_lookup(rows, oof_c[te], "mult_p90")
        for k, key_, lab in (("p2x", "p_2x", o2), ("pflop", "p_flop", of)):
            cand["table_within_business"][k][te] = table_lookup(rows, oof_c[te], key_)
            cand["table_business_pooled"][k][te] = table_lookup(rows_p, oof[chosen]["lr"][te], key_)
            cand["table_all_pooled"][k][te] = oof[chosen]["p2x_table" if k == "p2x" else "pflop_table"][te]
            cand["base_business"][k][te] = wmean(lab[oth_b], w[oth_b])
            tt_ = tail_table(oof_c[oth_b], lab[oth_b], w[oth_b], *tail_use[k])
            cand["tail_table_within_business"][k][te] = tail_lookup(tt_, oof_c[te], tt_["q20"], tt_["q80"])
    pb = {}
    for k, v in cand.items():
        pb[k] = {"brier_2x": wbrier(o2[bus], v["p2x"][bus], w[bus]), "brier_flop": wbrier(of[bus], v["pflop"][bus], w[bus]),
                 "within_channel_auc_2x": concord_from_parts(auc_parts(o2[bus], v["p2x"][bus], w[bus], ch[bus]), bus_ch),
                 "within_channel_auc_flop": concord_from_parts(auc_parts(of[bus], v["pflop"][bus], w[bus], ch[bus]), bus_ch),
                 "mean_p2x": wmean(v["p2x"][bus], w[bus]), "mean_pflop": wmean(v["pflop"][bus], w[bus])}
        if k != "base_business":
            for tgt, kk, lab in (("2x", "p2x", o2), ("flop", "pflop", of)):
                pb[k][f"brier_{tgt}_minus_base"] = brier_diff_ci(v[kk][bus], cand["base_business"][kk][bus], lab[bus],
                                                                 w[bus], ch[bus])
    # First v1.1 rule: the 5-bin within-channel table if its cross-fitted Brier beats the base rate; it did not, for
    # either target. Revised after that run (post hoc, disclosed): keep the base rate, but inside a tail that beat
    # chance under the confidence rule use that tail's within-channel rate (the rest get the rest's rate), so the
    # shown P(2x) agrees with the confidence label. The 5-bin table stays for the range and as report only.
    prob_methods = {}
    for tgt, kk in (("2x", "p2x"), ("flop", "pflop")):
        prob_methods[tgt] = "tail_table_within_business" if any(tail_use[kk]) else "base_business"
    first_rule = {tgt: ("table_within_business" if pb["table_within_business"][f"brier_{tgt}"] < pb["base_business"][f"brier_{tgt}"]
                        else "base_business") for tgt in ("2x", "flop")}
    # forward check of the within-channel table: built on older business videos (LCO-time predictions, centred by each
    # channel's older videos), applied to the newest business videos
    lt_c, _ = centre_by_channel(lt[chosen]["lr"], w, ch, trm)
    ob, nb_ = bus & trm, bus & tem
    rows_f = make_table(lt_c[ob], y[ob], w[ob])
    p_f = table_lookup(rows_f, lt_c[nb_], "p_2x")
    base_f = wmean(o2[ob], w[ob])
    calls = lt_c[nb_] >= rows_f[-1]["pred_lr_lo"] - 1e-12
    fwd = {"n_test": int(nb_.sum()), "actual_2x_rate_newest": wmean(o2[nb_], w[nb_]), "base_from_older": base_f,
           "brier_table": wbrier(o2[nb_], p_f, w[nb_]), "brier_base": wbrier(o2[nb_], np.full(int(nb_.sum()), base_f), w[nb_]),
           "top_bin_calls_n": int(calls.sum()),
           "top_bin_calls_2x_rate": wmean(o2[nb_][calls], w[nb_][calls]) if calls.any() else None,
           "others_2x_rate": wmean(o2[nb_][~calls], w[nb_][~calls]) if (~calls).any() else None,
           "table_rows_older": rows_f}
    res["probability_method"] = {
        "rule": "v1.1: the business base rate, except inside a tail that beat chance under the confidence rule (within channel; "
                "LCO interval clear of 1; no reversal in the time split or LCO-time), where it is that tail's within-channel "
                "rate and the rest get the rest's rate. The first v1.1 rule (5-bin within-channel table if its cross-fitted "
                "Brier beats the base rate) chose the base rate for both; the tail table was added after that run so P(2x) "
                "agrees with the confidence label (post hoc, disclosed). Pooled and 5-bin tables are report only.",
        "first_v11_rule_choice": first_rule,
        "business_cross_fitted": pb, "chosen": prob_methods, "forward_check_lco_time_business": fwd,
        "business_actual_2x": wmean(o2[bus], w[bus]), "business_actual_flop": wmean(of[bus], w[bus])}
    log("probability methods", prob_methods, {k: (round(v["brier_2x"], 5), round(v["brier_flop"], 5)) for k, v in pb.items()})
    res["calibration_lco_business_within"] = {
        "p2x": calib_bins(cand["table_within_business"]["p2x"][bus], o2[bus], w[bus]),
        "pflop": calib_bins(cand["table_within_business"]["pflop"][bus], of[bus], w[bus])}
    # v1.2 (audit 2, low issue 2): is the 10th to 90th percentile range honest? Cross-fitted by business channel.
    inside_cf = (np.exp(y) >= lo_cf) & (np.exp(y) <= hi_cf)
    newb = bus & tem
    res["range_coverage_business_cross_fitted"] = {
        "target": 0.80, "all_business": wmean(inside_cf[bus].astype(float), w[bus]), "n_business": int(bus.sum()),
        "newest_business": wmean(inside_cf[newb].astype(float), w[newb]), "n_newest_business": int(newb.sum()),
        "per_channel_min_median_max": [float(v) for v in np.percentile(
            [wmean(inside_cf[ch == c].astype(float), w[ch == c]) for c in bus_ch], [0, 50, 100])],
        "method": "for each business channel, the 5-bin centred table is rebuilt from the other 13 business channels' "
                  "out-of-fold predictions and its p10 and p90 multiples are looked up as the proto does (weighted)"}
    log("range coverage, business cross-fitted", {k: v for k, v in res["range_coverage_business_cross_fitted"].items() if k != "method"})
    # v1.2 (audit 2, low issue 3): the gates were written knowing how NEET and RTE did. Independent check on competitor
    # videos: 2x rate of ideas that pass a gate minus those that fail it, with a channel bootstrap interval.
    gate_chk = {}
    rng_g = np.random.default_rng(SEED + 13)
    fit_f, saf_f = Fc.gate_fit_fail.values >= 0.5, Fc.gate_safety_fail.values >= 0.5
    for nm_, sub_ in (("all", every), ("business", bus)):
        gate_chk[nm_] = {}
        for gname, g_ in (("fit", fit_f), ("safety", saf_f), ("any", fit_f | saf_f)):
            idx_all = np.where(sub_)[0]
            chs_ = np.unique(ch[idx_all])
            ib_ = {c: idx_all[ch[idx_all] == c] for c in chs_}

            def gap_(idx):
                p_, f_ = idx[~g_[idx]], idx[g_[idx]]
                if len(p_) == 0 or len(f_) == 0:
                    return float("nan")
                return wmean(o2[p_], w[p_]) - wmean(o2[f_], w[f_])
            bs_ = np.array([gap_(np.concatenate([ib_[c] for c in rng_g.choice(chs_, len(chs_))])) for _ in range(2000)])
            bs_ = bs_[np.isfinite(bs_)]
            pas = idx_all[~g_[idx_all]]
            fai = idx_all[g_[idx_all]]
            gate_chk[nm_][gname] = {"n_pass": int(len(pas)), "n_fail": int(len(fai)),
                                    "share_fail_weighted": wmean(g_[idx_all].astype(float), w[idx_all]),
                                    "rate_2x_pass": wmean(o2[pas], w[pas]), "rate_2x_fail": wmean(o2[fai], w[fai]),
                                    "diff_pass_minus_fail": gap_(idx_all),
                                    "ci95": [float(np.percentile(bs_, 2.5)), float(np.percentile(bs_, 97.5))]}
    res["gate_check_competitors"] = {"draws": 2000, "results": gate_chk,
                                     "note": "the gates were written knowing how NEET and RTE did (02 line 460), so gated NukeIt "
                                             "results are not a clean test; this competitor check is"}
    log("gate check", {k: {g: (round(v["diff_pass_minus_fail"], 3), [round(x, 3) for x in v["ci95"]]) for g, v in d.items()}
                       for k, d in gate_chk.items()})

    # ---- sensitivity: train on business channels only (NukeIt is business); report only, never used to choose
    bo = np.full(len(y), np.nan)
    for c in bus_ch:
        te = ch == c
        tr = bus & ~te
        hpb = choose_hp(Xc[tr], y[tr], o2[tr], of[tr], w[tr], ch[tr], wprior)
        bb = fit_bundle(Xc[tr], y[tr], o2[tr], of[tr], w[tr], wprior, hpb)
        bo[te] = predict_bundle(bb, Xc[te])[rule_pick]["lr"]
    sens_b = point_metrics(y[bus], o2[bus], of[bus], w[bus], ch[bus], {"lr": bo[bus]})
    hpb_all = choose_hp(Xc[bus], y[bus], o2[bus], of[bus], w[bus], ch[bus], wprior)
    bb_all = fit_bundle(Xc[bus], y[bus], o2[bus], of[bus], w[bus], wprior, hpb_all)
    sens_b["nukeit_long_spearman"] = fast_spearman(predict_bundle(bb_all, Xn)[rule_pick]["lr"], nuk.lr.values)
    sens_b["model"] = rule_pick
    res["sensitivity_business_only_training"] = sens_b
    log("business-only sensitivity", {k: round(v, 3) for k, v in sens_b.items() if isinstance(v, float)})

    # ---- 8. shipped tables, gate cap, residual spread
    table_within = make_table(oof_c[bus], y[bus], w[bus])
    table_within_all = make_table(oof_c, y, w)
    j_fit, j_saf = FEATS.index("gate_fit_fail"), FEATS.index("gate_safety_fail")
    saf = Fc.gate_safety_fail.values >= 0.5
    # v1.2 (audit 2, low issue 10.3): the cap uses the business safety-fail rate, like every other P(2x) number
    # (v1.1 used the all-channel rate). The business count is small, so both are recorded.
    saf_b = saf & bus
    cap_info = {"business_safety_fail_2x_rate": wmean(o2[saf_b], w[saf_b]), "business_safety_fail_n": int(saf_b.sum()),
                "all_channel_safety_fail_2x_rate": wmean(o2[saf], w[saf]), "all_channel_safety_fail_n": int(saf.sum()),
                "business_base_2x": wmean(o2[bus], w[bus])}
    gate_cap_2x = min(cap_info["business_safety_fail_2x_rate"], cap_info["business_base_2x"])
    base_bus = {"p_2x": wmean(o2[bus], w[bus]), "p_flop": wmean(of[bus], w[bus])}
    tail_tables = {"p_2x": tail_table(oof_c[bus], o2[bus], w[bus], *tail_use["p2x"]),
                   "p_flop": tail_table(oof_c[bus], of[bus], w[bus], *tail_use["pflop"])}

    def ship_core(lr_vals, X, centre, p_centre):
        """Shipped numbers (numpy reference for the proto): centred lr, P(2x), P(flop), mid and range multiples;
        v1.2 adds the challenger's score (the 0 to 100 prior), its centred value and its top-fifth flag for the log."""
        lr_vals = np.atleast_1d(np.asarray(lr_vals, float))
        X = np.atleast_2d(X)
        cz = lr_vals - centre
        out = {"pred_lr": lr_vals, "centred": cz}
        out["p_score"] = X @ wprior
        out["p_centred"] = out["p_score"] - p_centre
        out["p_top_fifth"] = (out["p_centred"] >= pq_b[2] - 1e-12).astype(float)
        out["leans_low"] = ((cz <= lrq_b[1] + 1e-12) & bool(low_ceiling_ok)).astype(float)
        for tgt, key_ in (("2x", "p_2x"), ("flop", "p_flop")):
            if prob_methods[tgt] == "tail_table_within_business":
                out[key_] = tail_lookup(tail_tables[key_], cz, lrq_b[1], lrq_b[3])
            else:
                out[key_] = np.full(len(cz), base_bus[key_])
        out["p_2x"] = np.where(X[:, j_saf] >= 0.5, np.minimum(out["p_2x"], gate_cap_2x), out["p_2x"])
        for k_ in ("mult_p10", "mult_mid", "mult_p90"):
            out[k_] = table_lookup(table_within, cz, k_)
        out["rank_score"] = lr_vals - GATE_DEMOTE * ((X[:, j_fit] >= 0.5) | (X[:, j_saf] >= 0.5))
        return out

    final_lr = coef[0] + Xc @ coef[1]
    fin_c, cen_fin = centre_by_channel(final_lr, w, ch, every)
    lrq_b = wquantile(fin_c[bus], w[bus], [0.1, 0.2, 0.5, 0.8, 0.9]).tolist()
    # v1.2: the challenger P's centred quantiles (prior score minus the channel's weighted mean prior score), business
    # channels, and NukeIt's typical prior score (mean over its 15 blind-labelled long videos). Scores only, no views.
    pc_c, _ = centre_by_channel(Pc, w, ch, every)
    pq_b = wquantile(pc_c[bus], w[bus], [0.2, 0.5, 0.8]).tolist()
    p_centre_nk = float(np.mean(Xn @ wprior))
    resid_cf = y - np.log(mid_cf)
    rsd = {"business_vs_table_mid_cross_fitted": wsd(resid_cf[bus], w[bus]),
           "business_vs_pred_lr_oof": wsd((y - oof[chosen]["lr"])[bus], w[bus]),
           "all_vs_pred_lr_oof": wsd(y - oof[chosen]["lr"], w)}

    # ---- 9. NukeIt long check (model trained on all competitor items; NukeIt never in training).
    #      v1.2: NukeIt's lr is views over the median of its OTHER long videos (14 of 15), the target's own rule.
    prn = predict_bundle(bf, Xn)
    nk = nuk[["item_id", "video_id", "lr", "is_outlier_2x", "is_flop", "split_time", "age_lt30", "title",
              "pillar_mode", "route_mode", "vein_mode"]].copy()
    nk["prior_score"] = Xn @ wprior
    for m in ("P", "L", "S", "S2", "G"):
        nk[f"pred_{m}"] = prn[m]["lr"]
    nk["pred_chosen"] = coef[0] + Xn @ coef[1]
    nk_centre = float(nk.pred_chosen.mean())
    shp = ship_core(nk.pred_chosen.values, Xn, nk_centre, p_centre_nk)
    nk["p_centred"], nk["p_top_fifth"], nk["leans_low"] = shp["p_centred"], shp["p_top_fifth"], shp["leans_low"]
    nk["centred_chosen"] = shp["centred"]
    nk["p2x_chosen"], nk["pflop_chosen"] = shp["p_2x"], shp["p_flop"]
    nk["mult_mid"], nk["mult_p10"], nk["mult_p90"] = shp["mult_mid"], shp["mult_p10"], shp["mult_p90"]
    nk["rank_score_gated"] = shp["rank_score"]
    nk["gate_fit_fail"], nk["gate_safety_fail"] = Xn[:, j_fit], Xn[:, j_saf]
    b1_all, _ = fit_b1(Kpop, ypop, chpop)
    nk["kw_B1"] = b1_all.predict(nuk[KW].values.astype(float))
    POSTHOC = {"twjVzCNhnME": 87, "Va2KQnDwaHc": 75, "KS7AELgcSwA": 68, "3WdBlJcdeSo": 57, "YMZel6EypZM": 66,
               "SmKv0HxcIvE": 52, "0mmOUEluVG4": 47, "7wi1If5Xz1g": 37, "dll7jEI4cBA": 26}
    nk["agent2_posthoc_score"] = nk.video_id.map(POSTHOC)
    # range width for NukeIt: its spread around the table's middle vs the business channels' spread
    r_nk = nk.lr.values - np.log(nk.mult_mid.values)
    widen = max(1.0, float(np.std(r_nk, ddof=1)) / rsd["business_vs_table_mid_cross_fitted"])
    lo_w = np.exp(np.log(nk.mult_mid) + widen * (np.log(nk.mult_p10) - np.log(nk.mult_mid)))
    hi_w = np.exp(np.log(nk.mult_mid) + widen * (np.log(nk.mult_p90) - np.log(nk.mult_mid)))
    nk["mult_p10_widened"], nk["mult_p90_widened"] = lo_w, hi_w
    mult_act = np.exp(nk.lr.values)
    for d_ in DRV:
        nk[d_] = nuk[d_].values
    nk.to_csv(ROOT / "data/nukeit_predictions.csv", index=False)

    ncheck = {}
    for m in ("P", "L", "S", "S2", "G", "chosen"):
        col = "prior_score" if m == "P" else f"pred_{m}"
        ncheck[m] = sp_ci(nk[col].values, nk.lr.values)
    ncheck["chosen_rank_with_gates"] = sp_ci(nk.rank_score_gated.values, nk.lr.values)
    ok = (nk.age_lt30 == 0).values
    ncheck["chosen_excluding_under_30_days"] = sp_ci(nk.pred_chosen.values[ok], nk.lr.values[ok])
    ncheck["P_excluding_under_30_days"] = sp_ci(nk.prior_score.values[ok], nk.lr.values[ok])
    ncheck["B1_keywords"] = sp_ci(nk.kw_B1.values, nk.lr.values)
    ncheck["diff_chosen_minus_P"] = sp_diff_ci(nk.pred_chosen.values, nk.prior_score.values, nk.lr.values)
    ph = nk.agent2_posthoc_score.notna().values
    ncheck["nine_videos_blind_prior"] = sp_ci(nk.prior_score.values[ph], nk.lr.values[ph])
    ncheck["nine_videos_agent2_posthoc"] = sp_ci(nk.agent2_posthoc_score.values[ph], nk.lr.values[ph])
    ncheck["nine_videos_blind_vs_posthoc_scores"] = fast_spearman(nk.prior_score.values[ph], nk.agent2_posthoc_score.values[ph])
    ncheck["baseline_views"] = ("v1.2: each video against the median of NukeIt's other 14 long videos (14,616 or 18,026.5), "
                                "the target's own rule with the video excluded; the skill's default usual for a new idea "
                                "stays 14,906 (median of the 15 most recent long uploads, none of them the new idea)")
    ncheck["actual_2x_count"] = int(nk.is_outlier_2x.sum())
    ncheck["actual_flop_count"] = int(nk.is_flop.sum())
    ncheck["mean_pred_p2x"] = float(nk.p2x_chosen.mean())
    ncheck["mean_pred_pflop"] = float(nk.pflop_chosen.mean())
    ncheck["auc_2x_chosen"] = wauc(nk.is_outlier_2x.values, nk.pred_chosen.values, np.ones(15))
    ncheck["auc_flop_chosen"] = wauc(nk.is_flop.values, -nk.pred_chosen.values, np.ones(15))
    ncheck["auc_2x_P"] = wauc(nk.is_outlier_2x.values, nk.prior_score.values, np.ones(15))
    top_call = nk.centred_chosen.values >= lrq_b[3] - 1e-12
    ncheck["top_fifth_calls"] = {"n_calls": int(top_call.sum()), "hits_in_calls": int(nk.is_outlier_2x.values[top_call].sum()),
                                 "n_others": int((~top_call).sum()), "hits_in_others": int(nk.is_outlier_2x.values[~top_call].sum()),
                                 "titles_called": nk.title[top_call].tolist()}
    low_call = nk.centred_chosen.values <= lrq_b[1] + 1e-12
    gate_ok = (Xn[:, j_fit] < 0.5) & (Xn[:, j_saf] < 0.5)
    ncheck["bottom_fifth_calls"] = {"n_calls": int(low_call.sum()), "hits_in_calls": int(nk.is_outlier_2x.values[low_call].sum()),
                                    "n_others": int((~low_call).sum()), "hits_in_others": int(nk.is_outlier_2x.values[~low_call].sum()),
                                    "titles_called": nk.title[low_call].tolist(),
                                    "calls_that_pass_both_gates": int((low_call & gate_ok).sum())}
    ncheck["gates"] = {"pass_both": int(gate_ok.sum()), "hits_among_pass": int(nk.is_outlier_2x.values[gate_ok].sum()),
                       "fail_any": int((~gate_ok).sum()), "hits_among_fail": int(nk.is_outlier_2x.values[~gate_ok].sum())}
    # v1.2 (audit 2, low issue 2): the widen factor came from these same 15 videos, so also estimate it leave-one-out
    cov_loo, k_loo = 0, []
    for i_ in range(len(r_nk)):
        k_i = max(1.0, float(np.std(np.delete(r_nk, i_), ddof=1)) / rsd["business_vs_table_mid_cross_fitted"])
        k_loo.append(k_i)
        m_i = nk.mult_mid.values[i_]
        lo_i = m_i * (nk.mult_p10.values[i_] / m_i) ** k_i
        hi_i = m_i * (nk.mult_p90.values[i_] / m_i) ** k_i
        cov_loo += int(lo_i <= mult_act[i_] <= hi_i)
    ncheck["coverage_80pct_range"] = {
        "inside_unwidened": int(((mult_act >= nk.mult_p10) & (mult_act <= nk.mult_p90)).sum()),
        "inside_widened": int(((mult_act >= lo_w) & (mult_act <= hi_w)).sum()), "n": 15, "widen_factor": widen,
        "inside_widened_leave_one_out": cov_loo, "widen_factor_leave_one_out_min_max": [min(k_loo), max(k_loo)],
        "note": "inside_widened is in-sample (the widen factor came from these 15 videos); the leave-one-out count "
                "estimates the factor without the video being checked"}
    p_call = nk.p_top_fifth.values >= 0.5
    ncheck["challenger_top_fifth_calls"] = {
        "n_calls": int(p_call.sum()), "hits_in_calls": int(nk.is_outlier_2x.values[p_call].sum()),
        "n_others": int((~p_call).sum()), "hits_in_others": int(nk.is_outlier_2x.values[~p_call].sum()),
        "titles_called": nk.title[p_call].tolist(), "centre_prior_score": p_centre_nk,
        "note": "in-sample: P's weights were tuned on these videos (02 section 1.0), so this is not evidence for P"}
    ll_call = nk.leans_low.values >= 0.5
    ncheck["leans_low_flags"] = {"n_flags": int(ll_call.sum()), "hits_in_flags": int(nk.is_outlier_2x.values[ll_call].sum()),
                                 "flops_in_flags": int(nk.is_flop.values[ll_call].sum())}
    ncheck["residual_sd_vs_mid"] = float(np.std(r_nk, ddof=1))
    ncheck["mean_residual_vs_mid"] = float(np.mean(r_nk))
    ncheck["residual_sd_vs_pred_lr"] = float(np.std(nk.lr.values - nk.pred_chosen.values, ddof=1))
    ncheck["centre_pred_lr"] = nk_centre
    ncheck["rows"] = nk[["title", "lr", "prior_score", "pred_chosen", "centred_chosen", "p2x_chosen", "pflop_chosen",
                         "mult_mid", "mult_p10", "mult_p90", "rank_score_gated", "gate_fit_fail", "gate_safety_fail",
                         "agent2_posthoc_score", "age_lt30", "vein_mode", "pillar_mode"]].to_dict(orient="records")
    res["nukeit_long_check"] = ncheck
    log("NukeIt long", {k: v for k, v in ncheck.items() if k not in ("rows",)})

    # ---- 05 section 4.5 self-test anchors (ranking of NukeIt's own videos, gates applied)
    ANCH = {"IPL": "IPL Is NOT Cricket", "Pepsi": "This One Family Controls Pepsi", "Who Runs India": "Who Really Runs India",
            "NEET": "NEET Explained", "RTE": "Rich & Poor Kids", "Jana Nayagan": "Jana Nayagan"}
    arow = {}
    for nm, pat in ANCH.items():
        hit = [i for i, t in enumerate(nk.title) if pat in t]
        assert len(hit) == 1, (nm, hit)
        arow[nm] = hit[0]
    upper, lower = ["IPL", "Pepsi"], ["NEET", "RTE", "Jana Nayagan"]

    def anchor_result(score):
        s_ = {nm: float(score[i]) for nm, i in arow.items()}
        return {"scores": s_, "IPL_Pepsi_above_NEET_RTE_JanaNayagan": bool(min(s_[u] for u in upper) > max(s_[l] for l in lower)),
                "WhoRunsIndia_above_NEET_RTE_JanaNayagan": bool(s_["Who Runs India"] > max(s_[l] for l in lower))}
    p_gated = nk.prior_score.values - 100.0 * ((Xn[:, j_fit] >= 0.5) | (Xn[:, j_saf] >= 0.5))
    anchors_res = {"shipped_with_gates": anchor_result(nk.rank_score_gated.values),
                   "shipped_no_gates": anchor_result(nk.pred_chosen.values),
                   "P_no_gates": anchor_result(nk.prior_score.values), "P_with_gates": anchor_result(p_gated),
                   "NEET_fails_G2": bool(Xn[arow["NEET"], j_saf] >= 0.5),
                   "gates_of_anchor_videos": {nm: {"fit_fail": bool(Xn[i, j_fit] >= 0.5), "safety_fail": bool(Xn[i, j_saf] >= 0.5)}
                                              for nm, i in arow.items()}}
    res["anchor_tests_05"] = anchors_res
    log("05 anchors", anchors_res["shipped_with_gates"], "NEET fails G2", anchors_res["NEET_fails_G2"])

    # ---- 10. Shorts check (NukeIt standalone Shorts; separate scale)
    ys, o2s, ofs = sho.lr.values, sho.is_outlier_2x.values.astype(float), sho.is_flop.values.astype(float)
    srt = sho.merge(sh[["id", "upload_rank", "date_estimated", "age_lt14"]].rename(columns={"id": "video_id", "upload_rank": "s_rank"}),
                    on="video_id", how="left")
    assert (srt.video_id.values == sho.video_id.values).all() and srt.age_lt14.notna().all()
    old14 = (srt.age_lt14 == 0).values   # v1.2 (audit 2, low issue 10.4): base rates use Shorts 14 days old or more
    Ps_short = Xs_ @ wprior_s
    Ps_long = Xs_ @ wprior
    s_lr = coef[0] + Xs_ @ coef[1]
    one = np.ones(len(ys))
    scheck = {"n": int(len(ys)), "n_base_rates": int(old14.sum()),
              "base_rate_2x": float(o2s[old14].mean()), "base_rate_flop": float(ofs[old14].mean()),
              "base_rate_2x_all_incl_under_14_days": float(o2s.mean()), "base_rate_flop_all_incl_under_14_days": float(ofs.mean()),
              "under_14_days": {"n": int((~old14).sum()), "flops": int(ofs[~old14].sum()), "hits": int(o2s[~old14].sum())},
              "shorts_prior": sp_ci(Ps_short, ys), "long_prior_on_shorts": sp_ci(Ps_long, ys),
              "long_chosen_model_on_shorts": sp_ci(s_lr, ys),
              "diff_long_model_minus_shorts_prior": sp_diff_ci(s_lr, Ps_short, ys),
              "auc_2x_shorts_prior": wauc(o2s, Ps_short, one), "auc_flop_shorts_prior": wauc(ofs, -Ps_short, one),
              "auc_2x_long_model": wauc(o2s, s_lr, one), "auc_flop_long_model": wauc(ofs, -s_lr, one)}
    ex = (srt.date_estimated == 0).values
    scheck["shorts_prior_exact_dates_only"] = sp_ci(Ps_short[ex], ys[ex])
    scheck["long_model_exact_dates_only"] = sp_ci(s_lr[ex], ys[ex])
    scheck["single_feature_spearman"] = {f: (fast_spearman(Xs_[:, j], ys) if np.ptp(Xs_[:, j]) > 0 else None)
                                         for j, f in enumerate(FEATS)}
    sub_feats = DRV + FLAGS + ["unclear"]
    js = [FEATS.index(f) for f in sub_feats]
    Xsub = Xs_[:, js]
    wps = wprior_s[js]
    order_ = np.argsort(srt.s_rank.values)
    blocks = np.array_split(order_, 5)
    oof_s, oof_sb = np.zeros(len(ys)), np.zeros(len(ys))
    chosen_hp_s = []
    for k in range(5):
        te_i = blocks[k]
        tr_i = np.concatenate([blocks[j] for j in range(5) if j != k])
        ones = np.ones(len(tr_i))
        rk = np.argsort(np.argsort(srt.s_rank.values[tr_i]))
        inner_groups = (rk * 4) // len(tr_i)
        hp_s = choose_hp(Xsub[tr_i], ys[tr_i], o2s[tr_i], ofs[tr_i], ones, inner_groups, wps)
        chosen_hp_s.append({k_: v for k_, v in hp_s.items() if k_ != "inner_mse"})
        bs_ = fit_bundle(Xsub[tr_i], ys[tr_i], o2s[tr_i], ofs[tr_i], ones, wps, hp_s)
        p_ = predict_bundle(bs_, Xsub[te_i])
        oof_s[te_i] = p_["L"]["lr"]
        oof_sb[te_i] = p_["S2"]["lr"]
    scheck["refit_blocked_cv_L"] = sp_ci(oof_s, ys)
    scheck["refit_blocked_cv_S2"] = sp_ci(oof_sb, ys)
    scheck["refit_blocked_cv_r2_L"] = wr2(ys, oof_s, one)
    scheck["refit_blocked_cv_r2_S2"] = wr2(ys, oof_sb, one)
    scheck["refit_hp"] = chosen_hp_s
    tr_s = (sho.split_time == "train").values
    scheck["shorts_prior_time_test_only"] = sp_ci(Ps_short[~tr_s], ys[~tr_s])
    scheck["long_model_time_test_only"] = sp_ci(s_lr[~tr_s], ys[~tr_s])
    srows = tertile_rows(Ps_short, ys, o2s, ofs, "score")
    lrows = tertile_rows(s_lr, ys, o2s, ofs, "pred_lr")
    scheck["prior_tertile_table"] = srows
    scheck["long_model_tertile_table"] = lrows
    qall = np.quantile(ys[old14], [0.1, 0.5, 0.9])
    scheck["all_shorts_multiples_p10_p50_p90"] = np.exp(qall).tolist()   # v1.2: Shorts 14 days old or more
    scheck["all_130_multiples_p10_p50_p90_v11"] = np.exp(np.quantile(ys, [0.1, 0.5, 0.9])).tolist()
    scheck["lr_sd"] = float(np.std(ys, ddof=1))
    ch_lr = coefs[challenger][0] + Xs_ @ coefs[challenger][1]
    scheck["challenger_on_shorts"] = sp_ci(ch_lr, ys)
    scheck["challenger_minus_shorts_prior"] = sp_diff_ci(ch_lr, Ps_short, ys)
    res["shorts_check"] = scheck
    log("Shorts", {k: v for k, v in scheck.items() if k not in ("single_feature_spearman", "refit_hp", "prior_tertile_table", "long_model_tertile_table")})

    # ---- 11. channel medians for NukeIt (recomputed from the inputs). v1.1: the default matches the target's definition.
    lf = pd.read_csv(TF / "inputs/longform_exact_2026-11-11.csv")
    st = pd.read_csv(TF / "inputs/shorts_timeline_2026-11-11.csv")
    lf["upload_date"] = pd.to_datetime(lf.upload_date)
    data_day = pd.Timestamp("2026-11-11")
    lf["age_days"] = (data_day - lf.upload_date).dt.days
    lf_sorted = lf.sort_values("upload_date", ascending=False)
    near20 = lf_sorted.head(20)
    recent = lf[lf.upload_date >= data_day - pd.Timedelta(days=90)]
    st_sorted = st.sort_values("list_index")
    standalone = st_sorted[st_sorted.promo_of_longform.isna()].copy()
    standalone["age_days"] = (data_day - pd.to_datetime(standalone.date)).dt.days
    sh15 = standalone[standalone.age_days >= 14].head(15)
    medians = {
        "long_target_20_nearest": {"value": float(near20.views.median()), "n": int(len(near20)),
                                   "ages_days_min_max": [int(near20.age_days.min()), int(near20.age_days.max())],
                                   "definition": "median views of the 20 most recent NukeIt long uploads (all 15 so far): the same "
                                                 "definition as the target (median of the channel's 20 nearest uploads)"},
        "long_recent_90_days": {"value": float(recent.views.median()), "n": int(len(recent)),
                                "videos_and_age_days": dict(zip(recent.short_name, recent.age_days.astype(int))),
                                "definition": "median views of long videos uploaded in the 90 days before 11 Nov 2026 (shown for "
                                              "context; 2 of the 4 were under 30 days old and still growing)"},
        "shorts_target_15_nearest_standalone": {"value": float(sh15.views.median()), "n": int(len(sh15)),
                                                "ages_days_min_max": [int(sh15.age_days.min()), int(sh15.age_days.max())],
                                                "definition": "median views of the 15 newest standalone Shorts at least 14 days old: "
                                                              "the same definition as the Shorts target in shorts_table.csv"},
        "shorts_recent_all_13": {"value": float(st_sorted.head(13).views.median()), "n": 13,
                                 "definition": "median views of the newest 13 Shorts, promos included (01_our_videos.md rule; "
                                               "05 section 4.5's 'about 11K')"},
        "shorts_standalone_pool_all": {"value": float(sh.chan_med.iloc[0]), "n": int(len(sh)),
                                       "definition": "median of all standalone Shorts at least 14 days old (lr_chan in shorts_table)"},
    }
    res["channel_medians"] = medians

    # ---- 12. anchor file for scorer calibration (labels only)
    anc_ids = sorted(set(key.loc[key.is_anchor == 1, "item_id"]))
    blind1 = pd.read_csv(ROOT / "blind/batch_1.csv", keep_default_na=False, dtype=str)
    anc = blind1[blind1.item_id.isin(anc_ids)][["item_id", "format", "title", "title_ta"]].merge(
        items[["item_id"] + DRV + FLAGS + ["unclear", "pillar_mode", "route_mode", "vein_mode"]], on="item_id", how="left")
    assert len(anc) == 45
    anc.to_csv(ROOT / "data/anchor_calibration.csv", index=False)
    drv_coef = np.array([coef[1][FEATS.index(d)] for d in DRV])
    big_off = max(abs(v) for v in offsets.values()) if offsets else 0.0
    gap_q = lrq_b[3] - lrq_b[2]

    # ---- 13. self-check rows: sklearn reference predictions for 15 competitor and 5 NukeIt rows
    sel = list(np.random.default_rng(SEED + 3).choice(len(y), 15, replace=False))
    sc_rows = [("competitor", comp.item_id[i], Xc[i]) for i in sel] + [("nukeit_long", nuk.item_id[i], Xn[i]) for i in range(5)]
    selfcheck = []
    for src_, iid, x in sc_rows:
        X1 = x[None, :]
        Xs1 = (X1 - bf.mu) / bf.sd
        P1 = float((X1 @ bf.wprior)[0])
        if chosen == "S2":
            sk_lr = float(bf.ridge2.predict(Xs1)[0] + Xs1[0] @ bf.beta0_std)
        elif chosen == "L":
            sk_lr = float(bf.ridge.predict(Xs1)[0])
        elif chosen == "S":
            sk_lr = hp_f["blend"] * float(bf.ridge.predict(Xs1)[0]) + (1 - hp_f["blend"]) * (bf.P_a + bf.P_b * P1)
        else:
            sk_lr = float(bf.Plin.predict(np.array([[P1]]))[0]) if bf.Plin is not None else bf.P_a
        npl = float(coef[0] + x @ coef[1])
        assert abs(npl - sk_lr) < 1e-9, (npl, sk_lr)
        o = ship_core(np.array([sk_lr]), X1, nk_centre, p_centre_nk)
        selfcheck.append({"source": src_, "item_id": iid, "x": [float(v) for v in x], "pred_lr": sk_lr,
                          **{k_: float(o[k_][0]) for k_ in ("centred", "p_2x", "p_flop", "mult_p10", "mult_mid", "mult_p90",
                                                             "rank_score", "p_score", "p_centred", "p_top_fifth", "leans_low")}})
    anchor_rows = [{"name": nm, "x": [float(v) for v in Xn[i]], "pred_lr": float(nk.pred_chosen.values[i]),
                    "rank_score": float(nk.rank_score_gated.values[i])} for nm, i in arow.items()]

    # ---- 13b. retrain reference (v1.2, audit 2 medium issue 3). After a retrain on NukeIt's logged videos, the centre,
    #      quantiles, tail tables and calibration table must be recomputed. retrain.py cannot refit the 28-channel
    #      back-test, so it shifts the stored scores by the change in coefficients (exact for these linear scores):
    #      new centred = old centred + (x - channel weighted mean of x) . (beta_new - beta_old), raw scale.
    bidx = np.where(bus)[0]
    ref_b = pd.DataFrame(Xc[bidx], columns=FEATS)
    ref_b.insert(0, "set", "business")
    ref_b.insert(1, "item_id", comp.item_id.values[bidx])
    ref_b.insert(2, "channel", ch[bidx])
    ref_b.insert(3, "weight", w[bidx])
    ref_b.insert(4, "lr", y[bidx])
    ref_b.insert(5, "is_outlier_2x", o2[bidx])
    ref_b.insert(6, "is_flop", of[bidx])
    ref_b.insert(7, "lco_centred", oof_c[bidx])
    ref_b.insert(8, "final_centred", fin_c[bidx])
    ref_n = pd.DataFrame(Xn, columns=FEATS)
    for j_, (cn, vv) in enumerate((("set", "nukeit_long"), ("item_id", nuk.item_id.values), ("channel", "NukeIt"),
                                   ("weight", 1.0), ("lr", nuk.lr.values), ("is_outlier_2x", nuk.is_outlier_2x.values.astype(float)),
                                   ("is_flop", nuk.is_flop.values.astype(float)), ("lco_centred", np.nan),
                                   ("final_centred", nk.centred_chosen.values))):
        ref_n.insert(j_, cn, vv)
    ref_all = pd.concat([ref_b, ref_n], ignore_index=True)
    ref_all.to_csv(ROOT / "data/retrain_reference.csv", index=False)
    # check the recipe: (a) zero change reproduces the shipped tables and quantiles; (b) for a random change, the
    # shifted final_centred equals recentring the new final predictions; (c) the NukeIt centre follows the same shift.
    rb = pd.read_csv(ROOT / "data/retrain_reference.csv")
    rbb = rb[rb["set"] == "business"]
    Xr, wr_, chr_ = rbb[FEATS].values, rbb.weight.values, rbb.channel.values
    xbar = {c: (wr_[chr_ == c][:, None] * Xr[chr_ == c]).sum(0) / wr_[chr_ == c].sum() for c in np.unique(chr_)}
    dev = Xr - np.array([xbar[c] for c in chr_])

    def recompute(delta_raw):
        sh_ = dev @ delta_raw
        lc, fc = rbb.lco_centred.values + sh_, rbb.final_centred.values + sh_
        q_ = wquantile(fc, wr_, [0.1, 0.2, 0.5, 0.8, 0.9]).tolist()
        tt2 = {"p_2x": tail_table(lc, rbb.is_outlier_2x.values, wr_, *tail_use["p2x"]),
               "p_flop": tail_table(lc, rbb.is_flop.values, wr_, *tail_use["pflop"])}
        return q_, tt2, make_table(lc, rbb.lr.values, wr_), fc
    q0, tt0, tab0, _ = recompute(np.zeros(len(FEATS)))
    def close_struct(a, b):
        a, b = jsonable(a, None), jsonable(b, None)
        if isinstance(a, dict):
            return isinstance(b, dict) and a.keys() == b.keys() and all(close_struct(a[k], b[k]) for k in a)
        if isinstance(a, list):
            return isinstance(b, list) and len(a) == len(b) and all(close_struct(u, v) for u, v in zip(a, b))
        if isinstance(a, float) and isinstance(b, (int, float)):
            return abs(a - b) <= 1e-12 * max(1.0, abs(a))
        return a == b
    ok_a = bool(np.allclose(q0, lrq_b, atol=1e-12) and close_struct(tt0, tail_tables) and close_struct(tab0, table_within))
    d_rand = np.random.default_rng(SEED + 21).normal(0, 0.02, len(FEATS))
    _, _, _, fc_r = recompute(d_rand)
    new_final = (coef[0] + Xr @ (coef[1] + d_rand))
    fc_direct, _ = centre_by_channel(new_final, wr_, chr_, np.ones(len(new_final), bool))
    ok_b = bool(np.max(np.abs(fc_r - fc_direct)) < 1e-9)
    nk_c_new = float(np.mean(coef[0] + Xn @ (coef[1] + d_rand)))
    ok_c = bool(abs(nk_c_new - (nk_centre + float(np.mean(Xn @ d_rand)))) < 1e-12)
    assert ok_a and ok_b and ok_c, (ok_a, ok_b, ok_c)
    retrain_check = {"zero_change_reproduces_shipped": ok_a, "random_change_matches_recentring": ok_b,
                     "nukeit_centre_shift_matches": ok_c, "max_abs_diff_random": float(np.max(np.abs(fc_r - fc_direct)))}
    log("retrain reference written; recipe checks", retrain_check)
    beta0_std = [float(v) for v in coef[1] * bf.sd]
    move_floor = float(np.median(np.abs(beta0_std)))

    # ---- 14. export weights_v1.json
    ref_means = (w[:, None] * Xc).sum(0) / w.sum()
    wl, wb, wt = res["lco"]["all"]["weighted"], res["lco"]["business"]["weighted"], res["time_split"]["all"]["weighted"]
    wlt = res["lco_time"]["all"]["weighted"]
    vein_idx = [FEATS.index(f) for f in FEATS if f.startswith("vein_")]
    conf = {
        "never": "Certain or Sure is never used",
        "measure": "centred predicted lr = the shipped model's predicted lr minus the channel's typical predicted lr "
                   "(for NukeIt: long.centre.nukeit), against its quantiles over the business-channel training topics",
        "centred_quantiles_business": {"p10": lrq_b[0], "p20": lrq_b[1], "p50": lrq_b[2], "p80": lrq_b[3], "p90": lrq_b[4]},
        "upper_tail_beat_chance": up_ok, "low_ceiling_beat_chance": low_ceiling_ok, "flop_tail_beat_chance": flop_tail_ok,
        "tail_test": "upper tail counts only if, on business channels, the centred top fifth's 2x lift has a leave-channel-out "
                     "95% interval above 1 AND the lift is at least 1 in the time split AND in the LCO-time test "
                     "(audit fix: within channel, and no reversal on newer videos). Low ceiling and flop tails: the mirror rule.",
        "low_if": "unclear = 1; or a gate fails (safety: forecast or policy debate without a money system; fit: D2 or D4 under 2); "
                  "or the idea is not in an upper tail that beat chance (v1.2: the low-ceiling tail also gives Low, with a "
                  "'leans low' note)",
        "medium_if": "unclear = 0, no gate fails, and centred lr >= p80 with upper_tail_beat_chance. In v1.2 "
                     f"upper_tail_beat_chance is {str(up_ok).lower()}, so the shipped model "
                     + ("can give Medium." if up_ok else "never gives Medium and makes no hit calls."),
        "low_ceiling_path": {
            "label": "Low", "note": "leans low", "when": "unclear = 0, no gate fails, centred lr <= p20 and low_ceiling_beat_chance",
            "why": "v1.2 lead choice (audit 2 low issue 9): one of 3 tails tested passed, only just (bottom-fifth 2x lift "
                   "upper bound just under 1), its Brier gain is not significant, and on our own videos it reversed. A Medium "
                   "next to strong ideas marked Low would read as a quality rating. It stays a note until NukeIt's logged "
                   "predictions confirm it.",
            "return_to_medium_only_if": "a rule written before a retrain with 12 or more logged long videos says so, for example "
                                        "logged leans-low ideas became 2x hits less often than the rest"},
        "high_if": "Medium AND centred lr >= p90 AND the caller confirms demand proof (a 3x outlier on the same object in the "
                   "last 12 months) AND the saturation verdict is not SATURATED (02 section 1.0). The model alone never gives High.",
        "gate_safety_p2x_cap": gate_cap_2x,
        "gate_safety_cap_source": "v1.2: min(weighted 2x rate of safety-gate failures on the 14 business channels, business "
                                  "base rate), like every other P(2x) number; v1.1 used the all-channel failure rate",
        "gate_safety_cap_detail": cap_info,
        "challenger_upper_tail_beat_chance": ch_up_ok,
        "challenger_upper_tail_numbers": ch_up_numbers,
        "shipped_upper_tail_numbers": pick_up_numbers,
        "challenger_note": ("audit 2 medium issue 2: the challenger P's top fifth "
                            + ("passed" if ch_up_ok else "did not pass") + " the upside rule; the shipped model's did "
                            + ("" if up_ok else "not") + ". The shipped model stays (no rule change; lead choice a), so it makes "
                            "no hit calls. P's score and centred top-fifth flag go into the prediction log, and the skill sorts "
                            "passing topics by P (ranking_in_skill)."),
        "rank_rule": f"rank_score = pred_lr - {GATE_DEMOTE} if the fit or safety gate fails (gate failures rank last; 02 gates)",
        "nukeit_bottom_fifth_record": (f"on our own 15 long videos, {ncheck['bottom_fifth_calls']['hits_in_calls']} of the "
                                       f"{ncheck['bottom_fifth_calls']['n_calls']} bottom-fifth ideas became big hits, against "
                                       f"{ncheck['bottom_fifth_calls']['hits_in_others']} of the other "
                                       f"{ncheck['bottom_fifth_calls']['n_others']}"),
        "nukeit_top_fifth_record": (f"on our own 15 long videos, {ncheck['top_fifth_calls']['hits_in_calls']} of the "
                                    f"{ncheck['top_fifth_calls']['n_calls']} top-fifth ideas became big hits, against "
                                    f"{ncheck['top_fifth_calls']['hits_in_others']} of the other {ncheck['top_fifth_calls']['n_others']}")}
    weights = {
        "version": "v1.2",
        "model_id": f"tf_long_{chosen}_v1.2",
        "trained_on": "2026-11-14; 845 blind-labelled long videos from 28 Tamil competitor channels (14 business, 14 general), "
                      "sampled by lr quintile and reweighted to the 7,962-video population",
        "n_rows": int(len(y)),
        "target": "lr = ln(views / median views of the same channel's 20 nearest uploads, excluding the video itself; edges "
                  "fill from the other side); multiple = exp(lr). v1.2: NukeIt's check rows follow the same rule (the median "
                  "of its other 14 long videos)",
        "chosen_model": chosen,
        "features": FEATS,
        "feature_plain_names": {f: PLAIN.get(f, f.replace("_", " ")) for f in FEATS},
        "feature_rules": {
            "D1..D12": "integers 0 to 3 from the blind rubric (model/blind/rubric_blind.md)",
            "flags": "0 or 1: " + ", ".join(FLAGS) + ", unclear",
            "pillar": "one-hot pillar_P1..pillar_P4; none is the reference",
            "route": "one-hot route_R1..route_R3; none is the reference",
            "vein": f"one-hot for {vein_keep}; every other vein ({vein_merged} and other) is the reference",
            "gate_fit_fail": "1 if D2 < 2 or D4 < 2",
            "gate_safety_fail": "1 if forecast = 1, or (policy_or_politics_debate = 1 and D4 <= 1)",
            "gate_format_short": "1 if D4 <= 1 or fits_in_60_seconds = 1"},
        "long": {
            "intercept": float(coef[0]), "coefficients": [float(v) for v in coef[1]],
            "components": {
                "learned_ridge": {"intercept": bf.L_int, "coefficients": [float(v) for v in bf.L_coef], "alpha": hp_f["alpha"],
                                  "note": "sklearn Ridge on weighted-standardised features, converted to the raw 0 to 3 scale"},
                "prior": {"a": bf.P_a, "b": bf.P_b, "weights_raw": [float(v) for v in wprior],
                          "note": "lr_prior = a + b x prior score; prior score = sum(weight x D)/3 - 5 x tips flag; only a and b are fitted"},
                "pull_toward_prior_lambda": hp_f["lam"],
                "pull_note": "S2: ridge whose penalty pulls the standardised coefficients toward b x prior weights (lambda chosen by "
                             "grouped CV from 1 to 10,000). Tags and gates have a prior of 0, so for them the pull is toward 0.",
                "blend_factor": hp_f["blend"],
                "blend_note": "S (simple blend): final = blend x learned + (1 - blend) x prior. Kept for reference."},
            "standardisation": {"mean": [float(v) for v in bf.mu], "sd": [float(v) for v in bf.sd],
                                "note": "used only inside training; the coefficients above are already on the raw scale"},
            "reference_means": [float(v) for v in ref_means],
            "reference_note": "population-weighted mean of each feature; driver push = coefficient x (value - reference)",
            "centre": {"nukeit": nk_centre, "business_channels_mean": float(np.mean([cen_fin[c] for c in bus_ch])),
                       "note": "NukeIt's typical topic = mean predicted lr of its 15 blind-labelled long videos. An idea's centred "
                               "lr = its predicted lr minus this. Update it as NukeIt's logged topics accrue."},
            "probabilities": prob_methods,
            "base_rates_business": base_bus,
            "base_rates_all": {"p_2x": wmean(o2, w), "p_flop": wmean(of, w)},
            "gate_safety_p2x_cap": gate_cap_2x,
            "gate_demote": GATE_DEMOTE,
            "tail_tables": tail_tables,
            "tail_thresholds": {"low": lrq_b[1], "high": lrq_b[3],
                                "note": "centred lr <= low (+1e-12) is the bottom fifth, >= high (-1e-12) the top fifth, "
                                        "of the final model's centred scores on the business training topics"},
            "probabilities_note": "tail_table_within_business: P = tail_tables[key]['mid'], or ['low'] / ['high'] when the idea "
                                  "is in a tail whose use_low / use_high is true; base_business: P = base_rates_business[key]. "
                                  "Then P(2x) = min(P(2x), gate_safety_p2x_cap) if the safety gate fails.",
            "table": "calibration_table_within_business",
            "calibration_table_within_business": table_within,
            "calibration_table_within_all": table_within_all,
            "calibration_note": "bins of the CENTRED out-of-fold (leave-channel-out) predicted lr on the 14 business channels "
                                "(pred_lr_* columns hold centred values). p_2x and p_flop population-weighted and monotone (PAV); "
                                "mult_p10/p90 are weighted percentiles of actual views over the channel's usual; mult_mid is the "
                                "monotone (PAV) median. Look up by linear interpolation on pred_lr_mean, clamped at the ends.",
            "residual_sd": rsd,
            "push_rule": {
                "skip": ["gate_fit_fail", "gate_safety_fail", "gate_format_short", "tips_or_warning_list", "forecast"],
                "min_abs_push": 0.02, "max_up": 3, "max_down": 2,
                "why": "v1.2 (audit 2 low issue 7): the 'why' lines leave out terms whose fitted signs contradict 02 or read "
                       "backwards (the 3 gate flags, the tips list and the forecast flag; gates act through rank_score, P(2x) "
                       "and confidence instead), and drop pushes under 0.02 in absolute size (too small to name)",
                "push": "coefficient x (value - reference mean), summed over each pillar, route or vein block"},
        },
        "score_to_multiple": {
            "a": bf.P_a, "b": bf.P_b, "residual_sd_business": rsd["business_vs_table_mid_cross_fitted"],
            "residual_sd_nukeit": ncheck["residual_sd_vs_mid"],
            "residual_sd": rsd["business_vs_table_mid_cross_fitted"],
            "residual_sd_note": "v1.2 alias (05 section 4.5 names residual_sd): equals residual_sd_business; NukeIt ranges are "
                                "widened by nukeit_range.widen_factor instead of using residual_sd_nukeit directly",
            "applies_to": "the 0 to 100 prior score (shown for context and used by the challenger P): lr = a + b x score",
            "shipped_formula": f"the shipped {chosen} model: pred_lr = long.intercept + sum(long.coefficients x features); the "
                               "multiple, range and P(2x) come from long.calibration_table_within_business at the centred lr. "
                               "This replaces 05 section 4.5's 'median x exp(a + b x score) x vein^0.5'."},
        "nukeit_range": {
            "widen_factor": widen,
            "rule": "for NukeIt, widen the range around the middle: lo = mid x (p10/mid)^k, hi = mid x (p90/mid)^k, k = widen_factor",
            "why": "NukeIt's spread around the table middle (15 videos) vs the business channels' spread",
            "coverage_on_nukeit_15": ncheck["coverage_80pct_range"],
            "coverage_business_cross_fitted": {k: v for k, v in res["range_coverage_business_cross_fitted"].items() if k != "method"}},
        "prior": {
            "long_weights": dict(zip(DRV, W_LONG)), "shorts_weights": dict(zip(DRV, W_SHORT)),
            "formula": "score (0 to 100) = sum(weight x D score 0 to 3) / 3, minus penalty_generic if tips_or_warning_list = 1",
            "penalty_generic": PENALTY,
            "penalty_source": "02 section 1.14 (title-word analysis on the same 7,962-video population, so not independent of "
                              "competitor outcomes); in the blind labels tips items had a higher 2x rate, so the penalty does not "
                              "inflate P",
            "bands": {"strong": 70, "good": 55, "weak": 40},
            "bands_used": False,
            "bands_note": "02 bands are post hoc and are not used in any output: confidence uses the centred quantiles in "
                          "confidence_rule, which the bands contradict",
            "gates": {"G1_fit": "D2 >= 2 and D4 >= 2 for long-form; a foreign subject needs an Indian or Tamil wallet stake",
                      "G2_safety": "no policy debate without a money mechanism; no forecast settled before publish; no stock tips, fan wars, defamation",
                      "G3_data": "core numbers checkable against primary sources",
                      "G4_format": "D4 <= 1 or the answer fits in 60 seconds: make it a Short"}},
        "veins": {
            "used": False,
            "multipliers_applied": {v: 1.0 for v in VEINS},
            "brief_multipliers_not_used": {"fmcg_food_retail": 1.91, "rise_fall": 1.52, "autos": 1.39,
                                           "local_business_earnings": 1.24, "tech_startups": 0.66, "x_vs_y": 0.65},
            "reason": "no separate vein^0.5 multiplier: the shipped model already has fitted (shrunk) vein terms, and the blind "
                      "data contradict the brief (learned ridge: cinema up, tech down; fmcg_food_retail had too few items and was merged)",
            "fitted_vein_terms_shipped": {FEATS[j]: float(coef[1][j]) for j in vein_idx},
            "fitted_vein_terms_learned_ridge": {FEATS[j]: float(bf.L_coef[j]) for j in vein_idx},
            "vein_counts_competitor": {k: int(v) for k, v in vc.items()}, "vein_merged_into_other": vein_merged},
        "timing": timing_block(),
        "saturation": saturation_block(),
        "shorts": {
            "model": "no fitted Shorts model; P(2x), P(flop) and the range are NukeIt's own standalone-Shorts base rates",
            "base_rate_2x": scheck["base_rate_2x"], "base_rate_flop": scheck["base_rate_flop"],
            "multiples_p10_p50_p90": scheck["all_shorts_multiples_p10_p50_p90"],
            "base_rates_n": scheck["n_base_rates"],
            "base_rates_note": "v1.2: base rates and multiples use the standalone Shorts 14 days old or more (Shorts under 14 days "
                               "are still climbing, the same rule as the Shorts baseline); v1.1 used all 130",
            "prior_score_tertile_table": srows, "long_model_tertile_table": lrows,
            "spearman_shorts_prior": scheck["shorts_prior"]["spearman"],
            "spearman_long_model_on_shorts": scheck["long_chosen_model_on_shorts"]["spearman"]},
        "challenger": {"model": challenger,
                       "why_not_shipped": why_txt,
                       "intercept": float(coefs[challenger][0]), "coefficients": [float(v) for v in coefs[challenger][1]],
                       "lco_weighted_spearman": wl[challenger]["spearman"],
                       "nukeit_long_spearman": fast_spearman(coefs[challenger][0] + Xn @ coefs[challenger][1], nk_lr),
                       "upper_tail_beat_chance": ch_up_ok,
                       "upper_tail_numbers": ch_up_numbers,
                       "upper_tail_plain": (f"on business channels, {round(100 * ch_up_numbers['lco_business_top_fifth_2x_rate'])} in "
                                            f"100 of P's top-fifth ideas became big hits, against "
                                            f"{round(100 * ch_up_numbers['lco_business_base_2x'])} in 100 overall"),
                       "score": "P score (0 to 100) = sum over features of long.components.prior.weights_raw x feature value "
                                "(the 02 rubric total: sum(weight x D)/3 minus 5 if tips_or_warning_list = 1)",
                       "centre_nukeit": p_centre_nk,
                       "centre_note": "NukeIt's typical P score = mean P score of its 15 blind-labelled long videos",
                       "centred_quantiles_business": {"p20": pq_b[0], "p50": pq_b[1], "p80": pq_b[2]},
                       "top_fifth_rule": "P centred = P score - centre_nukeit; top fifth if P centred >= p80 (minus 1e-12)",
                       "nukeit_top_fifth_record": ncheck["challenger_top_fifth_calls"],
                       "log_fields": ["model_version", "s2_pred_lr", "s2_centred_lr", "s2_leans_low", "p_score", "p_centred",
                                      "p_top_fifth", "confidence", "p_2x", "views_low", "views_mid", "views_high"],
                       "use": "both models go into the prediction log at pick time; NukeIt's own logged videos settle S2 vs P "
                              "at retrain time (ranking_in_skill.settle)"},
        "ranking_in_skill": {
            "fixed_on": "2026-11-14, before any NukeIt outcome is logged (lead decision 3; audit 2 medium issue 2)",
            "roles": {"likely_views_range_and_confidence": chosen,
                      "sort_among_passing_topics": "P score (the 02 rubric total, 0 to 100; the challenger)",
                      "prediction_log": "both, with S2's centred lr and leans-low flag and P's centred score and top-fifth flag"},
            "why": ("a topic finder acts only on its top ideas. On business channels the challenger P's centred top fifth "
                    + ("passed" if ch_up_ok else "did not pass") + " the within-channel upside rule and the shipped model's "
                    + ("did" if up_ok else "did not") + ". The stage 1 rule ranks models by Spearman over the whole range, "
                    "so it kept " + chosen + " as the shipped model; the sort uses P."),
            "full_sort_order": "lives in the skill (references/scoring_rubric.md and tf_model.py); this file only fixes the roles",
            "settle": "at each retrain with 12 or more logged long videos, report for S2 and for P the 2x-hit rate among their "
                      "top-fifth flags and among the rest (NukeIt's own logged videos). A change of roles needs a rule written "
                      "down before that retrain runs.",
            "next_full_run_selection_rule": {
                "fixed_on": "2026-11-14, before the next full back-test run",
                "sort_role": "among models whose business upper tail passes the rule in confidence_rule.tail_test (LCO "
                             "centred top-fifth 2x lift with a 95% lower bound above 1, and lift at least 1 in the time split and "
                             "in LCO-time), the one with the highest LCO lower bound gets the sort role; P keeps it if it passes "
                             "and is within 0.05 of the best lower bound; if none passes, P keeps it and the page says no "
                             "model's top ideas beat chance",
                "views_range_role": "the stage 1 rule as now (mean of LCO and time-split Spearman; within 0.01 prefer P, then S, "
                                    "then S2, then L)",
                "metric_source": "backtest_results.json within_channel_tails[model].lco_business.centred.top20_2x"}},
        "retrain": {
            "status": "rules for retrain.py (built in a later skill step); nothing here has been run on NukeIt data yet",
            "conflicts_with_05_section_4_6": [
                "target: 05 says engaged views over an age-bucket median; the shipped coefficients and every table use the "
                "20-nearest-uploads median with the video excluded, so a retrain must use that target",
                "size: 05 says a 13 by 13 solve; the model has 38 features (D1 to D12, 7 flags, pillar, route, veins, 3 gates)",
                "signs: 05 says weights stay at 0 or above; 18 of the 38 shipped terms are negative (for example "
                "vein_tech_startups), so clipping at 0 would change the model; negative terms are allowed",
                "lambda: 05 says 1 to 100 by leave-one-out on the raw scale; the shipped lambda is 1,000 on the standardised "
                "scale, so the grid is 1 to 10,000 on that scale",
                "action: the skill builder should update 05 section 4.6 and retrain_guide.md to match this block"],
            "rows": "NukeIt long videos from prediction_log.csv (scored at pick time, before publish) joined to a YouTube Studio "
                    "export on the video id, 28 days old or more. The 15 blind-labelled videos in retrain_reference.csv are a "
                    "check set, not training rows: the gates and the prior weights were written knowing their outcomes.",
            "views_column": "Engaged views when the Studio export has it, else Views; one column for every row of a retrain, "
                            "recorded in the new file. Public views changed meaning on 24 Aug 2026 (05 section 1d).",
            "target": "lr = ln(views / median views of the same channel's 20 nearest long uploads, excluding the video itself; "
                      "edges fill from the other side), with the same views column for the video and its neighbours "
                      "(code/build_tables.py local_median)",
            "features": "weights.features, all " + str(len(FEATS)) + ", built from the pick-time scores in the log exactly as "
                        "tf_model_proto.build_features does",
            "n_features": len(FEATS),
            "standardise_with": "long.standardisation mean and sd (kept fixed; never re-estimated from NukeIt rows)",
            "pull_prior": "beta0_std = long.coefficients x long.standardisation.sd (the current coefficients on the standardised scale)",
            "beta0_std": beta0_std,
            "solve": "on the logged rows, Xs = (X - mean) / sd; centre Xs and y; beta_std = (Xc'Xc + lambda I)^-1 (Xc'yc + "
                     "lambda beta0_std); intercept = mean(y) - mean(Xs) . beta_std (not penalised); raw coefficients = "
                     "beta_std / sd; raw intercept = intercept - sum(beta_std x mean / sd). A 38 by 38 solve.",
            "lambda_grid": LAMS, "lambda_current": hp_f["lam"],
            "lambda_choice": "leave-one-out mean squared error on the logged rows; ties go to the larger lambda",
            "negative_terms_allowed": True,
            "min_logged_long_rows": 12,
            "below_min": "with fewer than 12 logged long rows, coefficients stay; update only channel_medians and default "
                         "usual, long.centre.nukeit (if new labelled topics are added) and nukeit_range.widen_factor",
            "max_move_per_retrain": 0.30,
            "move_rule": "on the standardised scale each term may move at most 0.30 x max(|beta0_std|, move_floor_std) per "
                         "retrain; larger moves are clipped to that limit (a term can cross 0 only through the floor)",
            "move_floor_std": move_floor,
            "move_floor_note": "median absolute beta0_std, so near-zero terms can still move a little",
            "accept_if": ["leave-one-out MSE on the logged rows is at least 5% lower than with the current coefficients "
                          "(05 section 4.6)",
                          "every anchor in anchor_tests still passes with the new coefficients (IPL and Pepsi above NEET, RTE "
                          "and Jana Nayagan, gates applied) and NEET still fails G2",
                          "tf_model selfcheck passes on the new file"],
            "on_accept": "copy the old weights file to model/history/weights_<old version>_<date>.json, bump version, write the "
                         "new file, and recompute the blocks below",
            "recompute_after_every_retrain": {
                "reference_file": "model/data/retrain_reference.csv (417 business rows and the 15 NukeIt check rows; the 38 "
                                  "features, weight, lr, 2x and flop flags, lco_centred and final_centred under the current "
                                  "coefficients)",
                "shift": "delta = (beta_new_std - beta0_std) / sd (raw scale); for each business row, shift = (x - its channel's "
                         "weighted mean x) . delta; lco_centred_new = lco_centred + shift; final_centred_new = final_centred "
                         "+ shift",
                "long.centre.nukeit": "mean of intercept_new + x . coefficients_new over NukeIt's labelled long topics",
                "confidence_rule.centred_quantiles_business and long.tail_thresholds": "weighted p10, p20, p50, p80, p90 of "
                                                                                     "final_centred_new (business rows)",
                "long.tail_tables": "within-channel 2x and flop rates of the bottom fifth, top fifth and the rest of "
                                    "lco_centred_new, using the use_low and use_high flags already in the file",
                "long.calibration_table_within_business": "5 weighted-quantile bins of lco_centred_new; mean, 2x and flop "
                                                          "rates (PAV monotone), weighted 10th, 50th and 90th percentile "
                                                          "multiples (PAV monotone middle), as train.py make_table",
                "weighted_quantile": "sort values; position = (cumulative weight - half own weight) / total weight; linear "
                                     "interpolation (train.py wquantile)",
                "also": "channel_medians and default usual in the same views column; nukeit_range.widen_factor from the logged "
                        "rows' spread around the table middle",
                "checked": retrain_check}},
        "channel_medians": {k: v["value"] for k, v in medians.items()},
        "channel_median_definitions": {k: v["definition"] for k, v in medians.items()},
        "default_usual": {"long": "long_target_20_nearest", "short": "shorts_target_15_nearest_standalone",
                          "show_also": "long_recent_90_days",
                          "change_note": "v1.2: unchanged (a new idea is not one of the 15 uploads, so its usual is the median "
                                         "of all 15). v1.1: defaults match the targets' definitions. v1.0 used long_recent (42,960, n 4) and "
                                         "the newest 13 standalone Shorts; 05 said about 11K for Shorts, which counts promo Shorts "
                                         "that the Shorts target excludes"},
        "confidence_rule": conf,
        "scorer_calibration": {
            "file": "model/data/anchor_calibration.csv",
            "procedure": "once per new scorer (a new Claude model or rubric wording): score the 45 anchor titles blind; per "
                         "driver, offset = mean(new scores) - mean(consensus); pass scorer_offsets to predict(), which subtracts them",
            "largest_labeller_offset_seen": big_off,
            "pred_lr_shift_if_all_drivers_move_0_15": float(0.15 * drv_coef.sum()),
            "pred_lr_shift_if_prior_score_moves_2_points": float((2.0 / (sum(W_LONG) / 3.0)) * drv_coef.sum()),
            "gap_between_business_p50_and_p80_centred": gap_q,
            "labeller_prior_totals_on_anchors": agree["drivers"]["prior_long"]["labeller_means_on_anchors"],
            "note": "training rows carry fractional drivers (offset-corrected, anchors averaged); run-time scores are integers"},
        "anchor_tests": {
            "rows": anchor_rows, "upper": upper, "lower": lower, "gate_demote": GATE_DEMOTE,
            "expected": "with gates applied, IPL and Pepsi rank above NEET, RTE and the Jana Nayagan forecast; NEET fails G2",
            "known_miss": "Who Runs India: a 7x hit, but the blind labels fail its fit gate (D2 = 1, D4 = 1) and it is a "
                          "politics topic, so by 02's own gates the finder would not pick it. v1.0 and v1.1 both fail 05's anchor "
                          "'Who Runs India above Jana Nayagan and RTE'; v1.1 revises the list and records this miss.",
            "timing_anchor": "05's third anchor (a trend at 10% of peak on day 2 gets SKIP NEWS ANGLE) is not covered by this "
                             "model or tf_model_proto.py; it must be tested in the timing code (the skill's selftest.py)",
            "results": anchors_res},
        "runtime": {"imports": ["json", "math", "sys"],
                    "note": "sys is used only for the command line and the UTF-8 stdout wrap that 05 section 4.5 asks for; os was "
                            "removed. 05's list (math, json, csv, statistics, datetime) should add sys.",
                    "python_3_11": "checked with ast.parse(feature_version=(3, 11)) and research/fstring311_check.py; not run on a "
                                   "real 3.11 interpreter (only 3.14 is installed here)"},
        "backtest_summary": {
            "lco_weighted_spearman": wl[chosen]["spearman"], "lco_weighted_spearman_ci95": res["lco"]["all"]["ci95_weighted"][chosen]["spearman"],
            "lco_pair_concordance": wl[chosen]["pair_concordance"],
            "lco_pair_concordance_business": wb[chosen]["pair_concordance"],
            "lco_within_channel_auc_2x": wl[chosen]["within_channel_auc_2x"],
            "lco_within_channel_auc_flop": wl[chosen]["within_channel_auc_flop"],
            "lco_r2_oos": wl[chosen]["r2"], "lco_business_spearman": wb[chosen]["spearman"],
            "time_split_weighted_spearman": wt[chosen]["spearman"], "time_split_pair_concordance": wt[chosen]["pair_concordance"],
            "time_split_within_channel_auc_2x": wt[chosen]["within_channel_auc_2x"], "time_split_r2_oos": wt[chosen]["r2"],
            "lco_time_weighted_spearman": wlt[chosen]["spearman"], "lco_time_pair_concordance": wlt[chosen]["pair_concordance"],
            "lco_time_within_channel_auc_2x": wlt[chosen]["within_channel_auc_2x"],
            "within_channel_top_fifth_lco_business": tc["lco_business"]["centred"]["top20_2x"],
            "base_2x_rate_all": res["lco"]["all"]["base_rate_2x_weighted"], "base_2x_rate_business": res["lco"]["business"]["base_rate_2x_weighted"],
            "nukeit_long_spearman": ncheck["chosen"]["spearman"], "nukeit_long_n": 15,
            "shorts_long_model_spearman": scheck["long_chosen_model_on_shorts"]["spearman"], "shorts_n": 130,
            "range_coverage_business_cross_fitted": res["range_coverage_business_cross_fitted"]["all_business"],
            "range_coverage_business_newest": res["range_coverage_business_cross_fitted"]["newest_business"],
            "selection_optimism": "the shipped model's numbers come after picking among 4 candidates on the same LCO and "
                                  "time-split metrics, so they carry a small winner's-curse bias (slightly optimistic)"},
        "selfcheck": {"tolerance": 1e-6, "rows": selfcheck},
    }
    weights["provenance"] = {
        "version": "E: train.py v1.2 (audit 2 fixes)", "model_id": "E: train.py", "trained_on": "E: data/blind_key.csv and the labels",
        "n_rows": "E: train.py", "target": "E: code/build_tables.py (local median of 20 nearest uploads, video excluded; v1.2 "
                                           "applies the same rule to NukeIt)",
        "chosen_model": f"E: train.py selection; stage 1 rule ({rule}) picked {rule_pick}; stage 2 guard fired = {guard_fires}",
        "features": "E: blind labels by 3 labellers (model/labels), merged in train.py; offsets from anchors and non-anchor batches",
        "feature_plain_names": "I: wording written in train.py", "feature_rules": "E: train.py make_features; I: gate thresholds from 02",
        "long": "E: train.py; back-tests in backtest_results.json (lco, time_split, lco_time, within_channel_tails)",
        "score_to_multiple": "E: prior scale a, b fitted on 845 items; residual SDs from the cross-fitted table (business) and 15 NukeIt videos",
        "nukeit_range": "E but tiny n: 15 NukeIt long videos, 2 under 30 days old",
        "prior": "I: agent 2 weights from research/reports/02_psychology_algorithm.md section 1.0 (not fitted; tuned by agent 2 on NukeIt hits)",
        "veins": "E: fitted vein terms from train.py; I: brief multipliers from 05 section 4.5, not used",
        "timing": "E: agent 3, research/reports/03_trend_timing.md section C and research/trend_study/*.csv (read by train.py)",
        "saturation": "I: agent 2, 02 section 3.3 and research/saturation_check.py (thresholds copied, not fitted)",
        "shorts": "E: 130 NukeIt standalone Shorts (shorts_table.csv); no score beat chance, so base rates only (from the Shorts "
                  "14 days old or more); era effect not modelled",
        "challenger": "E: train.py final fit of the model not shipped; upper tail E from within_channel_tails; I: log fields",
        "ranking_in_skill": "I: lead decision 3 (14 Nov 2026) and audit 2 medium issue 2; E: the tail results it rests on",
        "retrain": "I: audit 2 medium issue 3 and lead decision 5; E: beta0_std, move floor and the recipe checks from train.py",
        "channel_medians": "E: recomputed in train.py from inputs/longform_exact_2026-11-11.csv and inputs/shorts_timeline_2026-11-11.csv",
        "channel_median_definitions": "E: train.py", "default_usual": "I: v1.1 rule (match the target's definition)",
        "confidence_rule": "I: rule written in train.py; the tail checks are E from backtest_results.json within_channel_tails",
        "scorer_calibration": "E: anchor labels (data/anchor_calibration.csv); I: procedure",
        "anchor_tests": "E: NukeIt blind labels; I: anchor list from 05 section 4.5, revised in v1.1",
        "runtime": "E: tf_model_proto.py imports", "backtest_summary": "E: backtest_results.json",
        "selfcheck": "E: sklearn and numpy reference predictions from train.py", "provenance": "E: train.py"}
    missing = [k for k in weights if k not in weights["provenance"]]
    assert not missing, missing
    res["confidence_rule"] = conf
    with open(ROOT / "weights_v1.json", "w", encoding="utf-8") as f:
        json.dump(jsonable(weights, nd=None), f, indent=1, ensure_ascii=False)

    # ---- OOF predictions file
    od = comp[["item_id", "video_id", "channel", "group", "lr", "is_outlier_2x", "is_flop", "weight", "split_time", "is_anchor"]].copy()
    for m, pr in oof.items():
        od[f"lco_{m}"] = pr["lr"]
    for m in ("P", "L", "S", "S2"):
        od[f"lcotime_{m}"] = lt[m]["lr"]
    od["lco_chosen_centred"] = oof_c
    od["lco_shipped_p2x_business"] = cand[prob_methods["2x"]]["p2x"]
    od["lco_shipped_pflop_business"] = cand[prob_methods["flop"]]["pflop"]
    od["prior_score"] = Pc
    for m in ("P", "L", "S", "S2", "G", "B1"):
        od[f"time_{m}"] = tpred[m]["lr"]
    od["final_pred_lr"] = final_lr
    fo = ship_core(final_lr, Xc, 0.0, 0.0)
    od["final_centred_own_channel"] = fin_c
    od["final_p2x_at_centre_0"] = fo["p_2x"]
    od["p_centred_own_channel"] = pc_c
    od.to_csv(ROOT / "data/oof_predictions.csv", index=False)

    res["coefficients_final"] = {"features": FEATS, "chosen": dict(zip(FEATS, [float(v) for v in coef[1]])),
                                 "learned_ridge": dict(zip(FEATS, [float(v) for v in bf.L_coef])),
                                 "prior_scaled": dict(zip(FEATS, [float(v) for v in bf.P_b * wprior])),
                                 "intercept": float(coef[0])}
    with open(ROOT / "backtest_results.json", "w", encoding="utf-8") as f:
        json.dump(jsonable(res), f, indent=1, ensure_ascii=False)
    log(f"done; run time {time.time() - T0:.1f} s (kept out of the JSON so reruns are byte-identical)")


# ----------------------------------------------------------------------------- v1.1 helpers
NBOOT_FE = 500
GATE_DEMOTE = 10.0


def wsd(r, ww):
    return math.sqrt(wmean((r - wmean(r, ww)) ** 2, ww))


def centre_by_channel(s, w, ch, ref):
    """Score minus the channel's weighted mean score over its reference rows (scores only, never views)."""
    out = np.full(len(s), np.nan)
    cen = {}
    for c in np.unique(ch):
        k = ch == c
        r = k & ref
        cen[c] = wmean(s[r], w[r])
        out[k] = s[k] - cen[c]
    return out, cen


def own_top_mask(s, w, ch, q=0.8):
    sel = np.zeros(len(s), bool)
    for c in np.unique(ch):
        k = np.where(ch == c)[0]
        thr = wquantile(s[k], w[k], [q])[0]
        sel[k[s[k] >= thr - 1e-12]] = True
    return sel


def fe_slope(s, lab, w, cl):
    """Weighted logistic: 2x ~ s + one dummy per cluster (no common intercept). Clusters with no variation are dropped."""
    keep = np.zeros(len(s), bool)
    for c in np.unique(cl):
        k = cl == c
        if 0 < lab[k].sum() < k.sum():
            keep |= k
    s, lab, w, cl = s[keep], lab[keep], w[keep], cl[keep]
    u, inv = np.unique(cl, return_inverse=True)
    D = np.zeros((len(s), len(u)))
    D[np.arange(len(s)), inv] = 1.0
    m = LogisticRegression(C=1e6, fit_intercept=False, max_iter=20000).fit(np.column_stack([s, D]), lab, sample_weight=w / w.mean())
    return float(m.coef_[0][0])


def within_tail_checks(score, mask, ref, o2, of, w, ch, nboot, fe=False, seed=SEED + 11):
    """Upper and lower tails of a ranking score, pooled and within channel, with a cluster (channel) bootstrap.
    centred = score minus the channel's mean score over `ref` rows; own = each channel's own top fifth."""
    sc_all, _ = centre_by_channel(score, w, ch, ref)
    s_, c_, a2, af, ww, cc = score[mask], sc_all[mask], o2[mask], of[mask], w[mask], ch[mask]
    specs = {"top20_2x": (1, a2, 0.8), "top10_2x": (1, a2, 0.9), "bottom20_2x": (-1, a2, 0.8),
             "bottom20_flop": (-1, af, 0.8), "top20_flop": (1, af, 0.8)}
    sel = own_top_mask(s_, ww, cc)
    sdw = wsd(c_, ww)
    chs = np.unique(cc)
    ib = {c: np.where(cc == c)[0] for c in chs}
    rng = np.random.default_rng(seed)
    draws = {v: {k: [] for k in specs} for v in ("pooled", "centred")}
    own_d, fe_d = [], []
    for b in range(nboot):
        pick = rng.choice(chs, len(chs))
        idx = np.concatenate([ib[c] for c in pick])
        for v, sv in (("pooled", s_), ("centred", c_)):
            for k, (sg, lab, q) in specs.items():
                draws[v][k].append(top_rate(sg * sv[idx], lab[idx], ww[idx], q) / wmean(lab[idx], ww[idx]))
        own_d.append(wmean(a2[idx][sel[idx]], ww[idx][sel[idx]]) / wmean(a2[idx], ww[idx]))
        if fe and b < NBOOT_FE:
            cl = np.concatenate([np.full(len(ib[c]), f"{c}#{j}") for j, c in enumerate(pick)])
            fe_d.append(fe_slope(c_[idx] / sdw, a2[idx], ww[idx], cl))
    out = {"n": int(mask.sum()), "n_channels": int(len(chs)), "base_2x": wmean(a2, ww), "base_flop": wmean(af, ww)}
    for v, sv in (("pooled", s_), ("centred", c_)):
        out[v] = {}
        for k, (sg, lab, q) in specs.items():
            r = top_rate(sg * sv, lab, ww, q)
            a = np.array(draws[v][k], float)
            a = a[np.isfinite(a)]
            out[v][k] = {"rate": r, "lift": r / wmean(lab, ww), "ci95": [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))]}
    a = np.array(own_d, float)
    a = a[np.isfinite(a)]
    out["own_top20_2x"] = {"rate_top": wmean(a2[sel], ww[sel]), "rate_rest": wmean(a2[~sel], ww[~sel]),
                           "lift": wmean(a2[sel], ww[sel]) / wmean(a2, ww),
                           "ci95": [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))]}
    if fe:
        f = np.array(fe_d, float)
        out["fixed_effects_logit_slope_per_sd"] = {"slope": fe_slope(c_ / sdw, a2, ww, cc), "sd_of_centred_score": sdw,
                                                   "ci95": [float(np.percentile(f, 2.5)), float(np.percentile(f, 97.5))]}
    return out


def brier_diff_ci(p, p_base, lab, w, ch, nboot=4000, seed=SEED + 12):
    """Brier(p) - Brier(base) with a channel bootstrap interval and the share of draws where p is worse."""
    d0 = wbrier(lab, p, w) - wbrier(lab, p_base, w)
    chs = np.unique(ch)
    ib = {c: np.where(ch == c)[0] for c in chs}
    rng = np.random.default_rng(seed)
    ds = []
    for _ in range(nboot):
        idx = np.concatenate([ib[c] for c in rng.choice(chs, len(chs))])
        ds.append(wbrier(lab[idx], p[idx], w[idx]) - wbrier(lab[idx], p_base[idx], w[idx]))
    ds = np.array(ds)
    return {"diff": d0, "ci95": [float(np.percentile(ds, 2.5)), float(np.percentile(ds, 97.5))],
            "share_of_draws_worse_than_base": float(np.mean(ds > 0))}


def tail_table(cz, lab, w, use_lo, use_hi):
    """Within-channel rates for the bottom fifth (if use_lo), the top fifth (if use_hi) and the rest."""
    q20, q80 = (float(v) for v in wquantile(cz, w, [0.2, 0.8]))
    lo = (cz <= q20 + 1e-12) if use_lo else np.zeros(len(cz), bool)
    hi = (cz >= q80 - 1e-12) if use_hi else np.zeros(len(cz), bool)
    mid = ~lo & ~hi

    def rate(m):
        return wmean(lab[m], w[m]) if m.any() else None
    return {"use_low": bool(use_lo), "use_high": bool(use_hi), "q20": q20, "q80": q80, "low": rate(lo), "mid": rate(mid),
            "high": rate(hi), "n_low": int(lo.sum()), "n_mid": int(mid.sum()), "n_high": int(hi.sum())}


def tail_lookup(tt, cz, q_lo, q_hi):
    cz = np.atleast_1d(np.asarray(cz, float))
    out = np.full(len(cz), tt["mid"])
    if tt["use_low"]:
        out = np.where(cz <= q_lo + 1e-12, tt["low"], out)
    if tt["use_high"]:
        out = np.where(cz >= q_hi - 1e-12, tt["high"], out)
    return out


def tertile_rows(score, ys, o2s, ofs, name):
    edges = np.quantile(score, [0, 1 / 3, 2 / 3, 1])
    rows = []
    for k in range(3):
        m = (score >= edges[k] - 1e-12) & ((score < edges[k + 1]) if k < 2 else (score <= edges[k + 1] + 1e-12))
        q = np.quantile(ys[m], [0.1, 0.5, 0.9])
        rows.append({f"{name}_lo": float(edges[k]), f"{name}_hi": float(edges[k + 1]), f"{name}_mean": float(score[m].mean()),
                     "n": int(m.sum()), "p_2x": float(o2s[m].mean()), "p_flop": float(ofs[m].mean()),
                     "mult_p10": float(np.exp(q[0])), "mult_p50": float(np.exp(q[1])), "mult_p90": float(np.exp(q[2]))})
    return rows


def timing_block():
    """Agent 3's timing tables (03_trend_timing.md section C), read from research/trend_study."""
    ts = TF / "research/trend_study"
    spot = pd.read_csv(ts / "lookup_spot_day.csv")
    pts = pd.read_csv(ts / "points_rule_calibration.csv")
    ris = pd.read_csv(ts / "lookup_rising.csv")
    names = {"FILM": "film", "BIZ": "business", "PERSON": "person", "POLICY": "policy", "SCHED": "scheduled",
             "RECUR": "yearly", "SUDDEN": "sudden", "OTHER": "other"}
    rising = {names.get(t, t): {"n": int(len(d)), "p_still_10pct_at_7d": float((d.f7_vs_peak >= 0.10).mean()),
                                "p_still_10pct_at_14d": float((d.f14_vs_peak >= 0.10).mean())}
              for t, d in ris.groupby("type")}
    return {
        "version": "agent 3, 14 Nov 2026 (separate model; copied here, not refitted)",
        "definitions": {"warm": "interest on publish day >= 10% of the trend's peak", "hot": ">= 25% of peak"},
        "hard_rules": {"scheduled_or_yearly_past": "no news video (9% and 0% still at 10% of peak at +14 days)",
                       "scheduled_ahead": "publish 0 to 3 days before the date"},
        "rising_by_type": rising,
        "lookup_spot_day": spot.to_dict(orient="records"),
        "points_rule": {"type": {"film": 2, "business": 1, "person": 0, "other": 0, "policy": -1, "sudden": -1,
                                 "scheduled": -2, "yearly": -2},
                        "day2_or_3_share": {">=50%": 3, "30-50%": 1, "15-30%": -1, "<15%": -3},
                        "climbed_2_plus_days_before_peak": 1, "peak_under_10x_normal": 1},
        "points_rule_calibration": pts.to_dict(orient="records"),
        "decision": {"GO NEWS": "+14 day chance >= 60%", "HOOK ONLY": "20% to 60%", "SKIP NEWS ANGLE": "under 20%",
                     "floor": "Google Trends IN-TN traffic 2000+ or Wikipedia India peak 5,000+ a day"},
        "files": ["research/reports/03_trend_timing.md", "research/trend_study/lookup_spot_day.csv",
                  "research/trend_study/lookup_rising.csv", "research/trend_study/points_rule_calibration.csv"]}


def saturation_block():
    """Agent 2's saturation thresholds (02 section 3.3; research/saturation_check.py)."""
    return {
        "version": "agent 2, 14 Nov 2026 (rules, not fitted)",
        "search": "3 forms of the topic (English + 'tamil', Tamil script, Tanglish); top 40 by relevance plus top 40 this "
                  "year; long-form only (3 minutes or more); on-topic = title has the core entity word",
        "verdicts_in_order": [
            {"verdict": "OPEN GAP", "rule": "relevance search: 3 or fewer on-topic Tamil long videos (check English or Hindi proof)",
             "n_tamil_max": 3},
            {"verdict": "SATURATED", "rule": "this year: 8 or more Tamil videos with a median under 20,000 views",
             "n_tamil_min": 8, "median_views_below": 20000},
            {"verdict": "HOT", "rule": "this year: 2 or more Tamil videos with 100,000+ views", "n_100k_min": 2},
            {"verdict": "CROWDED", "rule": "otherwise: proven demand, older supply"},
            {"verdict": "DEAD", "rule": "few fresh videos and old ones also weak (02 table; not coded in saturation_check.py)"}],
        "angle_overlap_same_answer": 0.6,
        "files": ["research/reports/02_psychology_algorithm.md", "research/saturation_check.py"]}


if __name__ == "__main__":
    sys.exit(main())

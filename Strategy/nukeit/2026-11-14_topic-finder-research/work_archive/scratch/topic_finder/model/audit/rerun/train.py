#!/usr/bin/env python
"""NukeIt topic finder, model step 3: train and honestly back-test the topic prediction model.

Run:  python -X utf8 train.py          (paths are relative to this file's folder)

Reads   data/train_table.csv, data/shorts_table.csv, data/blind_key.csv,
        labels/labels_batch_1..3.csv, blind/batch_1..3.csv, ../inputs/*.csv
Writes  weights_v1.json, backtest_results.json, data/labels_merged.csv,
        data/oof_predictions.csv, data/nukeit_predictions.csv

Leakage rules kept in this script:
- no feature uses views: features come only from the blind labels (and, for B1, title regexes);
- NukeIt rows (long and Shorts) are never in any training set of the long model;
- leave-channel-out: a channel's items (anchors included) are never in the folds that train for it;
- every hyperparameter (ridge alpha, logistic C, blend factor, ridge-to-prior lambda) is chosen by
  an inner grouped cross-validation that sees only the outer training rows;
- batch offsets are estimated from the anchors' labels only (no outcomes).
Seeded (20261114): a rerun gives identical files.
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
TF = ROOT.parents[2]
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
    for c in DRV + ["prior_long", "prior_short"]:
        p = A.pivot(index="item_id", columns="lab", values=c).values.astype(float)
        i21, i31, i2k = icc(p)
        sp = [stats.spearmanr(p[:, i], p[:, j])[0] for i, j in [(0, 1), (0, 2), (1, 2)]]
        means = p.mean(0)
        row = {"icc_2_1_single": i21, "icc_3_1_single": i31, "icc_2_k_mean_of_3": i2k,
               "mean_pairwise_spearman": float(np.mean(sp)), "labeller_means_on_anchors": means.tolist()}
        if c in DRV:
            fr = stats.friedmanchisquare(*p.T).pvalue if np.ptp(p) > 0 else 1.0
            off = means - means.mean()
            row.update({"friedman_p": float(fr), "offset_by_labeller": off.tolist(),
                        "nonanchor_batch_means": na_means[c].tolist()})
            nam = na_means[c].values
            row["nonanchor_offset_same_sign_for_largest"] = bool(
                np.sign(off[np.argmax(np.abs(off))]) == np.sign((nam - nam.mean())[np.argmax(np.abs(off))]))
            corrected = fr < BATCH_P
            row["corrected"] = bool(corrected)
            if corrected:
                for k, lab in enumerate((1, 2, 3)):
                    offsets[(lab, c)] = float(off[k])
        res["drivers"][c] = row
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
                     "p_2x_raw": wmean((y[m] >= LN2 - 1e-12).astype(float), ww),
                     "p_flop_raw": wmean((y[m] <= -LN2 + 1e-12).astype(float), ww),
                     "mult_p10": float(np.exp(q[0])), "mult_p50": float(np.exp(q[1])), "mult_p90": float(np.exp(q[2]))})
    wts = np.array([r["weight"] for r in rows])
    p2 = pav(np.array([r["p_2x_raw"] for r in rows]), wts)
    pf = -pav(-np.array([r["p_flop_raw"] for r in rows]), wts)
    for r, a, b in zip(rows, p2, pf):
        r["p_2x"], r["p_flop"] = float(a), float(b)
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

    # ---- 5. choose the shipped model (rule fixed before looking: mean of LCO and time-split weighted Spearman;
    #         within 0.01 of the best, prefer the simpler or more prior-anchored model)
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

    # ---- stage 2 (target-channel guard; ADDED AFTER the first run showed the problem, documented as such):
    # if the competitor rule's pick ranks NukeIt's own 15 long videos worse than the prior with a paired-bootstrap
    # 95% interval entirely below 0, while the competitor back-test cannot separate the two (LCO Spearman
    # difference interval includes 0), ship the prior P instead.
    nk_lr = nuk.lr.values
    nk_rule = coefs[rule_pick][0] + Xn @ coefs[rule_pick][1]
    guard_nk = sp_diff_ci(nk_rule, Xn @ wprior, nk_lr) if rule_pick != "P" else None
    lco_diff = res["lco"]["all"]["ci95_weighted"][rule_pick].get("diff_vs_P_spearman") if rule_pick != "P" else None
    guard_fires = bool(rule_pick != "P" and guard_nk["ci95"][1] < 0 and lco_diff is not None and lco_diff[1] <= 0 <= lco_diff[2])
    chosen = "P" if guard_fires else rule_pick
    res["selection"] = {"stage1_rule": "highest mean of LCO and time-split weighted Spearman among P, S, S2, L; "
                                       "within 0.01 of the best prefer P, then S, then S2, then L",
                        "stage1_scores": sc, "stage1_pick": rule_pick,
                        "stage2_guard": "added after the first run: ship P if the stage 1 pick ranks NukeIt's 15 long videos "
                                        "worse than P (paired bootstrap 95% interval below 0) while the competitor LCO Spearman "
                                        "difference vs P includes 0",
                        "stage2_nukeit_diff_vs_P": guard_nk, "stage2_lco_spearman_diff_vs_P": lco_diff,
                        "stage2_fired": guard_fires, "chosen": chosen,
                        "caveat": "the prior weights were tuned by agent 2 on NukeIt hits, and the NukeIt check was used in "
                                  "this choice, so the NukeIt check is not independent evidence for the shipped model"}
    rule = res["selection"]["stage1_rule"]
    mlog = chosen if chosen in ("P", "L", "S") else "S"
    coef = coefs[chosen]
    log("stage1", rule_pick, sc, "guard", guard_nk, lco_diff, "chosen", chosen)

    # ---- probabilities: best calibrated P(2x), P(flop) on BUSINESS channels (NukeIt is one), cross-fitted by channel
    bus = grp == "business"
    bus_ch = np.unique(ch[bus])
    cands = ("table_all", "table_business", "logistic", "logistic_business_shift", "base_business")
    cand = {k: {"p2x": np.full(len(y), np.nan), "pflop": np.full(len(y), np.nan)} for k in cands}
    for c in bus_ch:
        te = ch == c
        oth_b = bus & ~te
        cand["table_all"]["p2x"][te] = oof[chosen]["p2x_table"][te]
        cand["table_all"]["pflop"][te] = oof[chosen]["pflop_table"][te]
        rows = make_table(oof[chosen]["lr"][oth_b], y[oth_b], w[oth_b])
        cand["table_business"]["p2x"][te] = table_lookup(rows, oof[chosen]["lr"][te], "p_2x")
        cand["table_business"]["pflop"][te] = table_lookup(rows, oof[chosen]["lr"][te], "p_flop")
        for k, lab in (("p2x", o2), ("pflop", of)):
            cand["logistic"][k][te] = oof[mlog][k][te]
            dsh = logit_shift(oof[mlog][k][oth_b], lab[oth_b], w[oth_b])
            cand["logistic_business_shift"][k][te] = sigmoid(logit(oof[mlog][k][te]) + dsh)
            cand["base_business"][k][te] = wmean(lab[oth_b], w[oth_b])
    pb = {}
    for k, v in cand.items():
        pb[k] = {"brier_2x": wbrier(o2[bus], v["p2x"][bus], w[bus]), "brier_flop": wbrier(of[bus], v["pflop"][bus], w[bus]),
                 "within_channel_auc_2x": concord_from_parts(auc_parts(o2[bus], v["p2x"][bus], w[bus], ch[bus]), bus_ch),
                 "within_channel_auc_flop": concord_from_parts(auc_parts(of[bus], v["pflop"][bus], w[bus], ch[bus]), bus_ch),
                 "mean_p2x": wmean(v["p2x"][bus], w[bus]), "mean_pflop": wmean(v["pflop"][bus], w[bus])}
        pb[k]["brier_avg"] = (pb[k]["brier_2x"] + pb[k]["brier_flop"]) / 2
    pref = ["table_business", "base_business", "table_all", "logistic_business_shift", "logistic"]
    prob_methods = {}
    for tgt in ("2x", "flop"):
        best_ = min(v[f"brier_{tgt}"] for v in pb.values())
        prob_methods[tgt] = [k for k in pref if pb[k][f"brier_{tgt}"] <= best_ + 0.0005][0]
    lw = res["lco"]["all"]["weighted"]
    res["probability_method"] = {
        "rule": "for each of P(2x) and P(flop) separately: lowest Brier score on the 14 business channels, cross-fitted by "
                "channel; within 0.0005 of the best prefer, in order, the business table, the business base rate, the "
                "all-channel table, the shifted logistic, the logistic",
        "business_cross_fitted": pb, "chosen": prob_methods,
        "business_actual_2x": wmean(o2[bus], w[bus]), "business_actual_flop": wmean(of[bus], w[bus]),
        "all_channels_brier": {"table_all_2x": lw[chosen]["brier_p2x_table"], "logistic_2x": lw[mlog]["brier_2x"],
                               "base_2x": lw["B0"]["brier_2x"], "table_all_flop": lw[chosen]["brier_pflop_table"],
                               "logistic_flop": lw[mlog]["brier_flop"], "base_flop": lw["B0"]["brier_flop"]}}
    log("probability methods", prob_methods, {k: (round(v["brier_2x"], 5), round(v["brier_flop"], 5)) for k, v in pb.items()})
    res["calibration_lco_business"] = {
        "p2x": calib_bins(cand[prob_methods["2x"]]["p2x"][bus], o2[bus], w[bus]) if prob_methods["2x"] != "base_business" else None,
        "pflop": calib_bins(cand[prob_methods["flop"]]["pflop"][bus], of[bus], w[bus]) if prob_methods["flop"] != "base_business" else None}
    res["calibration_lco_all_logistic"] = {"p2x": calib_bins(oof[mlog]["p2x"], o2, w), "pflop": calib_bins(oof[mlog]["pflop"], of, w)}

    # ---- tails: do the model's extreme calls beat chance? Ranked by the shipped score (P(2x) is monotone in it when
    #      it comes from a table). Cluster bootstrap by channel, on all channels and on business channels.
    rscore = oof[chosen].get("rank", oof[chosen]["lr"]) if prob_methods["2x"].startswith(("table", "base")) else oof[mlog]["p2x"]

    def tails_for(mask, nboot=NBOOT, seed=SEED + 1):
        sc_, a2, af, ww, cc = rscore[mask], o2[mask], of[mask], w[mask], ch[mask]
        specs = {"top20_2x": (sc_, a2, 0.8), "top10_2x": (sc_, a2, 0.9), "bottom20_2x": (-sc_, a2, 0.8),
                 "bottom20_flop": (-sc_, af, 0.8), "top20_flop": (sc_, af, 0.8)}
        chs = np.unique(cc)
        ib = {c: np.where(cc == c)[0] for c in chs}
        rngt = np.random.default_rng(seed)
        draws = {k: [] for k in specs}
        for _ in range(nboot):
            idx = np.concatenate([ib[c] for c in rngt.choice(chs, len(chs))])
            for k, (s_, lab, q) in specs.items():
                draws[k].append(top_rate(s_[idx], lab[idx], ww[idx], q) / wmean(lab[idx], ww[idx]))
        out = {}
        for k, (s_, lab, q) in specs.items():
            a = np.array(draws[k])
            out[k] = {"rate": top_rate(s_, lab, ww, q), "base": wmean(lab, ww), "lift": top_rate(s_, lab, ww, q) / wmean(lab, ww),
                      "ci95": [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))]}
        return out
    tail = {"all": tails_for(np.ones(len(y), bool)), "business": tails_for(bus)}
    res["tail_lifts_lco"] = tail
    up_ok = tail["business"]["top20_2x"]["ci95"][0] > 1.0
    low_ceiling_ok = tail["business"]["bottom20_2x"]["ci95"][1] < 1.0
    flop_ok = prob_methods["flop"] != "base_business" and tail["business"]["bottom20_flop"]["ci95"][0] > 1.0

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

    # ---- tables, shifts and residual spread for the shipped model
    table_all = make_table(oof[chosen]["lr"], y, w)
    table_bus = make_table(oof[chosen]["lr"][bus], y[bus], w[bus])
    shifts = {k: logit_shift(oof[mlog][k][bus], (o2 if k == "p2x" else of)[bus], w[bus]) for k in ("p2x", "pflop")}
    resid = y - oof[chosen]["lr"]
    def wsd(r, ww):
        return math.sqrt(wmean((r - wmean(r, ww)) ** 2, ww))
    rsd = {"all": wsd(resid, w), "business": wsd(resid[bus], w[bus]), "general": wsd(resid[~bus], w[~bus])}

    def ship_one(tgt, lr_vals, X):
        meth, key, kk = prob_methods[tgt], ("p_2x" if tgt == "2x" else "p_flop"), ("p2x" if tgt == "2x" else "pflop")
        if meth == "table_business":
            return table_lookup(table_bus, lr_vals, key)
        if meth == "table_all":
            return table_lookup(table_all, lr_vals, key)
        if meth.startswith("logistic"):
            z = bf.lg[tgt][mlog][0] + X @ bf.lg[tgt][mlog][1] + (shifts[kk] if meth == "logistic_business_shift" else 0.0)
            return sigmoid(z)
        lab_ = o2 if tgt == "2x" else of
        return np.full(len(np.atleast_1d(lr_vals)), wmean(lab_[bus], w[bus]))

    def ship_probs(lr_vals, X):
        """Shipped P(2x), P(flop) (numpy reference for the proto)."""
        return ship_one("2x", lr_vals, X), ship_one("flop", lr_vals, X)

    final_lr = coef[0] + Xc @ coef[1]
    final_p2, final_pf = ship_probs(final_lr, Xc)
    od_rank = rscore  # ranking score used for the tails
    lrq = wquantile(final_lr, w, [0.1, 0.2, 0.5, 0.8, 0.9]).tolist()
    lrq_b = wquantile(final_lr[bus], w[bus], [0.1, 0.2, 0.5, 0.8, 0.9]).tolist()

    # ---- NukeIt long check (model trained on all competitor items; NukeIt never in training)
    prn = predict_bundle(bf, Xn)
    nk = nuk[["item_id", "video_id", "lr", "is_outlier_2x", "is_flop", "split_time", "age_lt30", "title",
              "pillar_mode", "route_mode", "vein_mode"]].copy()
    nk["prior_score"] = Xn @ wprior
    for m in ("P", "L", "S", "S2", "G"):
        nk[f"pred_{m}"] = prn[m]["lr"]
    nk["pred_chosen"] = coef[0] + Xn @ coef[1]
    nk["p2x_chosen"], nk["pflop_chosen"] = ship_probs(nk.pred_chosen.values, Xn)
    b1_all, _ = fit_b1(Kpop, ypop, chpop)
    nk["kw_B1"] = b1_all.predict(nuk[KW].values.astype(float))
    POSTHOC = {"twjVzCNhnME": 87, "Va2KQnDwaHc": 75, "KS7AELgcSwA": 68, "3WdBlJcdeSo": 57, "YMZel6EypZM": 66,
               "SmKv0HxcIvE": 52, "0mmOUEluVG4": 47, "7wi1If5Xz1g": 37, "dll7jEI4cBA": 26}
    nk["agent2_posthoc_score"] = nk.video_id.map(POSTHOC)
    for d_ in DRV:
        nk[d_] = nuk[d_].values
    nk.to_csv(ROOT / "data/nukeit_predictions.csv", index=False)

    ncheck = {}
    for m in ("P", "L", "S", "S2", "G", "chosen"):
        col = "prior_score" if m == "P" else f"pred_{m}"
        ncheck[m] = sp_ci(nk[col].values, nk.lr.values)
    ok = (nk.age_lt30 == 0).values
    ncheck["chosen_excluding_under_30_days"] = sp_ci(nk.pred_chosen.values[ok], nk.lr.values[ok])
    ncheck["P_excluding_under_30_days"] = sp_ci(nk.prior_score.values[ok], nk.lr.values[ok])
    ncheck["B1_keywords"] = sp_ci(nk.kw_B1.values, nk.lr.values)
    ncheck["diff_chosen_minus_P"] = sp_diff_ci(nk.pred_chosen.values, nk.prior_score.values, nk.lr.values)
    ph = nk.agent2_posthoc_score.notna().values
    ncheck["nine_videos_blind_prior"] = sp_ci(nk.prior_score.values[ph], nk.lr.values[ph])
    ncheck["nine_videos_agent2_posthoc"] = sp_ci(nk.agent2_posthoc_score.values[ph], nk.lr.values[ph])
    ncheck["nine_videos_blind_vs_posthoc_scores"] = fast_spearman(nk.prior_score.values[ph], nk.agent2_posthoc_score.values[ph])
    ncheck["mean_pred_p2x"] = float(nk.p2x_chosen.mean())
    ncheck["actual_2x_share"] = float(nk.is_outlier_2x.mean())
    ncheck["mean_pred_pflop"] = float(nk.pflop_chosen.mean())
    ncheck["actual_flop_share"] = float(nk.is_flop.mean())
    ncheck["auc_2x_chosen"] = wauc(nk.is_outlier_2x.values, nk.pred_chosen.values, np.ones(15))
    ncheck["auc_flop_chosen"] = wauc(nk.is_flop.values, -nk.pred_chosen.values, np.ones(15))
    ncheck["auc_2x_P"] = wauc(nk.is_outlier_2x.values, nk.prior_score.values, np.ones(15))
    nres = nk.lr.values - nk.pred_chosen.values
    ncheck["residual_sd"] = float(np.std(nres, ddof=1))
    ncheck["mean_residual"] = float(np.mean(nres))
    ncheck["rows"] = nk[["title", "lr", "prior_score", "pred_chosen", "p2x_chosen", "pflop_chosen", "pred_P",
                         "agent2_posthoc_score", "age_lt30", "split_time", "vein_mode", "pillar_mode"]].to_dict(orient="records")
    res["nukeit_long_check"] = ncheck
    log("NukeIt long", {k: v for k, v in ncheck.items() if k not in ("rows",)})

    # ---- Shorts check (NukeIt standalone Shorts; separate scale)
    ys, o2s, ofs = sho.lr.values, sho.is_outlier_2x.values.astype(float), sho.is_flop.values.astype(float)
    srt = sho.merge(sh[["id", "upload_rank", "date_estimated"]].rename(columns={"id": "video_id", "upload_rank": "s_rank"}),
                    on="video_id", how="left")
    Ps_short = Xs_ @ wprior_s
    Ps_long = Xs_ @ wprior
    s_lr = coef[0] + Xs_ @ coef[1]
    one = np.ones(len(ys))
    scheck = {"n": int(len(ys)), "base_rate_2x": float(o2s.mean()), "base_rate_flop": float(ofs.mean()),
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
    # refit on Shorts: D1-D12 + flags, blocked time CV (5 contiguous blocks); alpha and pull chosen by inner blocked CV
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
    edges = np.quantile(Ps_short, [0, 1 / 3, 2 / 3, 1])
    srows = []
    for k in range(3):
        m = (Ps_short >= edges[k] - 1e-12) & ((Ps_short < edges[k + 1]) if k < 2 else (Ps_short <= edges[k + 1] + 1e-12))
        q = np.quantile(ys[m], [0.1, 0.5, 0.9])
        srows.append({"score_lo": float(edges[k]), "score_hi": float(edges[k + 1]), "score_mean": float(Ps_short[m].mean()),
                      "n": int(m.sum()), "p_2x": float(o2s[m].mean()), "p_flop": float(ofs[m].mean()),
                      "mult_p10": float(np.exp(q[0])), "mult_p50": float(np.exp(q[1])), "mult_p90": float(np.exp(q[2]))})
    scheck["prior_tertile_table"] = srows
    edges_l = np.quantile(s_lr, [0, 1 / 3, 2 / 3, 1])
    lrows = []
    for k in range(3):
        m = (s_lr >= edges_l[k] - 1e-12) & ((s_lr < edges_l[k + 1]) if k < 2 else (s_lr <= edges_l[k + 1] + 1e-12))
        q = np.quantile(ys[m], [0.1, 0.5, 0.9])
        lrows.append({"pred_lr_lo": float(edges_l[k]), "pred_lr_hi": float(edges_l[k + 1]), "pred_lr_mean": float(s_lr[m].mean()),
                      "n": int(m.sum()), "p_2x": float(o2s[m].mean()), "p_flop": float(ofs[m].mean()),
                      "mult_p10": float(np.exp(q[0])), "mult_p50": float(np.exp(q[1])), "mult_p90": float(np.exp(q[2]))})
    scheck["long_model_tertile_table"] = lrows
    qall = np.quantile(ys, [0.1, 0.5, 0.9])
    scheck["all_shorts_multiples_p10_p50_p90"] = np.exp(qall).tolist()
    scheck["lr_sd"] = float(np.std(ys, ddof=1))
    ch_lr = coefs[rule_pick][0] + Xs_ @ coefs[rule_pick][1]
    scheck["challenger_on_shorts"] = sp_ci(ch_lr, ys)
    scheck["challenger_minus_shorts_prior"] = sp_diff_ci(ch_lr, Ps_short, ys)
    res["shorts_check"] = scheck
    log("Shorts", {k: v for k, v in scheck.items() if k not in ("single_feature_spearman", "refit_hp", "prior_tertile_table", "long_model_tertile_table")})

    # ---- channel medians for NukeIt (recomputed from the inputs)
    lf = pd.read_csv(TF / "inputs/longform_exact_2026-11-11.csv")
    st = pd.read_csv(TF / "inputs/shorts_timeline_2026-11-11.csv")
    lf["upload_date"] = pd.to_datetime(lf.upload_date)
    recent = lf[lf.upload_date >= pd.Timestamp("2026-11-11") - pd.Timedelta(days=90)]
    st_sorted = st.sort_values("list_index")
    standalone = st_sorted[st_sorted.promo_of_longform.isna()]
    medians = {
        "long_all_time": {"value": float(lf.views.median()), "n": int(len(lf)),
                          "definition": "median views of all 15 NukeIt long videos (exact file, views as of 11 Nov 2026)"},
        "long_recent": {"value": float(recent.views.median()), "n": int(len(recent)), "videos": recent.short_name.tolist(),
                        "definition": "median views of long videos uploaded in the 90 days before 11 Nov 2026"},
        "shorts_recent_all": {"value": float(st_sorted.head(13).views.median()), "n": 13,
                              "definition": "median views of the newest 13 Shorts, promos included (01_our_videos.md rule)"},
        "shorts_recent_standalone": {"value": float(standalone.head(13).views.median()), "n": 13,
                                     "definition": "median views of the newest 13 standalone Shorts (no promos)"},
        "shorts_standalone_pool": {"value": float(sh.chan_med.iloc[0]), "n": int(len(sh)),
                                   "definition": "median of the standalone Shorts baseline pool used for lr_chan in shorts_table"},
    }
    res["channel_medians"] = medians

    # ---- self-check rows: sklearn reference predictions for 15 competitor and 5 NukeIt rows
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
        sk_p = []
        for tgt, kk in (("2x", "p2x"), ("flop", "pflop")):
            meth = prob_methods[tgt]
            if meth.startswith("logistic"):
                m_, bl, pc, pd_ = bf.lgm[tgt]
                if mlog == "L":
                    z = float(m_.decision_function(Xs1)[0])
                elif mlog == "P":
                    z = pc + pd_ * P1
                else:
                    z = bl * float(m_.decision_function(Xs1)[0]) + (1 - bl) * (pc + pd_ * P1)
                z += shifts[kk] if meth == "logistic_business_shift" else 0.0
                sk_p.append(float(sigmoid(z)))
            else:
                sk_p.append(float(np.atleast_1d(ship_one(tgt, np.array([sk_lr]), X1))[0]))
        p2, pf = sk_p
        rng_tab = table_bus
        selfcheck.append({"source": src_, "item_id": iid, "x": [float(v) for v in x], "pred_lr": sk_lr,
                          "p_2x": p2, "p_flop": pf,
                          "mult_p10": float(table_lookup(rng_tab, sk_lr, "mult_p10")),
                          "mult_p90": float(table_lookup(rng_tab, sk_lr, "mult_p90"))})
        npl = float(coef[0] + x @ coef[1])
        assert abs(npl - sk_lr) < 1e-9, (npl, sk_lr)

    # ---- export weights_v1.json
    ref_means = (w[:, None] * Xc).sum(0) / w.sum()
    wl = res["lco"]["all"]["weighted"]
    wb = res["lco"]["business"]["weighted"]
    wt = res["time_split"]["all"]["weighted"]
    conf = {
        "never": "Certain or Sure is never used",
        "measure": "the predicted lr of the shipped model, against its quantiles over the business-channel training topics "
                   "(P(2x) rises with it, so the top tail is the 'better chance of a big hit' tail)",
        "lr_quantiles_business": {"p10": lrq_b[0], "p20": lrq_b[1], "p50": lrq_b[2], "p80": lrq_b[3], "p90": lrq_b[4]},
        "upper_tail_beat_chance": bool(up_ok), "low_ceiling_beat_chance": bool(low_ceiling_ok), "flop_tail_beat_chance": bool(flop_ok),
        "low_if": "unclear = 1; or predicted lr between p20 and p80 (an ordinary topic for the model); or it is in a tail "
                  "that did not beat chance on business channels in the back-test",
        "medium_if": "unclear = 0 and predicted lr >= p80 with upper_tail_beat_chance, or predicted lr <= p20 with low_ceiling_beat_chance",
        "high_if": "Medium AND predicted lr >= p90 AND the caller confirms demand proof (a 3x outlier on the same object in the last "
                   "12 months) AND the saturation verdict is not SATURATED (agent 2 rule, 02 section 1.0). The model alone never gives High.",
        "tail_lifts": tail}
    weights = {
        "version": "v1.0",
        "model_id": f"tf_long_{chosen}_v1",
        "trained_on": "2026-11-14; 845 blind-labelled long videos from 28 Tamil competitor channels (14 business, 14 general), "
                      "sampled by lr quintile and reweighted to the 7,962-video population",
        "n_rows": int(len(y)),
        "target": "lr = ln(views / median views of the same channel's 20 nearest uploads); multiple = exp(lr)",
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
                "pull_note": "S2: ridge whose penalty pulls the standardised coefficients toward b x prior weights (lambda chosen by grouped CV "
                             "from 1 to 10,000). Tags and gates have a prior of 0, so for them the pull is toward 0.",
                "blend_factor": hp_f["blend"],
                "blend_note": "S (simple blend): final = blend x learned + (1 - blend) x prior; CV chose this blend. Kept for reference; "
                              "the shipped model is the one named in chosen_model."},
            "standardisation": {"mean": [float(v) for v in bf.mu], "sd": [float(v) for v in bf.sd],
                                "note": "used only inside training; the coefficients above are already on the raw scale"},
            "reference_means": [float(v) for v in ref_means],
            "reference_note": "population-weighted mean of each feature; driver push = coefficient x (value - reference)",
            "pred_lr_quantiles_training": {"p10": lrq[0], "p20": lrq[1], "p50": lrq[2], "p80": lrq[3], "p90": lrq[4]},
            "residual_sd": rsd,
            "residual_sd_nukeit_15": ncheck["residual_sd"],
            "probabilities": prob_methods,
            "base_rates_business": {"p_2x": wmean(o2[bus], w[bus]), "p_flop": wmean(of[bus], w[bus])},
            "base_rates_all": {"p_2x": wmean(o2, w), "p_flop": wmean(of, w)},
            "range_table": "calibration_table_business",
            "calibration_table": table_all,
            "calibration_table_business": table_bus,
            "calibration_note": "bins of out-of-fold (leave-channel-out) predicted lr; p_2x and p_flop population-weighted and made monotone (PAV); "
                                "mult_p10/p50/p90 are weighted percentiles of actual views over the channel's usual. Look up by linear "
                                "interpolation on pred_lr_mean, clamped at the ends.",
            "logistic_2x": {"intercept": float(bf.lg["2x"][mlog][0]), "coefficients": [float(v) for v in bf.lg["2x"][mlog][1]],
                            "business_shift": shifts["p2x"]},
            "logistic_flop": {"intercept": float(bf.lg["flop"][mlog][0]), "coefficients": [float(v) for v in bf.lg["flop"][mlog][1]],
                              "business_shift": shifts["pflop"]},
            "logistic_note": f"model {mlog} logistic (blend 2x {hp_f['blend2']}, flop {hp_f['blendf']}); used only when probabilities starts with logistic",
        },
        "prior": {
            "long_weights": dict(zip(DRV, W_LONG)), "shorts_weights": dict(zip(DRV, W_SHORT)),
            "formula": "score (0 to 100) = sum(weight x D score 0 to 3) / 3, minus penalty_generic if tips_or_warning_list = 1",
            "penalty_generic": PENALTY, "bands": {"strong": 70, "good": 55, "weak": 40},
            "gates": {"G1_fit": "D2 >= 2 and D4 >= 2 for long-form; a foreign subject needs an Indian or Tamil wallet stake",
                      "G2_safety": "no policy debate without a money mechanism; no forecast settled before publish; no stock tips, fan wars, defamation",
                      "G3_data": "core numbers checkable against primary sources",
                      "G4_format": "D4 <= 1 or the answer fits in 60 seconds: make it a Short"}},
        "shorts": {
            "model": "no fitted Shorts model; P(2x), P(flop) and the range are NukeIt's own standalone-Shorts base rates",
            "base_rate_2x": scheck["base_rate_2x"], "base_rate_flop": scheck["base_rate_flop"],
            "multiples_p10_p50_p90": scheck["all_shorts_multiples_p10_p50_p90"],
            "prior_score_tertile_table": srows, "long_model_tertile_table": lrows,
            "spearman_shorts_prior": scheck["shorts_prior"]["spearman"],
            "spearman_long_model_on_shorts": scheck["long_chosen_model_on_shorts"]["spearman"]},
        "challenger": {"model": rule_pick, "why_not_shipped": "stage 2 guard: ranks NukeIt long videos worse than the prior; competitor back-test cannot separate them", "intercept": float(coefs[rule_pick][0]), "coefficients": [float(v) for v in coefs[rule_pick][1]], "lco_weighted_spearman": res["lco"]["all"]["weighted"][rule_pick]["spearman"], "nukeit_long_spearman": fast_spearman(nk_rule, nk_lr), "use": "compare against the shipped model when NukeIt's own logged predictions accrue (retrain, 05 section 4.6)"},
        "channel_medians": {k: v["value"] for k, v in medians.items()},
        "channel_median_definitions": {k: v["definition"] for k, v in medians.items()},
        "default_usual": {"long": "long_recent", "short": "shorts_recent_standalone"},
        "confidence_rule": conf,
        "backtest_summary": {
            "lco_weighted_spearman": wl[chosen]["spearman"], "lco_weighted_spearman_ci95": res["lco"]["all"]["ci95_weighted"][chosen]["spearman"],
            "lco_pair_concordance": wl[chosen]["pair_concordance"],
            "lco_pair_concordance_ci95": res["lco"]["all"]["ci95_weighted"][chosen]["pair_concordance"],
            "lco_pair_concordance_clear_2x_gap": wl[chosen]["pair_concordance_clear_2x_gap"],
            "lco_within_channel_auc_2x": wl[chosen]["within_channel_auc_2x"],
            "lco_within_channel_auc_flop": wl[chosen]["within_channel_auc_flop"],
            "lco_r2_oos": wl[chosen]["r2"], "lco_business_spearman": wb[chosen]["spearman"],
            "time_split_weighted_spearman": wt[chosen]["spearman"], "time_split_r2_oos": wt[chosen]["r2"],
            "base_2x_rate_all": res["lco"]["all"]["base_rate_2x_weighted"], "base_2x_rate_business": res["lco"]["business"]["base_rate_2x_weighted"],
            "nukeit_long_spearman": ncheck["chosen"]["spearman"], "nukeit_long_n": 15,
            "shorts_long_model_spearman": scheck["long_chosen_model_on_shorts"]["spearman"], "shorts_n": 130},
        "selfcheck": {"tolerance": 1e-6, "rows": selfcheck},
        "provenance": {
            "features": "E: blind labels by 3 labellers (model/labels), merged in train.py; batch offsets from the 45 anchors; vein merge by label counts only",
            "long": f"E: train.py; leave-channel-out and time-split back-tests in backtest_results.json; stage 1 rule ({rule}) picked {rule_pick}; stage 2 guard fired = {guard_fires}; shipped {chosen}",
            "long.probabilities": "E: " + res["probability_method"]["rule"] + f"; chosen {prob_methods}",
            "long.calibration_table": "E: out-of-fold leave-channel-out predictions on 845 competitor items, population-weighted",
            "long.residual_sd_nukeit_15": "E but tiny n: 15 NukeIt long videos, 2 under 30 days old",
            "prior": "I: agent 2 weights from research/reports/02_psychology_algorithm.md section 1.0 (not fitted; tuned by agent 2 on NukeIt hits)",
            "shorts": "E: 130 NukeIt standalone Shorts (shorts_table.csv); no score beat chance, so base rates only; era effect (recent collapse) not modelled",
            "channel_medians": "E: recomputed in train.py from inputs/longform_exact_2026-11-11.csv and inputs/shorts_timeline_2026-11-11.csv",
            "confidence_rule": "I: rule written in train.py; the tail checks are E from the leave-channel-out back-test (tail_lifts)"},
    }
    res["confidence_rule"] = conf
    with open(ROOT / "weights_v1.json", "w", encoding="utf-8") as f:
        json.dump(jsonable(weights, nd=None), f, indent=1, ensure_ascii=False)

    # ---- OOF predictions file
    od = comp[["item_id", "video_id", "channel", "group", "lr", "is_outlier_2x", "is_flop", "weight", "split_time", "is_anchor"]].copy()
    for m, pr in oof.items():
        od[f"lco_{m}"] = pr["lr"]
    od["lco_shipped_p2x_business"] = cand[prob_methods["2x"]]["p2x"]
    od["lco_shipped_pflop_business"] = cand[prob_methods["flop"]]["pflop"]
    od["prior_score"] = Pc
    od["tail_rank_score"] = od_rank
    for m in ("P", "L", "S", "S2", "G", "B1"):
        od[f"time_{m}"] = tpred[m]["lr"]
    od["final_pred_lr"] = final_lr
    od["final_p2x"] = final_p2
    od.to_csv(ROOT / "data/oof_predictions.csv", index=False)

    res["coefficients_final"] = {"features": FEATS, "chosen": dict(zip(FEATS, [float(v) for v in coef[1]])),
                                 "learned_ridge": dict(zip(FEATS, [float(v) for v in bf.L_coef])),
                                 "prior_scaled": dict(zip(FEATS, [float(v) for v in bf.P_b * wprior])),
                                 "intercept": float(coef[0])}
    res["runtime_seconds"] = time.time() - T0
    with open(ROOT / "backtest_results.json", "w", encoding="utf-8") as f:
        json.dump(jsonable(res), f, indent=1, ensure_ascii=False)
    log("done")


if __name__ == "__main__":
    sys.exit(main())

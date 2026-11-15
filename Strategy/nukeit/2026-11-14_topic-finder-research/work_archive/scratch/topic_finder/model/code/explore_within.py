"""Exploration (report only): within-channel upper-tail checks for P, S2, L on the v1 OOF file."""
import math
import numpy as np
import pandas as pd
from pathlib import Path

M = Path(__file__).resolve().parent.parent
od = pd.read_csv(M / "data/oof_predictions.csv")
LN2 = math.log(2)


def wq(x, w, q):
    o = np.argsort(x, kind="mergesort")
    xs, ws = x[o], w[o]
    cw = (np.cumsum(ws) - 0.5 * ws) / ws.sum()
    return np.interp(q, cw, xs)


def wm(x, w):
    return float((x * w).sum() / w.sum())


def centre(s, w, ch, ref):
    out = np.zeros(len(s))
    for c in np.unique(ch):
        k = ch == c
        r = k & ref
        out[k] = s[k] - wm(s[r], w[r])
    return out


def own_top(s, w, ch, q=0.8):
    sel = np.zeros(len(s), bool)
    for c in np.unique(ch):
        k = np.where(ch == c)[0]
        thr = wq(s[k], w[k], q)
        sel[k[s[k] >= thr - 1e-12]] = True
    return sel


def report(name, s, lab, w, ch, ref):
    base = wm(lab, w)
    sc = centre(s, w, ch, ref)
    thr = wq(sc, w, 0.8)
    m = sc >= thr - 1e-12
    sel = own_top(s, w, ch)
    rng = np.random.default_rng(1)
    chs = np.unique(ch)
    ib = {c: np.where(ch == c)[0] for c in chs}
    a, b = [], []
    for _ in range(1000):
        idx = np.concatenate([ib[c] for c in rng.choice(chs, len(chs))])
        bb = wm(lab[idx], w[idx])
        t = wq(sc[idx], w[idx], 0.8)
        mm = sc[idx] >= t - 1e-12
        a.append(wm(lab[idx][mm], w[idx][mm]) / bb)
        ss = sel[idx]
        b.append(wm(lab[idx][ss], w[idx][ss]) / bb)
    print(f"{name:28s} base {base:.3f} centred top20 {wm(lab[m], w[m]):.3f} lift {wm(lab[m], w[m]) / base:.2f} "
          f"{np.percentile(a, [2.5, 97.5]).round(2)} | own top20 {wm(lab[sel], w[sel]):.3f} rest {wm(lab[~sel], w[~sel]):.3f} "
          f"lift {wm(lab[sel], w[sel]) / base:.2f} {np.percentile(b, [2.5, 97.5]).round(2)}")


for grp in ("business", "all"):
    B = od if grp == "all" else od[od.group == grp]
    B = B.reset_index(drop=True)
    lab, w, ch = B.is_outlier_2x.values.astype(float), B.weight.values, B.channel.values
    allref = np.ones(len(B), bool)
    for mname in ("lco_P", "lco_S2", "lco_L"):
        report(f"LCO {grp} {mname}", B[mname].values if mname != "lco_P" else B.prior_score.values, lab, w, ch, allref)
    te = (B.split_time == "test").values
    for mname, col in (("time P", "prior_score"), ("time S2", "time_S2"), ("time L", "time_L")):
        s = B[col].values
        sc = centre(s, w, ch, ~te)  # centre by the channel's older rows
        base = wm(lab[te], w[te])
        thr = wq(sc[te], w[te], 0.8)
        m = sc[te] >= thr - 1e-12
        thr2 = wq(s[te], w[te], 0.8)
        m2 = s[te] >= thr2 - 1e-12
        print(f"TIME {grp} {mname:8s} n {te.sum()} base {base:.3f} centred-by-older top20 {wm(lab[te][m], w[te][m]):.3f} "
              f"lift {wm(lab[te][m], w[te][m]) / base:.2f}; pooled top20 lift {wm(lab[te][m2], w[te][m2]) / base:.2f}")

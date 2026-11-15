"""Variant check: S2 and L on drivers, flags and gates only (no pillar, route or vein dummies).
Reason (stated before running): pillar, route and vein effects are measured against each channel's own topic mix,
so they may not transfer from general channels to a business channel. Report only; train.py makes the final call."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

M = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(M))
import train as T  # noqa: E402

items = pd.read_csv(M / "data/labels_merged.csv", keep_default_na=False)
for c in T.DRV + T.FLAGS + ["unclear", "lr", "weight", "is_outlier_2x", "is_flop"] + [c for c in items.columns if c.startswith(("pillar_", "route_", "vein_")) and not c.endswith("_mode")]:
    items[c] = pd.to_numeric(items[c], errors="coerce")
comp = items[items.source == "competitor_long"].reset_index(drop=True)
nuk = items[items.source == "nukeit_long"].reset_index(drop=True)
sho = items[items.source == "nukeit_short"].reset_index(drop=True)
vein_keep = ['rise_fall', 'local_business_earnings', 'tech_startups', 'x_vs_y', 'money_systems', 'politics_policy',
             'history_geopolitics', 'cinema_celebrity', 'crime_scam']
F = T.make_features(comp, vein_keep)
FEATS = list(F.columns)
sub = [f for f in FEATS if not f.startswith(("pillar_", "route_", "vein_"))]
js = [FEATS.index(f) for f in sub]
Xc = F.values.astype(float)[:, js]
Xn = T.make_features(nuk, vein_keep).values.astype(float)[:, js]
Xs = T.make_features(sho, vein_keep).values.astype(float)[:, js]
wp = T.prior_vector(FEATS, T.W_LONG)[js]
y, o2, of, w, ch = comp.lr.values, comp.is_outlier_2x.values.astype(float), comp.is_flop.values.astype(float), comp.weight.values, comp.channel.values
grp = comp.group.values
oof = {"S2d": np.zeros(len(y)), "Ld": np.zeros(len(y))}
for c in np.unique(ch):
    te = ch == c
    hp = T.choose_hp(Xc[~te], y[~te], o2[~te], of[~te], w[~te], ch[~te], wp)
    b = T.fit_bundle(Xc[~te], y[~te], o2[~te], of[~te], w[~te], wp, hp)
    p = T.predict_bundle(b, Xc[te])
    oof["S2d"][te], oof["Ld"][te] = p["S2"]["lr"], p["L"]["lr"]
for nm, mask in (("all", np.ones(len(y), bool)), ("business", grp == "business")):
    for m in oof:
        pm = T.point_metrics(y[mask], o2[mask], of[mask], w[mask], ch[mask], {"lr": oof[m][mask]})
        print("LCO", nm, m, {k: round(v, 3) for k, v in pm.items()})
trm = (comp.split_time == "train").values
hp = T.choose_hp(Xc[trm], y[trm], o2[trm], of[trm], w[trm], ch[trm], wp)
b = T.fit_bundle(Xc[trm], y[trm], o2[trm], of[trm], w[trm], wp, hp)
p = T.predict_bundle(b, Xc[~trm])
for m, k in (("S2d", "S2"), ("Ld", "L")):
    pm = T.point_metrics(y[~trm], o2[~trm], of[~trm], w[~trm], ch[~trm], {"lr": p[k]["lr"]})
    print("TIME", m, {k_: round(v, 3) for k_, v in pm.items()})
hp = T.choose_hp(Xc, y, o2, of, w, ch, wp)
b = T.fit_bundle(Xc, y, o2, of, w, wp, hp)
pn = T.predict_bundle(b, Xn)
print("final hp", {k: v for k, v in hp.items() if k != "inner_mse"})
print("NukeIt S2d", T.fast_spearman(pn["S2"]["lr"], nuk.lr.values), "Ld", T.fast_spearman(pn["L"]["lr"], nuk.lr.values))
ps = T.predict_bundle(b, Xs)
print("Shorts S2d", T.fast_spearman(ps["S2"]["lr"], sho.lr.values))
print(dict(zip(sub, np.round(b.S2_coef, 4))))

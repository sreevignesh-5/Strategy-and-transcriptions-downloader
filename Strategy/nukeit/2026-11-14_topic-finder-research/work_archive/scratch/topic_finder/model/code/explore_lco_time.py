"""Exploration (report only): leave-channel-out AND forward in time (train on other channels' older rows,
test on the held-out channel's newest rows). This matches deployment: NukeIt is never in training and we
score its future topics."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

M = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(M))
import train as T  # noqa: E402

items = pd.read_csv(M / "data/labels_merged.csv", keep_default_na=False)
comp = items[items.source == "competitor_long"].reset_index(drop=True)
num = [c for c in comp.columns if c in T.DRV + T.FLAGS + ["unclear", "lr", "weight", "is_outlier_2x", "is_flop"]
       or c.startswith(("pillar_", "route_", "vein_")) and not c.endswith("_mode")]
for c in num:
    comp[c] = pd.to_numeric(comp[c])
vc = comp.vein_mode.value_counts()
vein_keep = [v for v in T.VEINS if v != "other" and vc.get(v, 0) >= T.VEIN_MIN]
F = T.make_features(comp, vein_keep)
X = F.values.astype(float)
FEATS = list(F.columns)
wp = T.prior_vector(FEATS, T.W_LONG)
y, o2, of = comp.lr.values, comp.is_outlier_2x.values.astype(float), comp.is_flop.values.astype(float)
w, ch, grp = comp.weight.values.astype(float), comp.channel.values, comp.group.values
trm = (comp.split_time == "train").values
pred = {m: np.full(len(y), np.nan) for m in ("P", "S2", "L")}
for c in np.unique(ch):
    tr = (ch != c) & trm
    te = (ch == c) & ~trm
    hp = T.choose_hp(X[tr], y[tr], o2[tr], of[tr], w[tr], ch[tr], wp)
    b = T.fit_bundle(X[tr], y[tr], o2[tr], of[tr], w[tr], wp, hp)
    pr = T.predict_bundle(b, X[te])
    for m in pred:
        pred[m][te] = pr[m]["lr"] if m != "P" else X[te] @ wp
te = ~trm
for name, mask in (("all", te), ("business", te & (grp == "business"))):
    preds = {m: {"lr": pred[m][mask]} for m in pred}
    preds["P"]["rank"] = pred["P"][mask]
    for m in pred:
        pm = T.point_metrics(y[mask], o2[mask], of[mask], w[mask], ch[mask], preds[m])
        print(name, m, {k: round(pm[k], 3) for k in ("spearman", "pair_concordance", "within_channel_auc_2x", "within_channel_auc_flop")})
    ci = T.boot_metrics(y[mask], o2[mask], of[mask], w[mask], ch[mask], preds, nboot=1000)
    for m in ("S2", "L"):
        print(name, m, "minus P", {k: [round(v, 3) for v in ci[m][k]] for k in ci[m] if "diff_vs_P" in k})

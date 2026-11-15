"""Audit: tf_model_proto.py against the trained model on every row, 3.11 syntax, error handling, wording."""
import ast
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

M = Path(__file__).resolve().parent.parent
src = (M / "tf_model_proto.py").read_text(encoding="utf-8")
ast.parse(src, feature_version=(3, 11))
print("ast.parse feature_version 3.11: OK")
imports = sorted({n.names[0].name for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Import)} |
                 {n.module for n in ast.walk(ast.parse(src)) if isinstance(n, ast.ImportFrom)})
print("imports:", imports)
print("'certain' or 'sure' in code strings:", re.findall(r"(?i)\b(certain|sure|guarantee)\w*", src))

spec = importlib.util.spec_from_file_location("proto", M / "tf_model_proto.py")
proto = importlib.util.module_from_spec(spec)
spec.loader.exec_module(proto)
W = proto.load_weights(str(M / "weights_v1.json"))

# rebuild training features with train.py's own functions (imported from the audit rerun copy)
sys.path.insert(0, str(M / "audit/rerun"))
import train  # noqa: E402

items = pd.read_csv(M / "data/labels_merged.csv", keep_default_na=False)
for c in train.DRV + train.FLAGS + ["unclear"] + [c for c in items.columns if c.startswith(("pillar_", "route_", "vein_"))]:
    if c in items.columns and not c.endswith("_mode"):
        items[c] = pd.to_numeric(items[c], errors="coerce")
vein_keep = [f[5:] for f in W["features"] if f.startswith("vein_")]
comp = items[items.source == "competitor_long"].reset_index(drop=True)
nuk = items[items.source == "nukeit_long"].reset_index(drop=True)
Xc = train.make_features(comp, vein_keep)
assert list(Xc.columns) == W["features"], "feature order differs"
od = pd.read_csv(M / "data/oof_predictions.csv")
od = od.set_index("item_id").loc[comp.item_id]
worst = {"lr": 0.0, "p2x": 0.0}
for i, x in enumerate(Xc.values.tolist()):
    core = proto.core_from_x(x, W)
    worst["lr"] = max(worst["lr"], abs(core["pred_lr"] - od.final_pred_lr.values[i]))
    worst["p2x"] = max(worst["p2x"], abs(core["p_2x"] - od.final_p2x.values[i]))
print("845 competitor rows, proto vs train.py final model: max |diff|", worst)
nkp = pd.read_csv(M / "data/nukeit_predictions.csv").set_index("item_id").loc[nuk.item_id]
Xn = train.make_features(nuk, vein_keep)
d1 = max(abs(proto.core_from_x(x, W)["pred_lr"] - v) for x, v in zip(Xn.values.tolist(), nkp.pred_chosen.values))
d2 = max(abs(proto.core_from_x(x, W)["p_2x"] - v) for x, v in zip(Xn.values.tolist(), nkp.p2x_chosen.values))
print("15 NukeIt rows: max |diff| lr", d1, "p2x", d2)

# integer-only rows (non-anchors, none of the offset-corrected drivers fractional?)
frac = (comp[train.DRV] % 1 != 0).any(axis=1)
print("competitor rows with fractional (offset-corrected or averaged) driver values:", int(frac.sum()), "of", len(comp))

# error handling
base = dict(proto.EXAMPLE)
cases = {"missing D3": {k: v for k, v in base.items() if k != "D3"}, "D1 as '2'": {**base, "D1": "2"}, "D1 as 2.0": {**base, "D1": 2.0},
         "D1 = 4": {**base, "D1": 4}, "flag True": {**base, "forecast": True}, "vein typo": {**base, "vein": "FMCG"},
         "missing pillar": {k: v for k, v in base.items() if k != "pillar"}, "unclear missing": {k: v for k, v in base.items() if k != "unclear"}}
for name, cnd in cases.items():
    try:
        proto.predict(cnd, W)
        print(f"  {name}: NO ERROR (accepted)")
    except Exception as e:
        print(f"  {name}: {type(e).__name__}: {str(e)[:140]}")
for name, kw in {"fmt='Long'": {"fmt": "Long"}, "fmt='shorts'": {"fmt": "shorts"}, "usual=0": {"usual": 0}, "usual=-5": {"usual": -5},
                 "usual='42000'": {"usual": "42000"}}.items():
    try:
        r = proto.predict(base, W, **kw)
        print(f"  {name}: accepted, format={r['format']} views_mid={r['views_mid']}")
    except Exception as e:
        print(f"  {name}: {type(e).__name__}: {str(e)[:120]}")

# confidence: every reachable message; does any say certain
msgs = set()
for s in range(0, 101, 1):
    pass
rng = np.random.default_rng(0)
levels = {}
for _ in range(3000):
    cnd = {d: int(rng.integers(0, 4)) for d in proto.DRIVERS}
    cnd.update({f: int(rng.random() < 0.15) for f in proto.FLAGS})
    cnd.update({"pillar": str(rng.choice(proto.PILLARS)), "route": str(rng.choice(proto.ROUTES)), "vein": str(rng.choice(proto.VEINS))})
    for dp, sat in ((False, None), (True, "OPEN GAP"), (True, "SATURATED")):
        r = proto.predict(cnd, W, demand_proof=dp, saturation=sat)
        msgs.add((r["confidence"], r["confidence_reason"]))
        levels[r["confidence"]] = levels.get(r["confidence"], 0) + 1
print("confidence levels over random candidates:", levels)
for m_ in sorted(msgs):
    print("  ", m_)

# where do realistic NukeIt-like candidates land? use the 15 NukeIt blind-labelled rows
print("\nNukeIt rows: prior score, proto confidence (no demand proof), P(2x)")
for x, t in zip(Xn.values.tolist(), nkp.title.values):
    core = proto.core_from_x(x, W)
    sc = sum(W["prior"]["long_weights"][d] * x[W["features"].index(d)] for d in proto.DRIVERS) / 3 - 5 * x[W["features"].index("tips_or_warning_list")]
    lvl = "Medium" if core["pred_lr"] >= W["confidence_rule"]["lr_quantiles_business"]["p80"] else "Low"
    print(f"  {sc:5.1f}  {lvl:6s}  {core['p_2x']:.2f}  {t[:60]}")
# score range: training max vs typical candidates
P = (Xc.values @ np.array([W["long"]["components"]["prior"]["weights_raw"]]).T).ravel()
print("competitor prior score max", round(P.max(), 1), " share of competitor items >= 52:", round(float((P >= 52).mean()), 3))

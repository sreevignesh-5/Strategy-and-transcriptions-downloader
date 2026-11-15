"""v1.1 checks: proto vs train.py on all 860 rows, 3.11 syntax, imports, NukeIt confidence, input errors, rerun identity."""
import ast
import hashlib
import importlib.util
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

M = Path(__file__).resolve().parent.parent
src = (M / "tf_model_proto.py").read_text(encoding="utf-8")
ast.parse(src, feature_version=(3, 11))
print("ast.parse feature_version 3.11: OK")
r = subprocess.run([sys.executable, "-X", "utf8", str(M.parent / "research/fstring311_check.py"), str(M / "tf_model_proto.py")],
                   capture_output=True, text=True)
print("fstring311_check:", (r.stdout.strip() or "no output"), r.returncode)
tree = ast.parse(src)
imports = sorted({n.names[0].name for n in ast.walk(tree) if isinstance(n, ast.Import)} |
                 {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)})
print("imports:", imports)
print("'certain'/'sure'/'guarantee' in proto:", re.findall(r"(?i)\b(certain|sure|guarantee)\w*", src))

spec = importlib.util.spec_from_file_location("proto", M / "tf_model_proto.py")
proto = importlib.util.module_from_spec(spec)
spec.loader.exec_module(proto)
W = proto.load_weights(str(M / "weights_v1.json"))
sys.path.insert(0, str(M))
import train  # noqa: E402

items = pd.read_csv(M / "data/labels_merged.csv", keep_default_na=False)
for c in items.columns:
    if c in train.DRV + train.FLAGS + ["unclear"] or (c.startswith(("pillar_", "route_", "vein_")) and not c.endswith("_mode")):
        items[c] = pd.to_numeric(items[c])
vein_keep = [f[5:] for f in W["features"] if f.startswith("vein_")]
comp = items[items.source == "competitor_long"].reset_index(drop=True)
nuk = items[items.source == "nukeit_long"].reset_index(drop=True)
Xc = train.make_features(comp, vein_keep)
assert list(Xc.columns) == W["features"]
od = pd.read_csv(M / "data/oof_predictions.csv").set_index("item_id").loc[comp.item_id]
d_lr = max(abs(proto.core_from_x(x, W)["pred_lr"] - v) for x, v in zip(Xc.values.tolist(), od.final_pred_lr.values))
d_p2 = max(abs(proto.core_from_x(x, W, centre=0.0)["p_2x"] - v) for x, v in zip(Xc.values.tolist(), od.final_p2x_at_centre_0.values))
print(f"845 competitor rows: max |diff| pred_lr {d_lr:.1e}, p_2x (centre 0) {d_p2:.1e}")
nkp = pd.read_csv(M / "data/nukeit_predictions.csv").set_index("item_id").loc[nuk.item_id]
Xn = train.make_features(nuk, vein_keep)
worst = 0.0
for x, (_, row) in zip(Xn.values.tolist(), nkp.iterrows()):
    co = proto.core_from_x(x, W)
    for k, col in (("pred_lr", "pred_chosen"), ("centred", "centred_chosen"), ("p_2x", "p2x_chosen"), ("p_flop", "pflop_chosen"),
                   ("mult_mid", "mult_mid"), ("mult_p10", "mult_p10"), ("mult_p90", "mult_p90"), ("rank_score", "rank_score_gated")):
        worst = max(worst, abs(co[k] - row[col]))
print(f"15 NukeIt rows: max |diff| over 8 outputs {worst:.1e}")

print("\nNukeIt 15 (no demand proof): lr, multiple, p_2x, confidence")
lev = {}
for x, (_, row) in zip(Xn.values.tolist(), nkp.iterrows()):
    co = proto.core_from_x(x, W)
    # rebuild a candidate for the confidence rule (unclear flag from the labels, rounded)
    cand = {"unclear": int(round(x[W["features"].index("unclear")]))}
    level, why = proto.confidence(co, cand, W)
    lev[level] = lev.get(level, 0) + 1
    print(f"  {row.lr:+.2f} x{math.exp(row.lr):5.2f}  mid {co['mult_mid']:.2f}  p2x {co['p_2x']:.3f}  {level:6s} {why[:70]:70s} {row.title[:40]}")
print("levels:", lev)

rng = np.random.default_rng(0)
levels = {}
msgs = set()
for _ in range(3000):
    cnd = {d: int(rng.integers(0, 4)) for d in proto.DRIVERS}
    cnd.update({f: int(rng.random() < 0.15) for f in proto.FLAGS})
    cnd.update({"pillar": str(rng.choice(proto.PILLARS)), "route": str(rng.choice(proto.ROUTES)), "vein": str(rng.choice(proto.VEINS))})
    for dp, sat in ((False, None), (True, "OPEN GAP")):
        o = proto.predict(cnd, W, demand_proof=dp, saturation=sat)
        levels[o["confidence"]] = levels.get(o["confidence"], 0) + 1
        msgs.add(o["confidence"] + ": " + o["confidence_reason"][:90])
print("\nconfidence over 6,000 random calls:", levels)
for m_ in sorted(msgs):
    print("  ", m_)
for name, kw in {"fmt='Long'": {"fmt": "Long"}, "usual=0": {"usual": 0}, "usual='42000'": {"usual": "42000"}}.items():
    try:
        proto.predict(proto.EXAMPLE, W, **kw)
        print(name, "ACCEPTED")
    except ValueError as e:
        print(name, "->", str(e)[:110])
o = proto.predict(proto.EXAMPLE, W, scorer_offsets={"D6": 0.13, "D5": -0.08})
print("scorer_offsets accepted; pred_lr", round(o["pred_lr"], 4))
for f in ("weights_v1.json", "backtest_results.json", "data/labels_merged.csv", "data/oof_predictions.csv",
          "data/nukeit_predictions.csv", "data/anchor_calibration.csv"):
    print(f, hashlib.sha256((M / f).read_bytes()).hexdigest()[:16])

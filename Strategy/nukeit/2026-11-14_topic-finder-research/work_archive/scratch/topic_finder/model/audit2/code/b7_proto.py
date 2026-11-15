"""Audit round 2, check 5b: does tf_model_proto.py reproduce the trained model on every row, refuse bad input,
and never say certain? Features are rebuilt here from labels_merged.csv with this file's own code."""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

M = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(M))
import tf_model_proto as P  # noqa: E402

W = P.load_weights(str(M / "weights_v1.json"))
lm = pd.read_csv(M / "data/labels_merged.csv")
od = pd.read_csv(M / "data/oof_predictions.csv")
nk = pd.read_csv(M / "data/nukeit_predictions.csv")
F = W["features"]


def feats(r):
    x = []
    D2r, D4r = np.round(r.D2), np.round(r.D4)
    for f in F:
        if f.startswith("D") and f[1:].isdigit():
            x.append(float(r[f]))
        elif f.startswith(("pillar_", "route_", "vein_")):
            x.append(float(r[f]))
        elif f == "gate_fit_fail":
            x.append(float((D2r < 2) or (D4r < 2)))
        elif f == "gate_safety_fail":
            x.append(float((r.forecast >= 0.5) or ((r.policy_or_politics_debate >= 0.5) and (D4r <= 1))))
        elif f == "gate_format_short":
            x.append(float((D4r <= 1) or (r.fits_in_60_seconds >= 0.5)))
        else:
            x.append(float(r[f]))
    return x


worst = 0.0
n = 0
lmx = lm.set_index("item_id")
for _, r in od.iterrows():
    got = P.core_from_x(feats(lmx.loc[r.item_id]), W)["pred_lr"]
    worst = max(worst, abs(got - r.final_pred_lr))
    n += 1
for _, r in nk.iterrows():
    c = P.core_from_x(feats(lmx.loc[r.item_id]), W)
    for k_proto, k_csv in (("pred_lr", "pred_chosen"), ("centred", "centred_chosen"), ("p_2x", "p2x_chosen"), ("p_flop", "pflop_chosen"),
                           ("mult_mid", "mult_mid"), ("mult_p10", "mult_p10"), ("mult_p90", "mult_p90"), ("rank_score", "rank_score_gated")):
        worst = max(worst, abs(c[k_proto] - r[k_csv]))
    n += 1
print(f"proto vs train.py outputs on {n} rows (my own feature rebuild): largest difference {worst:.2e}")

# challenger in predict() equals P? check against prior-scaled formula
ch = W["challenger"]
print("challenger model", ch["model"], "| challenger intercept", round(ch["intercept"], 4))

# bad inputs
base = dict(P.EXAMPLE)
cases = {
    "missing D3": {k: v for k, v in base.items() if k != "D3"},
    "D3 = 2.0 (float)": {**base, "D3": 2.0},
    "D3 = '2' (string)": {**base, "D3": "2"},
    "D3 = 4": {**base, "D3": 4},
    "D3 = None": {**base, "D3": None},
    "D3 = True": {**base, "D3": True},
    "news_peg = 2": {**base, "news_peg": 2},
    "missing unclear": {k: v for k, v in base.items() if k != "unclear"},
    "pillar = 'p1'": {**base, "pillar": "p1"},
    "vein = 'food'": {**base, "vein": "food"},
    "missing route": {k: v for k, v in base.items() if k != "route"},
    "not a dict": [1, 2, 3],
    "extra unknown key 'D13'": {**base, "D13": 3},
    "typo key 'newspeg' plus real news_peg": {**base, "newspeg": 1},
}
for nm, cand in cases.items():
    try:
        out = P.predict(cand, W)
        print(f"  {nm}: ACCEPTED (confidence {out['confidence']})")
    except ValueError as e:
        print(f"  {nm}: refused: {str(e)[:110]}")
    except Exception as e:  # noqa: BLE001
        print(f"  {nm}: CRASH {type(e).__name__}: {e}")
for kw in ({"fmt": "short"}, {"usual": 20000}, {"centre": 0.0}, {"scorer_offsets": {"D6": 0.13}}, {"saturation": "HOT", "demand_proof": True}):
    try:
        out = P.predict(base, W, **kw)
        print(f"  call {kw}: ok, multiple {out['multiple']:.2f}, range {[round(v, 2) for v in out['multiple_range']]}, "
              f"p2x {out['p_2x']:.3f}, pflop {out['p_flop']:.3f}, conf {out['confidence']}")
    except Exception as e:  # noqa: BLE001
        print(f"  call {kw}: {type(e).__name__}: {e}")

# words: never 'certain' or 'sure' or 'guarantee' in any output string; collect strings from many candidates
rng = np.random.default_rng(0)
texts = set()
levels = {}
for i in range(4000):
    c = {d: int(rng.integers(0, 4)) for d in P.DRIVERS}
    c.update({f: int(rng.random() < 0.15) for f in P.FLAGS})
    c["pillar"], c["route"], c["vein"] = rng.choice(P.PILLARS), rng.choice(P.ROUTES), rng.choice(P.VEINS)
    o = P.predict(c, W, demand_proof=bool(rng.random() < 0.5), saturation=rng.choice(["HOT", "SATURATED", None]))
    levels[o["confidence"]] = levels.get(o["confidence"], 0) + 1
    texts.add(o["confidence_reason"])
    for k in ("pushed_up", "held_down"):
        for it in o[k]:
            texts.add(it["what"])
bad = [t for t in texts if any(wd in t.lower() for wd in ("certain", "sure", "guarantee", "definitely", "will be a hit"))]
print("confidence levels over 4000 random ideas:", levels, "| banned words found:", bad)
print("sample reasons:", sorted(texts)[:0])
for t in sorted({t for t in texts if "Medium" in t or "bottom" in t or "top" in t})[:6]:
    print("   ", t)
# Medium reachable with random integer ideas? which?
# self-check from the command line
r = subprocess.run([sys.executable, "-X", "utf8", str(M / "tf_model_proto.py"), "--selfcheck"], capture_output=True, text=True)
print(r.stdout.strip(), r.returncode)
r = subprocess.run([sys.executable, "-X", "utf8", str(M / "tf_model_proto.py"), "--example"], capture_output=True, text=True)
ex = json.loads(r.stdout)
print("example:", {k: ex[k] for k in ("multiple", "multiple_range", "views_range", "p_2x", "p_flop", "confidence", "confidence_reason")})
print("example pushes:", ex["pushed_up"], ex["held_down"])

"""NukeIt topic finder: prediction model prototype (v1). Python 3.11 standard library only.

Claude scores a topic idea on the blind rubric (D1 to D12, 0 to 3; six flags; unclear; pillar; route; vein).
This file does all the arithmetic and refuses missing or invalid fields.

    python tf_model_proto.py --selfcheck [weights_v1.json]   reproduce train.py's sklearn numbers (to 1e-6)
    python tf_model_proto.py --example   [weights_v1.json]   score one made-up topic and print the result

What it returns (predict):
    pred_lr        predicted ln(views / channel's usual views)
    multiple       exp(pred_lr), "how many times our usual"
    range          10th to 90th percentile multiple from the back-test table, and the same in views
    p_2x, p_flop   chance of 2x our usual or more, and of half our usual or less
    pushed_up      top 3 things that pushed the prediction up (vs an average topic)
    held_down      top 2 things that held it down
    confidence     High, Medium or Low (never certain); the rule is in weights["confidence_rule"]
"""
import json
import math
import sys
import os

DRIVERS = [f"D{i}" for i in range(1, 13)]
FLAGS = ["tips_or_warning_list", "forecast", "policy_or_politics_debate", "news_peg",
         "pity_or_sadness", "fits_in_60_seconds", "unclear"]
PILLARS = ["P1", "P2", "P3", "P4", "none"]
ROUTES = ["R1", "R2", "R3", "none"]
VEINS = ["fmcg_food_retail", "rise_fall", "autos", "local_business_earnings", "tech_startups", "x_vs_y",
         "money_systems", "politics_policy", "history_geopolitics", "cinema_celebrity", "sports",
         "crime_scam", "other"]
PLAIN_PILLAR = {"P1": "a business story", "P2": "marketing or buyer psychology", "P3": "a money system or industry deep dive",
                "P4": "a trending news story", "none": "not a business topic"}
PLAIN_ROUTE = {"R1": "a Tamil Nadu subject", "R2": "an India story with a wallet angle",
               "R3": "a world story with no Indian stake", "none": "no place in the story"}
PLAIN_VEIN = {"fmcg_food_retail": "food, shops and everyday brands", "rise_fall": "a rise and fall story",
              "autos": "cars and bikes", "local_business_earnings": "what a local business earns",
              "tech_startups": "tech, apps and startups", "x_vs_y": "an X versus Y comparison",
              "money_systems": "banking, tax and money systems", "politics_policy": "politics and policy",
              "history_geopolitics": "history and world affairs", "cinema_celebrity": "cinema and celebrities",
              "sports": "sports", "crime_scam": "crime and scams", "other": "another subject"}


def load_weights(path=None):
    p = path if path else os.path.join(os.path.dirname(os.path.abspath(__file__)), "weights_v1.json")
    with open(p, encoding="utf-8") as f:
        return json.load(f)


# ----------------------------------------------------------------------------- input checks
def validate(c):
    """Return a list of problems; an empty list means the candidate can be scored."""
    errs = []
    for d in DRIVERS:
        v = c.get(d)
        if not isinstance(v, int) or isinstance(v, bool) or v not in (0, 1, 2, 3):
            errs.append(f"{d} must be a whole number 0 to 3 (got {v!r})")
    for f in FLAGS:
        v = c.get(f)
        if not isinstance(v, int) or isinstance(v, bool) or v not in (0, 1):
            errs.append(f"{f} must be 0 or 1 (got {v!r})")
    if c.get("pillar") not in PILLARS:
        errs.append(f"pillar must be one of {PILLARS}")
    if c.get("route") not in ROUTES:
        errs.append(f"route must be one of {ROUTES}")
    if c.get("vein") not in VEINS:
        errs.append(f"vein must be one of {VEINS}")
    return errs


def gates(c):
    return {"gate_fit_fail": 1.0 if (c["D2"] < 2 or c["D4"] < 2) else 0.0,
            "gate_safety_fail": 1.0 if (c["forecast"] == 1 or (c["policy_or_politics_debate"] == 1 and c["D4"] <= 1)) else 0.0,
            "gate_format_short": 1.0 if (c["D4"] <= 1 or c["fits_in_60_seconds"] == 1) else 0.0}


def build_features(c, weights):
    """Candidate dict -> feature vector in the order of weights['features']."""
    g = gates(c)
    x = []
    for f in weights["features"]:
        if f in DRIVERS or f in FLAGS:
            x.append(float(c[f]))
        elif f.startswith("pillar_"):
            x.append(1.0 if c["pillar"] == f[len("pillar_"):] else 0.0)
        elif f.startswith("route_"):
            x.append(1.0 if c["route"] == f[len("route_"):] else 0.0)
        elif f.startswith("vein_"):
            x.append(1.0 if c["vein"] == f[len("vein_"):] else 0.0)
        elif f in g:
            x.append(g[f])
        else:
            raise KeyError(f"unknown feature in weights: {f}")
    return x


def prior_score(c, weights, fmt="long"):
    w = weights["prior"]["long_weights" if fmt == "long" else "shorts_weights"]
    s = sum(w[d] * c[d] for d in DRIVERS) / 3.0
    return s - (weights["prior"]["penalty_generic"] if c["tips_or_warning_list"] == 1 else 0.0)


# ----------------------------------------------------------------------------- arithmetic
def _dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))


def _sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    e = math.exp(z)
    return e / (1.0 + e)


def _interp(x, xs, ys):
    """numpy.interp for increasing xs, clamped at the ends."""
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(1, len(xs)):
        if x <= xs[i]:
            x0, x1, y0, y1 = xs[i - 1], xs[i], ys[i - 1], ys[i]
            if x1 == x0:
                return y1
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return ys[-1]


def _table(weights, name, lr, key):
    rows = weights["long"][name]
    return _interp(lr, [r["pred_lr_mean"] for r in rows], [r[key] for r in rows])


def core_from_x(x, weights):
    """Numbers only (used by the self-check): pred_lr, p_2x, p_flop, mult_p10, mult_p90."""
    L = weights["long"]
    lr = L["intercept"] + _dot(L["coefficients"], x)

    def prob(tgt):
        method = L["probabilities"][tgt]
        key = "p_2x" if tgt == "2x" else "p_flop"
        if method == "table_business":
            return _table(weights, "calibration_table_business", lr, key)
        if method == "table_all":
            return _table(weights, "calibration_table", lr, key)
        if method in ("logistic", "logistic_business_shift"):
            block = L["logistic_2x" if tgt == "2x" else "logistic_flop"]
            shift = block["business_shift"] if method == "logistic_business_shift" else 0.0
            return _sigmoid(block["intercept"] + _dot(block["coefficients"], x) + shift)
        return L["base_rates_business"][key]  # base_business: the model cannot tell, so the usual rate

    p2, pf = prob("2x"), prob("flop")
    rt = L["range_table"]
    return {"pred_lr": lr, "p_2x": p2, "p_flop": pf,
            "mult_p10": _table(weights, rt, lr, "mult_p10"), "mult_p50": _table(weights, rt, lr, "mult_p50"),
            "mult_p90": _table(weights, rt, lr, "mult_p90")}


def _pushes(x, weights):
    """Contribution of each driver or tag block versus an average topic: coefficient x (value - reference)."""
    feats, coef, ref = weights["features"], weights["long"]["coefficients"], weights["long"]["reference_means"]
    plain = weights.get("feature_plain_names", {})
    blocks = {}
    for f, b, v, r in zip(feats, coef, x, ref):
        if f.startswith(("pillar_", "route_", "vein_")):
            key = f.split("_", 1)[0]
        else:
            key = f
        blocks.setdefault(key, 0.0)
        blocks[key] += b * (v - r)
    return blocks, plain


def _block_name(key, c, plain):
    if key == "pillar":
        return f"pillar: {PLAIN_PILLAR[c['pillar']]}"
    if key == "route":
        return f"route: {PLAIN_ROUTE[c['route']]}"
    if key == "vein":
        return f"vein: {PLAIN_VEIN[c['vein']]}"
    if key in DRIVERS:
        return f"{key} {plain.get(key, key)} (scored {c[key]})"
    return plain.get(key, key.replace("_", " ")) + (" (yes)" if c.get(key, 0) == 1 else " (no)")


def confidence(core, c, weights, demand_proof=False, saturation=None):
    """Rule from weights['confidence_rule']; never returns certain."""
    rule = weights["confidence_rule"]
    q = rule["lr_quantiles_business"]
    lr = core["pred_lr"]
    if c.get("unclear", 0) == 1:
        return "Low", "the idea is unclear, so the scores are a guess"
    if lr >= q["p80"]:
        if not rule["upper_tail_beat_chance"]:
            return "Low", "the model leans hit, but its hit calls did not beat chance in testing"
        sat_ok = saturation is not None and str(saturation).upper() != "SATURATED"
        if lr >= q["p90"] and demand_proof and sat_ok:
            return "High", "a top 10% idea, demand proved by a recent 3x outlier, and the topic is not saturated"
        return "Medium", "a top 20% idea; such ideas became big hits more often in testing, but most still did not"
    if lr <= q["p20"]:
        if not rule["low_ceiling_beat_chance"]:
            return "Low", "the model leans low, but its low calls did not beat chance in testing"
        return "Medium", "a bottom 20% idea; such ideas rarely became big hits in testing"
    return "Low", "an ordinary idea for the model: thumbnail, title, timing and luck will decide"


def predict(candidate, weights, fmt="long", usual=None, demand_proof=False, saturation=None):
    """Score one candidate. fmt is 'long' or 'short'. usual = the channel's usual views (default from weights)."""
    errs = validate(candidate)
    if errs:
        raise ValueError("cannot score: " + "; ".join(errs))
    c = candidate
    med = weights["channel_medians"]
    if fmt == "short":
        S = weights["shorts"]
        u = usual if usual is not None else med[weights["default_usual"]["short"]]
        m10, m50, m90 = S["multiples_p10_p50_p90"]
        return {"format": "short", "model_version": weights["version"], "pred_lr": math.log(m50), "multiple": m50,
                "multiple_range": [m10, m90], "usual_views": u, "views_mid": u * m50, "views_range": [u * m10, u * m90],
                "p_2x": S["base_rate_2x"], "p_flop": S["base_rate_flop"],
                "prior_score_shorts": prior_score(c, weights, "short"),
                "pushed_up": [], "held_down": [],
                "confidence": "Low",
                "confidence_reason": "no idea score predicted NukeIt Shorts in testing, so these are our usual Shorts odds",
                "gates": gates(c)}
    x = build_features(c, weights)
    core = core_from_x(x, weights)
    u = usual if usual is not None else med[weights["default_usual"]["long"]]
    blocks, plain = _pushes(x, weights)
    ranked = sorted(blocks.items(), key=lambda kv: kv[1], reverse=True)
    up = [{"what": _block_name(k, c, plain), "push": v} for k, v in ranked if v > 1e-9][:3]
    down = [{"what": _block_name(k, c, plain), "push": v} for k, v in sorted(blocks.items(), key=lambda kv: kv[1]) if v < -1e-9][:2]
    level, why = confidence(core, c, weights, demand_proof, saturation)
    mult = math.exp(core["pred_lr"])
    return {"format": "long", "model_version": weights["version"], "pred_lr": core["pred_lr"], "multiple": mult,
            "multiple_range": [core["mult_p10"], core["mult_p90"]], "usual_views": u, "views_mid": u * mult,
            "views_range": [u * core["mult_p10"], u * core["mult_p90"]],
            "p_2x": core["p_2x"], "p_flop": core["p_flop"],
            "prior_score_long": prior_score(c, weights, "long"),
            "pushed_up": up, "held_down": down, "confidence": level, "confidence_reason": why,
            "gates": gates(c)}


# ----------------------------------------------------------------------------- self-check
def self_check(weights, tol=None):
    tol = tol if tol is not None else weights["selfcheck"]["tolerance"]
    worst = 0.0
    for row in weights["selfcheck"]["rows"]:
        got = core_from_x(row["x"], weights)
        for k in ("pred_lr", "p_2x", "p_flop", "mult_p10", "mult_p90"):
            worst = max(worst, abs(got[k] - row[k]))
        # whole-number rows can also be rebuilt from a candidate dict: check build_features end to end
        feats = weights["features"]
        xv = dict(zip(feats, row["x"]))
        if all(abs(v - round(v)) < 1e-12 for v in row["x"]):
            cand = {d: int(round(xv[d])) for d in DRIVERS}
            cand.update({f: int(round(xv[f])) for f in FLAGS})
            cand["pillar"] = next((f[7:] for f in feats if f.startswith("pillar_") and xv[f] == 1), "none")
            cand["route"] = next((f[6:] for f in feats if f.startswith("route_") and xv[f] == 1), "none")
            cand["vein"] = next((f[5:] for f in feats if f.startswith("vein_") and xv[f] == 1), "other")
            rebuilt = build_features(cand, weights)
            worst = max(worst, max(abs(a - b) for a, b in zip(rebuilt, row["x"])))
    ok = worst <= tol
    return ok, worst


EXAMPLE = {  # made up: "Who really earns from a Rs 1,000 pair of sports shoes"
    "D1": 3, "D2": 2, "D3": 2, "D4": 3, "D5": 2, "D6": 2, "D7": 2, "D8": 3, "D9": 0, "D10": 1, "D11": 1, "D12": 2,
    "tips_or_warning_list": 0, "forecast": 0, "policy_or_politics_debate": 0, "news_peg": 0, "pity_or_sadness": 0,
    "fits_in_60_seconds": 0, "unclear": 0, "pillar": "P1", "route": "R2", "vein": "fmcg_food_retail"}


def main(argv):
    path = argv[2] if len(argv) > 2 else None
    w = load_weights(path)
    if len(argv) > 1 and argv[1] == "--selfcheck":
        ok, worst = self_check(w)
        print(f"self-check {'PASSED' if ok else 'FAILED'}: {len(w['selfcheck']['rows'])} rows, largest difference {worst:.2e}")
        return 0 if ok else 1
    out = predict(EXAMPLE, w)
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

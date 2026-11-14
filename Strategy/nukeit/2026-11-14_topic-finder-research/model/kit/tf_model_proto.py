"""NukeIt topic finder: prediction model prototype (v1.2). Python 3.11 standard library only (json, math, sys).

Claude scores a topic idea on the blind rubric (D1 to D12, 0 to 3; six flags; unclear; pillar; route; vein).
This file does all the arithmetic and refuses missing or invalid fields.

    python tf_model_proto.py --selfcheck [weights_v1.json]   reproduce train.py's numbers (to 1e-6), anchors, input checks
    python tf_model_proto.py --example   [weights_v1.json]   score one made-up topic and print the result

What predict() returns (long form):
    pred_lr          the shipped model's (S2) raw output: ln(views / channel's usual), for the log
    centred_lr       pred_lr minus our typical topic's pred_lr (weights long.centre.nukeit)
    multiple         middle multiple of our usual views, from the back-test table at centred_lr
    multiple_range   10th to 90th percentile multiple (widened for NukeIt), and the same in views
    p_2x, p_flop     chance of 2x our usual or more, and of half our usual or less
    rank_score       pred_lr, minus a big number if the fit or safety gate fails (kept for the log)
    pushed_up        up to 3 things that pushed the prediction up (vs an average topic), push 0.02 or more
    held_down        up to 2 things that held it down; gate flags, the tips list and the forecast flag are never named
    confidence       Low, Medium or High (never certain). v1.2: the shipped model gives Low for every idea that
                     is not in an upper tail that beat chance; its low-ceiling tail gives Low with leans_low = True
    leans_low        True if the idea is in the shipped model's bottom fifth (a note, not a quality rating)
    challenger       the challenger P: its 0 to 100 score, centred score and top-fifth flag (the skill sorts
                     passing topics by P; weights ranking_in_skill), plus its pred_lr
    log              the prediction-log fields for both models (weights challenger.log_fields)
    warnings         unknown keys in the candidate (a typo such as 'newspeg' is reported, not ignored)
"""
import json
import math
import sys

DRIVERS = [f"D{i}" for i in range(1, 13)]
FLAGS = ["tips_or_warning_list", "forecast", "policy_or_politics_debate", "news_peg",
         "pity_or_sadness", "fits_in_60_seconds", "unclear"]
PILLARS = ["P1", "P2", "P3", "P4", "none"]
ROUTES = ["R1", "R2", "R3", "none"]
VEINS = ["fmcg_food_retail", "rise_fall", "autos", "local_business_earnings", "tech_startups", "x_vs_y",
         "money_systems", "politics_policy", "history_geopolitics", "cinema_celebrity", "sports",
         "crime_scam", "other"]
KNOWN_KEYS = DRIVERS + FLAGS + ["pillar", "route", "vein"]
FORMATS = ("long", "short")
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
TOL = 1e-12


def _default_weights_path():
    here = __file__.replace("\\", "/")
    folder = here.rsplit("/", 1)[0] if "/" in here else "."
    return folder + "/weights_v1.json"


def load_weights(path=None):
    with open(path if path else _default_weights_path(), encoding="utf-8") as f:
        return json.load(f)


# ----------------------------------------------------------------------------- input checks
def validate(c):
    """Return a list of problems; an empty list means the candidate can be scored."""
    if not isinstance(c, dict):
        return [f"the candidate must be a dict (got {type(c).__name__})"]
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
        errs.append(f"pillar must be one of {PILLARS} (got {c.get('pillar')!r})")
    if c.get("route") not in ROUTES:
        errs.append(f"route must be one of {ROUTES} (got {c.get('route')!r})")
    if c.get("vein") not in VEINS:
        errs.append(f"vein must be one of {VEINS} (got {c.get('vein')!r})")
    return errs


def _squash(k):
    return "".join(ch for ch in str(k).lower() if ch.isalnum())


def unknown_keys(c):
    """Warnings (not errors) for keys this model does not read, with a 'did you mean' hint for near misses."""
    if not isinstance(c, dict):
        return []
    near = {_squash(k): k for k in KNOWN_KEYS}
    out = []
    for k in c:
        if k in KNOWN_KEYS:
            continue
        hint = near.get(_squash(k))
        out.append(f"unknown key {k!r} is ignored" + (f" (did you mean {hint!r}?)" if hint else ""))
    return out


def _is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def check_call(fmt, usual, scorer_offsets):
    """Problems with the call itself (not the candidate)."""
    errs = []
    if fmt not in FORMATS:
        errs.append(f"fmt must be 'long' or 'short' (got {fmt!r})")
    if usual is not None and not (_is_number(usual) and usual > 0):
        errs.append(f"usual must be a positive number of views, or None for the default (got {usual!r})")
    if scorer_offsets is not None:
        if not isinstance(scorer_offsets, dict):
            errs.append("scorer_offsets must be a dict like {'D6': 0.1}")
        else:
            for k, v in scorer_offsets.items():
                if k not in DRIVERS or not _is_number(v) or abs(v) > 1:
                    errs.append(f"scorer_offsets: {k!r} must be D1 to D12 with a number between -1 and 1 (got {v!r})")
    return errs


def corrected_drivers(c, scorer_offsets=None):
    """Driver scores minus the run-time scorer's offsets (weights scorer_calibration); plain integers if no offsets."""
    off = scorer_offsets or {}
    return {d: c[d] - off.get(d, 0.0) for d in DRIVERS}


def gates(c, scorer_offsets=None):
    dv = corrected_drivers(c, scorer_offsets)
    d2, d4 = round(dv["D2"]), round(dv["D4"])
    return {"gate_fit_fail": 1.0 if (d2 < 2 or d4 < 2) else 0.0,
            "gate_safety_fail": 1.0 if (c["forecast"] == 1 or (c["policy_or_politics_debate"] == 1 and d4 <= 1)) else 0.0,
            "gate_format_short": 1.0 if (d4 <= 1 or c["fits_in_60_seconds"] == 1) else 0.0}


def build_features(c, weights, scorer_offsets=None):
    """Candidate dict -> feature vector in the order of weights['features']."""
    g = gates(c, scorer_offsets)
    dv = corrected_drivers(c, scorer_offsets)
    x = []
    for f in weights["features"]:
        if f in DRIVERS:
            x.append(float(dv[f]))
        elif f in FLAGS:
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
    """The 02 rubric total (0 to 100) from the raw scores Claude gave (no scorer offsets)."""
    w = weights["prior"]["long_weights" if fmt == "long" else "shorts_weights"]
    s = sum(w[d] * c[d] for d in DRIVERS) / 3.0
    return s - (weights["prior"]["penalty_generic"] if c["tips_or_warning_list"] == 1 else 0.0)


# ----------------------------------------------------------------------------- arithmetic
def _dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))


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


def _table(weights, cz, key):
    L = weights["long"]
    rows = L[L["table"]]
    return _interp(cz, [r["pred_lr_mean"] for r in rows], [r[key] for r in rows])


def _prob(weights, key, cz):
    L = weights["long"]
    method = L["probabilities"]["2x" if key == "p_2x" else "flop"]
    if method == "base_business":
        return L["base_rates_business"][key]
    if method == "tail_table_within_business":
        t, th = L["tail_tables"][key], L["tail_thresholds"]
        p = t["mid"]
        if t["use_low"] and cz <= th["low"] + TOL:
            p = t["low"]
        if t["use_high"] and cz >= th["high"] - TOL:
            p = t["high"]
        return p
    raise ValueError(f"unknown probability method in weights: {method}")


def core_from_x(x, weights, centre=None, p_centre=None):
    """Numbers only (used by the self-check): pred_lr, centred, p_2x, p_flop, multiples, rank_score, gate flags,
    the shipped model's leans-low flag, and the challenger P's score, centred score and top-fifth flag."""
    L, feats, ch = weights["long"], weights["features"], weights["challenger"]
    lr = L["intercept"] + _dot(L["coefficients"], x)
    cz = lr - (L["centre"]["nukeit"] if centre is None else centre)
    fit_fail = x[feats.index("gate_fit_fail")] >= 0.5
    safety_fail = x[feats.index("gate_safety_fail")] >= 0.5
    p2, pf = _prob(weights, "p_2x", cz), _prob(weights, "p_flop", cz)
    if safety_fail:
        p2 = min(p2, L["gate_safety_p2x_cap"])
    q = weights["confidence_rule"]["centred_quantiles_business"]
    leans_low = bool(weights["confidence_rule"]["low_ceiling_beat_chance"]) and cz <= q["p20"] + TOL
    ps = _dot(L["components"]["prior"]["weights_raw"], x)
    pc = ps - (ch["centre_nukeit"] if p_centre is None else p_centre)
    return {"pred_lr": lr, "centred": cz, "p_2x": p2, "p_flop": pf,
            "mult_p10": _table(weights, cz, "mult_p10"), "mult_mid": _table(weights, cz, "mult_mid"),
            "mult_p90": _table(weights, cz, "mult_p90"),
            "rank_score": lr - (L["gate_demote"] if (fit_fail or safety_fail) else 0.0),
            "gate_fit_fail": fit_fail, "gate_safety_fail": safety_fail, "leans_low": leans_low,
            "p_score": ps, "p_centred": pc, "p_top_fifth": pc >= ch["centred_quantiles_business"]["p80"] - TOL}


def _pushes(x, weights):
    """Contribution of each driver or tag block versus an average topic: coefficient x (value - reference).
    v1.2: terms in long.push_rule.skip are never named (gate flags read backwards; the fitted tips and forecast
    terms contradict 02); gates act through rank_score, P(2x) and confidence instead."""
    feats, coef, ref = weights["features"], weights["long"]["coefficients"], weights["long"]["reference_means"]
    skip = set(weights["long"]["push_rule"]["skip"])
    plain = weights.get("feature_plain_names", {})
    blocks = {}
    for f, b, v, r in zip(feats, coef, x, ref):
        if f in skip:
            continue
        key = f.split("_", 1)[0] if f.startswith(("pillar_", "route_", "vein_")) else f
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


def _in100(p):
    return f"{round(100 * p)} in 100"


def confidence(core, c, weights, demand_proof=False, saturation=None):
    """Rule from weights['confidence_rule']; never returns certain."""
    rule, L = weights["confidence_rule"], weights["long"]
    q = rule["centred_quantiles_business"]
    cz = core["centred"]
    if c.get("unclear", 0) == 1:
        return "Low", "the idea is unclear, so the scores are a guess"
    if core["gate_safety_fail"]:
        return "Low", ("fails the safety gate (a forecast, or a policy debate without a money system), so 02 says do not "
                       f"make it; the chance of a big hit is capped at {_in100(L['gate_safety_p2x_cap'])}")
    if core["gate_fit_fail"]:
        return "Low", "fails the fit gate (D2 or D4 under 2): 02 says make it a Short or find the wallet angle first"
    if cz >= q["p80"] - TOL:
        if not rule["upper_tail_beat_chance"]:
            return "Low", ("the model leans hit, but within a channel its top-fifth calls did not clearly beat chance in "
                           "testing; " + rule["nukeit_top_fifth_record"])
        sat_ok = saturation is not None and str(saturation).upper() != "SATURATED"
        if cz >= q["p90"] - TOL and demand_proof and sat_ok:
            return "High", "a top 10% idea, demand proved by a recent 3x outlier, and the topic is not saturated"
        return "Medium", "a top 20% idea for us; such ideas became big hits more often in testing, but most still did not"
    if cz <= q["p20"] + TOL:
        if not rule["low_ceiling_beat_chance"]:
            return "Low", "the model leans low, but its low calls did not beat chance in testing"
        t = L["tail_tables"]["p_2x"]
        return rule["low_ceiling_path"]["label"], (
            f"leans low: in testing, ideas in the model's bottom fifth became big hits about {_in100(t['low'])}, against "
            f"{_in100(t['mid'])} for the rest, but {rule['nukeit_bottom_fifth_record']}; a note until our logged videos "
            "confirm it")
    return "Low", "an ordinary idea for the model: thumbnail, title, timing and luck will decide"


def predict(candidate, weights, fmt="long", usual=None, demand_proof=False, saturation=None,
            centre=None, widen=None, scorer_offsets=None):
    """Score one candidate. fmt is 'long' or 'short'. usual = the channel's usual views (default from weights).
    centre and widen default to NukeIt's values; scorer_offsets come from weights['scorer_calibration']."""
    errs = check_call(fmt, usual, scorer_offsets) + validate(candidate)
    if errs:
        raise ValueError("cannot score: " + "; ".join(errs))
    c = candidate
    warn = unknown_keys(c)
    med = weights["channel_medians"]
    defaults = weights["default_usual"]
    g = gates(c, scorer_offsets)
    if fmt == "short":
        S = weights["shorts"]
        u = usual if usual is not None else med[defaults["short"]]
        m10, m50, m90 = S["multiples_p10_p50_p90"]
        ps = prior_score(c, weights, "short")
        return {"format": "short", "model_version": weights["version"], "pred_lr": math.log(m50), "multiple": m50,
                "multiple_range": [m10, m90], "usual_views": u,
                "usual_definition": "given by the caller" if usual is not None else weights["channel_median_definitions"][defaults["short"]],
                "views_mid": u * m50, "views_range": [u * m10, u * m90],
                "p_2x": S["base_rate_2x"], "p_flop": S["base_rate_flop"],
                "prior_score_shorts": ps,
                "pushed_up": [], "held_down": [], "confidence": "Low", "leans_low": False,
                "confidence_reason": "no idea score predicted NukeIt Shorts in testing, so these are our usual Shorts odds",
                "gates": g, "warnings": warn,
                "log": {"model_version": weights["version"], "format": "short", "p_score_shorts": ps, "confidence": "Low",
                        "p_2x": S["base_rate_2x"], "views_low": u * m10, "views_mid": u * m50, "views_high": u * m90}}
    x = build_features(c, weights, scorer_offsets)
    core = core_from_x(x, weights, centre)
    k = widen if widen is not None else (weights["nukeit_range"]["widen_factor"] if centre is None else 1.0)
    mid = core["mult_mid"]
    lo = mid * (core["mult_p10"] / mid) ** k
    hi = mid * (core["mult_p90"] / mid) ** k
    u = usual if usual is not None else med[defaults["long"]]
    rule = weights["long"]["push_rule"]
    blocks, plain = _pushes(x, weights)
    up = [{"what": _block_name(kk, c, plain), "push": v}
          for kk, v in sorted(blocks.items(), key=lambda kv: kv[1], reverse=True) if v >= rule["min_abs_push"]][:rule["max_up"]]
    down = [{"what": _block_name(kk, c, plain), "push": v}
            for kk, v in sorted(blocks.items(), key=lambda kv: kv[1]) if v <= -rule["min_abs_push"]][:rule["max_down"]]
    level, why = confidence(core, c, weights, demand_proof, saturation)
    ch = weights["challenger"]
    chal = {"model": ch["model"], "pred_lr": ch["intercept"] + _dot(ch["coefficients"], x),
            "p_score": core["p_score"], "p_centred": core["p_centred"], "p_top_fifth": core["p_top_fifth"]}
    log = {"model_version": weights["version"], "format": "long", "s2_pred_lr": core["pred_lr"],
           "s2_centred_lr": core["centred"], "s2_leans_low": core["leans_low"], "p_score": core["p_score"],
           "p_centred": core["p_centred"], "p_top_fifth": core["p_top_fifth"], "confidence": level,
           "p_2x": core["p_2x"], "views_low": u * lo, "views_mid": u * mid, "views_high": u * hi}
    return {"format": "long", "model_version": weights["version"], "pred_lr": core["pred_lr"], "centred_lr": core["centred"],
            "multiple": mid, "multiple_range": [lo, hi], "range_widen_factor": k, "usual_views": u,
            "usual_definition": "given by the caller" if usual is not None else weights["channel_median_definitions"][defaults["long"]],
            "views_mid": u * mid, "views_range": [u * lo, u * hi],
            "p_2x": core["p_2x"], "p_flop": core["p_flop"], "rank_score": core["rank_score"],
            "prior_score_long": prior_score(c, weights, "long"),
            "pushed_up": up, "held_down": down, "confidence": level, "confidence_reason": why,
            "leans_low": core["leans_low"], "gates": g, "challenger": chal, "log": log, "warnings": warn}


# ----------------------------------------------------------------------------- self-check
def self_check(weights, tol=None):
    """Numbers vs train.py, the 05 anchors (gates applied) and the input checks. Returns (ok, worst, notes)."""
    tol = tol if tol is not None else weights["selfcheck"]["tolerance"]
    worst, notes = 0.0, []
    keys = ("pred_lr", "centred", "p_2x", "p_flop", "mult_p10", "mult_mid", "mult_p90", "rank_score",
            "p_score", "p_centred", "p_top_fifth", "leans_low")
    feats = weights["features"]
    for row in weights["selfcheck"]["rows"]:
        got = core_from_x(row["x"], weights)
        for k in keys:
            worst = max(worst, abs(float(got[k]) - row[k]))
        xv = dict(zip(feats, row["x"]))
        if all(abs(v - round(v)) < 1e-12 for v in row["x"]):   # whole-number rows: rebuild from a candidate dict
            cand = {d: int(round(xv[d])) for d in DRIVERS}
            cand.update({f: int(round(xv[f])) for f in FLAGS})
            cand["pillar"] = next((f[7:] for f in feats if f.startswith("pillar_") and xv[f] == 1), "none")
            cand["route"] = next((f[6:] for f in feats if f.startswith("route_") and xv[f] == 1), "none")
            cand["vein"] = next((f[5:] for f in feats if f.startswith("vein_") and xv[f] == 1), "other")
            rebuilt = build_features(cand, weights)
            worst = max(worst, max(abs(a - b) for a, b in zip(rebuilt, row["x"])))
    ok = worst <= tol
    A = weights["anchor_tests"]
    rs = {r["name"]: core_from_x(r["x"], weights)["rank_score"] for r in A["rows"]}
    for r in A["rows"]:
        worst = max(worst, abs(rs[r["name"]] - r["rank_score"]))
    order_ok = min(rs[n] for n in A["upper"]) > max(rs[n] for n in A["lower"])
    neet = next(r for r in A["rows"] if r["name"] == "NEET")
    neet_g2 = neet["x"][feats.index("gate_safety_fail")] >= 0.5
    notes.append(f"anchors (gates applied): {', '.join(A['upper'])} above {', '.join(A['lower'])}: {'PASS' if order_ok else 'FAIL'}")
    notes.append(f"anchor: NEET fails G2: {'PASS' if neet_g2 else 'FAIL'}")
    notes.append("known miss (recorded, not tested): " + A["known_miss"].split(":")[0])
    notes.append("timing anchor (SKIP NEWS ANGLE): not in this file; test it in the timing code")
    bad_calls = [{"fmt": "Long"}, {"fmt": "shorts"}, {"usual": 0}, {"usual": -5}, {"usual": "42000"}, {"usual": True},
                 {"usual": float("nan")}, {"scorer_offsets": {"D13": 0.1}}]
    refused = 0
    for kw in bad_calls:
        try:
            predict(EXAMPLE, weights, **kw)
        except ValueError:
            refused += 1
    notes.append(f"bad calls refused with ValueError: {refused} of {len(bad_calls)}")
    typo = predict({**EXAMPLE, "newspeg": 1}, weights)["warnings"]
    typo_ok = len(typo) == 1 and "news_peg" in typo[0] and not predict(EXAMPLE, weights)["warnings"]
    notes.append(f"unknown key 'newspeg' warned (did you mean 'news_peg'): {'PASS' if typo_ok else 'FAIL'}")
    ex = predict(EXAMPLE, weights)
    skip = set(weights["long"]["push_rule"]["skip"])
    names = [p["what"] for p in ex["pushed_up"] + ex["held_down"]]
    plain = weights.get("feature_plain_names", {})
    push_ok = (all(abs(p["push"]) >= weights["long"]["push_rule"]["min_abs_push"] for p in ex["pushed_up"] + ex["held_down"])
               and not any(plain.get(s, s) in n for s in skip for n in names))
    notes.append(f"why lines skip gate, tips and forecast terms and pushes under 0.02: {'PASS' if push_ok else 'FAIL'}")
    medium_ok = weights["confidence_rule"]["low_ceiling_path"]["label"] == "Low"
    notes.append(f"low-ceiling path gives Low with a leans-low note: {'PASS' if medium_ok else 'FAIL'}")
    ok = ok and order_ok and neet_g2 and refused == len(bad_calls) and typo_ok and push_ok and medium_ok and worst <= tol
    return ok, worst, notes


EXAMPLE = {  # made up: "Who really earns from a Rs 1,000 pair of sports shoes"
    "D1": 3, "D2": 2, "D3": 2, "D4": 3, "D5": 2, "D6": 2, "D7": 2, "D8": 3, "D9": 0, "D10": 1, "D11": 1, "D12": 2,
    "tips_or_warning_list": 0, "forecast": 0, "policy_or_politics_debate": 0, "news_peg": 0, "pity_or_sadness": 0,
    "fits_in_60_seconds": 0, "unclear": 0, "pillar": "P1", "route": "R2", "vein": "fmcg_food_retail"}


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    path = argv[2] if len(argv) > 2 else None
    w = load_weights(path)
    if len(argv) > 1 and argv[1] == "--selfcheck":
        ok, worst, notes = self_check(w)
        print(f"self-check {'PASSED' if ok else 'FAILED'}: {len(w['selfcheck']['rows'])} rows, largest difference {worst:.2e}")
        for n in notes:
            print("  " + n)
        return 0 if ok else 1
    print(json.dumps(predict(EXAMPLE, w), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

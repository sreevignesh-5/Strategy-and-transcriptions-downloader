"""NukeIt topic finder: the math library. Python 3.11, standard library only (json, math, datetime, sys).

Claude writes the judgments (driver scores with reasons, gate answers, timing inputs, saturation, demand evidence,
value and scope) into candidates.json. This file checks every field, refuses missing or invalid ones, and does all
the arithmetic. score_topics.py is the command line around it.

Contents
  1. Rules (every threshold the ranking uses, in one place: RULES)
  2. The views model v1.2 (copied from model/tf_model_proto.py; numbers must match model/weights.json selfcheck)
  3. Step functions: fit, gates, timing, saturation, demand, value and scope, score
  4. Verdict and order (GO, MAYBE, dropped), page selection
  5. Plain words (natural frequencies, views in lakh, dates)
  6. candidates.json checks (validate_candidates)

The ranking (lead decision 2, 14 Nov 2026):
  Step 1 Fit       pillar P1 to P4, the 5-question topic filter all yes, not a foreign or unknown subject without an
                   money link to Indian or Tamil viewers, not pure tech, not a repeat of our own video without a new angle.
  Step 2 Gates     G1 fit (long: D2 >= 2 and D4 >= 2; Short: D2 >= 2 and D4 >= 1; route R3 needs a money link to Indian or Tamil viewers),
                   G2 safety (no forecast, no policy or politics debate with D4 <= 1, no political side, stock tips,
                   fan war, defamation risk, faith or tragedy risk), G3 data (core numbers checkable, 1+ primary source;
                   a GO needs one primary source we have read: an exact page, not a bare homepage or a
                   'to read during research' note; else the idea is MAYBE at most, review round 3),
                   G4 format router (D4 <= 1 or fits in 60 seconds: make it a Short).
  Step 3 Timing    NOW topics only: chance the trend is still at 10% of its peak on the publish date (03 tables),
                   GO NEWS (60%+), HOOK ONLY (20% to 59%), SKIP NEWS ANGLE (under 20%). SKIP NEWS ANGLE is weak.
                   A dated event past by publish day is SKIP, except a film or show release (read with the film
                   table, because releases last). A curve estimated from news counts (measured false) is held at
                   HOOK ONLY in both directions. A curve too small to be a trend (under the size floor, or a peak
                   under 3x its normal level) is not read with the tables: HOOK ONLY, treated as timeless. A curve
                   whose peak is 3+ days before the news peg does not show that news yet: HOOK ONLY, measure again.
  Step 4 Saturation  OPEN GAP (3 or fewer Tamil long videos in BOTH searches) passes; CROWDED or HOT pass only with a fresh angle; SATURATED or DEAD pass only with a
                   clearly new angle; NOT CHECKED is weak.
  Step 5 Demand    level 0 to 3 from the evidence (see demand_level). Level 0 is weak.
  Step 6 Value and scope  long: 3+ viewer values including V1 or V2, and the sit test 14+ of 21 (else it becomes a
                   Short); Short: 1+ value. No value is weak.
  Step 7 Score     P (the 02 rubric total, 0 to 100): 55+ passes, 40 to 54 is weak, under 40 drops (02 band). The bands
                   are on the blind labellers' scale: they hold for Claude's scores only with scorer offsets
                   (calibrate_scorer.py) and blind driver scores (SKILL.md A10).
  Verdict          GO: every step passes. MAYBE: no step fails and exactly one is weak, or every step passes but no
                   primary source has been read yet (G3 cap). Dropped: a step fails, or two or more are weak (the
                   second weak step is where it dropped).
  Order            GO before MAYBE, then P (high first), then demand level, then the views model's centred value.
  Page             at most 3 long cards and 4 Shorts lines; the rest go to "Also checked". Route mix: if the 3
                   long cards share one route and a GO from another route is below them, it takes the third card.
  Scorer offsets   optional (calibrate_scorer.py): subtracted from Claude's driver scores before P and the views
                   model, so P sits on the blind labellers' scale.
"""
import datetime
import json
import math
import sys
from urllib.parse import urlparse

# =============================================================================== 1. rules
RULES = {
    "p_go": 55.0,                 # Step 7: P at or above this passes (lead decision 2)
    "p_floor": 40.0,              # Step 7: P under this drops (02 band 'under 40 drop'); 40 to 54 is weak
    "demand_go": 1,               # Step 5: level at or above this passes
    "sit_long_min": 14,           # Step 6: sit test total (0 to 21) needed for a 10 to 15 minute video (02 section 4)
    "value_long_min": 3,          # Step 6: a long video needs 3+ viewer values (02 section 2) ...
    "value_core": ("V1", "V2"),   # ... and one of them must be V1 or V2 (NukeIt's promise)
    "value_short_min": 1,
    "timing_go_news": 0.60,       # Step 3: 03 section C step 5
    "timing_hook_only": 0.20,
    "timing_min_peak_over_baseline": 3.0,  # Step 3 (review round 2, JUDGMENT): a peak under 3x its normal level is
                                           # not a trend; the 03 tables were learned on spikes of 5,000+ views a day
    "timing_peak_before_peg_days": 3,      # Step 3: a curve whose peak is this many days or more before the news peg
                                           # does not show that news yet (held at HOOK ONLY; measure again in 2 days)
    "open_gap_max_this_year": 3,           # Step 4 (review round 2, JUDGMENT): OPEN GAP also needs 3 or fewer Tamil
                                           # long videos in the 'this year' search, not only the relevance search
    "max_long_cards": 3,
    "max_short_lines": 4,
    "lead_days_default": 14,
    "outlier_min_multiple": 2.0,  # Step 5: a similar Tamil video at 2x its channel's usual or more counts as outlier proof
    "outlier_strong_multiple": 3.0,   # 02's 3x rule (only used for the High confidence path, which v1.2 cannot reach)
    "outlier_max_age_days": 365,
}
VERDICT_RANK = {"GO": 0, "MAYBE": 1, "DROP": 2}
STEP_NAMES = {1: "Step 1 Fit", 2: "Step 2 Gates", 3: "Step 3 Timing", 4: "Step 4 Saturation",
              5: "Step 5 Demand proof", 6: "Step 6 Value and scope", 7: "Step 7 Score"}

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
FORMATS_ASKED = ("both", "long", "short")
PEG_TYPES = ("business", "film", "person", "policy", "sudden", "scheduled", "yearly", "other")
TIMING_STATUS = ("rising", "past_peak", "scheduled_ahead", "scheduled_past")
SAT_VERDICTS = ("OPEN GAP", "CROWDED", "HOT", "SATURATED", "DEAD", "NOT CHECKED")
SAT_METHODS = ("youtube_supply", "data_api", "web_search_rough", "not_checked")
ASK_KINDS = ("audience_theme", "fresh_comments", "reddit", "instagram_comments", "trends")
EVIDENCE_KINDS = ASK_KINDS + ("news_volume", "other")
VALUES = [f"V{i}" for i in range(1, 13)]
SIT_KEYS = ["question_ladder", "system_size", "stake_moments", "twist", "characters", "data_density", "personal_payoff"]
FIVE_Q = ["buy_use_love_fear", "who_profits_3_players", "rupee_or_data_shock", "provable", "new_angle"]
SAFETY_KEYS = ["political_side", "stock_tips", "fan_war", "defamation_risk", "faith_or_tragedy_risk"]
MODES = ("CODE_LIVE", "CODE_OFFLINE", "CHAT_NET", "CHAT_SEARCH", "NO_CODE")
JOBS = ("A", "B", "C", "E")

PAGE_ROUTE = {"R1": "Tamil Nadu", "R2": "India to Tamil", "R3": "World to Tamil"}
PAGE_PILLAR = {"P1": "Business story", "P2": "Marketing psychology", "P3": "Money system", "P4": "Trending",
               "none": "No pillar"}
VALUE_NAMES = {"V1": "understand what they always wondered", "V2": "see the hidden game (who profits)",
               "V3": "avoid a loss", "V4": "save or gain money", "V5": "look smart to friends", "V6": "feel proud",
               "V7": "feel justice", "V8": "feel awe at the scale", "V9": "enjoy a story", "V10": "stay in the loop",
               "V11": "decide something soon", "V12": "relax and enjoy"}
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
    return folder + "/../model/weights.json"


def load_weights(path=None):
    with open(path if path else _default_weights_path(), encoding="utf-8") as f:
        return json.load(f)


# =============================================================================== 2. the views model (v1.2)
def validate(c):
    """Rubric keys only. Return a list of problems; an empty list means the candidate can be scored."""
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
    off = scorer_offsets or {}
    return {d: c[d] - off.get(d, 0.0) for d in DRIVERS}


def gates(c, scorer_offsets=None):
    """The model's 3 gate features (02 thresholds, long-form rule). The skill's Step 2 adds the Shorts G1 rule."""
    dv = corrected_drivers(c, scorer_offsets)
    d2, d4 = round(dv["D2"]), round(dv["D4"])
    return {"gate_fit_fail": 1.0 if (d2 < 2 or d4 < 2) else 0.0,
            "gate_safety_fail": 1.0 if (c["forecast"] == 1 or (c["policy_or_politics_debate"] == 1 and d4 <= 1)) else 0.0,
            "gate_format_short": 1.0 if (d4 <= 1 or c["fits_in_60_seconds"] == 1) else 0.0}


def build_features(c, weights, scorer_offsets=None):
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
    """P: the 02 rubric total (0 to 100) from the raw scores Claude gave."""
    w = weights["prior"]["long_weights" if fmt == "long" else "shorts_weights"]
    s = sum(w[d] * c[d] for d in DRIVERS) / 3.0
    return s - (weights["prior"]["penalty_generic"] if c["tips_or_warning_list"] == 1 else 0.0)


def _dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))


def _interp(x, xs, ys):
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
    """Score one rubric candidate (only the keys in KNOWN_KEYS). Same output as model/tf_model_proto.py v1.2."""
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


def self_check(weights, tol=None):
    """Numbers vs train.py (weights selfcheck rows), the 05 anchors (gates applied) and the input checks."""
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
        if all(abs(v - round(v)) < 1e-12 for v in row["x"]):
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
    order_ok = min(rs[n] for n in A["upper"]) > max(rs[n] for n in A["lower"])
    neet = next(r for r in A["rows"] if r["name"] == "NEET")
    neet_g2 = neet["x"][feats.index("gate_safety_fail")] >= 0.5
    notes.append(f"anchors (gates applied): {', '.join(A['upper'])} above {', '.join(A['lower'])}: {'PASS' if order_ok else 'FAIL'}")
    notes.append(f"anchor: NEET fails G2: {'PASS' if neet_g2 else 'FAIL'}")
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
    notes.append(f"unknown key 'newspeg' warned: {'PASS' if typo_ok else 'FAIL'}")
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


# =============================================================================== 5. plain words (used by the steps)
def parse_date(s):
    if isinstance(s, datetime.date):
        return s
    return datetime.date.fromisoformat(str(s).strip()[:10])


def date_words(d, year=False):
    d = parse_date(d)
    s = f"{d.day} {d.strftime('%b')}"
    return s + f" {d.year}" if year else s


def in_10(p):
    """Natural frequency: 0.63 -> 'about 6 in 10'."""
    if p is None:
        return "unknown"
    if p < 0.05:
        return "fewer than 1 in 20"
    if p < 0.1:
        return "fewer than 1 in 10"
    if p > 0.95:
        return "nearly all"
    return f"about {int(round(p * 10))} in 10"


def views_words(n):
    """Indian number words: 6537 -> '6,500'; 123456 -> '1.2 lakh'; 21000000 -> '2.1 crore'."""
    if n is None:
        return "unknown"
    n = float(n)
    if n < 1000:
        return f"{int(round(n, -1)):,}"
    if n < 100000:
        digits = len(str(int(n))) - 2
        return f"{int(round(n, -digits)):,}"
    if n < 10000000:
        v = round(n / 100000.0, 1)
        return (f"{v:.1f}".rstrip("0").rstrip(".")) + " lakh"
    v = round(n / 10000000.0, 1)
    return (f"{v:.1f}".rstrip("0").rstrip(".")) + " crore"


def horizon_words(days):
    return "1 week later" if days <= 7 else "2 weeks later"


# =============================================================================== 3. step functions
def model_route(c):
    """The page route (R1 Tamil Nadu, R2 India to Tamil, R3 World to Tamil) mapped to the rubric route the model was
    trained on: a world story that touches Indian or Tamil wallets is R2 in the rubric; only a world story with no
    Indian stake is R3 (model/blind/rubric_blind.md)."""
    r = c["route"]
    if r == "R3":
        return "R2" if c.get("wallet_stake") is True else "R3"
    return r


def rubric_candidate(c):
    """Only the keys the views model reads (lead's open item: pass only rubric keys to the model)."""
    out = {d: c["drivers"][d]["score"] for d in DRIVERS}
    out.update({f: c["flags"][f] for f in FLAGS})
    out["pillar"], out["route"], out["vein"] = c["pillar"], model_route(c), c["vein"]
    return out


def fit_step(c):
    """Step 1: channel fit (pillar, 5-question topic filter, auto-reject: foreign or unknown, pure tech, repeats)."""
    fit = c["fit"]
    bad = []
    if c["pillar"] == "none":
        bad.append("it fits none of our 4 pillars")
    for q in FIVE_Q:
        if not fit["five_questions"][q]["yes"]:
            bad.append(f"topic filter '{q.replace('_', ' ')}' is no ({fit['five_questions'][q]['why']})")
    if fit["foreign_or_unknown"] and not c.get("wallet_stake"):
        bad.append("a foreign or unknown subject with no money link to Indian or Tamil viewers")
    if fit["pure_tech"]:
        bad.append("pure tech (auto-reject)")
    if fit.get("repeat_of") and not fit.get("new_angle_on_repeat"):
        bad.append(f"we already made '{fit['repeat_of']}' and there is no new angle")
    if bad:
        return {"step": 1, "status": "fail", "reason": bad[0], "short": bad[0], "all": bad, "label": "JUDGMENT"}
    return {"step": 1, "status": "pass", "reason": fit["why"], "label": "JUDGMENT"}


UNREAD_MARKS = ("to read during research", "not read yet", "not found")


def source_unread(s):
    """True when a source cannot count as read (review round 3): `read` is false, its title says it is still to be
    read or was not found, or its url is a bare homepage (no page path). A primary source counts only once read."""
    if not isinstance(s, dict):
        return True
    if s.get("read") is False:
        return True
    title = str(s.get("title", "")).lower()
    if any(m in title for m in UNREAD_MARKS):
        return True
    url = s.get("url")
    if isinstance(url, str) and url.startswith(("http://", "https://")) and not s.get("file"):
        u = urlparse(url)
        if u.path in ("", "/") and not u.query:
            return True
    return False


def gate_step(c, fmt_asked, sources=None):
    """Step 2: G1 to G4. Returns the step dict plus the format after the G4 router.

    sources (optional, id -> source): when given, G3 also checks that at least one primary source was read. If
    none was, the gate still passes but the step carries a cap: the idea can be MAYBE at most (SKILL.md rule 10:
    a GO pick needs a read primary source before the page is shown)."""
    s = {d: c["drivers"][d]["score"] for d in DRIVERS}
    fl = c["flags"]
    g4_short = s["D4"] <= 1 or fl["fits_in_60_seconds"] == 1
    fmt = "short" if (fmt_asked == "short" or g4_short) else "long"
    g1_need_d4 = 2 if fmt == "long" else 1
    g1_bad = []
    if s["D2"] < 2:
        g1_bad.append(f"not about our viewers' own money or life (scored {s['D2']} of 3, needs 2)")
    if s["D4"] < g1_need_d4:
        g1_bad.append(f"too little hidden money system to explain (scored {s['D4']} of 3, needs {g1_need_d4} for a "
                      f"{'long video' if fmt == 'long' else 'Short'})")
    if c["route"] == "R3" and not c.get("wallet_stake"):
        g1_bad.append("a world story with no money link to Indian or Tamil viewers")
    saf = c["safety"]
    g2_bad = []
    if fl["forecast"] == 1:
        g2_bad.append("a forecast that will be settled before or soon after we publish (02: never forecast)")
    if fl["policy_or_politics_debate"] == 1 and s["D4"] <= 1:
        g2_bad.append("a policy or politics debate with no money system behind it")
    names = {"political_side": "it takes a political side", "stock_tips": "it gives stock tips", "fan_war": "it feeds a fan war",
             "defamation_risk": "it risks defamation", "faith_or_tragedy_risk": "it could hurt faith or a tragedy's victims"}
    for k in SAFETY_KEYS:
        if saf[k]:
            g2_bad.append(names[k])
    data = c["data"]
    g3_bad = []
    if not data["core_numbers_checkable"]:
        g3_bad.append("the core numbers cannot be checked against primary sources")
    elif not data["primary_source_ids"]:
        g3_bad.append("no primary source listed for the core numbers")
    unread = []
    if sources is not None and not g3_bad:
        unread = [i for i in data["primary_source_ids"] if source_unread(sources.get(i))]
    cap = bool(unread) and len(unread) == len(data["primary_source_ids"])
    res = {"G1_fit": "fail" if g1_bad else "pass", "G2_safety": "fail" if g2_bad else "pass",
           "G3_data": "fail" if g3_bad else ("pass (primary not read)" if cap else "pass"),
           "G4_format": ("Short" if fmt == "short" else "Long") + (" (routed by G4)" if g4_short and fmt_asked == "long" else "")}
    bad = [("G1 fit: " + b) for b in g1_bad] + [("G2 safety: " + b) for b in g2_bad] + [("G3 data: " + b) for b in g3_bad]
    routed = g4_short and fmt_asked == "long"
    step = {"step": 2, "status": "fail" if bad else "pass", "gates": res, "all": bad, "short": bad[0] if bad else "",
            "reason": bad[0] if bad else ("all 4 gates pass" + ("; G4 says it fits a Short" if routed else "")
                                          + (f"; G3: no primary source read yet ({', '.join(unread)}), so MAYBE at most"
                                             if cap else "")),
            "label": "JUDGMENT (scores) and EVIDENCE (G3 sources)"}
    if cap and not bad:
        step["cap"] = "MAYBE"
        step["cap_short"] = ("we have not read a primary source for its numbers yet (a filing, regulator or official "
                             "page); we read it before we call it GO")
    return step, fmt, routed


def _c_bin(c):
    if c >= 0.5:
        return ">=50%"
    if c >= 0.25:
        return "25-50%"
    if c >= 0.10:
        return "10-25%"
    return "<10%"


def _k_table(k):
    ks = [0, 1, 2, 3, 5, 7]
    return max(x for x in ks if x <= max(0, int(k)))


def _d2_bin(v):
    if v >= 0.5:
        return ">=50%"
    if v >= 0.3:
        return "30-50%"
    if v >= 0.15:
        return "15-30%"
    return "<15%"


def points_rule(t, weights):
    """03 section C step 4 (shown as a cross-check only; 03 says it was tuned on all the data). It reads the day-2 or
    day-3 share, so it is used only up to 3 days after the peak."""
    pr = weights["timing"]["points_rule"]
    if t.get("status") != "past_peak" or not _is_number(t.get("days_since_peak")) or t["days_since_peak"] > 3:
        return None
    share = t.get("day2_share")
    if share is None and t.get("days_since_peak") in (2, 3):
        share = t.get("share_of_peak_today")
    if share is None or t.get("peg_type") not in pr["type"]:
        return None
    pts = pr["type"][t["peg_type"]] + pr["day2_or_3_share"][_d2_bin(share)]
    if (t.get("rise_days") or 0) >= 2:
        pts += pr["climbed_2_plus_days_before_peak"]
    if t.get("peak_over_baseline") is not None and t["peak_over_baseline"] < 10:
        pts += pr["peak_under_10x_normal"]
    cal = weights["timing"]["points_rule_calibration"]
    if pts <= -3:
        row = cal[0]
    elif pts <= -1:
        row = cal[1]
    elif pts <= 1:
        row = cal[2]
    elif pts <= 3:
        row = cal[3]
    else:
        row = cal[4]
    return {"points": pts, "p7": row["share_r7_ge10"], "p14": row["share_r14_ge10"], "n": row["n"]}


def _kept(p10, p25, horizon, who="trends like this"):
    """'about 5 in 10 trends like this still had a tenth of their peak interest 2 weeks later, and about 1 in 10
    still had a quarter'. 'Still wanted' on the page means a tenth of the peak or more (03's 'warm')."""
    s = f"{in_10(p10)} {who} still had a tenth of their peak interest {horizon_words(horizon)}"
    if p25 is not None:
        s += f", and {in_10(p25)} still had a quarter"
    return s


def _exact(n):
    """Exact Indian-style count under 1 lakh (1,275), else lakh or crore words."""
    return f"{int(n):,}" if n < 100000 else views_words(n)


def _size_words(t, floor, floor_ok):
    tr, wk = t.get("trends_traffic"), t.get("wiki_peak_views")
    if floor_ok is None:
        return "this trend's size is not measured (we need Google Trends 2,000+ or a Wikipedia peak of 5,000+ a day)"
    if wk is not None:
        return f"this trend is small (Wikipedia peak {_exact(wk)} a day, under {_exact(floor['wiki_peak_min'])})"
    return f"this trend is small (Google Trends {_exact(tr)}+ searches, under {_exact(floor['trends_traffic_min'])})"


def _small_words(t, floor, floor_ok, pob, near_normal):
    """Card words for a curve too small to be a trend (review round 2): no table chance is quoted."""
    tr, wk = t.get("trends_traffic"), t.get("wiki_peak_views")
    if near_normal:
        return f"The news is small (Wikipedia visits only about {max(1, round(pob))}x usual)"
    if wk is not None:
        return f"The news is small ({_exact(wk)} Wikipedia visits a day; a real trend has {_exact(floor['wiki_peak_min'])}+)"
    return (f"The news is small (about {_exact(tr)} Google searches; a real trend has "
            f"{_exact(floor['trends_traffic_min'])}+)")


def _small_note(t, floor, floor_ok, pob, near_normal, p_table):
    """Details note for a too-small curve: the numbers and the unused table chance."""
    bits = []
    if t.get("wiki_peak_views") is not None:
        bits.append(f"Wikipedia peak {_exact(t['wiki_peak_views'])} a day (tables learned on {_exact(floor['wiki_peak_min'])}+)")
    if t.get("trends_traffic") is not None:
        bits.append(f"Google Trends {_exact(t['trends_traffic'])}+ (floor {_exact(floor['trends_traffic_min'])})")
    if _is_number(pob):
        bits.append(f"peak {pob:.1f}x its normal level" + (" (under 3x: near normal, so a tenth of the peak is reached "
                                                            "by normal interest alone)" if near_normal else ""))
    return ("too small to read as a trend: " + "; ".join(bits)
            + f"; the table would say {in_10(p_table)}, but it does not apply, so it is not shown on the card")


def timing_call(t, run_date, weights):
    """Step 3 for a NOW topic. Returns decision, the chance on the publish date, how it was found, and a plain line.

    'Still wanted' = interest on publish day at a tenth (10%) of the trend's peak or more (03's 'warm'); where the
    table has it, the card also says how many kept a quarter (25%, 03's 'hot'). Curve-based calls (rising,
    past_peak) with measured false (news counts, not a real curve) are held at HOOK ONLY in both directions."""
    tim = weights["timing"]
    run_date = parse_date(run_date)
    pub = parse_date(t["publish_by"])
    L = (pub - run_date).days
    horizon = 7 if L <= 7 else 14
    pkey = "p7_ge10" if horizon == 7 else "p14_ge10"
    qkey = "p7_ge25" if horizon == 7 else "p14_ge25"
    status, ptype = t["status"], t["peg_type"]
    measured = bool(t.get("measured"))
    notes, analyst = [], ""
    if L > 14:
        notes.append("we publish more than 14 days from now; our tables stop at 14 days, so this chance is an upper bound")
    peg_date = parse_date(t["peg_date"]) if t.get("peg_date") else None
    if status == "scheduled_ahead" and peg_date is not None and pub > peg_date:
        status = "scheduled_past"
        notes.append(f"the peg date {date_words(peg_date)} falls before our publish date, so it counts as past")
    floor = tim.get("floor", {"trends_traffic_min": 2000, "wiki_peak_min": 5000})
    tr, wk = t.get("trends_traffic"), t.get("wiki_peak_views")
    if tr is None and wk is None:
        floor_ok = None
    else:
        floor_ok = (tr is not None and tr >= floor["trends_traffic_min"]) or (wk is not None and wk >= floor["wiki_peak_min"])
    p, p25, method, plain, decision = None, None, "", "", None
    curve_based = status in ("rising", "past_peak")
    if status == "scheduled_past" and ptype == "film":
        # 03: film and series releases last (85 in 100 rising film trends still had a tenth of their peak at +14
        # days). A release that is past by publish day is read with that table, counted from the release day.
        days_after = (pub - peg_date).days if peg_date else L
        row = tim["rising_by_type"]["film"]
        col = 7 if days_after <= 7 else 14
        p = row["p_still_10pct_at_7d" if col == 7 else "p_still_10pct_at_14d"]
        method = (f"film rule: releases last; we publish {days_after} days after the release on "
                  f"{date_words(peg_date) if peg_date else 'its date'}, read with the table of {row['n']} past film and "
                  "show releases (03; this table was not tested on later months)")
        analyst = f"rising_by_type film, n {row['n']}, column +{col} days"
        if days_after > 14:
            notes.append("we publish more than 14 days after the release; our film table stops at 14 days, so treat it as rough")
        plain = _kept(p, None, col, "film and show releases")
    elif status == "scheduled_past":
        p = 0.0 if ptype == "yearly" else tim["rising_by_type"]["scheduled"]["p_still_10pct_at_14d"]
        method = "hard rule: a dated event already past by publish day (03: 9% of matches and results, 0% of yearly days)"
        analyst = "hard rule scheduled_past (rising_by_type scheduled or yearly)"
        plain = (f"No. The date will be past when we publish; {in_10(p)} dated events like this still had a tenth of "
                 "their peak interest 2 weeks after the day, so we skip the news angle")
        decision = "SKIP NEWS ANGLE"
    elif status == "scheduled_ahead":
        tm_ = tim.get("type_map_prepeak", {}).get(ptype, "SCHED")
        pre = next((r for r in tim.get("prepeak_by_type", []) if r["type"] == tm_), None)
        share = pre["pre_share"] if pre else None
        method = "hard rule: the date is still ahead, so publish 0 to 3 days before it (03 section C step 2)"
        analyst = f"hard rule scheduled_ahead (prepeak_by_type {tm_})"
        d_words = date_words(peg_date) if peg_date else "the date"
        plain = (f"Yes. The date is {d_words}, after we publish. For dated events, "
                 + (f"{in_10(share)} of the extra interest comes before the day" if share is not None else "interest builds before the day")
                 + f", so we publish 0 to 3 days before {d_words}")
        decision = "GO NEWS"
        if peg_date and (peg_date - pub).days > 3:
            notes.append(f"publish_by is {(peg_date - pub).days} days before the date; 03 says 0 to 3 days before is best")
    elif status == "rising":
        row = tim["rising_by_type"].get(ptype) or tim["rising_by_type"]["other"]
        p = row["p_still_10pct_at_7d" if horizon == 7 else "p_still_10pct_at_14d"]
        method = f"table of past rising '{ptype}' trends ({row['n']} of them, 03; this table was not tested on later months)"
        analyst = f"rising_by_type {ptype}, n {row['n']}, column +{horizon} days"
        if row["n"] < 30:
            notes.append(f"based on only {row['n']} past trends, so it is thin")
        plain = _kept(p, None, horizon, f"{ptype} trends that were still rising")
    else:  # past_peak
        k, c = t["days_since_peak"], t["share_of_peak_today"]
        kk = _k_table(k)
        if kk == 0:
            kk = 1
        cb = _c_bin(c)
        row = next((r for r in tim["lookup_spot_day"] if r["k"] == kk and r["c_bin"] == cb), None)
        if row is None:
            row = next(r for r in tim["lookup_spot_day"] if r["k"] == kk)
        p, p25 = row[pkey], row.get(qkey)
        method = (f"table of past trends: {k} days after the peak, today at {round(c * 100)}% of the peak "
                  f"({row['n']} past trends like this, 03; this table was not tested on later months)")
        analyst = (f"lookup_spot_day row k {kk}, c {cb}, n {row['n']}, {pkey} {p:.3f}"
                   + (f", {qkey} {p25:.3f}" if p25 is not None else ""))
        if row["n"] < 30:
            notes.append(f"based on only {row['n']} past trends, so it is thin")
        if k == 1:
            notes.append("only 1 day after the peak: day 1 separates trends poorly, so check again tomorrow (03)")
        if k > 7:
            notes.append(f"{k} days after the peak is outside our tables (they stop at day 7), so we read the day-7 row "
                         "and treat the chance as rough")
        plain = _kept(p, p25, horizon)
    floor_capped = False
    held = False
    too_small = False
    before_peg = False
    p_table = p
    pob = t.get("peak_over_baseline")
    from_table = decision is None   # hard-rule decisions (dated events) are never overridden below
    if decision is None:
        if p >= RULES["timing_go_news"]:
            decision = "GO NEWS"
        elif p >= RULES["timing_hook_only"]:
            decision = "HOOK ONLY"
        else:
            decision = "SKIP NEWS ANGLE"
    near_normal = from_table and _is_number(pob) and pob < RULES["timing_min_peak_over_baseline"]
    if from_table:
        if status == "past_peak" and peg_date is not None and (t.get("peak_date") or _is_number(t.get("days_since_peak"))):
            # review round 3: collect_signals counts days_since_peak from the curve's last day (Wikipedia data ends the
            # day before the run), so use its peak_date when given; else run date minus 1 minus days_since_peak
            peak_day = (parse_date(t["peak_date"]) if t.get("peak_date")
                        else run_date - datetime.timedelta(days=1 + int(t["days_since_peak"])))
            if (peg_date - peak_day).days >= RULES["timing_peak_before_peg_days"]:
                before_peg = True
                notes.append(f"the curve's peak ({date_words(peak_day)}) is before the news on {date_words(peg_date)}, so "
                             "the curve does not show this news yet; measure it again in 2 days (Job E)")
    if from_table and (floor_ok is False or near_normal):
        # Review round 2 (JUDGMENT): the 03 tables were learned on spikes of 5,000+ views a day. A small or
        # near-normal curve is not a trend, so its table chance is not quoted: we treat the topic as timeless.
        too_small = True
        decision = "HOOK ONLY"
        notes.append(_small_note(t, floor, floor_ok, pob, near_normal, p_table))
        p, p25 = None, None
        analyst = (analyst + "; " if analyst else "") + "table not used (too small to be a trend)"
        plain = ("Partly. " + _small_words(t, floor, floor_ok, pob, near_normal)
                 + ", so we tell it as a timeless story with the news as the opening")
    elif from_table and before_peg:
        decision = "HOOK ONLY"
        notes.append(f"the table chance ({in_10(p_table)}) describes the old peak, not this news, so it is not used")
        p, p25 = None, None
        analyst = (analyst + "; " if analyst else "") + "table not used (curve ends before the news)"
        plain = ("Partly. Our curve ends before this news, so it cannot show the new interest yet; the news is just our "
                 "hook, and we check again in 2 days")
    elif from_table:
        if decision == "GO NEWS" and floor_ok is not True:
            decision = "HOOK ONLY"
            floor_capped = True
            notes.append("the trend's size is " + ("under the floor" if floor_ok is False else "not measured")
                         + " (Trends 2,000+ or Wikipedia 5,000+ a day), so at most HOOK ONLY")
        if curve_based and not measured and decision != "HOOK ONLY":
            held = True
            notes.append(f"the curve is estimated from news counts, not measured, so a {decision} call is held at "
                         "HOOK ONLY (rough)")
            decision = "HOOK ONLY"
        lead = {"GO NEWS": "Yes. ", "HOOK ONLY": "Partly. ", "SKIP NEWS ANGLE": "No. "}[decision]
        body = plain[0].upper() + plain[1:]
        if floor_capped:
            plain = (lead + body.split(", and ")[0] + ", but " + _size_words(t, floor, floor_ok)
                     + ", so the news is only our hook")
        elif held:
            plain = lead + body + ". Rough: from news counts, not a measured curve, so we use the news only as the hook"
        else:
            tail = {"GO NEWS": "", "HOOK ONLY": ", so we use the news only as the hook",
                    "SKIP NEWS ANGLE": ", so we skip the news angle"}[decision]
            plain = lead + body + tail
    elif curve_based and not measured:
        notes.append("the curve is estimated from news counts, not measured (rough)")
    plain = plain.rstrip(".") + "."
    cross = {}
    if t.get("status") == "past_peak" and _is_number(t.get("days_since_peak")) and t["days_since_peak"] <= 3:
        d2 = t.get("day2_share")
        if d2 is None and t.get("days_since_peak") == 2:
            d2 = t.get("share_of_peak_today")
        if d2 is not None:
            r = next((r for r in tim.get("early_signal_d2", []) if r["d2_bin"] == _d2_bin(d2)), None)
            if r:
                cross["day2_table"] = {"day2_share": d2, "bin": r["d2_bin"], "p14_after_peak": r["share_r14_ge10"],
                                       "n": r["n"],
                                       "note": "03: on later months the day-2 share put a lasting trend above a fading one about 84 times in 100"}
    pts = points_rule(t, weights)
    if pts:
        cross["points_rule"] = pts
    rough = curve_based and not measured
    if too_small:
        label = "JUDGMENT (the curve is too small for the 03 tables, so no table chance is used)"
    elif before_peg:
        label = "JUDGMENT (the curve ends before the news, so no table chance is used)"
    else:
        label = "EVIDENCE (03 tables)" + ("; inputs estimated from news counts, so JUDGMENT (rough)" if rough else "")
    return {"decision": decision, "p_publish": p, "p_quarter": p25, "horizon_days": horizon, "days_to_publish": L,
            "method": method, "analyst": analyst, "plain": plain, "notes": notes, "floor_ok": floor_ok,
            "floor_capped": floor_capped, "held_by_rough_curve": held, "rough": rough, "cross_checks": cross,
            "too_small": too_small, "curve_before_peg": before_peg, "label": label}


def timing_step(c, run_date, weights):
    t = c["timing"]
    if t["kind"] == "TIMELESS":
        return {"step": 3, "status": "skip", "reason": "TIMELESS: " + t["daily_trigger"], "label": "JUDGMENT"}, None
    call = timing_call(t, run_date, weights)
    status = "weak" if call["decision"] == "SKIP NEWS ANGLE" else "pass"
    reason = call["decision"] + ": " + call["plain"]
    short = (f"the news will be old by publish day ({in_10(call['p_publish'])} still wanted)" if status == "weak" else "")
    return {"step": 3, "status": status, "reason": reason, "short": short, "label": call["label"]}, call


def saturation_verdict(rel, yr, weights):
    """02 section 3.3 rules on youtube_supply numbers. rel / yr: dicts with n_tamil, median_views_tamil,
    max_views_tamil, n_tamil_100k (relevance search and 'this year' search)."""
    S = weights["saturation"]
    v = {x["verdict"]: x for x in S["verdicts_in_order"]}
    dead = S.get("dead_rule")
    if rel["n_tamil"] <= v["OPEN GAP"]["n_tamil_max"] and yr["n_tamil"] <= RULES["open_gap_max_this_year"]:
        # review round 2 (JUDGMENT): both searches must show 3 or fewer Tamil long videos; a topic with 2 Tamil
        # videos over 1 lakh this year is not an open gap even if the relevance search shows few
        return "OPEN GAP"
    if yr["n_tamil"] >= v["SATURATED"]["n_tamil_min"] and yr["median_views_tamil"] < v["SATURATED"]["median_views_below"]:
        return "SATURATED"
    if yr["n_tamil_100k"] >= v["HOT"]["n_100k_min"]:
        return "HOT"
    if dead and rel["n_tamil"] >= dead["relevance_n_tamil_min"] and yr["n_tamil"] <= dead["this_year_n_tamil_max"] \
            and rel["median_views_tamil"] < dead["relevance_median_below"] and rel["max_views_tamil"] < dead["relevance_max_below"]:
        return "DEAD"
    return "CROWDED"


def saturation_step(c, weights):
    s = c["saturation"]
    v = s["verdict"]
    nums = s.get("numbers")
    computed = None
    if nums and isinstance(nums, dict) and "relevance" in nums and "this_year" in nums:
        computed = saturation_verdict(nums["relevance"], nums["this_year"], weights)
    label = {"youtube_supply": "EVIDENCE (YouTube search counts)", "data_api": "EVIDENCE (YouTube Data API counts)",
             "web_search_rough": "JUDGMENT (rough: web search only)", "not_checked": "not checked"}[s["method"]]
    if v == "NOT CHECKED" or s["method"] == "not_checked":
        return {"step": 4, "status": "weak", "reason": "saturation not checked (" + s["why"] + ")", "label": label,
                "short": "Tamil YouTube supply not checked",
                "verdict": "NOT CHECKED", "computed": computed}
    if v == "OPEN GAP":
        st, why = "pass", "few Tamil long videos on this; " + s["why"]
    elif v in ("CROWDED", "HOT"):
        st = "pass" if s["angle_fresh"] else "weak"
        why = (f"{v}: " + ("our angle is fresh; " if s["angle_fresh"] else "our angle is the same as the others; ") + s["why"])
    else:
        st = "pass" if s["angle_clearly_new"] else "weak"
        why = (f"{v}: " + ("but our question is clearly new; " if s["angle_clearly_new"] else "and our angle is not clearly new; ")
               + s["why"])
    short = f"{v.lower()} on Tamil YouTube, and our angle is not new" if st == "weak" else ""
    return {"step": 4, "status": st, "reason": why, "short": short, "label": label, "verdict": v, "computed": computed}


def demand_level(d, run_date):
    """Step 5 level from the evidence. Ask kinds: audience_theme (04 themes), fresh_comments, reddit,
    instagram_comments, trends. Outlier proof: a similar Tamil video at 2x+ its channel's usual in the last 12 months.
      3 = outlier and 2+ ask kinds; 2 = outlier and 1 ask kind, or 2+ ask kinds; 1 = 1 ask kind, or outlier alone;
      0 = nothing. Items with no source id do not count."""
    run_date = parse_date(run_date)
    kinds = sorted({e["kind"] for e in d["evidence"] if e["kind"] in ASK_KINDS and e.get("source_ids")})
    o = d.get("outlier")
    has_out, strong, out_note = False, False, "no outlier proof"
    if o:
        age = (run_date - parse_date(o["date"])).days
        if o["multiple"] >= RULES["outlier_min_multiple"] and 0 <= age <= RULES["outlier_max_age_days"] and o.get("source_ids"):
            has_out = True
            strong = o["multiple"] >= RULES["outlier_strong_multiple"]
            out_note = f"outlier: {o['title']} ({o['channel']}) at {o['multiple']:.1f}x its channel's usual"
        else:
            out_note = "outlier given but it does not count (needs 2x+, within 12 months, with a source)"
    n = len(kinds)
    if has_out and n >= 2:
        lvl = 3
    elif (has_out and n == 1) or n >= 2:
        lvl = 2
    elif n == 1 or has_out:
        lvl = 1
    else:
        lvl = 0
    return lvl, kinds, has_out, strong, out_note


def demand_step(c, run_date):
    d = c["demand"]
    lvl, kinds, has_out, strong, out_note = demand_level(d, run_date)
    claimed = d["level"]
    used = min(lvl, claimed)
    note = ""
    if claimed < lvl:
        note = f"; Claude said {claimed}, the evidence supports {lvl}, we use {claimed}"
    reason = (f"level {used}: " + (", ".join(k.replace("_", " ") for k in kinds) if kinds else "no audience ask found")
              + "; " + out_note + note)
    st = "pass" if used >= RULES["demand_go"] else "weak"
    return {"step": 5, "status": st, "reason": reason, "short": "no proof viewers ask for it" if st == "weak" else "",
            "label": "EVIDENCE" if (kinds or has_out) else "JUDGMENT",
            "level": used, "level_computed": lvl, "kinds": kinds, "outlier": has_out, "outlier_strong": strong}


def value_scope_step(c, fmt):
    """Step 6. Returns (step, final_format, routed_by_scope)."""
    v, sc = c["value"], c["scope"]
    vals = sorted(set(v["values"]), key=lambda x: int(x[1:]))
    sit = sum(sc["sit"][k] for k in SIT_KEYS)
    routed = False
    if fmt == "long" and sit < RULES["sit_long_min"]:
        fmt = "short"
        routed = True
    if fmt == "long":
        ok = len(vals) >= RULES["value_long_min"] and any(x in vals for x in RULES["value_core"])
        need = f"3+ values with V1 or V2 (has {', '.join(vals) or 'none'})"
    else:
        ok = len(vals) >= RULES["value_short_min"]
        need = f"1+ value (has {', '.join(vals) or 'none'})"
    reason = (f"viewers get: {v['viewer_gets']}; story strength (sit test) {sit} of 21" + (" (under 14, so it becomes a Short)" if routed else "")
              + ("" if ok else "; value is thin: needs " + need))
    return ({"step": 6, "status": "pass" if ok else "weak", "reason": reason, "short": "" if ok else "thin value for viewers",
             "label": "JUDGMENT", "sit_total": sit,
             "values": vals}, fmt, routed)


def score_step(p, calibrated=True):
    """Step 7 bands. The bands sit on the blind labellers' scale; without scorer offsets the label says they are
    uncalibrated for this scorer (review round 2)."""
    if p >= RULES["p_go"]:
        st = "pass"
    elif p >= RULES["p_floor"]:
        st = "weak"
    else:
        st = "fail"
    lab = "JUDGMENT (rubric scores by Claude" + ("" if calibrated else "; no scorer calibration, so the bands are rough") + ")"
    return {"step": 7, "status": st, "label": lab,
            "short": "" if st == "pass" else f"psychology score {p:.0f} (needs 55)",
            "reason": f"psychology score {p:.0f} of 100 (55+ passes, 40 to 54 is weak, under 40 drops)"}


# =============================================================================== 4. verdict and order
def verdict_from_steps(steps):
    """GO: all pass. MAYBE: no fail and exactly one weak, or all pass with a MAYBE cap (G3: no primary source read yet).
    DROP: a fail (first one) or a second weak step."""
    weak = []
    for s in sorted(steps, key=lambda s: s["step"]):
        if s["status"] == "fail":
            return "DROP", s["step"], s.get("short") or s["reason"]
        if s["status"] == "weak":
            weak.append(s)
            if len(weak) == 2:
                return "DROP", s["step"], ("2 weak steps: " + (weak[0].get("short") or weak[0]["reason"]) + "; and "
                                           + (s.get("short") or s["reason"]))
    if weak:
        return "MAYBE", weak[0]["step"], weak[0].get("short") or weak[0]["reason"]
    capped = next((s for s in sorted(steps, key=lambda s: s["step"]) if s.get("cap") == "MAYBE"), None)
    if capped is not None:   # review round 3: a GO needs a primary source we have read
        return "MAYBE", capped["step"], capped.get("cap_short") or capped["reason"]
    return "GO", None, ""


def order_key(t):
    cz = t.get("s2_centred")
    return (VERDICT_RANK[t["verdict"]], -t["p_score"], -t["demand_level"], -(cz if cz is not None else -1e9), t["id"])


def evaluate_topic(c, run_date, weights, usual_long=None, usual_short=None, scorer_offsets=None, sources=None):
    """All 7 steps for one candidate, the verdict, the views model output and the card lines.

    scorer_offsets (optional, from calibrate_scorer.py): per-driver offsets subtracted from Claude's scores before
    P and the views model, so P sits on the scale of the blind labellers it was tested with. The gates still read
    Claude's whole-number scores. sources (optional, id -> source) lets G3 check that a primary source was read."""
    steps = [fit_step(c)]
    g, fmt, routed_g4 = gate_step(c, c["format"], sources)
    steps.append(g)
    tstep, tcall = timing_step(c, run_date, weights)
    steps.append(tstep)
    sstep = saturation_step(c, weights)
    steps.append(sstep)
    dstep = demand_step(c, run_date)
    steps.append(dstep)
    vstep, fmt, routed_scope = value_scope_step(c, fmt)
    steps.append(vstep)
    rc = rubric_candidate(c)
    p_raw = prior_score(rc, weights, fmt)
    if scorer_offsets:
        p = prior_score(dict(rc, **corrected_drivers(rc, scorer_offsets)), weights, fmt)
    else:
        p = p_raw
    steps.append(score_step(p, calibrated=bool(scorer_offsets)))
    verdict, at_step, why = verdict_from_steps(steps)
    model = predict(rc, weights, fmt=fmt, usual=usual_long if fmt == "long" else usual_short,
                    demand_proof=dstep["outlier_strong"], saturation=sstep["verdict"], scorer_offsets=scorer_offsets)
    long_model = model if fmt == "long" else predict(rc, weights, fmt="long", usual=usual_long,
                                                     demand_proof=dstep["outlier_strong"], saturation=sstep["verdict"],
                                                     scorer_offsets=scorer_offsets)
    rough = []
    if c["saturation"]["method"] == "web_search_rough":
        rough.append("saturation from web search only")
    if tcall and tcall.get("rough"):
        rough.append("timing from news counts")
    t = {"id": c["id"], "title": c["title"], "angle": c["angle"], "route": c["route"], "route_name": PAGE_ROUTE[c["route"]],
         "model_route": rc["route"], "pillar": c["pillar"], "pillar_name": PAGE_PILLAR[c["pillar"]], "vein": c["vein"],
         "format_asked": c["format"], "format": fmt, "routed_to_short": bool(fmt == "short" and c["format"] == "long"),
         "routed_by": ("G4" if routed_g4 else ("sit test" if routed_scope else None)),
         "kind": c["timing"]["kind"], "publish_by": c["timing"].get("publish_by"), "peg": c["timing"].get("peg"),
         "peg_date": c["timing"].get("peg_date"), "timing_inputs": c["timing"],
         "verdict": verdict, "decided_at_step": at_step, "decided_at": STEP_NAMES.get(at_step) if at_step else None,
         "reason": why, "steps": steps, "p_score": p, "p_score_raw": p_raw, "scorer_offsets_used": bool(scorer_offsets),
         "p_format": fmt,
         "p_centred": long_model["challenger"]["p_centred"], "p_top_fifth": long_model["challenger"]["p_top_fifth"],
         "s2_centred": long_model["centred_lr"], "s2_leans_low": long_model["leans_low"],
         "demand_level": dstep["level"], "timing": tcall, "saturation_verdict": sstep["verdict"], "model": model,
         "long_model_log": long_model["log"], "rubric": rc, "rough": rough,
         "drivers": c["drivers"], "flags": c["flags"], "value": c["value"], "scope": c["scope"],
         "demand": c["demand"], "saturation": c["saturation"], "source_ids": c["source_ids"]}
    t["card"] = card_lines(t, c, weights)
    return t


def card_lines(t, c, weights):
    """The plain lines on the card (design decision 1). Model source ids M1 (views model), M2 (timing study)."""
    v = c["value"]
    careful = v["careful"].rstrip()
    if t["verdict"] == "MAYBE":
        careful = careful + ("" if careful.endswith(".") else ".") + " MAYBE because: " + t["reason"] + "."
    lines = {"why_it_works": list(v["why_it_works"])[:3], "curiosity": v["curiosity_point"], "viewer_gets": v["viewer_gets"],
             "careful": careful, "who_profits": v["who_profits"]}
    if t["timing"]:
        lines["still_hot"] = t["timing"]["plain"] + " [M2]"
    else:
        lines["still_hot"] = None
    sit = next(s for s in t["steps"] if s["step"] == 6)["sit_total"]
    if t["format"] == "long":
        lines["long_enough"] = f"Yes: {c['scope']['script_scope'].rstrip('.')}. Story strength {sit} of 21."
    elif t["routed_to_short"]:
        why = ("the whole answer fits in 60 seconds, or the money system is too small" if t["routed_by"] == "G4"
               else f"story strength {sit} of 21, under the 14 a 10 to 15 minute video needs")
        lines["long_enough"] = f"No, so it becomes a Short: {why}."
    else:
        lines["long_enough"] = "Short by design: one idea, told in under 60 seconds."
    m = t["model"]
    lo, hi = m["views_range"]
    u = m["usual_views"]
    conf = m["confidence"]
    note = ""
    if t["format"] == "long" and m.get("leans_low"):
        note = " Leans low."
    why_conf = {"Low": "no idea score picks hits reliably yet", "Medium": "a top idea, but most such ideas still miss",
                "High": "a top idea with proof of demand, never a promise"}[conf]
    lines["likely_views"] = f"About {views_words(lo)} to {views_words(hi)} (our usual {views_words(u)}) [M1]. Confidence: {conf}.{note}"
    lines["confidence_why"] = why_conf
    lines["likely_short"] = f"About {views_words(lo)} to {views_words(hi)} views [M1]."
    lines["p2x_plain"] = f"{in_10(m['p_2x'])} ideas like this became big hits (2x our usual) in testing [M1]"
    lines["rough"] = ("Rough: " + " and ".join(t["rough"]) + ".") if t.get("rough") else ""
    return lines


def select_for_page(topics):
    """Order, then fill at most 3 long cards and 4 Shorts lines. The rest go to Also checked.

    Route mix (JUDGMENT, review round 1): if the 3 long cards all share one route and a GO from another route is
    ranked below them, that GO takes the third card, so the page mixes routes (the user asked for all 3 routes;
    CLAUDE.md asks for variety). The card it replaces goes to Also checked with the reason."""
    ordered = sorted(topics, key=order_key)
    by = {t["id"]: t for t in ordered}
    long_ok = [t for t in ordered if t["verdict"] != "DROP" and t["format"] == "long"]
    short_ok = [t for t in ordered if t["verdict"] != "DROP" and t["format"] == "short"]
    cards = [t["id"] for t in long_ok[:RULES["max_long_cards"]]]
    shorts = [t["id"] for t in short_ok[:RULES["max_short_lines"]]]
    swapped = None
    if len(cards) == RULES["max_long_cards"]:
        routes = {by[i]["route"] for i in cards}
        if len(routes) == 1:
            other = next((t for t in long_ok[RULES["max_long_cards"]:] if t["verdict"] == "GO" and t["route"] not in routes), None)
            if other is not None:
                swapped = {"out": cards[-1], "in": other["id"]}
                cards[-1] = other["id"]
    also = []
    for t in ordered:
        if t["verdict"] == "DROP":
            also.append({"id": t["id"], "title": t["title"], "step": t["decided_at"], "reason": t["reason"]})
        elif t["id"] in cards or t["id"] in shorts:
            continue
        elif swapped and t["id"] == swapped["out"]:
            inn = by[swapped["in"]]
            also.append({"id": t["id"], "title": t["title"], "step": "Page limit", "verdict": t["verdict"],
                         "short": f"{t['verdict']}, swapped out for route mix",
                         "reason": (f"{t['verdict']}, swapped out for route mix: the top 3 were all {t['route_name']}, so "
                                    f"the best {inn['route_name']} GO took the third card")})
        else:
            limit = "3 long ideas" if t["format"] == "long" else "4 Shorts"
            also.append({"id": t["id"], "title": t["title"], "step": "Page limit", "verdict": t["verdict"],
                         "short": t["verdict"] + (f", weak at {t['decided_at']}" if t["verdict"] == "MAYBE" and t.get("decided_at") else ""),
                         "reason": f"{t['verdict']}, but ranked below the top {limit} the page shows"})
    return ordered, {"cards": cards, "shorts": shorts, "also_checked": also, "route_mix_swap": swapped}


def route_counts(ordered, page, routes_checked):
    """Per route: shown on the page, GO and MAYBE (shown or not), dropped, and Claude's note (design decision 4)."""
    shown = set(page["cards"]) | set(page["shorts"])
    out = {}
    for r in ("R1", "R2", "R3"):
        rt = [t for t in ordered if t["route"] == r]
        rc = (routes_checked or {}).get(r, {})
        out[r] = {"name": PAGE_ROUTE[r], "picks": sum(1 for t in rt if t["id"] in shown),
                  "go": sum(1 for t in rt if t["verdict"] == "GO"), "maybe": sum(1 for t in rt if t["verdict"] == "MAYBE"),
                  "hidden_go": sum(1 for t in rt if t["verdict"] == "GO" and t["id"] not in shown),
                  "hidden_maybe": sum(1 for t in rt if t["verdict"] == "MAYBE" and t["id"] not in shown),
                  "dropped": sum(1 for t in rt if t["verdict"] == "DROP"), "candidates": len(rt),
                  "ideas_checked": rc.get("ideas"), "note": rc.get("note", "")}
    return out


def run(doc, weights, usual_long=None, usual_short=None, scorer_offsets=None):
    """candidates.json (already validated) -> scored dict."""
    run_date = doc["run_date"]
    src = {s["id"]: s for s in doc.get("sources", []) if isinstance(s, dict)}
    topics = [evaluate_topic(c, run_date, weights, usual_long, usual_short, scorer_offsets, src) for c in doc["candidates"]]
    ordered, page = select_for_page(topics)
    shown = set(page["cards"]) | set(page["shorts"])
    routes = route_counts(ordered, page, doc.get("routes_checked"))
    n_go = sum(1 for t in ordered if t["verdict"] == "GO" and t["id"] in shown)
    n_maybe = sum(1 for t in ordered if t["verdict"] == "MAYBE" and t["id"] in shown)
    n_now = sum(1 for t in ordered if t["kind"] == "NOW" and t["id"] in shown)
    n_hook = sum(1 for t in ordered if t["kind"] == "NOW" and t["id"] in shown and (t.get("timing") or {}).get("too_small"))
    shorts_checked = [t for t in ordered if t["format_asked"] == "short"
                      or (t["format"] == "short" and t.get("decided_at_step") not in (1, 2))]
    return {"schema": "nukeit-topic-finder/scored v1", "run_date": run_date, "job": doc["job"], "mode": doc["mode"],
            "example": bool(doc.get("example")), "model_version": weights["version"], "model_id": weights["model_id"],
            "lead_days": doc.get("lead_days", RULES["lead_days_default"]), "rules": {k: (list(v) if isinstance(v, tuple) else v) for k, v in RULES.items()},
            "scorer_offsets": scorer_offsets or None, "formats": doc.get("formats", "both"),
            "shorts_checked": len(shorts_checked),
            "shorts_dropped": sum(1 for t in shorts_checked if t["verdict"] == "DROP"),
            "routes": routes, "listening": doc["listening"], "next_peg": doc["next_peg"], "sources": doc["sources"],
            "model_sources": model_sources(weights), "topics": ordered, "page": page,
            "summary": {"shown_go": n_go, "shown_maybe": n_maybe, "shown_now": n_now, "shown_timeless": len(shown) - n_now,
                        "shown_news_hook": n_hook,
                        "checked": len(ordered), "dropped": sum(1 for t in ordered if t["verdict"] == "DROP")}}


SKILL_FILE_PREFIX = ".claude/skills/nukeit-topic-finder/"   # where this skill's files sit in our repo


def model_sources(weights):
    bs = weights["backtest_summary"]
    med, dflt = weights["channel_medians"], weights["default_usual"]
    return [
        {"id": "M1", "title": (f"NukeIt topic model {weights['version']}: back-test on 845 Tamil long videos from 28 channels; "
                               f"picks the better of two ideas {round(bs['lco_pair_concordance_business'] * 100)} times in 100 "
                               f"on business channels (a coin gets 50); our usual long video {views_words(med[dflt['long']])} "
                               f"views and usual Short {views_words(med[dflt['short']])} views"),
         "publisher": "NukeIt topic finder, views model", "date": "2026-11-14", "file": SKILL_FILE_PREFIX + "model/weights.json"},
        {"id": "M2", "title": ("Trend timing study: 223 random India Wikipedia spikes of 5,000+ views a day, Apr to Oct 2026. "
                               "Tested on later months: the day-2 table put a lasting trend above a fading one about 84 times "
                               "in 100, and a type-only table 75 in 100. The other tables were not tested that way; each card's Details names the "
                               "table it used"),
         "publisher": "Trend timing study (research report 03)", "date": "2026-11-14",
         "file": SKILL_FILE_PREFIX + "model/weights.json (timing block)"},
    ]


# =============================================================================== 6. candidates.json checks
def _is_int(v, lo=None, hi=None):
    return isinstance(v, int) and not isinstance(v, bool) and (lo is None or v >= lo) and (hi is None or v <= hi)


def _is_text(v, max_len=None):
    return isinstance(v, str) and v.strip() != "" and (max_len is None or len(v) <= max_len)


def _date_ok(v):
    try:
        parse_date(v)
        return isinstance(v, str)
    except Exception:
        return False


def _share_ok(v):
    return _is_number(v) and 0 <= v <= 1


def validate_candidates(doc):
    """Return a list of clear error lines. Empty list = OK to score."""
    E = []
    if not isinstance(doc, dict):
        return ["candidates.json must hold one JSON object"]
    if doc.get("schema") != "nukeit-topic-finder/candidates v1":
        E.append("schema must be 'nukeit-topic-finder/candidates v1'")
    if not _date_ok(doc.get("run_date")):
        E.append(f"run_date must be YYYY-MM-DD (got {doc.get('run_date')!r})")
    if doc.get("job") not in JOBS:
        E.append(f"job must be one of {list(JOBS)} (got {doc.get('job')!r})")
    if doc.get("mode") not in MODES:
        E.append(f"mode must be one of {list(MODES)} (got {doc.get('mode')!r})")
    if "formats" in doc and doc["formats"] not in FORMATS_ASKED:
        E.append(f"formats must be one of {list(FORMATS_ASKED)} (what the user asked for; default both)")
    if "lead_days" in doc and not _is_int(doc["lead_days"], 1, 60):
        E.append("lead_days must be a whole number of days, 1 to 60")
    lst = doc.get("listening")
    if not isinstance(lst, dict) or not all(_is_text(lst.get(k), 110) for k in ("youtube_comments", "reddit", "instagram", "trends_news")):
        E.append("listening needs one short status line each (110 characters or less) for youtube_comments, reddit, "
                 "instagram and trends_news (say 'skipped: <why>' when skipped; Instagram needs the user's yes because "
                 "Apify is paid)")
    np_ = doc.get("next_peg")
    if not isinstance(np_, dict) or not _date_ok(np_.get("date")) or not _is_text(np_.get("name")) or not np_.get("source_ids"):
        E.append("next_peg needs date (YYYY-MM-DD), name and source_ids (shown when no topic passes)")
    srcs = doc.get("sources")
    ids = set()
    if not isinstance(srcs, list) or not srcs:
        E.append("sources must be a non-empty list")
        srcs = []
    for i, s in enumerate(srcs):
        where = f"sources[{i}]"
        if not isinstance(s, dict):
            E.append(f"{where} must be an object")
            continue
        sid = s.get("id")
        if not _is_text(sid) or sid in ids or str(sid).startswith("M"):
            E.append(f"{where}.id must be a unique id like 'S1' (M ids are kept for the model sources)")
        ids.add(sid)
        if not _is_text(s.get("title")):
            E.append(f"{where} ({sid}) needs a title")
        if not _date_ok(s.get("date")):
            E.append(f"{where} ({sid}) needs a date YYYY-MM-DD (every number shown has a source and a date)")
        url, fil = s.get("url"), s.get("file")
        if not ((isinstance(url, str) and url.startswith(("http://", "https://"))) or _is_text(fil)):
            E.append(f"{where} ({sid}) needs a url (http or https) or a file path")
        if "read" in s and not isinstance(s["read"], bool):
            E.append(f"{where} ({sid}).read must be true or false (false: we have not read it yet)")
    if doc.get("job") == "A":
        rc = doc.get("routes_checked")
        if not isinstance(rc, dict):
            E.append("routes_checked is required for job A: R1, R2 and R3 each with ideas (a count) and note")
        else:
            for r in ("R1", "R2", "R3"):
                x = rc.get(r)
                if not isinstance(x, dict) or not _is_int(x.get("ideas"), 0) or not isinstance(x.get("note"), str):
                    E.append(f"routes_checked.{r} needs ideas (a whole number, 0 if none) and note (say why if nothing)")
    cands = doc.get("candidates")
    if not isinstance(cands, list):
        E.append("candidates must be a list (it may be empty: the page then says 'No topic for today')")
        return E
    seen = set()
    for i, c in enumerate(cands):
        E += _validate_one(c, i, ids, seen, doc.get("run_date"))
    return E


def _validate_one(c, i, ids, seen, run_date):
    E = []
    if not isinstance(c, dict):
        return [f"candidates[{i}] must be an object"]
    cid = c.get("id") if _is_text(c.get("id")) else f"candidates[{i}]"
    P = cid + "."
    if not _is_text(c.get("id")) or c.get("id") in seen:
        E.append(f"{cid}: id must be unique text like 'T1'")
    seen.add(c.get("id"))
    if not _is_text(c.get("title"), 110):
        E.append(P + "title must be a working title of 110 characters or less, in NukeIt's own style")
    if not _is_text(c.get("angle"), 200):
        E.append(P + "angle must be one line (200 characters or less)")
    if c.get("route") not in ("R1", "R2", "R3"):
        E.append(P + "route must be R1 (Tamil Nadu), R2 (India to Tamil) or R3 (World to Tamil)")
    if not isinstance(c.get("wallet_stake"), bool):
        E.append(P + "wallet_stake must be true or false (does it touch Indian or Tamil viewers' money or lives?)")
    if c.get("pillar") not in PILLARS:
        E.append(P + f"pillar must be one of {PILLARS}")
    if c.get("vein") not in VEINS:
        E.append(P + f"vein must be one of {VEINS}")
    if c.get("format") not in FORMATS:
        E.append(P + "format must be 'long' or 'short'")
    dr = c.get("drivers")
    if not isinstance(dr, dict):
        E.append(P + "drivers must hold D1 to D12, each {score: 0 to 3, why: one line}")
    else:
        for d in DRIVERS:
            x = dr.get(d)
            if not isinstance(x, dict) or not _is_int(x.get("score"), 0, 3):
                E.append(P + f"drivers.{d}.score must be a whole number 0 to 3")
            elif not _is_text(x.get("why"), 240):
                E.append(P + f"drivers.{d}.why must be one line (240 characters or less)")
        extra = [k for k in dr if k not in DRIVERS]
        if extra:
            E.append(P + f"drivers has unknown keys {extra} (only D1 to D12)")
    fl = c.get("flags")
    if not isinstance(fl, dict):
        E.append(P + f"flags must hold {FLAGS}, each 0 or 1")
    else:
        for f in FLAGS:
            if not _is_int(fl.get(f), 0, 1):
                E.append(P + f"flags.{f} must be 0 or 1")
        extra = [k for k in fl if k not in FLAGS]
        if extra:
            E.append(P + f"flags has unknown keys {extra}")
    fit = c.get("fit")
    if not isinstance(fit, dict):
        E.append(P + "fit is missing (five_questions, foreign_or_unknown, pure_tech, repeat_of, why)")
    else:
        fq = fit.get("five_questions")
        if not isinstance(fq, dict):
            E.append(P + f"fit.five_questions must hold {FIVE_Q}, each {{yes: true/false, why}}")
        else:
            for q in FIVE_Q:
                x = fq.get(q)
                if not isinstance(x, dict) or not isinstance(x.get("yes"), bool) or not _is_text(x.get("why")):
                    E.append(P + f"fit.five_questions.{q} needs yes (true/false) and why")
        for k in ("foreign_or_unknown", "pure_tech"):
            if not isinstance(fit.get(k), bool):
                E.append(P + f"fit.{k} must be true or false")
        if "repeat_of" not in fit or not (fit["repeat_of"] is None or _is_text(fit["repeat_of"])):
            E.append(P + "fit.repeat_of must be null or the title of our earlier video on this subject")
        if fit.get("repeat_of") and "new_angle_on_repeat" not in fit:
            E.append(P + "fit.new_angle_on_repeat is needed when repeat_of is set (null if there is no new angle)")
        if not _is_text(fit.get("why")):
            E.append(P + "fit.why must say in one line why it fits our niche")
    saf = c.get("safety")
    if not isinstance(saf, dict) or not all(isinstance(saf.get(k), bool) for k in SAFETY_KEYS) or not _is_text(saf.get("why")):
        E.append(P + f"safety needs {SAFETY_KEYS} (true/false) and why")
    data = c.get("data")
    if not isinstance(data, dict) or not isinstance(data.get("core_numbers_checkable"), bool) \
            or not isinstance(data.get("primary_source_ids"), list) or not _is_text(data.get("why")):
        E.append(P + "data needs core_numbers_checkable (true/false), primary_source_ids (list) and why")
    else:
        for s in data["primary_source_ids"]:
            if s not in ids:
                E.append(P + f"data.primary_source_ids: {s!r} is not in sources")
    E += _validate_timing(c.get("timing"), P, ids, run_date)
    sat = c.get("saturation")
    if not isinstance(sat, dict):
        E.append(P + "saturation is missing")
    else:
        if sat.get("verdict") not in SAT_VERDICTS:
            E.append(P + f"saturation.verdict must be one of {list(SAT_VERDICTS)}")
        if sat.get("method") not in SAT_METHODS:
            E.append(P + f"saturation.method must be one of {list(SAT_METHODS)}")
        for k in ("angle_fresh", "angle_clearly_new"):
            if not isinstance(sat.get(k), bool):
                E.append(P + f"saturation.{k} must be true or false")
        if not _is_text(sat.get("why")):
            E.append(P + "saturation.why must be one line")
        if sat.get("method") in ("youtube_supply", "data_api"):
            nums = sat.get("numbers")
            need = ("n_tamil", "median_views_tamil", "max_views_tamil", "n_tamil_100k")
            if not isinstance(nums, dict) or not all(isinstance(nums.get(b), dict) and all(_is_number(nums[b].get(k)) for k in need)
                                                       for b in ("relevance", "this_year")):
                E.append(P + "saturation.numbers needs relevance and this_year blocks with " + ", ".join(need)
                         + " (copy them from youtube_supply.py)")
        for s in sat.get("source_ids", []):
            if s not in ids:
                E.append(P + f"saturation.source_ids: {s!r} is not in sources")
    dem = c.get("demand")
    if not isinstance(dem, dict) or not _is_int(dem.get("level"), 0, 3) or not isinstance(dem.get("evidence"), list):
        E.append(P + "demand needs level (0 to 3), evidence (a list) and outlier (an object or null)")
    else:
        for j, e in enumerate(dem["evidence"]):
            if not isinstance(e, dict) or e.get("kind") not in EVIDENCE_KINDS or not _is_text(e.get("text")) \
                    or not isinstance(e.get("source_ids"), list):
                E.append(P + f"demand.evidence[{j}] needs kind (one of {list(EVIDENCE_KINDS)}), text and source_ids")
            else:
                for s in e["source_ids"]:
                    if s not in ids:
                        E.append(P + f"demand.evidence[{j}].source_ids: {s!r} is not in sources")
        o = dem.get("outlier", "missing")
        if o == "missing":
            E.append(P + "demand.outlier must be given (null if none)")
        elif o is not None:
            if not isinstance(o, dict) or not _is_number(o.get("multiple")) or not _is_text(o.get("title")) \
                    or not _is_text(o.get("channel")) or not _date_ok(o.get("date")) or not isinstance(o.get("source_ids"), list):
                E.append(P + "demand.outlier needs multiple (a number, x the channel's usual), title, channel, date and source_ids")
            else:
                for s in o["source_ids"]:
                    if s not in ids:
                        E.append(P + f"demand.outlier.source_ids: {s!r} is not in sources")
        if not E and isinstance(dem.get("evidence"), list) and _date_ok(run_date):
            try:
                lvl = demand_level(dem, run_date)[0]
                if dem["level"] > lvl:
                    E.append(P + f"demand.level is {dem['level']} but the evidence supports only {lvl} "
                             "(3 = outlier + 2 ask kinds; 2 = outlier + 1, or 2 ask kinds; 1 = one of them)")
            except Exception:
                pass
    val = c.get("value")
    if not isinstance(val, dict):
        E.append(P + "value is missing")
    else:
        for k, n in (("viewer_gets", 110), ("curiosity_point", 110), ("who_profits", 200), ("careful", 110)):
            if not _is_text(val.get(k), n):
                E.append(P + f"value.{k} must be one line ({n} characters or less)")
        w = val.get("why_it_works")
        if not isinstance(w, list) or not 1 <= len(w) <= 3 or not all(_is_text(x, 90) for x in w):
            E.append(P + "value.why_it_works must be 1 to 3 short points (90 characters or less each, so the page stays short)")
        if isinstance(w, list) and w and not any("[S" in str(x) for x in w):
            E.append(P + "value.why_it_works must cite at least one source inline, like [S2] (cards cite their sources)")
        vs = val.get("values")
        if not isinstance(vs, list) or not all(x in VALUES for x in vs):
            E.append(P + "value.values must be a list of V1 to V12 (02 value taxonomy)")
    sc = c.get("scope")
    if not isinstance(sc, dict) or not isinstance(sc.get("sit"), dict) or not _is_text(sc.get("script_scope"), 110):
        E.append(P + f"scope needs sit ({SIT_KEYS}, each 0 to 3) and script_scope (one line, 110 characters or less)")
    else:
        for k in SIT_KEYS:
            if not _is_int(sc["sit"].get(k), 0, 3):
                E.append(P + f"scope.sit.{k} must be a whole number 0 to 3")
    si = c.get("source_ids")
    if not isinstance(si, list) or not si:
        E.append(P + "source_ids must list at least one source id")
    else:
        for s in si:
            if s not in ids:
                E.append(P + f"source_ids: {s!r} is not in sources")
    return E


def _validate_timing(t, P, ids, run_date):
    E = []
    if not isinstance(t, dict) or t.get("kind") not in ("NOW", "TIMELESS"):
        return [P + "timing.kind must be NOW or TIMELESS"]
    if t["kind"] == "TIMELESS":
        if not _is_text(t.get("daily_trigger")):
            E.append(P + "timing.daily_trigger must say why people want this any week (TIMELESS)")
        return E
    for k in ("peg",):
        if not _is_text(t.get(k)):
            E.append(P + "timing.peg must name the dated news or event")
    for k in ("peg_date", "publish_by"):
        if not _date_ok(t.get(k)):
            E.append(P + f"timing.{k} must be YYYY-MM-DD")
    if _date_ok(t.get("publish_by")) and _date_ok(run_date) and parse_date(t["publish_by"]) < parse_date(run_date):
        E.append(P + "timing.publish_by is before the run date")
    if t.get("peg_type") not in PEG_TYPES:
        E.append(P + f"timing.peg_type must be one of {list(PEG_TYPES)}")
    if t.get("status") not in TIMING_STATUS:
        E.append(P + f"timing.status must be one of {list(TIMING_STATUS)}")
    if t.get("peak_date") is not None and not _date_ok(t.get("peak_date")):
        E.append(P + "timing.peak_date must be YYYY-MM-DD (copy peak_date from collect_signals.py)")
    if t.get("status") == "past_peak":
        if not _is_int(t.get("days_since_peak"), 1):
            E.append(P + "timing.days_since_peak must be a whole number 1 or more for a past_peak trend")
        if not _share_ok(t.get("share_of_peak_today")):
            E.append(P + "timing.share_of_peak_today must be a number 0 to 1 (today's interest / the peak)")
    if t.get("status") in ("scheduled_ahead", "scheduled_past") and t.get("peg_type") not in ("scheduled", "yearly", "film"):
        E.append(P + "timing.status scheduled_* needs peg_type scheduled, yearly or film")
    for k in ("day2_share",):
        if k in t and t[k] is not None and not _share_ok(t[k]):
            E.append(P + f"timing.{k} must be a number 0 to 1")
    for k in ("rise_days", "trends_traffic", "wiki_peak_views"):
        if k in t and t[k] is not None and not _is_int(t[k], 0):
            E.append(P + f"timing.{k} must be a whole number")
    if "wiki_article" in t and t["wiki_article"] is not None and not (_is_text(t["wiki_article"]) and ":" in t["wiki_article"]):
        E.append(P + "timing.wiki_article must look like 'en:Article_title' (used by log_tool.py --followup)")
    if "peak_over_baseline" in t and t["peak_over_baseline"] is not None and not (_is_number(t["peak_over_baseline"]) and t["peak_over_baseline"] > 0):
        E.append(P + "timing.peak_over_baseline must be a positive number")
    if not isinstance(t.get("measured"), bool):
        E.append(P + "timing.measured must be true (inputs read from a real curve) or false (estimated)")
    if not t.get("source_ids"):
        E.append(P + "timing.source_ids must list the source of the peg and the curve")
    else:
        for s in t["source_ids"]:
            if s not in ids:
                E.append(P + f"timing.source_ids: {s!r} is not in sources")
    return E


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

"""Retrain the views model on our own logged videos (lead decision 5; the 'retrain' block in model/weights.json).

What it does, in order:
  1. Reads YouTube Studio 'Export current view' CSVs (Content tab, English headers) and the prediction log.
     Uses Engaged views when the export has them (public views changed meaning on 24 Aug 2026), else Views;
     one column for the whole run.
  2. Target, the same as training: lr = ln(views / median views of the same channel's 20 nearest long uploads,
     the video itself left out; the edges fill from the other side).
  3. Rows: long videos we picked and logged before publishing, 28 days old or more. The 15 labelled videos in
     model/retrain_reference.csv stay a check set.
  4. With fewer than 12 rows: the coefficients stay. Only channel_medians, nukeit_range.widen_factor (once 5 or more
     rows exist) and the log of what happened change.
  5. With 12 or more: ridge regression pulled toward the current coefficients on the standardised scale (all 38
     features; negative terms allowed), lambda by leave-one-out from 1 to 10,000 (ties go to the larger lambda), no
     term moves more than 30% of max(its size, the floor) per retrain. Accept only if the leave-one-out error drops
     5% or more against the current model (with a free intercept, so only the slopes are compared), the anchors
     pass and the self-check passes on the new file.
  6. On accept: the old file goes to model/history/, the version goes up, and the centre, centred quantiles, tail
     tables and calibration table are recomputed from model/retrain_reference.csv by shifting the stored scores by
     the change in coefficients (exact for these linear scores; checked by --check).

Usage:
  python retrain.py --studio "Table data.csv" [--studio "Shorts Table data.csv"] [--log prediction_log.csv]
                    [--weights FILE] [--today YYYY-MM-DD] [--dry-run] [--out-dir DIR]
  python retrain.py --check        the recipe checks on the current file (zero change reproduces every table)
Where the new weights go: in the repo, model/weights.json of this skill (the master copy; then commit and rebuild).
Outside the repo (Claude chat), weights_<date>.json in the output folder: score_topics.py --weights uses it.
Python 3.11, standard library only.
"""
import argparse
import copy
import csv
import datetime
import json
import math
import os
import random
import re
import shutil
import statistics
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import tf_model as tm  # noqa: E402

LN2 = math.log(2.0)
REF_FILE = tc.skill_dir() / "model" / "retrain_reference.csv"


# ------------------------------------------------------------------ small maths (pure Python versions of train.py)
def _interp(x, xs, ys):
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    lo, hi = 0, len(xs) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if xs[mid] <= x:
            lo = mid
        else:
            hi = mid
    if xs[hi] == xs[lo]:
        return ys[hi]
    return ys[lo] + (ys[hi] - ys[lo]) * (x - xs[lo]) / (xs[hi] - xs[lo])


def wquantile(x, w, qs):
    """train.py wquantile: sort; position = (cumulative weight - half own weight) / total; linear interpolation."""
    o = sorted(range(len(x)), key=lambda i: x[i])
    xs = [x[i] for i in o]
    ws = [w[i] for i in o]
    tot = math.fsum(ws)
    cw, c = [], 0.0
    for wi in ws:
        c += wi
        cw.append((c - 0.5 * wi) / tot)
    return [_interp(q, cw, xs) for q in qs]


def wmean(x, w):
    return math.fsum(a * b for a, b in zip(x, w)) / math.fsum(w)


def pav(y, w):
    """Weighted pool-adjacent-violators for an increasing fit (train.py pav)."""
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
    return out


def make_table(pred, y, w, nb=5):
    step = 1.0 / nb
    edges = wquantile(pred, w, [k * step for k in range(nb)] + [1.0])
    rows = []
    for k in range(nb):
        idx = [i for i in range(len(pred)) if pred[i] >= edges[k] - 1e-12 and
               ((pred[i] < edges[k + 1]) if k < nb - 1 else (pred[i] <= edges[k + 1] + 1e-12))]
        ww = [w[i] for i in idx]
        yy = [y[i] for i in idx]
        q = wquantile(yy, ww, [0.1, 0.5, 0.9])
        rows.append({"pred_lr_lo": edges[k], "pred_lr_hi": edges[k + 1], "pred_lr_mean": wmean([pred[i] for i in idx], ww),
                     "n": len(idx), "weight": math.fsum(ww), "kish_n": math.fsum(ww) ** 2 / math.fsum(v * v for v in ww),
                     "p_2x_raw": wmean([1.0 if v >= LN2 - 1e-12 else 0.0 for v in yy], ww),
                     "p_flop_raw": wmean([1.0 if v <= -LN2 + 1e-12 else 0.0 for v in yy], ww),
                     "mult_p10": math.exp(q[0]), "mult_p50": math.exp(q[1]), "mult_p90": math.exp(q[2])})
    wts = [r["weight"] for r in rows]
    p2 = pav([r["p_2x_raw"] for r in rows], wts)
    pf = [-v for v in pav([-r["p_flop_raw"] for r in rows], wts)]
    mid = pav([math.log(r["mult_p50"]) for r in rows], wts)
    for r, a, b, c in zip(rows, p2, pf, mid):
        r["p_2x"], r["p_flop"], r["mult_mid"] = a, b, math.exp(c)
    return rows


def tail_table(cz, lab, w, use_lo, use_hi):
    q20, q80 = wquantile(cz, w, [0.2, 0.8])
    lo = [use_lo and v <= q20 + 1e-12 for v in cz]
    hi = [use_hi and v >= q80 - 1e-12 for v in cz]
    mid = [not a and not b for a, b in zip(lo, hi)]

    def rate(m):
        idx = [i for i, t in enumerate(m) if t]
        return wmean([lab[i] for i in idx], [w[i] for i in idx]) if idx else None
    return {"use_low": bool(use_lo), "use_high": bool(use_hi), "q20": q20, "q80": q80, "low": rate(lo), "mid": rate(mid),
            "high": rate(hi), "n_low": sum(lo), "n_mid": sum(mid), "n_high": sum(hi)}


def solve(A, b):
    """Gauss-Jordan with partial pivoting (A is p by p, b has p values)."""
    n = len(A)
    M = [list(map(float, A[i])) + [float(b[i])] for i in range(n)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[piv][c]) < 1e-14:
            raise ValueError("singular system")
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0.0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


# ------------------------------------------------------------------ reference rows and the table recipe
def load_reference(weights, path=REF_FILE):
    feats = weights["features"]
    bus, nk = [], []
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            row = {"channel": r["channel"], "weight": float(r["weight"]), "lr": float(r["lr"]),
                   "o2": float(r["is_outlier_2x"]), "of": float(r["is_flop"]),
                   "lco": float(r["lco_centred"]) if r["lco_centred"] not in ("", "nan") else None,
                   "final": float(r["final_centred"]), "x": [float(r[k]) for k in feats]}
            (bus if r["set"] == "business" else nk).append(row)
    return bus, nk


def channel_dev(bus):
    by = {}
    for r in bus:
        by.setdefault(r["channel"], []).append(r)
    p = len(bus[0]["x"])
    xbar = {}
    for ch, rs in by.items():
        W = math.fsum(r["weight"] for r in rs)
        xbar[ch] = [math.fsum(r["weight"] * r["x"][j] for r in rs) / W for j in range(p)]
    return [[r["x"][j] - xbar[r["channel"]][j] for j in range(p)] for r in bus]


def recompute(weights, bus, nk, delta_raw, intercept_new=None, coef_new=None, extra_nk_x=()):
    """New centre, quantiles, tail tables and calibration table after the coefficients change by delta_raw."""
    dev = channel_dev(bus)
    sh = [math.fsum(a * b for a, b in zip(dv, delta_raw)) for dv in dev]
    lc = [r["lco"] + s for r, s in zip(bus, sh)]
    fc = [r["final"] + s for r, s in zip(bus, sh)]
    w = [r["weight"] for r in bus]
    q = wquantile(fc, w, [0.1, 0.2, 0.5, 0.8, 0.9])
    tt = weights["long"]["tail_tables"]
    tails = {"p_2x": tail_table(lc, [r["o2"] for r in bus], w, tt["p_2x"]["use_low"], tt["p_2x"]["use_high"]),
             "p_flop": tail_table(lc, [r["of"] for r in bus], w, tt["p_flop"]["use_low"], tt["p_flop"]["use_high"])}
    table = make_table(lc, [r["lr"] for r in bus], w)
    L = weights["long"]
    b0 = L["intercept"] if intercept_new is None else intercept_new
    cf = L["coefficients"] if coef_new is None else coef_new
    xs = [r["x"] for r in nk] + list(extra_nk_x)
    centre = math.fsum(b0 + math.fsum(a * c for a, c in zip(x, cf)) for x in xs) / len(xs)
    return {"quantiles": q, "tail_tables": tails, "table": table, "final_centred": fc, "centre": centre}


def _close(a, b, tol=1e-9):
    if isinstance(a, dict):
        return isinstance(b, dict) and set(a) == set(b) and all(_close(a[k], b[k], tol) for k in a)
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(_close(u, v, tol) for u, v in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        if a is None or b is None:
            return a is None and b is None
        return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(a)))
    return a == b


def recipe_checks(weights, path=REF_FILE):
    """(1) zero change reproduces the shipped quantiles, tail tables, calibration table and NukeIt centre;
    (2) the stored final_centred equals the current predictions minus each channel's weighted mean;
    (3) for a random change, shifting equals a full recentring of the new predictions."""
    bus, nk = load_reference(weights, path)
    L, feats = weights["long"], weights["features"]
    z = recompute(weights, bus, nk, [0.0] * len(feats))
    qs = weights["confidence_rule"]["centred_quantiles_business"]
    ok_q = _close(z["quantiles"], [qs["p10"], qs["p20"], qs["p50"], qs["p80"], qs["p90"]])
    ok_t = _close(z["tail_tables"], L["tail_tables"])
    shipped = [{k: r[k] for k in z["table"][0]} for r in L["calibration_table_within_business"]]
    ok_tab = _close(z["table"], shipped)
    ok_c = abs(z["centre"] - L["centre"]["nukeit"]) < 1e-9
    ok_th = _close([L["tail_thresholds"]["low"], L["tail_thresholds"]["high"]], [qs["p20"], qs["p80"]])

    def recentre(coef, b0):
        pred = [b0 + math.fsum(a * c for a, c in zip(r["x"], coef)) for r in bus]
        by = {}
        for r, p in zip(bus, pred):
            by.setdefault(r["channel"], []).append((p, r["weight"]))
        mean = {ch: math.fsum(p * w for p, w in v) / math.fsum(w for _, w in v) for ch, v in by.items()}
        return [p - mean[r["channel"]] for r, p in zip(bus, pred)]
    fc0 = recentre(L["coefficients"], L["intercept"])
    d0 = max(abs(a - r["final"]) for a, r in zip(fc0, bus))
    rnd = random.Random(20261114)
    delta = [rnd.gauss(0, 0.02) for _ in feats]
    sh = recompute(weights, bus, nk, delta)
    fc1 = recentre([a + b for a, b in zip(L["coefficients"], delta)], L["intercept"])
    d1 = max(abs(a - b) for a, b in zip(sh["final_centred"], fc1))
    return {"zero_change_quantiles": ok_q, "zero_change_tail_tables": ok_t, "zero_change_calibration_table": ok_tab,
            "zero_change_nukeit_centre": ok_c, "tail_thresholds_match_quantiles": ok_th,
            "stored_final_centred_matches_current_model": d0 < 1e-9, "max_diff_stored": d0,
            "random_change_shift_equals_recentring": d1 < 1e-9, "max_diff_random": d1,
            "all_ok": all([ok_q, ok_t, ok_tab, ok_c, ok_th, d0 < 1e-9, d1 < 1e-9])}


# ------------------------------------------------------------------ Studio exports and the target
HEAD = {"content": "id", "video": "id", "video title": "title", "video publish time": "published", "publish time": "published",
        "duration": "duration", "views": "views", "engaged views": "engaged"}


def _num(s):
    s = (s or "").replace(",", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def _date(s):
    s = (s or "").strip()
    for fmt in ("%Y-%m-%d", "%b %d, %Y", "%d %b %Y", "%B %d, %Y", "%Y/%m/%d"):
        try:
            return datetime.datetime.strptime(s[:20].strip(), fmt).date()
        except ValueError:
            continue
    try:
        return datetime.date.fromisoformat(s[:10])
    except ValueError:
        return None


def _dur(s):
    s = (s or "").strip()
    if re.fullmatch(r"\d+(\.\d+)?", s):
        return float(s)
    parts = s.split(":")
    if all(p.isdigit() for p in parts) and 2 <= len(parts) <= 3:
        v = 0
        for p in parts:
            v = v * 60 + int(p)
        return float(v)
    return None


def read_studio(paths):
    rows, problems = [], []
    for p in paths:
        raw = Path(p).read_text(encoding="utf-8-sig").splitlines()
        if raw and raw[0].lstrip().upper().startswith("# SAMPLE"):
            problems.append(f"SAMPLE file: {p} holds made-up numbers for tests, not NukeIt data; nothing real is learned")
        lines = [ln for ln in raw if not ln.startswith("#")]
        rd = csv.DictReader(lines)
        cols = {c: HEAD.get(c.strip().lower()) for c in (rd.fieldnames or [])}
        if "id" not in cols.values() or "views" not in cols.values():
            problems.append(f"{p}: needs the Content and Views columns (Studio language must be English)")
            continue
        for r in rd:
            x = {v: r[k] for k, v in cols.items() if v}
            if (x.get("id") or "").strip().lower() in ("total", "") :
                continue
            rows.append({"id": x["id"].strip(), "title": x.get("title", ""), "published": _date(x.get("published")),
                         "duration": _dur(x.get("duration")), "views": _num(x.get("views")),
                         "engaged": _num(x.get("engaged")) if "engaged" in x else None})
    return rows, problems


def local_median_excluding(values, k=20):
    """build_tables.py local_median: alternate sides, nearer first; fill from the other side at the edges."""
    n, out = len(values), []
    for i in range(n):
        lo, hi, nb = i - 1, i + 1, []
        while len(nb) < k and (lo >= 0 or hi < n):
            if lo >= 0 and (len(nb) % 2 == 0 or hi >= n):
                nb.append(values[lo])
                lo -= 1
            elif hi < n:
                nb.append(values[hi])
                hi += 1
            else:
                nb.append(values[lo])
                lo -= 1
        out.append(statistics.median(nb) if nb else float("nan"))
    return out


# ------------------------------------------------------------------ the fit
def ridge(Xs, y, lam, b0):
    n, p = len(Xs), len(b0)
    mx = [math.fsum(r[j] for r in Xs) / n for j in range(p)]
    my = math.fsum(y) / n
    Xc = [[r[j] - mx[j] for j in range(p)] for r in Xs]
    yc = [v - my for v in y]
    A = [[math.fsum(Xc[i][a] * Xc[i][b] for i in range(n)) + (lam if a == b else 0.0) for b in range(p)] for a in range(p)]
    rhs = [math.fsum(Xc[i][a] * yc[i] for i in range(n)) + lam * b0[a] for a in range(p)]
    b = solve(A, rhs)
    return b, mx, my


def clip(b, b0, frac, floor):
    out = []
    for v, v0 in zip(b, b0):
        lim = frac * max(abs(v0), floor)
        out.append(v0 + max(-lim, min(lim, v - v0)))
    return out


def fit_clipped(Xs, y, lam, b0, frac, floor):
    b, mx, my = ridge(Xs, y, lam, b0)
    b = clip(b, b0, frac, floor)
    return b, my - math.fsum(m * v for m, v in zip(mx, b))


def loo_mse(Xs, y, lam, b0, frac, floor):
    err = []
    for i in range(len(y)):
        X_ = Xs[:i] + Xs[i + 1:]
        y_ = y[:i] + y[i + 1:]
        b, c = fit_clipped(X_, y_, lam, b0, frac, floor)
        err.append((y[i] - c - math.fsum(a * v for a, v in zip(Xs[i], b))) ** 2)
    return math.fsum(err) / len(err)


def current_loo_mse(Xs, y, b0):
    """The current slopes with a free intercept, left out the same way (only the slopes are compared)."""
    pred = [math.fsum(a * v for a, v in zip(x, b0)) for x in Xs]
    res = [a - b for a, b in zip(y, pred)]
    n = len(res)
    tot = math.fsum(res)
    return math.fsum((res[i] - (tot - res[i]) / (n - 1)) ** 2 for i in range(n)) / n


def bump(version):
    m = re.match(r"v(\d+)\.(\d+)", version or "")
    return f"v{m.group(1)}.{int(m.group(2)) + 1}" if m else (version or "v") + "+r"


def row_offsets(r):
    """The scorer offsets logged with a pick (score_topics.py writes them as JSON). Returns (offsets or None, note).
    Old logs wrote only 'yes': those rows are read on Claude's raw scale, and the report says so."""
    cell = (r.get("scorer_offsets") or "").strip()
    if not cell:
        return None, ""
    if cell.lower() == "yes":
        return None, "offsets were used but not logged, so its raw scores are used"
    try:
        off = json.loads(cell)
    except json.JSONDecodeError:
        return None, "its scorer_offsets cell is not valid JSON, so its raw scores are used"
    if not isinstance(off, dict) or tm.check_call("long", None, off):
        return None, "its scorer_offsets cell is not a D1 to D12 offset table, so its raw scores are used"
    return off, ""


def anchors_pass(w):
    A = w["anchor_tests"]
    rs = {r["name"]: tm.core_from_x(r["x"], w)["rank_score"] for r in A["rows"]}
    feats = w["features"]
    neet = next(r for r in A["rows"] if r["name"] == "NEET")
    return (min(rs[n] for n in A["upper"]) > max(rs[n] for n in A["lower"])
            and neet["x"][feats.index("gate_safety_fail")] >= 0.5), rs


def refresh_selfcheck(w):
    keys = ("pred_lr", "centred", "p_2x", "p_flop", "mult_p10", "mult_mid", "mult_p90", "rank_score",
            "p_score", "p_centred", "p_top_fifth", "leans_low")
    for row in w["selfcheck"]["rows"]:
        got = tm.core_from_x(row["x"], w)
        for k in keys:
            row[k] = float(got[k])
    for r in w["anchor_tests"]["rows"]:
        g = tm.core_from_x(r["x"], w)
        r["pred_lr"], r["rank_score"] = g["pred_lr"], g["rank_score"]
    w["selfcheck"]["source"] = "retrain.py recomputed these rows with the new coefficients (self-consistency)"


# ------------------------------------------------------------------ main
def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--studio", action="append", default=[])
    ap.add_argument("--log")
    ap.add_argument("--weights")
    ap.add_argument("--today")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    wpath = Path(a.weights) if a.weights else tc.skill_dir() / "model" / "weights.json"
    weights = json.loads(wpath.read_text(encoding="utf-8"))
    if a.check:
        res = recipe_checks(weights)
        for k, v in res.items():
            print(f"  {k}: {v}")
        print("recipe checks " + ("PASSED" if res["all_ok"] else "FAILED"))
        return 0 if res["all_ok"] else 1
    if not a.studio:
        print("give at least one --studio CSV (YouTube Studio > Insights > Advanced mode > Content > Export current view)")
        return 1
    R = weights["retrain"]
    today = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
    paths = tc.Paths(out_dir=a.out_dir)
    studio, problems = read_studio(a.studio)
    for p in problems:
        print(("WARNING: " if p.startswith("SAMPLE file") else "WARN: ") + p)
    longs = sorted([r for r in studio if r["duration"] and r["duration"] > 180 and r["published"] and r["views"] is not None],
                   key=lambda r: (r["published"], r["id"]))
    shorts = sorted([r for r in studio if r["duration"] and r["duration"] <= 180 and r["published"] and r["views"] is not None],
                    key=lambda r: (r["published"], r["id"]))
    use_engaged = bool(longs) and all(r["engaged"] is not None for r in longs)
    col = "Engaged views" if use_engaged else "Views"
    val = (lambda r: r["engaged"]) if use_engaged else (lambda r: r["views"])
    report = [f"Studio rows: {len(studio)} ({len(longs)} long, {len(shorts)} Shorts). Views column used: {col}."]
    if not use_engaged:
        report.append("No Engaged views column on every long video, so public Views are used (their meaning changed on 24 Aug 2026).")
    lm = local_median_excluding([val(r) for r in longs])
    lr_by_id = {r["id"]: (math.log(val(r) / m) if val(r) and m else None, r) for r, m in zip(longs, lm)}
    log = Path(a.log) if a.log else paths.log_csv
    logged = []
    if log.is_file():
        with open(log, encoding="utf-8", newline="") as f:
            logged = [r for r in csv.DictReader(f) if (r.get("picked") or "").strip() and r.get("video_id")]
    rows, skipped, report_notes = [], [], []
    for r in logged:
        hit = lr_by_id.get(r["video_id"])
        if hit is None:
            skipped.append(f"{r['video_id']}: not in the Studio export as a long video")
            continue
        y, s = hit
        if (today - s["published"]).days < 28:
            skipped.append(f"{r['video_id']}: under 28 days old")
            continue
        try:
            cand = {d: int(float(r[d])) for d in tm.DRIVERS}
            cand.update({f: int(float(r[f])) for f in tm.FLAGS})
            cand.update(pillar=r["pillar"], route=r["model_route"], vein=r["vein"])
            offs, onote = row_offsets(r)
            if onote:
                report_notes.append(f"{r['video_id']}: {onote}")
            x = tm.build_features(cand, weights, offs)   # same scale as at pick time (scorer offsets applied)
        except (KeyError, ValueError) as e:
            skipped.append(f"{r['video_id']}: pick-time scores missing ({e})")
            continue
        rows.append({"id": r["video_id"], "title": r["title"], "y": y, "x": x})
    report.append(f"Logged long videos usable: {len(rows)} (need {R['min_logged_long_rows']} to change the coefficients).")
    for s in skipped:
        report.append("  skipped " + s)
    for s in report_notes:
        report.append("  note " + s)
    new = copy.deepcopy(weights)
    med = new["channel_medians"]
    recent = sorted(longs, key=lambda r: r["published"])[-20:]
    if recent:
        med["long_target_20_nearest"] = float(statistics.median([val(r) for r in recent]))
        cut = today - datetime.timedelta(days=90)
        r90 = [val(r) for r in longs if r["published"] >= cut]
        if r90:
            med["long_recent_90_days"] = float(statistics.median(r90))
    old14 = [r for r in shorts if (today - r["published"]).days >= 14]
    if old14:
        med["shorts_target_15_nearest_standalone"] = float(statistics.median([val(r) for r in old14[-15:]]))
    new["channel_medians_views_column"] = col
    report.append("Usual views now: long {:,.0f}, Shorts {:,.0f} ({}).".format(
        med["long_target_20_nearest"], med["shorts_target_15_nearest_standalone"], col))
    if len(rows) >= 5:
        # spread of our videos around the table middle, as train.py measured it on our 15 labelled videos, now with the
        # logged videos added (so one small batch cannot swing the range); the 15 used public views, the log uses `col`
        rsd = weights["score_to_multiple"]["residual_sd_business"]
        _, nk_ref = load_reference(weights)
        res = [r["lr"] - math.log(tm._table(weights, r["final"], "mult_mid")) for r in nk_ref]
        for r in rows:
            core = tm.core_from_x(r["x"], weights)
            res.append(r["y"] - math.log(core["mult_mid"]))
        k = max(1.0, statistics.stdev(res) / rsd)
        new["nukeit_range"]["widen_factor"] = k
        report.append(f"Range widen factor from our {len(nk_ref)} labelled videos plus {len(rows)} logged ones: {k:.2f} "
                      f"(was {weights['nukeit_range']['widen_factor']:.2f}).")
    accepted = False
    if len(rows) >= R["min_logged_long_rows"]:
        sd = weights["long"]["standardisation"]["sd"]
        mu = weights["long"]["standardisation"]["mean"]
        b0 = R["beta0_std"]
        Xs = [[(x[j] - mu[j]) / sd[j] for j in range(len(x))] for x in (r["x"] for r in rows)]
        y = [r["y"] for r in rows]
        frac, floor = R["max_move_per_retrain"], R["move_floor_std"]
        scores = []
        for lam in sorted(R["lambda_grid"], reverse=True):
            scores.append((loo_mse(Xs, y, lam, b0, frac, floor), lam))
        best = min(scores, key=lambda t: (t[0], -t[1]))
        cur = current_loo_mse(Xs, y, b0)
        lam = best[1]
        b, c = fit_clipped(Xs, y, lam, b0, frac, floor)
        coef = [bj / sd[j] for j, bj in enumerate(b)]
        icpt = c - math.fsum(bj * mu[j] / sd[j] for j, bj in enumerate(b))
        report.append(f"Lambda {lam}: leave-one-out error {best[0]:.4f} against {cur:.4f} for the current slopes "
                      f"({(1 - best[0] / cur) * 100:.1f}% lower; 5% needed).")
        if best[0] <= 0.95 * cur:
            delta = [a2 - a1 for a1, a2 in zip(weights["long"]["coefficients"], coef)]
            bus, nk = load_reference(weights)
            rc = recompute(weights, bus, nk, delta, icpt, coef, extra_nk_x=[r["x"] for r in rows])
            L = new["long"]
            L["coefficients"], L["intercept"] = coef, icpt
            L["centre"]["nukeit"] = rc["centre"]
            q = rc["quantiles"]
            new["confidence_rule"]["centred_quantiles_business"] = dict(zip(["p10", "p20", "p50", "p80", "p90"], q))
            L["tail_thresholds"]["low"], L["tail_thresholds"]["high"] = q[1], q[3]
            L["tail_tables"] = rc["tail_tables"]
            L["calibration_table_within_business"] = rc["table"]
            R2 = new["retrain"]
            R2["beta0_std"] = [cj * sd[j] for j, cj in enumerate(coef)]
            R2["lambda_current"] = lam
            refresh_selfcheck(new)
            ok_anchor, _ = anchors_pass(new)
            ok_self = tm.self_check(new)[0]
            report.append(f"Anchors {'pass' if ok_anchor else 'FAIL'}; self-check {'pass' if ok_self else 'FAIL'}.")
            accepted = ok_anchor and ok_self
            moved = sorted(((abs(a2 - a1), f) for a1, a2, f in zip(weights["long"]["coefficients"], coef, weights["features"])),
                           reverse=True)[:5]
            report.append("Biggest moves: " + ", ".join(f"{f} {d:+.3f}" for d, f in moved))
        else:
            report.append("Not accepted: the error did not drop by 5% or more. The coefficients stay.")
    else:
        report.append("Fewer than 12 logged long videos: the coefficients stay; only the usual views (and the range "
                      "widen factor from 5 videos up) were updated.")
    stamp = today.isoformat()
    new.setdefault("retrain_history", []).append({"date": stamp, "views_column": col, "rows": len(rows),
                                                  "coefficients_changed": accepted, "from_version": weights["version"]})
    if accepted:
        new["version"] = bump(weights["version"])
        new["model_id"] = f"tf_long_S2_{new['version']}"
        new["provenance"]["long"] = f"E: retrain.py on {stamp} ({len(rows)} logged NukeIt long videos, {col}); before that train.py"
    print("\n".join(report))
    if a.dry_run:
        print("dry run: nothing written")
        return 0
    if paths.kind == "repo" and not a.weights and not a.out_dir:
        hist = tc.skill_dir() / "model" / "history" / f"weights_{weights['version']}_{stamp}.json"
        hist.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(wpath, hist)
        target = wpath
        print(f"old file kept at {hist}")
    else:
        paths.ensure()
        target = paths.base / f"weights_{stamp}.json"
    tc.write_json(target, new)
    rep = (paths.base if paths.kind != "repo" else paths.run_dir) / f"retrain_report_{stamp}.html"
    rep.parent.mkdir(parents=True, exist_ok=True)
    body = "<h1>Retrain report, " + stamp + "</h1>" + "".join(
        "<p>" + tm_html(x) + "</p>" for x in report)
    tpl = (tc.skill_dir() / "assets" / "page_template.html").read_text(encoding="utf-8")
    rep.write_text(tpl.replace("{{TITLE}}", "Retrain report " + stamp).replace("{{CONTENT}}", body), encoding="utf-8")
    print(f"wrote {target}\nwrote {rep}")
    if paths.kind != "repo":
        print("Claude chat cannot change the installed skill: download this file and use score_topics.py --weights, "
              "or bring it to Claude Code and replace model/weights.json there.")
    return 0


def tm_html(s):
    import html
    return html.escape(s.replace("\u2014", ", ").replace("\u2013", " to "))


if __name__ == "__main__":
    sys.exit(main())

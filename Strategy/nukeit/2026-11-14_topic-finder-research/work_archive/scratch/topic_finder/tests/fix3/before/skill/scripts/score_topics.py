"""Score candidates.json: check every field, run the 7 ranking steps, write scored.json, add to the prediction log.

Usage:
  python score_topics.py [candidates.json] [--weights FILE] [--out-dir DIR] [--scored FILE] [--no-log]
                         [--usual-long N] [--usual-short N] [--run-date YYYY-MM-DD] [--scorer-offsets FILE]

  candidates.json   default: <run folder>/candidates.json for --run-date (else TF_RUN_DATE, else today); if that is
                    missing and no date was given, the newest run folder of the last 2 days (a run past midnight)
  --scorer-offsets  scorer_offsets.json from calibrate_scorer.py: subtracted from Claude's driver scores before P
                    and the views model (puts P on the blind labellers' scale)
  --out-dir DIR     put scored.json, the log and the cache under DIR instead of the repo or chat outputs folder
  --scored FILE     where to write scored.json (default: <run folder>/scored.json)
  --no-log          do not touch prediction_log.csv (tests)
  --weights FILE    use another weights file (for example weights_<date>.json from a Chat retrain)

Exit codes: 0 scored; 2 candidates.json has errors (all of them are printed, fix and run again); 1 other failure.
Python 3.11, standard library only.
"""
import argparse
import csv
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import tf_model as tm  # noqa: E402

# Never claim certainty (house rule). "make sure" and "be sure" are allowed.
BANNED = re.compile(r"\bguarantee(?:d|s)?\b|\bwill definitely\b|\bdefinitely\b|\bsurely\b|\bfor sure\b|\b100 ?% sure\b|"
                    r"\bsure[- ]?(?:shot|hit|win)\b|(?<!make )(?<!be )(?<!not )\bsure\b", re.I)

LOG_COLUMNS = (["run_date", "topic_id", "title", "format_asked", "format", "pillar", "route", "model_route", "vein", "kind",
                "peg", "publish_by", "trend_wiki", "trend_peak_views"]
               + tm.DRIVERS + tm.FLAGS
               + ["G1_fit", "G2_safety", "G3_data", "G4_format", "timing_decision", "p_still_publish", "timing_horizon_days",
                  "saturation", "demand_level", "value_ok", "sit_total", "verdict", "decided_at", "reason",
                  "p_score", "p_format", "p_centred", "p_top_fifth", "s2_pred_lr", "s2_centred_lr", "s2_leans_low",
                  "p_2x", "confidence", "usual_views", "views_low", "views_mid", "views_high", "model_version",
                  "picked", "video_id", "publish_date", "trend_share_d7", "trend_share_d14", "views_d7", "views_d14",
                  "followup_note", "p_score_raw", "scorer_offsets"])


def text_problems(doc):
    """House-style checks on Claude's words: no certainty claims."""
    out = []

    def walk(x, where):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, f"{where}.{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, f"{where}[{i}]")
        elif isinstance(x, str):
            m = BANNED.search(x)
            if m:
                out.append(f"{where}: says '{m.group(0)}'; never claim certainty (use 'likely', 'about N in 10')")
    for i, c in enumerate(doc.get("candidates") or []):
        walk(c, c.get("id", f"candidates[{i}]") if isinstance(c, dict) else f"candidates[{i}]")
    return out


def offsets_cell(offsets):
    """The scorer offsets as compact JSON for the log (retrain.py applies the same offsets to each row)."""
    return json.dumps({d: offsets[d] for d in tm.DRIVERS if d in offsets}, separators=(",", ":")) if offsets else ""


def short_path(p, paths):
    """A path for scored.json that names no local user folder: relative to the repo or the output folder, else the
    file name only (review round 2: no absolute local paths in the repo)."""
    p = Path(p).resolve()
    for root in (paths.repo, paths.base.parent if paths.kind != "repo" else None):
        if root is None:
            continue
        try:
            return p.relative_to(Path(root).resolve()).as_posix()
        except ValueError:
            pass
    return p.name


def log_rows(scored):
    rows = []
    for t in scored["topics"]:
        st = {s["step"]: s for s in t["steps"]}
        g = st[2]["gates"]
        tim = t["timing"] or {}
        m = t["model"]
        lg = t["long_model_log"]
        r = {"run_date": scored["run_date"], "topic_id": t["id"], "title": t["title"], "format_asked": t["format_asked"],
             "format": t["format"], "pillar": t["pillar"], "route": t["route"], "model_route": t["model_route"],
             "vein": t["vein"], "kind": t["kind"], "peg": t.get("peg") or "", "publish_by": t.get("publish_by") or "",
             "trend_wiki": (t.get("timing_inputs") or {}).get("wiki_article") or "",
             "trend_peak_views": (t.get("timing_inputs") or {}).get("wiki_peak_views") or "",
             "G1_fit": g["G1_fit"], "G2_safety": g["G2_safety"], "G3_data": g["G3_data"], "G4_format": g["G4_format"],
             "timing_decision": tim.get("decision", ""), "p_still_publish": _num(tim.get("p_publish")),
             "timing_horizon_days": tim.get("horizon_days", ""), "saturation": t["saturation_verdict"],
             "demand_level": t["demand_level"], "value_ok": st[6]["status"] == "pass", "sit_total": st[6]["sit_total"],
             "verdict": t["verdict"], "decided_at": t["decided_at"] or "", "reason": t["reason"][:300],
             "p_score": _num(t["p_score"]), "p_format": t["p_format"], "p_centred": _num(lg["p_centred"]),
             "p_top_fifth": lg["p_top_fifth"], "s2_pred_lr": _num(lg["s2_pred_lr"]), "s2_centred_lr": _num(lg["s2_centred_lr"]),
             "s2_leans_low": lg["s2_leans_low"], "p_2x": _num(m["p_2x"]), "confidence": m["confidence"],
             "usual_views": _num(m["usual_views"]), "views_low": _num(m["views_range"][0]), "views_mid": _num(m["views_mid"]),
             "views_high": _num(m["views_range"][1]), "model_version": scored["model_version"],
             "picked": "", "video_id": "", "publish_date": "", "trend_share_d7": "", "trend_share_d14": "",
             "views_d7": "", "views_d14": "", "followup_note": "",
             "p_score_raw": _num(t.get("p_score_raw", t["p_score"])),
             "scorer_offsets": offsets_cell(scored.get("scorer_offsets")) if t.get("scorer_offsets_used") else ""}
        for d in tm.DRIVERS:
            r[d] = t["rubric"][d]
        for f in tm.FLAGS:
            r[f] = t["rubric"][f]
        rows.append(r)
    return rows


def _num(v):
    if v is None:
        return ""
    return round(float(v), 6)


def append_log(path, new_rows):
    """Add rows; a rerun on the same day replaces that day's rows for the same topic ids (no double counting).
    Rows already marked picked are never replaced."""
    path = Path(path)
    old = []
    if path.is_file():
        with open(path, encoding="utf-8", newline="") as f:
            old = list(csv.DictReader(f))
    keys = {(r["run_date"], r["topic_id"]) for r in new_rows}
    kept, skipped = [], 0
    for r in old:
        if (r.get("run_date"), r.get("topic_id")) in keys:
            if (r.get("picked") or "").strip():
                skipped += 1
                kept.append(r)
            continue
        kept.append(r)
    picked_keys = {(r["run_date"], r["topic_id"]) for r in kept if (r.get("picked") or "").strip()}
    rows = kept + [r for r in new_rows if (r["run_date"], r["topic_id"]) not in picked_keys]
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LOG_COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in LOG_COLUMNS})
    os.replace(tmp, path)
    return len(rows), skipped


def load_offsets(path):
    """scorer_offsets.json from calibrate_scorer.py ({"offsets": {"D1": 0.1, ...}} or a plain dict). Returns
    (offsets or None, list of problems)."""
    try:
        d = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, [f"no scorer offsets file at {path}"]
    except json.JSONDecodeError as e:
        return None, [f"{path} is not valid JSON: {e}"]
    off = d.get("offsets", d) if isinstance(d, dict) else None
    if not isinstance(off, dict) or not off:
        return None, [f"{path} must hold offsets like {{\"offsets\": {{\"D1\": 0.1}}}}"]
    probs = tm.check_call("long", None, off)
    return (None, probs) if probs else (off, [])


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("candidates", nargs="?")
    ap.add_argument("--weights")
    ap.add_argument("--out-dir")
    ap.add_argument("--scored")
    ap.add_argument("--no-log", action="store_true")
    ap.add_argument("--usual-long", type=float)
    ap.add_argument("--usual-short", type=float)
    ap.add_argument("--scorer-offsets")
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)
    if a.candidates:
        cpath = Path(a.candidates)
    else:
        p0 = tc.Paths(date=a.run_date, out_dir=a.out_dir)
        cpath = p0.run_dir / "candidates.json"
        if not cpath.is_file() and not a.run_date and not os.environ.get("TF_RUN_DATE"):
            alt = tc.newest_run_file(p0, "candidates.json")
            if alt is not None:
                print(f"note: no candidates.json for {p0.date}; using {alt} (a run that crossed midnight). "
                      "Give --run-date or set TF_RUN_DATE to choose the run folder.")
                cpath = alt
    try:
        doc = json.loads(cpath.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: no candidates file at {cpath}")
        return 1
    except json.JSONDecodeError as e:
        print(f"ERROR: {cpath} is not valid JSON: {e}")
        return 2
    errs = tm.validate_candidates(doc) + text_problems(doc)
    if errs:
        print(f"candidates.json has {len(errs)} problem(s). Fix all of them and run again:")
        for i, e in enumerate(errs, 1):
            print(f"  {i}. {e}")
        return 2
    offsets = None
    if a.scorer_offsets:
        offsets, oprobs = load_offsets(a.scorer_offsets)
        if oprobs:
            print("ERROR: " + "; ".join(oprobs))
            return 2
    else:
        print("note: no --scorer-offsets, so P is on Claude's own scale and the Step 7 bands (55, 40) are rough "
              "(model_card.md section 3)")
    weights = tm.load_weights(a.weights)
    ok, worst, notes = tm.self_check(weights)
    if not ok:
        print("ERROR: the weights file failed its self-check; do not trust these scores:")
        for n in notes:
            print("  " + n)
        return 1
    sat_errs = []
    for c in doc["candidates"]:
        n = c["saturation"].get("numbers")
        if isinstance(n, dict) and "relevance" in n and "this_year" in n:
            v = tm.saturation_verdict(n["relevance"], n["this_year"], weights)
            if v != c["saturation"]["verdict"]:
                sat_errs.append(f"{c['id']}.saturation.verdict is {c['saturation']['verdict']} but its numbers give {v} "
                                "(02 rules); copy the verdict from youtube_supply.py")
    if sat_errs:
        print(f"candidates.json has {len(sat_errs)} problem(s). Fix all of them and run again:")
        for i, e in enumerate(sat_errs, 1):
            print(f"  {i}. {e}")
        return 2
    scored = tm.run(doc, weights, usual_long=a.usual_long, usual_short=a.usual_short, scorer_offsets=offsets)
    paths = tc.Paths(date=doc["run_date"], out_dir=a.out_dir)
    scored["candidates_file"] = short_path(cpath, paths)
    out = Path(a.scored) if a.scored else paths.run_dir / "scored.json"
    tc.write_json(out, scored)
    print(f"wrote {out}")
    if not a.no_log:
        n, kept = append_log(paths.log_csv, log_rows(scored))
        print(f"prediction log: {paths.log_csv} ({n} rows" + (f"; {kept} picked rows kept as they were" if kept else "") + ")")
    print(f"model {scored['model_version']}; {len(scored['topics'])} checked; page: {len(scored['page']['cards'])} long, "
          f"{len(scored['page']['shorts'])} Shorts, {len(scored['page']['also_checked'])} also checked")
    for t in scored["topics"]:
        m = t["model"]
        where = f" at {t['decided_at']}" if t["decided_at"] else ""
        print(f"  {t['id']:4} {t['verdict']:5}{where}: {t['title'][:60]} | {t['format']} | P {t['p_score']:.0f} | "
              f"demand {t['demand_level']} | views {tm.views_words(m['views_range'][0])} to {tm.views_words(m['views_range'][1])}")
        if t["verdict"] != "GO":
            print(f"        why: {t['reason'][:200]}")
    if not scored["page"]["cards"] and not scored["page"]["shorts"]:
        np_ = scored["next_peg"]
        print(f"No topic for today. Next dated peg: {np_['name']} on {np_['date']}")
    for t in scored["topics"]:
        for w in t["model"].get("warnings", []):
            print(f"  warning {t['id']}: {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

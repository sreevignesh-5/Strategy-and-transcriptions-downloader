"""Scorer calibration: put Claude's driver scores on the scale of the blind labellers that P was tested with.

Why (review round 1, 14 Nov 2026): the psychology score P's test result (34 in 100 of its top-fifth ideas became
big hits on business channels, against 23 in 100 overall) came from blind scores of titles alone. Claude scores its
own researched ideas higher than that. Per-driver offsets remove a steady difference in scale. Do it once per new
Claude model or new rubric wording (weights.json scorer_calibration.procedure).

Steps:
  1. python calibrate_scorer.py --titles
       prints the 45 anchor titles (ids and titles only, no scores)
  2. Score each title BLIND: the title alone, no research, and never open model/anchor_calibration.csv first.
     Use the 12 drivers in references/scoring_rubric.md section 3 (whole numbers 0 to 3). Save:
       {"scorer": "<Claude model name>", "date": "YYYY-MM-DD", "scores": {"T0233": {"D1": 2, ..., "D12": 1}, ...}}
  3. python calibrate_scorer.py --scores anchor_scores.json [--out FILE]
       per driver: offset = mean(your scores) - mean(the labellers' consensus) on the anchors you scored;
       writes scorer_offsets.json (default: the topic_finder folder in the repo, or the output folder)
  4. python score_topics.py --scorer-offsets <that file>
  5. In the repo, also copy it to this skill's model/scorer_offsets.json (Claude chat has no repo and reads that copy;
     selftest.py checks the two match) and rebuild the claude.ai upload zip.
Needs 40 or more of the 45 anchors. Offsets are clipped to -1 to 1. Python 3.11, standard library only.
"""
import argparse
import csv
import datetime
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import tf_model as tm  # noqa: E402

MIN_ANCHORS = 40


def anchors():
    with open(tc.skill_dir() / "model" / "anchor_calibration.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def offsets_from(scores, rows):
    """scores: {item_id: {D1..D12: int}}. Returns (offsets, n_used, problems)."""
    cons = {r["item_id"]: r for r in rows}
    probs, used = [], []
    for iid, sc in scores.items():
        if iid not in cons:
            probs.append(f"{iid} is not one of the 45 anchors")
            continue
        bad = [d for d in tm.DRIVERS if not (isinstance(sc.get(d), int) and not isinstance(sc.get(d), bool) and 0 <= sc[d] <= 3)]
        if bad:
            probs.append(f"{iid}: {', '.join(bad)} must be whole numbers 0 to 3")
            continue
        used.append(iid)
    if len(used) < MIN_ANCHORS:
        probs.append(f"only {len(used)} anchors scored; score at least {MIN_ANCHORS} of the 45")
    if probs:
        return None, len(used), probs
    off = {}
    for d in tm.DRIVERS:
        mine = sum(scores[i][d] for i in used) / len(used)
        theirs = sum(float(cons[i][d]) for i in used) / len(used)
        off[d] = round(max(-1.0, min(1.0, mine - theirs)), 4)
    return off, len(used), []


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--titles", action="store_true", help="print the 45 anchor titles to score blind")
    ap.add_argument("--scores", help="your blind anchor scores (JSON)")
    ap.add_argument("--out", help="where to write scorer_offsets.json")
    ap.add_argument("--out-dir")
    a = ap.parse_args(argv)
    rows = anchors()
    if a.titles:
        print(f"Score these {len(rows)} titles blind (title only), drivers D1 to D12, whole numbers 0 to 3:")
        for r in rows:
            print(f"{r['item_id']}\t{r['format']}\t{r['title']}")
        return 0
    if not a.scores:
        ap.print_help()
        return 1
    try:
        doc = json.loads(Path(a.scores).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"ERROR: cannot read {a.scores}: {e.__class__.__name__}")
        return 2
    scores = doc.get("scores") if isinstance(doc, dict) else None
    if not isinstance(scores, dict):
        print('ERROR: the file needs {"scorer": ..., "date": ..., "scores": {"T0233": {"D1": 2, ...}}}')
        return 2
    off, n, probs = offsets_from(scores, rows)
    if probs:
        print("ERROR: fix these and run again:")
        for p in probs:
            print("  " + p)
        return 2
    w = tm.load_weights()["prior"]["long_weights"]
    shift = sum(w[d] * off[d] for d in tm.DRIVERS) / 3.0
    out = {"made_by": "calibrate_scorer.py", "scorer": doc.get("scorer", "unknown"),
           "date": doc.get("date") or datetime.date.today().isoformat(), "n_anchors": n, "offsets": off,
           "p_shift_long": round(shift, 2),
           "note": "subtracted from Claude's driver scores by score_topics.py --scorer-offsets; redo for a new Claude model"}
    target = Path(a.out) if a.out else tc.Paths(out_dir=a.out_dir).base / "scorer_offsets.json"
    tc.write_json(target, out)
    print(f"wrote {target}")
    print(f"{n} anchors scored. Offsets (yours minus the labellers'): "
          + ", ".join(f"{d} {v:+.2f}" for d, v in off.items()))
    print(f"On a long idea this moves P by about {-shift:+.1f} points once the offsets are applied.")
    print(f"Use it: score_topics.py --scorer-offsets {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

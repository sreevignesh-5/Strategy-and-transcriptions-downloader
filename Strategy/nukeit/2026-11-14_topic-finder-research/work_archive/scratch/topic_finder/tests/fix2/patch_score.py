import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/score_topics.py"
patch(F, """def log_rows(scored):
    rows = []""", """def offsets_cell(offsets):
    \"\"\"The scorer offsets as compact JSON for the log (retrain.py applies the same offsets to each row).\"\"\"
    return json.dumps({d: offsets[d] for d in tm.DRIVERS if d in offsets}, separators=(",", ":")) if offsets else ""


def short_path(p, paths):
    \"\"\"A path for scored.json that names no local user folder: relative to the repo or the output folder, else the
    file name only (review round 2: no absolute local paths in the repo).\"\"\"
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
    rows = []""", "helpers")
patch(F, """             "p_score_raw": _num(t.get("p_score_raw", t["p_score"])), "scorer_offsets": "yes" if t.get("scorer_offsets_used") else ""}""",
"""             "p_score_raw": _num(t.get("p_score_raw", t["p_score"])),
             "scorer_offsets": offsets_cell(scored.get("scorer_offsets")) if t.get("scorer_offsets_used") else ""}""", "log offsets")
patch(F, """    scored["candidates_file"] = str(cpath)
    paths = tc.Paths(date=doc["run_date"], out_dir=a.out_dir)""", """    paths = tc.Paths(date=doc["run_date"], out_dir=a.out_dir)
    scored["candidates_file"] = short_path(cpath, paths)""", "relative path")
patch(F, """    offsets = None
    if a.scorer_offsets:
        offsets, oprobs = load_offsets(a.scorer_offsets)
        if oprobs:
            print("ERROR: " + "; ".join(oprobs))
            return 2""", """    offsets = None
    if a.scorer_offsets:
        offsets, oprobs = load_offsets(a.scorer_offsets)
        if oprobs:
            print("ERROR: " + "; ".join(oprobs))
            return 2
    else:
        print("note: no --scorer-offsets, so P is on Claude's own scale and the Step 7 bands (55, 40) are rough "
              "(model_card.md section 3)")""", "no offsets note")

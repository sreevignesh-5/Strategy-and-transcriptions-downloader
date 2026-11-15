import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/retrain.py"
patch(F, """def anchors_pass(w):""", """def row_offsets(r):
    \"\"\"The scorer offsets logged with a pick (score_topics.py writes them as JSON). Returns (offsets or None, note).
    Old logs wrote only 'yes': those rows are read on Claude's raw scale, and the report says so.\"\"\"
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


def anchors_pass(w):""", "row_offsets fn")
patch(F, """            cand.update(pillar=r["pillar"], route=r["model_route"], vein=r["vein"])
            x = tm.build_features(cand, weights)""", """            cand.update(pillar=r["pillar"], route=r["model_route"], vein=r["vein"])
            offs, onote = row_offsets(r)
            if onote:
                report_notes.append(f"{r['video_id']}: {onote}")
            x = tm.build_features(cand, weights, offs)   # same scale as at pick time (scorer offsets applied)""",
      "build_features offsets")
patch(F, """    rows, skipped = [], []
    for r in logged:""", """    rows, skipped, report_notes = [], [], []
    for r in logged:""", "report_notes init")
patch(F, """    for s in skipped:
        report.append("  skipped " + s)""", """    for s in skipped:
        report.append("  skipped " + s)
    for s in report_notes:
        report.append("  note " + s)""", "report notes out")

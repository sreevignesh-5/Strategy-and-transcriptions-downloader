"""Patch env_check.py (snapshot date from line 1, run date), log_tool.py (--import for Chat logs), retrain.py
(SAMPLE warning) for review round 1."""
from pathlib import Path

SK = Path(r"<repo>/.claude/skills/nukeit-topic-finder")


def patch(name, pairs):
    p = SK / "scripts" / name
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70])
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("patched", name)


patch("env_check.py", [
    ('''import importlib.util
import json
import os
import platform
import sys
import time''', '''import datetime
import importlib.util
import json
import os
import platform
import re
import sys
import time'''),
    ('''def snapshot_age(skill):
    out = {}
    for name in ("past_videos_snapshot.md", "do_not_pitch.md"):
        p = skill / "references" / name
        out[name] = round((time.time() - p.stat().st_mtime) / 86400, 1) if p.is_file() else None
    return out''', '''def snapshot_age(skill, today=None):
    """Age in days from the '(YYYY-MM-DD)' date in line 1 of each snapshot (file times reset on every git clone or
    zip upload); the file time only when line 1 has no date."""
    today = today or datetime.date.today()
    out = {}
    for name in ("past_videos_snapshot.md", "do_not_pitch.md"):
        p = skill / "references" / name
        if not p.is_file():
            out[name] = None
            continue
        try:
            first = p.read_text(encoding="utf-8").splitlines()[0]
        except (OSError, IndexError):
            first = ""
        m = re.search(r"\\((\\d{4}-\\d{2}-\\d{2})\\)", first)
        if m:
            out[name] = float((today - datetime.date.fromisoformat(m.group(1))).days)
        else:
            out[name] = round((time.time() - p.stat().st_mtime) / 86400, 1)
    return out'''),
    ('''        "snapshot_age_days": snapshot_age(skill),
    }''', '''        "snapshot_age_days": snapshot_age(skill),
        "run_date": paths.date,
        "run_date_from": "TF_RUN_DATE" if os.environ.get("TF_RUN_DATE") else "today",
    }'''),
])

patch("log_tool.py", [
    ('''  python log_tool.py --report                          how the timing calls and the picks did (Brier score, hits)''',
     '''  python log_tool.py --report                          how the timing calls and the picks did (Brier score, hits)
  python log_tool.py --import FILE                     add the rows of a prediction_log.csv made in Claude chat (its
                                                       outputs folder) to this log; rows already here are kept'''),
    ('''def brier(pairs):''', '''def cmd_import(rows, path):
    """Merge a Chat prediction log into this one. A row is new when its (run_date, topic_id) is not here yet;
    existing rows win (they may already be marked picked)."""
    new = load(path)
    if not new:
        print(f"nothing to import from {path}")
        return 0, rows
    missing = [c for c in ("run_date", "topic_id", "verdict", "p_score") if c not in new[0]]
    if missing:
        print(f"{path} is not a prediction log (missing {', '.join(missing)})")
        return 1, rows
    have = {(r.get("run_date"), r.get("topic_id")) for r in rows}
    add = [r for r in new if (r.get("run_date"), r.get("topic_id")) not in have]
    print(f"imported {len(add)} rows from {path} ({len(new) - len(add)} were already in the log)")
    return 0, rows + add


def brier(pairs):'''),
    ('''    ap.add_argument("--today")
    a = ap.parse_args(argv)''', '''    ap.add_argument("--today")
    ap.add_argument("--import", dest="import_file")
    a = ap.parse_args(argv)'''),
    ('''    rows = load(log)
    if a.pick:''', '''    rows = load(log)
    if a.import_file:
        rc, rows = cmd_import(rows, a.import_file)
        if rc == 0:
            log.parent.mkdir(parents=True, exist_ok=True)
            save(log, rows)
        return rc
    if a.pick:'''),
])

patch("retrain.py", [
    ('''def read_studio(paths):
    rows, problems = [], []
    for p in paths:
        lines = [ln for ln in Path(p).read_text(encoding="utf-8-sig").splitlines() if not ln.startswith("#")]''',
     '''def read_studio(paths):
    rows, problems = [], []
    for p in paths:
        raw = Path(p).read_text(encoding="utf-8-sig").splitlines()
        if raw and raw[0].lstrip().upper().startswith("# SAMPLE"):
            problems.append(f"SAMPLE file: {p} holds made-up numbers for tests, not NukeIt data; nothing real is learned")
        lines = [ln for ln in raw if not ln.startswith("#")]'''),
])

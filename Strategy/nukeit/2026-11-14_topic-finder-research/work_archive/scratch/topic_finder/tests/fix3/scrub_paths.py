"""Replace the build's scratchpad path (holds the Windows user folder) in the dossier with '<work folder>' or the
dossier path of the copied file. Idempotent."""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import R

D = R + "/Strategy/nukeit/2026-11-14_topic-finder-research/"
PRE = "<work folder>/"
W = "<work folder>/"

# exact replacements first (file in the dossier, or a clearer sentence), then the plain prefix swap
EXACT = {
    "model/m3_backtest.md": [
        (f"All files are in `{PRE}model/`.", f"All files are in `{W}model/` (the build's work folder, not kept; copies of the code and data are in `kit/` next to this report)."),
        (f"`{PRE}model/train.py`", "`kit/train.py`"),
        (f"`{PRE}model/weights_v1.json`", "`kit/weights_v1.json`"),
        (f"`{PRE}model/tf_model_proto.py`", "`kit/tf_model_proto.py`"),
        (f"`{PRE}model/backtest_results.json`", "`kit/backtest_results.json`"),
    ],
    "model/m4_after_audit.md": [
        (f"All files are in `{PRE}model/`.", f"All files are in `{W}model/` (the build's work folder, not kept; copies of the code and data are in `kit/` next to this report)."),
        (f"All under `{PRE}model/`:", f"All under `{W}model/` (copies in `kit/` next to this report):"),
    ],
    "model/m5_v12.md": [
        (f"All files are in `{PRE}model/`.", f"All files are in `{W}model/` (the build's work folder, not kept; copies of the code and data are in `kit/` next to this report)."),
        (f"All under `{PRE}model/`:", f"All under `{W}model/` (copies in `kit/` next to this report):"),
    ],
    "research/01_our_videos.md": [
        (f"`{PRE}research/longform_topic_decode.csv`", "`../data/nukeit_longform_decode_2026-11-14.csv` (in this folder)"),
    ],
    "research/03_trend_timing.md": [
        (f"`{PRE}research/trend_study/`.", f"`{W}research/trend_study/` (the build's work folder, not kept; the tables the skill uses are copied to `../model/research/trend_study/`)."),
    ],
}
FILES = ["model/audit1.json", "model/audit2.json", "model/m3_backtest.md", "model/m4_after_audit.md", "model/m5_v12.md",
         "research/01_our_videos.md", "research/02_psychology_algorithm.md", "research/03_trend_timing.md",
         "research/04_listening.md", "research/05_packaging.md"]
total = 0
for rel in FILES:
    p = D + rel
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    n0 = s.count(PRE)
    for old, new in EXACT.get(rel, []):
        if old in s:
            s = s.replace(old, new)
    s = s.replace(PRE, W)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    total += n0
    print(f"{rel}: {n0} paths replaced")
# README: say what <work folder> means
p = D + "README.md"
with open(p, encoding="utf-8", newline="") as f:
    s = f.read()
old = "- **Paths inside the reports** point to the build session's temporary work folder (`.../scratchpad/topic_finder/`)."
new = ("- **Paths inside the reports** that start with `<work folder>/` point to the build session's temporary work folder "
       "(not kept).")
if old in s:
    s = s.replace(old, new)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("README note updated")
print("total", total)

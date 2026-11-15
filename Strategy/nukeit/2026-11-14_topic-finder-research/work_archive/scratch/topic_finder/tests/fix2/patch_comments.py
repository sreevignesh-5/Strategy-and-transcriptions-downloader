import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/collect_comments.py"
patch(F, """                             [--video-ids ID1,ID2] [--max-comments 100] [--new-share 0.5] [--out-dir DIR]
                             [--offline] [--run-date YYYY-MM-DD]""", """                             [--video-ids ID1,ID2] [--max-comments 100] [--new-share 0.5] [--out-dir DIR]
                             [--out-name comments.json] [--offline] [--run-date YYYY-MM-DD]
  World to Tamil ideas (R3): read 1 or 2 English explainer videos of the same story, kept apart from the Tamil read:
  python collect_comments.py --video-ids ID1,ID2 --max-videos 2 --out-name comments_world.json""", "usage")
patch(F, """    ap.add_argument("--video-ids", help="comma list of video ids (skips the channel lists)")""",
"""    ap.add_argument("--video-ids", help="comma list of video ids (skips the channel lists)")
    ap.add_argument("--out-name", default="comments.json",
                    help="file name in the run folder (use comments_world.json for English videos, so the Tamil read stays)")""", "arg")
patch(F, """    f = paths.run_dir / "comments.json"
    tc.write_json(f, out)""", """    name = Path(a.out_name).name if a.out_name else "comments.json"
    if not name.endswith(".json"):
        name += ".json"
    f = paths.run_dir / name
    tc.write_json(f, out)""", "out name")

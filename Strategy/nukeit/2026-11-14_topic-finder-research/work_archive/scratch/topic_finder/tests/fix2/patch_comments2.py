import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/collect_comments.py"
patch(F, """    paths = tc.Paths(date=a.run_date, out_dir=a.out_dir).ensure()
    today = datetime.date.today()
    if not a.offline and not tc.ytdlp_available():
        print("yt-dlp is not installed, so YouTube comments were skipped. Use the web search recipes instead.")
        tc.write_json(paths.run_dir / "comments.json", {""", """    paths = tc.Paths(date=a.run_date, out_dir=a.out_dir).ensure()
    today = datetime.date.today()
    name = Path(a.out_name).name if a.out_name else "comments.json"
    if not name.endswith(".json"):
        name += ".json"
    if not a.offline and not tc.ytdlp_available():
        print("yt-dlp is not installed, so YouTube comments were skipped. Use the web search recipes instead.")
        tc.write_json(paths.run_dir / name, {""", "skip path")
patch(F, """    name = Path(a.out_name).name if a.out_name else "comments.json"
    if not name.endswith(".json"):
        name += ".json"
    f = paths.run_dir / name""", """    f = paths.run_dir / name""", "dedupe")

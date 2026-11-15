"""Load all Tamil competitor long videos into one table (no _ta duplicates), print channel summary."""
import json, glob, os, sys
import pandas as pd

BASE = os.path.join(os.path.dirname(__file__), "..", "inputs", "tamil_raw_channels")
rows = []
for f in sorted(glob.glob(os.path.join(BASE, "*_videos.json"))):
    handle = os.path.basename(f).replace("_videos.json", "")
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print("ERR", f, e); continue
    chname = d.get("channel") or d.get("title")
    subs = d.get("channel_follower_count")
    pulled = d.get("pulled_at")
    ents = d.get("entries") or []
    # also merge tamil-locale titles if present
    ta = {}
    fta = f.replace("_videos.json", "_videos_ta.json")
    if os.path.exists(fta):
        try:
            dt = json.load(open(fta, encoding="utf-8"))
            for e in dt.get("entries") or []:
                ta[e.get("id")] = e.get("title")
        except Exception:
            pass
    for e in ents:
        def num(x):
            try: return float(x)
            except Exception: return None
        rows.append(dict(handle=handle, channel=chname, subs=num(subs), pulled=pulled,
                         id=e.get("id"), title=e.get("title") or "", title_ta=ta.get(e.get("id"), ""),
                         views=num(e.get("view_count")), dur=num(e.get("duration")), ts=num(e.get("timestamp"))))
df = pd.DataFrame(rows)
df.to_csv(os.path.join(os.path.dirname(__file__), "tamil_longform_all.csv"), index=False, encoding="utf-8")
print(len(df), "rows")
g = df.groupby(["handle", "channel"]).agg(n=("id", "size"), subs=("subs", "first"), med=("views", "median"),
                                          durmed=("dur", "median"), pulled=("pulled", "first"))
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
print(g.sort_values("n", ascending=False).to_string())
print(df[["views", "dur", "ts"]].describe().to_string())

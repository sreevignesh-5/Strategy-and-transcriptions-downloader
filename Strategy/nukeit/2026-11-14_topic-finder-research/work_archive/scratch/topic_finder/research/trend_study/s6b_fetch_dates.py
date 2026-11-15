"""Step 6b: exact upload dates for event-matched Tamil videos (yt-dlp, metadata only, 2 s pause).
Output: yt_dates.csv (id, upload_date). Resumable.
"""
import os, sys, time, subprocess, csv
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
m = pd.read_csv(os.path.join(HERE, "yt_event_matches.csv"))
events = sys.argv[1:] or ["TN election"]
m = m[m.event.apply(lambda e: any(e.startswith(x) for x in events))]
m = m[(pd.to_datetime(m.approx_date) >= "2026-04-01") & (pd.to_datetime(m.approx_date) <= "2026-07-31")]
out_fn = os.path.join(HERE, "yt_dates.csv")
done = set()
if os.path.exists(out_fn):
    done = set(pd.read_csv(out_fn)["id"].astype(str))
ids = [i for i in m["id"].astype(str).unique() if i not in done]
print(len(ids), "to fetch", flush=True)
new = not os.path.exists(out_fn)
with open(out_fn, "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["id", "upload_date", "view_count"])
    for n, vid in enumerate(ids):
        try:
            r = subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "--no-warnings", "--print",
                                "%(upload_date)s|%(view_count)s", f"https://www.youtube.com/watch?v={vid}"],
                               capture_output=True, text=True, timeout=90)
            line = (r.stdout.strip().splitlines() or ["|"])[-1]
            ud, vc = (line.split("|") + [""])[:2]
        except Exception as e:
            ud, vc = "", ""
        w.writerow([vid, ud, vc]); f.flush()
        if n % 10 == 0:
            print(n, vid, ud, flush=True)
        time.sleep(2.0)
print("done")

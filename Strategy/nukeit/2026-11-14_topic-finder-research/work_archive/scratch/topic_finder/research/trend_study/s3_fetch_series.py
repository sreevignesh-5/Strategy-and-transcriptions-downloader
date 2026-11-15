"""Step 3: fetch daily user pageviews for each sampled event, peak-35 .. peak+35 (capped at 2026-11-13).
Usage: python s3_fetch_series.py sample_events.csv  (also used for the Tamil pairs file)
Saves series/<project>__<md5>.json ; resumable. Gentle: 1 s pause, honours Retry-After.
"""
import os, sys, json, time, hashlib, datetime as dt
from urllib.parse import quote
import requests
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "series")
os.makedirs(OUT, exist_ok=True)
s = requests.Session()
s.headers.update({"User-Agent": "NukeIt-topic-research/1.0 (research script)"})
LAST = dt.date(2026, 11, 13)

def key(project, article):
    return f"{project}__{hashlib.md5(article.encode('utf-8')).hexdigest()}"

def fetch(project, article, center):
    fn = os.path.join(OUT, key(project, article) + ".json")
    if os.path.exists(fn):
        return "cached"
    a = center - dt.timedelta(days=35)
    b = min(center + dt.timedelta(days=35), LAST)
    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
           f"{project}/all-access/user/{quote(article, safe='')}/daily/{a:%Y%m%d}/{b:%Y%m%d}")
    wait = 20
    for attempt in range(5):
        r = s.get(url, timeout=30)
        if r.status_code == 200:
            items = r.json().get("items", [])
            json.dump({"project": project, "article": article, "center": str(center),
                       "views": {i["timestamp"][:8]: i["views"] for i in items}}, open(fn, "w", encoding="utf-8"))
            time.sleep(0.6)
            return "ok"
        if r.status_code in (429, 503):
            ra = r.headers.get("retry-after")
            w = int(ra) if (ra and ra.isdigit()) else wait
            print("rate", r.status_code, "wait", w, flush=True)
            time.sleep(w); wait *= 2
            continue
        if r.status_code == 404:
            json.dump({"project": project, "article": article, "center": str(center), "views": {}, "status": 404},
                      open(fn, "w", encoding="utf-8"))
            time.sleep(0.6)
            return "404"
        print("ERR", r.status_code, project, article, r.text[:150], flush=True)
        time.sleep(2)
        return "err"
    return "gaveup"

if __name__ == "__main__":
    src = sys.argv[1]
    col = sys.argv[2] if len(sys.argv) > 2 else "list_peak_date"
    ev = pd.read_csv(os.path.join(HERE, src))
    stats = {}
    for i, r in ev.iterrows():
        c = pd.to_datetime(r[col]).date()
        st = fetch(r["project"], r["article"], c)
        stats[st] = stats.get(st, 0) + 1
        if i % 25 == 0:
            print(i, stats, flush=True)
    print("done", stats)

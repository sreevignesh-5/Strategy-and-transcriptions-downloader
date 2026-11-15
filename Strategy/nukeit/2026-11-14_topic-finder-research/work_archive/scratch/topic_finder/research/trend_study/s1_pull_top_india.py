"""Step 1: pull Wikimedia top-per-country daily lists for India, 2026-04-01 to 2026-10-31.
Saves raw json per day to raw_top/ and a flat csv top_india_daily.csv.
Gentle: 0.35 s pause, backoff on 429.
"""
import os, sys, time, json, datetime as dt
import requests
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw_top")
os.makedirs(RAW, exist_ok=True)
UA = {"User-Agent": "NukeIt-topic-research/1.0 (research script)"}

start = dt.date(2026, 4, 1)
end = dt.date(2026, 10, 31)
s = requests.Session()
s.headers.update(UA)

rows = []
d = start
while d <= end:
    fn = os.path.join(RAW, f"{d.isoformat()}.json")
    if os.path.exists(fn):
        with open(fn, encoding="utf-8") as f:
            data = json.load(f)
    else:
        url = f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top-per-country/IN/all-access/{d.year}/{d.month:02d}/{d.day:02d}"
        wait = 30
        data = None
        for attempt in range(5):
            r = s.get(url, timeout=30)
            if r.status_code == 200:
                data = r.json()
                break
            if r.status_code in (429, 503):
                ra = r.headers.get("retry-after")
                w = int(ra) if (ra and ra.isdigit()) else wait
                print("rate", r.status_code, d, "wait", w, flush=True)
                time.sleep(w)
                wait *= 2
                continue
            print("ERR", r.status_code, d, r.text[:200], flush=True)
            break
        if data is None:
            d += dt.timedelta(days=1)
            time.sleep(1.0)
            continue
        with open(fn, "w", encoding="utf-8") as f:
            json.dump(data, f)
        time.sleep(1.0)
    for it in data.get("items", []):
        for a in it.get("articles", []):
            rows.append({"date": d.isoformat(), "project": a.get("project"), "article": a.get("article"),
                         "views_ceil": a.get("views_ceil"), "rank": a.get("rank")})
    d += dt.timedelta(days=1)

df = pd.DataFrame(rows)
df.to_csv(os.path.join(HERE, "top_india_daily.csv"), index=False, encoding="utf-8")
print("rows", len(df), "days", df["date"].nunique() if len(df) else 0)
print(df["project"].value_counts().head(20) if len(df) else "")

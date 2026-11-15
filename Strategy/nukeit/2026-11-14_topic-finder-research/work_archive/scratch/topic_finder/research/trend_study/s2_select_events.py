"""Step 2: find spike events (articles that ENTERED the India top list) and pick a sample.
Input: raw_top/*.json  Output: candidate_events.csv, sample_events.csv
Event = one per article: the run (consecutive days in list, gaps <= 2 allowed) that holds the
article's highest India views. Must have been absent from the list in the 7 days before the run.
"""
import os, json, glob, re, datetime as dt
import pandas as pd
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for fn in sorted(glob.glob(os.path.join(HERE, "raw_top", "*.json"))):
    d = os.path.basename(fn)[:10]
    data = json.load(open(fn, encoding="utf-8"))
    for it in data.get("items", []):
        for a in it["articles"]:
            rows.append((d, a["project"], a["article"], a["views_ceil"], a["rank"]))
df = pd.DataFrame(rows, columns=["date", "project", "article", "views", "rank"])
df["date"] = pd.to_datetime(df["date"])
df.to_csv(os.path.join(HERE, "top_india_daily.csv"), index=False, encoding="utf-8")
all_days = sorted(df["date"].unique())
n_days = len(all_days)
first_day = all_days[0]

# keep encyclopedia articles only
df = df[df.project.str.endswith(".wikipedia")]
bad_prefix = re.compile(r"^(Special|Wikipedia|Portal|Help|Category|Template|User|Talk|File|Module|MediaWiki|Draft|विशेष|சிறப்பு|विकिपीडिया|விக்கிப்பீடியா)[:_]", re.I)
always_on_names = {"Main_Page", ".xxx", "XXX", "Xxx", "-", "Undefined", "Null", "Google", "YouTube", "Instagram", "Facebook",
                   "ChatGPT", "Cleopatra", "Pornhub", "XNXX", "XVideos", "Sex", "India"}
df = df[~df.article.str.match(bad_prefix)]
df = df[~df.article.isin(always_on_names)]
df = df[~df.article.str.contains("Main_Page|मुखपृष्ठ|முதற்_பக்கம்", regex=True)]

pres = df.groupby(["project", "article"])["date"].nunique().rename("days_in_list")
df = df.join(pres, on=["project", "article"])
df["presence_share"] = df["days_in_list"] / n_days

events = []
for (proj, art), g in df.groupby(["project", "article"]):
    share = g["presence_share"].iloc[0]
    if share >= 0.35:
        continue  # always-on article
    g = g.sort_values("date")
    dates = list(g["date"])
    # split into runs (gap <= 2 days allowed)
    runs, cur = [], [0]
    for i in range(1, len(dates)):
        if (dates[i] - dates[i - 1]).days <= 3:
            cur.append(i)
        else:
            runs.append(cur); cur = [i]
    runs.append(cur)
    best = max(runs, key=lambda r: g["views"].iloc[r].max())
    gr = g.iloc[best]
    start = gr["date"].iloc[0]
    if (start - first_day).days < 7:
        continue  # cannot tell if it entered
    prev = g[(g["date"] < start) & (g["date"] >= start - pd.Timedelta(days=7))]
    if len(prev):
        continue
    pk = gr.loc[gr["views"].idxmax()]
    events.append({"project": proj, "article": art, "run_start": start.date(), "list_peak_date": pk["date"].date(),
                   "list_peak_views_IN": int(pk["views"]), "list_peak_rank": int(pk["rank"]),
                   "run_days": len(gr), "days_in_list_total": int(g["days_in_list"].iloc[0])})
ev = pd.DataFrame(events).sort_values("list_peak_views_IN", ascending=False)
ev.to_csv(os.path.join(HERE, "candidate_events.csv"), index=False, encoding="utf-8")
print("candidates", len(ev))
print(ev.project.value_counts().head(10))
for thr in (3000, 5000, 10000, 20000):
    print(thr, (ev.list_peak_views_IN >= thr).sum())

# sample: en.wikipedia events with India peak >= 5000 views, peak date <= 2026-10-24 (so +21 exists),
# stratified by month; target ~260 events. Other projects kept separately.
ev["month"] = pd.to_datetime(ev["list_peak_date"]).dt.to_period("M").astype(str)
cut = pd.Timestamp("2026-10-24").date()
pool = ev[(ev.project == "en.wikipedia") & (ev.list_peak_views_IN >= 5000) & (ev.list_peak_date <= cut)]
print("pool", len(pool)); print(pool.month.value_counts().sort_index())
TARGET = 220
rng = np.random.default_rng(42)
per_month = int(np.ceil(TARGET / pool.month.nunique()))
parts = []
for m, g in pool.groupby("month"):
    k = min(len(g), per_month)
    parts.append(g.sample(n=k, random_state=int(rng.integers(0, 10**6))))
samp = pd.concat(parts).sort_values("list_peak_date")
others = ev[(ev.project == "ta.wikipedia") & (ev.list_peak_views_IN >= 2000) & (ev.list_peak_date <= cut)]
samp = pd.concat([samp, others]).drop_duplicates(["project", "article"])
samp.to_csv(os.path.join(HERE, "sample_events.csv"), index=False, encoding="utf-8")
print("sample", len(samp)); print(samp.project.value_counts())

"""Step 8: the skill's lookup table. For a trend spotted k days after its peak, with today's views = c x peak,
what share are still >= 10% (and >= 25%) of peak 7 and 14 days later (= when our video would come out)?
Also the 'still rising' case: spotted before the peak.
Uses en.wikipedia valid events (events_final.csv) and their series. Output: lookup_spot_day.csv, lookup_rising.csv
"""
import os, json, hashlib, datetime as dt
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 220)
LAST = pd.Timestamp("2026-11-13")
ev = pd.read_csv(os.path.join(HERE, "events_final.csv"))
ev = ev[ev.project == "en.wikipedia"]

def key(project, article):
    return f"{project}__{hashlib.md5(article.encode('utf-8')).hexdigest()}"

def series(r):
    j = json.load(open(os.path.join(HERE, "series", key(r.project, r.article) + ".json"), encoding="utf-8"))
    s = pd.Series({pd.Timestamp(dt.datetime.strptime(k, "%Y%m%d")): v for k, v in j["views"].items()}, dtype=float)
    idx = pd.date_range(s.index.min(), s.index.max())
    return s.reindex(idx).fillna(0)

def sm(s, day):  # 3-day mean centred on day
    w = s[(s.index >= day - pd.Timedelta(days=1)) & (s.index <= day + pd.Timedelta(days=1))]
    return w.mean() if len(w) == 3 else np.nan

rows, rising = [], []
for _, r in ev.iterrows():
    s = series(r)
    pk = pd.Timestamp(r.peak_date); peak = r.peak
    for k in (0, 1, 2, 3, 5, 7):
        spot = pk + pd.Timedelta(days=k)
        c = s.get(spot, np.nan) / peak
        out = {"article": r.article, "type": r.type, "k": k, "c": c}
        for h in (7, 10, 14):
            t = spot + pd.Timedelta(days=h)
            if t + pd.Timedelta(days=1) > LAST:
                out[f"f{h}"] = np.nan; continue
            out[f"f{h}"] = sm(s, t) / peak
        rows.append(out)
    # spotted while rising: 2 days before the peak, interest already >= 3x baseline and growing
    for k in (2, 1):
        spot = pk - pd.Timedelta(days=k)
        prev = s.get(spot - pd.Timedelta(days=1), np.nan)
        today = s.get(spot, np.nan)
        if today >= 3 * r.baseline and today > prev:
            o = {"article": r.article, "type": r.type, "days_before_peak": k, "today_over_base": today / r.baseline}
            for h in (7, 14):
                t = spot + pd.Timedelta(days=h)
                o[f"f{h}_vs_today"] = sm(s, t) / today if t + pd.Timedelta(days=1) <= LAST else np.nan
                o[f"f{h}_vs_peak"] = sm(s, t) / peak if t + pd.Timedelta(days=1) <= LAST else np.nan
            rising.append(o)
L = pd.DataFrame(rows)
L["c_bin"] = pd.cut(L.c, [0, .10, .25, .50, 1.01], labels=["<10%", "10-25%", "25-50%", ">=50%"], include_lowest=True)
agg = L.groupby(["k", "c_bin"], observed=True).agg(
    n=("f7", "size"),
    p7_ge10=("f7", lambda x: (x >= .10).mean()), p14_ge10=("f14", lambda x: (x.dropna() >= .10).mean()),
    p7_ge25=("f7", lambda x: (x >= .25).mean()), p14_ge25=("f14", lambda x: (x.dropna() >= .25).mean()),
    med_f7=("f7", "median"), med_f14=("f14", "median"))
agg.round(3).to_csv(os.path.join(HERE, "lookup_spot_day.csv"), encoding="utf-8")
print("Trend spotted k days after its peak, today's views = c x peak -> share still >= 10% / 25% of peak 7 and 14 days later")
print(agg.round(2).to_string())
R = pd.DataFrame(rising)
R.to_csv(os.path.join(HERE, "lookup_rising.csv"), index=False, encoding="utf-8")
if len(R):
    print("\nSpotted while still rising (1-2 days before peak, >= 3x baseline):")
    print(R.groupby("days_before_peak").agg(n=("article", "size"), med_f7_vs_today=("f7_vs_today", "median"),
          med_f14_vs_today=("f14_vs_today", "median"), p7_ge10_peak=("f7_vs_peak", lambda x: (x >= .1).mean()),
          p14_ge10_peak=("f14_vs_peak", lambda x: (x.dropna() >= .1).mean())).round(3).to_string())
    print(R.groupby("type").agg(n=("article", "size"), p14_ge10_peak=("f14_vs_peak", lambda x: (x.dropna() >= .1).mean())).round(2).to_string())
# by type at k=1 (typical: we see a trend the day after it peaks)
k1 = L[L.k == 1]
print("\nBy type, spotted 1 day after peak: share still >= 10% of peak at +7 and +14 days from spotting")
print(k1.groupby("type").agg(n=("f7", "size"), c_med=("c", "median"), p7_ge10=("f7", lambda x: (x >= .1).mean()),
                             p14_ge10=("f14", lambda x: (x.dropna() >= .1).mean())).round(2).to_string())

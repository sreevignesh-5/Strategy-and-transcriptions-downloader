"""Step 6c: did Tamil long videos about the 4 May 2026 TN election result do worse when posted later?
views / channel median (same channel, videos uploaded mid-Mar to Aug 2026, all topics), by days after 4 May.
"""
import os
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 200)
allv = pd.read_csv(os.path.join(HERE, "..", "tamil_longform_all.csv"))
allv["approx_date"] = pd.to_datetime(allv["ts"], unit="s", errors="coerce")
win = allv[(allv.approx_date >= "2026-03-15") & (allv.approx_date <= "2026-08-31")]
chmed = win.groupby("handle")["views"].median().rename("ch_median")
m = pd.read_csv(os.path.join(HERE, "yt_event_matches.csv"))
d = pd.read_csv(os.path.join(HERE, "yt_dates.csv"), dtype={"upload_date": str})
d = d[d.upload_date.str.len() == 8]
d["upload"] = pd.to_datetime(d.upload_date, format="%Y%m%d")
rows = []
for ev, date in [("TN election", "2026-05-04"), ("Bharathiraja", "2026-06-10")]:
    x = m[m.event.str.startswith(ev)].drop_duplicates("id").merge(d[["id", "upload"]], on="id").join(chmed, on="handle")
    x["lag"] = (x.upload - pd.Timestamp(date)).dt.days
    x["ratio"] = x.views / x.ch_median
    x["event"] = ev
    rows.append(x)
x = pd.concat(rows)
x.to_csv(os.path.join(HERE, "yt_lag_videos.csv"), index=False, encoding="utf-8")
t = x[x.event == "TN election"].copy()
t["bucket"] = pd.cut(t.lag, [-60, -1, 3, 7, 14, 30, 60, 200],
                     labels=["before result", "0-3 days", "4-7 days", "8-14 days", "15-30 days", "31-60 days", "61+ days"])
out = t.groupby("bucket", observed=True).agg(n=("id", "size"), channels=("handle", "nunique"),
                                             median_ratio=("ratio", "median"), mean_log2=("ratio", lambda s: np.log2(s).mean()),
                                             share_above_ch_median=("ratio", lambda s: (s > 1).mean()))
out.round(2).to_csv(os.path.join(HERE, "yt_lag_tn_election.csv"), encoding="utf-8")
print("TN election 2026 (result 4 May): Tamil long videos, views / own-channel median, by upload lag")
print(out.round(2).to_string())
v = t[t.handle == "varun_vlogs"]
print("\nwithin one channel (varun_vlogs), n=", len(v))
print(v.groupby("bucket", observed=True).agg(n=("id", "size"), median_ratio=("ratio", "median")).round(2).to_string())
from scipy.stats import spearmanr
tt = t[t.lag >= 0]
print("\nSpearman lag vs ratio (videos after result):", spearmanr(tt.lag, tt.ratio))
print(x[x.event == "Bharathiraja"][["handle", "title", "upload", "lag", "views", "ratio"]].to_string())

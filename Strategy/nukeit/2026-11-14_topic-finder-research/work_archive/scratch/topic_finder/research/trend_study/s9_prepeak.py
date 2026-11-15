"""Step 9: how much interest exists BEFORE the peak (the window for scheduled pegs), by type.
Ratio of views on days -7, -3, -1 to the peak, and the share of the -7..+14 total that comes before the peak day.
"""
import os, json, hashlib, datetime as dt
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 200)
ev = pd.read_csv(os.path.join(HERE, "events_final.csv"))
ev = ev[ev.project == "en.wikipedia"]
def key(p, a): return f"{p}__{hashlib.md5(a.encode('utf-8')).hexdigest()}"
rows = []
for _, r in ev.iterrows():
    j = json.load(open(os.path.join(HERE, "series", key(r.project, r.article) + ".json"), encoding="utf-8"))
    s = pd.Series({pd.Timestamp(dt.datetime.strptime(k, "%Y%m%d")): v for k, v in j["views"].items()}, dtype=float)
    s = s.reindex(pd.date_range(s.index.min(), s.index.max())).fillna(0)
    pk = pd.Timestamp(r.peak_date)
    g = lambda d: s.get(pk + pd.Timedelta(days=d), np.nan)
    win = s[(s.index >= pk - pd.Timedelta(days=7)) & (s.index <= pk + pd.Timedelta(days=14))] - r.baseline
    win = win.clip(lower=0)
    pre = win[win.index < pk].sum(); tot = win.sum()
    rows.append({"article": r.article, "type": r.type, "m7": g(-7) / r.peak, "m3": g(-3) / r.peak, "m1": g(-1) / r.peak,
                 "pre_share_of_excess": pre / tot if tot > 0 else np.nan,
                 "post_share_d1_d14": win[win.index > pk].sum() / tot if tot > 0 else np.nan})
d = pd.DataFrame(rows)
t = d.groupby("type").agg(n=("article", "size"), m7=("m7", "median"), m3=("m3", "median"), m1=("m1", "median"),
                          pre_share=("pre_share_of_excess", "median"), post_share=("post_share_d1_d14", "median"))
t.loc["ALL"] = [len(d), d.m7.median(), d.m3.median(), d.m1.median(), d.pre_share_of_excess.median(), d.post_share_d1_d14.median()]
t.round(3).to_csv(os.path.join(HERE, "prepeak_by_type.csv"), encoding="utf-8")
print("Views before the peak as share of peak; share of extra (above-baseline) views from day -7 to +14 that come before / after the peak day")
print(t.round(3).to_string())

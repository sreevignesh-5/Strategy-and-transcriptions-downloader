"""Step 4b: per-event persistence metrics from the daily series.
Usage: python s4b_metrics.py sample_events.csv event_metrics.csv [center_col]
Definitions (all on daily user pageviews of the article, all countries):
  peak       = max views within +-3 days of the India-list peak date (centre)
  baseline   = median views on days peak-30 .. peak-8 (floor 1); new_article if >=50% of those days are 0/missing
  r7,r14,r21 = mean(views on d-1,d,d+1) / peak, for d = 7, 14, 21 (3-day mean smooths weekday noise)
  r7_raw...  = single-day views / peak
  e7,e14     = excess ratio (v - baseline)/(peak - baseline)
  rise_days  = days from onset to peak; onset = start of the last unbroken run before the peak of days whose
               excess >= 10% of the peak excess
  pre7_share = sum of excess on days -7..-1 divided by peak excess (build-up before the peak)
  half_life  = first day after peak with views <= 50% of peak (raw)
  hl_excess  = first day after peak with excess <= 50% of peak excess
  above2x_14 = mean(views d13..d15) >= 2 x baseline (NaN for new articles)
  alive10_14 = r14 >= 0.10
  F_peak     = peak / total views on days -7..+30 (Crane-Sornette style peak share)
"""
import os, sys, json, glob, hashlib, datetime as dt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SER = os.path.join(HERE, "series")
LAST = dt.date(2026, 11, 13)

def key(project, article):
    return f"{project}__{hashlib.md5(article.encode('utf-8')).hexdigest()}"

def metrics(views, center):
    days = pd.date_range(center - dt.timedelta(days=35), min(center + dt.timedelta(days=35), LAST))
    v = pd.Series({pd.Timestamp(k): val for k, val in views.items()}, dtype=float)
    present = v.reindex(days)
    s = present.fillna(0.0)
    win = s[(s.index >= pd.Timestamp(center - dt.timedelta(days=3))) & (s.index <= pd.Timestamp(center + dt.timedelta(days=3)))]
    if win.max() <= 0:
        return None
    pk_day = win.idxmax(); peak = win.max()
    off = lambda d: pk_day + pd.Timedelta(days=d)
    base_days = s[(s.index >= off(-30)) & (s.index <= off(-8))]
    base_present = present[(present.index >= off(-30)) & (present.index <= off(-8))]
    new_article = (base_present.isna() | (base_present == 0)).mean() >= 0.5
    baseline = max(float(base_days.median()), 1.0)
    exc_pk = peak - baseline
    out = {"peak_date": pk_day.date(), "peak": peak, "baseline": baseline, "peak_mult": peak / baseline,
           "new_article": bool(new_article)}
    def at(d, smooth=True):
        if off(d + (1 if smooth else 0)) > pd.Timestamp(LAST):
            return np.nan
        if smooth:
            return float(s[(s.index >= off(d - 1)) & (s.index <= off(d + 1))].mean())
        return float(s.get(off(d), np.nan))
    for d in (3, 7, 14, 21, 28):
        val = at(d)
        out[f"r{d}"] = val / peak if val == val else np.nan
        out[f"e{d}"] = (val - baseline) / exc_pk if (val == val and exc_pk > 0) else np.nan
        rv = at(d, smooth=False)
        out[f"r{d}_raw"] = rv / peak if rv == rv else np.nan
    # rise
    exc = s - baseline
    thr = 0.10 * exc_pk
    rise = 0
    d = -1
    while off(d) >= s.index[0] and exc.get(off(d), -1) >= thr:
        rise += 1; d -= 1
    out["rise_days"] = rise
    pre = exc[(exc.index >= off(-7)) & (exc.index <= off(-1))].clip(lower=0).sum()
    out["pre7_share"] = pre / exc_pk if exc_pk > 0 else np.nan
    # half-lives
    hl = np.nan; hle = np.nan
    for d in range(1, 36):
        if off(d) > pd.Timestamp(LAST) or off(d) not in s.index:
            break
        if np.isnan(hl) and s[off(d)] <= 0.5 * peak:
            hl = d
        if np.isnan(hle) and (s[off(d)] - baseline) <= 0.5 * exc_pk:
            hle = d
    out["half_life"] = hl; out["hl_excess"] = hle
    v14 = at(14)
    out["above2x_14"] = (np.nan if new_article or v14 != v14 else float(v14 >= 2 * baseline))
    v7 = at(7)
    out["above2x_7"] = (np.nan if new_article or v7 != v7 else float(v7 >= 2 * baseline))
    out["alive10_14"] = float(out["r14"] >= 0.10) if out["r14"] == out["r14"] else np.nan
    out["alive10_7"] = float(out["r7"] >= 0.10) if out["r7"] == out["r7"] else np.nan
    tot = s[(s.index >= off(-7)) & (s.index <= off(30))].sum()
    out["F_peak"] = peak / tot if tot > 0 else np.nan
    # last-7-days features as seen on the day a trend is spotted (peak day): slope of last 3 vs prior 4 days
    out["pre_d1_over_peak"] = s.get(off(-1), np.nan) / peak
    out["pre_d3_over_peak"] = s.get(off(-3), np.nan) / peak
    out["d1_over_peak"] = s.get(off(1), np.nan) / peak
    out["d2_over_peak"] = s.get(off(2), np.nan) / peak
    return out

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    col = sys.argv[3] if len(sys.argv) > 3 else "list_peak_date"
    ev = pd.read_csv(os.path.join(HERE, src))
    rows = []
    for _, r in ev.iterrows():
        fn = os.path.join(SER, key(r["project"], r["article"]) + ".json")
        if not os.path.exists(fn):
            continue
        j = json.load(open(fn, encoding="utf-8"))
        if not j.get("views"):
            continue
        m = metrics({dt.datetime.strptime(k, "%Y%m%d"): v for k, v in j["views"].items()}, pd.to_datetime(r[col]).date())
        if m is None:
            continue
        rows.append({**r.to_dict(), **m})
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(HERE, dst), index=False, encoding="utf-8")
    print(len(out), "events with metrics")

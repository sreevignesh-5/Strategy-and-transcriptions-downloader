"""Step 10: time-split check of the simple rule. Learn the lookup on Apr-Jul 2026 peaks, test on Aug-Oct 2026 peaks.
Target: interest at +14 days still >= 10% of peak (r14 >= 0.10). Rules compared:
  A) type only (share by type)
  B) day+2 share bin only
  C) points rule (the one written for the skill): see score() below
Reports Brier score, AUC, and the hit rate of 'GO' calls.
"""
import os
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score, brier_score_loss
HERE = os.path.dirname(os.path.abspath(__file__))
m = pd.read_csv(os.path.join(HERE, "events_final.csv"))
m = m[(m.project == "en.wikipedia") & m.r14.notna() & m.d2_over_peak.notna()].copy()
m["y"] = (m.r14 >= 0.10).astype(int)
m["d2bin"] = pd.cut(m.d2_over_peak, [0, .15, .30, .50, 10], labels=["<15", "15-30", "30-50", ">=50"], include_lowest=True)
m["base_big"] = m.peak_mult < 10
tr = m[pd.to_datetime(m.peak_date) < "2026-08-01"]; te = m[pd.to_datetime(m.peak_date) >= "2026-08-01"]
print("train", len(tr), "test", len(te), "| test base rate", round(te.y.mean(), 3))

def score(r):
    """Points rule for the skill (higher = more likely still wanted at +14)."""
    pts = {"FILM": 2, "BIZ": 1, "PERSON": 0, "OTHER": 0, "POLICY": -1, "SUDDEN": -1, "SCHED": -2, "RECUR": -2}.get(r.type, 0)
    d2 = r.d2_over_peak
    pts += 3 if d2 >= .5 else (1 if d2 >= .3 else (-1 if d2 >= .15 else -3))
    pts += 1 if r.rise_days >= 2 else 0
    pts += 1 if r.peak_mult < 10 else 0
    return pts

for name, col in [("A type only", "type"), ("B day+2 bin only", "d2bin")]:
    look = tr.groupby(col, observed=True).y.mean()
    p = te[col].map(look).astype(float).fillna(tr.y.mean())
    print(f"{name}: AUC {roc_auc_score(te.y, p):.3f}  Brier {brier_score_loss(te.y, p):.3f}")
m["pts"] = m.apply(score, axis=1)
tr = m[pd.to_datetime(m.peak_date) < "2026-08-01"]; te = m[pd.to_datetime(m.peak_date) >= "2026-08-01"]
print(f"C points rule: AUC train {roc_auc_score(tr.y, tr.pts):.3f}  test {roc_auc_score(te.y, te.pts):.3f}")
cal = m.groupby(pd.cut(m.pts, [-10, -3, -1, 1, 3, 10], labels=["<=-3", "-2..-1", "0..1", "2..3", ">=4"]), observed=True).agg(
    n=("y", "size"), share_r14_ge10=("y", "mean"), share_r7_ge10=("r7_ge10", "mean"), r14_med=("r14", "median"))
print("\nPoints -> observed chance (all en events)")
print(cal.round(2).to_string())
cal.round(3).to_csv(os.path.join(HERE, "points_rule_calibration.csv"), encoding="utf-8")
calte = te.groupby(pd.cut(te.pts, [-10, -3, -1, 1, 3, 10], labels=["<=-3", "-2..-1", "0..1", "2..3", ">=4"]), observed=True).agg(
    n=("y", "size"), share_r14_ge10=("y", "mean"))
print("\nSame, test half only (Aug-Oct peaks)")
print(calte.round(2).to_string())

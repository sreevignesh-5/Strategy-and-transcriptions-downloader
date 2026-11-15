"""Step 7b: separate 'standing interest' from 'spike': excess ratios by type, and r14 by spike size (peak / baseline)."""
import os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 200)
m = pd.read_csv(os.path.join(HERE, "events_final.csv")); en = m[m.project == "en.wikipedia"].copy()
t = en.groupby("type").agg(n=("e7", "size"), e7_med=("e7", "median"), e14_med=("e14", "median"),
                           peak_mult_med=("peak_mult", "median"), r14_med=("r14", "median"))
print("Excess ratio = (views - baseline) / (peak - baseline): how much of the SPIKE is left")
print(t.round(3).to_string())
en["size"] = pd.cut(en.peak_mult, [0, 10, 50, 1e9], labels=["peak <10x baseline (big standing interest)", "10-50x", ">50x (came from nothing)"])
s = en.groupby("size", observed=True).agg(n=("r14", "size"), r7_med=("r7", "median"), r14_med=("r14", "median"),
        share_r14_ge10=("r14_ge10", "mean"), e14_med=("e14", "median"))
print("\nBy spike size")
print(s.round(3).to_string())
s.round(3).to_csv(os.path.join(HERE, "summary_by_spike_size.csv"), encoding="utf-8")
t.round(3).to_csv(os.path.join(HERE, "summary_excess_by_type.csv"), encoding="utf-8")

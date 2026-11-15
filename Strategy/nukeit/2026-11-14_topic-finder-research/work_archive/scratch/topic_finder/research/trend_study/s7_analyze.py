"""Step 7: persistence analysis. Inputs: event_metrics.csv, biz_metrics.csv, labels.csv, top_india_daily.csv,
ta_metrics.csv (optional), ta_pairs.csv (optional). Writes summary csv files and prints the tables.
"""
import os
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.metrics import roc_auc_score

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)

m = pd.read_csv(P("event_metrics.csv"))
if os.path.exists(P("biz_metrics.csv")):
    b = pd.read_csv(P("biz_metrics.csv")); b["supplement"] = "biz"
    m = pd.concat([m, b], ignore_index=True)
lab = pd.read_csv(P("labels.csv"))
m = m.merge(lab[["article", "type", "sub"]], on="article", how="left")
m["type"] = m["type"].fillna("OTHER")
m = m[m.type != "JUNK"]
valid = (m.peak_mult >= 3) | (m.new_article)
print("events with series:", len(m), "| valid spikes (peak >= 3x baseline or new article):", valid.sum())
m = m[valid].copy()
m["shape"] = np.where(m.rise_days >= 2, "built-up (rise >= 2 days)", "sudden (rise 0-1 day)")
for c in ("r7", "r14", "r21"):
    m[f"{c}_ge10"] = (m[c] >= 0.10).astype(float).where(m[c].notna())
    m[f"{c}_ge25"] = (m[c] >= 0.25).astype(float).where(m[c].notna())
m.to_csv(P("events_final.csv"), index=False, encoding="utf-8")

def q(s, p):
    s = s.dropna()
    return np.nan if len(s) == 0 else float(np.quantile(s, p))

def summarize(g):
    return pd.Series({
        "n": len(g),
        "r7_med": q(g.r7, .5), "r7_p25": q(g.r7, .25), "r7_p75": q(g.r7, .75),
        "r14_med": q(g.r14, .5), "r14_p25": q(g.r14, .25), "r14_p75": q(g.r14, .75),
        "r21_med": q(g.r21, .5),
        "share_r7_ge10": g.r7_ge10.mean(), "share_r14_ge10": g.r14_ge10.mean(), "share_r14_ge25": g.r14_ge25.mean(),
        "share_above2x_base_14": g.above2x_14.mean(), "n_2x_testable": g.above2x_14.notna().sum(),
        "half_life_med": q(g.half_life, .5), "rise_days_med": q(g.rise_days, .5),
    })

en = m[m.project == "en.wikipedia"]
t_type = en.groupby("type").apply(summarize, include_groups=False).sort_values("r14_med", ascending=False)
t_all = summarize(en).to_frame("ALL en").T
t_type = pd.concat([t_type, t_all])
t_type.round(3).to_csv(P("summary_by_type_en.csv"), encoding="utf-8")
print("\n=== en.wikipedia: persistence by type (ratios are views / peak; 3-day mean around the day) ===")
print(t_type.round(3).to_string())

t_shape = en.groupby("shape").apply(summarize, include_groups=False)
t_shape.round(3).to_csv(P("summary_by_shape_en.csv"), encoding="utf-8")
print("\n=== en: by shape (Crane-Sornette style: build-up before peak vs sudden) ===")
print(t_shape.round(3).to_string())

t_ts = en.groupby(["type", "shape"]).apply(summarize, include_groups=False)[["n", "r7_med", "r14_med", "share_r14_ge10"]]
print("\n=== en: type x shape ===")
print(t_ts.round(3).to_string())

sub = en.groupby("sub").apply(summarize, include_groups=False)[["n", "r7_med", "r14_med", "share_r7_ge10", "share_r14_ge10"]]
sub = sub[sub.n >= 4].sort_values("r14_med", ascending=False)
sub.round(3).to_csv(P("summary_by_subtype_en.csv"), encoding="utf-8")
print("\n=== en: by sub-type (n >= 4) ===")
print(sub.round(3).to_string())

# early signal: what you can see 1-3 days after the peak
print("\n=== Early signal: views on day +2 as share of peak -> later persistence (en, all types) ===")
en2 = en.dropna(subset=["d2_over_peak", "r14"]).copy()
en2["d2_bin"] = pd.cut(en2.d2_over_peak, [0, .15, .30, .50, 10], labels=["<15%", "15-30%", "30-50%", ">=50%"], include_lowest=True)
es = en2.groupby("d2_bin", observed=True).agg(n=("r14", "size"), r7_med=("r7", "median"), r14_med=("r14", "median"),
                                               share_r7_ge10=("r7_ge10", "mean"), share_r14_ge10=("r14_ge10", "mean"),
                                               share_r14_ge25=("r14_ge25", "mean"))
es.round(3).to_csv(P("early_signal_d2.csv"), encoding="utf-8")
print(es.round(3).to_string())
en2["r3_bin"] = pd.cut(en2.r3, [0, .15, .30, .50, 10], labels=["<15%", "15-30%", "30-50%", ">=50%"], include_lowest=True)
es3 = en2.groupby("r3_bin", observed=True).agg(n=("r14", "size"), r14_med=("r14", "median"), r21_med=("r21", "median"),
                                                share_r14_ge10=("r14_ge10", "mean"), share_r21_ge10=("r21_ge10", "mean"))
es3.round(3).to_csv(P("early_signal_r3.csv"), encoding="utf-8")
print("\n=== Early signal: 3-day mean at day +3 as share of peak ===")
print(es3.round(3).to_string())

# correlation like Szabo-Huberman: log early vs log later
ok = en2[(en2.d2_over_peak > 0) & (en2.r14 > 0)]
print("\nPearson r, log(day+2 share) vs log(r14):", round(np.corrcoef(np.log(ok.d2_over_peak), np.log(ok.r14))[0, 1], 3), "n=", len(ok))
ok3 = en2[(en2.r3 > 0) & (en2.r14 > 0)]
print("Pearson r, log(r3) vs log(r14):", round(np.corrcoef(np.log(ok3.r3), np.log(ok3.r14))[0, 1], 3))

# logistic model: P(r14 >= 10% of peak) from type + shape + day+2 share
X = pd.get_dummies(en2[["type"]], drop_first=False).astype(float)
X["log_d2"] = np.log(en2.d2_over_peak.clip(lower=1e-3))
X["rise_ge2"] = (en2.rise_days >= 2).astype(float)
y = en2.r14_ge10.astype(int)
if y.nunique() == 2 and len(y) > 40:
    cv = StratifiedKFold(5, shuffle=True, random_state=1)
    for name, cols in [("type only", [c for c in X.columns if c.startswith("type_")]),
                       ("day+2 share only", ["log_d2"]),
                       ("rise only", ["rise_ge2"]),
                       ("type + rise + day+2", list(X.columns))]:
        p = cross_val_predict(LogisticRegression(max_iter=1000, C=1.0), X[cols], y, cv=cv, method="predict_proba")[:, 1]
        print(f"5-fold AUC for r14>=10% | {name}: {roc_auc_score(y, p):.3f}")
    lr = LogisticRegression(max_iter=1000, C=1.0).fit(X, y)
    print("coefficients:", dict(zip(X.columns, np.round(lr.coef_[0], 2))), "intercept", round(lr.intercept_[0], 2))

# India-only cross-check from the top list (views in India while the article stays in the list)
top = pd.read_csv(P("top_india_daily.csv"), parse_dates=["date"])
floor = top.groupby("date")["views"].min()
rows = []
for _, r in en.iterrows():
    g = top[(top.project == r.project) & (top.article == r.article)].set_index("date")["views"]
    pk = pd.Timestamp(r.list_peak_date)
    if pk not in g.index:
        continue
    v0 = g[pk]
    if v0 < 20000:
        continue
    out = {"article": r.article, "type": r.type, "IN_peak": v0, "global_r7": r.r7, "global_r14": r.r14}
    for d in (7, 14):
        day = pk + pd.Timedelta(days=d)
        if day in g.index:
            out[f"IN_r{d}"] = g[day] / v0; out[f"IN_r{d}_censored"] = False
        elif day in floor.index:
            out[f"IN_r{d}"] = floor[day] / v0; out[f"IN_r{d}_censored"] = True   # upper bound
    rows.append(out)
ind = pd.DataFrame(rows)
ind.to_csv(P("india_list_crosscheck.csv"), index=False, encoding="utf-8")
if len(ind):
    print(f"\n=== India-only cross-check (top list, India peak >= 20,000; n={len(ind)}) ===")
    print("share still in India list at +7:", round((~ind.IN_r7_censored.astype(bool)).mean(), 3),
          "| at +14:", round((~ind.IN_r14_censored.astype(bool)).mean(), 3))
    print("median India r7 (censored values are upper bounds):", round(ind.IN_r7.median(), 3), "| global r7 median:", round(ind.global_r7.median(), 3))
    print("median India r14:", round(ind.IN_r14.median(), 3), "| global r14 median:", round(ind.global_r14.median(), 3))
    print(ind.groupby("type").agg(n=("IN_r7", "size"), IN_r7=("IN_r7", "median"), gl_r7=("global_r7", "median"),
                                  IN_r14=("IN_r14", "median"), gl_r14=("global_r14", "median")).round(3).to_string())

# Tamil Wikipedia
ta = m[m.project == "ta.wikipedia"]
if len(ta):
    t_ta = ta.groupby("type").apply(summarize, include_groups=False)[["n", "r7_med", "r14_med", "share_r7_ge10", "share_r14_ge10", "half_life_med", "rise_days_med"]]
    t_ta = pd.concat([t_ta, summarize(ta).to_frame("ALL ta").T[t_ta.columns]])
    t_ta.round(3).to_csv(P("summary_by_type_ta_native.csv"), encoding="utf-8")
    print("\n=== Tamil Wikipedia spikes that entered the India list (native ta events) ===")
    print(t_ta.round(3).to_string())
if os.path.exists(P("ta_metrics.csv")):
    tp = pd.read_csv(P("ta_metrics.csv"))
    tp = tp[(tp.peak >= 30)]
    pair = tp.merge(m[m.project == "en.wikipedia"][["article", "type", "r7", "r14", "half_life", "rise_days"]],
                    left_on="en_article", right_on="article", suffixes=("_ta", "_en"))
    pair.to_csv(P("ta_en_pairs_metrics.csv"), index=False, encoding="utf-8")
    print(f"\n=== Paired: same event, Tamil vs English article (ta peak >= 30 views/day; n={len(pair)}) ===")
    print("median r7  ta vs en:", round(pair.r7_ta.median(), 3), round(pair.r7_en.median(), 3))
    print("median r14 ta vs en:", round(pair.r14_ta.median(), 3), round(pair.r14_en.median(), 3))
    print("share pairs where ta r14 > en r14:", round((pair.r14_ta > pair.r14_en).mean(), 3))
    from scipy.stats import wilcoxon
    d = (pair.r14_ta - pair.r14_en).dropna()
    if len(d) > 10:
        print("Wilcoxon signed-rank p (r14 ta vs en):", round(wilcoxon(d).pvalue, 4))
    d7 = (pair.r7_ta - pair.r7_en).dropna()
    if len(d7) > 10:
        print("Wilcoxon signed-rank p (r7 ta vs en):", round(wilcoxon(d7).pvalue, 4))
    print(pair.groupby("type").agg(n=("r14_ta", "size"), r7_ta=("r7_ta", "median"), r7_en=("r7_en", "median"),
                                   r14_ta=("r14_ta", "median"), r14_en=("r14_en", "median")).round(3).to_string())

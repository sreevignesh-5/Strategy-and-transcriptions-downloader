"""Step 1 of the model team: training table (long), Shorts table, blind labelling sample.

Outputs (under topic_finder/model/):
  data/train_table.csv      competitor + NukeIt long videos with targets, splits, keyword drivers
  data/shorts_table.csv     NukeIt standalone Shorts with a local-median target
  data/blind_key.csv        item_id -> video id, weights, strata (labellers must never open it)
  data/build_log.json       counts and diagnostics used in the data card
  blind/batch_1.csv .. batch_3.csv   blind items: item_id, format, title, title_ta

Run: python -X utf8 build_tables.py

v1.2 (audit 2, 14 Nov 2026): the NukeIt long target now excludes the video itself (median of the other 14), the
same rule as competitors. The labelling strata stay on the v1.1 values (lr_design), so the blind batches, item ids
and anchors are byte-identical to the labelled ones. Only the 15 NukeIt rows change (lr, is_flop, local_med,
n_neighbours in train_table.csv; lr and is_flop in blind_key.csv).
"""
import ast, json, math, os, re
import numpy as np
import pandas as pd

SEED = 20261114
rng = np.random.default_rng(SEED)

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.dirname(HERE)
TF = os.path.dirname(MODEL)
RES = os.path.join(TF, "research")
INP = os.path.join(TF, "inputs")
DATA = os.path.join(MODEL, "data")
BLIND = os.path.join(MODEL, "blind")
os.makedirs(DATA, exist_ok=True)
os.makedirs(BLIND, exist_ok=True)

LOG = {}
LN2 = math.log(2.0)

# ---------------------------------------------------------------- keyword drivers (reuse agent 2 regexes verbatim)
src = open(os.path.join(RES, "driver_scan.py"), encoding="utf-8").read()
tree = ast.parse(src)
KW = None
STRIP_PAT = None
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
        name = node.targets[0].id
        if name == "D":
            KW = ast.literal_eval(node.value)
        if name == "STRIP":
            STRIP_PAT = node.value.args[0].value
assert KW and STRIP_PAT and len(KW) == 15
KW_RX = {k: re.compile(p, re.I) for k, p in KW.items()}
STRIP_RX = re.compile(STRIP_PAT, re.I)
KW_COLS = ["kw_" + k for k in KW]

BUSINESS = {"BusinessTamizha", "MoneyPechu", "NanayamVikatanYT", "bosswallahtamil", "ettamil", "almosteverything",
            "finance.boosan", "Mr.tamilancasestudy", "TheLeadermindset-h4m", "MaduraiVeeranMoneyCoach",
            "thekatshow.official", "BrandHistoryTamil", "paisaastories", "biznezstoriesoffl", "ENNUVATHELLAMUYARVU",
            "epaphraa", "SharanyaTuradiOG"}

# ---------------------------------------------------------------- A. competitor long videos
raw = pd.read_csv(os.path.join(RES, "tamil_longform_all.csv"))
raw["pos_from_newest"] = raw.groupby("handle").cumcount()  # playlist order: exact upload order, 0 = newest
raw["pull_ts"] = pd.to_datetime(raw["pulled"]).astype("int64") // 10**9
raw["playlist_n"] = raw.groupby("handle")["id"].transform("size")
LOG["raw_rows"] = int(len(raw))
LOG["raw_channels"] = int(raw.handle.nunique())

# ordering check: ts must be non-increasing along the playlist
viol = 0
for h, x in raw.groupby("handle"):
    t = x.ts.values
    viol += int((np.diff(t[~np.isnan(t)]) > 0).sum())
LOG["ts_order_violations_vs_playlist"] = viol
LOG["distinct_ts_per_channel_range"] = [int(raw.groupby("handle").ts.nunique().min()),
                                        int(raw.groupby("handle").ts.nunique().max())]

comp = raw[raw.handle != "NukeIt_Official"].copy()
drops = {"nukeit_rows_handled_separately": int((raw.handle == "NukeIt_Official").sum())}
comp["age_floor_days"] = (comp.pull_ts - comp.ts) / 86400.0
m_views = comp.views.notna() & (comp.views > 0)
drops["missing_or_zero_views"] = int((~m_views).sum())
comp = comp[m_views]
m_dur = comp.dur.notna() & (comp.dur >= 240)
drops["shorter_than_240s"] = int((~m_dur).sum())
comp = comp[m_dur]
m_age = comp.age_floor_days >= 30
drops["younger_than_30_days"] = int((~m_age).sum())
comp = comp[m_age]
cnt = comp.groupby("handle").size()
small = cnt[cnt < 40]
drops["rows_in_channels_under_40"] = int(small.sum())
drops["channels_under_40"] = {k: int(v) for k, v in small.items()}
comp = comp[comp.handle.isin(cnt[cnt >= 40].index)].copy()
LOG["drops"] = drops


# age estimate: labels are "N months/years ago" floors; spread each tie bucket evenly over its span using playlist order
def est_age(x):
    x = x.sort_values("pos_from_newest")
    labels = sorted(x.age_floor_days.round(3).unique())
    out = pd.Series(index=x.index, dtype=float)
    capped = x.playlist_n.iloc[0] >= 400
    for k, a in enumerate(labels):
        grp = x[x.age_floor_days.round(3) == a]
        n = len(grp)
        if k + 1 < len(labels):
            span = labels[k + 1] - a
        else:
            step = 365.0 if a >= 360 else 30.0
            if capped and k > 0:
                prev = x[x.age_floor_days.round(3) == labels[k - 1]]
                pace = (a - labels[k - 1]) / max(len(prev), 1)
                span = min(step, n * pace)
            else:
                span = step
        j = np.arange(n)
        out.loc[grp.index] = a + (j + 0.5) / n * span
    return out


comp["age_days"] = comp.groupby("handle", group_keys=False)[["pos_from_newest", "age_floor_days", "playlist_n"]].apply(est_age)
comp["ts_approx"] = 1


def local_median(views_in_upload_order, k=20):
    v = np.asarray(views_in_upload_order, dtype=float)
    n = len(v)
    meds, nn = [], []
    for i in range(n):
        lo, hi = i - 1, i + 1
        nb = []
        while len(nb) < k and (lo >= 0 or hi < n):
            # alternate: take the nearer side first, fill from the other side at the edges
            if lo >= 0 and (len(nb) % 2 == 0 or hi >= n):
                nb.append(v[lo]); lo -= 1
            elif hi < n:
                nb.append(v[hi]); hi += 1
            else:
                nb.append(v[lo]); lo -= 1
        meds.append(float(np.median(nb)) if nb else float("nan"))
        nn.append(len(nb))
    return np.array(meds), np.array(nn)


parts = []
for h, x in comp.groupby("handle"):
    x = x.sort_values("pos_from_newest", ascending=False).copy()  # oldest first
    x["upload_rank"] = np.arange(len(x))  # 0 = oldest eligible
    med, nn = local_median(x.views.values, 20)
    x["local_med"] = med
    x["n_neighbours"] = nn
    x["chan_med"] = float(np.median(x.views.values))
    parts.append(x)
comp = pd.concat(parts)
comp["lr"] = np.log(comp.views / comp.local_med)
comp["lr_chan"] = np.log(comp.views / comp.chan_med)

# group and keyword drivers from agent 2's scan where ids match
ds = pd.read_csv(os.path.join(RES, "driver_scan_tagged.csv"))
ds = ds.drop_duplicates("id").set_index("id")
gmap = {"business_finance": "business", "general_explainer": "general"}
comp["group"] = comp.id.map(ds.group).map(gmap)
comp["group_source"] = np.where(comp.group.notna(), "driver_scan", "handle_rule")
comp.loc[comp.group.isna(), "group"] = np.where(comp.loc[comp.group.isna(), "handle"].isin(BUSINESS), "business", "general")
for k in KW:
    comp["kw_" + k] = comp.id.map(ds[k])
comp["keyword_source"] = np.where(comp["kw_" + list(KW)[0]].notna(), "driver_scan", "recomputed")


def kw_flags(title):
    t = STRIP_RX.sub(" ", title or "")
    return {"kw_" + k: int(bool(rx.search(t))) for k, rx in KW_RX.items()}


miss = comp.keyword_source == "recomputed"
for i in comp.index[miss]:
    for c, v in kw_flags(comp.at[i, "title"]).items():
        comp.at[i, c] = v
LOG["kw_recomputed_competitor_rows"] = int(miss.sum())
# agreement of our lr with agent 2's lr (log2, ts-sorted, 10+10 window, 21-day rule)
both = comp[comp.id.isin(ds.index)]
LOG["corr_lr_vs_driver_scan_lr"] = round(float(np.corrcoef(both.lr, ds.loc[both.id, "lr"].values * LN2)[0, 1]), 4)
LOG["n_overlap_driver_scan"] = int(len(both))

# ---------------------------------------------------------------- NukeIt long videos (exact dates, exact views)
nk = pd.read_csv(os.path.join(INP, "longform_exact_2026-11-11.csv"))
pull_nk = pd.Timestamp("2026-11-11").timestamp()
nk_ta = raw[raw.handle == "NukeIt_Official"].set_index("id")
nkdf = pd.DataFrame({
    "id": nk.id, "channel": "NukeIt", "handle": "NukeIt_Official", "title": nk.title_today,
    "title_ta": nk.id.map(nk_ta.title_ta), "views": nk.views.astype(float), "dur": nk.duration_s.astype(float),
    "ts": pd.to_datetime(nk.upload_date).astype("int64") // 10**9,
})
nkdf["age_days"] = (pull_nk - nkdf.ts) / 86400.0
nkdf["age_floor_days"] = nkdf.age_days
nkdf["ts_approx"] = 0
nkdf["subs"] = float(nk_ta.subs.iloc[0])
nkdf["pulled"] = "2026-11-11"
nkdf = nkdf.sort_values("ts").reset_index(drop=True)
nkdf["upload_rank"] = np.arange(len(nkdf))
nkdf["pos_from_newest"] = len(nkdf) - 1 - nkdf.upload_rank
nkdf["chan_med"] = float(np.median(nkdf.views))
# v1.2 (audit 2, low issue 1): the same rule as competitors. Each video's usual = median views of the channel's 20
# nearest uploads EXCLUDING the video itself (local_median above); with 15 long videos that is the other 14.
# v1.1 used the median of all 15 with the video included. That old value is kept as lr_design: it set the labelling
# strata (lr_q, NukeIt anchors) when the blind sample was drawn and labelled, so section C keeps using it and the
# blind batches, item ids and anchors stay exactly as labelled.
med_nk, nn_nk = local_median(nkdf.views.values, 20)
nkdf["local_med"] = med_nk
nkdf["n_neighbours"] = nn_nk
nkdf["lr"] = np.log(nkdf.views / nkdf.local_med)
nkdf["lr_design"] = np.log(nkdf.views / nkdf.chan_med)
nkdf["lr_chan"] = nkdf.lr_design
nkdf["group"] = "business"
nkdf["group_source"] = "nukeit"
for i in nkdf.index:
    for c, v in kw_flags(nkdf.at[i, "title"]).items():
        nkdf.at[i, c] = v
nkdf["keyword_source"] = "recomputed"
LOG["nukeit_long_rows"] = int(len(nkdf))
LOG["nukeit_long_median"] = float(nkdf.chan_med.iloc[0])
LOG["nukeit_long_under_30_days"] = nkdf.loc[nkdf.age_days < 30, "title"].tolist()
LOG["nukeit_target_v12"] = {
    "rule": "lr = ln(views / median of the other long videos), video excluded (v1.2); v1.1 included the video itself",
    "n_neighbours": sorted(set(int(v) for v in nn_nk)),
    "count_2x_v11_v12": [int((nkdf.lr_design >= LN2).sum()), int((nkdf.lr >= LN2).sum())],
    "count_flop_v11_v12": [int((nkdf.lr_design <= -LN2).sum()), int((nkdf.lr <= -LN2).sum())],
    "max_abs_lr_change": round(float(np.max(np.abs(nkdf.lr - nkdf.lr_design))), 4),
    "same_order": bool((nkdf.lr.rank(method="first").values == nkdf.lr_design.rank(method="first").values).all()),
    "labelling_strata": "lr_q and the 3 NukeIt long anchors still come from lr_design (frozen blind sample)"}

comp["channel_label"] = comp["channel"]
train = pd.concat([comp, nkdf], ignore_index=True, sort=False)
train["is_nukeit"] = (train.handle == "NukeIt_Official").astype(int)
train["age_lt30"] = (train.age_days < 30).astype(int)
train["is_outlier_2x"] = (train.lr >= LN2).astype(int)
train["is_flop"] = (train.lr <= -LN2).astype(int)

# splits
train["split_time"] = "train"
for h, x in train.groupby("handle"):
    n_test = int(round(0.2 * len(x)))
    newest = x.sort_values("upload_rank", ascending=False).index[:n_test]
    train.loc[newest, "split_time"] = "test"
handles = sorted(train.loc[train.is_nukeit == 0, "handle"].unique(), key=str.lower)
fold = {h: i + 1 for i, h in enumerate(handles)}
fold["NukeIt_Official"] = 0
train["fold_channel"] = train.handle.map(fold).astype(int)

cols = ["id", "channel", "handle", "title", "title_ta", "views", "dur", "ts", "age_days", "lr", "lr_chan",
        "is_outlier_2x", "is_flop", "group"] + KW_COLS + ["split_time", "fold_channel",
        "is_nukeit", "age_lt30", "age_floor_days", "ts_approx", "upload_rank", "local_med", "n_neighbours",
        "chan_med", "subs", "group_source", "keyword_source"]
train = train.sort_values(["fold_channel", "upload_rank"]).reset_index(drop=True)
for c in KW_COLS:
    train[c] = train[c].astype(int)
train[cols].to_csv(os.path.join(DATA, "train_table.csv"), index=False, encoding="utf-8")

# diagnostics for the data card
def dist(s):
    q = s.quantile([0.05, 0.25, 0.5, 0.75, 0.95]).round(3)
    return {"mean": round(float(s.mean()), 3), "sd": round(float(s.std()), 3), "p05": q.iloc[0], "p25": q.iloc[1],
            "p50": q.iloc[2], "p75": q.iloc[3], "p95": q.iloc[4]}


C = train[train.is_nukeit == 0]
LOG["competitor_rows"] = int(len(C))
LOG["competitor_channels"] = int(C.handle.nunique())
LOG["competitor_business_rows"] = int((C.group == "business").sum())
LOG["competitor_business_channels"] = int(C[C.group == "business"].handle.nunique())
LOG["lr_dist"] = dist(C.lr)
LOG["lr_chan_dist"] = dist(C.lr_chan)
LOG["outlier_rate"] = round(float(C.is_outlier_2x.mean()), 4)
LOG["flop_rate"] = round(float(C.is_flop.mean()), 4)
LOG["outlier_rate_chan"] = round(float((C.lr_chan >= LN2).mean()), 4)
LOG["flop_rate_chan"] = round(float((C.lr_chan <= -LN2).mean()), 4)
LOG["by_group"] = {g: {"n": int(len(x)), "outlier": round(float(x.is_outlier_2x.mean()), 4),
                       "flop": round(float(x.is_flop.mean()), 4), "lr_sd": round(float(x.lr.std()), 3)}
                   for g, x in C.groupby("group")}
LOG["corr_lr_lr_chan"] = round(float(np.corrcoef(C.lr, C.lr_chan)[0, 1]), 4)
C2 = C.copy()
C2["age_bucket"] = pd.cut(C2.age_days, [0, 90, 180, 365, 730, 100000], labels=["30-90", "90-180", "180-365", "365-730", "730+"])
LOG["lr_by_age_bucket"] = {str(k): {"n": int(len(x)), "mean_lr": round(float(x.lr.mean()), 3),
                                    "mean_lr_chan": round(float(x.lr_chan.mean()), 3)}
                           for k, x in C2.groupby("age_bucket", observed=True)}
C2["rank_from_newest"] = C2.groupby("handle").upload_rank.transform("max") - C2.upload_rank
LOG["lr_newest10_vs_rest"] = {"newest10_mean_lr": round(float(C2[C2.rank_from_newest < 10].lr.mean()), 3),
                              "rest_mean_lr": round(float(C2[C2.rank_from_newest >= 10].lr.mean()), 3)}
LOG["split_time_counts"] = C.split_time.value_counts().to_dict()
LOG["test_vs_train_rates"] = {s: {"outlier": round(float(x.is_outlier_2x.mean()), 4), "flop": round(float(x.is_flop.mean()), 4),
                                  "mean_lr": round(float(x.lr.mean()), 3)} for s, x in C.groupby("split_time")}
# variance share: within-channel sd of lr
LOG["channel_table"] = (C.groupby(["fold_channel", "handle", "channel", "group"])
                        .agg(n=("id", "size"), med_views=("views", "median"), outlier=("is_outlier_2x", "mean"),
                             flop=("is_flop", "mean"), lr_sd=("lr", "std"))
                        .round(3).reset_index().to_dict("records"))
LOG["nukeit_long"] = nkdf[["title", "views", "age_days", "lr"]].assign(lr=lambda d: d.lr.round(3), age_days=lambda d: d.age_days.round(0)).to_dict("records")

# ---------------------------------------------------------------- B. NukeIt Shorts
sh = pd.read_csv(os.path.join(INP, "shorts_timeline_2026-11-11.csv"))
LOG["shorts_raw"] = int(len(sh))
sh["is_promo"] = sh.promo_of_longform.notna()
LOG["shorts_promo_excluded"] = int(sh.is_promo.sum())
ta_sh = {}
try:
    dta = json.load(open(os.path.join(INP, "tamil_raw_channels", "NukeIt_Official_shorts_ta.json"), encoding="utf-8"))
    ta_sh = {e.get("id"): e.get("title") for e in (dta.get("entries") or [])}
except Exception:
    pass
st = sh[~sh.is_promo].copy()
st = st.sort_values("list_index", ascending=False).reset_index(drop=True)  # oldest first; list order is exact
st["date_dt"] = pd.to_datetime(st.date)
st["age_days"] = (pd.Timestamp("2026-11-11") - st.date_dt).dt.days.astype(float)
st["date_estimated"] = (st.date_is_exact != "yes").astype(int)
st["views_rounded"] = (st.views_exact != "yes").astype(int)
st["age_lt14"] = (st.age_days < 14).astype(int)
# baseline pool: standalone Shorts at least 14 days old (young Shorts are still climbing)
pool_idx = st.index[st.age_lt14 == 0].to_numpy()
pool_views = st.views.to_numpy(dtype=float)
meds = []
for i in range(len(st)):
    others = [j for j in pool_idx if j != i]
    others = sorted(others, key=lambda j: (abs(j - i), j))[:15]
    meds.append(float(np.median(pool_views[others])))
st["local_med"] = meds
st["lr"] = np.log(st.views / st.local_med)
st["chan_med"] = float(np.median(pool_views[pool_idx]))
st["lr_chan"] = np.log(st.views / st.chan_med)
st["is_outlier_2x"] = (st.lr >= LN2).astype(int)
st["is_flop"] = (st.lr <= -LN2).astype(int)
st["title_ta"] = st.id.map(ta_sh)
codes = pd.read_csv(os.path.join(RES, "shorts_codes.tsv"), sep="\t").set_index("idx")
for c in ["geo", "pillar", "value", "mass_object", "theme"]:
    st["agent1_" + c] = st.list_index.map(codes[c])
st["upload_rank"] = np.arange(len(st))
st["split_time"] = "train"
n_test = int(round(0.2 * len(st)))
st.loc[st.index[-n_test:], "split_time"] = "test"
shorts_cols = ["id", "title", "title_ta", "date", "date_estimated", "views", "views_rounded", "duration_s", "age_days",
               "age_lt14", "local_med", "lr", "chan_med", "lr_chan", "is_outlier_2x", "is_flop", "split_time",
               "upload_rank", "list_index", "agent1_geo", "agent1_pillar", "agent1_value", "agent1_mass_object", "agent1_theme"]
st[shorts_cols].to_csv(os.path.join(DATA, "shorts_table.csv"), index=False, encoding="utf-8")
LOG["shorts_rows"] = int(len(st))
LOG["shorts_date_estimated"] = int(st.date_estimated.sum())
LOG["shorts_lt14"] = int(st.age_lt14.sum())
LOG["shorts_lr_dist"] = dist(st.lr)
LOG["shorts_outlier_rate"] = round(float(st.is_outlier_2x.mean()), 4)
LOG["shorts_flop_rate"] = round(float(st.is_flop.mean()), 4)
LOG["shorts_chan_med"] = float(st.chan_med.iloc[0])
LOG["shorts_lr_by_estimated"] = {int(k): round(float(x.lr.mean()), 3) for k, x in st.groupby("date_estimated")}

# ---------------------------------------------------------------- C. labelling sample
N_PER_Q = 169  # 5 x 169 = 845 competitor items; 845 + 145 NukeIt = 990; minus 45 anchors = 945 = 3 x 315
C = train[train.is_nukeit == 0].copy()
cuts = C.lr.quantile([0.2, 0.4, 0.6, 0.8]).values
LOG["lr_quintile_cuts"] = [round(float(c), 4) for c in cuts]
C["lr_q"] = np.searchsorted(cuts, C.lr.values, side="right") + 1
sampled = []
alloc_log = {}
for q in range(1, 6):
    cq = C[C.lr_q == q]
    avail = cq.groupby("handle").size().to_dict()
    chans = sorted(avail, key=str.lower)
    alloc = {c: 0 for c in chans}
    remaining = N_PER_Q
    while remaining > 0:
        open_ = [c for c in chans if alloc[c] < avail[c]]
        share = remaining // len(open_)
        if share == 0:
            pick = rng.choice(open_, size=remaining, replace=False)
            for c in pick:
                alloc[c] += 1
            remaining = 0
            break
        for c in open_:
            add = min(share, avail[c] - alloc[c])
            alloc[c] += add
            remaining -= add
    for c in chans:
        cell = cq[cq.handle == c]
        k = alloc[c]
        if k == 0:
            continue
        idx = rng.choice(cell.index.to_numpy(), size=k, replace=False)
        part = C.loc[idx].copy()
        part["N_cell"] = len(cell)
        part["n_cell"] = k
        sampled.append(part)
    alloc_log[q] = {"min": int(min(alloc.values())), "max": int(max(alloc.values()))}
S = pd.concat(sampled)
S["weight"] = S.N_cell / S.n_cell
S["incl_prob"] = S.n_cell / S.N_cell
S["source"] = "competitor_long"
S["format"] = "long"
LOG["sample_alloc_per_quintile_per_channel"] = alloc_log
LOG["sample_competitor"] = int(len(S))
LOG["sample_weight_sum"] = round(float(S.weight.sum()), 1)
LOG["sample_weight_range"] = [round(float(S.weight.min()), 2), round(float(S.weight.max()), 2)]
LOG["sample_per_channel_range"] = [int(S.groupby("handle").size().min()), int(S.groupby("handle").size().max())]
LOG["sample_group_counts"] = S.group.value_counts().to_dict()
LOG["sample_outlier_rate_unweighted"] = round(float(S.is_outlier_2x.mean()), 4)
LOG["sample_outlier_rate_weighted"] = round(float(np.average(S.is_outlier_2x, weights=S.weight)), 4)
LOG["sample_flop_rate_weighted"] = round(float(np.average(S.is_flop, weights=S.weight)), 4)
LOG["sample_split_test_share"] = round(float((S.split_time == "test").mean()), 3)

NK = train[train.is_nukeit == 1].copy()
NK["lr_q"] = np.searchsorted(cuts, NK.lr_design.values, side="right") + 1  # v1.2: frozen labelling stratum
NK["N_cell"] = 1; NK["n_cell"] = 1; NK["weight"] = 1.0; NK["incl_prob"] = 1.0
NK["source"] = "nukeit_long"; NK["format"] = "long"
SH = st.copy()
scuts = SH.lr.quantile([0.2, 0.4, 0.6, 0.8]).values
SH["lr_q"] = np.searchsorted(scuts, SH.lr.values, side="right") + 1
SH["N_cell"] = 1; SH["n_cell"] = 1; SH["weight"] = 1.0; SH["incl_prob"] = 1.0
SH["source"] = "nukeit_short"; SH["format"] = "short"
SH["channel"] = "NukeIt"; SH["handle"] = "NukeIt_Official"; SH["group"] = "business"; SH["fold_channel"] = 0
SH["dur"] = SH.duration_s

keep = ["id", "source", "format", "channel", "handle", "group", "title", "title_ta", "lr", "lr_chan", "lr_q",
        "is_outlier_2x", "is_flop", "split_time", "fold_channel", "N_cell", "n_cell", "weight", "incl_prob"]
ITEMS = pd.concat([S[keep], NK[keep], SH[keep]], ignore_index=True)
assert ITEMS.id.is_unique
LOG["items_total"] = int(len(ITEMS))

# ---- blind title cleaning: remove channel names and channel self-tags
CHAN_TAGS = {
    "BigBangBogan": [r"big\s*bang\s*bogan"],
    "BusinessTamizha": [r"business\s*tamizha(\s*reveals)?", r"businesstamizha"],
    "ENNUVATHELLAMUYARVU": [r"ennuvathellam\s*uyarvu"],
    "GobinathOfficial": [r"gobinath(\s*motivational\s*speech|\s*vlogs?)?", r"கோபிநாத்"],
    "IsraelJebasinghOfficial": [r"israel\s*jebasingh(\s*ex\s*ias)?"],
    "KarkaKasadaraOfficial": [r"karka\s*kasadara"],
    "MaduraiVeeranMoneyCoach": [r"madurai\s*veeran(\s*money\s*coach)?"],
    "MoneyPechu": [r"money\s*pechu"],
    "Mr.tamilancasestudy": [r"mr\.?\s*tamilan(\s*case\s*study)?(\s*in\s*tamil)?"],
    "MrGKTamil": [r"mr\.?\s*gk(\s*tamil)?"],
    "NanayamVikatanYT": [r"na+nayam\s*vikatan"],
    "PsychologyinTamil": [r"psychology\s*in\s*tamil", r"dr\.?\s*v\.?\s*s\.?\s*jithendra"],
    "SharanyaTuradiOG": [r"sharanya\s*turadi", r"sharanya'?s?"],
    "TamilFactory.": [r"tamil\s*factory"],
    "TamilPokkisham": [r"tamil\s*pokkisham", r"pokkisham"],
    "TheLeadermindset-h4m": [r"the\s*leader\s*mindset"],
    "a2dchannel": [r"a2d\s*army", r"a2darmy", r"a2d\s*channel", r"\ba2d\b"],
    "almosteverything": [r"almost\s*everything(\s*finance|\s*tamil)?", r"ae\s*finance"],
    "biznezstoriesoffl": [r"biznez\s*stories"],
    "bosswallahtamil": [r"boss\s*wallah(\s*\(?tamil\)?)?"],
    "channel_UCNwcxhfBVDgwx9Lv3CBpu6A": [r"let'?s\s*make\s*(education|engineering)\s*simple", r"\blmes\b"],
    "epaphraa": [r"(explore\s*with\s*)?epaphra"],
    "ettamil": [r"\bet\s*tamil\b"],
    "finance.boosan": [r"finance\s*boosan"],
    "iRTamil2.0": [r"ir\s*tamil\s*2\.0", r"\bir\s*tamil\b"],
    "madangowri": [r"madan\s*gowri", r"mg\s*squad", r"\bmgs\b"],
    "paisaastories": [r"paisa+\s*stories"],
    "thekatshow.official": [r"the\s*kat\s*show"],
    "themagnetfacts": [r"the\s*magnet\s*(facts|family(\s*3\.0)?)"],
    "theneeridaivelai": [r"theneer\s*idaivelai", r"positivitea"],
    "varun_vlogs": [r"varun\s*talks"],
    "NukeIt_Official": [r"nuke\s*it"],
}
SHORT_TAGS = {"TamilFactory.": ["tf"], "TamilPokkisham": ["tp"], "almosteverything": ["ae"], "a2dchannel": ["a2d"]}
SEP = r"[|｜#\-–—:,]"


def blind_title(t, handle):
    if not isinstance(t, str) or not t.strip():
        return ""
    s = re.sub(r"@[\w.\-]+", " ", t)  # @channel handles first, so a partial strip cannot leave "@ xyz"
    for p in CHAN_TAGS.get(handle, []):
        s = re.sub(p, " ", s, flags=re.I)
    for tag in SHORT_TAGS.get(handle, []):
        s = re.sub(r"(^|" + SEP + r")\s*" + tag + r"\s*(?=$|" + SEP + ")", r"\1", s, flags=re.I)
    if handle == "madangowri":
        s = re.sub(r"🖖\S*", " ", s)
    s = re.sub(r"#(?=\s|$|[|｜])", " ", s)  # hashtag left empty after a tag was removed
    s = re.sub(r"\(\s*\)|\[\s*\]", " ", s)
    s = re.sub(r"\s*([|｜])\s*(?=[|｜]|$)", " ", s)  # empty separator segments
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^[|｜\-–—:,\s]+|[|｜\-–—:,\s]+$", "", s).strip()
    s = re.sub(r"#\s*$", "", s).strip()
    return s if s else t.strip()


ITEMS["title_blind"] = [blind_title(t, h) for t, h in zip(ITEMS.title, ITEMS.handle)]
ITEMS["title_ta_blind"] = [blind_title(t, h) for t, h in zip(ITEMS.title_ta, ITEMS.handle)]
same = ITEMS.title_ta_blind.str.strip().str.lower() == ITEMS.title_blind.str.strip().str.lower()
ITEMS.loc[same, "title_ta_blind"] = ""
LOG["titles_changed_by_blinding"] = int((ITEMS.title_blind != ITEMS.title.fillna("").str.strip()).sum())
LOG["title_ta_kept_distinct"] = int((ITEMS.title_ta_blind != "").sum())

# ---- anchors: 38 competitor long + 3 NukeIt long + 4 NukeIt Shorts = 45
anchors = []
qslots = [1, 2, 3, 4, 5] * 7 + list(rng.choice([1, 2, 3, 4, 5], size=3, replace=False))
use = {}
comp_items = ITEMS[ITEMS.source == "competitor_long"]
for q in qslots:
    cand = comp_items[(comp_items.lr_q == q) & (~comp_items.id.isin(anchors))]
    least = min(use.get(h, 0) for h in cand.handle.unique())
    ok = [h for h in cand.handle.unique() if use.get(h, 0) == least]
    h = rng.choice(sorted(ok))
    pick = rng.choice(cand[cand.handle == h].id.to_numpy())
    anchors.append(pick)
    use[h] = use.get(h, 0) + 1
nkl = ITEMS[ITEMS.source == "nukeit_long"].copy()
nkl["lr_design"] = nkl.id.map(NK.set_index("id").lr_design)  # v1.2: anchors drawn on the frozen v1.1 order
nkl = nkl.sort_values("lr_design")
thirds = np.array_split(nkl.id.to_numpy(), 3)
anchors += [rng.choice(t) for t in thirds]
nks = ITEMS[ITEMS.source == "nukeit_short"].sort_values("lr")
quarters = np.array_split(nks.id.to_numpy(), 4)
anchors += [rng.choice(t) for t in quarters]
assert len(set(anchors)) == 45
ITEMS["is_anchor"] = ITEMS.id.isin(anchors).astype(int)
A = ITEMS[ITEMS.is_anchor == 1]
LOG["anchors"] = {"n": int(len(A)), "by_source": A.source.value_counts().to_dict(),
                  "by_quintile_competitor": A[A.source == "competitor_long"].lr_q.value_counts().sort_index().to_dict(),
                  "competitor_channels": int(A[A.source == "competitor_long"].handle.nunique()),
                  "by_group": A.group.value_counts().to_dict()}

# ---- opaque ids
perm = rng.permutation(len(ITEMS))
ITEMS["item_id"] = ["T%04d" % (p + 1) for p in perm]

# ---- batches: stratified deal of non-anchors, then shuffle with anchors
NA = ITEMS[ITEMS.is_anchor == 0].copy()
NA["r"] = rng.random(len(NA))
NA = NA.sort_values(["source", "lr_q", "handle", "r"]).reset_index(drop=True)
assert len(NA) % 3 == 0
batch = np.empty(len(NA), dtype=int)
for b0 in range(0, len(NA), 3):
    batch[b0:b0 + 3] = rng.permutation([1, 2, 3])
NA["batch"] = batch
ITEMS = ITEMS.merge(NA[["id", "batch"]], on="id", how="left")
ITEMS["batch"] = ITEMS.batch.fillna(0).astype(int)  # 0 = anchor, in all three batches
for b in (1, 2, 3):
    part = ITEMS[(ITEMS.batch == b) | (ITEMS.is_anchor == 1)].copy()
    part = part.iloc[rng.permutation(len(part))]
    out = pd.DataFrame({"item_id": part.item_id, "format": part.format, "title": part.title_blind,
                        "title_ta": part.title_ta_blind})
    out.to_csv(os.path.join(BLIND, f"batch_{b}.csv"), index=False, encoding="utf-8")
    LOG[f"batch_{b}"] = {"rows": int(len(out)), "short": int((part.format == "short").sum()),
                         "nukeit_long": int((part.source == "nukeit_long").sum()),
                         "competitor": int((part.source == "competitor_long").sum()),
                         "channels": int(part[part.source == "competitor_long"].handle.nunique()),
                         "mean_lr_q_comp": round(float(part[part.source == "competitor_long"].lr_q.mean()), 3)}

key_cols = ["item_id", "id", "source", "format", "channel", "handle", "group", "batch", "is_anchor", "lr", "lr_chan",
            "lr_q", "is_outlier_2x", "is_flop", "split_time", "fold_channel", "N_cell", "n_cell", "weight", "incl_prob",
            "title", "title_ta", "title_blind", "title_ta_blind"]
ITEMS = ITEMS.rename(columns={})
ITEMS.sort_values("item_id")[key_cols].rename(columns={"id": "video_id"}).to_csv(
    os.path.join(DATA, "blind_key.csv"), index=False, encoding="utf-8")


def _clean(o):
    if isinstance(o, dict):
        return {str(k): _clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_clean(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    return o


json.dump(_clean(LOG), open(os.path.join(DATA, "build_log.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(_clean({k: v for k, v in LOG.items() if k not in ("channel_table",)}), indent=1, ensure_ascii=False)[:9000])

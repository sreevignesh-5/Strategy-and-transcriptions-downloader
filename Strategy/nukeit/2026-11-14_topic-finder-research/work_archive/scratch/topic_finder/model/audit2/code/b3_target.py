"""Audit round 2, check 2: recompute the local-median target from the raw CSV, independently of build_tables.py.
Rule as documented: keep competitor long videos with views > 0, duration >= 240 s, age >= 30 days at pull, channels with
>= 40 such videos; order by upload (playlist order, newest first in the raw file); local median = median views of the
20 nearest uploads of the same channel, excluding the video itself (10 older + 10 newer, filled from the other side at
the edges); lr = ln(views / local median)."""
import math
import statistics
from pathlib import Path

import pandas as pd

M = Path(__file__).resolve().parents[2]
TF = M.parent
raw = pd.read_csv(TF / "research/tamil_longform_all.csv")
tt = pd.read_csv(M / "data/train_table.csv")
key = pd.read_csv(M / "data/blind_key.csv", keep_default_na=False)

raw["pos"] = raw.groupby("handle").cumcount()
raw["pull_ts"] = pd.to_datetime(raw["pulled"]).astype("int64") // 10**9
c = raw[raw.handle != "NukeIt_Official"].copy()
c = c[c.views.notna() & (c.views > 0) & c.dur.notna() & (c.dur >= 240) & ((c.pull_ts - c.ts) / 86400.0 >= 30)]
n = c.groupby("handle").size()
c = c[c.handle.isin(n[n >= 40].index)]
print("eligible rows", len(c), "channels", c.handle.nunique(), "| train_table competitor rows", int((tt.is_nukeit == 0).sum()))


def my_local_median(views_oldest_first, i, k=20):
    older = views_oldest_first[max(0, i - 10):i]          # up to 10 older
    newer = views_oldest_first[i + 1:i + 11]              # up to 10 newer
    if len(older) < 10:
        newer = views_oldest_first[i + 1:i + 1 + (k - len(older))]
    if len(newer) < 10:
        older = views_oldest_first[max(0, i - (k - len(newer))):i]
    nb = list(older) + list(newer)
    return statistics.median(nb), len(nb)


# pick 10 labelled competitor items, spread over edges and middles
items = key[key.source == "competitor_long"].sample(8, random_state=7).video_id.tolist()
# add 2 edge cases: the newest and the oldest eligible video of some channel among labelled items
tt_c = tt[tt.is_nukeit == 0]
mx = tt_c.groupby("handle").upload_rank.transform("max")
edge_new = tt_c[(tt_c.upload_rank == mx) & tt_c.id.isin(key.video_id)].id.head(1).tolist()
edge_old = tt_c[(tt_c.upload_rank == 0) & tt_c.id.isin(key.video_id)].id.head(1).tolist()
if not edge_new:
    edge_new = tt_c[tt_c.upload_rank == mx].id.head(1).tolist()
if not edge_old:
    edge_old = tt_c[tt_c.upload_rank == 0].id.head(1).tolist()
items += edge_new + edge_old
ttx = tt.set_index("id")
keyx = key.set_index("video_id")
worst = 0.0
for vid in items:
    h = c.loc[c.id == vid, "handle"].iloc[0]
    x = c[c.handle == h].sort_values("pos", ascending=False)   # oldest first
    v = x.views.tolist()
    i = x.id.tolist().index(vid)
    med, nn = my_local_median(v, i)
    my_lr = math.log(v[i] / med)
    their = ttx.loc[vid]
    k_lr = float(keyx.loc[vid, "lr"]) if vid in keyx.index else float("nan")
    worst = max(worst, abs(my_lr - their.lr))
    print(f"{h[:22]:22s} pos {i:4d}/{len(v)-1:4d} views {v[i]:>10.0f} my_med {med:>10.1f} theirs {their.local_med:>10.1f} "
          f"n {nn} my_lr {my_lr:+.4f} train_table {their.lr:+.4f} key {k_lr:+.4f} 2x {int(my_lr >= math.log(2))}/{int(their.is_outlier_2x)}")
print("largest lr difference", worst)

# whole-table check: recompute every competitor row
diffs = []
for h, x in c.groupby("handle"):
    x = x.sort_values("pos", ascending=False)
    v = x.views.tolist()
    for i, vid in enumerate(x.id):
        med, _ = my_local_median(v, i)
        diffs.append(abs(math.log(v[i] / med) - ttx.loc[vid, "lr"]))
print("all rows recomputed:", len(diffs), "max abs diff", max(diffs))

# NukeIt: target uses the median of all 15 INCLUDING the video itself
nk = tt[tt.is_nukeit == 1]
vs = nk.views.tolist()
ex = [math.log(vv / statistics.median([u for j, u in enumerate(vs) if j != i])) for i, vv in enumerate(vs)]
inc = nk.lr.tolist()
print("NukeIt: lr with self included (shipped) vs self excluded; 2x counts", sum(e >= math.log(2) for e in inc),
      sum(e >= math.log(2) for e in ex), "flop counts", sum(e <= -math.log(2) for e in inc), sum(e <= -math.log(2) for e in ex))
print("NukeIt max |lr diff| self in vs out", max(abs(a - b) for a, b in zip(inc, ex)))
# Shorts target: excludes self?
sh = pd.read_csv(M / "data/shorts_table.csv")
print("shorts rows", len(sh), "date_estimated", int(sh.date_estimated.sum()))

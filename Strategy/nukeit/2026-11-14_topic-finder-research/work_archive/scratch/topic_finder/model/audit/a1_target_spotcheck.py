"""Audit round 1: independent recomputation of the local-median target for 10 random competitor rows,
plus checks on neighbours, self-exclusion, age, and sample weights."""
import math
import numpy as np
import pandas as pd
from pathlib import Path

M = Path(__file__).resolve().parent.parent
TF = M.parent
raw = pd.read_csv(TF / "research/tamil_longform_all.csv")
tt = pd.read_csv(M / "data/train_table.csv")
key = pd.read_csv(M / "data/blind_key.csv", keep_default_na=False)

# independent rebuild: playlist order within handle is the CSV order (newest first)
raw["pos"] = raw.groupby("handle").cumcount()
raw["pull_ts"] = pd.to_datetime(raw["pulled"]).astype("int64") // 10**9
c = raw[raw.handle != "NukeIt_Official"].copy()
c = c[(c.views > 0) & c.views.notna() & c.dur.notna() & (c.dur >= 240)]
c = c[(c.pull_ts - c.ts) / 86400.0 >= 30]
n = c.groupby("handle").size()
c = c[c.handle.isin(n[n >= 40].index)]
print("rebuilt competitor rows", len(c), "train_table competitor rows", int((tt.is_nukeit == 0).sum()))

rng = np.random.default_rng(7)
ids = rng.choice(key[key.source == "competitor_long"].video_id.values, 10, replace=False)
rows = []
for vid in ids:
    r = c[c.id == vid].iloc[0]
    ch = c[c.handle == r.handle].sort_values("pos")  # newest first
    pos_list = list(ch.id)
    i = pos_list.index(vid)
    newer = ch.iloc[max(0, i - 10):i]          # up to 10 newer
    older = ch.iloc[i + 1:i + 11]              # up to 10 older
    # fill at the edges to reach 20
    need = 20 - len(newer) - len(older)
    if need > 0:
        if len(newer) < 10:
            older = ch.iloc[i + 1:i + 1 + 10 + (10 - len(newer))]
        else:
            newer = ch.iloc[max(0, i - 10 - (10 - len(older))):i]
    nb = pd.concat([newer, older])
    med = float(np.median(nb.views.values))
    lr = math.log(r.views / med)
    t = tt[tt.id == vid].iloc[0]
    k = key[key.video_id == vid].iloc[0]
    rows.append({"id": vid, "channel": r.channel, "views": r.views, "n_newer": len(newer), "n_older": len(older),
                 "self_in_nb": vid in set(nb.id), "my_med": med, "tt_med": t.local_med, "my_lr": round(lr, 4),
                 "tt_lr": round(t.lr, 4), "key_lr": round(float(k.lr), 4), "2x": int(lr >= math.log(2)),
                 "key_2x": int(k.is_outlier_2x), "flop": int(lr <= -math.log(2)), "key_flop": int(k.is_flop),
                 "age_days": round(t.age_days)})
out = pd.DataFrame(rows)
pd.set_option("display.width", 250)
print(out.to_string())
print("max abs lr diff", float((out.my_lr - out.tt_lr).abs().max()))

# whole-table check of the windowed median against our independent code, all competitor rows
bad = 0
tot = 0
for h, ch in c.groupby("handle"):
    ch = ch.sort_values("pos")
    v = ch.views.values
    ids_ = ch.id.values
    nn = len(v)
    for i in range(nn):
        newer = list(range(max(0, i - 10), i))
        older = list(range(i + 1, min(nn, i + 11)))
        if len(newer) < 10:
            older = list(range(i + 1, min(nn, i + 1 + 10 + (10 - len(newer)))))
        elif len(older) < 10:
            newer = list(range(max(0, i - 10 - (10 - len(older))), i))
        med = float(np.median(v[newer + older]))
        tot += 1
        tl = tt.loc[tt.id == ids_[i], "local_med"]
        if len(tl) and abs(float(tl.iloc[0]) - med) > 1e-6:
            bad += 1
print("all competitor rows checked", tot, "mismatched local medians", bad)

# weights
S = key[key.source == "competitor_long"].copy()
S["weight"] = S.weight.astype(float)
w = S.weight.values
print("effective n (Kish) of 845 weights:", round(w.sum() ** 2 / (w ** 2).sum(), 1))
for g in ("business", "general"):
    ww = S[S.group == g].weight.values
    print(g, "n", len(ww), "Kish n", round(ww.sum() ** 2 / (ww ** 2).sum(), 1), "max w", ww.max())
print(S.sort_values("weight", ascending=False)[["channel", "lr_q", "N_cell", "n_cell", "weight", "is_outlier_2x"]].head(8).to_string())

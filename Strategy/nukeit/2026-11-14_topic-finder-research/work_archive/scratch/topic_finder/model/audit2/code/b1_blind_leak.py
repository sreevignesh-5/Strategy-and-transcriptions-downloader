"""Audit round 2, check 1: do the blind batches or rubric carry outcome, channel, id or date information?"""
import re
import sys
from pathlib import Path

import pandas as pd

M = Path(__file__).resolve().parents[2]
TF = M.parent
key = pd.read_csv(M / "data/blind_key.csv", keep_default_na=False)
raw = pd.read_csv(TF / "research/tamil_longform_all.csv", keep_default_na=False)

# 1. rubric: any numbers that look like views, any channel names, any outcome words
rub = (M / "blind/rubric_blind.md").read_text(encoding="utf-8")
print("rubric chars", len(rub))
for pat in [r"\bviews?\b", r"\bsubscri", r"\bhit\b", r"\bflop", r"\boutlier", r"\bmedian", r"nukeit", r"\blr\b",
            r"lakh", r"\bmillion", r"\bviral", r"\bperform", r"channel"]:
    hits = [m.start() for m in re.finditer(pat, rub, re.I)]
    if hits:
        ctx = [rub[max(0, h - 60):h + 60].replace("\n", " ") for h in hits[:4]]
        print(f"  rubric /{pat}/ x{len(hits)}:", ctx)

# 2. batch columns
cols = set()
B = []
for b in (1, 2, 3):
    d = pd.read_csv(M / f"blind/batch_{b}.csv", keep_default_na=False, dtype=str)
    cols |= set(d.columns)
    d["b"] = b
    B.append(d)
B = pd.concat(B)
print("batch columns", sorted(cols), "rows", len(B), "unique items", B.item_id.nunique())

# 3. channel names, handles, ids left in blind titles
chan_names = sorted(set(raw.channel) | set(raw.handle) | {"NukeIt", "Nuke It"}, key=len, reverse=True)
ids = set(raw.id) | set(key.video_id)
txt = (B.title + " || " + B.title_ta).str.lower()
leaks = []
for nm in chan_names:
    n = nm.lower().strip()
    if len(n) < 4:
        continue
    m = txt.str.contains(re.escape(n), regex=True)
    if m.any():
        leaks.append((nm, int(m.sum()), B.title[m].head(3).tolist()))
print("channel name or handle strings left in blind titles:", len(leaks))
for l in leaks:
    print("  ", l)
idleak = [t for t in (B.title + " " + B.title_ta) if any(i in t for i in ids if len(i) == 11)]
print("video ids in titles:", len(idleak))

# 4. outcome-ish words and dates
for pat in [r"\bviews?\b", r"\b\d+\s*(k|m|lakh|million|crore)\s*views", r"subscri", r"\bviral\b", r"trending", r"\b20(1\d|2\d)\b",
            r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{1,2}\b", r"part\s*\d", r"episode|\bep\s*\d",
            r"\b1m\b|\b1 million\b|100k|1 lakh"]:
    m = txt.str.contains(pat, regex=True, flags=re.I)
    print(f"titles matching /{pat}/: {int(m.sum())}", B.title[m].head(4).tolist())

# 5. does the item order inside batches or item_id carry lr? (Spearman of item number vs lr; row order vs lr)
k = key.set_index("item_id")
from scipy import stats
for b in (1, 2, 3):
    d = pd.read_csv(M / f"blind/batch_{b}.csv", keep_default_na=False, dtype=str)
    lr = k.loc[d.item_id, "lr"].astype(float).values
    num = d.item_id.str[1:].astype(int).values
    src = k.loc[d.item_id, "source"].values
    comp = src == "competitor_long"
    print(f"batch {b}: rho(row order, lr | competitor) = {stats.spearmanr(range(comp.sum()), lr[comp])[0]:.3f}; "
          f"rho(item number, lr | competitor) = {stats.spearmanr(num[comp], lr[comp])[0]:.3f}")

# 6. same title appearing twice with different outcomes (duplicate titles)
dup = key[key.title_blind.duplicated(keep=False)]
print("duplicate blind titles in key:", len(dup))
# 7. 'short' format reveals NukeIt Shorts (all shorts are NukeIt): count
print("format counts by source:", key.groupby(["source", "format"]).size().to_dict())
# 8. NukeIt long titles: hashtags like #tamil common in NukeIt; share of '#tamil' by source
for s, x in key.groupby("source"):
    print(f"  {s}: share of blind titles with '#tamil' = {x.title_blind.str.contains('#tamil', case=False).mean():.2f}, emoji share = "
          f"{x.title_blind.str.contains('[\U0001F300-\U0001FAFF]', regex=True).mean():.2f}")

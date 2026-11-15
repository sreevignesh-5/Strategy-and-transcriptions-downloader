"""Audit: do blind batch files or the rubric carry channel names, ids, dates or views?"""
import re
import pandas as pd
from pathlib import Path

M = Path(__file__).resolve().parent.parent
key = pd.read_csv(M / "data/blind_key.csv", keep_default_na=False)
tt = pd.read_csv(M / "data/train_table.csv")
B = pd.concat([pd.read_csv(M / f"blind/batch_{b}.csv", keep_default_na=False).assign(b=b) for b in (1, 2, 3)])
print("batch columns", list(B.columns))
B = B.merge(key[["item_id", "video_id", "channel", "handle", "source"]], on="item_id")
txt = (B.title + " " + B.title_ta).str.lower()

# 1. channel names / handles present in title text
chan_hits = []
names = set()
for _, r in key.drop_duplicates("handle").iterrows():
    for s in (r.channel, r.handle):
        s2 = re.sub(r"[^a-z0-9 ]", " ", str(s).lower()).strip()
        if len(s2) >= 4:
            names.add(s2)
for nm in sorted(names):
    toks = nm.split()
    pat = r"\b" + r"\s*".join(map(re.escape, toks)) + r"\b"
    m = txt.str.contains(pat, regex=True)
    if m.any():
        chan_hits.append((nm, int(m.sum()), B.loc[m, "title"].head(3).tolist(), B.loc[m, "channel"].value_counts().to_dict()))
print("\n== channel names in blind titles")
for h in chan_hits:
    print(h)

# 2. own-channel names in own titles specifically
own = []
for _, r in B.iterrows():
    for s in (r.channel, r.handle):
        s2 = re.sub(r"[^a-z0-9]", "", str(s).lower())
        t2 = re.sub(r"[^a-z0-9]", "", (r.title + r.title_ta).lower())
        if len(s2) >= 5 and s2 in t2:
            own.append((r.item_id, r.channel, r.title[:90]))
print("\n== own channel name still inside its own blind title:", len(set(own)))
for o in sorted(set(own))[:30]:
    print(o)

# 3. video ids, view counts, upload dates
vid_hit = sum(B.title.str.contains(re.escape(v)) for v in key.video_id.head(0))  # placeholder
ids_in = [v for v in key.video_id if any(v in t for t in B.title)]
print("\n== video ids inside titles:", len(ids_in))
views_pat = r"\b\d+(\.\d+)?\s*(k|m|lakh|million|crore)?\s*views\b|பார்வை"
m = txt.str.contains(views_pat, regex=True)
print("== titles mentioning views:", int(m.sum()), B.loc[m, "title"].head(10).tolist())
yr = txt.str.extract(r"\b(20[0-3]\d)\b")[0]
print("== titles with a year:", int(yr.notna().sum()), yr.value_counts().head(10).to_dict())
subs = txt.str.contains(r"subscriber|\bsubs\b|1m family|million family", regex=True)
print("== titles mentioning subscribers:", int(subs.sum()), B.loc[subs, "title"].head(5).tolist())
nuk = txt.str.contains(r"nuke\s*it|nukeit")
print("== NukeIt mention:", int(nuk.sum()))
hashtag = txt.str.contains(r"#shorts")
print("== #shorts tags:", int(hashtag.sum()), "on formats", B.loc[hashtag, "format"].value_counts().to_dict())
# hits in titles: words like 'viral', 'trending', 'record'
part = txt.str.contains(r"\bpart\s*\d|\bep(isode)?\s*\d|\bday\s*\d", regex=True)
print("== series markers (part/episode/day N):", int(part.sum()))
# format leaks: are short titles distinguishable other than format column (fine) ; does item_id order relate to source?
key["num"] = key.item_id.str[1:].astype(int)
print("\n== item number by source (should look random):")
print(key.groupby("source").num.describe()[["mean", "min", "max"]])
print("== item number vs lr spearman:", round(key.num.corr(key.lr.astype(float), method="spearman"), 4))
# row order inside batch files vs lr
for b in (1, 2, 3):
    bb = pd.read_csv(M / f"blind/batch_{b}.csv", keep_default_na=False).merge(key[["item_id", "lr"]], on="item_id")
    bb["pos"] = range(len(bb))
    print(f"batch {b}: row position vs lr spearman", round(bb.pos.corr(bb.lr.astype(float), method="spearman"), 4))
# NukeIt titles: do blind titles equal the NukeIt titles that appear in research reports?
nk = B[B.source != "competitor_long"]
print("\nNukeIt items in batches:", nk.source.value_counts().to_dict())

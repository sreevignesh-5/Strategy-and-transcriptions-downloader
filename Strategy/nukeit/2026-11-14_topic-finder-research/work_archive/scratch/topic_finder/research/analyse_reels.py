import pandas as pd, numpy as np
B = "<scratch folder>"
r = pd.read_csv(f"{B}/repo/channels/nukeit/data/reel_labels.tsv", sep="\t")
c = pd.read_csv(f"{B}/topic_finder/research/reel_codes.tsv", sep="\t")
u = r[r.best_version == "yes"].merge(c, on="rank")
print("unique scripts", len(u), "median", u.views.median())
u = u[u.geo != "X"]
for col in ["geo", "newpillar", "value", "mass_object", "peg", "pillar_name"]:
    g = u.groupby(col)["views"].agg(["count", "median", "max"])
    g["n_50k"] = u.groupby(col)["views"].apply(lambda v: int((v >= 50000).sum()))
    print(f"\n== reels unique by {col} ==")
    print(g.sort_values("median", ascending=False).to_string())
# teaser vs not
g = u.groupby("teaser")["views"].agg(["count", "median"])
print("\nteaser", g)

# Shorts share of 100K properly
s = pd.read_csv(f"{B}/topic_finder/inputs/shorts_timeline_2026-11-11.csv")
sc = pd.read_csv(f"{B}/topic_finder/research/shorts_codes.tsv", sep="\t")
d = s.merge(sc, left_on="list_index", right_on="idx")
d = d[d.promo_of_longform.isna()]
for col in ["pillar", "geo", "value", "mass_object"]:
    g = d.groupby(col)["views"].agg(["count", "median"])
    g["n_100k"] = d.groupby(col)["views"].apply(lambda v: int((v >= 100000).sum()))
    g["pct_100k"] = (g["n_100k"] / g["count"] * 100).round(0)
    print(f"\n== Shorts standalone by {col} ==")
    print(g.sort_values("median", ascending=False).to_string())
# BIZ subtypes
hidden = [53, 83, 21, 94, 121, 146, 130, 2, 153]
origin = [54, 88, 97, 38, 13, 58, 102, 73, 70, 79, 7, 144]
for name, ids in [("hidden owner/maker/winner", hidden), ("founder/origin stories", origin)]:
    v = d[d.list_index.isin(ids)].views
    print(name, len(v), v.median(), sorted(v.tolist(), reverse=True))

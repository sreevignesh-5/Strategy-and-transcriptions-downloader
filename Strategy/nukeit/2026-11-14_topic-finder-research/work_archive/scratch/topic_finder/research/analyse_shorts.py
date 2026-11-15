import pandas as pd, numpy as np, re
B = "<work folder>"
s = pd.read_csv(f"{B}/inputs/shorts_timeline_2026-11-11.csv")
c = pd.read_csv(f"{B}/research/shorts_codes.tsv", sep="\t")
d = s.merge(c, left_on="list_index", right_on="idx")
d["date"] = pd.to_datetime(d["date"])
d["promo"] = d["promo_of_longform"].notna()
d["era"] = np.where(d["date"] < "2026-01-01", "2025", "2026")
d["recent"] = d["date"] >= "2026-09-26"
d["title_why"] = d["title"].str.strip().str.lstrip("🤯😳👀🤔 ").str.lower().str.startswith("why")
print("All Shorts:", len(d), "median", d.views.median())

def tab(df, col, label):
    g = df.groupby(col)["views"].agg(["count", "median", "mean"]).sort_values("median", ascending=False)
    g["share100k"] = df.groupby(col)["views"].apply(lambda v: (v >= 100000).mean()).round(2)
    print(f"\n== {label} by {col} ==")
    print(g.round(0).to_string())

st = d[~d.promo]
tab(st, "pillar", "STANDALONE all eras")
tab(st[st.era == "2026"], "pillar", "STANDALONE 2026")
tab(st[st.era == "2025"], "pillar", "STANDALONE 2025")
tab(st, "geo", "STANDALONE all")
tab(st[st.era == "2026"], "geo", "STANDALONE 2026")
tab(st, "value", "STANDALONE all")
tab(st[st.era == "2026"], "value", "STANDALONE 2026")
tab(st, "mass_object", "STANDALONE all")
tab(st[st.era == "2026"], "mass_object", "STANDALONE 2026")
tab(d, "promo", "ALL")
tab(d[d.era == "2026"], "promo", "2026")
# OFF subtype: policy/civic vs data vs AI
off = st[st.pillar == "OFF"].copy()
print("\nOFF standalone detail:")
print(off[["date", "views", "geo", "theme", "title"]].sort_values("views", ascending=False).to_string())
print("\nMKT standalone detail:")
print(st[st.pillar == "MKT"][["date", "views", "geo", "theme", "title"]].sort_values("views", ascending=False).to_string())
print("\nBIZ standalone detail:")
print(st[st.pillar == "BIZ"][["date", "views", "geo", "theme", "title"]].sort_values("views", ascending=False).to_string())
print("\nSYS standalone detail:")
print(st[st.pillar.isin(["SYS"])][["date", "views", "geo", "theme", "title"]].sort_values("views", ascending=False).to_string())
print("\nECON/TREND standalone detail:")
print(st[st.pillar.isin(["ECON", "TREND"])][["date", "views", "geo", "theme", "title"]].sort_values("views", ascending=False).to_string())
# promo by topic
print("\nPromo Shorts by long-form:")
print(d[d.promo].groupby("promo_of_longform")["views"].agg(["count", "median", "max"]).sort_values("max", ascending=False).to_string())
# Title why, standalone 2026
print("\n2026 standalone, title starts with Why:")
x = st[st.era == "2026"]
print(x.groupby("title_why")["views"].agg(["count", "median"]))
# Exact-only robustness
ex = st[st.date_is_exact == "yes"]
tab(ex, "pillar", "STANDALONE exact-date only")
# recent window
tab(st[st.recent], "pillar", "STANDALONE since 26 Sep 2026")
print(st[st.recent][["date", "views", "pillar", "geo", "title"]].sort_values("date").to_string())

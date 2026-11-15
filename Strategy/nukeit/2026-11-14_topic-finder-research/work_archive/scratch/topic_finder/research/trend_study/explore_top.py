import os, json, glob
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for fn in sorted(glob.glob(os.path.join(HERE, "raw_top", "*.json"))):
    d = os.path.basename(fn)[:10]
    data = json.load(open(fn, encoding="utf-8"))
    for it in data.get("items", []):
        for a in it["articles"]:
            rows.append((d, a["project"], a["article"], a["views_ceil"], a["rank"]))
df = pd.DataFrame(rows, columns=["date", "project", "article", "views", "rank"])
print(df.groupby("date").size().describe())
print(df.project.value_counts().head(15))
print(df.groupby("date")["views"].min().describe())
ta = df[df.project == "ta.wikipedia"]
print("ta rows", len(ta), ta.article.nunique())
print(ta.sort_values("views", ascending=False).head(15).to_string())

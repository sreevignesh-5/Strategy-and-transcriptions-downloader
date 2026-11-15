import os
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(HERE, "..", "tamil_longform_all.csv"))
df["date"] = pd.to_datetime(df["ts"], unit="s", errors="coerce")
print(df["date"].describe())
d26 = df[(df.date >= "2026-03-01") & (df.date <= "2026-10-15")]
print("videos Mar-Oct15 2026:", len(d26), "channels", d26.handle.nunique())
print(d26.groupby("handle").size().sort_values(ascending=False).head(30).to_string())

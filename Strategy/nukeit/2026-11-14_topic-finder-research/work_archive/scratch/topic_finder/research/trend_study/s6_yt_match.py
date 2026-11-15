"""Step 6a: find Tamil long-form videos (competitor dataset, 8,775+ videos) about dated 2026 news events.
Output: yt_event_matches.csv (event, event_date, video id, title, approx date, views, channel)
"""
import os, re
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(HERE, "..", "tamil_longform_all.csv"))
df["approx_date"] = pd.to_datetime(df["ts"], unit="s", errors="coerce")
df = df[df.approx_date >= "2026-03-15"]
df["t"] = (df["title"].fillna("") + " || " + df["title_ta"].fillna("")).str.lower()
EVENTS = {
    "TN election result / TVK win (4 May)": ("2026-05-04", r"tvk|vijay|விஜய்|தவெக|election result|தேர்தல் முடிவ|cm vijay|chief minister vijay"),
    "IPL 2026 season (final ~31 May)": ("2026-05-31", r"\bipl\b|ஐபிஎல்|csk|chennai super kings|rcb"),
    "FIFA World Cup 2026 (final 19 Jul)": ("2026-07-19", r"fifa|world cup football|உலகக் கோப்பை கால்பந்து"),
    "Gold price moves": ("", r"gold|தங்கம்"),
    "GD Naidu biopic (Sep 2026)": ("2026-09-05", r"g\.?\s?d\.?\s?naidu|ஜி\.?\s?டி\.?\s?நாயுடு"),
    "Bharathiraja death (Jun 2026)": ("2026-06-10", r"bharathiraja|பாரதிராஜா"),
    "Air India crash": ("2025-06-12", r"air india|ஏர் இந்தியா"),
    "GST / tax": ("", r"\bgst\b|ஜிஎஸ்டி|income tax|வருமான வரி"),
    "Iran / Israel / war": ("", r"iran|israel|ஈரான்|இஸ்ரேல்|war|போர்"),
    "Trump tariff": ("", r"tariff|trump|டிரம்ப்|வரி விதிப்பு"),
    "Diwali / Deepavali": ("2026-11-08", r"diwali|deepavali|தீபாவளி"),
    "Asian Games / CWG": ("", r"asian games|commonwealth"),
}
rows = []
for ev, (d, pat) in EVENTS.items():
    m = df[df.t.str.contains(pat, regex=True)]
    for _, r in m.iterrows():
        rows.append({"event": ev, "event_date": d, "id": r["id"], "handle": r["handle"], "title": r["title"],
                     "approx_date": r["approx_date"].date(), "views": r["views"], "subs": r["subs"]})
out = pd.DataFrame(rows)
out.to_csv(os.path.join(HERE, "yt_event_matches.csv"), index=False, encoding="utf-8")
print(out.groupby("event").agg(n=("id", "size"), ch=("handle", "nunique"), med_views=("views", "median")).to_string())

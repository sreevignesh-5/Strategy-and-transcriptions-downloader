"""Step 5: build the Tamil-twin list: for each sampled en.wikipedia event whose Wikidata item has a Tamil
Wikipedia article, fetch the ta article around the SAME en peak date (paired comparison).
Output: ta_pairs.csv (project=ta.wikipedia, article=<ta title>, list_peak_date=<en peak date>, en_article)
"""
import os
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
wd = pd.read_csv(os.path.join(HERE, "wikidata_facts.csv"))
m = pd.read_csv(os.path.join(HERE, "event_metrics.csv"))
m = m[m.project == "en.wikipedia"]
j = m.merge(wd[["project", "article", "tawiki"]], on=["project", "article"], how="left")
j = j[j.tawiki.notna() & (j.tawiki.astype(str).str.len() > 0)]
out = pd.DataFrame({"project": "ta.wikipedia", "article": j.tawiki.str.replace(" ", "_"),
                    "list_peak_date": j.peak_date, "en_article": j.article})
out = out.drop_duplicates("article")
if len(out) > 80:  # cap API calls (Wikimedia limit is about 8 calls a minute from this machine)
    out = out.sample(n=80, random_state=7)
out.to_csv(os.path.join(HERE, "ta_pairs.csv"), index=False, encoding="utf-8")
print(len(out), "ta twins")

"""Step 4a: pull Wikidata facts for sampled events to help labelling + find Tamil Wikipedia twins.
Output: wikidata_facts.csv (one row per sampled event)
"""
import os, json, time
import requests
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
s = requests.Session()
s.headers.update({"User-Agent": "NukeIt-topic-research/1.0 (research script)"})
ev = pd.read_csv(os.path.join(HERE, "sample_events.csv"))
SITE = {"en.wikipedia": "enwiki", "hi.wikipedia": "hiwiki", "ta.wikipedia": "tawiki", "te.wikipedia": "tewiki",
        "bn.wikipedia": "bnwiki", "mr.wikipedia": "mrwiki", "ml.wikipedia": "mlwiki", "kn.wikipedia": "knwiki"}

def claim_vals(claims, pid):
    out = []
    for c in claims.get(pid, []):
        dv = c.get("mainsnak", {}).get("datavalue", {})
        v = dv.get("value")
        if isinstance(v, dict) and "id" in v:
            out.append(v["id"])
        elif isinstance(v, dict) and "time" in v:
            out.append(v["time"][1:11])
    return out

rows = []
cache_fn = os.path.join(HERE, "wikidata_cache.json")
cache = json.load(open(cache_fn, encoding="utf-8")) if os.path.exists(cache_fn) else {}
for proj, g in ev.groupby("project"):
    site = SITE.get(proj)
    if not site:
        continue
    titles = list(g["article"])
    for i in range(0, len(titles), 40):
        batch = [t for t in titles[i:i + 40] if f"{site}|{t}" not in cache]
        if batch:
            data = None
            for attempt in range(6):
                r = s.get("https://www.wikidata.org/w/api.php", params={
                    "action": "wbgetentities", "sites": site, "titles": "|".join(t.replace("_", " ") for t in batch),
                    "props": "claims|sitelinks|descriptions|labels", "languages": "en", "format": "json"}, timeout=60)
                if r.status_code == 200:
                    data = r.json(); break
                ra = r.headers.get("retry-after")
                w = int(ra) if (ra and ra.isdigit()) else 45
                print("wikidata", r.status_code, "wait", w, flush=True)
                time.sleep(w)
            if data is None:
                continue
            ents = data.get("entities", {})
            for qid, e in ents.items():
                if qid.startswith("-"):
                    continue
                t = e.get("sitelinks", {}).get(site, {}).get("title", "").replace(" ", "_")
                cl = e.get("claims", {})
                cache[f"{site}|{t}"] = {
                    "qid": qid, "desc": e.get("descriptions", {}).get("en", {}).get("value", ""),
                    "label": e.get("labels", {}).get("en", {}).get("value", ""),
                    "P31": claim_vals(cl, "P31"), "P106": claim_vals(cl, "P106"), "P570": claim_vals(cl, "P570"),
                    "P577": claim_vals(cl, "P577"), "P585": claim_vals(cl, "P585"), "P580": claim_vals(cl, "P580"),
                    "tawiki": e.get("sitelinks", {}).get("tawiki", {}).get("title", ""),
                    "enwiki": e.get("sitelinks", {}).get("enwiki", {}).get("title", ""),
                }
            json.dump(cache, open(cache_fn, "w", encoding="utf-8"))
            time.sleep(1.0)
    for t in titles:
        f = cache.get(f"{site}|{t}", {})
        rows.append({"project": proj, "article": t, **{k: (";".join(v) if isinstance(v, list) else v) for k, v in f.items()}})
out = pd.DataFrame(rows)
out.to_csv(os.path.join(HERE, "wikidata_facts.csv"), index=False, encoding="utf-8")
print(len(out), "rows;", (out.get("qid", pd.Series()).notna()).sum(), "with qid;", (out.get("tawiki", pd.Series()).fillna("") != "").sum(), "with tawiki")

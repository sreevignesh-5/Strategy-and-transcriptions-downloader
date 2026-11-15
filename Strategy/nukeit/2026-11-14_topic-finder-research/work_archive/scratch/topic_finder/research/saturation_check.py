"""Prototype saturation check for one topic query (gentle: 2 YouTube search requests, 6 s apart).
Usage: python -X utf8 saturation_check.py "credit card tamil" ["our angle words"]
Reads YouTube search (relevance) and the 'this year' filtered search via yt-dlp flat results.
Outputs a small JSON summary: supply, demand, freshness, angle overlap. Heuristic, not a model."""
import sys, json, subprocess, time, re, statistics, urllib.parse

import os
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sat_cache.json")
def search(url_or_query, n=40):
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
    if url_or_query in cache:
        return cache[url_or_query]
    rows = _search(url_or_query, n)
    cache[url_or_query] = rows
    json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False)
    time.sleep(6)
    return rows

def _search(url_or_query, n=40):
    arg = url_or_query if url_or_query.startswith("http") else f"ytsearch{n}:{url_or_query}"
    out = subprocess.run([sys.executable, "-m", "yt_dlp", arg, "--flat-playlist", "-J", "--playlist-end", str(n)],
                         capture_output=True, text=True, encoding="utf-8", timeout=120)
    if out.returncode != 0:
        return []
    d = json.loads(out.stdout)
    keep = ("id", "title", "channel", "view_count", "duration")
    return [{k: e.get(k) for k in keep} for e in d.get("entries") or [] if e.get("duration") and e["duration"] >= 180]  # long-form only

TAMIL = re.compile(r"[஀-௿]|tamil|தமிழ்", re.I)

def words(t):
    return set(w for w in re.findall(r"[a-z஀-௿]{3,}", (t or "").lower())
               if w not in {"the", "and", "for", "you", "your", "tamil", "explained", "with", "this", "how", "what", "why"})

def summarise(q, angle=""):
    rel = search(q)
    yr = search("https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=EgIIBQ%253D%253D")
    GENERIC = {"business", "model", "tamil", "explained", "how", "why", "what", "story", "case", "study", "in", "the", "of", "and"}
    ent = [w for w in re.findall(r"\w+", q.lower()) if w not in GENERIC]
    def on_topic(r):
        t = (r.get("title") or "").lower()
        return any(e in t for e in ent)
    def block(rows):
        rows = [r for r in rows if on_topic(r)]
        ta = [r for r in rows if TAMIL.search((r.get("title") or "") + " " + (r.get("channel") or ""))]
        v = [r.get("view_count") or 0 for r in ta]
        return dict(n_longform=len(rows), n_tamil=len(ta), tamil_channels=len({r.get("channel") for r in ta}),
                    median_views_tamil=int(statistics.median(v)) if v else 0, max_views_tamil=max(v) if v else 0,
                    n_tamil_100k=sum(1 for x in v if x >= 100_000))
    a = words(angle)
    overlap = []
    for r in rel[:20]:
        w = words(r.get("title"))
        if a and w:
            overlap.append(round(len(a & w) / len(a), 2))
    res = dict(query=q, relevance=block(rel), this_year=block(yr),
               angle_overlap_max=max(overlap) if overlap else None,
               top5=[(r.get("channel"), r.get("view_count"), (r.get("title") or "")[:70]) for r in rel[:5]])
    # simple verdict rules (see report section 3)
    R, Y = res["relevance"], res["this_year"]
    if R["n_tamil"] <= 3:
        verdict = "GAP: few Tamil long videos; check English/Hindi proof of demand"
    elif Y["n_tamil"] >= 8 and Y["median_views_tamil"] < 20_000:
        verdict = "SATURATED: many fresh Tamil videos and they are not getting views"
    elif Y["n_tamil_100k"] >= 2:
        verdict = "HOT: crowded but fresh videos still pull 100K+; enter only with a clearly different angle"
    else:
        verdict = "CROWDED: proven demand, older supply; enter with a new angle or a better system story"
    res["verdict"] = verdict
    return res

if __name__ == "__main__":
    q = sys.argv[1]; angle = sys.argv[2] if len(sys.argv) > 2 else ""
    print(json.dumps(summarise(q, angle), ensure_ascii=False, indent=1))

"""Step 4 helper (Claude Code only): how much recent Tamil YouTube supply a topic already has.

For each topic it runs 2 searches: top 40 by relevance, and top 40 from 'this year'. It keeps long videos (3 minutes
or more) that are on topic (the title holds a core word of the query) and Tamil (Tamil script or 'tamil' in the title
or channel). Then it counts videos, channels, median and best views, videos over 1 lakh, and how much our angle's
words overlap the top 20 titles. The verdict follows 02 section 3.3 (OPEN GAP, SATURATED, HOT, DEAD, CROWDED).

Usage:
  python youtube_supply.py "gold jewellery bill tamil" --angle "gold fell why jewellery bill wastage" --id T1
  python youtube_supply.py --file queries.json        # [{"id": "T1", "query": "...", "angle": "...", "entity": "gold"}]
Options: --out-dir DIR, --max-requests N (default 12 a day, the 05 cap), --offline (cache only)

Polite rules (05 section 4.4; repo history item 25): YouTube Data API when YT_API_KEY is set (the key goes in a header,
never printed); else python -m yt_dlp flat search, 6 seconds or more between requests, at most 12 a day, cache 24 hours,
and a full stop at the first HTTP 429 or "confirm you're not a bot". Then the verdict is NOT CHECKED. Never run this
from the claude.ai sandbox. Python 3.11, standard library only; yt-dlp is optional and called as a separate program.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import statistics
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import tf_model as tm  # noqa: E402

PAUSE = 6.0
TAMIL = re.compile(r"[஀-௿]|tamil|thamizh|tamizh", re.I)
GENERIC = {"business", "model", "tamil", "explained", "how", "why", "what", "story", "case", "study", "in", "the", "of",
           "and", "a", "an", "is", "to", "for", "your", "you", "who", "really", "truth", "about", "video"}
STOP = {"the", "and", "for", "you", "your", "tamil", "explained", "with", "this", "how", "what", "why", "who", "are",
        "was", "its", "from", "that", "into", "than"}


def words(t):
    return set(w for w in re.findall(r"[a-z஀-௿]{3,}", (t or "").lower()) if w not in STOP)


class Budget:
    """At most N YouTube requests a day, counted across runs in the cache folder."""

    def __init__(self, cache, cap):
        self.f = Path(cache) / f"yt_budget_{tc.today_str()}.json"
        self.cap = cap
        try:
            self.used = json.loads(self.f.read_text(encoding="utf-8"))["used"]
        except Exception:
            self.used = 0

    def take(self):
        if self.used >= self.cap:
            return False
        self.used += 1
        self.f.parent.mkdir(parents=True, exist_ok=True)
        self.f.write_text(json.dumps({"used": self.used, "cap": self.cap}), encoding="utf-8")
        return True


class Searcher:
    def __init__(self, cache, budget, offline=False):
        self.cache = Path(cache) / "yt_search"
        self.cache.mkdir(parents=True, exist_ok=True)
        self.budget = budget
        self.offline = offline
        self.blocked = None
        self.last = 0.0
        self.key = os.environ.get("YT_API_KEY", "").strip()
        self.method = "data_api" if self.key else "youtube_supply"

    def _cfile(self, key):
        return self.cache / (hashlib.sha1(key.encode("utf-8")).hexdigest() + ".json")

    def search(self, query, this_year):
        key = f"{self.method}|{query}|{'year' if this_year else 'rel'}"
        cf = self._cfile(key)
        if cf.is_file():
            c = json.loads(cf.read_text(encoding="utf-8"))
            if (time.time() - c["t"]) / 3600 <= 24 or self.offline:
                return c["rows"], "cache"
        if self.offline:
            return None, "offline: no cache"
        if self.blocked:
            return None, self.blocked
        if not self.budget.take():
            return None, f"daily cap of {self.budget.cap} YouTube requests reached"
        wait = PAUSE - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        try:
            rows = self._api(query, this_year) if self.key else self._ytdlp(query, this_year)
        finally:
            self.last = time.time()
        if rows is None:
            return None, self.blocked or "search failed"
        cf.write_text(json.dumps({"t": time.time(), "rows": rows}, ensure_ascii=False), encoding="utf-8")
        return rows, "live"

    def _ytdlp(self, query, this_year):
        if not tc.ytdlp_available():
            self.blocked = "yt-dlp is not installed"
            return None
        if this_year:
            arg = ("https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(query) + "&sp=EgIIBQ%253D%253D")
        else:
            arg = f"ytsearch40:{query}"
        try:
            p = subprocess.run([sys.executable, "-m", "yt_dlp", arg, "--flat-playlist", "-J", "--playlist-end", "40"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        except subprocess.TimeoutExpired:
            self.blocked = "yt-dlp timed out after 120 s"
            return None
        if tc.looks_blocked(p.stderr):
            self.blocked = "YouTube blocked us (429 or bot check); stopped"
            return None
        if p.returncode != 0 or not p.stdout.strip().startswith("{"):
            self.blocked = "yt-dlp failed: " + (p.stderr or "")[-160:].strip()
            return None
        d = json.loads(p.stdout)
        keep = ("id", "title", "channel", "view_count", "duration")
        return [{k: e.get(k) for k in keep} for e in (d.get("entries") or [])]

    def _api(self, query, this_year):
        import urllib.request
        params = {"part": "snippet", "q": query, "type": "video", "maxResults": "40", "regionCode": "IN",
                  "relevanceLanguage": "ta", "order": "relevance"}
        if this_year:
            params["publishedAfter"] = f"{datetime.date.today().year}-01-01T00:00:00Z"
        hdr = {"X-Goog-Api-Key": self.key, "User-Agent": tc.user_agent()}
        try:
            url = "https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode(params)
            with urllib.request.urlopen(urllib.request.Request(url, headers=hdr), timeout=15) as r:
                s = json.loads(r.read().decode("utf-8"))
            ids = [i["id"]["videoId"] for i in s.get("items", []) if i.get("id", {}).get("videoId")]
            if not ids:
                return []
            url = ("https://www.googleapis.com/youtube/v3/videos?" +
                   urllib.parse.urlencode({"part": "snippet,statistics,contentDetails", "id": ",".join(ids)}))
            with urllib.request.urlopen(urllib.request.Request(url, headers=hdr), timeout=15) as r:
                v = json.loads(r.read().decode("utf-8"))
        except Exception as e:
            code = getattr(e, "code", None)
            self.blocked = f"YouTube Data API error {code or e.__class__.__name__}; stopped"
            return None
        rows = []
        for it in v.get("items", []):
            rows.append({"id": it["id"], "title": it["snippet"].get("title"), "channel": it["snippet"].get("channelTitle"),
                         "view_count": int(it.get("statistics", {}).get("viewCount", 0)),
                         "duration": _iso_seconds(it.get("contentDetails", {}).get("duration", ""))})
        return rows


def _iso_seconds(s):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m:
        return None
    d, h, mi, se = (int(x) if x else 0 for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + se


def block(rows, entities, min_s):
    rows = [r for r in rows if (r.get("duration") or 0) >= min_s]
    on = [r for r in rows if any(e in (r.get("title") or "").lower() for e in entities)] if entities else rows
    ta = [r for r in on if TAMIL.search((r.get("title") or "") + " " + (r.get("channel") or ""))]
    v = [int(r.get("view_count") or 0) for r in ta]
    return {"n_longform_on_topic": len(on), "n_tamil": len(ta), "tamil_channels": len({r.get("channel") for r in ta}),
            "median_views_tamil": int(statistics.median(v)) if v else 0, "max_views_tamil": max(v) if v else 0,
            "n_tamil_100k": sum(1 for x in v if x >= 100000)}


def check_topic(S, weights, tid, query, angle="", entity=None):
    min_s = weights["saturation"].get("long_form_min_seconds", 180)
    ents = [e.lower() for e in (entity.split(",") if entity else
                                [w for w in re.findall(r"\w+", query.lower()) if w not in GENERIC and len(w) > 2])]
    rel, how1 = S.search(query, False)
    if rel is None:
        return {"id": tid, "query": query, "verdict": "NOT CHECKED", "method": "not_checked", "why": how1}
    yr, how2 = S.search(query, True)
    if yr is None:
        return {"id": tid, "query": query, "verdict": "NOT CHECKED", "method": "not_checked", "why": how2}
    R, Y = block(rel, ents, min_s), block(yr, ents, min_s)
    a = words(angle)
    overlap = [round(len(a & words(r.get("title"))) / len(a), 2) for r in rel[:20] if a and words(r.get("title"))]
    verdict = tm.saturation_verdict(R, Y, weights)
    top = sorted([r for r in rel if TAMIL.search((r.get("title") or "") + " " + (r.get("channel") or ""))
                  and (r.get("duration") or 0) >= min_s], key=lambda r: -(r.get("view_count") or 0))[:5]
    same = weights["saturation"]["angle_overlap_same_answer"]
    mo = max(overlap) if overlap else None
    return {"id": tid, "query": query, "entities": ents, "verdict": verdict, "method": S.method,
            "numbers": {"relevance": R, "this_year": Y}, "angle_overlap_max": mo,
            "angle_same_as_others": (mo is not None and mo > same),
            "top_tamil": [{"channel": r.get("channel"), "views": r.get("view_count"), "title": (r.get("title") or "")[:90],
                           "url": "https://www.youtube.com/watch?v=" + str(r.get("id"))} for r in top],
            "checked_on": tc.today_str(), "source": f"YouTube search via {S.method}, {tc.today_str()} ({how1}, {how2})"}


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?")
    ap.add_argument("--angle", default="")
    ap.add_argument("--id", default="T?")
    ap.add_argument("--entity")
    ap.add_argument("--file")
    ap.add_argument("--out-dir")
    ap.add_argument("--max-requests", type=int, default=12)
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args(argv)
    if not a.query and not a.file:
        ap.print_help()
        return 1
    paths = tc.Paths(out_dir=a.out_dir).ensure()
    weights = tm.load_weights()
    S = Searcher(paths.cache, Budget(paths.cache, a.max_requests), offline=a.offline)
    jobs = json.loads(Path(a.file).read_text(encoding="utf-8")) if a.file else [
        {"id": a.id, "query": a.query, "angle": a.angle, "entity": a.entity}]
    out_f = paths.run_dir / "supply.json"
    prev = tc.read_json(out_f, {"checks": []})
    results = []
    for j in jobs:
        r = check_topic(S, weights, j.get("id", "T?"), j["query"], j.get("angle", ""), j.get("entity"))
        results.append(r)
        n = r.get("numbers", {})
        print(f"{r['id']}: {r['query']} -> {r['verdict']}" + (
            f" | Tamil long videos {n['relevance']['n_tamil']} (median {n['relevance']['median_views_tamil']:,}); "
            f"this year {n['this_year']['n_tamil']} (median {n['this_year']['median_views_tamil']:,}, "
            f"{n['this_year']['n_tamil_100k']} over 1 lakh); angle overlap {r['angle_overlap_max']}" if n else f" ({r['why']})"))
        if S.blocked:
            print("STOP: " + S.blocked + ". Write 'saturation not checked' for the rest, or use web search (rough).")
            break
    keep = [c for c in prev.get("checks", []) if (c["id"], c["query"]) not in {(r["id"], r["query"]) for r in results}]
    tc.write_json(out_f, {"checks": keep + results})
    print(f"wrote {out_f}; YouTube requests used today: {S.budget.used} of {S.budget.cap}")
    print("Copy each result's verdict, method and numbers into candidates.json saturation; decide angle_fresh yourself.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

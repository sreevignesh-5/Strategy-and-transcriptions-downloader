"""Step 4 helper (Claude Code only): how much recent Tamil YouTube supply a topic already has.

For each topic it runs 2 searches: top 40 by relevance, and top 40 from 'this year'. It keeps long videos (3 minutes
or more) that are on topic (the title holds an entity word: give English AND Tamil-script words, for example
--entity "tata,டாடா") and Tamil (Tamil script or 'tamil' in the title or channel), and not from a known English or
Hindi channel (YouTube shows their titles auto-translated into Tamil; ENGLISH_CHANNELS below). Then it counts videos,
channels, median and best views, videos over 1 lakh, and how much our angle's words overlap the top 20 titles. The
verdict follows 02 section 3.3 (OPEN GAP, SATURATED, HOT, DEAD, CROWDED). The top Tamil list uses the same filters.

Usage:
  python youtube_supply.py "gold jewellery bill tamil" --angle "gold fell why jewellery bill wastage" --id T1 \
                           --entity "gold,jewellery,தங்கம்,நகை"
  python youtube_supply.py --file queries.json        # [{"id": "T1", "query": "...", "angle": "...", "entity": "gold,தங்கம்"}]
  python youtube_supply.py --outlier VIDEO_ID         # outlier proof (Step 5): the video's views against the median of
                                                      # its channel's nearby uploads (2 requests from the same daily cap)
Options: --out-dir DIR, --max-requests N (default 12 a day, the 05 cap), --offline (cache only), --run-date YYYY-MM-DD
Outlier results are cached for 24 hours by video id, like the searches.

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
# JUDGMENT (review round 1, 14 Nov 2026): English or Hindi channels whose titles YouTube showed auto-translated into
# Tamil script. They are not Tamil supply. Exact channel names, lower case; add more when a check finds them.
ENGLISH_CHANNELS = {"think school", "business casual", "simplilearn", "mint", "ndtv profit", "business today", "ndtv",
                    "et now", "the economic times", "economic times", "cnbc-tv18", "moneycontrol", "zee business", "wion",
                    "firstpost", "india today", "hindustan times", "theprint", "the print", "dhruv rathee",
                    "labour law advisor", "ca rachana phadke ranade", "akshat shrivastava", "finance with sharan",
                    "warikoo", "ankur warikoo", "soch by mohak mangal", "studyiq ias", "drishti ias", "bloomberg",
                    "bloomberg television", "cnbc international", "bbc news", "the indian express", "times of india",
                    "republic world", "aaj tak", "abp news"}


def is_tamil_supply(r):
    """Tamil script or 'tamil' in the title or channel, and not a known English or Hindi channel."""
    ch = (r.get("channel") or "").strip().lower()
    if ch in ENGLISH_CHANNELS:
        return False
    return bool(TAMIL.search((r.get("title") or "") + " " + (r.get("channel") or "")))


def words(t):
    return set(w for w in re.findall(r"[a-z஀-௿]{3,}", (t or "").lower()) if w not in STOP)


class Budget:
    """At most N YouTube requests a day, counted across runs in the cache folder."""

    def __init__(self, cache, cap):
        self.f = Path(cache) / f"yt_budget_{tc.today_str()}.json"   # the real calendar day, not the run date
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
            same_kind = self.key or c.get("lang") == "en"   # yt-dlp rows from before lang=en are refetched when live
            if ((time.time() - c["t"]) / 3600 <= 24 and same_kind) or self.offline:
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
        cf.write_text(json.dumps({"t": time.time(), "lang": "en", "rows": rows}, ensure_ascii=False), encoding="utf-8")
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
            p = subprocess.run([sys.executable, "-m", "yt_dlp", arg, "--flat-playlist", "-J", "--playlist-end", "40",
                                "--extractor-args", "youtube:lang=en"],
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


def on_topic(rows, entities, min_s):
    rows = [r for r in rows if (r.get("duration") or 0) >= min_s]
    return [r for r in rows if any(e in (r.get("title") or "").lower() for e in entities)] if entities else rows


def block(rows, entities, min_s):
    on = on_topic(rows, entities, min_s)
    ta = [r for r in on if is_tamil_supply(r)]
    v = [int(r.get("view_count") or 0) for r in ta]
    return {"n_longform_on_topic": len(on), "n_tamil": len(ta), "tamil_channels": len({r.get("channel") for r in ta}),
            "median_views_tamil": int(statistics.median(v)) if v else 0, "max_views_tamil": max(v) if v else 0,
            "n_tamil_100k": sum(1 for x in v if x >= 100000)}


def check_topic(S, weights, tid, query, angle="", entity=None):
    min_s = weights["saturation"].get("long_form_min_seconds", 180)
    ents = [e.strip().lower() for e in (entity.split(",") if entity else
                                        [w for w in re.findall(r"\w+", query.lower()) if w not in GENERIC and len(w) > 2])]
    ents = [e for e in ents if e]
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
    top = sorted([r for r in on_topic(rel, ents, min_s) if is_tamil_supply(r)],
                 key=lambda r: -(r.get("view_count") or 0))[:5]
    english = sorted({r.get("channel") for r in on_topic(rel, ents, min_s) + on_topic(yr, ents, min_s)
                      if (r.get("channel") or "").strip().lower() in ENGLISH_CHANNELS and TAMIL.search(r.get("title") or "")})
    tamil_script_entity = any(TAMIL.search(e) for e in ents)
    same = weights["saturation"]["angle_overlap_same_answer"]
    mo = max(overlap) if overlap else None
    notes = []
    if english:
        notes.append("left out as English or Hindi channels shown in Tamil: " + ", ".join(english))
    if not tamil_script_entity:
        notes.append("no Tamil-script entity word was given, so Tamil-script titles may be missed (add one, e.g. டாடா)")
    return {"id": tid, "query": query, "entities": ents, "verdict": verdict, "method": S.method, "notes": notes,
            "numbers": {"relevance": R, "this_year": Y}, "angle_overlap_max": mo,
            "angle_same_as_others": (mo is not None and mo > same),
            "top_tamil": [{"channel": r.get("channel"), "views": r.get("view_count"), "title": (r.get("title") or "")[:90],
                           "url": "https://www.youtube.com/watch?v=" + str(r.get("id"))} for r in top],
            "checked_on": tc.today_str(), "source": f"YouTube search via {S.method}, {tc.today_str()} ({how1}, {how2})"}


def _median_near(views, i, k=20):
    """Median of up to k uploads nearest to position i (the video itself left out), alternating sides like
    retrain.py's local median."""
    lo, hi, nb = i - 1, i + 1, []
    while len(nb) < k and (lo >= 0 or hi < len(views)):
        if lo >= 0 and (len(nb) % 2 == 0 or hi >= len(views)):
            nb.append(views[lo])
            lo -= 1
        elif hi < len(views):
            nb.append(views[hi])
            hi += 1
        else:
            nb.append(views[lo])
            lo -= 1
    return (statistics.median(nb), len(nb)) if nb else (None, 0)


def _outlier_cache_file(S, vid):
    return S.cache.parent / "yt_outlier" / (re.sub(r"[^A-Za-z0-9_-]", "_", vid) + ".json")


def outlier_check(S, vid, run_date):
    """Step 5 outlier proof for one video: its views against the median of its channel's nearby long uploads.
    2 requests (the video, then the channel's last 60 uploads), both from the same daily cap. yt-dlp only.
    Cached for 24 hours by video id (offline: any age), like the searches."""
    cf = _outlier_cache_file(S, vid)
    if cf.is_file():
        try:
            c = json.loads(cf.read_text(encoding="utf-8"))
            if (time.time() - c["t"]) / 3600 <= 24 or S.offline:
                return _outlier_age(dict(c["result"], from_cache=True), run_date)
        except (ValueError, KeyError, TypeError):
            pass
    if S.offline or not tc.ytdlp_available():
        return {"video_id": vid, "ok": False, "why": "needs yt-dlp and the network (not offline), and no cached result"}
    out = _outlier_fetch(S, vid)
    if out.get("ok"):
        cf.parent.mkdir(parents=True, exist_ok=True)
        cf.write_text(json.dumps({"t": time.time(), "result": out}, ensure_ascii=False), encoding="utf-8")
    return _outlier_age(out, run_date)


def _outlier_age(out, run_date):
    if out.get("ok") and out.get("date"):
        age = (tc.parse_date(run_date) - tc.parse_date(out["date"])).days
        out["age_days"] = age
        out["counts"] = out["multiple"] >= tm.RULES["outlier_min_multiple"] and 0 <= age <= tm.RULES["outlier_max_age_days"]
    return out


def _outlier_fetch(S, vid):
    out = {"video_id": vid, "url": "https://www.youtube.com/watch?v=" + vid}
    for step in ("video", "channel"):
        if S.blocked:
            return dict(out, ok=False, why=S.blocked)
        if not S.budget.take():
            return dict(out, ok=False, why=f"daily cap of {S.budget.cap} YouTube requests reached")
        wait = PAUSE - (time.time() - S.last)
        if wait > 0:
            time.sleep(wait)
        if step == "video":
            args = ["--skip-download", "-J", "--no-playlist", out["url"]]
        else:
            args = ["--flat-playlist", "-J", "--playlist-end", "60", out["channel_url"].rstrip("/") + "/videos"]
        try:
            p = subprocess.run([sys.executable, "-m", "yt_dlp", *args, "--extractor-args", "youtube:lang=en"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        except subprocess.TimeoutExpired:
            S.blocked = "yt-dlp timed out after 120 s"
            continue
        finally:
            S.last = time.time()
        if tc.looks_blocked(p.stderr):
            S.blocked = "YouTube blocked us (429 or bot check); stopped"
            continue
        if p.returncode != 0 or not p.stdout.strip().startswith("{"):
            return dict(out, ok=False, why="yt-dlp failed: " + (p.stderr or "")[-160:].strip())
        d = json.loads(p.stdout)
        if step == "video":
            u = str(d.get("upload_date") or "")
            out.update(title=d.get("title"), channel=d.get("channel"), views=d.get("view_count"),
                       date=f"{u[:4]}-{u[4:6]}-{u[6:8]}" if len(u) == 8 else None,
                       channel_url=d.get("channel_url") or d.get("uploader_url"))
            if not out.get("channel_url") or not out.get("views"):
                return dict(out, ok=False, why="the video page gave no channel link or view count")
        else:
            ents = [e for e in (d.get("entries") or []) if e.get("view_count") is not None]
            ids = [e.get("id") for e in ents]
            views = [float(e["view_count"]) for e in ents]
            if vid in ids:
                med, n = _median_near(views, ids.index(vid))
                where = f"the {n} uploads nearest to it"
            else:
                med, n = (statistics.median(views), len(views)) if views else (None, 0)
                where = f"the channel's last {n} uploads (the video is older than them, so read it with care)"
            if not med:
                return dict(out, ok=False, why="no view counts in the channel list")
            out.update(ok=True, usual=int(med), n_usual=n, usual_from=where, multiple=round(out["views"] / med, 2))
    if S.blocked and not out.get("ok"):
        return dict(out, ok=False, why=S.blocked)
    out["checked_on"] = tc.today_str()
    return out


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
    ap.add_argument("--outlier", action="append", default=[], help="VIDEO_ID: outlier proof for Step 5 (2 requests each)")
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)
    if not a.query and not a.file and not a.outlier:
        ap.print_help()
        return 1
    paths = tc.Paths(date=a.run_date, out_dir=a.out_dir).ensure()
    weights = tm.load_weights()
    S = Searcher(paths.cache, Budget(paths.cache, a.max_requests), offline=a.offline)
    out_f = paths.run_dir / "supply.json"
    if a.outlier:
        prev = tc.read_json(out_f, {"checks": []})
        got = []
        for vid in a.outlier:
            r = outlier_check(S, vid.strip(), paths.date)
            got.append(r)
            if r.get("ok"):
                print(f"{vid}: {r['title'][:70]} ({r['channel']}, {r.get('date')}): {r['views']:,} views against a usual of "
                      f"{r['usual']:,} ({r['usual_from']}) = {r['multiple']:.1f}x"
                      + ("" if r.get("counts") else " (does not count: needs 2x+ and within 12 months)"))
            else:
                print(f"{vid}: not checked ({r.get('why')})")
            if S.blocked:
                print("STOP: " + S.blocked)
                break
        old = [o for o in prev.get("outliers", []) if o.get("video_id") not in {g["video_id"] for g in got}]
        prev["outliers"] = old + got
        tc.write_json(out_f, prev)
        print(f"wrote {out_f}; YouTube requests used today: {S.budget.used} of {S.budget.cap}")
        print("Copy a counting result into demand.outlier (multiple, title, channel, date) with a source for the video URL.")
        if not a.query and not a.file:
            return 0
    jobs = json.loads(Path(a.file).read_text(encoding="utf-8")) if a.file else [
        {"id": a.id, "query": a.query, "angle": a.angle, "entity": a.entity}]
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
        for nt in r.get("notes", []):
            print("    note: " + nt)
        if S.blocked:
            print("STOP: " + S.blocked + ". Write 'saturation not checked' for the rest, or use web search (rough).")
            break
    keep = [c for c in prev.get("checks", []) if (c["id"], c["query"]) not in {(r["id"], r["query"]) for r in results}]
    prev["checks"] = keep + results
    tc.write_json(out_f, prev)
    print(f"wrote {out_f}; YouTube requests used today: {S.budget.used} of {S.budget.cap}")
    print("Copy each result's verdict, method and numbers into candidates.json saturation; decide angle_fresh yourself.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

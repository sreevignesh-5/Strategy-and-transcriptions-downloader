"""Patch youtube_supply.py for review round 1: English-channel filter, Tamil-script aliases, on-topic top list,
lang=en, cache marker, --outlier, --run-date."""
from pathlib import Path

p = Path(r"<repo>/.claude/skills/nukeit-topic-finder/scripts/youtube_supply.py")
s = p.read_text(encoding="utf-8")


def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)


rep('''For each topic it runs 2 searches: top 40 by relevance, and top 40 from 'this year'. It keeps long videos (3 minutes
or more) that are on topic (the title holds a core word of the query) and Tamil (Tamil script or 'tamil' in the title
or channel). Then it counts videos, channels, median and best views, videos over 1 lakh, and how much our angle's
words overlap the top 20 titles. The verdict follows 02 section 3.3 (OPEN GAP, SATURATED, HOT, DEAD, CROWDED).

Usage:
  python youtube_supply.py "gold jewellery bill tamil" --angle "gold fell why jewellery bill wastage" --id T1
  python youtube_supply.py --file queries.json        # [{"id": "T1", "query": "...", "angle": "...", "entity": "gold"}]
Options: --out-dir DIR, --max-requests N (default 12 a day, the 05 cap), --offline (cache only)''',
    '''For each topic it runs 2 searches: top 40 by relevance, and top 40 from 'this year'. It keeps long videos (3 minutes
or more) that are on topic (the title holds an entity word: give English AND Tamil-script words, for example
--entity "tata,டாடா") and Tamil (Tamil script or 'tamil' in the title or channel), and not from a known English or
Hindi channel (YouTube shows their titles auto-translated into Tamil; ENGLISH_CHANNELS below). Then it counts videos,
channels, median and best views, videos over 1 lakh, and how much our angle's words overlap the top 20 titles. The
verdict follows 02 section 3.3 (OPEN GAP, SATURATED, HOT, DEAD, CROWDED). The top Tamil list uses the same filters.

Usage:
  python youtube_supply.py "gold jewellery bill tamil" --angle "gold fell why jewellery bill wastage" --id T1 \\
                           --entity "gold,jewellery,தங்கம்,நகை"
  python youtube_supply.py --file queries.json        # [{"id": "T1", "query": "...", "angle": "...", "entity": "gold,தங்கம்"}]
  python youtube_supply.py --outlier VIDEO_ID         # outlier proof (Step 5): the video's views against the median of
                                                      # its channel's nearby uploads (2 requests from the same daily cap)
Options: --out-dir DIR, --max-requests N (default 12 a day, the 05 cap), --offline (cache only), --run-date YYYY-MM-DD''')

rep('''STOP = {"the", "and", "for", "you", "your", "tamil", "explained", "with", "this", "how", "what", "why", "who", "are",
        "was", "its", "from", "that", "into", "than"}''',
    '''STOP = {"the", "and", "for", "you", "your", "tamil", "explained", "with", "this", "how", "what", "why", "who", "are",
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
    return bool(TAMIL.search((r.get("title") or "") + " " + (r.get("channel") or "")))''')

rep('''    def __init__(self, cache, cap):
        self.f = Path(cache) / f"yt_budget_{tc.today_str()}.json"''', '''    def __init__(self, cache, cap):
        self.f = Path(cache) / f"yt_budget_{tc.today_str()}.json"   # the real calendar day, not the run date''')

rep('''        if cf.is_file():
            c = json.loads(cf.read_text(encoding="utf-8"))
            if (time.time() - c["t"]) / 3600 <= 24 or self.offline:
                return c["rows"], "cache"''', '''        if cf.is_file():
            c = json.loads(cf.read_text(encoding="utf-8"))
            same_kind = self.key or c.get("lang") == "en"   # yt-dlp rows from before lang=en are refetched when live
            if ((time.time() - c["t"]) / 3600 <= 24 and same_kind) or self.offline:
                return c["rows"], "cache"''')
rep('''        cf.write_text(json.dumps({"t": time.time(), "rows": rows}, ensure_ascii=False), encoding="utf-8")
        return rows, "live"''', '''        cf.write_text(json.dumps({"t": time.time(), "lang": "en", "rows": rows}, ensure_ascii=False), encoding="utf-8")
        return rows, "live"''')
rep('''            p = subprocess.run([sys.executable, "-m", "yt_dlp", arg, "--flat-playlist", "-J", "--playlist-end", "40"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)''',
    '''            p = subprocess.run([sys.executable, "-m", "yt_dlp", arg, "--flat-playlist", "-J", "--playlist-end", "40",
                                "--extractor-args", "youtube:lang=en"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)''')

rep('''def block(rows, entities, min_s):
    rows = [r for r in rows if (r.get("duration") or 0) >= min_s]
    on = [r for r in rows if any(e in (r.get("title") or "").lower() for e in entities)] if entities else rows
    ta = [r for r in on if TAMIL.search((r.get("title") or "") + " " + (r.get("channel") or ""))]''',
    '''def on_topic(rows, entities, min_s):
    rows = [r for r in rows if (r.get("duration") or 0) >= min_s]
    return [r for r in rows if any(e in (r.get("title") or "").lower() for e in entities)] if entities else rows


def block(rows, entities, min_s):
    on = on_topic(rows, entities, min_s)
    ta = [r for r in on if is_tamil_supply(r)]''')
rep('''    ents = [e.lower() for e in (entity.split(",") if entity else
                                [w for w in re.findall(r"\\w+", query.lower()) if w not in GENERIC and len(w) > 2])]''',
    '''    ents = [e.strip().lower() for e in (entity.split(",") if entity else
                                        [w for w in re.findall(r"\\w+", query.lower()) if w not in GENERIC and len(w) > 2])]
    ents = [e for e in ents if e]''')
rep('''    top = sorted([r for r in rel if TAMIL.search((r.get("title") or "") + " " + (r.get("channel") or ""))
                  and (r.get("duration") or 0) >= min_s], key=lambda r: -(r.get("view_count") or 0))[:5]''',
    '''    top = sorted([r for r in on_topic(rel, ents, min_s) if is_tamil_supply(r)],
                 key=lambda r: -(r.get("view_count") or 0))[:5]
    english = sorted({r.get("channel") for r in on_topic(rel, ents, min_s) + on_topic(yr, ents, min_s)
                      if (r.get("channel") or "").strip().lower() in ENGLISH_CHANNELS and TAMIL.search(r.get("title") or "")})
    tamil_script_entity = any(TAMIL.search(e) for e in ents)''')
rep('''    return {"id": tid, "query": query, "entities": ents, "verdict": verdict, "method": S.method,''',
    '''    notes = []
    if english:
        notes.append("left out as English or Hindi channels shown in Tamil: " + ", ".join(english))
    if not tamil_script_entity:
        notes.append("no Tamil-script entity word was given, so Tamil-script titles may be missed (add one, e.g. டாடா)")
    return {"id": tid, "query": query, "entities": ents, "verdict": verdict, "method": S.method, "notes": notes,''')

a = s.index("def main(argv=None):")
s = s[:a] + '''def _median_near(views, i, k=20):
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


def outlier_check(S, vid, run_date):
    """Step 5 outlier proof for one video: its views against the median of its channel's nearby long uploads.
    2 requests (the video, then the channel's last 60 uploads), both from the same daily cap. yt-dlp only."""
    if S.offline or not tc.ytdlp_available():
        return {"video_id": vid, "ok": False, "why": "needs yt-dlp and the network (not offline)"}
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
    if out.get("ok") and out.get("date"):
        age = (tc.parse_date(run_date) - tc.parse_date(out["date"])).days
        out["age_days"] = age
        out["counts"] = out["multiple"] >= tm.RULES["outlier_min_multiple"] and 0 <= age <= tm.RULES["outlier_max_age_days"]
    out["checked_on"] = tc.today_str()
    return out


''' + s[a:]

rep('''    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args(argv)
    if not a.query and not a.file:
        ap.print_help()
        return 1
    paths = tc.Paths(out_dir=a.out_dir).ensure()
    weights = tm.load_weights()
    S = Searcher(paths.cache, Budget(paths.cache, a.max_requests), offline=a.offline)''',
    '''    ap.add_argument("--offline", action="store_true")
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
            return 0''')
rep('''    out_f = paths.run_dir / "supply.json"
    prev = tc.read_json(out_f, {"checks": []})
    results = []''', '''    prev = tc.read_json(out_f, {"checks": []})
    results = []''')
rep('''        if S.blocked:
            print("STOP: " + S.blocked + ". Write 'saturation not checked' for the rest, or use web search (rough).")
            break
    keep = [c for c in prev.get("checks", []) if (c["id"], c["query"]) not in {(r["id"], r["query"]) for r in results}]
    tc.write_json(out_f, {"checks": keep + results})''', '''        for nt in r.get("notes", []):
            print("    note: " + nt)
        if S.blocked:
            print("STOP: " + S.blocked + ". Write 'saturation not checked' for the rest, or use web search (rough).")
            break
    keep = [c for c in prev.get("checks", []) if (c["id"], c["query"]) not in {(r["id"], r["query"]) for r in results}]
    prev["checks"] = keep + results
    tc.write_json(out_f, prev)''')
p.write_text(s, encoding="utf-8")
print("patched youtube_supply.py")

"""Patch collect_comments.py for review round 1: Instagram capped plan, fresh round-robin picks, newest-sort half,
theme exclusions, --run-date."""
from pathlib import Path

p = Path(r"<repo>/.claude/skills/nukeit-topic-finder/scripts/collect_comments.py")
s = p.read_text(encoding="utf-8")


def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)


rep('''were almost all greetings). For each channel we read the newest uploads list (one request), then take the most
viewed recent videos (money or business titles only for the mixed channels).

For each video: top comments (top sort) with python -m yt_dlp; the comment language split (Tamil script, Tanglish,
English); the 25 listening themes (04 section 3); "please make a video on X" requests; and punish signals (wrong
facts, smells like an ad, easy to guess, politics). Author names are never kept.

Polite rules: at most --max-videos videos (default 12) and --max-channels channel lists a run; 5 to 7 seconds
between videos; yt-dlp's own 1 second pause between pages; a stop at the first HTTP 429 or bot check; a 7 day cache.

Usage:
  python collect_comments.py [--channels NukeIt_Official,MoneyPechu] [--max-videos 12] [--per-channel 2]
                             [--video-ids ID1,ID2] [--max-comments 100] [--out-dir DIR] [--offline]
  python collect_comments.py --instagram-plan --reels 10 --comments-per-reel 50 [--price-per-1000 USD]

Instagram Tamil comments need Apify, which is paid. This script never starts it. --instagram-plan only prints the
cost estimate and the question to ask the user (cap 0.50 USD). Without a yes, the page says Instagram was skipped.''',
    '''were almost all greetings). For each channel we read the newest uploads list (one request) and take its newest
uploads (money or business titles only for the mixed channels). The Videos tab lists newest first; when the list
carries dates, only uploads from the last 60 days count, else the most viewed. Picks go round-robin, one per channel
first, so every channel (NukeIt and Mr.Tamilan included) is read before any channel gets a second video.

For each video: half the comments by top sort and half by newest sort (fresh voices, not only old top comments),
with python -m yt_dlp; the comment language split (Tamil script, Tanglish, English); the 25 listening themes (04
section 3; stock and forex chatter is kept out of the price and ownership themes); "please make a video on X"
requests; and punish signals (wrong facts, smells like an ad, easy to guess, politics). Author names are never kept.

Polite rules: at most --max-videos videos (default 12) and --max-channels channel lists a run; 5 to 7 seconds
between videos and 3 seconds between a video's two comment reads; yt-dlp's own 1 second pause between pages; a stop
at the first HTTP 429 or bot check; a 7 day cache.

Usage:
  python collect_comments.py [--channels NukeIt_Official,MoneyPechu] [--max-videos 12] [--per-channel 2]
                             [--video-ids ID1,ID2] [--max-comments 100] [--new-share 0.5] [--out-dir DIR]
                             [--offline] [--run-date YYYY-MM-DD]
  python collect_comments.py --instagram-plan --reels 4 --comments-per-reel 50 --price-per-1000 USD

Instagram Tamil comments need Apify, which is paid. This script never starts it. --instagram-plan prints the plan
that fits the 0.50 USD cap, that plan's own cost, and the question to ask the user. Without a yes, the page says
Instagram was skipped.''')

rep('''THEME_RE = {k: re.compile(v, re.I) for k, v in THEMES.items()}''',
    '''THEME_RE = {k: re.compile(v, re.I) for k, v in THEMES.items()}
THEME_EXCLUDE = {  # step 4 test: these themes caught forex classes and a stock trade (14 Nov 2026)
    "price_rise_cost_of_living": re.compile(r"forex|trading|trader|stock|share market|sensex|nifty|crypto|bitcoin|"
                                            r"\\bclass(es)?\\b|course", re.I),
    "brand_ownership_map": re.compile(r"stock|share price|trading|trader|buy (the |this )?share|target price|nifty|"
                                      r"sensex|forex|dividend|portfolio|@ ?\\d{2,}|\u0bb5\u0bbe\u0b99\u0bcd\u0b95\u0bbf.{0,20}\u0bb5\u0bbf\u0bb1\u0bcd", re.I),
}
FRESH_DAYS = 60''')

rep('''    ents = [{"id": e.get("id"), "title": e.get("title"), "views": e.get("view_count")} for e in (json.loads(out).get("entries") or [])]''',
    '''    ents = [{"id": e.get("id"), "title": e.get("title"), "views": e.get("view_count"),
             "upload_date": e.get("upload_date"), "timestamp": e.get("timestamp")}
            for e in (json.loads(out).get("entries") or [])]''')

a = s.index('def fetch_video(vid, cache, offline, max_comments):')
b = s.index('def analyse(v, group):')
s = s[:a] + '''def _age_days(e, today):
    """Days since upload from a list entry (upload_date YYYYMMDD or timestamp), or None when the list has no date."""
    try:
        if e.get("upload_date"):
            u = str(e["upload_date"])
            return (today - datetime.date(int(u[:4]), int(u[4:6]), int(u[6:8]))).days
        if e.get("timestamp"):
            return (today - datetime.date.fromtimestamp(int(e["timestamp"]))).days
    except Exception:
        return None
    return None


def pick_from_list(ents, n, today, fresh_days=FRESH_DAYS):
    """The channel's newest uploads (the list is newest first). With dates: only the last fresh_days days, else the
    most viewed. Without dates: the newest n."""
    if not ents:
        return []
    ages = [_age_days(e, today) for e in ents]
    if any(x is not None for x in ages):
        recent = [e for e, x in zip(ents, ages) if x is not None and x <= fresh_days]
        if recent:
            return recent[:n]
        return sorted(ents, key=lambda e: -(e.get("views") or 0))[:n]
    return ents[:n]


def round_robin(per_channel_picks, cap):
    """One video per channel first, then a second each, until the cap: every channel is read before any repeats."""
    out, depth = [], max((len(v) for v in per_channel_picks), default=0)
    for i in range(depth):
        for v in per_channel_picks:
            if i < len(v):
                out.append(v[i])
    return out[:cap]


def _one_read(vid, folder, n, sort):
    code, out, err = run_ytdlp(["--skip-download", "--write-comments", "--write-info-json", "--no-write-playlist-metafiles",
                                "--sleep-requests", "1", "--extractor-args",
                                f"youtube:max_comments={n},all,0,0;comment_sort={sort}",
                                "-o", str(folder / f"%(id)s.{sort}"), "https://www.youtube.com/watch?v=" + vid], 240)
    full = folder / f"{vid}.{sort}.info.json"
    if tc.looks_blocked(err):
        return None, "BLOCKED"
    if not full.is_file():
        return None, "fetch failed: " + err[-120:].strip()
    d = json.loads(full.read_text(encoding="utf-8"))
    try:
        full.unlink()   # the full file holds author names; we keep only the slim copy
    except OSError:
        pass
    return d, "live"


def fetch_video(vid, cache, offline, max_comments, new_share=0.5):
    """Slim cached copy (no author names); 7 day cache. Half the comments by top sort, half by newest sort.
    Returns (video or None, how, blocked)."""
    folder = Path(cache) / "yt_comments"
    folder.mkdir(parents=True, exist_ok=True)
    slim = folder / f"{vid}.json"
    if slim.is_file() and ((time.time() - slim.stat().st_mtime) / 86400 <= 7 or offline):
        return json.loads(slim.read_text(encoding="utf-8")), "cache", False
    if offline:
        return None, "offline: no cache", False
    n_new = int(round(max_comments * max(0.0, min(1.0, new_share))))
    keep, seen, how, blocked = None, set(), [], False
    for sort, n in (("top", max_comments - n_new), ("new", n_new)):
        if n <= 0:
            continue
        if keep is not None:
            time.sleep(3)
        d, h = _one_read(vid, folder, n, sort)
        how.append(f"{sort} {h}")
        if h == "BLOCKED":
            blocked = True
            break
        if d is None:
            continue
        if keep is None:
            keep = {"id": d.get("id"), "title": d.get("title"), "channel": d.get("channel"),
                    "view_count": d.get("view_count"), "like_count": d.get("like_count"),
                    "comment_count": d.get("comment_count"), "upload_date": d.get("upload_date"),
                    "duration": d.get("duration"), "comments": []}
        for c in (d.get("comments") or []):
            if c.get("parent") and c.get("parent") != "root":
                continue
            key = c.get("id") or (c.get("text"), c.get("timestamp"))
            if key in seen:
                continue
            seen.add(key)
            keep["comments"].append({"text": c.get("text") or "", "likes": c.get("like_count") or 0,
                                     "by_owner": bool(c.get("author_is_uploader")), "sort": sort})
    if keep is None:
        return None, ("BLOCKED" if blocked else "; ".join(how)), blocked
    slim.write_text(json.dumps(keep, ensure_ascii=False), encoding="utf-8")
    return keep, "live (" + "; ".join(how) + ")", blocked


''' + s[b:]

rep('''    for k, rx in THEME_RE.items():
        hit = [c for c in cs if rx.search(c["text"])]''', '''    for k, rx in THEME_RE.items():
        ex = THEME_EXCLUDE.get(k)
        hit = [c for c in cs if rx.search(c["text"]) and not (ex and ex.search(c["text"]))]''')
rep('''            "n_comments_read": len(cs),''', '''            "n_comments_read": len(cs), "n_newest_sort": sum(1 for c in cs if c.get("sort") == "new"),''')

a = s.index('def instagram_plan(reels, per_reel, price):')
b = s.index('def main(argv=None):')
s = s[:a] + '''def capped_plan(reels, per_reel, price, cap=APIFY_CAP_USD):
    """The plan to ask about: the asked plan if it fits the cap, else the most reels at per_reel comments that fit.
    Returns (reels, per_reel, comments, cost_usd, cut) or None when even one reel does not fit."""
    cost = reels * per_reel * price / 1000.0
    if cost <= cap + 1e-9:
        return reels, per_reel, reels * per_reel, cost, False
    r = int((cap * 1000.0 / price) // per_reel) if price > 0 else reels
    if r < 1:
        return None
    return r, per_reel, r * per_reel, r * per_reel * price / 1000.0, True


def instagram_plan(reels, per_reel, price):
    print("Instagram Tamil comments need Apify, which is paid. Nothing has been started.")
    print(f"Asked plan: {reels} reels x {per_reel} comments = {reels * per_reel} comments. Cap: {APIFY_CAP_USD:.2f} USD.")
    if price is None:
        print("Price unknown: look up the actor's current price per 1,000 comments first (Apify actor details),")
        print("then run again with --price-per-1000 <USD>. Do not guess the price.")
        return 0
    if price <= 0:
        print("The price must be above 0 USD per 1,000 comments.")
        return 1
    print(f"Asked plan cost: {reels * per_reel * price / 1000.0:.2f} USD at {price:.2f} USD per 1,000 comments.")
    plan = capped_plan(reels, per_reel, price)
    if plan is None:
        print(f"Even 1 reel x {per_reel} comments is over the {APIFY_CAP_USD:.2f} USD cap; plan fewer comments per reel.")
        return 0
    r, n, total, cost, cut = plan
    if cut:
        print(f"Over the cap, so the plan is cut to {r} reels x {n} comments = {total} comments, about {cost:.2f} USD.")
    print(f"Ask the user: 'Instagram Tamil comments need Apify (paid). {r} reels x {n} comments, about {cost:.2f} USD "
          f"at {price:.2f} USD per 1,000. Shall we run it?'")
    print(f"Only after a clear yes: set the actor's result limit to {total} comments ({n} per reel) and, if the "
          f"connector offers it, a maximum charge of {APIFY_CAP_USD:.2f} USD. Say on the page that it ran, or that it "
          "was skipped.")
    return 0


''' + s[b:]

rep('''    ap.add_argument("--max-comments", type=int, default=100)
    ap.add_argument("--out-dir")''', '''    ap.add_argument("--max-comments", type=int, default=100)
    ap.add_argument("--new-share", type=float, default=0.5, help="share of each video's comments read by newest sort")
    ap.add_argument("--out-dir")''')
rep('''    ap.add_argument("--reels", type=int, default=10)''', '''    ap.add_argument("--reels", type=int, default=4)''')
rep('''    ap.add_argument("--price-per-1000", type=float)
    a = ap.parse_args(argv)''', '''    ap.add_argument("--price-per-1000", type=float)
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)''')
rep('''    paths = tc.Paths(out_dir=a.out_dir).ensure()
    if not a.offline''', '''    paths = tc.Paths(date=a.run_date, out_dir=a.out_dir).ensure()
    today = datetime.date.today()
    if not a.offline''')
rep('''        handles = [h.strip() for h in a.channels.split(",")] if a.channels else list(chans)
        for h in handles[:a.max_channels]:''', '''        handles = [h.strip() for h in a.channels.split(",")] if a.channels else list(chans)
        per_channel = []
        for h in handles[:a.max_channels]:''')
rep('''            ents = sorted(ents, key=lambda e: -(e.get("views") or 0))[:a.per_channel]
            picks += [(group, e["id"]) for e in ents]
            if how == "live":
                time.sleep(5 + random.random() * 2)
    picks = picks[:a.max_videos]''', '''            per_channel.append([(group, e["id"]) for e in pick_from_list(ents, a.per_channel, today)])
            if how == "live":
                time.sleep(5 + random.random() * 2)
        picks = round_robin(per_channel, a.max_videos)
    picks = picks[:a.max_videos]''')
rep('''        v, how = fetch_video(vid, paths.cache, a.offline, a.max_comments)
        status.append(f"video {vid}: {how}")
        if how == "BLOCKED":
            stop = f"YouTube blocked comments at video {vid}"
            break
        if v:
            videos.append(analyse(v, group))
        if how == "live" and i < len(picks) - 1:''', '''        v, how, blocked = fetch_video(vid, paths.cache, a.offline, a.max_comments, a.new_share)
        status.append(f"video {vid}: {how}")
        if v:
            videos.append(analyse(v, group))
        if blocked:
            stop = f"YouTube blocked comments at video {vid}"
            break
        if how.startswith("live") and i < len(picks) - 1:''')
rep('''import argparse
import json''', '''import argparse
import datetime
import json''')
p.write_text(s, encoding="utf-8")
print("patched collect_comments.py")

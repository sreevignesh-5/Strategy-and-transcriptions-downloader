"""Audience listening (Claude Code): fresh YouTube comments from a capped list of recent videos.

Videos: NukeIt plus the Tamil business channels named in our listening study (04): Epaphra, Money Pechu, A2D,
Boss Wallah Tamil, Biznez Stories, Paisa Stories and Mr.Tamilan. Madan Gowri is left out by default (its comments
were almost all greetings). For each channel we read the newest uploads list (one request) and take its newest
uploads (money or business titles only for the mixed channels). The Videos tab lists newest first; when the list
carries dates, only uploads from the last 60 days count, else the most viewed. Picks go round-robin, one per channel
first, so every channel (NukeIt and Mr.Tamilan included) is read before any channel gets a second video.

For each video: half the comments by top sort and half by newest sort (fresh voices, not only old top comments),
with python -m yt_dlp; the comment language split (Tamil script, Tanglish, English); the 25 listening themes (04
section 3; stock and forex chatter is kept out of the price and ownership themes); "please make a video on X"
requests; and punish signals (wrong facts, smells like an ad, easy to guess, politics). Author names are never kept.
Real viewers only (review round 3): before counting, we drop the uploader's own comments, exact copies of a comment,
and comments that carry links, phone numbers or "join my channel" style promotion. Account age is not public through
yt-dlp, so likes from other viewers stand in for "real, long-term viewers": themes are ranked by comments plus likes.

Polite rules: at most --max-videos videos (default 12) and --max-channels channel lists a run; 5 to 7 seconds
between videos and 3 seconds between a video's two comment reads; yt-dlp's own 1 second pause between pages; a stop
at the first HTTP 429 or bot check; a 7 day cache.

Usage:
  python collect_comments.py [--channels NukeIt_Official,MoneyPechu] [--max-videos 12] [--per-channel 2]
                             [--video-ids ID1,ID2] [--max-comments 100] [--new-share 0.5] [--out-dir DIR]
                             [--out-name comments.json] [--offline] [--run-date YYYY-MM-DD]
  World to Tamil ideas (R3): read 1 or 2 English explainer videos of the same story, kept apart from the Tamil read:
  python collect_comments.py --video-ids ID1,ID2 --max-videos 2 --out-name comments_world.json
  python collect_comments.py --instagram-plan --reels 4 --comments-per-reel 50 --price-per-1000 USD

Instagram Tamil comments need Apify, which is paid. This script never starts it. --instagram-plan prints the plan
that fits the 0.50 USD cap, that plan's own cost, and the question to ask the user. Without a yes, the page says
Instagram was skipped.
Python 3.11, standard library only; yt-dlp is optional and called as a separate program.
"""
import argparse
import datetime
import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402

CHANNELS = {  # handle: (group, money-title filter needed?)
    "NukeIt_Official": ("nukeit", False),
    "epaphraa": ("epaphra", True),
    "MoneyPechu": ("moneypechu", False),
    "a2dchannel": ("a2d", True),
    "bosswallahtamil": ("bosswallah", False),
    "biznezstoriesoffl": ("biznez", False),
    "paisaastories": ("paisa", False),
    "Mr.tamilancasestudy": ("mrtamilan", False),
}
OPTIONAL = {"madangowri": ("madangowri", True)}
APIFY_CAP_USD = 0.50
MONEY = re.compile(r"business|money|gold|bank|price|company|brand|crore|lakh|rupee|₹|salary|market|economy|scam|profit|"
                   r"product|invest|middle class|\b(tax|loan|rich|emi|upi|sale|offer|fd|sip)\b|"
                   r"பணம்|தங்க|விலை|லாபம்|கடன்", re.I)
TAMIL = re.compile(r"[஀-௿]")
LATIN = re.compile(r"[A-Za-z]")
TANGLISH = set("""romba enna epdi eppadi ithu idhu intha indha nalla iruku irukku panna pannunga sollunga podunga semma
unga enga naan neenga ellam yen enaku enakku namma oru aana adhu athu ippo ipo kadai kaasu panam vilai laabam vaanga
illa illai venum vendam mudiyum mudiyala theriyum therila puriyala thaan dhan evlo yaaru inga anga varum aagum aachu
pathi patthi video podunga kandippa unmai mokka thangam velai sambalam kadan vatti vari konjam neraya innum""".split())
THEMES = {  # 04 section 3: the 25 things Tamil viewers want explained (regex over Tamil script, Tanglish, English)
    "gold_jewellery_pricing": r"gold|தங்க|பவுன்|சவரன்|jewel|நகை|wastage|\bva\b|hallmark|making charge",
    "price_rise_cost_of_living": r"price rise|price hike|vilaivasi|விலைவாசி|cost of living|inflation|expensive|costly|cylinder",
    "shrinkflation_pack_size": r"shrinkflation|quantity|size (reduc|decreas|small)|only (have )?air|grams? (less|kami)",
    "shop_business_earnings": r"(shop|kadai|கடை|business|showroom|bunk|theatre|theater|hotel|mill|stall|clinic).{0,40}(profit|earn|labam|லாபம்|evlo)",
    "local_brand_vs_giant": r"arun|aachi|sakthi|aavin|local (brand|product)|ambani|reliance|adani|corporate|a2b|adyar ananda|saravana",
    "free_first_pay_later": r"free.{0,30}(then|later|aprom|apram)|recharge|jio|airtel|tariff|monopoly",
    "banks_deposits_misselling": r"\bbank|வங்கி|deposit|\bfd\b|fixed deposit|insurance|ulip|\blic\b|bank manager|mis-?sell",
    "credit_card_emi_loans": r"credit card|min(imum)? due|\bemi\b|no.?cost emi|loan|கடன்|cibil|interest|வட்டி|recovery agent",
    "tax_middle_class_vs_rich": r"\btax\b|வரி|\bgst\b|tds|income tax|tax (save|saving|evasion|free)",
    "auto_cab_fares": r"\bauto\b|ஆட்டோ|\bcab\b|rapido|uber|\bola\b|red taxi|meter|fare",
    "brand_ownership_map": r"parent company|who owns|owned by|families own|blackrock|vanguard|pepsico|unilever|\bhul\b|\bitc\b|nestle",
    "ads_decoded": r"\bads?\b|advertis|விளம்பர|commercial",
    "nostalgia_what_happened": r"90s|80s|childhood|chinna vayas|what happened to|nirma|arasan|onida|bpl|nokia|munch|boomer|hero honda",
    "online_vs_local_shops": r"online|quick commerce|dark store|blinkit|zepto|instamart|swiggy|zomato|meesho|amazon|flipkart|d-?mart|small shop",
    "supermarket_retail_psychology": r"supermarket|hypermarket|\brack\b|\bshelf\b|\bmalls?\b|saravana stores|\bretail|billing counter|discount",
    "vehicle_dealer_showroom": r"showroom|dealer|on.?road|handling charge|car (price|showroom)|ex.?showroom",
    "ipl_cricket_money": r"\bipl\b|cricket|bcci|\bcsk\b|\brcb\b|\bsrh\b|betting|dream11|auction",
    "tasmac_liquor": r"tasmac|liquor|sarakku|சரக்கு|beer|whisky",
    "investing_basics_sip_fd": r"\bsip\b|demat|mutual fund|stock|share market|bond|nifty|invest|portfolio",
    "insurance_commission": r"insurance|ulip|\blic\b|term plan|commission|premium",
    "telecom_recharge": r"recharge|jio|airtel|\bvi\b|vodafone|tariff|data pack",
    "product_safety_quality": r"adulter|chemical|harmful|irritation|rash|cancer|fake product|gelatin",
    "side_income_gig": r"online job|part.?time|dropship|delivery (partner|boy|job)|\bgig\b|side income|freelanc",
    "civic_system_money": r"councillor|councilor|mayor|\bmla\b|\bmp\b|panchayat|collector|govt job|government job",
    "rich_celebrity_money": r"billionaire|wedding (cost|expense)|celebrity|actor.{0,20}(tax|donat|money)|sun tv|kalanithi",
}
THEME_RE = {k: re.compile(v, re.I) for k, v in THEMES.items()}
THEME_EXCLUDE = {  # step 4 test: these themes caught forex classes and a stock trade (14 Nov 2026)
    "price_rise_cost_of_living": re.compile(r"forex|trading|trader|stock|share market|sensex|nifty|crypto|bitcoin|"
                                            r"\bclass(es)?\b|course", re.I),
    "brand_ownership_map": re.compile(r"stock|share price|trading|trader|buy (the |this )?share|target price|nifty|"
                                      r"sensex|forex|dividend|portfolio|@ ?\d{2,}|வாங்கி.{0,20}விற்", re.I),
}
FRESH_DAYS = 60
# Links, phone numbers and promotion: such comments are spam or self-promotion, not viewers' views (review round 3)
LINK_OR_PROMO = re.compile(r"https?://|www\.|\bt\.me/|wa\.me/|bit\.ly/|\.com/|subscribe (to )?(my|our)\b|"
                           r"check (out )?my channel|visit my channel|join (my|our) (telegram|whatsapp|channel|group)|"
                           r"whatsapp (me|us|now|\+?\d)|telegram (link|channel|group)|\bdm me\b|contact (me|us) (on|at)|"
                           r"call me|(?<!\d)(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)", re.I)
REQUEST = re.compile(r"(?:pathi|patthi|pathiya|about|regarding)\b.{0,40}(?:video|vdo)|(?:video|vdo|explain).{0,20}"
                     r"(?:podunga|poduga|pannunga|venum|please|pls|plz|make)|next video|part ?2|make (?:a |one )?video|"
                     r"video on |சொல்லுங்க|போடுங்க", re.I)
PUNISH = {
    "wrong_facts": re.compile(r"\b(wrong|incorrect|not true|false|misinformation|misleading|fake news|half knowledge|correction|not correct)\b|uruttu|thappu|தவறு|பொய்", re.I),
    "smells_like_ad": re.compile(r"\b(promotion|promoting|paid promotion|sponsored|is (this|it) an ad|advertisement for)\b", re.I),
    "easy_to_guess_or_hype": re.compile(r"easy to guess|too long|didn.?t understand|clickbait|click bait|nothing new", re.I),
    "politics": re.compile(r"\b(dmk|admk|aiadmk|bjp|congress|tvk|ntk|seeman|stalin|modi|annamalai|sangi|udanpirappu)\b", re.I),
}


def lang_of(t):
    ta, la = len(TAMIL.findall(t)), len(LATIN.findall(t))
    if ta == 0 and la == 0:
        return "symbols"
    if ta and ta / (ta + la) >= 0.6:
        return "tamil_script"
    if ta:
        return "mixed_script"
    toks = re.findall(r"[a-z]+", t.lower())
    hits = sum(1 for w in toks if w in TANGLISH)
    return "tanglish" if hits >= 2 or (hits >= 1 and len(toks) <= 6) else "english"


def run_ytdlp(args, timeout):
    try:
        p = subprocess.run([sys.executable, "-m", "yt_dlp", *args], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "timed out"


def list_channel(handle, cache, offline, limit=15):
    cf = Path(cache) / "yt_lists" / f"{handle}.json"
    if cf.is_file() and ((time.time() - cf.stat().st_mtime) / 3600 <= 24 or offline):
        return json.loads(cf.read_text(encoding="utf-8")), "cache"
    if offline:
        return None, "offline: no cache"
    code, out, err = run_ytdlp(["--flat-playlist", "-J", "--playlist-end", str(limit),
                                f"https://www.youtube.com/@{handle}/videos"], 120)
    if tc.looks_blocked(err):
        return None, "BLOCKED"
    if code != 0 or not out.strip().startswith("{"):
        return None, "list failed: " + err[-120:].strip()
    ents = [{"id": e.get("id"), "title": e.get("title"), "views": e.get("view_count"),
             "upload_date": e.get("upload_date"), "timestamp": e.get("timestamp")}
            for e in (json.loads(out).get("entries") or [])]
    cf.parent.mkdir(parents=True, exist_ok=True)
    cf.write_text(json.dumps(ents, ensure_ascii=False), encoding="utf-8")
    return ents, "live"


def _age_days(e, today):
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


def real_viewer_filter(comments):
    """Keep comments that look like real viewers (review round 3): drop the uploader's own comments, empty ones, exact
    copies (spam is often pasted many times; the first copy stays) and comments with links, phone numbers or
    promotion. Returns the kept comments (in their order) and the number dropped for each reason."""
    kept, seen = [], set()
    dropped = {"uploader": 0, "empty": 0, "duplicate": 0, "link_or_promo": 0}
    for c in comments:
        text = (c.get("text") or "").strip()
        if c.get("by_owner"):
            dropped["uploader"] += 1
            continue
        if not text:
            dropped["empty"] += 1
            continue
        key = re.sub(r"\s+", " ", text.lower())
        if key in seen:
            dropped["duplicate"] += 1
            continue
        seen.add(key)
        if LINK_OR_PROMO.search(text):
            dropped["link_or_promo"] += 1
            continue
        kept.append(c)
    return kept, dropped


def analyse(v, group):
    cs, dropped = real_viewer_filter(v["comments"])
    langs = {}
    for c in cs:
        k = lang_of(c["text"])
        langs.setdefault(k, [0, 0])
        langs[k][0] += 1
        langs[k][1] += c["likes"]
    tot_n = max(1, len(cs))
    tot_l = max(1, sum(c["likes"] for c in cs))
    themes = {}
    for k, rx in THEME_RE.items():
        ex = THEME_EXCLUDE.get(k)
        hit = [c for c in cs if rx.search(c["text"]) and not (ex and ex.search(c["text"]))]
        if hit:
            best = max(hit, key=lambda c: c["likes"])
            themes[k] = {"comments": len(hit), "likes": sum(c["likes"] for c in hit),
                         "best_quote": best["text"][:200], "best_likes": best["likes"]}
    reqs = sorted([c for c in cs if REQUEST.search(c["text"])], key=lambda c: -c["likes"])[:10]
    punish = {k: sum(c["likes"] for c in cs if rx.search(c["text"])) / tot_l for k, rx in PUNISH.items()}
    top5 = sorted(cs, key=lambda c: -c["likes"])[:5]
    return {"group": group, "id": v["id"], "title": v["title"], "channel": v["channel"], "views": v["view_count"],
            "url": "https://www.youtube.com/watch?v=" + str(v["id"]), "upload_date": v.get("upload_date"),
            "n_comments_read": len(cs), "n_newest_sort": sum(1 for c in cs if c.get("sort") == "new"),
            "n_dropped": dropped,
            "language_share": {k: {"comments": round(n / tot_n, 3), "likes": round(lk / tot_l, 3)} for k, (n, lk) in langs.items()},
            "themes": themes, "requests": [{"text": c["text"][:200], "likes": c["likes"]} for c in reqs],
            "punish_like_share": {k: round(x, 3) for k, x in punish.items()},
            "top5": [{"text": c["text"][:200], "likes": c["likes"]} for c in top5]}


def capped_plan(reels, per_reel, price, cap=APIFY_CAP_USD):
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


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--channels", help="comma list of handles (default: NukeIt plus the 7 channels in 04)")
    ap.add_argument("--include-madan-gowri", action="store_true")
    ap.add_argument("--max-videos", type=int, default=12)
    ap.add_argument("--max-channels", type=int, default=8)
    ap.add_argument("--per-channel", type=int, default=2)
    ap.add_argument("--video-ids", help="comma list of video ids (skips the channel lists)")
    ap.add_argument("--out-name", default="comments.json",
                    help="file name in the run folder (use comments_world.json for English videos, so the Tamil read stays)")
    ap.add_argument("--max-comments", type=int, default=100)
    ap.add_argument("--new-share", type=float, default=0.5, help="share of each video's comments read by newest sort")
    ap.add_argument("--out-dir")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--instagram-plan", action="store_true")
    ap.add_argument("--reels", type=int, default=4)
    ap.add_argument("--comments-per-reel", type=int, default=50)
    ap.add_argument("--price-per-1000", type=float)
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)
    if a.instagram_plan:
        return instagram_plan(a.reels, a.comments_per_reel, a.price_per_1000)
    paths = tc.Paths(date=a.run_date, out_dir=a.out_dir).ensure()
    today = datetime.date.today()
    name = Path(a.out_name).name if a.out_name else "comments.json"
    if not name.endswith(".json"):
        name += ".json"
    if not a.offline and not tc.ytdlp_available():
        print("yt-dlp is not installed, so YouTube comments were skipped. Use the web search recipes instead.")
        tc.write_json(paths.run_dir / name, {"status": "skipped: yt-dlp not installed", "videos": [],
                                                       "instagram": "skipped: needs Apify (paid); not run without the user's yes"})
        return 0
    chans = dict(CHANNELS)
    if a.include_madan_gowri:
        chans.update(OPTIONAL)
    picks, status, stop = [], [], None
    if a.video_ids:
        picks = [("given", v.strip()) for v in a.video_ids.split(",") if v.strip()]
    else:
        handles = [h.strip() for h in a.channels.split(",")] if a.channels else list(chans)
        per_channel = []
        for h in handles[:a.max_channels]:
            group, filt = chans.get(h, (h.lower(), False))
            ents, how = list_channel(h, paths.cache, a.offline)
            status.append(f"list {h}: {how}")
            if how == "BLOCKED":
                stop = f"YouTube blocked the list for {h}"
                break
            if not ents:
                continue
            if filt:
                ents = [e for e in ents if MONEY.search(e.get("title") or "")]
            per_channel.append([(group, e["id"]) for e in pick_from_list(ents, a.per_channel, today)])
            if how == "live":
                time.sleep(5 + random.random() * 2)
        picks = round_robin(per_channel, a.max_videos)
    picks = picks[:a.max_videos]
    videos = []
    for i, (group, vid) in enumerate(picks):
        if stop:
            break
        v, how, blocked = fetch_video(vid, paths.cache, a.offline, a.max_comments, a.new_share)
        status.append(f"video {vid}: {how}")
        if v:
            videos.append(analyse(v, group))
        if blocked:
            stop = f"YouTube blocked comments at video {vid}"
            break
        if how.startswith("live") and i < len(picks) - 1:
            time.sleep(5 + random.random() * 2)
    themes = {}
    for v in videos:
        for k, t in v["themes"].items():
            x = themes.setdefault(k, {"comments": 0, "likes": 0, "videos": 0, "best_quote": "", "best_likes": -1, "best_url": ""})
            x["comments"] += t["comments"]
            x["likes"] += t["likes"]
            x["videos"] += 1
            if t["best_likes"] > x["best_likes"]:
                x.update(best_quote=t["best_quote"], best_likes=t["best_likes"], best_url=v["url"])
    for x in themes.values():   # likes from other viewers weigh in: 10 likes count as one more comment
        x["weight"] = round(x["comments"] + x["likes"] / 10.0, 1)
    ranked = dict(sorted(themes.items(), key=lambda kv: -kv[1]["weight"]))
    filtered = {}
    for v in videos:
        for k, n in v.get("n_dropped", {}).items():
            filtered[k] = filtered.get(k, 0) + n
    out = {"run_date": paths.date, "made_by": "collect_comments.py", "videos_read": len(videos),
           "status": "stopped: " + stop if stop else "ok", "steps": status, "themes": ranked, "videos": videos,
           "filtered_out": filtered,
           "theme_rank": "comments plus likes / 10, after dropping the uploader, exact copies, links and promotion",
           "instagram": "skipped: needs Apify (paid); not run without the user's yes",
           "guardrails": "comments are a loud few: use them to learn, not to steer; ignore greetings and political floods"}
    f = paths.run_dir / name
    tc.write_json(f, out)
    print(f"wrote {f}")
    print(f"videos read: {len(videos)} of {len(picks)} planned" + (f"; STOPPED: {stop}" if stop else ""))
    if filtered:
        print("left out (not real viewers' views): " + ", ".join(f"{k} {n}" for k, n in filtered.items()))
    for v in videos:
        ls = v["language_share"]
        ta = ls.get("tamil_script", {}).get("comments", 0)
        print(f"  {v['group']}: {(v['title'] or '')[:60]} | {v['n_comments_read']} comments | Tamil script {round(ta * 100)}% | "
              f"requests {len(v['requests'])}")
    for k, t in list(ranked.items())[:8]:
        print(f"  theme {k}: {t['comments']} comments, {t['likes']} likes, {t['videos']} videos; best ({t['best_likes']} likes): "
              f"{t['best_quote'][:90]}")
    print("Instagram: skipped (Apify is paid; run --instagram-plan and ask the user first)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

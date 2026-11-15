import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
P = SK + "/scripts/collect_comments.py"

patch(P, '''requests; and punish signals (wrong facts, smells like an ad, easy to guess, politics). Author names are never kept.''',
'''requests; and punish signals (wrong facts, smells like an ad, easy to guess, politics). Author names are never kept.
Real viewers only (review round 3): before counting, we drop the uploader's own comments, exact copies of a comment,
and comments that carry links, phone numbers or "join my channel" style promotion. Account age is not public through
yt-dlp, so likes from other viewers stand in for "real, long-term viewers": themes are ranked by comments plus likes.''', "doc")
patch(P, '''FRESH_DAYS = 60
''', '''FRESH_DAYS = 60
# Links, phone numbers and promotion: such comments are spam or self-promotion, not viewers' views (review round 3)
LINK_OR_PROMO = re.compile(r"https?://|www\\.|\\bt\\.me/|wa\\.me/|bit\\.ly/|\\.com/|subscribe (to )?(my|our)\\b|"
                           r"check (out )?my channel|visit my channel|join (my|our) (telegram|whatsapp|channel|group)|"
                           r"whatsapp (me|us|now|\\+?\\d)|telegram (link|channel|group)|\\bdm me\\b|contact (me|us) (on|at)|"
                           r"call me|(?<!\\d)(\\+?91[\\s-]?)?[6-9]\\d{4}[\\s-]?\\d{5}(?!\\d)", re.I)
''', "LINK_OR_PROMO")
patch(P, '''def analyse(v, group):
    cs = [c for c in v["comments"] if not c["by_owner"] and c["text"].strip()]''',
'''def real_viewer_filter(comments):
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
        key = re.sub(r"\\s+", " ", text.lower())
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
    cs, dropped = real_viewer_filter(v["comments"])''', "filter fn")
patch(P, '''            "n_comments_read": len(cs), "n_newest_sort": sum(1 for c in cs if c.get("sort") == "new"),''',
'''            "n_comments_read": len(cs), "n_newest_sort": sum(1 for c in cs if c.get("sort") == "new"),
            "n_dropped": dropped,''', "n_dropped")
patch(P, '''            if t["best_likes"] > x["best_likes"]:
                x.update(best_quote=t["best_quote"], best_likes=t["best_likes"], best_url=v["url"])
    ranked = dict(sorted(themes.items(), key=lambda kv: -(kv[1]["comments"] + kv[1]["likes"] / 10.0)))''',
'''            if t["best_likes"] > x["best_likes"]:
                x.update(best_quote=t["best_quote"], best_likes=t["best_likes"], best_url=v["url"])
    for x in themes.values():   # likes from other viewers weigh in: 10 likes count as one more comment
        x["weight"] = round(x["comments"] + x["likes"] / 10.0, 1)
    ranked = dict(sorted(themes.items(), key=lambda kv: -kv[1]["weight"]))
    filtered = {}
    for v in videos:
        for k, n in v.get("n_dropped", {}).items():
            filtered[k] = filtered.get(k, 0) + n''', "weight")
patch(P, '''           "status": "stopped: " + stop if stop else "ok", "steps": status, "themes": ranked, "videos": videos,''',
'''           "status": "stopped: " + stop if stop else "ok", "steps": status, "themes": ranked, "videos": videos,
           "filtered_out": filtered,
           "theme_rank": "comments plus likes / 10, after dropping the uploader, exact copies, links and promotion",''', "out keys")
patch(P, '''    print(f"videos read: {len(videos)} of {len(picks)} planned" + (f"; STOPPED: {stop}" if stop else ""))''',
'''    print(f"videos read: {len(videos)} of {len(picks)} planned" + (f"; STOPPED: {stop}" if stop else ""))
    if filtered:
        print("left out (not real viewers' views): " + ", ".join(f"{k} {n}" for k, n in filtered.items()))''', "print filtered")
print("comments done")

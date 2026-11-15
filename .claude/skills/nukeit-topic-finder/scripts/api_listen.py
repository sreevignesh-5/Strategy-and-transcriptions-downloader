"""Listen through official APIs: Reddit (posts and top comments) and our own Instagram (comments on our posts).

Why (15 Nov 2026): the Reddit RSS feeds often stop at HTTP 429 after 2 feeds, and Instagram was never read because
Apify is paid. The official APIs are free for this small, polite use, once the user has made the keys
(references/api_setup.md). Claude Code only; the claude.ai sandbox has no internet for these sites.

Keys come only from environment variables, set by the user. This script never asks for them, never prints them
and never writes them to a file:
  Reddit     REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET (a "script" app); optional REDDIT_USERNAME for the user agent
  Instagram  IG_ACCESS_TOKEN and IG_USER_ID (our own Instagram professional account, Instagram Graph API);
             optional IG_API_HOST (default graph.facebook.com; graph.instagram.com for Instagram Login tokens)
             and IG_GRAPH_VERSION (for example v21.0; empty means the unversioned path)
Without the keys a source says "skipped: no API keys set" and the run goes on as before.

Usage:
  python api_listen.py [--reddit] [--instagram]   (neither flag means both)
         [--sub Chennai --sub TamilNadu ...] [--query "rice price"] [--posts 9] [--top-comments 15]
         [--ig-media 12] [--ig-comments 50] [--out-dir DIR] [--run-date YYYY-MM-DD]
Writes <run folder>/api_listening.json and prints the listening lines to copy into candidates.json.
Polite: Reddit at most 40 calls, 1 s apart (its limit is 100 a minute; 4 subreddits x (1 + 9 posts) = 40);
Instagram at most 40 calls, 1 s apart, up to 50 comments a post (the API's own maximum); both stop at the
first 401, 403 or 429, and Instagram also after 2 failed comment calls in a row. Deleted, removed and
AutoModerator comments are left out. Comments go through the same real-viewer filter as YouTube comments.
Python 3.11, standard library only.
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import collect_comments as cc  # noqa: E402

REDDIT_SUBS = ("Chennai", "TamilNadu", "personalfinanceindia", "IndianConsumer")
API_RULE = {"pause": 1.0, "cap": 40}
for _h in ("oauth.reddit.com", "graph.facebook.com", "graph.instagram.com"):
    tc.HOST_RULES.setdefault(_h, dict(API_RULE))
STOP_CODES = (401, 403, 429)


def reddit_user_agent():
    who = os.environ.get("REDDIT_USERNAME", "").strip()
    return f"script:nukeit-topic-finder:{tc.SKILL_VERSION} (by /u/{who or 'unset'})"


def reddit_token(timeout=15):
    """App-only OAuth token (client credentials). Returns (token or None, status words). Never prints the keys."""
    cid, sec = os.environ.get("REDDIT_CLIENT_ID", "").strip(), os.environ.get("REDDIT_CLIENT_SECRET", "").strip()
    if not cid or not sec:
        return None, "skipped: no API keys set (REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET; references/api_setup.md)"
    auth = base64.b64encode(f"{cid}:{sec}".encode("utf-8")).decode("ascii")
    req = urllib.request.Request("https://www.reddit.com/api/v1/access_token",
                                 data=urllib.parse.urlencode({"grant_type": "client_credentials"}).encode("ascii"),
                                 headers={"Authorization": "Basic " + auth, "User-Agent": reddit_user_agent()})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            tok = json.loads(r.read().decode("utf-8")).get("access_token")
        return (tok, "ok") if tok else (None, "stopped: Reddit gave no token (check the app type is 'script')")
    except urllib.error.HTTPError as e:
        return None, (f"stopped: Reddit token request gave HTTP {e.code} (check the keys; since Nov 2025 Reddit "
                      "must approve API access first)")
    except (json.JSONDecodeError, AttributeError, ValueError):
        return None, "stopped: Reddit gave an unexpected answer to the token request"
    except Exception as e:  # noqa: BLE001
        return None, f"stopped: no connection to Reddit ({e.__class__.__name__})"


def _int(x):
    try:
        return int(x or 0)
    except (TypeError, ValueError):
        return 0


def _dict(x):
    return x if isinstance(x, dict) else {}


SKIP_BODIES = ("[deleted]", "[removed]")


def _get_json(F, url, headers, cache_key):
    r = F.get(url, ttl_hours=6.0, headers=headers, cache_key=cache_key)
    if r.get("status") in STOP_CODES:
        F.blocked[F.host(url)] = f"HTTP {r['status']}"
    if not r.get("ok"):
        return None, r.get("error") or f"HTTP {r.get('status')}"
    try:
        return json.loads(r["text"]), None
    except json.JSONDecodeError:
        return None, "not JSON"


def reddit_listen(F, subs, query, posts, top_comments, token_fn=reddit_token):
    """Top posts of the week (or a search) per subreddit, with the top comments of each post."""
    tok, why = token_fn()
    if not tok:
        return {"status": why, "subreddits": {}, "summary": None}
    hdr = {"Authorization": "bearer " + tok, "User-Agent": reddit_user_agent()}
    out, all_comments, errors = {}, [], []
    for sub in subs:
        if query:
            url = (f"https://oauth.reddit.com/r/{sub}/search?q={urllib.parse.quote(query)}&restrict_sr=1&sort=top"
                   f"&t=month&limit={posts}&raw_json=1")
        else:
            url = f"https://oauth.reddit.com/r/{sub}/top?t=week&limit={posts}&raw_json=1"
        data, err = _get_json(F, url, hdr, cache_key="reddit-api:" + url)
        if data is None:
            errors.append(f"r/{sub}: {err}")
            if "oauth.reddit.com" in F.blocked:
                break
            continue
        items, stop = [], False
        kids = _dict(_dict(data).get("data")).get("children")
        for ch in (kids if isinstance(kids, list) else [])[:posts]:
            d = _dict(_dict(ch).get("data"))
            post = {"title": d.get("title"), "score": d.get("score"), "num_comments": d.get("num_comments"),
                    "created_utc": d.get("created_utc"), "url": "https://www.reddit.com" + (d.get("permalink") or ""),
                    "comments": []}
            if top_comments and d.get("id"):
                curl = f"https://oauth.reddit.com/r/{sub}/comments/{d['id']}?sort=top&limit={top_comments}&depth=1&raw_json=1"
                cdata, cerr = _get_json(F, curl, hdr, cache_key="reddit-api:" + curl)
                if isinstance(cdata, list) and len(cdata) > 1:
                    ckids = _dict(_dict(cdata[1]).get("data")).get("children")
                    for c in (ckids if isinstance(ckids, list) else [])[:top_comments]:
                        cd = _dict(_dict(c).get("data"))
                        body = cd.get("body") if isinstance(cd.get("body"), str) else ""
                        # real viewers only: no deleted or removed bodies, no AutoModerator or pinned mod notes
                        if (_dict(c).get("kind") not in (None, "t1") or not body.strip()
                                or body.strip() in SKIP_BODIES or cd.get("author") == "AutoModerator"
                                or cd.get("stickied")):
                            continue
                        post["comments"].append({"text": body[:500], "likes": _int(cd.get("score")), "by_owner": False})
                elif cerr:
                    errors.append(f"r/{sub} comments: {cerr}")
                    stop = "oauth.reddit.com" in F.blocked
            all_comments += post["comments"]
            items.append(post)
            if stop:
                break
        out[sub] = items
        if "oauth.reddit.com" in F.blocked:
            break
    summary = cc.analyse({"id": "reddit", "title": "Reddit top comments", "channel": "Reddit",
                          "view_count": None, "comments": all_comments}, "reddit") if all_comments else None
    if summary:
        summary["url"] = "https://www.reddit.com"
    n_posts = sum(len(v) for v in out.values())
    status = (f"read: {n_posts} posts and {len(all_comments)} comments from {len(out)} subreddits through the Reddit API"
              if n_posts else "read nothing")
    if errors:
        status += "; " + "; ".join(errors[:3])
    if "oauth.reddit.com" in F.blocked:
        status += f"; stopped at {F.blocked['oauth.reddit.com']}"
    if n_posts and not os.environ.get("REDDIT_USERNAME", "").strip():
        status += "; set REDDIT_USERNAME for the user agent, as Reddit asks"
    return {"status": status, "subreddits": out, "summary": summary}


def ig_base():
    host = os.environ.get("IG_API_HOST", "").strip() or "graph.facebook.com"
    ver = os.environ.get("IG_GRAPH_VERSION", "").strip()
    return f"https://{host}/" + (ver + "/" if ver else "")


def instagram_listen(F, n_media, n_comments):
    """Comments on our own recent Instagram posts (Instagram Graph API; other accounts' comments are not open)."""
    tok, uid = os.environ.get("IG_ACCESS_TOKEN", "").strip(), os.environ.get("IG_USER_ID", "").strip()
    if not tok or not uid:
        return {"status": "skipped: no API keys set (IG_ACCESS_TOKEN and IG_USER_ID; references/api_setup.md)",
                "account": None, "media": []}
    base, hdr = ig_base(), {"Authorization": "Bearer " + tok}
    host = F.host(base)
    me, err = _get_json(F, f"{base}{uid}?fields=username", hdr, cache_key=f"ig:{uid}:username")
    if me is None:
        return {"status": f"stopped: Instagram API gave {err} (check the token and IG_USER_ID)", "account": None,
                "media": []}
    own = _dict(me).get("username")
    media, err = _get_json(F, f"{base}{uid}/media?fields=id,caption,timestamp,like_count,comments_count,permalink,"
                              f"media_type&limit={n_media}", hdr, cache_key=f"ig:{uid}:media:{n_media}")
    if media is None:
        return {"status": f"stopped: Instagram API gave {err}", "account": own, "media": []}
    out, n_read, fails = [], 0, 0
    rows = _dict(media).get("data")
    for m in (rows if isinstance(rows, list) else [])[:n_media]:
        if not isinstance(m, dict) or not m.get("id"):
            continue
        item = {"id": m.get("id"), "caption": (m.get("caption") or "")[:200], "timestamp": m.get("timestamp"),
                "likes": m.get("like_count"), "comments_count": m.get("comments_count"), "url": m.get("permalink"),
                "media_type": m.get("media_type"), "analysis": None}
        if n_comments and (m.get("comments_count") or 0) > 0 and host not in F.blocked:
            cdata, cerr = _get_json(F, f"{base}{m['id']}/comments?fields=id,text,timestamp,like_count,username"
                                       f"&limit={n_comments}", hdr, cache_key=f"ig:{m['id']}:comments:{n_comments}")
            if cdata is not None:
                crows = _dict(cdata).get("data")
                cs = [{"text": c.get("text") or "", "likes": _int(c.get("like_count")),
                       "by_owner": bool(own) and c.get("username") == own}
                      for c in (crows if isinstance(crows, list) else []) if isinstance(c, dict)]
                fails = 0
                a = cc.analyse({"id": m.get("id"), "title": item["caption"][:80], "channel": "Instagram @" + str(own),
                                "view_count": None, "comments": cs}, "instagram")
                a["url"] = m.get("permalink")
                item["analysis"] = a
                n_read += a["n_comments_read"]
            else:
                item["error"] = cerr
                fails += 1
                if fails >= 2:  # Graph errors often come as HTTP 400; two in a row means stop, not one call a post
                    F.blocked.setdefault(host, f"2 failed comment calls in a row ({cerr})")
        out.append(item)
    status = f"read: {n_read} viewer comments on our {len(out)} newest Instagram posts through the Instagram API"
    if host in F.blocked:
        status += f"; stopped at {F.blocked[host]}"
    return {"status": status, "account": own, "media": out}


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--reddit", action="store_true")
    ap.add_argument("--instagram", action="store_true")
    ap.add_argument("--sub", action="append")
    ap.add_argument("--query")
    ap.add_argument("--posts", type=int, default=9)
    ap.add_argument("--top-comments", type=int, default=15)
    ap.add_argument("--ig-media", type=int, default=12)
    ap.add_argument("--ig-comments", type=int, default=50)
    ap.add_argument("--out-dir")
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)
    both = not a.reddit and not a.instagram
    paths = tc.Paths(date=a.run_date, out_dir=a.out_dir).ensure()
    F = tc.Fetcher(paths.cache)
    res = {"run_date": paths.date, "made_at": time.strftime("%Y-%m-%d %H:%M"), "reddit": None, "instagram": None}
    if a.reddit or both:
        try:
            res["reddit"] = reddit_listen(F, a.sub or list(REDDIT_SUBS), a.query, max(1, min(a.posts, 25)),
                                          max(0, min(a.top_comments, 50)))
        except Exception as e:  # noqa: BLE001  (the file is always written)
            res["reddit"] = {"status": f"stopped: unexpected answer ({e.__class__.__name__})", "subreddits": {},
                             "summary": None}
    if a.instagram or both:
        try:
            res["instagram"] = instagram_listen(F, max(1, min(a.ig_media, 25)), max(0, min(a.ig_comments, 50)))
        except Exception as e:  # noqa: BLE001
            res["instagram"] = {"status": f"stopped: unexpected answer ({e.__class__.__name__})", "account": None,
                                "media": []}
    res["listening_lines"] = {
        "reddit": ("Reddit API: " + res["reddit"]["status"])[:110] if res["reddit"] else None,
        "instagram": ("Instagram API: " + res["instagram"]["status"])[:110] if res["instagram"] else None}
    out = paths.run_dir / "api_listening.json"
    tc.write_json(out, res)
    print(f"wrote {out}")
    for k, line in res["listening_lines"].items():
        if line:
            print(f"listening.{k}: {line}")
    r = res["reddit"]
    if r and r.get("summary"):
        print("Reddit asks: " + " | ".join(x["text"][:70] for x in r["summary"]["requests"][:5]))
    ig = res["instagram"]
    if ig and ig.get("media"):
        reqs = [x for m in ig["media"] if m.get("analysis") for x in m["analysis"]["requests"]]
        print("Instagram asks: " + " | ".join(x["text"][:70] for x in sorted(reqs, key=lambda x: -x["likes"])[:5]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

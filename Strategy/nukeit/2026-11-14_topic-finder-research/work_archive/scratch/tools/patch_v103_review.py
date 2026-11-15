"""Apply the 1.0.3 API review fixes to api_listen.py, api_setup.md and selftest.py."""
import sys
from pathlib import Path

sk = Path(sys.argv[1])


def rep(rel, old, new, count=1):
    p = sk / rel
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == count, (rel, t.count(old), old[:70])
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok", rel)


A = "scripts/api_listen.py"
rep(A, '''        return (tok, "ok") if tok else (None, "stopped: Reddit gave no token (check the app type is 'script')")
    except urllib.error.HTTPError as e:
        return None, f"stopped: Reddit token request gave HTTP {e.code} (check the keys)"
    except Exception as e:  # noqa: BLE001
        return None, f"stopped: no connection to Reddit ({e.__class__.__name__})"''',
    '''        return (tok, "ok") if tok else (None, "stopped: Reddit gave no token (check the app type is 'script')")
    except urllib.error.HTTPError as e:
        return None, (f"stopped: Reddit token request gave HTTP {e.code} (check the keys; since Nov 2025 Reddit "
                      "must approve API access first)")
    except (json.JSONDecodeError, AttributeError, ValueError):
        return None, "stopped: Reddit gave an unexpected answer to the token request"
    except Exception as e:  # noqa: BLE001
        return None, f"stopped: no connection to Reddit ({e.__class__.__name__})"''')
rep(A, '''def _get_json(F, url, headers, cache_key):''', '''def _int(x):
    try:
        return int(x or 0)
    except (TypeError, ValueError):
        return 0


def _dict(x):
    return x if isinstance(x, dict) else {}


SKIP_BODIES = ("[deleted]", "[removed]")


def _get_json(F, url, headers, cache_key):''')
rep(A, '''        items = []
        for ch in (data.get("data") or {}).get("children", [])[:posts]:
            d = ch.get("data") or {}
            post = {''', '''        items, stop = [], False
        kids = _dict(_dict(data).get("data")).get("children")
        for ch in (kids if isinstance(kids, list) else [])[:posts]:
            d = _dict(_dict(ch).get("data"))
            post = {''')
rep(A, '''                if isinstance(cdata, list) and len(cdata) > 1:
                    for c in ((cdata[1].get("data") or {}).get("children") or [])[:top_comments]:
                        cd = c.get("data") or {}
                        if cd.get("body"):
                            post["comments"].append({"text": cd["body"][:500], "likes": int(cd.get("score") or 0),
                                                     "by_owner": False})
                elif cerr:
                    errors.append(f"r/{sub} comments: {cerr}")
                    if "oauth.reddit.com" in F.blocked:
                        break
            all_comments += post["comments"]
            items.append(post)
        out[sub] = items''', '''                if isinstance(cdata, list) and len(cdata) > 1:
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
        out[sub] = items''')
rep(A, '''    if "oauth.reddit.com" in F.blocked:
        status += f"; stopped at {F.blocked['oauth.reddit.com']}"
    return {"status": status, "subreddits": out, "summary": summary}''', '''    if "oauth.reddit.com" in F.blocked:
        status += f"; stopped at {F.blocked['oauth.reddit.com']}"
    if n_posts and not os.environ.get("REDDIT_USERNAME", "").strip():
        status += "; set REDDIT_USERNAME for the user agent, as Reddit asks"
    return {"status": status, "subreddits": out, "summary": summary}''')
rep(A, '''    own = me.get("username")''', '''    own = _dict(me).get("username")''')
rep(A, '''    out, n_read = [], 0
    for m in (media.get("data") or [])[:n_media]:
        item = {''', '''    out, n_read, fails = [], 0, 0
    rows = _dict(media).get("data")
    for m in (rows if isinstance(rows, list) else [])[:n_media]:
        if not isinstance(m, dict) or not m.get("id"):
            continue
        item = {''')
rep(A, '''                cs = [{"text": c.get("text") or "", "likes": int(c.get("like_count") or 0),
                       "by_owner": bool(own) and c.get("username") == own} for c in (cdata.get("data") or [])]''',
    '''                crows = _dict(cdata).get("data")
                cs = [{"text": c.get("text") or "", "likes": _int(c.get("like_count")),
                       "by_owner": bool(own) and c.get("username") == own}
                      for c in (crows if isinstance(crows, list) else []) if isinstance(c, dict)]
                fails = 0''')
rep(A, '''            else:
                item["error"] = cerr
        out.append(item)''', '''            else:
                item["error"] = cerr
                fails += 1
                if fails >= 2:  # Graph errors often come as HTTP 400; two in a row means stop, not one call a post
                    F.blocked.setdefault(host, f"2 failed comment calls in a row ({cerr})")
        out.append(item)''')
rep(A, '''    ap.add_argument("--posts", type=int, default=10)''', '''    ap.add_argument("--posts", type=int, default=9)''')
rep(A, '''    if a.reddit or both:
        res["reddit"] = reddit_listen(F, a.sub or list(REDDIT_SUBS), a.query, max(1, min(a.posts, 25)),
                                      max(0, min(a.top_comments, 50)))
    if a.instagram or both:
        res["instagram"] = instagram_listen(F, max(1, min(a.ig_media, 25)), max(0, min(a.ig_comments, 100)))''',
    '''    if a.reddit or both:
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
                                "media": []}''')
rep(A, '''         [--sub Chennai --sub TamilNadu ...] [--query "rice price"] [--posts 10] [--top-comments 15]''',
    '''         [--sub Chennai --sub TamilNadu ...] [--query "rice price"] [--posts 9] [--top-comments 15]''')
rep(A, '''Polite: Reddit at most 40 calls, 1 s apart (its limit is 100 a minute); Instagram at most 40 calls, 1 s apart;
both stop at the first 401, 403 or 429.''', '''Polite: Reddit at most 40 calls, 1 s apart (its limit is 100 a minute; 4 subreddits x (1 + 9 posts) = 40);
Instagram at most 40 calls, 1 s apart, up to 50 comments a post (the API's own maximum); both stop at the
first 401, 403 or 429, and Instagram also after 2 failed comment calls in a row. Deleted, removed and
AutoModerator comments are left out.''')

S = "references/api_setup.md"
rep(S, '''1. Signed in to Reddit, open reddit.com/prefs/apps and choose "create another app".''',
    '''1. **Ask Reddit for API access first.** Since November 2025 Reddit has to approve API access before new keys work (its Responsible Builder Policy). Ask through Reddit's developer support form ("I'm a developer", "register to use the Reddit API") and say it is for a small, read-only research script. Until Reddit approves, `api_listen.py` stops at the token step, and the skill keeps using the RSS feeds and then web search, as before.
2. Signed in to Reddit, open reddit.com/prefs/apps and choose "create another app".''')
rep(S, '''2. Pick the type **script**''', '''3. Pick the type **script**''')
rep(S, '''3. Copy the id shown under the app name''', '''4. Copy the id shown under the app name''')
rep(S, '''4. Set them on the computer that runs Claude Code. For example, in Windows PowerShell:
   `setx REDDIT_CLIENT_ID "<the id>"` and `setx REDDIT_CLIENT_SECRET "<the secret>"`. Optionally also `setx REDDIT_USERNAME "<your Reddit name>"`, which goes into the user agent, as Reddit asks.
5. Open a new terminal, so the new variables are read.''', '''5. Set them on the computer that runs Claude Code. For example, in Windows PowerShell:
   `setx REDDIT_CLIENT_ID "<the id>"`, `setx REDDIT_CLIENT_SECRET "<the secret>"` and `setx REDDIT_USERNAME "<your Reddit name>"`. Reddit asks for the username in the user agent.
6. Open a new terminal, so the new variables are read.''')
rep(S, '''## Reddit (free for this small use)''', '''## Reddit (free for this small use, once Reddit approves the access)''')
rep(S, '''That is at most 40 calls, 1 second apart, far under Reddit's 100 a minute.''',
    '''That is at most 40 calls, 1 second apart, far under Reddit's 100 a minute. Deleted, removed and AutoModerator comments are left out.''')
rep(S, '''The script reads our newest posts (12 by default) and up to 50 comments on each.''',
    '''The script reads our newest posts (12 by default) and up to 50 comments on each (50 is the API's own maximum for one call).''')

T = "scripts/selftest.py"
rep(T, '''    F2 = FakeF({"/top?": (429, {})})''', '''    noisy = [{}, {"data": {"children": [
        {"kind": "t1", "data": {"body": "[deleted]", "score": 50}},
        {"kind": "t1", "data": {"body": "[removed]", "score": 40}},
        {"kind": "t1", "data": {"body": "Read the rules first", "score": 30, "author": "AutoModerator", "stickied": True}},
        {"kind": "more", "data": {"count": 12}},
        {"kind": "t1", "data": {"body": "Rice in Madurai is cheaper, why?", "score": "7"}}]}}]
    Fn = FakeF({"/top?": (200, listing), "/comments/p1": (200, noisy)})
    rn = al.reddit_listen(Fn, ["Chennai"], None, 5, 10, token_fn=lambda: ("T", "ok"))
    Fp = FakeF({"/top?": (200, listing), "/comments/p1": (429, {})})
    rp = al.reddit_listen(Fp, ["Chennai"], None, 5, 10, token_fn=lambda: ("T", "ok"))
    check("api (round 6, review): deleted, removed and AutoModerator comments are left out (a text score is read); "
          "a post read before a 429 on its comments is kept", rn["summary"]["n_comments_read"] == 1
          and rn["summary"]["top5"][0]["likes"] == 7 and len(rp["subreddits"]["Chennai"]) == 1
          and "stopped at HTTP 429" in rp["status"], rn["status"] + " | " + rp["status"])
    F2 = FakeF({"/top?": (429, {})})''')

"""1.0.3: version bump and selftest round 6 (official APIs for Reddit and our Instagram, tested offline with fakes)."""
import sys
from pathlib import Path

sk = Path(sys.argv[1])


def rep(rel, old, new):
    p = sk / rel
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (rel, t.count(old), old[:60])
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok", rel)


rep("scripts/tf_common.py", 'SKILL_VERSION = "1.0.2"', 'SKILL_VERSION = "1.0.3"')
rep("references/signal_recipes.md", "nukeit-topic-finder/1.0.2 (contact", "nukeit-topic-finder/1.0.3 (contact")
rep("scripts/selftest.py", '''ALLOWED = {"argparse", "ast", "copy", "csv",''', '''ALLOWED = {"argparse", "ast", "base64", "copy", "csv",''')
rep("scripts/selftest.py", '''"tf_common", "tf_model", "score_topics", "make_page", "log_tool", "brief",''',
    '''"tf_common", "tf_model", "score_topics", "make_page", "log_tool", "brief", "api_listen",''')
rep("scripts/selftest.py", '''W = None


def main():''', '''def test_round6(tmpdir):
    """Official APIs for Reddit and our own Instagram (15 Nov 2026), tested offline with fake answers."""
    import api_listen as al

    class FakeF:
        def __init__(self, routes):
            self.routes, self.blocked, self.calls = routes, {}, []

        @staticmethod
        def host(url):
            return url.split("/")[2] if "://" in url else url

        def get(self, url, ttl_hours=6.0, headers=None, cache_key=None):
            self.calls.append((url, dict(headers or {}), cache_key))
            for part, (status, body) in self.routes.items():
                if part in url:
                    return {"ok": status == 200, "status": status, "text": json.dumps(body),
                            "error": None if status == 200 else f"HTTP {status}"}
            return {"ok": False, "status": 404, "text": "", "error": "HTTP 404"}

    listing = {"data": {"children": [{"data": {"id": "p1", "title": "Rice prices in Chennai", "score": 120,
                                                "num_comments": 30, "created_utc": 1794700000,
                                                "permalink": "/r/Chennai/comments/p1/rice/"}}]}}
    comments = [{}, {"data": {"children": [
        {"data": {"body": "Please make a video on why rice costs so much", "score": 40}},
        {"data": {"body": "Visit https://spam.example for loans", "score": 1}},
        {"data": {"body": "Please make a video on why rice costs so much", "score": 2}}]}}]
    F = FakeF({"/top?": (200, listing), "/comments/p1": (200, comments)})
    r = al.reddit_listen(F, ["Chennai"], None, 5, 10, token_fn=lambda: ("TOKEN-XYZ", "ok"))
    dump = json.dumps(r)
    check("api (round 6): Reddit API posts and top comments are read; the real-viewer filter drops the link and the "
          "copy; the 'make a video' ask is found; the token never reaches the result or a cache key",
          r["subreddits"]["Chennai"][0]["title"] == "Rice prices in Chennai" and r["summary"]["n_comments_read"] == 1
          and r["summary"]["requests"] and "TOKEN-XYZ" not in dump
          and all("TOKEN-XYZ" not in (c[2] or "") and "TOKEN-XYZ" not in c[0] for c in F.calls)
          and all(c[1].get("Authorization") == "bearer TOKEN-XYZ" for c in F.calls) and r["status"].startswith("read: 1 posts"),
          r["status"])
    F2 = FakeF({"/top?": (429, {})})
    r2 = al.reddit_listen(F2, ["Chennai", "TamilNadu"], None, 5, 10, token_fn=lambda: ("T", "ok"))
    check("api (round 6): Reddit API stops at the first HTTP 429 and says so", len(F2.calls) == 1
          and "stopped at HTTP 429" in r2["status"], r2["status"])
    keep = {k: os.environ.pop(k) for k in ("REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET", "IG_ACCESS_TOKEN", "IG_USER_ID",
                                           "IG_API_HOST", "IG_GRAPH_VERSION") if k in os.environ}
    try:
        F3 = FakeF({})
        r3 = al.reddit_listen(F3, ["Chennai"], None, 5, 10)
        i3 = al.instagram_listen(F3, 5, 10)
        check("api (round 6): without keys both sources say 'skipped: no API keys set' and make no call",
              r3["status"].startswith("skipped: no API keys set") and i3["status"].startswith("skipped: no API keys set")
              and not F3.calls, r3["status"] + " | " + i3["status"])
        os.environ["IG_ACCESS_TOKEN"], os.environ["IG_USER_ID"] = "IGSECRET-1", "17841"
        F4 = FakeF({"comments?": (200, {"data": [
                        {"text": "Please make a video on gold loans", "like_count": 9, "username": "viewer1"},
                        {"text": "Thank you!", "like_count": 0, "username": "nukeit"}]}),
                    "/media?": (200, {"data": [
                        {"id": "m1", "caption": "Who profits from gold", "comments_count": 2, "permalink": "https://www.instagram.com/p/m1/"},
                        {"id": "m2", "caption": "No comments here", "comments_count": 0, "permalink": "https://www.instagram.com/p/m2/"}]}),
                    "17841?fields=username": (200, {"username": "nukeit"})})
        i4 = al.instagram_listen(F4, 5, 10)
        a4 = i4["media"][0]["analysis"]
        check("api (round 6): our own Instagram comments are read through the Graph API with the token in a header; our "
              "own reply is left out; the ask is found; a post with no comments costs no call; the token never "
              "reaches the result", i4["account"] == "nukeit" and a4["n_comments_read"] == 1
              and a4["n_dropped"]["uploader"] == 1 and a4["requests"] and len(F4.calls) == 3
              and all(c[1].get("Authorization") == "Bearer IGSECRET-1" and "IGSECRET-1" not in c[0] for c in F4.calls)
              and "IGSECRET-1" not in json.dumps(i4), i4["status"])
        del os.environ["IG_ACCESS_TOKEN"], os.environ["IG_USER_ID"]
        rc, txt = quiet(al.main, ["--out-dir", str(Path(tmpdir) / "api"), "--run-date", "2026-11-14"])
        out = json.loads((Path(tmpdir) / "api" / "2026-11-14" / "api_listening.json").read_text(encoding="utf-8"))
        check("api (round 6): api_listen.py with no keys still writes api_listening.json with 'skipped' listening lines",
              rc == 0 and "skipped" in out["listening_lines"]["reddit"] and "skipped" in out["listening_lines"]["instagram"],
              txt[-200:])
    finally:
        for k in ("IG_ACCESS_TOKEN", "IG_USER_ID"):
            os.environ.pop(k, None)
        os.environ.update(keep)


W = None


def main():''')
rep("scripts/selftest.py", "(test_round3, (tmpdir,)), (test_round4, (tmpdir,)),\n                         (test_round5, (tmpdir,))):",
    "(test_round3, (tmpdir,)), (test_round4, (tmpdir,)),\n                         (test_round5, (tmpdir,)), (test_round6, (tmpdir,))):")
rep("scripts/selftest.py", '''              score_topics.py --page scores and builds the page in one command
''', '''              score_topics.py --page scores and builds the page in one command
  round 6     official APIs (offline, with fake answers): Reddit posts and comments, our own Instagram comments,
              the real-viewer filter, stop at HTTP 429, "skipped" without keys, tokens never in results or caches
''')

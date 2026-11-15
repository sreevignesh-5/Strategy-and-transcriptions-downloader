import json, os, sys, traceback, io, urllib.error
S = "<repo>/.claude/skills/nukeit-topic-finder/scripts"
sys.path.insert(0, S)
import api_listen as al
import tf_common as tc


class FakeF:
    def __init__(self, routes):
        self.routes, self.blocked, self.calls = routes, {}, []

    @staticmethod
    def host(url):
        return url.split("/")[2] if "://" in url else url

    def get(self, url, ttl_hours=6.0, headers=None, cache_key=None):
        self.calls.append(url)
        for part, (status, body) in self.routes.items():
            if part in url:
                return {"ok": status == 200, "status": status, "text": body if isinstance(body, str) else json.dumps(body),
                        "error": None if status == 200 else f"HTTP {status}"}
        return {"ok": False, "status": 404, "text": "", "error": "HTTP 404"}


def run(name, fn):
    try:
        r = fn()
        print("OK  ", name, "->", json.dumps(r, ensure_ascii=False)[:300])
    except Exception as e:
        print("CRASH", name, "->", e.__class__.__name__, e)

tok = lambda: ("T", "ok")
run("reddit empty sub", lambda: al.reddit_listen(FakeF({"/top?": (200, {"kind": "Listing", "data": {"children": []}})}), ["X"], None, 5, 5, token_fn=tok))
run("reddit list top-level", lambda: al.reddit_listen(FakeF({"/top?": (200, [])}), ["X"], None, 5, 5, token_fn=tok))
run("reddit data None", lambda: al.reddit_listen(FakeF({"/top?": (200, {"data": None})}), ["X"], None, 5, 5, token_fn=tok))
run("reddit child string", lambda: al.reddit_listen(FakeF({"/top?": (200, {"data": {"children": ["x"]}})}), ["X"], None, 5, 5, token_fn=tok))
run("reddit JSON string", lambda: al.reddit_listen(FakeF({"/top?": (200, "\"hello\"")}), ["X"], None, 5, 5, token_fn=tok))
run("reddit not json", lambda: al.reddit_listen(FakeF({"/top?": (200, "<html>")}), ["X"], None, 5, 5, token_fn=tok))
listing = {"data": {"children": [{"kind": "t3", "data": {"id": "p1", "title": "t", "permalink": "/r/X/comments/p1/"}}]}}
deleted = [{}, {"data": {"children": [
    {"kind": "t1", "data": {"body": "[deleted]", "score": 3, "author": "[deleted]"}},
    {"kind": "t1", "data": {"body": "[removed]", "score": 2, "author": "[deleted]"}},
    {"kind": "t1", "data": {"body": "Your post was removed by the bot", "score": 1, "author": "AutoModerator", "stickied": True}},
    {"kind": "more", "data": {"count": 5, "children": ["a"]}}]}}]
r = al.reddit_listen(FakeF({"/top?": (200, listing), "/comments/p1": (200, deleted)}), ["X"], None, 5, 5, token_fn=tok)
print("deleted kept:", [c["text"] for c in r["subreddits"]["X"][0]["comments"]], "n_read", r["summary"]["n_comments_read"])
run("reddit comments dict not list", lambda: al.reddit_listen(FakeF({"/top?": (200, listing), "/comments/p1": (200, {"a": 1})}), ["X"], None, 5, 5, token_fn=tok))
run("reddit comments [x, list]", lambda: al.reddit_listen(FakeF({"/top?": (200, listing), "/comments/p1": (200, [{}, []])}), ["X"], None, 5, 5, token_fn=tok))
run("reddit score str", lambda: al.reddit_listen(FakeF({"/top?": (200, listing), "/comments/p1": (200, [{}, {"data": {"children": [{"data": {"body": "hi", "score": "x"}}]}}])}), ["X"], None, 5, 5, token_fn=tok))
F = FakeF({"/top?": (401, {})})
run("reddit 401", lambda: al.reddit_listen(F, ["A", "B"], None, 5, 5, token_fn=tok)); print("calls", len(F.calls))
F = FakeF({"/top?": (403, {})})
run("reddit 403", lambda: al.reddit_listen(F, ["A", "B"], None, 5, 5, token_fn=tok)); print("calls", len(F.calls))
F = FakeF({"/top?": (200, listing), "/comments/p1": (429, {})})
run("reddit 429 on comments", lambda: al.reddit_listen(F, ["A", "B"], None, 5, 5, token_fn=tok)); print("calls", len(F.calls))

# token endpoint errors
def fake_urlopen_factory(exc):
    def f(*a, **k):
        raise exc
    return f
os.environ["REDDIT_CLIENT_ID"], os.environ["REDDIT_CLIENT_SECRET"] = "CID-SECRET-ID", "SEC-SECRET"
import urllib.request
orig = urllib.request.urlopen
for code in (401, 403, 500):
    urllib.request.urlopen = fake_urlopen_factory(urllib.error.HTTPError("https://www.reddit.com/api/v1/access_token", code, "x", {}, io.BytesIO(b"{}")))
    print("token", code, al.reddit_token())
urllib.request.urlopen = fake_urlopen_factory(urllib.error.URLError("boom CID-SECRET-ID"))
print("token neterr", al.reddit_token())
class R:
    def __init__(s, b): s.b = b
    def read(s): return s.b
    def __enter__(s): return s
    def __exit__(s, *a): pass
urllib.request.urlopen = lambda *a, **k: R(b"<html>")
print("token html", al.reddit_token())
urllib.request.urlopen = lambda *a, **k: R(b"[]")
try:
    print("token list", al.reddit_token())
except Exception as e:
    print("CRASH token list", e)
# capture the token request
seen = {}
def cap(req, timeout=None):
    seen["url"], seen["headers"], seen["data"], seen["method"] = req.full_url, dict(req.header_items()), req.data, req.get_method()
    return R(b'{"access_token":"abc","token_type":"bearer"}')
urllib.request.urlopen = cap
print("token ok", al.reddit_token()); print(seen)
urllib.request.urlopen = orig
del os.environ["REDDIT_CLIENT_ID"], os.environ["REDDIT_CLIENT_SECRET"]

# Instagram odd shapes
os.environ["IG_ACCESS_TOKEN"], os.environ["IG_USER_ID"] = "IGTOK", "178"
run("ig me list", lambda: al.instagram_listen(FakeF({"178?fields": (200, [])}), 5, 5))
run("ig media no id", lambda: al.instagram_listen(FakeF({"178?fields": (200, {"username": "n"}), "/media?": (200, {"data": [{"comments_count": 3}]})}), 5, 5))
run("ig media data list of str", lambda: al.instagram_listen(FakeF({"178?fields": (200, {"username": "n"}), "/media?": (200, {"data": ["x"]})}), 5, 5))
run("ig comments empty", lambda: al.instagram_listen(FakeF({"178?fields": (200, {"username": "n"}), "/media?": (200, {"data": [{"id": "m", "comments_count": 3}]}), "comments?": (200, {"data": []})}), 5, 5))
F = FakeF({"178?fields": (200, {"username": "n"}), "/media?": (200, {"data": [{"id": "m%d" % i, "comments_count": 3} for i in range(5)]}), "comments?": (400, {})})
run("ig 400 on comments", lambda: al.instagram_listen(F, 5, 5)); print("calls", len(F.calls))
F = FakeF({"178?fields": (200, {"username": "n"}), "/media?": (200, {"data": [{"id": "m%d" % i, "comments_count": 3} for i in range(5)]}), "comments?": (403, {})})
run("ig 403 on comments", lambda: al.instagram_listen(F, 5, 5)); print("calls", len(F.calls))

# real Fetcher: cache file content, cap and pause
import tempfile, time
d = tempfile.mkdtemp(dir="<work folder>/review_v103")
Fr = tc.Fetcher(d)
seen2 = []
def cap2(req, timeout=None):
    seen2.append((req.full_url, dict(req.header_items())))
    return type("X", (), {"status": 200, "read": lambda s: b'{"data":{"children":[]}}', "__enter__": lambda s: s, "__exit__": lambda s, *a: None})()
urllib.request.urlopen = cap2
t0 = time.time()
for i in range(42):
    rr = Fr.get(f"https://oauth.reddit.com/r/x/top?n={i}", headers={"Authorization": "bearer SECRETTOK"}, cache_key=f"reddit-api:https://oauth.reddit.com/r/x/top?n={i}")
print("real calls", len(seen2), "elapsed", round(time.time() - t0, 1), "last error", rr.get("error"))
urllib.request.urlopen = orig
leak = [p for p in __import__("pathlib").Path(d).rglob("*") if p.is_file() and "SECRETTOK" in p.read_text(encoding="utf-8")]
print("cache files", len(list(__import__("pathlib").Path(d).rglob("*.json"))), "files with token", leak, "log", Fr.log[:2])

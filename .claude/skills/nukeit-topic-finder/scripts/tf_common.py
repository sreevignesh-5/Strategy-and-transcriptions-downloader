"""Shared helpers for the nukeit-topic-finder scripts. Python 3.11, standard library only.

What lives here:
  utf8_stdout()       never crash on the rupee sign or Tamil text (Windows consoles and pipes)
  skill_dir()         this skill's folder (scripts/..)
  find_repo()         the repo root, found by walking up to channels/skills_registry.json (owner-proof)
  Paths               where every file goes (05 section 4.7 in the repo, else an output folder next to where we run)
  Fetcher             polite HTTP GET: timeout, cache, per-host pause, per-host cap, stop on 429
  read_json/write_json, today_str, parse_date
  run_date_default()  the run date every script uses: --run-date, else TF_RUN_DATE, else today (so a run that
                      crosses midnight keeps one run folder)

Nothing here prints or stores a secret. TF_CONTACT (a team contact the user sets) goes only into the User-Agent.
"""
import datetime
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SKILL_VERSION = "1.0.3"
CHAT_OUTPUTS = "/mnt/user-data/outputs"   # claude.ai sandbox: files here can be downloaded


def utf8_stdout():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def skill_dir():
    return Path(__file__).resolve().parent.parent


def find_repo(*starts):
    """Walk up from each start folder to the first one holding channels/skills_registry.json."""
    for start in starts:
        if not start:
            continue
        p = Path(start).resolve()
        for q in [p, *p.parents]:
            if (q / "channels" / "skills_registry.json").is_file():
                return q
    return None


def today_str():
    return datetime.date.today().isoformat()


def run_date_default(given=None):
    """The run date for file paths: the --run-date flag, else the TF_RUN_DATE environment variable, else today.
    Set it once at step A1 (for example TF_RUN_DATE=2026-11-14) so every later step writes to the same run folder,
    even after midnight."""
    for v in (given, os.environ.get("TF_RUN_DATE")):
        if v and str(v).strip():
            return parse_date(v).isoformat()
    return today_str()


def add_run_date_arg(ap):
    ap.add_argument("--run-date", help="the run folder date YYYY-MM-DD (default: TF_RUN_DATE, else today); "
                                       "keeps a run that crosses midnight in one folder")


def newest_run_file(paths, name, max_days=2):
    """When <run folder>/<name> is missing, the same file in the newest run folder from the last max_days days
    (a run that crossed midnight). Returns a Path or None."""
    try:
        d0 = parse_date(paths.date)
    except ValueError:
        return None
    for back in range(1, max_days + 1):
        day = (d0 - datetime.timedelta(days=back)).isoformat()
        f = paths.base / day / name
        if f.is_file():
            return f
    return None


def parse_date(s):
    """'2026-11-14' -> date. Raises ValueError with a clear message."""
    if isinstance(s, datetime.date):
        return s
    try:
        return datetime.date.fromisoformat(str(s).strip()[:10])
    except Exception:
        raise ValueError(f"not a date in YYYY-MM-DD form: {s!r}")


class Paths:
    """Where files go.

    Repo found (Claude Code inside the repo), per 05 section 4.7:
      run folder   channels/nukeit/research/topic_finder/<date>/   (signals.json, candidates.json, scored.json, ...)
      log          channels/nukeit/research/topic_finder/prediction_log.csv
      history      channels/nukeit/research/topic_finder/trend_history.jsonl
      cache        channels/nukeit/research/topic_finder/cache/    (kept out of git)
      page         channels/nukeit/briefs/topic_finder/<date>_topics.html
    No repo: the same layout inside one output folder: --out-dir if given, else the chat's outputs folder
    (/mnt/user-data/outputs/nukeit_topic_finder) if it exists, else ./nukeit_topic_finder_output next to where we run.
    """

    def __init__(self, date=None, out_dir=None):
        self.date = run_date_default(date)
        env_out = os.environ.get("TF_OUT_DIR")
        out_dir = out_dir or env_out
        self.repo = find_repo(Path.cwd(), skill_dir())
        if out_dir:
            self.kind = "custom"
            base = Path(out_dir).resolve()
        elif self.repo is not None:
            self.kind = "repo"
            base = None
        elif os.path.isdir(CHAT_OUTPUTS):
            self.kind = "chat"
            base = Path(CHAT_OUTPUTS) / "nukeit_topic_finder"
        else:
            self.kind = "local"
            base = Path.cwd() / "nukeit_topic_finder_output"
        if base is None:
            tf = self.repo / "channels" / "nukeit" / "research" / "topic_finder"
            self.base = tf
            self.run_dir = tf / self.date
            self.log_csv = tf / "prediction_log.csv"
            self.history = tf / "trend_history.jsonl"
            self.cache = tf / "cache"
            self.page_dir = self.repo / "channels" / "nukeit" / "briefs" / "topic_finder"
        else:
            self.base = base
            self.run_dir = base / self.date
            self.log_csv = base / "prediction_log.csv"
            self.history = base / "trend_history.jsonl"
            self.cache = base / "cache"
            self.page_dir = base
        self.page = self.page_dir / f"{self.date}_topics.html"

    def ensure(self):
        for d in (self.run_dir, self.cache, self.page_dir):
            d.mkdir(parents=True, exist_ok=True)
        return self

    def describe(self):
        return {"kind": self.kind, "repo": str(self.repo) if self.repo else None, "run_dir": str(self.run_dir),
                "log": str(self.log_csv), "history": str(self.history), "cache": str(self.cache), "page": str(self.page)}


def read_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def user_agent():
    contact = os.environ.get("TF_CONTACT", "").strip() or "unset"
    return f"nukeit-topic-finder/{SKILL_VERSION} (contact: {contact}) python-urllib"


# Polite numbers (05 section 4.4, 03 section B, 04 section 8): pause in seconds and calls per run, per host.
HOST_RULES = {
    "trends.google.com": {"pause": 3.0, "cap": 2},
    "news.google.com": {"pause": 3.0, "cap": 15},
    "wikimedia.org": {"pause": 7.0, "cap": 40},
    "www.reddit.com": {"pause": 20.0, "cap": 4},   # 10 s still gave a 429 on 14 Nov 2026, so 20 s
    "www.googleapis.com": {"pause": 1.0, "cap": 30},
}
DEFAULT_RULE = {"pause": 3.0, "cap": 10}


class Fetcher:
    """GET with a timeout, a file cache, a pause between calls to the same host, a per-host cap per run,
    and a hard stop for a host after HTTP 429 (or 403 from Reddit), or after its first connection error
    (refused, timed out, no route): a blocked network then costs one call per host, not the whole cap.
    Never raises: returns a dict."""

    def __init__(self, cache_dir, offline=False, timeout=10, log=None):
        self.cache_dir = Path(cache_dir) / "http"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.offline = offline
        self.timeout = timeout
        self.last = {}
        self.count = {}
        self.blocked = {}
        self.log = log if log is not None else []

    @staticmethod
    def host(url):
        return url.split("/")[2] if "://" in url else url

    def _cache_file(self, url):
        return self.cache_dir / (hashlib.sha1(url.encode("utf-8")).hexdigest() + ".json")

    def get(self, url, ttl_hours=6.0, headers=None, cache_key=None):
        key = cache_key or url
        cf = self._cache_file(key)
        h = self.host(url)
        if cf.is_file():
            try:
                c = json.loads(cf.read_text(encoding="utf-8"))
                age_h = (time.time() - c["fetched_at"]) / 3600.0
                if age_h <= ttl_hours or self.offline:
                    return {"ok": c["status"] == 200, "status": c["status"], "text": c["text"], "from_cache": True,
                            "age_hours": round(age_h, 2)}
            except Exception:
                pass
        if self.offline:
            return {"ok": False, "status": None, "text": "", "from_cache": False, "error": "offline and no cache"}
        if h in self.blocked:
            return {"ok": False, "status": None, "text": "", "from_cache": False, "error": f"stopped: {self.blocked[h]}"}
        rule = HOST_RULES.get(h, DEFAULT_RULE)
        if self.count.get(h, 0) >= rule["cap"]:
            return {"ok": False, "status": None, "text": "", "from_cache": False, "error": f"cap of {rule['cap']} calls reached for {h}"}
        wait = rule["pause"] - (time.time() - self.last.get(h, 0.0))
        if wait > 0:
            time.sleep(wait)
        hdr = {"User-Agent": user_agent(), "Accept-Encoding": "identity"}
        hdr.update(headers or {})
        self.count[h] = self.count.get(h, 0) + 1
        status, text, err = None, "", None
        for attempt in range(2):
            try:
                req = urllib.request.Request(url, headers=hdr)
                with urllib.request.urlopen(req, timeout=self.timeout) as r:
                    status = r.status
                    text = r.read().decode("utf-8", errors="replace")
                err = None
                break
            except urllib.error.HTTPError as e:
                status, err = e.code, f"HTTP {e.code}"
                if e.code == 429:
                    ra = e.headers.get("Retry-After") if e.headers else None
                    try:
                        ra = int(ra)
                    except Exception:
                        ra = None
                    if attempt == 0 and ra is not None and ra <= 60 and h == "wikimedia.org":
                        self.log.append(f"429 from {h}, waiting {ra} s as asked")
                        time.sleep(ra + 1)
                        continue
                    self.blocked[h] = "HTTP 429 (too many requests)"
                if e.code == 403 and h == "www.reddit.com":
                    self.blocked[h] = "HTTP 403 from Reddit"
                break
            except Exception as e:
                err = f"{e.__class__.__name__}"
                if isinstance(e, (urllib.error.URLError, TimeoutError, ConnectionError, OSError)):
                    self.blocked[h] = f"no connection ({err})"
                break
        self.last[h] = time.time()
        if status == 200:
            try:
                cf.write_text(json.dumps({"url": url if not cache_key else cache_key, "fetched_at": time.time(),
                                          "status": status, "text": text}, ensure_ascii=False), encoding="utf-8")
            except Exception:
                pass
        self.log.append(f"GET {h} -> {status if status is not None else err}")
        return {"ok": status == 200, "status": status, "text": text, "from_cache": False, "error": err}


def ytdlp_available():
    try:
        import importlib.util
        return importlib.util.find_spec("yt_dlp") is not None
    except Exception:
        return False


BLOCK_WORDS = ("not a bot", "http error 429", "too many requests", "sign in to confirm", "confirm you", "ipblocked",
               "ip blocked")


def looks_blocked(stderr_text):
    low = (stderr_text or "").lower()
    return any(w in low for w in BLOCK_WORDS)

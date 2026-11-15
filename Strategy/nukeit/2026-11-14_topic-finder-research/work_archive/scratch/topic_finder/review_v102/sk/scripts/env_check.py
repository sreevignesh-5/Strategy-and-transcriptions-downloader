"""Where am I running? Run this first. Prints a short report and one MODE line for Claude to act on.

  CODE_LIVE     Claude Code, the signal sites answer      -> collect_signals.py, collect_comments.py, youtube_supply.py
  CODE_OFFLINE  Claude Code, no internet from Python      -> cache if under 24 hours old, else the WebSearch tool
  CHAT_NET      claude.ai sandbox, the signal sites answer -> collect_signals.py (never YouTube from the sandbox) + web search
  CHAT_SEARCH   claude.ai sandbox, no outside network (the default 'package managers only') -> web search recipes
  (NO_CODE is Claude's own call when Python cannot run at all: score by hand with references/scoring_rubric.md.)

Standard library only, Python 3.11 syntax. Never crashes, always exits 0, never prints a secret (only yes or no for
YT_API_KEY and TF_CONTACT). 3 probes with a 5 second timeout each; the probe result is cached for 15 minutes.
Usage: python env_check.py [--out-dir DIR] [--no-probe]
"""
import datetime
import importlib.util
import json
import os
import platform
import re
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TIMEOUT = 5
PROBES = {
    "trends": "https://trends.google.com/trending/rss?geo=IN-TN",
    "wikimedia": "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/Gold/daily/20261101/20261102",
    "gnews": "https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta",
}


def probe(url, ua):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": ua})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status == 200
    except Exception:
        return False


def probes(cache_dir, ua, skip=False):
    if skip:
        return {k: None for k in PROBES}, "skipped"
    f = Path(cache_dir) / "env_probe.json" if cache_dir else None
    if f and f.is_file():
        try:
            c = json.loads(f.read_text(encoding="utf-8"))
            if time.time() - c["t"] <= 15 * 60:
                return c["net"], "cache (under 15 minutes old)"
        except Exception:
            pass
    net = {}
    for k, u in PROBES.items():
        net[k] = probe(u, ua)
        time.sleep(1)
    if f:
        try:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps({"t": time.time(), "net": net}), encoding="utf-8")
        except Exception:
            pass
    return net, "live"


def snapshot_age(skill, today=None):
    """Age in days from the '(YYYY-MM-DD)' date in line 1 of each snapshot (file times reset on every git clone or
    zip upload); the file time only when line 1 has no date."""
    today = today or datetime.date.today()
    out = {}
    for name in ("past_videos_snapshot.md", "do_not_pitch.md"):
        p = skill / "references" / name
        if not p.is_file():
            out[name] = None
            continue
        try:
            first = p.read_text(encoding="utf-8").splitlines()[0]
        except (OSError, IndexError):
            first = ""
        m = re.search(r"\((\d{4}-\d{2}-\d{2})\)", first)
        if m:
            out[name] = float((today - datetime.date.fromisoformat(m.group(1))).days)
        else:
            out[name] = round((time.time() - p.stat().st_mtime) / 86400, 1)
    return out


def main():
    import tf_common as tc
    tc.utf8_stdout()
    args = sys.argv[1:]
    out_dir = args[args.index("--out-dir") + 1] if "--out-dir" in args and args.index("--out-dir") + 1 < len(args) else None
    skill = tc.skill_dir()
    paths = tc.Paths(out_dir=out_dir)
    repo = paths.repo
    claudecode = bool(os.environ.get("CLAUDECODE"))
    chat_box = os.path.isdir(tc.CHAT_OUTPUTS)
    sandbox = (platform.system() == "Linux" and repo is None and not claudecode) or (chat_box and not claudecode and repo is None)
    cache = paths.cache if paths.kind != "chat" else None
    net, how = probes(cache, tc.user_agent(), skip="--no-probe" in args)
    online = sum(1 for v in net.values() if v) >= 2
    mode = ("CHAT_NET" if online else "CHAT_SEARCH") if sandbox else ("CODE_LIVE" if online else "CODE_OFFLINE")
    wv, wok = None, None
    try:
        import tf_model as tm
        w = tm.load_weights()
        wv = w.get("version")
        wok = tm.self_check(w)[0]
    except Exception as e:
        wv = f"could not load ({e.__class__.__name__})"
    info = {
        "python": sys.version.split()[0],
        "python_ok": sys.version_info >= (3, 10),
        "os": platform.system(),
        "skill_dir": str(skill),
        "skill_version": tc.SKILL_VERSION,
        "synced_copy": "synced" in skill.parts,
        "weights_version": wv,
        "weights_selfcheck": wok,
        "repo": str(repo) if repo else None,
        "claudecode_env": claudecode,
        "chat_outputs_folder": chat_box,
        "output": paths.describe(),
        "net": net,
        "net_probe": how,
        "yt_dlp": importlib.util.find_spec("yt_dlp") is not None,
        "playwright": importlib.util.find_spec("playwright") is not None,
        "yt_api_key_set": bool(os.environ.get("YT_API_KEY")),
        "contact_set": bool(os.environ.get("TF_CONTACT")),
        "snapshot_age_days": snapshot_age(skill),
        "run_date": paths.date,
        "run_date_from": "TF_RUN_DATE" if os.environ.get("TF_RUN_DATE") else "today",
    }
    print(json.dumps(info, indent=1, ensure_ascii=False))
    warns = []
    if info["synced_copy"]:
        warns.append("running from a synced copy of the skill; the repo copy (.claude/skills/nukeit-topic-finder) wins")
    if not info["python_ok"]:
        warns.append("Python is older than 3.10; use NO_CODE (score by hand)")
    if wok is False:
        warns.append("the weights file failed its self-check; do not trust model numbers")
    for k, v in info["snapshot_age_days"].items():
        if v is not None and v > 30:
            warns.append(f"references/{k} is {v:.0f} days old; rebuild snapshots or read the live repo files")
    if not info["contact_set"]:
        warns.append("TF_CONTACT is not set (Wikimedia asks for a contact; the user sets a team contact; never invent one)")
    if mode.startswith("CHAT"):
        warns.append("Chat sandbox: never call YouTube from here; timing and saturation from web search are 'rough'")
    for x in warns:
        print("WARN: " + x)
    print("MODE=" + mode)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never block the skill: fall back to the safest mode
        print(f"env_check failed ({e.__class__.__name__}); MODE=CHAT_SEARCH")

"""Prototype of scripts/env_check.py for nukeit-topic-finder: tell Claude which mode it is in.

Standard library only, Python 3.10+ (the claude.ai and API sandboxes run 3.11). Never crashes, always exits 0,
never prints secret values. Prints one MODE line Claude acts on:
  CODE_LIVE     Claude Code, the signal sites answer        -> run collect_signals.py and youtube_supply.py
  CODE_OFFLINE  Claude Code, no internet from Python        -> use the cache if under 24 h, else the WebSearch tool
  CHAT_NET      claude.ai sandbox and the signal sites answer -> run collect_signals.py (not YouTube), plus web search
  CHAT_SEARCH   claude.ai sandbox, no outside network (the default 'package managers only' egress) -> web search recipes
(NO_CODE is decided by Claude itself when this script cannot run at all.)
"""
import importlib.util
import json
import os
import platform
import sys
import time
import urllib.request
from pathlib import Path

TIMEOUT = 5  # seconds per probe: a blocked sandbox fails fast; 3 probes cost at most 15 s
PROBES = {
    'trends': 'https://trends.google.com/trending/rss?geo=IN-TN',
    'wikimedia': 'https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/Gold/daily/20261101/20261102',
    'gnews': 'https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta',
}
UA = 'nukeit-topic-finder/1.0 (contact: ' + os.environ.get('TF_CONTACT', 'unset') + ') python-urllib'


def probe(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status == 200
    except Exception:
        return False


def find_repo(start):
    for p in [start, *start.parents]:
        if (p / 'channels' / 'skills_registry.json').is_file():
            return p
    return None


def main():
    skill_dir = Path(__file__).resolve().parent.parent
    repo = find_repo(Path.cwd()) or find_repo(skill_dir)
    sandbox = platform.system() == 'Linux' and repo is None and not os.environ.get('CLAUDECODE')
    net = {}
    for k, u in PROBES.items():
        net[k] = probe(u)
        time.sleep(1)
    online = sum(net.values()) >= 2
    if sandbox:
        mode = 'CHAT_NET' if online else 'CHAT_SEARCH'
    else:
        mode = 'CODE_LIVE' if online else 'CODE_OFFLINE'
    info = {
        'python': sys.version.split()[0],
        'os': platform.system(),
        'skill_dir': str(skill_dir),
        'synced_copy': 'synced' in skill_dir.parts,
        'repo': str(repo) if repo else None,
        'net': net,
        'yt_dlp': importlib.util.find_spec('yt_dlp') is not None,
        'yt_api_key_set': bool(os.environ.get('YT_API_KEY')),
        'contact_set': bool(os.environ.get('TF_CONTACT')),
    }
    print(json.dumps(info, indent=1))
    print('MODE=' + mode)


if __name__ == '__main__':
    try:
        main()
    except Exception as e:  # never block the skill: fall back to the safest mode
        print(f'env_check failed ({e.__class__.__name__}); MODE=CHAT_SEARCH')

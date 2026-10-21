# YouTube Channel / Playlist → Transcripts (Markdown) Runbook

**What this does:** it downloads the full transcripts of many YouTube videos from a channel or a playlist. You get one Markdown file per video and one combined Markdown file, ready to use in Claude Projects, NotebookLM or any LLM.

**How to use it:** open Claude Code in an empty folder and say:

> Read `YouTube_Transcript_Runbook.md` and follow it. Channel/playlist: `<URL>`. I want: `<how many videos, length range, anything to skip>`.

Everything Claude Code needs is in this file, including the complete script in Section 5. Nothing else needs to be downloaded from GitHub.

---

## 1. Instructions for Claude Code (follow in order)

1. **Get the inputs from the user** if they're missing:
   - the channel or playlist URL;
   - how many videos (newest first);
   - minimum and maximum length in minutes;
   - title words to exclude (e.g. `podcast|shorts|trailer|live`);
   - whether to use Apify (recommended for more than about 30 videos; see Section 3).
2. **Check Python 3.10 to 3.14** (tested on 3.14). Use `python --version`, or `python3` on macOS/Linux. yt-dlp needs 3.10 or newer, and youtube-transcript-api 1.2 does not install on 3.15. If Python is missing or outside that range, ask the user to install Python 3.14 from python.org. Don't install it silently.
3. **Create a project folder with a virtual environment** (Section 4), then install exactly two packages: `yt-dlp` (always the newest) and `youtube-transcript-api` pinned to `>=1.2.4,<1.3` (the tested version; the script uses its 1.x interface).
4. **Write the script from Section 5** to `yt_transcripts.py`, exactly as given. Don't rewrite it.
5. **Dry-run the selection first** with `--list-only`. Show the user how many videos were picked and the first few titles. Adjust the filters until the user is happy.
6. **Apify (optional).** If the user has an Apify token, set it as the `APIFY_TOKEN` environment variable for the run command only. Never write it into a file and never print it. Before running, state the expected cost (about $0.01 to $0.05 per 100 videos) and keep `--max-usd` as a spending cap.
   - **Test first:** the script's Apify step has only been checked with a fake token (it stopped at HTTP 401, as expected). It has never run with a real token. On the first real use, run with `--limit 5` and confirm that 5 transcripts arrive before a big job.
   - **No token?** The user can instead connect Apify inside Claude (see Section 3). Then Claude runs the actor itself, after stating the cost and getting a yes.
7. **Run the full command** (Section 6). For more than 50 videos without Apify, run it in the background, because the local methods pause 3 to 7 seconds between videos.
8. **If videos are missing at the end,** read `missing.json` and report why. Don't loop retries. Re-running the same command later resumes from the cache.
9. **Report back** with the output paths, how many videos succeeded vs were selected, word counts, and the missing list.

**Hard rules (these come from real failures, see Section 8):**
- Don't use free or public proxy lists. They're untrusted servers handling your traffic.
- Don't use browser cookies (`--cookies-from-browser`). That risks the user's Google account.
- If YouTube blocks the IP (`IpBlocked`, `RequestBlocked`, `HTTP 429`), stop the local methods. The script does this automatically after 2 blocks. Don't retry in a loop, because hammering makes the ban longer. Use Apify, a different network, or wait a few hours.
- Don't start parallel downloads from the local IP.
- Expected failures: age-restricted and caption-less videos. List them; don't try to work around them.

---

## 2. How it works

```
URL ──► yt-dlp lists every video (id, title, duration). This works even when transcripts are blocked.
    ──► filters: --limit, --min/--max-minutes, --include/--exclude (regex on titles)
    ──► for each video, try methods in order until one succeeds:
          1. apify  : cloud actor johnvc/YoutubeTranscripts (needs APIFY_TOKEN; not affected by IP blocks)
          2. local  : youtube-transcript-api (free, from your IP)
          3. ytdlp  : yt-dlp caption download (free, from your IP)
    ──► cache.json saves progress after every video, so re-running resumes
    ──► output: transcripts/NNN - Title.md, <Name>_transcripts.md (combined, with an index), missing.json
```

Channel URLs (`youtube.com/@handle`, `/channel/UC…`, `/c/…`, `/user/…`) are pointed at the **Videos** tab automatically, newest first. Playlist URLs (`…playlist?list=…`) keep the playlist's own order. Shorts and live streams aren't included unless you pass the channel's `/shorts` or `/streams` URL.

---

## 3. Free vs Apify

| | Free (local + ytdlp) | Apify |
|---|---|---|
| Cost | ₹0 | about **$0.00003 per video** plus a small platform fee. 200 videos cost a few cents. Apify's free plan includes monthly credit. |
| Speed | about 5 to 10 s per video (deliberate pauses) | 100 videos in about 2 minutes |
| Risk | YouTube often blocks home IPs after a burst, sometimes before you start | None for your IP |
| Needs | nothing | free account at apify.com → Settings → **API & Integrations** → copy the Personal API token |

**Recommendation:** use the free methods for fewer than about 30 videos, and Apify for anything bigger. With the default `--methods apify,local,ytdlp`, Apify does the bulk and the free methods retry anything it missed.

Set the token for one terminal session only:

- **Windows PowerShell:** `$env:APIFY_TOKEN = "apify_api_xxxxx"`
- **Windows cmd:** `set APIFY_TOKEN=apify_api_xxxxx`
- **macOS / Linux:** `export APIFY_TOKEN=apify_api_xxxxx`

The user types the token into their own terminal. Never write it into a file, never print it, never commit it.

**Another way, without a token: the Apify connector in Claude.** This is how the Oct 2026 Think School download was actually done. The user connects their own Apify account in Claude (Settings > Connectors > Apify). The Apify login is separate from the Claude login, so a new Claude account must connect it again. Claude then runs the actor `johnvc/YoutubeTranscripts` itself, with these settings: up to 100 video URLs per run, languages `en` and `hi`, output `text`, and a max charge of $0.10 per run. Claude must state the cost and get a yes before each run, then save the results in the same Markdown layout as this script.

---

## 4. Setup (one time)

**Windows (PowerShell):**
```powershell
mkdir yt_transcripts; cd yt_transcripts
python -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -U yt-dlp "youtube-transcript-api>=1.2.4,<1.3"
```
Run the script with `.\.venv\Scripts\python yt_transcripts.py ...`

**macOS / Linux:**
```bash
mkdir yt_transcripts && cd yt_transcripts
python3 -m venv .venv
./.venv/bin/python -m pip install --upgrade pip
./.venv/bin/python -m pip install -U yt-dlp "youtube-transcript-api>=1.2.4,<1.3"
```
Run the script with `./.venv/bin/python yt_transcripts.py ...`

If Windows shows garbled titles in the console, set `$env:PYTHONIOENCODING="utf-8"` first. The output files are always UTF-8 either way.

**Tested Oct 2026:** Windows 11, Python 3.14, yt-dlp 2026.08, youtube-transcript-api 1.2.4. Keep yt-dlp upgraded (it must keep up with YouTube changes), but keep youtube-transcript-api on 1.2.x.

---

## 5. The script: save as `yt_transcripts.py`

Tested on Windows 11 with Python 3.14, yt-dlp 2026.08 and youtube-transcript-api 1.2.4. It uses only the Python standard library plus those two packages.

```python
#!/usr/bin/env python3
"""Bulk-download YouTube transcripts from a channel or playlist into Markdown.

Methods are tried in order for each video, stopping at the first that works:
  1. apify  - Apify actor johnvc/YoutubeTranscripts (needs APIFY_TOKEN env var; runs in
              the cloud, so it is not affected by YouTube blocking your own IP)
  2. local  - youtube-transcript-api from your own connection
  3. ytdlp  - yt-dlp caption download from your own connection

The local methods stop on their own as soon as YouTube blocks your IP, so the script
never keeps hammering YouTube. Progress is cached: re-run the same command to resume
or retry.

Examples:
  python yt_transcripts.py "https://www.youtube.com/@ThinkSchool" --limit 200 --min-minutes 10 --max-minutes 40
  python yt_transcripts.py "https://www.youtube.com/playlist?list=PLxxxx" --out my_playlist
  python yt_transcripts.py URL --list-only          # just show which videos would be picked
"""
import argparse
import json
import os
import random
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

APIFY_ACTOR = "johnvc~YoutubeTranscripts"
APIFY_BATCH = 100  # the actor's per-run maximum
APIFY_FIELDS = "video_id,language,non_timestamped,text,error_message"


# ---------------------------------------------------------------- listing

def normalise_url(url):
    url = url.strip()
    if "list=" in url or "watch?v=" in url or "youtu.be/" in url:
        return url
    # Channel URL: point at the uploads tab, otherwise yt-dlp returns the tabs themselves.
    m = re.match(r"(https?://(www\.|m\.)?youtube\.com/(@[^/?#]+|channel/[^/?#]+|c/[^/?#]+|user/[^/?#]+))/?(featured)?/?$", url)
    if m:
        return m.group(1) + "/videos"
    return url


def list_videos(url):
    import yt_dlp
    opts = {"extract_flat": "in_playlist", "quiet": True, "no_warnings": True, "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(normalise_url(url), download=False)
    entries = info.get("entries") or [info]
    videos = []
    for e in entries:
        if not e or not e.get("id") or len(e["id"]) != 11:
            continue
        videos.append({"id": e["id"], "title": (e.get("title") or e["id"]).strip(),
                       "duration": int(e["duration"]) if e.get("duration") else None})
    return info.get("title") or "youtube", videos


def select(videos, a):
    inc = re.compile(a.include, re.I) if a.include else None
    exc = re.compile(a.exclude, re.I) if a.exclude else None
    picked = []
    for v in videos:
        d = v["duration"]
        if d is not None:
            if a.min_minutes and d < a.min_minutes * 60:
                continue
            if a.max_minutes and d > a.max_minutes * 60:
                continue
        if inc and not inc.search(v["title"]):
            continue
        if exc and exc.search(v["title"]):
            continue
        picked.append(v)
    return picked[: a.limit] if a.limit else picked


# ---------------------------------------------------------------- methods

def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def apify_call(method, path, token, body=None, params=None, timeout=60):
    q = dict(params or {})
    q["token"] = token
    url = f"https://api.apify.com/v2/{path}?{urllib.parse.urlencode(q)}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch_apify(ids, token, langs, max_usd):
    """Return {video_id: (text, language)} for every id Apify could transcribe."""
    got = {}
    for start in range(0, len(ids), APIFY_BATCH):
        batch = ids[start:start + APIFY_BATCH]
        body = {"youtube_url": [f"https://www.youtube.com/watch?v={i}" for i in batch],
                "languages": langs}
        run = apify_call("POST", f"acts/{APIFY_ACTOR}/runs", token, body,
                         {"maxTotalChargeUsd": max_usd})["data"]
        print(f"  apify run {run['id']} started for {len(batch)} videos", flush=True)
        while run["status"] in ("READY", "RUNNING"):
            time.sleep(10)
            run = apify_call("GET", f"actor-runs/{run['id']}", token)["data"]
        if run["status"] != "SUCCEEDED":
            print(f"  apify run ended with status {run['status']}; continuing with what it saved", flush=True)
        items = apify_call("GET", f"datasets/{run['defaultDatasetId']}/items", token,
                           params={"clean": "true", "format": "json", "fields": APIFY_FIELDS},
                           timeout=300)
        for it in items:
            text = clean(it.get("non_timestamped") or it.get("text"))
            if it.get("video_id") and text:
                got[it["video_id"]] = (text, it.get("language") or "")
        print(f"  apify returned {sum(1 for i in batch if i in got)}/{len(batch)} transcripts", flush=True)
    return got


class Blocked(Exception):
    pass


def fetch_local(vid, langs):
    from youtube_transcript_api import YouTubeTranscriptApi
    try:
        tl = YouTubeTranscriptApi().list(vid)
        try:
            t = tl.find_transcript(langs)
        except Exception:
            t = next(iter(tl))
        data = t.fetch()
        return clean(" ".join(s.text for s in data)), t.language
    except Exception as e:
        if type(e).__name__ in ("IpBlocked", "RequestBlocked", "TooManyRequests"):
            raise Blocked(type(e).__name__)
        raise


def fetch_ytdlp(vid, langs):
    import yt_dlp
    with tempfile.TemporaryDirectory() as tmp:
        # One language only: every extra language is another request and invites HTTP 429.
        opts = {"skip_download": True, "writesubtitles": True, "writeautomaticsub": True,
                "subtitleslangs": langs[:1], "subtitlesformat": "json3", "quiet": True,
                "noprogress": True, "no_warnings": True,
                "outtmpl": os.path.join(tmp, "%(id)s.%(ext)s")}
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([f"https://www.youtube.com/watch?v={vid}"])
        except Exception as e:
            if "429" in str(e) or "Too Many Requests" in str(e):
                raise Blocked("HTTP 429")
            raise
        for lang in langs[:1]:
            for f in Path(tmp).glob(f"*.{lang}*.json3"):
                ev = json.loads(f.read_text(encoding="utf-8")).get("events", [])
                text = " ".join(s.get("utf8", "") for e in ev for s in e.get("segs", []) or [])
                if clean(text):
                    return clean(text), lang
    raise RuntimeError("no captions found")


# ---------------------------------------------------------------- output

def safe(s, n=100):
    return re.sub(r'[\\/:*?"<>|\r\n\t]+', " ", s).strip()[:n].rstrip(". ")


def fmt_dur(d):
    if d is None:
        return "unknown"
    h, rem = divmod(d, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def write_outputs(out, source_title, videos, cache, split_words):
    tdir = out / "transcripts"
    tdir.mkdir(parents=True, exist_ok=True)
    for old in tdir.glob("*.md"):
        old.unlink()
    blocks, missing = [], []
    for i, v in enumerate(videos, 1):
        c = cache.get(v["id"])
        if not c:
            missing.append({"index": i, **v})
            continue
        md = (f"## {i:03d}. {v['title']}\n\n"
              f"- **URL:** https://www.youtube.com/watch?v={v['id']}\n"
              f"- **Duration:** {fmt_dur(v['duration'])}\n"
              f"- **Captions:** {c['language']} (via {c['method']})\n\n"
              f"{c['text']}\n")
        (tdir / f"{i:03d} - {safe(v['title'])}.md").write_text(md, encoding="utf-8")
        blocks.append(md)

    index = ["| # | Title | Length | Transcript |", "|---|---|---|---|"]
    for i, v in enumerate(videos, 1):
        ok = "yes" if v["id"] in cache else "**missing**"
        index.append(f"| {i:03d} | [{v['title'].replace('|', '/')}](https://www.youtube.com/watch?v={v['id']}) "
                     f"| {fmt_dur(v['duration'])} | {ok} |")
    header = (f"# {source_title}: transcripts\n\n"
              f"*{len(blocks)} of {len(videos)} videos have transcripts. "
              f"Generated {time.strftime('%Y-%m-%d')}. Auto-captions may contain misheard words.*\n\n"
              + "\n".join(index) + "\n\n---\n\n")
    name = safe(source_title, 60).replace(" ", "_") or "youtube"
    parts = [[]]
    words = 0
    for b in blocks:
        n = len(b.split())
        if split_words and parts[-1] and words + n > split_words:
            parts.append([])
            words = 0
        parts[-1].append(b)
        words += n
    for old in out.glob(f"{name}_transcripts*.md"):
        old.unlink()
    for k, p in enumerate(parts, 1):
        suffix = f"_part{k}" if len(parts) > 1 else ""
        f = out / f"{name}_transcripts{suffix}.md"
        f.write_text((header if k == 1 else f"# {source_title}: transcripts (part {k})\n\n")
                     + "\n---\n\n".join(p), encoding="utf-8")
        print(f"wrote {f}  ({len(f.read_text(encoding='utf-8').split()):,} words)")
    (out / "missing.json").write_text(json.dumps(missing, indent=2, ensure_ascii=False), encoding="utf-8")
    return missing


# ---------------------------------------------------------------- main

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url", help="YouTube channel (@handle, /channel/..) or playlist URL")
    p.add_argument("--out", default="yt_transcripts_output", help="output folder")
    p.add_argument("--limit", type=int, default=0, help="max videos, newest first (0 = all)")
    p.add_argument("--min-minutes", type=float, default=0)
    p.add_argument("--max-minutes", type=float, default=0)
    p.add_argument("--include", help="regex; keep only titles matching it")
    p.add_argument("--exclude", help="regex; drop titles matching it (e.g. 'podcast|shorts|trailer')")
    p.add_argument("--langs", default="en,en-IN,en-US,en-GB,hi", help="caption language preference order")
    p.add_argument("--methods", default="apify,local,ytdlp", help="order of methods to try")
    p.add_argument("--max-usd", type=float, default=1.0, help="Apify spending cap per run (USD)")
    p.add_argument("--split-words", type=int, default=0,
                   help="split the combined file into parts of about this many words (0 = one file)")
    p.add_argument("--list-only", action="store_true", help="only list the selected videos, then stop")
    a = p.parse_args()

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    langs = [x.strip() for x in a.langs.split(",") if x.strip()]
    methods = [m.strip() for m in a.methods.split(",") if m.strip()]

    print("Listing videos...", flush=True)
    source_title, allv = list_videos(a.url)
    videos = select(allv, a)
    (out / "videos.json").write_text(json.dumps(videos, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{source_title}: {len(allv)} videos found, {len(videos)} selected")
    if a.list_only:
        for i, v in enumerate(videos, 1):
            print(f"{i:03d}  {fmt_dur(v['duration']):>8}  {v['title']}")
        return 0
    if not videos:
        print("Nothing selected - loosen the filters.")
        return 1

    cache_file = out / "cache.json"
    cache = json.loads(cache_file.read_text(encoding="utf-8")) if cache_file.exists() else {}

    def todo():
        return [v["id"] for v in videos if v["id"] not in cache]

    def save():
        cache_file.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")

    for method in methods:
        ids = todo()
        if not ids:
            break
        print(f"\n[{method}] {len(ids)} videos still need a transcript", flush=True)
        if method == "apify":
            token = os.environ.get("APIFY_TOKEN", "").strip()
            if not token:
                print("  skipped: APIFY_TOKEN is not set")
                continue
            try:
                for vid, (text, lang) in fetch_apify(ids, token, langs, a.max_usd).items():
                    cache[vid] = {"text": text, "language": lang, "method": "apify"}
            except urllib.error.HTTPError as e:
                print(f"  apify failed: HTTP {e.code} {e.read().decode('utf-8', 'ignore')[:200]}")
            except Exception as e:
                print(f"  apify failed: {e}")
            save()
        elif method in ("local", "ytdlp"):
            fetch = fetch_local if method == "local" else fetch_ytdlp
            blocked = 0
            for n, vid in enumerate(ids, 1):
                try:
                    text, lang = fetch(vid, langs)
                    cache[vid] = {"text": text, "language": lang, "method": method}
                    save()
                    blocked = 0
                    print(f"  {n}/{len(ids)} ok {vid}", flush=True)
                except Blocked as e:
                    blocked += 1
                    print(f"  {n}/{len(ids)} BLOCKED {vid} ({e})", flush=True)
                    if blocked >= 2:
                        print(f"  YouTube is blocking this IP - stopping [{method}] to avoid a longer ban.")
                        break
                    time.sleep(30)
                except Exception as e:
                    print(f"  {n}/{len(ids)} failed {vid}: {str(e).splitlines()[0][:120] if str(e) else type(e).__name__}", flush=True)
                time.sleep(random.uniform(3, 7))
        else:
            print(f"  unknown method '{method}', skipped")

    print()
    missing = write_outputs(out, source_title, videos, cache, a.split_words)
    print(f"\nDone: {len(videos) - len(missing)}/{len(videos)} transcripts. "
          f"Per-video files in {out / 'transcripts'}")
    if missing:
        print(f"{len(missing)} missing (see {out / 'missing.json'}). Re-run the same command later to retry.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## 6. Commands

Replace `python` with the venv path from Section 4.

```bash
# 1) Preview the selection (no downloads)
python yt_transcripts.py "https://www.youtube.com/@ThinkSchool" --limit 200 --min-minutes 10 --max-minutes 40 --exclude "podcast|IBP|masterclass|announcement" --list-only

# 2) Full run (uses Apify first if APIFY_TOKEN is set, then the free methods)
python yt_transcripts.py "https://www.youtube.com/@ThinkSchool" --limit 200 --min-minutes 10 --max-minutes 40 --exclude "podcast|IBP|masterclass|announcement" --out thinkschool

# 3) A playlist, all videos
python yt_transcripts.py "https://www.youtube.com/playlist?list=PLxxxxxxxx" --out my_playlist

# 4) Free methods only
python yt_transcripts.py "<URL>" --limit 20 --methods local,ytdlp

# 5) For NotebookLM (500k-word limit per source): split the combined file into parts
python yt_transcripts.py "<URL>" --limit 200 --split-words 400000

# 6) Resume or retry later: run exactly the same command again. Cached videos are skipped.
```

| Option | Meaning | Default |
|---|---|---|
| `--limit N` | maximum number of videos, newest first (0 = all) | 0 |
| `--min-minutes` / `--max-minutes` | length filter | off |
| `--include` / `--exclude` | regex on the title (case-insensitive) | off |
| `--langs` | caption language preference order | `en,en-IN,en-US,en-GB,hi` |
| `--methods` | order of methods to try | `apify,local,ytdlp` |
| `--max-usd` | Apify spending cap per run of 100 videos | 1.0 |
| `--split-words` | split the combined file into parts of about N words | 0 (one file) |
| `--out` | output folder | `yt_transcripts_output` |
| `--list-only` | show the selection and stop | off |

**Output folder:**
```
<out>/
  <Channel or Playlist>_transcripts.md   ← combined file: index table + every transcript
  transcripts/001 - <title>.md ...       ← one file per video (URL, duration, caption language, full text)
  videos.json                            ← the selected list
  missing.json                           ← videos with no transcript, and why
  cache.json                             ← progress cache (keep it so you can resume)
```

---

## 7. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `IpBlocked` / `RequestBlocked` | YouTube blocked the transcript endpoint for this IP | Use Apify, a phone hotspot, or wait a few hours. Don't retry in a loop. |
| `HTTP Error 429: Too Many Requests` | same, on yt-dlp's route | same |
| `apify failed: HTTP 401` | wrong or missing token | copy the token again from Apify → Settings → API & Integrations |
| `apify failed: HTTP 402` or the run stops early | no Apify credit, or `--max-usd` reached | add credit or raise `--max-usd` |
| `Sign in to confirm your age` / missing age-restricted videos | YouTube requires a signed-in account | expected; skip them, or copy the transcript by hand from YouTube (**…more → Show transcript**) |
| `no captions found` / `TranscriptsDisabled` | the video has no captions | expected; it needs real speech-to-text (e.g. Whisper), which is outside this runbook |
| `0 videos found` | private or wrong URL, or a tab URL like `/playlists` | use the channel's main URL or a `playlist?list=` URL |
| `ModuleNotFoundError: yt_dlp` | packages installed outside the venv | install and run with the venv's Python (Section 4) |
| listing suddenly fails | YouTube changed its site | `python -m pip install -U yt-dlp "youtube-transcript-api>=1.2.4,<1.3"` |

---

## 8. Lessons from the first real run (Think School, 200 videos, Oct 2026)

- The GitHub tool we first looked at (`roundyyy/yt-bulk-subtitles-downloader`) works by sending traffic through about 300 scraped free proxies. We rejected it for safety. This script uses the same two core libraries without proxies.
- The home IP was **already blocked** by YouTube before the first request. That's common, and it's why Apify is the main route for bulk jobs.
- The bulk download used the **Apify connector inside Claude**, not this script. The script was written on 6 Oct 2026, after the download, from that experience. Settings: actor `johnvc/YoutubeTranscripts`, up to 100 video URLs per run, languages `en` and `hi`, output `text`, max charge $0.10 per run. There were 3 runs: two parallel runs of 100 videos (about 2 minutes each), then 24 more videos after the list was rebuilt. The total cost was a few cents. 199 of 200 worked; the one failure was age-restricted.
- The script's own Apify step has only been checked with a fake token (HTTP 401). Test it with `--limit 5` before a big job.
- Listing videos with yt-dlp kept working even while transcript downloads were blocked.
- Filtering on title and length (10 to 40 min, excluding `podcast|IBP|masterclass|announcement`) separated the case-study videos from podcasts and announcements well. Always dry-run with `--list-only` and check the titles.
- About 680,000 words for 199 videos of around 20 minutes. Claude Projects can hold that because it searches large uploads, but NotebookLM needs `--split-words 400000`.

*Use the transcripts for personal research and analysis, and respect the creators' copyright and YouTube's terms.*

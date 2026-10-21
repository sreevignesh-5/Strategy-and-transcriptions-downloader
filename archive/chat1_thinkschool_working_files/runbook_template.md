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
2. **Check Python 3.9 or newer.** Use `python --version`, or `python3` on macOS/Linux. If it's missing, ask the user to install it from python.org. Don't install it silently.
3. **Create a project folder with a virtual environment** (Section 4), then install exactly two packages: `yt-dlp` and `youtube-transcript-api`.
4. **Write the script from Section 5** to `yt_transcripts.py`, exactly as given. Don't rewrite it.
5. **Dry-run the selection first** with `--list-only`. Show the user how many videos were picked and the first few titles. Adjust the filters until the user is happy.
6. **Apify (optional).** If the user has an Apify token, set it as the `APIFY_TOKEN` environment variable for the run command only. Never write it into a file and never print it. Before running, state the expected cost (about $0.01–0.05 per 100 videos) and keep `--max-usd` as a spending cap.
7. **Run the full command** (Section 6). For more than 50 videos without Apify, run it in the background, because the local methods pause 3–7 seconds between videos.
8. **If videos are missing at the end,** read `missing.json` and report why. Don't loop retries. Re-running the same command later resumes from the cache.
9. **Report back** with the output paths, how many videos succeeded vs were selected, word counts, and the missing list.

**Hard rules (these come from real failures, see Section 8):**
- ❌ Don't use free or public proxy lists. They're untrusted servers handling your traffic.
- ❌ Don't use browser cookies (`--cookies-from-browser`). That risks the user's Google account.
- ❌ If YouTube blocks the IP (`IpBlocked`, `RequestBlocked`, `HTTP 429`), stop the local methods. The script does this automatically after 2 blocks. Don't retry in a loop, because hammering makes the ban longer. Use Apify, a different network, or wait a few hours.
- ❌ Don't start parallel downloads from the local IP.
- ✅ Age-restricted and caption-less videos are expected failures. List them; don't try to work around them.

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
| Speed | about 5–10 s per video (deliberate pauses) | 100 videos in about 2 minutes |
| Risk | YouTube often blocks home IPs after a burst, sometimes before you start | None for your IP |
| Needs | nothing | free account at apify.com → Settings → **API & Integrations** → copy the Personal API token |

**Recommendation:** use the free methods for fewer than about 30 videos, and Apify for anything bigger. With the default `--methods apify,local,ytdlp`, Apify does the bulk and the free methods retry anything it missed.

Set the token for one terminal session only:

- **Windows PowerShell:** `$env:APIFY_TOKEN = "apify_api_xxxxx"`
- **Windows cmd:** `set APIFY_TOKEN=apify_api_xxxxx`
- **macOS / Linux:** `export APIFY_TOKEN=apify_api_xxxxx`

---

## 4. Setup (one time)

**Windows (PowerShell):**
```powershell
mkdir yt_transcripts; cd yt_transcripts
python -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install yt-dlp youtube-transcript-api
```
Run the script with `.\.venv\Scripts\python yt_transcripts.py ...`

**macOS / Linux:**
```bash
mkdir yt_transcripts && cd yt_transcripts
python3 -m venv .venv
./.venv/bin/python -m pip install --upgrade pip
./.venv/bin/python -m pip install yt-dlp youtube-transcript-api
```
Run the script with `./.venv/bin/python yt_transcripts.py ...`

If Windows shows garbled titles in the console, set `$env:PYTHONIOENCODING="utf-8"` first. The output files are always UTF-8 either way.

---

## 5. The script: save as `yt_transcripts.py`

Tested on Windows 11 with Python 3.14, yt-dlp 2026.08 and youtube-transcript-api 1.2.4. It uses only the Python standard library plus those two packages.

```python
__SCRIPT__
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
| `--list-only` | show the selection and stop | — |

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
| listing suddenly fails | YouTube changed its site | `python -m pip install -U yt-dlp youtube-transcript-api` |

---

## 8. Lessons from the first real run (Think School, 200 videos, Oct 2026)

- The GitHub tool we first looked at (`roundyyy/yt-bulk-subtitles-downloader`) works by sending traffic through about 300 scraped free proxies. We rejected it for safety. This script uses the same two core libraries without proxies.
- The home IP was **already blocked** by YouTube before the first request. That's common, and it's why Apify is the main route for bulk jobs.
- Apify processed 200 videos in two parallel runs of about 2 minutes each, for a few cents in total. 199 of 200 worked; the one failure was age-restricted.
- Listing videos with yt-dlp kept working even while transcript downloads were blocked.
- Filtering on title and length (10–40 min, excluding `podcast|IBP|masterclass|announcement`) separated the case-study videos from podcasts and announcements well. Always dry-run with `--list-only` and check the titles.
- About 680,000 words for 199 videos of around 20 minutes. Claude Projects can hold that because it searches large uploads, but NotebookLM needs `--split-words 400000`.

*Use the transcripts for personal research and analysis, and respect the creators' copyright and YouTube's terms.*

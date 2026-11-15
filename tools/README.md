# Tools: how to get transcripts again (and make script PDFs)

Pick the tool by the job:

| Tool | Use for | Speed | Accuracy |
|---|---|---|---|
| `youtube_captions/` (section 1) | Channels with YouTube captions (English, Hindi, auto-captions). Example: Think School | Minutes for 200 videos | As good as YouTube's captions |
| `tanglish_whisper/` (section 2) | Tamil/Tanglish videos with no usable captions. Example: NukeIt | About 1-2 min per video on a GPU | High: music removed, loops repaired, gaps re-checked |
| `transcribe_skill/` (section 3) | Any single video or reel (Instagram, X, TikTok, YouTube...), any language | Depends on length (runs on the CPU) | Good for clear speech; not tuned for Tanglish |
| `make_script_pdf.py` (section 4) | A PDF of a reel script, in the approved Reel 1 style | Seconds | Same look as Reel 1 |
| `refresh_youtube_stats.py` (section 5, optional) | Fresh views, likes and comments for the 13 NukeIt long videos | 1 to 2 min | Live YouTube numbers |

**How to run the commands:**
- Run every command from the **repo root** (the folder that contains `CLAUDE.md`).
- The commands are written for Git Bash (what Claude uses on Windows) and the Mac/Linux Terminal.
- On Windows the Python path is `.venv/Scripts/python`. On Mac/Linux, use `.venv/bin/python`.
- Before anything is deleted or any paid service (Apify) is used, Claude asks the user first.

---

**No NVIDIA card (for example an AMD PC)?** Rent a cloud GPU for under $5 a run: see [`cloud_gpu/README.md`](cloud_gpu/README.md). Batched mode (`WHISPER_BATCH`) was tested on 23 Oct 2026 and **lost words on Tamil speech**, so keep normal mode. For speed, use a bigger GPU (RunPod) instead.

## 0. One-time setup

| Computer | Command |
|---|---|
| Windows | `powershell -ExecutionPolicy Bypass -File tools/setup_windows.ps1` |
| Mac / Linux | `bash tools/setup_mac_linux.sh` |

**Optional: API keys for the topic finder (Reddit and our Instagram).** On the PC that will run it, the user runs `powershell -ExecutionPolicy Bypass -File tools/set_api_keys.ps1` and types the keys; the input is hidden. They are saved as that Windows user's environment variables, never in the repo. Then open a new terminal. `-Check` shows which keys are set, without the values. On Mac or Linux, add `export REDDIT_CLIENT_ID=...` lines (and the others) to `~/.zshrc` or `~/.bashrc`. How to get the keys: `.claude/skills/nukeit-topic-finder/references/api_setup.md`. Claude never asks for, types or saves the keys.

**Requirements:**
- **Python 3.14** (tested with 3.14.2). Versions 3.10 to 3.14 are accepted. Do not use 3.15 or newer until the packages support it.
  - Windows: install the Python install manager from https://www.python.org/downloads/, then run `py install 3.14`. The setup script uses `py -3.14` by itself when it exists.
  - Mac: install Homebrew first (https://brew.sh), then run `brew install python@3.14 ffmpeg`.
- **ffmpeg.** The Windows setup installs it with winget. Mac: `brew install ffmpeg`. Ubuntu/Debian: `sudo apt install ffmpeg`.
- About 12 GB of free disk while you work.
- Internet.

An NVIDIA GPU is strongly recommended for Whisper. Without one, it falls back to the CPU and should still work, but much more slowly (this fallback has not been tested; see "Testing status").

**What setup creates (on your disk only, never on GitHub):**
- `.venv/`: yt-dlp, youtube-transcript-api, faster-whisper, the NVIDIA libraries, and the PDF tools (reportlab, pypdf). About 2.4 GB.
- `.venv-demucs/`: PyTorch and Demucs. About 4.4 GB.

**If setup stops,** it prints `SETUP STOPPED` and the step that failed. Show that message to Claude. Setup does not continue after a failed step.

**First run downloads the models** to `~/.cache/huggingface/hub` (Windows: `C:\Users\<you>\.cache\huggingface\hub`):
- Whisper large-v3 (`Systran/faster-whisper-large-v3`): about 3 GB, for section 2;
- Whisper medium: about 1.5 GB, for section 3;
- HTDemucs: about 80 MB.

### Exact versions (if a fresh install breaks)

The normal install (`requirements.txt`) uses version ranges, so it picks up newer packages. If a newer package breaks something, use the lock files instead:

- `tools/requirements-lock.txt`: the exact `.venv` packages that worked in Oct 2026.
- `tools/requirements-demucs-lock.txt`: the exact `.venv-demucs` packages.
- They were saved with `pip freeze` on the old laptop (Windows 11, Python 3.14.2, NVIDIA GPU) before its environments were deleted.

```bash
.venv/Scripts/python -m pip install -r tools/requirements-lock.txt
.venv-demucs/Scripts/python -m pip install -r tools/requirements-demucs-lock.txt --extra-index-url https://download.pytorch.org/whl/cu128
```

Notes:
- The second line needs the PyTorch address because the lock has the NVIDIA build of torch (`torch==2.11.0+cu128`).
- The lock files are for Windows. The main lock includes NVIDIA packages that do not exist for Mac. On a Mac, use the normal requirements files.

---

## 1. YouTube captions tool (`tools/youtube_captions/`)

Full guide: [`youtube_captions/YouTube_Transcript_Runbook.md`](youtube_captions/YouTube_Transcript_Runbook.md).

```bash
# The Think School selection: latest 200 videos, 10-40 min, no podcasts, IBP, masterclasses or announcements.
# 1) Preview first (nothing is downloaded):
.venv/Scripts/python tools/youtube_captions/yt_transcripts.py "https://www.youtube.com/@ThinkSchool/videos" --limit 200 --min-minutes 10 --max-minutes 40 --exclude "podcast|IBP|masterclass|announcement" --list-only
# 2) Full run:
.venv/Scripts/python tools/youtube_captions/yt_transcripts.py "https://www.youtube.com/@ThinkSchool/videos" --limit 200 --min-minutes 10 --max-minutes 40 --exclude "podcast|IBP|masterclass|announcement" --out thinkschool_run
```

**Methods are tried in order:**
1. `apify` runs in the cloud and needs the `APIFY_TOKEN` environment variable. 200 videos cost a few cents; cap the spend with `--max-usd` (default $1).
2. `local` uses youtube-transcript-api.
3. `ytdlp` downloads captions with yt-dlp.

**Other features:**
- **Resume:** it skips videos it has already fetched.
- **Block safety:** the local methods stop by themselves after 2 YouTube blocks.
- **Preview:** `--list-only` shows which videos would be fetched.

### Apify: how to get access

Apify is a paid cloud service (a few cents per 200 videos). It needs the user's own Apify account at apify.com. That login is separate from Claude, so a new Claude account must set it up again. Claude states the cost and gets a yes before every Apify run.

**Option A: the Apify connector in Claude (no token needed).** This is how the Oct 2026 Think School download was actually done.
- In the Claude app: Settings > Connectors > Apify, then sign in with the user's Apify account.
- Claude then runs the actor `johnvc/YoutubeTranscripts` itself, with the same settings as before:
  - up to 100 video URLs per run;
  - languages `en` and `hi`;
  - output `text`;
  - max charge $0.10 per run.
- The Oct 2026 job took 3 runs (100 + 100 + 24 videos). Claude then saved the results in the same Markdown layout as the script.
- The same connector ran `apify/instagram-reel-scraper` for the reel research in chat 3 (20 Oct 2026): NukeIt's @nuke.it._ (up to 80 reels, cap $1) and 8 benchmark accounts (up to 30 reels each, cap $2).

**Option B: an Apify token for the script.**
- Get the token: apify.com > Settings > API & Integrations > copy the Personal API token.
- The user types it into their own terminal for that session only:
  - Windows PowerShell: `$env:APIFY_TOKEN="..."`
  - Mac/Linux: `export APIFY_TOKEN=...`
- Never write the token into a file, never print it, never commit it.

**Test first:** the script's Apify step was only tested to an HTTP 401 with a fake token. It has never run with a real token. On the first real use, run with `--limit 5` and check that 5 transcripts arrive before a big job.

**Safety rules:**
- Never use free proxy lists or `--cookies-from-browser`.
- If you see IpBlocked or HTTP 429, stop, then wait, change network, or use Apify.

---

### A whole channel's captions and stats (`tools/youtube_captions/channel_captions.py`, added 10 Nov 2026)
```bash
python tools/youtube_captions/channel_captions.py "https://www.youtube.com/@<channel>/videos" channels/<folder> --list-only   # preview
python tools/youtube_captions/channel_captions.py "https://www.youtube.com/@<channel>/videos" channels/<folder> --sleep 8      # fetch
```
- yt-dlp only, no cookies or proxies; resumable; stops at once on HTTP 429 or a bot check and keeps what it saved.
- Writes `data/video_list.tsv`, `data/video_meta.json` (date, views, likes, comments) and `transcripts/longform/<date>_<id>.txt` ("[m:ss] text").
- The same script runs on GitHub's servers through `.github/workflows/yt-captions.yml` (edit a file in `tools/youtube_captions/requests/`). On 10 Nov 2026 YouTube blocked both cloud servers; a home PC is the most reliable place to run it.

## 2. Tanglish Whisper pipeline (`tools/tanglish_whisper/`)

**Why this pipeline exists:** NukeIt's videos have background music and Tamil-English mixing. Plain Whisper either translated the speech into English, looped ("Naan Naan Naan…"), or silently dropped speech. Each step below fixes one of those problems.

Working files go in `work/`, which Git ignores. Final text goes in `channels/nukeit/transcripts/`.

### Step 1: List the videos and download the audio

```bash
mkdir -p work/audio
# id <TAB> seconds <TAB> title, for every long-form video on the channel.
# The UTF-8 settings keep the rupee sign, emojis and curly quotes in titles (Windows otherwise breaks them).
PYTHONIOENCODING=utf-8 .venv/Scripts/python -m yt_dlp --flat-playlist --encoding utf-8 --print "%(id)s	%(duration)s	%(title)s" "https://www.youtube.com/@NukeIt_Official/videos" > work/videos.tsv
# Keep only the rows you want in work/videos.tsv, then:
cut -f1 work/videos.tsv | sed 's#^#https://www.youtube.com/watch?v=#' > work/urls.txt
# Download the audio, with the pauses that were tested in Oct 2026 (5 to 10 s between videos):
PYTHONIOENCODING=utf-8 .venv/Scripts/python -m yt_dlp -f "bestaudio[ext=m4a]/bestaudio" --sleep-interval 5 --max-sleep-interval 10 -o "work/audio/%(id)s.%(ext)s" -a work/urls.txt
```

Notes:
- The separator inside `--print` is a real TAB character.
- `channels/nukeit/data/longform_video_list.tsv` is the list we used in Oct 2026.
- `work/videos.tsv` is scratch, and the cleanup deletes it. To keep a list, copy it into `channels/nukeit/data/`.

### Step 2: Remove the background music (Demucs)

```bash
.venv-demucs/Scripts/python tools/tanglish_whisper/separate_vocals.py work/audio work/vocals
```

This writes a clean, voice-only `work/vocals/<id>.wav`. It takes about 30-60 s per video on a GPU.

### Step 3: Transcribe the Tamil (Whisper large-v3)

```bash
.venv/Scripts/python tools/tanglish_whisper/transcribe_tamil.py work/vocals work/videos.tsv channels/nukeit/transcripts/longform_tamil_script_whisper
```

This writes `<id>.json` (segments) and `<id>.txt` (`[m:ss]` lines in Tamil script). Each run prints how many seconds of speech are still uncovered; it should be 0.

On Linux with an NVIDIA GPU, set `LD_LIBRARY_PATH` first (see "Known pitfalls").

**Key settings in `transcribe_tamil.py` (don't change them without testing):**
- `language="ta"` with **no** prompt or hotwords. English hints make Whisper translate instead of transcribe.
- `compression_ratio_threshold=2.8`. Tamil text normally scores 1.8-2.5, while a loop scores about 4.5.
- `no_speech_threshold=None`. Otherwise Whisper threw away a real 34-second explanation.
- Loop repair: any looped segment is re-transcribed in 12-second clips.
- Gap fill: any speech that VAD detects but the transcript doesn't cover is re-transcribed.

### Step 4: Convert to Roman-script Tanglish

Ask Claude:

> "Convert each new file in channels/nukeit/transcripts/longform_tamil_script_whisper/ to Tanglish, following tools/tanglish_whisper/TANGLISH_INSTRUCTIONS.md. Write the results to channels/nukeit/transcripts/longform_tanglish/<id>.txt."

Notes:
- In the instructions file, `raw/` means the Whisper folder and `tanglish/` means the Tanglish folder.
- Song lyrics are never written out. Each lyric line becomes `[song lyrics - not transcribed]` (rule 10).
- Then ask Claude to run the 4 checks in "Check before saving" on each file. This script does checks (a) to (c) and prints the counts for (d):

```bash
.venv/Scripts/python tools/tanglish_whisper/check_tanglish.py channels/nukeit/transcripts/longform_tamil_script_whisper channels/nukeit/transcripts/longform_tanglish
```

### Step 5 (optional): Build combined Markdown files

```bash
.venv/Scripts/python tools/tanglish_whisper/build_md.py work/videos.tsv channels/nukeit/transcripts/longform_tamil_script_whisper channels/nukeit/transcripts/longform_tanglish channels/nukeit/transcripts/combined "NukeIt"
```

The output goes to `channels/nukeit/transcripts/combined/` so that it is saved to GitHub. Never put a finished file in `work/`: Git ignores that folder and the cleanup deletes scratch files there. (`build_md.py` has not been run yet; see "Testing status".)

### Step 6: Save, then clean up

1. Ask Claude to "save my work to GitHub".
2. Then clean up as shown in section 6.

---

## 3. Any single video or reel, any language (`tools/transcribe_skill/`)

Use this for one Instagram reel, X/Twitter, TikTok, Facebook, Vimeo or YouTube video, in English or any other language. For long Tamil NukeIt videos, use section 2 instead: it is much more accurate for Tanglish.

**What it does:** it downloads only the audio with yt-dlp, then transcribes it with faster-whisper (model `medium`, on the CPU). It prints the transcript on the screen.

**Needs:**
- the `.venv` from section 0;
- ffmpeg;
- PyAV below version 16 (already pinned in `requirements.txt`). If you install the packages some other way, also run `pip install "av<16"`.
- The first run downloads Whisper medium (about 1.5 GB).

**Run:**

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python tools/transcribe_skill/scripts/transcribe_url.py "<URL>" --model medium --timestamps
```

- Leave out `--timestamps` to get plain paragraphs instead of `[m:ss]` lines.
- Claude saves the result as `other/<platform>_<id>_transcript.md`, in the same layout as `other/instagram_reel_DeLw2M6mx8n_transcript.md` (URL, duration, language, why it was made), then saves it to GitHub.

**Rules:**
- Never use browser cookies, a login or a password.
- If the site says a login is needed (Instagram sometimes does), stop and tell the user. The user can download the video themselves and give Claude the file instead.

**To use it as a Claude skill on a new computer:** copy the folder `tools/transcribe_skill/` to `~/.claude/skills/transcribe/` (Windows: `C:\Users\<you>\.claude\skills\transcribe\`) and restart Claude. Then you can just say "transcribe <URL>". Details: [`transcribe_skill/README.md`](transcribe_skill/README.md).

---

## 4. Script PDFs (`tools/make_script_pdf.py`)

Makes a PDF of a reel script that looks exactly like the approved Reel 1 PDF. Make the PDF only after the user has approved the script text, and never change the words of an approved script.

```bash
# Check: rebuild Reel 1 into a test file (same 2 pages as the approved PDF).
# Never overwrite the approved Reel1_Anirudh_Hukum_Script.pdf.
.venv/Scripts/python tools/make_script_pdf.py channels/nukeit/scripts/reels/Reel1_Anirudh_Hukum_Script.md work/Reel1_check.pdf --title "Reel 1: Who owns Hukum?"
# A new script:
.venv/Scripts/python tools/make_script_pdf.py channels/nukeit/scripts/reels/<Script>.md channels/nukeit/scripts/reels/<Script>.pdf --title "Reel N: <short title>"
```

**What it does with the script file:**
- It skips the `# Title` line, the `**Status:**` line and the `---` lines.
- It stops at the first `## ` section (fact notes, playbook notes, sources), so those are not in the PDF.
- `Hook`, `Layer N: ...`, `Payoff` and `CTA` become bold headings with no colour.
- Speaker names are bold. "Host" is printed as "Prabha" (change with `--host-name`).
- Screen notes like `*[Screen: ...]*` are left out. Add `--keep-screen-notes` to print them in grey.

**Options:** `--title` (default: the file's `# ` heading), `--subtitle` (default: "NukeIt · Prabha & Swetha skit"), `--host-name`, `--keep-screen-notes`, `--font` / `--font-bold` (your own .ttf files).

**Look:**
- A4 page, 20 mm side margins, 18 mm top and bottom margins.
- Title 18 pt bold. Subtitle 10 pt grey (#5b6367).
- Headings 14 pt bold. Body 12.5 pt on 19 pt lines (#15181a).

**Fonts:** Segoe UI on Windows; on a Mac, Arial Unicode or Arial; on Linux, DejaVu Sans. It only uses a font that has the rupee sign (₹). If it finds none, it writes "Rs." instead and prints a warning.

---

## 5. Refresh NukeIt YouTube stats (optional, `tools/refresh_youtube_stats.py`)

`docs/STATS.md` is a snapshot from Oct 2026. To get fresh numbers before quoting them in a pitch:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python tools/refresh_youtube_stats.py
```

- It reads the video ids from `channels/nukeit/data/longform_video_list.tsv`.
- It asks YouTube for each video's details with yt-dlp (nothing is downloaded), waiting 3 to 7 s between videos.
- It stops at once if YouTube starts blocking (HTTP 429).
- It writes a new file, `channels/nukeit/data/video_meta_<today>.json`. The Oct 2026 snapshot `video_meta.json` is never overwritten.
- Then ask Claude to update `docs/STATS.md` from the new file, and save to GitHub.

---

## 6. Clean up when done (free disk space)

First ask Claude to "save my work to GitHub". The cleanup scripts stop without deleting anything if any change is not saved or not pushed, if GitHub cannot be reached, or if git is missing.

| Computer | Command |
|---|---|
| Windows | `powershell -ExecutionPolicy Bypass -File tools/cleanup_windows.ps1` |
| Mac / Linux | `bash tools/cleanup_mac_linux.sh` |

**Deleted by default (all of it rebuilds itself):**
- `.venv/` (about 2.4 GB) and `.venv-demucs/` (about 4.4 GB). Run setup again to rebuild them.
- `__pycache__` folders.
- Scratch files in `work/` (video lists, logs, temporary output). Never audio.

**Never deleted by default:**
- **Audio and vocals.** The user decided on 21 Oct 2026 to keep them. They are not on GitHub, and re-making the vocals means a full Demucs re-run. This covers:
  - `work/audio/`, `work/vocals/`, `audio/` and `vocals/`;
  - every audio or video file (.mp3, .m4a, .wav, .mp4 and similar), wherever it is in `work/`.
- **Anything outside the repo folder.** The scripts never touch it. This includes the user's kept audio on the old laptop:
  - `Desktop\Transcription download\audio\` (13 .m4a files and urls.txt);
  - `Desktop\Transcription download\vocals\` (13 Demucs .wav files);
  - `Downloads\Nuke assets\auidos\` (12 long-form MP3s).
- The AI models and pip's download cache (unless the options below are used).

**Options (the scripts never ask questions, so Claude must ask the user first):**

| Windows | Mac / Linux | What it adds | Ask the user first? |
|---|---|---|---|
| `-DryRun` | `--dry-run` | Only lists what would be deleted. Nothing is deleted. Good for showing the user first. | No |
| `-DeleteModels` | `--delete-models` | Deletes the AI models (about 4.4 GB). They download again when needed. | Yes, a clear yes |
| `-PurgePipCache` | `--purge-pip-cache` | Empties pip's download cache (it was about 4.8 GB on the old laptop). Packages download again on the next setup. | Yes, a clear yes |
| `-DeleteAudio` | `--delete-audio` | Deletes `work/` completely, plus `audio/` and `vocals/`, including the audio files. | Yes, and only if the user clearly asks for it |

Example (Windows): `powershell -ExecutionPolicy Bypass -File tools/cleanup_windows.ps1 -DryRun`

---

## Testing status (21 Oct 2026)

Tell the user honestly what has and has not been tested.

**Tested end to end (real runs):**
- `yt_transcripts.py`: video listing, and the `local` and `ytdlp` methods (6 Oct 2026, Windows 11, Python 3.14).
- The Tanglish pipeline, Steps 1 to 3 (download, Demucs, Whisper large-v3), on the old laptop's NVIDIA RTX 4050 GPU (20 Oct 2026), plus the Step 4 conversions by Claude. These runs used the old laptop's folder paths (`audio/`, `vocals/`, `raw/`), not the repo paths shown above.
- The transcribe skill (section 3) on the Instagram reel DeLw2M6mx8n (8 Oct 2026), as the user's own laptop skill. The repo copy is the same script, but it has not been run from this repo yet.
- `make_script_pdf.py` (21 Oct 2026, Windows): it rebuilt Reel 1 with the same 2 pages, page break, fonts and words as the approved PDF (only 3 quote marks differ, because the .md file uses straight quotes). The "no rupee font" fallback was also tried. The Mac and Linux fonts were not tested.
- `tanglish_whisper/check_tanglish.py` (21 Oct 2026): all 7 Tanglish files in the repo pass.

**Only syntax-checked (never run for real):**
- The repo-path edits in the Python tools.
- The CPU fallback in `transcribe_tamil.py` (no run on a machine without an NVIDIA GPU).
- `build_md.py` (Step 5).
- `refresh_youtube_stats.py` (new on 21 Oct 2026).
- The setup and cleanup scripts. They have never run on a fresh machine. A new-account check on 21 Oct 2026 found bugs in them (audio deleted by default, a question prompt that cannot work when Claude runs it, unpushed commits not caught, weak Python checks). Those were fixed on 21 Oct 2026, but only syntax-checked after the fix.
- Nothing has been run on a Mac or Linux machine.

**Apify:** the script's Apify step was tested only as far as an HTTP 401 with a fake token. The real Oct 2026 Apify runs used the Claude connector (section 1). Run `--limit 5` first.

**First use on a new computer:** run the setup, then try Prompt 6 in `docs/STARTER_PROMPTS.md` on one short video before a big job.

---

## Known pitfalls (already solved; keep them solved)

| Symptom | Cause | Fix |
|---|---|---|
| `AttributeError ... metadata_errors` | PyAV 16 | Use `av<16` (pinned in requirements.txt) |
| `cublas64_12.dll` / `cudnn` not found (Windows) | GPU DLLs not on PATH | `transcribe_tamil.py` adds the venv's `nvidia/*/bin` folders itself; re-run setup |
| `libcublas` / `libcudnn` not found (Linux + NVIDIA) | Linux needs the library path set before Python starts | Run the `LD_LIBRARY_PATH` line below before Step 3 |
| Tamil comes out in English | A prompt or hotwords were added | Remove them |
| "Naan Naan Naan…" repeated | Whisper loop | Loop repair (already built in) |
| Missing chunks of speech | `no_speech_threshold` | Keep it at `None`; the gap fill catches the rest |
| torchaudio load/save errors | torchaudio I/O backend | `separate_vocals.py` uses ffmpeg and soundfile instead |
| Garbled characters in a Windows console, or a crash reading `videos.tsv` | cp1252 console and output | Set `PYTHONIOENCODING=utf-8` and use `--encoding utf-8` (Step 1) |
| Setup says the Python version is wrong | Python 3.15+ or older than 3.10 | Install Python 3.14 (section 0) |
| A package install fails after a new release | A newer package broke something | Use the lock files ("Exact versions", section 0) |
| Instagram asks for a login | Instagram limits anonymous downloads | Stop and ask the user; never use cookies (section 3) |

**Linux + NVIDIA only** (not tested, because no Linux machine was used). Run this in the same terminal before Step 3:

```bash
export LD_LIBRARY_PATH="$(ls -d "$PWD"/.venv/lib/python3*/site-packages/nvidia/*/lib | paste -sd: -)${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
```

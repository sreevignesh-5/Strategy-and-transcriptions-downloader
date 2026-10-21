# Tools: how to get transcripts again

There are two tools. Pick by language:

| Tool | Use for | Speed | Accuracy |
|---|---|---|---|
| `youtube_captions/` | Channels with YouTube captions (English, Hindi, auto-captions). Example: Think School | Minutes for 200 videos | As good as YouTube's captions |
| `tanglish_whisper/` | Tamil/Tanglish videos with no usable captions. Example: NukeIt | About 1-2 min per video on a GPU | High: music removed, loops repaired, gaps re-checked |

Run every command from the **repo root** (the folder that contains `CLAUDE.md`).

---

## 0. One-time setup

| Computer | Command |
|---|---|
| Windows | `powershell -ExecutionPolicy Bypass -File tools\setup_windows.ps1` |
| Mac / Linux | `bash tools/setup_mac_linux.sh` |

**Requirements:**
- Python 3.10+ (tested on 3.14);
- ffmpeg (the setup installs it on Windows using winget);
- about 12 GB of free disk while you work;
- internet.

An NVIDIA GPU is strongly recommended for Whisper. Without one, it falls back to the CPU and is about 10x slower.

**What setup creates (on your disk only, never on GitHub):**
- `.venv/`: yt-dlp, youtube-transcript-api, faster-whisper and the NVIDIA libraries. About 2.4 GB.
- `.venv-demucs/`: PyTorch and Demucs. About 4.4 GB.

**First run downloads the models** to `~/.cache/huggingface/hub` (Windows: `C:\Users\<you>\.cache\huggingface\hub`):
- Whisper large-v3 (`Systran/faster-whisper-large-v3`): about 3 GB;
- HTDemucs: about 80 MB.

On Windows below, the Python path is `.venv\Scripts\python`. On Mac/Linux, use `.venv/bin/python`.

---

## 1. YouTube captions tool (`tools/youtube_captions/`)

Full guide: [`youtube_captions/YouTube_Transcript_Runbook.md`](youtube_captions/YouTube_Transcript_Runbook.md).

```bash
# Example: latest 200 videos, 10-40 min, no podcasts
.venv/Scripts/python tools/youtube_captions/yt_transcripts.py "https://www.youtube.com/@ThinkSchool/videos" --limit 200 --min-minutes 10 --max-minutes 40 --exclude podcast --out thinkschool_run
```

**Methods are tried in order:**
1. `apify` runs in the cloud and needs the `APIFY_TOKEN` environment variable. 200 videos cost a few cents; cap the spend with `--max-usd` (default $1).
2. `local` uses youtube-transcript-api.
3. `ytdlp` downloads captions with yt-dlp.

**Other features:**
- **Resume:** it skips videos it has already fetched.
- **Block safety:** the local methods stop by themselves after 2 YouTube blocks.
- **Preview:** `--list-only` shows which videos would be fetched.

**Safety rules:**
- Never use free proxy lists or `--cookies-from-browser`.
- If you see IpBlocked or HTTP 429, stop, then wait, change network, or use Apify.
- Never print or commit the Apify token. Set it only for the session (Windows: `$env:APIFY_TOKEN="..."`; Mac: `export APIFY_TOKEN=...`).

---

## 2. Tanglish Whisper pipeline (`tools/tanglish_whisper/`)

**Why this pipeline exists:** NukeIt's videos have background music and Tamil-English mixing. Plain Whisper either translated the speech into English, looped ("Naan Naan Naan…"), or silently dropped speech. Each step below fixes one of those problems.

Working files go in `work/`, which Git ignores. Final text goes in `nukeit/transcripts/`.

### Step 1: List the videos and download the audio

```bash
mkdir -p work/audio
# id <TAB> seconds <TAB> title, for every long-form video on the channel
.venv/Scripts/python -m yt_dlp --flat-playlist --print "%(id)s	%(duration)s	%(title)s" "https://www.youtube.com/@NukeIt_Official/videos" > work/videos.tsv
# Keep only the rows you want in work/videos.tsv, then:
cut -f1 work/videos.tsv | sed 's#^#https://www.youtube.com/watch?v=#' > work/urls.txt
.venv/Scripts/python -m yt_dlp -f bestaudio --sleep-requests 1 --sleep-interval 2 -o "work/audio/%(id)s.%(ext)s" -a work/urls.txt
```

Notes:
- The separator inside `--print` is a real TAB character.
- `nukeit/data/longform_video_list.tsv` is the list we used in Oct 2026.

### Step 2: Remove the background music (Demucs)

```bash
.venv-demucs/Scripts/python tools/tanglish_whisper/separate_vocals.py work/audio work/vocals
```

This writes a clean, voice-only `work/vocals/<id>.wav`. It takes about 30-60 s per video on a GPU.

### Step 3: Transcribe the Tamil (Whisper large-v3)

```bash
.venv/Scripts/python tools/tanglish_whisper/transcribe_tamil.py work/vocals work/videos.tsv nukeit/transcripts/longform_tamil_script_whisper
```

This writes `<id>.json` (segments) and `<id>.txt` (`[m:ss]` lines in Tamil script). Each run prints how many seconds of speech are still uncovered; it should be 0.

**Key settings in `transcribe_tamil.py` (don't change them without testing):**
- `language="ta"` with **no** prompt or hotwords. English hints make Whisper translate instead of transcribe.
- `compression_ratio_threshold=2.8`. Tamil text normally scores 1.8-2.5, while a loop scores about 4.5.
- `no_speech_threshold=None`. Otherwise Whisper threw away a real 34-second explanation.
- Loop repair: any looped segment is re-transcribed in 12-second clips.
- Gap fill: any speech that VAD detects but the transcript doesn't cover is re-transcribed.

### Step 4: Convert to Roman-script Tanglish

Ask Claude:

> "Convert each new file in nukeit/transcripts/longform_tamil_script_whisper/ to Tanglish, following tools/tanglish_whisper/TANGLISH_INSTRUCTIONS.md. Write the results to nukeit/transcripts/longform_tanglish/<id>.txt."

(In the instructions file, `raw/` means the Whisper folder and `tanglish/` means the Tanglish folder.)

### Step 5 (optional): Build combined Markdown files

```bash
.venv/Scripts/python tools/tanglish_whisper/build_md.py work/videos.tsv nukeit/transcripts/longform_tamil_script_whisper nukeit/transcripts/longform_tanglish work/combined "NukeIt"
```

### Step 6: Save, then clean up

1. Ask Claude to "save my work to GitHub".
2. Then run `tools\cleanup_windows.ps1` or `bash tools/cleanup_mac_linux.sh`.

---

## Known pitfalls (already solved; keep them solved)

| Symptom | Cause | Fix |
|---|---|---|
| `AttributeError ... metadata_errors` | PyAV 16 | Use `av<16` (pinned in requirements.txt) |
| `cublas64_12.dll` / `cudnn` not found | GPU DLLs not on PATH | `transcribe_tamil.py` adds the venv's `nvidia/*/bin` folders itself; re-run setup |
| Tamil comes out in English | A prompt or hotwords were added | Remove them |
| "Naan Naan Naan…" repeated | Whisper loop | Loop repair (already built in) |
| Missing chunks of speech | `no_speech_threshold` | Keep it at `None`; the gap fill catches the rest |
| torchaudio load/save errors | torchaudio I/O backend | `separate_vocals.py` uses ffmpeg and soundfile instead |
| Garbled characters in a Windows console | cp1252 console | Set `PYTHONIOENCODING=utf-8` |

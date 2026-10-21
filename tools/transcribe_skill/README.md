# transcribe skill (copy of the user's own laptop skill)

**What this is:** a copy of the user's personal Claude skill called `transcribe`. On the old laptop it lived only in `C:\Users\sreev_91fm3um\.claude\skills\transcribe\`, and it is not in any skill store, so it cannot be reinstalled from anywhere else. It was copied here on 21 Oct 2026 so it survives the move to a new laptop or a new Claude account.

**What it does:** it transcribes one video from a link (Instagram, X/Twitter, TikTok, Facebook, Vimeo, YouTube and many more sites), in any language:
1. yt-dlp downloads only the audio.
2. faster-whisper turns the speech into text (model `medium` by default, on the CPU).
3. The transcript is printed on the screen. The audio was only a temporary download, made in a temporary folder, and the script removes it at the end.

It was used for real on 8 Oct 2026 for the Instagram reel DeLw2M6mx8n. That transcript is in `other/instagram_reel_DeLw2M6mx8n_transcript.md`.

## Files

| File | What it is |
|---|---|
| `SKILL.md` | The skill's own instructions for Claude, unchanged from the laptop copy |
| `scripts/transcribe_url.py` | The script that downloads and transcribes, unchanged from the laptop copy |
| `README.md` | This guide (added for the repo) |

## Way 1: run it from this repo (simplest)

Do the one-time setup in `tools/README.md` section 0 first. Then, from the repo root:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python tools/transcribe_skill/scripts/transcribe_url.py "<URL>" --model medium --timestamps
```

- Mac/Linux: use `.venv/bin/python`.
- `--timestamps` adds `[m:ss]` at the start of each line. Leave it out to get paragraphs.
- `--model small` is faster but less accurate. `--model large-v3` is the most accurate but slower.
- Save the result as `other/<platform>_<id>_transcript.md`, in the same layout as the DeLw2M6mx8n file, then save it to GitHub.

Or just ask Claude: "Transcribe this video using tools/README.md section 3 and save it to GitHub: <URL>".

## Way 2: install it as a Claude skill on a new computer

1. Copy this whole folder (`tools/transcribe_skill/`) to `~/.claude/skills/transcribe/`.
   - Windows: `C:\Users\<you>\.claude\skills\transcribe\`
   - Mac/Linux: `/Users/<you>/.claude/skills/transcribe/` or `/home/<you>/.claude/skills/transcribe/`
2. Restart Claude.
3. Say "transcribe <URL>". To check that everything is installed, say "transcribe install".

Note: as a skill it runs `python3` and needs yt-dlp and faster-whisper installed for that Python. On Windows, `python3` may not exist, so Way 1 is easier there.

## What it needs

- **ffmpeg** on the computer (see `tools/README.md` section 0).
- **yt-dlp** and **faster-whisper** (both are in `tools/requirements.txt`).
- **PyAV below version 16.** PyAV 16 breaks faster-whisper 1.2.1 (`metadata_errors` error). `tools/requirements.txt` already pins it. If you install the packages another way, also run `pip install "av<16"`.
- The first run downloads the Whisper medium model (about 1.5 GB) into `~/.cache/huggingface/hub`.

## Rules

- **Never use browser cookies, a login or a password** to download a video.
- **If the site asks for a login** (Instagram sometimes does), stop and tell the user. The user can download the video themselves and give Claude the file instead.
- Transcripts are for the user's own research. Respect the creators' copyright, and never write out song lyrics.

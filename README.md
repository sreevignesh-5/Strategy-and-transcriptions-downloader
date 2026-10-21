# NukeIt strategy & transcription toolkit

This is everything from our content-strategy work, saved in one place:
- **NukeIt:** the Tamil business-explainer channel. Topic briefs, a scripting playbook, reel scripts, and all the transcripts and stats.
- **Think School research:** 199 case-study transcripts and their analysis.
- **The tools** that downloaded and transcribed it all.

> **New here, or on a new computer or Claude account?**
> 1. Read [`docs/MASTER_GUIDE.md`](docs/MASTER_GUIDE.md). It explains everything step by step, for a complete beginner.
> 2. Copy a prompt from [`docs/STARTER_PROMPTS.md`](docs/STARTER_PROMPTS.md) and paste it into Claude.

## What's inside

| Folder / file | What it holds |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Rules that Claude Code follows automatically in this repo (how to act, do's and don'ts) |
| [`docs/`](docs) | [Master guide](docs/MASTER_GUIDE.md), [starter prompts](docs/STARTER_PROMPTS.md), [project history](docs/PROJECT_HISTORY.md), [stats](docs/STATS.md), [file inventory](docs/DATA_INVENTORY.md), Claude's memory notes |
| [`nukeit/briefs/`](nukeit/briefs) | Long-form topic brief (6 picks) and reels topic brief (6 picks), as HTML pages |
| [`nukeit/playbook/`](nukeit/playbook) | The decoded NukeIt scripting playbook: hooks, curiosity, payoff, CTA, a 24-point checklist |
| [`nukeit/scripts/reels/`](nukeit/scripts/reels) | Finished reel scripts: Reel 1 Anirudh/Hukum (final, plus PDF) and Reel 2 Zoho (draft) |
| [`nukeit/transcripts/`](nukeit/transcripts) | 13 long-form transcripts (Tanglish and raw Tamil-script Whisper) plus all 68 reel transcripts |
| [`nukeit/data/`](nukeit/data) | Views, likes, comments and dates for long-form videos, Shorts and reels |
| [`nukeit/research/`](nukeit/research) | Research and fact-check output behind the reels brief |
| [`nukeit/source_files/`](nukeit/source_files) | The original PDFs and HTML copies from the Downloads folder |
| [`thinkschool/`](thinkschool) | Think School analysis, 199 transcripts, per-batch notes |
| [`tools/`](tools) | `youtube_captions` (YouTube caption downloader + runbook), `tanglish_whisper` (Demucs + Whisper Tamil pipeline), setup and cleanup scripts. See [`tools/README.md`](tools/README.md) |
| [`archive/`](archive) | The full exported chat (zip) and a readable copy of the conversation |

## Live pages (open only from the Claude account that made them)

- Long-form brief: https://claude.ai/artifact/3SnHc6sWvrtTCShXUDquBR
- Reels brief: https://claude.ai/artifact/SDTHyRgXJN3i74oycje1iA

From any other account, open the HTML copies in `nukeit/briefs/` instead: download the file, then double-click it.

## Not stored here (on purpose)

- **Python environments, downloaded audio and AI models.** They are big (about 12 GB in total), and they rebuild or re-download automatically. See [`tools/README.md`](tools/README.md).
- **The reel MP3s and the saved Instagram HTML pages** from the Downloads folder. They are big, and the HTML pages can contain login session data.
- **Passwords, API tokens and keys.** Never put these in this repo.

This repo is **private**. Keep it that way: it holds third-party transcripts for research use only.

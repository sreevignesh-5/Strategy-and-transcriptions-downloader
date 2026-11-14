# NukeIt strategy & transcription toolkit

This is everything from our content-strategy work, saved in one place:
- **NukeIt:** the Tamil business-explainer channel. Topic briefs, a scripting playbook, reel scripts, and all the transcripts and stats.
- **Think School research:** 199 case-study transcripts, their analysis, and the research-engine blueprint.
- **The tools** that downloaded and transcribed it all.

> **New here, or on a new computer or Claude account?**
> 1. Read [`docs/MASTER_GUIDE.md`](docs/MASTER_GUIDE.md). It explains everything step by step, for a complete beginner.
> 2. Copy a prompt from [`docs/STARTER_PROMPTS.md`](docs/STARTER_PROMPTS.md) and paste it into Claude. On a new computer, start with Prompt 1 in an empty folder.

## What's inside

| Folder / file | What it holds |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Rules that Claude Code follows automatically in this repo (how to act, do's and don'ts) |
| [`Strategy/`](Strategy) | **All strategy work**, one dated folder per strategy, with an index. First: the NukeIt growth plan and competitor map (11 Nov 2026) |
| [`Operations/`](Operations) | Execution and operational plans that carry out a strategy (empty until needed; rules and template inside) |
| [`Automations/`](Automations) | Content automations, run from here (empty until needed; rules, template and the repo-finding helper inside) |
| [`docs/`](docs) | [Master guide](docs/MASTER_GUIDE.md), [starter prompts](docs/STARTER_PROMPTS.md), [project history](docs/PROJECT_HISTORY.md), [stats](docs/STATS.md), [file inventory](docs/DATA_INVENTORY.md), Claude's memory notes |
| [`channels/nukeit/briefs/`](channels/nukeit/briefs) | Long-form topic brief (6 picks) and reels topic brief (6 picks), as HTML pages. Older versions are in `archive/`. The topic finder skill's pages are in `topic_finder/` (first run: 14 Nov 2026) |
| [`channels/nukeit/playbook/`](channels/nukeit/playbook) | The decoded NukeIt scripting playbook: hooks, curiosity, payoff, CTA, a 24-point checklist |
| [`channels/nukeit/scripts/reels/`](channels/nukeit/scripts/reels) | Reel scripts: Reel 1 Anirudh/Hukum (final, plus PDF) and Reel 2 Zoho (draft) |
| [`channels/nukeit/transcripts/`](channels/nukeit/transcripts) | 12 long-form transcripts (Tanglish and raw Tamil-script Whisper; the 13th video is a quiz with no speech to transcribe) plus all 68 reel transcripts |
| [`channels/nukeit/data/`](channels/nukeit/data) | Views, likes, comments and dates for long-form videos, Shorts and reels |
| [`channels/nukeit/research/`](channels/nukeit/research) | Fact-check logs behind the reels AND long-form briefs (with a DO NOT SAY list), the topic backlog, the reels decode, the original source documents (`source_documents/`) and the small scripts that worked out the numbers (`analysis_scripts/`). The topic finder's runs and prediction log are in `topic_finder/` |
| [`channels/nukeit/source_files/`](channels/nukeit/source_files) | The original PDFs and HTML copies from the Downloads folder |
| [`channels/thinkschool/`](channels/thinkschool) | Think School analysis, 199 transcripts, per-batch notes, and the "Case Study Machine" page (`research_engine/`) |
| [`other/`](other) | One-off items, such as the Instagram reel `DeLw2M6mx8n` transcript |
| [`tools/`](tools) | `youtube_captions` (YouTube caption downloader + runbook), `tanglish_whisper` (Demucs + Whisper Tamil pipeline), `transcribe_skill` (any single video or reel), `make_script_pdf.py` (script to PDF, Reel 1 style), setup and cleanup scripts. See [`tools/README.md`](tools/README.md) |
| [`archive/`](archive) | All 3 chats: readable copies (`archive/chats/`) and raw exports (zips), plus chat 1's working files |

## Strategy, Operations, Automations (new on 11 Nov 2026)

| Folder | What it is for | What is in it now |
|---|---|---|
| [`Strategy/`](Strategy) | All strategy work. Only this folder grows when we do strategy | NukeIt growth plan and competitor map (11 Nov 2026) |
| [`Operations/`](Operations) | Plans that carry out a strategy: calendars, checklists, roles, SOPs | The strategist role: duties, how often, share of time |
| [`Automations/`](Automations) | Content automations, run from here | Nothing built yet; 12 planned in [`Automations/BACKLOG.md`](Automations/BACKLOG.md) |

**Every time something is added to these folders, it must be complete:**
1. **Content:** copy that folder's `_template/` and fill every part of its README (no blanks left).
2. **Index:** add one row to the index in that folder's README.
3. **History:** add a dated entry to [`docs/PROJECT_HISTORY.md`](docs/PROJECT_HISTORY.md).
4. **Memory:** if it changes how we work, update the note in [`docs/claude_memory/`](docs/claude_memory) (`repo-folders.md`, `strategist-role.md` or a new one) and the local memory copy.
5. **Save:** refresh the chat copy (`python tools/export_chat.py`), then commit and push.

## Live pages for Prabha (published 14 Nov 2026)

| Page | Link | Source file |
|---|---|---|
| 6-month strategy | https://claude.ai/artifact/1oqyuy9eyTapvXTGTRKh5B | [`NukeIt_6_Month_Strategy.html`](Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_6_Month_Strategy.html) |
| Sree's action points | https://claude.ai/artifact/JabmQMN39RhK29UstXYbej | [`NukeIt_Sree_Action_Points.html`](Operations/nukeit/2026-11-14_six-month-action-points/NukeIt_Sree_Action_Points.html) |
| Team action points | https://claude.ai/artifact/BRuNVNx4ZK2Fe9YEYjJRei | [`NukeIt_Team_Action_Points.html`](Operations/nukeit/2026-11-14_six-month-action-points/NukeIt_Team_Action_Points.html) |

- The links are private. Prabha can open a page only after it is shared from that page's Share menu.
- They belong to the Claude account that published them on 14 Nov 2026. Another account cannot update them: it edits the HTML in the repo and publishes new links.
- The HTML in the repo is the source of truth.

## Live pages (links from the old Claude account)

- Long-form brief: https://claude.ai/artifact/3SnHc6sWvrtTCShXUDquBR
- Reels brief: https://claude.ai/artifact/SDTHyRgXJN3i74oycje1iA

These links belong to the **original** Claude account:
- Only that account can update them, and they stop working if that account is closed.
- From any other account, open the HTML copies in `channels/nukeit/briefs/` instead: download the file, then double-click it.
- To change a brief from another account: Claude edits the HTML in `channels/nukeit/briefs/`, publishes it as a **new** page, puts the new link here, and pushes. Then share the new link with the founder again, because the old link will not update.

## Not stored here (on purpose)

- **Python environments and AI models.** They are big and rebuild or re-download automatically: `.venv` about 2.4 GB, `.venv-demucs` about 4.4 GB, and the models (Whisper large-v3 about 3 GB + HTDemucs about 80 MB, + Whisper medium about 1.5 GB, used only by tools/transcribe_skill; cache total 4.4 GB). See [`tools/README.md`](tools/README.md).
- **Your audio and vocals.** They stay on the original laptop by your choice (21 Oct 2026), and must never be deleted:
  - `Desktop\Transcription download\audio` and `Desktop\Transcription download\vocals`;
  - the long-form video MP3s in `Downloads\Nuke assets\auidos`.
- **The saved Instagram HTML pages** from the Downloads folder. They can contain login session data.
- **Passwords, API tokens and keys.** Never put these in this repo.

This repo is **private**. Keep it that way: it holds third-party transcripts for research use only.

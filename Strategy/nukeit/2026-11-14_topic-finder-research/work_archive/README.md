# Work archive: every local file of the topic-finder build (14 to 15 Nov 2026)

The user asked (15 Nov 2026) that nothing stays only on the computer. This folder holds every work file of the nukeit-topic-finder build that was not in the repo yet. Private paths are replaced with labels: `<work folder>`, `<scratch folder>`, `<repo>`, `<claude session folder>`, `<home>`, `<user>`, `<email>` and `<email-user>`.

The finished, cleaned results live one level up, in the dossier (`../README.md`, `../research/`, `../model/`, `../build_log/`), and in the skill itself (`.claude/skills/nukeit-topic-finder/`). This archive is the raw work behind them.

## What is here

| Folder | What it is |
|---|---|
| `scratch/topic_finder/user_request.txt` | The user's full request for the skill, word for word |
| `scratch/topic_finder/research/` | The raw research data:<br>- the 8,183-video Tamil competitor pool;<br>- Wikipedia trend curves and the timing study tables;<br>- YouTube comment pulls;<br>- Reddit and news pulls;<br>- the driver scan;<br>- the agents' working notes |
| `scratch/topic_finder/inputs/` | Raw channel tabs pulled with yt-dlp (Tamil and English channels) |
| `scratch/topic_finder/model/` | Model work, including the v1.1 data backup and the agents' model reports |
| `scratch/topic_finder/build_reports/` | Every build, review, fix and confirm report, plus the 1.0.1 and 1.0.2 reviews (`v101/`) |
| `scratch/topic_finder/tests/` | Test runs:<br>- the fix rounds;<br>- the verify rounds;<br>- the Chat simulations;<br>- page screenshots;<br>- regenerated pages |
| `scratch/topic_finder/review_v101/`, `review_v102/` | The reviewers' probe scripts and outputs |
| `scratch/topic_finder/live_1115/` | The live Claude Code run of 15 Nov 2026: blind scores, step logs, fix scripts and phone screenshots |
| `scratch/topic_finder/upload_v101/` | The claude.ai upload zip as built (1.0.2) |
| `scratch/tools/` | Helper scripts, such as the path cleaner, the stage-check patches, the archive script and the inventory |
| `scratch/reports/`, `scratch/b2work/`, `scratch/b3work/`, `scratch/labelwork_b1/` | Earlier report drafts and the blind-label work batches |
| `scratch/founder_docs/` | Working files for the 3 founder pages for Prabha (14 Nov 2026) |
| `scratch/live/` | Single pages pulled for checks (a logged-out YouTube page, video info JSON) |
| `session/workflow_scripts/` | The 9 workflow scripts that ran the research, the model, the build, the reviews and the live run |
| `session/workflow_results/` | Each workflow's agent results (the final answer of every agent) |
| `session/agent_chats/` | Every agent's chat as readable markdown: its prompt, Claude's text and one line per tool call (tool output left out) |
| `session/tool_results/` | Saved tool outputs from the main chat:<br>- copies of the claude.ai test pages;<br>- text outputs;<br>- screenshots;<br>- the public PDFs the web tool saved on its own during research |

The main chat is in `archive/chats/chat_2026-11-11_4c0091c7.md`. Memory is in `docs/claude_memory/`, the same as the local memory folder.

## What is not here, and why

- **Raw chat logs (`.jsonl`) of the main chat and the agents.** They are machine logs with the user's account details and full copies of web pages. Their readable copies are in `archive/chats/` and `session/agent_chats/`.
- **Browser profile folders.** Headless Chrome and Edge made them for screenshots. They are caches with no work in them.
- **Repo clones.** `scratch/repo`, `fresh_check` and `verify_clone` are copies of this repo.
- **Empty files.**
- **One public key.** YouTube's public web key inside a saved YouTube page was replaced with `<public-youtube-web-key>`, so GitHub's secret scanner does not block the push.

Built on 15 Nov 2026 by `scratch/tools/archive_all.py`.

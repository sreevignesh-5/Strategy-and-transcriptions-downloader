---
name: nukeit-github-repo
description: All NukeIt + Think School work is pushed to the user's private GitHub repo (find it with git remote get-url origin); it is the source of truth now
metadata:
  node_type: memory
  type: reference
  originSessionId: 29da89a2-26a4-49ff-a15b-5d90a56e7049
  modified: 2026-10-21T14:06:27.950Z
---

Since 21 Oct 2026, everything lives in the private repo (branch main). Never assume its address: run `git remote get-url origin` or `python Automations/_shared/repo_context.py`. On 11 Nov 2026 it was https://github.com/sreevignesh5/Strategy-and-transcriptions-downloader. If it is renamed or moves to a new owner, GitHub redirects the old address; set the new one once per clone with `git remote set-url origin <new address>`. Folder rules: [[repo-folders]].
- briefs, playbook, reel scripts, transcripts, stats data, research, Think School, tools, chat archive (archive/chats/);
- start files: CLAUDE.md, docs/MASTER_GUIDE.md, docs/STARTER_PROMPTS.md.

The local Desktop\Transcription download folder may be cleaned up, EXCEPT its audio\ and vocals\ folders, which the user keeps (decision 21 Oct 2026). Also keep Downloads\Nuke assets\auidos and every audio or video file. For everything else, use the repo paths (channels/nukeit/..., tools/..., channels/thinkschool/...).

docs/claude_memory/ in the repo is the master copy of these memory notes. The local copy is in ~/.claude/projects/<slug>/memory/ (slug = the opened folder's full path with every character that is not a letter or digit replaced by '-'). When you add or change a memory, make the same edit in docs/claude_memory/ and push.

**Save rule (user, 23 Oct 2026):** after EVERY change, push to GitHub without asking: the changed files, a PROJECT_HISTORY entry, any new preference in CLAUDE.md + docs/claude_memory (+ local memory), and fresh chat copies via `python tools/export_chat.py` (archive/chats/). The user wants the chat history and memory on GitHub so another computer can pull everything.

**Channels:** one folder per channel in channels/ (nukeit/, thinkschool/, epaphraa/). A new channel = copy channels/_template/ to channels/<name>/, fill its README, add it to channels/README.md. For a new channel's transcripts and skills, follow docs/NEW_CHANNEL_PIPELINE.md end to end (tools/new_channel_skills.py, channels/skills_registry.json, build_snapshots.py, build_zip.py); the user only gives the channel and link (user request, 9 Nov 2026).

**Working copy:** this desktop chat's folder (Desktop\Transcription download) is NOT the repo (it only keeps audio/ and vocals/). Work in a clone: if none exists, `git clone -c core.longpaths=true <repo address> <scratchpad>/repo` (address as above), then pull, edit, push there. Direct GitHub use without a local folder: Claude Code on the web (claude.ai/code).

**Why:** the user pushed it to free laptop space and to work from other Claude accounts. They don't use Git themselves.
**How to apply:**
- Session start: git pull, read docs/claude_memory/, git status.
- Session end: add a dated entry to docs/PROJECT_HISTORY.md, copy new user corrections into CLAUDE.md section 3 and docs/claude_memory/, commit, push, confirm in one line.
- New computer: if git config user.name is empty, ask the user once for the name and email (earlier commits: "Sree Vignesh") and set them for this repo only.
- Never commit venvs, audio, models or tokens. Related: [[nukeit-project-context]].

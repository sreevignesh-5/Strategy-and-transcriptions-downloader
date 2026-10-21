---
name: nukeit-github-repo
description: All NukeIt + Think School work is pushed to the private GitHub repo sreevignesh5/Nuke-strategy-and-transcriptions-downloader; it is the source of truth now
metadata:
  node_type: memory
  type: reference
  originSessionId: 29da89a2-26a4-49ff-a15b-5d90a56e7049
  modified: 2026-10-21T14:06:27.950Z
---

Since 21 Oct 2026, everything lives in the private repo https://github.com/sreevignesh5/Nuke-strategy-and-transcriptions-downloader (branch main):
- briefs, playbook, reel scripts, transcripts, stats data, research, Think School, tools, chat archive (archive/chats/);
- start files: CLAUDE.md, docs/MASTER_GUIDE.md, docs/STARTER_PROMPTS.md.

The local Desktop\Transcription download folder may be cleaned up, EXCEPT its audio\ and vocals\ folders, which the user keeps (decision 21 Oct 2026). Also keep Downloads\Nuke assets\auidos and every audio or video file. For everything else, use the repo paths (nukeit/..., tools/..., thinkschool/...).

docs/claude_memory/ in the repo is the master copy of these memory notes. The local copy is in ~/.claude/projects/<slug>/memory/ (slug = the opened folder's full path with every character that is not a letter or digit replaced by '-'). When you add or change a memory, make the same edit in docs/claude_memory/ and push.

**Why:** the user pushed it to free laptop space and to work from other Claude accounts. They don't use Git themselves.
**How to apply:**
- Session start: git pull, read docs/claude_memory/, git status.
- Session end: add a dated entry to docs/PROJECT_HISTORY.md, copy new user corrections into CLAUDE.md section 3 and docs/claude_memory/, commit, push, confirm in one line.
- New computer: if git config user.name is empty, ask the user once for the name and email (earlier commits: "Sree Vignesh") and set them for this repo only.
- Never commit venvs, audio, models or tokens. Related: [[nukeit-project-context]].

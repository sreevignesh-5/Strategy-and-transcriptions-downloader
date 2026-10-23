# Think School research engine

**Goal:** build our own research and script engine for case-study videos, like Think School. This folder holds the plan for it.

## What is in this folder

| File | What it is |
|---|---|
| `Case_Study_Machine.html` | A one-page blueprint for making one 18-minute case-study video: research first, then the script. Its tagline: "Learnt from 199 case-study videos · 45 things checked in each". |

**About `Case_Study_Machine.html`:**
- It is the user's own Think School-derived page. It was found in the Downloads folder on the old laptop (file date 8 Oct 2026).
- It was **not** made in any of the 3 Claude Code chats saved in this repo (it does not appear in any of their logs).
- What it covers:
  - The 4 story types it found: Builder Legend, Business X-Ray, Citizen Audit and World Shock.
  - Part 1, Research: 8 steps, from "why now" and the number puzzle to clips, charts and the ending, plus which sources to trust.
  - Part 2, Script: the 18-minute video map (cold open, hook, questions, sponsor, about 5 chapters, ending and sign-off).
  - A cheat sheet that puts the 4 story types side by side.
- It is written for our own videos: "same structure, our own words" and "Codebasics voice and sign-off".
- **How to open it:** double-click the file. It opens in your web browser. It loads its fonts and icons from the internet; the text still shows without them.

## Two skills that live in the Claude account (not in this repo)

These two Claude skills do the same job as this page. They are stored in the Claude account, not as files on the laptop, and not in this repo. In Claude Code they show up as `anthropic-skills:case-study-research-engine` and `anthropic-skills:case-study-script-writer`.

| Skill | What it does (its own description) |
|---|---|
| `case-study-research-engine` | "Deep research engine for 10-20 min Think School-style YouTube case studies. Give any topic; get a full sourced research dossier for the case-study script writer." |
| `case-study-script-writer` | "Writes 10-20 min Think School-style YouTube case-study scripts from a research dossier: paradox hook, 3-question stack, numbered chapters, twists, India angle, 3 lessons." |

**Important before you move to a new account:**
- If the new Claude account is **outside this organisation**, these two skills will **not** come with you.
- So export them first, while you still have the old account:
  1. In the old account, ask Claude: "Save the full SKILL.md of the case-study-research-engine and case-study-script-writer skills into channels/thinkschool/research_engine/skills/ in the repo (one folder per skill), then push to GitHub."
  2. Check on GitHub that both SKILL.md files are there.
  3. In the new account, add them back as skills, or simply ask Claude to read those files before a case-study task.
- The laptop-only `transcribe` skill was already saved this way, in `tools/transcribe_skill/`.

## Related files

- The Think School study in this repo (also 199 videos): `../ThinkSchool_Transcripts_199.md` (the transcripts) and `../ThinkSchool_Analysis_and_Findings.md` (the findings).
- `../extra_versions/ThinkSchool_199_CLAUDE_40K.md` and `../extra_versions/ThinkSchool_Transcripts_199_context_optimized.md` also appeared in Downloads (4 Oct 2026) and were not made in the 3 chats either. They were probably made in a claude.ai web chat.

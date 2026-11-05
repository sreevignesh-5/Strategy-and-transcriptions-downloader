---
name: thinkschool-research
description: Think School case-study research - the 199 transcripts, which file to start with, the user's research-engine goal, and the missing video #164
metadata:
  type: project
---
Think School research (chat 1, 1-8 Oct 2026):
- Selection: the 200 most recent solo case-study videos on https://www.youtube.com/@ThinkSchool (10-40 min; no podcasts, interviews, masterclasses or announcements). 199 transcripts.
- Missing: #164 "How Israel-Palestine War could Shake the World Economy?" (https://www.youtube.com/watch?v=cT93a0ENcqg), age-restricted. Only way: the user opens it signed in to YouTube, clicks "...more", then "Show transcript", and copies the text; then add it as #164 in ThinkSchool_Transcripts_199.md. Never use cookies.

Main files (the source of truth):
- channels/thinkschool/ThinkSchool_Analysis_and_Findings.md: START HERE. Findings, index and notes on every video (about 83K words).
- channels/thinkschool/ThinkSchool_Transcripts_199.md: all 199 transcripts (about 683K words), numbered the same way. Too big to read at once, so look up one video by its number or title.
- channels/thinkschool/findings.md: the short findings. Section 1.9 is the 13-step blueprint for your own research engine; section 1.10 lists good questions to ask.
- channels/thinkschool/analysis_notes/: the 10 batch notes (20 videos each).

Other files:
- channels/thinkschool/extra_versions/: ThinkSchool_199_CLAUDE_40K.md and ThinkSchool_Transcripts_199_context_optimized.md were not made in these chats (found in Downloads, dated 4 Oct 2026, origin unknown). ThinkSchool_Analysis_and_Findings_2026-10-01_first_version.md is an older first version. Prefer the main files.
- channels/thinkschool/research_engine/Case_Study_Machine.html: the user's own page (found in Downloads, 8 Oct 2026), a research and script blueprint built from the 199 videos.
- The account-level skills "case-study-research-engine" and "case-study-script-writer" (v2) are now in the repo as v3: `.claude/skills/thinkschool-research/` and `.claude/skills/thinkschool-script/` (5 Nov 2026), with the v2 text kept in their `references/`. Copies of the v2 originals: `docs/skill_build_log/thinkschool_account_skills_v2/`.
- Chat 1 working files: archive/chat1_thinkschool_working_files/. Readable chat: archive/chats/01_thinkschool_chat_2026-10-01_to_10-08.md.
- Re-download tool: tools/youtube_captions/ (runbook: YouTube_Transcript_Runbook.md). No proxies, no cookies, confirm any Apify cost first, stop on IpBlocked/429.

**Why:** the user's goal is to decode how Think School researches, so they can build their own "research engine like Think School" (blueprint: findings.md section 1.9).
**How to apply:** for any Think School question, read ThinkSchool_Analysis_and_Findings.md first and quote transcripts by video number. For a new case-study topic, follow the 13-step blueprint and check every number on the web with a source link and date. Related: [[nukeit-github-repo]].

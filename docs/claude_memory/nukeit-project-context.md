---
name: nukeit-project-context
description: User is building content strategy for the Tamil channel NukeIt (YouTube + Instagram @nuke.it._); where the data and briefs live
metadata:
  type: project
---
The user works on content for **NukeIt**, a Tamil (Tanglish) channel doing data-driven business, money, economics, marketing-psychology and trend explainers. YouTube: @NukeIt_Official (87.6K subs, Oct 2026). Instagram: @nuke.it._ (68 reels analysed). The user pitches topics and scripts to NukeIt's founder ("submit to him").

Work so far (Oct 2026):
- Long-form topic brief (6 picks: Sun TV cricket empire, CSK Dhoni problem, Campa vs Coke and Bovonto, Diwali discount, MRF, Hatsun vs Aavin). Source of truth: channels/nukeit/briefs/nukeit_topic_brief.html. Old-account link (read-only from any other account): https://claude.ai/artifact/3SnHc6sWvrtTCShXUDquBR. Earlier v1: channels/nukeit/briefs/archive/.
- Reels brief (6 picks), a NEW separate page, not the long-form one. Source of truth: channels/nukeit/briefs/nukeit_reels_brief.html. Old-account link (read-only): https://claude.ai/artifact/SDTHyRgXJN3i74oycje1iA.
- Reel scripts in channels/nukeit/scripts/reels/: Reel 1 (Anirudh/Hukum) is FINAL, the user's own approved version, with a PDF; Reel 2 (Zoho) is a draft.
- Growth strategy (11 Nov 2026): `Strategy/nukeit/2026-11-11_growth-strategy/` holds the start-to-end growth plan (YOU vs DELEGATE actions) and the competitor map (17 Tamil + 10 English channels), with research, data and sources. Key facts on 11 Nov 2026: 89.3K subs; last 4 long videos median about 43K; Shorts median fell to 11.3K (last 13); 56% of days since Jan 2025 had no upload; from 1 Feb 2027 Shorts earn only above 10M Shorts views per 90 days.
- Data: everything lives in the private GitHub repo (address: `git remote get-url origin`; see [[repo-folders]]). Long-form Tanglish transcripts in channels/nukeit/transcripts/longform_tanglish/ (+ "Nuke by me transcripts" subfolder); all 68 reel transcripts in channels/nukeit/transcripts/reels_68_tanglish.txt (original PDFs in channels/nukeit/source_files/); metadata in channels/nukeit/data/.
- Research: channels/nukeit/research/ (reels fact-check JSON and full workflow output, long-form fact log with a DO NOT SAY list, topic backlog, source_documents/). Topic method: channels/nukeit/playbook/topic_selection_method.md. Past chats: archive/chats/.
- Scripting decode: see [[nukeit-scripting-playbook]].
- Skills (5 Nov 2026, in `.claude/skills/`): `nukeit-research` (topic finder + 60 to 120 min deep research with an error catalogue of NukeIt's own mistakes) and `nukeit-script` (reels and long-form in about 30 min). Also `epaphra-research`/`epaphra-script`, `thinkschool-research`/`thinkschool-script` (v3), `kallaway-research`/`kallaway-script` (10 Nov 2026: Kallaway Marketing's method, 103 videos decoded; scripts in Tanglish for the user's own channel; tested on "sends vs likes", `docs/skill_build_log/kallaway/test_runs.md`) and `channel-strategy-brain`. Mission pages: `channels/nukeit/playbook/nukeit_mission_page.html`, `channels/epaphraa/playbook/epaphra_mission_page.html`, `channels/kallaway/playbook/kallaway_mission_page.html`.
- Master skills v2 (5 Nov 2026, 5 rounds; logs `docs/skill_build_log/master_v2/`): every script skill has all the channel's patterns (`references/script_patterns.md`), story craft and a draft checker (`scripts/check_script.py`); research ends in `brief.html`/`brief.pdf` with a readiness check; each skill carries the brain, examples and snapshots, so it works without the repo. One download: `deliverables/channel_skills_master_2026-11-05.zip`. Measured speaking speeds (spoken words only): NukeIt long-form 152 a minute, reels about 107 words in 45 s, Epaphra 163, Think School 173.
- Test runs (5 Nov 2026, `docs/skill_build_log/test_runs.md`): dossiers in `channels/<ch>/research/dossiers/`; drafts: CSK long-form + reel, "The 500-Unit Wall" (Epaphra style, NukeIt identity), PVR INOX (Think School style). Found: the approved CSK brief's money map ties Dhoni's 2026 absence to FY26 money that pays for IPL 2025 (offered to the user, not changed).

To change a brief from a new Claude account: edit the repo HTML, publish it as a NEW artifact, put the new link in README "Live pages" and in this note, push, and remind the user to re-share it with the founder from the Share menu (the old link will not update, and it dies if the old account closes).

**Why:** the founder must enjoy and approve the work, so everything is judged against NukeIt's proven formats.
**How to apply:** check new ideas against NukeIt's past topics (no repeats unless there is a clearly new angle), cite verified numbers, and write in the channel's voice. See [[nukeit-deliverable-preferences]].

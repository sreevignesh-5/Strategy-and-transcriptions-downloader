# Project history: what we did, why, and what's next

Everything here happened in October 2026 with Claude Code (desktop app), across **3 chats**.

- The repo always has the latest state. The old chats do not.
- Don't continue an old chat. Start a new chat in the repo folder instead (see `STARTER_PROMPTS.md`).

## The 3 chats

| Chat | Title in the Claude app sidebar | Folder it was opened in | Session ID | Dates (2026) | What it did |
|---|---|---|---|---|---|
| **Chat 1** | YouTube transcript extraction tool | `C:\Sree\New folder\Code\New folder` (later deleted) | `aa4d0edc-e2b1-4609-8e55-32f9036a307b` | 1 to 8 Oct | Think School: items 1 to 6 below |
| **Chat 2** | YouTube transcript extraction tool (fork) | `Desktop\Transcription download` | `ff8235d6-0191-4baa-8929-7d0486ab8b31` | 1 to 20 Oct (its first part repeats chat 1) | Items 7 to 9: rebuilt the lost Think School files, NukeIt transcripts, long-form brief up to the user's line-by-line Sun TV opening |
| **Chat 3** | YouTube transcript extraction tool (fork) | same folder | `29da89a2-26a4-49ff-a15b-5d90a56e7049` | 20 to 21 Oct | Items 9 to 15: zigzag openings, reels brief, playbook, Reels 1 and 2, GitHub push, deep audit and cleanup |

Things to know:
- Chats 2 and 3 have the same title, so use the session ID to tell them apart.
- Each chat started as a copy (fork) of the one before. So chat 2 first repeats chat 1's messages, and chat 3 first repeats chat 2's.
- Chat 2's last request (zigzag openings) was interrupted there and finished in chat 3.

## Where the chats are saved (`archive/`)

| File | Which chat | What it holds |
|---|---|---|
| `archive/chats/01_thinkschool_chat_2026-10-01_to_10-08.md` | Chat 1 | Readable copy: your messages and Claude's replies (31 messages) |
| `archive/chats/02_nukeit_chat_2026-10-01_to_10-20.md` | Chat 2 | Readable copy (88 messages; the first part repeats chat 1) |
| `archive/chats/03_nukeit_chat_2026-10-20_to_10-21.md` | Chat 3 | Readable copy, exported at the very end of chat 3 so it covers the push, the audit and the cleanup |
| `archive/conversation_readable.md` | Chat 3, up to 18:43 IST on 21 Oct | The first readable copy (206 messages). Because of the forks, it also holds the messages of chats 1 and 2 |
| `archive/session-export-2026-10-21.zip` | Chat 3, up to 18:43 IST on 21 Oct | Raw export: the session file with every tool call, plus its subagent and tool-result files |
| `archive/session-export-chat1-aa4d0edc.zip` | Chat 1 | Raw export: the session file plus its folder (subagents and tool results) |
| `archive/session-export-chat2-ff8235d6.zip` | Chat 2 | Raw export: the session file plus its folder (subagents and tool results) |
| `archive/session-export-chat3-29da89a2-final.zip` | Chat 3, complete | Final raw export, added as the very last step after the cleanup |
| `archive/chat1_thinkschool_working_files/` | Chat 1 | Chat 1's scratch files (batch notes, test runs). History only |
| `archive/handover_audit_2026-10-21_raw_output.txt` | Chat 3 | Raw output of the deep audit on 21 Oct (item 15) |

The readable copies leave out tool calls and tool output. The raw zips have everything.

## Why this work exists

- The user researches topics and writes scripts for **NukeIt**, a Tamil business and money explainer channel, and pitches them to NukeIt's founder.
- To do that well we needed:
  1. the channel's own transcripts and numbers;
  2. a decoded "how NukeIt writes" playbook;
  3. fresh, fact-checked topics;
  4. finished scripts.
- Think School came first. It's the gold standard for Indian business case studies, so we studied how they research and structure episodes.
- **The user's Think School goal:** decode Think School's research pattern to build their own "research engine like Think School", and ask questions of one transcripts file.
  - The blueprint is `channels/thinkschool/findings.md` section 1.9 (a 13-step research brief).
  - Section 1.10 lists useful questions to ask.

## Timeline

### Phase 1: Think School (Chat 1, 1 to 8 Oct)

1. **Bulk transcripts.** The user asked for 200 videos using a GitHub tool they found (`roundyyy/yt-bulk-subtitles-downloader`), used "safely".
   - Claude read the tool first and did not run it, because it works around YouTube blocks with free proxies.
   - The first script (`fetch_transcripts.py`) was blocked by YouTube at once (IpBlocked). A one-video test with yt-dlp got HTTP 429 too.
   - **Decision:** use Apify (cloud), with the free methods as fallbacks, each tried only once. No proxies, no cookies, stop on IP blocks.
   - **The transcripts came from the Apify connector inside Claude**, not from a script:
     - actor `johnvc/YoutubeTranscripts`;
     - 3 runs (100 + 100 + 24 videos), languages en and hi;
     - a $0.10 cap per run, a few cents in total.
     - `build_from_apify.py` turned the results into files.
   - The reusable tool `tools/youtube_captions/yt_transcripts.py` and its runbook were built later, on 6 Oct, from this experience.
     - Its own Apify step was only tested with a fake token (it gave the expected "invalid token" error).
     - On the first real use, run it with `--limit 5` and check that 5 transcripts arrive before a big job.
   - Chat 3's reel research used the same connector, with actor `apify/instagram-reel-scraper`.
   - **A new Claude account has no Apify connector.** Do one of these:
     - connect your own Apify account in Claude (Settings > Connectors);
     - or get a token from Apify (Settings > API & Integrations) and paste it only into the session as `APIFY_TOKEN`, never into a file.
   - Links the user gave:
     - https://www.youtube.com/@ThinkSchool/videos
     - https://github.com/roundyyy/yt-bulk-subtitles-downloader (read, not used)
     - https://www.reddit.com/r/notebooklm/comments/1qgcoxm/free_tool_for_bulk_downloading_transcripts_from/
2. **Scope changed:** the latest 200 *solo case studies*, 10-40 minutes, no podcasts. The result is 199 transcripts (#164 is age-restricted).
3. **Analysis:**
   - Ten parallel readers took 20 transcripts each, then the notes were merged.
   - The output is `channels/thinkschool/ThinkSchool_Analysis_and_Findings.md` and `findings.md`.
4. **Claude Project files:** the user asked for 2 full files (one for transcripts, one for analysis and findings), with no new research. The result:
   - `channels/thinkschool/ThinkSchool_Analysis_and_Findings.md`: findings, index of all 200 videos and per-video notes (about 83,000 words). Start here.
   - `channels/thinkschool/ThinkSchool_Transcripts_199.md`: all 199 transcripts (about 683,000 words). Ask about one video by its number.
   - The 765,000-word combined file and its 3 NotebookLM split files were deleted on purpose.
   - `channels/thinkschool/extra_versions/`: the 40K and "context optimized" files were **not made in these chats**. They were found in Downloads, dated 4 Oct 2026, and their origin is unknown. The `_2026-10-01_first_version.md` file there is the 1 Oct first build of the analysis file.
   - `channels/thinkschool/research_engine/Case_Study_Machine.html`: the user's own "Case Study Machine" page, found in Downloads (8 Oct). It was made outside these 3 chats.
5. **Runbook for a senior:** `tools/youtube_captions/YouTube_Transcript_Runbook.md`, so anyone can re-run the download from Claude Code.
6. **Instagram reel transcript** (`DeLw2M6mx8n`):
   - It's a 29-second English reel by Griffin Wooldridge about Claude Opus 5.5 making motion graphics, and the "Prompt Motion" gallery.
   - It was made with the user's own `transcribe` skill, which lived only on the laptop. A copy is now in `tools/transcribe_skill/`.
   - The file was lost with the old folder. The text was recovered from the chat history on 21 Oct 2026: `other/instagram_reel_DeLw2M6mx8n_transcript.md`.

### Phase 2: NukeIt (Chats 2 and 3, 20 to 21 Oct)

7. **Rebuilt the lost files** (runbook, script) in `Desktop\Transcription download` (Chat 2).
8. **NukeIt long-form transcripts** (Chat 2). YouTube has no Tamil captions for these videos, so we built the Tanglish Whisper pipeline (`tools/tanglish_whisper/`):
   - Demucs removes the music.
   - Whisper large-v3 transcribes the Tamil.
   - Loop repair and gap fill catch Whisper's failures.
   - Claude then converts the text to Tanglish.
   - **Key lessons:** English hints make Whisper translate; Whisper's default thresholds drop Tamil speech.

   The user stopped it after 6-7 videos because they already had 6 transcripts from Gemini. Together these cover all 12 talking videos (see `channels/nukeit/transcripts/README.md`).
9. **Long-form topic brief** (Chat 2; the zigzag openings were finished in Chat 3). We analysed all 12 transcripts plus the stats, then went through many revisions with the user. The **final 6, in the user's order**:
   1. Sun TV: one family owns Jailer 2 & 3 cricket teams.
   2. CSK without Dhoni: No.1 brand to No.4.
   3. Campa Cola vs Coke & Pepsi (and Bovonto), with Ajith Kumar promoting Campa.
   4. Who pays for your Diwali sale discount?
   5. MRF: from a balloon shed to a ₹1.2 lakh share.
   6. Arun Ice Cream vs Aavin: the Hatsun story.
   - Page: `channels/nukeit/briefs/nukeit_topic_brief.html`, published at https://claude.ai/artifact/3SnHc6sWvrtTCShXUDquBR.
   - **User decisions:**
     - Drop "Diwali omni bus", because the founder had used it as an example.
     - Use exact NukeIt title templates.
     - Openings in NukeIt's exact line-by-line style (the user wrote some themselves).
     - No emojis or images in the money map.
     - No em dashes.
     - "We" voice.
   - **Openings:** the user dictated their own openings, then a line-by-line Sun TV opening, then asked for all openings in that style with zigzag lines. Chat 2 was interrupted at that last request, and chat 3 finished it.
     - The zigzag pass also trimmed a few of the user's words (for example "varala-nu vechukkonga" in CSK and "Indha varusham" in Diwali).
     - The user's exact text and the full list of dropped words are in `channels/nukeit/briefs/longform_openings_user_text.md`. Ask the user whether to restore them.
   - **Brief v1** (5 topics, including UPI and the ₹2,500 / Tamil Nadu debt topic, with minute-by-minute video plans, Shorts to cut, thumbnail ideas and a scoring table) is archived at `channels/nukeit/briefs/archive/nukeit_topic_brief_v1_2026-10-20.html`. It is superseded. Its omni-bus topic is DO NOT PITCH.
10. **Reels topic brief** (Chat 3; a NEW page, separate from long-form). We studied all 68 reels, then picked 6 fresh topics:
    1. Who really owns Anirudh's hit songs? (Sun/Kaviya Maran wedding hook)
    2. Why Zoho gave no hike this year.
    3. The "wastage" line on your jewellery bill.
    4. Where your Tirupati hair goes.
    5. Pink tax: real or myth?
    6. One wedding = 2x a child's education.
    - Page: `channels/nukeit/briefs/nukeit_reels_brief.html`, published at https://claude.ai/artifact/SDTHyRgXJN3i74oycje1iA.
    - Research and fact-checks: `channels/nukeit/research/`. The full research workflow result is `channels/nukeit/research/reels_workflow_full_result_2026-10-20.json`, and the downloaded sources are in `channels/nukeit/research/source_documents/`.
    - **Verified examples:**
      - The UPI fee news was confirmed through the Finance Ministry FAQ.
      - The reception on 21 Nov 2026 in Chennai was reported via the Telangana CMO. The couple had not personally confirmed it, and the Greece ceremony is unverified.
11. **Scripting decode** (Chat 3). A line-by-line study of 68 reels and 12 long-form scripts produced `channels/nukeit/playbook/nukeit_scripting_playbook.md` (10.6K words). It covers:
    - the formula and hook library;
    - curiosity knots and payoffs;
    - the CTA library and common fails;
    - 15 enhancement rules and a 24-point checklist.

    It's also saved as Claude memory (`docs/claude_memory/`). The evidence behind its numbers:
    - `channels/nukeit/data/reel_labels.tsv`: the hand-coded pillar, format and timing of every reel (see the content pillars in `STATS.md`);
    - `channels/nukeit/data/reel_post_times_ist.tsv`: posting date and time of every reel;
    - `channels/nukeit/research/analysis_scripts/`: the scripts that made the numbers;
    - `channels/nukeit/playbook/playbook_workflow_result_with_v1_critique.json`: the full workflow result, with the critique of the first draft.
12. **Reel 1 script (Anirudh/Hukum)** (Chat 3):
    - Many rounds: add layers, make it crisp, the user's own rewrite, "what's missing vs NukeIt", fix all.
    - **The user's final version** became a PDF: headings only, no colour highlight, speaker "Prabha" not "Host".
    - Files: `channels/nukeit/scripts/reels/Reel1_Anirudh_Hukum_Script.pdf` and `.md`.
13. **Reel 2 script (Zoho)** (Chat 3):
    - The user asked for a technical word to keep viewers watching to the end, so the reveal became "Inference!".
    - It's a draft and not yet approved: `channels/nukeit/scripts/reels/Reel2_Zoho_Inference_Script.md`.
14. **GitHub push (21 Oct 2026, Chat 3).** Everything was organised into this repo, with guides for a new device or account, so the local copies can be deleted to free space.
15. **Deep audit and local cleanup (21 Oct 2026, Chat 3).**
    - The user asked for one deep check, before deleting anything: is everything they asked for, every file and every chat on GitHub, and can a new Claude account set up from it? The user's rule: **don't delete the audios, don't delete the vocals.**
    - 8 auditors found 89 issues, merged into 33 fixes. The raw output is `archive/handover_audit_2026-10-21_raw_output.txt`.
    - The fixes saved what existed only on the laptop: the Instagram reel transcript, chats 1 and 2 (readable and raw), the research sources and analysis scripts, the 68-reel labels and posting times, the Instagram profile snapshot (in `STATS.md`), brief v1, the `transcribe` skill, the user's Case Study Machine page, and the exact package versions (`tools/requirements-lock.txt`, `tools/requirements-demucs-lock.txt`).
    - **Kept on the laptop by the user's decision (not on GitHub):** `Desktop\Transcription download\audio`, `Desktop\Transcription download\vocals`, `Downloads\Nuke assets\auidos`, and every other audio or video file.
    - **Done on 21 Oct 2026, about 16 GB freed** (free space went from 59.3 GB to 75.2 GB). Data files went to the Recycle Bin; software and caches were deleted. See `archive/cleanup_log_2026-10-21.md` for exactly what was removed:
      - the two Python environments, `.venv` (about 2.4 GB) and `.venv-demucs` (about 4.4 GB). The setup scripts rebuild them;
      - the downloaded AI model cache, `~/.cache/huggingface` (about 4.4 GB). It downloads again on first use;
      - the pip download cache (about 4.8 GB);
      - local copies of project files that are already on GitHub (checked as exact or same-text copies);
      - the saved Instagram pages in `Downloads\Nuke assets\Insta saved html`. They hold login data, so they are never pushed. The one useful part, the profile snapshot, is now in `STATS.md`.
    - **Never deleted as a whole:** Downloads, Desktop and `Temp\claude`, because they also hold other projects and personal files.
    - The old chat folders in `~/.claude/projects` go last, only after all 3 chats are on GitHub.
    - Chat 3 is re-exported as the very last step, after the cleanup, so `archive/chats/03_nukeit_chat_2026-10-20_to_10-21.md` and `archive/session-export-chat3-29da89a2-final.zip` include the audit and the cleanup.

16. **One folder per channel + save-everything rule (23 Oct 2026, Chat 3).**
    - Moved `nukeit/` and `thinkschool/` into `channels/nukeit/` and `channels/thinkschool/`; updated every path in the docs and scripts. Added `channels/README.md` and `channels/_template/` so each new channel gets the same folder layout.
    - User rule: after every change, push to GitHub, including the chat history and memory. Added `tools/export_chat.py` (writes readable chat copies to `archive/chats/`) and the rule to CLAUDE.md and `docs/claude_memory/nukeit-github-repo.md`.
    - Answered: to use GitHub directly without a local folder, use Claude Code on the web (claude.ai/code); desktop chats always work in a local folder.

17. **New channel: Epaphra (@epaphraa), step 1: transcripts (23 Oct 2026, Chat 3).**
    - 106 long-form videos listed and classified (`channels/epaphraa/data/longform_all_106_classified.tsv`): 41 case studies / explainers, 16 self-help / how-to, 49 left out (podcasts, interviews, personal, Q&A).
    - The user chose to transcribe only the 41 case studies. Pipeline rebuilt with the setup script (first real test: worked), audio downloaded, Demucs + Whisper large-v3 in normal mode on the RTX 4050.
    - Tested batched Whisper for speed: 2-3.5x faster but lost words on Tamil, so normal mode stays the default. Wrote `tools/cloud_gpu/` (RunPod / Colab guide, under $5 per run) for the AMD PC; the user decided not to spend for now.
    - Done 24 Oct 2026: all 41 transcribed (11.1 h speech) and converted to Tanglish by 14 parallel agents; a repair pass re-did the 686 unclear stretches in the spoken language and 7 agents merged the better ones, cutting unclear lines from 11.3% to 6.8%. Files in `channels/epaphraa/transcripts/`.
    - Next: the user will send the next prompt for the strategy page (HTML) and the scripting mastermind.

18. **Strategy brain and channel skills (24 Oct 2026, Chat 3, in progress).**
    - User request: for NukeIt and Epaphra, build (a) a "mission" HTML page decoding the channel's whole strategy (topic choice, how they know it works, posting times, angle, research, scripting, storytelling, what makes a hit), (b) a research skill and (c) a scripting skill so perfect that the channel can be replicated; plus (d) one universal "channel-strategy-brain" skill (a 50-100 year strategist persona that decodes ANY channel from transcripts alone, explains it to a 10-year-old, then builds the three deliverables). Everything saved only in GitHub (skills in `.claude/skills/`), nothing in the cloud. Build, critique and redo 5 times before delivering.
    - Stage 1 done (commit 8a90bdf): 21 agents wrote per-video cards for all 41 Epaphra and 12 NukeIt long-form videos and 68 reels, channel data and timing analyses, NukeIt research method, user requirements, the strategy brain framework, and a MASTER_DECODE per channel (`channels/<ch>/research/strategy_decode/`).
    - Stage 2 was running when the old account was lost; its drafts were never saved. Rebuilt in item 19.

19. **Channel skills built: research + script for Think School, NukeIt and Epaphra, the strategist brain, and 2 mission pages (4 to 5 Nov 2026, Claude Code on the web).**
    - User request (4 Nov): reverse engineer every transcript of each channel into a master research skill (60 to 120 minutes of multi-layer research in original sources, fixing the channel's own mistakes) and a master script skill (about 30 minutes, same storytelling, analogies, stories and words); improve the existing Think School skills; everything in GitHub. Answers: build all 9 deliverables; NukeIt covers long-form and reels; save to the session branch and to main. Request and plan: `docs/skill_build_log/00_request_and_plan_2026-11-04.md`.
    - Layer 1, every word read: 16 reader files (Think School 199 videos, Epaphra 41, NukeIt 12 long-form + 68 reels): source ledgers, research paths, suspect claims, story and language banks. `channels/<ch>/research/skill_decode/forensics_*.md`.
    - **User rule (5 Nov): one agent only, no subagents** (they used tokens too fast; time is fine). The 6 web-check agents had stopped at the usage limit before writing anything; their work was redone by the main session.
    - Layer 2, targeted live checks: 14 NukeIt, 13 Epaphra, 5 Think School load-bearing claims against original sources (`verification_log.md` per channel). Examples: IPL's "₹50,000 crore" has no study behind it; McDonald's is about 95% franchised (not 85%); Hormuz is about 20% of world oil use (not 34%); Jio's "100 million paid users" were free sign-ups; "15% report to police" is help sought from anyone; Pakistan is 7th in warheads, not 5th; Venezuela, not Saudi Arabia, has the largest reserves.
    - Skills (in `.claude/skills/`, they load automatically when the repo is opened in Claude Code): `nukeit-research`, `nukeit-script`, `epaphra-research`, `epaphra-script`, `thinkschool-research` (v3), `thinkschool-script` (v3), `channel-strategy-brain`. Each research skill has a source atlas, an error catalogue built from the channel's own mistakes, a time-boxed 8-layer run, gates and a dossier + claim log format. Each script skill has the neck, beat maps, hook library, phrase bank, story and analogy bank, annotated examples, a template and a scorecard.
    - Think School v3 keeps the v2 measured norms in full (`references/v2_measured_*`) and adds the atlas, error catalogue, phrase and device bank, annotated examples and a house fact sheet (`channels/thinkschool/research/house_fact_sheet.md`).
    - Mission pages: `channels/nukeit/playbook/nukeit_mission_page.html` and `channels/epaphraa/playbook/epaphra_mission_page.html` (rendered at 1280 and 390 px, no overflow, no dashes, no icons).
    - Critique rounds (requirements check, held-out replication test per channel, rule sweep): `docs/skill_build_log/critique_rounds.md`.
    - Open: a live end-to-end test of one 60 to 120 minute research run; Think School views and dates (www.youtube.com is blocked in the cloud session: run `tools/refresh_youtube_stats.py` on the laptop); open the source-atlas URLs marked "(not opened)" on first use; re-check the UPI MDR start date (deferred to after Diwali 2026).

20. **Skills round 2: deeper decode, more live checks, and full test runs of all 6 channel skills (5 Nov 2026, Claude Code on the web).**
    - User request (5 Nov): "don't skip like that, strictly implement the prompt"; one agent only while building, but the skills themselves must run at full strength; 100% accuracy; take the time needed.
    - Every skill now carries the full per-video decode (`references/per_video_research.md`, `per_video_story_and_words.md`, `source_frequency.md`; generator `docs/skill_build_log/build_skill_banks.py`, now deterministic), the playbook and topic method, and measured reel timings (`channels/nukeit/research/analysis_scripts/reel_timing.py`).
    - Live checks raised to 25 NukeIt, 22 Epaphra and 16 Think School claims (`verification_log.md` per channel).
    - Full test runs, research then script, on fresh topics (`docs/skill_build_log/test_runs.md`):
      - NukeIt: CSK without Dhoni (`channels/nukeit/research/dossiers/2026-11-05_csk-without-dhoni/`; long-form and reel drafts in `channels/nukeit/scripts/`);
      - Epaphra style: Tamil Nadu's 200 free units and the 500-unit wall (`channels/epaphraa/research/dossiers/2026-11-05_tn-free-200-units/`; script `channels/nukeit/scripts/longform/The_500_Unit_Wall_Script_DRAFT.md`);
      - Think School style: PVR INOX, ₹19 profit per guest (`channels/thinkschool/research/dossiers/2026-11-05_pvr-inox-popcorn/`; script `channels/thinkschool/scripts/longform/PVR_INOX_Popcorn_Script_DRAFT.md`).
    - The tests caught 16 traps (standalone vs consolidated, fiscal year vs season, part-year vs full-year, regulator rate vs consumer rate, lease-adjusted margins, KPI vs revenue and more). Each is now a guardrail in the error catalogues, the fact gates and the strategist brain (`channel-strategy-brain/references/evidence_rules.md` section 15).
    - **Found in our own approved CSK brief (offered, not changed):** the money map chains "Dhoni 0 matches" to "BCCI money down ₹38 cr" and the profit fall, but FY26 money pays for IPL 2025 (Dhoni played) and the profit fall covers FY24 to FY26 (2023 to 2025 seasons). Logged in the long-form fact log's DO NOT SAY list. The 20 Oct "₹636.5 cr revenue" is also unconfirmed (standalone vs consolidated).
    - NukeIt mission page: two rows added to "Where it slipped" (our own slips from the test). House fact sheet: 5 new rows.
    - Open: the user decides whether to fix the CSK brief's timeline; open the Tier 1 pages listed in each test dossier before recording (this cloud session cannot open web pages directly); agree one fixed NukeIt sign-off line for long-form; the Epaphra-style script needs its field segments shot.
21. **Master skills v2: 5 rounds of check, decode, build and test (5 Nov 2026, Claude Code on the web).**
    - User request (5 Nov): redo the whole process 5 times (transcripts, decode, build, check), so the research skill gives 10x better research than the channel and hands over an HTML or PDF brief with every story and touch point, and the script skill writes 5x better scripts in every pattern the channel uses (chapter-wise, whole story, non-linear...), each with detailed writing instructions; everything extracted must live inside the skills; put the brain in each skill; one zip of all skills in GitHub and in chat; one agent only.
    - Round 1 (patterns): every video labelled with one structure; `references/script_patterns.md` in each script skill (NukeIt reels R1 to R13 and long-form L1 to L10, Epaphra P1 to P13, Think School T1 to T13), with measured beats and writing instructions. Logs: `docs/skill_build_log/master_v2/`.
    - Round 2 (storytelling): `references/storytelling_craft.md` in each script skill (story types, recipes, retention engine, line craft, placement by pattern).
    - Round 3 (research to brief): `scripts/make_brief.py` and `references/brief_schema.md` in each research skill turn `brief.json` + `claims.jsonl` into `brief.html` and `brief.pdf`; `references/pattern_research_needs.md` says what each pattern needs from research.
    - Round 4 (end-to-end tests, 2 patterns per channel; `docs/skill_build_log/master_v2/R4_round_log.md`): 6 scripts from 3 briefs (NukeIt CSK long-form and reel; the EB bill whodunit and the 500-unit wall; PVR INOX chronicle and framework X-ray). Every first draft came out at 54 to 83% of its target, so each script skill now has `scripts/check_script.py` (length per beat, timestamps, claim ids, hedges, DO NOT SAY, superlatives, dashes) and the briefs carry word budgets and a readiness check. Our own round 1 word counts were inflated by timestamp marks; corrected speeds: NukeIt long-form 152 words a minute, reels about 107 words in 45 s, Epaphra 163, Think School 173. New scripts: `channels/nukeit/scripts/longform/Who_Made_Your_EB_Bill_P1_DRAFT.md`, `channels/thinkschool/scripts/longform/PVR_INOX_Comeback_T1_DRAFT.md`; the CSK long-form and the 500-unit wall were rewritten to length (the user's approved CSK opening is unchanged). 9 new PVR claims (T45 to T53).
    - Round 5 (`docs/skill_build_log/master_v2/R5_round_log.md`): every skill now works without the repo or transcripts (snapshots of the stats, topic backlog, DO NOT SAY list and house fact sheet; worked examples; the script pattern files inside the research skills; the script PDF tool), tested from a copy outside the repo. The brain learned rounds 1 to 4 and a full copy sits in every channel skill (`references/brain/`). Final audit clean (paths, frontmatter, dashes, secrets).
    - **The download:** `deliverables/channel_skills_master_2026-11-05.zip` (4.9 MB): the 7 skills, one zip per skill for the Claude app, the 2 mission pages, 3 sample briefs and 6 sample scripts, and a README with install steps (source: `deliverables/channel_skills_master_README.md`; rebuild with `docs/skill_build_log/master_v2/build_snapshots.py`, then `build_zip.py`). Also sent in chat.
    - Open: agree one fixed long-form sign-off line; the test scripts are drafts, not approved; open the Tier 1 pages listed in the test dossiers before recording.
22. **Hard research rules in all research skills (5 Nov 2026, Claude Code on the web).**
    - User request: the user will research in Claude Code only, so make it a hard rule that Deep Research takes 60 to 120 minutes by research type and category, checks every piece of information 3 to 5 times, keeps searching other sources when something is wrong or unclear, and eliminates whatever stays unclear or wrong. Apply it everywhere, rebuild the zip under the same name, push, and send it.
    - Made: `scripts/research_guard.py` in all three research skills (the clock table by type and category, a log of every check per claim, resolve and eliminate, a finish that refuses before the minimum). `make_brief.py` now blocks the brief (GAP) without a finished clock, or when a cited claim is not VERIFIED with 3 independent checks (5 for load-bearing numbers, with the opened original) or has an unresolved conflict; eliminated claims are listed in their own section. `check_script.py` errors on any such claim in a script. HARD RULES sections at the top of the three research SKILL.md files; the fact-check protocols, brief schema, the script skills, the brain (`evidence_rules.md` section 16, specs, skeleton) and every bundled brain copy updated. The 3 test briefs are marked legacy (made before the rule).
    - Zip rebuilt with the same name: `deliverables/channel_skills_master_2026-11-05.zip` (README explains the rules). Tested from inside the zip.
    - Rule saved in CLAUDE.md section 3 and `docs/claude_memory/nukeit-deliverable-preferences.md`.
23. **Research clock counts only real work (5 Nov 2026, Claude Code on the web).**
    - User request: when the guard refuses an early finish, Claude must do actual work (strengthen the research, add information, more evidence), not sit idle and come back after 60 minutes. If that was not already enforced, write a strict rule and rebuild the zip with the same name.
    - Found: the rule existed only in words; the clock measured wall time, so waiting could pass it.
    - Made: `research_guard.py` now counts worked minutes only (each gap between logged actions counts at most 6 minutes), refuses to finish when notes outnumber real checks, and prints a DO NOW work list on every HOLD; new `note` command for logged non-check work; `make_brief.py` uses worked minutes. Rule 6 "After a HOLD: do the real work at once" in all three research skills; brain `evidence_rules.md` section 16, README, CLAUDE.md section 3 and memory updated. Tested: an idle run (100 minutes wall, 6 worked) and a notes-only run are refused; a real run passes. Zip rebuilt under the same name.
24. **Final check, new-computer setup, and a dynamic repo for future channels (9 Nov 2026, Claude Code on the web).**
    - User request: check the whole chat against the skills and confirm a new computer works the same from the repo link; then make the repo a reusable pipeline for any future channel, from transcript download to skill creation, with full rules so one prompt does it.
    - Fixed for new computers: the skill tools crashed on Windows consoles when printing the rupee sign (now UTF-8 safe, also `measure.py` and `tools/make_script_pdf.py`); STARTER_PROMPTS Prompt 1 now sets up the skills (Python, PDF extras, a tool check); Prompts 3 and 12 use the skills; new Prompts 13 (deep research), 14 (script from a brief), 15 (new channel); the research skills say how to run the scripts on Windows; `--help` works.
    - Made dynamic: `docs/NEW_CHANNEL_PIPELINE.md` (12 steps and 11 hard rules, transcripts to zip), `channels/skills_registry.json`, `tools/new_channel_skills.py` (tested in a scratch copy), `tools/skill_kit/` (master copies of the shared tools), registry-driven `build_snapshots.py` and `build_zip.py`, `references/channel_profile.json` in each script skill (the checker reads the channel's measured speed from it). CLAUDE.md, channels/README.md, the brain (Step 9 and Step 12), MASTER_GUIDE map and memory point to the pipeline.
    - Audit: `docs/skill_build_log/master_v2/REQUIREMENTS_CHECK.md` (16 requests, where each lives, how it was checked, honest limits). Zip rebuilt under the same name.
25. **New channel 4: Kallaway Marketing (10 Nov 2026).**
    - User request: download every long-form transcript of https://www.youtube.com/@kallawaymarketing/videos into GitHub, decode how the channel researches and teaches (story patterns, structure, analogies, shapes and visuals), and build `kallaway-research` and `kallaway-script`, the script skill writing in Tanglish.
    - Done so far: `channels/kallaway/` (README, `data/video_list.tsv`: 103 videos, 41.1 hours); 2 transcripts saved; new `tools/youtube_captions/channel_captions.py` and `.github/workflows/yt-captions.yml`.
    - Blocked: YouTube returned HTTP 429 to this cloud session after 3 videos, and its bot check blocked GitHub's servers at video 1. Per the house rule the downloads stopped; one slow retry is scheduled. Open: if it fails, run the one-line command on the user's PC, or Apify after the user's yes.
    - Resolved: the user approved Apify and added the `APIFY_TOKEN` repository secret; `channel_captions.py --apify` ran in `yt-captions.yml` and saved the other 101 transcripts (cost about $0.00002). All 103 are in `channels/kallaway/transcripts/longform/` (559,643 words). The repo was renamed to `Strategy-and-transcriptions-downloader` the same day (docs updated).
    - Decode (one agent, every word read): 103 cards (`channels/kallaway/research/skill_decode/cards.md`); baseline (median 60K views, 22.4 minutes, 226 words a minute), patterns, pillars and contrasts with a noise floor (`channels/kallaway/research/strategy_decode/`, start with `MASTER_DECODE.md`; script `research/analysis_scripts/kallaway_contrasts.py`); 27 of his claims checked at original sources (10 error types). Main findings: hooks pillar 206K (3.4x), storytelling 107K, money 36K (0 of 8 hits), mindset 24K; length has no effect. Mission page: `channels/kallaway/playbook/kallaway_mission_page.html`.
    - Skills: `.claude/skills/kallaway-research` (Topic Finder + Deep Research under the hard rules) and `.claude/skills/kallaway-script` (Tanglish; 10 long-form and 8 reel patterns; our reel speed 186 words a minute from the user's own 75 reels, about 180 words a reel; long-form 152). Registry entry in `channels/skills_registry.json`; `make_brief.py` knows the K and KR pattern codes.
    - End-to-end test (`docs/skill_build_log/kallaway/test_runs.md`): research on "sends vs likes" (`channels/kallaway/research/dossiers/2026-11-10_instagram-sends-signal/`, 60 worked minutes, 32 claims: 24 verified, 8 eliminated, "Readiness: OK") and two Tanglish reels, KR1 Breakdown and KR7 Myth flip (`channels/kallaway/scripts/reels/`), both clean on `check_script.py`. The skeptical pass caught a compound claim, a scope slip (the 2021 list was Reels only), trackers that share one data source, and that public share counts are not DM sends.
    - Skill fixes from the test: `check_script.py` (all 4 script skills and `tools/skill_kit/`) now checks reel beats against the brief's word budget and warns when the close has no comment ask; the shared `research_guard.py` help says numbers from the same upstream data count once; `make_brief.py` (all 4 research skills) now refuses a brief whose topic, titles or hooks repeat its own DO NOT SAY list (it caught our own topic line, and one hook in the Think School PVR example, fixed: "India's biggest cinema company" in 2021 became "PVR, a cinema company"); the Kallaway error catalogue has 4 new error types and 3 new test questions; 4 new DO NOT SAY lines.
    - Found in our own data (read only): the 19 Jul 2026 analytics reel (Da9kM6jSEQq, 4,555 public shares on 113,515 views) carries the 17 Jul reel-length caption, reused.
    - Zip rebuilt under the same name with the 2 new skills. Open: the user picks one fixed sign-off line for their reels; the test reels are drafts, not approved.
26. **NukeIt growth strategy and competitor map (11 Nov 2026, Claude Code desktop, opened in `Desktop\Content`, not the repo).**
    - User request: read the ChatGPT "2027 Content Strategy" share chat (147 messages), then act as a pro content strategist and give two point-by-point HTML pages:
      - every action point from start to end, saying what the user does and what to delegate (the user keeps strategy, story, flow and scripting);
      - a competitor analysis of Tamil channels (in niche or not) plus up to 10 English ones (Aevy TV, Full Disclosure, Think School type), showing how each sells its content.
      - Research was to take 2 to 3 hours, be data-driven, and use top strategists' own videos (transcripts) as sources.
    - Made: `Strategy/nukeit/2026-11-11_growth-strategy/`:
      - `NukeIt_Growth_Action_Plan.html`: 44 actions tagged YOU or DELEGATE in 5 phases, team hire order, weekly rhythm, scoreboard, expert rules with deep links;
      - `NukeIt_Competitor_Analysis.html`: 17 Tamil and 10 English channels;
      - research reports, data tables, 41 strategist transcripts, and the ChatGPT chat itself.
    - Key findings:
      - Long-form is rising: last 4 videos median about 43K; Credit cards and IRCTC were the fastest starts ever.
      - Shorts fell: the last 13 have an 11.3K median, against 148K in May to June 2026.
      - 56% of days since Jan 2025 had no upload.
      - A faceless AI-thumbnail wave entered the niche (Biznez Stories, Paisa Stories, Mr.Tamilan), with low like rates.
      - Nobody in Tamil owns marketing and consumer psychology.
      - From 1 Feb 2027, Shorts earn only above 10M Shorts views per 90 days (checked at the YouTube blog).
    - How: 5 research agents ran in parallel (about 2.3 agent-hours). The session was opened outside the repo, so the one-agent rule in CLAUDE.md was not loaded. It applies from now on.
    - Open:
      - the team picks the weekly slot and the series name;
      - the "Your action points now" list in the plan;
      - turn the phases into an Operations plan when ready.
27. **Strategy, Operations and Automations folders; an owner-proof repo (11 Nov 2026).**
    - User request: a top-level `Strategy` folder where all strategy goes (only it grows when strategy work is done); `Operations` for execution and operational plans; `Automations` for content automations, run from there. The last two are empty for now. Everything must keep working if the repo's ownership changes.
    - Made:
      - `Strategy/`, `Operations/` and `Automations/`, each with a README (what goes in and what does not, how to add, rules, index) and a `_template/`;
      - `Automations/_shared/repo_context.py`: finds the repo root, owner, name, address and branch at run time from GitHub Actions variables or git. Tested 4 ways: in the repo, from another folder, as Actions under a new owner, and with a remote moved to another owner.
    - Docs now say how to find the address instead of assuming it: CLAUDE.md section 5, MASTER_GUIDE, STARTER_PROMPTS Prompt 1, `tools/cloud_gpu/README.md`, and the memory notes.
    - Nothing working depended on the owner name: the captions workflow already used relative paths, and `tools/export_chat.py` finds its own folder.
    - New memory note: `docs/claude_memory/repo-folders.md`. Rules added to CLAUDE.md ("Where new work goes", section 3).
    - Older strategy decodes stay in `channels/` because the skills read them there; `Strategy/README.md` lists them.
    - Also fixed a broken README link (the Think School row pointed to `thinkschool` instead of `channels/thinkschool`). Every relative link in the changed files was checked.
28. **Role time split and the automation backlog (11 Nov 2026).**
    - User request:
      - sort the content-strategist duties (Employment Agreement Clause 4: 25 duties + 2 general) into daily, weekly, monthly and every-3-months work, with a share of time;
      - list which duties a Claude agent can automate, for free, with only a Claude account;
      - make the trend scan keep only topics in our pillars, or say "no topic for today";
      - don't build any automations now; save it all for the future in the right folders and update the chat copy and memory.
    - Made:
      - `Operations/general/2026-11-11_strategist-role-time-split/README.md`: the duty table (Daily 44%, Weekly 37%, Monthly 11%, every 3 months 5%, as needed 3%), the assumptions, and the duties that need the strategist;
      - `Automations/BACKLOG.md`: 12 planned automations (6 full, 6 half), the free stack, and the trend-scan rules (4 pillars, 5-question filter, auto-reject list, "No topic for today", never pad).
    - Updated: the Operations and Automations READMEs (index and backlog link), the MASTER_GUIDE map, CLAUDE.md ("Where things are", section 3 rules, memory import) and the new memory note `docs/claude_memory/strategist-role.md`. Chat copy refreshed.
    - Open:
      - update the time split when the JD and KPIs arrive, and after 4 weeks of real time tracking;
      - build automations only when the user asks.
29. **"Keep it complete" rule for the new folders (11 Nov 2026).**
    - User request: make the README clear that Automations, Operations and the other new folders always get proper content and memory updates in future.
    - Made:
      - the root README has a new section, "Strategy, Operations, Automations", with what each folder holds now and a 5-step completeness checklist: template filled, index row, history entry, memory update, chat copy and push;
      - each folder README got the same checklist ("Keep it complete");
      - the rule was added to `docs/claude_memory/repo-folders.md`.
    - Full check of a fresh clone from GitHub (35 checks: files, indexes, checklists, rules, memory imports, links, dashes, owner-proof code, helper runs, pages and memory match local copies, no secrets). Fixed: an old code comment in `channels/nukeit/research/analysis_scripts/reel_timing.py` that named the owner. Chat copy refreshed.
30. **Three founder pages for Prabha: strategy, Sree's actions, team actions (14 Nov 2026, Claude Fable 5.2).**
    - User request: three very simple documents to give Prabha (NukeIt's founder and channel owner), reading like a conversation:
      - the 6-month strategy, with the data points and no action points;
      - Sree's action points by time frame;
      - the delegated action points, naming Prabha, Claude as the research assistant, the editors, the thumbnail designer and the rest.
    - Made:
      - `Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_6_Month_Strategy.html`: what NukeIt is, where we are, what our videos teach us, the field, 4 pillars, 9 strategies, day-90 targets, sources;
      - `Operations/nukeit/2026-11-14_six-month-action-points/`: `NukeIt_Sree_Action_Points.html` (this week, every week, month 1, months 2 and 3, months 4 to 6) and `NukeIt_Team_Action_Points.html` (Prabha, hosts, Claude, long-form editor, thumbnail designer, Shorts editor, posting team), with a filled README.
    - Checked:
      - no long dashes or emojis; all 8 source links live;
      - each page viewed at phone and desktop width;
      - the live channel page re-read on 14 Nov 2026: 89.5K subscribers, and the header still links to the Instagram handle `nuke_it__`.
    - Softened two lines that the 11 Nov data did not fully support: "0 of 15 descriptions link" became "almost none", and "weakest videos first" became "no trailer, the 3 biggest hits are not on the home page".
    - One agent only, no subagents. Copies of the three pages are also in the user's `Desktop\Content` folder.
    - Open:
      - Prabha's answers on the weekly slot and the series name;
      - names for the editor, designer, Shorts editor and posting team in the plan's Roles table.
31. **The three founder pages published as private links (14 Nov 2026, Claude Fable 5.2).**
    - After the pages were delivered, the user said "continue" to the open question about publishing them.
    - Published, private by default:
      - 6-month strategy: https://claude.ai/artifact/1oqyuy9eyTapvXTGTRKh5B
      - Sree's action points: https://claude.ai/artifact/JabmQMN39RhK29UstXYbej
      - Team action points: https://claude.ai/artifact/BRuNVNx4ZK2Fe9YEYjJRei
    - The published pages have the same text as the HTML files in the repo.
    - Recorded in README "Live pages for Prabha", CLAUDE.md section 5 (Published pages), the plan's README and the memory note `nukeit-project-context.md`.
    - Open: the user shares each page with Prabha from its Share menu. Prabha cannot open the links before that.
32. **Founder strategy page: the 9 strategy points rewritten as clear points and steps (14 Nov 2026, Claude Fable 5.2).**
    - User request: in the 6-month strategy page, fix only the section "Our strategy for the next 6 months":
      - each point must say exactly what we do, with steps where needed (for example "We sell the video before we make it") and a clear explanation a 10-year-old follows;
      - keep the wording;
      - long videos are 5 to 6 a month;
      - a typical standalone Short should be 50K or more;
      - change other numbers only where they depend on this.
    - Made: each of the 9 points now has a title, a one-line plain explanation where needed, a "what we do" list (numbered steps for point 6; yes and no lists for the topic filter; a "never use" list for safety) and the same "why" line.
    - Numbers changed outside that section, only 3: long videos by day 90 are 15 to 18 (was 12 to 13); by month 6 they are 30 to 36 (was about 26); typical standalone Short target is 50K (was 30K).
    - Checked at phone width; no long dashes or emojis. Republished to the same link. The repo copy, the strategy folder README ("Changes"), the plan README targets and the memory notes are updated.
    - Open: the other two pages (Sree's and the team's action points) still say 1 long video a week and 4 in month 1. The user said to leave them; we asked whether to align them.
33. **Founder pages: the user's cuts and rewrites, then all three aligned (14 Nov 2026).**
    - User request: remove the marked items, apply 3 rewrites, explain 2 of Prabha's items, and align all three pages so nothing stands alone or contradicts another page.
    - **Strategy page:** removed "These are our targets, not promises."
    - **Sree's page:**
      - removed the whole "This week" section (lock the slot, lock the series name, pick 4 topics, stop teaser Shorts, share the team list) and "hand over each script in two columns";
      - the user's rewrites: "Write the 4 standalone Shorts.", "Write the title and thumbnail idea for the video ahead.", and "Friday review" (was Monday).
    - **Team page:**
      - removed from Prabha: lock the slot, pick the series name, approve the banner, hire a second editor, first sponsor, decide the next 6 months;
      - removed from the editor: two-column script, clear not fancy, no film clips, keep 2 finished videos;
      - removed from the Shorts editor: find why Shorts dropped.
    - **Explanations added on the team page:**
      - why Prabha says yes or no to the title and thumbnail first (the thought process);
      - the two "real proof" formats: a shop video "Where your ₹100 goes" and a factory video "Inside a Tamil Nadu business", what Prabha needs to arrange, and why. Gobinath's Mahindra factory video re-checked at 1.8M.
    - **Aligned so the pages agree:**
      - Sree's weekly script line is now "1 to 2 long scripts (5 to 6 a month)", and month 1 is "5 to 6 long videos out";
      - "Fix our Shorts hooks" no longer points to the removed Shorts editor note;
      - "slot" wording replaced by "upload days" / "upload day";
      - the TV test video is "one of our 5 to 6 that month";
      - hosts shoot on "our fixed shoot days".
    - The plan README is aligned (timeline, roles, Friday review). The same 3 links are updated (strategy v3, Sree v2, team v2).
    - Kept on purpose: the series working name stays in the strategy page; the safety rule (no film clips) stays in the strategy page and in Claude's checks.
34. **NukeIt topic finder skill: research, a prediction model, the skill, a live test and 4 review rounds (14 to 15 Nov 2026).**
    - User request: one skill for Claude Code and Claude chat that finds NukeIt topics on 3 routes (Tamil Nadu, India to Tamil, World to Tamil), predicts whether a trend is still wanted after our 1 to 2 week production time, judges timeless topics on viewer psychology and value, listens to YouTube, Instagram and Reddit comments, ranks in many steps with reasons, checks saturation and script scope, and later retrains on our own audience data. The answer page must be very short and simple, with all sources at the end. Agents run one at a time.
    - **Research (5 reports, one agent at a time):** our videos decoded; viewer psychology and the algorithm (12 drivers, 4 gates); trend timing (223 India Wikipedia spikes: most news dies in about 2 days); audience listening (4,008 Tamil comments, Reddit, news: 25 themes); and a build plan for both Claude Code and Claude chat.
    - **Model v1.2:** 845 competitor long videos from 28 channels, scored blind from titles by 3 labellers, tested 3 honest ways and audited twice. Honest result: timing is the strong piece (a lasting trend ranked above a fading one about 84 times in 100); the views model only barely beats a coin (53 in 100), so it gives a range and never says "likely hit"; every pick is logged so our own videos settle it at retrain time.
    - **Skill `nukeit-topic-finder`** (`.claude/skills/nukeit-topic-finder/`): 7 ranking steps (fit, gates, timing, saturation, demand proof, value and scope, score), 12 standard-library scripts, `selftest.py` 130 of 130, upload checks pass. Registered in `channels/skills_registry.json`, the master zip and its README; new `docs/skill_build_log/master_v2/validate_skills.py`; `nukeit-research` mode A points to it; CLAUDE.md, MASTER_GUIDE and BACKLOG #7 updated.
    - **First real run, 14 Nov 2026:** `channels/nukeit/briefs/topic_finder/2026-11-14_topics.html` with 3 GO topics (Tata trusts own 66% of Tata Sons; your bank is an insurance shop; Murdoch's son's firm taking control of A2B). Run files and the prediction log are in `channels/nukeit/research/topic_finder/`.
    - **Research dossier:** `Strategy/nukeit/2026-11-14_topic-finder-research/` (reports, model reports and audits, the model kit, and `build_log/` with every test, review and fix).
    - Known gaps, told to the user: Instagram comments need paid Apify (the skill asks first); the Shorts lane and the Reddit fallback were not exercised in the test; no real claude.ai upload or Python 3.11 run yet; 6 older skills in the master zip still break claude.ai upload rules (the user's call). During fix round 2 an agent downloaded a public NSE PDF without asking; it was read and deleted.
    - **claude.ai test (15 Nov 2026), on the user's yes:**
      - The zip is uploaded to the user's claude.ai account, private to them (not published to the org).
      - The run started by itself from "NukeIt-ku indha week topic kudu", on Python 3.12.3 in the CHAT_SEARCH mode, and took about 10 minutes.
      - Result: 4 MAYBE (top pick: the auto that costs more than an AC cab) and 3 drops. The Shorts lane and the Reddit web-search fallback both ran.
      - Problems found: an A2B title said "Now Owns" for a deal that is only agreed (no rule for this yet), and there is no scorer calibration in Chat. Also 2 small ones: a wrong "File in our repo" label, and a reply longer than 5 lines.
      - In Chat every idea ends as MAYBE by design: the GO call needs Claude Code's YouTube supply count.
      - Log: `Strategy/nukeit/2026-11-14_topic-finder-research/build_log/09_claude_ai_test.md`.
    - **Version 1.0.1 (15 Nov 2026), on the user's "Yes, fix and re-upload":**
      - **Deal stage:** every idea sets `value.stage` ("not a deal" for most; talks, announced, agreed, approved or closed for a deal). `score_topics.py` refuses words that say more than that stage, in three tiers, and prints `check:` lines for softer cases. "closed" needs a cited source.
      - **Scorer offsets:** the Opus 5.5 offsets ship inside the skill for Chat. The first test's report overstated this; they move P by about 0 points, and the gain is consistent labels.
      - **Smaller fixes:** "Note:" source labels, a shorter Chat reply, inline `[S#]` ids must exist, and the date rule for news pages. Selftest has 144 checks; eval case 11 was added.
      - **Reviews:** four independent reviews ran one at a time. Three failed earlier designs: a check on every title blocked normal titles, and deal detection by word list let the claude.ai title through. The final design passes every probe case.
      - **The real runs did not change:** the 14 Nov run and the example rescore identically, with `value.stage` added.
      - **claude.ai:** the first upload and test chat had disappeared from the account (not by us), so 1.0.1 was uploaded as a new private skill. The retest on the A2B question wrote "Is Taking Control of A2B", stated the agreed stage in Careful, corrected "vaangidichaam" to "vaanga pogudhu", and used the offsets.
      - Log: `build_log/10` to `14` in the dossier.
    - **Full find-topics run on 1.0.1 in claude.ai (15 Nov 2026, on the user's "Yes, run it"):**
      - Result: 5 MAYBE topics (3 long, 2 Shorts) and 3 drops, in about 13 minutes. The top pick is Jio Prime's ₹300 price lock ("Jio Is Selling You Protection From Jio's Own Prices"). Next come Tamil Nadu's 7.29% price rise with the rice money chain, and the A2B deal.
      - The fixes worked: the A2B title read "Is Buying Most of", the offsets were applied, and the sources were labelled right.
      - New finding: the run hit claude.ai's tool limit for one reply (23 commands plus 7 tools) and needed "Continue" to attach the log.
      - The Chat prediction logs are not imported to the repo yet.
      - Log: `build_log/15_claude_ai_find_topics_v101.md`.
    - **Version 1.0.2 (15 Nov 2026), on the user's "if its good for my usecase do it":** fewer tool calls in Claude chat.
      - **What changed:** new `brief.py` (the references in 5 parts), `score_topics.py --page` (score and page in one command), and Chat rules in SKILL.md: about 20 searches including Reddit, no phone screenshots or HTML edits, and all files presented once.
      - **Review:** one independent review found no high issues; its medium and low ones were fixed. Selftest has 150 checks.
      - **claude.ai:** the skill was replaced in place (now v3). The run finished in one reply in about 9 minutes with about 22 tool calls (was about 52) and attached all 4 files. The top pick was bank-sold insurance ("Up to Half Your First Premium Goes to the Seller"), and the A2B card kept the agreed-stage wording.
      - **Reddit:** that run skipped it to stay inside the budget, so one or two Reddit searches were added to the budget afterwards. That last change was not re-run.
      - Log: `build_log/16_review_v102.json`, `17_v102_fewer_tool_calls.md`.
    - **The user's verdict (15 Nov 2026):** leave the Claude chat version as it is, and add no new code to the Claude Code version. Our assessment is that about 70% of the request works. The gap is views prediction, which needs our own logged videos, not more code.
    - **Live Claude Code run on 1.0.2 (15 Nov 2026), on the user's "Yes, run it":**
      - Run: CODE_LIVE Job A, one agent at a time (run, check, fix, confirm).
      - Result: 1 GO, "Why Your Loan Rate Rises Fast but Your FD Rate Rises Slow" (publish by 2 Dec, before RBI's 4 Dec decision; RBI minutes read), plus 6 MAYBE and 3 drops.
      - The independent check found 5 medium issues: an undated "after Diwali" claim, the Reddit fallback skipped, two repeats of our own Shorts, and noisy demand evidence. All were fixed and confirmed, and the main session fixed the last few.
      - Page: `channels/nukeit/briefs/topic_finder/2026-11-15_topics.html`.
      - Log: `build_log/18` to `22`.
    - **Everything pushed (15 Nov 2026), on the user's "Don't leave anything only in the folder":**
      - Every local work file of the build is now in `Strategy/nukeit/2026-11-14_topic-finder-research/work_archive/`: 2,302 files, with private paths cleaned and YouTube's public web key redacted.
      - What is in it: the raw research data (including the 8,183-video competitor pool and `driver_scan.py`), model work, tests, every review report, the 9 workflow scripts and their results, all 51 agent chats as markdown, and the saved tool outputs (screenshots, claude.ai page copies, 7 public PDFs the web tool saved on its own during research).
      - The 1.0.2 claude.ai upload zip is in `deliverables/`. Memory and the main chat copy are already in the repo.
      - Left out on purpose: raw `.jsonl` logs (account details; their readable copies are in), browser profile caches and repo clones. See the archive README.
    - **Version 1.0.3 (15 Nov 2026), on the user's "try to use API ... for Reddit and Instagram ... only one rule":**
      - What changed: new `scripts/api_listen.py` reads Reddit through its official API and our own Instagram comments through the Instagram Graph API. Keys come only from environment variables the user sets, and the script says "skipped" without them. There is one new A4 rule in SKILL.md, plus `references/api_setup.md`. Selftest has 156 checks.
      - Review: one independent review found no high issues. Its medium point, that Reddit has had to approve API access since Nov 2025, is now in the setup steps, and its low points are fixed.
      - Not tested against the live APIs, because no keys exist yet. claude.ai stays at 1.0.2, as the user asked.
      - Log: `build_log/23`, `24`.
    - **Keys set-up for another PC (15 Nov 2026):** the user will add the keys on another PC. New `tools/set_api_keys.ps1` asks for each key with the input hidden, saves it as that Windows user's environment variable (never in the repo), and `-Check` shows which keys are set. It is linked from `tools/README.md` and MASTER_GUIDE. The skill itself is unchanged.
    - **Topics for Prabha, three weeks ahead (15 Nov 2026), on the user's request:** Prabha asked for topics to publish around 6 Dec, next to his planned loan app and airport scripts.
      - Run: CODE_LIVE with `lead_days` 21 in its own folder (`channels/nukeit/research/topic_finder/2026-11-15_3week/`), one research agent and then one checker.
      - Picks: Tata trusts own 66% (GO), repo-linked loan vs FD (GO), Jio's ₹300 price lock, a Surf Excel Short, a Namakkal egg price Short, and the IPL auction bid vs pay as the one trending topic (13 to 15 Dec). The four MAYBEs only need their Tamil YouTube counts.
      - Left out by the user's call: Nvidia and the Anthropic IPO (not trending in 3 weeks).
      - PDF for Prabha: `channels/nukeit/briefs/topic_finder/2026-11-15_prabha_topics_for_6_dec.pdf`. Log: `build_log/25`.
      - The user then trimmed the PDF to 3 topics (Tata, the Surf Excel Short, Loan vs FD) and removed the notes, so it has no trending pick.

## Decisions to keep

| Decision | Reason |
|---|---|
| No free proxies, no browser cookies, stop on IP block | Safety: protects the user's accounts and IP |
| State the Apify cost and get a yes before any paid run | The user pays for it |
| Whisper with no prompt or hotwords, ratio 2.8, no_speech off | Tamil-specific; tested on real NukeIt audio |
| "We" voice, short points, no dashes, no emojis | The user's repeated corrections |
| Every number sourced and dated | The work goes to the founder; it must be defensible |
| New page for each deliverable type | The user asked for it explicitly |
| Song lyrics removed from the Jana Nayagan raw transcript (from 6:37) | Copyright |
| Never delete audio, vocals or any audio/video file | The user's decision, 21 Oct 2026 |
| Never push the saved Instagram HTML pages, not even cleaned | They hold the logged-in viewer's session data |
| One agent only for big work, no subagents (5 Nov 2026) | Subagents used tokens too fast; time is fine, tokens are not |
| Strategy in `Strategy/`, plans in `Operations/`, automations in `Automations/` (11 Nov 2026) | Each kind of work grows in its own place; strategy work grows only `Strategy/` |
| The repo must work under any owner or name (11 Nov 2026) | The user may change the repo's ownership; relative links and `repo_context.py` keep everything working |

## What's next

See [`MASTER_GUIDE.md` Part 10](MASTER_GUIDE.md#part-10-whats-next-open-tasks). In short:
1. **Ask the user which long-form picks the founder approved.**
2. **Watch the posting windows** (as of 21 Oct 2026):
   - Sun TV / Jailer 2: by about 3 Nov, while Jailer 2 is in theatres.
   - Diwali discount: by 1 Nov (Diwali is 8 Nov).
   - CSK: mid-Nov to early Dec, before the IPL auction (likely 15-16 Dec 2026).
   - Campa, MRF and Hatsun: no deadline.
   - Before scripting, re-check the Jailer 2 numbers, the auction date, the MRF share price and the Aavin farmer price.
3. Review and finish the Reel 2 (Zoho) script.
4. Write scripts for reels 3-6.
5. **Backup reel topics** (already fact-checked; dates need refreshing). They are in the `verified` list of `channels/nukeit/research/reels_topic_research_and_factcheck.json`:
   - RBI hike and your EMI tenure (`tre-04`);
   - Purattasi chicken prices (`tam-01`);
   - tomato price swings (`tre-08`);
   - Jailer 2 week: who takes your ticket and popcorn money (`pil-1`). It repeats the Sun/Jailer angle, so use it sparingly.
   - **Do not use `tre-02` (Deepavali omni bus):** the user dropped it.
6. Ask the user whether to restore the opening words the zigzag pass dropped (item 9).
7. Expand the long-form picks into full scripts. Brief v1 has minute-by-minute plans to start from.
8. Re-check fast-moving facts before shooting.
9. Think School #164 still has no transcript (age-restricted). The only way: open it while signed in to YouTube, click "...more", then "Show transcript", and copy the text. Never use cookies.

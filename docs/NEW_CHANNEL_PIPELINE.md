# New channel pipeline: from transcripts to finished research and script skills

**What this is:** the full rulebook Claude follows when the user says, for any YouTube (or Instagram) channel:
> "New channel: <name>, <link>. Get the transcripts and build its research and script skills."

The user does nothing else. Claude runs every step below, in Claude Code, in this repo, in one session (one agent, no subagents), and saves to GitHub after each step. It is the same process that built NukeIt, Epaphra and Think School (4 to 9 Nov 2026), with every lesson from those builds written in as a rule.

**The bar (the user's words, 5 Nov 2026):** the research skill must give research about 10x better than the channel, and end with an HTML or PDF brief holding every detail, story and touch point. The script skill, given that brief, must write like the channel or better, in every structure the channel uses, with stories told so the viewer stays to the end. Everything taken from the transcripts must live inside the skills, so they work with no transcripts at hand. The brain goes inside every skill. One zip, in GitHub and in chat.

---

## The 12 steps (each ends with "save to GitHub")

| Step | What happens | Tool or file | Done when |
|---|---|---|---|
| 1 Intake | Restate the channel, links, language, formats (long-form, Shorts, reels), how many videos and which (default: every case-study video of the last 12 to 24 months, no podcasts or announcements). Pick the slug (lowercase letters and digits, e.g. `financeboosan`) and folder. Ask the user once only if something cannot be decided | `channels/_template/` | the plan is written in `channels/<folder>/README.md` |
| 2 Video list | List every video with id, title, date, duration, views, likes, comments. Show the list (dry run) before any download | `tools/youtube_captions/yt_transcripts.py <url> --list-only`, or yt-dlp `--flat-playlist` (tools/README.md section 2, step 1) | `channels/<folder>/data/video_list.tsv` saved |
| 3 Transcripts | Choose the tool by language. English or Hindi with captions: `tools/youtube_captions/` (Apify first if a token is set, then local, then yt-dlp). Tamil, Tanglish or music-heavy speech: `tools/tanglish_whisper/` (audio, Demucs, Whisper large-v3, Roman-script Tanglish). No NVIDIA GPU: `tools/cloud_gpu/` (budget under $5, ask first). One video or reel: `tools/transcribe_skill/`. Instagram reels: the sister repo `Trancription-downloader` harvests them; read its output, never change that repo | tools/README.md | one text file per video in `channels/<folder>/transcripts/` |
| 4 Transcript check | Count spoken words only (strip `[0:04]` timestamps and `[?]` or `[unclear]` marks: counting them inflated words by about 10% once). Flag empty, music-only or very low density files and redo them once. List unrecoverable videos for the user (age-restricted: the manual "Show transcript" route, never cookies) | `.claude/skills/channel-strategy-brain/scripts/measure.py transcripts` | a transcript table (videos, words, words a minute, unclear share) in `research/strategy_decode/` |
| 5 Decode | Run the brain's decode in full, reading every word: baseline and tiers, two cards per video, web verification of the channel's own claims, contrast mining, Step 5b (structure label for every video, 2 exemplars re-read per pattern, story types, research needs per pattern), the 30 lenses, the 12-seat panel, the answer | `.claude/skills/channel-strategy-brain/SKILL.md` Steps 2 to 8 | MASTER_DECODE written; gates G1 to G7 and G13 pass |
| 6 Start the skills | Create both skill folders, the channel-neutral tools and the channel profile (measured words a minute from step 4), and register the channel | `python3 tools/new_channel_skills.py <slug> --name "..." --folder channels/<folder> --wpm-longform N [--wpm-reel N --reel-words LO HI --reel-median N] --accent "#hex"` | folders exist; `channels/skills_registry.json` has the entry |
| 7 Build the research skill | Fill `SKILL.md` from the decode: HARD RULES block (copy from any finished research skill: the 60 to 120 minute worked-minutes clock by type and category, 3 to 5 checks per claim, search until clear, eliminate the rest, DO NOW after a HOLD), modes, layers L0 to L7 with time boxes, gates; and the references: source atlas, research paths, error catalogue, fact-check protocol, dossier template, topic engine, `pattern_research_needs.md`, per-video research ledgers | brain Step 9 and `deliverable_specs.md` section 4 (items 1 to 15) | acceptance checklist passes |
| 8 Build the script skill | Fill `SKILL.md` and references: `script_patterns.md` (every structure the channel uses, chapter-wise, whole story, non-linear, mystery, money trail..., each with examples, measured beats in % and words, writing instructions, variants, and where the channel slipped; a picker; P1 picks the pattern first), `storytelling_craft.md`, beat maps, hook library, phrase bank, story and analogy bank, annotated examples, template, checklist, per-video story and word banks, the user's taste rules kept separate | brain Step 9 and `deliverable_specs.md` section 5 (items 1 to 20) | acceptance checklist passes |
| 9 Mission page | The channel's mission page (23 sections, light and dark, phone width, no icons or dashes) | `references/templates/mission_page_skeleton.html` | rendered at 1280 and 390 px and looked at |
| 10 Test end to end, in 2 patterns | Research one fresh topic with the finished research skill (full clock, real checks) to a brief that prints "Readiness: OK"; write it in the recommended pattern and in one other; both must pass `check_script.py`. Fix the skill (not just the draft) for every miss. Then a held-out replication test and two fresh critiques | brain Steps 10 and 11 | test log in `docs/skill_build_log/`; no "must" open |
| 11 Make it self-sufficient and package | Set `example_dossier`, `example_scripts`, `mission_page` and any snapshot files in the channel's registry entry. Run `python3 docs/skill_build_log/master_v2/build_snapshots.py` (tools, snapshots, examples, the brain and pattern files go into both skills), then `build_zip.py` (same zip name every time). Copy the skill folders outside the repo and run the tools on the bundled examples | `channels/skills_registry.json` | standalone run clean; zip rebuilt |
| 12 Save and report | PROJECT_HISTORY entry, `channels/README.md` row, memory and CLAUDE.md if the user gave new preferences, chat export, commit and push (branch and main), send the zip in chat, reply in 5 short lines | CLAUDE.md "After EVERY change" | "Saved to GitHub." |

---

## Hard rules for every new channel build

1. **Read everything.** Every word of every in-scope transcript, in upload order, before writing any rule. Never sample to save time.
2. **One agent, step by step** (user rule, 5 Nov 2026). No subagents. Save tokens by working smarter (scripts for counting, summaries before full files, results written to disk once), never by doing less.
3. **5 rounds, never skipped:** decode (R1 patterns, R2 storytelling, R3 research by pattern, R4 end-to-end tests in 2 patterns, R5 self-sufficiency and packaging). Each round: check the transcript layer, decode, build, check, fix.
4. **Every rule carries evidence:** E (video ids, numbers, baseline, n) or I (our judgment, with a grade). No number from memory.
5. **Measure, never guess:** speaking speed, words a video, beat positions and word budgets come from the transcripts (spoken words only).
6. **The research skill always gets the hard research rules** (`evidence_rules.md` section 16) and `research_guard.py`: 60 to 120 worked minutes by type and category, 3 to 5 independent checks per claim (5 for load-bearing numbers, with the original), conflicts searched until the original settles them, anything still unclear or wrong eliminated, only VERIFIED claims in the brief, and real work at once after any HOLD (never wait, sleep or end the turn).
7. **The script skill always gets** every pattern the channel uses with detailed writing instructions, the story craft, the checker with the channel profile, and worked examples.
8. **Our identity, never theirs:** no copied branded lines, sign-offs or names. The user's taste rules (CLAUDE.md section 3) are kept separate and win.
9. **House rules everywhere:** no em or en dashes, no emojis or icons in layouts, every number with a source and date, "not investment advice" where money is discussed, never a buy call.
10. **Safety for downloads:** no free proxies or cookies; stop on an IP block or HTTP 429; paid runs only after the user's yes, capped; one fallback try each, then stop and report; read third-party code before running it; media and models never go to GitHub.
11. **Leave other repos alone.** The sister repo `Trancription-downloader` is read-only for this work.

## What the user types (copy-paste)

```
New channel: <name>, <YouTube or Instagram link>. Language: <Tamil/Tanglish/English/Hindi>.
Follow docs/NEW_CHANNEL_PIPELINE.md end to end: get the transcripts, decode the channel with channel-strategy-brain,
build <slug>-research and <slug>-script with every pattern, the story craft, the hard research rules and the brief,
test them in 2 patterns, put everything in the zip, save to GitHub and send me the zip.
```

## Files that make the repo dynamic

| File | Role |
|---|---|
| `channels/skills_registry.json` | the list of every channel and its skills; the build tools read it |
| `tools/new_channel_skills.py` | starts a new channel's two skill folders and registers it |
| `tools/skill_kit/` | master copies of the channel-neutral tools (`research_guard.py`, `make_brief.py`, `brief_schema.md`, `check_script.py`) |
| `docs/skill_build_log/master_v2/build_snapshots.py` | fills every registered skill (tools, snapshots, examples, brain, pattern files) |
| `docs/skill_build_log/master_v2/build_zip.py` | builds the one zip of all registered skills, same name every time |
| `.claude/skills/channel-strategy-brain/` | the decode and build method (Steps 0 to 12, gates G1 to G15) |

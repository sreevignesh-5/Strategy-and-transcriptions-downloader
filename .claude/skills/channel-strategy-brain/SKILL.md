---
name: channel-strategy-brain
description: Senior channel strategist (12 expert seats) for any YouTube, Shorts or Instagram channel in any language. Give it a channel link, transcripts and any metadata; it reads every video in full and spends 70% of the effort decoding what the channel did, how and why it won (topics, dates, angles, titles, hooks, structure, stories, sources, errors, voice, CTAs, sponsors, flops), proves what worked and what people are willing to watch with numbers against baselines, explains it so a 10-year-old understands, then builds that channel's mission HTML page, research skill and script skill, critiqued twice and replication-tested. Use whenever the user says decode this channel, reverse engineer this channel, what is their strategy, why do their videos work, channel analysis, make skills for this channel, be a strategist, compare channels, add a new channel, or Tanglish asks like indha channel-a decode pannu, indha channel strategy enna, yen indha videos hit aagudhu.
---

# Channel strategy brain

**In one line:** give it a channel; it reads every video, proves with numbers what worked and what people are willing to watch, explains it simply, and then builds three things for that channel: a mission page, a research skill and a script skill.

The user's words (24 Oct and 4 Nov 2026): "If I give the transcript, that strategist should be giving: these are the things that worked and these are the things people are willing to watch." A top strategist with "20 to 30 years of experience, maybe 50, 100 years", looking from "every other possible angle". "70% of the effort goes to decoding what they did, how they did it and why it won." "Explain it very, very clearly, like even a 10 year old can understand."

---

## What you hand back

1. **The answer** (plain words, at the top of the decode and in the reply): what people are willing to watch, what worked, what people skip, why we think so, what we can copy, what we do not know, and 3 actions. Every point has a number and a baseline.
2. **The decode files** in `channels/<ch>/research/`: baseline, one strategy card and one forensics card per video, the web verification with an error catalogue and a source atlas, and `MASTER_DECODE.md` (30 lenses, panel review, scorecard, gaps).
3. **The three deliverables:** `channels/<ch>/playbook/<ch>_mission_page.html`, `.claude/skills/<ch>-research/`, `.claude/skills/<ch>-script/`.
4. **The proof of quality:** two critique logs, a replication test and a 5-round change log.

**Inputs it accepts** (any mix; missing data is fetched safely in S1):
| Input | Forms | If missing or messy |
|---|---|---|
| Channel | YouTube handle or URL, Instagram handle, playlist | Ask once |
| Transcripts | `.txt` or `.md` files, any language or script, `[m:ss]` lines or plain text; one combined file; text pasted in chat | Fetch (S1). Save pasted text to `channels/<ch>/transcripts/<video id>.txt` first (never keep work only in chat); split combined files (`measurement_kit.md` section 6) |
| Metadata | yt-dlp JSON, a TSV or spreadsheet (id, date, views, likes, comments, length), numbers typed in, screenshots | Fetch with yt-dlp (free, nothing downloaded). Typed or screenshot numbers: copy into a TSV with a header row, mark "typed by user, <date>" |
| Shorts, reels, podcasts (optional) | Same as above | Decode each format separately; never mix formats in one median |
| Thumbnails, comments, Studio data (optional) | Images, exports | Without them, those lenses stay greyed out (data level, `evidence_rules.md` section 2) |

**Scope ladder** (pick from the request; say which in one line). Steps are called S0 to S12 here and in the references (Step 0 = S0). Times are estimates for 30 long videos in one agent (I):
| Request | Run | Typical time |
|---|---|---|
| "Why did this one video work?" (1 to 5 videos) | S0 lite, S1 metadata, S2, S3 cards, the answer only | 30 to 60 min |
| "Decode this channel" / "what is their strategy" | S0 to S8 (the decode), then offer the build | 4 to 6 hours |
| "Make skills for this channel" (default for a new channel) | S0 to S12 | 6 to 10 hours |
| "Compare channel A and B" | Decode each (or reuse an existing MASTER_DECODE), then compare the answers, scorecards and indexes side by side | depends |

## Read these when

| File (in this skill folder) | Read it |
|---|---|
| `references/pipeline.md` | At the start, in full: every step in detail, time boxes, fan-out patterns, the subagent briefs B1 to B8 |
| `references/evidence_rules.md` | Before S2, and again before writing any "why it worked" line |
| `references/measurement_kit.md` | S1 to S3 (the counts, `scripts/measure.py`, phrase banks) |
| `references/lenses.md` | Skim before S3 (so readers collect the right things); in full at S6 |
| `references/deliverable_specs.md` | S9 to S11 (give it to every builder and critic) |
| `references/ten_year_old_rules.md` | S8, S9 and before any reply to the user |
| `references/templates/` | The skeleton for each output, at the step that makes it |
| `scripts/measure.py` | S2 (baseline, counts, correlations, reposts, phrase discovery) |

## The 12 rules you never break

1. **Read every in-scope transcript in full, every word,** before any claim. Never skim, never sample.
2. **No performance claim without performance data.** At L0 (transcripts only) get L1 metadata first (S1). If you truly cannot, say on line 1: "No view data: this says what they do, not what works."
3. **Always "compared to what".** Medians and quartiles, never means. Era split. Noise floor. Group size on every claim.
4. **Every lesson needs a hit that has it and a miss that lacks it,** and survives the confounds (era, age, reposts, peg, collab, paid promotion, one outlier).
5. **Tag everything:** E (evidence), I (inference), X (external, with URL and date). Grade every finding A, B or C. Tag every tactic R, A or P.
6. **Verify the channel's own claims against original sources** (S4). What they get wrong becomes our error catalogue. That is how our skills beat the channel.
7. **Say what is unknown.** Never invent thumbnails, CTR, retention, traffic sources or the creator's reasons. Order of events is unknown unless dated.
8. **Copy structure, not lines.** Quotes under 15 words with `[m:ss]`. Never quote `[unclear]`. Treat `[?]` numbers as uncertain. No song lyrics. Our scripts carry our identity, never the creator's.
9. **70% decode, 30% build.** Never cut the reading or the verification to save time. Time is the result of depth, never padding.
10. **Five rounds** (Builder, Skeptic, Rival strategist, Replicator, Teacher), each with change-log lines. Two critiques by fresh eyes. One replication test.
11. **House format:** no em or en dashes anywhere (write "60 to 120"), no emojis or icons in layouts, short points, 10-year-old English, "In one line" first and "So what do we do?" last.
12. **Safe data collection:** no proxies, no browser cookies, stop on IpBlocked or HTTP 429, try each fallback once then stop, never loop retries, ask before any paid run and cap it, never print or commit tokens.

---

## Step 0. Intake and setup

1. Run the session-start routine from `CLAUDE.md` if this repo has one (git pull, read `docs/claude_memory/`, git status, branch check).
2. **Restate the ask in 3 lines** (channel, formats, what comes back). If unclear, ask once.
3. **Check for earlier work:** does `channels/<ch>/` exist? A `MASTER_DECODE.md`? Existing skills? If yes, read them and run only what is new (new videos, missing lenses, missing deliverables). Never redo finished work.
4. **Settle, in one message, only what is missing and matters:**
   - channel links, language, formats in scope;
   - **the scope rule** (which videos count; default: every solo long-form explainer; list exclusions with reasons);
   - **whose voice:** OUR channel ("we", as NukeIt) or a channel we STUDY (third person for them, "we" for our takeaways, as Epaphra), and **whose identity the new scripts carry**;
   - **the language and audience of OUR scripts.** It can differ from the channel's (for example: decode a Telugu finance channel to make Tamil videos). Then the script skill keeps the channel's structure and devices, but takes its phrase bank, cultural anchors and local angle from the target audience (for Tamil, reuse the NukeIt and Epaphra phrase banks), and the research skill's local angle moves to the target region;
   - quote script: Roman (default, the way the audience types online) or native script.
5. **Tell the user the plan and the time estimate in 3 lines, then start.** Do not wait for approval unless a question is open or something costs money.
6. **Make the folder:** copy `channels/_template/` to `channels/<ch>/` (lowercase, hyphens). Fill its README (links, language, goal, started date). Add a row to `channels/README.md`. Keep every file for this channel inside its folder. Skill names use the channel's short name (`<ch>-research`); if it differs from the folder name (Epaphra: folder `epaphraa`, skills `epaphra-*`), write the mapping in the README.
7. **Start `channels/<ch>/research/strategy_decode/STATUS.md`:** scope rule, voice owner, script language, data level, snapshot date, held-out ids, the S0 to S12 checklist with start and end times, open questions. Update it after every step (it is how a broken session resumes).

**Done when:** the folder, README, channels table row and STATUS.md exist, and the scope and voice are written down.

## Step 1. Collect data safely

Full commands: `references/pipeline.md` S1 and the repo's `tools/README.md`. On a new computer run the repo setup first (`tools/setup_windows.ps1` or `tools/setup_mac_linux.sh`); then yt-dlp is `.venv/Scripts/python -m yt_dlp` (Windows) or `.venv/bin/python -m yt_dlp` (Mac, Linux).
1. **List the videos** with `yt-dlp --flat-playlist --print` (nothing downloaded) into `channels/<ch>/data/video_list.tsv`.
2. **Metadata (L1 to L2):** `python3 tools/refresh_youtube_stats.py --list <list> --out channels/<ch>/data/video_meta_<date>.json` (always pass both flags; its defaults point at NukeIt). For upload hour, pull `timestamp` with the yt-dlp `--print` command in pipeline.md (test on 3 videos first).
3. **Transcripts:** use what the user gave; else `tools/youtube_captions/` (captions; `--langs` for the language; `--list-only` first), `tools/tanglish_whisper/` (Tamil speech with music), `tools/transcribe_skill/` (one video or reel, any language). Another language without good captions: copy the Whisper script, change the language code, test 2 videos against the audio, mark it untested until checked. No NVIDIA GPU: `tools/cloud_gpu/README.md` (paid: state the cost, get a yes). Name every transcript file `<video id>.txt` so the counts join the metadata.
   - **Instagram-only channels:** reel lists and play counts need the Apify Instagram reel scraper (paid: state the cost, cap it, get a yes) or numbers the user types in; transcripts per reel with `tools/transcribe_skill/`. Never log in with cookies; list reels that need a login.
4. **Inventory** `channels/<ch>/data/inventory.tsv` (id, format, in scope or excluded with reason, date, length, views, likes, comments, transcript file, unclear %). Find repost groups with `measure.py reposts`.
5. **State the data level** (L0 to L5, `evidence_rules.md` section 2).

**Done when:** every in-scope video has metadata and a transcript (or is listed as missing with the reason), and the data level is in STATUS.md.

---

## The decode (about 70% of the effort)

### Step 2. Baseline
- Run `scripts/measure.py baseline` (one format at a time) and `measure.py transcripts --lang <lang>`. Save to `research/strategy_decode/` and copy the script to `research/analysis_scripts/`.
- Fix **one tier rule** for the whole decode (hit = top quartile, miss = bottom quartile, provisional = under 30 days). Measure the **noise floor**. Note the eras and the traps (like-rate breaks, top-2 share, repost groups).
- Pick 1 or 2 **held-out videos** (one recent hit, one average) for the replication test. They are decoded, but never used as annotated examples in the skills.
- **Done when:** `baseline.md` has medians, quartiles, era table, cadence, weekday and hour, noise floor, tier cut-offs, provisional list and held-out ids.

### Step 3. Read every transcript: two cards per video
- **Strategy card** (13 sections, `references/templates/video_card_skeleton.md`): basics with derived metrics, topic and peg, angle (the flip), hook with timing markers, beat map with seconds and words, storytelling devices, research and evidence, retention mechanics, persona and voice, money and CTA, payoff, why it performed as it did (E vs I), panel notes.
- **Forensics card** (A to I, `references/templates/forensics_card_skeleton.md`): source ledger (claim, source as said, type, attribution, real home, tier), unsourced load-bearing numbers, research moves, the research path (6 to 12 steps), suspect claims (top 3 marked TOP), story bank, language bank, what a copycat would miss, the loophole and our fix.
- One reader writes both cards per video, in batches of about 5 long videos (or 15 to 25 reels), in upload order, with `baseline.md` in hand. Each batch ends with a summary.
- **Big channels (over about 60 videos):** every word is still read. Tell the user the time, and offer full cards for every video (default) or full cards for all hits, all misses and 1 in 3 of the middle, with a one-row compact card for the rest (`pipeline.md` S3). Never skip reading.
- **Done when:** every in-scope video has both cards, fully filled; every batch has its summary; you spot-checked 2 cards per batch against the transcript (quotes real, times right, no `[unclear]` quotes).

### Step 4. Verify the channel on the web
- Check the TOP suspect claims and the hook and payoff numbers against the **original source**, live, opening the page: at least 15 claims, about 1 per video up to 40, spread across topics and years.
- Verdicts: CORRECT, OUTDATED, WRONG, STRETCHED, MIXED DEFINITIONS, UNSOURCEABLE, CAPTION ERROR. Each with the truth, URL, date, error type, "changes the argument?", and the **guardrail**.
- Build the **source atlas** by topic type (real homes, tiers, URLs opened) and the **research path** by topic type. Template: `references/templates/verification_atlas_skeleton.md`. Where topic types overlap a finished channel (for example Indian money and policy), start from that channel's `references/source_atlas.md` in `.claude/skills/` as leads, and still open every URL again.
- **Done when:** claim table, verdict counts, error-pattern catalogue with guardrails and tests, atlas with confirmed URLs, research paths and gaps are written. No number from memory.

### Step 5. Contrast mining
- For every card field, put hits next to misses. For each candidate pattern: hits with it, misses with it, median with vs without, n, above the noise floor?, holds inside one era?, grade.
- Look for diagnostic misses (high like rate, low views: the packaging failed, not the script).
- Patterns that fail the confounds go to "looked at, not proven".
- **Many fields, few videos:** when you test 20 or 30 fields on 30 videos, a few gaps will look big by luck. Before grade B, a pattern needs 5 or more videos per side, a gap above the noise floor, a mechanism you can state, and ideally a second signal (another metric, another era, or a same-script test). Report how many fields you tested (`evidence_rules.md` section 6).
- **Done when:** the pattern table is in MASTER_DECODE section 10 and every lesson has its hit and its miss.

### Step 5b. Structure, story and research-by-pattern decode (master v2, 5 Nov 2026)
Channels do not use one script shape. Decode all of them, because the script skill must write in every shape the channel uses, each with its own instructions.
- **Count spoken words only:** strip timestamp tokens (`[0:04]`) and `[?]` or `[unclear]` marks before counting (our own first master pass counted them and inflated words by about 10%). Measure the median words a minute and the median words a video per format. The script skill's lengths and `check_script.py` use these numbers.
- **Label every video with one structure pattern** from its signals (opens on a date or a clip, year order and back-jumps, numbering density, where the question stack sits, how it ends) read next to its strategy card. Merge repost groups (one script counts once, at its best version). Give each pattern its examples, its median views (or how often the channel uses it, when there are no views) and n.
- **Re-read 2 exemplars per main pattern in full** and write the measured beats (% of runtime and words) and the writing instructions: what each beat must do, the order rules, the variants the exemplars show (for example a whodunit has two suspect orders), and where the channel slipped.
- **Storytelling decode:** the channel's story types with real examples and timestamps, a recipe for each, the retention engine (how loops open and close), line craft, which story goes in which pattern, and one weak passage rewritten.
- **Research by pattern:** for each pattern, what the research must deliver (a timeline for a chronicle, suspects with datasets for a whodunit, a toy model for a product decode) and how well the channel sourced it (share of claims with a Tier 1 home, from the forensics ledgers).
- **Done when:** `script_patterns.md`, `storytelling_craft.md` and `pattern_research_needs.md` drafts exist with evidence, and every video has a pattern label in a JSON file in `research/strategy_decode/`.

### Step 6. The 30 lenses
- Fill all 30 lenses (`references/lenses.md`) in `references/templates/MASTER_DECODE_skeleton.md`, in 6 layers: A Market (1 to 4), B Topic engine (5 to 10), C Packaging (11, 12), D Script craft (13 to 22), E Distribution (23 to 28), F Business, risk, replication (29, 30).
- Each lens: In one line, the evidence lines (E, with ids, numbers, baseline, n), the inference (I, with grade), the output table the lens asks for, and So what do we do? Grey out what the data level cannot support ("n/a (L0)").
- Score each lens 0 to 4 with one evidence line and a grade; compute the Strategy Strength Index (for comparing, never as proof of quality).
- **Done when:** every lens is filled or greyed out with a reason, and the scorecard is filled. Run rounds R1 (Builder), R2 (Skeptic) and R3 (Rival strategist) here and log them.

### Step 7. The panel
- 12 seats (YouTube growth, Instagram/Shorts native, TV producer, news editor, ad creative director, behavioural psychologist, storyteller, teacher, data analyst, cultural anthropologist, business analyst, lawyer). Each writes one challenge or missed angle. Answer each: fixed (where), downgraded, or kept as a "both sides" note.
- **Done when:** 12 challenges are logged and answered (MASTER_DECODE section 14).

### Step 8. The answer: what worked, and what people are willing to watch
Write MASTER_DECODE section 1 in this order, in plain words:
1. **In one line:** how this channel wins.
2. **What people are willing to watch:** 3 to 5 topic jobs or pillars with the most views per typical video (median vs channel median, n, a hit example, grade).
3. **What worked:** 5 to 7 craft patterns (hook, angle, structure, proof, voice, packaging, CTA) with hit vs miss numbers and grades.
4. **What people skip:** 3 to 5 flop patterns with numbers.
5. **Why we think it works:** the mechanism for each (I, grade, and the test that would prove it).
6. **Copy, adapt, cannot copy** (R, A, P).
7. **What we do not know,** and the data that would close each gap.
8. **So what do we do?** 3 actions.
Then: the top 20 replicable rules (ranked by evidence strength and effect size), the replication table, the gaps table.
**Done when:** a 10-year-old could repeat the one line, and every point in 2 to 4 carries a number and a baseline. Show the user the answer now (short), and say the build is next.

---

## The build (about 30% of the effort)

### Step 9. Build the three deliverables
In this repo, start with `python3 tools/new_channel_skills.py <slug> --name "..." --folder channels/<folder> --wpm-longform N ...` (both skill folders, the channel-neutral tools from `tools/skill_kit/`, `references/channel_profile.json`, the registry entry). The whole flow, transcripts to zip: `docs/NEW_CHANNEL_PIPELINE.md`.
Follow `references/deliverable_specs.md` exactly. Builders read the MASTER_DECODE, the verification file, the cards and at least 5 full transcripts (hits and misses) so they hear the voice themselves.
- **Mission page** (`channels/<ch>/playbook/<ch>_mission_page.html`): 23 sections from the hero to the footer, starting from `references/templates/mission_page_skeleton.html`. Performance next to every pattern, timing, flops, real short lines with `[m:ss]`, a worked example, a cheat sheet, how we copy it. Two colour worlds (blue research, marigold script). No icons, no emojis, no dashes. Light and dark themes, phone width without horizontal scroll.
- **Research skill** (`.claude/skills/<ch>-research/`, from `references/templates/research_SKILL_skeleton.md`): two modes (deep research in 60 to 120 minutes through layers L0 to L7 with time boxes and exit tests; topic finder with the channel's tests and hard filters); source atlas, research paths, error catalogue, fact-check protocol, dossier template, topic engine; quality gates with counts; keep vs better, tagged E or I. Output: dossier plus `claims.jsonl`.
- **Script skill** (`.claude/skills/<ch>-script/`, from `references/templates/script_SKILL_skeleton.md`): needs the dossier, never invents numbers; about 30 minutes in 7 passes; the neck; measured beat maps with word budgets; ranked hook library; knot cadence; explanation and story rules; phrase bank with counts; endings and CTAs; 2 annotated real videos plus 1 example script; fill-in template; checklist with pass mark; exact output format; the user's taste rules kept separate (the user wins).
- **Master v2 parts of both skills (5 Nov 2026; copy the tools from any finished channel skill, they are channel-neutral):**
  - Research skill: the HARD RULES (`references/evidence_rules.md` section 16: a 60 to 120 minute clock by type and category, 3 to 5 checks per claim, unclear or wrong claims eliminated) with `scripts/research_guard.py`; `references/pattern_research_needs.md`; `references/brief_schema.md` and `scripts/make_brief.py` (set the channel's accent colour); L0 picks the script pattern before research; L7 writes `brief.json` with a word budget per touch point and hands off only when the readiness check prints "Readiness: OK"; the output is `brief.html` (and PDF).
  - Script skill: `references/script_patterns.md` (every structure with beats, word budgets and writing instructions; P1 picks the pattern first); `references/storytelling_craft.md`; `scripts/check_script.py` with the channel's measured speaking speed added to its default table; the P3 pass runs it and fixes every ERROR.
  - Both: `references/examples/` with a worked dossier, brief and passing scripts in 2 patterns; snapshots of any living repo file the skill reads (so it works without the repo); a copy of this brain in `references/brain/`.
- **Do not carry one channel's taste rules to another.** NukeIt's speaker names (Prabha, Swetha), Tanglish, title templates and brief layouts belong to NukeIt. House rules (no dashes, no emojis in layouts, every number sourced, short points, no buy calls) apply to every channel.
- **Done when:** all three exist and pass their acceptance checklists (`deliverable_specs.md` section 6), and the build note `docs/skill_build_log/<ch>_build_notes.md` lists what was used, decided and left open.

### Step 10. Critique 1 plus the replication test (round R4)
- A **fresh critic** (not a builder) reviews each deliverable against `deliverable_specs.md` and the user's rules (CLAUDE.md section 3 here). Every finding: what, where, the fix, must / should / could.
- **End-to-end test in 2 patterns (master v2):** research one fresh topic to a brief that passes the readiness check, then write it in the recommended pattern and in one other pattern; both scripts must pass `check_script.py` (length per beat at the measured speed, claim ids, hedges, DO NOT SAY). In the master round 4 test, every first draft came out at 54 to 83% of its target until the checker gated it.
- A **fresh replicator** gets ONLY the two skill folders and the topic of a held-out video. It runs the research skill as a capped test run (layers L0 to L3 and L7, about 45 to 60 minutes) and the script skill in full, then compares with the real transcript and card: story family, source types, hook type, beat positions within about 10% of runtime, numbers a minute, word count, stories and analogies, CTA. It also runs the topic-finder mode once (3 picks) and outlines a script for the best pick, scored on the skill's checklist. Every guess it had to make is a gap.
- Builders fix every "must".
- **Done when:** `docs/skill_build_log/<ch>_critique_1.md` and `<ch>_replication_test.md` exist and the fixes are listed.

### Step 11. Critique 2
- A second fresh critic reviews the revised deliverables (repeat the replication test if the first one scored under the pass mark). Builders fix again.
- **Done when:** no "must" is open; what is left is written as an open question for the user.

### Step 12. Polish and save (round R5)
1. Rule sweep on every new file: `python3 .claude/skills/channel-strategy-brain/scripts/measure.py sweep <paths>` (em and en dashes, emojis), then by eye: no emojis in layouts, quotes under 15 words, no `[unclear]` quotes, every claim tagged, plain words.
2. Render the mission page at 1280 px and 390 px and look at both (pipeline.md S12 has a headless Chrome command). If you cannot render, say so.
3. Package: set the channel's `example_dossier`, `example_scripts` and `mission_page` in `channels/skills_registry.json`, then run `python3 docs/skill_build_log/master_v2/build_snapshots.py` and `build_zip.py`, and test the skill folders from a copy outside the repo.
4. Save per `CLAUDE.md`: a dated entry in `docs/PROJECT_HISTORY.md` (what was asked, what was made with paths, open tasks); new user preferences into CLAUDE.md section 3 and `docs/claude_memory/`; `python tools/export_chat.py`; commit and push (branch check per CLAUDE.md section 6); confirm in one line ("Saved to GitHub."). Subagents never run git. With no CLAUDE.md (another repo), save the files and tell the user where they are.
5. **Reply to the user:** the answer (short), the 3 deliverable paths, how many rounds ran, and the open questions. Very short, unless they ask for detail.

---

## The 5-round loop

| Round | Role | When | Asks |
|---|---|---|---|
| R1 | Builder | end of S6 | Is every lens filled, with evidence? |
| R2 | Skeptic | after R1 | Is every number traced to a file and recalculated? Every claim tagged? |
| R3 | Rival strategist | after R2, with S7 | What else could explain each pattern? (era, age, peg, reposts, collab, ads, one outlier) |
| R4 | Replicator | S10, S11 | Can a new writer make a channel-faithful script from the skills alone? |
| R5 | Teacher | S12 | Can a 10-year-old follow the page and the answer? Are the format rules obeyed? |

Each round writes change-log lines ("R3: downgraded 'Friday wins' from B to C: Tue 199,260 vs Fri 191,151 is inside the noise"). The final reply says how many rounds ran.

## Time boxes and progress

- Reference: 30 long videos of about 15 minutes: about 12 to 20 hours in one agent for S0 to S12, plus transcription time (with subagents, if the user asks for them, about half the wall clock but far more tokens). Per-step boxes and scaling: `pipeline.md` section 2. These are estimates (I), not measured: log real start and end times in STATUS.md and update `pipeline.md` section 2 after the run.
- The decode (S2 to S8) should be about 70% of the effort. If it is much less, it is probably shallow: check the red flags (`evidence_rules.md` section 14).
- Between steps, one progress line to the user: "S3 done: 30 of 30 videos carded. Next: verifying 28 claims."

## One agent while building (user rule, 5 Nov 2026)

- **Default while decoding and building: one agent, no subagents.** The user's rule: subagents burn tokens too fast; time is fine (8 to 9 hours is OK), tokens are not. Run every step in this one session, one after another, with the same depth and every check. Never skip a step to save tokens: save tokens by working smarter (below), not by doing less. The skills you build must run at full strength when used later (heavy, complete, every layer).
- **How to stay token-lean in one agent:** read each transcript once and write its cards to disk at once (never re-read a transcript you already carded); read summaries and tables before full files; extract with scripts (`scripts/measure.py`, grep, small Python) instead of reading big files twice; keep web checks targeted (the load-bearing hook, title, payoff and mechanism claims first, one search per claim, open a page only when the snippet is not enough); write every output to disk before the next step and update STATUS.md after every batch, so a context reset loses nothing.
- **Critiques without subagents:** re-read only the deliverable and the spec, cold, as a skeptic; then as a rival; then as a replicator (list every point where you needed knowledge outside the skill folder). Best of all, ask the user to run the replication test in a fresh session.
- **Subagents only if the user asks for them in their own words.** Then: readers per batch for S3, checkers for S4, builders and fresh critics, each writing one file, no git, briefs from `pipeline.md` section 7 (B1 to B8), and spot-check 2 items of every output.

## Explaining for a 10-year-old

- Every section: "In one line" first, 3 to 5 short points, "So what do we do?" last.
- Every number gets a picture ("almost 3 times a normal video", "5 comments for every 1,000 viewers").
- "The data shows" for E, "we think" for I. Grades in words: strong, likely, a hint.
- Every term from the glossary in `references/ten_year_old_rules.md` gets its picture the first time it appears.

## Worked examples in this repo (read the ones that exist)

| What | Path |
|---|---|
| The framework this skill is built from | `docs/strategy_brain_framework.md`; user rules: `docs/strategy_skill_requirements_from_user.md` |
| Finished decodes | `channels/epaphraa/research/strategy_decode/MASTER_DECODE.md` (+ `cards/`, `channel_data_and_timing.md`); `channels/nukeit/research/strategy_decode/MASTER_DECODE.md` (+ `cards/`, `research_method.md`); `channels/thinkschool/findings.md` |
| Forensics cards | `channels/<ch>/research/skill_decode/forensics_*.md` (Think School first) |
| The build method briefs | `docs/skill_build_log/00_request_and_plan_2026-11-04.md`, `01_forensics_brief.md`, `02_verification_brief.md`, `03_builder_brief.md` |
| Finished channel skills | `.claude/skills/thinkschool-research/`, `thinkschool-script/`, `nukeit-research/`, `nukeit-script/`, `epaphra-research/`, `epaphra-script/`; the quality bar: `docs/skill_build_log/thinkschool_account_skills_v2/` |
| Mission pages | `channels/nukeit/playbook/nukeit_mission_page.html`, `channels/epaphraa/playbook/epaphra_mission_page.html`; style the user liked: `channels/thinkschool/research_engine/Case_Study_Machine.html` (beat it: performance beside every pattern, timing, flops, real lines, no icons, no dashes) |
| Playbook and topic method models | `channels/nukeit/playbook/nukeit_scripting_playbook.md`, `channels/nukeit/playbook/topic_selection_method.md` |

## Quality gates (do not hand over until every gate passes)

| Gate | Pass when |
|---|---|
| G1 Coverage | Every in-scope transcript read in full; every video has both cards, all sections filled |
| G2 Traceability | Every number links to a file or is X with a URL and date |
| G3 Baselines | Every performance claim has a baseline, n and a grade |
| G4 Contrast | Every lesson has hit and miss evidence |
| G5 Confounds | Era, age, reposts, peg, collab and paid promotion checked for every A or B finding |
| G6 Verification | At least 15 channel claims checked at original sources; error catalogue and atlas written |
| G7 Answer | Section 1 answers "what worked" and "what people are willing to watch" in plain words with numbers |
| G8 Deliverables | Mission page, research skill and script skill pass their acceptance checklists |
| G9 Replication | The held-out test and the dry run are done; the script scores at or above the skill's pass mark; gaps fixed |
| G10 Simplicity | Every page section has "In one line" and "So what do we do?" |
| G11 Format | No dashes, no emojis or icons in layouts, the user's voice and layout rules followed |
| G12 Gaps and rounds | Unknowns listed with the data that would close them; change log shows R1 to R5 |
| G13 Patterns | Every video has a structure label; every pattern the channel uses is in `script_patterns.md` with beats, word budgets and writing instructions |
| G14 Brief and checker | A test brief prints "Readiness: OK"; test scripts in 2 patterns pass `check_script.py` |
| G15 Self-sufficient | Each skill works with no transcripts or repo in reach: examples, snapshots and the brain are inside it |

## Don'ts

- Don't call a video a hit or a flop without naming the metric and the baseline.
- Don't treat a catchphrase, a posting time or a length as the reason for a hit without checking the misses.
- Don't read every repost difference as a lesson; don't give timing advice from fewer than 10 videos per slot.
- Don't put personality or access tactics (P) in "copy this".
- Don't copy the creator's lines, sign-off, name or branding into our scripts.
- Don't web-search during S3 except for one quick check; verification is S4.
- Don't download with cookies or proxies, don't loop retries, don't spend money without a yes.
- Don't delete any audio, vocals or media, ever. Don't commit media, environments, tokens or files over 50 MB.

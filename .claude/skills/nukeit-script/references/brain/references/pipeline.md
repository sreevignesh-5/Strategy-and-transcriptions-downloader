# The pipeline: from a channel link to three finished deliverables

> **Default: one agent, no subagents** (user rule, 5 Nov 2026: tokens matter more than time). Run every step below in one session, one after another. The fan-out patterns and subagent briefs in sections 5 and 7 are used only when the user asks for subagents in their own words. Section 5 "without subagents" is the default path.

This is the full run book behind SKILL.md. It merges the 8 passes of the strategy framework (`docs/strategy_brain_framework.md` section 4) with the multi-layer method used to build the NukeIt, Epaphra and Think School skills on 4 Nov 2026 (`docs/skill_build_log/01_forensics_brief.md`, `02_verification_brief.md`, `03_builder_brief.md`). Those files may not exist on another computer; everything needed is here.

## Contents
1. The map (steps S0 to S12)
2. Time boxes and the 70 / 30 split
3. Steps in detail, with "done when" tests
4. The 5-round loop, mapped onto the steps
5. Fan-out patterns: with subagents, and without
6. Progress lines and the STATUS file (resume after a break)
7. Briefs to hand subagents (B1 to B8)

---

## 1. The map

| Step | Name | Part | Output (in `channels/<ch>/`) |
|---|---|---|---|
| S0 | Intake and setup | setup | folder from `_template/`, README filled, `research/strategy_decode/STATUS.md` |
| S1 | Collect data safely | setup | `data/video_list.tsv`, `data/video_meta_<date>.json`, transcripts, `data/inventory.tsv` |
| S2 | Baseline | decode | `research/strategy_decode/baseline.md`, `per_video.tsv`, `counts.tsv` |
| S3 | Read every transcript (two cards per video) | decode | `research/strategy_decode/cards/batch_NN.md`, `research/skill_decode/forensics_NN.md` |
| S4 | Verify on the web | decode | `research/skill_decode/verification_and_atlas.md` |
| S5 | Contrast mining | decode | pattern table (in MASTER_DECODE section 10) |
| S6 | Lens synthesis | decode | `research/strategy_decode/MASTER_DECODE.md` |
| S7 | Panel review | decode | MASTER_DECODE section 14 (challenge log) |
| S8 | The answer | decode | MASTER_DECODE section 1, top rules, replication table, gaps, scorecard |
| S9 | Build the 3 deliverables | build | mission page, `<ch>-research` skill, `<ch>-script` skill |
| S10 | Critique 1 plus replication test | build | `docs/skill_build_log/<ch>_critique_1.md`, revisions |
| S11 | Critique 2 | build | `docs/skill_build_log/<ch>_critique_2.md`, revisions |
| S12 | Polish and save | build | rule sweep, page renders, history entry, push |

## 2. Time boxes and the 70 / 30 split

Reference size: 30 long-form videos of about 15 minutes (about 75,000 words). These are estimates (I), not measured times; scale the per-video and per-claim steps, and replace them with real times after the first run.

| Step | Agent effort | Wall clock with subagents | Scales with |
|---|---|---|---|
| S0 | 10 to 15 min | same | |
| S1 | 15 to 30 min (captions) or 1 to 2 min per video (Whisper on a GPU) plus conversion | same | videos |
| S2 | 15 to 20 min | same | |
| S3 | 10 to 15 min per video (both cards) | 60 to 90 min with 6 readers | videos |
| S4 | 4 to 6 min per claim (20 to 40 claims) plus 30 to 45 min for the atlas | 45 to 75 min with 4 checkers and 1 atlas builder | claims |
| S5 | 30 to 45 min | same | patterns |
| S6 | 90 to 120 min | 50 to 70 min with 2 or 3 synthesizers | |
| S7 | 20 to 30 min | same | |
| S8 | 20 to 30 min | same | |
| S9 | 50 to 70 min per deliverable | 60 to 90 min with 3 builders | |
| S10 | critique 40 to 60 min; capped replication test 75 to 90 min; dry run 30 to 45 min | 75 to 90 min (critic and replicator in parallel) | |
| S11 | 40 to 60 min | same | |
| S12 | 20 to 30 min | same | |

**The split:** S2 to S8 (the decode) is about 70% of the effort; S9 to S12 (build, critique, polish) about 30%. With the boxes above, a 30-video channel comes to roughly 13 hours of agent effort for the decode and 7 for the build (about 65 / 35), so lean towards the top of the decode boxes. All boxes are estimates (I): log real start and end times in STATUS.md and update this table after each run. If the decode is running short of 70%, it is probably shallow: check the red flags in `evidence_rules.md` section 14. Time is the result of depth, never padding. Never cut S3 (every word) or S4 (verification) to save time.

## 3. Steps in detail

### S0. Intake and setup
1. Restate the ask in 3 lines: channel, formats, what the user wants back. If unclear, ask once.
2. Settle these (ask only what is missing and matters; one message):
   - Channel links (YouTube handle, Instagram), language, formats in scope (long-form, Shorts, reels, podcast).
   - **Scope rule:** which videos count (E: Epaphra = case studies only, 41 of 106; Think School = 200 newest solo case studies, 10 to 40 min). Default: every long-form video that is a solo explainer; list exclusions with reasons.
   - **Whose voice:** is this OUR channel (we pitch to it: write "we", as NukeIt) or a channel we STUDY (third person for them, "we" for our takeaways, as Epaphra)? And whose identity do the new scripts carry? Default for a studied channel: the user's own channel name if given, else a neutral "our channel".
   - **Script language and audience:** the language of OUR scripts can differ from the channel's (decode a Telugu channel to make Tamil videos). Then the script skill keeps the channel's structure and devices but takes its phrase bank, cultural anchors and local angle from the target audience (for Tamil, reuse the NukeIt and Epaphra phrase banks), and the research skill's local angle moves to the target region.
   - Quote script: native script or Roman script for quotes (default Roman, the way the audience types online; keep native raw files).
   - Then tell the user the plan and the time estimate in 3 lines and start; wait only if a question is open or something costs money.
3. Copy `channels/_template/` to `channels/<ch>/` (lowercase, hyphens, no spaces). Fill its README (links, language, goal, started date). Add a row to `channels/README.md`.
4. Create `channels/<ch>/research/strategy_decode/STATUS.md` (section 6).
**Done when:** folder exists, README and channels table updated, scope and voice written in STATUS.md.

### S1. Collect data safely
On a new computer, run the repo setup first (`tools/setup_windows.ps1` or `tools/setup_mac_linux.sh`). Below, `yt-dlp` means `.venv/Scripts/python -m yt_dlp` (Windows) or `.venv/bin/python -m yt_dlp` (Mac, Linux), and `python3` means the same venv Python.
**Get L1 metadata first, even if the user gave only transcripts** (the answer "what worked" needs views). Never use proxies or browser cookies; stop on IpBlocked or HTTP 429; never loop retries; ask before any paid run and cap it.
1. **List the videos** (nothing downloaded):
   `yt-dlp --flat-playlist --print "%(id)s<TAB>%(duration)s<TAB>%(title)s" "https://www.youtube.com/@<handle>/videos" > channels/<ch>/data/video_list.tsv` (use a real TAB; `/shorts` and `/streams` for those tabs).
2. **Pull metadata** (views, likes, comments, dates, tags, description, subscribers):
   `python3 tools/refresh_youtube_stats.py --list channels/<ch>/data/video_list.tsv --out channels/<ch>/data/video_meta_<YYYY-MM-DD>.json`. Always pass both flags (its defaults point at the NukeIt folder). It does not save the upload time of day; for weekday and hour analysis, pull `timestamp` with
   `yt-dlp --skip-download --sleep-requests 3 --print "%(id)s<TAB>%(timestamp)s<TAB>%(upload_date)s<TAB>%(view_count)s<TAB>%(like_count)s<TAB>%(comment_count)s<TAB>%(duration)s<TAB>%(title)s" -a channels/<ch>/data/urls.txt`
   after making the url list with `cut -f1 channels/<ch>/data/video_list.tsv | sed 's#^#https://www.youtube.com/watch?v=#' > channels/<ch>/data/urls.txt`, and add a header row (`id timestamp upload_date views likes comments duration title`) so `measure.py baseline` can read it (yt-dlp prints `NA` for missing fields; the script skips them). Test on 3 urls first (this exact command was not run in this repo; I). Stop at once on HTTP 429.
3. **Get transcripts** (pick by the job; full steps in `tools/README.md`):
   | Situation | Tool |
   |---|---|
   | The user gave transcripts | Use them. Inventory and quality-check only |
   | Captions exist (English, Hindi, auto-captions) | `tools/youtube_captions/yt_transcripts.py` with `--langs` for the language (for example `--langs te,en`), `--list-only` first; Apify only after stating the cost and a yes |
   | Tamil or Tanglish speech, music in the background | `tools/tanglish_whisper/` (Demucs, Whisper large-v3, Roman-script Tanglish conversion, `check_tanglish.py`) |
   | Another language with poor captions (Telugu, Malayalam, Hindi...) | The Whisper pipeline is tuned for Tamil (`language="ta"` and a Tamil compression threshold in `transcribe_tamil.py`). Copy it to `channels/<ch>/research/analysis_scripts/`, set the language code, keep no prompt, run 2 videos, read them against the audio, then batch. Write a channel version of `TANGLISH_INSTRUCTIONS.md` for script conversion. Mark it "untested" until checked |
   | One video or reel, any language | `tools/transcribe_skill/` (`--model large-v3` for accuracy) |
   | Instagram-only channel | Reel list and play counts: the Apify Instagram reel scraper (paid: state the cost, cap it, get a yes; NukeIt's run was capped at $1) or numbers the user types in. Transcripts per reel: `tools/transcribe_skill/`. Never cookies; list reels that need a login |
   | No NVIDIA GPU for Whisper | `tools/cloud_gpu/README.md` (paid: state the cost, get a yes) |
   | Age-restricted or sign-in-only video | Never cookies. List it; give the user the manual route ("...more", "Show transcript", copy) |

   Name every transcript `<video id>.txt` (the counts join the metadata by file name). A combined file (all transcripts in one) must be split first (`measurement_kit.md` section 6).
4. **Inventory** `channels/<ch>/data/inventory.tsv`: id, format, in scope (yes, or excluded with reason), upload_date, duration, views, likes, comments, transcript file, unclear %, notes. Run `measure.py reposts` to find repost groups.
5. **State the data level** (L0 to L5) in STATUS.md.
**Done when:** every in-scope video has metadata and a transcript (or is listed as missing with the reason), the inventory is saved, and the data level is stated.

### S2. Baseline
1. `measure.py baseline` (format by format; never mix long-form and reels) and `measure.py transcripts` (with `--lang`). Save to `research/strategy_decode/`.
2. Fix ONE tier rule (evidence_rules.md section 8) and write the cut-offs at the top of `baseline.md`.
3. Measure the noise floor (evidence_rules.md section 5).
4. Note the confounds visible already: eras, provisional videos, like-rate breaks, top-2 share.
5. Pick 1 or 2 **held-out videos** for the replication test (one recent hit, one average). They are still decoded, but they must NOT be used as annotated examples in the skills.
**Done when:** baseline.md has medians, quartiles, era table, cadence, noise floor, tier cut-offs, provisional list and the held-out ids.

### S3. Read every transcript (two cards per video)
Every in-scope transcript is read in full, every word. One reader writes both cards for each video in its batch:
- **Strategy card** (13 sections): `templates/video_card_skeleton.md`. What the video does and why it performed as it did.
- **Forensics card** (sections A to I): `templates/forensics_card_skeleton.md`. Where every fact came from, the research path, suspect claims (top 3 marked TOP), the story bank, the language bank, what a copycat would miss, the loophole and our fix.
- After the batch, the reader writes the **batch summary** (in the forensics file) and a 10-line strategy summary (in the cards file).
- Batch sizes: about 5 long-form videos of 15 minutes per reader (about 12,000 words), 15 to 25 reels, or 10 to 20 caption transcripts for forensics-only work. Batches in upload order. Every reader gets `baseline.md` and the tier table.
- **Big channels (over about 60 videos):** every word is still read. Tell the user the extra time and offer: (a) full cards for every video (default), or (b) full cards for all hits, all misses and 1 in 3 of the middle half, plus a one-row compact card for the rest (id, pillar, timing label, angle type, hook type, story frame, sponsor position, CTA type, numbers a minute, one-line flip, one suspect claim). Record the choice in STATUS.md and say it in the decode.
**Done when:** every in-scope video has both cards with every section filled (or "n/a: reason"); every batch has a summary; the orchestrator has spot-checked 2 cards per batch against the transcript (quotes real, timestamps right, no `[unclear]` quotes).

### S4. Verify on the web (the error catalogue and the source atlas)
This is how our skills beat the channel: we learn what they get wrong.
1. Collect every TOP suspect claim, plus hook numbers, payoff numbers and sweeping causal claims from the forensics cards.
2. Pick the claims to check: at least 15, about 1 per video up to 40, spread across topic types and years, most load-bearing first. Count (but skip) pure caption errors.
3. Check each against the **original source** (the body that made the number), live, opening the page (never a snippet). What was true on the video's date, and now?
4. Verdict (evidence_rules.md section 12), truth with URL and date, error type, does it change the argument, and the **guardrail** (one rule that would have caught it).
5. **Source atlas:** every source family the channel relies on, by topic type, with tier and its real home (exact site, section or dataset). Open each main URL; mark any you could not open. Add the stronger primary source where the channel used a weak one. Where topic types overlap a finished channel, start from its `.claude/skills/<other>-research/references/source_atlas.md` as leads, and still open every URL again.
6. **Research path by topic type:** the order a top researcher hits sources (peg news, official document, data, filings, history and scenes, the other side, the local angle).
7. Write `templates/verification_atlas_skeleton.md` filled in.
**Done when:** the claim table, verdict counts, error-pattern catalogue with guardrails and tests, atlas with confirmed URLs, research paths and gaps are written. No number is written from memory.

### S5. Contrast mining
1. For every card field (topic class, angle type, hook type, first-60-s words, numbers a minute, story frame, sponsor, CTA type, title formula, peg label, field proof, persona moves...) put hits next to misses.
2. For each candidate pattern: hits with it, misses with it, median with vs without, group sizes, above the noise floor?, holds inside one era?, grade.
3. Look for the diagnostic misses: high like rate but low views (the packaging failed, not the script).
4. Drop patterns that fail the confounds checklist; keep them in a "looked at, not proven" list.
**Done when:** the pattern table is written in MASTER_DECODE section 10, every lesson has a hit that has it and a miss that lacks it, every row has n and a grade.

### S5b. Structure, story and research-by-pattern decode (master v2)
Count spoken words only (no timestamp tokens or `[?]` marks) and measure words a minute per format. Label every video with one structure pattern (repost groups merged), re-read 2 exemplars per main pattern in full for measured beats and variants, decode the story types and the retention engine, and map what research each pattern needs. Outputs: `script_patterns.md`, `storytelling_craft.md`, `pattern_research_needs.md` drafts and a per-video pattern label file (SKILL.md Step 5b).
**Done when:** every video has a label and every pattern has examples, beats, word budgets and writing instructions.

### S6. Lens synthesis
Fill all 30 lenses (`lenses.md`) at channel level from the cards, the counts, S4 and the pattern table, in `templates/MASTER_DECODE_skeleton.md`. Grey out lenses the data level cannot support. Every lens ends with "So what do we do?".
**Done when:** every lens is filled or marked "n/a (L0)" with a reason; every claim is tagged E, I or X with a grade; the scorecard is filled.

### S7. Panel review
Each of the 12 seats (`lenses.md` section 0) reads the MASTER_DECODE and writes one challenge or one missed angle. Answer each: fixed (say where), downgraded, or kept as a "both sides" note.
**Done when:** 12 challenges logged and each answered.

### S8. The answer: what worked, and what people are willing to watch
Write MASTER_DECODE section 1 in this order, in plain words (`ten_year_old_rules.md`):
1. **In one line:** how this channel wins.
2. **What people are willing to watch:** the 3 to 5 topic jobs or pillars with the most views per typical video, each with its median vs the channel median, n, one hit example, and grade.
3. **What worked:** the 5 to 7 craft patterns (hook, angle, structure, proof, voice, packaging, CTA) with hit vs miss numbers and grade.
4. **What people skip:** the 3 to 5 flop patterns with numbers.
5. **Why we think it works:** the mechanism for each, tagged I with a grade and the test that would prove it.
6. **Copy, adapt, cannot copy:** R, A and P items.
7. **What we do not know:** the gaps and the data that would close each.
8. **So what do we do?** 3 actions.
Then write the top 20 replicable rules (ranked by evidence strength and effect size), the replication table, the gaps table and the scorecard.
**Done when:** a 10-year-old could repeat the one line, and every item in 2 to 4 has a number and a baseline.

### S9. Build the 3 deliverables
Follow `deliverable_specs.md` exactly. Use the finished channel skills and mission pages in the repo as worked examples (paths in SKILL.md). Builders read the MASTER_DECODE, the verification file, the cards and at least 5 full transcripts (hits and misses) so they hear the voice themselves.
**Done when:** all three exist, each passes its own acceptance checklist in `deliverable_specs.md` section 6, and each builder wrote a build note (`docs/skill_build_log/<ch>_build_notes.md`).

### S10. Critique 1 plus the replication test
1. A **fresh critic** (not a builder) reviews each deliverable against `deliverable_specs.md` and the user's rules (CLAUDE.md section 3 when in this repo). Every finding: what is wrong, where, the fix, how important.
2. A **fresh replicator** gets ONLY the two skill folders, plus the topic of a held-out video (not its transcript). It runs the research skill in a **capped test run** (L0 to L3 and L7, about 45 to 60 minutes: the test is whether the instructions lead to the right sources and structure, not a publishable dossier), then the script skill in full (about 30 minutes). Then it compares its dossier and script with the real transcript and cards: same story family and format? same kinds of sources? same hook type? beat positions within about 10% of runtime? numbers a minute and word budget within the channel's range? Every place the skill left it guessing is a gap.
3. The replicator also does a **dry run on a new topic**: the research skill's topic-finder mode (3 picks) and a script outline for the best pick, scored on the skill's own checklist.
4. Builders fix everything marked important.
5. **Full test run on a fresh topic** (added 5 Nov 2026): run the finished research skill end to end (all layers, not capped) and then the script skill, on a new topic the channel has not made. Record gates, catches and misses in `docs/skill_build_log/test_runs.md`, and fold every miss back into the skills (error catalogue, fact gate, checklist). Use the repo's saved source documents when the network blocks page opens.
6. **End-to-end test in 2 patterns** (master v2): the test brief must print "Readiness: OK" from `make_brief.py`, and the scripts in the recommended and one other pattern must pass `check_script.py` against it. Fix the skill (not just the draft) for every miss.
7. **Self-sufficiency check:** copy the two skill folders somewhere with no repo and no transcripts, run `make_brief.py` on the bundled example and `check_script.py` on the bundled scripts; read SKILL.md for any instruction that needs a file the folder does not hold, and bundle a snapshot or example for each.
**Done when:** the critique log exists, the replication result and the full test run are recorded, and fixes are applied and listed.

### S11. Critique 2
A second fresh critic reviews the revised deliverables (and repeats the replication test if the first one failed the checklist pass mark). Builders fix again.
**Done when:** no important finding is open; anything left is written as an open question for the user.

### S12. Polish and save
1. Rule sweep over every new file: `python3 .claude/skills/channel-strategy-brain/scripts/measure.py sweep <paths>` (em and en dashes, emojis), then by eye: no emojis in layouts (only inside a title that copies the channel's own template), quotes under 15 words, no `[unclear]` quotes, E, I or X on every claim, plain words.
2. Render the mission page at desktop (1280 px) and phone (390 px) width and look at both (for example `google-chrome --headless --screenshot=desk.png --window-size=1280,2400 file:///...` and `--window-size=390,2400`). If you cannot render, say so.
3. Save per CLAUDE.md: a dated entry in `docs/PROJECT_HISTORY.md` (what was asked, what was made with paths, open tasks); any new user preference into CLAUDE.md section 3 and `docs/claude_memory/`; `python tools/export_chat.py`; commit and push (main session only; subagents never run git); confirm in one line.
**Done when:** the sweep is clean, both renders were looked at, and the push is confirmed.

## 4. The 5-round loop, mapped onto the steps

The user's rule: "do it 5 times, analyse, redo". Each round asks one question and writes change-log lines (MASTER_DECODE section 16, then the build notes).

| Round | Role | When | Question | Typical fixes |
|---|---|---|---|---|
| R1 | Builder | end of S6 | Is every lens filled, with evidence? | Fill empty lenses, add numbers |
| R2 | Skeptic | after R1 | Is every number traced to a file and recalculated? Every claim tagged? | Remove untraceable claims, downgrade grades |
| R3 | Rival strategist | after R2, with S7 | What else could explain each pattern (era, age, peg, reposts, collab, ads, one outlier)? | Add confounds, split by era, re-grade |
| R4 | Replicator | S10 and S11 | Can a new writer make a channel-faithful script from the skills alone? | Templates, word budgets, worked examples, banned moves |
| R5 | Teacher | S12 | Can a 10-year-old follow the page and the answer? Format rules obeyed? | Plain words, "In one line" boxes, cut jargon |

Example change-log line: "R3: downgraded 'Friday uploads win' from B to C: Tue 199,260 vs Fri 191,151 is inside the noise." The final reply says how many rounds ran.

## 5. Fan-out patterns

### With subagents (Claude Code Agent tool)
```
Main session (orchestrator): S0, S1, S2 itself
  S3  N readers in parallel, one per batch (brief B1)      -> cards/batch_NN.md + forensics_NN.md
  S4  K checkers in parallel, 8 to 12 claims each (B2)     -> verification_part_K.md
      1 atlas builder (B2, atlas part only)                 -> merged by main into verification_and_atlas.md
  S5  main session (needs all cards at once)
  S6  2 or 3 synthesizers by layer group (B3)              -> merged by main into MASTER_DECODE.md
  S7  1 panel agent playing all 12 seats (B4)
  S8  main session
  S9  3 builders in parallel: page (B5), research skill and script skill (B6; one builder for the pair keeps them consistent)
  S10 1 fresh critic (B7) + 1 fresh replicator (B8)
  S11 1 second fresh critic (B7)
  S12 main session (only it runs git)
```
- Keep 4 to 8 agents running at once. Each agent writes exactly one file (or one skill folder) and changes nothing else. No git in subagents.
- Give every agent its brief from section 7 with the blanks filled (paths, ids, counts). Ask for a short reply (path, counts, top findings), not the content.
- The orchestrator spot-checks every agent's output (2 random items) before using it.

### Without subagents
- Same steps, same order, one after another. Write each output to disk before starting the next, and update STATUS.md after every batch, so a context reset loses nothing.
- Read in batches of about 5 videos: read, write both cards, write a 5-line batch memo into STATUS.md, then move on.
- Critic rounds: re-read only the deliverable and `deliverable_specs.md`, not the decode, so you judge what a new reader would see.
- Replication test: re-read only the two skill folders; list every point where you used knowledge that is not in them (each one is a gap). Best: ask the user to run the test in a fresh session ("open a new chat and say: use <ch>-research then <ch>-script on <topic>").

## 6. Progress lines and the STATUS file

- Between steps, write one progress line to the user: "S3 done: 30 of 30 videos carded (6 batches). Next: verifying 28 claims."
- `channels/<ch>/research/strategy_decode/STATUS.md` holds: scope rule, voice owner, script language, data level, snapshot date, held-out ids, step checklist (S0 to S12 with done or not, start and end times), batch list with done marks, open questions. On resume, read it first and continue from the first step not marked done. Never redo or drop finished work.

## 7. Briefs to hand subagents

Fill the `<...>` blanks. Every brief carries these **house rules**: no em or en dashes anywhere (write "60 to 120"); short plain English, point-wise; quotes under 10 words with `[m:ss]` (or `[~N%]`); never quote `[unclear]`; treat `[?]` numbers as uncertain; tag E, I, X; never copy whole lines; never write a number from memory; write only your own output file; no git commands.

### B1. Reader (S3)
```
You are a reader for the <channel> decode. Read every assigned transcript IN FULL, every word.
Read first: channels/<ch>/research/strategy_decode/baseline.md (tiers, medians, noise floor),
STATUS.md (scope, voice), and the two card templates:
.claude/skills/channel-strategy-brain/references/templates/video_card_skeleton.md
.claude/skills/channel-strategy-brain/references/templates/forensics_card_skeleton.md
Your videos (upload order): <ids with title, date, length, views, likes, comments, tier>.
Transcripts: <folder>. Metadata: <file>. Earlier notes for these videos (to avoid repeats): <paths or none>.
Write: (1) channels/<ch>/research/strategy_decode/cards/batch_<NN>.md: one 13-section strategy card
per video, then a 10-line batch summary. (2) channels/<ch>/research/skill_decode/forensics_<NN>.md:
one A to I forensics card per video, then the batch summary (source-type table, top named sources with
real homes, research-move table, error-pattern table, best 10 analogies, best 10 real incidents, best 15
phrases, 5 rules for the research skill and 5 for the script skill, each with video ids).
Auto-captions mishear numbers and names: write "possible caption error", not "channel error".
No web search except one quick check to mark a claim correctly; verification is the next step.
Reply with: both paths, videos covered, and your 10 most important findings in short lines.
```

### B2. Checker (S4)
```
You verify <channel>'s claims against original sources, and build part of its source atlas.
Read first: the forensics files <paths> in full (suspect claims marked TOP, source ledgers).
Check these claims: <list of 8 to 12 claim ids with video, time, claim> (or: pick <N> across topic
types and years, most load-bearing first). For each: open the ORIGINAL source (the body that made the
number), never a search snippet; what was true on the video's date and now; verdict (CORRECT, OUTDATED,
WRONG, STRETCHED, MIXED DEFINITIONS, UNSOURCEABLE, CAPTION ERROR); truth with URL and date; error type;
does it change the argument (yes/no); the guardrail (one rule that would have caught it).
Atlas part (if assigned): every source family by topic type: what it is, what claim it suits, tier
(1 primary, 2 reliable secondary, 3 weak), its real home (exact site, section, dataset). Open each main
URL to confirm; mark any you could not open. Add the stronger primary source where the channel used a
weak one. Then the research path by topic type.
Be fair: a simplification is not an error unless it changes the meaning. Say when the channel was right.
Write: <output path> using .claude/skills/channel-strategy-brain/references/templates/verification_atlas_skeleton.md.
Reply with: path, claims checked, verdict counts, the 8 most important guardrails.
```

### B3. Synthesizer (S6)
```
You write lenses <range> of the <channel> MASTER_DECODE.
Read first: .claude/skills/channel-strategy-brain/references/lenses.md (your lenses),
evidence_rules.md (tags, grades, noise floor, confounds), all cards and forensics files <paths>,
baseline.md and counts.tsv, the verification file, the pattern table.
For each lens: the question, the evidence lines (E with ids and numbers, baseline and n), the
inference (I with grade), the output table the lens asks for, and "So what do we do?". Grey out lenses
the data level (<Lx>) cannot support. Every lesson needs a hit that has it and a miss that lacks it.
Write: <part file path> in the MASTER_DECODE skeleton's section format.
Reply with: path, lenses done, the 5 strongest findings with grades.
```

### B4. Panel (S7)
```
You are the 12-seat panel (YouTube growth, Instagram/Shorts native, TV producer, news editor, ad
creative director, behavioural psychologist, storyteller, teacher, data analyst, cultural
anthropologist, business analyst, lawyer/trust and safety). Read <MASTER_DECODE path> in full.
Each seat writes ONE challenge or missed angle, with the evidence that prompts it and the fix or the
test that would settle it. Then flag any finding graded A or B that two or more seats doubt.
Write: <output path> (a table: seat, challenge, evidence, fix or test). Reply with the 5 sharpest.
```

### B5. Mission page builder (S9)
```
You build channels/<ch>/playbook/<ch>_mission_page.html for <channel>.
Read first: .claude/skills/channel-strategy-brain/references/deliverable_specs.md section 3 (the page
spec and design rules), ten_year_old_rules.md, templates/mission_page_skeleton.html (start from it),
the MASTER_DECODE in full, baseline.md, and the worked-example pages <paths that exist>.
Voice: <ours: "we" | studied: third person for the channel, "we" for our takeaways>.
Every pattern shows its performance (views, likes, comments, n, baseline) and an E/I/X chip and grade.
Include timing, flops, real short lines with [m:ss], one worked example, a cheat sheet, how we copy it.
No icons, no emojis, no dashes. Render at 1280 px and 390 px and look at both before you reply.
Reply with: path, size in KB, sections built, anything you could not fill and why.
```

### B6. Skills builder (S9)
```
You build two skills for <channel>: .claude/skills/<ch>-research/ and .claude/skills/<ch>-script/.
Read first, in full: .claude/skills/channel-strategy-brain/references/deliverable_specs.md sections
2, 4, 5 and 6; the skeletons templates/research_SKILL_skeleton.md and script_SKILL_skeleton.md; the
MASTER_DECODE; the verification and atlas file; all forensics batch summaries; at least 5 full
transcripts (hits and misses: <ids>); the finished example skills <paths that exist>; CLAUDE.md
section 3 and 4 if in this repo.
Do NOT use the held-out videos <ids> as annotated examples.
Script identity: <our channel name>; never the studied creator's name, sign-off or branding.
Write only inside the two skill folders and docs/skill_build_log/<ch>_build_notes.md.
Reply with: file list with line counts, the 10 most important rules in each skill, what you could not
decide, what a critic should test first.
```

### B7. Critic (S10, S11)
```
You are a fresh critic. You did not build these. Review <paths of the deliverables>.
Read: .claude/skills/channel-strategy-brain/references/deliverable_specs.md (every acceptance
checklist), the user's rules (CLAUDE.md section 3 if in this repo), then the deliverables in full.
Do not read the MASTER_DECODE until you have listed what a new user would miss; then check the
deliverables against it for lost findings.
For every finding: what is wrong, where (file and section), the fix, importance (must, should, could).
Also check: no dashes, no emojis in layouts, quotes under 15 words, every rule tagged E or I, skill
descriptions under 1,024 characters and trigger phrases present, SKILL.md under about 500 lines,
reference files over 300 lines have a contents list.
Write: docs/skill_build_log/<ch>_critique_<1|2>.md. Reply with the must-fix list.
```

### B8. Replicator (S10)
```
You are a fresh replicator. Use ONLY these two folders: .claude/skills/<ch>-research/ and
.claude/skills/<ch>-script/. Do not open the channel's transcripts, cards or MASTER_DECODE until step 3.
1. Held-out test: the topic is "<topic of held-out video>" (<format>, <length>). Run the research skill
   as a capped test run (layers L0 to L3 and L7, about 45 to 60 minutes; note every instruction you could
   not follow), then the script skill in full. Save the dossier and script in
   <scratch or channels/<ch>/research/dossiers/...>.
2. Dry run: run the research skill's topic-finder mode for "<theme or time window>" (3 picks), then a
   script outline for the best pick. Score it on the script skill's checklist.
3. Now open the held-out video's transcript and cards. Compare: story family and format, source types,
   hook type, beat positions (% of runtime), numbers a minute, word count, story and analogy count,
   CTA type. Table: item, real video, our version, match yes/no.
4. List every place the skills left you guessing or contradicted themselves (each is a gap).
Write: docs/skill_build_log/<ch>_replication_test.md. Reply with the match table and the top 10 gaps.
```

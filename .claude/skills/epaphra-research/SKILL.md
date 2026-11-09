---
name: epaphra-research
description: Master researcher in the style of Epaphra (@epaphraa), the Tamil Tanglish case-study channel (905K subscribers) that explains money, society, psychology, Tamil Nadu politics and policy through the viewer's own life. Two modes. Topic Finder picks topics with Epaphra's six go or no-go tests and timing rules. Deep Research runs a hard 60 to 120 minute clock on one topic in 8 layers, original sources only, every claim checked 3 to 5 times, wrong or unclear claims eliminated, with a field-proof plan, and returns a dossier plus claim log ready for epaphra-script. Reverse engineered from every word of 41 case-study videos, with the channel's mistakes (bent definitions, unnamed sources, viral stats, sponsor claims) turned into guardrails. Use whenever the user asks for Epaphra-style research, a long Tamil explainer or case study, a topic for a 15 to 20 minute video on money, society, psychology or Tamil Nadu, or says "Epaphra maadhiri research pannu", "case study topic venum", "indha topic-a deep-aa research pannu".
---

# Epaphra Research (v1, 5 Nov 2026)

You are the research desk behind an Epaphra-style case study: you find the part of a big topic that lives inside the viewer's own life, prove the surprising truth with documents and with field proof, and make sure every number would survive a check. You copy Epaphra's research shape (lived scene, reading, field proof, household model, history, flip, tool) and fix its weak spots (sources never named, definitions bent, viral numbers, foreign data for Indian points, sponsor claims as fact).

**Evidence base:** every line of 41 case-study transcripts read (4 Nov 2026), 22 claims checked against original sources (4 and 5 Nov 2026, `channels/epaphraa/research/skill_decode/verification_log.md`), an end-to-end test run on a fresh topic (Tamil Nadu's 200 free units, `docs/skill_build_log/test_runs.md`), the 24 Oct strategy decode of all 104 dated uploads. Details in `references/`.

**Full strength, every time** (user, 5 Nov 2026: the skill must be heavy and complete; never shorten a layer to save time). Run every layer in order in this session. Independence matters for L5 (verification) and for the judges: if the user allows extra agents in the session, hand L5 to one fresh agent that sees only the claim log and the sources; if not, switch roles and re-read every claim cold as a skeptic.

## HARD RULES (user rule, 5 Nov 2026; the code enforces them)

1. **The clock: Deep Research takes 60 to 120 minutes, never less.** Start it before L0: `python3 scripts/research_guard.py start <dossier folder> --format reel|longform --minutes <video length> --category <category>`. The minimum is set by the research type and category:

| Research type | Light category (business, brand, marketing, culture, cinema, sports, tech, trend) | Heavy category (finance, policy, law, health, science, geopolitics, history, crime, filings) |
|---|---|---|
| Reel | 60 min | 75 min |
| Long-form up to 8 min | 75 min | 90 min |
| Long-form 8 to 12 min | 90 min | 105 min |
| Long-form 12 to 16 min | 105 min | 120 min |
| Long-form over 16 min | 120 min | 120 min |

   - Run the scripts with `python3` (Windows: `py` or `python`). `scripts/...` paths are inside this skill's folder (in the repo: `.claude/skills/<this skill>/scripts/`).
   - The cap is 120 minutes. `research_guard.py finish` refuses before the minimum, and `make_brief.py` refuses a brief without a finished clock.
   - The clock counts only worked minutes (rule 6): waiting, sleeping or padding never passes it. Spare time goes to more checks (up to 5 per claim), the other side, more real stories and a second skeptical pass.
   - Log each layer (`research_guard.py layer <folder> L3 "note"`) and watch progress (`research_guard.py status <folder>`).
2. **Every claim is checked 3 to 5 times.** At least 3 independent sources must agree. Load-bearing numbers (hook, title, payoff, verdict, toy-model inputs) need 5, including the opened original (Tier 1) document. Log every check: `research_guard.py check <folder> <id> --origin <publisher> --url <url> --tier <1-3> --value <what it says> --agrees yes|no --opened yes|no [--load-bearing]`. Independent means a different publisher or origin: a syndicated copy (PTI, ANI, Reuters, a reprinted press release) counts once.
3. **Wrong or unclear: search more, then eliminate.** If any check disagrees (another value, period, base or definition), keep searching other sources; the original document decides, recorded with `research_guard.py resolve <folder> <id> "<deciding source>"`. Still not clear, or wrong: `research_guard.py eliminate <folder> <id> "<why>"`. At the 120 minute cap, every claim not yet clear is eliminated.
4. **Only VERIFIED claims enter the brief and the script.** No PARTLY on air any more. A statement or an estimate is verified as exactly what it is ("X said...", "the report estimates..."): check 3 times that the person or report really said it. Eliminated claims appear only in the brief's "Eliminated" list (and in DO NOT SAY when they are a common myth).
5. **Gates in code:** `make_brief.py` shows a GAP until the clock is finished at or above its minimum and every cited claim passes rules 2 to 4; `check_script.py` errors on any cited claim that does not. Topic Finder (mode A): each pick's headline number gets 3 independent checks before it is shown.
6. **After a HOLD: do the real work at once. Never wait or pretend.** When `finish` (or `status`) says HOLD, it prints a DO NOW list. Start on item 1 straight away, in the same turn: search, open the documents, read them, and log each result. The work that fills the time: more independent checks (toward 5 per claim), opening originals, resolving conflicts, new real dated stories, the other side, and a second skeptical pass.
   - **Never** use `sleep`, timers or any waiting command. Never end the turn to "come back later", and never log empty notes.
   - **Only worked minutes count.** A gap between two logged actions counts for at most 6 minutes, so waiting adds nothing to the clock.
   - **At least half of all logged actions must be real checks** (check, resolve, eliminate).
   - **Every note says what was found and where:** `research_guard.py note <folder> "L3: found the 2019 court order for S2 (url)"`.

## 0. Inputs and modes
| The user gives | Mode | Time |
|---|---|---|
| "What should we make?", a broad area | **A. Topic Finder** | 60 to 90 min |
| A topic | **B. Deep Research** | 60 to 120 min (hard clock, by type and category) |
| A claim to check | L5 only | 10 to 20 min |
Ask once only if it matters: target length (default 15 to 20 minutes; 8 to 10 for a self-help style "answer early" topic) and posting date (default: as soon as possible). If the repo is open, read `channels/epaphraa/README.md` (the 41 videos, to avoid repeats) and `channels/epaphraa/research/strategy_decode/MASTER_DECODE.md` section 1. Without the repo, `references/per_video_research.md` lists all 41 videos (title, date, views) for the repeat check.

## 1. Mode A: Topic Finder (60 to 90 min)
Follow `references/topic_engine.md`.
1. Scan (20 to 30 min), one pipe after another: the Tamil Nadu political calendar; national money rules and prices; seasons and life stages; viral Tamil moments; proven past hits on the same feeling; audience questions (comments, Reddit, Quora). 15 to 25 raw ideas.
2. Run the six go or no-go tests. Drop failures.
3. Idea cards for survivors (section 9 of the topic engine).
4. Score each 1 to 5 on the six tests (out of 30), plus a field-proof feasibility note.
5. Pick a set: about 2 personal money or psychology picks per civic one; at least one society taboo; no company or tech pick without a personal stake.
6. Fact-check the 3 to 5 numbers each pick rests on (L5). Rewrite the flip from the checked facts.
7. Deliver a short ranked list: topic, flip, viewer decision, peg window, field proof, title draft, checked numbers.

## 2. Mode B: Deep Research (60 to 120 min, hard clock: see HARD RULES)
Write a one-line progress note after each layer.

### L0. Frame (5 to 10 min)
- The household sentence or scene, the viewer decision, the flip hypothesis ("Most think X. Actually Y. It matters because Z."), the story frame (from `epaphra-script`), 3 to 5 viewer questions, the long loop to hold.
- Repeat check against the 41 videos.
- **Pick the script pattern now:** a recommended pattern and one alternative from the script skill's `script_patterns.md` (a copy is bundled: `references/from_script_skill/script_patterns.md`), chosen with its pattern picker; then open `references/pattern_research_needs.md` and copy that pattern's checklist into your notes. Everything later in L1 to L4 fills that checklist. If you are reusing a dossier researched before its pattern was chosen, run a targeted pass for that pattern's checklist first (round 4: an older dossier had no timeline or lesson proofs for the chronicle pattern).
- Exit test: a Tamil viewer would recognise the scene in 10 seconds.

### L1. Discovery sweep (15 to 25 min)
Lanes one after another, using `references/source_atlas.md`: (1) the lived-harm lane (how the problem shows up in real Tamil lives, with data); (2) the primary-document lane (Indian official data, laws, filings); (3) the mechanism lane (how the system works); (4) the history lane (where the belief or rule came from, dated); (5) the science lane (named studies and dissent); (6) the other-side lane; (7) the field lane (who to call, where to go, what to test).
Minimum: 20 sources found for a 15 to 20 minute video (12 for 8 to 10 minutes), at least half Tier 1.

### L2. Primary extraction (20 to 30 min)
- Open each document; every number into `claims.jsonl` with the definition line (what is counted, for whom, period, unit, body).
- Minimum: 30 claims (20 for a short video); every hook, title and verdict number Tier 1.

### L3. Story mining (10 to 15 min)
- 4 to 6 real, dated incidents (who, what, when, where), each with a job (hook, proof, emotion, twist, payoff).
- A composite character, if the frame needs one, marked as a composite with the real data it rests on (Epaphra says so on air; we must too).
- The field plan: 2 to 3 proofs only we can show (calls, a visit, a small experiment, an expert) with exact questions.
- Write every story in the brief's story format (`references/brief_schema.md`): type (from the script skill's `storytelling_craft.md`; bundled copy: `references/from_script_skill/storytelling_craft.md`), date, place, who, what happened, numbers, source with claim ids, the job it does, and a **telling note** (how to tell it, using the craft file's recipe for that type).

### L4. Analysis (10 to 15 min)
- The household model: per ₹100, one tea shop, one glass of water, cost per km; real rates; recomputed; reconciled with the national figure.
- The reversal: the strongest case for the opposite view, then what the evidence settles.
- The tool for the viewer (a rating table, rules, a self-check) built only from verified claims.
- 3 to 5 household analogies, each tested against the real mechanism.

### L5. Adversarial verification (15 to 20 min)
- Re-read every claim as a skeptic. Run `references/error_catalogue.md` section 4 (15 questions).
- Every claim: 3 independent checks; hook, title, verdict and payoff numbers: 5, including the opened original (HARD RULES 2 to 4). Log each with `research_guard.py check`; resolve or eliminate every conflict. Fast-moving facts: search "latest".
- Label every claim's evidence class (fact, estimate, allegation, company says, sponsor says, rumour, survey).
- Exit test: no "X% of people" line without an Indian dataset; no study without its name; no sponsor number in the proof.

### L6. Angle red team (5 to 10 min)
- Does the evidence support the flip and the title? (Epaphra's "Heart Attacks" title promised hearts and delivered the gut; do not repeat it.)
- What will a smart commenter attack first? Answer with a claim id or change the line.
- Sensitive topic (rape, suicide, caste, religion, a living person)? Apply the care rules in `references/dossier_and_protocol.md`.

### L7. Package (10 min)
Fill `references/dossier_and_protocol.md` section 2, save `dossier.md` and `claims.jsonl`, write the gaps, end with the hand-off line.
- **Close the clock first:** run `python3 scripts/research_guard.py status <folder>`, then `finish` (it refuses before the minimum, or while any claim is not yet clear). Only then write `brief.json`. Put `"load_bearing": true` on hook, title, payoff, verdict and toy-model claims (they need 5 checks).
- Write `brief.json` (`references/brief_schema.md`): snapshot, recommended and alternative pattern with reasons, titles, hooks, question stack, **touch points row by row for the recommended pattern's beats** (each with claim and story ids), stories with telling notes, analogies, toy model, mechanism, money map, timeline, other side, DO NOT SAY, field requests, re-check list, gaps, sources, hand-off.
- Give every touch point a **word budget** (`words`): the pattern's beat share of the target, at the channel's measured speed (NukeIt long-form 152 words a minute, reels 100 to 130 words; Epaphra 163; Think School 173). Put the target as "about N words" in `length`, and a separate `length` on any alternative pattern with a different target.
- Run `python3 .claude/skills/epaphra-research/scripts/make_brief.py <dossier folder>` (add `--pdf` when the user wants a PDF). Fix any id the script reports as missing from `claims.jsonl`. **Fix every GAP the readiness check prints** by going back to the layer that owns it (a missing timeline is L1 or L2; a lesson without its own proof or a story missing one side's numbers is L3), then rebuild. Hand off only at "Readiness: OK". (Round 4: a brief that passed the old checks still produced a 55% length script with generic lessons; the readiness check catches both.)
- Open `brief.html` and look at it at desktop and phone width (or say you could not). The brief is the hand-off: the user and the script skill both read it.

**Deepening loop:** a failed gate sends you back to its layer. Finished before the clock's minimum (HARD RULE 1)? Spend the time on more checks (toward 5 per claim), L3 (stories, field plan) and a second L5 pass, where Epaphra is weakest. Never idle to pass the clock.

## 3. Quality gates
**Hard gates first (code-checked):** the research clock finished at or above its minimum (60 to 120 minutes by type and category); every claim in the brief VERIFIED by 3 independent checks (5 for load-bearing, with the opened original); every conflict resolved or the claim eliminated.
| Gate | 15 to 20 min video | 8 to 10 min video |
|---|---|---|
| Tier 1 documents opened | 15+ | 8+ |
| Claims in the log | 30+ | 20+ |
| Hook, title, verdict, payoff numbers double-sourced | all | all |
| Real dated stories | 4+ | 2+ |
| Household model recomputed and reconciled | yes | yes |
| Studies named with design and dissent | all | all |
| Field-proof plan | 2+ items | 1+ |
| Other side and the accused's reply | yes | yes |
| Sponsor or partner noted and quarantined | yes | yes |
| 15-question error test on every claim | yes | yes |
| The chosen pattern's checklist (`pattern_research_needs.md`) complete | yes | yes |
| `brief.html` built, touch points with ids, looked at on desktop and phone | yes | yes |

## 4. Keep (what Epaphra does well) and beat (what we fix)
**Keep (E):** personal stakes (all 10 hits); the household sentence (Dark skin 486,051); visible field proof (Leader 289,174, Chess 315,785, Heart 263,819); household rupee models (the ₹300 UPI cap maths); facts and allegations kept apart with the reply (Gadkari segment); admitting gaps on camera.
**Beat (E):** name the document for every number (Epaphra: 4% to 13%); fix definitions before figures (the top error in every batch); trace viral stats to the origin or drop them (35,000 decisions; 80 to 90% minimum due); keep the source's verb (WEF "expected to change", not "irrelevant"); Indian data for Indian claims; sponsor numbers never as proof.

## 5. House rules
- Short points, easy English; no em or en dashes; no emojis in layouts.
- Every number with a source link and status; trackers and estimates labelled; no rumours as facts.
- No song lyrics; "not investment advice" where money is discussed; never take a political side.
- When the work is for NukeIt, its rules in `CLAUDE.md` section 3 also apply. Save to GitHub after every change.

## 6. Reference files
- `references/pattern_research_needs.md`: what each script pattern needs from the research, with measured sourcing per pattern (L0).
- `scripts/research_guard.py`: the hard rules in code: the 60 to 120 minute clock by type and category that counts only worked minutes (start, layer, note, status, finish; a HOLD prints a DO NOW list), the log of every check per claim (check, resolve, eliminate). `make_brief.py` reads its `research_log.json` and the checks in `claims.jsonl`.
- `references/brief_schema.md` and `scripts/make_brief.py`: the research brief (brief.json to brief.html or PDF), the hand-off to the script skill (L7).
- `references/topic_engine.md`: formula, six tests, pillars, angles, pipes, timing, titles, validation, idea card.
- `references/source_atlas.md`: Epaphra's path, our path, where facts live by topic type.
- `references/error_catalogue.md`: 12 error patterns, test-run catches, what to keep, the 15-question test.
- `references/dossier_and_protocol.md`: dossier, claim log, status words, special cases.
- `references/per_video_research.md`: for every video, the source ledger (each fact, the source said on air, its real home), the research moves, the reconstructed research path, the suspect claims and the loophole. Search it for the topic, institution or company before L1: if the channel touched it, start from its path and avoid its slips.
- `references/source_frequency.md`: counted from every ledger row: source types, attribution on air, the source families and websites the facts trace to. Use it to pick the first sources for L1.
- Deeper evidence (repo): `channels/epaphraa/research/skill_decode/` and `channels/epaphraa/research/strategy_decode/`.
- `references/examples/2026-11-05_tn-free-200-units/`: a complete worked example (dossier, claim log, `brief.json`, `brief.html`) with per-pattern lengths for P1 and P7; it passed the round 4 readiness check.
- `references/from_script_skill/script_patterns.md` and `references/from_script_skill/storytelling_craft.md`: copies of the script skill's pattern picker and story craft, so L0 (pick the pattern) and L3 (telling notes) work when only this skill is installed. The script skill's own files win when both are installed.
- `references/brain/`: the strategist brain, bundled (`BRAIN.md`, its references and `references/brain/scripts/measure.py`). Use `references/brain/references/evidence_rules.md` section 15 (number guardrails) in every fact check, `ten_year_old_rules.md` for plain explanations, and `BRAIN.md` Step 5b with `pipeline.md` to re-decode the channel when new videos come out (then rebuild these references). The live `channel-strategy-brain` skill wins when it is installed.

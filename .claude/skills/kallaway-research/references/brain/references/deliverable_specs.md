# Deliverable specs: the mission page, the research skill and the script skill

Read this in Step 9 (build) and give it to every builder and critic. It copies the requirements from `docs/skill_build_log/03_builder_brief.md`, `docs/strategy_skill_requirements_from_user.md` (Parts C, D and E) and `docs/strategy_brain_framework.md` section 9, so it works even where those files do not exist.

## Contents
1. Where the outputs go
2. Skill format rules (both skills)
3. The mission page (HTML)
4. The research skill
5. The script skill
6. Acceptance checklists (what the critics test)
7. Copying and identity rules
8. The user's taste layer (kept separate from the decoded rules)

---

## 1. Where the outputs go

| Output | Path |
|---|---|
| Mission page | `channels/<ch>/playbook/<ch>_mission_page.html` |
| Research skill | `.claude/skills/<ch>-research/` (`SKILL.md` + `references/`) |
| Script skill | `.claude/skills/<ch>-script/` (`SKILL.md` + `references/`) |
| Research dossiers (made later by the research skill) | `channels/<ch>/research/dossiers/<YYYY-MM-DD>_<topic-slug>/dossier.md` + `claims.jsonl` |
| Scripts (made later by the script skill) | `channels/<ch>/scripts/longform/` or `scripts/reels/`, drafts in `scripts/drafts/` |
| Build notes, critiques, replication test | `docs/skill_build_log/<ch>_build_notes.md`, `<ch>_critique_1.md`, `<ch>_critique_2.md`, `<ch>_replication_test.md` |

Claude Code loads `.claude/skills/` automatically when the repo folder is opened. `<ch>` is the channel slug (lowercase, hyphens).

## 2. Skill format rules (both skills)

- `SKILL.md` starts with YAML frontmatter: `name` (the folder name) and `description`: what it does AND when to use it, a little pushy so it triggers. List the phrases a user would say, including the channel's language (Tanglish asks for Tamil channels, for example "indha topic-ku research pannu", "script ezhudhu"). Under 1,024 characters.
- `SKILL.md` body is the run book, under about 500 lines. Long material goes in `references/`, and SKILL.md says exactly when to read each file.
- Every reference file over 300 lines starts with a contents list.
- Self-contained: the skill must work when copied to a computer that has only the skill folder. Where the repo has richer files (fact logs, backlogs, DO NOT SAY lists, past scripts, the MASTER_DECODE), write "if this file exists, read it" with the repo path.
- Every rule that comes from the data shows its evidence (E, with video ids and numbers) or is marked inference (I).
- No em or en dashes anywhere (also not in ranges: "60 to 120"). No emojis, except inside a title that copies the channel's own title template.

## 3. The mission page (HTML)

**What it is:** one page that explains, top to bottom, how the channel wins: how they choose topics and dates, how they research, how they script, what hits, what flops, and how we copy it. The user's words: "how they are, what is the strategy, how they do", "from top to bottom, from in and out".

### 3.1 Sections, in this order
Every section opens with an **"In one line"** box and closes with **"So what do we do?"** (one action). Sections may merge when a channel has little in them (for example, no sponsors), but keep the order and never drop the answer, timing, flops, the worked example or how we replicate it. The 10-section grouping in `docs/skill_build_log/04_mission_page_brief.md` (if it exists) holds the same content and is an accepted alternative.

| # | Section | Must include |
|---|---|---|
| 1 | Hero | Channel name; the evidence base in the first line ("Learnt from N videos, data pulled <date>, level L2"); the mission in one line; a 5-station strip in plain text (Topic, Research, Script, Packaging, Spread) |
| 2 | Sticky nav | Big picture, Research, Script, What fails, Copy it, Evidence |
| 3 | The answer | What people are willing to watch; what worked; what people skip (MASTER_DECODE section 1), each with numbers vs the median |
| 4 | Scoreboard | 4 to 6 stat tiles (subscribers, videos analysed, median views, best video, like and comment medians), each with a one-line meaning; what hit and what flopped with dates; the outlier idea explained simply |
| 5 | Who it is for | Viewer profile and 3 jobs, each with example videos and medians |
| 6 | The winning formula | One sentence plus 5 testable steps |
| 7 | Part 1 Research: how they choose topics | Pipes, pillar table with medians, how they know it will work, angle types with one hit and one miss each, what they avoid |
| 8 | When they post | Cadence, weekday and hour tables, peg lag, a clear "matters / does not matter" verdict with the noise note |
| 9 | How they research | Evidence ladder (source pyramid), anchor documents, sourcing language, what they get wrong (error catalogue highlights) and our guardrail |
| 10 | Packaging | Title formulas with medians, best and worst title with numbers, the first 30 seconds |
| 11 | Part 2 Script: the video map | A timeline bar per format (hook, promise, sponsor, chapters, payoff, CTA) with seconds, % and word budgets |
| 12 | Hook library | Hook types ranked by evidence, each with a real short line `[m:ss]` and a fill-in template |
| 13 | What keeps people watching | Knots opening and closing, re-hook interval, explanation devices, density sweet spot, emotion arc, sags |
| 14 | Voice and trust | Persona card, language profile, connector words with counts, persuasion levers (honest or overclaim) |
| 15 | Endings, CTAs and money | Ending types, CTA table with comments per 1K, sponsor template |
| 16 | Hits vs misses | Side-by-side table with numbers, n and grade |
| 17 | What fails | Ranked flop list with evidence and the noise-floor caveat |
| 18 | Risks | Risk register with severity and fixes |
| 19 | One worked example | One real video decoded from topic choice to script lines (short quotes only) |
| 20 | Copy this, adapt this, skip this | R, A, P table, the replicability %, and which skill to use (`/<ch>-research`, `/<ch>-script`) |
| 21 | How we beat them | 8 to 12 enhancement rules, each tied to a weakness with evidence |
| 22 | Cheat sheet | One table for quick lookup (formats or story families by row) |
| 23 | Footer | How we found this (method, data level, rounds run), the E/I/X legend, data caveats, gaps, glossary (only terms used on the page) |

### 3.2 Design rules
- **Start from** `templates/mission_page_skeleton.html`. One self-contained file. Fonts may load from Google Fonts with system fallbacks; no icon libraries; no external scripts needed.
- **Tokens and themes:** colours as tokens on `:root`; dark mode under `@media (prefers-color-scheme: dark)` guarded by `:root:not([data-theme="light"])`, and again under `:root[data-theme="dark"]`; `body` has an explicit background.
- **Two colour worlds that never mix:** blue for research ("the detective"), marigold for script ("the director"). Neutral for evidence and footer.
- **Type:** Atkinson Hyperlegible for body, Bricolage Grotesque for headings, JetBrains Mono for numbers, each with a system fallback.
- **Layout:** max width about 1040 px; at phone width a 16 px side gutter, columns stack (at about 640 px), no horizontal page scroll (wide tables sit in an `overflow-x: auto` box).
- **No icons and no emojis** (the user: "No need of emojis. It looks so AI"). Use numbers, colour and type. Boxes (money maps, formula steps) are plain centred text.
- **No em or en dashes** anywhere, including number and time ranges ("0:00 to 0:30").
- **Chips on every claim:** E, I or X, and a grade badge A, B or C. The I chip is labelled visibly as "our reading" (in the legend and on hover) so evidence and inference never mix. R, A, P tags in the copy table.
- **No paragraph longer than 3 lines.** Points, tables and boxes instead.
- **Performance next to every pattern:** views, n, baseline, date where it matters. This is how the page beats the Case Study Machine page, which counted patterns but never said if they got views.
- **Real lines:** short quotes (under 15 words) with `[m:ss]` and the video id, in the channel's language. Never `[unclear]`. No made-up towns or people, unless a box is labelled "made-up example".
- **Pictures that explain a mechanism** (timeline bar, tension curve, source pyramid, contrast boxes, hit vs miss bars), drawn with HTML, CSS or inline SVG, never decoration.
- **Honest labels:** "Shares are rounded", "Snapshot of <date>, views keep changing", "made-up example".
- **Title tag:** 2 to 4 words, for example "<Channel> Strategy Mission".
- **Size:** aim under about 150 KB. When revising, keep the same size and layout; change only what was asked.
- **Render before publishing:** desktop (1280 px) and phone (390 px), full page. Look at both (read the PNG files). Use Playwright with Chromium where it is installed, or headless Chrome (`google-chrome --headless=new --screenshot=out.png --window-size=390,4000 file:///<path>`). Fix overlap, overflow, tiny text and broken tables. If you cannot render, say so.

### 3.3 Voice
- Our own channel (we pitch to it, for example NukeIt): "we / our", never "his / he" about the founder.
- A channel we study (for example Epaphra): third person for the channel ("Epaphra does X"), "we" for our takeaways.
- Short, point-wise, 10-year-old English (`ten_year_old_rules.md`). No long intros. No "how these were picked" section.

### 3.4 Publishing
The HTML in the repo is the source of truth. Publish it as a claude.ai artifact only if the user asks; if so, put the link in the repo README "Live pages" and the channel README.

## 4. The research skill (`<ch>-research`)

The bar: if the channel's own researcher left, a person using this skill with Claude would produce research of the same depth and kind, with fewer factual mistakes.

### 4.1 It must contain
1. **What it produces:** a research dossier (`dossier.md`) and a claim log (`claims.jsonl`) in `channels/<ch>/research/dossiers/<YYYY-MM-DD>_<topic-slug>/`, ready for the script skill.
2. **Two modes:** (a) **deep research** on a given topic; (b) **topic finder**: when the user asks what to make, run the channel's decoded topic engine (pillars, timing, NOW vs TIMELESS with posting windows, how they know it works, angle flips, no repeats) and return ranked, fact-checked picks.
3. **A time-boxed multi-layer pipeline of 60 to 120 minutes for deep research.** Each layer has a time box, a minimum amount of work and an exit test. Time is the result of depth, never padding. Layers (adapt to the channel):
   - **L0 Load and frame:** load channel context, check for repeats (the channel's past titles and any backlog), restate the topic, choose the story family or format, write 2 or 3 angle hypotheses and the question stack the channel would ask.
   - **L1 Discovery sweep in parallel lanes:** news peg; official documents and data; company or institution documents; history and origin; people and scenes; the other side; the local angle (for example India or Tamil Nadu); the money trail. With subagents, run lanes in parallel; otherwise one after another.
   - **L2 Primary extraction:** open the original documents; pull every number into the ledger with value, unit, definition, period, source, URL, publish date, checked date, tier.
   - **L3 Story mining:** real incidents, dated scenes, characters, quotes from the record, field-check ideas (real stories "here and there so people are not bored").
   - **L4 Analysis:** derived numbers (per day, per person, X times), comparisons, analogies prepared, the mechanism, the flip tested.
   - **L5 Adversarial verification:** every load-bearing claim checked by a separate skeptical pass (a separate subagent if possible) against 2 independent sources, one of them primary; recency check; definitions check; the channel's error catalogue run as a checklist.
   - **L6 Angle red team:** is the flip still true after the facts? The strongest other side? What would a smart commenter attack?
   - **L7 Package:** the dossier in the template, gaps admitted, a hand-off line.
   - **Deepening loop:** if a gate fails or a lane is thin, go back; never finish early.
   - Progress lines between layers.
4. **`references/source_atlas.md`:** where this channel's facts come from and where the better primary source lives, by topic type, with real URLs (from S4). Plus **`references/research_paths.md`:** the order a top researcher hits sources for each topic type.
5. **`references/error_catalogue.md`:** what this channel gets wrong (proven in S4), each pattern with a guardrail and a test.
6. **`references/fact_check_protocol.md`:** status words (VERIFIED, NEEDS LABEL, IMPRECISE, MISLEADING, OUTDATED, WRONG, UNVERIFIED), the claim log format (below), DO NOT SAY patterns, how to handle rumours and allegations (attribute to the institution and date, record the other side's response), tier rules, "not investment advice" wherever money is discussed, never a buy call.
7. **Quality gates before hand-off, with counts:** for example a minimum of primary sources opened, every hook and payoff number double-sourced, at least N real stories, at least N analogies prepared, the other side researched, gaps listed. Set N from the channel's measured norms.
8. **What the channel does well that we keep** and **what we do better**, each tagged E (video ids and numbers) or I.
9. **The topic engine** (`references/topic_engine.md`): the 4 to 6 traits of hits and of misses with numbers; the source pipes with lead times; a peg calendar for the next 8 weeks; the long list from 3 or more parallel scans; the channel's own topic tests scored 1 to 5 (NukeIt's 8 tests are the model: mass hook, system, timing, data, wallet, founder fit, safety, novelty); **hard filters that override the score** (already done, the founder used it as his own example, partisan, fan war, a forecast the event can overtake, one-trick idea for long-form, no money or life mechanism, legal risk); the angle round ("Most think X. Actually Y. Matters to you because Z."); mix rules (each pick a different area; NOW vs TIMELESS labelled; posting window).
10. **`references/dossier_template.md`:** the dossier sections, mapped to the script beats they power.
11. **The number guardrails** from `evidence_rules.md` section 15 in the error catalogue and the L5 test (basis, period, table, per-unit walks, blocked-page grading).
12. **`references/pattern_research_needs.md`:** for every script pattern, what the research must deliver, how well the channel sourced it, and our bar (SKILL.md Step 5b).
13. **The research brief:** `references/brief_schema.md` and `scripts/make_brief.py` (copied from a finished skill, accent colour set). L0 picks the pattern; L7 writes `brief.json` with a word budget per touch point and a `length` per alternative pattern, and hands off only at "Readiness: OK". Output `brief.html` (and `brief.pdf`), checked at 1280 and 390 px.
14. **Self-sufficiency:** `references/examples/<dossier>/` (a worked dossier, claim log and brief), snapshots of any living repo file the skill reads, and the brain in `references/brain/`.
15. **The hard research rules** (`evidence_rules.md` section 16): a HARD RULES section at the top of SKILL.md with the clock table by type and category, `scripts/research_guard.py`, 3 to 5 logged checks per claim, search-until-clear, eliminate the rest, only VERIFIED in the brief. The description says so in one phrase.

**Claim log line (`claims.jsonl`, one JSON object per line):**
`{"id": "C01", "claim": "...", "value": "...", "unit": "...", "definition": "...", "period": "...", "source": "...", "url": "...", "published": "YYYY-MM-DD", "checked": "YYYY-MM-DD", "tier": 1, "quoted_or_computed": "quoted", "status": "VERIFIED", "second_source": "...", "used_in": "hook", "notes": "..."}`

## 5. The script skill (`<ch>-script`)

The bar: the same kind of words, analogies and stories as the channel, "like a master scriptwriter", in our identity, with every number traced.

### 5.1 It must contain
1. **Inputs:** the dossier from the research skill (required; if missing, run the research skill first; never invent numbers). Every number in the script must be in the claim log.
2. **About 30 minutes of work in passes,** each with a time box: outline (beats, knots, where each story and analogy goes), first draft, self-score on the checklist, revision 1 (retention and rhythm), revision 2 (language and voice), fact trace, final.
3. **The "neck":** the one or two things that make this channel's scripts work, stated plainly, with evidence.
4. **Beat maps** (`references/beat_maps.md`) with % of runtime, seconds and word budgets for each format the channel uses, measured from the transcripts (`measurement_kit.md` section 5), not guessed.
5. **Hook library** (`references/hook_library.md`) ranked by evidence (views): each hook type with its shape, a real short example with `[m:ss]` and video id, and a fill-in template.
6. **Knot mechanics:** how curiosity is opened and closed, how often, the re-hook cadence (measured).
7. **Explanation engine:** analogy rules, worked-example rules, how numbers are spoken and anchored, with counts per video.
8. **Story injection rules:** how many real incidents per minute or per video, where they sit, how they are told (from the story bank, `references/story_and_analogy_bank.md`).
9. **Voice and language** (`references/phrase_bank.md`): the channel's real connectors and turn words, short, exactly as spoken, with counts in hits and misses; sentence rhythm; address forms; humour; language mix. For regional-language channels: natural code-mixed Roman script checked against how people write online; never literal translation.
10. **Endings and CTAs** with evidence (comments per 1K by CTA type).
11. **Annotated examples** (`references/annotated_examples.md`): at least 2 real videos decoded beat by beat (short quotes only, `[m:ss]`; not the held-out videos), plus 1 fully written example script on a new topic that follows the skill, marked as an example.
12. **A fill-in template** (`references/template.md`) the user can write from without Claude: the beat skeleton with word budgets and the layout spacing.
13. **A checklist / scorecard** (`references/checklist.md`) with a pass mark: 10 to 14 items checkable on paper, scored 0 to 2, thresholds (shoot / fix the two lowest / rewrite) and automatic fails (answer in line 1, an unrecalculated number, a buy call). NukeIt's 24-point checklist (20 or more = shoot) is the model.
14. **Output format:** the exact layout of the delivered script (headings, speaker labels, cue tags, timestamps), plus 5 hook options of different types, 3 title options in the channel's title templates (every claim backed by the dossier), a fact trace table (every number, claim id, source), a stats line, and where to save it.
15. **The user's taste rules** (section 8), kept separate from the channel's decoded rules.
16. **A length check** in the self-score pass (narrated words against the target) and **per-unit walks written as a table first** in the fact trace (`evidence_rules.md` section 15).
17. **`references/script_patterns.md`:** every structure the channel uses (chapter-wise, whole story, non-linear, mystery, money trail...), each with examples, measured beats (% and words), writing instructions, variants and better-than-channel notes, plus a picker. P1 picks the pattern first.
18. **`references/storytelling_craft.md`:** story types with real examples and timestamps, recipes, the retention engine, line craft, placement by pattern, a weak passage rewritten.
19. **`scripts/check_script.py`** with the channel's measured speaking speed in its default table; P3 runs it (`--brief`, `--pattern`, `--stamp`) and fixes every ERROR.
20. **Self-sufficiency:** `references/examples/` (the test brief and 2 passing scripts in different patterns), and the brain in `references/brain/`.

## 6. Acceptance checklists (what the critics test)

**Mission page**
- [ ] All sections present in order (thin ones merged, never the answer, timing, flops, worked example or replication), each with "In one line" and "So what do we do?".
- [ ] Every pattern shows views or rates, n and a baseline; every claim has an E/I/X chip and a grade.
- [ ] Timing section has a verdict with the noise note; a flops section exists; a worked example exists.
- [ ] Real short lines with `[m:ss]`; none `[unclear]`; none over 15 words.
- [ ] No icons, no emojis, no em or en dashes (grep).
- [ ] Tokens on `:root`, dark mode both ways, explicit body background, 16 px gutter on phones, no horizontal scroll.
- [ ] Rendered at 1280 px and 390 px and looked at.
- [ ] Voice matches section 3.3.

**Research skill**
- [ ] Frontmatter name and description (under 1,024 characters, trigger phrases in English and the channel's language).
- [ ] Both modes; L0 to L7 with time boxes, minimum work and exit tests; deepening loop; progress lines.
- [ ] Source atlas with real URLs (opened), research paths, error catalogue with guardrails and tests, fact-check protocol, dossier template, topic engine with hard filters.
- [ ] Quality gates with counts set from the channel's norms.
- [ ] Keep vs better list tagged E or I.
- [ ] Self-contained; "if this file exists, read it" pointers for repo files.

**Script skill**
- [ ] Refuses to invent numbers; needs the dossier.
- [ ] Passes with time boxes adding to about 30 minutes.
- [ ] The neck stated with evidence; beat maps with seconds, % and word budgets per format (measured).
- [ ] Ranked hook library with real examples and templates; knot cadence measured; explanation and story rules with counts.
- [ ] Phrase bank with counts in hits and misses; endings and CTAs with evidence.
- [ ] 2 annotated real videos (not held-out) and 1 full example script; fill-in template; checklist with pass mark and automatic fails; exact output format and save path.
- [ ] Taste rules separate from decoded rules; "the user has final say".

**Both skills, the replication test** (S10): on the held-out video, the skills reproduce the story family, the kinds of sources, the hook type and beat positions within about 10% of runtime, and the script scores at or above the shoot threshold on the skill's own checklist. Every guess the replicator had to make is listed and fixed.

## 7. Copying and identity rules

- Copy the channel's structure, craft, rhythm, kinds of analogies and stories, and short connector phrases. Never copy whole lines or paragraphs into a new script. Reference files use short quotes (under 15 words) only.
- Scripts carry OUR channel identity (from STATUS.md), never another creator's name, sign-off or branding.
- Never reproduce song lyrics. Never write stock buy calls; add "not investment advice" where money is discussed.
- Personality or access tactics (P) are described as "what they have that we do not", with what we use instead.

## 8. The user's taste layer (kept separate from the decoded rules)

- The decoded rules say what works for the channel. The user's taste rules say what the user wants. When they conflict, **the user wins**, and the skill says so in one line.
- Keep a dated "Taste rules" section in the script skill (and the research skill if needed), with the source of each rule (the user's own words and date).
- In this repo, the standing rules are in `CLAUDE.md` section 3 (for NukeIt: Hook, Layer 1 to N, Payoff; Prabha and Swetha as speakers; zigzag lines; approved scripts stay as written; never re-add what the user cut; see `channels/nukeit/scripts/reels/Reel1_review_notes.md`). For a new channel there may be none yet: leave the section with "Record the user's corrections here (dated)."
- **Never carry one channel's taste rules to another.** NukeIt's speaker names (Prabha, Swetha), its Tanglish, its title templates and its brief layouts belong to NukeIt. House rules (no dashes, no emojis in layouts, every number sourced, short points, we-voice for pitch documents, no buy calls) apply to every channel.
- **When our script language differs from the channel's** (decode a Telugu channel, write Tamil scripts): the script skill copies the channel's structure, beat maps, knot cadence and kinds of devices, but its phrase bank, cultural anchors, title templates and local angle come from the target audience (reuse an existing decode for that language if there is one, such as NukeIt or Epaphra for Tamil). Say this at the top of both skills.
- When the user corrects anything during the build, add it to the taste section, to CLAUDE.md section 3 and to `docs/claude_memory/` (per CLAUDE.md).
- Checklists are where drafts start and a review tool; never a reason to re-add what the user removed. Suggest missing items only in a "what's missing" list, and only when asked.

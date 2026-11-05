# Layer 3 brief: build a channel's research skill and script skill

You are the builder for ONE channel. You write two skills: `<channel>-research` and `<channel>-script`. They must be good enough that if the channel's own researcher and writer left, a person using these skills with Claude would produce research and scripts of the same depth, structure, storytelling and accuracy, and fewer factual mistakes.

## 0. Read first (in this order, in full)

1. `docs/skill_build_log/00_request_and_plan_2026-11-04.md` (the request, the answers, the plan).
2. `CLAUDE.md` section 3 and 4 (the user's standing rules) and `docs/strategy_skill_requirements_from_user.md` (every rule the user ever gave, with evidence; Parts B, C and D matter most).
3. The model of quality: the Think School v2 skills in `docs/skill_build_log/thinkschool_account_skills_v2/`. They measure norms across all videos and turn them into beat maps, word budgets, recipes and gates. Match that rigour. Beat it on: sources, errors, story bank, language bank, time-boxed multi-layer process, and worked examples.
4. The account fact-checker skill (strong verification method, reuse its ideas, do not copy it wholesale): `/root/.claude/skills/synced/626fb59f-a1c2-494b-bfb6-10ea4411d273_c1d45418-e7b0-43fb-8728-59f5b523d7a2/content-fact-checker/` (SKILL.md and references/).
5. Your channel's decode files (listed in your prompt): forensics files (Layer 1), verification and atlas file (Layer 2), stage 1 decodes, playbooks, data.
6. A sample of the raw transcripts themselves (at least 5 full transcripts across hits and flops), so you hear the voice yourself.

## 1. Where to write

```
.claude/skills/<channel>-research/
  SKILL.md
  references/  (source_atlas.md, error_catalogue.md, research_paths.md, topic_engine.md, dossier_template.md, fact_check_protocol.md, plus anything else you need)
.claude/skills/<channel>-script/
  SKILL.md
  references/  (beat_maps.md, hook_library.md, phrase_bank.md, story_and_analogy_bank.md, annotated_examples.md, template.md, checklist.md, plus anything else you need)
```
Write a build note to `docs/skill_build_log/<channel>_build_notes.md`: what you used, what you decided and why, open questions.

## 2. Skill format

- `SKILL.md` starts with YAML frontmatter: `name` (the folder name) and `description` (what it does AND when to use it; make it a little pushy so it triggers: list the phrases a user would say, including Tanglish ones where the channel is Tamil). Under 1,024 characters.
- `SKILL.md` body: the run book, under about 500 lines. Put long material in `references/` and say exactly when to read each file.
- Every reference file over 300 lines gets a table of contents.
- Self-contained: the skill must work if copied to another computer that has only the skill folder. Where the repo has richer files (fact logs, backlogs, DO NOT SAY lists, past scripts), the skill says "if this file exists, read it" with the repo path.

## 3. The research skill must contain

1. **What it produces:** a research dossier file (and a claim log) saved in the repo under `channels/<ch>/research/dossiers/<YYYY-MM-DD>_<topic-slug>/` (dossier.md + claims.jsonl), ready for the script skill.
2. **Two modes:** (a) Deep research on a given topic. (b) Topic finder: when the user asks what to make, decode the channel's topic engine (pillars, timing, NOW vs TIMELESS, how they know it works, angle flips, no repeats) and return ranked, fact-checked picks. Use the channel's own decoded topic logic, with evidence.
3. **A time-boxed multi-layer pipeline that takes 60 to 120 minutes for deep research.** Give each layer a time box, a minimum amount of work and an exit test. The time is the result of the depth, never padding. Suggested layers (adapt to the channel):
   - L0 Load and frame: load channel context, check for repeats, restate the topic, choose the story family or format, write 2 or 3 angle hypotheses and the question stack the channel would ask.
   - L1 Discovery sweep in parallel lanes: news peg, official documents and data, company or institution documents, history and origin, people and scenes, the other side, the India or Tamil Nadu local angle, the money trail. If subagents are available (Claude Code Agent tool), run lanes in parallel; otherwise run them one after another.
   - L2 Primary extraction: open the original documents and pull every number into the ledger with value, unit, definition, period, source, URL, publish date, checked date, tier.
   - L3 Story mining: real incidents, dated scenes, characters, quotes from the record, field-check ideas. The script needs real stories "here and there so people are not bored".
   - L4 Analysis: derived numbers (per day, per person, X times), comparisons, analogies prepared, the mechanism, the flip tested.
   - L5 Adversarial verification: every load-bearing claim checked by a separate skeptical pass (a separate subagent if possible) against 2 independent sources, one of them primary; recency check; definitions check; run the channel's own error catalogue as a checklist.
   - L6 Angle red team: is the flip still true after the facts? What is the strongest other side? What would a smart commenter attack?
   - L7 Package: the dossier in the template, gaps admitted, hand-off line.
   - A deepening loop: if a gate fails or a lane is thin, go back, do not finish early.
   Progress lines between layers so the user knows it is working.
4. **The source atlas** (`references/source_atlas.md`): where this channel's facts come from and where the better primary source lives, by topic type, with real URLs (from Layer 2). Plus `research_paths.md`: the order a top researcher hits sources for each topic type.
5. **The error catalogue** (`references/error_catalogue.md`): what this channel gets wrong (proven in Layer 2), each with a guardrail and a test. This is how our skill beats the channel.
6. **Fact-check protocol:** status words, the claim log format, DO NOT SAY patterns, how to handle rumours and allegations, tier rules, the "not investment advice" rule where money is discussed.
7. **Quality gates** before hand-off, with counts (for example: minimum primary sources opened, every hook and payoff number double-sourced, at least N real stories, at least N analogies prepared, the other side researched).
8. **What the channel does well that we must keep** and **what we do better**, each tagged E (evidence, with video ids and numbers) or I (inference).

## 4. The script skill must contain

1. **Inputs:** the dossier from the research skill (required; if missing, run the research skill first; never invent numbers). Every number in the script must be in the claim log.
2. **About 30 minutes of work** in passes: outline (beats, knots, where each story and analogy goes), first draft, self-score on the checklist, two revision passes (one for retention and rhythm, one for language and voice), fact trace, final. Say the time box for each pass.
3. **The "neck":** the one or two things that make this channel's scripts work, stated plainly, with evidence.
4. **Beat maps** with % of runtime, seconds and word budgets for each format the channel uses (measured from the transcripts, not guessed).
5. **Hook library** ranked by evidence (views), each hook type with its shape, a real short example with [m:ss] and video id, and a fill-in template.
6. **Knot mechanics:** how curiosity is opened and closed, how often, the re-hook cadence (measured).
7. **Explanation engine:** analogy rules, worked-example rules, how numbers are spoken and anchored, with counts per video.
8. **Story injection rules:** how many real incidents per minute or per video, where they sit, how they are told (from the story bank).
9. **Voice and language:** the phrase bank (real connectors and turn words of this channel, short, exactly as spoken), sentence rhythm, address forms, humour, language mix. For Tamil channels: natural Tanglish in Roman script, checked against how Tamil people write online; never literal translation.
10. **Endings and CTAs** with evidence.
11. **Annotated examples:** at least 2 real videos decoded beat by beat (short quotes only, with [m:ss]), plus 1 fully written example script on a new topic that follows the skill, marked as an example.
12. **A fill-in template** the user can write from without Claude.
13. **A checklist / scorecard** with a pass mark.
14. **Output format:** the exact layout of the delivered script (headings, speaker labels, cue tags, timestamps) and where to save it in the repo.
15. **The user's taste rules** where they exist (for NukeIt: `CLAUDE.md` section 3 Scripts, `channels/nukeit/scripts/reels/Reel1_review_notes.md`: the user has final say; never re-add what they cut; approved scripts stay as written; Prabha and Swetha), kept separate from the channel's decoded rules.

## 5. Copying rules

- Copy the channel's structure, craft, rhythm, kinds of analogies and stories, and short connector phrases. Never copy whole lines or paragraphs of their scripts into a new script. Real examples in references use short quotes (under 15 words) only.
- The script carries OUR channel identity (see your prompt), never another creator's name, sign-off or branding.

## 6. Writing rules

- No em dashes or en dashes anywhere (also not in number ranges: write "60 to 120"). Use commas, colons or hyphens.
- Plain English, short points. Every rule that comes from the data shows its evidence (E, with ids and numbers) or is marked as inference (I).
- No emojis, except where a rule copies the channel's own title template.
- Write only inside your two skill folders and your build-notes file. No git commands.

## 7. When you finish

Reply with: the file list (with line counts), the 10 most important rules in each skill, what you could not decide, and what a critic should test first.

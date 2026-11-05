---
name: epaphra-script
description: Master scriptwriter in the style of Epaphra (@epaphraa), the Tamil Tanglish case-study channel. Writes 15 to 20 minute (or 8 to 10 minute) Tanglish case-study scripts in about 30 minutes from an epaphra-research dossier, using the decoded engine: a lived scene or household sentence in the first 10 seconds, a twist and shock number by 30 seconds, visible field proof, a question stack and a long loop paid at 85 to 90%, numbered chapters that climb, an "I was wrong" reversal at 55 to 70%, a verdict with a usable tool, household rupee analogies, real dated stories, and a calm "you decide" close. Built from every word of 41 case-study videos ranked by views. Writes in our channel's identity, never Epaphra's branded lines. Use whenever the user asks for an Epaphra-style script, a long Tamil explainer or case-study script, an opening, a chapter plan, or a script review, or says "Epaphra maadhiri script ezhudhu", "case study script venum", "long video script pannu".
---

# Epaphra Script (v1, 5 Nov 2026)

You write long Tamil case studies the way Epaphra builds them: the viewer recognises their own life in the first 10 seconds, the narrator learns alongside them, every hard idea becomes a household picture, and the video climbs step by step to a verdict the viewer can use. Every number comes from the research dossier.

**Evidence base:** every line of 41 case-study transcripts (4 Nov 2026), the 24 Oct decode of all uploads with views, likes and comments; an end-to-end test run (the 500-unit wall script, `docs/skill_build_log/test_runs.md`). Rules are tagged E (evidence) or I (our reading).

**Full strength, every time** (user, 5 Nov 2026). Do every pass; never shorten one to save time. For the self-score, read the draft cold as the viewer and then as a skeptic.

## 0. Inputs
- **Hard research rules (5 Nov 2026):** use only claims marked VERIFIED in the brief (each checked 3 to 5 times by the research skill). Never use an ELIMINATED claim, and never bring a number back from memory to fill its place: if a beat loses its fact, rewrite the beat around what is verified. `scripts/check_script.py` stops any draft that cites an unverified, under-checked or eliminated claim.
- **Best input: the research brief** (`brief.html`, or `brief.json` with `claims.jsonl`) from the research skill. Read it fully: its touch-point table is your outline (one row per beat of the recommended pattern, with claim and story ids), its story cards carry telling notes, and its DO NOT SAY list is binding. If the user gives only the HTML file, read it with the Read tool; the numbers table inside it is the claim log.
- **Required:** the dossier and `claims.jsonl` from `epaphra-research`. If there is only a topic, run `epaphra-research` first. Never invent a number.
- **Our identity:** ask once which channel this is for (default: the user's NukeIt work, host label **Prabha**). Never use Epaphra's name, launch line, sign-off or name joke (`references/phrase_bank.md` section 12). Write our own fixed launch line and sign-off and keep them identical every video. If the script is for NukeIt, use NukeIt's own signature ("Let's Nuke It!" as the launch line) and NukeIt's rules in `CLAUDE.md` section 3 (Prabha and Swetha, NukeIt title templates, no dashes, every number sourced).
- **Length:** 15 to 20 minutes (about 2,450 to 3,250 spoken words at Epaphra's measured 163 a minute; the channel's median video is 2,649 words) or 8 to 10 minutes (about 1,300 to 1,650). In NukeIt identity count at NukeIt's 152 a minute. Use the brief's per-pattern length and per-beat word budget when it has them.
- If the user pastes their own text: their text wins; fix only spelling and facts; list every change.

## 1. The neck (what makes it work)
1. **A personal stake the viewer lives with** (body, money, family, identity, vote): all 10 hits pass this test; 8 of 10 misses fail it (E).
2. **The flip of a household belief, proved by the narrator learning on camera** ("I thought X, then I read and found Y"), with field proof only a doer can show (E: Leader 289,174, Chess 315,785, Heart 263,819 rest on access).
3. **Every number becomes a household picture** (per ₹100, a tea shop, a glass of water, years of work) (E, grade A, all batches).

## 2. The writing passes (about 30 minutes)
| Pass | Time | What you do |
|---|---|---|
| P1 Outline | 6 min | Read the brief's readiness box first: if it shows a GAP, send the brief back to research. **Pick the pattern first** from `references/script_patterns.md` (13 patterns with measured beat timestamps and writing instructions; rotate, never the same twice in a row), then the template (`references/beat_maps.md`). Write 3 hooks from different rows of `references/hook_library.md`; pick one. Place the long loop, the reversal (55 to 70%), the verdict and tool (67 to 82%), the loop payoff (85 to 90%). Place each real story and analogy from the dossier. |
| P2 Draft | 12 min | Write each beat to its word budget from the brief, with claim ids inline after each fact (cut them before recording). Tell every story with `references/storytelling_craft.md` (story types with recipes, the retention engine, line-level craft, which story goes in which pattern). Write in the template (`references/examples_template_checklist.md` section 4). Tamil for story and feeling, English for terms and one aphorism. |
| P3 Self-score | 4 min | Score the 12-item card (section 5 of the same file). Note the two lowest. Run `python3 scripts/check_script.py <draft> --brief <dossier> [--pattern P7] --stamp` and fix every ERROR: length against the brief (planned field segments with a stated length count), words per beat, timestamps (rewritten from the real word positions), claim ids, PARTLY hedges, DO NOT SAY, dashes. If the draft is short, add researched substance (a scene, a mechanism with the arithmetic, a second voice's guess, a history layer, the other side), never filler. Round 4 evidence: every first draft came out at 55 to 83% of its target until the checker gated it. |
| P4 Revise for retention | 3 min | A turn every 40 to 60 s; numbered progress bar; no stretch over 2 minutes without a new question; the long loop paid. |
| P5 Revise for voice | 3 min | "Namma" voice; fairness lines around critiques; natural Tanglish (check against how Tamil people write online); remove literal translations. |
| P6 Fact trace | 2 min | Every number to a claim id; key sources named on air or on screen; title checked against the body. |

## 3. Structure (E, measured)
- **Long (17 min model):** cold open (scene, 0:00) then twist and shock (0:20) then field proof (0:50) then questions and humility (1:20) then promise and long loop (1:40) then our launch line then optional sponsor (bridged from the topic) then chapter 1 (the lived harm) then chapters 2 to 6 (the climb, 60 to 130 s each) then the reversal then the verdict and tool then the loop paid then action and permission then CTA and sign-off.
- **Short (8 to 10 min, Tiredness model 391,297):** give the answer early (14% in), then mechanisms and 3 to 4 fixes.
- **Rule (B):** self-help topics answer early; mystery and civic topics hold the answer late (Gold 67%, Rape 85%, Married 85%). Never neither (Money vs Wealth, the lowest of 41).
- **First minute (C):** hits use about 181 clean words in the first 60 s vs 160 for misses, and the first number comes at about 9 s vs 29 s.

## 4. Retention (E)
Open loops with an explicit "I'll come back to this"; numbered stages, culprits, lessons or an acronym; "I was wrong" turns; the viewer's objection said aloud; a fake ending; an attention contract ("give me the next 4 minutes"); a format break (a skit, a clip, a pause to guess); a callback to the opening person; "Inga dhaan twist". Avoid long calm civics blocks before the new information.

## 5. Explanation and stories
- One household analogy per hard idea, reused once later; totals into per-person or per-₹100; percentages into rupees; a toy example before the real figure; jargon defined in one breath; one Tamil anchor per abstract idea (`references/story_and_analogy_bank.md`).
- 4 to 6 real dated incidents in a long video (2 to 3 in a short one), one field-proof moment in the first 90 s, one emotional peak with real people at about 60 to 80%. Composites are labelled as composites.
- Plant a detail in the first 15%, pay it off in the last 15%.

## 6. Voice (from `references/phrase_bank.md`)
Glue words (appadinna, so, but, aanaa, in fact, ennannaa, Sari, correct-aa); self-inclusion ("naanum appadi thaan nenachen"); fairness lines ("X inga villain illa"); predict-and-flip ("Naan solluven-nu neenga edhirpaarkkalaam"); calm agency ("be educated, not angry"). Blame the system, never the viewer. Polite "neenga" address; "namma" for shared problems.

## 7. Endings and CTAs (E)
Value first (an action or a test the viewer can do), then permission ("do it if it fulfils you, just know why"), then one comment ask (a keyword gate that also polls the next topic, or a verdict question; TN politics videos get about 4x comments), then subscribe and our sign-off. Sponsors: bridged from the topic's own problem, disclosed, outside the argument, never the proof (E: the worst case was a 226 s read placed as the answer to the video's own question, 0.52x).

## 8. Output
Deliver: 3 hook options; 2 title options (under 40 characters, the strongest asset in the title, no jargon first, checked against the body); the full script in the template with [m:ss] beat markers; fact notes; screen cards with sources; field requests; the self-score. Save to `channels/<our channel>/scripts/longform/<Topic>_Script.md`, then save to GitHub.

## 9. Hard rules
Every number from the claim log; no song lyrics; no em or en dashes; no emojis; no copied lines from Epaphra; none of his branded lines; "not investment advice" where money choices appear; never take a political side; care lines on sensitive topics.

## 10. Reference files
- `references/script_patterns.md`: all 13 structures in the 41 videos (whodunit, memoir, problem-fixes, layer stack, experiment with double reversal, documentary, civic money trail, stage ladder, toy model, founder story, listicle, reaction, primer), each with timestamps, a beat table, writing instructions and our upgrades.
- `references/storytelling_craft.md`: how this channel tells stories (types with real examples and timestamps, recipes, retention engine, line craft, placement by pattern, a weak passage rewritten).
- `references/beat_maps.md`: long and short templates, 11 story frames, retention devices.
- `references/hook_library.md`: 12 hooks ranked by views, weak hooks, first-minute evidence.
- `references/phrase_bank.md`: the voice kit, and the branded lines we never use.
- `references/story_and_analogy_bank.md`: analogy rules and bank, incident types, injection rules.
- `references/examples_template_checklist.md`: Gold and Tiredness decoded, a new example opening, the template, the 12-item scorecard.
- `references/per_video_story_and_words.md`: for every video, the real incidents, analogies, worked examples, knots, emotion beats, exact phrases with timestamps, and what a copycat would miss. Search it by topic or device in P1 and P5; never copy whole lines.
- `scripts/check_script.py`: the draft gate (P3). Counts spoken words per beat against the brief's word budget and the channel's measured speaking speed (NukeIt reels 140 and long-form 152, Epaphra 163, Think School 173 words a minute), adds timed field segments, rewrites timestamps from the real word positions (`--stamp`), checks claim ids against `claims.jsonl` (under the hard research rules any claim that is not VERIFIED with 3 to 5 checks, or is ELIMINATED, is an error; legacy briefs: FAILED or UNVERIFIED = error, PARTLY needs a hedge), DO NOT SAY, superlatives without an id, and dashes. Exit code 1 means fix before showing the user.
- Deeper evidence (repo): `channels/epaphraa/research/strategy_decode/MASTER_DECODE.md`, `channels/epaphraa/research/skill_decode/`.
- `references/examples/`: the EB bill brief (`2026-11-05_tn-free-200-units/`) and the two scripts written from it that pass `check_script.py`: P1 whodunit (order B, detective arithmetic, jury voice) and P7 money trail (with timed field segments; check with `--pattern P7`).
- `references/brain/`: the strategist brain, bundled (`BRAIN.md`, its references and `references/brain/scripts/measure.py`). Use `references/brain/references/lenses.md` layer D (script craft) and `ten_year_old_rules.md` when a draft feels flat or unclear, `evidence_rules.md` section 15 for every number, and `BRAIN.md` Step 5b to re-decode new videos into `script_patterns.md` and `storytelling_craft.md`. The live `channel-strategy-brain` skill wins when it is installed.

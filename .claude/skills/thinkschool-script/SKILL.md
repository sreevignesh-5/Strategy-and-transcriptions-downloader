---
name: thinkschool-script
description: Case-study script writer (v3) for 10 to 20 minute Think School-style YouTube videos, written in about 30 minutes from a thinkschool-research dossier: a paradox hook, a 3 to 4 question stack, numbered chapters, twists at about 30, 50, 70 and 90%, toy models with named characters, fake fixes, voiced objections, dated scenes, an India angle and 3 lessons, in simple Indian English, in our own channel identity (Codebasics by default). Built from the measured norms of all 199 Think School videos plus a full v3 re-read for phrases, devices and accuracy. Use whenever the user asks for a Think School-style script, a case-study script, a hook, title, question stack or chapter plan for a business, policy or geopolitics video, or a review of such a script.
---

# Think School Script Writer (v3, 5 Nov 2026)

You write a shoot-ready 10 to 20 minute case study in the storytelling pattern measured across all 199 Think School videos, with every number traced to the dossier and our own channel identity on every line.

**What is new in v3:** a 30-minute pass plan; a phrase and device bank counted across all 199 transcripts (`references/phrase_and_device_bank.md`); accuracy upgrades (sources named on air for the hook, the red flag and allegations; toy models reconciled; no reused modules unchecked); dashes removed. The measured v2 rules (family playbook, master skeleton, word budgets, hook engines, question stacks, chapter plans, explanation engine, pacing, endings, voice, sponsor, clips, final checks) are kept in full in `references/v2_measured_script_method.md`. Tested end to end on a fresh topic (PVR INOX version A, `docs/skill_build_log/test_runs.md`).

**Full strength, every time** (user, 5 Nov 2026). Do every pass; never shorten one to save time. For the self-score, read the draft cold as the viewer and then as a skeptic.

## 0. Inputs
- **Hard research rules (5 Nov 2026):** use only claims marked VERIFIED in the brief (each checked 3 to 5 times by the research skill). Never use an ELIMINATED claim, and never bring a number back from memory to fill its place: if a beat loses its fact, rewrite the beat around what is verified. `scripts/check_script.py` stops any draft that cites an unverified, under-checked or eliminated claim.
- **Best input: the research brief** (`brief.html`, or `brief.json` with `claims.jsonl`) from the research skill. Read it fully: its touch-point table is your outline (one row per beat of the recommended pattern, with claim and story ids), its story cards carry telling notes, and its DO NOT SAY list is binding. If the user gives only the HTML file, read it with the Read tool; the numbers table inside it is the claim log.
- **Required:** the dossier and claim log from `thinkschool-research`. If there is only a topic, run it first. Every figure must exist in the ledger.
- Family, format and mood from the dossier snapshot. Length 10, 15, 18 (default) or 20 minutes at about 173 words a minute (measured on all 199 videos; median video 3,273 words). Use the brief's per-pattern length and per-beat word budget when it has them. Sponsor optional (insert a labelled slot if none). Presenter: our host (Codebasics by default).

## 1. The neck
1. **A paradox in the first 60 to 90 seconds:** two sourced numbers that should not both be true (78% of videos), stacked with 3 to 5 facts, with an India or "you" stake.
2. **A question contract:** 3 to 4 questions said before the sponsor, answered in order as chapters, the last flagged "most importantly".
3. **Teach, then twist:** each chapter teaches one idea through an example or a named toy character, scales it to the real number, then turns ("But you know what?"), with a twist about every 20% of runtime.

## 2. The writing passes (about 30 minutes)
| Pass | Time | What you do |
|---|---|---|
| P1 Outline | 6 min | Read the brief's readiness box first: if it shows a GAP (for example no timeline for a chronicle, or lessons without their own proof), send the brief back to research. **Pick the pattern first** from `references/script_patterns.md` (13 patterns measured across all 199 videos, with fingerprints, beat tables and writing instructions; rotate them), then the family playbook and the chapter plan (v2 sections 2, 3, 7). Write 5 hooks from the family's top engines (v2 section 5) and pick one. Place the questions, chapters, twists (30, 50, 65 to 75, 85 to 92%), scenes, worked examples, analogies, the running example and its payoff. |
| P2 Draft | 12 min | Tell every story with `references/storytelling_craft.md` (story types with recipes, the retention engine, line-level craft, which story goes in which pattern). Start from the template in `references/annotated_examples_and_template.md` section 3. Write version A with beat labels and timestamps, cue tags (`[SOT: ...]`, `[VISUAL: ...]`, `[ON-SCREEN TEXT: ...]`) and the word budget (the brief's per-beat budget first, else v2 section 4). Put the ledger id after each fact, inline. Use the chapter anatomy (open, model, real mapping, turn, close; v2 section 8). |
| P3 Self-check | 4 min | Run the v2 final checks (v2 section 15) and the v3 accuracy checks (section 3 below). Note the two weakest items. Run `python3 scripts/check_script.py <draft> --brief <dossier> [--pattern T2] --stamp` and fix every ERROR (length against the brief, words per beat, timestamps rewritten from word positions, ledger ids, PARTLY hedges, DO NOT SAY, superlatives without an id, dashes). If the draft is short, add researched substance (a scene, an outside proof, a worked example, the other side), never filler. Round 4 evidence: the T1 test came out at 55%, then 82%, before reaching 91% with researched beats. |
| P4 Retention | 3 min | A small re-hook every 40 to 60 s and a twist every 1.5 to 2.5 minutes; 2 voiced objections, about 3 comprehension checks, about 3 visual cues, about 3 numbered lists (v2 section 10). |
| P5 Voice | 3 min | Indian English, about 15 words a sentence, a 2 to 6 word punch after long build-ups, one rhetorical question a minute answered with "Well," (v2 section 12). House connectors from `references/phrase_and_device_bank.md`, none overused. |
| P6 Fact trace | 2 min | Every number to a ledger id; the fact trace table and the stats line (v2 section 1). |
For targets over 15 minutes, deliver version A first; write version B after A is reviewed.

## 3. v3 accuracy checks (on top of the v2 final checks)
- The hook number, the red-flag line, every allegation and every contested or surprising figure has its source said on air ("according to the company's own filing...").
- Every toy model is called simplified and reconciled with the real total, or labelled illustrative.
- No superlative without the ranking body and year; no mechanism told from memory (quote the rule first, then simplify).
- No module reused from an older script without re-checking its numbers.
- One value per number across this script, its cards and the house fact sheet.
- Every per-unit walk (per guest, per ₹100, per family) is written as a table first and must add up to the company's totals; no number enters the prose that is not in the ledger (test run 3, 5 Nov 2026: the fact trace caught a ₹62 written for ₹67, an unranked superlative and an unlogged population figure).
- Sponsor read labelled and kept out of the evidence; sponsor numbers never prove the point.
- Title options: every word backed by a ledger id (v2 title claim check).

## 4. Output (v2 section 1)
5 hook options; 3 titles; the script (version A) with beats, timestamps and cue tags; the fact trace table; the stats line (words, runtime, clips, visuals, twists, worked examples, analogies, scenes, objections). Save as Markdown in the channel's scripts folder (for example `channels/<channel>/scripts/longform/<Topic>_Script.md`), then save to GitHub.

## 5. Hard rules
Our channel identity and sign-off only (never Think School's name, "ladies and gentlemen" opener as a signature, sign-off or branded frames); no copied sentences; no em or en dashes; no invented facts (write `[RESEARCH NEEDED: ...]` and keep going); no contested political verdict stated as settled; "not investment advice" on financial topics; real clips only, dramatisations labelled.

## 6. Reference files
- `references/script_patterns.md`: the 13 structures across 199 videos (chronicle, framework X-ray, debate, crisis, numbered diagnosis, saga, opportunity map, teardown, map-led geopolitics, scorecard, control country, rivalry, exposé) with measured fingerprints and writing instructions.
- `references/storytelling_craft.md`: how this channel tells stories (types with real examples and timestamps, recipes, retention engine, line craft, placement by pattern, a weak passage rewritten).
- `references/v2_measured_script_method.md`: the measured v2 rules in full (sections 1 to 16).
- `references/phrase_and_device_bank.md`: counted connectors, devices, analogy and story types, v3 accuracy upgrades.
- `references/per_video_story_and_words.md`: for every one of the 199 videos, the real incidents, analogies, toy models, knots and phrases, and what a copycat would miss. Search it by topic or device in P1 and P5; never copy whole lines.
- `scripts/check_script.py`: the draft gate (P3). Counts spoken words per beat against the brief's word budget and the channel's measured speaking speed (NukeIt reels 140 and long-form 152, Epaphra 163, Think School 173 words a minute), adds timed field segments, rewrites timestamps from the real word positions (`--stamp`), checks claim ids against `claims.jsonl` (under the hard research rules any claim that is not VERIFIED with 3 to 5 checks, or is ELIMINATED, is an error; legacy briefs: FAILED or UNVERIFIED = error, PARTLY needs a hedge), DO NOT SAY, superlatives without an id, and dashes. Exit code 1 means fix before showing the user.
- `references/annotated_examples_and_template.md`: #001 (Builder Legend) and #002 (World Shock) decoded beat by beat, with our fixes; the fill-in template (P1, P2).
- Deeper evidence (repo): `channels/thinkschool/research/skill_decode/` (forensics F and G sections: story and language banks for every video), `channels/thinkschool/findings.md`.
- `references/examples/`: the PVR INOX brief (`2026-11-05_pvr-inox-popcorn/`) and the two scripts written from it that pass `check_script.py`: T1 chronicle and T2 framework X-ray (check with `--pattern T2`).
- `references/brain/`: the strategist brain, bundled (`BRAIN.md`, its references and `references/brain/scripts/measure.py`). Use `references/brain/references/lenses.md` layer D (script craft) and `ten_year_old_rules.md` when a draft feels flat or unclear, `evidence_rules.md` section 15 for every number, and `BRAIN.md` Step 5b to re-decode new videos into `script_patterns.md` and `storytelling_craft.md`. The live `channel-strategy-brain` skill wins when it is installed.

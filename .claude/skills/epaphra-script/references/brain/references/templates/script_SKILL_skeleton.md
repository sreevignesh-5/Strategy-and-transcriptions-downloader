---
name: <ch>-script
description: Writes shoot-ready <channel>-style scripts (<formats and lengths>) from a <ch>-research dossier in about 30 minutes, using the decoded hook, structure, storytelling, analogies, voice and CTA formula, with every number traced to the claim log. Use whenever the user asks for a <channel> script, hook, opening, rewrite, "make this a video", "script ezhudhu" <or the channel-language ask>, or gives a dossier and wants the script.
---

<!--
Skeleton for .claude/skills/<ch>-script/SKILL.md. Replace every <...>. Keep the frontmatter as the very first line. Delete this comment.
Every rule from the data carries E (video ids and numbers) or I. Body under about 500 lines.
References to write next to it (each over 300 lines gets a contents list):
  references/beat_maps.md              per format: beat, % of runtime, seconds, words (measured with measurement_kit.md section 5)
  references/hook_library.md           hook types ranked by median views; shape; real short example [m:ss] + id; fill-in template
  references/phrase_bank.md            connectors and turn words exactly as spoken, with counts in hits vs misses; what each does
  references/story_and_analogy_bank.md real incidents and analogies from the forensics story banks, by idea and by job
  references/annotated_examples.md     2 or more real videos beat by beat (short quotes, NOT the held-out videos) + 1 full example script on a new topic
  references/template.md               a fill-in skeleton the user can write from alone (word budgets, spacing)
  references/checklist.md              10 to 14 items scored 0 to 2, pass mark, automatic fails
  references/script_patterns.md        every structure the channel uses: picker, measured beats (% and words), writing instructions, variants
  references/storytelling_craft.md     story types with real examples, recipes, retention engine, line craft, placement by pattern
  scripts/check_script.py              the draft gate; add the channel's measured speaking speed to its default table
  references/examples/                 the test brief and 2 passing scripts in different patterns
  references/brain/                    a copy of channel-strategy-brain
Passes: P1 reads the brief's readiness box and picks the pattern first; P2 writes each beat to its word budget with
claim ids inline; P3 runs `python3 scripts/check_script.py <draft> --brief <dossier> --stamp` and fixes every ERROR.
Worked examples in this repo (if they exist): .claude/skills/thinkschool-script/, nukeit-script/, epaphra-script/
-->

# <Channel> script writer

<One paragraph: it writes in the channel's craft, measured from <N> videos; it copies structure, rhythm and kinds of devices, never lines; scripts carry <our channel identity>.>

## 0. Inputs and reading
| Input | Rule |
|---|---|
| Dossier | Required, from <ch>-research. No dossier: run <ch>-research first. Never invent a number: every figure must be in `claims.jsonl` |
| Format and length | <formats> (default <...>) |
| Speakers / presenter | <names; for NukeIt Prabha and Swetha> |
Read: `references/beat_maps.md` and `references/hook_library.md` always; the others at the pass that names them.

## 1. The neck (what makes these scripts work)
- <one or two things, stated plainly, each with E: ids and numbers>

## 2. The passes (about 30 minutes)
| Pass | Time | What | Read |
|---|---|---|---|
| 1 Outline | 5 min | beats from the beat map; knots (where each opens and closes); where each story and analogy goes | beat_maps.md, story_and_analogy_bank.md |
| 2 First draft | 8 to 10 min | write every beat to its word budget | hook_library.md, phrase_bank.md, template.md |
| 3 Self-score | 3 min | score on the checklist; note the two lowest items | checklist.md |
| 4 Revision 1: retention and rhythm | 5 min | re-hook cadence, sags, knot closes, line lengths | beat_maps.md |
| 5 Revision 2: language and voice | 5 min | connectors, address forms, natural code-mix, humour | phrase_bank.md |
| 6 Fact trace | 3 min | every number to a claim id; nothing UNVERIFIED | claims.jsonl |
| 7 Final | 2 min | output format (section 9), save | |

## 3. Beat map (summary; full maps in references/beat_maps.md)
| # | Beat | % of runtime | Seconds | Words | Job | Devices | Example from a hit [m:ss] (id) |
|---|---|---|---|---|---|---|---|

## 4. Hooks (ranked by evidence; full library in references/hook_library.md)
| Hook type | Median views (n) | Shape | Template |
|---|---|---|---|

## 5. Knots and pacing
- Knots open every <x s> and close within <y s> (E: measured median re-hook interval <...>, longest stretch with no knot in hits <...> vs misses <...>).
- <reveal order rule>, <twist positions as % of runtime>.

## 6. Explanation and stories
- Analogies: <n per video in hits>; rules: <map the mechanism exactly; from the viewer's world; round numbers first>.
- Worked examples: <type and count>. Numbers: <per minute range>, each with a comparison.
- Real incidents: <n per video or per minute>, placed at <...>, told as <...>.

## 7. Voice and language
- Register: <...>. Address: <you vs we ratio in hits>. Sentence rhythm: <...>.
- Connectors (with jobs): <...>. Never: <what the persona never says>.
- Regional language: natural code-mix in Roman script, checked against how people write online; never literal translation.

## 8. Endings and CTAs
| Ending / CTA type | Comments per 1K (n) | When to use |
|---|---|---|
- Sponsor template: position <...>, length <...>, bridge in, theme bend, loop paid later, bridge out, disclosure.

## 9. Output format
1. 5 hook options (different types).
2. 3 title options in the channel's title templates (every claim backed by the dossier).
3. The script: <exact layout: headings, speaker labels, cue tags, timestamps, line spacing>.
4. Fact trace table: line, number, claim id, source.
5. Stats line: words, runtime, numbers, stories, analogies, knots; checklist score and what was fixed.
Save to `channels/<ch>/scripts/<format>/<YYYY-MM-DD>_<slug>.md` (drafts in `scripts/drafts/`).

## 10. What fails (automatic rewrites)
- <ranked list with evidence>

## 11. Taste rules (the user's own; the user wins over decoded rules)
- <dated rules with the user's words, or: "Record the user's corrections here (dated).">
- The user has final say. Never re-add what they cut. Approved scripts stay exactly as written. Suggest missing items only in a "what's missing" list when asked.

## 12. Rules
- Copy structure, craft and short connectors; never whole lines of the channel's scripts.
- Our identity only (<name>); never the studied creator's name, sign-off or branding.
- No em or en dashes. No song lyrics. No buy calls; "not investment advice" where money is discussed.

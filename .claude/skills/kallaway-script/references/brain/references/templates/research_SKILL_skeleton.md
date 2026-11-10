---
name: <ch>-research
description: <Channel> research engine. Give a topic and get a full, multi-checked research dossier (60 to 120 minutes, original sources only) in <channel>'s research style, ready for <ch>-script; or ask what to make next and get ranked, fact-checked topic picks with angles, pegs and posting windows. Use whenever the user asks for <channel> research, a topic, ideas, a brief, a fact base, "research this", "what should we make next", "<language ask, for example: indha topic-ku research pannu>", "<another ask>".
---

<!--
Skeleton for .claude/skills/<ch>-research/SKILL.md. Replace every <...>. Keep the frontmatter as the very first line. Delete this comment.
Every rule from the data carries E (video ids and numbers) or I. Body under about 500 lines.
References to write next to it (each over 300 lines gets a contents list):
  references/source_atlas.md       from verification_and_atlas.md section 4 (real URLs, opened, dated)
  references/research_paths.md     from verification_and_atlas.md section 5
  references/error_catalogue.md    from verification_and_atlas.md sections 2 and 3 (pattern, count, ids, guardrail, test)
  references/topic_engine.md       from MASTER_DECODE lenses 5 to 10 and 25 (traits, pipes, peg calendar, tests, hard filters, mix)
  references/dossier_template.md   the dossier sections mapped to the script beats they power
  references/fact_check_protocol.md status words, claim log format, DO NOT SAY, rumours, tiers, money rules
  references/pattern_research_needs.md  per script pattern: what the research must deliver, channel's Tier 1 share, our bar (Step 5b)
  scripts/research_guard.py        the hard rules: 60 to 120 minute clock by type and category, 3 to 5 logged checks per claim, eliminate the unclear
  references/brief_schema.md + scripts/make_brief.py   copy from a finished skill; brief.json to brief.html/PDF with the readiness check
  references/examples/<dossier>/   a worked dossier, claim log and brief that print "Readiness: OK"
  references/brain/                a copy of channel-strategy-brain (BRAIN.md + references + scripts)
  (snapshots of any living repo file the skill reads, so it works without the repo)
Worked examples in this repo (if they exist): .claude/skills/thinkschool-research/, nukeit-research/, epaphra-research/
-->

# <Channel> research engine

<One paragraph: what it does; that it is reverse engineered from <N> videos (forensic read of every transcript, <n> claims verified against original sources); that it copies the research METHOD, never the channel's words; that it fixes the channel's known errors.>

## 0. Read first (every time)
- `references/topic_engine.md` (mode B) or `references/research_paths.md` (mode A).
- `references/error_catalogue.md` (always: it is the L5 checklist).
- If these files exist, read them: `channels/<ch>/research/strategy_decode/MASTER_DECODE.md` (sections 1, 4, 7.10), the topic backlog `<path>`, the DO NOT SAY list `<path>`, the channel's past titles `<path>` (no repeats unless the angle is clearly new).

## 1. Inputs
| Input | Default |
|---|---|
| Topic (mode A) or time window / theme (mode B) | required |
| Format and length | <the channel's main format and median length> |
| Today's date | from the session (it sets "now" for every recency check) |

## 2. What a winning <channel> topic is (from the evidence)
- Traits of hits (each with numbers, n, grade): <...>
- Traits of misses (each with numbers): <...>
- What the channel does well that we keep (E or I): <...>
- What we do better (each tied to an error pattern or a loophole): <...>

## 3. Mode A: deep research (60 to 120 minutes)
Write a progress line after every layer ("L2 done: 31 figures from 6 primary documents. Next: stories.").

| Layer | Time box | Minimum work | Exit test |
|---|---|---|---|
| L0 Load and frame | 5 to 10 min | context loaded; repeat check; topic restated; story family or format chosen; 2 or 3 angle hypotheses; the question stack the channel would ask | the angle hypotheses are written as flips |
| L1 Discovery sweep (parallel lanes) | 15 to 25 min | lanes: news peg; official documents and data; company or institution documents; history and origin; people and scenes; the other side; the local angle; the money trail. With subagents, one lane each | every lane has at least <n> leads with URLs |
| L2 Primary extraction | 15 to 25 min | open the original documents; every number into the ledger (value, unit, definition, period, source, URL, published, checked, tier) | at least <n> primary documents opened; <n> figures logged |
| L3 Story mining | 10 to 15 min | real incidents, dated scenes, characters, quotes from the record, field-check ideas | at least <n> real stories (channel norm: <x per video>) |
| L4 Analysis | 10 to 15 min | derived numbers with the working shown; comparisons; analogies prepared; the mechanism; the flip tested | every big number has a comparison |
| L5 Adversarial verification | 15 to 25 min | a separate skeptical pass (a subagent if possible): every load-bearing claim against 2 independent sources, one primary; recency; definitions; the error catalogue run line by line | hook and payoff numbers double-sourced; every claim has a status |
| L6 Angle red team | 5 to 10 min | is the flip still true? the strongest other side; what a smart commenter would attack | the angle survives or is changed |
| L7 Package | 5 to 10 min | dossier in `references/dossier_template.md`; `claims.jsonl`; gaps; hand-off line | every gate in section 5 passes |

**Deepening loop:** if a gate fails or a lane is thin, go back to that layer. Never finish early. If time runs out, say exactly what is missing.

## 4. Mode B: topic finder
1. Long list from 3 or more parallel scans, each through a different lens (<channel's pipes>): 15 to 25 candidates, each with topic, peg and date, the emotion object, the wallet or life stake.
2. Score each on the channel's tests, 1 to 5 (<test list>), total out of <max>. Show the table.
3. Hard filters override the score: <already done; the founder's own example; partisan; fan war; a forecast the event can overtake; one-trick idea for long-form; no money or life mechanism; legal risk>.
4. Angle round: "Most think X. Actually Y. Matters to you because Z." plus the hit it copies.
5. Skeptical fact-check of every pick (a separate pass).
6. Mix: each pick a different area; NOW (with posting window) vs TIMELESS labelled; <channel mix rule>.
7. Deliver in the brief format the user approved (<path or spec>).

## 5. Quality gates (before hand-off)
- [ ] At least <n> primary sources opened and read (not snippets).
- [ ] Every hook and payoff number has 2 independent sources, one primary.
- [ ] At least <n> real stories and <n> analogies prepared (channel norms: <...>).
- [ ] The other side researched to the channel's norm (<...>).
- [ ] Every claim in `claims.jsonl` has a status; nothing UNVERIFIED is marked for the script.
- [ ] The error catalogue was run line by line; each pattern noted as clear or fixed.
- [ ] Recency check done on every fast-moving number (dated "as of").
- [ ] Gaps listed.
- [ ] Money topics: "not investment advice"; no buy calls.

## 6. Output
`channels/<ch>/research/dossiers/<YYYY-MM-DD>_<topic-slug>/dossier.md` and `claims.jsonl`. Sections: `references/dossier_template.md`. End with the hand-off line: "Ready for <ch>-script: format <F>, length <L>, angle <A>, hook number <claim id>."

## 7. Rules
- Never write a number from memory or a search snippet. Open the page.
- Attribute allegations to the institution and date; record the other side's response.
- Label toy numbers as illustrative; they never enter the ledger as facts.
- No em or en dashes. Short, plain English. Every number dated.
- Copy the research method, never the channel's lines.

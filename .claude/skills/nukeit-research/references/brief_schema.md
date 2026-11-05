# The research brief (brief.json to brief.html): schema and rules

Every Deep Research run ends with three files in its dossier folder: `dossier.md` (the working notes), `claims.jsonl` (every number) and the **brief**: `brief.json`, turned into `brief.html` (and `brief.pdf` when asked) by `scripts/make_brief.py`. The brief is the hand-off. The user can read it, send it to the founder, and give it to the script skill, which writes from its touch-point table.

Run: `python3 .claude/skills/<channel>-research/scripts/make_brief.py <dossier folder> [--pdf]`. The script warns if the brief cites a claim id that is not in `claims.jsonl`, and runs a **readiness check** (printed, and shown at the top of the page): the recommended pattern is set; the pattern's own sections exist (a timeline for T1, T6, T9, T12, L4, L6, P6, P10; a toy model for P5, P7, P9, L9; a money map for L1, L2, P7; a mechanism for T2, T4); every beat has a claim or story; each lessons beat has at least 2 ids; no FAILED or UNVERIFIED claim is cited; PARTLY claims are listed for labelling; the beat word budgets add up to the target. A **GAP** means research is not finished: fix it before scripting. PDF needs Playwright (Python, else Node); otherwise open the HTML in a browser and print to PDF.

## Fields (all optional except topic, channel, checked_on; never invent a field's content)

| Field | Type | What goes in it |
|---|---|---|
| `channel` | "nukeit", "epaphra" or "thinkschool" | sets the accent colour |
| `channel_name` | text | shown in the header (for example "NukeIt") |
| `topic` | text | the working title of the topic |
| `checked_on` | date | the day the numbers were checked |
| `format`, `length` | text | reel or long-form; target minutes and words at the channel's measured speed, written as "about N words" (NukeIt long-form 152 a minute, reels 100 to 130 words; Epaphra 163; Think School 173) |
| `label`, `window`, `peg` | text | NOW or TIMELESS; posting window; the dated trigger |
| `flip` | text | "Most think X. Actually Y. It matters to you because Z." |
| `silent_question` | text | the question line 1 makes the viewer answer in their head |
| `viewer_decision` | text | the decision the video helps with |
| `patterns` | list of {id, name, why, length} | first = recommended, others = alternatives, ids from the script skill's `script_patterns.md`; `length` ("about N words") when the alternative has a different target |
| `titles` | list of text | in the channel's title templates, every claim backed |
| `hooks` | list of {type, text, claims} | 3 to 5 hooks from different hook-library rows |
| `questions` | list of text | the 3 to 5 knots the video must answer |
| `touch_points` | list of {beat, at, words, use, claims, stories} | **the script outline**: one row per beat of the recommended pattern, with its position, its **word budget** (the pattern's beat share times the target words) and what to use with the ids |
| `stories` | list of {id, type, title, date, place, who, what, numbers, telling, source, claims, job, position} | real, dated stories (composites labelled); `type` from the script skill's `storytelling_craft.md`; `telling` = how to tell it |
| `analogies` | list of {concept, analogy, leak} | tested against the real mechanism |
| `toy_model` | {name, steps, reconciles_with} | the worked example with round numbers |
| `mechanism` | list of text | the system in steps |
| `money_map` | list of {from, to, amount, claim} | who pays whom |
| `timeline` | list of {date, event, claim} | dated, 2-source |
| `other_side` | list of text | the strongest counter-case, and the accused's reply for allegations |
| `do_not_say` | list of {claim, why} | failed or shaky claims |
| `field_requests` | list of text | calls, visits, vox pops, tests (marked planned) |
| `recheck` | list of text | fast-moving facts to re-check on recording day |
| `gaps` | list of text | what we could not find or open |
| `sources` | list of {name, url} | every source used |
| `handoff` | text | one line for the script skill |

## Hard-rule files and fields (5 Nov 2026)
- `research_log.json` (written by `scripts/research_guard.py start`, closed by `finish`): `rules: "hard-v1"`, `started_at`, `finished_at`, `format`, `video_minutes`, `category`, `min_minutes` (60 to 120 by type and category), `max_minutes` (120), `layers` (when each layer ended). No log, an unfinished log, or a run shorter than its minimum: the brief shows a GAP.
- Extra fields in each `claims.jsonl` row: `checks` (list of {origin, url, tier, value, agrees, opened, at, note}), `load_bearing` (true for hook, title, payoff, verdict and toy-model inputs: 5 checks), `resolution` (the deciding source when a check disagreed), `sources_exhausted` (true, with a note, only when fewer independent sources exist; 3 is still the floor), `eliminated_reason` (with status ELIMINATED).
- `brief.json` field `rules`: leave it out for new work (hard rules apply). Only the three test briefs of 5 Nov 2026, made before the rule, carry `"rules": "legacy-before-hard-rule"`.

## Quality rules for the brief
1. The `touch_points` table follows the recommended pattern's beat map, row by row, and every row names its claim and story ids.
2. At least the story count the pattern needs (see `pattern_research_needs.md`), each with a `telling` note written from `storytelling_craft.md`.
3. Every number shown in hooks, titles and touch points has a claim id with status VERIFIED under the hard rules: 3 independent agreeing checks (5 for load-bearing numbers, with the opened original), conflicts resolved. ELIMINATED claims appear only in the brief's Eliminated list.
4. No em or en dashes, no emojis (the script also strips dashes).
5. Render the HTML and look at it at desktop and phone width before handing it over.
6. Every touch point carries a word budget; the budgets add up to the target (round 4: drafts written without one came out at 55 to 65% of the target).
7. Every story the telling note asks for has its facts for every character in it (a "parallel fates" story needs both sides' dated numbers).
8. Each lesson or tool beat has its own researched proof (an outside brand's dated number, a programme's result), not an analogy alone.
9. The readiness check prints "Readiness: OK" (warnings explained in `gaps` if any remain).

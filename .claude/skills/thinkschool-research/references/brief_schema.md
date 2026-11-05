# The research brief (brief.json to brief.html): schema and rules

Every Deep Research run ends with three files in its dossier folder: `dossier.md` (the working notes), `claims.jsonl` (every number) and the **brief**: `brief.json`, turned into `brief.html` (and `brief.pdf` when asked) by `scripts/make_brief.py`. The brief is the hand-off. The user can read it, send it to the founder, and give it to the script skill, which writes from its touch-point table.

Run: `python3 .claude/skills/<channel>-research/scripts/make_brief.py <dossier folder> [--pdf]`. The script warns if the brief cites a claim id that is not in `claims.jsonl`. PDF needs Playwright; otherwise open the HTML in a browser and print to PDF.

## Fields (all optional except topic, channel, checked_on; never invent a field's content)

| Field | Type | What goes in it |
|---|---|---|
| `channel` | "nukeit", "epaphra" or "thinkschool" | sets the accent colour |
| `channel_name` | text | shown in the header (for example "NukeIt") |
| `topic` | text | the working title of the topic |
| `checked_on` | date | the day the numbers were checked |
| `format`, `length` | text | reel or long-form; target minutes or seconds |
| `label`, `window`, `peg` | text | NOW or TIMELESS; posting window; the dated trigger |
| `flip` | text | "Most think X. Actually Y. It matters to you because Z." |
| `silent_question` | text | the question line 1 makes the viewer answer in their head |
| `viewer_decision` | text | the decision the video helps with |
| `patterns` | list of {id, name, why} | first = recommended, others = alternatives, ids from the script skill's `script_patterns.md` |
| `titles` | list of text | in the channel's title templates, every claim backed |
| `hooks` | list of {type, text, claims} | 3 to 5 hooks from different hook-library rows |
| `questions` | list of text | the 3 to 5 knots the video must answer |
| `touch_points` | list of {beat, at, use, claims, stories} | **the script outline**: one row per beat of the recommended pattern, with what to use and the ids |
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

## Quality rules for the brief
1. The `touch_points` table follows the recommended pattern's beat map, row by row, and every row names its claim and story ids.
2. At least the story count the pattern needs (see `pattern_research_needs.md`), each with a `telling` note written from `storytelling_craft.md`.
3. Every number shown in hooks, titles and touch points has a claim id with status VERIFIED, or PARTLY with its label in the line.
4. No em or en dashes, no emojis (the script also strips dashes).
5. Render the HTML and look at it at desktop and phone width before handing it over.

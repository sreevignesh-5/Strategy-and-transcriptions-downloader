# Dossier template and fact-check protocol

**In one line:** every Deep Research run fills `dossier.md`, logs every number in `claims.jsonl` with 3 to 5 independent checks, and hands off a `brief.json` that prints "Readiness: OK".

## 1. Folder
`channels/<our channel>/research/dossiers/<YYYY-MM-DD>_<slug>/` with `dossier.md`, `claims.jsonl`, `research_log.json` (made by `research_guard.py start`), `brief.json`, `brief.html` (and `brief.pdf` when asked).

## 2. dossier.md sections (each powers a script beat)

| Section | Powers |
|---|---|
| 1 Snapshot: topic, pillar, format and length, NOW or TIMELESS (with window), date checked | P1 pick |
| 2 Pattern: recommended and one alternative, with reasons (from the picker) | P1 |
| 3 Flip line and 3 lenses (common, rarer, rarest TRUE) | hook, angle |
| 4 The one mechanism in steps (Tier 1 for each step) and the picture with its leak | K1, K2, KR1 |
| 5 Real videos to dissect: link, creator, date, views (from the platform), what each proves | proof beats |
| 6 Stories (dated, who, what, numbers, source, telling note) | story beats |
| 7 Hook candidates (3 to 5, different rows) with the key visual for 0 to 3 s | hook |
| 8 Questions the video must answer (3 to 5) | roadmap |
| 9 Numbers table (claim id, value, unit, definition, period, source, status) | every beat |
| 10 Other side (the strongest counter-case) | fairness line |
| 11 DO NOT SAY (myths and failed claims) | P6 |
| 12 Re-check on recording day (fast-moving platform rules, prices, features) | P6 |
| 13 Gaps (what we could not open or confirm) | honesty line |
| 14 Hand-off line for `kallaway-script` | P1 |

## 3. claims.jsonl (one JSON object per line)
`{"id":"C1","claim":"...","value":"...","unit":"...","definition":"...","period":"...","source":"...","url":"...","tier":1,"status":"VERIFIED","load_bearing":true,"checks":[...]}`
- Checks are added by `research_guard.py check`; never by hand.
- Status words: VERIFIED (3 independent agreeing checks; 5 with the opened original when load-bearing), ELIMINATED (wrong, or still unclear after searching). Nothing else reaches the brief.
- Independent = a different publisher or origin. Syndicated copies (PTI, ANI, Reuters reprints, press-release copies) count once. So do numbers built on the same upstream data: Statista's Instagram country ranking comes from DataReportal (Meltwater), and every user tracker comes from Meta's ad-planning tool, so they count as ONE origin (test run 1, C15). Log the upstream in the check's `--origin`.
- Self-reported creator numbers: verified only as "X said Y" (check 3 times that they really said it).

## 4. Special cases for content topics
- **Platform rules and features:** the platform's help page or newsroom, opened that day; add to "re-check on recording day".
- **Algorithm behaviour:** only what the platform published; anything else is "creators believe" and never a load-bearing claim.
- **View counts of other creators' videos:** the platform page on the day, rounded as shown; note the date.
- **Psychology studies:** name, year, design, sample, scope; one replication or review if it exists.
- **A creator's quote:** from the video itself with a timestamp, or a dated interview.
- **India and Tamil audience numbers:** MeitY, TRAI, platform India blogs, FICCI-EY or KPMG media reports; never a carousel.

## 5. DO NOT SAY (start list, from the error catalogue)
- "Instagram first shows your reel to about 200 people" (no platform source).
- "93% of communication is non-verbal" (Mehrabian's scope is feelings and attitudes only).
- "Sad content gets shared the most" (Berger and Milkman found sadness lowers sharing).
- "Reels launched in 2022" (August 2020 globally).
- "Paul Revere shouted 'The British are coming'" (a myth).
- "85% of people watch videos on mute" as a current Reels or Shorts fact (a 2016 Facebook figure from publishers).
- "YouTube pays after 100,000 Shorts views" (the rule is 10 million in 90 days, or 4,000 watch hours in 12 months, with 1,000 subscribers).
- "Talking about a goal gives the same dopamine as doing it" (unsupported).
- Any "share rate above 3% goes viral" style rule (a creator's rule of thumb).
- "Sends beat likes" or "sends beat watch time" (Mosseri, Jan 2025: sends are "slightly" more important, and only for unconnected reach; watch time, likes and sends are the top three together).
- "In 2021 Instagram did not care about shares" (the 2021 explainer listed shares for Explore and reshares for Feed; only its Reels list had none).
- "Our shares = our sends" (the public share count may mix DMs, Story reshares and reposts).
- "The algorithm gives your post one score" (Instagram says it has no single algorithm; Meta publishes no weights).

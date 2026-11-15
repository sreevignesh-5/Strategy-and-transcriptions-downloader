# Timing rules (Step 3): will a NOW topic still be wanted on publish day?

Our video comes out 1 to 2 weeks after we pick a topic. This step answers one question for NOW topics: on the publish date, will interest still be at a tenth (10%) of the trend's peak or more ("still wanted"; 03 calls it "warm")? Where the table has it, the card also says how many kept a quarter (25%, 03's "hot"). TIMELESS topics skip it. `scripts/tf_model.py` (`timing_call`) does the maths from the fields in `candidates.json`; this file explains the rules and the tables (all copied into `model/weights.json`, block `timing`).

Source: research report 03, trend timing (14 Nov 2026), a study of 223 random India Wikipedia spikes from Apr to Oct 2026 plus 58 Tamil and 27 business events. Labels: **EVIDENCE** = from that study. **JUDGMENT** = our rule.

Contents: 1 What lasts and what dies. 2 Peg types. 3 Read the curve. 4 How the code decides. 5 The tables. 6 Cross-checks. 7 How to measure in each mode. 8 Plain words. 9 Checking our calls later.

## 1. What lasts and what dies (EVIDENCE, report 03)

- Most news spikes are mostly over before our video could come out. Half the topics fell to half their peak within 2 days. At +14 days the median topic was at 4.3% of its peak; only 28% were still at 10% or more.
- What lasts: film and series releases (76% still at 10% of peak at +14 days) and business or brand topics people already searched before the news (52%, partly because big brands are always searched). Topics that climbed for 2 or more days before the peak also last (46% against 23% for one-day blasts).
- What dies: dated one-off events once over (matches, results: 9%), yearly days (0%), deaths and disasters (17%), politicians (12%), sports people (10%).
- Tamil and English Wikipedia behave the same for the same event (35 pairs, median +14 share 0.036 against 0.038).
- Tamil YouTube, TN election result of 4 May 2026 (96 videos, 21 channels): videos posted 0 to 3 days after got 1.35x their channel median; 8 to 14 days after, 1.16x; 31 to 60 days after, 0.86x.
- **So (JUDGMENT):** never build a video around the news itself (a person, a result, a death). Use the news as the hook for a "who profits" story people want anyway. Publish 0 to 3 days **before** a scheduled date. Chase a fresh trend only if it passes the tables below.

## 2. Peg types (`timing.peg_type`)

| Value | What it is | Rising: still wanted at +7 / +14 days (n) |
|---|---|---|
| `film` | Film, series or show release | 96% / 85% (54) |
| `business` | Company, brand, price or market news | 75% / 54% (24) |
| `other` | Anything else | 80% / 50% (10) |
| `person` | A person in the news (not a death) | 66% / 39% (80) |
| `policy` | Government policy or launch | 53% / 13% (15) |
| `sudden` | Death, crime, disaster, conflict | 50% / 50% (4, too few to trust) |
| `scheduled` | A dated one-off: match, result, auction, sale day | 40% / 11% (35) |
| `yearly` | A yearly day or festival | 5% / 0% (20) |

`scheduled_ahead` and `scheduled_past` need `peg_type` scheduled, yearly or film. A film or show release is the one dated event that lasts after its day (rule 2).

## 3. Read the curve (fields in `candidates.json` timing)

| Field | Meaning |
|---|---|
| `status` | `rising` (today is the highest day so far), `past_peak`, `scheduled_ahead` (the dated event is still ahead), `scheduled_past` |
| `days_since_peak` | k, whole days since the peak (past_peak only, 1 or more) |
| `share_of_peak_today` | c, today's interest divided by the peak (0 to 1) |
| `day2_share` | Interest on day 2 after the peak divided by the peak (optional cross-check) |
| `rise_days` | Days it climbed before the peak (optional) |
| `peak_over_baseline` | Peak divided by the normal level before the spike (optional) |
| `trends_traffic` | Google Trends "approx traffic" as a number (2000+ is 2000) |
| `wiki_peak_views` | Wikipedia peak daily views (India or the article) |
| `wiki_article` | `en:Article_title`, used later by `log_tool.py --followup` |
| `measured` | true if the inputs came from a real curve; false if estimated (the label becomes JUDGMENT) |
| `peg`, `peg_date`, `publish_by` | The dated news, its date, and our planned publish date |

## 4. How the code decides (JUDGMENT rules built on the EVIDENCE tables)

1. **Horizon:** if we publish within 7 days, use the +7 column; otherwise +14. Publishing more than 14 days out still uses +14, and the page notes the chance is an upper bound.
2. **Scheduled date already past by publish day** (`scheduled_past`, or `scheduled_ahead` with `publish_by` after `peg_date`): SKIP NEWS ANGLE for a match, result, sale day or yearly day (yearly 0%; other dated events about 1 in 10). **Except a film or show release** (`peg_type` film): releases last (85 in 100 rising film trends still had a tenth of their peak at +14 days), so it is read with the film table, counted from the release day (+7 column up to 7 days after it, else +14), and decided by rule 6. Example: GTA 6 out on 19 Nov, we publish on 28 Nov, about 9 in 10: GO NEWS.
3. **Scheduled date still ahead:** GO NEWS. Publish 0 to 3 days before the date (EVIDENCE: about 1 in 3 of the extra interest in dated events comes before the day). If `publish_by` is more than 3 days early, the page adds a note.
4. **Rising:** the rising table for its type (section 2).
5. **Past the peak:** the lookup table (section 5), with k rounded down to 1, 2, 3, 5 or 7. Past day 7 the code reads the day-7 row and the Details box marks the chance "rough: outside our tables" (the tables stop at day 7; we do not know if the true chance is higher or lower). The card face stays short.
6. **Decision:** 60 in 100 or more: **GO NEWS**. 20 to 59 in 100: **HOOK ONLY** (make the timeless system video; use the news in the first 30 seconds). Under 20 in 100: **SKIP NEWS ANGLE** (Step 3 is weak).
7. **Floor and size (review round 2, JUDGMENT):** the tables were learned on spikes of 5,000+ Wikipedia views a day. A curve under the floor (Google Trends under 2,000, or a Wikipedia peak under 5,000 a day) or with a peak under 3x its normal level (`peak_over_baseline` under 3: normal interest alone is already above a tenth of the peak, so "still wanted" would be true by default) is **not read with the tables**. The call is HOOK ONLY, no table chance is quoted, and the card says "The news is small ... so we tell it as a timeless story with the news as the opening"; its label reads "TIMELESS, news hook (publish by <date>)" and the top line counts it as timeless (review round 3). Details gives the numbers and the table value that was not used. A size that is not measured at all caps the call at HOOK ONLY, as before.
8. **1 day after the peak:** the page adds "check again tomorrow" (day 1 separates trends poorly).
9. **News counts are not a curve.** When `measured` is false (Chat, or no Wikipedia curve), a rising or past-peak call is held at HOOK ONLY in both directions: news counts alone can never give GO NEWS or SKIP NEWS ANGLE. The card says "Rough: from news counts". (Our tables were learned on Wikipedia views; news counts fall faster, so Chat and Code gave different calls on the same trend in testing.) Dated pegs (rules 2 and 3) are decided by their dates, so they are not held.
10. **A curve that peaked before the news** (review round 2): if a past-peak curve's peak is 3 or more days before `peg_date`, the curve does not show this news yet. The code uses the curve's own `peak_date` (copy it from `collect_signals.py`); without it, it counts back from the curve's last day, the day before the run (review round 3). The code holds the call at HOOK ONLY, quotes no table chance and says "check again in 2 days". Measure the curve again 2 days later (Job E), or set `measured: false` if you cannot.

## 5. The lookup table (EVIDENCE, `lookup_spot_day`, n = 250)

Chance a trend first seen k days after its peak, with today's share c, is still at 10% of its peak or more 7 / 14 days later:

| Today's share c | k = 1 | k = 2 | k = 3 | k = 5 | k = 7 |
|---|---|---|---|---|---|
| 50% or more | 66% / 46% | 81% / 60% | 88% / 63% | 89% / 83% (n 18) | 100% / 100% (n 20) |
| 25 to 50% | 24% / 11% | 45% / 34% | 64% / 39% | 78% / 38% | 74% / 34% |
| 10 to 25% | 7% / 7% | 20% / 6% | 25% / 13% | 33% / 26% | 32% / 29% |
| under 10% | 0% / 17% (n 6) | 3% / 5% | 3% / 3% | 3% / 3% | 6% / 2% |

JUDGMENT: cells with n under 30 are thin; say so in Details when you use them.

## 6. Cross-checks (shown in Details only)

Both cross-checks are shown only up to 3 days after the peak; later they say nothing new.

- **Day-2 table (EVIDENCE, the strongest single signal):** share of the peak left on day 2, against the chance of still being at 10% at +14 days: under 15%: 6%; 15 to 30%: 13%; 30 to 50%: 33%; 50% or more: 65%. Learned on Apr to Jul and tested on Aug to Oct 2026, it put a lasting trend above a fading one about 84 times in 100.
- **Points rule (report 03 step 4):** film +2, business +1, person or other 0, policy or sudden -1, scheduled or yearly -2; day-2 or day-3 share 50%+ +3, 30 to 50% +1, 15 to 30% -1, under 15% -3; climbed 2+ days +1; peak under 10x normal +1. Chance at +14 days: -3 or less 3%; -2 to -1 12%; 0 to 1 32%; 2 to 3 36%; 4 or more 80%. JUDGMENT: these weights were chosen after seeing all the data, so the numbers are optimistic.

## 7. How to measure in each mode

- **Claude Code (CODE_LIVE):** `collect_signals.py --wiki en:Article_title` fetches 45 days of Wikipedia views and prints peak, days since peak, today's share, day-2 share, climb days and peak over baseline. Copy them into the timing fields (with `peak_date`), with `measured: true`, `wiki_peak_views` = the peak and `peak_over_baseline` (always copy it: rule 7 needs it). Check the peak date against `peg_date` (rule 10). The Trends feed has no history, so every run appends to `trend_history.jsonl`; after a few days that is our own curve for Trends items.
- **Claude chat with no network (CHAT_SEARCH):** estimate the curve from dated news counts in web search (how many articles each day). Set `measured: false`; the step is then labelled JUDGMENT (rough) and held at HOOK ONLY by rule 9. The card carries "Rough: web search only".
- **Scheduled pegs:** take the date from [peg_calendar.md](peg_calendar.md) and check it again with a dated source.

## 8. Plain words on the card

The card's "Still hot on publish day?" line is built by the code, for example:
- "Yes. About 6 in 10 trends like this still had a tenth of their peak interest 2 weeks later, and about 4 in 10 still had a quarter."
- "Partly. About 4 in 10 trends like this still had a tenth of their peak interest 2 weeks later, and about 1 in 10 still had a quarter, so we use the news only as the hook."
- "Partly. The news is small (Wikipedia visits only about 2x usual), so we tell it as a timeless story with the news as the opening." (rule 7)
- "Partly. Our curve ends before this news, so it cannot show the new interest yet; we use the news only as the hook and check again in 2 days." (rule 10)
- "No. Fewer than 1 in 10 trends like this still had a tenth of their peak interest 2 weeks later, and fewer than 1 in 20 still had a quarter, so we skip the news angle."
- "Yes. The date is 16 Dec, after we publish. ... so we publish 0 to 3 days before 16 Dec."
The page footer says once what "still wanted" means (a tenth of the peak or more).

## 9. Checking our calls later

- `log_tool.py --followup` reads Wikipedia at +7 and +14 days for every logged NOW topic with a `trend_wiki` article (cap 40 calls, 7 seconds apart).
- `log_tool.py --report` prints a Brier score (lower is better) and how many GO NEWS, HOOK ONLY and SKIP calls were still wanted. With fewer than 20 follow-ups the numbers are mostly noise.
- JUDGMENT: the tables are not retrained automatically yet. Retune them by hand once a quarter from the report (see [retrain_guide.md](retrain_guide.md)).

# candidates.json: what Claude writes, what the scorer checks

`candidates.json` holds Claude's judgments for one run. `scripts/score_topics.py` checks every field (`tf_model.validate_candidates`), refuses the whole file if anything is missing or wrong, prints every problem at once, and exits with code 2. Fix all of them and run it again. The full worked file is `assets/candidates_example.json` (1 GO, 2 MAYBE, 2 dropped; one MAYBE shows the "no primary source read yet" cap; it is marked `"example": true`, so the page shows an EXAMPLE banner).

Where it lives: in the repo, `channels/nukeit/research/topic_finder/<run_date>/candidates.json`; outside the repo, `<output folder>/<run_date>/candidates.json` (the scripts print the folder; `--out-dir` sets it). Schema name: `nukeit-topic-finder/candidates v1`.

Contents: 1 Top level. 2 One candidate. 3 Timing. 4 Saturation. 5 Demand. 6 Value and scope. 7 Other checks. 8 Where each value comes from.

## 1. Top level

| Field | Type and rule |
|---|---|
| `schema` | exactly `"nukeit-topic-finder/candidates v1"` |
| `run_date` | `"YYYY-MM-DD"` (today) |
| `job` | `"A"` find topics, `"B"` score one topic, `"C"` will this trend last, `"E"` re-check earlier picks |
| `mode` | the env_check MODE: `CODE_LIVE`, `CODE_OFFLINE`, `CHAT_NET`, `CHAT_SEARCH`, or `NO_CODE` |
| `lead_days` | optional whole number 1 to 60 (default 14): days from today to publish |
| `formats` | optional: what the user asked for, `both` (default), `long` or `short`. With `both` and no Short on the page, the top line says "No Shorts today" and why |
| `example` | optional true/false (true shows the EXAMPLE banner; never set it on a real run) |
| `routes_checked` | **required for job A:** `R1`, `R2`, `R3`, each `{"ideas": <whole number, 0 if none>, "note": "<why, if nothing>"}` |
| `listening` | 4 status lines, each non-empty and 110 characters or less: `youtube_comments`, `reddit`, `instagram`, `trends_news`. Say `"skipped: <why>"` when skipped. Instagram needs the user's yes (Apify is paid). Reddit read by web search: say "Reddit via web search" |
| `next_peg` | `{"date": "YYYY-MM-DD", "name": "...", "source_ids": ["S9"]}`, shown when no topic passes ([peg_calendar.md](peg_calendar.md)) |
| `sources` | non-empty list. Each: `id` (unique, like `"S1"`; ids starting with `M` are kept for the model), `title`, `date` (YYYY-MM-DD), and `url` (http or https) or `file`; `publisher` optional; `read` optional (true/false; set `false` on a source we have not read yet) |
| `candidates` | a list, may be empty (the page then says "No topic for today") |

## 2. One candidate

| Field | Type and rule |
|---|---|
| `id` | unique text, like `"T1"` |
| `title` | working title in NukeIt's style, 110 characters or less |
| `angle` | one line, 200 characters or less |
| `route` | `"R1"` Tamil Nadu, `"R2"` India to Tamil, `"R3"` World to Tamil |
| `wallet_stake` | true/false: does it touch Indian or Tamil viewers' money or lives? (R3 needs true) |
| `pillar` | `"P1"` to `"P4"`, or `"none"` (fails Step 1) |
| `vein` | one of `fmcg_food_retail`, `rise_fall`, `autos`, `local_business_earnings`, `tech_startups`, `x_vs_y`, `money_systems`, `politics_policy`, `history_geopolitics`, `cinema_celebrity`, `sports`, `crime_scam`, `other` |
| `format` | `"long"` or `"short"` (the format we would like; G4 and the sit test can turn long into short) |
| `drivers` | `D1` to `D12` only, each `{"score": 0 to 3, "why": "<one line, 240 characters or less>"}` ([scoring_rubric.md](scoring_rubric.md) section 3) |
| `flags` | exactly these 7, each 0 or 1: `tips_or_warning_list`, `forecast`, `policy_or_politics_debate`, `news_peg`, `pity_or_sadness`, `fits_in_60_seconds`, `unclear` |
| `fit` | `five_questions` with the 5 keys `buy_use_love_fear`, `who_profits_3_players`, `rupee_or_data_shock`, `provable`, `new_angle`, each `{"yes": true/false, "why": "..."}`; `foreign_or_unknown` true/false; `pure_tech` true/false; `repeat_of` null or the title of our earlier video; `new_angle_on_repeat` (needed when `repeat_of` is set; null if there is no new angle); `why` (one line: why it fits our niche) |
| `safety` | `political_side`, `stock_tips`, `fan_war`, `defamation_risk`, `faith_or_tragedy_risk` (each true/false) and `why` |
| `data` | `core_numbers_checkable` true/false; `primary_source_ids` (a list of ids from `sources`); `why`. A primary source counts for GO only once we have read it: give its exact page (not a bare homepage) and never a title like "to read during research" or "not found"; if none is read, the idea is MAYBE at most (G3 cap). For a private company's deal with no filing, the companies' joint statement counts (say so in `careful`) |
| `timing` | section 3 |
| `saturation` | section 4 |
| `demand` | section 5 |
| `value`, `scope` | section 6 |
| `source_ids` | every source this idea uses (at least one); they appear in its Details box |

## 3. Timing

- TIMELESS: `{"kind": "TIMELESS", "daily_trigger": "<why people want this any week>"}`.
- NOW, always: `kind: "NOW"`, `peg` (the dated news or event), `peg_date`, `publish_by` (YYYY-MM-DD, not before `run_date`), `peg_type` (`business`, `film`, `person`, `policy`, `sudden`, `scheduled`, `yearly`, `other`), `status` (`rising`, `past_peak`, `scheduled_ahead`, `scheduled_past`), `measured` (true only if read from a real curve), `source_ids` (the peg and the curve).
- NOW, `past_peak`: `days_since_peak` (whole number, 1 or more) and `share_of_peak_today` (0 to 1).
- NOW, `scheduled_ahead` or `scheduled_past`: `peg_type` must be `scheduled`, `yearly` or `film`.
- Optional: `peak_date` (YYYY-MM-DD, the curve's peak day; copy it from `collect_signals.py`), `day2_share` (0 to 1), `rise_days`, `trends_traffic`, `wiki_peak_views` (whole numbers), `peak_over_baseline` (above 0), `wiki_article` (`"en:Article_title"`, used by `log_tool.py --followup`). Extra text such as `signal` is ignored. Always give `wiki_peak_views` and `peak_over_baseline` when you have a curve: a curve under 5,000 a day or under 3x its normal level is too small to read with the tables ([timing_rules.md](timing_rules.md) rule 7), and a past-peak curve whose peak is 3+ days before `peg_date` is held at HOOK ONLY (rule 10).
- For a `rising` or `past_peak` trend without `trends_traffic` or `wiki_peak_views`, the size counts as unmeasured and the call can be at most HOOK ONLY. Rules: [timing_rules.md](timing_rules.md).

## 4. Saturation

- Always: `verdict` (`OPEN GAP`, `CROWDED`, `HOT`, `SATURATED`, `DEAD`, `NOT CHECKED`), `method` (`youtube_supply`, `data_api`, `web_search_rough`, `not_checked`), `angle_fresh` true/false, `angle_clearly_new` true/false, `why` (one line, may cite `[S8]`).
- With method `youtube_supply` or `data_api`: `numbers.relevance` and `numbers.this_year`, each with `n_tamil`, `median_views_tamil`, `max_views_tamil`, `n_tamil_100k` (copy them from `youtube_supply.py`). The scorer recomputes the verdict from these numbers and refuses the file if yours differs.
- Optional: `angle_overlap_max`, `source_ids` (ids from `sources`). Rules: [saturation_check.md](saturation_check.md).

## 5. Demand

- `level` 0 to 3 (it must not be higher than the evidence supports; see [scoring_rubric.md](scoring_rubric.md) section 7).
- `evidence`: a list of `{"kind": ..., "text": "...", "source_ids": [...]}`. Kinds that count: `audience_theme`, `fresh_comments`, `reddit`, `instagram_comments`, `trends`. Kinds that do not count: `news_volume`, `other`. An item with no source id does not count.
- `outlier`: null, or `{"multiple": <x its channel's usual>, "title": "...", "channel": "...", "date": "YYYY-MM-DD", "source_ids": [...]}`. Counts when the multiple is 2 or more and the date is within 365 days. The key must be present (null if none).
- Optional: `why`.

## 6. Value and scope

- `value.viewer_gets` (110 characters), `value.curiosity_point` (110), `value.who_profits` (200), `value.careful` (110): one line each.
- `value.why_it_works`: 1 to 3 points, 90 characters each, at least one with an inline source like `[S2]`.
- `value.values`: a list from `V1` to `V12` ([scoring_rubric.md](scoring_rubric.md) section 6).
- `value.stage` (required on every idea): `not a deal` for most ideas; for an idea about buying, selling or merging a company or a stake, the stage the newest dated source gives: `talks`, `announced`, `agreed`, `approved` or `closed`; for a rule, `proposed` or `in force`. On a deal stage short of closed, finished-deal words ("now owns", "took over", "acquires", "bought") are refused; `closed` needs `careful` to cite a source from the list ([plain_words.md](plain_words.md) section 2b). The bundled example has no deal, so here is how a deal idea's `value` starts:
  `"title": "Murdoch's Son's Firm Is Taking Control of A2B. Why Pay ₹1,600 Crore? | In Tamil"`, and in `value`: `"careful": "The deal is agreed, not closed; we check it has closed before we publish [S3].", "stage": "agreed"`.
- `scope.sit`: the 7 keys `question_ladder`, `system_size`, `stake_moments`, `twist`, `characters`, `data_density`, `personal_payoff`, each 0 to 3.
- `scope.script_scope`: one line, 110 characters or less.

## 7. Other checks

- No certainty words anywhere in a candidate ("sure", "guaranteed", "definitely", "for sure", "sure shot"; "make sure" and "be sure" are allowed).
- Every source id used anywhere must be in `sources`.
- `model/weights.json` must pass its self-check, or the scorer stops ("do not trust these scores").
- Exit codes: 0 scored; 2 the file has problems (all printed); 1 another failure (file missing, weights failed).

## 8. Where each value comes from

| Value | Claude Code | Claude chat |
|---|---|---|
| Trends, news, Reddit | `collect_signals.py` (`signals.json`) | web search ([signal_recipes.md](signal_recipes.md)) |
| Timing curve | `collect_signals.py --wiki en:Title` (stats block) | dated news counts (`measured: false`) |
| Saturation numbers | `youtube_supply.py` (`supply.json`) | web search, `web_search_rough` |
| Fresh comments, requests | `collect_comments.py` (`comments.json`) | not available; use [audience_themes.md](audience_themes.md) |
| Driver scores, gates, values, sit test | Claude, with [scoring_rubric.md](scoring_rubric.md) | the same |
| P score, verdict, order, views range, card lines | `score_topics.py` (never by hand, except NO_CODE) | the same |

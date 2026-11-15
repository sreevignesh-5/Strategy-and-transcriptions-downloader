# Step 1 data card: training table, blind batches, blind rubric

All files are under `<work folder>/model/`. All checks passed. The numbers below come from `data/build_log.json` and the output of `code/check_tables.py`.

## 1. Files
- `data/train_table.csv`: 7,977 long videos (7,962 competitor plus 15 NukeIt).
- `data/shorts_table.csv`: 130 NukeIt standalone Shorts.
- `data/blind_key.csv`: maps each item_id to the YouTube id, source, lr, quintile, batch, anchor flag, weights, splits, the original title and the blinded title. **Labellers must never open it.**
- `blind/batch_1.csv`, `batch_2.csv`, `batch_3.csv`: 360 rows each. Columns are item_id, format, title, title_ta only.
- `blind/rubric_blind.md`: the blind rubric and the exact output format for labellers.
- `code/build_tables.py`: builds everything. It is seeded (20261114), so a rerun gives identical files.
- `code/check_tables.py`: integrity checks plus the keyword baseline.
- `data/build_log.json`: every count and diagnostic in this card.

## 2. Training table (long videos)

**Rows kept.** EVIDENCE (build_log): 9,218 raw rows from 36 channels. Rows were removed in this order:

| Step | Rows removed |
|---|---|
| NukeIt rows (rebuilt from the exact file instead) | 15 |
| Missing or zero views | 441 |
| Shorter than 240 seconds | 165 |
| Under 30 days old | 553 |
| Channels with fewer than 40 eligible videos | 82 |

- The 82 rows came from 6 channels: BrandHistoryTamil 26, iRTamil2.0 33, paisaastories 14, biznezstoriesoffl 7, BusinessKadhaipom 1, But-l7k 1.
- itsbreakingmoney's single video failed the filters before that step.
- **Result: 7,962 competitor rows from 28 channels**, 79 to 390 per channel.
  - 14 business channels, 3,016 rows.
  - 14 general channels, 4,946 rows.
- Plus 15 NukeIt rows, flagged `channel = NukeIt`, `is_nukeit = 1`.

**Timestamps.**
- EVIDENCE: the `ts` values are yt-dlp parses of "N months/years ago". Each channel has only 12 to 29 distinct values, and every eligible row has a month-level or year-level label. For example, 1,778 raw rows read "1 year ago", which means a true age of 365 to 730 days.
- EVIDENCE: the playlist order agrees with `ts` with **0 violations in 9,218 rows**. The /videos tab lists uploads newest first.
- How I handled it:
  - I ordered videos by playlist position (`upload_rank`, 0 = oldest eligible), which gives exact order.
  - The 30-day filter uses the raw floor age (`age_floor_days`).
  - `age_days` is an estimate: each label bucket is spread evenly in playlist order. `ts_approx = 1` on every competitor row.
- INFERENCE: ordering is safe, but use age only as a weak feature.

**Target.**
- `lr = ln(views / local_med)`. `local_med` is the median of the same channel's 20 nearest eligible videos in upload order, excluding the video itself: 10 on each side, filled from the other side at the edges. All rows have exactly 20 neighbours.
- `lr_chan = ln(views / median of the channel's eligible videos)`.
- This is a natural log. Agent 2's `driver_scan` lr is log2: multiply it by ln 2 before comparing.
- EVIDENCE: our lr correlates 0.972 with agent 2's lr x ln 2, on 7,962 shared ids.

**Why the local median helps.**
- EVIDENCE: it removes 38.6% of within-channel variance (lr_chan variance 1.349 vs lr 0.828).
- EVIDENCE: videos 30 to 90 days old have mean lr_chan +0.43 but mean lr only +0.08. Channel growth inflates the plain version.
- EVIDENCE: the newest 10 videos per channel show no age penalty (mean lr 0.064 vs 0.041 for the rest).

**NukeIt rows.**
- `lr` = `lr_chan` = ln(views / 14,906), the whole-channel median of the 15 long videos (exact file, views as of 11 Nov). I used the whole-channel median because there are too few videos for a local one.
- Credit cards (19 days old) and IRCTC (11 days) are under 30 days, flagged `age_lt30 = 1`. Their lr is a lower bound: Credit cards was 66,782 by 14 Nov (01_our_videos.md).
- EVIDENCE: NukeIt lr ranges from -1.22 (RTE) to +3.08 (IPL). Mean 0.52, SD 1.29. 6 of 15 are 2x outliers (IRCTC only just: 2.02x) and 2 of 15 are flops.

**Distributions (competitor rows).**

| | Mean | SD | p05 | p25 | p50 | p75 | p95 |
|---|---|---|---|---|---|---|---|
| lr | 0.042 | 0.912 | -1.356 | -0.454 | 0.000 | 0.503 | 1.583 |
| lr_chan | -0.026 | 1.193 | -1.798 | -0.535 | 0.000 | 0.539 | 1.715 |

**Outlier and flop rates (EVIDENCE).**
- `is_outlier_2x` (lr >= ln 2): 19.25%. `is_flop` (lr <= ln 0.5): 16.86%.
- On lr_chan: 20.4% and 20.4%.
- Business channels: 22.5% outliers, 19.9% flops, SD 0.82... see table:

| Group | Outliers | Flops | lr SD |
|---|---|---|---|
| Business | 22.5% | 19.9% | 1.02 |
| General | 17.3% | 15.0% | 0.84 |

- Spread differs hugely by channel. lr SD runs from 0.29 (MoneyPechu: 2.7% outliers, 0.3% flops) and about 0.42 to 0.44 (A2D, Madan Gowri), up to 1.40 to 1.51 (Boss Wallah, The Leader mindset, THE KAT SHOW).

**Other columns.**
- `group`: business or general. Taken from driver_scan_tagged where the id matches, which is all 7,962 competitor rows; NukeIt is business. The values are relabelled from business_finance and general_explainer.
- The 15 keyword drivers are prefixed `kw_`. All competitor rows come from driver_scan. NukeIt rows were recomputed with agent 2's exact regexes, read from driver_scan.py. `keyword_source` says which.
- Extra columns: is_nukeit, age_lt30, age_floor_days, ts_approx, upload_rank, local_med, n_neighbours, chan_med, subs, group_source.

**Splits.**
- `split_time`: the newest 20% per channel by upload order is "test": 1,595 competitor rows plus 3 NukeIt (Banks, Credit cards, IRCTC).
- EVIDENCE: the test set has 17.6% outliers and 15.8% flops; the train set has 19.7% and 17.1%.
- `fold_channel`: 1 to 28 for competitors (alphabetical by handle), 0 for NukeIt.

**Keyword baseline on this target (EVIDENCE, check_tables.py).**
- The 15 keyword drivers explain 0.49% of within-channel variance in sample, and give **-0.41% R2 on the time-split test** (worse than predicting the channel mean).
- On the test set, the SD of lr is 0.849, and the MAE of predicting 0 is 0.627. This is the bar to beat.

## 3. Shorts table
- 167 Shorts, minus 37 promos, leaves **130 standalone**. A promo is any Short whose `promo_of_longform` is filled in the timeline file: this is agent 1's rule, which gave 130 plus 37 in 01_our_videos.md section 2b.
- **Ordering.** list_index order agrees with date with 0 violations, so I used list order.
- **Estimated rows.** 58 standalone Shorts have interpolated dates and rounded views, flagged `date_estimated` and `views_rounded`.
  - EVIDENCE: their mean lr is 0.111 vs 0.100 for exact rows, so there is no visible bias.
- **Target.** `lr = ln(views / median of the 15 nearest standalone Shorts in list order)`. The baseline pool excludes Shorts under 14 days old; 4 such Shorts are flagged `age_lt14` and still get an lr. `lr_chan` uses the median of that pool (78,664).
- **Distribution (EVIDENCE).** lr SD 1.19, median -0.08. 24.6% are 2x outliers and 29.2% are flops.
- Agent 1's codes are attached as `agent1_*` columns.
- INFERENCE: for the newest Shorts the neighbours are all older, at about 45K, so the recent collapse shows up as many flops. That is real, but it depends on the era.

## 4. Labelling sample
- **Competitor items: 845.**
  - 169 per global lr quintile. The cut points are -0.580, -0.165, 0.164 and 0.664.
  - Within each quintile, items are allocated equally across the 28 channels: 6 to 7 per channel per quintile. One channel had only 1 video available in Q1.
  - That gives 25 to 32 items per channel.
  - `weight = N_cell / n_cell` for each channel x quintile cell. Weights sum to 7,962 (the population) and range from 1.0 to 35.2.
  - The weighted mean lr is 0.067 in the sample vs 0.042 in the population. The weighted outlier rate is 19.4% vs 19.25%.
  - 20.5% of sampled items fall in the time-split test.
- **NukeIt items.** All 15 long videos and all 130 standalone Shorts, weight 1.
- **Total: 990 items.**
- **Anchors: 45**, scored in all 3 batches.
  - 38 competitor long videos: 8, 8, 7, 7, 8 across Q1 to Q5, covering all 28 channels with at most 2 per channel.
  - 3 NukeIt long videos, one per NukeIt lr tertile.
  - 4 NukeIt Shorts, one per Shorts lr quartile.
  - Business 26, general 19.
  - INFERENCE: I added the 4 Shorts beyond the 3 NukeIt items you asked for, because every Short in the sample is NukeIt's. Format spread needs them, and 7 of 45 (16%) matches NukeIt's 15% share of items.
- **Batches.**
  - The 945 non-anchors were dealt in stratified blocks of 3 (source x quintile x channel), giving 315 per batch.
  - Each batch is 315 plus the 45 anchors, shuffled, with anchors unmarked.
  - Each batch holds 307 competitor items (all 28 channels), 7 NukeIt long and 46 Shorts. The mean competitor quintile is 3.00 in every batch.
- **Blinding.**
  - Item ids T0001 to T0990 are a random permutation.
  - I stripped channel names, self-tags and @handles from 488 titles (for example "| Mr.Tamilan Case Study" and "Dr V S Jithendra").
  - EVIDENCE: no YouTube id appears in any batch file.
  - `title_ta` is shown only when it differs from `title`. That is just 8 items, because the raw pull holds Tamil-locale titles only for the newest 40 videos per channel.

## 5. Rubric
- `rubric_blind.md` has the 12 drivers with 0 to 3 anchors, rewritten from 02_psychology_algorithm.md section 1.
- All view counts, hit or miss stories, NukeIt examples and channel numbers are removed. Every example is made up, and I checked them against the 990 titles. I swapped out petrol and tea-shop examples because they matched NukeIt Shorts.
- D12 is reworded so it can be judged without a date.
- It defines pillar, route and vein, with a tie-break order for vein; the 6 flags; unclear; and note.
- It gives the exact CSV header and allowed values.
- It deliberately contains no weights, gates or penalties.

## 6. What step 3 must know
1. **Hide the outcomes from labellers.** Labellers must not read research reports 01 or 02, or any data file. Those reports name NukeIt titles that are in the sample, along with their outcomes.
2. **Channel spread varies 5-fold** (lr SD 0.29 to 1.51). A fixed ln 2 threshold means calm channels almost never produce outliers. Consider a residual SD per channel or per group, and use a NukeIt-like spread (SD about 1.29 long, 1.19 Shorts) when quoting P(2x) and P(0.5x).
3. **Use `weight` for population rates.** The sample over-represents small channels. Report both weighted and unweighted results.
4. **Evaluate on both splits**, split_time and leave-channel-out (fold_channel). NukeIt has only 15 long rows, 2 of them under 30 days old. Treat NukeIt checks as a sanity check, not a fit.
5. **Combine the three anchor labels.** Average the 3 labellers per anchor, and measure agreement per driver with ICC or weighted kappa.
6. **The Shorts lr is a different scale.** It uses a separate baseline and has a higher flop rate. Do not pool it with long-form lr without a format term.
7. **Many competitor `title` values are English-locale versions** (creator or YouTube translations) of Tamil originals. Treat label noise from this as INFERENCE-level uncertainty.
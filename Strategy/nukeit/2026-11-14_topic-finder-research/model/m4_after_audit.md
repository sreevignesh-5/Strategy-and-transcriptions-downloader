# Step 3 back-test report: topic prediction model v1.1 (after the audit)

All files are in `<work folder>/model/` (the build's work folder, not kept; copies of the code and data are in `kit/` next to this report). Every number below comes from `backtest_results.json` or `weights_v1.json`, both written by `train.py`. I ran it twice, and all 6 output files came out byte-identical (EVIDENCE, sha256).

## 1. Bottom line

- **EVIDENCE:** Judging the topic idea predicts very little.
  - Every out-of-sample R squared falls between -0.10 and +0.01. The lowest is G on the newest business videos. The highest is S2 on general channels (+0.012).
- **The shipped model has changed.** v1.1 ships S2, a learned ridge that is pulled toward the prior. The pre-set stage 1 rule picked it. P (the prior rubric) is now the challenger.
  - The v1.0 override to P was dropped. 3 measures in 2 clean held-out tests significantly favour S2 (section 6).
- **EVIDENCE, S2 on channels it never saw (leave-channel-out, LCO):**
  - Pairs: 0.528 (0.50 to 0.56) on all channels and 0.526 on business channels.
  - Within-channel 2x AUC: 0.589 (0.53 to 0.65).
  - On newer videos of unseen channels (the new LCO-time test): pairs 0.550 (0.46 to 0.65) and within-channel 2x AUC 0.653 (0.44 to 0.82).
- **EVIDENCE, no upside call.** S2's own-channel top fifth reached 27.8% 2x hits against 21.4% for the rest. That is a lift of 1.23 (0.87 to 1.59), which does not beat chance, so the model never says "likely hit".
- **EVIDENCE, a weak low-ceiling signal.**
  - Within channels, ideas in the bottom fifth became 2x hits less often: lift 0.69 (0.29 to 0.99) in LCO business. The lift stayed below 1 on newer videos (0.58 and 0.67).
  - So P(2x) is 15.7% for a bottom-fifth idea and 24.4% for every other idea.
  - The calibration gain over the base rate is not significant. The Brier difference is -0.0007 (-0.0032 to +0.0028).
- **EVIDENCE, no flop signal.** P(flop) is 19.2% for every idea.
- **EVIDENCE, the main risk is on our own videos.**
  - S2 ranks our 15 long videos backwards: Spearman -0.36 (-0.76 to 0.20). With gates applied it gives +0.17.
  - Its 5 bottom-fifth calls include 3 of our 6 hits: GTA 6, Credit cards and Who Runs India.
  - All 5 of those calls fail a gate, so the skill marks them Low anyway.
  - P scores +0.41 on these videos, but P's weights were tuned on them.
- **Shorts:** base rates only.

## 2. Labels (step 1)

- **Coverage and agreement are unchanged (EVIDENCE).**
  - 990 items are labelled. The 45 anchors have 3 labels each.
  - Per-driver ICC runs from 0.72 (D12) to 0.97 (D3). The prior total has ICC 0.94 for one labeller.
  - Fleiss kappa: pillar 0.96, vein 0.93, route 0.77, unclear 0.57.
- **Batch effects, new in v1.1 (EVIDENCE, labels only):**
  - Each labeller's offset is now the precision-weighted mean of two estimates:
    - the anchors (paired);
    - the non-anchor batch means. Those batches were dealt stratified by source, lr quintile and channel, so each is a balanced sample about 7 times larger.
  - A driver is corrected if the Friedman test (anchors) or the Kruskal test (non-anchors) gives p below 0.05.
  - Corrected drivers: D1, D5, D6, D7, D8, D9, D10.
  - D1 is now corrected. Friedman p was 0.50, but Kruskal p is 0.005. Its offsets are +0.034, +0.025 and -0.059.
  - The largest offset is D6: labeller 2 +0.134, labeller 1 -0.129.
- **INFERENCE:** the labellers are probably similar models, so this shows the rubric is reliable, not that it is valid. D12 carries little information: it is a 2 in 78 to 85% of labels (audit a3).

## 3. Methods

- **Features (38):** D1 to D12, 6 flags and unclear; pillar, route and 9 veins; 3 gate flags. This is the same as v1.0.
- **Models:** B0, B1 (keywords), B1lab, P, Pgate, L, S, S2, and G (a ceiling check only). Unchanged.
- **Three honest tests.** NukeIt never enters training, no feature uses views, and every hyperparameter is chosen by inner grouped CV inside the training rows.
  - LCO: 28 folds over 845 items.
  - Time split: train on the older 80% (672 items), test on the newest 173.
  - **LCO-time (new):** each fold trains on the other 27 channels' older videos and scores the held-out channel's newest videos. This matches real use: a channel the model never saw, and its future topics.
- **Within-channel tail checks (new), for P, S2 and L:**
  - "centred" score: the score minus the channel's typical score;
  - each channel's own top fifth;
  - a channel fixed-effects logistic slope.
- **Bootstrap draws (by channel):**
  - 2,000 for LCO all and business, time split all and LCO-time all;
  - 500 for LCO general;
  - 1,000 for time split business and LCO-time business;
  - 500 for the fixed-effects slope; 4,000 for the Brier differences.

## 4. Comparison (weighted, 95% intervals)

**LCO, 845 items, 28 channels. Base rates: 2x 19.4%, flop 15.8%.**

| Model | Spearman | Pairs | Clear pairs | 2x AUC within channel | Flop AUC within channel | R squared |
|---|---|---|---|---|---|---|
| B1 keywords | 0.003 (-0.07 to 0.08) | 0.507 | 0.500 | 0.489 (0.41 to 0.57) | 0.463 | -0.002 |
| P | 0.064 (-0.01 to 0.13) | 0.520 (0.49 to 0.55) | 0.534 | 0.574 (0.51 to 0.63) | 0.509 | 0.000 |
| L | 0.070 (-0.01 to 0.15) | 0.530 (0.50 to 0.56) | 0.552 | 0.591 (0.54 to 0.65) | 0.552 | -0.005 |
| **S2 (shipped)** | 0.075 (-0.00 to 0.16) | 0.528 (0.50 to 0.56) | 0.550 | 0.589 (0.53 to 0.65) | 0.552 (0.48 to 0.62) | -0.004 |
| G ceiling | 0.069 | 0.534 | 0.549 | 0.555 | 0.568 | -0.024 |

**Newest 173 items. Base 2x rate 20.9%.**

| Model | Time split: pairs | Time split: 2x AUC within | LCO-time: Spearman | LCO-time: pairs | LCO-time: 2x AUC within |
|---|---|---|---|---|---|
| P | 0.462 (0.40 to 0.54) | 0.464 (0.32 to 0.62) | -0.034 | 0.462 | 0.464 |
| L | 0.551 | 0.670 | 0.151 | 0.578 (0.48 to 0.68) | 0.665 |
| S2 | 0.533 (0.43 to 0.64) | 0.675 (0.46 to 0.84) | 0.141 (-0.06 to 0.33) | 0.550 (0.46 to 0.65) | 0.653 (0.44 to 0.82) |

**Business channels (EVIDENCE):**
- LCO (417 items, 14 channels): S2 pairs 0.526 (0.50 to 0.55), P 0.505. Within-channel 2x AUC: S2 0.580, P 0.548 (0.48 to 0.60).
- LCO-time (93 items): S2 pairs 0.581 (0.39 to 0.72), P 0.452.

**Paired differences, S2 minus P (EVIDENCE):**

| Test | Spearman | Pairs | 2x AUC within channel |
|---|---|---|---|
| LCO | +0.01 (-0.07 to 0.08) | +0.01 (-0.03 to 0.04) | +0.02 (-0.04 to 0.06) |
| Time split | +0.13 (-0.07 to 0.30) | +0.07 (-0.02 to 0.17) | **+0.20 (0.08 to 0.32)** |
| LCO-time | +0.17 (-0.04 to 0.36) | **+0.09 (0.01 to 0.18)** | **+0.18 (0.07 to 0.29)** |

- L minus P, pairs: +0.09 (0.02 to 0.17) on the time split and +0.11 (0.02 to 0.22) on LCO-time.
- **Keyword baseline on all 7,962 rows:** LCO R squared -0.08%, time-split +0.05%.
- **S2's largest terms (EVIDENCE):**
  - Up: cinema vein +0.22, local-business vein +0.08, D5 +0.095 per point, D12 +0.046.
  - Down: tech vein -0.23, unclear -0.084, news peg -0.073, politics vein -0.063, X vs Y vein -0.056, money-systems vein -0.047.
- **Sensitivity:**
  - An unweighted fit of S gives 0.070.
  - S2 trained on business channels only: LCO business Spearman 0.013, but NukeIt +0.38.
  - INFERENCE: S2's miss on NukeIt comes from effects learned on general channels.

## 5. Probabilities, calibration, tails

**Within-channel tails, centred, business channels (EVIDENCE):**

| | LCO top fifth: 2x rate, lift | Own top fifth vs rest | Bottom fifth 2x lift | Newer videos, top-fifth lift (time / LCO-time) |
|---|---|---|---|---|
| P | 34.3%, 1.51 (1.12 to 1.75) | 33.3% vs 19.9%, 1.47 (1.18 to 1.74) | 1.04 (0.68 to 1.48) | 1.25 (0.75 to 2.30) / same |
| S2 | 29.4%, 1.30 (0.71 to 1.69) | 27.8% vs 21.4%, 1.23 (0.87 to 1.59) | **0.69 (0.29 to 0.99)** | 1.98 / 1.83 |

- P's pooled lift is 1.96, so between-channel differences inflated v1.0's 1.97.
- Channel fixed-effects slope per SD, business: P 0.18 (-0.02 to 0.34) and S2 0.21 (-0.03 to 0.69). Both intervals include 0.

**Rule:**
- Medium needs a tail whose LCO business interval clears 1 and that does not reverse in the time split or in LCO-time.
- For S2, the upper tail fails this rule. The low-ceiling tail passes, only just. The flop tail fails.

**P(2x):**
- The business base rate, except in the bottom fifth: 15.7% there (n 83) and 24.4% elsewhere (n 334). It is capped at 12.3% when the safety gate fails.
- Cross-fitted Brier: 0.1771 against a base of 0.1778 (difference -0.0007, -0.0032 to +0.0028; worse than the base in 31% of draws). Not significant.
- The 5-bin within-channel table scored 0.1779, worse than the base rate, so it is report only.
- Forward check: a table built on older business videos and applied to the newest 93. Brier 0.220 against 0.227. Its 26 top-bin calls had 51% hits against 26% for the others.

**P(flop):** 19.2% for every idea.

**Range:** taken from the 5-bin centred business table.
- The 10th percentile runs from 0.30x to 0.39x and the 90th from 2.8x to 5.2x by bin. The middle is 0.98x to 1.09x.
- Residual SD: 0.99 on business channels and 1.29 on NukeIt. So NukeIt ranges are widened by a factor of 1.30.

## 6. Chosen model and why

- **Stage 1 (set before results).** Best mean of LCO and time-split Spearman, preferring P within 0.01: L 0.095, S2 0.086, S 0.084, P 0.015. This picks **S2**.
- **Stage 2 guard (post hoc, kept but tightened as the audit asked).** Ship P only if all three hold:
  - (i) NukeIt is ranked worse than by P. This holds: -0.78 (-1.20 to -0.11).
  - (ii) The LCO Spearman difference includes 0. This holds.
  - (iii) No clean test significantly favours the pick. This fails: 3 measures in 2 clean tests favour S2 (section 4).
- The guard did not fire. **Shipped: S2. Challenger: P.**
- INFERENCE: LCO-time shows that S2's advantage on newer videos is not just learning the test channels' own past.
- Counterweight: on NukeIt, P scores +0.41 and S2 -0.36. P was tuned on those videos, and S2's own interval includes 0, so they do not settle it. NukeIt's logged predictions should (05 section 4.6). `predict()` now returns the challenger's numbers for the log.
- **Formula:**
  - pred_lr = intercept + coefficients x features;
  - centred = pred_lr minus NukeIt's typical topic (0.192);
  - the multiple, range, P(2x) and confidence come from the centred value.
- **Confidence:**
  - Low if the idea is unclear or fails the safety or fit gate.
  - Medium only for a bottom-fifth idea that passes both gates.
  - High is unreachable now. It would need a top-tail Medium plus demand proof and a not-SATURATED verdict. The model never says certain.
- **Ranking:** rank_score drops gate failures to the bottom.

## 7. NukeIt check (n = 15, never trained on)

- **Baseline:** 14,906 views, the skill default and the target's own definition.
- **Actual results:** 6 hits (40%) and 2 flops (13%). The shipped mean P(2x) was 20.5% and P(flop) 19.2%.
- **80% range:** held 10 of 15 videos before widening and 11 of 15 after.

| Score | Spearman | Note |
|---|---|---|
| S2, shipped | -0.36 (-0.76 to 0.20) | 2x AUC 0.22 |
| S2 with gates | +0.17 (-0.47 to 0.72) | |
| P, challenger | +0.41 (-0.22 to 0.76), p 0.065 | tuned on these videos |
| L / G / B1 | -0.41 / +0.06 / -0.09 | |

- **Top-fifth calls:** 4 (Brands quiz, Chocolate, Jana Nayagan, Shrinkflation), with 0 hits. The other 11 had 6 hits.
- **Bottom-fifth calls:** 5 (Who Runs India, NEET, Gold, Credit cards, GTA 6), with 3 hits. The other 10 had 3 hits.
- **Gates:** 4 videos pass both gates (Pepsi, Banks, IPL, IRCTC), and 3 of them were hits. The 11 that fail had 3 hits.
- **Confidence:** all 15 come out Low.
- **05 anchors:**
  - With gates applied, IPL and Pepsi rank above NEET, RTE and Jana Nayagan. This passes for S2 and for P. Without gates, S2 fails it.
  - NEET fails G2.
  - Who Runs India fails for both models (section 9).
- **Hindsight check, unchanged:** agent 2's after-the-fact scores gave 0.98 on 9 videos, but blind labels give 0.40.
- **Shorts (n = 130):**
  - The Shorts prior scores 0.075 (-0.11 to 0.26). S2 scores 0.17 (0.00 to 0.33), but it is not better than the prior.
  - Refits score -0.12 and -0.09.
  - Shipped: P(2x) 24.6%, P(flop) 29.2%, multiples 0.32x / 0.92x / 6.9x.
  - Default usual: 45,419 views (the 15 newest standalone Shorts aged 14 days or more).

## 8. For the user (plain words)

- **Picking the better of two ideas:** on business channels like ours, it picked the right one 53 times in 100. A coin gets 50. On newer videos it got 55 in 100.
- **Big hits:** in a channel's own top fifth, 28 in 100 ideas became big hits, against 21 in 100 for the rest. That gap could be luck, so it never says "likely hit".
- **Low ceiling:** in a channel's bottom fifth, 16 in 100 became big hits, against 24 for the rest. On our own videos it went the other way: 3 of the 5 ideas it put lowest (GTA 6, Credit cards, Who Runs India) became big hits.
- **Our 15 videos:** it ranked them mostly backwards. With the safety and fit checks on, IPL and Pepsi come out on top.
- **Flops:** it cannot spot them. Every idea gets about 19 in 100.
- **Shorts:** nothing worked, so it shows our usual Shorts odds.
- **What it cannot know:** the thumbnail, the title wording, timing and luck, how well the host tells the story, and how YouTube's first test viewers react. These decide most of the result.

## 9. Honest limits

- The P(2x) tail table was added after the first v1.1 run, so that P(2x) agrees with the confidence label. It is post hoc. Its gain is not significant.
- **Python 3.11 not checked:** --selfcheck has not run on a real 3.11 interpreter. Only 3.14 is installed, and installing 3.11 needs a download the user must approve.
- **Small samples:** business results rest on 417 items from 14 channels, the newest-video tests on 93 business items, and the NukeIt checks on 15 videos (2 under 30 days old).
- **Who Runs India:** a 7x hit that fails the fit gate (D2 = 1, D4 = 1). INFERENCE: under 02's gates the finder would never pick it, so it is recorded as a known miss.
- **Labels:** they come from titles. Training drivers are fractional, but run-time scores are integers. If all 12 drivers shift by 0.15, pred lr moves by 0.034, against a gap of 0.066 between the business median and the 80th percentile.
- **Tips penalty:** it came from 02 section 1.14, which used the same 7,962 videos. INFERENCE: this does not inflate P, because tips items had a 29.5% 2x rate against 18%.
- The Shorts era collapse is not modelled.

## 10. Files

All under `<work folder>/model/` (copies in `kit/` next to this report):

- `train.py` (v1.1): runs in about 110 seconds.
- `weights_v1.json`: version v1.1, 28 top-level blocks, each with a provenance line. New or changed blocks:
  - score_to_multiple, nukeit_range, veins, timing, saturation;
  - scorer_calibration, anchor_tests, runtime;
  - long.centre, long.tail_tables, long.calibration_table_within_business.
- `tf_model_proto.py`: imports json, math and sys only.
  - `--selfcheck` PASSED: 20 rows, largest difference 3.1e-15. The anchors pass, NEET fails G2, and 8 of 8 bad calls are refused.
  - It also matches train.py on all 860 rows (`code/check_v11.py`).
- `backtest_results.json`: no run time is stored, so reruns are byte-identical.
- `data/`: `labels_merged.csv`, `oof_predictions.csv`, `nukeit_predictions.csv`, and the new `anchor_calibration.csv` (45 anchors with consensus scores).
- `code/`:
  - `check_v11.py` and `report_numbers_v11.py`: the v1.1 checks and the numbers quoted here.
  - `explore_within.py` and `explore_lco_time.py`: exploratory, report only.
  - v1.0 backups: `train_v1_0_backup.py`, `weights_v1_0_backup.json`, `tf_model_proto_v1_0_backup.py`, `backtest_results_v1_0_backup.json`.
  - `train_run.log`.

# Audit fixes

1. **High: the upside lift was inflated. Fixed.**
   - train.py now writes `within_channel_tails`: centred, own top fifth, pooled, fixed-effects slope, and the time-split and LCO-time results.
   - The pooled 1.97 claim is gone. For P, the within-channel lift is 1.47 (1.18 to 1.74).
   - The audit's "0.96 on the newest videos" is a pooled number from the v1.0 labels. Centred by each channel's older videos it is 1.25 (0.75 to 2.30). So it is not a reversal, but it is not a significant lift either.
   - P(2x) is rebuilt within channels, the non-significant Brier gain is stated, and the Medium rule follows the audit.
   - With S2 shipped, the upper tail fails the rule, so there are no hit calls.
2. **High: "cannot separate them" was false. Fixed with option (a).**
   - The sentence is gone, and the guard now has condition (iii). S2 ships as stage 1 picked it, and P is the challenger.
   - The new LCO-time test supports the audit: S2 beats P on pairs and on within-channel 2x AUC.
3. **Medium: plain-words claims. Fixed.** Section 8 now uses the shipped model's numbers. The R squared range is corrected to -0.10 to +0.01.
4. **Medium: default usual views. Fixed.**
   - The default is 14,906 views (the 20 nearest uploads). The 90-day figure (42,960; n 4; ages 11 to 47 days) is shown alongside it.
   - The NukeIt check now uses the same baseline. Ranges are widened by 1.30, and coverage is printed: 10 of 15 before, 11 of 15 after.
5. **Medium: gates were ignored. Fixed.**
   - A safety or fit gate failure now gives Low. Safety failures cap P(2x) at 12.3%, and gate failures rank last.
   - The anchor test is now in selfcheck.
   - Who Runs India is recorded as a known miss, and the anchor list is revised. INFERENCE: it fails 02's own fit gate.
6. **Medium: weights blocks. Fixed.**
   - Added score_to_multiple, veins (used = false, with reason), timing (copied from agent 3's CSVs), saturation and runtime.
   - Every top-level block has a provenance line, enforced by an assert.
   - Bands are marked unused, and the Shorts baseline change is recorded. os is removed; sys stays, because 05's UTF-8 stdout rule needs it.
7. **Low: labels. Fixed.**
   - Offsets now come from both sources, and D1 is corrected (offsets +0.034 / +0.025 / -0.059).
   - Added the anchor file and a `scorer_offsets` input, and the sensitivity is recorded.
8. **Low: proto input checks. Partly fixed.**
   - fmt, usual and offsets are now checked, with clear ValueError messages.
   - It has not run on a real 3.11 interpreter (see limits).
9. **Low: wording. Fixed.** Byte-identity is now true for all outputs. Bootstrap draw counts are stated, the range is given per bin, and the tips penalty source is noted.
10. **Extra fix, not in the audit:** the "why" lines no longer list gate flags. S2's gate terms read backwards ("passing the fit gate held it down").
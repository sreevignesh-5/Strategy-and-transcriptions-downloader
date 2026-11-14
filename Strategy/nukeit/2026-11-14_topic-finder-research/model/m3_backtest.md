# Step 3 back-test report: topic prediction model v1

All files are in `<work folder>/model/` (the build's work folder, not kept; copies of the code and data are in `kit/` next to this report). Every number below comes from `backtest_results.json`, written by `train.py`. The script is seeded, and a rerun gave byte-identical outputs.

## 1. Bottom line

- **EVIDENCE:** Judging the topic idea predicts very little.
  - Out of sample, no model explains any variance in views: every R squared is between -0.03 and +0.01.
  - Given two videos from the same channel, the best model picks the better one 52 to 53 times in 100. A coin gets 50.
- **EVIDENCE:** The one real signal is upside.
  - On business channels, ideas in the prior score's top fifth became 2x hits 44.8% of the time, against a 22.7% base rate.
  - The lift is 1.97, with a 95% interval of 1.24 to 2.21 (cluster bootstrap over 14 channels).
- **EVIDENCE:** No model can spot flops. Within-channel flop AUC is 0.49 to 0.55, and every interval includes 0.5.
- **Shipped model:** the unfitted prior rubric score (P) from 02 section 1.0, with a fitted scale and a business-channel probability table.
  - This **overrides my first selection rule**, which picked the learned model S2. The reason is in section 6. The override was added after I saw results.
- **Shorts:** no score predicted NukeIt Shorts, so the Shorts output is just our usual Shorts odds.

## 2. Labels (step 1)

- **Coverage (EVIDENCE):**
  - All 990 items are labelled: 3 x 360 rows.
  - The 45 anchors have 3 labels each, and every other item has 1.
  - Every non-anchor sits in the batch the key assigns it to. All values were valid.
- **Agreement on the 45 anchors (EVIDENCE):**
  - Per-driver ICC(2,1) runs from 0.72 (D12, staying power) to 0.97 (D3, money at stake).
  - The total prior score has ICC 0.94 for one labeller and 0.98 for the mean of 3. Mean pairwise Spearman is 0.93.
  - Fleiss kappa for the tags: pillar 0.96, vein 0.93, route 0.77, unclear 0.57.
  - INFERENCE: the labellers were probably similar models, so this shows the rubric is reliable, not that it is valid.
- **Batch effects (EVIDENCE):**
  - A Friedman test on the anchors found labeller offsets for D5 to D10 (p from 0.002 to 0.035).
  - The largest offsets: labeller 1 scores D6 0.15 lower, labeller 2 scores D6 0.14 higher, and labeller 3 scores D5 0.12 and D9 0.10 higher.
  - The non-anchor batch means move the same way. Labeller means on the anchors' total score were 34.3, 36.3 and 36.4.
  - I subtracted each labeller's offset for those 6 drivers, then averaged the anchors. Anchor one-hot tags were also averaged, as fractions.

## 3. Methods

**Features (38).**
- D1 to D12, the 6 flags and unclear.
- Pillar P1 to P4, route R1 to R3, and 9 vein dummies. Veins with fewer than 25 labelled items were merged into "other": fmcg_food_retail 18, sports 3, autos 1. This rule used label counts only.
- 3 gate flags:
  - fit: D2 < 2 or D4 < 2;
  - safety: forecast, or a policy debate with D4 <= 1;
  - format: D4 <= 1 or fits in 60 seconds.

**Prior P.** Score = sum(weight x D)/3, minus 5 for a tips list, using the long-form weights. It is never fitted. Only a scale (lr = a + b x score, with b >= 0) is fitted inside each training fold, to get R squared.

**Models.**

| Code | Model |
|---|---|
| B0 | Predict lr = 0 (the channel's usual) |
| B1 | Ridge on the 15 keyword drivers, trained on all population rows in the training channels |
| B1lab | B1 trained on the labelled rows only |
| P, Pgate | The prior; Pgate also ranks gate failures last |
| L | Weighted ridge for lr, plus L2 logistic models for 2x and flop |
| S | Learned and prior coefficients blended, with the blend chosen by CV |
| S2 | Ridge whose penalty pulls the coefficients toward the scaled prior, with the pull chosen by CV (the retrain design in 05 section 4.6) |
| G | Gradient boosting, depth 3, as a ceiling check only |

**Honest testing.**
- Leave-channel-out (LCO): 28 folds on the 845 competitor items.
- Time split: train on the older 80% (672 items), test on the newest 20% (173 items).
- Every hyperparameter was chosen by a 5-fold inner CV grouped by channel, inside the outer training rows only.
- Population sampling weights were used for fitting and for every rate.
- Metrics are weighted, with unweighted ones also stored.
- Intervals come from a 2,000-draw bootstrap over channels.
- "Pairs" means: within the same channel, how often the model orders two videos correctly. "Clear pairs" are those where one video got at least 2x the other.
- **Leakage:** NukeIt rows never enter training, no feature uses views, and anchors stay inside their own channel's fold.

## 4. Comparison (weighted, 95% intervals)

**Leave-channel-out, 845 items, 28 channels.** Base rates: 2x 19.4%, flop 15.8%.

| Model | Spearman | Pairs | Clear pairs | 2x AUC (within channel) | Flop AUC (within channel) | R squared |
|---|---|---|---|---|---|---|
| B0 | n/a | 0.500 | 0.500 | 0.500 | 0.500 | -0.005 |
| B1 keywords | 0.003 (-0.07 to 0.08) | 0.507 | 0.500 | 0.489 (0.41 to 0.57) | 0.463 | -0.002 |
| B1lab | -0.080 | 0.483 | 0.467 | 0.473 | 0.480 | -0.001 |
| **P prior** | 0.064 (-0.01 to 0.13) | 0.517 (0.48 to 0.55) | 0.533 | 0.574 (0.51 to 0.63) | 0.506 (0.44 to 0.56) | 0.000 (-0.01 to 0.01) |
| Pgate | 0.064 | 0.517 | 0.533 | 0.576 | 0.507 | -0.003 |
| L | 0.070 (-0.01 to 0.15) | 0.530 (0.50 to 0.56) | 0.550 | 0.589 (0.53 to 0.64) | 0.552 (0.49 to 0.61) | -0.005 |
| S | 0.065 | 0.527 | 0.546 | 0.587 | 0.549 | -0.001 |
| S2 | 0.076 (-0.00 to 0.16) | 0.527 (0.50 to 0.56) | 0.549 | 0.587 (0.52 to 0.65) | 0.551 (0.48 to 0.61) | -0.004 |
| G ceiling | 0.065 (0.00 to 0.13) | 0.529 | 0.544 | 0.546 | 0.566 | -0.025 |

**Time split, 173 newest items.** Base rate: 2x 20.9%.

| Model | Spearman | Pairs | 2x AUC (within channel) | R squared |
|---|---|---|---|---|
| B1 | 0.106 | 0.452 | 0.402 | 0.001 |
| **P** | -0.033 (-0.19 to 0.14) | 0.456 (0.39 to 0.53) | 0.458 (0.31 to 0.61) | -0.014 |
| L | 0.117 (-0.09 to 0.32) | 0.552 | 0.675 (0.49 to 0.83) | -0.010 |
| S2 | 0.096 (-0.11 to 0.30) | 0.538 (0.44 to 0.64) | 0.687 (0.50 to 0.84) | -0.015 |
| G | 0.115 | 0.543 | 0.591 | -0.070 |

**Business channels only, LCO (417 items).**
- Spearman: P 0.031 (-0.04 to 0.08), S2 0.072 (-0.04 to 0.15), B1 -0.044.
- Pairs: P 0.500, S2 0.524.

**Paired differences (EVIDENCE):**
- S2 minus P, LCO Spearman: +0.013 (-0.07 to 0.08). Pairs: +0.010 (-0.02 to 0.04). The competitor tests cannot separate them.
- L minus B1, pooled 2x AUC: +0.12 (0.04 to 0.20).

**Keyword baseline on the full population (EVIDENCE).** On all 7,962 rows, LCO R squared is -0.08% and time-split R squared is +0.05%. The 0.4% in-sample figure shrinks to about zero out of sample.

**What the learned model found (EVIDENCE: final ridge, alpha 1000).**
- Up: D5 mass passion (+0.087 per point), D12 (+0.043), cinema vein (+0.23).
- Down: tech_startups vein (-0.23), news peg (-0.07), unclear (-0.09), money_systems vein (-0.04).
- CV chose blend = 1.0, meaning no pull toward the prior, in 18 of 28 folds.

**Gate and penalty checks (EVIDENCE, weighted, descriptive).**
- Only 39 items (3.4%) pass the fit gate. Their 2x rate is 30%, against 19% for the rest.
- Safety-gate failures: 12% vs 20%.
- Tips lists (95 items): 29.5% vs 18%. INFERENCE: competitor data do not support the -5 tips penalty.

**Sensitivity checks (EVIDENCE).**
- Fitting S unweighted gives the same result (Spearman 0.070).
- Training S2 on business channels only is worse: LCO Spearman 0.013.
- A drivers-only S2 (`code/variant_drivers_only.py`, report only): LCO 0.055, time split 0.10, NukeIt -0.24.

## 5. Probabilities, calibration, tails

**Method chosen per target**, by Brier score on business channels, cross-fitted by channel (EVIDENCE):
- **P(2x):** the business table on predicted lr, Brier 0.1712. The business base rate scores 0.1778 and the logistic 0.1749.
- **P(flop):** nothing beat the base rate (logistic 0.1570 vs base 0.1571). The shipped P(flop) is the fixed business rate, **19.2%**.

**Calibration of P(2x), business channels, cross-fitted (EVIDENCE):**

| Bin | Predicted | Actual |
|---|---|---|
| 1 | 0.17 | 0.25 |
| 2 | 0.17 | 0.19 |
| 3 | 0.18 | 0.20 |
| 4 | 0.21 | 0.10 |
| 5 | 0.37 | 0.42 (0.29 to 0.54) |

It is flat except the top bin.

**Tails, business channels (EVIDENCE):**
- Top 20%: 44.8% became 2x hits (lift 1.97, interval 1.24 to 2.21).
- Top 10%: 38.5% (lift 1.70, interval 0.92 to 2.66).
- Bottom 20%: 27.3%, so there is no "low ceiling" signal.
- Across all channels, the top 20% is only 25.1% vs 19.4% (interval 0.88 to 1.71).

**Range.** The business table's weighted 10th to 90th percentile multiples run about 0.3x to 4.7x. The top bin is 0.27x to 7.2x. Out-of-fold residual SD is 0.93 overall and 0.99 on business channels.

## 6. Chosen model and why

**Stage 1 (rule set before results).** Take the best mean of the LCO and time-split Spearman, preferring P within 0.01. Scores: L 0.094, S2 0.086, S 0.084, P 0.015. This picked **S2**.

**Stage 2 (a guard I added after the first run; I am flagging it as post hoc).** The rule: if the stage 1 pick ranks NukeIt's 15 long videos significantly worse than P, while the competitor tests cannot tell the two apart, ship P.
- Both conditions held (EVIDENCE):
  - On NukeIt, S2 minus P Spearman is -0.84, with a paired-bootstrap interval of -1.23 to -0.19.
  - On competitors (LCO), the difference is +0.013 (-0.07 to 0.08).
- **Shipped: P.**
- INFERENCE: S2's biggest learned effects come from general channels and point against NukeIt's lane and record. It favours cinema (the Jana Nayagan forecast flopped) and penalises tech and money systems (GTA 6 and credit cards were hits).

**Honest counterweights:**
- Every competitor test leans, not significantly, toward the learned model.
- P's time-split pairs were 0.456.
- Agent 2 tuned the prior's weights on NukeIt's hits, and I used the NukeIt check in this choice. **The NukeIt check is therefore not independent evidence for P.**
- S2 is stored as a `challenger` block in weights_v1.json. NukeIt's logged predictions (05 section 4.6) should settle P versus S2.

**The shipped formula:**
- lr = -0.0816 + 0.00495 x prior score. A score of 40 gives 1.12x, 50 gives 1.18x, 60 gives 1.24x.
- P(2x) is about 17% up to a score of about 40, then rises to 44% at a score of about 52 or more.

**Confidence rule (in weights_v1.json and tf_model_proto.py):**
- **Medium:** unclear = 0, and the predicted lr is at or above the business 80th percentile (a prior score of about 45.6 or more). That tail beat chance.
- **Low:** everything else. Neither the low-ceiling tail nor the flop tail beat chance.
- **High:** only at or above the 90th percentile (a score of about 50 or more), and only if the caller also confirms demand proof (a 3x outlier on the same object in the last 12 months) and a saturation verdict other than SATURATED. The model alone never gives High, and it never says certain.

## 7. NukeIt check

**Long videos, n = 15, trained without them (EVIDENCE; small n):**

| Model | Spearman (95% interval) | Note |
|---|---|---|
| P, shipped | 0.42 (-0.19 to 0.77) | one-sided permutation p 0.064 |
| P, excluding the 2 videos under 30 days (n = 13) | 0.49 (-0.18 to 0.81) | p 0.050 |
| S2 | -0.42 (-0.78 to 0.12) | |
| L | -0.41 | |
| B1 keywords | -0.09 | |
| G | -0.09 | |

- P's 2x AUC is 0.67.
- Mean predicted P(2x) was 33%; actual 2x share was 40% (6 of 15).
- Predicted flop share 19%; actual 13% (2 of 15).
- Big-hit calls (P(2x) of 0.40 or more): 3 of 7 came true (Pepsi, IPL, IRCTC), against 3 of the other 8.
- Residual SD 1.26.
- **Hindsight test:** on the 9 videos agent 2 scored knowing the outcomes, its post hoc scores gave 0.98. Blind labels with the same weights give 0.40 (-0.40 to 0.84), and the blind and post hoc scores correlate only 0.42. EVIDENCE that the 0.98 was mostly hindsight.

**Shorts, n = 130 (EVIDENCE):**
- The Shorts prior weights: 0.07 (-0.11 to 0.25); 2x AUC 0.52.
- The long prior: 0.05.
- The S2 challenger: 0.17 (0.00 to 0.33), p 0.027, but not better than the Shorts prior (difference interval includes 0).
- A refit on Shorts, with blocked time CV: -0.14 and -0.11.
- Shipped for Shorts: base rates only. P(2x) 24.6%, P(flop) 29.2%, multiples 0.32x / 0.92x / 6.9x.

**Channel medians, recomputed (EVIDENCE):**

| Median | Views | Videos used |
|---|---|---|
| Long, all time | 14,906 | 15 |
| Long, recent (last 90 days) | 42,960 | 4: GTA 6, Banks, Credit cards, IRCTC |
| Shorts, newest 13, promos included | 11,252 | 13 |
| Shorts, newest 13 standalone | 35,266 | 13 |
| Standalone Shorts pool | 78,664 | 130 |

The defaults are the long recent median and the standalone recent median. INFERENCE: the target is "vs neighbouring uploads", and a new upload's neighbours are the recent ones.

## 8. For the user (plain words)

- **Picking the better of two topics:** give the model two ideas from the same channel, and it picks the one that really did better about 52 times out of 100. A coin flip gets 50. It is only a tiny bit better than guessing.
- **"Big hit" calls:** on business channels, about 4 or 5 of every 10 ideas it rated in the top fifth got twice the usual views. For other ideas it was about 2 in 10. So its hit calls are wrong more often than right, but they come true about twice as often as normal. On our own 15 videos, 3 of its 7 hit calls came true.
- **Flops:** it cannot spot them. Every idea gets the same flop chance, about 2 in 10.
- **Shorts:** nothing worked, so it just shows our usual Shorts chances.
- **What it cannot know:** the thumbnail, how well the title is written, timing and luck (what else is trending that week), how well the host tells the story, and how YouTube's first test viewers react. These decide most of the result.

## 9. Honest limits

- The blind labels come from titles. Many competitor titles are English versions of Tamil originals (INFERENCE: this adds noise).
- The 45 anchors measure agreement between similar labellers, not whether the labels are true.
- Most numbers rest on 845 items. Business-only results rest on 417 items from 14 channels; the time split on 173.
- The stage 2 override is post hoc. P's weights were tuned on NukeIt, and the NukeIt sample is only 15 videos, 2 of them under 30 days old.
- NukeIt's lr uses its all-time median; competitor lr uses a local median.
- The business top-bin P(2x) of 44% comes from a single bin of 100 items.
- The Shorts era collapse is not modelled.
- Retrain once NukeIt's logged predictions accrue.

## 10. Files

- `kit/train.py`: the full pipeline. It reruns in about 90 seconds.
- `kit/weights_v1.json`: features in order, coefficients, prior components, pull lambda (1000) and blend (1.0), standardisation, reference means, residual SDs, all and business calibration tables, probability methods, Shorts block, challenger, channel medians, confidence rule, 20 self-check rows and provenance per block.
- `kit/tf_model_proto.py`: imports only json, math, sys and os, and is checked for Python 3.11 syntax.
  - `--selfcheck` **passed: 20 rows, largest difference 2.7e-15.**
  - `predict()` returns lr, multiple, range, views, P(2x), P(flop), the top 3 up and top 2 down pushes, and confidence with its reason.
- `kit/backtest_results.json`: every metric, interval, hyperparameter, sensitivity check and selection detail.
- In `.../model/data/`:
  - `labels_merged.csv`: corrected and averaged labels joined to outcomes.
  - `oof_predictions.csv`: per-item out-of-fold predictions.
  - `nukeit_predictions.csv`: the NukeIt rows with their scores and predictions.
- In `.../model/code/`:
  - `explore_labels.py` and `variant_drivers_only.py`: exploratory, report only.
  - `train_run.log`: the last run's log.
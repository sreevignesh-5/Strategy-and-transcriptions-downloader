Step 1 of 6 is done. The full report is saved at <work folder>/model/reports/m5_v12.md and its text is below. I ran no git commands, and nothing in the repo clone was changed (git status is empty). I also did not write any memory notes, history entries or chat copies. A retry log is at model/code/v12_progress.txt.

# Model step: topic prediction model v1.2 (after audit 2)

All files are in `<work folder>/model/`.

**Source and date of every number below.** `backtest_results.json` and `weights_v1.json`, written by `train.py` v1.2 on 14 Nov 2026. The videos were pulled on 11 Nov 2026 (competitors: `research/tamil_longform_all.csv`; NukeIt: `inputs/longform_exact_2026-11-11.csv` and `inputs/shorts_timeline_2026-11-11.csv`). `code/report_numbers_v12.py` prints every number quoted here.

**What changed from v1.1, in one line.** Every competitor result is byte-identical to v1.1. Only NukeIt's own check rows changed (the target fix), plus the shipped settings the audit asked for. I ran `train.py` twice and all 7 output files came out byte-identical (EVIDENCE, sha256 in `code/hashes_run1.txt`).

## 1. Bottom line

- **EVIDENCE: judging the topic idea predicts very little.** Every out-of-sample R squared falls between -0.10 and +0.01.
- **The shipped model is unchanged: S2 ships and P is the challenger** (lead choice a, no rule change).
  - The honest reason: on the newest 173 videos (one test set, scored twice, and the time split also fed the stage 1 rule), S2 beat P on 3 of 9 paired checks. On LCO (845 items) and on business channels alone, no difference is significant. S2 and P are close. S2 ships because the stage 1 rule picked it and P's NukeIt edge is in-sample (its weights were tuned on those videos).
- **EVIDENCE, S2 on channels it never saw (LCO):** pairs 0.528 (0.50 to 0.56), within-channel 2x AUC 0.589 (0.53 to 0.65). On newer videos of unseen channels (LCO-time): pairs 0.550 (0.46 to 0.65), within-channel 2x AUC 0.653 (0.44 to 0.82).
- **EVIDENCE, the shipped model makes no hit calls.** S2's centred top fifth on business channels: lift 1.30 (0.71 to 1.69). That interval includes 1, so it fails the upside rule.
- **EVIDENCE, the challenger's top fifth did pass.** The challenger P's top fifth did pass the upside rule: on business channels, 34 in 100 of its top ideas became big hits, against 23 in 100 overall. S2 ships anyway because the stage 1 rule, set before the first run, picked it, and we do not switch models after seeing results without a rule set first; so the shipped model makes no hit calls.
  - **JUDGMENT (lead decision 3, fixed today, 14 Nov 2026, before any NukeIt outcome is logged):** the skill sorts passing topics by P's score (the 02 rubric total, 0 to 100). S2 gives the likely-views range. Both go into the prediction log, so our own videos settle it at retrain time.
- **EVIDENCE, a weak low-ceiling signal, now shown as a note.** Ideas in S2's bottom fifth became 2x hits less often: lift 0.69 (0.29 to 0.99). In v1.2 these ideas get **Low with a "leans low" note**, not Medium (lead choice b).
- **EVIDENCE, no flop signal.** P(flop) is 19.2% for every idea.
- **EVIDENCE, our own videos.** S2 tends to rank our 15 long videos with the hits low: Spearman -0.36 (-0.76 to 0.20). With gates applied it gives +0.17 (-0.47 to 0.72).
  - The gates were written knowing how NEET and RTE did, so the gated NukeIt results are not a clean test. On competitor videos, ideas that pass the fit gate became big hits more often (30 vs 19 in 100), but that could be luck, and 97 in 100 competitor ideas fail it.
- **EVIDENCE, NukeIt target fixed.** Each NukeIt video is now compared with the median of our other 14 long videos (the video itself left out, as for competitors). Big hits stay at 6. Flops go from 2 to 3 (Jana Nayagan, 0.47x of its usual). The largest change in any video's score is 0.19.
- **Confidence in v1.2 (EVIDENCE from 6,000 random test calls):** every long idea comes out Low. The model alone never says Medium or High now.
- **Shorts:** base rates only, now from the 126 Shorts that are 14 days old or more.

## 2. Labels (step 1)

Unchanged from v1.1 (EVIDENCE: `anchor_agreement` and `batch_offsets_applied` are byte-identical).

- 990 items are labelled. The 45 anchors have 3 labels each.
- Per-driver ICC runs from 0.72 (D12) to 0.97 (D3). Fleiss kappa: pillar 0.96, vein 0.93, route 0.77, unclear 0.57.
- Corrected drivers: D1, D5, D6, D7, D8, D9, D10. The largest offset is D6: labeller 2 +0.134, labeller 1 -0.129.
- **The target fix did not touch the labels.** The blind batches, item ids and anchors were drawn on the old NukeIt values. `build_tables.py` keeps those old values as `lr_design` for the sampling step only. I checked: the 3 blind batch files are byte-identical to the v1.1 backups, and only the 15 NukeIt rows changed in `train_table.csv` and `blind_key.csv`.
- JUDGMENT: the labellers are probably similar models, so this shows the rubric is reliable, not that it is valid.

## 3. Methods

- **Features (38):** D1 to D12, 6 flags and unclear; pillar, route and 9 veins; 3 gate flags. Unchanged.
- **Models:** B0, B1 (keywords), B1lab, P, Pgate, L, S, S2, and G (a ceiling check only). Unchanged.
- **Three honest tests, unchanged:**
  - LCO: 28 folds, 845 items.
  - Time split: train on the older 672, test on the newest 173.
  - LCO-time: train on the other channels' older videos, score the held-out channel's newest videos.
- **Target (v1.2):** lr = ln(views / median views of the same channel's 20 nearest uploads, excluding the video itself; the edges fill from the other side). NukeIt now uses the same rule. With 15 long videos, that is the other 14 (median 14,616 or 18,026.5 views, depending on which side of the middle the video sits).
- **New checks in v1.2:**
  - the 9 paired checks counted in both directions, on all channels and on business channels alone;
  - the same upside rule applied to the challenger P;
  - range coverage cross-fitted by business channel, and the NukeIt widen factor estimated leave-one-out;
  - a competitor check of the gates with a channel bootstrap (2,000 draws);
  - a test that the retrain recipe reproduces the shipped tables (section 6).
- **Bootstrap draws (by channel):**
  - 2,000 for LCO all and business, time split all, LCO-time all, and the gate check;
  - 1,000 for time split business and LCO-time business;
  - 500 for LCO general and for the fixed-effects slope;
  - 4,000 for the Brier differences.

## 4. Comparison (weighted, 95% intervals)

All of this section is byte-identical to v1.1 except the new business paired differences and the full term list.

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

**Business channels:**
- LCO (417 items, 14 channels): S2 pairs 0.526 (0.50 to 0.55), P 0.505.
- LCO-time (93 items): S2 pairs 0.581 (0.39 to 0.72), P 0.452.

**Paired differences, S2 minus P (9 checks for all channels, 9 for business channels):**

| Test | Spearman | Pairs | 2x AUC within channel |
|---|---|---|---|
| LCO, all | +0.01 (-0.07 to 0.08) | +0.01 (-0.03 to 0.04) | +0.02 (-0.04 to 0.06) |
| Time split, all | +0.13 (-0.07 to 0.30) | +0.07 (-0.02 to 0.17) | **+0.20 (0.08 to 0.32)** |
| LCO-time, all | +0.17 (-0.04 to 0.36) | **+0.09 (0.01 to 0.18)** | **+0.18 (0.07 to 0.29)** |
| LCO, business | +0.04 (-0.03 to 0.10) | +0.02 (-0.003 to 0.05) | +0.03 (-0.03 to 0.08) |
| Time split, business | +0.19 (-0.01 to 0.40) | +0.13 (-0.03 to 0.31) | +0.17 (-0.02 to 0.35) |
| LCO-time, business | +0.20 (-0.01 to 0.42) | +0.11 (-0.02 to 0.28) | +0.13 (-0.03 to 0.27) |

- EVIDENCE: 3 of the 9 all-channel checks favour S2 (bold), all on the same newest 173 items. None favours P. None of the 9 business checks is significant either way.
- JUDGMENT: these are 9 correlated one-sided checks with no multiplicity adjustment, and the time split also fed the stage 1 rule. So they show S2 and P are close, not that S2 is better.

**Every shipped S2 term with absolute size 0.045 or more** (EVIDENCE, `coefficients_final.chosen`; lr per point or per yes):

| Up | Down |
|---|---|
| vein cinema and celebrity +0.225 | vein tech and startups -0.231 |
| D5 mass passion +0.095 per point | unclear -0.084 |
| vein local business earnings +0.080 | news peg -0.073 |
| gate_fit_fail +0.070 | vein politics and policy -0.063 |
| forecast +0.055 | vein X vs Y -0.056 |
| tips or warning list +0.049 | pillar P4 (trending news) -0.053 |
| pillar P2 (marketing psychology) +0.049 | fits in 60 seconds -0.050 |
| gate_format_short +0.047 | vein money systems -0.047 |
| D12 staying power +0.046 per point | |
| pity or sadness +0.045 | |

- JUDGMENT: four of these run against intuition. Failing the fit gate (+0.070), a forecast (+0.055), a tips list (+0.049) and the Short format gate (+0.047) all push the prediction up.
  - The forecast term contradicts the safety gate, and the tips term contradicts 02's penalty.
  - So the "why" lines never name these terms (section 6), and the gates act through rank, P(2x) and confidence instead.
- Sensitivity (unchanged): S2 trained on business channels only gives LCO business Spearman 0.013, but NukeIt +0.38. JUDGMENT: S2's miss on NukeIt comes from effects learned on general channels.

## 5. Probabilities, calibration, tails

**Within-channel tails, centred, business channels (EVIDENCE, unchanged from v1.1):**

| | LCO top fifth: 2x rate, lift | Own top fifth vs rest | Bottom fifth 2x lift | Newer videos, top-fifth lift (time / LCO-time) |
|---|---|---|---|---|
| P | 34.3%, 1.51 (1.12 to 1.75) | 33.3% vs 19.9%, 1.47 (1.18 to 1.74) | 1.04 (0.68 to 1.48) | 1.25 / 1.25 |
| S2 | 29.4%, 1.30 (0.71 to 1.69) | 27.8% vs 21.4%, 1.23 (0.87 to 1.59) | **0.69 (0.29 to 0.99)** | 1.98 / 1.83 |

- **The upside rule** needs the business LCO lift interval above 1, and the lift at least 1 in the time split and in LCO-time. **P passes, S2 fails.**
  - On the newest business videos, P's own top fifth had 67% big hits against 23% for the rest: lift 2.15 (1.19 to 3.01).
- The challenger P's top fifth did pass the upside rule: on business channels, 34 in 100 of its top ideas became big hits, against 23 in 100 overall. S2 ships anyway because the stage 1 rule picked it; so the shipped model makes no hit calls.
  - This is now written into `weights_v1.json`, with the numbers, as `confidence_rule.challenger_upper_tail_beat_chance = true` and `challenger.upper_tail_beat_chance = true`.
- The low-ceiling tail (S2) passes, only just: 0.69 (0.29 to 0.99), and 0.58 and 0.67 on newer videos. The flop tail fails.

**P(2x), shipped:**
- The business base rate, except in S2's bottom fifth: 15.7% there (n 83) and 24.4% elsewhere (n 334).
- **Safety-gate cap, changed in v1.2:** 18.7%, the 2x rate of safety-gate failures on business channels (n 35).
  - v1.1 used the all-channel rate, 12.3% (n 87). Every other P(2x) number is business-calibrated, so the cap now is too.
  - JUDGMENT: 35 items is a small base, so this number is rough.
- Cross-fitted Brier: 0.1771 against a base of 0.1778 (difference -0.0007, -0.0032 to +0.0028; worse than the base in 31% of draws). Not significant.
- Forward check (unchanged): on the newest 93 business videos, Brier 0.220 against 0.227. Its 26 top-bin calls had 51% hits against 26% for the others.

**P(flop):** 19.2% for every idea.

**Range** (5-bin centred business table):
- The 10th percentile runs from 0.30x to 0.39x by bin, and the 90th from 2.8x to 5.2x.
- The middle runs from 0.98x to 1.08x. v1.1's report said 1.09x; the stored value is 1.0845.

**Is the range honest? (new in v1.2, EVIDENCE):**
- Cross-fitted by business channel, the 80% range held 81.2% of business videos (n 417), and 73.6% of the newest 93.
- Per channel it ran from 56% to 100% (median 80%). The audit got 80.5% with a slightly different lookup.
- Residual SD: 0.99 on business channels and 1.38 on NukeIt (v1.1: 1.29). So NukeIt ranges are now widened by 1.39 (v1.1: 1.30).

## 6. Chosen model and why

- **Stage 1 (set before results), unchanged.** It takes the best mean of LCO and time-split Spearman, preferring P within 0.01: L 0.095, S2 0.086, S 0.084, P 0.015. This picks **S2**.
- **Stage 2 guard, unchanged.** Ship P only if all three hold:
  - (i) NukeIt is ranked worse than by P. This holds: -0.78 (-1.20 to -0.11).
  - (ii) The LCO Spearman difference includes 0. This holds.
  - (iii) No clean test significantly favours the pick. This fails (3 of 9 checks).
  - **Condition (iii) is lenient** toward the pick: any 1 of 9 correlated checks blocks the guard. This is recorded in `selection.v12_honest_count`.
- **Shipped: S2. Challenger: P.** The honest reason is in section 1 and in `challenger.why_not_shipped`.
- **What this trade-off costs.** The stage 1 rule ranks models by Spearman over the whole range, but a topic finder acts only on top ideas. Shipping S2 leaves out the only upper tail that passed (P's). So, per the lead's decision, the skill sorts passing topics by P's score and S2 gives the views range (`ranking_in_skill`).
- **Rule for the next full back-test, fixed now (`ranking_in_skill.next_full_run_selection_rule`):**
  - The sort role goes to the model whose business upper tail passes the upside rule with the highest LCO lower bound.
  - P keeps the role if it passes and is within 0.05 of the best. If no model passes, P keeps it and the page says no model's top ideas beat chance.
  - The views-range role follows the stage 1 rule as now.
- **Formula, unchanged:**
  - pred_lr = intercept + coefficients x features;
  - centred = pred_lr minus NukeIt's typical topic (0.192);
  - the multiple, range, P(2x) and confidence come from the centred value.
- **Confidence, changed in v1.2:**
  - Low if the idea is unclear or fails the safety or fit gate.
  - **Low-ceiling path: Low with a "leans low" note** (`leans_low = true`), not Medium. I chose this option (lead choice b) for four reasons:
    - only 1 of 3 tails passed, and only just;
    - its Brier gain is not significant;
    - on our own videos, 3 of the 5 bottom-fifth ideas were big hits;
    - a weak idea marked Medium next to strong ideas marked Low reads as a quality rating.
  - It can go back to "Medium (low ceiling)" only through a rule written before a retrain with 12 or more logged long videos.
  - Medium needs the upper tail to pass. S2's does not, so **Medium is not reachable in v1.2**. In 6,000 random test calls, every one came out Low (the audit found 432 Medium in 4,000 under v1.1).
  - High needs Medium first, so it is unreachable too. The model never says certain.
- **Why lines:** they skip the 3 gate flags, the tips list and the forecast flag, and drop any push under 0.02 (`long.push_rule`). The example idea no longer lists "a tips or warning list (no)".
- **Prediction log:** `predict()` now returns a `log` block with:
  - S2's pred_lr, centred lr and leans-low flag;
  - P's score, centred score and top-fifth flag;
  - confidence, P(2x) and the views range.
  - P is centred on NukeIt's typical P score (50.5, the mean over our 15 labelled long videos). Its top fifth starts at +10.1 points (business p80).
- **Retrain block (new, `retrain` in `weights_v1.json`).** It follows audit 2 and lead decision 5, not 05 section 4.6 literally:
  - rows: NukeIt long videos from the prediction log, 28 days old or more; the 15 blind-labelled videos stay a check set;
  - views: Engaged views when the Studio export has them (public views changed meaning on 24 Aug 2026);
  - target: the same as training (20 nearest uploads, video excluded); the same 38 features;
  - ridge pulled toward the current coefficients on the standardised scale (`beta0_std` stored); negative terms allowed (18 of 38 are negative);
  - lambda by leave-one-out from 1, 3, 10, ..., 10,000 (current 1,000);
  - at least 12 logged long rows, else only the medians, the centre and the widen factor change;
  - no term moves more than 30% of max(its size, 0.011) per retrain;
  - accept only if leave-one-out error drops 5% or more, the anchors pass and the self-check passes; the old file goes to `model/history/`;
  - then recompute the centre, centred quantiles, tail tables and calibration table from `data/retrain_reference.csv`, by shifting the stored scores by the change in coefficients.
  - EVIDENCE: `train.py` checks that zero change reproduces the shipped tables exactly, and that a random change matches a full recentring (largest difference 3.9e-16).
  - The block lists its 4 conflicts with 05 section 4.6 (target, 13 vs 38 features, no negative terms, lambda scale), so the skill builder can update 05 and `retrain_guide.md`.

## 7. NukeIt check (n = 15, never trained on)

- **Baseline (v1.2):** each video against the median of our other 14 long videos (14,616 or 18,026.5 views). The skill's default usual for a new idea stays **14,906** (the median of all 15; a new idea is not one of them).
- **Actual results:** 6 big hits (40%) and **3 flops (20%; v1.1: 2)**.
  - The shipped mean P(2x) is 21.1% (v1.1: 20.5%, before the cap change). P(flop) is 19.2%.
- **80% range:**
  - It held 10 of 15 videos before widening and **11 of 15 after (in-sample)**.
  - With the widen factor estimated without the video being checked, it is also **11 of 15** (factor 1.23 to 1.44).
  - The audit's 10 of 15 was on the v1.1 target.

| Score | Spearman | Note |
|---|---|---|
| S2, shipped | -0.36 (-0.76 to 0.20) | 2x AUC 0.22 |
| S2 with gates | +0.17 (-0.47 to 0.72) | gates written knowing NEET and RTE |
| P, challenger | +0.41 (-0.22 to 0.76), p 0.065 | tuned on these videos |
| L / G / B1 | -0.41 / +0.06 / -0.09 | |

The rank order of the 15 did not change with the target fix, so these figures are the same as v1.1.

- **S2 top-fifth ideas:** 4 (Brands quiz, Chocolate, Jana Nayagan, Shrinkflation), with 0 big hits. The other 11 had 6.
- **S2 leans-low flags:** 5 (Who Runs India, NEET, Gold, Credit cards, GTA 6), with 3 big hits and 1 flop (NEET). The other 10 had 3 big hits.
- **P top-fifth flags:** 3 (Pepsi, IPL, IRCTC), and all 3 were big hits. This is in-sample: P's weights were tuned on these videos, so it is not evidence for P.
- **Gates:** 4 videos pass both gates (Pepsi, Banks, IPL, IRCTC), and 3 were big hits. The 11 that fail had 3. The gates were written knowing how NEET and RTE did, so this is not a clean test.
- **Competitor gate check (EVIDENCE, clean):**
  - Ideas that pass the fit gate became big hits 30 in 100 times, against 19 for those that fail.
  - The gap is +0.11 (-0.09 to 0.29) on all channels and +0.19 (-0.13 to 0.42) on business channels. Right direction, not significant.
  - 97 in 100 competitor ideas fail the fit gate (weighted; 806 of 845 items).
- **Confidence:** all 15 come out Low.
- **05 anchors:**
  - With gates applied, IPL and Pepsi rank above NEET, RTE and Jana Nayagan (PASS). NEET fails G2 (PASS).
  - Who Runs India stays a known miss.
  - The third 05 anchor (a trend at 10% of peak on day 2 gets SKIP NEWS ANGLE) is about timing, not this model. It must be tested in the timing code (the skill's `selftest.py`).
- **Hindsight check, unchanged:** agent 2's after-the-fact scores gave 0.98 on 9 videos; blind labels give 0.40.
- **Shorts (n = 130):**
  - The Shorts prior scores 0.075 (-0.11 to 0.26). S2 scores 0.17 (0.00 to 0.33), but it is not better than the prior.
  - **Shipped base rates now leave out the 4 Shorts under 14 days old** (2 of them flops). From the 126 Shorts left: P(2x) 24.6%, P(flop) 28.6% (v1.1: 29.2%), multiples 0.32x / 0.93x / 7.0x.
  - Default usual: 45,419 views (the 15 newest standalone Shorts aged 14 days or more).

## 8. For the user (plain words)

- **Picking the better of two ideas:** on business channels like ours, it picked the right one 53 times in 100. A coin gets 50. On newer videos it got 55 in 100, but that could be luck (the range runs from 46 to 65).
- **Big hits:** the views model does not make hit calls. Its top ideas did not become big hits clearly more often than the rest.
- **The psychology score:** our psychology score (the 02 rubric) did better on top ideas. On business channels, 34 in 100 of its top ideas became big hits, against 23 in 100 overall. So the finder sorts good topics by this score, and the views model only gives the likely views.
- **Low ceiling:** ideas the views model puts lowest became big hits a little less often (16 in 100 against 24). On our own videos it went the other way, so the page only says "leans low" and does not call it weak.
- **Our 15 videos:** on our 15 videos it tended to put the hits low (with 15 videos this could be luck). With the safety and fit checks on, IPL and Pepsi come out on top, but we wrote those checks after seeing how our videos did.
- **Flops:** it cannot spot them. Every idea gets about 19 in 100.
- **Shorts:** nothing worked reliably, so it shows our usual Shorts odds.
- **What it cannot know:** the thumbnail, the title wording, timing and luck, how well the host tells the story, and how YouTube's first test viewers react. These decide most of the result.

## 9. Honest limits

- **Selection optimism:** the shipped model's numbers come after picking among 4 candidates on the same LCO and time-split metrics. So they carry a small winner's-curse bias (slightly better than the truth).
- **P's upside rests on business LCO plus one set of newest videos.** Its time-split and LCO-time lifts (1.25) are above 1 but not significant on their own. JUDGMENT: our logged videos are the real test.
- **Post hoc pieces, disclosed:** the P(2x) tail table (added after the first v1.1 run), the stage 2 guard, and the gates (written knowing NEET and RTE).
- **Python 3.11 not run:** `--selfcheck` passed on Python 3.14. The 3.11 syntax checks pass, but no real 3.11 interpreter is installed here.
- **Small samples:** business results rest on 417 items from 14 channels, the newest-video tests on 93 business items, the safety cap on 35 items, and the NukeIt checks on 15 videos (2 under 30 days old).
- **Retrain is specified, not built:** `retrain.py` comes in a later skill step. Its recipe is tested only on the shipped numbers, not on real logged NukeIt rows.
- **Unknown keys now warn:** a candidate with extra keys (for example `title`) gets a warning, not an error. The skill should pass only rubric keys to `predict()`, or ignore warnings for its own metadata keys.
- **Who Runs India:** a 7x hit that fails the fit gate. A known miss under 02's gates.
- **Labels come from titles.** Training drivers are fractional; run-time scores are integers.
- The Shorts era collapse is not modelled.

## 10. Files

All under `<work folder>/model/`:

- `code/build_tables.py` (v1.2): the NukeIt target excludes the video; the labelling strata are frozen on `lr_design`.
  - On the rerun, the 3 blind batches and `shorts_table.csv` came out byte-identical.
  - Only the 15 NukeIt rows changed in `train_table.csv` and `blind_key.csv`.
  - `build_log.json` has a new `nukeit_target_v12` entry.
- `train.py` (v1.2): runs in about 143 seconds. Two runs gave byte-identical copies of all 7 outputs.
- `weights_v1.json`: version v1.2, model id `tf_long_S2_v1.2`, 30 top-level blocks, each with a provenance line (enforced by an assert).
  - New blocks: `retrain` and `ranking_in_skill`.
  - Changed blocks: `target`, `long` (push_rule), `score_to_multiple` (residual_sd alias), `nukeit_range` (widen 1.39, coverage), `shorts`, `challenger`, `default_usual` note, `confidence_rule`, `anchor_tests` (timing note), `backtest_summary`, `selfcheck`.
- `tf_model_proto.py` (v1.2): imports json, math and sys only.
  - `--selfcheck` PASSED: 20 rows, largest difference 7.1e-15 over 12 outputs per row (now including P's score, centred score and top-fifth flag, and the leans-low flag).
    - The anchors pass and NEET fails G2.
    - 8 of 8 bad calls are refused.
    - The `newspeg` typo gets a warning: "did you mean news_peg".
    - The why lines skip the 5 terms, and the low-ceiling path gives Low.
  - It matches `train.py` on all 860 rows (`code/check_v12.py`):
    - 845 competitor rows: pred_lr 2.5e-16, P(2x) 2.8e-17, P score 1.4e-14;
    - 15 NukeIt rows: 1.4e-14 over 12 outputs.
  - `ast.parse(feature_version=(3, 11))` and `research/fstring311_check.py` pass. I also ran them on `train.py`, `build_tables.py`, `check_v12.py` and `report_numbers_v12.py`.
- `backtest_results.json`: new blocks `range_coverage_business_cross_fitted`, `gate_check_competitors` and `selection.v12_honest_count`. `nukeit_long_check` and `shorts_check` are updated.
- `data/`:
  - new: `retrain_reference.csv` (417 business rows and 15 NukeIt rows, with the 38 features, outcomes and centred scores);
  - updated: `labels_merged.csv`, `oof_predictions.csv` (new column `p_centred_own_channel`) and `nukeit_predictions.csv` (new lr; new columns `p_centred`, `p_top_fifth`, `leans_low`);
  - unchanged: `anchor_calibration.csv`.
- `code/`: `check_v12.py` and `check_v12.log`; `report_numbers_v12.py` and `report_numbers_v12.log`; `train_run.log`; `build_tables_v12.log`; `hashes_run1.txt`; `v12_progress.txt`.
- **v1.1 backups in `code/`:**
  - `train_v1_1_backup.py`, `weights_v1_1_backup.json`, `tf_model_proto_v1_1_backup.py`, `backtest_results_v1_1_backup.json`, `build_tables_v1_1_backup.py`, `train_run_v1_1.log`;
  - `v1_1_data_backup/` (all 8 data files) and `v1_1_blind_backup/` (3 batches).
  - The v1.0 backups are still there.

# Audit 2 fixes

1. **Medium: the case for S2 over P was overstated. Fixed.**
   - Sections 1, 4 and 6 and `challenger.why_not_shipped` now carry the audit's sentence. `train.py` builds it from the counts: 3 of 9 checks, all on the same 173 items, and none on LCO or on business channels alone.
   - `selection.v12_honest_count` records all 9 checks both ways and the 9 business checks. It also records that condition (iii) is lenient: any 1 of 9 correlated checks blocks the guard.
   - The shipped model did not change (lead choice a).
2. **Medium: shipping S2 drops the only upper tail that passed. Fixed.**
   - The audit's sentence is in sections 1, 5, 6 and 8, with the reason filled in.
   - `confidence_rule.challenger_upper_tail_beat_chance = true` and `challenger.upper_tail_beat_chance = true`, both with the numbers:
     - 34.3%, lift 1.51 (1.12 to 1.75);
     - 1.25 in the time split and 1.25 in LCO-time;
     - own top fifth 1.47; newest videos 2.15 (1.19 to 3.01).
   - `predict()` returns P's score, centred score and top-fifth flag, in `challenger` and in the new `log` block (lead choice d).
   - A selection rule that includes the business LCO upper-tail lift is fixed for the next run (`ranking_in_skill.next_full_run_selection_rule`). The lead's sort-by-P decision is recorded with its date.
3. **Medium: the weights could not be retrained as 05 section 4.6 describes. Fixed.**
   - There is a new `retrain` block with a provenance line. It covers the target, the 38 features, the standardised pull prior (`beta0_std`), the lambda grid 1 to 10,000 (current 1,000), negative terms, the 12-row guard, the 30% move cap, the accept rule, `model/history/`, Engaged views, and what to recompute.
   - The new `data/retrain_reference.csv` makes the recompute possible, and `train.py` tests the recipe.
   - The block lists the 4 conflicts with 05 section 4.6 for the skill builder (open item below).
4. **Low: the NukeIt target included the video itself. Fixed** (lead choice e).
   - `build_tables.py` and `train.py` were rerun.
   - Flops went from 2 to 3, big hits are unchanged, and the largest change is 0.19.
   - Mean P(2x), the widen factor, the residual SD and the coverage are updated in section 7. The default usual stays 14,906.
5. **Low: the NukeIt range coverage was in-sample. Fixed.**
   - Section 7 now gives 11 of 15 in-sample and 11 of 15 leave-one-out (v1.2 target).
   - Section 5 adds the cross-fitted business coverage: 81.2%, and 73.6% on the newest videos.
   - Both are computed in `train.py`.
6. **Low: the gates were set knowing the outcomes. Fixed.** The audit's sentence is in sections 1, 7 and 8. `train.py` now runs the competitor gate check with intervals (`gate_check_competitors`).
7. **Low: the term list and the why lines. Fixed.**
   - Section 4 lists all 18 terms of size 0.045 or more.
   - `_pushes` skips the gate flags, tips and forecast, and drops pushes under 0.02 (`long.push_rule`).
   - `--selfcheck` checks this and passes.
8. **Low: some plain-words sentences went beyond the numbers. Fixed** with the audit's 4 replacement sentences in section 8.
9. **Low: the low-ceiling Medium label. Fixed** with the second option (lead choice b): Low with a "leans low" note and a `leans_low` flag. Section 6 says which choice was made and why.
10. **Low: consistency gaps. Fixed.**
    - A `score_to_multiple.residual_sd` alias is added.
    - 1.09x is corrected to 1.08x.
    - The safety cap now uses the business rate (18.7%, n 35). The all-channel rate is kept for reference.
    - The Shorts base rates leave out the 4 Shorts under 14 days old.
    - `validate()` stays strict. The new `unknown_keys()` warns about unknown keys, and `predict()` returns them as `warnings`.
    - Selection optimism is in section 9.
    - The timing anchor note is in section 7 and in `anchor_tests.timing_anchor`.

**Still open (for the lead and later steps):**
- The skill builder should update 05 section 4.6 and `retrain_guide.md` to match the `retrain` block. They should also copy `data/retrain_reference.csv` into the skill's model folder with `weights_v1.json`.
- `retrain.py` must implement the block in pure Python and pass the same recipe checks.
- The timing anchor (SKIP NEWS ANGLE) must be tested in the skill's `selftest.py`.
- `tf_model.py` (in the skill) should:
  - pass only rubric keys to the model;
  - write the `log` block to `prediction_log.csv`;
  - show "leans low" as a note;
  - sort passing topics by P, as the lead decided.
- Python 3.11 has still not been run for real.
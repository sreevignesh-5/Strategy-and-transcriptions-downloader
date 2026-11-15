# Model card: what predicts what, and how well (plain words)

The user asked for "an ML prediction" of which topics will work. We built and tested one, honestly. The short answer: **judging a topic idea predicts views only a little.** The timing tables are the strong piece. The psychology score sorts our ideas: its top fifth passed our pre-set upside rule on business channels, but on newer videos the evidence is mixed. The views model gives a range, not a promise. Thumbnail, title, timing, the host's telling and luck decide most of a video's views.

Model version: **v1.2** (`model/weights.json`, model id `tf_long_S2_v1.2`), built 14 Nov 2026 by `train.py`. Every number below comes from the v1.2 model report (`m5_v12.md`) and `backtest_results.json` (14 Nov 2026), on videos pulled 11 Nov 2026, unless it says otherwise. The full kit (code, data, labels, reports) is in the research dossier `Strategy/nukeit/2026-11-14_topic-finder-research/model/`. Labels: **EVIDENCE** = measured. **JUDGMENT** = our decision.

Contents: 1 The 3 pieces and their jobs. 2 Timing tables. 3 Psychology score P. 4 Views model S2. 5 Shorts. 6 What the page says. 7 Data and tests. 8 Our own 15 videos. 9 What no model can know. 10 How our own videos settle it. 11 Version history. 12 Known weak spots.

## 1. The 3 pieces and their jobs (lead decision 3, fixed 14 Nov 2026)

| Piece | Job on the page | How good (EVIDENCE) |
|---|---|---|
| Trend timing tables (Step 3) | "Still hot on publish day?" for every NOW topic | The strongest piece: the day-2 signal put a lasting trend above a fading one 84 times in 100 on months it never saw |
| Psychology score P (the report 02 rubric, 0 to 100) | Sorts the passing topics (after GO before MAYBE) | Mixed. Its top fifth passed our pre-set upside rule on business channels (leave-channel-out): 34 in 100 became big hits, against 23 in 100 overall. On the newest videos it ranked ideas no better than a coin (46 in 100 pairs). See section 3 |
| Views model S2 (a learned model on 38 features) | "Likely views": a range plus our usual, with a confidence word | Barely beats a coin: it picks the better of two ideas 53 times in 100 (a coin gets 50). It makes no hit calls |

JUDGMENT: the sort rule (P first) was fixed on 14 Nov 2026, **before any NukeIt result was logged**, because a topic finder acts only on its top ideas and P's top fifth was the only top group that passed our pre-set upside rule on business channels (leave-channel-out). On newer videos the evidence is mixed (section 3), and none of the P against S2 differences there is significant. Both P and S2 go into the prediction log, so our own videos settle it at retrain time.

## 2. Timing tables (Step 3)

- **Data (EVIDENCE, report 03):** 223 random India Wikipedia spikes from Apr to Oct 2026 (peak of 5,000+ views a day), plus 58 Tamil Wikipedia and 27 business events. "Still wanted" = interest at 10% of the peak or more.
- **Test:** learned on Apr to Jul, tested on Aug to Oct (107 events). The day-2 table: AUC 0.84, Brier 0.168. A type-only table: AUC 0.75. The tables the code reads for the decision (by days since the peak, rising trends by type, film releases) were **not** tested on later months; each card's Details names the table it used, and the page's timing source says which were tested.
- **Too small to read (JUDGMENT, review round 2):** a curve under the size floor, or with a peak under 3x its normal level, is not read with the tables (they were learned on spikes of 5,000+ a day; at under 3x, normal interest alone is above a tenth of the peak, so "still wanted" would be true by default). Such a topic is treated as timeless, with the news only as the hook. A curve whose peak came 3 or more days before the news cannot show that news, so it is held at HOOK ONLY until it is measured again.
- **Limits:** Wikipedia measures people looking things up, not YouTube demand, and decays slower than social media buzz, so treat the chances as an upper bound for Instagram or X buzz. The points rule was tuned on all the data, so its numbers are optimistic (cross-check only).
- Rules and tables: [timing_rules.md](timing_rules.md).

## 3. Psychology score P

- **What it is:** the 02 rubric total: weight x driver score (0 to 3) for 12 drivers, divided by 3, minus 5 for a tips or warning list. Weights were set from research and our hits, not fitted. Details: [scoring_rubric.md](scoring_rubric.md).
- **EVIDENCE (business channels, leave-channel-out):** P's top-fifth ideas became 2x hits 34.3% of the time against a 22.7% base rate: lift 1.51 (95% interval 1.12 to 1.75). On the newest videos the lift was 1.25 in both newer-video tests (above 1, not significant alone). It passed the upside rule; S2 did not.
- **EVIDENCE (all channels):** across the whole range P is weak: it picks the better of two ideas 52 times in 100 (LCO pairs 0.520).
- **EVIDENCE (newer videos, against P):** on the newest 173 videos, P ranked ideas no better than a coin: it picked the better of two 46 times in 100 (time split pairs 0.462), and its within-channel 2x AUC was 0.464. On newer business videos of unseen channels it picked the better of two 45 times in 100 (LCO-time pairs 0.452). There, S2's top fifth did better than P's (lift 1.98 and 1.83, against 1.25 and 1.25), but none of these differences is significant. One check on the same newest business videos went P's way (its own top fifth had 67 in 100 big hits against 23 for the rest, from few videos). Source: model report v1.2 (`m5_v12.md`) sections 4 and 5.
- **On our 15 videos:** P's 3 top-fifth calls (Pepsi, IPL, IRCTC) were all big hits. JUDGMENT: this is not evidence, because P's weights were tuned on these videos.
- **On the page:** P sorts; 55 or more passes Step 7; P is shown in Details only, as "a rough guide", with both its upside result and its newer-video result.
- **JUDGMENT, the scale caveat (review round 1, 14 Nov 2026):** the 34-in-100 result and the 55 bar came from blind scores of titles alone by 3 labellers (their totals on the anchor titles average 34 to 36). Claude scores ideas it has just researched higher: in the first live run, 8 of 10 ideas sat in P's top fifth (P 70 to 80), while the blind scores of our own 15 videos top out at 71.7. So the top-fifth result does not carry over to those scores, and the page no longer shows a "top fifth" flag. Three fixes: (1) Claude scores the drivers blind first, from the title and angle only (SKILL.md A10); (2) once per Claude model, `calibrate_scorer.py` turns blind scores of the 45 anchor titles into per-driver offsets, and `score_topics.py --scorer-offsets` subtracts them before P and the views model; (3) both P and Claude's raw P go into the prediction log, so our own videos settle it.
- **Calibration done (EVIDENCE, review round 2, 15 Nov 2026):** for Claude Opus 5.5, an agent that never opened `model/anchor_calibration.csv` scored the 45 anchor titles blind. Offsets (Claude minus the labellers): D1 +0.08, D2 -0.09, D3 -0.11, D4 -0.05, D5 +0.05, D6 +0.19, D7 -0.30, D8 -0.24, D9 -0.01, D10 +0.40, D11 +0.09, D12 -0.17. On a long idea they move P by about 0 points: blind Claude scores sit on the labellers' scale. The file is `channels/nukeit/research/topic_finder/scorer_offsets.json` (it names its scorer); a copy ships inside the skill as `model/scorer_offsets.json`, so Claude chat uses the same offsets (claude.ai test, 15 Nov 2026). The same agent re-scored the 14 Nov ideas blind: the 7 passing ideas now score P 57 to 71 (they were 70 to 80 after research). So the earlier inflation came from scoring after research, not from Claude's scale.
- **JUDGMENT, the bands:** the 55 and 40 bands sit on the blind labellers' scale. They hold for Claude's scores only with blind driver scores and scorer offsets for that Claude model. Without offsets, `score_topics.py` prints a note and the Step 7 label says the bands are rough. For another Claude model, run `calibrate_scorer.py` first, or P sorts that day's ideas against each other and nothing more.

## 4. Views model S2

- **What it is:** ridge regression on 38 features (D1 to D12, 7 flags, pillar, route, 9 veins, 3 gate flags), pulled toward the prior. Target: ln(views / median views of the same channel's 20 nearest uploads, the video left out). It gives a centred score; a table turns that into a middle, a range and a chance of a big hit.
- **EVIDENCE, picking the better of two ideas:** 53 in 100 on channels it never saw (pairs 0.528, 0.50 to 0.56); 55 in 100 on their newer videos (0.550, 0.46 to 0.65, so it could be luck).
- **EVIDENCE, no hit calls:** S2's top fifth on business channels: lift 1.30 (0.71 to 1.69). The interval includes 1, so it never says "likely hit".
- **EVIDENCE, a weak low-ceiling signal:** ideas in S2's bottom fifth became big hits 16 in 100 times against 24 for the rest (lift 0.69, 0.29 to 0.99). On our own videos it went the other way (3 of 5 bottom-fifth ideas were big hits). JUDGMENT: these ideas get **Low with a "leans low" note**, not Medium, until our logged videos confirm it.
- **EVIDENCE, no flop signal:** every idea gets the same 19 in 100 chance of a flop.
- **EVIDENCE, the range:** the 80% range held 81 in 100 business videos (cross-fitted, 417 videos) and 74 in 100 of the newest 93. For NukeIt the range is widened by 1.39 (our spread is wider); it then held 11 of our 15 videos.
- **Safety-gate failures:** their chance of a big hit is capped at 18.7% (business channels, only 35 items, so rough).

## 5. Shorts

EVIDENCE: no score predicted our Shorts (the Shorts prior scored 0.075, -0.11 to 0.26, on 130 Shorts). A Short card shows our usual Shorts odds: a big hit about 25 in 100, a flop about 29 in 100, range 0.32x to 7.0x of our usual Short (45,419 views), from our 126 standalone Shorts 14 days old or more. Confidence: always Low.

## 6. What the page says

- **Still hot on publish day?** From the timing tables, or "The news is small ... so we tell it as a timeless story with the news as the opening" when the curve is too small or near normal (section 2); that card's label is "TIMELESS, news hook".
- **Likely views:** "About X to Y (our usual Z) [M1]. Confidence: Low." In v1.2 every long idea comes out Low (6,000 random test calls, all Low); Medium and High cannot be reached. "Leans low." is added for S2's bottom fifth.
- **Never** "sure", "guaranteed" or "likely hit". Views are a range, not a promise.
- The Details box shows P (as a rough guide), the middle multiple, the chance of a big hit and the reason for the confidence word, labelled EVIDENCE (weak) or JUDGMENT. The centred score and the timing table row sit in one "For the analyst" line. P's top-fifth flag is logged, not shown.

## 7. Data and tests

- **Training data (EVIDENCE):** 845 long videos from 28 Tamil channels (14 business, 14 general), sampled by result and reweighted to the 7,962-video population, pulled 11 Nov 2026. Each was scored blind from its title by 3 labellers (Claude models; per-driver agreement 0.72 to 0.97). JUDGMENT: similar labellers show the rubric is reliable, not that it is valid.
- **Three honest tests:** leave-channel-out (28 folds), a time split (older 672, newest 173), and both together (other channels' older videos, the held-out channel's newest).
- **NukeIt's 15 long videos** were check rows only, never trained on.
- **Selection optimism:** S2 was picked among 4 candidates on the same tests, so its numbers are slightly better than the truth.

## 8. Our own 15 videos (EVIDENCE, small sample)

- S2 ranks our 15 long videos poorly: Spearman -0.36 (-0.76 to 0.20). Its 4 top-fifth ideas had 0 big hits; the other 11 had 6.
- With the safety and fit gates applied: +0.17. IPL and Pepsi rank above NEET, RTE and Jana Nayagan, and NEET fails G2 (the self-check anchors). JUDGMENT: we wrote those gates after seeing how NEET and RTE did, so this is not a clean test. "Who Runs India" (a 7x hit) fails the fit gate: a known miss.

## 9. What no model here can know

The thumbnail, the exact title, the day and time, luck, how well the host tells the story, and how YouTube's first test viewers react. These decide most of the result. Claude's driver scores are judgments too.

## 10. How our own videos settle it

- Every scored topic is logged before publishing (`prediction_log.csv`): S2's score, centred score and leans-low flag; P, Claude's raw P (`p_score_raw`), the scorer offsets used (as JSON, so `retrain.py` puts each row on the same scale), P's centred score and top-fifth flag; the timing chance; the verdict; the range.
- Chat runs write their log in the chat's outputs folder. Bring it to the repo with `log_tool.py --import <file>`, or those picks never reach a retrain.
- `log_tool.py --report` shows how the calls did. At the first retrain with 12 or more logged long videos, we compare big-hit rates for P's top-fifth flags and S2's flags. A change of roles needs a rule written down before that retrain. See [retrain_guide.md](retrain_guide.md).

## 11. Version history

| Version | Date | What changed |
|---|---|---|
| v1.0 | 14 Nov 2026 | First back-test. Shipped P by overriding the first selection rule after seeing results (report `m3_backtest.md`) |
| v1.1 | 14 Nov 2026 | After audit 1: the override was dropped; S2 ships (the pre-set rule picked it); P is the challenger (`m4_after_audit.md`) |
| v1.2 | 14 Nov 2026 | After audit 2: NukeIt's check rows use the same target (video left out); P's top fifth recorded as passing the upside rule; the skill sorts by P; leans-low ideas show Low with a note; safety cap on business channels; Shorts base rates from 126 Shorts; the retrain rules (`m5_v12.md`) |
| skill copy | 14 Nov 2026 | `model/weights.json` = v1.2 unchanged, plus timing and saturation helper blocks (each with a provenance line; `skill_copy` holds the source's sha256) |
| skill fix 2 | 15 Nov 2026 | Weights unchanged. Code: small or near-normal curves are not read with the timing tables; a curve that peaked before the news is held; OPEN GAP needs both searches; Step 7 bands marked rough without calibration; scorer offsets for Claude Opus 5.5; offsets logged as JSON and used by the retrain |

## 12. Known weak spots

- Small samples: business results rest on 417 videos from 14 channels; newest-video tests on 93; our own checks on 15 videos (2 under 30 days old).
- Scorer scale: driver scores Claude gives after research run higher than the blind training labels (section 3). Blind scoring first plus the Opus 5.5 offsets fixes this for that model; other models need their own calibration.
- P's newer-video results are no better than a coin (section 3); our own logged videos decide whether P keeps the sort role.
- Labels come from titles, not the videos. Training scores are fractions; run-time scores are whole numbers.
- Some fitted terms run against intuition (a forecast or a failed fit gate push the prediction up), so the page never names them as reasons; the gates act through the verdict instead.
- Python 3.11 has not been run for real; syntax checks pass and every script ran on Python 3.14.
- The Shorts collapse of 2026 is not modelled.

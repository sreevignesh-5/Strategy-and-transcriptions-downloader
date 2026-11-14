# Scoring rubric: the 7 ranking steps, the 12 drivers and the verdict

Claude writes the judgments (scores with a one-line reason each) into `candidates.json`. `scripts/tf_model.py` does all the arithmetic with the numbers below (`RULES` at the top of that file) and refuses missing fields. `scripts/selftest.py` tests these rules. If you change a number here, change `RULES` and run the self-test.

Labels: **EVIDENCE** = from data with a source. **JUDGMENT** = a rule we chose (the thresholds are first guesses until our own logged videos test them).

Contents: 1 The 7 steps at a glance. 2 Verdict, order and page. 3 The 12 drivers. 4 The 7 flags. 5 Gates G1 to G4. 6 Value and scope. 7 Demand proof. 8 The psychology score P. 9 Confidence words. 10 Worked example by hand (NO_CODE). 11 Sources.

## 1. The 7 steps at a glance

| Step | What it asks | Pass | Weak | Fail |
|---|---|---|---|---|
| 1 Fit | Our niche, a pillar, the 5-question filter, auto-reject ([channel_card.md](channel_card.md)) | all yes | (none) | any no; foreign or unknown with no wallet stake; pure tech; a repeat with no new angle |
| 2 Gates | G1 fit, G2 safety, G3 data, G4 format router (section 5) | all 4 pass | (none; no primary source read yet caps it at MAYBE) | any of G1, G2, G3 fails (G4 only routes to a Short) |
| 3 Timing (NOW only) | Still hot on publish day? ([timing_rules.md](timing_rules.md)) | GO NEWS (60%+) or HOOK ONLY (20% to 59%, or a curve too small to read, or one that peaked before the news) | SKIP NEWS ANGLE (under 20%) | (none) |
| 4 Saturation | Recent Tamil YouTube supply ([saturation_check.md](saturation_check.md)) | OPEN GAP (3 or fewer Tamil videos in both searches); CROWDED or HOT with a fresh angle; SATURATED or DEAD with a clearly new angle | the same without that angle; NOT CHECKED | (none) |
| 5 Demand proof | Does the audience ask for it? Did similar Tamil videos beat their channel's usual? (section 7) | level 1 to 3 | level 0 | (none) |
| 6 Value and scope | What is in it for the viewer; enough for 10 to 15 minutes? (section 6) | long: 3+ values with V1 or V2; Short: 1+ value | thin value | (none). Sit test under 14 of 21 turns a long idea into a Short |
| 7 Score | Psychology score P, 0 to 100 (section 8) | 55 or more | 40 to 54 | under 40 |

TIMELESS topics skip Step 3 (it shows "Not needed" in Details). The views range from the model is shown on every card but never decides the verdict (see [model_card.md](model_card.md)).

## 2. Verdict, order and page

**Verdict (lead decision 2, coded in `verdict_from_steps`):**
- **GO:** every step passes (a skipped Step 3 counts as fine).
- **MAYBE:** no step fails and exactly one step is weak. The weak reason is added to the card's "Careful" line.
- **Dropped:** the first failed step, or the second weak step. The page footer "Also checked" names that step and gives one reason.

**Order among shown topics (`order_key`):**
1. GO before MAYBE.
2. Then P, high first.
3. Then demand level, high first.
4. Then the views model's centred value (S2), high first, as a tie-break.

**Page:** at most 3 long cards and 4 Shorts lines. A passing topic ranked below that goes to "Also checked" with the step "Page limit". If nothing passes: "No topic for today", one reason (the step where most ideas stopped) and the next dated peg. Never pad.

**Route mix (JUDGMENT, review round 1, coded in `select_for_page`):** if the 3 long cards all share one route and a GO from another route is ranked below them, that GO takes the third card. The card it replaces goes to "Also checked" ("swapped out for route mix"). The user asked for all 3 routes, and the house rule asks for variety. The routes line on the page counts every route's GO and MAYBE ideas, shown or below the page limit, and says "nothing today" only when no idea on that route passed.

## 3. The 12 drivers (score each 0 to 3, with one line of why)

EVIDENCE for each driver is in report 02 section 1 (research dossier). Weights add to 100.

| Driver | Plain name | Long weight | Shorts weight |
|---|---|---|---|
| D1 | Curiosity gap: "I need to know" | 11 | 15 |
| D2 | Self-relevance: "it's about my stuff" | 12 | 12 |
| D3 | Money at stake: "my rupees" | 9 | 8 |
| D4 | Hidden system: "who really profits" | 14 | 8 |
| D5 | Mass passion or familiar object | 12 | 12 |
| D6 | Surprise, the flip | 8 | 12 |
| D7 | Strong feeling (awe, fair anger, worry; not pity) | 6 | 8 |
| D8 | Shareable fact ("look smart") | 6 | 10 |
| D9 | Identity and pride | 5 | 4 |
| D10 | Story with people and conflict | 9 | 5 |
| D11 | Practical use | 3 | 4 |
| D12 | Staying power on publish day | 5 | 2 |

**Anchors (0 / 1 / 2 / 3), with NukeIt examples:**

- **D1 Curiosity.** 0 no question or an obvious answer ("gold rate today"); 1 vague or remote ("how do bond markets work?"); 2 a clear question viewers can guess at ("why is Campa suddenly everywhere?"); 3 most guesses are wrong and the answer reorders a familiar thing ("if tickets don't pay for IPL, who does?"). Test: write the silent question in one Tanglish line.
- **D2 Self-relevance.** How many of 10 Tamil households touch or pay for it at least monthly? 0 none, foreign or abstract (Dubai Short 4,444; Uber 5,547); 1 one segment (gamers, traders); 2 most adults, sometimes (train tickets, credit cards); 3 almost everyone, often (Pepsi, KFC, milk, recharge, cricket on TV). Saying "you" in a title is not relevance.
- **D3 Money at stake.** 0 no viewer money; 1 macro money ("rupee falls"); 2 a cost they knowingly pay (card interest); 3 a cost they pay without knowing, plus who pockets it. Put the stake inside a story, never as a tips or warning list.
- **D4 Hidden system.** 0 opinion or policy, no money machine (NEET 6K); 1 one trick (decoy pricing: make it a Short); 2 a 2 or 3 player deal (bank, merchant, you); 3 a multi-player machine with a surprising beneficiary (IPL). Test: draw the money map; 5+ players, 3+ money arrows and one surprising owner score 3.
- **D5 Mass passion.** 0 niche or unknown; 1 known to one segment; 2 a widely known daily brand or service; 3 a mass passion at its peak moment (IPL mid-season; gold in wedding season).
- **D6 Surprise.** 0 no contradiction; 1 a mildly interesting fact; 2 a clear flip most people did not know; 3 a provable flip that overturns a strong belief about a familiar thing ("IPL is not cricket"). If the flip needs 3 sentences, it is too far.
- **D7 Strong feeling.** 0 flat, or pity ("paavam"; RTE 4K); 1 mild interest; 2 one clear high-arousal feeling; 3 strong awe or fair anger the facts support ("ivlo kollaya?").
- **D8 Shareable fact.** 0 nothing to retell; 1 only a specialist would; 2 a good fact; 3 a jaw-drop line anyone can repeat in one breath ("one family controls Pepsi and KFC in India").
- **D9 Pride.** 0 none; 1 an Indian angle; 2 a clear Tamil or underdog angle; 3 a Tamil pride story that needs no enemy.
- **D10 People and conflict.** 0 no people; 1 a faceless institution; 2 named people with a goal; 3 named people plus a dramatic turn (collapse, comeback, family split).
- **D11 Practical use.** 0 none; 1 general awareness; 2 one clear action; 3 a rupee decision they will make soon. For NukeIt this is a bonus at the end, not the core.
- **D12 Staying power.** 0 a one-day shock, or a forecast settled before publish; 1 shock news that needs a timeless reframe; 2 timeless with a daily trigger (the Pepsi family); 3 a scheduled peak or a live saga inside the publish window.

## 4. The 7 flags (each 0 or 1)

| Flag | 1 means |
|---|---|
| `tips_or_warning_list` | The idea is framed as "5 mistakes", "scam alert" or tips. P loses 5 points (EVIDENCE: Tamil warning titles 0.76x, report 02) |
| `forecast` | It predicts an outcome the event will settle. Fails G2 |
| `policy_or_politics_debate` | It is a policy or politics debate. Fails G2 when D4 is 1 or less |
| `news_peg` | It is tied to dated news |
| `pity_or_sadness` | The main feeling is pity |
| `fits_in_60_seconds` | The whole answer fits in 60 seconds. G4 makes it a Short |
| `unclear` | We cannot say the idea in one clear line. Confidence becomes Low |

## 5. Gates (Step 2)

| Gate | Fails when (code: `gate_step`) |
|---|---|
| G1 fit | D2 under 2; or D4 under 2 for a long video (under 1 for a Short); or route R3 with no wallet stake |
| G2 safety | `forecast` is 1; or `policy_or_politics_debate` is 1 with D4 of 1 or less; or any `safety` item is true (political side, stock tips, fan war, defamation risk, faith or tragedy risk) |
| G3 data | the core numbers cannot be checked against primary sources, or no primary source is listed. Cap (review round 3): if no listed primary source has been read yet (its url is a bare homepage, its title says "to read during research" or "not found", or `read` is false), the gate passes but the idea is MAYBE at most, with the reason on the card |
| G4 format | never fails: if D4 is 1 or less, or `fits_in_60_seconds` is 1, a long idea becomes a Short |

## 6. Value and scope (Step 6)

**The 12 viewer values** (report 02 section 2). Write the ones a viewer really takes away in `value.values`.

| Value | Passes if... |
|---|---|
| V1 Understand what I always wondered | 7 of 10 Tamil friends say "yes, why is that?" and cannot explain it |
| V2 See the hidden game (who profits, brand tricks) | They will spot the trick next time in the shop or app |
| V3 Avoid a loss | A specific loss this month, tied to a party that profits |
| V4 Save or gain money | You can name the rupee amount and the action |
| V5 Look smart to friends | A one-breath "did you know" line exists |
| V6 Feel proud | A Tamil or Indian hero or underdog, no enemy needed |
| V7 Feel justice | Someone profits unfairly from people like them, provable and not partisan |
| V8 Feel awe at scale | A number that drops jaws once made concrete |
| V9 Enjoy a story | Protagonist, struggle, turn |
| V10 Stay in the loop | The state is talking now and will be in 2 weeks |
| V11 Decide something soon | A purchase or choice in the next month |
| V12 Relax and enjoy | Fun even with no lesson |

**Rule:** a long video needs 3 or more values and one of them must be V1 or V2 (our promise). A Short needs 1 or more.

**The sit test** (7 checks, each 0 to 3, total 0 to 21; `scope.sit` keys). 14 or more suits 10 to 15 minutes; under 14 the scorer turns a long idea into a Short (report 02 says 10 to 13 suits 6 to 9 minutes, but we do not make that length).

| Key | Scores 3 when... |
|---|---|
| `question_ladder` | 5+ linked sub-questions, each answer opening the next |
| `system_size` | 5+ players and 3+ money flows |
| `stake_moments` | 3+ points where the viewer's rupees or identity are at stake |
| `twist` | A provable reversal for the middle |
| `characters` | Named people and a dramatic turn |
| `data_density` | 8+ checkable numbers or visual moments |
| `personal_payoff` | The viewer leaves with a new way to see or act |

`scope.script_scope` is one line (110 characters or less) on the story, the numbers, our angle and how many chapters it holds. It becomes the card's "Enough for a long video?" line, with the sit total shown as "Story strength N of 21". JUDGMENT: IPL scores about 18 of 21; RTE about 7.

## 7. Demand proof (Step 5)

**Ask kinds** (each needs a source id): `audience_theme` (one of the 25 themes in [audience_themes.md](audience_themes.md)), `fresh_comments` (comments read this run), `reddit`, `instagram_comments` (only after the user's yes), `trends`. `news_volume` and `other` can be listed but do not count.

**Outlier proof:** a similar Tamil video at 2x or more its own channel's usual views, published in the last 365 days, with a source. 3x or more is "strong". In Claude Code, `youtube_supply.py --outlier <VIDEO_ID>` measures it against the median of the channel's nearby uploads.

| Level | Rule (code: `demand_level`) |
|---|---|
| 3 | outlier and 2 or more ask kinds |
| 2 | outlier and 1 ask kind, or 2 or more ask kinds |
| 1 | 1 ask kind, or the outlier alone |
| 0 | nothing |

If Claude writes a level higher than the evidence supports, `score_topics.py` refuses the file. Level 1 or more passes.

## 8. The psychology score P (Step 7)

- **Formula:** P = (sum of weight x driver score) / 3, minus 5 if `tips_or_warning_list` is 1. Long weights for a long video, Shorts weights for a Short (after any routing). Range 0 to 100.
- **Bands used:** 55 or more passes; 40 to 54 is weak; under 40 drops. (Report 02 also names 70+ "strong"; it is not used.) JUDGMENT (review round 2): the bands sit on the blind labellers' scale, so they hold for Claude's scores only when the drivers are scored blind first (SKILL.md A10) and `score_topics.py --scorer-offsets` uses the offsets for that Claude model. Without offsets the code prints a note and the Step 7 label says the bands are rough.
- **Why P sorts the list:** on business channels, 34 in 100 of P's top-fifth ideas became big hits, against 23 in 100 overall: it passed our pre-set upside rule on business channels (leave-channel-out), and S2's top fifth did not. On newer videos the evidence is mixed: P picked the better of two ideas only 46 times in 100 on the newest videos, and S2's top fifth did better there (none of it significant). The rule was fixed on 14 Nov 2026, before any NukeIt result was logged. Details: [model_card.md](model_card.md) section 3.
- **Caveat (review round 1):** that result came from blind scores of titles alone. Claude scoring its own researched ideas scores higher (in the first live run, 8 of 10 ideas landed in P's "top fifth"). So: score the drivers blind first (SKILL.md A10), use scorer offsets when a calibration exists (`calibrate_scorer.py`, `score_topics.py --scorer-offsets`), and the page calls P "a rough guide" and never shows a "top fifth" flag.

## 9. Confidence words

High, Medium or Low, never "sure". In model v1.2 every long idea comes out Low, because the views model's top ideas did not clearly beat chance. "Leans low" is a note, not a verdict. Shorts are always Low (our usual Shorts odds). See [model_card.md](model_card.md).

## 10. Worked example by hand (NO_CODE mode)

Use this only when Python cannot run. Say "scored by hand" on the page.

**Idea:** "Gold Fell ₹5,000. So Why Didn't Your Jewellery Bill Fall?" (the T1 example in `assets/candidates_example.json`; its timing inputs are made up).

1. **Step 1 Fit:** pillar P3; all 5 filter questions yes; not foreign, not tech; a repeat of our Gold video but with a new angle (the bill, not the price). Pass.
2. **Step 2 Gates:** D2 3 and D4 3 (G1 pass); no forecast, no politics, no safety item (G2 pass); BIS and GST rules are primary sources (G3 pass); D4 3 and not 60 seconds, so it stays long (G4). Pass.
3. **Step 3 Timing:** a business trend, 3 days after its peak, today at 60% of the peak, publish 14 days later. Lookup row k 3, "50% or more": 63 in 100 at +14 days. 60% or more and the trend is above the floor, so GO NEWS. Pass.
4. **Step 4 Saturation:** HOT (3 Tamil videos over 1 lakh this year), and our angle is fresh. Pass.
5. **Step 5 Demand:** outlier 11.5x (Biznez gold video) plus 2 ask kinds (audience theme, fresh comments): level 3. Pass.
6. **Step 6 Value and scope:** V1, V2, V3, V11 (4 values, with V1); sit test 3+3+3+2+1+3+3 = 18 of 21. Pass, long.
7. **Step 7 Score:** long weights x scores: D1 3x11=33, D2 3x12=36, D3 3x9=27, D4 3x14=42, D5 3x12=36, D6 2x8=16, D7 2x6=12, D8 2x6=12, D9 0x5=0, D10 1x9=9, D11 2x3=6, D12 2x5=10. Sum 239. P = 239 / 3 = 79.7. No tips penalty. Pass (55 or more).
8. **Verdict:** every step passes, so GO. The code gives the same: P 79.67, GO.
9. **Likely views by hand:** use our usual (14,906) and say "Confidence: Low (no idea score picks hits reliably yet)". Do not invent a range; say "range not computed (scored by hand)".

## 11. Sources

1. Report 02, psychology and algorithm (14 Nov 2026): drivers, weights, gates, values, sit test, bands.
2. Lead's design decision 2 (14 Nov 2026): the 7 steps, verdict and order.
3. `model/weights.json` (`prior` block; v1.2, 14 Nov 2026).
4. Model report v1.2 (`m5_v12.md`, 14 Nov 2026): why P sorts.
5. `scripts/tf_model.py` `RULES`, `gate_step`, `demand_level`, `verdict_from_steps`, `order_key` (14 Nov 2026).

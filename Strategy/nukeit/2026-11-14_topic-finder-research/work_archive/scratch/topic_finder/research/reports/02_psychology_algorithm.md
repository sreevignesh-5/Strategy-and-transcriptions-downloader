# Agent 2 report: why people click, watch and share (the scoring brain for the NukeIt topic finder)

Legend: **[E] = EVIDENCE** (number plus source; S-codes are listed in section 9), **[I] = INFERENCE** (my reading). I built on `04_strategists.md` (codes like PGOR, YT26, 04 b8) and `05_market.md` and did not redo them. I also ran two new pieces of my own:
- **(a)** a keyword scan of 8,183 Tamil competitor long videos;
- **(b)** a saturation check on YouTube search, built as a prototype script.

Files are listed in section 9.

---

## 0. The short version

1. [I] People **click** for curiosity, a familiar or loved thing, surprise and a little negativity. They **watch** for a hidden system, a story, stakes and a payoff. They **share** for strong emotions (awe, anger at unfairness, worry), social currency, usefulness and pride. A topic needs all three stages, but different drivers carry each one (evidence in section 1).
2. [E] YouTube ranks on satisfaction, not clicks. Watch time was added in 2012 and views dropped 20% right away. "Valued watchtime" counts only videos that viewers rate 4 or 5 stars in surveys (Goodrow, YouTube blog, 15 Sep 2021 [S26]). So the topic must be able to pay off the click.
3. [E] Title keywords alone predict almost nothing. Across 8,183 Tamil long videos, 15 keyword "drivers" explained **0.4%** of the variation in performance within channels (1.4% in business channels) [S43]. [I] The skill must judge the *idea* with a rubric, not count words.
4. [E] Two Tamil-specific warnings come out of that scan:
   - "Hidden, truth, secret" titles beat the channel's local median (x1.14 in business channels, with a lift in 12 of 14 channels).
   - "Warning, mistake, scam, avoid" titles lose (x0.76, lower in 10 of 14 channels) [S43].
   - [I] Money fear works only inside a who-profits story, never as a tips or warning list.
5. [E] NukeIt's own record fits the model. Every long-form hit maps a whole money system around a mass-emotion object. Every flop was a policy debate, a pity topic or a forecast (IPL 324K, Pepsi family 198K, Who Runs India 107K vs NEET 6K, RTE 4K, Jana Nayagan 9K).
6. [I] The deliverables:
   - **12 drivers** scored 0 to 3, with weights;
   - **4 gates**: fit, safety, data, format;
   - a **12-item value test**;
   - a **saturation check**;
   - a **7-item Sit test** for 10 to 15 minutes;
   - **10 ranked rules**.
   - A post hoc back-test on 9 NukeIt long-forms ranks them almost exactly right (Spearman 0.98). That is a sanity check, not proof.

---

## 1. The "why people watch" model: 12 drivers

### 1.0 How it fits together

| # | Driver (plain name) | Main stage | Long-form weight | Shorts weight | Evidence grade |
|---|---|---|---|---|---|
| D1 | Curiosity gap: "I need to know" | Click, then watch | 11 | 15 | A |
| D2 | Self-relevance: "it's about my stuff" | Click | 12 | 12 | A |
| D3 | Money at stake: "my rupees" | Click | 9 | 8 | A for the theory, mixed in Tamil data |
| D4 | Hidden system: "who really profits" | Watch | 14 | 8 | B+ (theory plus NukeIt data) |
| D5 | Mass passion or familiar object | Click | 12 | 12 | B+ |
| D6 | Surprise, the flip | Click, then share | 8 | 12 | A |
| D7 | High-arousal emotion | Share | 6 | 8 | A |
| D8 | Social currency: "look smart" | Share | 6 | 10 | B |
| D9 | Identity and pride | Share | 5 | 4 | B |
| D10 | Story with people and conflict | Watch | 9 | 5 | B+ |
| D11 | Practical value | Share | 3 | 4 | A in general, weak for NukeIt |
| D12 | Staying power: still wanted on publish day | Timing | 5 | 2 | B |

- [I] Weights add up to 100. They are tuned to NukeIt: the system, self-relevance and mass passion are heavy because the channel's hits all share them; practical value is light (see D11).
- [I] Shorts move weight to curiosity, the flip and social currency, because a Short is one idea with no time to build a system. This fits NukeIt's data [E]: "Why..." standalone Shorts are about 81K typical, and ad-breakdown Shorts have a median of 749K (topic_engine.md).

**Score formula [I]:** Score (0 to 100) = sum of (weight x driver score 0 to 3), divided by 3.

**Gates, checked before scoring [E from the brief and topic_engine.md section 7; I for the thresholds]:**
- **G1 Fit.** D2 must be at least 2. A who-profits story must exist: D4 at least 1, and at least 2 for long-form. A foreign subject needs an Indian or Tamil wallet stake.
- **G2 Safety.**
  - No political side and no policy debate without a money mechanism.
  - No forecast that the event will settle before we publish.
  - No stock tips, fan wars or defamation.
  - Respect faith and tragedy.
- **G3 Data.** The core numbers can be checked against primary sources.
- **G4 Format router.** If D4 is 1 or less, or the whole answer fits in 60 seconds, make it a Short. [E] Shrinkflation Short 1.1M vs long-form 10K; Kinder Joy Short 786K vs long-form 15K.

**Penalty [I]:** subtract 5 points for generic "warning, mistakes or tips" framing (evidence in D3).

**Bands [I, post hoc only]:** 70+ strong; 55 to 69 good; 40 to 54 weak; under 40 drop.

**Confidence [I, from Paddy's outlier rule (04 b1, b2) and Salganik 2006 S32]:**
- **High** confidence needs all three of:
  - a score of 70+;
  - proof of demand: a 3x+ outlier on the same object or format in Tamil, Hindi or English in the last 12 months;
  - a saturation verdict other than SATURATED (section 3).
- Otherwise report Medium or Low. Never "sure".
- [E] In Salganik's 14,341-person music market (8 parallel "worlds"), the best songs rarely did badly and the worst rarely did well, but anything in between was possible. Social influence made success both more unequal and less predictable [S32].

### D1. Curiosity gap: "I need to know"
- **Definition:** the idea holds one clear question the viewer cannot answer yet but feels they almost can.
- **Evidence:**
  - [E] Curiosity is a feeling of deprivation that comes from noticing a gap in what you know. It is intense and short-lived, and it needs a specific question (Loewenstein 1994, *Psychological Bulletin* 116:75-98 [S1]).
  - [E] His triggers: a question or puzzle; a sequence with an unknown ending; a violated expectation; knowing someone else knows; forgotten information. The online copy is an image scan, so this wording comes from the original and was not re-read this session.
  - [E] Curiosity peaks when people have a partial guess (an inverted U with confidence). Curious people paid scarce tokens or waiting time to learn answers, and remembered surprising answers better 1 to 2 weeks later (Kang et al. 2009, *Psychological Science* 20:963-973 [S2]).
  - [E] A curious state also improves memory for unrelated material shown at the same moment (Gruber, Gelman and Ranganath 2014, *Neuron* 84:486-496 [S3]). [I] A curious viewer also absorbs the business lesson we fold in.
  - [E] Demand for an answer rises with the question's importance and salience (Golman and Loewenstein 2018, *Decision* 5(3) [S4]).
  - [E] In thousands of Upworthy A/B headline tests, curiosity built by forward reference ("this is why...") raised click-through (Banerjee and Urminsky, exploratory working paper Jan 2021; published in *Marketing Science* 44(3) 2025 [S7]).
  - [E] Tamil data, 15 business and finance channels: "hidden, truth, secret, mystery, unknown" titles scored x1.14 vs the channel's local median (95% CI 0.99 to 1.30).
    - Median ratio 1.19 vs 0.98.
    - Share of 2x outliers 30% vs 22%.
    - Lift in 12 of 14 channels [S43].
- **How to detect it:**
  - [I] Write the silent question in one Tanglish line. If you cannot, the idea fails D1. [E] The silent-question opener won every 10x repost pair in NukeIt's reels (topic_engine.md section 3.4).
  - [I] Partial-guess test: what would a Tamil viewer guess? Best case: most people have a confident but wrong guess.
  - [I] Importance test: does the answer change how they see something they use?
- **Score 0 to 3:**
  - 0 = no question, or the answer is obvious ("gold rate today");
  - 1 = a question, but vague or remote ("how do bond markets work?");
  - 2 = a clear question that viewers can guess at ("why is Campa suddenly everywhere?");
  - 3 = a clear question where most guesses are wrong and the answer reorders a familiar thing ("if tickets don't pay for IPL, who does?").
- **NukeIt example [E]:** Campa Short 775K; IPL long-form 324K.

### D2. Self-relevance: "it's about my stuff"
- **Definition:** the topic is about something the viewer owns, uses, pays for or loves in their own week.
- **Evidence:**
  - [E] Information tied to the self is remembered better (self-reference effect; meta-analysis of about 129 studies, Symons and Johnson 1997, *Psychological Bulletin* 121:371-394 [S12]).
  - [E] Self-relevant signals break through even without attention (own-name effect, Moray 1959), and personal relevance makes people think harder about a message (Petty and Cacioppo 1979, *JPSP* 37:1915-1926 [S13]).
  - [E] News selection runs on "relevance" (Harcup and O'Neill 2017 [S11]) and "meaningfulness and cultural proximity" (Galtung and Ruge 1965 [S10]). Readers of a local news site chose proximity stories 76% of the time (Schaudt and Carpenter 2009, as cited in S11).
  - [E] Products that daily surroundings keep cueing get word of mouth both at once and over months. Merely "interesting" products get it only at once (Berger and Schwartz 2011, *JMR* 48:869-880, 300+ products [S9]).
  - [E] Caution: saying "you" is not relevance. Headlines that addressed the reader directly got fewer clicks (S7). Tamil business titles with "you/unga" scored x0.94 (CI 0.80 to 1.10) [S43].
- **How to detect it:**
  - [I] How many of 10 Tamil households touch or pay for this at least monthly? 8+ scores 3; 5 to 7 scores 2; one segment scores 1; none scores 0.
  - [I] Is it a daily-trigger object, seen in the shop, on the phone, on TV or on the plate?
- **Score 0 to 3:**
  - 0 = foreign or abstract, no contact [E: NukeIt Dubai 4,444 views, Uber 5,547];
  - 1 = one segment (gamers, traders);
  - 2 = most adults, sometimes (train tickets, credit cards);
  - 3 = almost everyone, often (Pepsi, KFC, a milk packet, mobile recharge, cricket on TV).
- **NukeIt example [E]:** Pepsi/KFC family 198K vs RTE 4K.

### D3. Money at stake: "my rupees"
- **Definition:** the viewer's own money is involved: what they pay, lose or could keep.
- **Evidence:**
  - [E] Losses weigh more than equal gains (Kahneman and Tversky 1979, *Econometrica* 47:263-291 [S14]). A 2024 meta-analysis finds an average loss-aversion ratio of 1.955 (95% interval 1.82 to 2.10) (Brown, Imai, Vieider and Camerer, *JEL* 62:485-516 [S15]).
  - [E] Each extra negative word in an average Upworthy headline raised click-through odds by 2.3%; each positive word lowered them by 1.0%. This came from 12,448 analysed RCTs (Robertson et al. 2023, *Nature Human Behaviour* 7:812-822 [S6]). The effects are small per word.
  - [E] Anxiety-evoking articles had +21% odds per 1 SD of making the NYT most-emailed list (Berger and Milkman 2012 [S5]).
  - [E] Counter-evidence, part 1: "mentions of money" lowered clicks on Upworthy (S7).
  - [E] Counter-evidence, part 2: in Tamil business and finance channels, "warning, mistake, scam, avoid, danger" titles scored x0.76 (CI 0.66 to 0.87, lower in 10 of 14 channels). Personal warning or tips titles had a median of 0.77x, with 16% 2x outliers vs a 23% baseline [S43].
  - [I] So the stake must sit inside a story about a familiar thing and the party that takes the money.
- **How to detect it:**
  - [I] Can you write "you pay ₹X and it goes to Y", with a source?
  - [I] Is the cost hidden or surprising?
  - [I] Apply the penalty for "5 mistakes" or "scam alert" framing.
- **Score 0 to 3:**
  - 0 = no viewer money;
  - 1 = macro money, indirect ("rupee falls");
  - 2 = a cost they knowingly pay (credit card interest);
  - 3 = a cost they pay without knowing, plus who pockets it (the fee inside a "free" thing).
- **NukeIt example [E]:** credit cards 56K (66,813 on search today); "your money" Shorts median 69K.

### D4. Hidden system: "who really profits"
- **Definition:** behind a familiar thing sits a machine of players and money flows the viewer has never seen, and the video can draw that map.
- **Evidence:**
  - [E] Illusion of explanatory depth: people rate their understanding of everyday things (zips, flush toilets) high, and the rating falls once they try to explain (Rozenblit and Keil 2002, *Cognitive Science* 26:521-562 [S17]). [I] Hidden-system topics open an "I thought I knew" gap and pay it off with an explanation.
  - [E] Consumers build and use "persuasion knowledge" about marketers' tactics in order to cope with them (Friestad and Wright 1994, *JCR* 21:1-31 [S18]). [I] This is the science behind the "how brands play with your mind" pillar.
  - [E] People judge profit by fairness: 82% called a snow-shovel price rise from $15 to $20 after a storm unfair (Kahneman, Knetsch and Thaler 1986, *AER* 76:728-741; the 82% figure is from secondary copies [S16]).
  - [E] "Power elite" is a news value (S11).
  - [E] NukeIt's three biggest long-forms each map 5 or more players and the money between them. Single-trick long-forms have a median of 14,826 (topic_engine.md section 2).
  - [E] Tamil case-study veins: FMCG, food and retail 1.91x; local business earnings 1.24x (brief).
- **How to detect it:**
  - [I] Draw the money map. 5+ players, 3+ money arrows and one surprising owner score 3.
  - [I] Ending test: can the video end on "and the one paying is you"?
- **Score 0 to 3:**
  - 0 = opinion or policy, no money machine (NEET 6K);
  - 1 = one trick, such as decoy pricing (make it a Short);
  - 2 = a 2 or 3 player deal (bank, merchant, you);
  - 3 = a multi-player machine with a surprising beneficiary (IPL: BCCI, broadcaster, franchises, sponsors, fans).

### D5. Mass passion or familiar object
- **Definition:** the topic rides on something Tamil people already love or follow: cricket, cinema, gold, festivals, food or iconic brands.
- **Evidence:**
  - [E] News flows to meaningful, culturally close events and famous people (S10).
  - [E] Entertainment was the most common news value among the most-shared stories in Harcup and O'Neill's sample (S11).
  - [E] Familiar plus a little new is liked best: typicality and novelty together predict liking (Hekkert et al. 2003, *British Journal of Psychology* 94:111-124 [S31]).
  - [E] Tamil veins: FMCG 1.91x, autos 1.39x, tech and startups 0.66x (brief).
  - [E] NukeIt: IPL 324K; childhood-brand Shorts, Kinder Joy 786K and Boomer 1.1M.
  - [E] Limits: passion plus a forecast fails (Jana Nayagan 9K). Mass-passion title words alone gave no lift (x1.03, not significant) [S43].
- **How to detect it:**
  - [I] Is the object on the Tamil mass list (IPL/CSK, a Rajini or Vijay release, gold in wedding season, Deepavali, biryani, Aavin)?
  - [I] Would a cricket or cinema fan with zero business interest want it? This is Paddy's core, casual and new viewer test (04 a2).
- **Score 0 to 3:**
  - 0 = niche or unknown;
  - 1 = known to one segment;
  - 2 = a widely known daily brand or service;
  - 3 = a mass passion, at its peak moment.

### D6. Surprise: the flip
- **Definition:** the idea contradicts what viewers believe, inside a world they know ("IPL is not cricket, it is a ₹50,000 crore business").
- **Evidence:**
  - [E] Per 1 SD, surprise gave +14% and interest +25% odds of being most-emailed (S5).
  - [E] Violated expectations trigger curiosity (S1).
  - [E] Surprise ranked second among news values in 711 UK lead stories (S11).
  - [E] Optimal differentiation: among about 27,000 Billboard Hot 100 songs, songs too similar to their peers did worse and moderately distinct ones did better (Askin and Mauskapf 2017, *ASR* 82:910-944 [S30]).
  - [E] Paddy: contradiction beats keywords (04 c8).
- **How to detect it:**
  - [I] Fill in "Everyone thinks X. Actually Y."
  - [I] Y must survive the research (the angle engine in topic_engine.md section 4).
  - [I] If the flip needs three sentences, it is too far.
- **Score 0 to 3:**
  - 0 = no contradiction;
  - 1 = a mildly interesting fact;
  - 2 = a clear flip most people did not know;
  - 3 = a provable flip that overturns a strong belief about a familiar thing.

### D7. High-arousal emotion
- **Definition:** the topic naturally makes people feel awe, anger at unfairness, excitement, amusement or worry, and not sadness or pity.
- **Evidence:**
  - [E] Effect per 1 SD on the odds of making the NYT most-emailed list (6,956 articles; Berger and Milkman 2012, Figure 2 [S5]):

    | Emotion | Odds change |
    |---|---|
    | Anger | +34% |
    | Awe | +30% |
    | Anxiety | +21% |
    | Sadness | minus 16% |

  - [E] Their lab studies showed that arousal is what drives the sharing.
  - [E] Each moral-emotional word raised retweets by about 20% (563,312 tweets; Brady et al. 2017, *PNAS* 114:7313-7318 [S22]).
  - [E] YouTube video ads: emotional and dramatic ads were shared more, information-focused ads less, and early heavy branding cut sharing (Tellis et al. 2019, *Journal of Marketing* 83(4) [S21]).
  - [E] Clicks differ from shares. On Upworthy, sadness words slightly raised clicks, anger had no effect, and joy and fear lowered clicks (S6). [I] A pity topic can get a click but not a share or a finish.
- **How to detect it:**
  - [I] Name the feeling the viewer will say out loud: "semma!" (awe), "ivlo kollaya?" (anger at unfair profit), "bayama irukku" (worry), or a laugh.
  - [I] If the main feeling is "paavam" (pity), score it low.
- **Score 0 to 3:**
  - 0 = flat, or pity;
  - 1 = mild interest;
  - 2 = one clear high-arousal emotion;
  - 3 = strong awe or fairness anger that the facts support.
- **NukeIt example [E]:** RTE 4K (pity) vs Pepsi family 198K (awe at concentration).

### D8. Social currency: "look smart"
- **Definition:** retelling it makes the viewer look smart, early or in the know.
- **Evidence:**
  - [E] Social currency and practical value are two of Berger's six STEPPS levers (*Contagious* 2013, summarised in 04 section 1.3).
  - [E] Practical value +30% and interest +25% odds of being most-emailed (S5).
  - [E] "Shareability" is a modern news value (S11).
  - [E] In India, people share to validate identity and out of duty; "validation of identity trumps verification of the fact" (BBC 2018 study: 40 interviews and about 1,000 WhatsApp forwards [S39]).
- **How to detect it:**
  - [I] Write the one-line "did you know" a viewer would send to the family WhatsApp group.
  - [I] If it needs a chart to make sense, score it lower.
- **Score 0 to 3:**
  - 0 = nothing to retell;
  - 1 = only a specialist would retell it;
  - 2 = a good fact;
  - 3 = a jaw-drop line anyone can repeat in one breath.
- **NukeIt example [E]:** "One family controls Pepsi and KFC in India", 198K.

### D9. Identity and pride
- **Definition:** it touches who the viewer is (Tamil, Indian, middle-class, underdog) and lets them feel proud or seen.
- **Evidence:**
  - [E] Social identity theory (Tajfel and Turner 1979 [S24]).
  - [E] Underdog brand stories (disadvantage plus determination) raised purchase intent and loyalty; 71% chose the underdog brand in one choice task (Paharia et al. 2011, *JCR* 37:775-790 [S20]).
  - [E] Moral-emotional content spreads mostly within groups (S22).
  - [E] Tamil devotion to the language, *tamilpparru* (Ramaswamy 1997 [S41]).
  - [E] Caution: in 2.7M political posts, each word about the out-group raised the odds of a share by 67% (Rathje et al. 2021, *PNAS* 118(26) [S23]). [I] This is fast reach but toxic and risky; Tamil Nadu has arrested political YouTubers (05 section 6).
- **How to detect it:**
  - [I] Is there a Tamil or Indian hero, company or underdog, or a "namma" stake?
  - [I] Does the pride come without attacking another group?
- **Score 0 to 3:**
  - 0 = none;
  - 1 = an Indian angle;
  - 2 = a clear Tamil or underdog angle;
  - 3 = a Tamil pride story that needs no enemy.
- **Tamil example [E]:** Mr.Tamilan "Murugappa Group: India's SILENT Billion $ Empire", 381K. Tamil Nadu place words in titles were mixed (x1.05, CI 0.71 to 1.53) [S43]. [I] Pride is an angle, not a guarantee.

### D10. Story with people and conflict
- **Definition:** real people with goals, a struggle and a turn: rise and fall, rivals, a family empire, a gamble.
- **Evidence:**
  - [E] People absorbed in a story are moved more by it (narrative transportation; Green and Brock 2000, *JPSP* 79:701-721 [S19]).
  - [E] Headlines implying social stories about individuals raised clicks (S7).
  - [E] Drama and conflict are news values (S11), and dramatic elements raised ad sharing (S21).
  - [E] Tamil rise-and-fall vein: 1.52x (brief).
  - [E] Mr.Tamilan: "The Small Mistake That Killed Nirma" 4.8M; Dabbawala 2.1M [S43 data].
- **How to detect it:** [I] Name the protagonist, the obstacle or rival, and the turning point.
- **Score 0 to 3:**
  - 0 = no people;
  - 1 = a faceless institution;
  - 2 = named people with a goal;
  - 3 = named people plus a dramatic turn (collapse, comeback, family split).

### D11. Practical value
- **Definition:** the viewer can use it to save money, choose better or avoid a trap.
- **Evidence:**
  - [E] Practical value +30% odds of being most-emailed (S5).
  - [E] Uses and gratifications: people pick media to meet needs for information, identity, social connection and entertainment (Katz, Blumler and Gurevitch 1973; McQuail's typology [S25]).
  - [E] Among 1,143 YouTube users, relaxing entertainment was the strongest predictor of liking and disliking videos (Khan 2017, *Computers in Human Behavior* 66:236-247 [S25]).
  - [E] In Tamil business channels, how-to and tips titles scored x1.01 (not significant), and warning-tips titles had a median of 0.77x [S43].
- **How to detect it:** [I] For NukeIt this is a bonus at the end ("next time you swipe, check this"), not the core. Tips channels already own pure advice.
- **Score 0 to 3:**
  - 0 = none;
  - 1 = general awareness;
  - 2 = one clear action;
  - 3 = a rupee decision they will make soon.

### D12. Staying power: still wanted on publish day (1 to 2 weeks later)
- **Definition:** interest will still be high 7 to 14 days after we pick the topic.
- **Evidence:**
  - [E] Crane and Sornette 2008 studied nearly 5M YouTube videos (*PNAS* 105:15649-15653 [S28]). About 90% showed no burst at all. Bursts fell into three classes:

    | Burst type | Paper's label | Decay exponent p | Average views |
    |---|---|---|---|
    | Outside shock that does not spread | "junk" | about 1.4 (fast) | 16,524 |
    | Outside shock that spreads | "quality" | about 0.6 | not given |
    | Word of mouth | "viral" | about 0.2 | 33,693 |

  - [I] My arithmetic on those exponents, with daily views measured against the day after the peak:
    - A non-spreading shock is down to about 7% by day 7 and about 2.5% by day 14.
    - A spreading one is still at about 31% on day 7 and 21% on day 14.
    - These are 2007 YouTube view curves, used here only as an analogy for topic interest.
  - [E] Attention decays in two phases: fast "people talking" memory, then slow "recorded" memory (Candia et al. 2019, *Nature Human Behaviour* 3:82-91 [S29]).
  - [E] Cued, visible objects keep word of mouth going; merely interesting ones do not (S9).
  - [E] Todd: early in a trend, demand is high and supply is low (04 b8).
  - [E] NukeIt's two biggest 2026 videos were posted while the whole state was talking about the subject (topic_engine.md section 5). The Jana Nayagan forecast, posted 2 days before release, got 8,354 views.
- **How to detect it:**
  - [I] Label the peg type:
    - (a) a scheduled event inside the publish window (IPL auction, Budget, Deepavali sales);
    - (b) an ongoing saga with its next milestone after the publish date;
    - (c) shock news;
    - (d) timeless, with a daily trigger.
  - [I] Ask: would the title still make sense on publish day plus 30?
  - [I] Re-check the trend and saturation 2 days before publishing.
- **Score 0 to 3:**
  - 0 = a one-day shock, or a forecast that will be settled before publish;
  - 1 = shock news that needs a timeless reframe;
  - 2 = timeless with a daily trigger (the Pepsi family);
  - 3 = a scheduled peak or a live saga inside the publish window.

### 1.13 Post hoc check on NukeIt's 9 long-forms (my scoring, done knowing the outcomes)

| Video | Views | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 | Score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IPL ₹50,000 crore business | 324K | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 3 | 2 | 2 | 0 | 3 | 87 |
| One family controls Pepsi/KFC | 198K | 3 | 3 | 1 | 3 | 2 | 3 | 2 | 3 | 0 | 2 | 0 | 2 | 75 |
| Who really runs India | 107K | 3 | 2 | 1 | 3 | 2 | 2 | 2 | 2 | 1 | 2 | 0 | 2 | 68 |
| GTA 6 strategy | 59K | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 0 | 1 | 0 | 3 | 57 |
| How credit cards really work | 56K | 2 | 3 | 3 | 3 | 1 | 2 | 1 | 2 | 0 | 1 | 2 | 2 | 66 |
| IRCTC who profits | 30K | 2 | 2 | 2 | 3 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 52 |
| Jana Nayagan box office forecast | 9K | 2 | 2 | 0 | 1 | 3 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 47 (fails G2) |
| NEET protest | 6K | 1 | 2 | 1 | 1 | 1 | 0 | 2 | 1 | 2 | 1 | 0 | 1 | 37 (fails G2) |
| RTE rich and poor kids | 4K | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 26 |

- [I] Spearman rank correlation 0.98. Only GTA 6 and credit cards swap places. This is a sanity check and is biased, because I knew the views.
- [I] The real test: let the skill score Tamil, Hindi and English outliers and flops blind, using the competitor data from the other agents.

### 1.14 What 8,183 Tamil videos say about title words (new analysis)

[E] **Method:**
- 30 Tamil channels: 15 business or finance, 15 general explainer.
- Long videos of 4 minutes or more, at least 21 days old.
- Each video is compared with the median of the same channel's 20 nearest uploads in time, so channel growth eras do not confound the result.
- Channel fixed effects, with 95% CIs clustered by channel.
- Channel self-tags (for example "Mr.Tamilan case study") were stripped before tagging.

| Title words | Business/finance effect (95% CI) | Channels consistent | All channels |
|---|---|---|---|
| Hidden, truth, secret, mystery | x1.14 (0.99 to 1.30) | lift in 12 of 14 | x1.08 (1.00 to 1.16) |
| Warning, mistake, scam, avoid | **x0.76 (0.66 to 0.87)** | lower in 10 of 14 | x0.88 (0.79 to 0.98) |
| Shock, 😱, weird | x0.75 (0.57 to 0.99) | lower in 7 of 8 | x0.92 (not significant) |
| You, your, unga | x0.94 (not significant) | | x0.97 (not significant) |
| Money words (₹, crore, salary) | x1.01 (not significant) | | x1.00 (not significant) |
| News peg (2026, new, budget) | x0.97 (not significant) | | x0.96 (not significant) |

- [E] Variance explained by all 15 keyword drivers: 0.4% (all channels) and 1.4% (business). Piling up more driver words does not help: median ratio 0.98 with 0 words, 1.04 with 2, 0.95 with 4, 0.86 with 6 (n=33).
- [I] A keyword scorer would be useless. The rubric must judge the idea, and title words are only packaging.

---

## 2. "Value for viewer" taxonomy (what the viewer walks away with)

[I] Rule: a long-form topic should deliver at least 3 of these values, and one of them must be V1 or V2, which is NukeIt's promise.

| Value | Test (passes if...) | Strong example | Weak example | Drivers | Evidence |
|---|---|---|---|---|---|
| V1 Understand what I always wondered | 7 of 10 Tamil friends say "yes, why is that?" and cannot explain it | How credit cards really work | Bond market basics | D1, D4 | [E] S17, S1; 76% of Indian Gen Z go to YouTube to find out more when something happens (SmithGeiger for YouTube, Apr 2025 [S34]) |
| V2 See the hidden game (who profits, brand tricks) | After watching, they will spot the trick next time in the shop or app | Marketing-trick Shorts median 91K; Apple store 789K | A brand history timeline | D4, D6 | [E] S18; topic_engine.md |
| V3 Avoid a loss | A specific loss this month, tied to a party that profits (not a generic alert) | Fee hidden in a "free" offer | "Top 9 insurance mistakes" | D3 | [E] S14, S15; Tamil warning titles 0.76x [S43] |
| V4 Save or gain money | You can name the rupee amount and the action | Pick the right plan before a price hike | "Save money tips" | D11 | [E] S5; weak in Tamil data [S43] |
| V5 Look smart to friends | A one-breath "did you know" line exists | One family owns Pepsi and KFC | Needs a chart to explain | D8 | [E] S5, S39 |
| V6 Feel proud | A Tamil or Indian hero or underdog, no enemy needed | A TN company beating giants | Pride by insulting another state | D9 | [E] S20, S41; caution S23 |
| V7 Feel justice | Someone profits unfairly from people like them, provable and not partisan | Who takes the extra on your ticket | Party blame | D4, D7 | [E] S16, S5 (anger +34%) |
| V8 Feel awe at scale | A number that drops jaws once made concrete (per match, per day) | IPL ₹50,000 crore | A big number with no comparison | D7, D6 | [E] S5 (awe +30%); "magnitude" news value S11 |
| V9 Enjoy a story | Protagonist, struggle, turn | Rise and fall of a brand | A list of facts | D10 | [E] S19; rise and fall 1.52x |
| V10 Stay in the loop | The state is talking now and will be in 2 weeks | Mid-IPL-season money story | A one-day viral clip | D12 | [E] S28, S34 |
| V11 Decide something soon | A purchase or choice in the next month | Deepavali gold, wedding season | "Someday" planning | D3, D11 | [E] S9 (triggers) |
| V12 Relax and be entertained | Fun even with no lesson (nostalgia, amusement) | Kinder Joy Short 786K | Dry explainer | D7, D5 | [E] S25 (relaxing entertainment drove likes); entertainment top among shared stories S11 |

---

## 3. Saturation: is the topic overdone?

### 3.1 What the evidence says
- [E] YouTube's own definition: a "content gap" is when "viewers can't find enough quality search results" for a search. That covers no results, no exact match, or no relevant or high-quality videos (YouTube Help, Trends tab, answer 11962757 [S33]).
- [E] Early in a trend, demand is high and supply is low (Todd, 04 b8).
- [E] Moderate distinctiveness wins (S30, S31).
- [I] So a crowded topic is not dead if our *question* is different, or if the existing supply is low quality.
- [E] Crowded cultural markets are winner-take-most and unpredictable (S32). [I] Entering late with the same answer as the leader is the worst position.

### 3.2 The practical check the skill can run
[I] The prototype is `saturation_check.py` (2 requests per topic, cached, 6 s apart). Steps:
1. Search 3 forms of the topic: English plus "tamil", Tamil script, and Tanglish. Read the top 40 by relevance, plus top 40 with the "this year" filter (`sp=EgIIBQ%3D%3D`). Keep long-form only (3 minutes or more).
2. Keep on-topic results only (the title contains the core entity word).
3. Measure:
   - Tamil long videos and distinct channels;
   - median and maximum views;
   - the number of videos with 100K+ views;
   - whether NukeIt already has one.
4. Quality discount: count tiny or faceless channels (very low views for their age) as weak supply.
5. Angle overlap: word overlap between our planned title and the top 20 titles. Over 0.6 means "same answer".
6. Outside proof: the same search in English and Hindi. A 3x outlier there with few Tamil videos means a route-3 gap.

### 3.3 Verdicts

| Verdict | Signal | Action |
|---|---|---|
| OPEN GAP | 3 or fewer on-topic Tamil long videos, with proof elsewhere | Go. Strongest case |
| CROWDED | Many Tamil videos, mostly older or low quality, demand proven | Go only with a new question (who profits vs how to use) or a bigger system |
| HOT | Fresh Tamil videos still pulling 100K+ | Go fast with a clearly different angle, or skip |
| SATURATED | 8+ fresh Tamil videos with a median under 20K | Only a new question, packaged very differently, can work. Usually skip |
| DEAD | Few fresh videos, and old ones also weak | No demand. Skip |

### 3.4 When a crowded topic still works [I, built on E]
- **A different question.** "How credit cards really work, who profits" vs "should you use a credit card". [E] On the credit card search, 29 Tamil long videos this year had a median of only 4,861 views, while the two system-angle videos led: Epaphra's "How Credit Cards Really Work" with 239,594 and NukeIt's with 66,813.
- **A bigger system than the one-trick versions.**
- **A fresh peg** that makes old videos feel outdated.
- **Low-quality supply.** [E] The Aavin search showed tiny business channels with 4, 309 and 1,456 views among the top 5, and 2 of the top 5 were franchise how-to videos, a different intent.
- **Better packaging** (04 c1 to c8).

### 3.5 Test runs (14 Nov 2026) [E]

| Query | Relevance results: Tamil videos, median views, 100K+ | This year: Tamil videos, median views, maximum | Verdict |
|---|---|---|---|
| credit card tamil | 30, 32,408, 8 videos | 29, 4,861, max 239,594 | SATURATED for generic angles |
| aavin business model tamil | 27, 9,723, 1 video | 17, 27,266, max 767,108 | CROWDED |
| IPL business model tamil | 25, 666, 2 videos | 12, 24,840, max 324,509 (NukeIt) | CROWDED (NukeIt owns it) |

[I] The thresholds are a first guess; the skill builders should calibrate them on known hits and misses.

---

## 4. What makes a topic hold viewers for 10 to 15 minutes (topic level)

The Sit test has 7 checks, each scored 0 to 3. [I] 14 out of 21 or more suits 10 to 15 minutes; 10 to 13 suits 6 to 9 minutes; under 10 means make a Short.

| Check | Scores 3 when... | Evidence |
|---|---|---|
| S1 Question ladder | 5+ linked sub-questions, each answer opening the next | [E] Curiosity is short-lived and needs fresh gaps (S1); "a story is a chain of questions" (Samir, 04 d5) |
| S2 System size | 5+ players and 3+ money flows | [E] NukeIt's top 3 vs single tricks (median 14,826) |
| S3 Stake moments | 3+ points where the viewer's rupees or identity are at stake | [E] Paddy on stakes (04 d6); S14 |
| S4 A twist exists | A provable reversal is available for the middle | [E] S5 (surprise); S1 (violated expectations); MrBeast handbook re-engagement (04 d8) |
| S5 Characters and conflict | Named people and a dramatic turn | [E] S19; S21; rise and fall 1.52x |
| S6 Data density | 8+ checkable numbers or visual moments | [E] Audio-visuals and infographics as a news value (S11); clarity is production value (04 e1, e5) |
| S7 Personal payoff | The viewer leaves with a new way to see or act | [E] Valued watchtime counts only 4 to 5 star ratings (S26); YouTube's ranker learns satisfaction objectives as well as engagement (Zhao et al. 2019, RecSys [S27]) |

- [I] IPL scores about 18 of 21; RTE about 7.
- [E] TV favours this kind of topic: over half of YouTube TV watch time in India is on videos of 21+ minutes (05 fact 5).

---

## 5. Indian and Tamil specifics that change the weights

| Fact | Source | Weight change |
|---|---|---|
| 57% prefer regional-language content; Tamil had the highest internet adoption in 2016 (42%) | [E] 05 section 1 | [I] Keep Tamil-first; raise D9 pride from about 3 (generic) to 5 |
| 77% of online Indian Gen Z (14 to 24) watched translated content in the last 12 months; 76% go to YouTube when something happens | [E] SmithGeiger for YouTube, Apr 2025, via the Google India blog, 8 Dec 2025 [S34] | [I] Route 3 (world stories) is viable if re-angled; "what is really going on" (V1) gets high weight |
| Trust in news 39%; 52% avoid news sometimes or often (English-speaking sample) | [E] Reuters DNR 2026 India, 16 Jun 2026 [S35] | [I] Policy and politics stay a gate; neutral, sourced explanation is an asset |
| Households hold 77% of wealth in real estate, 11% in gold, 5% in financial assets | [E] RBI Household Finance Committee 2017 [S36] | [I] Raise D3 for gold, property and loan topics |
| South India is 40% of India's jewellery demand | [E] WGC [S37] | [I] Gold in Deepavali and wedding season scores 3 on D5 |
| Weddings work as status signals (800 households, rural Karnataka) | [E] Bloch, Rao and Desai 2004, *JHR* 39:675-695 [S38] | [I] Social-comparison topics (wedding economy, gold, cars) get extra pull |
| Identity-driven WhatsApp sharing | [E] BBC 2018 [S39] | [I] Raise D8 and D9; accuracy becomes a gate (G3) |
| FY25: 23,953 bank fraud cases; card and internet frauds the biggest group by count (13,516) | [E] RBI annual report via Scroll and Deccan Herald, May 2025 [S40] | [I] Fear is real, but Tamil warning titles lose (0.76x [S43]); keep fear inside who-profits stories |
| Arrests of political YouTubers in Tamil Nadu; NEET 6K, RTE 4K | [E] 05 section 6; brief | [I] Politics stays a gate, not a weight |
| Faceless AI channels: big raw views, very low like rates | [E] brief; Aavin search [S43] | [I] Discount them in saturation; a human, sourced host is the edge |
| Practical-tips content does not outperform in Tamil finance channels | [E] S43 | [I] D11 goes down from about 8 (generic) to 3 |

---

## 6. The 10 strongest rules for picking a topic (ranked)

1. **Start from something Tamils own, use, love or fear losing.** Self-relevance is the entry ticket, but put it in the topic, not in the word "you". [E] S12, S13, S10, S11, S9; S7 and S43 on "you"; NukeIt hits vs misses.
2. **Prove demand before you commit.** Look for a 3x+ outlier on the same object or format in Tamil, Hindi or English, and report confidence bands, not promises. [E] Paddy (04 b1, b2); S32.
3. **Long-form needs a hidden system with many players and money, plus a payoff.** If it fits in 60 seconds, make it a Short. [E] S17, S18, S26, S27; NukeIt top 3; the Shrinkflation and Kinder pairs.
4. **Hold one real open question in the curiosity sweet spot**, where viewers have a guess that is likely wrong. [E] S1, S2, S3, S4, S7; Tamil "hidden truth" titles x1.14 [S43].
5. **Choose high-arousal feelings** (awe at scale, anger at unfair profit, worry). Avoid pity and sadness topics. [E] S5 (+34%, +30%, +21%, minus 16%); S22; S16; RTE 4K.
6. **Put the money stake inside the story, never as a warning or tips list.** [E] S14, S15, S6; Tamil warning titles x0.76; money mentions cut clicks (S7).
7. **Familiar but flipped.** Contradict a belief about a known thing, and win a crowded topic with a different question. [E] S5 (surprise, interest), S30, S31, S33; the credit card search.
8. **Check staying power and never forecast.** Use scheduled peaks, live sagas or daily-trigger objects; a pure news shock fades within days. [E] S28, S29, S9; Jana Nayagan 8,354.
9. **Make it retellable, and let Tamils feel proud without an enemy or a party.** [E] S5, S11, S39, S20, S23; Tamil Nadu arrests; NEET 6K.
10. **Score the whole idea with a rubric, not title keywords.** [E] 15 keyword drivers explain 0.4% of Tamil performance [S43]; the prior literature gave unreliable directions for headline effects (S7).

---

## 7. How strategists' habits map to the drivers [E from 04, mapping I]

| Strategist habit | Where it sits in this model |
|---|---|
| Idea sets the ceiling; find outliers (Paddy) | Confidence rule and rule 2 |
| Core, casual and new viewer test (Paddy, Todd) | D2 and D5 |
| Glance test; can it be titled and thumbnailed? | D1, D6, D8 |
| "Be a magician": import proven formats | Saturation section, route 3 |
| A "concept worth teaching" (Think School) | D4 |
| Satisfaction as the north star (Todd, Rene, S26) | Sit test S7 |
| "I Survived" beats "I Spent" (MrBeast handbook) | D3 and D10 |
| Clickbait that delivers vs clickbait that misleads (Veritasium, "Clickbait is Unreasonably Effective", Aug 2021, https://www.youtube.com/watch?v=S2xHZPH5Sng) | Payoff gate |

---

## 8. Caveats
- [I] Most experimental evidence comes from Western text and headline settings (NYT, Upworthy, Twitter), not Tamil video. Word-level effects are small.
- [I] The Banerjee and Urminsky findings come from the exploratory 2021 working paper; the authors say the final results may differ.
- [I] The Tamil scan is correlational and keyword-based. The NukeIt back-test is post hoc.
- [I] Several figures came through secondary copies and are marked as such: the 82% snow-shovel result, the 71% underdog choice, the BBC 2018 study, and the RBI fraud numbers.
- [I] Loewenstein's list of triggers was not re-read, because the online copy is an image scan.
- [I] No Tamil-specific study of content preference was found beyond the market facts in 05.

---

## 9. Files and sources

**Files** (code and data, in `<work folder>/research/`):
- `driver_scan_load.py`
- `driver_scan.py`
- `tamil_longform_all.csv`
- `driver_scan_tagged.csv`
- `driver_scan_results.tsv`
- `saturation_check.py`
- `sat_cache.json`
- `pdf2txt.py`
- `papers/berger_milkman.txt`
- `papers/harcup_oneill.txt`
- `papers/banerjee_urminsky.txt`

**Sources:**
- S1 Loewenstein 1994, https://stafforini.com/works/loewenstein-1994-psychology-curiosity-review/ ; scan: https://www.cmu.edu/dietrich/sds/docs/loewenstein/PsychofCuriosity.pdf
- S2 Kang et al. 2009, https://pubmed.ncbi.nlm.nih.gov/19619181/
- S3 Gruber et al. 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC4252494
- S4 Golman and Loewenstein 2018, https://www.cmu.edu/dietrich/sds/docs/golman/Information%20Gaps--Golman%20and%20Loewenstein.pdf
- S5 Berger and Milkman 2012, https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf (numbers read from Figure 2)
- S6 Robertson et al. 2023, https://pmc.ncbi.nlm.nih.gov/articles/PMC10202797/
- S7 Banerjee and Urminsky, https://home.uchicago.edu/ourminsky/Banerjee_Urminsky_Headlines.pdf ; published version https://pubsonline.informs.org/doi/10.1287/mksc.2021.0018
- S9 Berger and Schwartz 2011, https://faculty.wharton.upenn.edu/wp-content/uploads/2011/10/BzzAgent.pdf
- S10 Galtung and Ruge 1965, DOI 10.1177/002234336500200104
- S11 Harcup and O'Neill 2017, https://eprints.whiterose.ac.uk/id/eprint/95423/
- S12 Symons and Johnson 1997, https://digitalcommons.lib.uconn.edu/chip_docs/9
- S13 Moray 1959 and Petty and Cacioppo 1979 (classic citations, not fetched)
- S14 Kahneman and Tversky 1979 (classic citation, not fetched)
- S15 Brown et al. 2024, https://econpapers.repec.org/RePEc:aea:jeclit:v:62:y:2024:i:2:p:485-516
- S16 Kahneman, Knetsch and Thaler 1986, https://eml.berkeley.edu/~saez/course131/Kahneman-FairnessConstraintProfit-1986.pdf
- S17 Rozenblit and Keil 2002 (*Cognitive Science* 26:521-562)
- S18 Friestad and Wright 1994, https://ideas.repec.org/a/oup/jconrs/v21y1994i1p1-31.html
- S19 Green and Brock 2000 (*JPSP* 79:701-721)
- S20 Paharia et al. 2011, https://econpapers.repec.org/RePEc:oup:jconrs:doi:10.1086/656219 ; 71% figure: https://sciencedaily.com/releases/2010/07/100720123710.htm
- S21 Tellis et al. 2019, https://www.ama.org/research-insights/research-insight-what-drives-sharing-of-digital-content/
- S22 Brady et al. 2017, https://pmc.ncbi.nlm.nih.gov/articles/PMC5514704
- S23 Rathje et al. 2021, https://pmc.ncbi.nlm.nih.gov/articles/8256037
- S24 Tajfel and Turner 1979; Festinger 1954 (classic citations)
- S25 Katz, Blumler and Gurevitch 1973; Khan 2017, *Computers in Human Behavior* 66:236-247
- S26 Goodrow, YouTube blog, 15 Sep 2021, https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/
- S27 Zhao et al. 2019, https://research.google/pubs/recommending-what-video-to-watch-next-a-multitask-ranking-system/
- S28 Crane and Sornette 2008, https://ar5iv.labs.arxiv.org/html/0803.2189
- S29 Candia et al. 2019, https://par.nsf.gov/servlets/purl/10124838
- S30 Askin and Mauskapf 2017, https://business.columbia.edu/faculty/research/what-makes-popular-culture-popular-product-features-and-optimal-differentiation
- S31 Hekkert et al. 2003, https://research.vu.nl/en/publications/most-advanced-yet-acceptable-typicality-and-novelty-as-joint-pred/
- S32 Salganik, Dodds and Watts 2006, https://www.cs.toronto.edu/~bor/303s19/docs/salganik_dodds_watts.pdf
- S33 YouTube Help, Trends tab and content gaps, https://support.google.com/youtube/answer/11962757 (accessed 14 Nov 2026)
- S34 Google India blog, 8 Dec 2025, https://blog.google/intl/en-in/products/platforms/2025s-biggest-trends-on-youtube-that-gave-india-a-new-shared-vernacular/
- S35 Reuters Institute DNR 2026 India, https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/india
- S36 RBI Household Finance Committee 2017, https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=877
- S37 WGC regional demand, https://gold.org/goldhub/research/jewellery-demand-and-trade-india-gold-market-series/17661
- S38 Bloch, Rao and Desai 2004, https://jhr.uwpress.org/content/39/3/675
- S39 BBC 2018 study, via BoomLive summary: https://boomlive.in/why-indians-share-fake-news-10-things-to-know-from-the-bbc-study
- S40 RBI FY25 fraud figures, via Deccan Herald: https://www.deccanherald.com/amp/story/business%2Fbank-frauds-value-trebles-to-over-rs-36000-crore-3563349
- S41 Ramaswamy 1997, https://www.ucpress.edu/books/passions-of-the-tongue/paper
- S43 This run's Tamil keyword scan and saturation search (files above)
- Repo files: `Strategy/nukeit/2026-11-11_growth-strategy/research/04_strategists.md` and `05_market.md`; `.claude/skills/nukeit-research/references/topic_engine.md`; `channels/nukeit/playbook/topic_selection_method.md`

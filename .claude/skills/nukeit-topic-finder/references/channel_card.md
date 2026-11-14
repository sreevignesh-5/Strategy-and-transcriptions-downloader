# NukeIt channel card (read at Step 1, Fit)

Who we are, what we make, and what we never make. Built on 14 Nov 2026 from the newest strategy pages (`Strategy/nukeit/2026-11-11_growth-strategy/`, founder page of 14 Nov 2026) and the topic finder research reports 01 (our own videos) and 02 (psychology). Labels: **EVIDENCE** = a number with a source and date. **JUDGMENT** = our reading.

Contents: 1 Niche and promise. 2 The 4 pillars. 3 The 3 routes. 4 Topic filter and auto-reject. 5 Cadence and our usual views. 6 Hits and misses. 7 What makes a long video work. 8 Value types. 9 Competitor topic veins and white space. 10 Title templates. 11 Sources.

## 1. Niche and promise

- **Niche:** business and marketing, explained through stories.
- **Promise:** we show Tamil people who really profits from the things they buy, use and love, and how brands play with their minds.
- **For:** ordinary Tamil viewers, not business students.
- **Style:** Tanglish, real hosts (Prabha and Swetha in our scripts), real proof (bills, shop owners, factories).
- **Every video ends on:** "and the one paying is you".
- Money is inside every video ("who profits"). We never give money advice. AI comes in only when it touches the viewer's money or daily life.

## 2. The 4 pillars (starting mix, adjusted after day 90)

| Code | Pillar | Share of long videos | What fits |
|---|---|---|---|
| P1 | Business stories and models | 35% | Hidden owners, big money maps, brands in trouble, Tamil Nadu companies |
| P2 | Marketing and consumer psychology | 25% | "Why brands do this to you". Our main lane for Shorts. Nobody in Tamil owns it |
| P3 | Industry deep dives (money systems) | 25% | Banks, cards, UPI, trains, "where your ₹100 goes", inside Tamil Nadu businesses |
| P4 | Trending | 15% | Only when it hits the wallet or a mass Tamil passion: gold, IPL, Budget, festival sales |

A topic with no pillar (`pillar: "none"`) fails Step 1.

## 3. The 3 routes (every Job A run looks on all 3)

| Code | Route on the page | What it means | Example |
|---|---|---|---|
| R1 | Tamil Nadu | The subject is in Tamil Nadu itself | Arun Ice Cream vs Aavin; a Chennai tea shop's money; TASMAC |
| R2 | India to Tamil | An India story told with a Tamil wallet or place | IPL (CSK as Team A); credit cards; IRCTC |
| R3 | World to Tamil | A world story brought to Tamil viewers | GTA 6 pricing; one family behind Pepsi and KFC in India |

- **R3 needs a wallet stake.** A world story must touch Indian or Tamil viewers' money or daily life (`wallet_stake: true`). With no stake it fails Step 1 and G1. JUDGMENT: the views model was trained with "R3 = no Indian stake", so the scorer passes an R3 topic with a stake to the model as R2.
- **EVIDENCE (report 01, long videos to 11 Nov 2026):** route alone does not predict views. Median views: India to Tamil 14,326 (9 videos), World to Tamil 39,921 (4), Tamil Nadu direct 8,550 (1, a forecast). All 3 routes have hits. The type of topic decides.
- **EVIDENCE (report 01, Shorts):** Tamil Nadu direct Shorts median about 2 lakh (8 Shorts, mostly 2025); universal 90,334 (33); India 78,665 (34); foreign 55,000 (55). In 2026 foreign subjects are lowest (46,076, 28 Shorts).
- If a route has no idea that passes, the page says so ("World to Tamil: nothing today (why)"). Never force a route.

## 4. Topic filter and auto-reject

**The 5-question topic filter (all 5 must be yes; Automations/BACKLOG.md #7, from the growth plan).** These are the `fit.five_questions` keys in `candidates.json`:

| Key | Question |
|---|---|
| `buy_use_love_fear` | Is it something Tamils buy, use, love or fear losing? |
| `who_profits_3_players` | Is there a hidden "who profits" system with 3 or more players? |
| `rupee_or_data_shock` | Is there a rupee or data shock for the first 10 seconds? |
| `provable` | Can we prove it with sources, bills or access? |
| `new_angle` | Is it a new angle, not the crowded list (Tata Nano, Dabbawala, Maruti)? |

**Auto-reject (founder page and BACKLOG #7), and where the scorer checks it:**

| Reject | Checked at | Field |
|---|---|---|
| Foreign or unknown subject with no Indian or Tamil wallet stake | Step 1 | `fit.foreign_or_unknown` with `wallet_stake: false` |
| Pure tech (no wallet link) | Step 1 | `fit.pure_tech` |
| A repeat of our own video without a clearly new angle | Step 1 | `fit.repeat_of`, `fit.new_angle_on_repeat` |
| Politics or taking a political side | Step 2, G2 | `safety.political_side` |
| A policy debate with no money system behind it | Step 2, G2 | `flags.policy_or_politics_debate` with D4 of 1 or less |
| A forecast the event will settle | Step 2, G2 | `flags.forecast` |
| Stock tips, fan wars, defamation, hurting faith or a tragedy's victims | Step 2, G2 | `safety.*` |

**DO NOT PITCH list:** `references/do_not_pitch.md` (generated from the live backlog; in the repo read `channels/nukeit/research/longform_topic_backlog.md` instead). Report 01 adds: Diwali omni-bus fares (the founder's own example), box-office forecasts or fights, NEET, RTE, freebies, party tags, one-trick ideas as long videos, foreign founder biographies, macro or economist topics without the viewer's object, quiz long videos, anything already in the pipeline.

## 5. Cadence and our usual views

- **Cadence (user's call, 14 Nov 2026):** 5 to 6 long videos a month, 10 to 15 minutes each, at least 1 every week; 4 standalone Shorts a week; at most 1 teaser Short per long video.
- **Lead time:** writing, shooting and editing take 1 to 2 weeks, so a NOW topic must still be wanted on the publish date (Step 3).
- **Our usual long video (the model's default):** 14,906 views, the median of our 15 long videos (EVIDENCE, YouTube, 11 Nov 2026).
- **Our last 4 long videos:** about 43K typical (median 42,960 for long videos in the 90 days to 11 Nov 2026; 2 of the 4 were under 30 days old).
- **Our usual Short (the model's default):** 45,419 views, the median of the 15 newest standalone Shorts that are 14 days old or more (EVIDENCE, 11 Nov 2026). The newest 13 Shorts, promos included, sit at about 11K (the Shorts drop the strategy wants to fix).
- **Day-90 targets (founder page, 14 Nov 2026):** typical long video 30K or more; typical standalone Short 50K or more.

## 6. Hits and misses (long videos, views on 11 Nov 2026, x = times our median of 14,906)

| Video | Views | x | Why (report 01) |
|---|---|---|---|
| IPL Is NOT Cricket: ₹50,000 Crore Business Empire | 324,475 | 21.8 | A money map of a mass passion, mid-season, "you pay" ending |
| This One Family Controls Pepsi, KFC, Pizza Hut & More! | 197,818 | 13.3 | Daily brands, a hidden controller |
| Who Really Runs India? From Councillor to PM | 106,863 | 7.2 | The viewer is the employer; election week (brushes the no-politics rule) |
| The Genius Business Strategy Behind GTA 6 | 58,694 | 3.9 | A hype object inside its pre-order window; named tricks |
| How Credit Card(s) Really Work | 55,875 (66,782 on 14 Nov) | 3.7 | A wallet object, a "free" paradox, the series effect |
| Who Profits When Trains Are Full? IRCTC Explained | 30,045 | 2.0 | Good wallet object, no single sharp paradox |
| Don't Buy Land Until You Know This One Thing | 21,147 | 1.4 | One trick with an advice ending |
| This Chocolate Was BANNED in the US but Loved in India | 14,906 | 1.0 | A 786K Short had already told the story |
| The Truth About Banks Nobody Explains | 14,326 | 0.96 | The reveal was already spent by reels |
| India's Secret Gold Move | 14,243 | 0.96 | Posted 4 days after the news; economist topic |
| They're STEALING Your Food! Shrinkflation | 10,520 | 0.71 | A 1.1M Short told it first; one trick |
| Only 1% Can Guess All These Brands! | 9,300 | 0.62 | Game format, no story |
| Can Jana Nayagan REALLY Cross ₹1,000 Crore? | 8,550 | 0.57 | A forecast the release answered |
| Why Are Students Protesting at Jantar Mantar? (NEET) | 6,244 | 0.42 | A policy debate with no money |
| What Happens When Rich & Poor Kids Studied Together? (RTE) | 4,384 | 0.29 | Social policy, no money reveal |

**EVIDENCE (report 01):** a "who profits" paradox on a mass object, with a reveal not already spent by a Short, and not a debate or forecast: median 82,778 views (6 videos) against 10,520 for the other 9 (7.9x). JUDGMENT: the coding was done after the fact, so treat it as a strong pattern, not a law.

## 7. What makes a long video work (scope, report 01 section 3)

- **Must pass all 4:** a named object Tamils pay for, use, love or fear losing; a paradox line "Everyone thinks X. Actually Y." with a rupee figure or a hidden name; 6 or more players who take a cut or hold power; not a forecast, debate, party politics, pure tech or stock tip.
- **Then 4 of these 6:** 4 to 7 chapters; 12 or more "Aana actually..." reveals (fewer than 8 means a Short); one held-back card for 60 to 80%; a "you pay" ending; the core reveal not already spent by our own Short or reel; a listed company, regulator or government document publishes the key numbers.
- EVIDENCE: our hits carry 7 to 13 players and 23 to 67 number mentions. Jana Nayagan had 9 players and 61 numbers and still missed, because it was a forecast.
- This is what the sit test in Step 6 measures (`references/scoring_rubric.md` section 6).

## 8. Value types that work (report 01 section 7, Shorts and reels coded by one person)

| Value | Shorts median (n) | Note |
|---|---|---|
| Social currency or roast | 163,047 (11) | Strongest on every platform |
| Save money | 107,549 (13) | |
| Protect yourself | 86,927 (14) | Strong in long videos when the object is fresh (Credit cards) |
| Self-check | 77,003 (7) | |
| Pride | 47,000 (3) | Weak alone |
| Pure curiosity | 61,617 (80) | Weakest; never enough alone |

Long-video hits stack 2 or 3 values (IPL: social currency + fandom + "you pay"). The 12 viewer values (V1 to V12) used in Step 6 are in `references/scoring_rubric.md`.

## 9. Competitor topic veins and white space

**EVIDENCE (growth strategy, `data/tamil_competitors/topic_effects.tsv`, 120 videos from 4 faceless case-study channels, views as a multiple of each channel's median, 11 Nov 2026):**

| Vein | Multiple (n) |
|---|---|
| FMCG, food and retail | 1.91x (25) |
| Rise and fall | 1.52x (37) |
| Autos | 1.39x (28) |
| Local business earnings | 1.24x (16) |
| Tech, telecom and startups | 0.66x (19) |

JUDGMENT: these are keyword labels on a small sample. The views model learned its own (shrunk) vein terms on 845 videos, and they disagree in places (cinema up, tech down; `references/model_card.md`).

**White space (strategy and report 01, JUDGMENT built on EVIDENCE):**
- Marketing and consumer psychology as a long-video system (never done; 2025 marketing Shorts median 123K, 38 Shorts).
- Tamil Nadu "one family or group controls" maps (Murugappa, TVS); the Pepsi family mould got 13.3x.
- "Where your ₹15 tea or ₹150 biryani goes" (tea-shop Short 261,617 views).
- Gold, wallet first ("who profits from your pavun"), the wedding money system, autos where Tamil Nadu is the hub.
- Continue the money series one wallet object at a time (UPI, loan apps, insurance, recharge, FASTag).

## 10. Title templates (NukeIt's own, from the repo house rules)

- "X Is NOT Y. It's a ₹... Empire"
- "This One Family Controls..."
- "Don't Buy X Until You Know This One Thing"
- "Can X REALLY...?"
- "The Truth About X Nobody Explains | In Tamil"

EVIDENCE (founder page): statement titles 21K typical against 9K for question titles; titles naming what people know 56K against 12K. Write titles without emojis; the page strips them anyway.

## 11. Sources (all read 14 Nov 2026)

1. Founder page, `Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_6_Month_Strategy.html` (14 Nov 2026; numbers from YouTube, 11 Nov 2026).
2. Growth strategy README and data, same folder (11 Nov 2026).
3. `Automations/BACKLOG.md`, rules for #7 (11 Nov 2026).
4. Topic finder research report 01, our own videos (14 Nov 2026), in the research dossier `Strategy/nukeit/2026-11-14_topic-finder-research/research/`.
5. Topic finder research report 02, psychology and algorithm (14 Nov 2026), same folder.
6. `channels/nukeit/playbook/topic_selection_method.md` (Oct 2026).
7. `model/weights.json` of this skill (`channel_medians`, 14 Nov 2026).

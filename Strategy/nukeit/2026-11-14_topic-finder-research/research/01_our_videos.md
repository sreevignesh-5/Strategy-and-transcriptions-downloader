# Agent 1 report: NukeIt's own videos, decoded for topic selection

## 0. Sources, tags and limits

**Tags.** [E] means evidence: a number or a transcript line, with its source. [I] means inference: my reading of the evidence, which can be wrong. Unless a line says otherwise, view counts are the exact pull of 11 Nov 2026.

**Source keys**
- **LFX:** `topic_finder/inputs/longform_exact_2026-11-11.csv`
- **SHT:** `topic_finder/inputs/shorts_timeline_2026-11-11.csv` (167 Shorts; 104 have exact dates. The rest have estimated dates and rounded views, marked "~".)
- **RL:** `repo/channels/nukeit/data/reel_labels.tsv` (68 reels, 47 unique scripts)
- **DX:** `repo/Strategy/nukeit/2026-11-11_growth-strategy/research/01_nukeit_diagnosis.md`
- **MD:** `repo/channels/nukeit/research/strategy_decode/MASTER_DECODE.md`
- **TSM:** `repo/channels/nukeit/playbook/topic_selection_method.md`
- **BL:** `repo/channels/nukeit/research/longform_topic_backlog.md`
- **T-xxx:** the long-form transcripts, in `transcripts/longform_tanglish/` and its subfolder "Nuke by me transcripts"
- **YT14:** my yt-dlp pull on 14 Nov 2026. Video URLs are https://www.youtube.com/watch?v=ID and reel URLs are https://www.instagram.com/reel/CODE/

**Limits**
- [E] There are no transcripts for Credit cards (YMZel6EypZM) or IRCTC (SmKv0HxcIvE). I decoded both from their YouTube descriptions and chapters (YT14). Auto-captions returned HTTP 429, so I stopped and did not retry.
- [E] There is no CTR, retention or traffic-source data (DX caveats).
- [I] The Shorts and reel theme codes are hand-coded by one person (me). Treat any gap smaller than about 2x as noise.

**Fresh data from YT14**
- Credit cards: 55,875 (11 Nov) to 66,782 (14 Nov), +10.9K in 3 days. It is speeding up.
- IRCTC: 30,045 to 31,527. It is slowing (about 500 a day).
- New long-form, 14 Nov: "How Powerful Brands Make Customers Pay More | Harish Venkatesh", an 85-minute podcast, episode 1. It had 2,526 views on day 0, too early to judge.
- New Short: "Why Does the Same Coffee Cost ₹30 and ₹300?" (2.6K).
- "Why Brands Change Your Clothing Size" went from 99K to about 129K.

**The bar.** The long-form median is 14,906 across 15 videos [E, LFX/DX]. Hit = 3x the median or more. Miss = under 0.75x.

---

## 1. Every long-form video, decoded

"x med" means views as a multiple of the 14,906 median.

| # | Video (upload, length) | Views (x med) | Route | Pillar (new 4) | What is in it for me | Curiosity engine | Why it hit or missed; what was missing |
|---|---|---|---|---|---|---|---|
| 1 | IPL Is NOT Cricket: ₹50,000 Crore Business Empire (8 May 26, 5:57) twjVzCNhnME | 324,475 (21.8x) HIT | India with Tamil angle (CSK is "Team A", Dhoni) | Industry deep dive (sports money), inside the IPL season | Insider facts to repeat: SRK owns only 55% [2:13]; the champion gets only ₹20 cr [0:39]. Then the twist: "who pays the brands? Neengalum naanume" [5:33] | "A team that lost for 17 years sold for ₹16,660 cr" [0:00 to 0:13]; Team B is held from [2:34] and revealed at [4:44] (80%) | **Hit:** paradox number in 6 s, mass passion mid-season, a revenue split you can count, a held-back team, a "you pay" ending [E, T-IPL]. **Missing:** correct maths (₹425 cr should be about ₹484 cr, MD); the fan-prediction CTA got the lowest comment rate on the channel (0.148%) |
| 2 | This One Family Controls Pepsi, KFC, Pizza Hut & More! (25 Jan 25, 5:28) Va2KQnDwaHc | 197,818 (13.3x) HIT | World brands brought to Tamil via an Indian family, cast as the Leo film family | Business stories and models (hidden owner) | Social currency: "one family is behind what you consume every day" [0:00]; 1 of every 4 cola products [~0:31] | "Who is this family, what do they run, how did they capture India?" [~0:36]; the father (RJ Corp, the "Antony Das" role) is held to about 73% | **Hit:** daily brands, a hidden controller, a film-family mapping [E, T-Pepsi]. **Missing:** facts (Jubilant does not run Burger King or McDonald's, "16 madangu" is wrong, MD); a weak value ending ("diversify") |
| 3 | Who Really Runs India? From Councillor to PM (22 Apr 26, 6:52) KS7AELgcSwA | 106,863 (7.2x) HIT | India with Tamil angle (Chennai's 200 wards, Perambur, Dharmapuri), 1 day before TN polling | Civic money system (salaries, perks, funds), election peg. Closest new pillar: money system | Practical: who to complain to about drains or power cuts. Empowerment: "you decide who they are". Outrage: an MP gets 34 free flights and ₹5 cr a year | "You hired someone with these perks and don't know his job"; street interviews ("Theriyadhu pa"); the hook's perk list turns out to be the MP's (about 58%) | **Hit:** the viewer is the employer in line 1; an 8-rung ladder; election week [E, T-WRI, MD]. **Missing:** sources on screen. It also brushes the "no politics" filter (structure only, no party), so a sequel is risky |
| 4 | The Genius Business Strategy Behind GTA 6 (25 Sep 26, 7:28) 3WdBlJcdeSo | 58,694 (3.9x) HIT, still growing (+508 a day, DX) | World to Tamil (Tamil star roll call [0:00], ₹10 net-centre piracy [4:10]) | Marketing and consumer psychology (4 pricing triggers) plus business model (GTA Online) | Protect yourself: "you try a ₹500 shirt ten times but paid ₹9,500 for a game unseen" [0:25]. Nostalgia | "Why wait 13 years?" [1:15]; "9 of 10 bought the ₹9,500 edition" [0:16] | **Hit:** a hype object inside its 55-day pre-order window, a childhood memory, named tricks (rumour anchor, decoy, digital lock, nostalgia) [E, T-GTA]. **Missing:** a held-back character; consistent numbers (₹10,000 cr vs ₹9,500 cr); a 54 s stock buy-call segment, since cut (DX) |
| 5 | How Credit Card(s) Really Work (23 Oct 26, 13:24) YMZel6EypZM | 55,875 (3.7x) HIT; 66,782 on 14 Nov | India (SBI Card, RBI, NPCI) | Industry deep dive (money system) | Protect and save: the "minimum due trap", and who pays for your "free" lounge and cashback (description, YT14) | "Lifetime free... if it's all free, how does SBI Card make ₹664 crore profit in one quarter?" plus "the three people who really pay for your rewards". Chapters: shop owner's 2% margin, interest, late fee | **Hit:** a wallet object, a "free" paradox, sourced from an official investor deck, the series effect (Banks teased it at [7:49]), a search-style title. Fastest start on record (2,941 a day, DX), and still speeding up [E]. **Missing:** comments (82); the title grammar in the 11 Nov version |
| 6 | Who Profits When Trains Are Full? IRCTC Explained (31 Oct 26, 10:36) SmKv0HxcIvE | 30,045 (2.0x) average; 31,527 on 14 Nov | India (Railways, IRCTC) | Industry deep dive | Save time and money: why Tatkal tickets vanish (bots), cancellation charges, booking tips (description) | "How does IRCTC make thousands of crores while Railways loses money on passengers?" Chapters: Four Money Stations, Tatkal BOT War, The ₹60,000 Crore Hole | **Average [I]:** a good wallet object, but no single sharp paradox in the title. It asks one question in the title and another on the thumbnail (DX). IRCTC vs Railways is confusing, and it is fading now (about 500 a day). **Missing:** lead with the paradox "Railways loses ₹60,000 cr, IRCTC profits from your ticket" |
| 7 | Don't Buy Land Until You Know This One Thing (12 Jul 25, 6:21) wcAjXgILKyU | 21,147 (1.4x) average | World brand (McDonald's) applied to the Tamil home dream (Coimbatore, Chennai) | Business model plus personal-finance advice | Protect yourself: street interviews of ₹10 to 25 lakh land losses [~0:51]; a 4-step checklist [~5:09] | "A dark strategy from the world's most profitable brand... a burger shop" (named at about 31%) | **Average:** strong wallet stake, but the title hides the brand ("This One Thing", MD). It is one trick (McD is a real-estate company) with an advice ending. **Missing:** a system (who profits in a TN land deal: DTCP, brokers, banks) |
| 8 | This Chocolate Was BANNED in the US but Loved in India (4 Jul 25, 5:41) 13BPK6LvtBs | 14,906 (1.0x) average | World to Tamil (childhood) | Marketing and consumer psychology (one product) | Nostalgia ("core memory", Chandramukhi stickers) and FOMO explained | "Banned in the US, ₹150 cr in India: how did they make us pay 30x?" The owner is named at 0:24 | **Average:** a 786K Short (Jan 2025) had already told the story; one product; no held-back reveal [E, SHT, MD]. **Missing:** a new layer beyond the Short |
| 9 | The Truth About Banks Nobody Explains (10 Oct 26, 8:08) AWpD714clhI | 14,326 (0.96x) average | India (RBI, PMC Bank; examples set in Madurai and Coimbatore) | Industry deep dive | Protect your savings: DICGC covers ₹5 lakh, so split ₹20 lakh across banks [6:13 to 6:30] | "Your credited money goes to someone else's account the next second. Are banks frauds?" [0:15 to 0:27] | **Average:** the 3% reveal was already spent by reels posted the same day (167K, 110K); no number in the first 30 s; an abstract, reassuring ending (MD). **Missing:** a fresh "who profits" paradox. It did seed the series |
| 10 | India's Secret Gold Move (14 May 26, 7:10) 0zqJ-rUnI4A | 14,243 (0.96x) average | India macro, with gold as the Tamil wallet object | Trending (macro news) | Wallet stakes arrive late (about 62%): iPhone ₹84K to ₹95K, a Dubai trip ₹1L to ₹1.13L | "Modi said don't buy gold, but RBI brought 168 t home. Why?" [0:48 to 1:21] | **Average:** posted 4 days after the news; an economist's topic (forex, tariffs); no "who profits from YOUR gold"; ends on "both are right" [E, T-Gold, MD]. **Missing:** the viewer's jewellery bill as the spine |
| 11 | They're STEALING Your Food! Shrinkflation (27 Jun 25, 4:28) EsR0MeKh0mU | 10,520 (0.71x) MISS | India brands (Boomer, Dairy Milk, Dove) | Marketing and consumer psychology (one trick) | Spot hidden price rises (Boomer 6 to 7 g down to 3.4 g) | "How is Boomer still ₹1 after 20 years?" Answered at 0:16 | **Miss:** a 1.1M Short (Jan 2025) told it first; a single trick in 4.5 min. **Missing:** a system or a new layer |
| 12 | Only 1% Can Guess All These Brands! (26 Jul 25, 20:53) Y2C-jaKBiFU | 9,300 (0.62x) MISS | None (game) | Game | Fun | Guessing | **Miss:** game format, no story, 21 minutes |
| 13 | Can Jana Nayagan REALLY Cross ₹1,000 Crore? (21 Jul 26, 7:02) 0mmOUEluVG4 | 8,550 (0.57x) MISS | Tamil Nadu direct (Vijay) | Trending (cinema) plus ticket-split model | Of a ₹160[?] ticket only ₹55 to 70 reaches the producer [2:16 to 2:38]; this is the good part | A forecast ("will it cross ₹1,000 cr?") that the release answered days later; the film ended at about ₹325 cr (BL) | **Miss:** forecast; release-eve fan mood; a 306K Short the next day; ends on a song [E, T-JN, SHT]. **Missing:** an outcome-free spine ("who earns from your ticket") |
| 14 | Why Are Students Protesting at Jantar Mantar? NEET (23 Jul 26, 4:46) 7wi1If5Xz1g | 6,244 (0.42x) MISS | India with Tamil angle (TN vs North) | Policy debate (breaks the filter) | Little for most viewers ("middle class gets 1 door of 3" [3:02]) | "Why does TN say no to NEET while the North says yes?" | **Miss:** an opinion debate with no money and no object. The description promised the coaching industry, which the script never covers (MD) |
| 15 | What Happens When Rich & Poor Kids Studied Together? RTE (1 Aug 26, 5:51) dll7jEI4cBA | 4,384 (0.29x) MISS | India (a Delhi study) with a TN portal link [5:30] | Policy (breaks the filter) | Useful only to a narrow group (apply for a free seat) | "What happened when rich and poor kids shared a class?" | **Miss:** social policy; a foreign-feeling study; no money reveal; a 69 s block of rules (MD) |
| 16 | Podcast ep 1, Harish Venkatesh on branding (14 Nov 26, 85 min) FXm5rV_bKfs | 2,526 on day 0 | World and India brands | Marketing (interview) | "Why does one coffee cost ₹30 and another ₹300?" | Interview | Too new to judge |

Machine-readable copy of this table: `../data/nukeit_longform_decode_2026-11-14.csv` (in this folder)

---

## 2. Topic patterns that predict views

### 2a. Long-form

| Pattern | Numbers | Tag |
|---|---|---|
| **The best single test:** a "who profits / who controls" paradox on a mass object, with the reveal not already spent by a Short or reel, and not a debate or forecast | All 3 true (IPL, Pepsi, Who Runs India, GTA, Credit cards, IRCTC): median **82,778** (6). Any one false (the other 9): median **10,520**. That is 7.9x | E (counts from LFX); I (my coding is after the fact) |
| Mass object named in the title | 55,875 (7) vs 12,382 (8) | E, DX |
| Topic type | System map 197,818 (3); money system 30,045 (3); single trick 14,906 (3); macro 14,243 (1); film forecast 8,550 (1); policy debate 5,314 (2) | E, DX |
| Big Short first does NOT mean a big long-form on the same single trick | Shrinkflation Short 1.1M to LF 10.5K; Kinder 786K to 15K; Jana Nayagan 306K to 8.5K; Banks reels 167K to 14K | E, SHT/RL/MD (4 cases, same direction) |
| Peg helps only for a mass-passion world whose window stays open | Hits: IPL mid-season; Who Runs India 1 day before polling; GTA 55 days before launch. Misses: Gold +4 days, Jana Nayagan 2 days before release (forecast), NEET protests, RTE record | E, MD; the rule is I |
| Series effect | Banks 14.3K, then Credit cards 55.9K (3.9x), then IRCTC 30K | E, DX (one chain) |
| Search-style evergreen money explainers can compound | Credit cards +3.6K a day between 11 and 14 Nov. The back catalogue earns about 130 a day; only GTA kept growing | E, YT14/DX (n=1 or 2) |
| Route (TN direct / India / world) | India with Tamil angle 14,326 (9); world to Tamil 39,921 (4); TN direct 8,550 (1). All three routes have hits | E; I: route alone does not predict. The type of topic does |
| Numbers per minute and "turn words" | Hits 4.2 to 9.6 numbers a minute; misses 3.0 to 8.7 (Jana Nayagan 8.7, Gold 8.1) | E, my `lf_counts.py`; numbers are needed but do not separate hits from misses |

### 2b. YouTube Shorts (130 standalone + 37 promos; my codes in `shorts_codes.tsv`)

| Pattern | Numbers | Tag |
|---|---|---|
| Standalone beats promo | All time 77,002 (130) vs 20,823 (37). 2026: 60,940 (55) vs 13,270 (29). Since 26 Sep: 35,266 (13) vs 6,484 (13) | E, SHT, DX |
| Mass object in the title | Median 103,459 (74), 50% reach 100K; vs 46,077 (56), 18% reach 100K | E, my coding |
| Value type | Social currency or roast 163,047 (11; 64% reach 100K); save money 107,549 (13); protect yourself 86,927 (14); self-check 77,003 (7); pure curiosity 61,617 (80); pride 47,000 (3); fandom 14,067 (2) | E, my coding |
| Topic type | Everyday object to an economic law 146,271 (7); your money and the system 101,002 (10); marketing or psychology trick 99,368 (43: 123,274 in 2025, n=38; only 5 made in 2026, median 45,764); off-niche (AI, countries, careers, policy) 48,021 (35); business stories 36,019 (31) | E, my coding; MD gives similar: ad breakdowns 749K (4), economic law 162K (9), marketing trick 91K (35), policy 20K (13) |
| Inside "business stories" | Hidden owner, maker or winner (Karex, toilet company, Perfetti, mall owners, Amul, Morbi tiles...) 81,000 (9). Founder or origin biographies (Victoria's Secret, Uber, bubble wrap, QR code, KTM...) 27,667 (12), and 0 of 12 reached 100K | E, my coding |
| Where the subject is | TN direct 200,000 (8; 5 of 8 reached 100K: Pondy car 334K, tea shop 262K, Hamam soap colours ~244K, VGP ~224K, exam pad ~176K); universal 90,334 (33); India 78,665 (34); foreign 55,000 (55). In 2026 foreign is lowest: 46,076 (28) | E, my coding; the TN figure is small n and mostly 2025 |
| "Why [object or brand]..." titles | Since April, 80,858 (12) (DX). 2026 standalone titles that start with "Why": 486,080 (6) | E |
| Collapse warning | The newest 13 Shorts have a median of 11,252, against a historic 53.6K | E, DX |

### 2c. Instagram reels (47 unique scripts, best version of each)

| Pattern | Numbers | Tag |
|---|---|---|
| Value type | Social or roast 198,000 (5); fandom 67,600 (2); save 63,900 (3); self-check 62,880 (4); protect 38,150 (6); pure curiosity 15,200 (26) | E, my coding (`reel_codes.tsv`) |
| Mass object | 33,000 (27) vs 16,500 (19) | E |
| Pillar (RL coding) | Your money and the system 38,150 (12); India data 38,200 (6); taboo or everyday objects 33,000 (9, mean 339K); cinema and gaming 23,200 (3); AI 19,400 (2); policy 12,900 (5); brand and founder stories 10,700 (9) | E, MD |
| Where the subject is | India 28,700 (17); TN 24,800 (7); universal 21,400 (5); foreign 16,500 (17) | E, my coding |
| Peg | Pegged 24,000 (20) vs timeless 14,700 (25). But the mega-hits were timeless or "mood" framed (Karex 1.7M; Underwear 1.1M) | E, MD |
| Hook form beats topic | The same TOTO body got 119K as a quiz and 1,298 answer-first; Bank got 167K as a loop and 3.3K as a skit | E, MD (affects packaging; the topic finder must not judge a topic by one bad cut) |

### 2d. Solid vs fragile

**Solid** (several formats or groups of 5 or more, gaps of 2x or more):
1. A mass object you pay for, use or love beats an abstract subject: true on all 3 platforms [E].
2. Policy and civic debates lose reach on all 3 platforms (LF 4.4K and 6.2K; reels 12,900; Shorts policy 20K) [E, MD].
3. Promo or teaser Shorts underperform standalone Shorts [E].
4. A Short that tells the whole trick does not lead to a big long-form [E, 4 cases].
5. Foreign founder or origin biographies are weak (Shorts 27.7K, 12; reels 10.7K, 9) [E].
6. Pure curiosity is the weakest value type; social currency, saving and protection lead [E, one coder].
7. A "who profits" paradox with a fresh reveal is the long-form engine (82.8K vs 10.5K) [E plus I].

**Fragile** (rests on 1 to 3 videos):
- "Post just before a mass event": Who Runs India and the Thalapathy reel only.
- A held-back character at 60 to 80%: 3 of 3 hits, 0 of 9 others.
- The series effect: one step.
- 10 to 13 minute videos starting faster: 2 videos, mixed up with series and era.
- Civic system maps: Who Runs India only.
- Gaming or hype objects: GTA only.
- TN-direct Shorts at 200K: n=8, mostly from the 2025 marketing era.
- Film economics: one video, mixed up with forecasting.

---

## 3. What makes a topic big enough for 10 to 15 minutes

### 3a. What the hits carry

My counts come from the transcripts; number counts come from `lf_counts.py`.

| Video | Length | Players who take money or hold power | Number mentions | Reveal beats ("Aana actually...") | Chapters | Held-back reveal |
|---|---|---|---|---|---|---|
| IPL | 5:57 | 13: BCCI, team owners, broadcasters, team sponsors, league sponsors, title sponsor, ticket buyers, merchandise buyers, the team buyer (Aditya Birla), star players, local businesses, advertisers, you | 57 | about 19 | 4 | RCB at 80% |
| Pepsi | 5:28 | 10: PepsiCo, Varun, Devyani, Yum!, RJ Corp, Coca-Cola, Jubilant, retailers, IPO investors, FDI rules, you | 23 | about 17 | 0 | the father at about 73% |
| Who Runs India | 6:52 | 9 offices plus the voter (and 4 village levels) | 34 | about 16 | 6 | MP perks at 58% |
| GTA 6 | 7:28 | 9: Rockstar, Take-Two, buyers, Online spenders, Wall Street, in-game brands, music artists, hardware makers, pirates | 67 | about 16 | 6 | none |
| Credit cards | 13:24 | about 7 (from the description): cardholder, issuer, shop owner (2% fee), network, NPCI, RBI, defaulters | n/a | n/a | 5 | n/a |
| IRCTC | 10:36 | about 8: Railways, IRCTC, passengers, Tatkal bots or agents, caterers, Rail Neer, the government, freight users | n/a | n/a | 6 | n/a |
| *Misses, for contrast* | | Jana Nayagan 9; NEET 6; Banks 7; Shrinkflation 4; Kinder 4 | Jana Nayagan 61; NEET 31; Shrinkflation 19 | | | none in any miss |

**Reading** [I]:
- Hits carry 7 to 13 players, 23 to 67 number mentions, and 13 to 19 reveal beats in 5.5 to 7.5 minutes (one every 20 to 30 s).
- Players and numbers are **necessary but not sufficient**: Jana Nayagan had 9 players and 61 numbers and still missed, because it was a forecast.
- The hits' money numbers came from a listed company, a regulator or an official rule:
  - IPL: CSK financials
  - Pepsi: Varun and Devyani, both listed
  - Credit cards: SBI Card's Q1 FY27 investor presentation
  - IRCTC: a listed company
  - GTA: Take-Two
  - Who Runs India: official salary rules
- The misses leaned on trackers (Jana Nayagan), a committee report (NEET) or a study (RTE).

### 3b. The scope test (run in 10 minutes, BEFORE research)

**Must pass all 4:**
- **S1 Object:** you can name, in 3 words or fewer, a thing Tamil viewers pay for, use, love or fear losing. (Cricket, cool drink, credit card, train ticket, gold, a bike.)
- **S2 Paradox line:** you can write "Everyone thinks X. Actually Y." with a rupee figure or a hidden name in Y.
  - IPL: "lost 17 years, sold for ₹16,660 cr"
  - Credit cards: "free card, ₹664 cr profit a quarter"
- **S3 Player map:** you can list **6 or more players** who take a cut or hold power, and draw the money arrows between them. (Hits have 7 to 13.)
- **S4 Shape:** it is not a forecast, an opinion or policy debate, party politics, pure tech, or a stock tip.

**Then pass at least 4 of these 6:**
- **S5 Spine:** it splits into **4 to 7 chapters**, each answering its own sub-question. Examples: "4 money stations", "3 people who pay", "councillor to President".
- **S6 Reveals:** you can write **12 or more** "Aana actually..." lines from memory or a quick search.
  - Fewer than 8 means it is a Short (Shrinkflation, Kinder).
  - For 10 to 15 minutes, plan about 20 or more across the chapters (one every 30 to 45 s) [I, extrapolated].
- **S7 Held-back card:** one owner, team, person or number can be kept back until 60 to 80%.
- **S8 You-ending:** the last money arrow points at the viewer: "you pay", "you decide", or how to protect yourself.
- **S9 Unspent:** NukeIt has not already given away the core reveal in a Short, reel or long-form (check section 4). A competitor check is for the other agents.
- **S10 Data exists:** a listed company, regulator or government document publishes the key rupee numbers.

**Timing add-on, for trending picks** (publish date = today + 7 to 14 days):
- The world must still be talked about **3 or more weeks after publishing**: a season, a launch cycle, a price that stays high.
- No event between picking and publishing may answer the video's question.
- Otherwise, reframe the news as a timeless "who profits" mechanism.
- Evidence: IPL, Who Runs India and GTA sat inside long windows. Jana Nayagan, 2 days before release, missed; Gold, 4 days after the news, missed. The Karex reel, posted 36 days after its news but framed as timeless, got 1.7M [E, MD].

**Back-test** [I]: on NukeIt's 15 long-form videos, S1 to S4 plus 4 of 6 passes IPL, Pepsi, Who Runs India, GTA, Credit cards and IRCTC. It fails every one of the other 9 (Land S3/S7; Kinder S3/S9; Banks S7/S9; Gold S2/S8; Shrinkflation S3/S6/S9; quiz S1/S2; Jana Nayagan S4; NEET and RTE S1/S4). This was fitted after the fact, so it must be validated on new picks.

---

## 4. Everything NukeIt already made, by theme

LF = long-form, S = Short, R = reel (best version; re-cuts noted). Views as of 11 Nov; "~" = rounded or estimated (SHT). **Sequel?** marks themes worth a follow-up.

**T1. IPL, cricket, sports money.** Sequel? **YES:** auction or team value, not another revenue split.
- LF: IPL Is NOT Cricket (324K)
- S: IPL vs La Liga: Which is Profitable? (663K, promo); RCB Lost for 17 Years... Still Worth ₹16,660 Crore (37K, promo); IPL Is Bigger Than Indian Cinema (34K, promo); How Virat Kohli Earns ₹400 Crores Every Year (12K)
- In pipeline: CSK without Dhoni (LF draft, `scripts/longform/CSK_Without_Dhoni_Script_DRAFT.md`) and a CSK reel test draft

**T2. Cola, food, FMCG, hidden owners.** Sequel? **YES:** a second family map (Coca-Cola's Indian bottler, or TN groups).
- LF: One Family Controls Pepsi, KFC (198K)
- S: Why Campa Cola Is Suddenly Everywhere? (776K); This Company Has No Owner... Still Makes ₹90,000 Crores (166K); 2025's #1 Brand by Outlets (~132K); Who Makes Center Fresh, Alpenliebe & Happydent? (~68K); 90% of Your Mall Spending Goes to These 4 Giants (~53K); Amul: Owned by 36 Lakh Farmers (~47K); Pepsi Just Got Healthier? (~30K); The Two Companies Behind Your Chicken (25K); Ambani's ₹1000 Cr Mango Empire (14K); One Family Controls Pepsi (74K, promo)
- R: Campa and Ram Charan (38K); Suntory belly-fat water (10.7K)
- Pipeline picks (BL): Campa vs Coke & Pepsi, Arun vs Aavin (Hatsun), Sun TV family

**T3. Marketing tricks, pricing, consumer psychology, branding, ads.** Sequel? **YES as a system long-form** (never done). **NO** more single-trick long-forms.
- LF: Shrinkflation (10.5K); Kinder Joy (15K); GTA 6 pricing triggers (59K); Brand quiz (9.3K); branding podcast (2.5K)
- S, store and pricing tricks: Why Apple Stores Have No Billing Counter (~789K); Is Phoenix Mall's Food Court a GIANT Lie? (~598K); Why Hotels Don't Let You Stay Past Noon (~460K); Claw Machine Secrets (~400K); You'll Never See THIS in Amusement Parks (~371K); Secret Trick to Get 50% OFF on Zomato (~304K); The Decoy Effect (~150K); Why Brands Change Your Clothing Size (99K, now ~129K); Why You Overvalue Your Own Things: Endowment Effect (91K); The Hidden Trick Showrooms Use (90K); Your Flight Is at 9:13, Not 9:00 (~77K); McDonald's Kiosk Trick (~55K); Apple's Diderot Trick (~50K); How Swiggy Gets You to Buy More With ₹1 Coke (46K); Your Clothes Can Make You Look Smarter? (45K); Packaging Psychology Trick (~42K); Price Anchor x2 (~41K, ~20K); Is Your Shampoo REALLY Working (~38K); Get Paid ₹10 Lakhs to Just Sleep (~32K); Exposure Effect (~24K); Lotteries Are Smart Marketing (~20K); Deceptive Marketing EXPOSED (~13K); Same Coffee ₹30 and ₹300 (2.6K, 14 Nov)
- S, shrinkflation and Kinder: Shrinkflation vs ₹1: Boomers (1.1M); Why Kinder Joy is a Marketing Masterpiece (~786K); This ₹1 Trick Is Fooling All of Us (662K, promo); Kinder BANNED in the USA (~56K and ~21K, promos); Hidden Inflation in 30 Seconds (~36K, promo)
- S, branding: Fair & Lovely Rebrand (742K); Sound Branding (~252K); Soap Color Secrets: Lifebuoy, Hamam, Lux & Dove (~244K); VGP's Secret Strategy (~224K); Hajmola "Candy" (~195K); Exam Pad Business EXPOSED (~176K); How to boost your sales by branding (169K); This Color Makes People Think About Death (167K); Netflix Thumbnails (~139K); Power of a Logo (~98K); Fake Restaurant #1 in London (~96K); Pencil Secrets (~91K); Camera Icon / Skeuomorphism (82K); Tommy Hilfiger Billboard (61K); Starbucks Marketing Secret (~48K); Listerine Trick (20K)
- S, ad breakdowns: Best Ad We've Seen This Year (~2.6M); The Truth About Whisper ad (~1.4M); Sony Yellow Walkman (~185K); Top Ad Experts (~98K); Thailand ad (~60K)
- R: Dress halo effect (8.2K, plus 2 re-cuts); Cigarette Pantone 448C (33K)

**T4. Banks, cards, UPI, tax, currency, your money.** Sequel? **YES:** this is the money series.
- LF: Banks (14K); Credit cards (56K, now 67K)
- S: Why Rich People Buy Expensive Paintings (934K); Why Is RBI Replacing Paper Notes? (743K); Big Mac: How Weak India's Currency Is (591K); Cheapest City in India to Buy a Car (334K); Your Bank Locker Is NOT 100% Safe (133K); 15% Off Amazon Baby Products (~125K); You're RICHER Than You Think (~82K); UPI Is Free... How Do They Make Money? (35K); The Hidden Truth Behind Petrol Prices (31K); Eat Free at Airports, Credit Card Trick (~31K); No More Fake Discounts? New Online Shopping Rules (19K); 10-Digit Code Will Replace PIN Code (~19K)
- S, promos: Where Does Your Bank Money Go? (66K); What Happens to Your Money in a Bank (6.5K); What Banks Do With Your Money (5.5K); Why Paying in INR Costs More Abroad (9.7K); Who Pays for Your Credit Card Rewards (9.1K); How Banks Make Money From Credit Cards (3.9K)
- R: Paintings tax (198K); Bank 3% loop (167K and 110K, plus 5 re-cuts); Pondy dream car (122K); RBI plastic notes (84K); 8 income-tax notice triggers (70K); Big Mac Index (60K); Petrol 88 vs 108 VAT (48K); Bank locker (29K); Money game (23K); Prasanna 1 crore savings (21K); UPI business model (10.7K, plus 2 re-cuts); 95% took a loan (7.8K)
- Pipeline: UPI who pays (BL backup); RBI hike and EMI (reel reserve); EB bill / "500-Unit Wall" (2 LF drafts in `scripts/longform/`)

**T5. Rail, travel, cities.** Sequel? Maybe (Pongal airfares); never omni-bus.
- LF: IRCTC (30K)
- S: How to Book CHEAP Flight Tickets (~742K); Expensive Cities: What You Actually Spend (77K); Don't Book a Train Ticket Until You Know THIS (42K)
- S, IRCTC promos: Railway Station Water Scam (13K); How IRCTC Makes ₹1,393 Crore Profit (11K); How IRCTC Makes Money From Your Tickets (4.8K); IRCTC vs Indian Railways (4.6K, now 8.7K)
- R: Metro daily cost (7.1K)

**T6. Gold, economy, countries, India data, jobs.** Sequel? Gold **YES, but wallet-first only**. Macro long-form NO.
- LF: Gold (14K)
- S: This Country Has NO Garbage (500K); Which Industry Creates the Most Billionaires (430K); Why Is Human Labour So Cheap in India (229K); Costliest Thing Ever Made (~223K); Stop Buying Gifts (189K); 83% in This Job Are Burned Out (182K); Men's Underwear Predicts the Economy (163K); What People Buy in a Recession (146K); Which Country Spends Most on Education (108K); Why Is Singapore So Developed (90K); Newspapers Secret (61K); Are You Taller Than Your Parents (49K); This Country Earns ₹100 Cr From 2 Letters (33K); Singapore Senior Citizens (27K); Why Money Flows to Dubai (12K); Modi gold promos (32K, 24K)
- R: Men's Underwear Index (1.1M); Taller than parents (131K); Burnout jobs (118K); Dual-sector garbage salary (55K); Modi gold / RBI 77% (21K and 11K); Education spend (16K); Gift deadweight loss (12K); E85 petrol (8.8K); Newspaper size tax (6.4K); Dubai DIFC (4.4K)
- Pipeline reels: the "wastage" line on your jewellery bill; one wedding = 2x a child's education

**T7. Civic, politics, policy.** Sequel? Who Runs India 2 only as a tax-money map (risky). NEET and RTE NO.
- LF: Who Runs India (107K); NEET (6.2K); RTE (4.4K)
- S: 3 Ways a Chief Minister Can Be Removed (219K, promo); The Maternity Leave Debate (80K); Why Is Everyone Demanding #BanNEET (71K, promo); The Biggest Problem With Fines (62K); Track Politicians' Expenses x2 (29K, 24K); The Dark Truth Behind Government Freebies (28K); Rich & Poor Kids x2 (21K, 17K, promos); Jantar Mantar x2 (19K, 15K, promos); Councillor vs MLA vs MP vs PM (6.5K); How Your Vote Works (5.6K); What If Your MLA Isn't Doing His Job (5.2K)
- R: Freebies (25K); Vijay fines crowding-out (16.5K); RTE teasers (13.5K, 10.1K); Maternity leave (12.9K); Brazil transparency card (10.3K, 7.2K); NEET teasers (9.5K, 8.2K)

**T8. Cinema, Vijay.** Sequel? Only "who earns from your ticket or popcorn", never a forecast.
- LF: Jana Nayagan (8.5K)
- S: Will Vijay Create History With Jana Nayagan (306K, promo); Will Jana Nayagan Hit ₹1,000 Crore (21K, promo); Vijay Sold Ketchup for ₹3000? Airbnb Strategy (16K); Squid Game ₹7,400 Crore Without Ads (~92K)
- R: Thalapathy Hindi market (112K); Jana Nayagan teaser (23K)
- Pipeline: Anirudh "Hukum" song rights (reel 1); Jailer 2 popcorn (reel reserve); Sun TV / Jailer 2 (LF pick)

**T9. Gaming.** Sequel? **YES:** GTA 6 launch week (19 Nov 2026 per BL; check the date).
- LF: GTA 6 (59K)
- S: 3 GTA promos (11K, 4K, 2.8K)
- R: GTA 6 ₹10,000 cr (18K); GTA 5 13 years (4.8K)

**T10. Land, home.** Sequel? Possibly as "who profits from your home loan or registration".
- LF: Land (21K)
- S: #1 Land Buying Mistake (~51K, promo); This App Gives You LAND for Running (54K)

**T11. Foreign or Indian company stories.** Sequel? Only the hidden maker/owner type with an Indian wallet link. No biographies.
- S: Karex: Increased Prices and Nobody Left (964K); AI Boom's Secret Winner Is a Toilet Company (112K); Starbucks Free Beans (108K); Morbi Controls the World's Tiles (~81K); Victoria's Secret for $1 Million (73K); Volkswagen Sausages (60K); Wolf of Wall Street Scam (~40K); KTM's Rise and Fall (36K); India's Biggest Startups' Strategy (33K); Uber Started Illegally (29K); App That Said No to $10B (~29K); Bubble Wrap Origin (29K); Domino's Helped Tesla (27K); Indian Man's Motel Empire (25K); QR Codes Built for This (16K); Forgotten Birthday Built a Business (11K)
- R: Karex condom moat (1.7M); TOTO (119K, plus 4 re-cuts); JioPC ₹11 a day (64K, plus 1 re-cut); Victoria's Secret (35K); Tesla x Domino's (14.7K); Carryman (9.1K); Bubble wrap (6.1K); Uber (5.5K)

**T12. Tech, AI, apps, creator money.** Sequel? NO (pure tech is filtered out).
- S: WhatsApp Ads in Chats (~436K); Threads Lost 80% of Users (~104K); VEO3 Free? (~100K); JioPC ₹11 a Day (93K); Scariest AI Job in India (93K); 9 to 5 Is a Lie (~90K); YouTube Monetization Ban (84K); Snapchat Pays You (48K); OnlyFans Highest Paying Job (47K); Can AI Reverse Your Age (46K); Meta Predicts Your Mind (27K); Smart TV Spying (~24K); Rank Your Brand on ChatGPT (~22K); LinkedIn Tool (~21K); AI Agent Deleted Records (~16K); Is YouTube a Real Career (16K)
- R: AI age reversal (19.9K, plus 3 re-cuts); Head-camera AI job, Karur (18.9K)

**T13. Local business and small-business advice.** Sequel? **YES:** tea shop to a long-form (never done).
- S: How Much Profit From a Tea Shop? (262K); 10 Legal Documents Every Startup Needs (~30K); Power of Personal Branding (26K)

**T14. Games and quizzes, other.** Sequel? NO.
- LF: Brand quiz (9.3K)
- S: Money Game: Choose 2 (69K); 2 quiz promos (24K, ~22K)
- R: Money game (23K); Dubbed movie clip (6K)

---

## 5. DO NOT PITCH (with reasons)

| Topic | Reason | Source |
|---|---|---|
| Diwali omni-bus fares (also reel idea tre-02) | The founder used it as his own example on the call | BL, TSM |
| ₹2,500 for women / TN's ₹13 lakh crore debt maths | Politically sensitive (safety 2/5); dropped | BL |
| Jailer 2 vs Jana Nayagan, or any box-office fight | Fan-war risk; tracker-only numbers; the last film-economics video got 8.5K | BL |
| Any box-office or outcome forecast ("will X cross ₹N cr") | Jana Nayagan 8,550; the release answered it (about ₹325 cr) | BL, LFX |
| NEET, RTE, freebies, maternity leave, politician tracking, education-spend debates | Policy debates with no money mechanism lose on all 3 platforms (4.4K to 6.2K LF; reels P4 12,900) | MD, LFX |
| Taking any political side, or using party tags | House rule; tag riding noted (IPL carried "tvk vijay") | TSM, MD |
| One-trick ideas as a long-form | Shrinkflation (1.1M Short, 10.5K LF); Kinder (786K, 15K). Keep them Shorts | TSM, MD |
| Repeats without a clearly new angle (Pepsi family map, IPL revenue split, bank money multiplier and 3%, credit-card MDR and minimum due, IRCTC money stations, GTA pricing triggers, councillor-to-PM ladder, McD-as-real-estate, RBI gold reserve, Kinder, shrinkflation, Jana Nayagan ticket split) | Already made; the user's rule is "different angle, different direction" | TSM |
| Stock tips or buy calls ("buy TTWO") | SEBI rules; GTA had to cut 54 s | TSM, DX |
| Pure tech or AI with no wallet link | AI age reels 1.5K to 20K; the tech/startup vein is 0.66x in the competitor data | RL, task brief |
| Foreign founder or origin biographies | Shorts 27.7K median (12, none reached 100K); reels P5 10.7K | E, my coding |
| Macro or economist topics as a long-form (forex, tariffs, currency) without the viewer's object | Gold 14K; "economist drift" lowers reach | LFX, MD |
| Game or quiz long-form | 9.3K | LFX |
| Already in the pipeline (check status, do not re-pitch) | Sun TV family; CSK without Dhoni (draft); Campa vs Coke; Diwali discount (peg passed); MRF; Arun vs Aavin; EB bill / 500-unit wall (drafts); UPI fee (backup); Zoho (reel used); Sivakasi; Lalithaa; reels: Anirudh Hukum, jewellery wastage, Tirupati hair, pink tax, wedding cost | BL, research README section 3, `scripts/` |
| Gold-loan boom as a plain topic | Overlaps the gold videos; only with a credit-culture angle | BL |
| Madurai fake-COD prank | Most details unconfirmed | BL |
| Suicide-led founder stories with no care line | Risk register (Victoria's Secret reel) | MD |

---

## 6. Gaps: never tried in long-form, but NukeIt's own data says they should work

All of these are [I], each resting on the [E] listed. Every one must pass the section 3 scope test and a duplicate check.

1. **TN-direct "one family / one group controls" maps.** Examples: Murugappa (Hercules and BSA cycles, Chola finance, Parry's sugar, Coromandel fertiliser); TVS (bikes, Sundaram Finance, tyres); the Aachi vs Sakthi masala market; Saravana Stores' retail model.
   - E: the Pepsi family mould got 13.3x.
   - E: TN-direct standalone Shorts median 200K (n=8).
   - E: hidden owner Shorts 81K vs founder stories 27.7K.
   - E: the FMCG/food/retail vein is 1.91x.
   - TN-direct is used only once in 15 long-forms, and that was a forecast.
   - Sun TV is already picked, so avoid media.
2. **Local business earnings: "where your ₹15 tea / ₹150 biryani goes"** (a Chennai tea shop, biryani shop or tiffin centre: rent, milk, gas, staff, margin).
   - E: the tea-shop Short got 261,617 with an exact date.
   - E: the local earnings vein is 1.24x.
   - It fits the strategy's "where your 100 rupees goes" format, which has never been a long-form title.
3. **Food delivery money split: "who gets your ₹300 Swiggy order"** (restaurant, platform commission, delivery partner, GST, ads).
   - E: the Swiggy ₹1 Coke Short got 46K; the FMCG/food vein is 1.91x.
   - It is a weekly wallet object with 6 or more players. Zepto came up in the backlog trend scan but was not shortlisted, so check for overlap.
4. **Marketing psychology as a system** (never a long-form): "How a textile showroom / supermarket / mall is built to make you spend" (layout, ₹99 pricing, decoys, loss leaders, who profits).
   - E: 2025 marketing Shorts median 123K (n=38); Phoenix food court 598K; Apple store 789K; decoy 150K; showroom 90K.
   - The single-trick long-forms failed, so it must be many tricks plus a money map.
   - Brief fact: nobody in Tamil owns this lane.
5. **Ad-breakdown long-form with a money system.** Example: how health drinks won Tamil parents (Horlicks, Boost, Complan): ₹ per jar, ad spend, the claims.
   - E: ad-breakdown Shorts median 749K (n=4), with none in the latest 64 Shorts (MD).
   - E: Fair & Lovely rebrand 742K; Hamam soap colours 244K.
6. **Gold, wallet-first: "who profits from your pavun"** (making charges, wastage, GST, buyback cut, gold loans).
   - E: the macro Gold video got 14K, but Credit cards got 56K to 67K with a wallet-first money map.
   - E: gold loans ₹4.6 lakh cr vs credit cards about ₹3 lakh cr (BL).
   - The wastage reel (tam-03) is in the pipeline: make the long-form broader.
7. **Wedding money system: "who profits from a Tamil wedding"** (gold, mandapam, silks, catering, photographers).
   - E: Gold transcript [6:56] claims 50% of gold imports go to weddings (verify this).
   - It is a mass Tamil passion; the muhurtham season (Thai) is a window. The reel pil-6 is only a reel.
8. **Autos, where TN is the hub: "who earns from your ₹1 lakh bike / ₹10 lakh car"** (dealer margin, GST and cess, road tax, insurance, financier), or Royal Enfield's Chennai comeback.
   - E: Pondy car Short 333,589 and reel 122K; the autos vein is 1.39x; the KTM Short 36K.
   - Never made as a long-form.
9. **Continue the proven money series**, one wallet object at a time:
   - UPI: who pays (BL backup; fee start date pending)
   - Loan apps or BNPL: the EMI trap
   - Insurance: where your premium goes (agent commission)
   - Mobile recharge: who profits from your ₹349 plan
   - FASTag tolls
   - E: Banks to Credit cards was 3.9x, and Credit cards is still speeding up (YT14).
10. **"Secret of the rich," explained legally: how the rich legally pay less tax and why salaried people can't.**
    - E: the paintings-tax Short got 933,825 (the second-biggest Short of 2026) and the reel got 198K.
    - Risk: legal care, and keep it to explanation, not advice.
11. **Cinema money with no forecast: "who earns from your ₹190 ticket and ₹300 popcorn,"** pegged to the Pongal 2027 releases (plan for January).
    - E: the Jana Nayagan ticket-split part was the useful section; the Thalapathy Hindi-market reel got 112K.
    - E: PVR keeps about ₹56 of every ₹100 of ticket money but about ₹79 of every ₹100 of food and drink (pil-1 reserve in BL).
12. **Windows open in the next 1 to 6 weeks** (dates are from BL; re-check every one):
    - GTA 6 launch, 19 Nov: a sequel such as "where your ₹X GTA copy goes, 3-day sales". The window lasts 2 to 4 weeks after launch, so publishing about 21 to 28 Nov fits.
    - IPL auction, about 15 to 16 Dec: purse maths. Pair it with the CSK draft rather than duplicate it.
    - Union Budget, 1 Feb 2027, is outside the 2-week lead time; plan it later.

---

## 7. What viewers get from the hits (value types)

| Value type | What it gives the viewer | Examples (views) | Strength |
|---|---|---|---|
| **Social currency or roast** ("I know something you don't" / send it to a friend) | A line to repeat | LF: IPL (SRK owns only 55%); Pepsi (one family). R: Karex 1.7M; Underwear Index 1.1M; Paintings 198K. S: Karex 964K; Paintings 934K; Toilet AI 112K | Strongest: Shorts 163K (11); reels 198K (5) |
| **Save money** | A rupee you keep | S: cheap flights ~742K; Pondy car 334K; Zomato 50% off ~304K; JioPC 93K. R: Pondy 122K; JioPC 64K. LF: Credit cards (rewards) | Shorts 108K (13); reels 63.9K (3) |
| **Protect yourself** (fear of loss) | Avoid a trap or a loss | LF: Credit cards (minimum due); GTA (pricing tricks); Land (₹10 to 25 lakh losses); Banks (₹5 lakh cover). S: Shrinkflation 1.1M; Bank locker 133K. R: Bank 3% 167K; income-tax notice 70K | Shorts 87K (14); reels 38K (6). Strong in LF when the object is fresh (Credit cards) |
| **Self-check or identity** | "Is this me? Is my job on the list?" | R: Taller than parents 131K; Burnout jobs 118K. S: Burnout 182K; Human labour 229K | Shorts 77K (7); reels 62.9K (4) |
| **Empowerment / you decide** | Feel powerful, know who to blame | LF: Who Runs India 107K ("neenga dhaan") | n=1 |
| **Nostalgia** | My childhood, explained | LF: GTA (net centre); Kinder (core memory); Pepsi (Gold Spot). S: Hamam soap colours ~244K; Exam pad ~176K | Works as a layer; weak alone (Kinder LF 15K) |
| **Outrage at the system** | "They are cheating us" | S: Big Mac "dhrogam" 591K. LF: Who Runs India (MP perks). R: Petrol VAT 48K | Good when tied to the wallet |
| **Fandom insider** | Feel inside the fan world | LF: IPL. R: Thalapathy Hindi market 112K | Fails as a forecast (Jana Nayagan 8.5K; Kohli earnings Short 12K) |
| **Pride** (Indian or Tamil) | "Our town or people won" | S: Morbi tiles ~81K; Amul ~47K; Motel empire 25K | Weak: Shorts 47K (3) |
| **Pure curiosity** (an odd fact with no stake) | "Huh, interesting" | R: Dubai DIFC 4.4K; Newspaper 6.4K; Bubble wrap 6.1K. S: QR code 16K; Birthday 11K | Weakest: Shorts 61.6K (80); reels 15.2K (26) |

**Rule for the skill** [I, from the E above]:
- Every pick must name its main value type.
- Pure curiosity alone is not enough. A topic needs social currency, saving, protection or self-check, plus a "who profits" money map.
- Long-form hits stack 2 or 3 types (IPL: social currency + fandom + "you pay"; Credit cards: protect + save; GTA: protect + nostalgia).

---

## 8. Files saved for the next agents

All are under `<work folder>/research/`:

- `longform_topic_decode.csv`: the section 1 table with feature flags
- `shorts_codes.tsv`: my codes for all 167 Shorts (place, pillar, value type, mass object, theme), plus `analyse_shorts.py`
- `reel_codes.tsv`: my codes for the 47 unique reels, plus `analyse_reels.py`
- `lf_counts.py`: words, number mentions and turn words per transcript
- `srt_compact.py`: reads the Gemini SRT transcripts
- `yt_fetch/`: YT14 metadata for Credit cards, IRCTC and the podcast (`*.info.json`), plus `lf_flat_2026-11-14.json` and `shorts_flat_2026-11-14.json` (current views)

# NukeIt research method: how NukeIt researches, and how we researched topics for NukeIt

Written 24 Oct 2026 as the analysis step for the NukeIt research skill. Analysis only: nothing here is a new fact-check.

## 0. How to read this file

**Two labels are used everywhere:**
- **EVIDENCE** = something you can point to: a transcript line (with its timestamp), a number in a data file, or a line in one of our research files.
- **INFERENCE** = our reading of that evidence. It may be wrong. Treat it as a working rule, not a law.

**Where the numbers come from (all snapshots, October 2026):**
- Long-form views, likes, comments, upload dates: `channels/nukeit/data/video_meta.json` (13 videos).
- Reel views, likes, comments, length: `channels/nukeit/transcripts/reels_68_tanglish.txt` and `channels/nukeit/data/reel_labels.tsv` (68 reels, numbers typed on 20 Oct 2026).
- Reel posting date and time (IST): `channels/nukeit/data/reel_post_times_ist.tsv` (decoded from the shortcodes).
- Shorts titles and views: `channels/nukeit/data/shorts.json` (154 Shorts).
- Pillar, format and peg labels: `channels/nukeit/data/reel_labels.tsv` and `docs/STATS.md`.

**Data caveats you must keep in mind:**
- Views keep changing. Re-pull before quoting any number in a pitch.
- Long-form video age is not controlled: a 2025 video has had more time to collect views than an October 2026 one.
- Some reel numbers in the transcript PDF disagree with the live Apify play counts (finding B.31 in `reels_channel_decode_and_trends.md`): DeVzpMBjIRS shows 110K in the PDF vs 25.3K plays; DeEbQVWDbiI 119K vs 51.6K; DZxALKivVOH 198K vs 115K.
- Two "unique script" counts exist: 47 (11 repost groups, `reels_stats.py`) and 53 (8 groups, `verify.py`). This file uses 47 unless it says otherwise.
- `video_meta.json` gives `channel_follower_count` as 87,600 for most rows but 876 for two rows (GTA, Jana Nayagan). 87.6K is the real figure (`longform_channel_decode_notes.md`); the 876 rows look like a scrape glitch.

**Transcript rules used here:** quotes are short Tanglish snippets with `[m:ss]`. Lines tagged `[unclear]` are never quoted. Numbers tagged `[?]` are treated as uncertain and are not quoted as fact. Reels have no timestamps, so reels are cited by rank and shortcode (for example "reel #8, DZjVXu_v6ui"). For three long-form videos we use the Gemini copies in `transcripts/longform_tanglish/Nuke by me transcripts/`, with their SRT times rounded to `[m:ss]`:
- Who Really Runs India (KS7AELgcSwA): `gemini-code-1792501923456.txt`
- One Family Controls Pepsi (Va2KQnDwaHc): `gemini-code-1792500441604.txt`
- India's Secret Gold Move (0zqJ-rUnI4A): `gemini-code-1792502090773.txt` (the transcripts README says to prefer it over the Whisper copy)
- Land / McDonald's (wcAjXgILKyU): `gemini-code-1792501277732.txt`
- Kinder Joy (13BPK6LvtBs): `gemini-code-1792500908138.txt`
- Shrinkflation / Boomer (EsR0MeKh0mU): `gemini-code-1792500754582.txt`

---

## 1. The evidence NukeIt itself uses, on screen and in speech

This section answers: what kind of proof does the founder put in front of the viewer, and how does he phrase it? It is decoded from all 12 talking long-form videos and all 68 reels.

### 1.1 The 14 evidence types, with examples

| # | Evidence type | Example from the transcripts (EVIDENCE) | How it is used |
|---|---|---|---|
| 1 | **Company financials and filings** (revenue, profit, segment mix) | IPL: "CSK-udaiya FY2024-udaiya revenue evlo theriyumaa, kittathatta 676 crores" [2:41]. GTA: "Indha varusham avargal revenue ₹56,000 crores-lirundhu" [5:39], then "₹68,000 crores-aaga grow aagum" [5:42] (Take-Two's promise to Wall Street). Reel #7 (DeEbQVWDbiI): TOTO's chuck is "just 9% dhaan" of sales "aana adhilirundhu vara profit 51%". | The spine of every "who makes money" video. Usually one company, 2-4 numbers. |
| 2 | **Revenue split / pie of a whole system** | IPL: "IPL-oda 75% of the revenue," [1:03] "Verum TV-oda broadcast rights-la irundhu mattum varugiradhu" [1:05], then 12% sponsorship [1:27], 5% central sponsorship [1:37], 3% tickets [1:53], 1% merchandise [1:55]. Reel #16 (DaNa1Dtvv5P): "petrol price-a 4 parts-a pirikkalaam". | Turns a system into a countable list. This is the long-form hit pattern (see 1.4). |
| 3 | **Ownership stakes** (who really owns what) | IPL: "Aanaal avar verum 55%-a thaan own panraaru" [2:13] (SRK and KKR); "Preity Zinta verum 23% idhu thaan own panraargal" [2:21]. Pepsi family: Varun Beverages runs "39 bottling plants and 100 warehouses" [1:37]. | The "hidden owner" reveal. Pepsi family (198K) is built entirely on it. |
| 4 | **Regulator rules and legal thresholds** | Banks: "Ippo RBI-oda CRR rate evvalavunna 3%." [2:46]; DICGC "₹5 lakh varaikkum 100% guarantee-aa thiruppi koduthuruvaanga" [6:13]. RTE: 25% seats rule [1:16-1:22]. Jana Nayagan: "Tamil Nadu-la ticket price-ku government vandhu oru limit vechirukkaanga" [4:22]. Reel #12 (DZpPUplv8jG): "Unga savings account-la, varushathukku 10 lakh rupees-ku mela, cash deposit aana, notice varum." Reel #20 (DZuYXJ7vitn): "RBI rules padi, neenga kudutha rent-oda 100 times mattum dhaan tharuvom-nu solraaru." Kinder: "US government oda 1938 Food, Drug, and Cosmetic Act padi" [2:36]. | The "hidden rule" reveal. Phrased with "padi" (as per). |
| 5 | **Government data and official reports** | Gold: "Innikki RBI kitta 880 tonnes of gold irukku" [1:03]. Reel #11 (DY_8zG-Pb4u): "Last year mattum RBI 23.8 billion kizhinja notes-a destroy pannirukkaanga". Reel #5 (Da5EEuBvBtG): "Ippo India-ku vandhirukkura NFHS survey padi". NEET: "AK Rajan committee report padi" [1:12]. Who Runs India: "Dharmapuri la 2024 la 81% per vote pottrukaanga" [9:25], vs 53% in the city. | Authority for macro claims. NFHS and RBI data are "data pegs" (see section 4). |
| 6 | **Named academic studies and economists** | RTE: "So indha video-la Harvard study-la enna aachu?" [0:54]; "Gautam Rao idhu oru natural / experiment-aa paarthaar" [2:16-2:18]. Reel #15 (DZHuSxTPltv): "1954-la, Arthur Lewis-nra oru economist kondu vandha theory dhaan dual sector model." Reel #22 (DYMBgnvPbiZ): "Abhijit Banerjee-nu oru economist panna study padi". | Gives the "named concept" its credibility. Often a foreign study, which the founder then brings to India. |
| 7 | **Consultancy, index and trade reports** | Reel #8 (DZjVXu_v6ui): "McKinsey report padi, India thaan world-oda number 1 burnout country-a irukku". Reel #14 (DYl8WgHOHRw): "andha Economist-oda Jan 2026 data padi" (Big Mac Index). Land: "according to Knight Frank and local trends" [4:23]. Jana Nayagan: "Reports padi indha movie-udaiya OTT rights" [0:48] (trade reports). | Quick authority for a single big number. |
| 8 | **A historical case study inside the video** | GTA: "1970s-la, Japan-la, Nestle, coffee flavour introduce pannanum-nu ninaichaanga" [4:31]. Banks: "September 2019, Mumbai & Pune-la work aayittu irundha PMC Bank" [4:41], with ₹8,800 crore of loans and ₹6,500 crore to one company [5:02-5:05]. Land: Ray Kroc's "real estate business" line [2:32]. Shrinkflation: Toblerone [1:14] and the American Airlines olive saving $40,000 [1:45]. | A second story that proves the mechanism is real, or a failure case that raises the stakes. |
| 9 | **Cross-country comparison** | Gold: "Aanaa idhey Bangladesh-la verum 3 months-ku irukku" [5:03] (import cover), plus "2022-la Sri Lanka-voda nelamaya yosichi paarunga" [5:09]. NEET: the US entrance exam "7.5 hours kittatthatta nadakkudhu" [1:38]. Reel #31 (DZNEUwDPfsF): China 906 billion vs USA 1.1 trillion on education. Reel #14: Switzerland ₹680 burger vs Chennai ₹220. | Makes India's number feel big or small. |
| 10 | **A Tamil-scale benchmark** (compare to cinema or a known total) | IPL: "Andha total movies-oda box office collection mattum 13,395 crores" [0:34], against IPL's ~13,000 crore. GTA [0:00]: one game beats a year of Rajini, Ajith, SRK, Vijay films. Pepsi family: "namma Kollywood oda yearly revenue ve 3,500 kodi lendhu 4,000 kodi thaan" [0:17]. | The opening shock. Every long-form hit opens with one (see `longform_channel_decode_notes.md`, Script DNA step 1). |
| 11 | **Our own worked arithmetic / a simple model** | Banks: ₹100 becomes ₹97 then ₹94, so "Total digital money ₹291" [3:50]. Gold (Whisper copy): a $100 product costs $150 after a 50% tariff [1:54-2:00]. NEET: "Indha available seats-a naan 100-aa eduthukkiren" [2:42], split 39 / 46 / 15. Gold (Whisper copy): iPhone ₹84,000 last year vs ₹95,000 now [4:38-4:46]. Jana Nayagan: "28 naalaikku daily 35 crores-kku mela" [5:48]. | Follow one amount of money through the system. This is the founder's favourite teaching device. |
| 12 | **Ground truth: field checks, vox pops, experts asked** | Jana Nayagan: "Idhukkaaga naanga Bangalore-kku direct-aa travel panni paathom" [4:31], then "Anga oru ticket ₹800-nu vithirundhaanga" [4:34]. NEET: "Naanga engalukku therindha doctors-ta visaarikkumbodhu" [4:20]. Who Runs India: street interviews ending "Theriyadhu pa adhellam namakku." [1:22]. Land: Neeya Naana loss clips [0:47]. | Proof that "we checked ourselves". The decode notes call this "ground truth". |
| 13 | **News clips and dated news events** | Gold: "May 10-aam thedhi Prime Minister Modi Indian people kitta oru periya request vekkiraaru" [0:00]; next day "Titan, Kalyan Jewellers ... 10 percentage varaikkum crash aagudhu" [0:36]. Reel #36 (DYUbq5-PSCi) plays an English news line about Modi's gold appeal. Jana Nayagan [1:10] plays a news clip on the leak (Whisper translated it, so not quoted). | The peg. Used in the first 10 seconds. |
| 14 | **Market and stock data** | GTA: Take-Two's stock is falling despite record pre-sales, explained by "Buy the rumor, sell the news" [5:27]. Pepsi family: Devyani listed at ₹90 a share, now ₹180. Gold: the jeweller stocks' crash [0:36]. | Shows the money world reacting. Note the risk: GTA ends on a stock buy call (see 1.5). |

Other proof devices that appear less often:
- **A personal credential.** In reel #8 the narrator says the CA / Big-4 audit job is one he did for 4.5 years (finding A.24 records this; the exact line is not quoted here because it sits next to an `[unclear]` tag).
- **A pointer to proof off screen.** Reel #3 (DZxALKivVOH): "description-la mention pannirukken check pannikonga". RTE: "Namma government-oda official link ennanna," [5:28] then the RTE portal, and "Description-lume thaaren, check panni paarunga." [5:33]. Land: "So ippo naanga screen la kaatla" [6:21] (a checklist on screen). Reel #5: the full source is "comment-la pin pannirukken".
- **A claim of being first.** Who Runs India: "Tamil YouTube history laye indha hierarchy ah" [1:56] (decoded at this depth for the first time).

### 1.2 How NukeIt phrases evidence (the trust vocabulary)

EVIDENCE: these phrases recur across the transcripts.

| Phrase | Meaning | Example |
|---|---|---|
| "[source] padi" | as per [source] | "McKinsey report padi" (reel #8), "NFHS survey padi" (reel #5), "Reports padi" (Jana Nayagan [0:48]) |
| "Naan sollala, [X] solraanga" | I'm not saying it, X is | "Naanga sollala, scientists solraanga." (reel #45, Dd_tUOOllSX); "naan sollala, economist solraanga" (reel #35, DZe-59uP5zj); "Idha naan sollala, Rajan committee-ye idha mention panniyirukkaanga." (NEET [2:11]) |
| "kittathatta", "approx", "roughly" | about | "kittathatta 676 crores" (IPL [2:41]); "Andha padathin budget roughly 550 crore." (Jana Nayagan [5:06]) |
| "endru sonnaargal / solgiraargal" | they say (not confirmed by us) | "budget approximately ₹500 crore endru sonnaargal" (Jana Nayagan [0:07]) |
| "Idhu unmaiyaave nadandha oru story." | this really happened | reel #20 (bank locker) |
| Honest limit lines | we don't know yet | "Public-aaga release aagala" (Jana Nayagan [3:38]); "Aanaa idhukkaana answer release-kku appuram thaan theriyum" ([6:32]); "Adhellaam illa, innum idha humans mela test-e pannala." (reel #64, DeHFfbFElqE) |

INFERENCE: the founder hedges with words, not with on-screen source cards. A viewer hears "padi" or "kittathatta" and trusts it. That is why our fact-check must be stricter than his on-screen style: the hedge words make a wrong number sound safe.

### 1.3 How much evidence per video, and how dense

EVIDENCE (from the transcripts):
- **IPL (324,218 views, 8 May 2026):** about 20 hard numbers in under 6 minutes: revenue, a 6-part revenue split, two ownership stakes, two team P&Ls, a ₹16,660 crore sale, a ₹20 crore prize, a ₹50,000 crore economic impact.
- **Who Runs India (105,913 views, 22 Apr 2026):** salary and perks for 8 posts (councillor to President), plus voter turnout data, plus vox pops.
- **Banks (12,843 views, 10 Oct 2026):** 3 regulator ratios (CRR, SLR, DICGC), one worked model (₹291), one failure case (PMC Bank).

INFERENCE: the long-form hits do not have more sources than the misses. Banks is as well sourced as IPL. What differs is the topic (see 1.4). So the research job is not "find more numbers"; it is "find a system with a mass Tamil emotion, then find the numbers that map it".

### 1.4 How NukeIt chooses topics (decoded from performance)

This is what the numbers say the founder picks, and what works.

**Long-form (EVIDENCE, `video_meta.json`):**

| Views | Likes | Comments | Upload | Video | Topic type |
|---|---|---|---|---|---|
| 324,218 | 4,047 | 481 | 8 May 2026 | IPL Is NOT Cricket | System of a mass passion (BCCI, teams, owners, sponsors, you) |
| 197,539 | 4,865 | 541 | 25 Jan 2025 | One Family Controls Pepsi, KFC | Hidden owner behind daily brands |
| 105,913 | 4,201 | 292 | 22 Apr 2026 | Who Really Runs India | Civic power, salaries and perks (#tvk tag) |
| 47,512 | 663 | 71 | 25 Sep 2026 | GTA 6 strategy | Pricing psychology + business model |
| 20,980 | 1,017 | 94 | 12 Jul 2025 | Don't Buy Land (McDonald's) | Middle-class dream + brand trick |
| 14,826 | 521 | 94 | 4 Jul 2025 | Kinder Joy banned in US | Brand story |
| 14,033 | 670 | 61 | 14 May 2026 | India's Secret Gold Move | Macro via your wallet |
| 12,843 | 322 | 23 | 10 Oct 2026 | Truth About Banks | Money system |
| 10,438 | 501 | 94 | 27 Jun 2025 | Shrinkflation | Consumer trick |
| 9,170 | 310 | 51 | 26 Jul 2025 | Brand quiz | Game |
| 8,354 | 478 | 82 | 21 Jul 2026 | Jana Nayagan ₹1,000 crore? | Film economics forecast |
| 6,088 | 255 | 53 | 23 Jul 2026 | NEET protests | Policy debate |
| 4,024 | 206 | 18 | 1 Aug 2026 | Rich & poor kids (RTE) | Policy + study |

**What separates hits from misses** (from `longform_channel_decode_notes.md`, which is our earlier INFERENCE from this table):
1. **A system, not a trick.** The 3 hits each map 5+ players and the money between them.
2. **A mass Tamil emotion object:** cricket, a daily cool drink, your vote.
3. **"You pay for it" framing.** IPL ends with "Neengalum naanume" [5:33] (you and me pay for it).
4. **Peg timing:** IPL went up mid-season; Who Runs India in TN election week.
5. **Policy debates flop even when trending** (NEET 6,088; RTE 4,024): no money mechanism to reveal.

**One-trick topics belong in Shorts (EVIDENCE, `shorts.json` vs `video_meta.json`):**
- Shrinkflation: Short "Shrinkflation vs ₹1: How Boomers Kept the Price Constant for Decades!" 1.1M vs long-form 10,438.
- Kinder Joy: Short "Why Kinder Joy is a Marketing Masterpiece" 786K vs long-form 14,826.
- Jana Nayagan: Short "Will Vijay Create History With Jana Nayagan?" 305K vs long-form 8,354.
- Campa: Short "Why Campa Cola Is Suddenly Everywhere?" 775K, and no long-form yet.

**Reels (EVIDENCE, `reels_channel_decode_and_trends.md` Part A and `docs/STATS.md`):**
- Pillar P1 "hidden economics of everyday/taboo objects": 14 reels, 3.09M views (63% of all). Karex condom moat 1.7M (47,800 likes, 469 comments); Men's Underwear Index 1.1M (79,100 likes, 605 comments).
- Pillar P2 "your money & the system": best-version median 38K; the steadiest floor.
- Pillar P4 "policy debates": median 12.9K per unique script; the weakest.
- Pillar P5 "foreign brand stories": median 10.7K; Dubai DIFC 4,444, Uber 5,547, bubble wrap 6,138.

**The founder's topic lenses** (INFERENCE from transcripts, findings A.23 to A.30):
- "Every cheap object hides a money law" (condom, underwear, toilet, burger).
- "Your wallet or body first, the economy second" (your bank balance, your height, your job's burnout rank).
- "One shocking number pair with a local anchor" (TN petrol ₹108 vs ₹88 elsewhere; Pondy plate vs Chennai).
- "Mood-peg evergreen beats raw news" (see section 4).
- "Tamil fandom as a Trojan horse" (Vijay anna, Thalaivar, Suriya, Rajini).
- "A counter-intuitive winner beats the obvious one" (toilet company out-earns NVIDIA in reel #7).
- "Shorts are a lab and a funnel" (2-6 hook versions per script; NUKE / Jio / CM keyword comments).

**Shorts and long-form overlap (EVIDENCE, with a caution):** 12 of the 13 long-form videos have one or more Shorts on the same topic (`topic_selection_method.md` section 5). Which came first is unknown, so "he tests in Shorts first" is NOT proven. Treat it as a correlation only.

### 1.5 Where NukeIt's own evidence went wrong (research lessons)

EVIDENCE: the playbook's fact-check log (`nukeit_scripting_playbook.md`, Appendix C) lists errors in the founder's published scripts. Each one is a research lesson for us.

| Video | What was said | The problem | Research lesson |
|---|---|---|---|
| Gold | 26% + 25% = 51% tariff (Whisper copy [1:28-1:38]) | The August rate was 25 + 25 = 50% | Add percentages from the source, not from memory |
| Gold | Oil "second largest import"; Russia's gold frozen in 2022 (Gemini [8:39]) | Oil is the largest import; Russia's frozen assets were forex reserves held abroad | Check the exact asset and ranking |
| Banks | "Verum minimum capital ₹500 crore irukkaa" [4:24] | Universal-bank minimum is now ₹1,000 crore (verify) | Old rule numbers go stale |
| Banks | NPA used for the withdrawal cap [5:38] | Caps came from RBI directions; NPA means bad loans | Check the term means what you say |
| Banks | "Unity Finance Bank" [6:53] | Real name is Unity Small Finance Bank | Names are facts too |
| Pepsi family | Jubilant owns Burger King and McDonald's; Devyani "116%" oversubscribed; "16 madangu" | Jubilant runs Domino's, Popeyes, Dunkin'; Devyani was oversubscribed about 116 times; ₹1.38 lakh crore vs ₹4,000 crore is about 34x | Recompute every "x times" |
| Kinder | Kinder Joy launched in 2011 | 2001 | Check launch years |
| GTA | 10,000 crore, then ₹10 crore [?], then 9,500 crore; "buy TTWO" via "RBI certified apps" [8:04] | Numbers drift; it is a stock buy call | One number, one source; no investment advice (SEBI) |
| Reel #34 (DbS1Gx-Pg_u) | Job losses stated as an outcome; "World-laye India-la dhaan" | 11-18 lakh was a projection (TeamLease); other countries give equal or longer leave | Say "projected"; avoid "world's only" |
| Reel #45 (Dd_tUOOllSX) | Your dress makes you smart | The study shows you are seen as smart | A trust line ("scientists solraanga") cannot fix an overclaim |
| Reel #43 (DaiBfG8vyIw) | Import bill "11.5 aayiram kodi" | Off by about 100x (lakh crore); E20 vs E85 mixed up | Units: crore vs lakh crore |
| Reel #32 (DYYvTWVPkwW) | "10x" revenue | $4B to $21B is about 5x | Recompute growth multiples |

INFERENCE: most of the founder's errors are (a) arithmetic drift, (b) stale rule numbers, (c) a study stretched past what it found. These are exactly the failures our fact-check method (section 3) is built to catch. When we pitch, we can quietly fix them; we never repeat them.

---

## 2. Topic discovery and selection: the method that worked for us

EVIDENCE: `playbook/topic_selection_method.md`, the two briefs, `longform_topic_research_and_factcheck_2026-10-20.md`, `reels_topic_research_and_factcheck.json`, `reels_channel_decode_and_trends.md`, `docs/PROJECT_HISTORY.md`.

### 2.1 The quality bar (the user's own words)

Quoted in `topic_selection_method.md` section 1 (chats 2 and 3):
- "Don't leave any single word, any single data, any single thing".
- "take do three to four iterations again and again" and "think in both direction".
- "It should be fresh, angle should be fresh, topic should be fresh".

So topic work is slow and deep: read everything first, research in parallel lanes, judge independently, fact-check skeptically, iterate before showing. (Small layout fixes are the opposite: fast, change nothing else.)

### 2.2 Discovery: where the ideas came from

**Long-form run (chat 2, 20 Oct 2026): 3 parallel trend scanners, one lane each.**

| Lane | Report | What it scanned | Its top picks |
|---|---|---|---|
| (a) Tamil entertainment, sports, tech | Report 1 | Box office (Jana Nayagan, Jailer 2), Diwali releases, theatre vs OTT fight, IPL sales and calendar, CSK, chess, GTA 6, real-money gaming, AI apps | Jailer 2 ₹424 cr in 4 days; GTA 6 launch week; "Why pay ₹16,660 crore for RCB?"; Dream11 after the ban; who earns from a Tamil blockbuster |
| (b) Tamil Nadu politics, economy, Deepavali | Report 2 | White paper debt, freebies, free bus, omni-bus fares, Parandur airport, Sivakasi, TASMAC | Debt vs freebies; free bus vs omni-bus; Parandur; Sivakasi; TASMAC |
| (c) India consumer and business | Report 3 | Festive sales, quick commerce, food delivery fees, GST, Campa, shrinkflation, IPOs, H-1B, gold | Jio IPO; UPI fee; Zepto valuation; gold before Dhanteras; Campa ₹10 war; iPhone made in TN |

Rules each scanner followed (EVIDENCE from the reports):
- **Tag every claim by source strength.** Report 2 used "[V] confirmed by an established outlet, [S] only secondary or aggregator sites, [U] could not verify". Report 3 marked "[verify]" for single-source or conflicting items.
- **State tool limits openly.** Report 3: "my tools couldn't open Moneycontrol, ET, Mint, BusinessLine or Reuters". So many figures came from secondary outlets and were flagged.
- **List the coming dates.** Report 3 ended with "Coming up: RBI meeting minutes 21 Oct; ... Jio listing ~28 Oct; Dhanteras 6 Nov; Deepavali 8 Nov; RBI meeting 2-4 Dec."
- **Name the context that changes angles.** Report 1 opened with "Vijay is now Tamil Nadu's Chief Minister", which changed every cinema and politics angle.
- **Pick by a 3-part test:** "trending now + lots of public data + hidden money mechanism" (Report 1, Report 3 headers).

**Reels run (chat 3, 20 Oct 2026): one automated workflow, 23 agents.**
1. **Understand (4 scans):**
   - decode all 68 reels (`reelAnalysis`, findings A.1 to A.31);
   - Instagram ranking rules plus an Apify scrape of 6 peer accounts and 80 NukeIt reels, about $1 (`igTrends`, B.1 to B.38);
   - dated Oct-Nov 2026 news hooks, each with the past reel it must not repeat (`nowTrends`, C.1 to C.22);
   - a separate rumour check on the Kaviya-Anirudh wedding (`kaviya`).
2. **Ideate: 4 idea lenses x 8 ideas = 32 ideas.**
   - `pil` = **pillar replicator** (copy a proven pillar's mould with a new object);
   - `tre` = **trend-jacker** (a dated news hook);
   - `mon` = **money utility** (protect-your-money rules);
   - `tam` = **Tamil culture** (a Tamil ritual, habit or bill line).
3. **Judge:** 3 independent judges, then a synthesis picked 6 plus 5 reserves.
4. **Verify:** one skeptical fact-checker per idea, 11 in all.

The workflow script is saved in `archive/session-export-2026-10-21.zip` (path in `topic_selection_method.md` section 2) and can be reused as a template.

### 2.3 The idea card (what every candidate must carry)

EVIDENCE: every one of the 32 reel ideas in `reels_topic_research_and_factcheck.json` has these fields:

| Field | What goes in it | Example (mon-05) |
|---|---|---|
| `id`, `pillar`, `timing` | Lens id, which NukeIt pillar it copies, NOW or TIMELESS | mon-05, P2 Your money & the system, TIMELESS |
| `topic`, `angle` | One-line topic; the twist in one or two sentences | "RBI makes the bank pay you Rs 100 for every day it is late" |
| `why_chosen` | Which proven NukeIt reel it copies, with its views | Copies the IT-notice list reel (70.4K, 2,487 likes) |
| `why_now` | The dated peg, or why it is evergreen | Diwali shopping and travel bring failed transactions |
| `why_tamil` | The Tamil anchor | An ATM queue in T. Nagar during Diwali |
| `format` | Skit, quiz, countdown, bill breakdown | Countdown list |
| `hook_tanglish` | The first lines in Tanglish | (a draft hook) |
| `story_flow` | 4-6 beats | 6 beats |
| `share_line` | The roast-a-friend share line | the friend who lost cash at the ATM |
| `claims_to_verify` | Every claim the checker must test, with what is already verified and what is "from memory, verify" | "'Almost nobody claims it' is an inference, not data" |
| `sources` | URLs | RBI circular link, the copied reel's link |

INFERENCE: the `claims_to_verify` field is the most important. It forces the idea writer to admit which lines are guesses before the checker sees them.

### 2.4 The scoring rubric

**Long-form: 8 tests, each 1-5, total out of 40** (`topic_selection_method.md` section 3).

| Test | Question |
|---|---|
| Mass hook | A mass Tamil emotional hook (cricket, cinema, a daily brand, your vote, your money)? |
| System | A whole system of players and money, deep enough for a long video? |
| Timing | A news peg in the next 2-6 weeks? (Timeless topics score lower here, and that is fine.) |
| Data | Can the key numbers be verified? |
| Wallet | Does it hit the viewer's own wallet? |
| Founder fit | "Who makes money here, and how are they nudging you"? |
| Safety | Low risk on politics, fan wars, legal? 5 = safe. |
| Novelty | New for the channel? |

Worked scores from v1 (20 Oct 2026): omni-bus 38, UPI 38, TN ₹2,500 debt 35 (safety 2), CSK 34, Campa 34, Jio IPO 34, Lalithaa 33, Sivakasi 32, Jailer 2 vs Jana Nayagan 26 (safety 2, novelty 2).

**Reels: 3 judges, each scoring /10, each with a different lens** (EVIDENCE, `synth` in the JSON):

| Judge | Lens (from its rationale) | Its top score |
|---|---|---|
| 1 | Virality: "curiosity gap inside 6 seconds, taboo-but-safe, built-in humour, and a 'send to that friend' line" | pil-2 and pil-3 at 9 |
| 2 | Evidence and safety: opened the cited primary pages with WebFetch and recomputed the EMI maths | pil-2 at 8.5 |
| 3 | Repeat risk and fit: checked every idea against all 68 reel transcripts and all 154 Shorts titles, and found 3 near-repeats the no-repeat list missed (Morbi tiles, a train-ticket Short, the popcorn decoy in a long-form) | tre-01 at 9 |
| Synthesis | Combined the three (scale not documented in the file); tre-05 Zoho top at 42.5, then pil-2 38, tam-03 35 | final 6 + 5 reserves |

**The honest-confidence rule** (`topic_selection_method.md` section 7): never say "100% sure". Say which part is evidence (the patterns of what hit and flopped) and which part is judgement (the specific topic). We cannot know the founder's plans, sponsors or call notes. That is exactly how omni-bus slipped through.

### 2.5 Mix rules

EVIDENCE (`topic_selection_method.md` section 4; both briefs):
- **One pick per topic area.** The user: "all five topics should be in different niche ... check the variety of his channel and replicate the same thing."
- **Mix NOW and TIMELESS, and label each.** The user: "make some timeless content also, like how you made that cola thing."
  - Final long-form brief: 3 NOW (Sun TV, CSK, Diwali discount) + 3 TIMELESS (Campa, MRF, Hatsun).
  - Reels brief: 4 NOW (Anirudh, Zoho, jewellery wastage, wedding) + 2 TIMELESS (Tirupati hair, pink tax).
- **No double-dipping a hook inside one set.** The reel synthesis dropped popcorn (pil-1) partly because its Jailer 2 hook "would use Sun twice", and dropped the Anirudh cold open from the wedding reel so "the couple appears only once".
- **No two faith hooks in one set.** tam-01 (Purattasi) lost its spot partly "because it would be a second faith hook next to pil-3" (Tirupati).
- **Balance the cast.** Pink tax was chosen partly as "a Swetha-led reel" that "balances the 'pasanga' one" (reels brief, reel 5).

### 2.6 Prefer sequels to proven hits

EVIDENCE (`topic_selection_method.md` section 5; long-form brief "Why this topic" lines):

| Proven NukeIt hit | Our sequel |
|---|---|
| "IPL Is NOT Cricket" long-form, 324,218 views | CSK without Dhoni |
| "This One Family Controls Pepsi, KFC..." long-form, 197,539 views | Sun TV: one family owns Jailer 2 and 3 cricket teams |
| "Why Campa Cola Is Suddenly Everywhere?" Short, 775K, no long-form yet | Campa vs Coke and Pepsi |
| Trick Shorts: Apple store 789K, Zomato 50% off 299K | Who pays for your Diwali sale discount? |
| Childhood-brand Shorts: Kinder Joy 786K, Boomer 1.1M | Arun Ice Cream vs Aavin (Hatsun) |
| Reel: TOTO "AI's surprise winner" 119K | Zoho "AI's surprise victim" |
| Reel: Men's Underwear Index 1.1M (7.2% like rate) | Pink tax, the female-led mirror |
| Reels: Karex 1.7M, Underwear 1.1M | Tirupati hair, "the exact mould" of a personal, slightly taboo object with a global twist |

Every brief section starts with a "Strategy:" line that names the proven hit being copied. INFERENCE: this is the single most persuasive line for the founder, because it uses his own numbers.

### 2.7 Hard filters (the do-not-pitch rules)

Run every pick through these. EVIDENCE from `topic_selection_method.md` section 6, the backlog, and the reel judges:

1. **The founder's own examples are off limits.** Diwali omni-bus fares scored 38/40, the joint top score, and were still wrong: the founder had used it as his own example on the call. It also kills reel idea tre-02.
2. **Never take a political side.** The TN ₹2,500 debt topic (safety 2/5) was not carried forward.
3. **No opinion debate without a money mechanism.** NEET long-form 6,088 and RTE 4,024; the policy pillar P4 is the weakest on reels.
4. **No forecast the event can overtake.** Jana Nayagan "₹1,000 crore?" got 8,354; the film ended around ₹325 crore (Report 1).
5. **One-trick ideas stay Shorts.** Shrinkflation Short 1.1M vs long-form 10,438.
6. **No repeats unless the angle is clearly new.** Check: the long-form list, the 154 Shorts titles, finding A.31 (already-used IG topics), the backlog. The user's allowed exception: Sun again, "in a different angle, different direction, having the hook as Anirudh and Kavya Maran marriage".
7. **No fan-war topics, and no tracker-only numbers as the core.** Jailer 2 vs Jana Nayagan (26/40) was dropped.
8. **No stock tips.** SEBI's 29 Jan 2025 circular bars unregistered creators from investment advice (finding B.35). Add "not investment advice" (MRF, jewellery wastage).
9. **Foreign stories need an Indian or wallet stake.** Dubai DIFC 4,444, Uber 5,547 (finding A.21).
10. **Respect faith and tragedy.** Tirupati: "Put the joke on the friend's motta, never on the offering" (source_documents README). Purattasi: the "Perumal!" punchline was replaced by "Purattasi calendar!". Sivakasi: factory deaths make tone a risk.
11. **Watch Instagram's own reach rules.** Political and social-issue content is limited for non-followers by default (finding B.7). This matters for NEET, RTE, petrol VAT and health reels.

### 2.8 Process failures we hit (so the next run avoids them)

EVIDENCE:
- **13 of 32 reel ideas were never judged.** Judge 3 wrote that "the candidate list in my brief was cut off partway through tam-04", and the synthesis shows tam-04 to tam-08 and all 8 `mon` ideas at 0. The whole money-utility lens was lost. Fix: pass ideas to judges in chunks, and check the count that arrives.
- **The shared web-search budget ran out.** Several checkers wrote that "the shared 200-call limit" was used up before or after their first query. They fell back to fetching primary pages directly (RBI, BSE filings, TTD, NYC DCA PDFs), which often gave better sources than broker notes. Fix: budget searches per agent, and plan for direct primary-source fetches.
- **Paywalled or blocked sites.** Moneycontrol, ET, Mint, BusinessLine, Reuters (Report 3); Indian Express and NDTV (pil-2 check). Fix: record which sources could not be opened and mark the affected claims PARTLY.

---

## 3. The fact-check method

### 3.1 Status words

EVIDENCE (Reports 4 and 7, and the `verified` list):

| Word | Meaning |
|---|---|
| **VERIFIED (V)** | A primary source, or several solid sources agree |
| **PARTLY (P)** | Only trade or secondary reports, or sources disagree. Can go on screen only with a label ("reported", "tracker estimate", "according to PTI") |
| **UNVERIFIED (U)** | No confirmation found. Do not say it |
| **FAILED** | Checked and wrong |
| Extra labels used in the DO NOT SAY table | ESTIMATE, SINGLE CLAIM / SINGLE REPORT, PROPOSAL ONLY, OUTDATED, WRONG LABEL, MISATTRIBUTED, INCOMPLETE, NOT FOUND, NEVER PUBLISHED, SUPERSEDED, RUMOUR, OUR GUESS, CONFLICTS, SECONDARY, WEAK SOURCE, NO OFFICIAL REASON |

Also label your own work: Report 4 marked the ₹1,220 UPI average ticket as "my own division of value by volume"; Report 7 marked cricket at 43% of Sun TV revenue as "my own calculation"; the reels brief marks "~₹25,800 one pavun in 2019" as "our calc".

### 3.2 The claim log (one row per claim)

EVIDENCE: every entry in `verified_facts` has these fields:

| Field | Example (pil-2) |
|---|---|
| `fact` | Sun TV went to the Madras HC against CSK over songs from Jailer, Jailer 2 and Coolie |
| `number` | Rs 1 crore damages sought |
| `date` | 2026-03-13 |
| `source_url` | livelawbiz.com article |
| `status` | VERIFIED |

And every checked idea gets a verdict block: `verdict` (keep / fix / drop), `failed_claims`, `corrected_angle`, `corrected_hook_tanglish`, `corrected_story_flow`, `notes` (what could not be opened, what to check on shoot day).

**What the reels fact-check produced (EVIDENCE, computed from the JSON):**
- 11 ideas checked. **All 11 came back "fix". None was "keep".**
- 160 verified facts: 125 VERIFIED, 35 PARTLY.
- 97 failed claims, between 5 (tre-04) and 13 (pil-3) per idea.
- Most-used source domains: Wikipedia 24, DT Next 17, rbi.org.in 11, bseindia.com 9, Business Today 6, nyc.gov 6, TTD (news.tirumala.org) 5, TNAU 6 (agritech + main site), OEC 3, WIPO 3.

INFERENCE: "every idea needs fixing" is the normal result, not a bad sign. A first-draft angle always overclaims a little. Budget a full rewrite of angle, hook and story flow after the check.

**The long-form fact-check (EVIDENCE):** 9 reports in `longform_topic_research_and_factcheck_2026-10-20.md`: 3 trend scans, 3 fact-checks for v1, 3 for the final brief. Each fact-check lists numbered claims with V/P/U, a URL per claim, then a "Claims that failed" list. All failures were merged into one **DO NOT SAY** table at the top of the file, grouped by topic, with columns Claim / Status / Why, and what to say instead / Report.

### 3.3 DO NOT SAY patterns (the 16 ways a claim fails)

EVIDENCE: grouped from the long-form DO NOT SAY table and the reels `failed_claims`.

| # | Failure pattern | Real examples | The fix |
|---|---|---|---|
| 1 | **Date moved or never set** | UPI fee "starts 15 Oct 2026" (deferred on 13 Oct to "immediately post Diwali"); IPL 2027 retention deadline 15 Nov (that was the 2025 deadline) | Say "after Diwali, date not fixed"; check official notices the day before recording |
| 2 | **Misattribution** | 40/30/20/10 UPI split as the Finance Minister's words (it is PTI's text); "₹2 per transaction" from Payments Council (it is RBI's 2022 paper) | Name the real source: "according to PTI" |
| 3 | **Wrong label on a number** | ₹3,631 cr as "FY24 budget figure" (it was the actual payout) | Payout vs budget estimate vs revised estimate |
| 4 | **Incomplete list** | Flat ₹5 only for rail, telecom, insurance, fuel (utilities and education also) | Copy the full list from the primary notice |
| 5 | **Per-unit read as national (or the reverse)** | "Indians spend twice as much on weddings as on education" (Jefferies' 2x is one wedding vs one child's full education) | Say the unit: "one wedding = 2x one child's education" |
| 6 | **Wrong denominator** | "Aavin has 10-12% of the TN market" (share of milk production); "Campa in 3M outlets" (RCPL's overall reach); "electronics 25-27%" (leaves out mobiles 38-40%) | Ask "percent of what?" |
| 7 | **Company claim used as independent fact** | Campa "double-digit share" (Reliance's own claim) | Use NielsenIQ: Coke + Pepsi fell from 93% to about 85% |
| 8 | **Tracker or trade estimate as hard fact** | Jailer 2 box office (Sacnilk, Pinkvilla); ₹160 cr Prime Video deal (trade report only) | Label "tracker"; leave out unconfirmed deals |
| 9 | **Single source** | Campa's ₹200 cr IPL deal; "OTT prices fell 50%"; distributors lost ₹200 cr on Jana Nayagan | Need a second source or drop it |
| 10 | **Stale or outdated** | Bovonto revenue (latest FY2020); TTD's ₹200 cr (2011-12 only); CSK "7th" (final was 8th); Vembu as Zoho CEO (outdated since Jan 2025); Aavin ₹38 to ₹41 (a second hike took it to ₹44) | Put the year on screen, or find the latest |
| 11 | **Proposal, not rule** | ₹250 multiplex cap / ₹450 premium cap (owners' proposal); omni-bus fare cap "notified" (only a coordination meeting) | Say "proposed" |
| 12 | **Our own guess dressed as fact** | "First two days were 8-9 Oct" (Redseer only says "first two days"); US Jailer 2 ticket $27 (derived from advance sales) | Label "our estimate" or drop |
| 13 | **Single cause for a multi-cause event** | "AI made Zoho's servers 4x costlier" (Vembu gave server prices and AI usage as two separate drivers, plus slower growth); "chicken price set by the Tamil calendar, not inflation" | List the stated causes; say "mostly" or "one big reason" |
| 14 | **Overclaim beyond the study** | Pink tax as a universal rule (GAO 2018: women higher in 5 of 10 categories, men in 2); dress makes you smart (only seen as smart) | Say exactly what the study measured |
| 15 | **Mixed-up measures** | EMI: "longer tenure costs more" (true only in nominal rupees; equal in present value); tomato retail price vs farm-gate price; PVR film hire 39% from a broker note vs the company's own 43.9% | Use the primary filing; name the measure |
| 16 | **Never published, so don't invent it** | A percentage split of who pays for sale discounts (bank vs brand vs platform); a popcorn-tub cost of ₹75; CCPA fines on Amazon or Flipkart | Show "who pays", not percentages; say only what exists |

### 3.4 How rumours were handled

EVIDENCE: four rumour cases, each handled the same way.

| Rumour | What the check found | Wording we allowed |
|---|---|---|
| Anirudh and Kaviya Maran wedding | June 2025: Anirudh posted "Chill out guys, pls stop spreading rumours". 16 Oct 2026: Telangana CMO announced the reception for 21 Nov in Chennai. Indian Express said the confirmation "came not from the couple or their families directly". Greece ceremony only "reported" | "Reception announced (Telangana CMO / Sun News)". Never "the couple confirmed". Greece only as "reported", or left out |
| SRH to be split into a separate company | Sun TV's share jumped about 18-20% intraday on 30 Sep 2026; the company told exchanges it was a "rumour" the same day | Mention only as a denied rumour that moved the share |
| Hardik Pandya to RR | Only a rumour | Not used |
| "Banks told to stock ATMs before the UPI fee" | PIB Fact Check (23 Sep 2026) called it fake | Not used; the 2025 "₹3,000" UPI rumour is a separate, denied story, never mixed with the 2026 rule |
| Madurai fake-COD prank details | Core story verified (Business Today, 18 Oct 2026); "orders worth crores", JCB and tank, "500+ orders", the ₹1.69 lakh TV, any Swiggy statement or police complaint unconfirmed | Use only the core story |

**The rumour ladder** (INFERENCE from these cases, now our rule):
`rumour` < `reported` (one outlet) < `widely reported` (several) < `announced` (by an official body, not the people involved) < `confirmed` (by the people or company involved, or a filing).
Always use the word at the rung the evidence reaches. Re-check the rung on the day of recording. When a check moves a claim up the ladder, mark the old note **SUPERSEDED** (as was done in Report 7 and findings B.34, C.2).

### 3.5 Source quality ladder (what we trust, in order)

INFERENCE from which sources overruled which in our files:
1. **The primary document itself:** the notice, filing, circular, court order, trade database. Examples: Finance Ministry FAQ PDF; Paytm's Regulation 30 filing; PVR Inox BSE investor deck and concall; DGFT Notification 59; OEC/BACI API pulls; TTD releases; RBI circulars; Houlihan Lokey press release PDF; ICRA rating rationale.
2. **Official statements reported verbatim** (minister in Parliament, company to exchanges).
3. **Established outlets** (PTI, Business Standard, LiveLaw, DT Next).
4. **Trade trackers and broker notes** (Sacnilk, Pinkvilla, Sharekhan). Label them. The Arihant note's F&B cost rows did not match the company and were banned.
5. **Aggregators, vendor blogs, social posts.** Never alone.

When a broker note and the company filing disagree, the filing wins (PVR film hire: Sharekhan-derived 38.5-39% vs the company's 43.9-46.1%).

### 3.6 Keep the documents

EVIDENCE: `research/source_documents/` keeps the primary files for 8 topics, each with a README that lists: which idea it supports, the status of that idea (PICKED / RESERVE / DROPPED), each file with its source URL and what number it backs, and a warnings list copied from the fact-check. The Tirupati folder even records the exact OEC API query behind each JSON file, and how to re-run the share sums (`analysis_scripts/oecsum.py`).

INFERENCE: this is what makes a number defensible to the founder months later. If a number cannot be traced to a saved document or a dated URL, it does not go on screen.

### 3.7 Sensitivity checks inside the fact-check

EVIDENCE: the checkers flagged tone, not just facts:
- Faith: Purattasi ("never mock the fasting itself"), Tirupati ("the hair is a devotee's offering").
- Politics: Sun TV family's political links ("keep it about business only"); the wedding guest list is "politically sensitive".
- Respect for people: Dhoni ("respect Dhoni and keep it as CSK's business problem").
- Brands and legal: "Don't name any jeweller"; "we don't call wastage a scam"; Amazon and Flipkart were never fined, so never say they were.
- Money advice: "not investment advice" on MRF and jewellery wastage.

---

## 4. Timing rules

### 4.1 Long-form timing (EVIDENCE: upload dates in `video_meta.json`, pegs from `longform_channel_decode_notes.md` and Report 1)

| Video | Upload | Peg | Views | What happened |
|---|---|---|---|---|
| Who Really Runs India | 22 Apr 2026 | TN election week (Vijay sworn in 10 May, Report 1) | 105,913 | Hit |
| IPL Is NOT Cricket | 8 May 2026 | Mid IPL season; RCB sale agreed 24 Mar ("March 2026-la" [4:32]) | 324,218 | Best ever |
| India's Secret Gold Move | 14 May 2026 | 4 days after Modi's 10 May appeal | 14,033 | Modest |
| Jana Nayagan ₹1,000 crore? | 21 Jul 2026 | 2 days before the 23 Jul release | 8,354 | Flop; the release overtook the forecast |
| NEET protests | 23 Jul 2026 | July protests | 6,088 | Flop |
| RTE (rich and poor kids) | 1 Aug 2026 | RTE admissions season | 4,024 | Flop |
| GTA 6 strategy | 25 Sep 2026 | Pre-order hype (launch 19 Nov 2026) | 47,512 | 4th best |
| Truth About Banks | 10 Oct 2026 | Evergreen; reels posted the same weekend as a funnel | 12,843 | Modest |

**Rules (INFERENCE from the table):**
1. **Peak search window.** Post while the whole state is already talking about the thing (mid-season, election week, pre-order hype). The two biggest 2026 videos sit inside those windows.
2. **A peg helps only a mass-emotion system topic.** Gold, NEET and RTE had pegs and still flopped.
3. **Never pre-empt the result.** A forecast posted before the event gets overtaken. Explain the system; leave the outcome open.

### 4.2 Reel timing (EVIDENCE: `reel_post_times_ist.tsv`, `reel_labels.tsv`, findings A.18 to A.20, `docs/STATS.md`)

- **Mood-peg beats raw news for mega-hits.** May 2026 (12 reels, 3.11M views, median 30K) rode the Iran war, oil and rupee anxiety. Karex was posted 28 May, about 5 weeks after the 21-22 Apr price-hike news, framed as timeless ("war-e vandhaalum, inflation-e vandhaalum", reel #1). Same month, the raw news pegs did poorly: Modi gold appeal 11,300 (14 May), RBI gold 21,100 (15 May).
- **But pegs raise the floor.** Unique scripts: trend median 20,500 vs timeless 13,800; all pegged 24,000 vs timeless 14,700 (`docs/STATS.md`). Every mega-hit is evergreen or mood-pegged.
- **Data pegs work.** NFHS height 131,000 (17 Jul); Big Mac Index 59,800 (21 May). Median of the 2 data-peg scripts: 95,400.
- **Pre-release fandom timing works.** Thalapathy Hindi-market clip 112,000, posted 22 Jul 15:53 IST, the day before Jana Nayagan's release.
- **Late pegs flop.** E85 posted 8 Jul, about 33 days after the 5 Jun launch: 8,820. NEET and RTE reels: 8-13K.
- **News half-life is days.** The judges said Zoho must "ship this week" (tre-05).
- **Long-form funnel on the same day.** Bank long-form uploaded 10 Oct; the "3%" rapid-fire reel went up 10 Oct 19:31 IST and got 167,000 (101 comments, NUKE keyword); its twin on 11 Oct got 110,000 (126 comments).
- **Posting slot.** 36 of 68 reels went out 16:00-18:00 IST, median 16,100; mornings 9,500; 12:00-16:00 9,200; after 18:00 11,300 (finding A.20).
  - **Caveat (our own recomputation from `reel_post_times_ist.tsv`):** counting only the best version of each script, the medians become 16:00-18:00 19,900 (n=31), 12:00-16:00 59,800 (n=7), mornings 19,750 (n=4), after 18:00 23,200 (n=5). The off-hour slots look weak in the all-reels view mostly because the October test variants were posted at odd hours. INFERENCE: 16:00-18:00 is the house default, but the slot advantage is not proven.
- **Weekday:** not decodable. Best-version medians by weekday swing from 12,900 (Mon) to 101,200 (Sun, n=4). The samples are too small to use.
- **Cadence:** a 54-day gap (2 Aug to 25 Sep) then 24 reels in Oct 2-17 at a median of about 4K (mostly re-cuts). INFERENCE: avoid long gaps followed by bursts.

### 4.3 Peg types (the taxonomy we use)

From `docs/STATS.md`: **timeless**, **trend-framed-timeless** (a timeless idea told through a news hook: Karex), **trend** (current news), **data-peg** (a new data release), **LF-peg** (promotes a long-form), **seasonal** (a time of year: income-tax notice triggers in June), plus our brief labels **NOW** (a dated peg with a posting window) and **TIMELESS** (any week).

### 4.4 The posting windows we set (EVIDENCE: briefs and `PROJECT_HISTORY.md`)

| Pick | Window | Reason |
|---|---|---|
| Sun TV / Jailer 2 | by about 3 Nov 2026 | While Jailer 2 is in theatres |
| Diwali sale discount | by 1 Nov (Diwali 8 Nov) | Inside the sale; "the last Diwali" before the 1 Jan 2027 30-day price rule |
| CSK without Dhoni | mid-Nov to early Dec | Before the likely 15-16 Dec auction in Goa |
| Campa, MRF, Hatsun | no deadline | TIMELESS |
| Zoho reel | "this week" (from 20 Oct) | Appraisal season; news half-life of days |
| Jewellery wastage reel | before Dhanteras 6 Nov | Gold buying season |
| Wedding reel | muhurtham season, after Deepavali | Wedding season |
| Anirudh music-rights reel | around the 21 Nov reception | The hook |
| Tirupati hair | any time; boost Nov to Jan | Pilgrimage season |
| Flood insurance (tre-06, reserve) | the first heavy-rain alert | Chennai rains |
| IPL winner's curse (tre-07, scored lower) | auction week | Judge: "would score about 8 in auction week" |

### 4.5 The Tamil calendar of pegs (INFERENCE, assembled from dates in our research files; check each year)

- **Pongal** (January): big film releases (Jana Nayagan was first meant for Pongal, Report 1).
- **IPL season** (about March to May) and **auction** (December): the channel's best topic family.
- **Elections** (TN Assembly in April-May 2026): civic and power topics.
- **Purattasi** (mid-Sep to mid-Oct; 17 Sep to 17 Oct in 2026): meat demand dips; the first Sunday after is the peak.
- **Deepavali** (8 Nov 2026), **Dhanteras** (6 Nov 2026): sales, gold, crackers, bus fares, bonus.
- **Muhurtham / wedding season** (right after Deepavali): weddings, gold, gifts.
- **Karthigai / Sabarimala / pilgrimage season** (about mid-Nov to Jan): faith-linked money topics, carefully.
- **Chennai monsoon rains** (Oct to Dec): insurance, flood topics.
- **IT appraisal season** (Oct): salary topics (Zoho).
- **RBI policy meetings** (7 Oct and 2-4 Dec in 2026): EMI and rate topics.
- **Big release weeks**: post one day before release, never a forecast of the result.

### 4.6 Re-check rules before recording

EVIDENCE (`research/README.md`, backlog): "Fast-moving items (dates, prices, box office, deadlines) must be checked again before recording." The backlog's "Re-check before use" column names them: box office, retention and auction dates, share prices (MRF), Aavin collection and price, fee start dates (UPI), Sivakasi court outcome.

---

## 5. Step-by-step research workflow for a new NukeIt topic

Follow these steps in order. Each step ends with a checklist.

### Step 0. Load what we already know (30 minutes)

Read, in this order:
1. `research/longform_topic_backlog.md` (what is already PICKED, RESERVE, DROPPED, DO NOT PITCH).
2. `playbook/topic_selection_method.md` (the rules).
3. `research/longform_topic_research_and_factcheck_2026-10-20.md`, the DO NOT SAY table.
4. `research/reels_channel_decode_and_trends.md`, finding A.31 (already-used IG topics) and the "AVOID REPEATING" list in Part C.
5. `data/longform_video_list.tsv` and `data/shorts.json` titles.

Checklist:
- [ ] I know every topic already made or pitched.
- [ ] I know the DO NOT PITCH list (omni-bus) and why.
- [ ] I know the founder's own examples from the latest call, if the user has shared them. (If not, ask.)

### Step 1. Refresh the channel numbers

- Re-pull long-form and reel numbers if older than about 2 weeks.
- Note any new NukeIt videos and add them to the already-used list.

Checklist:
- [ ] Views, likes, comments dated.
- [ ] New uploads added to the repeat check.

### Step 2. Scan in parallel lanes (discovery)

Run 3 scanners for long-form (or the 4 understand-scans for reels):
- (a) Tamil entertainment, sports, tech;
- (b) Tamil Nadu politics, economy, festivals;
- (c) India consumer and business;
- (reels add) the channel decode, Instagram rules and peers, dated news hooks, and a separate check on any rumour hook.

Each scanner must:
- tag every item [V] / [S] / [U];
- name the sites it could not open;
- list the dated events in the next 6-8 weeks;
- name any context that changes angles (a new CM, a war, a rate hike);
- give a top 5 that passes "trending now + lots of public data + hidden money mechanism".

Checklist:
- [ ] 3 lanes run separately, not one mixed scan.
- [ ] A dated calendar of the next 6-8 weeks.
- [ ] Source strength tag on every item.

### Step 3. Generate ideas through 4 lenses

For each lens, write 8 ideas: pillar replicator, trend-jacker, money utility, Tamil culture. Write each as an idea card (section 2.3), including `claims_to_verify` with honest "from memory, verify" notes.

Checklist per idea card:
- [ ] Names the proven NukeIt video or reel it copies, with its views.
- [ ] Has a "why now" (dated) or says TIMELESS.
- [ ] Has a Tamil anchor.
- [ ] Has a system (for long-form) or a single twist object (for reels).
- [ ] Has a share line (reels) or a "you pay for it" ending (long-form).
- [ ] Lists every claim to verify, and marks guesses as guesses.

### Step 4. Run the hard filters (before scoring)

Drop or flag any idea that fails section 2.7.

Checklist:
- [ ] Not the founder's own example.
- [ ] Not a repeat (long-form list, 154 Shorts, A.31, backlog), or the new angle is written down.
- [ ] Not a political side, a fan war, or an opinion debate without money.
- [ ] Not a forecast the event will overtake.
- [ ] Not a stock tip.
- [ ] Faith and tragedy handled with respect.

### Step 5. Score with independent judges

- Long-form: the 8 tests x 1-5 (section 2.4), total /40.
- Reels: 3 judges /10 with different lenses (virality; evidence and safety; repeat and fit), then a synthesis.
- Send ideas to judges in chunks and confirm each judge received all of them (lesson from section 2.8).

Checklist:
- [ ] Every idea scored by every judge (count them).
- [ ] Each judge wrote a one-line reason per idea.
- [ ] A high score is not the end: the hard filters still apply (omni-bus scored 38/40).

### Step 6. Pick the set

- One pick per topic area.
- Label each NOW or TIMELESS. Long-form so far: 3 + 3. Reels: 4 + 2.
- Prefer sequels to proven hits (section 2.6).
- No hook used twice in the set; no two faith hooks; balance the cast.
- Keep 4-5 reserves, in order, with the condition that would promote each one.

Checklist:
- [ ] Areas all different.
- [ ] NOW and TIMELESS both present and labelled.
- [ ] At least half the picks are sequels to a named hit.
- [ ] Reserves listed with their trigger (for example, "the first heavy-rain alert").

### Step 7. Fact-check every pick (one skeptical checker per pick)

The checker:
1. Opens the primary source for every number (filing, circular, court order, database). Falls back to established outlets only when the primary cannot be opened, and says so.
2. Logs each claim as a row: fact, number, date, source_url, status.
3. Recomputes every derived number (shares, multiples, EMIs, per-head figures) and labels it "our calculation".
4. Sweeps the claims against the 16 failure patterns (section 3.3).
5. Places every rumour on the rumour ladder (section 3.4).
6. Writes the verdict (keep / fix / drop), the failed claims, the corrected angle, corrected hook and corrected story flow.
7. Lists what could not be opened and what must be checked on shoot day.
8. Saves the primary documents in `research/source_documents/<topic>/` with a README.

Checklist (the DO NOT SAY sweep):
- [ ] Every date is the current official date, not an earlier plan.
- [ ] Every quote is attributed to who actually said it.
- [ ] Every number has its unit, year and denominator.
- [ ] Company claims are paired with an independent figure.
- [ ] Tracker and trade numbers are labelled.
- [ ] Single-source claims are marked or dropped.
- [ ] No "world's only", "first ever", "record" without proof.
- [ ] Multi-cause stories say "mostly" or list the causes.
- [ ] Studies are described exactly as measured.
- [ ] Nothing invented where no data was ever published.
- [ ] Rumours use the right rung word.
- [ ] Not investment advice, where relevant.

### Step 8. Rewrite the angle from the checked facts

Expect "fix" (11 of 11 reel ideas were "fix"). Rewrite angle, hook and flow so that every line rests on a VERIFIED or labelled PARTLY claim. Often the corrected version is stronger (pil-3's verified ₹22,494 vs ₹24 per kg gap beat the draft's stale ₹200 cr; pil-5's "men's underwear 29% more" twist came from the check itself).

Checklist:
- [ ] The hook's numbers are all VERIFIED.
- [ ] The "Careful:" line for the brief is written (what we leave out, and why).

### Step 9. Set the timing

- Write the posting window (start and end dates) and the reason.
- For a release or event: post before, never forecast the outcome.
- For news: ship within days, or reframe as a mood-pegged evergreen.
- For reels: plan the same-day funnel if there is a long-form.
- Default reel slot 16:00-18:00 IST (house habit; not proven to be better).

Checklist:
- [ ] Window dated.
- [ ] Re-check list for fast-moving facts before recording.

### Step 10. Write the brief in the house format

Each topic block (from the final long-form brief):
1. Title options in NukeIt's exact title style.
2. **Why this topic:** "Strategy: [proven format]" with the hit's views.
3. **Why now:** the dated peg.
4. **Why Tamil people will click:** the Tamil anchor.
5. **The angle:** one line, usually "X is NOT a Y".
6. **Opening:** line-by-line Tanglish in NukeIt style, ending "Let's Nuke It!".
7. **Money map:** the system in 5-6 boxes (no emojis or images).
8. **Video flow:** 7-9 beats.
9. **Numbers (checked):** each number, what it is, and the source name.
10. **Careful:** what we leave out and why.

Reels blocks: Angle, Why this (the proven reel copied), Why now, Story flow, Numbers (checked), Careful.

Follow `docs/claude_memory/nukeit-deliverable-preferences.md`: short, point-wise, "we/our" voice, no dashes, no emojis.

Checklist:
- [ ] Every number in "Numbers (checked)" traces to the claim log.
- [ ] Every block has a "Careful:" line.
- [ ] Answer "are you sure?" with evidence vs judgement, never "100%".

### Step 11. Log everything

- Add every topic researched (picked, backup, reserve, dropped with reason) to `research/longform_topic_backlog.md`, with key numbers, date checked and what to re-check.
- Add new failed claims to the DO NOT SAY table.
- Update `research/README.md` if new files were added.

Checklist:
- [ ] Backlog updated, including dropped ideas and the reason.
- [ ] DO NOT SAY updated.
- [ ] Source documents saved with READMEs.

### Step 12. Before recording

- Re-check every fast-moving item (dates, prices, box office, deadlines, share prices).
- Re-check every rumour rung.
- Do any on-shoot-day checks the checker asked for (for example, the ℗ line on Spotify for Hukum; same-brand men's vs women's price pairs for pink tax; Palladam BCC chicken rates for Purattasi).

Checklist:
- [ ] All fast-moving facts re-checked within 48 hours of recording.
- [ ] Shoot-day checks done and dated.

---

## Appendix: gaps in this analysis

- NukeIt's own research process is inferred from what appears on screen; we have no interview with the founder about his sources.
- Weekday and hour effects for reels are not reliable (small samples, confounded by variant testing).
- The reels synthesis score scale (for example, 42.5) is not documented in the JSON.
- 13 of the 32 reel ideas (all 8 money-utility ideas and tam-04 to tam-08) were never judged, so we do not know how that lens performs.
- Long-form views are not adjusted for video age.
- No share counts or thumbnails are available, so we cannot separate topic effects from packaging effects.

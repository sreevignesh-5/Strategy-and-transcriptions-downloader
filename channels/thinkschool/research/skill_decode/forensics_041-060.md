# Think School forensics: videos 041 to 060 (Layer 1)

Reader: Layer 1 forensic agent, 4 Nov 2026. Brief: `docs/skill_build_log/01_forensics_brief.md`.
Inputs read in full: transcripts 041 to 060 (YouTube auto-captions, no timestamps, about 56,000 words) and the earlier notes `channels/thinkschool/analysis_notes/batch_041-060.md` (structure only, not repeated here).

How to read this file:
- `[~N%]` = position of the line in the transcript body (character offset), since captions have no timestamps.
- Views, likes, comments and upload dates: **not in repo data** (no Think School metadata file exists in the repo; `archive/chat1_thinkschool_working_files/t/*/videos.json` holds only ids, titles and durations for other videos). Dates below are inferred from content and tagged "content implies".
- Tags (plan section 6): sections A (columns "at" to "attribution"), B, F and G of each card are **E** (read from the transcript); the "real home" and "tier" columns are **I** (my best lead). Sections C, D, H and I are **I** (my reading). Corrections in section E are **I** from background knowledge: I ran no web search, so there are no **X** facts in this file. Layer 2 must verify each check named.
- Several 2025 and 2026 events (Iran war from 28 Feb 2026, Khamenei's death, Maduro's capture in Jan 2026, Budget 2026-27, the Tehran bazaar strike of 28 Dec 2025, the Uber-Nvidia deal of Oct 2025) cannot be confirmed by this reader. Layer 2 should verify them against wires before any skill cites them.
- Quotes are exact transcript words, under 10 words, machine-checked against each transcript. Where the auto-caption clearly mangles a name or word, the quote uses the corrected spelling (Tehran for "Thran", Lee for "Liewanu", Yuva Shakti for "Yuba Shaki", "slip" for "sleep", "chip designers" for "cheap designers"). Text in quotes inside section D is a search query, not a transcript quote.
- Sponsor reads are left out of the ledgers unless they carry a research claim. Possible caption errors are marked as such, not as channel errors.
- Source-type labels follow the brief's list. One label is added: **law/treaty** (a statute, treaty or official guideline text), because this batch cites many.

---

### 041. How GEORGE SOROS made $2 BILLION by CRASHING THAILAND's Economy (xDSi8-vyZIs, date not in repo data, content implies 2025-26: cites the 2025 US tariff on Thailand and refers back to the channel's Japan video, 15:25, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Soros: he is "there to make money", not to weigh social cost | archival TV interview clip | interview/podcast | NAMED (clip of Soros) | 1990s TV interview footage (lead: news archive) | 1 |
| ~8% | Quantum fund in a $4B bet the baht would fall | news clip: "Reports in a Thai publication said" | news outlet | VAGUE | 1997 wire copy (lead: AP/Reuters archive; The Nation or Bangkok Post 1997) | 2 |
| ~15% | Thai economy expected to slow in H2 2025 | news clip | news outlet | NONE | Bank of Thailand / NESDC 2025 outlook (lead) | 2 |
| ~15% | 36% US tariff on Thai goods | news clip | news outlet | NONE | US reciprocal tariff annex, 2 Apr 2025 (whitehouse.gov) | 2 |
| ~29% | yen went 240 to 120 per dollar in two years | cites "our Japanese economic case study" | own calculation (own earlier video) | NAMED (self) | FRED series DEXJPUS (Fed H.10) | 3 as cited |
| ~35% | Japanese firms moved semis to Malaysia, textiles to Indonesia, electronics to Philippines and Thailand | none | none | NONE | lead: JETRO data and academic work on post-Plaza Japanese FDI in ASEAN | 3 |
| ~36% | Thai GDP $38B (1985) to $180B (1996) | none | multilateral (implied) | NONE | World Bank WDI, NY.GDP.MKTP.CD, Thailand | 1 if checked |
| ~37% | income tripled, stock index up 800% in 10 years | none | none | NONE | SET index history (set.or.th); WDI per capita | 3 |
| ~45% | Bank of Thailand fixed the baht at 25 per dollar | none | central bank (implied) | NONE | Bank of Thailand historical FX series (bot.or.th) | 1 |
| ~47% | RBI lets the market set the price (80, 81, 82, 83) | none | central bank (implied) | NONE | RBI exchange rate policy and intervention data (RBI Annual Report, RBI Bulletin) | 3 as stated |
| ~59% | on 2 Jul 1997 BoT had paid out $23.4B, only $2.8B left | none | govt statistic (implied) | NONE | Nukul Commission report (1998) on the crisis; IMF staff papers on Thailand 1997 | 1 if traced |
| ~60% | Thailand needed $4B "just to pay for oil" | none | none | NONE | Thai customs / BoT import data 1997 (lead) | 3 |
| ~62% | baht fell 25 to 50 "within a few days" | news clip plus narration | news outlet | NONE | BoT daily USD/THB 1997-98 | 3 as stated |
| ~69% | poverty rose 35% to 45% in one year | none | none | NONE | NESDC poverty statistics; World Bank Thailand poverty assessment (1999) | 3 |
| ~70% | suicide rate at an all-time high in 1999 | none | none | NONE | Thai Department of Mental Health; WHO mortality database | 3 |
| ~72% | Sathorn Unique tower, 49 floors, 80% built, abandoned | none | none | NONE | news features (lead: Bangkok Post, BBC) | 2 if traced |
| ~74% | took 9 to 10 years to regain $180B GDP | own reading of the GDP series | own calculation | NONE | WDI | 1 if checked |
| ~76% | 40M tourists in 2019 (about 20% of GDP), 35M in 2024 | "Look at this" (chart) | govt statistic (implied) | NONE | Thailand Ministry of Tourism and Sports arrivals; WTTC economic impact for GDP share | 1/2 |
| ~78% | Vietnam electronics exports under $5B (2009) to over $100B (2020) | chart | govt statistic (implied) | NONE | Vietnam GSO / customs; UN Comtrade | 1 if checked |
| ~80% | 2024 births at a 70-year low; over 20% aged 60+ | none | govt statistic (implied) | NONE | Thai civil registration (DOPA); UN World Population Prospects | 1 |
| ~82% | forex reserves over $220B | none | central bank (implied) | NONE | BoT international reserves (bot.or.th) | 1 |

**B. Unsourced load-bearing numbers**
- Title and hook: "$2 billion" profit. Never sourced; the body's own worked example gives $500M gained on a $1B contract and then says "make a billion" [~63%].
- "$4 billion bet" [~8%]: only "a Thai publication".
- Index "800%" growth and income "tripled" [~37%].
- Poverty "35% to 45%" in one year [~69%].
- "Within a few days" the currency halved [~62%].

**C. Research moves**
- Reused the channel's own Japan video as the cause (Plaza Accord) instead of re-researching it.
- Built a cause chain: Plaza Accord, Japanese factories move, Thai boom, peg, attack, float, crash, stagnation.
- Worked example with labelled hypothetical numbers for a forward contract, then one set of real numbers ($23.4B vs $2.8B).
- India mirror inside the mechanism (RBI vs Bank of Thailand).
- Then-vs-now data (GDP, tourism, births, reserves) and peer comparison (Vietnam, South Korea).
- A physical symbol (the abandoned Sathorn Unique tower).
- Anchor document: none named. The $23.4B / $2.8B pair matches the Nukul Commission / IMF account (lead).

**D. Research path reconstruction**
1. Search "Soros Thailand 1997 baht attack profit" on news features and Wikipedia.
2. Pull the archival Soros interview and 1997 news clips (YouTube news archives).
3. Reuse own Japan video for "why Japanese firms moved to Thailand".
4. World Bank WDI: Thai GDP 1985, 1996 and the year it recovered.
5. Search "Bank of Thailand reserves 2 July 1997 forward obligations" (IMF papers, crisis histories).
6. Write the hypothetical forward contract.
7. Search "Thailand poverty after 1997", "suicide rate 1999" (news, academic).
8. Sathorn Unique ghost tower (travel and news features).
9. Today: tourist arrivals 2019 vs 2024, Vietnam electronics exports, 2024 births, reserves (ministry pages, news).
10. Write India lessons (RBI policy, R&D spend, ease of doing business).

**E. Suspect claims**
- (TOP) Title "$2 BILLION" vs body "to make a billion" and a worked example netting $500M. Internal inconsistency; the actual Quantum Fund profit on the baht is poorly documented. Error type: unsourced headline number. Check: "Quantum Fund Thailand 1997 profit" against contemporaneous Reuters/WSJ reporting and Soros Fund Management statements.
- (TOP) The currency halved "within a few days" (25 to 50). The baht slid over months (about 29-30 in July 1997, about 40 by October, a low near 56 in January 1998). Error type: wrong timing. Check: BoT daily USD/THB, Jul 1997 to Jan 1998.
- (TOP) "RBI does not tinker with the market" (lesson 1) and "the market sets the price". RBI runs a managed float and sells or buys dollars to curb volatility. Error type: wrong India comparison. Check: RBI Annual Report sections on forex operations; RBI Bulletin net purchase/sale tables.
- Poverty "35% to 45%". Thai official poverty rates for 1996-98 were far lower (roughly low teens to high teens, by poverty line). Error type: wrong figure or wrong country/dataset. Check: NESDC poverty series; World Bank Thailand Social Monitor 1999.
- Soros "walked into a bank" in "the winter of 1997". The attack on the baht ran Feb to May 1997; the float was 2 Jul 1997. Error type: dramatised date. Check: IMF chronology of the Asian crisis.
- Japan "was about to beat the US". Japan peaked at about 70% of US GDP (1995). Error type: stretch. Check: WDI.
- "$4 billion just to pay for oil" has no time unit (a month? a year?). Error type: missing unit. Check: BoT/customs oil import bill 1997.
- Yen 240 to 120; the channel's Japan video (#049) says 260 to 130. Error type: cross-video inconsistency (start date choice). Check: FRED DEXJPUS, Feb 1985 vs Dec 1987.
- "Vietnam ... over hundred billion" electronics by 2020. Phones plus computers were roughly $90-100B. Borderline. Check: Vietnam GSO 2020 export table.
- "All they knew was to export rice" (1980s Thailand). Stretch; Thailand already had agro-industry and textiles.

**F. Story bank**
- Real incidents and scenes:
  - Soros "Are you that powerful?" interview [~0%]: hook, villain voice.
  - Plaza Accord "drafted in a luxury hotel in New York" [~27%]: cause.
  - 2 Jul 1997 float announcement [~61%]: twist.
  - Sathorn Unique, "a rotting, haunted monument" [~72%]: emotion, symbol.
  - 2024 births at a 70-year low [~80%]: present-day stakes.
- Analogies and metaphors:
  - Holding sand in tight palms -> controlling a currency [~88%]. Leaky: some pegs survive with big reserves (Hong Kong).
  - "An old man in a young neighborhood" -> ageing Thailand next to Vietnam [~85%]. Close fit.
  - "an old man today who saved all his money" (no children) -> big reserves, weak human capital [~96%]. Strong image; leaky (reserves did not cause low fertility).
  - "Walking with a limp" -> slow recovery [~85%].
- Worked examples:
  - Forward contract: hand over 25B baht in 6 months for $1B; after the crash buy 25B baht for $500M; keep the difference [~53-63%]. Teaches how a short against a peg profits.
  - Toyota $10,000 car must sell for $20,000 after the yen doubles [~30%]. Teaches export competitiveness.
- Twists and knots:
  - How to "make a billion dollars when an economy dies" opens [~40%], closes at the contract [~63%].
  - "Where did Thailand make a mistake?" opens [~10%], closes at lesson 1 [~88%].
  - "Who's going to work in the factories?" opens [~81%], closes with "changed Thailand's DNA" [~83%].
- Emotion and humour: "look what we missed" India aside [~35%]; "you will see some action film" [~53%]; poverty and suicide beat [~69%].

**G. Language bank**
- "signed a mathematical death warrant" [~3%]
- "And guess what?" [~8%]
- "This is a story that dates back to" [~25%]
- "look what we missed" [~35%]
- "Let's understand this concept with simple hypothetical numbers" [~53%]
- "you will see some action film" [~53%]
- "So do you realize" [~63%]
- "seems like a capitalistic magic trick" [~68%]
- "a rotting, haunted monument" [~72%]
- "they're walking with a limp" [~85%]
- "Lesson number one" [~88%]
- "our R&D spends are practically a joke" [~92%]

**H. What a copycat would miss**
The toy version of the trade (round, fake numbers) comes before the real reserve numbers, so viewers learn the mechanism before the scale; and the India mirror (RBI) sits inside the mechanism, not just in the lessons.

**I. Loophole and fix**
The headline number is never sourced and the India comparison is wrong. Rule: every title or hook number needs a named primary source or two tier-2 sources, and every India comparison is checked against the Indian body's own documents (here the RBI Annual Report), never assumed.

---

### 042. Why Pakistan betrayed Saudi Arabia AND Iran?? (geJ5igWYs08, date not in repo data, content implies Mar 2026: "every day since 1st of March", 16:31, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | Saudi-Pak pact; Pakistan "slow and restrained"; Saudi frustration | news clips | news outlet | NONE | wires, Mar 2026 (lead: Reuters, Al Jazeera) | 2 |
| ~4% | Saudi funded Pakistan's nuclear programme for 50 years | none | none | NONE | no official record; lead: Brookings (Bruce Riedel), Carnegie papers on Saudi-Pak ties | 3 |
| ~4% | free oil when sanctioned; deposits whenever Pakistan was near bankrupt | none | none | NONE | 1998 Saudi oil facility (Reuters archive); SBP reserve data and Saudi Fund for Development deposit notices (2018-2025) | 2 if traced |
| ~24% | 9.5 million barrels a day in 1974, about $1B a day in today's money | none | none | NONE | Energy Institute Statistical Review (historical output); OPEC ASB; BLS CPI for conversion | 3 as stated |
| ~25% | 220 ships queued 30 miles off Jeddah | none | none | NONE | 1975-76 news archives on Jeddah port congestion (lead: NYT, Time); oil-boom histories (lead: Robert Lacey, The Kingdom) | 3 |
| ~27% | an American sold raincoats in the desert | none | none | NONE | anecdote, unverifiable (lead: oil-boom books) | 3 |
| ~29% | Saudi bought more US arms than Israel, Australia, UK and all others combined | none | none | NONE | SIPRI Arms Transfers Database; DSCA Historical Sales Book | 3 as stated |
| ~35% | 20 Nov 1979 siege of Mecca, 100,000 worshippers, gates chained | documentary clip plus narration | documentary | NONE | Yaroslav Trofimov, The Siege of Mecca (2007); NYT Nov-Dec 1979 | 2 |
| ~42% | 255 killed, 560 wounded, 127 soldiers died, two weeks to retake | none | govt statistic (implied) | NONE | official Saudi figures as reported in Trofimov and summaries | 2/3 |
| ~43% | Soviet invasion of Afghanistan, Dec 1979; ring of Soviet allies (South Yemen bases, Ethiopia, Syria and Iraq with 150,000 troops) | map plus clips | documentary | NONE | CIA declassified assessments 1979-80 (CREST) (lead) | 3 |
| ~51% | Project 706; Bhutto's 1972 Multan meeting; first test May 1998 | documentary clip | documentary | NONE | Feroz Khan, Eating Grass (2012); FAS Pakistan nuclear history | 2 |
| ~56% | 15,000 to 20,000 Pakistani troops in Saudi by mid-1980s | none | none | NONE | Brookings/Carnegie papers (lead) | 2 if traced |
| ~58% | 11,000 to 13,000 troops sent in 1990 | none | none | NONE | 1990-91 news archives | 2 |
| ~60% | Strategic Mutual Defence Agreement signed 17 Sep 2025 in Riyadh; "aggression against either ... against both" | news clip plus narration | founder/official statement | NAMED (the agreement) | Saudi Press Agency and Pakistan PM Office joint statement, 17 Sep 2025 | 1 |
| ~64% | Khawaja Asif on live TV, 18 Sep 2025: nuclear capability could extend to Riyadh | named TV appearance plus clip | interview/podcast | NAMED | Pakistani TV interview, Sep 2025 (lead: Geo News) | 1/2 |
| ~66% | Operation Epic Fury, Khamenei killed; said "20th of February, 2026" | news clips | news outlet | NONE | wires, 28 Feb to 1 Mar 2026 (lead) | 2 |
| ~71% | Ishaq Dar's phone call to Iran's FM | "apparently" | news outlet | VAGUE | Pakistan MOFA readout (lead) | 3 |
| ~73% | Pakistan let the US use bases and gave intelligence against Iran | "some reports also say ... according to this report" | news outlet | VAGUE | unknown; must be located | 3 |
| ~77% | A.Q. Khan sold secrets to Iran, North Korea, Libya; his confession | archival clip | founder/official statement | NAMED (clip) | PTV confession, 4 Feb 2004; IISS dossier Nuclear Black Markets (2007) | 1 |
| ~79% | 40 civilians killed in Afghanistan; Kabul hospital strike kills 400 | news clips | news outlet | NONE | UNAMA civilian casualty reports (lead) | 3 |
| ~84% | no Pakistani PM has completed a term | "as we all know" | none | NONE | standard political record | 2 |
| ~86% | 40M Shia, second largest Shia community after Iran | none | survey/poll (implied) | NONE | Pew Research Center, Mapping the Global Muslim Population (2009) | 2 |
| ~91% | 170 warheads in 2025, "fifth largest ... ahead of UK and France" | none | think tank (implied) | NONE | SIPRI Yearbook 2025; FAS Status of World Nuclear Forces | 1 if checked |
| ~95% | Pakistan near-bankrupt "roughly happens every 10 years", IMF writes a check | none | none | NONE | IMF lending history for Pakistan (imf.org, members' financial data) | 3 as stated |

**B. Unsourced load-bearing numbers**
- "For 50 years" Saudi Arabia "funded Pakistan's nuclear weapons program" [~4%]: the hook's main stake.
- 170 warheads and "fifth largest" [~91%]: the payoff's main proof.
- "$1 billion a day in today's money" [~24%].
- "roughly happens every 10 years" IMF rescue [~95%].

**C. Research moves**
- Timeline built from news archives (1974, 1979 triple threat, 1990, 2025 pact, 2026 war).
- Map walkthrough of Soviet allies around Saudi Arabia.
- Read or watched the joint statement and a minister's TV interview (primary voices).
- Archival confession clip (A.Q. Khan) as the twist's proof.
- Inflation conversion of 1974 oil income (own calc, not shown).
- Hedged reasoning: "there is no straight answer to this", then "we have a theory".

**D. Research path reconstruction**
1. Breaking news search: "Pakistan Saudi defence pact Iran war response" (wires).
2. Pact text: "Saudi Pakistan Strategic Mutual Defence Agreement 17 September 2025" (SPA, PM Office).
3. Minister quote: "Khawaja Asif nuclear umbrella Saudi" (Pakistani TV).
4. History: "Saudi Pakistan relationship history 1970s" (Brookings, Carnegie, Wikipedia).
5. Colour: "Jeddah port ships waiting 1975" (news archives, books).
6. 1979: "siege of Mecca 1979 casualties" (Trofimov book, Wikipedia).
7. Map: Soviet bases around Arabia 1979 (CIA declassified, maps).
8. Nuclear: "Project 706", "A.Q. Khan network Iran" (FAS, IISS, archival clip).
9. Present: Afghan strikes, Pakistani Shia population (UNAMA, Pew).
10. Arsenal size: "Pakistan warheads 2025" (SIPRI/FAS).

**E. Suspect claims**
- (TOP) 170 warheads make Pakistan "the fifth largest nuclear arsenal on Earth", "even ahead of UK and France". SIPRI/FAS put France near 290 and the UK near 225, both above Pakistan; Pakistan sits about 7th, close to India. Error type: wrong ranking. Check: SIPRI Yearbook 2025 world nuclear forces table.
- (TOP) The Grand Mosque siege as Saudi citizens "answered Khomeini's call". Juhayman al-Otaybi's group was a Sunni millenarian movement hostile to Shia Iran; Khomeini only blamed the US and Israel afterwards. Error type: misattribution of cause. Check: Trofimov, The Siege of Mecca; NYT Nov 1979.
- (TOP) The two countries "launched a secret project called Project 706" "to counter Iran" plus "for 50 years Saudi Arabia funded" it. Project-706 was Pakistan's own enrichment programme from about 1974 (after India's test), years before Iran's revolution; Saudi financing is alleged, not documented. Error type: misattribution plus rumour as fact. Check: Feroz Khan, Eating Grass; Carnegie/Brookings work on Saudi-Pak nuclear ties.
- Pakistan "sent its army, did the dirty work" at Mecca. Mainstream accounts credit Saudi forces with French GIGN advisers; a Pakistani role is a claim from Pakistani sources. Error type: contested claim as fact. Check: Trofimov; GIGN accounts.
- "20th of February, 2026" vs "5 months and 11 days" after 17 Sep 2025, which is 28 Feb 2026. Possible caption error; the video's own arithmetic points to 28 Feb.
- "9.5 million barrels ... every single day" in 1974 and "$1 billion a day in today's money". Saudi output in 1974 was about 8.5 mb/d; at about $11 a barrel that is about $0.1B a day then, roughly $0.6-0.7B today. Error type: stretch. Check: EI Statistical Review; BLS CPI.
- Saudi bought "more weapons from the US than Israel", the UK and "all other countries combined". Needs a time window; true only for some 1970s order years. Check: DSCA Historical Sales Book.
- "Pakistan sold nuclear weapons to three countries." It was technology and designs through the A.Q. Khan network, not weapons. Error type: wrong unit (stretch).
- Near-bankruptcy "roughly happens every 10 years" and the IMF pays. Pakistan has had over 20 IMF arrangements since 1958, about one every 3 years. Error type: wrong frequency. Check: IMF history.
- "According to this report" Pakistan let the US use bases: the report is never named. Error type: rumour risk.
- "Pakistan strikes Afghan hospital in Kabul, which kills 400": a very high number from a clip. Check: UNAMA.

**F. Story bank**
- Real incidents and scenes:
  - Siege of Mecca, 5:30 am, gates chained, snipers in every corner [~35%]: stakes, emotion.
  - 220 ships, 30 miles into the sea off Jeddah [~25%]: scale of the oil boom.
  - Raincoats sold in a desert [~27%]: humour.
  - Khawaja Asif's TV statement [~64%]: proof.
  - Ishaq Dar's phone call, "we have a defense pact" [~71%]: irony.
  - A.Q. Khan confession clip [~77%]: twist proof.
- Analogies and metaphors:
  - "Sold nuclear deterrence as a service" -> the Saudi-Pak bargain [~55%]. Business framing; leaky (implies a written contract).
  - "A match made in geopolitical heaven" [~50%].
  - "The most terrifying insurance policy" in geopolitics -> nukes protect Pakistan from invasion [~91%]. Good fit.
  - "A nuclear weapon with no security guard" -> a collapsed Pakistan [~97%]. Vivid.
- Worked examples: no numeric example; a scenario chain (if India attacks Pakistan, it counts as an attack on Saudi) [~61%].
- Twists and knots:
  - Why is "a super rich country like Saudi Arabia" dependent on Pakistan? opens [~8%], closes [~49%] ("unlimited money, but zero military competence").
  - Why betray when it could get billions? opens [~9%], closes [~82-89%] ("we have a theory", two reasons).
  - "Why is nobody invading Pakistan?" opens [~88%], closes [~97%] (insurance policy).
- Emotion and humour: Dar's "Kijanab" call mocked [~71%]; raincoats [~27%].

**G. Language bank**
- "Not by its enemies, not by Iran" [~0%]
- "This country is none other than Pakistan." [~0%]
- "fix Pakistan's poor condition in a jiffy" [~8%]
- "Now, do you understand the stakes?" [~38%]
- "a match made in geopolitical heaven" [~50%]
- "Now, think about that." [~55%]
- "sold nuclear deterrence as a service" [~55%]
- "Well, guess what? Pakistan did nothing." [~70%]
- "the most ironical discovery I made" [~75%]
- "there is no straight answer to this" [~82%]
- "but we have a theory" [~82%]
- "But, this begs another question." [~88%]
- "a nuclear weapon with no security guard" [~97%]
- "turned betrayal into a business model" [~97%]

**H. What a copycat would miss**
Geopolitics is told as a business contract (service, payment, breach), so the "betrayal" lands as a broken deal anyone understands; and the betrayer is withheld with a "Not by its enemies, not by Iran" reveal in the first line.

**I. Loophole and fix**
The spine rests on contested or misattributed history (Project 706, the Mecca siege, Saudi funding) and one wrong ranking. Rule: any "secret deal" claim is labelled "alleged" unless a primary document or two independent scholarly sources confirm it; rankings (arsenal size, reserves) are read from the SIPRI/FAS/OPEC table on the day, never from memory.

---

### 043. How 7 Broke Boys Built a $75 Billion Infosys Empire (EaJFv8v0tQg, date not in repo data, content implies FY25 figures are out (2025-26), 16:42, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Clinton's warning on Y2K | archival speech clip | founder/official statement | NAMED (clip) | Clinton remarks on Y2K, 1998 (Clinton Presidential Library) | 1 |
| ~6% | 1 MB of extra storage cost $3M in the 1960s-70s | none | none | NONE | historical memory prices (lead: John C. McCallum memory price dataset) | 3 |
| ~12% | Senate panel: up to 40% of the country could lose power on New Year 2000 | news clip | parliament answer (Senate committee, via news) | VAGUE | US Senate Special Committee on the Year 2000 Technology Problem, 1998-99 reports | 1 if traced |
| ~19% | Infosys crossed $100M in 1999 | none | company filing (implied) | NONE | Infosys annual report FY1999 (investor archive) | 1 |
| ~22% | revenue 1.6 lakh cr, profit 26,000 cr; stock up 14,000% since 1999 | none | company filing (implied) | NONE | Infosys annual report FY25; NSE price history (adjusted) | 1 |
| ~35% | top tax slab 66% in 1981; years of waiting for a scooter | none | govt statistic (implied) | NONE | Finance Act 1981 rate schedule (Income Tax Department history) | 1 if checked |
| ~39% | Sudha Murty's savings: ₹10,000 (counted ₹10,250) | archival interview clip | interview/podcast | NAMED | Sudha Murty TV interviews (lead) | 1 |
| ~42% | Don Lilles at Patni's New York client gave the first contract at a cheap rate | none | book (implied) | NONE | Chitra Banerjee Divakaruni, An Uncommon Love (2023); Murthy interviews (lead) | 2 |
| ~47% | 1981-83 founders flew to the US to use client mainframes; wrote code on paper | none | book (implied) | NONE | same | 2 |
| ~50% | "when I met Mr. Murthy, he told me" Nandan wrote code like poems | host's own meeting | personal experience | NAMED (self) | host's meeting/ podcast with Murthy (lead) | 1 (first-hand, unverifiable) |
| ~53% | dal khichdi, bread and jam, a cramped Brooklyn apartment | none | book (implied) | NONE | An Uncommon Love (lead) | 2/3 |
| ~62% | 50 trips to Delhi to get a computer in 1983 | none | interview/podcast (implied) | NONE | Murthy speeches (lead) | 2 |
| ~63% | Don gave 90% of revenue 1983-87 | none | none | NONE | Infosys history (lead) | 3 |
| ~65% | Kurt Salmon Associates (KSA) partnership, Reebok first client; later GE, Nestle, Cisco, Apple | none | none | NONE | Infosys 1993 IPO prospectus; company history (lead) | 3 |
| ~75% | 24 Jul 1991 liberalisation; Manmohan Singh budget clip | archival speech clip | budget/scheme document | NAMED | Budget speech 1991-92 (indiabudget.gov.in archive) | 1 |
| ~80% | revenue 8.6 cr (1992) to 500 cr (1999) | "as you can see in this chart" | company filing (implied) | NONE | Infosys annual reports; 1993 IPO prospectus | 1 if checked |
| ~88% | 921 cr (2000), 2,600 cr (2002), 13,000 cr (2007), 22,000 cr (end of decade) | none | company filing (implied) | NONE | Infosys annual reports FY2000-FY2010 | 1 |
| ~89% | 1.5 lakh cr revenue and 26,000 cr profit "as of FY24"; worth $75B | none | company filing (implied) | NONE | Infosys annual report FY24; market cap (NSE) | 1 |

**B. Unsourced load-bearing numbers**
- "$75 billion" (title, payoff [~89%]) with no date for the market value.
- "Stock price has shot up by 14,000% since 1999" [~23%].
- "1 MB of additional storage" cost "3 million dollars" [~6%]: the anchor of the Y2K explainer.
- "Don was giving them 90% revenue" [~63%].

**C. Research moves**
- Founder biography reading (memoir-style details: khichdi, mainframe trips, 50 Delhi trips).
- Archival interviews (Sudha Murty) and leader speeches (Clinton, Manmohan Singh).
- Revenue time series from annual reports, shown as a chart.
- Personal experience: the host met Murthy.
- Lessons inserted after each chapter, not only at the end.

**D. Research path reconstruction**
1. Hook: "Y2K bug explained", "Clinton Y2K speech" (YouTube archives, explainers).
2. Y2K cost: "why two digit years memory cost 1960s" (tech history sites).
3. Infosys today: FY24/FY25 annual report, market cap page.
4. Founding: "Infosys founded 1981 Sudha Murty 10000" (interviews, books).
5. First client: "Infosys first client Data Basics Don Lilles" (books, Wikipedia).
6. Early struggle details: memoir/biography reading (An Uncommon Love).
7. KSA/Reebok: "Infosys Kurt Salmon Associates joint venture" (company history).
8. 1991: budget speech clip (archive).
9. Revenue series: annual reports 1992-2010 (investor archive).
10. Personal anecdote from the host's own meeting.

**E. Suspect claims**
- (TOP) "Today, Infosys makes 1.6 lakh crores in revenue" [~22%] vs "1.5 lakh crores a year" "as of FY24" [~89%]. Both are called "today"; they are FY25 and FY24. Error type: internal inconsistency, no fiscal-year label on the first. Check: Infosys annual reports FY24 and FY25.
- (TOP) "Stock price has shot up by 14,000% since 1999": no base date, no adjustment for splits and bonuses stated. Error type: unsourced, base-dependent. Check: NSE adjusted price history from a stated 1999 date.
- (TOP) One extra MB "would cost you 3 million dollars." Unsourced; order of magnitude depends on year and memory type (core vs disk). Check: historical memory price datasets for 1965-1975.
- "22-year-old kids" were building "websites like Google and Amazon." Bezos was 30 when he founded Amazon. Error type: stretch.
- "No computers, no internet" in 1981 India: no country had a commercial internet in 1981. Error type: framing stretch.
- "Eventually they got clients like ... even Apple." Unverified. Check: Infosys 1990s client lists (IPO prospectus, annual reports).
- "Chris" [~67%]: likely caption error for Kris (Gopalakrishnan).
- The host's anecdote ("Nandan Nilekani used to write code like poems") cannot be checked. Error type: unverifiable first-hand claim (fine if labelled).

**F. Story bank**
- Real incidents and scenes:
  - Y2K panic, planes falling from the sky, Clinton's warning [~0%]: hook, crisis.
  - Senate panel's 40% blackout warning [~12%]: stakes.
  - Sudha Murty's box of savings, counted on a Thursday morning: ₹10,250 [~39%]: emotion.
  - Don Lilles' dirt-cheap first contract [~42%]: lesson (reputation).
  - Flying to the US to use Don's mainframe; code written on paper [~47%]: struggle.
  - Host met Murthy [~50%]: credibility.
  - Dal khichdi vs fine dining in New York [~53%]: emotion.
  - 50 trips to Delhi for one computer [~62%]: persistence.
  - KSA partnership, Reebok [~65%]: strategy lesson.
  - 24 Jul 1991 budget [~75%]: turning point.
- Analogies and metaphors:
  - AC "gas" scam (sponsor) [~27%]: everyday trust problem.
  - "Memory was more precious than gold" [~6%].
  - From "a snake charmer's country" to "a software engineer's paradise" [~85%].
  - The wall is there "to stop the people who don't want it" [~95%].
- Worked examples:
  - Two-digit years: 1961 written as 61, so 2000 reads as 1900 [~7%]. Teaches the Y2K bug.
  - Revenue chain 8.6 cr to 1.5 lakh cr [~80-89%]. Teaches compounding.
- Twists and knots:
  - Why were they "preparing for a 1999 for 18 long years?" opens [~23%], closes [~84%] ("our 18-year career on these old systems").
  - Without a computer, how did they ship software? opens [~47%], closes in the same beat.
- Emotion and humour: "Cut, cut" bribe joke [~36%]; "Nandan sir, if you're watching" [~51%]; second-person immersion "Imagine you are Nandan Nilekani" [~54%].

**G. Language bank**
- "The year is 1999 and the world" [~0%]
- "For those who don't know" [~6%]
- "Sounds simple, right?" [~7%]
- "This is a story that dates back to 1981" [~34%]
- "Cherry on the cake" [~35%]
- "bribe the government, sorry. Cut, cut." [~36%]
- "This teaches us the first lesson of the story." [~45%]
- "your reputation is your only currency" [~45%]
- "Nandan sir, if you're watching this episode" [~51%]
- "My question is, how would you feel?" [~57%]
- "comparison is the killer of all joy" [~58%]
- "don't directly sell to the giant" [~72%]
- "Long story short" [~78%]
- "turn a commoner into a king" [~91%]

**H. What a copycat would miss**
Each chapter ends with a lesson the viewer can use at work (reputation, comparison, partner selling, persistence), so the history doubles as a self-help course; the Y2K bookend turns 18 years into one payoff.

**I. Loophole and fix**
Company numbers are given without fiscal years, and two different "today" figures appear. Rule: every company figure carries its FY label and source document; one dated "today" snapshot per video.

---

### 044. How FRANCE killed its Economy with a Foolish mistake? | Economic Case Study (kDkdbtRN0Lk, date not in repo data, content implies 2026: "stagnated since 2008 ... almost 18 long years", 18:50, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~3% | government mandated 4 weeks of paid vacation | none | law/treaty (implied) | NONE | French labour law history (1969 fourth week) | 2 |
| ~8% | per capita income up 12x from 1960 to 1980 | none | multilateral (implied) | NONE | World Bank WDI GDP per capita, current US$ | 1 if checked |
| ~11% | 1 in 3 French cannot afford three healthy meals a day | none | survey/poll | NONE | Secours populaire / Ipsos poverty barometer (lead) | 2 |
| ~12% | youth unemployment 18-19% | none | govt statistic (implied) | NONE | INSEE; Eurostat une_rt_a (under 25) | 1 |
| ~12% | GDP per capita stagnant since 2008 | none | multilateral (implied) | NONE | WDI (current US$ vs constant euros) | 1 if checked |
| ~14% | public debt above 100% of GDP | news clip | news outlet | NONE | INSEE; Eurostat gov_10dd_edpt1 | 1/2 |
| ~29% | oil $3 to $12 a barrel, 1973-74 | none | none | NONE | EI Statistical Review; OPEC posted prices | 1 |
| ~31% | France ended TV after 11 pm; heaters capped at 19°C; Germany banned Sunday driving | none | none | NONE | INA archives (France); German news archives 1973 (lead) | 2 |
| ~36% | Germany 1975: unions took 6% when inflation was 7% | none | none | NONE | Bundesbank monthly reports 1975; Destatis CPI | 1 if traced |
| ~40% | sliding scale of wages: +2% prices triggers +2% minimum wage | none | law/treaty | NONE | Code du travail, SMIC indexation rule; history of the échelle mobile | 1 |
| ~44% | Germany targeted 8% money growth; France 18-20% in 1975 | none | central bank (implied) | NONE | Bundesbank 1975 money target; Banque de France historical series | 1 if traced |
| ~51% | trade: 1972 France +$2.42B vs Germany +$8.2B; 1977 France -$2.8B vs Germany +$19.23B | none | multilateral (implied) | NONE | IMF IFS / OECD historical trade balance | 1 if traced |
| ~52% | France lost 36% of its industrial workforce, 1980-2007 | "you will be shocked to know" | govt statistic (implied) | NONE | DG Trésor working paper "La désindustrialisation en France" (2010) | 1 |
| ~53% | after 1981 work week 40 to 39 hours; retirement 65 to 60 | none | law/treaty | NONE | 1982 ordonnances (Légifrance) | 1 |
| ~60% | Germany "sick man of Europe" around 2000 | "People called it" | magazine/long-form (implied) | VAGUE | The Economist, June 1999 | 2 |
| ~62% | 2003-05 German reforms: mini jobs, benefit cuts, wage restraint | none | law/treaty | NONE | Hartz I-IV laws; Agenda 2010 | 1 |
| ~67% | France 35-hour week in 2000, same pay | none | law/treaty | NONE | Aubry laws 1998/2000 | 1 |
| ~70% | firing rules: Germany 0.5 month per year; France 25% of a month per year; courts up to 24, 30 or 48 months | "Look at this." | law/treaty | NONE | German KSchG §1a; French Code du travail R1234-2 and L1235-3 (2017 scale) | 1 |
| ~76% | 2000-2016 industrial output: Germany +25%, France -3% | none | govt statistic (implied) | NONE | Eurostat industrial production index (sts_inpr_a) | 1 if checked |
| ~77% | manufacturing share of GDP 2020: France 9-10%, Germany 18-19% | none | multilateral (implied) | NONE | World Bank NV.IND.MANF.ZS | 1 |
| ~78% | making a product in France 18% dearer than in Germany (2008) | none | none | NONE | lead: COE-Rexecode studies; Gallois report (2012) | 3 |
| ~79% | bankruptcies: France 50-60k, Germany 20-30k | none | govt statistic (implied) | NONE | Banque de France défaillances; Destatis Insolvenzen | 1 if checked |
| ~82% | ECB cut rates to 1.5% | none | central bank | NONE | ECB key interest rate history | 1 |
| ~85% | black zero; German debt/GDP 82% (2010) to 59% (2019) | none | govt statistic (implied) | NONE | Eurostat gov_10dd_edpt1 | 1 |
| ~87% | electricity cap €75B over 3 years; 2018 €17B; COVID €35B first year; €150-200B 2018-24 | "Look at this." | audit (implied) | NONE | Cour des comptes reports on the bouclier tarifaire; French budget documents | 1 if traced |
| ~90% | pensions as % of GDP: France 14, Germany 10, US 5.2, Switzerland 6.5 | none | multilateral (implied) | NONE | OECD Pensions at a Glance / SOCX | 1 |
| ~91% | workers per retiree 2.1 (2000s), 1.7 (2020), heading to 1.2 | none | govt statistic (implied) | NONE | Conseil d'orientation des retraites (COR) annual report | 1 |

**B. Unsourced load-bearing numbers**
- Hook: "12 times" per capita income [~8%], "one in three" cannot afford meals [~11%], "stagnated since 2008" [~12%].
- Trade balances to two decimals ($2.42B, $19.23B) [~51%] with no source.
- "18% more expensive" [~78%], "€150 to 200 billion" [~89%].

**C. Research moves**
- Twin-country natural experiment: the same shock, two policy choices, three times (1973 oil, China, 2008).
- Worked example with a toy product (coffee maker) carried through the whole first shock.
- Law reading (severance rules, work week, retirement age).
- Long-run data series (trade, output, debt, pensions).
- Sponsor read reveals a research tool: the team "built our own tool called the risk impact analyzer" that reads news and maps crisis impact by sector [~19%].

**D. Research path reconstruction**
1. Hook stats: "France youth unemployment 2025", "France GDP per capita since 2008" (Eurostat, WDI, news).
2. Golden age: "France trente glorieuses income growth" (WDI, history sites).
3. Shock 1: "1973 oil crisis France TV curfew Germany car-free Sunday" (news archives).
4. Policy contrast: "Germany wage restraint 1975 Bundesbank money target" vs "France indexation wages 1970s" (papers, central bank history).
5. Trade data: OECD/IMF historical balances.
6. Deindustrialisation: DG Trésor 2010 paper.
7. Shock 2: "Hartz reforms explained", "35 hour week France" (explainers, laws).
8. Firing costs: OECD employment protection, KSchG, French scale.
9. Shock 3: ECB rates, black zero, Eurostat debt; French spending packages (Cour des comptes, news).
10. Pensions: OECD Pensions at a Glance; COR ratio.

**E. Suspect claims**
- (TOP) France's per capita GDP "has stagnated since 2008." True only in current US dollars (the euro fell against the dollar); in constant euros it grew slowly. Error type: mixed definitions (nominal USD vs real). Check: INSEE real GDP per capita; WDI NY.GDP.PCAP.KD vs .CD.
- (TOP) German severance is "0.5 months of salary for every year worked", so 10 years means "6 months". 0.5 x 10 = 5 months. And "No court, no legal trouble" ignores German dismissal protection and labour courts. Error type: own arithmetic error plus stretch. Check: KSchG §1, §1a.
- (TOP) French judges could award "24 months, 30 months, or even four years". Since the 2017 Macron ordinances, unfair-dismissal awards follow a capped scale (top about 20 months). Error type: outdated. Check: Code du travail L1235-3.
- One in three "can no longer afford" three healthy meals, told as "France has become so poor". A poll result used as a hard poverty measure. Error type: survey as statistic. Check: the original Ipsos/Secours populaire release.
- "Per capita income shot up by 12 times" 1960-1980: nominal US dollars, mostly inflation. Error type: nominal vs real.
- Sliding scale means "the wages ... must also go up by 10%": the automatic 2% rule is for the SMIC (minimum wage); general indexation clauses were banned from 1958-59, though bargaining tracked prices until 1983. Error type: mixed definitions (minimum wage vs all wages).
- "18% more expensive" then "this gap of 20% was the death zone". Error type: internal inconsistency, unsourced.
- Bankruptcies France 50-60k vs Germany 20-30k: national counting rules differ (micro-firms). Error type: non-comparable definitions.
- "ECB ... cut the interest rates to just 1.5%": the ECB went to 1% in 2009 and to 0% in 2016. Error type: partial.
- "Merkel implemented the black zero" right after 2008: the Schwarze Null began in 2014. Error type: timeline compression.
- "The French government paid nearly 100% of private salaries" in COVID: short-time work covered about 84% of net pay (100% at minimum wage). Error type: stretch.
- "The US spends only 5.2%" on pensions: OECD public pension spending for the US is about 7%. Check: OECD.

**F. Story bank**
- Real incidents and scenes: Paris, Concorde, Airbus montage [~5%]: golden age; 1973 TV curfew and 19°C heater cap; German car-free Sundays [~31%]; Gilets jaunes, €17B [~88%]; 2023 pension riots [~90%].
- Analogies and metaphors:
  - Athlete who feels pain and recovers vs athlete on painkillers -> Germany adjusting vs France borrowing [~84%]. Good fit; leaky on causes.
  - "The government's credit card" -> deficit spending [~83%].
  - "A bitter medicine, but it worked" -> Hartz reforms [~66%].
- Worked examples:
  - Coffee maker: $50 cost, energy shock to $60; Germany $65 vs France $75; Walmart orders 10,000 German units [~34-47%]. Teaches wage indexation and price competitiveness.
  - Firing a 10-year worker [~70%]; a small bakery hit with a €100,000 award [~74%].
- Twists and knots: "three economic sins" announced [~27%], closed one by one (oil [~27-55%], China [~59-80%], 2008 and freebies [~82-90%]); "what exactly went wrong" [~13%] closes [~93%].
- Emotion and humour: "the French people were chilling with their wine" while Germans toiled [~55%].

**G. Language bank**
- "Ladies and gentlemen, France was one of the richest" [~0%]
- "But you know what?" [~9%]
- "the three economic sins that France committed" [~27%]
- "This is a story that dates back to 1973." [~27%]
- "Let's understand this using an example." [~34%]
- "Sounds amazing, isn't it?" [~41%]
- "Now think about it." [~47%]
- "Obviously, the German coffee maker, right?" [~47%]
- "And you will be shocked to know" [~52%]
- "this was the survival of the fittest moment" [~59%]
- "it was a bitter medicine, but it worked" [~66%]
- "And by now, you know the pattern." [~82%]
- "short-term pain is always better than long-term debt" [~95%]
- "the worst way to build a nation" [~97%]

**H. What a copycat would miss**
Every shock is told twice, once per country, with the same toy product, so the comparison does the arguing; the viewer sees a natural experiment rather than an opinion.

**I. Loophole and fix**
Long-run claims switch between nominal dollars, real values and non-comparable counts, and one legal fact is pre-2017. Rule: in a twin comparison, use one dataset with one definition for both countries, state nominal or real and the currency, and check laws at today's version on the official legal database.

---

### 045. How Saudi Arabia Became the Most Powerful Kingdom in the World? (VyrjmALtHew, date not in repo data, content implies 2025-26, 16:21, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | US leaders: "more than 80 years of close partnership" | clips of US officials | founder/official statement | NONE | White House / State Dept remarks (lead) | 1 |
| ~7% | 1990: half a million US troops sent to protect Saudi | archival documentary clip | documentary | NONE | DoD Desert Shield/Storm force figures | 1 if traced |
| ~10% | 15 of the 19 hijackers were Saudi | none | govt statistic (implied) | NONE | 9/11 Commission Report (2004) | 1 |
| ~13% | US froze $300B of Russian reserves; SWIFT cut-off | news clip naming US Treasury | founder/official statement | NAMED (US Treasury, in clip) | US Treasury press release, 28 Feb 2022; G7 statements | 1 |
| ~16% | Yemen: 377,000 dead; 21M in need; UN calls it worst crisis | "the UN called it" | multilateral | NAMED (UN, for the label only) | UNDP "Assessing the Impact of War in Yemen" (2021); OCHA Humanitarian Needs Overview | 1 |
| ~20% | US sold bombs, gave targeting intelligence, refuelled jets | none | none | NONE | CRS reports on US support to the Saudi coalition; DoD Nov 2018 statement ending refuelling | 1 if traced |
| ~35% | US held 70% of the world's gold after the war | "as a regular subscriber, you already know" | own calculation (own earlier video) | NAMED (self) | World Gold Council historical official holdings | 3 as cited |
| ~37% | 1944: $35 per ounce of gold | none | none | NONE | IMF / Federal Reserve History | 1 |
| ~42% | by 1970 foreign central banks held $40-50B, US gold $10B | none | none | NONE | US Treasury gold stock; Federal Reserve History essay on Nixon's 1971 decision | 1 if traced |
| ~44% | de Gaulle dumped dollars from 1965; Switzerland; Britain asked for gold Aug 1971 | none | none | NONE | Federal Reserve History, "Nixon Ends Convertibility of US Dollars to Gold" | 1 |
| ~47% | Nixon's 15 Aug 1971 address | archival clip | founder/official statement | NAMED | Nixon Presidential Library | 1 |
| ~55% | "a quarter of the world's known oil deposits" | archival clip | documentary | NONE | - | 2 |
| ~57% | William Simon's 1974 "secret mission" to Jeddah; two conditions (dollar pricing, Treasuries) | none | magazine/long-form (implied) | NONE | Bloomberg, Andrea Wong, 30 May 2016, *The Untold Story Behind Saudi Arabia's 41-Year U.S. Debt Secret*; US Treasury FOIA release | 2 |
| ~70% | Saudi led OPEC (with Kuwait, Iraq, Iran, UAE); all priced in dollars | none | none | NONE | OPEC history pages | 1 |
| ~75% | Gaddafi nationalised oil, created NOC; "few years later Gaddafi was dead"; Chávez threat | archival clips | documentary | NONE | NOC history (1970); 2011 | 2 |
| ~79% | Aramco: 25% (1973), 60% (1974), 100% (1980); "apparently" $500M first; $1.5-2B total | "apparently" | book (implied) | VAGUE | Saudi Aramco history; Ellen Wald, Saudi, Inc. (2018) | 2 |
| ~83% | the king's words: "you Americans are the best" | presented as a quote | none | NONE | none found; reads as paraphrase | 3 |
| ~87% | oil money funds US elections, so US protects Saudi | none | none | NONE | testable via OpenSecrets and FARA filings | 3 |
| ~91% | Saudi holds $150B of US Treasuries | none | govt statistic (implied) | NONE | US Treasury TIC "Major Foreign Holders" table | 1 |
| ~92% | owns North America's largest refinery | none | company filing (implied) | NONE | Saudi Aramco annual report (Motiva Port Arthur) | 1 |
| ~92% | PIF $1T with stakes in Uber, Lucid, Nintendo | none | company filing (implied) | NONE | PIF annual report; SEC 13F filings | 1 |
| ~93% | a "$27 trillion" oil mine | none | own calculation (implied) | NONE | reserves (OPEC ASB, about 267B bbl) x an unstated price | 3 |

**B. Unsourced load-bearing numbers**
- "27 trillion dollar oil mine" [~93%] (hidden price assumption).
- "377,000 people died" [~16%] (UNDP, unnamed).
- "40 to 50 billion dollars" vs "10 billion dollars" [~42%]: the Ponzi argument rests on it.
- "150 billion dollars in US Treasury debt" [~91%].

**C. Research moves**
- Hypocrisy contrast list built from news archives (Desert Shield, 9/11, Russia sanctions, Yemen).
- Macro history of Bretton Woods and 1971 (explainer sources, Nixon archive).
- Investigative long-read as backbone (the 1974 Simon mission; matches Bloomberg 2016, unnamed).
- Comparison of nationalisers (Libya, Venezuela) vs Saudi's step-by-step buyout.
- Present-day holdings (TIC, PIF portfolio).

**D. Research path reconstruction**
1. Hook clips: US leaders praising Saudi (White House YouTube).
2. Contrast list: "15 of 19 hijackers Saudi", "Russia reserves frozen 300 billion", "Yemen war deaths UNDP" (9/11 Commission, Treasury, UNDP).
3. Dollar history: "Nixon shock 1971 explained", "Bretton Woods gold 35" (Fed History, explainers).
4. Petrodollar: "William Simon 1974 Saudi secret deal" (Bloomberg 2016).
5. OPEC role (OPEC site).
6. Nationalisation contrast: "Gaddafi nationalised oil 1970s", "Chavez nationalisation" (news archives).
7. Aramco buyout steps (Aramco history, books).
8. Today: TIC table for Treasuries; Motiva; PIF holdings.
9. Write the "power loop" from opinion pieces (no data).

**E. Suspect claims**
- (TOP) The 1974 deal had "two critical conditions": price every drop in dollars and buy Treasuries. The documented Simon deal was about recycling oil money into Treasuries in secret; a binding dollar-only pricing clause is disputed and often called a myth (OPEC already priced in dollars). Error type: popular story as fact. Check: Bloomberg 2016 and the Treasury cables it cites; 2024 fact-checks of the "petrodollar agreement expired" claim.
- (TOP) The deal is "how the dollar became the reserve currency". The dollar was the main reserve currency from Bretton Woods (1944). Error type: wrong cause and date. Check: IMF COFER history; BIS papers on dollar dominance.
- (TOP) Iran, Iraq, Venezuela and Libya "all of them got invaded by the American army." Only Iraq saw a US ground invasion; Libya saw a NATO air campaign; Iran and Venezuela were sanctioned. Error type: overgeneralisation.
- "Gaddafi nationalized ... Few years later Gaddafi was dead" (clip juxtaposition): nationalisation in the 1970s, death in 2011. Error type: timeline compression.
- "$27 trillion": about 267B barrels at about $100; at $60-70 it is about $16-19T; and oil in the ground is not wealth until produced. Error type: hidden assumption, in-ground value fallacy.
- The king's quote: dramatised words in quote form with no source. Error type: fabricated quote risk.
- The "power loop" (oil firms fund elections so the army protects Saudi): asserted as mechanism with no data. Error type: opinion as fact. Check: OpenSecrets oil and gas contributions; FARA Saudi lobbying.
- Britain "kept $3 in cash" as "US only had $10 of gold": "billion" missing (caption or script). The UK asked for cover of about $3B. Possible caption error.
- "When Saddam Hussein was about to attack Saudi Arabia": an invasion of Saudi was feared, not established. Error type: stretch.
- "$150 billion" Treasuries: TIC showed roughly $120-140B in 2024-25. Check: TIC.
- "This is a tweet that dates back to 1971" [~33%]: caption error for "story".

**F. Story bank**
- Real incidents and scenes: Desert Shield [~7%]; 9/11 hijackers [~10%]; Russia's frozen reserves [~13%]; Yemen and US refuelling jets [~16-20%]; de Gaulle's gold run [~44%]; Britain at the Treasury, Aug 1971 [~45%]; Nixon on TV, 15 Aug 1971 [~47%] (twist); Simon's secret Jeddah mission [~57%]; Gaddafi nationalises [~75%].
- Analogies and metaphors:
  - "This was a Ponzi scheme" -> dollars printed beyond gold [~43%]. Leaky: partial backing is not a Ponzi.
  - "They sent a team of accountants," not an army -> Saudi buyout vs nationalisation [~78%]. Strong contrast.
  - "Robin Hoods" -> nationalisers [~73%] (recurs in #054).
  - Petrodollar recycling defined "in simple words" [~62%].
- Worked examples: "If the US has printed 10 billion dollars", it needs that much gold and "three countries came together to bring 12 billion dollars" [~38-43%]. Teaches a run on convertibility.
- Twists and knots: "Why does Saudi Arabia get a special treatment?" [~20%] closes [~92%]; "if the US dollar was worthless", why use it? [~48%] closes [~54-67%] (oil).
- Emotion and humour: the Yemen death toll against Russia's punishment [~13-19%].

**G. Language bank**
- "Ladies and gentlemen, there is only one country" [~2%]
- "if you think oil makes them powerful, think again" [~4%]
- "But, you know what US did? Nothing." [~19%]
- "as a regular subscriber, you already know" [~35%]
- "America did something shady" [~38%]
- "So do you realize this was a Ponzi scheme." [~43%]
- "my question to you is" [~50%]
- "So, in simple words" [~62%]
- "This was an absolute masterstroke." [~63%]
- "This is only half the story." [~68%]
- "there are no permanent friends or enemies" [~68%]
- "They sent a team of accountants." [~78%]
- "look at the genius of this power law" [~87%]
- "Aggression often destroys value" [~96%]

**H. What a copycat would miss**
The hypocrisy test (Yemen vs Russia) comes before any explanation, so the dollar history arrives as the answer to a moral puzzle rather than a lecture.

**I. Loophole and fix**
The core mechanism rests on a popular but disputed "deal" story, and the power loop is asserted without data. Rule: for famous "secret deal" stories, read the original investigation and the declassified documents it cites, then say plainly what the documents show and what is folklore.

---
### 046. How Christian Dior went from Bankrupt to a $100 Billion Luxury Empire? : Business case study (Hyv4fTdvSPE, date not in repo data, content implies 2025-26, 16:23, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Boussac Group losing about $20M a year in 1984; 20,000 workers | none | none | NONE | NYT / Le Monde 1984-85 coverage; Arnault biographies (lead) | 2 |
| ~1% | government conditions: no layoffs, keep the loss-making mills | none | none | NONE | same | 2 |
| ~7% | Arnault bought Dior for one franc | none | none | NONE | contested; lead: FT/NYT profiles, Christian Dior SE history | 3 |
| ~8% | "a national treasure", worn by "the world's most beautiful women" | archival clip | documentary | NONE | - | 2 |
| ~10% | Christian Dior worth $111.4B, sells $88B a year | none | company filing (implied) | NONE | Christian Dior SE annual report (it consolidates LVMH); Euronext market cap | 1 if checked |
| ~26% | Boussac assets: diaper brand (caption "Poudres", likely Peaudouce), Conforama, property, 65 textile plants | none | none | NONE | 1984-89 business press (lead) | 2 |
| ~29% | Boussac sold 150+ Dior licences | none | book (implied) | NONE | Dana Thomas, Deluxe (2007); Dior history (lead) | 2 |
| ~32% | Dior profits "siphoned" to pay Boussac's mill debts | none | none | NONE | none found | 3 |
| ~34% | Arnault put $15M of his own plus $65M from an investment bank | none | none | NONE | NYT 1984 (Lazard Frères) (lead) | 2 |
| ~40% | sold the parts for $500M; laid off 9,000 | none | none | NONE | Arnault biographies; NYT (lead) | 2 |
| ~41% | French labour cost about $800 a month in 1986 | none | none | NONE | INSEE wage series 1986 | 3 |
| ~42% | 9,000 x $800 x 6 months = $43.5M; "got paid 400 million dollars" | own maths | own calculation | NONE | - | - |
| ~61% | Birkin about $2,000 in the 1980s, $11-12K now, some over $100K; +500% | none | none | NONE | Hermès price history (lead: Christie's, Sotheby's reports) | 2/3 |
| ~62% | Rolex Submariner about $150 in the 1970s, $9-10K now, grey $15K | none | none | NONE | Rolex catalogue history; Chrono24 market data | 2/3 |
| ~68% | French first lady gave Princess Diana a Dior bag | none | company filing (implied) | NONE | Dior heritage page on Lady Dior (dior.com) | 1 |
| ~72% | photo of Diana in Argentina with the black bag | none | none | NONE | Dior heritage; Nov 1995 news photos (lead) | 2 |
| ~73% | 200,000 sold in two years; $5,800 today, so $1.1B | none plus own maths | own calculation | NONE | Dior heritage / Lady Dior history | 2 |
| ~76% | Diana's blessing, renamed Lady Dior | archival clip | documentary | NONE | Dior heritage | 1 |
| ~85% | $50 saddle bag sold for $2,800, "4,800% markup" | none | own calculation | NONE | none | 3 |
| ~88% | collabs: Rihanna perfume, Jisoo, Lewis Hamilton, Travis Scott, Daniel Arsham, Birkenstock, Air Jordan, Stone Island | "Look at this." | none | NONE | Dior newsroom press releases | 1 if checked |
| ~93% | Tiffany bought; LVMH first European company past $500B | news clip | news outlet | NONE | LVMH press release Jan 2021; Bloomberg Apr 2023 | 2 |

**B. Unsourced load-bearing numbers**
- "One franc" [~7%]: the title's paradox.
- "111.4 billion dollars" and "88 billion dollars" [~10%]: the "$100 Billion Luxury Empire" in the title.
- "He made 500 million dollars" and "got paid 400 million dollars" [~40-44%].
- "4,800% markup" [~85%].

**C. Research moves**
- Corporate history reading (biographies, business press archives).
- Back-of-envelope maths to estimate what Arnault really paid (severance x workers).
- Price-history comparisons (Birkin, Rolex) to teach the Veblen effect.
- Heritage-site and archival clips for the Lady Dior story.
- A named economic concept (Veblen good) and a four-step framework.

**D. Research path reconstruction**
1. Search "Arnault Boussac 1984 one franc Dior" (FT, NYT profiles, Wikipedia).
2. Boussac assets and licences (business press, Deluxe by Dana Thomas).
3. Deal finance: "Arnault Lazard 1984 $15 million" (NYT archive).
4. Asset sales and layoffs (biographies).
5. Own maths: labour cost 1986 x 9,000 x 6 months.
6. Luxury theory: "Veblen good explained" (econ explainers).
7. Price history: "Birkin price 1984 vs today", "Submariner 1970s price" (auction and dealer sites).
8. Lady Dior: Dior heritage page; Diana photos.
9. Saddle bag, collabs: Dior newsroom, fashion press.
10. LVMH today: news clips (Tiffany, $500B).

**E. Suspect claims**
- (TOP) Dior "is worth 111.4 billion dollars" and sells "88 billion dollars worth of products." These match Christian Dior SE, the holding company that controls and consolidates LVMH, not the Dior fashion house (Christian Dior Couture is a fraction of that). Error type: mixed entity definitions. Check: Christian Dior SE annual report vs LVMH segment data for Christian Dior Couture.
- (TOP) "Around 20 million dollars in losses every single year" [~0%] vs "losing hundred million dollars a year" [~24%] and "the hundred-million dollar liability" [~10%]. Error type: internal inconsistency. Check: Boussac Saint-Frères accounts 1983-84 (press archive).
- (TOP) "He bought Christian Dior for one franc." Widely repeated; not confirmed in primary documents I know of. Error type: anecdote as fact. Check: Le Monde / NYT Dec 1984 deal coverage; Christian Dior SE history page.
- "A $50 bag for $2,800 with a 4,800% markup": 2,800 / 50 = 56x, a 5,500% markup; and the $50 cost is unsourced. Error type: arithmetic error plus unsourced input.
- "Practically, Bernard Arnault got paid 400 million dollars": treats the $80M he put in as a gain and uses an unsourced $800 monthly wage. Error type: own-calculation stretch.
- "That is a tactic known as price architecture" (defined as doormen and marble): price architecture usually means a tiered price ladder. Error type: mislabelled concept.
- "Dior got Rihanna to launch a perfume": Rihanna fronted a Dior campaign (Secret Garden, 2015) rather than launching a perfume. Check: Dior newsroom.
- "A 70-year-old French brand": Dior was founded in 1946 (about 80 in 2026). Error type: outdated.
- "The most photographed human being in history": common claim, never measured. Error type: unmeasurable superlative.
- "LVMH monopoly": large share, not a monopoly. Error type: stretch.

**F. Story bank**
- Real incidents and scenes:
  - "The year is 1984 and Christian Dior is dying." [~0%]: hook.
  - Arnault strips Boussac and lays off 9,000 [~40%]: moral twist.
  - The government cannot punish him without inheriting the losses [~45-50%]: knot.
  - Burning the cheap licences: Dior socks and kitchen towels [~51-55%].
  - Bernadette Chirac's gift; Diana in Argentina; renamed Lady Dior [~68-76%].
  - Saddle bag for the MTV generation [~79%].
- Analogies and metaphors:
  - "Luxury is not about quality. Luxury is about distance." [~53%]: thesis.
  - Diana = "Beyoncé, Taylor Swift, and Kim Kardashian combined" minus Instagram [~69%].
  - "A Trojan horse" -> the gifted bag [~67%].
  - "A heritage brand is a ticking time bomb" -> ageing customers [~86%].
  - "The ultimate billionaire cheat code" [~92%].
- Worked examples:
  - Severance: 9,000 x $800 x 6 months = $43.5M [~42%]. Teaches what the deal really cost.
  - Birkin +500% with a longer waiting list [~62%]. Teaches the Veblen effect.
  - Lady Dior: 200,000 x $5,800 = $1.1B [~74%].
- Twists and knots: Why buy a loss-making company? [~11%] closes [~44%]; "How could he break the promise without being punished?" [~45%] closes [~50%]; How did a kitchen-towel brand become a $100B brand? [~52%] closes after four steps [~91%].
- Emotion and humour: "Somehow, I repeat, somehow, God knows how" [~68%]; "auntie brand or an uncle brand" [~86%].

**G. Language bank**
- "The year is 1984 and Christian Dior is dying." [~0%]
- "So, do you realize this was a death trap" [~2%]
- "Yes, Christian Dior was bought for one franc." [~7%]
- "Let's start with the first question." [~24%]
- "Now as you all know" [~36%]
- "listen closely because this is a master class" [~52%]
- "Luxury is not about quality." [~53%]
- "Step number one, the shock." [~55%]
- "what economists call a Veblen good effect" [~58%]
- "Somehow, I repeat, somehow, God knows how" [~68%]
- "Now, mind you" [~73%]
- "This was the third trap that he spotted." [~78%]
- "an auntie brand or an uncle brand" [~86%]
- "all of it started with a pocket change" [~97%]

**H. What a copycat would miss**
One thesis ("luxury is about distance") is stated once, and every later step is shown widening that distance; the broken promise to the government is told plainly, which makes the praise believable.

**I. Loophole and fix**
Brand and holding-company numbers are blurred, and the headline anecdote (one franc) is unverified. Rule: name the exact legal entity behind every valuation or revenue figure, and treat famous deal anecdotes as claims until a contemporaneous primary report confirms them.

---

### 047. Iran's REVENGE : How America BETRAYED Iran and turned it into a DEVIL? (GBcSahQObIw, date not in repo data, content implies Mar 2026: "Iran's supreme leader is dead", 15:51, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | "major combat operations in Iran"; "terrorist regime" | clips of the US President | founder/official statement | NONE (speaker implied) | White House remarks, 2026 (lead) | 1 |
| ~9% | Iran "an island of stability" | archival clip | founder/official statement | NONE | Carter's Tehran toast, 31 Dec 1977 (American Presidency Project) | 1 |
| ~10% | "I do not remember any request" they refused | archival clip | interview/podcast | NONE | lead: Kissinger interview in a documentary | 1/2 |
| ~29% | America found the third largest oil reserve in Iran | none | none | NONE | OPEC ASB reserves; 1908 Anglo-Persian discovery history | 3 as stated |
| ~38% | GDP grew 8-9% a year in the 1950s-60s | none | none | NONE | Maddison Project; WDI | 1 if checked |
| ~41% | half of poor Iranians had no electricity; hunger | none | none | NONE | World Bank 1970s Iran reports (lead) | 3 |
| ~43% | 80% of oil income to Western firms, 20% to Iran | none | none | NONE | AIOC concession (pre-1951); 1954 Consortium Agreement (50/50) | 3 as stated |
| ~46% | Oct 1971 Persepolis party; 62 heads of state | documentary clip | documentary | NONE | BBC Four, Decadence and Downfall: The Shah of Iran's Ultimate Party (2016) (lead) | 2 |
| ~51% | 18,000 kg of food from Paris; 25,000 bottles of wine; ice by military planes; 15,000 trees | none | documentary (implied) | NONE | same documentary; NYT Oct 1971 coverage | 2 |
| ~54% | party cost $100M = $800M today = "72,000 crores" | none plus own maths | own calculation | NONE | BLS CPI calculator; RBI reference rate | 3 |
| ~65% | 52 Americans held for 444 days | none | none | NONE | US State Dept Office of the Historian | 1 |
| ~69% | US froze $12B of Iranian assets | none | none | NONE | Executive Order 12170 (Nov 1979) | 1 |
| ~73% | Iran-Iraq war, 8 years, 5 lakh dead | documentary clip plus narration | documentary | NONE | academic estimates (500k to 1M) | 2 |
| ~76% | US gathered 30 countries for Kuwait; Saddam hanged in 2006 | none | none | NONE | DoD coalition list (about 35 nations) | 2 |
| ~79% | US changed the regime in about 100 countries | none | none | NONE | Lindsey O'Rourke, Covert Regime Change (2018) dataset | 3 |
| ~83% | 1.5 lakh US troops in Iraq, 1 lakh in Afghanistan; Fifth Fleet in Bahrain | map | none | NONE | DoD troop data via CRS reports | 1 if traced |
| ~85% | Israel has 90 suspected nuclear bombs | none | think tank (implied) | NONE | SIPRI Yearbook; FAS | 1 |
| ~87% | 2015 deal: sanctions lifted, Iran stopped enrichment; 2018 Trump quit | archival clips (Trump) | founder/official statement | NONE | JCPOA text (state.gov archive); IAEA verification reports | 1 |

**B. Unsourced load-bearing numbers**
- "$100 million" party cost and "72,000 crores" [~54%]: the emotional turning point.
- "Approximately 100 countries" of US regime change [~79%].
- "80%" to "Western companies", "20%" to Iran [~43%].

**C. Research moves**
- Documentary-led storytelling (the party scenes).
- Inflation conversion of a 1971 dollar figure into today's dollars and rupees.
- Map of US forces around Iran.
- Perspective flip: the story told "from Iran's perspective", with one balance line for Israel.
- Archival clips of US presidents (Carter, Trump) as witnesses.

**D. Research path reconstruction**
1. Breaking clips: US strikes on Iran, 2026 (news).
2. Friendship era: "US Iran relations 1950s 1970s Shah", "island of stability Carter" (history sites, Presidency Project).
3. Oil terms: "Iran oil revenue split Western companies" (history articles).
4. Party: "Persepolis 1971 party cost food Maxim's" (BBC documentary, articles).
5. Inflation: CPI calculator for 1971 to today; rupee conversion.
6. Revolution and hostages (State Dept history).
7. Iran-Iraq war and US support (history sites).
8. Regime change count (op-eds, books).
9. Troop map (DoD numbers, news).
10. JCPOA and 2018 withdrawal (news clips).

**E. Suspect claims**
- (TOP) "In 2015 ... Iran actually stopped nuclear enrichment." The JCPOA capped enrichment at 3.67% and limited stockpiles; it did not stop enrichment. Error type: wrong fact. Check: JCPOA Annex I; IAEA reports 2016.
- (TOP) "$100 million in 1971" equals "$800 million today or 72,000 crores". At about ₹85-90 per dollar, $800M is about ₹7,000 crore. Error type: 10x conversion error (or a caption error for "7,200"). Check: arithmetic against the RBI reference rate.
- (TOP) "America has changed the regime in approximately 100 countries." The best-known count (O'Rourke) is about 70 attempts in 1947-89, in fewer countries. Error type: stretched number, no source. Check: O'Rourke dataset.
- "80% ... Western companies and 20% ... Iranian government" placed in the 1950s-60s boom: that split fits the pre-1951 AIOC concession; the 1954 consortium deal was 50/50. Error type: wrong period. Check: 1954 Consortium Agreement.
- The US side "had the bomb, but they did not have oil" and "America found the third largest oil reserve in Iran": the US was the world's top oil producer in the 1950s, and Iran's oil was found by a British firm in 1908. Error type: wrong fact. Check: EI Statistical Review historical production.
- Omission: the 1953 US-UK coup against Mossadegh, the central grievance in Iranian accounts of US betrayal, is never mentioned in a video framed "from Iran's perspective". Error type: key omission. Check: CIA's 2013 declassified history of the coup.
- America gave Saddam "money and weapons" so he "could launch an attack on Iran": US help came mostly from 1982 (intelligence, credits); the main arms suppliers were the USSR and France; US instigation of the 1980 invasion is contested. Error type: causation stretch. Check: CRS; SIPRI arms transfers to Iraq 1980-88.
- "Why did America attack Iran and kill Khomeini?" [~36%]: Khomeini died in 1989; the 2026 strike killed Khamenei. Error type: name slip (also in #048; possible caption error but repeated).
- "Khomeini removed democracy, established autocracy": the Shah's government was itself autocratic. Error type: framing stretch.
- Iran is quoted as saying "To hell with the US" and that it "will build a nuclear bomb". Invented quote; Iran officially denies seeking a bomb. Error type: fabricated quote.
- "Saddam Hussein was publicly hanged": he was executed in 2006, not in public (a video leaked). Minor.

**F. Story bank**
- Real incidents and scenes:
  - Persepolis party, Oct 1971: food flown from Paris, ice by military plane, trees flown in [~46-54%]: turning point, emotion.
  - 1979 embassy seizure, 444 days [~65%].
  - "Good boy" Saddam, then the Kuwait war [~75%]: hypocrisy.
  - Trump: deal "so incompetently negotiated" (clip) [~89%].
- Analogies and metaphors:
  - Two post-war rules: "oil equal to power", "nuclear weapon is the key to protection" [~25%].
  - "Tehran looked like an American city" [~38%].
  - Iran's bomb as "an unbreakable shield against decades of betrayal" [~96%].
- Worked examples: party cost converted to today's dollars and rupees [~54%].
- Twists and knots: "how did they turn into enemies today?" [~10%] closes [~91%]; "This painful story began with a party" [~36%] closes at the revolution [~59%].
- Emotion and humour: the poor farmer whose children are dying while food from Paris is thrown away [~56%]; "how would you feel?" [~59%]; balance aside "Israel is also not wrong" [~81%].

**G. Language bank**
- "All of this is partially true." [~7%]
- "But you know what?" [~7%]
- "This is a story that dates back to 1950s." [~23%]
- "So, oil equal to power." [~25%]
- "this painful story began with a party" [~36%]
- "Yes, with a party." [~36%]
- "Now, do you realize the madness?" [~54%]
- "think about it from a poor farmer's perspective" [~56%]
- "My question is, how would you feel?" [~59%]
- "Now, think about this." [~75%]
- "Israel is also not wrong" [~81%]
- "This is a story from Iran's perspective." [~92%]
- "only permanent interests" [~95%]
- "So now you decide who's right" [~97%]

**H. What a copycat would miss**
One extravagant scene (the party) is made the turning point, so a 70-year history has an emotional centre the viewer can picture; the perspective flip is announced, which buys tolerance for one-sidedness.

**I. Loophole and fix**
The "Iran's perspective" frame skips Iran's own top grievance (1953) and gets the 2015 deal wrong. Rule: when telling one side's story, list that side's own main grievances from its sources first, then check each against neutral primary documents (treaty text, declassified files).

---

### 048. Iran declared WAR : Why did America Kill Iran's Supreme Leader? (8KFTBGYBPCo, date not in repo data, content implies 1 to 2 Mar 2026: "in the last few hours", 11:38, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | US and Israel launched coordinated strikes; "major combat operations" | news clips plus President clip | news outlet | NONE | wires, 28 Feb to 1 Mar 2026 (lead) | 2 |
| ~5% | Iran hit UAE, Qatar, Kuwait, Bahrain, Saudi; Palm Jumeirah hotels; Dubai airport shut | news clips | news outlet | NONE | Gulf and wire coverage (lead) | 2 |
| ~10% | defence minister, intelligence chief, army commander killed; supreme leader dead | news clips plus narration | news outlet | NONE | wires (lead) | 2 |
| ~17% | "creating this entire case study took days of research" (sponsor read) | self | personal experience | NAMED (self) | - | - |
| ~30% | May 2025: IAEA says Iran holds 60% enriched uranium | "the International Atomic Energy Agency stated" | regulator | NAMED (IAEA) | IAEA Board report GOV/2025/25, May 2025 (iaea.org) | 1 |
| ~34% | natural uranium has 0.7% U-235 | none | none | NONE | IAEA / World Nuclear Association explainers | 1 |
| ~36% | 3-5% power, 10-20% medical, over 90% weapons | "Look at this table." | none | NONE | IAEA safeguards glossary (LEU/HEU) | 1 |
| ~39% | Iran "approaching 90%"; bomb "in just a few days" | "IAEA believes" | regulator | VAGUE | IAEA reports (83.7% particles in 2023); US intelligence breakout estimates | 3 as stated |
| ~44% | 1981 Osirak strike: 8 jets, 2 bombs each | documentary clip | documentary | NONE | IDF history; Rodger Claire, Raid on the Sun (2004) | 2 |
| ~50% | 2007 Israel struck Syria | none | none | NONE | IDF 2018 acknowledgement of Operation Orchard | 1 |
| ~57% | supreme leader called Israel "a cancerous tumor" | none | founder/official statement | NAMED (speaker) | Khamenei speeches 2018 and 2020 (khamenei.ir) | 1 |
| ~61% | Iranian missiles reach Israel in 8 minutes | none | none | NONE | CSIS Missile Threat; IRGC claims (lead) | 3 |
| ~63% | Iran funds Hezbollah, Hamas, Houthis, Syrian militias | map | none | NONE | US State Dept Country Reports on Terrorism | 1/2 |
| ~73% | 20% of world daily crude passes Hormuz | none | govt statistic (implied) | NONE | US EIA "World Oil Transit Chokepoints" | 1 |
| ~86% | MBS: if Iran gets a bomb, "we have to get one" | archival TV clip | interview/podcast | NAMED (clip) | CBS 60 Minutes (Mar 2018); Fox News (Sep 2023) | 1 |

**B. Unsourced load-bearing numbers**
- "In just a few days" Iran "will have its own nuclear bomb" [~41%]: the reason for the war.
- "8 minutes" [~61%].
- "Approaching 90%" [~39%].

**C. Research moves**
- Breaking-news montage from wire clips.
- One named primary (IAEA) explained with a three-row table.
- Precedent list (Osirak 1981, Syria 2007) from documentaries.
- Map of Iran's proxies; map of Hormuz.
- "Three reasons" frame instead of deep history (lightest research load in the batch; about 12 numbers).

**D. Research path reconstruction**
1. Live news: "US Israel strike Iran" (wire clips, last few hours).
2. Background: "IAEA report Iran 60% enriched uranium May 2025" (IAEA, news).
3. Explainer: "uranium enrichment levels explained" (WNA, IAEA glossary).
4. Precedents: "Osirak 1981 raid", "Israel Syria reactor 2007" (documentaries, Wikipedia).
5. Ideology: "Khamenei Israel cancerous tumor" (news archives).
6. Proxies: map from think-tank graphics.
7. Hormuz: EIA chokepoints page.
8. Arms race: MBS interview clip.

**E. Suspect claims**
- (TOP) Iran "has crossed 60%", is "approaching 90%", and a bomb comes "in just a few days". The IAEA reported a 60% stockpile; "approaching 90%" is not an IAEA finding; and "breakout" (enough HEU, possibly weeks) is not the same as a usable bomb (months or more). Error type: conflated definitions. Check: IAEA GOV/2025/25; US DNI Annual Threat Assessment 2025.
- (TOP) The story "began in May 2025": Iran has enriched to 60% since April 2021, and the June 2025 Israel and US strikes on Iran are not mentioned. Error type: wrong start date plus omission. Check: IAEA reports 2021-2025; June 2025 news.
- (TOP) Whenever a country tried, "America and Israel teamed up to destroy" it: the same video lists India, Pakistan and North Korea as nuclear states left alone. Error type: overgeneralisation, self-contradiction.
- "Ayatollah Khomeini is dead" [~11%]: should be Khamenei. Error type: name slip, repeated from #047 (possible caption error).
- Others keep bombs "only for their defense", Iran "just to attack Israel". Error type: opinion as fact.
- "8 minutes": common estimates for Iran-to-Israel ballistic flight times are about 12 minutes. Error type: unsourced number.
- Israel "on red alert for 40 long years" since 1979: that is 47 years. Error type: arithmetic slip.
- Blocking Hormuz means "the entire world's oil supply will be blocked": about 20%, with bypass pipelines (Saudi East-West, UAE Habshan-Fujairah). Error type: overstatement. Check: EIA chokepoints page.
- Israel's philosophy given as "To hell with peace": invented quote. Error type: fabricated quote.
- "Even Bharat" [~90%]: likely caption error for Bahrain.

**F. Story bank**
- Real incidents and scenes: Gulf cities hit, drones near Burj Khalifa, Dubai airport shut [~7%]: stakes; Osirak raid, 8 jets in radio silence [~44%]: precedent; Syria 2007 [~50%]; MBS clip [~86%]: proof.
- Analogies and metaphors: Hormuz as "the heartbeat of the world's energy system" [~78%]; enrichment as concentrating U-235 "in one place" [~34%].
- Worked examples: the enrichment table [~36%].
- Twists and knots: "what is the problem with Iran possessing" a bomb, given North Korea and Pakistan [~55%] closes with three reasons [~69-86%].
- Emotion and humour: "war is always bad for the world" [~94%]; hope for peace.

**G. Language bank**
- "Ladies and gentlemen, the entire Middle East is burning" [~0%]
- "This isn't a random escalation." [~9%]
- "let me explain it to you in simple terms" [~32%]
- "Look at this table." [~36%]
- "And as we all know" [~41%]
- "But here the question is" [~53%]
- "there are three points to support this case" [~56%]
- "Shoot first, ask questions later." [~67%]
- "This, my friends, is the first reason" [~69%]
- "Well, look at this map." [~70%]
- "It is literally the heartbeat" [~78%]
- "But you know what's different about this time?" [~87%]

**H. What a copycat would miss**
A breaking-news hook buys attention, then one technical idea (enrichment levels) is taught with a three-row table, which makes the rest feel informed even with thin research.

**I. Loophole and fix**
Speed: the thinnest sourcing in the batch, a wrong start date and a breakout-vs-bomb confusion. Rule: in fast news videos, limit claims to what the named primary says, quote its exact figures and date, and always add the most recent big event before "today".

---

### 049. How Japan went from MIRACLE to DISASTER? | Economic Case study (Z50CkyyKEd4, date not in repo data, content implies early 2026: "in 2025, 10,000 companies went bankrupt", 19:13, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | household spending, food costs, free clothes for parents | news clips | news outlet | NONE | Reuters / NHK 2025 (lead) | 2 |
| ~2% | debt-to-GDP 248%; biggest Nikkei one-day move since 1987 | news clip | news outlet | NONE | IMF Fiscal Monitor; Aug 2024 Nikkei crash | 1/2 |
| ~3% | 10,000 bankruptcies in 2025; 300 for lack of people | none | govt statistic (implied) | NONE | Tokyo Shoko Research / Teikoku Databank annual reports | 1 if traced |
| ~4% | over a fifth aged over 70 | news clip | news outlet | NONE | Statistics Bureau of Japan population estimates | 1 |
| ~6% | 450 schools closing per year | none | govt statistic (implied) | NONE | MEXT school closure data | 1 if traced |
| ~7% | income $500 (1960s) to $25,000 (1980s) | none | multilateral (implied) | NONE | WDI GDP per capita, current US$ | 1 |
| ~8% | Japan 26x smaller than the US; land worth 4x US land | none | none | NONE | widely cited 1990 land value estimate (lead: Japan national accounts) | 2 |
| ~9% | US $7.6T vs Japan $5.5T | none | multilateral (implied) | NONE | WDI (these are 1995 values) | 1 |
| ~26% | 67 major cities bombed | none | govt statistic (implied) | NONE | US Strategic Bombing Survey (1946) | 1 |
| ~31% | 6.5 million soldiers without jobs | none | book (implied) | NONE | John Dower, Embracing Defeat (lead) | 2 |
| ~36% | US pumped billions, saved Toyota, handed over blueprints, opened its market | none | none | NONE | Korean War procurement histories; Toyota history (toyota-global.com) | 3 as stated |
| ~39% | Japan became third largest economy, beating Germany, UK, France | none | none | NONE | WDI | 3 as stated |
| ~39% | Japanese cars 23% of US market; Chrysler $1.5B bailout | none | none | NONE | Ward's Automotive; Chrysler Loan Guarantee Act (1979) | 1/2 |
| ~41% | chips: US 60% (1970s); Japan 51%, US 35% (1989) | none | industry body (implied) | NONE | SIA / Dataquest historical shares | 2 |
| ~41% | 6 of the top 10 companies by value were Japanese | none | magazine/long-form (implied) | NONE | Business Week Global 1000 (1989) (lead) | 2 |
| ~43% | US workers smashing a '78 Corolla, "a dollar a hit" | archival clip | documentary | NONE | 1980s TV news footage | 1 |
| ~46% | Plaza Accord: 260 to 130 yen | "look at this" | none | NONE | FRED DEXJPUS | 1 |
| ~50% | rates cut 5% to 2.5%, later raised to 6% | none | central bank (implied) | NONE | Bank of Japan discount rate history | 1 |
| ~54% | Nikkei 6,000 (early 1980s) to 38,915 (1989) | "Look at this." | none | NONE | Nikkei index history | 1 |
| ~56% | 30% of Toyota's pre-tax profit from trading; Nissan, Sony and "327 other companies" | none | none | NONE | zaitech literature (lead: Christopher Wood, The Bubble Economy, 1992) | 3 |
| ~65% | Nissan $20B debt; Sony bought Columbia for $4.8B (1989), wrote off $2.7B (1994) | archival clips | news outlet | NONE | NYT 1989 and 1994; Nissan Revival Plan (1999) | 2 |
| ~69% | Toshiba memory king; Intel quit memory; Samsung took over | none | book (implied) | NONE | Andy Grove, Only the Paranoid Survive (1996) | 2 |
| ~72% | 34 years to recover; GDP $5.5T (1995) shrank by $1T | none | multilateral (implied) | NONE | Nikkei Feb 2024 record; WDI | 1 |
| ~78% | 30% of firms were zombies by the early 2000s | "it was estimated" | academic paper | VAGUE | Caballero, Hoshi and Kashyap (2008), American Economic Review | 1 |
| ~89% | 2015: one in four men unmarried at 50 | none | govt statistic (implied) | NONE | IPSS lifetime unmarried rate (2015 census, about 23%) | 1 |
| ~90% | 2M births in the 1970s; "demographers said" below 800,000 is unsustainable; now under 680,000 | "demographers said" | govt statistic (births) | VAGUE (the 800,000 claim) | MHLW vital statistics | 1 for births, 3 for the claim |
| ~93% | India's bankruptcy code (2016) now inefficient | none | none | NONE | IBBI quarterly newsletters (recovery rates, delays) | 1 if traced |
| ~95% | over 50% of Indian graduates unemployable | none | survey/poll (implied) | NONE | India Skills Report (Wheebox, with CII and AICTE) | 2 |

**B. Unsourced load-bearing numbers**
- Hook: "10,000 companies went bankrupt" and "300 ... ran out of humans" [~3-4%]; "450 schools" [~6%].
- "The economy shrank by $1 trillion" [~72%].
- "More than 50% of graduates in India are unemployable" [~95%]: the India lesson's proof.

**C. Research moves**
- Long causal chain from 1949 to today (Cold War, US support, export boom, backlash, Plaza, bubble, crash, zombies, demography).
- Archival news footage as pacing (sledgehammer, Columbia deal).
- Academic research behind one key number (zombie firms, unnamed).
- Three worked examples with round numbers (Toyota price, stock-backed loan, zombie loan) and one pricing example (LCD).
- Cross-reference to the channel's Venezuela video in the lessons.

**D. Research path reconstruction**
1. Hook: "Japan bankruptcies 2025 labor shortage" (Teikoku Databank, Tokyo Shoko Research via news).
2. "Japan school closures per year" (MEXT via news).
3. Boom stats: WDI income; "Japan land worth four times US" (articles).
4. Origin: "US occupation Japan reverse course 1949" (history sites, Dower).
5. 1980s dominance: car share, chip share, top 10 firms (SIA, Business Week).
6. Backlash: archival footage of Corolla smashing.
7. Plaza and BOJ rates (FRED, BOJ).
8. Bubble: Nikkei history; zaitech; Sony-Columbia (news archives).
9. Lost decades: zombie firms (Caballero et al.), GDP in USD (WDI).
10. Demography: IPSS unmarried rate, MHLW births.
11. India lessons: IBC (IBBI), India Skills Report.

**E. Suspect claims**
- (TOP) Nominal GDP "reached $5.5 trillion" in 1995 and "the economy shrank by $1 trillion". In yen, nominal GDP grew (about 500 to about 600 trillion yen); the dollar fall is mainly yen weakness. Error type: currency effect read as a shrinking economy. Check: Cabinet Office SNA in yen; WDI current US$ vs local currency.
- (TOP) Japan was "almost beating the GDP of United States" (US "7.6 trillion", Japan "5.5") in a 1980s frame. These are 1995 numbers (after the bubble burst) and Japan was about 72% of the US. Error type: wrong period plus stretch. Check: WDI 1985-1995.
- (TOP) "More than 50% of graduates in India are unemployable." The India Skills Report 2024 found about 51% of youth "employable" on its test (so about half not), and it measures a test score, not job outcomes. Error type: misread survey. Check: India Skills Report 2024 and 2025 PDFs.
- Japan became "the third largest economy of the world": Japan became the second-largest market economy in 1968. Error type: wrong rank. Check: WDI.
- The US "pumped billions of dollars into Japanese factories" and "saved companies like Toyota": Toyota was rescued by a Bank of Japan-arranged bank loan (1950) and Korean War truck orders; "handed over blueprints" overstates paid licensing deals. Error type: stretch.
- "Nissan had $20 billion in debt" placed at the crash: that figure is from about 1999 (Renault rescue). Error type: wrong date.
- "Demographers said" births below 800,000 would make the economy "unsustainable": no named source. Error type: vague authority.
- Plaza "260 yen" to "130" here vs 240 to 120 in #041. Error type: cross-video inconsistency.
- "Companies simply stopped hiring new graduates for a decade" and "spent 25 years working at 7-Eleven": hiring fell sharply but did not stop; a stereotype as fact. Error type: stretch.
- "Six out of the top 10 companies" by market cap: 1989 lists usually show seven. Minor.
- "Collapsed in 1919" [~68%]: caption error (1990s).

**F. Story bank**
- Real incidents and scenes: 300 firms shut because they "ran out of humans" [~4%]: hook; 67 cities bombed [~26%]; US workers smashing a '78 Corolla, "a dollar a hit" [~43%]: emotion and comedy; Plaza Accord [~45%]; Sony buys Columbia, writes off $2.7B [~65%]; Intel quits memory, Samsung dethrones Toshiba [~69%].
- Analogies and metaphors:
  - "A hungry man doesn't care about democracy"; he "cares about bread" [~30%]
  - "The Pacific Ocean would have become a Soviet lake" [~33%].
  - Zombie company that "existed only to pay interest" [~77%].
  - "Innovation black hole" [~79%]; a "dead generation" [~95%].
- Worked examples:
  - Toyota $10,000 car must sell at $20,000 after Plaza [~47%].
  - Stock-backed loan: $100M stock becomes $500M, so borrow $400M for land [~58%].
  - Zombie loan: owes $100M, gets $5M more just to pay interest [~76%].
  - LCD: zombie sells at $410 on a $400 cost, so a new firm cannot sell at $500 [~81%].
- Twists and knots: "ran out of humans" opens [~4%], closes with the lost generation and births [~85-91%]; "How did they start stagnating?" [~10%] closes [~92%].
- Emotion and humour: 50-year-olds living on their parents' pensions [~85%].

**G. Language bank**
- "Ladies and gentlemen, Japan is facing" [~1%]
- "But you know what?" [~7%]
- "This is a story that dates back to 1949" [~24%]
- "So, Uncle Sam had no choice" [~33%]
- "think about this from the American perspective" [~42%]
- "As simple as that." [~46%]
- "And look at this." [~46%]
- "this is where the disaster started" [~51%]
- "all hell broke loose" [~62%]
- "30% I repeat, 30%" [~78%]
- "cursed Japan in three tragic ways" [~78%]
- "no price increase led to no profit increase" [~82%]
- "For a decade. For a decade." [~84%]
- "I just hope the politicians of India wake up" [~95%]

**H. What a copycat would miss**
Causal chains are spoken as chains ("no price increase led to no profit increase ..."), so the viewer can retell the mechanism; the hook number (ran out of humans) is paid off at the end by the lost generation.

**I. Loophole and fix**
Dollar comparisons over 30 years for a country whose currency moved about 2x. Rule: when a currency moved a lot, show the local-currency and real series next to the USD figure, and never say "the economy shrank" from a USD drop alone.

---

### 050. I investigated China's Secret Project and it is SHOCKING!! : Geopolitical Case study (1I-WIuY2yuI, date not in repo data, content implies late 2025 to early 2026: the US "again tried selling Nvidia chips" in 2025, 20:55, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Manhattan Project: 3 years, $2B; Oppenheimer; Japan's surrender | archival clips | documentary | NONE | US DOE Manhattan Project history | 1 |
| ~3% | "This is Manhattan Project 2"; DeepSeek "a wakeup call" | clips of US officials | founder/official statement | NONE | White House remarks Jan 2025; US-China Commission 2024 report (Manhattan-style AI project) (lead) | 1/2 |
| ~6% | Oct 2022 US export controls; Chinese stocks fell; $240B lost in value | news clips | news outlet | NONE | BIS rule of 7 Oct 2022 (Federal Register); Bloomberg market reports | 1/2 |
| ~18% | H100 has 80 billion transistors | none | company filing (implied) | NONE | Nvidia H100 datasheet | 1 |
| ~20% | 3 firms hold 70-75% of EDA: Synopsys, Cadence, Mentor Graphics, "all American" | none | none | NONE | company annual reports; ESD Alliance / TrendForce market data | 2 |
| ~21% | US locked EDA "behind cloud licenses", so China "couldn't use EDA at all" | none | law/treaty (implied) | NONE | BIS Aug 2022 rule on ECAD for GAAFET; 2025 EDA licence requirement (news) | 3 as stated |
| ~24% | ASML machine bus-sized, $200-350M, only one for 3 nm; virus 80-120 nm | none | company filing (implied) | NONE | ASML annual report (EUV and High-NA prices); CDC/WHO virus size | 1/2 |
| ~28% | US forced ASML via the California-made Cymer light source | none | none | NONE | Reuters reports on 2019-2023 Dutch export curbs; Cymer is an ASML subsidiary since 2013 | 2 |
| ~30% | Oct 2022 and 2023 performance thresholds | none | law/treaty (implied) | NONE | BIS rules Oct 2022 and Oct 2023 (ECCN 3A090) | 1 |
| ~37% | China dumps solar modules in India | none | govt statistic (implied) | NONE | DGTR anti-dumping findings on solar cells and modules | 1 if traced |
| ~40-49% | DeepSeek MoE: 256 experts, a router, only about 5% at work | none | academic paper (implied) | NONE | DeepSeek-V3 Technical Report, arXiv 2412.19437 (671B total, 37B active) | 1 |
| ~52% | multi-head latent attention invented because cables were banned | none | academic paper (implied) | NONE | DeepSeek-V2 paper (MLA, 2024) | 1 |
| ~59% | H100 700 W vs H20 400 W; 2,000 vs 300 "problems" a second | none | company filing (implied) | NONE | Nvidia H100 and H20 spec sheets (TDP, FP16) | 1 |
| ~63% | East Data West Computing project | map | govt statistic (implied) | NONE | NDRC announcement, Feb 2022 | 1 |
| ~64% | Hu Line: east 43% land, 94% people; densities 330 vs 16 | map | academic paper (implied) | NONE | Hu Huanyong (1935); China census | 1 |
| ~69% | Tencent mountain data centre: 5 tunnels, 50,000 servers, 300,000 planned | none | company filing (implied) | NONE | Tencent Gui'an data centre releases | 2 |
| ~73% | desert projects 450 GW; more than Germany and Brazil; India peak 250 GW | none | govt statistic (implied) | NONE | NDRC/NEA desert base plan (about 455 GW by 2030); Grid-India peak demand | 1 |
| ~75% | commercial underwater data centre | none | news outlet (implied) | NONE | Hainan underwater data centre, 2023 (Xinhua) | 2 |
| ~78% | 50% power discount for data centres using domestic chips | none | news outlet (implied) | NONE | Financial Times, Nov 2025 (lead) | 2 |
| ~80% | Huawei got over $1B in direct government grants in 2023, "recorded in their annual report" | "recorded in their annual report as government grants" | company filing | NAMED | Huawei Annual Report 2023, notes on government grants (huawei.com) | 1 |
| ~81% | $47B into the chip ecosystem | none | govt statistic (implied) | NONE | China IC Industry Investment Fund Phase III (May 2024, 344B yuan) | 1/2 |
| ~83% | US took years to give Intel $8.5B | none | govt statistic (implied) | NONE | US Commerce CHIPS award to Intel (Mar 2024 preliminary; Nov 2024 final $7.86B) | 1 |
| ~97% | China makes about 5x India's electricity; more than US, India and EU combined | none | think tank (implied) | NONE | Ember Global Electricity Review; IEA | 1/2 |

**B. Unsourced load-bearing numbers**
- "$240 billion in combined market value" lost [~7%]: the hook's "lethal attack".
- "450 gigawatt" as "more power than the peak demand" of India [~73%].
- "70 to 75%" EDA share [~20%] (and 90% in #051).
- "You only pay for the 5% who actually worked" [~49%].

**C. Research moves**
- Read (or read summaries of) technical papers: DeepSeek reports, Nvidia spec sheets.
- Read a company filing for one number (Huawei annual report).
- Government rules (BIS export controls) and plans (East Data West, desert bases).
- Maps (Hu Line) with densities; physical scenes (mountain tunnels, undersea servers).
- Spec-sheet maths (H100 vs H20 power).
- Framework: three gates; one analogy per gate or technique with a translation line.

**D. Research path reconstruction**
1. Hook: "US China AI Manhattan Project" (US-China Commission report, news).
2. "October 2022 chip export controls explained" (BIS, CSIS, news).
3. Gate 1: "EDA market share Synopsys Cadence" (company reports, market research).
4. Gate 2: "ASML EUV China ban Cymer" (Reuters, ASML annual report).
5. Gate 3: "Nvidia H100 H20 specs" (Nvidia datasheets).
6. DeepSeek: "DeepSeek mixture of experts explained", "multi-head latent attention" (papers, explainer blogs).
7. Energy: "East Data West Computing", "Hu Line" (Chinese government pages, Wikipedia).
8. Scenes: "Tencent mountain data center", "China underwater data center" (news).
9. Money: Huawei annual report; Big Fund III; Intel CHIPS award.
10. Lessons: Ember data on China vs India electricity.

**E. Suspect claims**
- (TOP) MLA was "invented" because the US "banned all the cables". MLA compresses the key-value cache (memory) inside a chip; DeepSeek's answer to the cut chip-to-chip bandwidth of the H800 was communication engineering (DualPipe, custom kernels). Error type: technical misattribution. Check: DeepSeek-V2 and V3 technical reports.
- (TOP) "this is where the Chinese started" East Data West Computing as a response to the chip bans: the project was announced in February 2022, before the October 2022 controls. Error type: effect before cause. Check: NDRC Feb 2022 notice.
- (TOP) "450 gigawatt": "a Chinese desert produces more power" than India's peak demand. 450 GW is planned capacity by about 2030; solar and wind output is a fraction of capacity. Error type: capacity vs output mix-up. Check: NEA plan; Grid-India peak demand data.
- "So the question is how did Biden stop them?" (ASML): Dutch licences for EUV sales to China were withheld from 2019 under US pressure (Trump era); Biden-era rules (2023) widened curbs to DUV. Error type: wrong actor and date. Check: Reuters Jan 2020; Dutch government 2023 rules.
- Mentor Graphics is grouped with the "American" EDA firms: Mentor has been Siemens (Germany) since 2017; and "the Chinese couldn't use EDA at all" ignores existing licences and Chinese EDA (Empyrean). Error type: outdated plus stretch. Check: Siemens EDA; BIS rules.
- "The American AI hospital": every doctor sees every patient (dense model). GPT-4 is widely reported to be an MoE model too, and DeepSeek activates 8 routed experts plus 1 shared per token, not one doctor. Error type: leaky analogy stated as fact. Check: DeepSeek-V3 report.
- 3 nm is "40 times smaller than a single corona virus": "3 nm" is a node name, not a physical feature size. Error type: mixed definitions.
- "The money went only to loss-making companies": no source. Error type: stretch.
- "More power than Germany and Brazil combined": capacity or generation not stated. Error type: missing unit.

**F. Story bank**
- Real incidents and scenes: Manhattan Project archive [~0%]: hook analogy; Oct 2022 "lethal attack" revealed as export controls [~6%]: twist; DeepSeek launch [~40%]; Tencent's tunnels in a mountain [~69%]; servers sunk in the sea [~75%]; China refusing Nvidia chips in 2025 [~91%]: payoff.
- Analogies and metaphors:
  - Three gates: brain (EDA), hand (ASML), hardware (Nvidia) [~17-30%].
  - MoE as a hospital with 256 doctors and a receptionist router; "Ganesh needs a band-aid" [~42-49%]. Translation line given: doctors = parameters, receptionist = router.
  - Compression as shrinking a sofa into an IKEA box to fit a narrowed door [~51-57%]. Leaky (see E).
  - H100 as a truck, H20 as scooters [~58%].
  - Sanctions as "a vaccine" [~90%]; the US "was putting China in a cage" [~92%].
- Worked examples: 2,000 problems a second: one H100 at 700 W vs seven H20 at 400 W = 2,800 W, so 4x the power [~59-61%]; Hu Line densities [~64-67%].
- Twists and knots: "how is that possible?" without a missile [~7%] closes [~17-30%]; "what was this mistake that America made?" [~32%] closes [~34%]; how could China run inefficient chips? [~61%] closes with energy [~73-77%].
- Emotion and humour: the ASML dialogue, "Uncle Sam you cannot control me ... listen brother" [~26%]; "Are they crazy?" [~70%].

**G. Language bank**
- "But right now, as we speak" [~3%]
- "with no hype, no noise, and no explosions" [~3%]
- "you must pass through three gates" [~17%]
- "Now look at this." [~20%]
- "That is how US blocked gate one." [~22%]
- "listen brother" [~26%]
- "On paper, the strategy was absolutely perfect." [~31%]
- "Washington made one very, very big mistake." [~32%]
- "Sounds technical, right? But don't worry at all." [~41%]
- "even a 10standard student can understand" [~41%]
- "In simple words" [~49%]
- "Now I know again this is technical" [~52%]
- "That is how crazy this project is." [~74%]
- "they acted like a vaccine" [~90%]
- "I will leave you with that thought." [~98%]

**H. What a copycat would miss**
Each technical gate gets an everyday object and an explicit "X here is Y" translation line, so a non-engineer can follow chip geopolitics; the energy maps turn a policy into a physical place.

**I. Loophole and fix**
The analogies run ahead of the facts (MLA, the order of East Data West). Rule: for every technical claim, read the primary technical paper or government notice and check the date order before writing any "because of X, they did Y" line.

---
### 051. Budget 2026: 7 Business Goldmines of India's Next Growth Story (vPvo8ByqWHM, date not in repo data, content implies Feb 2026, right after the 1 Feb budget, 14:55, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | a "Yuva Shakti-driven budget" | FM budget speech clip | budget/scheme document | NAMED (budget speech) | Union Budget 2026-27 speech (indiabudget.gov.in) | 1 |
| ~4% | India makes 20% of global generics but has 3-3.5% of pharma value | none | govt statistic (implied) | NONE | Department of Pharmaceuticals annual report; IBEF; Pharmexcil | 2 |
| ~5% | 20% of the world's chip designers | none | govt statistic (implied) | NONE | MeitY / India Semiconductor Mission statements | 2 |
| ~6% | ₹12.2 lakh cr infrastructure spend | none | budget/scheme document (implied) | NONE | Budget at a Glance 2026-27 (capital expenditure) | 1 |
| ~9% | seven frontier sectors, outlay over ₹1 lakh cr | narration over FM clips | budget/scheme document | NAMED | Budget speech 2026-27 | 1 |
| ~13% | 55 million Indians fall into poverty each year from medical bills (sponsor read) | none | academic paper (implied) | NONE | Selvaraj, Farooqui and Karan (2018), BMJ Global Health (2011-12 data) | 1 (old data) |
| ~15% | "most Indians are one hospitalization away from bankruptcy" | Nithin Kamath | social media post | NAMED | Nithin Kamath posts on X | 3 |
| ~25% | BioPharma Shakti ₹10,000 cr over 5 years; 1,000 trial sites; 10 institutes | FM clip | budget/scheme document | NAMED | Budget speech 2026-27 | 1 |
| ~31% | paracetamol strip ₹10-30; maker earns ₹1-9 | none | none | NONE | NPPA price lists (lead) | 3 |
| ~36% | paracetamol API $3-6 per kg; insulin costs about $10, sells for $300 | none | academic paper (implied) | NONE | Gotham et al. (2018), BMJ Global Health (cost of insulin production); US list prices | 2/3 |
| ~39% | Lilly, Novo, Sanofi hold over 90% of insulin by value | none | multilateral (implied) | NONE | WHO insulin market report (2021) | 1 |
| ~47% | four-stage chip value chain | "Look at this." | consultancy/broker report (implied) | NONE | BCG and SIA, "Strengthening the Global Semiconductor Supply Chain" (2021) | 2 |
| ~50% | 90% of EDA software from three US firms: Synopsys, Cadence, Siemens | none | none | NONE | as in #050 | 3 as stated |
| ~51% | TSMC makes over 90% of the most advanced chips | none | consultancy/broker report (implied) | NONE | BCG and SIA (2021) | 2 |
| ~53% | China: 90% of gallium, 60% of germanium, 80% of silicon | none | govt statistic (implied) | NONE | USGS Mineral Commodity Summaries | 1 |
| ~56% | India has 20% of chip design engineers | none | govt statistic (implied) | NONE | ISM / MeitY | 2 |
| ~64% | rare earths are "a group of 70 minerals" | none | none | NONE | IUPAC: 17 elements | 3 (likely caption error) |
| ~65% | China mines 60% and processes about 90% of rare earths | none | multilateral (implied) | NONE | IEA Global Critical Minerals Outlook; USGS | 1 |
| ~67% | India has the 5th largest rare earth reserves | none | govt statistic (implied) | NONE | USGS MCS rare earths table | 1 |
| ~68% | rare earth corridors in Odisha, Kerala, AP, Tamil Nadu; customs exemption | FM clip | budget/scheme document | NAMED | Budget speech 2026-27 | 1 |
| ~74% | ₹600 cr for three chemical parks by challenge route | FM clip | budget/scheme document | NAMED | Budget speech 2026-27 | 1 |
| ~80% | China makes over 85% of shipping containers; ₹10,000 cr container scheme | none, plus budget | budget/scheme document | NAMED (scheme) / NONE (85%) | Budget speech; Drewry container equipment reports | 1/2 |
| ~84% | electronics components outlay ₹40,000 cr; assembly captures 10%, components 40% | budget plus none | budget/scheme document | NAMED / NONE | Budget speech; ICEA reports (lead) | 1/3 |

**B. Unsourced load-bearing numbers**
- Hook paradoxes: "20% ... generic medicines" vs "3 to 3.5%" of value [~4%]; "20% of the world's chip designers" [~5%].
- "Insulin costs around $10 ... sells for $300" [~36%].
- "10% value" vs "40%" [~85%].

**C. Research moves**
- Read the budget speech and annexes; used FM clips as the opener for each sector.
- Built a global choke-point stat for each sector (USGS, BCG/SIA, WHO, implied).
- Listed listed companies per sector ("keep a close eye on giants like").
- Same five-step micro template, repeated seven times.
- Ended with execution scepticism ("wait and watch").

**D. Research path reconstruction**
1. Read the Budget 2026-27 speech; list the seven frontier schemes and outlays.
2. For each sector, search "India share global generics value", "India chip design engineers share" (IBEF, MeitY).
3. Concept explainer: "generic vs biologic drug explained" (pharma explainers).
4. Choke points: "insulin market share Lilly Novo Sanofi" (WHO), "TSMC share advanced chips" (BCG/SIA), "China gallium germanium share" (USGS), "rare earth processing share" (IEA).
5. India reserve rank: USGS rare earths table.
6. Containers: "China share of container manufacturing" (Drewry, news).
7. Company lists: brokerage sector notes (Biocon, Dr Reddy's, Tata Elxsi, L&T, NMDC, Dixon, Kaynes, Amber).
8. Close: execution risks (news commentary).

**E. Suspect claims**
- (TOP) "90% of the software" is held by "only three US companies", one being Siemens. Siemens is German, and #050 gave 70-75%. Error type: wrong nationality plus cross-video drift. Check: company annual reports; ESD Alliance market data.
- (TOP) Insulin "costs around $10" to make "but it sells for $300." $300 was the old US list price; US list prices were cut about 70% in 2023 with a $35 cap for many patients, and Indian prices are far lower. Error type: outdated, US-only figure presented as global. Check: 2023 Lilly/Novo/Sanofi price cuts; NPPA ceiling prices.
- (TOP) "Every year over 55 million Indians slip into poverty" (sponsor read, also in #056). The estimate uses 2011-12 consumption data; newer studies differ. Error type: outdated stat said as "every year". Check: Selvaraj et al. (2018) and later NSS-based studies.
- "Rare earth minerals are a group of 70 minerals": there are 17 rare earth elements. Possible caption error ("17").
- "20% of all global generic medicines" vs "3% of the world's pharma trade value" vs "3 to 3.5% share of the global pharma value": market value and trade value mixed. Error type: mixed definitions.
- India will make "high value products like the 3 nanometer chips": India's approved fabs are 28 nm and above. Error type: stretch.
- "the demand for the rupee skyrockets" as exports grow and "a stronger rupee means lower inflation" as "basic economics". Error type: simplified macro as fact.
- "China produces over 85% of the world's shipping containers": most estimates are about 95%. Error type: unsourced number.

**F. Story bank**
- Real incidents and scenes: FM budget clips open each sector [~0-84%]; India's three paradoxes [~4-6%]: hook.
- Analogies and metaphors:
  - "India is the world's pharmacy", "best at copying" [~28%].
  - Generics as "chemical A, add chemical B" vs biologics with "living systems ... as factories" [~27-37%].
  - The government as "the godfather" [~86%].
  - "The silicon choke point" [~45%].
- Worked examples: paracetamol strip economics [~31%]; insulin cost vs price [~36%].
- Twists and knots: "Where are the biggest investment and business opportunities?" [~10%] closes sector by sector; "whether the godfather can actually deliver" [~93%] is left open ("wait and watch").
- Emotion and humour: "as always, are rooting for India to win" [~97%].

**G. Language bank**
- "Ladies and gentlemen, the budget of 2026" [~1%]
- "India has been stuck in a dangerous problem." [~4%]
- "But now India is about to break out" [~6%]
- "Paracetamol is a classic example." [~29%]
- "But you know what the problem is?" [~32%]
- "So keep a close eye on giants like" [~44%]
- "If this is clear, let's look at" [~45%]
- "Look at this." [~47%]
- "become a part of their value chain" [~60%]
- "In simple words" [~64%]
- "But you know what the fun fact is?" [~67%]
- "We don't know it yet." [~75%]
- "where the high IQ dreams usually go to die" [~94%]
- "all we can do is wait and watch" [~96%]

**H. What a copycat would miss**
The same five-step micro template (FM clip, simple concept, global choke point, outlay, companies to watch) repeats for every sector, so a listicle has a rhythm; the honest "We don't know it yet" builds trust.

**I. Loophole and fix**
Market-share stats drift between videos (EDA 70-75% vs 90%) and dated health stats are recycled in sponsor reads. Rule: keep one shared, dated fact table across videos; any reused number is re-checked and carries its year.

---

### 052. Will IRAN's Regime Change Happen? | Economic Case Study (xCemMgYKjSc, date not in repo data, content implies Jan 2026: protests after the 28 Dec 2025 bazaar strike, 17:11, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | "The world is watching Tehran and Washington very closely" | BBC clip | news outlet | NAMED (BBC) | BBC News | 2 |
| ~1% | 12,000 died in the crackdown | none | none | NONE | human-rights tallies (lead: HRANA, Amnesty, UN OHCHR), Jan 2026 | 3 |
| ~1% | rial at 1 million to the dollar | none | none | NONE | market-rate trackers (bonbast.com); Central Bank of Iran | 2 (tracker) |
| ~2% | 50% of Iranians in poverty | none | none | NONE | Statistical Centre of Iran; Majlis Research Center (lead) | 3 |
| ~3% | "Dozens of people have been killed", thousands arrested in two weeks | news clip | news outlet | NONE | wires | 2 |
| ~6% | 1970s Iran lent billions to the UK and France | none | none | NONE | 1974 Iran-UK loan; Eurodif loan to France (news archives) | 2 |
| ~8% | third largest oil reserve | none | industry body (implied) | NONE | OPEC ASB; EI Statistical Review | 1 |
| ~25% | students took 66 Americans hostage for 444 days | none | none | NONE | US State Dept Office of the Historian | 1 |
| ~29% | Khomeini's decree moved confiscated assets into tax-free bonyads answering to the supreme leader | none | book (implied) | NONE | Suzanne Maloney, Iran's Political Economy since the Revolution (2015); academic work on bonyads | 2 |
| ~31% | Hilton to Parsian Esteghlal; Hyatt to Parsian Azadi; Pepsi plant to Zamzam; Pahlavi Foundation taken | none | none | NONE | Parsian Hotels (Bonyad Mostazafan) history; Zamzam company history | 2 |
| ~36% | 25% corporate tax in Iran, same as India | none | law/treaty (implied) | NONE | Iran Direct Taxes Act; India Income Tax Act | 1 |
| ~40% | three-tier rates: 42,000 / 154,000 / 162,000 rial per dollar | "Look at this." | central bank (implied) | NONE | Central Bank of Iran official and NIMA rates; market trackers | 2 |
| ~48% | a tea company got $3.37B at the cheap rate, sold $1.4B at the market rate | "apparently" | audit (implied) | VAGUE | Iran General Inspection Organization report on Debsh Tea (2023), via Iran International and Reuters | 2 |
| ~53% | bonyads are 20-40% of the economy | none | none | NONE | estimates in Maloney; think-tank work (lead) | 3 (estimate) |
| ~57% | 70 rial (1979), 40,000 (2018), 1.45M (2025-26) per dollar; 20,000x; $1M becomes $50 | "Look at this guys." | own calculation | NONE | CBI history; market trackers | 2 |
| ~64% | inflation "shot up by 42%" | none | govt statistic (implied) | NONE | Statistical Centre of Iran CPI | 2 |
| ~68% | payment flow via US correspondent banks | "Look at this diagram." | none | NONE | SWIFT/OFAC explainers | 2 |
| ~72% | ghost fleet: AIS off, Panama and Cook Islands flags, ship-to-ship transfers off Malaysia, relabelled oil, Shandong teapots pay in yuan | diagram | news outlet (implied) | NONE | Reuters investigations; Kpler/Vortexa tracking; UANI tanker tracker; OFAC designations | 2 |
| ~76% | this trade funds 50-60% of the budget | none | none | NONE | Iran budget law; IMF Article IV | 3 |
| ~80% | China curbs teapots; Russia undercuts; US sanctions teapots | none | news outlet (implied) | NONE | OFAC 2025 designations of Shandong refiners; Reuters | 2 |
| ~85% | 28 Dec 2025 Tehran Grand Bazaar strike; bazaar funded 1979 | none | news outlet (implied) | NONE | wires Dec 2025; Ervand Abrahamian, A History of Modern Iran | 2 |

**B. Unsourced load-bearing numbers**
- Hook: "12,000 people have died" [~1%], "50% of the population is living in poverty" [~2%].
- "20 to 40% of the entire Iranian economy" [~53%]: the thesis' size claim.
- "$3.37 billion" tea case [~48%] ("apparently").
- "50 to 60% of Iran's government budget" [~76%].

**C. Research moves**
- Found one institutional villain (bonyads) and traced it through named assets (hotels, Pepsi plant, Pahlavi Foundation).
- Currency maths: devaluation factor and your $1M becoming $50.
- Worked examples (shoe factory, tea arbitrage, no-bid bridge).
- Payment-flow and ghost-fleet diagrams from investigative reporting.
- Political trigger from news (the bazaar strike) as the climax.

**D. Research path reconstruction**
1. Hook: "Iran protests 2026 death toll rial dollar" (wires, trackers).
2. Then vs now: "Tehran 1970s Paris of the Middle East" (archival footage).
3. 1979: revolution and hostages (State Dept history).
4. Mechanism: "bonyads explained" (Maloney, think tanks, Wikipedia).
5. Examples: "Parsian Esteghlal former Hilton", "Zamzam Cola Pepsi plant" (Wikipedia, company pages).
6. Currency: "Iran multiple exchange rates 42000" (CBI, news).
7. Scandal: "Debsh Tea $3.37 billion" (Iran International, Reuters).
8. Rial history: 1979, 2018, today (trackers).
9. Oil: "Iran ghost fleet ship to ship Malaysia", "teapot refineries" (Reuters, Kpler).
10. Trigger: "Tehran Grand Bazaar strike December 2025" (wires).

**E. Suspect claims**
- (TOP) "12,000 people have died in the crackdown" in the narration, while the news clip says "dozens of people have been killed". Error type: internal contradiction, no source for the hook number. Check: HRANA, Amnesty and UN OHCHR tallies at the publish date.
- (TOP) A tea company "apparently got $3.37 billion from channel 1" used to show bonyads exploiting the rates. The known case (Debsh Tea, 2023) is a private group, not a bonyad. Error type: example from the wrong category. Check: GIO report coverage (Iran International, Tehran Times).
- (TOP) The bank pays "6 trillion" rial at "1 is to 6 lakh": $1M x 600,000 = 600 billion rial. Error type: 10x arithmetic error (possible caption error). Check: arithmetic.
- "Took 66 Americans hostage for 444 days": 66 were seized; 52 were held 444 days (#047 says 52). Error type: mixed numbers.
- "Overnight Iranian oil was nationalized" in 1979: oil was nationalised in 1951; 1979 ended the consortium deal. Error type: wrong date framing.
- Tier rates 154,000 and 162,000: look like an older period (about 2020), while the market rate was 500,000+ by 2023 and about 1M+ by 2025. Error type: mixed periods. Check: CBI/NIMA history.
- Bonyads at "20 to 40% of the entire Iranian economy": wide estimate, unsourced; tag as estimate.
- The oil trade "funds roughly 50 to 60%" of the budget: oil's budget share is usually put near a third. Check: IMF Article IV; Iran budget law.
- "Inflation shot up by 42%": unclear if it means to 42% or by 42 points. Error type: unit ambiguity.
- The title asks "Will IRAN's Regime Change Happen?" but no evidence-based answer is given. Error type: unkept title promise.

**F. Story bank**
- Real incidents and scenes: Tehran as the "Paris of Middle East", streets of Cadillacs [~5%]: then vs now; Hilton to Esteghlal, Pepsi to Zamzam [~31-33%]: concrete proof; ghost-fleet transfers off Malaysia [~72%]; Grand Bazaar strike, 28 Dec 2025 [~85%]: climax; the bazaar once paid for the 1979 leaflets [~87%]: irony.
- Analogies and metaphors: bonyads as "tax-free conglomerates that answered only to the supreme leader" [~29%]; the triplet "America is choking them with policy", Russia "squeezing", China "killing" [~82%].
- Worked examples:
  - Shoe factory: private pays land, machines, 25% tax; bonyad pays nothing [~36%].
  - Tea arbitrage: $1M bought at 42,000, sold at 150,000 [~44%].
  - No-bid bridge: $100M job paid $200M [~51%].
  - "$1 million worth of real in 1979" becomes "$50" [~58%].
  - Malaysian payment flow [~68%].
- Twists and knots: "How is Iran so so poor?" [~8%] closes [~64%]; "Why couldn't the government simply sell oil?" [~67%] closes [~83%]; "Why is Iran burning today?" [~8%] closes [~92%] (three groups merge).
- Emotion and humour: "Dead bodies are lying on the streets" [~2%].

**G. Language bank**
- "Ladies and gentlemen, Iran is burning." [~0%]
- "But you know why this is shocking?" [~4%]
- "This is a story that dates back to 1979." [~21%]
- "Now look at what they did." [~30%]
- "these bunyads committed three economic sins" [~34%]
- "That's exactly how it happens in India also." [~36%]
- "Let's take an example." [~44%]
- "So do you realize without trading anything" [~46%]
- "Now you tell me guys" [~51%]
- "If this is very clear to you" [~56%]
- "But this begs another important question." [~66%]
- "Look at this diagram." [~67%]
- "And this is where the disaster started." [~84%]
- "crony capitalism is the worst thing" [~95%]

**H. What a copycat would miss**
One institution is made the villain-mechanism and traced through things viewers know (Hilton, Pepsi, tea), so why Iran is poor gets one memorable answer.

**I. Loophole and fix**
Examples are chosen to fit the thesis even when they belong to another category, and the hook's death toll has no source. Rule: every example used to prove a mechanism must be shown to belong to it (check ownership), and every death toll names the counting body and date.

---

### 053. Greenland's Secret SUPERPOWER | Geopolitical Case Study (FdjnOdLDAbg, date not in repo data, content implies Jan 2026: Trump's "easy way" and "hard way" remarks, 13:13, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Trump: take Greenland "the easy way" or "the hard way" | clips | founder/official statement | NAMED (Trump, clip) | White House remarks, Jan 2026 (lead) | 1 |
| ~9% | NATO has 32 members; Article 5: an attack on one is an attack on all | archival clip plus narration | law/treaty | NAMED (Article 5) | North Atlantic Treaty text (nato.int) | 1 |
| ~14% | GDP $3.3B; 57,000 people; economy relies on fish and Danish aid | clip plus narration | multilateral (implied) | NONE | World Bank WDI; Statistics Greenland | 1 |
| ~40% | Egypt kept the Suez Canal shut for eight years | archival Suez clip | documentary | NONE | 1967-75 closure (Suez Canal Authority history) | 1 |
| ~46% | London-Tokyo: Panama 23,000 km, Suez 21,000, Northwest Passage 16,000; saves 7,000 km and two weeks | none | none | NONE | Arctic Council PAME; sea-distance calculators (lead) | 2/3 |
| ~54% | Greenland 2,700-3,000 km from New York, 4,650 km from Moscow; 15-20 min extra warning | none | none | NONE | Pituffik Space Base fact sheet (US Space Force); great-circle calculators | 2 |
| ~63% | USGS: the Arctic holds 13% of undiscovered oil, 30% of gas | "The US Geological Survey estimates" | govt statistic | NAMED (USGS) | USGS Circum-Arctic Resource Appraisal (2008), Fact Sheet 2008-3049 | 1 |
| ~63% | Greenland has 31B barrels of oil, equal to US proven reserves | follows the USGS line | govt statistic (implied) | NONE | USGS East Greenland Rift Basins assessment (2007): about 31 billion barrels of oil equivalent; EIA US proved reserves | 1 if checked |
| ~68% | Kvanefjeld ("quaint field") holds 6.6Mt of rare earth oxides | "Experts estimate" | company filing (implied) | VAGUE | Energy Transition Minerals (ex-Greenland Minerals) JORC resource statement | 1/2 |
| ~70% | 85Mt zinc and lead; 1-2Bt iron ore; 593M lb uranium; rubies and sapphires | none | company filing (implied) | NONE | GEUS (Geological Survey of Denmark and Greenland); company resource reports | 2 |
| ~72% | "according to the 2025 database", 3,000 sites | "the 2025 database" | govt statistic (implied) | VAGUE | GEUS / Greenland mineral occurrence database (lead) | 2 |
| ~73% | $4.4 trillion of mineral wealth | none | none | NONE | none found (lead: a news in-situ valuation) | 3 |
| ~78% | the Arctic warms 4x faster than the planet | "Look at the data." | academic paper (implied) | NONE | Rantanen et al. (2022), Communications Earth & Environment | 1 |
| ~78% | 30M tons of ice lost per hour; 234B tons a year = Empire State Building 6,324 times | none | academic paper (implied) | NONE | Greene et al. (2024), Nature (glacier retreat); NASA/PROMICE mass balance | 1 |
| ~85% | 2009 Self-Government Act; Greenland runs police, courts, resources | none | law/treaty | NONE | Act on Greenland Self-Government (2009), Danish PM's office | 1 |
| ~87% | Denmark sends about $600M a year, about half the budget | none | govt statistic (implied) | NONE | Danish Finance Act block grant; Greenland budget | 1 |

**B. Unsourced load-bearing numbers**
- "$4.4 trillion of wealth" [~73%]: the payoff of the "treasure chest" section.
- "31 billion barrels of oil" equal to US reserves [~63%].
- "Saving of 7,000 km" and "two full weeks" [~47%].
- "6,324 times" the Empire State Building [~79%].

**C. Research moves**
- Map reframing: the globe viewed from the North Pole.
- Distance maths for shipping routes and missile warning time.
- Government geological surveys (USGS named; GEUS and company resources implied).
- Climate science numbers turned into a business lens.
- Scenario analysis (ideal vs non-ideal outcomes) instead of lessons.

**D. Research path reconstruction**
1. Hook clips: Trump on Greenland (news).
2. Legal stakes: "NATO Article 5 text", "NATO members 2025" (nato.int).
3. Basics: "Greenland GDP population" (World Bank, Statistics Greenland).
4. Trade route: "Northwest Passage distance London Tokyo" (Arctic shipping sites).
5. Defence: "Pituffik Space Base early warning" (US Space Force).
6. Oil: "USGS Arctic undiscovered oil 13%", "USGS East Greenland 31 billion" (USGS fact sheets).
7. Minerals: "Kvanefjeld resource", "Greenland minerals database" (company, GEUS).
8. Value: "Greenland mineral wealth trillion" (news pieces).
9. Ice: "Greenland ice loss per hour study" (Nature 2024 coverage).
10. Politics: "Greenland Self-Government Act", "Denmark block grant" (Danish government).

**E. Suspect claims**
- (TOP) Greenland "sheds 234 billion tons of ice" a year, enough to fill the Empire State Building "6,324 times". The building is about 37 million cubic feet (about 1 million cubic metres), so 234 billion tonnes would fill it over 200,000 times; 6,324 implies reading 37 million cubic feet as tonnes. Error type: unit error. Check: Empire State Building volume (esbnyc.com) and ice density.
- (TOP) Greenland has "31 billion barrels of oil", said to equal "US entire volume of proven crude oil reserves". The USGS figure (about 31 billion) is barrels of oil equivalent (oil, gas and liquids), undiscovered and only technically recoverable, not proven; oil alone is far less. Error type: mixed definitions. Check: USGS Fact Sheet 2007-3077; EIA US proved reserves.
- (TOP) If the US takes Greenland, "technically by law" Turkey, Germany and others "will have to go to war against America". Article 5 lets each member take "such action as it deems necessary"; it does not compel war, and a member attacking another member is untested. Error type: legal stretch. Check: North Atlantic Treaty, Article 5.
- Greenland's "$4.4 trillion of wealth" is "higher than the entire GDP of India, Japan", the UK and France: in-ground value is not wealth, and the line sounds like the four GDPs combined (about $15T) when it is only above each. Error type: in-situ value fallacy plus ambiguous comparison.
- "That is a saving of 7,000 km": that compares to Panama, not to the shorter Suez route (5,000 km); and the Northwest Passage runs through waters Canada claims, so Greenland as "the gatekeeper" is overstated. Error type: cherry-picked comparison plus omission.
- "Greenland controls their police, courts, and natural resources": policing and justice are still Danish (they can be transferred but have not been). Error type: wrong fact. Check: Self-Government Act schedule.
- "30 million tons of ice per hour" vs "234 billion tons" a year: 30M x 8,760 hours = about 263B. Error type: internal inconsistency (two studies mixed).
- Omission: Greenland banned uranium mining in 2021, which blocks Kvanefjeld. Error type: key omission.
- "World War II" [~19%, ~83%] and "Swiss Canal" [~37%]: caption errors for World War III and Suez.

**F. Story bank**
- Real incidents and scenes: Trump clips [~0%]: hook; Article 5 archival clip [~10%]; Nasser nationalises Suez; canal shut eight years [~40%].
- Analogies and metaphors:
  - Globe from the North Pole: "controls the front door of the western world" [~35%].
  - "Own the toll booth" of future global trade [~52%].
  - "A geological treasure chest" [~59%]; "the next Saudi Arabia" [~65%].
  - Empire State Building as the scale for ice loss [~79%] (wrong maths, see E).
- Worked examples: route distances [~46%]; Trump's subsidy swap, $600M from Denmark replaced by $1B a year [~90%].
- Twists and knots: "What is hidden in that snow?" [~17%] closes [~59-73%]; "Why isn't the island as rich as Saudi Arabia?" [~73%] closes "Access" [~74%]; Can a world war begin? [~18%] closes with ideal and non-ideal scenarios [~90-94%].
- Emotion and humour: "pray to God that the war never happens" [~96%].

**G. Language bank**
- "world is at the brink of a great war" [~3%]
- "the reason why this is a big big deal" [~8%]
- "Look at this map." [~33%]
- "So in simple terms" [~35%]
- "Let me explain." [~47%]
- "So do you see the bigger picture?" [~51%]
- "will own the toll booth" [~52%]
- "And if you think that's enough" [~65%]
- "there's actually another layer to it" [~65%]
- "But here's the obvious question." [~73%]
- "Well, the answer is pretty simple. Access." [~74%]
- "No, no, no. It's not that simple." [~84%]
- "But this is an ideal situation." [~94%]

**H. What a copycat would miss**
The map is re-centred on the North Pole before any number appears, so the viewer "sees" why a frozen island matters; the ending is a scenario tree, not a lesson list.

**I. Loophole and fix**
Resource and scale numbers mix units (oil equivalent vs barrels, in-ground vs value, cubic feet vs tonnes). Rule: every resource figure states its USGS category (undiscovered, technically recoverable, proven) and unit; every scale comparison is recomputed from the reference object's published size.

---

### 054. Venezuela's ECONOMIC crisis Explained in Simple words : Geopolitical case study (jDG7QEj24JQ, date not in repo data, content implies early Jan 2026: Maduro captured, "Happy New Year", 14:03, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | US military operation in Caracas; Maduro captured and flown out | clips (Trump, news) | founder/official statement | NAMED (Trump, clip) | White House remarks Jan 2026; wires (lead) | 1/2 |
| ~8% | 90% of America's drug supply comes from Mexico | none | none | NONE | DEA National Drug Threat Assessment | 3 as stated |
| ~11% | Venezuelans flew to Miami to shop; "swinging city" Caracas | archival travel clip | documentary | NONE | 1970s coverage of the "ta barato, dame dos" era | 2 |
| ~14% | reserves: Venezuela 303B, Saudi 267B, Iran 209B, Canada 163B barrels | "look at this" | industry body (implied) | NONE | OPEC Annual Statistical Bulletin; EI Statistical Review | 1 |
| ~35% | 1922 well pumped 100,000 barrels a day | none | none | NONE | Barroso II blowout, La Rosa field (PDVSA history) | 2 |
| ~37% | 50/50 profit split | none | law/treaty | NONE | Venezuela's 1943 Hydrocarbons Law and 1948 fifty-fifty rule | 1 |
| ~38% | fourth richest country by the 1950s | none | academic paper (implied) | NONE | Maddison Project Database | 1 |
| ~42% | tankers: Saudi to US 30 days, Venezuela 5-7 days | "look at this map" | none | NONE | sea-distance calculators | 2 |
| ~50% | 2007: give PDVSA 60% or leave | archival clips | law/treaty | NONE | Decree-Law 5,200 (Feb 2007) | 1 |
| ~51% | Morarji Desai government told Coca-Cola and IBM to leave in 1977 | none | none | NONE | FERA 1973 enforcement; Lok Sabha debates 1977 | 1/2 |
| ~58% | ExxonMobil to be paid $1B compensation | news clip | news outlet | NONE | ICSID award (2014) and its annulment (2017) | 1 |
| ~60% | oil $10 to $30; export revenue $14B (1999) to $34B (2004) | none | industry body (implied) | NONE | OPEC ASB, Venezuela petroleum export revenues | 1 |
| ~65% | state shops sold 50-70% below market | none | none | NONE | studies of the Mercal programme (lead) | 3 |
| ~66% | Chávez fired 18,000 PDVSA experts | none | none | NONE | 2002-03 strike dismissals (news archives) | 2 |
| ~72% | shale boom made the US the top producer | news clip | news outlet | NONE | EIA production data | 1 |
| ~77% | 70% of US oil intake is heavy crude, from Canada and Venezuela | news clip | news outlet | NONE | EIA crude imports by API gravity | 2 |
| ~79% | Arco Minero: 7,000 tons of gold, $100B of coltan, 3B carats of diamonds | none | govt statistic (implied) | NONE | Venezuelan government 2016 Arco Minero decree and promotions | 3 (official claim) |
| ~82% | China lent $60B | none | think tank (implied) | NONE | Inter-American Dialogue / Boston University China-Latin America Finance Database | 1/2 |

**B. Unsourced load-bearing numbers**
- "90% of America's drug supply comes from Mexico" [~8%]: one leg of the hypocrisy test.
- "$7,000 tons of gold", "$100 billion worth of colon", "3 billion carats" [~79-80%]: a reason the US "still cares".
- "$14 billion" to "$34 billion" [~61-62%].

**C. Research moves**
- Hypocrisy test as a bookend (asked at the start, answered at the end).
- Reserves comparison chart; map and shipping-time logic.
- Archival clips (Exxon exit, Chávez "donkey" clip).
- India analogy (Morarji Desai, Coca-Cola and IBM, 1977).
- Lightest named sourcing in the batch: no source is named on air.

**D. Research path reconstruction**
1. Breaking: "US captures Maduro" (wires, White House clip).
2. Hypocrisy facts: "US Saudi arms", "Trump Kim friendship", "drugs from Mexico percentage" (news, DEA).
3. Reserves chart (OPEC ASB).
4. History: "Venezuela oil discovery 1922", "fifty fifty Venezuela" (Wikipedia, PDVSA history).
5. Wealth: "Venezuela fourth richest 1950s" (Maddison-based articles).
6. Chávez: "2007 nationalisation Exxon" (news archives).
7. Boom data: "Venezuela oil revenue 1999 2004" (OPEC ASB).
8. Mistakes: "PDVSA 18,000 fired", "Mercal" (news, studies).
9. Today's interest: "US refineries heavy crude Venezuela", "Arco Minero gold coltan", "China loans Venezuela" (EIA, government claims, IAD database).

**E. Suspect claims**
- (TOP) Order of events: the 2007 takeover is told, then "After this incident in 1999", oil prices rose and revenue went from "$14 billion" to "$34 billion". The oil windfall (1999-2004) came before the 2007 takeover. Error type: chronology reversed. Check: OPEC ASB revenue series; Decree-Law 5,200 date.
- (TOP) Arco Minero holds "7,000 tons of gold", "$100 billion worth of colon" and "3 billion carats": Venezuelan government promotional claims, not audited reserves. Error type: official claim as fact. Check: USGS Minerals Yearbook (Venezuela); 2016 Arco Minero decree.
- (TOP) US refineries need "heavy crude oil that only Venezuela has": Canada is the biggest heavy crude supplier to the US, and the video's own clip says "Canada and Venezuela". Error type: wrong fact, self-contradiction. Check: EIA imports by country and API gravity.
- "90% of America's drug supply comes from Mexico": the DEA says Mexican cartels dominate fentanyl and meth; "90%" is an old heroin-era figure. Error type: stretched number. Check: DEA NDTA 2025.
- "In 2010" the US "became the world's largest oil producer": the US became the top crude producer around 2018 (top liquids producer about 2014). Error type: wrong date.
- "At that time" Venezuela "created a 50/50 profit sharing model" (after 1922): the 50/50 rule came in 1943-48. Error type: timeline compression.
- Chávez "fired 18,000 professional experts overnight" over "the oil money for freebies": the 2002-03 strike aimed to force Chávez out. Error type: stretched motive.
- "Mexico makes a billion dollars for American businesses": US-Mexico trade is about $800B+ a year. Error type: wrong unit.
- India "remained a poor country for the next 20 years" because MNCs left in 1977. Error type: single cause for a complex outcome.
- Omission: most of Venezuela's "largest reserves" are extra-heavy Orinoco oil, costly to produce. Error type: key omission.

**F. Story bank**
- Real incidents and scenes: Maduro captured, "Good night. Happy New Year." [~1%]: hook; Miami weekend shopping [~11%]; the 1922 gusher [~35%]; "You are a donkey, Mr. Bush" clip [~45%]; ExxonMobil's exit [~57%]; refineries catching fire [~69%].
- Analogies and metaphors: Chávez as "a Robin Hood" [~43%] (the archetype recurs from #045); "America's backyard" [~83%]; "never ever mess with Uncle Sam" [~96%].
- Worked examples: no numeric toy example; tanker days, 30 vs 5-7 [~42%].
- Twists and knots: the three-part hypocrisy test (Saudi, Kim, Mexico) opens [~7%] and is answered with the same three [~89%] (dollar oil, nukes, trade): a bookend.
- Emotion and humour: "how anyone could be this crazy" [~59%]; "these fools ran the refineries" [~69%].

**G. Language bank**
- "you are in for a massive shock" [~6%]
- "But do you realize what a joke that is?" [~7%]
- "So why is Donald Trump attacking Venezuela?" [~10%]
- "This is a story that dates back to 1922" [~34%]
- "And look at this map." [~40%]
- "So, it was a perfect friendship." [~43%]
- "a Robin Hood came up in Venezuela" [~43%]
- "By the way, this is exactly what" [~51%]
- "This was such a stupid move" [~59%]
- "So, it was great, right? No, no, no." [~63%]
- "Well, here's the hidden truth." [~74%]
- "This, my dear friends, is the story" [~90%]
- "wealth distribution without wealth creation is suicide" [~91%]

**H. What a copycat would miss**
The hypocrisy test is asked in the first minute and answered with the same three examples at the end, so the "real reason" feels proven by structure.

**I. Loophole and fix**
Almost nothing is named on air, and the chronology is reversed at the key turn. Rule: build a dated timeline table before writing; every "after this" or "because of this" line must match the table's order.

---

### 055. Can India ELIMINATE Corruption? Singapore's Secret Formula : Case study (Kw5zQnLUTNg, date not in repo data, content implies 2025: TI CPI 2024 rank and WJP 2024 rank, 17:49, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~3% | TI ranks India 96 of 180; WJP ranks India 79 of 142 | named indices | think tank | NAMED | Transparency International CPI 2024 (transparency.org); WJP Rule of Law Index 2024 (worldjusticeproject.org) | 1 |
| ~6% | 40% polled said bribery is prevalent | news clip | survey/poll | VAGUE | lead: TI Global Corruption Barometer Asia; LocalCircles | 2 |
| ~9% | Singapore's bribe rate card: $20 to run a gambling den | none | book (implied) | NONE | Lee Kuan Yew, From Third World to First (2000); CPIB history (lead) | 3 |
| ~10% | 70% lived in slums; clip says 75% of families in shacks | narration plus documentary clip | documentary | NONE | HDB history; 1957 census | 2 |
| ~18% | income $400 to $90,000; one major riot in 50 years | none | govt statistic (implied) | NONE | SingStat; WDI; 2013 Little India riot | 1 |
| ~21% | case study vetted by a Supreme Court lawyer (name garbled in captions) | named credit | interview/podcast (expert review) | NAMED | - | - |
| ~34% | Lee refused the Sri Temasek bungalow; it stays empty | none | none | NONE | Prime Minister's Office Singapore pages on Sri Temasek | 1 |
| ~40% | Justice Bhuyan: CBI must dispel the "caged parrot" notion (Kejriwal bail) | named judge | court/judgment | NAMED | Supreme Court of India, Arvind Kejriwal v CBI, 13 Sep 2024 (concurring opinion) | 1 |
| ~41% | Section 17A (2018): prior approval needed to probe public servants | named section | law/treaty | NAMED | Prevention of Corruption (Amendment) Act 2018 (indiacode.nic.in) | 1 |
| ~47% | 121 politicians under ED probe since 2014; 115 (95%) from the opposition, as of Sep 2022 | "as investigated by the Indian Express" | news outlet | NAMED | Indian Express investigation, Sep 2022 | 2 |
| ~49% | CPIB reports to the PM; can go to the President if refused | clip plus narration | law/treaty | NONE | Constitution of Singapore Art. 22G; Prevention of Corruption Act | 1 |
| ~50% | CPIB can arrest without a warrant; disproportionate wealth presumption | none | law/treaty | NONE | Singapore PCA s15 and s24 (sso.agc.gov.sg) | 1 |
| ~54% | Singapore cases close within 12 months; CPIB 98-99% conviction | none | govt statistic (implied) | NONE | CPIB annual statistics (cpib.gov.sg) | 1 |
| ~56% | ED: 6,400+ cases since 2014, only 56 finished trial | none | parliament answer (implied) | NONE | Lok Sabha / Rajya Sabha answers by the Finance Ministry (sansad.in) | 1 if traced |
| ~63% | minister pay = median income of top 1,000 earners minus 40% | none | govt statistic (implied) | NONE | 2012 Singapore Committee to Review Salaries of the President, PM and Political Appointment Holders | 1 |
| ~66% | $1.83M x 60% = $1.1M = ₹7 cr; PM $2.2M; 4x the US president | own maths | own calculation | NONE | same report (amounts in S$) | 1 |
| ~72% | election costs ₹10-50 cr unofficially; MP pay for 5 years ₹1-1.2 cr | none | none | NONE | Centre for Media Studies poll-spend estimates; MPs' Salary Act | 2/3 |
| ~74% | bungalows worth ₹20-30 lakh a month; 34 free flights; 50,000 free power units | none | law/treaty (implied) | NONE | Salary, Allowances and Pension of Members of Parliament Act and rules | 1 |
| ~83% | Singapore cap of $4-5 per voter; 30,000 voters means $120-150K | none | law/treaty | NONE | Singapore Parliamentary Elections Act spending limits (eld.gov.sg) | 1 |
| ~87% | GDP per capita $516 (1965) to $88,000 (2024), 170x | "Look at this." | govt statistic (implied) | NONE | SingStat; WDI | 1 |
| ~97% | Deng visited Singapore and took its lessons home | none | none | NONE | 1978 visit (standard histories) | 2 |

**B. Unsourced load-bearing numbers**
- "Only 56 have actually finished trial" of "6,400 plus cases" [~56%]: the core India stat.
- "99% probability of not going to jail this year" [~58%].
- The "unofficial cost to win an election" is "10 to 50 crores" [~72%].
- "The winner must loot 500 crores" [~93%].

**C. Research moves**
- Read laws on both sides (Section 17A; Singapore PCA, constitution article on CPIB).
- Read a court order (Kejriwal bail, "caged parrot").
- Used an investigative news analysis (Indian Express ED data).
- Indices for the hook (TI, WJP).
- Worked the minister salary formula and election spending caps.
- Legal vetting credit: thanks a "Supreme Court lawyer ... for vetting our case study" [~21%].
- Theory frame for each fix (signalling, deterrence).

**D. Research path reconstruction**
1. Hook: TI CPI and WJP rankings (official sites).
2. Singapore then: Lee Kuan Yew memoir, CPIB history, documentary footage.
3. Signalling: "Sri Temasek empty" (PMO Singapore).
4. Deterrence: "CPIB powers", "Singapore Prevention of Corruption Act" (Singapore Statutes Online).
5. India side: "Section 17A Prevention of Corruption Act" (India Code); "caged parrot Justice Bhuyan" (LiveLaw, SC order).
6. Data: "Indian Express ED opposition 95%"; "ED cases convictions parliament reply" (sansad.in).
7. Pay: "Singapore minister salary formula 2012 review" (Singapore government report).
8. Elections: "Singapore election spending limit per voter" (ELD); "Indian election spending estimates" (CMS); MP perks (Lok Sabha).
9. Outcome: SingStat GDP per capita.
10. Rebuttal: Deng's 1978 visit (history).
11. Send script for legal vetting.

**E. Suspect claims**
- (TOP) "only 56 have actually finished trial" of 6,400+ ED cases, so "a 99% probability of not going to jail", set against CPIB's "98 to 99% conviction rate". This compares ED trials finished over a decade (out of all registered cases, many still under investigation) with CPIB convictions (out of cases charged), then turns a 10-year share into a one-year probability. Error type: mismatched metrics plus probability misuse. Check: parliament answer on ED PMLA cases, chargesheets and convictions; CPIB statistics method.
- (TOP) "$1.83 million into 60% equal to $1.1 million" and "7 cr rupees" and "the prime minister ... is paid $2.2 million": these are Singapore dollars. ₹7 cr fits S$1.1M, not US$1.1M (about ₹9.5 cr). Error type: currency label. Check: the 2012 salary review report (S$).
- (TOP) A 50 crore ticket means "the winner must loot 500 crores": a 10x jump with no reasoning. Error type: unsupported number.
- India is "still one of the most corrupt nations": rank 96 of 180 is mid-table. Error type: overstatement.
- "70% of population lived in overcrowded slums" (narration) vs "75% of families" (clip). Minor inconsistency.
- "the law presumes that you're corrupt" unless explained: PCA s24 lets disproportionate wealth be used as corroborating evidence; it is not a full presumption. Error type: stretch. Check: PCA s24 text.
- The PM is "the highest paid government leader in the world": plausible, unsourced.
- Bungalows at "20 to 30 lakh rupees a month": market-value estimate, unsourced.

**F. Story bank**
- Real incidents and scenes: Singapore's bribe rate card and gambling dens [~9%]; riots and a stinking river [~10%]; Lee refusing Sri Temasek [~34%]; Justice Bhuyan's "caged parrot" [~40%]; Indian Express ED analysis [~47%]; Deng's 1978 visit [~97%].
- Analogies and metaphors:
  - Signalling: "talk is cheap"; a signal must be "costly to fake" [~31%].
  - Indian politicians' power "measured by how much traffic congestion they can cause" [~33%].
  - "If you pay peanuts, you will get monkeys" [~61%].
  - "Lifestyle rich and capital poor" [~76%].
  - "Paying a CEO with gift coupons" and asking him to repay a cash loan [~80%].
  - India mirrors: the hafta system, Mumbai's nalas [~10-11%].
- Worked examples: minister pay formula [~63-66%]; a $5,000-a-month earner with a $3M flat [~52%]; ₹50 cr spend vs ₹1.2 cr salary [~72%]; 30,000 voters x $4-5 [~83%].
- Twists and knots: "How on earth did Lee eliminate corruption?" [~19%] closes with three laws [~89%]; the objection "India is too big" [~95%] is answered with Deng.
- Emotion and humour: "we all can trust our eyes" [~4%]; "mathematically impossible for a politician to be honest" [~73%].

**G. Language bank**
- "And surprisingly I found the answer in Singapore." [~8%]
- "And then came a hero" [~13%]
- "all you need to know are four good stories" [~30%]
- "Story number one comes from game theory." [~31%]
- "talk is cheap" [~31%]
- "a law is only as good as" [~38%]
- "Now let me explain how" [~41%]
- "So in short in India the government says" [~48%]
- "Now look at the math guys." [~57%]
- "if you pay peanuts, you will get monkeys" [~61%]
- "Now let me help you understand this better." [~64%]
- "And this is actually true." [~68%]
- "Now you tell me guys" [~70%]
- "deterrence comes from certainty and not severity" [~91%]

**H. What a copycat would miss**
Each Singapore fix is paired with an India mirror in the same breath (bungalow vs convoy, CPIB vs Section 17A), and each fix is named after a theory, so a political video feels like a lecture backed by law texts.

**I. Loophole and fix**
The strongest-sounding stat is a mismatched comparison, and a currency label is wrong. Rule: when comparing two systems, use the same metric on the same base (for example, convictions per case charged, per year) from each side's official statistics, and state the currency of every money figure.

---
### 056. India's Drug Goldmine : Can Ozempic make India rich? Ft @Fittrjc's wisdom (MTfrEo5duGQ, date not in repo data, content implies Dec 2025 to Jan 2026: "On December 1st" and "2026 is expected", 18:21, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Ozempic parties in LA; Golden Globes joke | clips | news outlet | NONE | 82nd Golden Globes monologue (Jan 2025); TV news | 2 |
| ~4% | Novo Nordisk worth more than Coca-Cola and McDonald's combined; bigger than Denmark's GDP | narration over clip | news outlet | NONE | market caps (Bloomberg) and Statistics Denmark GDP, mid-2024 | 2 |
| ~7% | regulator safety alert; lawsuits; FDA label change after two deaths | news clips | regulator (via news) | VAGUE | TGA safety alerts (tga.gov.au); US MDL 3094 (GLP-1 gastroparesis suits); FDA label updates | 1 if traced |
| ~13% | 55 million Indians into poverty each year from medical bills (sponsor read) | none | academic paper (implied) | NONE | Selvaraj et al. (2018), 2011-12 data | 1 (old data) |
| ~26% | lions alone fail 80-90%; prides miss 70%; wolves under 15%; great whites miss 50% | none | academic paper (implied) | NONE | Schaller (1972) Serengeti lions; Mech wolf studies; Martin et al. (2005) Seal Island sharks | 1 if traced |
| ~38% | "research shows" metabolism drops 5-10% after weight loss; ghrelin up, leptin down | "research shows" | academic paper | VAGUE | Rosenbaum and Leibel on adaptive thermogenesis; Sumithran et al., NEJM 2011 | 1 |
| ~45-50% | tapeworm pills, Lucky Strike ad, DNP, vibrating belts, sleeping beauty diet (Elvis), Atkins | vintage ad clip (Lucky Strike) | documentary | NONE | 1928 Lucky Strike campaign; Smithsonian and FDA history articles | 2 |
| ~53% | Ozempic arrived in 2017 | clip | regulator (implied) | NONE | FDA approval, Dec 2017 | 1 |
| ~55% | one in eight US adults have tried GLP-1 drugs | news clip | survey/poll | NONE | KFF Health Tracking Poll, May 2024 | 1 |
| ~56% | Viagra was first for chest pain | none | none | NONE | Pfizer history | 2 |
| ~62% | semaglutide mimics GLP-1, lasts days, slows stomach emptying | none | regulator (implied) | NONE | Ozempic prescribing information (FDA label) | 1 |
| ~68% | Novo profit $14.6B in 2024; shares +400% 2013-2024 | none | company filing (implied) | NONE | Novo Nordisk Annual Report 2024 | 1 |
| ~73% | Lilly Q3 2024 revenue $11.44B (+20%); Lilly worth $1T | none | company filing (implied) | NONE | Lilly Q3 2024 earnings release (investor.lilly.com) | 1 |
| ~76% | 1 Dec: Australian "Health Ministry" warning on suicidal thoughts after 72 reports | none | regulator | VAGUE | TGA safety advisory (tga.gov.au) | 1 if traced |
| ~78% | "trials show" 40% of weight lost is lean muscle | "trials show" | academic paper | VAGUE | STEP 1 body-composition substudy (Wilding et al., NEJM 2021) | 1 |
| ~79% | FDA shortage list opens a compounding loophole; FDA found modified chemicals | names FDA | regulator | NAMED (FDA) | FDA Drug Shortages database; FDA warnings on compounded semaglutide | 1 |
| ~85% | patent: US and Europe to 2032; India and China expire Jan 2026 | none | govt statistic (implied) | NONE | Indian Patent Office record; CNIPA; FDA Orange Book | 1 if checked |
| ~87% | US $1,000 vs India $50 (₹4,000); generics at ₹3,000-5,000 a month | none | none | NONE | US list price; Indian launch prices (news, 2026) | 2 |
| ~93% | Delhi High Court restrained Dr Reddy's and OneSource; Novo v Sun Pharma | news clips | court/judgment | NAMED (Delhi High Court) | Delhi High Court orders (delhihighcourt.nic.in; LiveLaw) | 1 |
| ~95% | the auto-injector pen is still patented | none | none | NONE | Indian Patent Office device patents (lead) | 3 |

**B. Unsourced load-bearing numbers**
- Novo "is now worth more than Coca-Cola and McDonald's combined" [~4%]: the hook's scale claim.
- "Expires in January 2026" [~85%]: the whole "India goldmine" turns on this date.
- "$1,000" vs "$50" [~87%].
- "Suicide cases are rising" [~6%].

**C. Research moves**
- Biology research for a self-made framework (the "famine protocol", three rules) planted early and called back.
- Animal hunting success rates (field-biology studies, unnamed).
- Ad-archive history montage (Lucky Strike copy).
- Company results (Novo, Lilly) and regulator actions (FDA, TGA).
- Patent and court tracking for the India angle (Delhi High Court).
- Collaboration credit in the title (Ft @Fittrjc); no on-air expert segment in the transcript.

**D. Research path reconstruction**
1. Hype: "Ozempic parties", "Golden Globes Ozempic joke" (news clips).
2. Scale: "Novo Nordisk market cap vs Denmark GDP" (Bloomberg, news).
3. Biology: "why is weight loss hard evolution", "lion hunting success rate", "great white shark seal success rate" (science articles).
4. Hormones: "adaptive thermogenesis 5-10%", "ghrelin leptin after weight loss" (NEJM study coverage).
5. History of fads: "tapeworm diet history", "Reach for a Lucky ad", "DNP weight loss", "sleeping beauty diet Elvis" (history sites).
6. Mechanism: Ozempic label; GLP-1 explainers.
7. Money: Novo annual report; Lilly Q3 2024 release.
8. Risks: TGA alert; FDA compounding warnings; lawsuit news; STEP 1 lean mass.
9. India angle: "semaglutide patent expiry India", "Delhi High Court semaglutide" (LiveLaw, Mint).
10. Price arbitrage: US list price vs expected Indian generic prices (news).

**E. Suspect claims**
- (TOP) "Suicide cases are rising" with GLP-1 drugs [~6%]. FDA's early-2024 review and the EMA's safety committee (2024) found no evidence of a causal link; some regulators added monitoring or label wording. Error type: contested claim as fact. Check: FDA Jan 2024 update; EMA PRAC April 2024; the TGA advisory text.
- (TOP) In India and China the semaglutide patent "expires in January 2026." Indian and Chinese expiry is widely reported as March 2026 (Canada lapsed in January 2026). Error type: possible wrong date. Check: Indian Patent Office record for the semaglutide compound patent; news on generic launch dates.
- (TOP) Novo is worth more than "Coca-Cola and McDonald's combined" and "bigger than the entire GDP of Denmark." True at the mid-2024 peak; Novo's value fell sharply in 2025, so by the video date it was likely below Denmark's GDP. Error type: outdated. Check: Novo market cap on the publish date vs Statistics Denmark GDP.
- "40% of the weight that you lose" is "lean muscle": DXA measures lean mass (water, organs and muscle), not muscle alone. Error type: mixed definitions.
- The famine-protocol callback, "Ozempic simply reverses this chemical warfare" (ghrelin up, leptin down): semaglutide acts on GLP-1 receptors (fullness, slower stomach emptying), not directly on ghrelin and leptin. Error type: leaky mechanism.
- "Dr. Robert Atkins developed the concept of keto diet": the ketogenic diet dates to 1921 (epilepsy); Atkins popularised low-carb eating in 1972. Error type: misattribution.
- "People used to actually eat tapeworms": evidence of real tapeworm pills is thin; many were advertising hoaxes. Error type: myth risk.
- "If humans had food certainty, obesity wouldn't exist": the logic is inverted (humans now have food certainty, and obesity exists). Error type: script slip.
- "Millions of Americans are buying injections from random websites": FDA ended the semaglutide shortage in Feb 2025, which narrowed the compounding route. Error type: outdated.
- "The Australian Health Ministry" (it is the TGA) and "December 1st" with no year. Error type: loose attribution.

**F. Story bank**
- Real incidents and scenes: Ozempic parties, Golden Globes joke [~1%]: hook; lawsuits and label change [~7%]: duality; lion, wolf and shark hunt failures [~26-28%]: proof; "Reach for a Lucky instead of a sweet" ad [~47%]: humour; Elvis and the sleeping beauty diet [~49%]; the drug's accidental appetite effect, like Viagra [~56%]; Delhi High Court restraint orders [~93%]: India stakes.
- Analogies and metaphors:
  - The lion as "a king who starves" [~26%].
  - The "famine protocol" with three rules [~34-43%], called back at [~59%].
  - "GLP-1 on steroids" [~64%]; Mounjaro as "Ozempic Pro Max" [~72%].
  - "there is no such thing as free lunch" in biology [~75%].
  - "In 2026, the dam will break" [~96%]; India as "the factory that makes the world thin" [~97%].
- Worked examples: body response to 80 kg to 70 kg [~36%]; $1,000 vs $50 price arbitrage [~87%].
- Twists and knots: If "we could land on the moon", why not "solve for weight loss?" [~9%] closes [~52%]; "Is it even healthy?" [~10%] closes with a conditional verdict [~99%]; "How is it a goldmine for India?" [~10%] closes [~85-97%].
- Emotion and humour: "you eat like a hooligan" [~42%]; "practically injecting poison" [~83%].

**G. Language bank**
- "People the world has officially lost its mind" [~0%]
- "And you know what? Surprisingly," [~3%]
- "let's do a deep dive" [~9%]
- "Well, the answer to it lies in biology." [~24%]
- "your body triggers a famine protocol" [~34%]
- "This is the cruelest part of all." [~40%]
- "You don't believe me? Look at this copy." [~47%]
- "Now, do you see the problem?" [~52%]
- "But here's the crazy part." [~55%]
- "You remember rule number three" [~59%]
- "it deletes the urge itself" [~67%]
- "So, it is basically Ozempic Pro Max." [~72%]
- "there is no such thing as free lunch" [~75%]
- "But, but, but, there is one big problem." [~95%]

**H. What a copycat would miss**
A home-made framework (the famine protocol) is planted early and recalled to explain the drug, so the science lands as a story payoff, not a lecture; the "goldmine" is held back until the dark side has been shown.

**I. Loophole and fix**
Health risks swing between hype and fear without stating regulator positions, and the patent date that carries the India thesis is not checked. Rule: for any drug claim, quote the current FDA, EMA, CDSCO or TGA position with its date, and read patent expiry from the patent office record.

---

### 057. Why Smart Cities are FAILING? (FIErTtldadM, date not in repo data, content implies 2025: "India is now a $4 trillion economy", govt's 94% completion claim, 19:05, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | 2014 promise of 100 smart cities with AI, IoT, zero traffic | archival promo clip | founder/official statement | NONE | BJP manifesto 2014; Smart Cities Mission guidelines (2015) | 1 |
| ~3% | ₹1.64 lakh cr spent; 94% of projects complete (govt claim) | "the government says" | govt statistic | NAMED (government) | MoHUA / PIB press releases (pib.gov.in; smartcities.gov.in) | 1 |
| ~7% | 2 hours to travel 10 km in Bangalore | none | none | NONE | TomTom Traffic Index, Bengaluru | 3 as stated |
| ~8% | Delhi air equals 10 cigarettes a day | none | think tank (implied) | NONE | Berkeley Earth cigarette-equivalence method; CPCB data | 2 |
| ~25% | Mumbai GDP $277B vs Bihar $130B | none | none | NONE | Bihar Economic Survey (GSDP); Mumbai/MMR estimates (Maharashtra Economic Survey district GDP; Oxford Economics) | 3 |
| ~27% | Bihar has big coal and gemstone reserves and 57% of India's gold reserves | none | govt statistic (implied) | NONE | Geological Survey of India; Ministry of Mines parliament replies (gold ore by state) | 3 as stated |
| ~31% | per capita: Bihar ₹68,000, Mumbai ₹6.4 lakh | "Look at this." | govt statistic (implied) | NONE | Bihar Economic Survey 2024-25; Maharashtra Economic Survey | 2 |
| ~33% | 35% urban now; 40% and 600 million by 2030 | none | consultancy/broker report (implied) | NONE | McKinsey Global Institute, India's Urban Awakening (2010); Census | 2 |
| ~35% | mission launched 25 Jun 2015 | archival clip | founder/official statement | NONE | PIB, 25 Jun 2015 | 1 |
| ~41% | central support ₹48,000 cr over 5 years; budget for first 3 years just over ₹15,000 cr | none | budget/scheme document (implied) | NONE | SCM guidelines; Union Budget documents 2015-18 | 1 |
| ~42% | FY17-18: MoHUA needed ₹13,646.3 cr for 99 cities, got ₹3,989.5 cr at BE | none (committee named nearby) | parliament answer (committee report) | NONE | Standing Committee on Urban Development report on Demands for Grants 2018-19 (eparlib.nic.in) | 1 |
| ~45% | by Dec 2017, ₹9,860 cr released to 60 cities, ₹645 cr used (7%); Ranchi ₹35 lakh, Andaman ₹54 lakh | none | parliament answer (implied) | NONE | MoHUA data in parliament replies and the committee report (Jan 2018 media coverage) | 1/2 |
| ~49% | standing committee: most projects still at DPR stage after 3 years | "the standing committee on urban development said" | parliament answer (committee report) | NAMED | Standing Committee on Urban Development report (2018) | 1 |
| ~59% | Bhopal SPV is a 50-50 state-municipal company | none | company filing (implied) | NONE | Bhopal Smart City Development Corporation Ltd (MCA filings) | 1 |
| ~63% | 8,000+ projects, ₹1.64 lakh cr, over 90% complete | "According to the government report" | govt statistic | NAMED | MoHUA / PIB | 1 |
| ~66% | only 18 of 100 cities finished their planned projects | none | news outlet (implied) | NONE | 2024 news reports citing MoHUA data (lead) | 2 |
| ~67% | Jaipur: ₹10 cr on gates now cracked; ₹76 lakh park with a dead fountain and no working CCTV | none | field visit/vox pop (implied) | NONE | local ground reports (lead: Dainik Bhaskar, TOI Jaipur) | 2/3 |
| ~71% | Patna: 44 projects (₹2,776 cr) cut to 29 (₹980 cr) by 2022 | "according to a CAG report" | audit (CAG) | NAMED | CAG audit report on Patna Smart City, Bihar (cag.gov.in) | 1 |
| ~76% | 46 of 100 cities had under 5 lakh people but had to spend over ₹1,000 cr | none | none | NONE | SCM city list with Census 2011 populations; IIHS/Janaagraha studies (lead) | 2 |
| ~84% | Ajmer: ₹1,845 cr; food court demolished; Seven Wonders replica near Ana Sagar being removed; Gandhi Udyan unsafe | none | court/judgment (implied) | NONE | NGT and Supreme Court orders on the Ana Sagar wetland (2023-25); Ajmer Smart City Ltd | 1/2 |

**B. Unsourced load-bearing numbers**
- "2 hours to travel 10 km in Bangalore" [~7%]: hook.
- "57% of India's gold reserves" [~27%].
- "Only 18 cities" [~66%].
- "Mumbai alone has a GDP of $277 billion" [~25%].

**C. Research moves**
- Read parliamentary committee reports (Standing Committee on Urban Development) and a CAG audit: the most document-heavy video in the batch.
- Used the government's own completion claims, then tested them with audit and ground reports.
- Steelman first (the urban-rural case for the mission).
- City-level examples (Jaipur, Patna, Ajmer, Ranchi, Andaman, Bhopal).
- Crowdsourcing: asks residents to post photos and tag the channel [~90%].

**D. Research path reconstruction**
1. Hook: 2014 promises (manifesto, promo videos); today's state (news clips on floods, traffic, pollution).
2. Govt claim: "smart cities mission 94% completed 1.64 lakh crore" (PIB).
3. Steelman: "Mumbai GDP vs Bihar GDP", "Bihar per capita income" (economic surveys, news).
4. Urbanisation: "India urban population 2030 600 million" (McKinsey 2010).
5. Funding: "smart cities mission standing committee report funds allocated utilised" (eparlib).
6. Utilisation: "smart city funds utilised 645 crore 9860" (parliament reply via news).
7. Delays: committee findings on DPRs.
8. Model: SCM guidelines on SPVs, ABD, PPP (smartcities.gov.in).
9. Results: "only 18 cities completed smart city projects" (news 2024).
10. Ground: Jaipur, Ajmer stories (local news); Patna (CAG report).
11. Close: lessons on decentralisation (opinion).

**E. Suspect claims**
- (TOP) The plan moved "instead of building new cities" to "a retrofit model" and added "two new things": SPVs and PPPs. The June 2015 guidelines already chose area-based development (retrofit, redevelopment, greenfield) inside existing cities and required an SPV in every city from day one. Error type: wrong policy history (an invented "pivot"). Check: SCM Mission Statement and Guidelines, June 2015.
- (TOP) Bihar has "one of the largest reserves of coal" and "57% of India's gold reserves." Bihar's coalfields went to Jharkhand in 2000; Ministry of Mines figures put Bihar at about 44% of India's gold ore resources (Jamui). Error type: outdated plus likely wrong number. Check: Ministry of Mines Lok Sabha reply on gold ore by state; GSI.
- (TOP) It "takes 2 hours to travel 10 km in Bangalore." TomTom puts the average for 10 km in Bengaluru at roughly half an hour (peak worse). Error type: exaggeration. Check: TomTom Traffic Index 2024/2025, Bengaluru.
- "Mumbai alone has a GDP of $277 billion": city or metro region not stated; unsourced. Error type: mixed geography.
- A 100-city plan "with the budget of a medium-sized flyover": ₹3,989.5 cr is far above a typical flyover. Error type: hyperbole (said as a joke).
- Delhi "tops the list of the world's most polluted cities": IQAir 2024 ranks Delhi the most polluted capital; the most polluted city was elsewhere (Byrnihat). Error type: stretch. Check: IQAir World Air Quality Report 2024.
- "10 cigarettes a day": method not named, and it varies by season. Error type: unsourced conversion.
- "Only 18 cities actually finished": needs a date (the deadline moved to March 2025). Error type: undated number.
- The Mumbai-Pune Expressway as "a classy example of an extraordinary PPP project": built with public money by MSRDC, later tolled under concession. Error type: debatable example.

**F. Story bank**
- Real incidents and scenes: the 2014 promo promising zero traffic [~1%]: hook; Mumbai floods, Bengaluru jams [~7%]; the committee's DPR finding [~49%]; Jaipur's cracked gates and dead fountain [~67%]; Patna's plan cut by two-thirds per CAG [~71%]; Ajmer's Seven Wonders replica near the lake [~86%]: absurdity.
- Analogies and metaphors:
  - "That's not planning, that's political Photoshop." [~43%]
  - "The budget of a medium-sized flyover" [~43%].
  - "Monuments of bureaucratic failure" [~70%].
  - Area-based development as "a showroom for smart development" [~83%].
  - Retrofit as "giving old cities a complete makeover" [~57%].
- Worked examples: Mumbai vs Bihar per capita, nearly 10x [~31%]; 645 of 9,860 cr = 7% [~45%]; Patna two-thirds scrapped [~72%].
- Twists and knots: "Was it just a marketing gimmick" or real vision? [~9%] closes: it made sense [~21-35%], execution failed [~41-86%]; "How can the government not use it?" [~47%] closes: DPRs not ready [~49%].
- Emotion and humour: "engineering students from Pune University" [~50%]; "Theek hai. Yeh toh nahi ho payega." [~52%]; "But spoiler alert" [~55%]; "YouTube Baba happy" [~98%]; "tag us on Instagram" [~90%].

**G. Language bank**
- "And the fun fact is that" [~3%]
- "And here's the irony." [~8%]
- "Was it just a marketing gimmick" [~9%]
- "it was a revolutionary idea" [~21%]
- "This creates a vicious cycle." [~23%]
- "I repeat, the entire state of Bihar" [~26%]
- "And what I found absolutely shocking" [~42%]
- "That's not planning, that's political Photoshop." [~43%]
- "It's a joke." [~47%]
- "But spoiler alert" [~55%]
- "Sounds impressive, right? I thought so, too." [~64%]
- "Here's the reality." [~66%]
- "if you're a government official who's watching" [~87%]
- "we are not dumb to be fooled by marketing" [~95%]

**H. What a copycat would miss**
It argues for the policy first, then dismantles it with the government's own documents (committee report, CAG audit), so the critique reads as fair and is hard to dismiss as bias.

**I. Loophole and fix**
Strong documents for the money trail, but weak or wrong scene-setting facts (Bihar coal, the "pivot", traffic). Rule: read the scheme's launch guidelines before describing any "pivot", and check every context statistic with the same rigour as the core numbers.

---

### 058. SHOCKING : Meesho's Hidden Superpower has made it a GOLDMINE. It is val***....?: Business Case Study (X0QmjGzoW98, date not in repo data, content implies late 2025, just before the IPO, 14:48, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Meesho stands for "Meri Shop" | founder clip | interview/podcast | NAMED (clip) | Vidit Aatrey interviews | 1 |
| ~1% | Deepinder Goyal on a ₹200 food order's economics | clip | interview/podcast | NAMED | Zomato/Eternal earnings call or podcast clip | 1 |
| ~2% | average order value: Amazon ₹1,000-1,200; Flipkart ₹1,800; Meesho ₹269 | "if you look at this chart" | company filing (implied) | NONE | Meesho DRHP, industry section (Redseer report) | 1/2 |
| ~4% | average delivery fee ₹37; operationally profitable | narration plus news clip | company filing (implied) | NONE | Meesho DRHP / RHP | 1 |
| ~6% | NMV +44%, orders up over 50% | executive clip | founder/official statement | NAMED (clip) | Meesho annual update / TV interview | 1/2 |
| ~14% | "do read the DRHP"; "I will attach both the DRP" | names the DRHP | company filing | NAMED | Meesho DRHP filed with SEBI (sebi.gov.in) | 1 |
| ~29% | India 1, 2, 3: 12 cr at ₹12.75 lakh; 30 cr at ₹2.55 lakh; 100 cr at ₹85,000 | "If you look at this chart" | consultancy/broker report (implied) | NONE | Blume Ventures, Indus Valley Annual Report (Sajith Pai) | 2 |
| ~39% | branded vs unbranded prices: fashion 2.4x, home 3x, beauty 2.2x | "This chart" | consultancy/broker report (implied) | NONE | Redseer report in the Meesho DRHP | 2 |
| ~41% | unbranded market is 10x India 1 | none | none | NONE | DRHP industry section (lead) | 3 |
| ~46% | FY23: ₹84 of every ₹100 earned went on delivery | none | company filing (implied) | NONE | Meesho DRHP restated financials | 1 |
| ~48% | losses down 93%, ₹1,671 cr to ₹108 cr | none | company filing (implied) | NONE | Meesho DRHP / RHP; RoC filings | 1 if checked |
| ~55% | organised players are only 10% of logistics | none | none | NONE | NITI Aayog logistics reports; Redseer (lead) | 3 |
| ~59% | 40% of Indian trucks return empty | "stats say" | none | VAGUE | NITI Aayog and RMI, Fast Tracking Freight in India (2021) (lead) | 2 |
| ~62% | Valmo owns zero trucks and zero warehouses | none | company filing (implied) | NONE | Meesho DRHP, business section | 1 |
| ~68% | Blinkit rider: 25-30 trips at ₹1,000 a day = ₹40 an order; Valmo rider 100 parcels = ₹10 | hypothetical | own calculation | NONE | - | - |
| ~76% | air cargo ₹80-120 per kg vs road ₹15-20 per kg | none | none | NONE | freight rate portals; industry reports (lead) | 3 |
| ~88% | Valmo handles 62% of orders; Shadowfax still used | none | company filing (implied) | NONE | Meesho DRHP (share of orders via Valmo) | 1 if checked |

**B. Unsourced load-bearing numbers**
- "₹269" AOV and "₹37" delivery [~4%]: the hook paradox (likely DRHP, but not cited at the number).
- "Losses have dropped by 93%" [~48%].
- "40% of the trucks in India travel empty" [~59%]: the "hidden superpower".
- "Handling 62% of orders" [~88%].

**C. Research moves**
- Read the DRHP (named and linked) and its commissioned industry report.
- Borrowed India 1/2/3 segmentation from a VC report (uncredited).
- Unit economics per parcel, leg by leg, with named characters.
- Peer comparison (Amazon, Flipkart asset-heavy vs Meesho asset-light; Zomato's delivery losses).
- Built-in skeptic section with two risks.
- Disclaimers: not sponsored by Meesho; no financial advice.

**D. Research path reconstruction**
1. Hook clips: founder on the name; Deepinder Goyal on delivery maths (YouTube).
2. Download the Meesho DRHP from SEBI; read the industry section (AOV, segment data) and financials (logistics cost, losses).
3. Segmentation: Blume's Indus Valley report (India 1/2/3).
4. Branded vs unbranded price chart (Redseer, in DRHP).
5. Logistics market: "India logistics organised share", "trucks return empty percentage" (NITI Aayog, news).
6. Valmo model: DRHP business section; news explainers.
7. Build the parcel journey with rider and freight cost assumptions (own maths).
8. Risks: DRHP risk factors (capacity, thin margins).
9. Link the DRHP and notes in the description.

**E. Suspect claims**
- (TOP) Losses "dropped by 93%", from "1,671 crores to just 108 crores." The metric (net loss, adjusted EBITDA, or a half-year figure) and the years are not stated; Meesho's net loss swung widely across FY23-FY25 due to one-off items. Error type: metric ambiguity. Check: Meesho DRHP/RHP restated financial statements.
- (TOP) "An average delivery fee of just 37 rupees", "brought down this delivery fee to just 37 rupees" and "20 to 40 rupees per parcel": mixes the fee charged to customers with Meesho's own cost per order. Error type: mixed definitions. Check: DRHP disclosures on fulfilment cost per order and shipping charges.
- (TOP) "Despite handling 62% of orders": unsourced and undated; Valmo's share changed quarter to quarter. Check: DRHP/RHP.
- "Stats say" that "40% of the trucks" run empty: widely cited range is 30-40%; no source given. Error type: vague authority.
- Organised players are only "10% of the entire logistics sector": unsourced.
- India 1/2/3 income figures: taken from a VC report without credit; these are estimates. Error type: missing attribution.
- AOVs for Amazon and Flipkart: period not stated (likely from the DRHP industry report). Error type: undated number.

**F. Story bank**
- Real incidents and scenes: the founder's "Meri Shop" clip [~0%]; Deepinder Goyal on delivery losses [~1%]: contrast; Meesho's first profit [~5%].
- Analogies and metaphors:
  - "The most expensive thing to transport is air" (empty return trucks) [~55%].
  - Valmo as "the Uber of logistics" [~63%].
  - A personified chain: Rahul, Raju, the captain, Sharma ji, Deepak, Tanisha [~66-81%].
- Worked examples:
  - Delivery fee share: ₹50 on a ₹200 order is 25%, ₹100 on ₹1,800 is about 5% [~45%].
  - Rider maths: ₹1,000 / 25 = ₹40 vs ₹1,000 / 100 = ₹10 [~68%].
  - Road freight: ₹20 per kg across five 200 g parcels = ₹4 each [~77%].
- Twists and knots: three explicit questions [~10%] closed in order (AOV [~28-41%], delivery cost [~45-82%], gimmick or not [~83-93%]); the skeptic, "Ganesh this looks terrifyingly fragile" [~84%], answered with two risks.
- Emotion and humour: "Sharma G, I will fill your empty truck" [~59%]; "make YouTubaba happy" [~98%].

**G. Language bank**
- "Misho has just pulled off a miracle." [~0%]
- "This is absolutely shocking because" [~7%]
- "that is the billion dollar question" [~10%]
- "we're going to answer three important questions" [~10%]
- "If this is clear, let's get started." [~14%]
- "As we all know by now" [~28%]
- "they spotted a gold mine in this chart" [~38%]
- "this will blow your mind" [~44%]
- "the most expensive thing to transport is air" [~55%]
- "Walmo is simply the Uber of logistics." [~63%]
- "let's track a package" [~66%]
- "So did you notice the pattern" [~81%]
- "Now any reasonable skeptic would look at this chain" [~83%]
- "Now you tell me what did you learn" [~96%]

**H. What a copycat would miss**
The cost of one parcel is followed leg by leg through named people, so unit economics become a short film; then the host argues against himself through a named skeptic.

**I. Loophole and fix**
The anchor document is named, but individual numbers are not tied to a table, period or metric. Rule: when a filing is the anchor, cite each number with its table, period and metric (net loss vs adjusted EBITDA; fee vs cost), and flag which figures come from the company's own commissioned industry report.

---

### 059. TESLA vs Uber : Will UBER Be Dead by 2030? | Business Wars Case Study (UNPqb4ThKHg, date not in repo data, content implies Nov 2025: "in October 2025, Uber and Nvidia formed an alliance", 17:45, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Musk: "very close to level five" autonomy | archival clips | interview/podcast | NAMED (clip) | Musk interviews (2020 onward) | 1 |
| ~6% | 2019 promise: robotaxis "next year" | archival clip | founder/official statement | NAMED | Tesla Autonomy Day, Apr 2019 | 1 |
| ~7% | lawsuits; crashes into fire trucks and barriers | news clips | news outlet | NONE | NHTSA investigation PE21-020; court filings | 1/2 |
| ~12% | robotaxi unveiled in 2025; stock +10% in a day | clips plus narration | news outlet | NONE | Cybercab event (Oct 2024); Austin launch (Jun 2025); Nasdaq price data | 2 |
| ~14% | Uber about $2.5 a mile; Musk's $0.2-0.4 a mile | narration; Musk claim | founder/official statement | NAMED (Musk, for the claim) | Tesla earnings calls; Uber pricing (lead) | 2/3 |
| ~16% | Jensen Huang: "50 million taxis"; partnership with Uber | clip | founder/official statement | NAMED (clip) | Nvidia GTC Washington, Oct 2025 | 1 |
| ~32% | sensor suite cost $75,000 a car | none | none | NONE | Velodyne HDL-64E price history (lead) | 3 |
| ~36% | Tesla removed radar and ultrasonic sensors | none | company filing (implied) | NONE | Tesla Vision announcements (2021, 2022) | 1 |
| ~39% | 300,000 lines of C++ replaced by a neural network (2024) | none | founder/official statement (implied) | NONE | Musk statements on FSD v12 | 2 |
| ~46% | video from 6 million cars | none | company filing (implied) | NONE | Tesla shareholder deck | 1 |
| ~48% | $2,000 cameras vs $40,000 lidar | none | none | NONE | analyst teardown estimates (lead) | 3 |
| ~49% | Waymo: 29 cameras, 6 radars, 5 lidars; Tesla: 8 cameras | narration (clip says 28) | company filing (implied) | NONE | Waymo 6th-gen Driver blog (waymo.com) | 1 |
| ~53% | drivers get 70-75% of the fare | none | company filing (implied) | NONE | Uber 10-K (take rate) | 1 if traced |
| ~58% | cars sit parked 95% of the time; sales could fall from 80M to 10-20M | none | think tank (implied) | NONE | RAC Foundation; RethinkX transport report (2017) | 2/3 |
| ~64% | Tesla's $7B profit | none | company filing (implied) | NONE | Tesla 10-K 2024 | 1 |
| ~78% | Swiss Re: 25 (million) miles; 88% fewer property claims, 92% fewer injury claims | "Waymo recently opened its books to Swiss Re" | consultancy/broker report (insurer study) | NAMED | Swiss Re and Waymo paper (Dec 2024), waymo.com safety research | 2 (company-commissioned) |
| ~82% | Oct 2025 Uber-Nvidia alliance; 3 million hours of data; Stellantis and BYD | none | founder/official statement (implied) | NONE | Nvidia and Uber press releases, 28 Oct 2025 | 1 if traced |

**B. Unsourced load-bearing numbers**
- "$2.5 per mile" vs "$0.2 to $0.4" [~14%]: the existential threat.
- Car sales "could theoretically crash from 80 million units" [~59%].
- "3 million hours of real-world driving data" [~87%].

**C. Research moves**
- Business-war frame: steelman the attacker (Tesla), find its weak point, then show the defender's counter-move.
- Archival clips of founders (Musk, Huang) as witnesses.
- Spec comparison (sensor counts).
- Fare split and cost-per-mile maths.
- Named third-party safety study (Swiss Re).
- Hypothetical disaster scene to explain regulatory risk.

**D. Research path reconstruction**
1. Hook: Musk's autonomy promises (YouTube archives); failure montage (news).
2. Robotaxi reveal and stock move (news, price charts).
3. Cost per mile: "Uber cost per mile US", "Tesla robotaxi cost per mile" (earnings calls, analyst notes).
4. Tech: "Waymo sensor suite cost lidar", "Tesla vision only", "FSD v12 300,000 lines" (news, blogs).
5. Fleet data: Tesla deck.
6. Economics: Uber 10-K take rate; RethinkX for car-sales scenarios.
7. Risk: "black box neural network self-driving regulation" (op-eds).
8. Safety: "Swiss Re Waymo study" (Waymo blog).
9. Counter-move: "Uber Nvidia partnership October 2025" (press releases).

**E. Suspect claims**
- (TOP) Price maths: "$0.2 to $0.4" against "$2.5" called "a 10x drop", then "70% to 80% less", then at "0.5 dollars per mile" they "undercut Uber by roughly 70%". $0.25-0.40 vs $2.50 is 84-90% less, and $0.50 is 80% less. Error type: internal arithmetic inconsistency on the core number. Check: arithmetic; Tesla's own cost-per-mile statements.
- (TOP) Tesla "unveiled the robotaxi in 2025" and the stock "exploded by 10% in a single day." The Cybercab unveil (Oct 2024) was followed by a fall of about 9%; the June 2025 Austin launch was followed by a rise of about 8%. Error type: mixed events. Check: Nasdaq daily closes for 11 Oct 2024 and 23 Jun 2025.
- (TOP) The black-box problem framed as Tesla-only, with Waymo as the explainable, safe option: Waymo also relies on neural networks, and the Swiss Re study was done with Waymo's data and cooperation (not flagged). Error type: false dichotomy plus unflagged study sponsor. Check: Swiss Re paper authorship and funding; Waymo research publications.
- Nvidia gives its brain "to companies like Stellantis and BYD": BYD is not, to my knowledge, named in the Uber-Nvidia robotaxi announcement (named partners included Stellantis, Lucid, Mercedes-Benz). Check: Nvidia press release, Oct 2025.
- Uber will "hand over 3 million hours of real-world driving data": figure not traced. Check: press release wording.
- "A sensor suit alone would cost you $75,000" vs later "$40,000 lidar systems": two figures for the same point. Error type: internal inconsistency.
- "They deleted all 300 lines of code" [~42%] (slip for 300,000) and "over 25 miles of driverless data" [~78%] (slip for 25 million). Possible caption or script slips.
- Car sales "could theoretically crash from 80 million units": a speculative scenario with no source. Error type: unsourced projection.

**F. Story bank**
- Real incidents and scenes: Musk's 2019 promise and the crash montage (fire trucks, barriers) [~6-7%]; Cybercab reveal [~12%]; Jensen Huang announcing Uber [~16%]; the Swiss Re claims study [~78%].
- Analogies and metaphors:
  - "The religion of autonomy" [~29%]; restricted vs general autonomy [~31-36%].
  - "Two eyes and a goddamn brain" [~33%].
  - ChatGPT learning grammar by predicting the next word -> end-to-end driving [~43%].
  - Rule code as "a book with 6,000 pages" [~39%].
  - Waymo drives "like an 80-year-old boring grandmother" [~80%].
  - "Picking the wrong horse" [~93%]; "the Amazon of driverless cars" [~95%]; manual cars will look "like we look at horses" [~96%].
- Worked examples: fare split 75/25 and the robotaxi undercut [~53-57%]; one robotaxi replaces 10 cars [~59%]; the 2027 New York mayor scene: 200 Teslas crash, 300 dead [~72%].
- Twists and knots: "Why is Uber partnering with Nvidia today?" [~16%] closes [~82-90%]; Tesla's "biggest weakness" teased [~66%], revealed [~67%].
- Emotion and humour: the mayor scene, "How will you face the public?" [~73%]; hope for jobs [~97%].

**G. Language bank**
- "there is a business war brewing" [~2%]
- "But what followed next was just failure" [~7%]
- "Look at this." [~14%]
- "So, do you realize that is a 10x drop" [~15%]
- "you first need to understand the religion of autonomy" [~29%]
- "Sounds ridiculous, right? Well, that's what Elon does." [~34%]
- "Let me explain." [~42%]
- "That's it. No rules, no programming" [~47%]
- "But here's where it's an economic time bomb." [~52%]
- "on paper. I repeat, on paper." [~63%]
- "this is where the story gets very, very interesting" [~66%]
- "Imagine it is 2027, you are the mayor" [~72%]
- "that, my dear friends, is the black box risk" [~74%]
- "picking the wrong horse" [~93%]

**H. What a copycat would miss**
The attacker is built up fully "on paper" before its flaw appears, and the flaw is made concrete with a second-person disaster scene, giving a clean three-act business war.

**I. Loophole and fix**
The threat number is internally inconsistent, and a company-commissioned safety study is treated as neutral. Rule: compute every percentage from the stated inputs before writing, and say who paid for or supplied data to any study cited.

---

### 060. BYD's Rise: How China Built the World's EV Giant | Business Case Study (jBEOdMKAkEU, date not in repo data, content implies 2025: 2024 revenue figures cited, 22:33, views not in repo data)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | Musk laughing at BYD; Buffett owns 10% | archival interview clip | interview/podcast | NAMED (Musk, clip) | Bloomberg TV interview, 2011 | 1 |
| ~2% | reviewers mocking BYD design | archival clips | news outlet | NONE | - | 2 |
| ~4% | Wang was a humble ex-government man with no tech background | none | none | NONE | BYD company profile; Wang Chuanfu biography | 3 as stated |
| ~5% | 2021: Tesla 930,000 cars, $53B; BYD 590,000 cars, $32.75B | "look at this" | company filing (implied) | NONE | Tesla 10-K 2021; BYD annual report 2021 (HKEX) | 1 |
| ~8% | 2024: Tesla $97B vs BYD $108B revenue | none | company filing (implied) | NONE | Tesla 10-K 2024; BYD annual report 2024 | 1 |
| ~21% | 1995 battery market needed $1.7M to enter; Sony and Sanyo ruled | none | none | NONE | BYD history; HBS case on BYD (lead) | 3 |
| ~24% | Li-ion stores 260 Wh/kg vs NiCd 50 Wh/kg | none | none | NONE | Battery University; 1990s cell specs | 2 |
| ~31% | loan from his cousin | none | none | NONE | BYD history (Lu Xiangyang) | 2 |
| ~33% | 1995 monthly minimum wage: Japan $189.28, China $24.38 | "if you look at the stat" | govt statistic (implied) | VAGUE | Japan MHLW minimum wage history; Shenzhen 1995 minimum wage | 3 |
| ~38% | normal air 35 million particles per m3; clean room 3,520 | none | none | NONE | ISO 14644-1 cleanroom classes (ISO 5 vs ISO 9) | 1 |
| ~42% | glove boxes instead of a clean room | "I found one story that will blow your mind" | book (implied) | NONE | HBS case "BYD Company, Ltd." (2008); Fortune/Wired BYD profiles (2009-10) (lead) | 2 |
| ~46% | costs cut 70-80% | none | none | NONE | same (lead) | 3 |
| ~50% | won Nokia and Motorola; 31% market share by 2002 | none | company filing (implied) | NONE | BYD HKEX IPO prospectus (2002) | 1 if traced |
| ~56% | BYD's US electric buses had poor performance | none | news outlet (implied) | NONE | Los Angeles Times investigation (2016) | 2 |
| ~58% | 224,000 employees in 2020 | none | company filing (implied) | NONE | BYD annual report 2020 | 1 |
| ~59% | 2020 profit $643M | none | company filing (implied) | NONE | BYD annual report 2020 | 1 |
| ~60% | "I read something on cockroach entrepreneurs" | "I read something" | book (implied) | VAGUE | startup essays (lead) | 3 |
| ~62% | 31 Jan 2020 decision to make masks within 2 weeks; world's largest mask maker | archival promo clip | founder/official statement | NONE | BYD press releases, Feb-Mar 2020 | 1/2 |
| ~65% | Tesla cost per vehicle $84,000 (2017) to $36,000 (2022) | "data showed" | company filing (implied) | VAGUE | Tesla Investor Day, Mar 2023 | 1 if traced |
| ~69% | Model S fire in Shanghai | news clip | news outlet | NONE | Apr 2019 Shanghai garage fire coverage | 2 |
| ~70% | nail test: others over 500°C; Blade 30-60°C, no fire | BYD demo footage | founder/official statement | NONE | BYD Blade Battery launch, Mar 2020 | 1 (company claim) |
| ~73% | Tesla buys BYD batteries; FinDreams got 20% of orders | news clip | news outlet | NONE | Reuters / CnEVPost 2022-24 | 2 |
| ~75% | Seal $15,270 in China; Model 3 $36,278.99 in China; US Seal $46,990 with tariffs vs Tesla $36,990; BYD from $7,800 | none | none | NONE | BYD and Tesla China price lists (lead: CnEVPost); no US Seal listing exists | 3 |
| ~78% | $2,000-4,000 subsidy per car | none | govt statistic (implied) | NONE | MIIT/MOF NEV purchase subsidy schedules (to 2022) | 1 if traced |
| ~79% | vertical integration: 15% cheaper than Model 3, 30% vs Western makers | none | consultancy/broker report (implied) | NONE | UBS Evidence Lab teardown of the BYD Seal (Sep 2023) | 2 |
| ~83% | battery is about 40% of car cost; PHEVs 20-30% cheaper | none | none | NONE | BloombergNEF battery pack price reports (lead) | 3 |
| ~85% | China 1-4 tiers: 23M over $18,000; 242M; 493M; 645M under $3,650 | none | none | NONE | lead: built from daily income bands ($10, $20, $50 a day, Pew Research Center style) | 3 |
| ~89% | five of the top six BEV/PHEV sellers are BYD | "if you look at this chart" | industry body (implied) | NONE | CPCA (China Passenger Car Association) rankings | 1/2 |

**B. Unsourced load-bearing numbers**
- "$189.28" vs "$24.38" monthly minimum wages [~33%], said twice: the "first superpower".
- "Reduce cost by 70 to 80%" [~46%].
- Seal vs Model 3 prices in China and the US [~75-76%].
- China 1-4 population tiers [~85-89%].

**C. Research moves**
- Company history and case reading (the glove-box story; likely from a business-school case or magazine profile).
- Annual reports for revenue, staff, profit.
- Standards lookup (ISO cleanroom class numbers).
- Price-list comparison and a broker teardown (UBS, implied).
- Segmentation of China's population into four income tiers (mirrors India 1/2/3 in #058).
- Predict-then-reverse device: asks the viewer to choose, then reveals the founder chose the opposite.

**D. Research path reconstruction**
1. Hook: "Elon Musk laughs at BYD 2011" (Bloomberg clip); "BYD overtakes Tesla 2024 revenue" (news, annual reports).
2. Founder: "Wang Chuanfu biography" (BYD site, Wikipedia).
3. 1995: "BYD nickel cadmium start cousin loan" (HBS case, profiles).
4. Battery tech: "Li-ion vs NiCd energy density" (Battery University).
5. Wages: "Japan China minimum wage 1995" (data sites).
6. Glove box: "BYD glove box clean room story" (profiles, case).
7. Cleanroom numbers: ISO 14644-1 table.
8. Growth: Nokia/Motorola clients, 2002 share (HKEX prospectus).
9. Cars and COVID: "BYD masks 2020", BYD 2020 annual report.
10. Blade battery: BYD launch video (nail test).
11. Costs and prices: UBS teardown coverage; price lists; subsidy history.
12. Segmentation: China income tiers (Pew-style bands); CPCA sales chart.

**E. Suspect claims**
- (TOP) Japan's 1995 "monthly minimum wage was about $189.28" (said twice). Japan's 1995 minimum wage was over ¥600 an hour, about $1,000+ a month; $189 cannot be a monthly figure. Error type: wrong number or unit. Check: Japan MHLW historical minimum wage table; 1995 USD/JPY.
- (TOP) "in the US", the "BYD Seal cost $46,990 with trade tariffs": BYD does not sell passenger cars in the US, so this is a hypothetical stated as a fact. Error type: fabricated comparison. Check: BYD's US website (buses and trucks only); US tariff news.
- (TOP) The glove-box story told for nickel-cadmium cells that "needed absolutely dust-proof rooms": BYD's famous low-cost workaround is about lithium-ion cell assembly (moisture-sensitive electrolyte, dry rooms); NiCd uses a water-based electrolyte. Error type: technical misattribution. Check: HBS case on BYD; Fortune/Wired profiles.
- Li-ion "could store up to 260 Wh per kg" in a 1995 decision: 1990s cells were about 100-120 Wh/kg; 260 is a modern figure. Error type: anachronism.
- "No background in technology or design": Wang was a battery researcher with a master's in metallurgy/chemistry (the video also calls him "a government researcher"). Error type: self-contradiction.
- "Warren Buffett saw something different in BYD" placed after the 2021 numbers: Berkshire invested in 2008, and by 2024-25 had sold its whole stake (not mentioned). Error type: anachronism plus omission.
- "they made $643 million in profits even in 2020" credited to masks: profit also came from cars, batteries and electronics. Error type: single-cause stretch.
- "In 2020, Tesla Model 3 used NMC batteries": Model 3 used NCA and NCM, and the China-made Model 3 switched to LFP (CATL) in 2020. Error type: partly wrong.
- "Tesla has admitted that BYD batteries are superior": a news clip's framing; Tesla bought some BYD cells for Berlin-built cars, with no such admission. Error type: stretch.
- Being Chinese, BYD "enjoyed an approximate $2,000 to $4,000 subsidy": China's NEV purchase subsidy also covered Tesla's Shanghai-made cars. Error type: misleading attribution.
- China 1-4 tiers: no source; they look built from daily income bands. Error type: unattributed construct.
- "BYD Seal cost $15,270 in China": looks low against list prices (roughly RMB 150,000-180,000 over 2023-25). Check: BYD China price list.

**F. Story bank**
- Real incidents and scenes:
  - Musk laughing, "Have you seen that car?" (2011) [~0%]: hook.
  - Buffett's bet [~6%]; the 2024 reversal, $108B vs $97B [~8%]: twist.
  - Loan from a cousin [~31%]; glove boxes [~42%].
  - Ten years of bad cars: Corolla front, Optra back, doors that do not shut [~53-55%].
  - COVID: 224,000 staff; masks within two weeks [~58-62%].
  - Shanghai Model S fire [~69%]; the nail test [~71%]; Tesla buying BYD cells [~73%].
- Analogies and metaphors:
  - Lay "a carpet all around the world" or "wear shoes?" -> glove box vs whole-factory clean room [~40%]. Exact fit.
  - "The cockroach entrepreneur" [~60%].
  - "A castle of sand" -> the NiCd business [~52%].
  - "A new gangster in town" [~8%]; "David versus Goliath" [~10%].
  - Bricks thrown at you -> build your castle (play on Build Your Dreams) [~97%].
- Worked examples: 260 vs 50 Wh/kg = 5x [~24%]; 3,520 vs 35 million particles = 99.99% cleaner [~39%]; tier sums 758M vs 265M [~88%].
- Twists and knots: quiz "where would you invest your money?" [~28%], opposite choice revealed [~29%], explained [~30%]; "how the hell is that even possible?" (2020 profit) [~59%] closes [~62%]; "how did they beat Tesla?" [~64%] closes after three things [~65-91%].
- Emotion and humour: "Arey bhai, this is a game for rich people" [~22%]; "Bro, Japanese have technology, but China has cheap labor" [~32%]; "if you don't want your legs to get dirty" [~40%].

**G. Language bank**
- "You know, BYD was once a joke" [~1%]
- "In fact, if you look closely" [~4%]
- "And as always, the wise old man was right" [~7%]
- "there's a new gangster in town" [~8%]
- "a classic David versus Goliath story" [~10%]
- "This is a story that dates back to 1995." [~20%]
- "Now, you tell me, guys" [~28%]
- "But, here's the twist." [~32%]
- "I found one story that will blow your mind" [~35%]
- "Obviously wear shoes, right?" [~40%]
- "how the hell is that even possible?" [~59%]
- "He became a cockroach." [~61%]
- "always build a cash cow" [~91%]
- "Sometimes, it's just about simplification." [~96%]

**H. What a copycat would miss**
Before the founder's contrarian choice is revealed, the viewer is made to pick the "obvious" option, so the reveal beats the viewer too; the glove-box story is one concrete object that carries the whole "frugal engineering" idea.

**I. Loophole and fix**
Many precise-looking numbers (two decimals) are wrong or untraceable, and one comparison describes a market where the car is not sold. Rule: decimals are not accuracy; every precise number needs a traceable source row, and any "price in market X" must be checked to exist in that market.

---
## Batch summary (041 to 060)

Counts below are **E** (tallied from the 20 ledgers above, 418 rows, by script). Readings and rules are **I**.

### 1. Source-type table

How to read: one row per ledger claim; "type" is what the source is (said or clearly implied); "attribution" is what the viewer hears on air.

| source type | rows | NAMED | VAGUE | NONE | note |
|---|---|---|---|---|---|
| none (no source said, type not clear) | 111 | 0 | 1 | 110 | biggest single group: a quarter of all claims |
| govt statistic | 47 | 3 | 3 | 41 | almost always implied (WDI-style series, ministry data) |
| news outlet | 39 | 2 | 3 | 34 | mostly unnamed news clips; BBC named once (#052) |
| company filing | 37 | 2 | 2 | 33 | only Huawei annual report (#050) and Meesho DRHP (#058) named |
| founder/official statement | 23 | 12 | 0 | 11 | leader clips (Nixon, Trump, Musk, Huang, Manmohan Singh) |
| documentary | 18 | 0 | 0 | 18 | archival voice-overs used as witnesses |
| law/treaty | 18 | 2 | 0 | 16 | Article 5 (#053), Section 17A (#055) named |
| multilateral | 13 | 1 | 0 | 12 | UN named only for the "worst crisis" label (#045) |
| academic paper | 13 | 0 | 3 | 10 | never named; "research shows", "it was estimated" |
| interview/podcast | 11 | 9 | 0 | 2 | clips of named people |
| own calculation | 11 | 2 | 0 | 9 | 2 "named" = references to the channel's own earlier videos |
| book | 11 | 0 | 2 | 9 | biographies, memoirs, histories: never credited |
| budget/scheme document | 10 | 8 | 0 | 2 | the Budget 2026-27 speech (#051) |
| central bank | 7 | 0 | 0 | 7 | implied only |
| think tank | 7 | 1 | 0 | 6 | TI and WJP named (#055) |
| regulator | 7 | 2 | 3 | 2 | IAEA (#048), FDA (#056) named |
| consultancy/broker report | 7 | 1 | 0 | 6 | Swiss Re named (#059); Blume, Redseer, UBS, McKinsey, BCG implied |
| survey/poll | 5 | 0 | 1 | 4 | KFF, India Skills Report, Ipsos implied |
| parliament answer (incl. committee reports) | 5 | 1 | 1 | 3 | Standing Committee on Urban Development (#057) |
| industry body | 5 | 0 | 0 | 5 | OPEC, SIA, CPCA implied |
| magazine/long-form | 3 | 0 | 1 | 2 | Bloomberg 2016 Simon story implied (#045) |
| audit (CAG) | 3 | 1 | 1 | 1 | CAG Patna report named (#057) |
| court/judgment | 3 | 2 | 0 | 1 | Justice Bhuyan (#055), Delhi High Court (#056) |
| personal experience | 2 | 2 | 0 | 0 | host met Murthy (#043); "days of research" (#048) |
| social media post | 1 | 1 | 0 | 0 | Nithin Kamath quote in a sponsor read (#051) |
| field visit/vox pop | 1 | 0 | 0 | 1 | Jaipur ground reports implied (#057) |
| **total** | **418** | **52 (12%)** | **21 (5%)** | **345 (83%)** | |

Attribution by video (NAMED / VAGUE / NONE): 041 2/1/18; 042 3/2/19; 043 4/1/13; 044 0/1/26; 045 4/1/17; 046 0/0/21; 047 0/0/18; 048 4/1/10; 049 0/2/26; 050 1/0/22; 051 8/0/15; 052 1/1/19; 053 3/2/11; 054 1/0/17; 055 5/1/15; 056 2/4/14; 057 4/0/16; 058 4/1/12; 059 5/0/12; 060 1/3/24.

What this shows (I):
- Think School almost never names its documents on air. Of 52 named attributions, most are people in clips (leaders, founders). Named **documents** appear in only 9 of 20 videos: Budget speech (#051), IAEA (#048), USGS (#053), TI and WJP, Indian Express, Section 17A and a Supreme Court order (#055), Huawei annual report (#050), Meesho DRHP (#058), CAG and a Standing Committee report (#057), Swiss Re (#059), Delhi High Court and FDA (#056).
- Four videos name no document at all: #044, #046, #047, #049 (and #054 names only a clip).
- The strongest-sourced videos are India policy and India business pieces (#055, #057, #058, #051). The weakest are foreign geopolitics and history pieces (#042, #045, #047, #048, #054).
- News and documentary clips (57 rows) do the job a citation would do: the viewer hears a second voice say the claim.

### 2. Top named sources (named 2+ times, or very important once)

| source | used for | real home |
|---|---|---|
| Archival leader and founder clips (Nixon, Clinton, Trump, Musk, Jensen Huang, MBS, Khawaja Asif, A.Q. Khan, Manmohan Singh, Sudha Murty, Deepinder Goyal) | witness voice for the claim just made; hooks | presidential libraries (Nixon, Clinton), White House YouTube, Bloomberg/CBS archives, company event videos |
| News clips (mostly unnamed; BBC once) | proof and pacing every 30-90 seconds | Reuters, AP, BBC, CNBC, Al Jazeera, WION/India Today YouTube channels |
| Union Budget 2026-27 speech | every sector and outlay in #051 | indiabudget.gov.in (speech, Budget at a Glance, annexes) |
| CAG audit report | Patna Smart City project cut (#057) | cag.gov.in (state audit reports, Bihar) |
| Standing Committee on Urban Development | fund allocation and DPR delays (#057) | eparlib.nic.in / loksabha.nic.in committee reports |
| Meesho DRHP | AOV, costs, losses, Valmo (#058), linked for viewers | sebi.gov.in (DRHP/RHP filings) |
| Huawei Annual Report 2023 | government grants (#050) | huawei.com/en/annual-report |
| IAEA | Iran's 60% enrichment (#048) | iaea.org Board of Governors reports (GOV/2025/25) |
| USGS | Arctic oil and gas shares (#053) | USGS Circum-Arctic Resource Appraisal, Fact Sheet 2008-3049 |
| Transparency International and World Justice Project | India's corruption and rule-of-law ranks (#055) | transparency.org CPI; worldjusticeproject.org Rule of Law Index |
| Indian Express investigation | 95% of ED targets from the opposition (#055) | indianexpress.com, Sep 2022 |
| Supreme Court of India (Justice Bhuyan) and Delhi High Court | "caged parrot" (#055); semaglutide injunctions (#056) | main.sci.gov.in judgments; delhihighcourt.nic.in; LiveLaw |
| Swiss Re (with Waymo) | robotaxi safety claims (#059) | waymo.com/safety research papers (Dec 2024) |
| FDA, Australian TGA | drug shortage loophole; safety alerts (#056) | fda.gov drug shortages; tga.gov.au safety alerts |
| The channel's own earlier videos | Plaza Accord (#041), gold history (#045), Venezuela cross-reference (#049) | Think School back catalogue |
| Nithin Kamath (sponsor read) | "one hospitalization away from bankruptcy" (#051, #056) | X posts |

Implied but never named, yet used in many videos (leads for the source atlas): World Bank WDI (#041, #044, #049, #053, #055), company annual reports (#043, #046, #056, #059, #060), SIPRI/FAS (#042, #047), US EIA (#048, #054), OPEC Annual Statistical Bulletin (#052, #054), USGS Mineral Commodity Summaries (#051), OECD (#044), DeepSeek technical reports (#050), Blume Indus Valley report (#058), UBS teardown (#060), McKinsey Global Institute (#057), biographies and memoirs (#042, #043, #046, #052, #055, #060).

### 3. Research-move table

| research move | videos | count |
|---|---|---|
| news or archival clip placed after a claim as proof | all | 20 |
| own arithmetic (per-unit, conversion, ratio, devaluation factor) | 041, 042, 046, 047, 050, 052, 053, 055, 057, 058, 059, 060 | 12 |
| worked example with round hypothetical numbers | 041, 044, 045, 049, 050, 052, 055, 058, 059 | 9 |
| company filing or annual report (2 named, rest implied) | 043, 045, 046, 050, 056, 058, 059, 060 | 8 |
| timeline built from news archives | 042, 045, 047, 048, 052, 054, 059 | 7 |
| twin or peer comparison as a control case | 041, 044, 045, 055, 058, 059, 060 | 7 |
| government document, law or scheme text | 042, 044, 051, 053, 055, 057 | 6 |
| multilateral dataset (WDI, OECD, UNDP, IMF) | 041, 044, 045, 049, 053, 055 | 6 |
| map walkthrough | 042, 047, 048, 050, 053, 054 | 6 |
| book, biography, memoir or business case | 042, 043, 046, 052, 055, 060 | 6 |
| India mirror inside the mechanism (not only at the end) | 041, 050, 052, 054, 055 | 5 |
| steelman or skeptic beat | 047, 051, 057, 058, 059 | 5 |
| technical paper or spec sheet | 048, 050, 059, 060 | 4 |
| academic paper (implied) | 049, 050, 053, 056 | 4 |
| consultancy, VC or broker report (implied) | 051, 057, 058, 060 | 4 |
| regulator or agency report | 048, 053, 056 | 3 |
| investigative journalism or long-read | 045, 052, 055 | 3 |
| inflation adjustment of old money | 042, 047 | 2 |
| court order | 055, 056 | 2 |
| parliament committee report or answer | 055, 057 | 2 |
| income segmentation tiers (India 1/2/3, China 1-4) | 058, 060 | 2 |
| scenario analysis as the ending | 053, 059 | 2 |
| CAG audit | 057 | 1 |
| expert legal vetting credited on air | 055 | 1 |
| creator collaboration (title credit) | 056 | 1 |
| first-hand meeting with the subject | 043 | 1 |
| primary document linked for viewers | 058 | 1 |
| crowdsourcing evidence from viewers | 057 | 1 |
| ad archive artefact | 056 | 1 |
| AI news-scanning tool built by the team (sponsor read: "risk impact analyzer") | 044 | 1 |

### 4. Error-pattern table

| suspect-claim type | videos | count |
|---|---|---|
| wrong date or chronology (incl. effect before cause) | 041, 044, 045, 047, 048, 049, 050, 052, 054, 056, 057, 059, 060 | 13 |
| mixed definitions (nominal vs real, capacity vs output, oil-equivalent vs oil, holding company vs brand, fee vs cost, lean mass vs muscle, breakout vs bomb) | 044, 046, 048, 049, 050, 051, 053, 055, 056, 058 | 10 |
| arithmetic or unit conversion error | 044, 046, 047, 048, 052, 053, 055, 059, 060 | 9 |
| misattribution (wrong actor, category or concept) | 042, 046, 047, 050, 051, 052, 056, 060 | 8 |
| overgeneralisation or exaggeration | 042, 045, 048, 049, 053, 054, 055, 057 | 8 |
| internal inconsistency in one video | 041, 043, 044, 046, 052, 053, 059 | 7 |
| cross-video inconsistency (same fact, different number) | 041/049 (Plaza rate), 050/051 (EDA share), 047/052 (hostages) | 3 pairs |
| rumour, anecdote or contested claim as fact | 042, 045, 046, 047, 054, 056 | 6 |
| outdated fact | 044, 046, 051, 056, 057, 060 | 6 |
| plain wrong fact | 042, 047, 049, 053, 054 | 5 |
| key omission | 047, 048, 053, 054, 060 | 5 |
| vague authority ("stats say", "research shows", "experts estimate", "demographers said", "I read something") | 049, 053, 056, 058, 060 | 5 |
| cherry-picked or invented comparison | 042, 053, 055, 060 | 4 |
| single cause or correlation as cause | 045, 047, 054, 060 | 4 |
| fabricated or dramatised quote | 045, 047, 048 | 3 |
| title promise not kept or headline number unsourced | 041, 052 | 2 |
| possible caption errors (not channel errors) | 042, 043, 045, 046, 047, 048, 049, 051, 053, 059, 060 | 11 |

Biggest load-bearing errors in the batch (I), for Layer 2 first:
1. #053 Empire State Building "6,324 times" (cubic feet read as tonnes, about 35x off).
2. #047 "72,000 crores" for $800M (10x).
3. #042 Pakistan "fifth largest" arsenal, "ahead of UK and France" (it is about 7th).
4. #047 JCPOA "Iran actually stopped nuclear enrichment" (it capped it at 3.67%).
5. #050 MLA "invented" because cables were banned; East Data West started after the bans (it began Feb 2022).
6. #055 ED trial completion vs CPIB conviction, turned into a "99% probability this year".
7. #060 Japan 1995 minimum wage "$189.28" a month; BYD Seal "in the US" (not sold there).
8. #046 Christian Dior SE numbers used as the Dior brand.
9. #054 oil boom (1999-2004) told as happening after the 2007 takeover.
10. #057 "retrofit pivot" (retrofit and SPVs were in the 2015 guidelines).

### 5. Best of the batch

**Best 10 analogies**
1. A hospital with 256 doctors and a receptionist who wakes only the knee doctor -> mixture of experts (#050), with an explicit translation line (doctors = parameters).
2. Lay "a carpet all around the world" or "wear shoes?" -> glove box vs whole-factory clean room (#060).
3. An athlete who feels pain and recovers vs one on painkillers -> Germany adjusting vs France borrowing (#044).
4. Paying a CEO with gift coupons and asking him to repay a cash loan -> MPs' perks vs cash campaign costs (#055).
5. "They sent a team of accountants," not an army -> Saudi buyout of Aramco vs nationalisation (#045).
6. "The most expensive thing to transport is air" -> empty return trucks (#058).
7. Holding sand in tight palms -> controlling a currency (#041).
8. "A nuclear weapon with no security guard" -> a collapsed Pakistan (#042).
9. Greenland as "the toll booth to the future of global trade", seen on a globe from the North Pole (#053).
10. The lion as "a king who starves" -> why bodies hoard calories (#056); runner-up: sanctions as "a vaccine" (#050).

**Best 10 real incidents**
1. Siege of Mecca, 20 Nov 1979, 5:30 am, gates chained shut (#042).
2. The Shah's Persepolis party, Oct 1971: food flown from Paris, ice by military planes (#047).
3. Sudha Murty's savings box, counted on a Thursday morning: ₹10,250 (#043).
4. Bernadette Chirac's gift to Princess Diana, renamed Lady Dior with Diana's blessing (#046).
5. US auto workers smashing a '78 Corolla, "a dollar a hit" (#049).
6. Musk laughing at BYD on Bloomberg in 2011, "Have you seen that car?" (#060).
7. BYD deciding on 31 Jan 2020 to make masks within two weeks (#060).
8. Bonyads turning the Tehran Hilton into the Esteghlal and Pepsi's plant into Zamzam (#052).
9. Nixon on TV, 15 Aug 1971, closing the gold window (#045).
10. The Sathorn Unique tower in Bangkok, 80% built and left as "a rotting, haunted monument" (#041); runner-up: Ajmer's Seven Wonders replica beside Ana Sagar lake (#057).

**Best 15 phrases** (house connectors and turns; counts are across the 20 transcripts)
1. "This is a story that dates back to" (10 videos)
2. "The question is" (43 times, 19 videos)
3. "But you know what?" ("you know what" 78 times, all 20 videos)
4. "So do you realize" ("do you realize" 30 times, 16 videos)
5. "Look at this." (37 times, 16 videos) as the chart cue
6. "Ladies and gentlemen" (opener, 10 videos)
7. "Let's understand this concept with simple hypothetical numbers" (#041)
8. "In simple words" (5 videos)
9. "If this is clear, let's" (3 videos)
10. "Now you tell me guys" (6 videos)
11. "But this begs another question." (3 videos)
12. "on paper. I repeat, on paper." (#059)
13. "That's not planning, that's political Photoshop." (#057)
14. "Now any reasonable skeptic would look at this chain" (#058)
15. "Lesson number one" (6 videos), with maxims like "wealth distribution without wealth creation is suicide" (#054)

### 6. Rules this batch proves

**5 rules for the research skill**
1. **Recompute every number you transform.** Conversions, percentages, ratios and scale comparisons are where the channel breaks most (9 videos: #044, #046, #047, #052, #053, #055, #059, #060, #048). The skill must show the inputs and the arithmetic for each transformed number, and state currency (including S$ vs US$) and nominal vs real.
2. **Lock the definition before the number.** For every figure record entity, metric, unit, category and period: holding company vs brand (#046), fee vs cost and which loss metric (#058), oil-equivalent vs barrels and undiscovered vs proven (#053), capacity vs output (#050), breakout vs bomb (#048), lean mass vs muscle (#056), trial completion vs conviction (#055), nominal USD vs real local currency (#044, #049).
3. **Build a dated timeline table before writing.** Every "after this", "in response" or "because of this" line must match the table. The channel reverses or blurs order in 13 videos (#054, #050, #057, #047, #049, #060, #048 and others). Add the most recent big event before "today" (#048 skipped the June 2025 strikes).
4. **Label contested claims and folklore.** "Secret deals" (#042, #045), famous deal anecdotes (#046 one franc), government promotional resource claims (#054), health-harm claims (#056) and big casualty counts (#052) get "alleged", "claimed by" or "estimate" unless a primary document or the current regulator position confirms them. Quotes must be real quotes, never paraphrase in quote form (#045, #047, #048).
5. **Anchor each video in named primary documents and keep one shared fact table.** The best videos here are the ones with a primary trail (#057 CAG and committee report, #058 DRHP, #055 laws and a court order, #051 budget speech, #050 Huawei annual report). Cite table, page and period for each number; re-check any number reused from an earlier video (EDA share drifts 70-75% to 90%, #050/#051; Plaza rate drifts, #041/#049; a 2011-12 health stat is reused as "every year", #051/#056). Check every India comparison against the Indian body's own documents (RBI #041, India Skills Report #049, Ministry of Mines #057).

**5 rules for the script skill**
1. **Open with a then-vs-now or "has nothing yet is powerful" paradox, then a 3-4 question stack, then the sponsor, then "This is a story that dates back to [year]"; answer the questions in order.** Evidence: #041, #044, #049, #052, #058 (which says "we're going to answer three important questions" and closes them in order), #060.
2. **Teach each mechanism with a toy example in round numbers before the real figure.** Evidence: the forward contract (#041), the coffee maker carried through a whole shock (#044), the stock-backed and zombie loans (#049), the tea arbitrage (#052), the parcel's journey with named people (#058), H100 vs H20 power (#050).
3. **One everyday analogy per hard idea, plus a translation line.** Evidence: hospital and receptionist with "the doctors are the parameters" (#050), carpet vs shoes (#060), Uber of logistics (#058), accountants not armies (#045), athlete and painkillers (#044). Check the analogy is not wrong in a way that misleads (#050 IKEA box, #056 famine-protocol callback).
4. **Plant something early and pay it off later.** A framework recalled to explain the answer (famine protocol, #056), a hypocrisy test asked at the start and answered at the end (#054), a hook number paid off at the end (ran out of humans, #049), a viewer quiz reversed by the founder's choice (#060), a Y2K bookend (#043).
5. **Earn trust with a fair-play beat and a clip after each big claim.** Steelman first (#057), a named skeptic with two risks (#058), "on paper, I repeat, on paper" before the flaw (#059), "Israel is also not wrong" (#047), "We don't know it yet" and "wait and watch" (#051); then follow each claim with a short witness clip (all 20 videos). End with three portable maxims, often aimed at India (#041, #044, #049, #052, #054, #055, #060).

### 7. Other batch observations (I)
- **Sponsor reads are templates.** The same text is reused across videos: Outskill (#047 = #050; #053 = #054 = #059, with the claim switching between "10 million people" and "one lakh professionals"), Odoo (#049 = #052), Neuro (#048 = #055, both claiming "days of research"), Ditto (#051 = #056). The slot always sits right after the question stack. Several reads double as research-credibility claims (#048, #055, #056, #058).
- **The host's name is used as a device.** "Ganesh needs a band-aid" (#050) and the skeptic saying "Ganesh, this looks terrifyingly fragile" (#058).
- **Recurring archetypes and macro events.** Robin Hood nationalisers (#045, #054); "no permanent friends or enemies" (#045, #047); the 1973 oil shock (#044, #046, both "$3 to $12, 300%"); 1979 (#042, #047, #052).
- **India-first topics are better sourced than foreign ones.** The research skill should apply the India-piece standard (primary documents, audits, filings) to foreign geopolitics, where this batch relies on clips and memory.

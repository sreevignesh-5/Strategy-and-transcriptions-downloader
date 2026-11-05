# Think School forensics: videos 121 to 140 (Layer 1)

Reader: Layer 1 agent, 4 Nov 2026. Brief: `docs/skill_build_log/01_forensics_brief.md` (plan: `docs/skill_build_log/00_request_and_plan_2026-11-04.md`).
Input: `ts_split/121.txt` to `140.txt` (YouTube auto-captions, English, no timestamps). Every file was read to the end. Earlier structure notes: `channels/thinkschool/analysis_notes/batch_121-140.md` (structure is not repeated here; this file adds sources, research path, errors and the story bank).

Conventions:
- Positions are `[~N%]` of the transcript text (captions have no timestamps).
- Tags: **E** evidence (a line or count in the transcript), **I** inference (our reading), **X** external fact (only where one quick check from general knowledge was needed to mark a claim; Layer 2 must verify every X with a URL).
- Quotes are under 10 words. "(possible caption error)" means the auto-caption may have misheard a number or name; it is not called a channel error.
- **Views, likes, comments, upload dates:** no Think School data file in the repo has them (the index in `ThinkSchool_Analysis_and_Findings.md` has only number, title, tag, minutes, link). Dates below are estimated from the content (this batch sits around Feb to Jun 2024). Layer 2 can pull views and dates with yt-dlp `--skip-download` metadata.
- Tier: 1 primary, 2 reliable secondary, 3 weak or unnamed. Where the channel names nothing, the tier column shows the tier of the best real home, with "(on air: none)".
- Source type "clip" means a news or archive video clip played on screen; the outlet is almost never named aloud.

---

### 121. How a Poor boy became a Billionaire by selling bags? | Louis Vuitton (RBhy8TvWq3k, est. mid 2024, 23:22, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~1% | LVMH valued at more than $400B | narrator + documentary-style clip | news outlet (clip) | NONE | Euronext market cap; LVMH investor relations (lvmh.com) | 1 (on air: none) |
| ~3% | survived 200 years, 1 Franco-Prussian war, 15 revolutions, 2 world wars, 18 recessions | none | none | NONE | LV brand storytelling (lead: LV "Maison history" page, luxury press) | 3 |
| ~4% | 2007 LV bag $625 / Rs 25,000; 2007-2024 bag +214%, gold +172%, S&P +167% | none, plus a clip ("some who cite this") | news outlet (clip) / own calculation | NONE | LV retail price history trackers (lead: PurseBop / Bagaholicboy price-increase logs); gold: World Gold Council; S&P 500 index history | 3 |
| ~7% | LVMH worth more than Hermes plus parents of Gucci, Prada and next 5 combined | none | own calculation | NONE | market caps on exchange sites (companiesmarketcap.com as a lead) | 2 (on air: none) |
| ~9% | Amitabh Bachchan and Michael Jackson lost fortunes | sponsor read | none | NONE | news archives (sponsor copy) | 3 |
| ~14% | Louis born 1821, mother died at 10, left home at 13, job at 16 with Romain Marechal, 17 years | none | book / company history | NONE | louisvuitton.com Maison history; book "Louis Vuitton: The Birth of Modern Luxury" (Pasols) (lead) | 2 |
| ~18% | 1853: Empress Eugenie becomes client | none | company history | NONE | LV official history | 2 |
| ~21% | Viceroy of Egypt bought LV | none | company history | NONE | LV history (Khedive of Egypt order) (lead) | 2 |
| ~22% | 3 market gaps: heavy pigskin, dome tops (1858), not watertight | none | company history | NONE | LV history; trunk-making histories (lead) | 2 |
| ~28% | steamer trunk: flat top, glued canvas, poplar wood | none | company history | NONE | LV history (Trianon canvas, 1858) | 2 |
| ~34% | 1871 Franco-Prussian war destroyed home and workshop | none | history | NONE | general history; LV history (Asnieres workshop) | 2 |
| ~36% | new shop near Opera, railway station, Le Grand Hotel | none | company history | NONE | LV history (rue Scribe) | 2 |
| ~40% | unpickable lock; Houdini publicly challenged; 134 years later still used | none | company history | NONE | LV history (1886 tumbler lock patent; Houdini challenge) | 2 |
| ~55% | wardrobe trunk "IDL 1901" separating clean and dirty clothes | none (product photos) | company archive images | NONE | LV archive / book "Louis Vuitton: 100 Legendary Trunks" (lead) (possible caption error in the name) | 2 |
| ~63% | early 1900s: labourers 1,000-2,000 francs a year, skilled 2,000-4,000, cars 4,000-30,000 francs | none | none | NONE | French economic history (lead: INSEE historical wage series; auto history books) | 3 |
| ~64% | early cars had no trunk or boot; LV designed front and back trunks, toilet set, picnic set, tool chest, first-aid trunk | none (photos) | company archive images | NONE | LV archive / trunk books (lead) | 2 |
| ~75% | 1908 aero trunk for hot-air balloons | none | company history | NONE | LV history (Aero trunk) | 2 |
| ~79% | Georges died 26 Oct 1936; son Gaston-Louis and son-in-law Henry grew to 100 stores | none | company history | NONE | LV history; Henry Racamier biographies (lead) | 2 |
| ~81% | Arnault clip on "best quality and most elitist product" | archival interview clip | interview | NONE | Arnault TV interviews (lead: CBS / CNBC) | 2 |
| ~84% | Arnault heads 75 luxury brands, third richest man | none | company filing / rich list | NONE | LVMH "75 Maisons" (lvmh.com); Forbes / Bloomberg Billionaires (date-stamped) | 1 |
| ~88% | Rameshwaram Cafe "million dollar company", Cycle agarbatti Rs 1,200 cr, Starbucks billion-dollar | none | none | NONE | Ministry of Corporate Affairs filings via Tofler (lead); news | 3 |
| ~89% | Tony Fadell TED talk on stepping out of habituation | "a TED talk... Tony Fadell" | interview/talk | NAMED | ted.com, "The first secret of great design" (2015) | 1 |
| ~91% | Mary Anderson invented car wipers | named person, no source | history | NAMED (person only) | US patent 743,801 (1903), Google Patents | 1 |
| ~86% | "do simple things in a great way" | "once a great man said" | quote | VAGUE | quote usually credited to Napoleon Hill (lead) | 3 |

**B. Unsourced load-bearing numbers**
- Hook money stat: bag +214% vs gold +172% vs S&P +167% (2007-2024). No source, no index named, no dividend treatment.
- "LVMH bigger than Hermes plus 7 others combined": no date, no market cap figures shown.
- "200 years": the brand was founded in 1854 (X); 200 years is Louis's birth (1821), not the brand.
- 1900s wage vs car price in francs: no source.

**C. Research moves**
- Read the brand's own history and archive imagery (LV site, trunk books) and retold it as 3 problem-solution eras (rail, car, air) (I).
- Built a price-index comparison (bag vs gold vs S&P) from a price tracker plus index data, probably copied from an article (I).
- Converted old money into context (wages vs car prices in francs) (E).
- Used archival interview clips for authority (Arnault) (E).
- Pulled a TED talk and a patent story for the lessons (E).
- Mapped the lesson to Indian brands from personal knowledge (Rameshwaram Cafe, Cycle) (E).

**D. Research path reconstruction**
1. "LVMH market cap vs Hermes Kering Prada" on a market-cap site.
2. "Louis Vuitton bag better investment than gold" news and luxury-finance articles (2007 Speedy price).
3. LV official history page and a biography for the 1821 to 1936 timeline.
4. Trunk archive images (LV site, museum and auction catalogues) for the 3 gaps and the 3 designs.
5. "Louis Vuitton Houdini lock challenge" articles.
6. Early 1900s French wages and car prices (history blogs or books).
7. "Arnault interview" clip search on YouTube.
8. Indian analog brands (Rameshwaram Cafe revenue news, Cycle agarbatti revenue).
9. TED talk search for the habituation lesson; Mary Anderson patent story.

**E. Suspect claims**
- (TOP) "Bag beat gold and S&P, sell at 200% markup" [~4%]: mixes retail list-price rise with resale value; S&P price index ignores dividends; 2007 start is a pre-crash S&P peak (cherry-picked start). Error: mixed definitions plus cherry-picked window. Check: LV Speedy/Neverfull 2007 vs 2024 retail price, total-return S&P 500 (2007-2024), WGC gold price series.
- (TOP) LVMH worth more than Hermes plus 7 rivals combined [~7%]: Hermes alone was worth about half of LVMH in 2024 (X), so "plus seven more" combined is unlikely. Error: stretched comparison. Check: market caps on the video date (Euronext, LSE, HKEX).
- (TOP) "200 years", "15 revolutions, 18 recessions" [~3%]: brand founded 1854 (X); counts have no source. Error: stretched or rumour. Check: LV history page; NBER/French recession lists.
- Empress Eugenie "the nephew of Napoleon Bonaparte" [~19%]: Napoleon III was the nephew; Eugenie was his wife. Error: misattribution (maybe a slip). Check: any encyclopedia entry on Napoleon III.
- Henry as Georges's son-in-law, "100 stores" [~80%]: Henry Racamier was Gaston-Louis's son-in-law, and the big store expansion came after 1977 (X, lead). Error: compressed timeline. Check: LVMH history, Racamier obituary.
- Arnault "third richest man" [~84%]: rank changes month to month (he was first at times in 2024) (X). Error: undated ranking. Check: Forbes real-time list on the upload date.
- Skips the Damier (1888) and Monogram (1896) canvases, the brand's real anti-counterfeit move (X). Error: omission. Check: LV history.

**F. Story bank**
- Incidents: homeless 13-year-old leaves home for Paris [~14%] (hook payoff, emotion); empress becomes client [~18%] (proof of quality); war destroys the workshop and he moves next to the station and Grand Hotel [~34%] (twist: setback becomes better location); Houdini never takes the lock challenge [~42%] (proof); first-aid trunk where you find the item "within 2 seconds" [~70%] (detail that shows obsession); 1908 balloon trunk [~75%] (escalation).
- Analogies: old heavy box suitcases vs today's trolley bags -> steamer trunk revolution [~31%] (exact, very relatable for Indian viewers); "not like an iPhone" you can upgrade yearly -> saturated product [~46%] (good); "top of the pyramid effect" -> aspirational pricing [~58%] (named idea, exact).
- Worked examples: franc wages vs car price [~63%] (shows who could afford cars and LV); "would you pay 2x 3x for this bag?" [~57%] (viewer as rich traveller).
- Twists and knots: "homeless boy built biggest luxury brand" opens [~7%], closes at [~84%]; "what was so special?" opens [~21%], answered by 3 gaps; Arnault left open for a future episode [~83%] (sequel bait).
- Emotion and humour: stepmother ill-treatment [~15%]; "freaking luggage design" awe [~48%].

**G. Language bank**
- "this breaks the question" [~7%]
- "ladies and gentlemen" [~28%] (used 4+ times)
- "just to make this more relatable" [~31%]
- "you know what guys" [~33%]
- "the question over here is" [~45%]
- "here's where the top of the pyramid effect" [~58%]
- "for now it is information overload" [~83%]
- "if this video gets 1 lakh likes" [~84%]
- "greatness my dear friend is a choice" [~95%]
- "in order to make YouTube baba happy" [~99%]

**H. What a copycat would miss**
- Each era of travel (rail, car, balloon) creates a new pain, and the brand solves it before customers ask. The repeated problem-then-design loop is what keeps a 170-year history from feeling like a list (I).

**I. Loophole and fix**
- The hook's investment claim is the weakest and most shareable part, and it is unsourced. Rule: any "X beat gold and the S&P" claim must name the price series, the start and end dates, and use total return; never equate retail price rises with resale returns.

---

### 122. GOLD prices are rising. Is it KILLING the US Dollar? | Geopolitical (cYgufa8c14A, est. Jun 2024, 24:53, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | 20,000 t of gold in Indian households and temples; 21,000 t at ~2% | none | industry body | NONE | World Gold Council (gold.org) India market reports | 1 (on air: none) |
| ~1% | India second-largest gold consumer | none | industry body | NONE | WGC Gold Demand Trends | 1 |
| ~2% | US 8,100 t, Russia 2,332 t; Indian households hold more than US+Germany+Italy+France+Russia combined | none | central bank / multilateral | NONE | WGC "World official gold holdings" (from IMF IFS) | 1 |
| ~3% | Indian market hit $5T, overtook Hong Kong; gold above Rs 70,000 | news clips | news outlet (clip) | NONE | Bloomberg / ET clips (lead); NSE, MCX/IBJA price | 2 |
| ~4% | 6-month returns: Sensex 8.33%, Nifty "99.92%", gold 16.16% | none | own calculation | NONE | BSE/NSE index history; IBJA gold rates (possible caption error: 9.92%) | 1 (on air: none) |
| ~5% | India moved 100 t of gold home from England | none | news / central bank | NONE | RBI statement and news (May 2024) (lead) | 1 |
| ~5% | central bank buying: India 69 t, China 314 t, Poland 130 t (2023), Singapore 125 t, Czech 75 t | none | industry body | NONE | WGC Gold Demand Trends FY2023 central bank table | 1 (on air: none) |
| ~17% | UK debt/GDP 25% (1914), 220% (1920), 270% (1942) | none | govt statistic (historical) | NONE | Bank of England "A millennium of macroeconomic data"; IMF Historical Public Debt Database | 1 (on air: none) |
| ~17% | "America appeared as a land of plenty" | documentary clip | documentary | NONE | archive documentary (lead) | 3 |
| ~22% | US exports $2.4B (1913) to $6.2B (1917) | none | govt statistic | NONE | US Census "Historical Statistics of the United States" | 1 (on air: none) |
| ~24% | US held 75% of world monetary gold; reserves 2,000 t (1910) to ~20,000 t (1940) | graph, no source | govt / multilateral | NONE | WGC historical official holdings; US Treasury gold history | 1 (on air: none) |
| ~26% | Bretton Woods 1944, 44 nations, $35 per ounce | newsreel clip | documentary | NONE | IMF history pages (imf.org) | 1 |
| ~29% | "1 ounce = 28.35 g" | none | own calculation | NONE | troy ounce = 31.1035 g (NIST) | 1 |
| ~42% | 1938 Saudi well found oil after 3 years and 10 wells | documentary clip | documentary | NONE | Saudi Aramco history (Dammam No. 7) | 1 |
| ~44% | Italy bombed Saudi Arabia targeting US facilities | none | history | NONE | 1940 Italian air raid on Dhahran (history sources) | 2 |
| ~47% | 1945 FDR deal: protection for oil sold in dollars | none | history | NONE | US State Dept Office of the Historian (Quincy meeting 1945); 1974 US-Saudi Joint Commission | 1 (on air: none) |
| ~53% | Nixon 1971 speech suspending convertibility | archive clip | documentary | NONE | Nixon "New Economic Policy" speech, 15 Aug 1971 (Nixon Library) | 1 |
| ~52% | US gold 22,000 t (1950) to 10,000 t (1970) | none | govt statistic | NONE | WGC historical holdings | 1 (on air: none) |
| ~60% | US Treasury holdings: Japan $1.1T, China $797B, India $236B | graph | govt statistic | NONE | US Treasury TIC "Major Foreign Holders" table (ticdata.treasury.gov) | 1 (on air: none) |
| ~62% | US froze $300B of Russian assets, "mostly US dollars"; $7B Afghan reserves | none | news | NONE | Reuters/FT; Euroclear disclosures; US Treasury | 2 |
| ~67% | dollar share of reserves 75% (1970) to 59% (2022) | graph | multilateral | NONE | IMF COFER (data.imf.org) | 1 (on air: none) |
| ~70% | US printed ~$1T (2008), $4T (2020), ~$2T (2021); equal to twice India's GDP | chart | central bank | NONE | FRED: M2 (M2SL) or Fed balance sheet (WALCL), measure not said | 1 (on air: none) |
| ~74% | China holds $3.2T reserves | none | central bank | NONE | SAFE China (safe.gov.cn) | 1 |
| ~76% | all the world's gold fits in a 23 m cube | none | industry body | NONE | WGC "How much gold has been mined" | 1 (on air: none) |
| ~81% | 5-year returns: Shanghai 5.87%, Sensex 94.4%, S&P 85.2% | graph | own calculation | NONE | index histories | 1 (on air: none) |
| ~84% | Indian consumers bought 774 t, Chinese 824 t; more than next 10 combined | graph | industry body | NONE | WGC Gold Demand Trends | 1 |
| ~85% | Chinese consumption 641 t (2020) to 959 t (2023) | "according to the World Gold Council" | industry body | NAMED | WGC Gold Demand Trends FY2023 | 1 |
| ~88% | recessions: 1973 S&P "-133%", gold +87%; 2001/2008/2020 S&P -1.8/-37/-1.4%, gold +5/+16.3/+5.6%; 2022 S&P -19.6%, gold -2.1% | graph | own calculation | NONE | S&P and gold annual returns (lead: WGC "Gold as a strategic asset") | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- Hook: 21,000 t Indian gold vs 5 central banks (no source, two different figures 20,000 and 21,000 in the first minute).
- Central bank tonnages for 2023 (one WGC call in the whole video, used only for the Chinese consumer number).
- Every "phase" history number (UK debt, US exports, 75% of gold).
- The recession correlation table, which carries reason 4.

**C. Research moves**
- Pulled World Gold Council demand and holdings tables (E: WGC named once).
- Built a 3-phase dollar history from documentaries and newsreels (Bretton Woods, Saudi oil, Nixon shock) (E: clips).
- Pulled US Treasury TIC holdings and IMF reserve shares (I: charts match those datasets).
- Computed index returns over chosen windows (6 months, 5 years) (E).
- Built two thought experiments: Indonesia paid in Pakistani rupees; burgers per $100 (E).
- Reused the thought experiment later as the callback that proves reason 2 (E).

**D. Research path reconstruction**
1. News peg: "gold all-time high India Rs 70,000", "central banks buying gold 2023".
2. WGC Gold Demand Trends FY2023 for central bank and consumer tonnage.
3. WGC official holdings table for US, Russia; WGC India household estimate.
4. "History of the dollar reserve currency" explainer videos and documentaries (Bretton Woods, petrodollar, Nixon shock).
5. Historical debt and trade data (UK debt/GDP, US exports 1913-17).
6. US Treasury TIC for Treasury holdings by country; IMF COFER for reserve shares.
7. News on frozen Russian and Afghan reserves.
8. FRED charts for money printing.
9. China property crash and Shanghai index returns; WGC China consumer data.
10. Gold vs S&P returns in recessions (a WGC or finance-blog chart).
11. Personal-finance close (SIP advice).

**E. Suspect claims**
- (TOP) Central bank tonnages [~5%]: WGC FY2023 shows China about 225 t, Singapore about 77 t, Czech about 19 t, India about 16 t, Poland 130 t (X, check). Only Poland fits. Error: mixed time windows or wrong numbers. Check: WGC Gold Demand Trends Full Year 2023, central banks table.
- (TOP) 1945 Roosevelt deal "sell oil in dollars" [~47%]: the 1945 Quincy meeting was about security and oil access; the dollar-pricing arrangement is usually dated to 1974 (Nixon, Kissinger, Treasury Secretary Simon) (X). Error: conflated dates. Check: Office of the Historian (history.state.gov), 1974 US-Saudi agreements.
- (TOP) Recession table [~88%]: "S&P down 133%" is impossible (possible caption error, real 1973-74 fall about 48%); 2020 and 2001 windows are not defined; 2020 gold rose about 25% in the calendar year (X). Error: undefined windows, cherry-picked. Check: annual S&P total returns and LBMA gold price by year.
- "1 ounce = 28.35 g" [~29%]: gold uses the troy ounce, 31.1 g (X). Error: wrong unit. Check: NIST unit tables.
- "Frozen $300B mostly in US dollars across the West" [~62%]: most immobilised Russian central bank assets sit in Europe, largely at Euroclear, mainly in euros (X, check). Error: misattribution. Check: Euroclear annual report; Reuters explainers.
- Chinese consumer 824 t vs 959 t (2023) in the same segment [~84%]: two different figures, probably two different years or definitions. Error: internal inconsistency. Check: WGC China jewellery plus bar and coin, 2022 and 2023.
- "Money printed 2020+2021 = twice India's GDP" [~71%]: measure not defined (M2 growth vs Fed balance sheet). Error: undefined metric. Check: FRED M2SL and WALCL changes.
- UK debt 270% in 1942 [~17%]: the WWII peak came around 1946-47 (X, lead). Error: wrong date. Check: Bank of England millennium dataset.

**F. Story bank**
- Incidents: India flying 100 t of gold home from England [~5%] (hook, pride); Saudi oil found after 3 years and 10 dry wells [~42%] (scene); Italy bombing Saudi oil sites [~44%] (why Saudis needed protection); FDR meets the Saudi king [~47%]; Nixon's TV speech [~53%] (archive emotion); US freezing Russian and Afghan reserves [~62%] (why now).
- Analogies: "American dream is a home, Indian dream is gold" [~0%] (exact); Indonesia paid in Pakistani rupees -> why a trusted reserve currency matters [~30%] (strong, later reused); burgers per $100 -> inflation [~72%] (simple); Mumbai flat Rs 1 cr falls to Rs 70 lakh -> Chinese household mindset [~82%] (exact and local); 23 m cube -> gold scarcity [~76%].
- Worked examples: $35 per ounce peg [~29%]; Chinese reserves losing value when the US prints [~74%].
- Twists and knots: "why are central banks suddenly buying gold?" opens [~6%], closes with 5 reasons [~60-93%]; "why can't they trust Pakistan?" opens [~30%], callback closes at [~73%] ("that is exactly what the US is doing").
- Emotion: Indian pride in household gold (hook); fear of reserves being seized (reason 1).

**G. Language bank**
- "the million dollar question over here is" [~6%]
- "let's start from the very basics" [~14%]
- "I repeat the United States had 75%" [~24%]
- "if this is very very clear to you" [~39%]
- "the love affair of the US dollar with oil" [~39%]
- "dollar became the dollar Mafia" [~51%]
- "long story short" [~53%]
- "here's why ladies and gentlemen" [~74%]
- "now you tell me" [~83%]
- "trust me this is the best and simplest suggestion" [~98%]

**H. What a copycat would miss**
- The Pakistan-rupee thought experiment is planted in phase 1 and paid off in reason 2. One planted story makes a 5-reason list feel like one argument (I).

**I. Loophole and fix**
- Numbers are pulled from several years and windows without labels, and history is compressed (1945 vs 1974). Rule: every tonnage and return carries its year and window on screen; any "deal that made the dollar" claim must cite the dated primary record (Office of the Historian, Treasury archives).

---

### 123. How BJP's Genius marketing strategy turned it into a political superpower in India? | Case study (fPsvjCjvC6Q, est. Jun 2024, 37:05, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | NDA won third term | TV news clips | news outlet (clip) | NONE | Election Commission results (results.eci.gov.in) | 1 |
| ~2% | 1984: Congress 404 seats, BJP 2 | seat graph | govt statistic | NONE | ECI statistical reports (eci.gov.in) | 1 (on air: none) |
| ~10% | Nehru PM 17 years, Indira 1966-77; 28 of 30 years | none | history / own calculation | NONE | PM list (pmindia.gov.in) | 1 |
| ~11% | Congress never below 250 till 1971; 4 of 5 times above 350; 1977 about 150 | seat graph | govt statistic | NONE | ECI statistical reports | 1 |
| ~13% | 1971 war, Bangladesh refugees | archive clips | documentary | NONE | news archives | 2 |
| ~16% | 1973 oil $2.9 to $16 a barrel; "300%" vs Ukraine-war 30% | clip + narrator | history / own calculation | NONE | EIA / BP Statistical Review historical oil prices | 1 (on air: none) |
| ~18% | India inflation 0 to 25% in 1974 | graph | govt statistic | NONE | RBI Handbook of Statistics (WPI/CPI history), dbie.rbi.org.in | 1 (on air: none) |
| ~19% | grain imports in 1960s-70s | graph | govt statistic | NONE | FAO / Ministry of Agriculture history | 1 |
| ~20% | Gujarat assembly dissolved March 1974; Modi, 24, part of protest | none | history / biography | NONE | Navnirman Andolan histories; Modi biographies (lead) | 2 |
| ~22% | 12 June 1975 Allahabad HC conviction; 6-year bar; 21-month Emergency | none | court/judgment | NONE | State of UP v Raj Narain judgment (Allahabad HC 1975) | 1 (on air: none) |
| ~24% | 1.4 lakh arrested; clip: 34,988 under MISA, 75,000+ others | narrator + clip | govt inquiry | NONE | Shah Commission of Inquiry report (1978) (lead) (clip numbers partly garbled) | 1 (on air: none) |
| ~26% | Bharatiya Jana Sangh since 1951 | none | history | NONE | party histories | 2 |
| ~28% | 1977: Janata 295, Congress 154; 1980 Congress 353 | seat graph | govt statistic | NONE | ECI | 1 |
| ~31% | 1979 "Arab Israeli war" caused second oil shock, $20 to $40; inflation "177%" | narrator + US news clip | history | NONE | EIA history; RBI inflation series (possible caption error: 17.7%) | 1 (on air: none) |
| ~36% | Indira assassinated 31 Oct 1984; anti-Sikh riots | archive clip | news outlet (clip) | NONE | Nanavati Commission report (riots) | 1 |
| ~41% | Bhopal: clip 4,000 dead, 40 t gas, 10,000+ later; narrator 16,000 dead, 5 lakh hurt | clip + narrator | news / govt | NONE | MP govt affidavit and Supreme Court records; ICMR studies | 1 (on air: none) |
| ~43% | Union Carbide CEO got bail in hours and left India | none | news | NONE | news archives, Dec 1984; later court records (lead) | 2 |
| ~44% | Congress lost assemblies in Punjab, Assam, Karnataka, AP, West Bengal, Tamil Nadu a year later | none | govt statistic | NONE | ECI state election reports 1985-87 | 1 (on air: none) |
| ~46% | Shah Bano 1985; Muslim Women Act 1986 | none | court/judgment / parliament | NONE | Mohd. Ahmed Khan v Shah Bano Begum (1985) SCC; Muslim Women (Protection of Rights on Divorce) Act 1986 (indiacode.nic.in) | 1 (on air: none) |
| ~49% | Kashmir 1987 election rigging ("no proofs") | none | none | VAGUE | election histories, news archives | 2 |
| ~50% | Rajiv opened the Ram temple locks | none | court/judgment | NONE | Faizabad district court order, 1 Feb 1986 | 1 (on air: none) |
| ~52% | 1989 Congress 197, BJP 85; 1991 Congress 244, BJP 120 | seat graph | govt statistic | NONE | ECI | 1 |
| ~55% | Rath Yatra Somnath to Ayodhya; Ekta Yatra Kanyakumari to Lal Chowk | archive clips | news | NONE | news archives (1990, 1991-92) | 2 |
| ~57% | RSS as BJP's "HR department"; leaders list incl. Yogi Adityanath | none | own framing | NONE | party biographies | 3 |
| ~62% | 1991: 687 million Hindus, 101 million Muslims | none | govt statistic | NONE | Census of India 1991 religion tables (censusindia.gov.in) | 1 (on air: none) |
| ~67% | 1996: BJP 161, Congress 140; Vajpayee 13 days; Gowda, Gujral governments fall | none | govt statistic | NONE | ECI; Lok Sabha records | 1 |
| ~69% | 1998: BJP 182, Congress 141; Pokhran 5 tests | seat graph + archive clip | govt statistic / news | NONE | ECI; PIB / DAE statement (May 1998) | 1 |
| ~71% | 1999 AIADMK withdrew, lost by one vote | archive clip | parliament | NONE | Lok Sabha debates, 17 Apr 1999 | 1 |
| ~74% | Kargil May-July 1999, 200,000 troops; won in under 90 days | archive clip | news | NONE | Kargil Review Committee report (lead) | 1 |
| ~79% | 1999: BJP 182, Congress 114 | seat graph | govt statistic | NONE | ECI | 1 |
| ~81% | Vajpayee: NPS, Golden Quadrilateral, telecom policy, GDP growth 6-8% | none | govt statistic | NONE | MoSPI GDP series; NHAI; DoT NTP-1999 | 1 (on air: none) |
| ~85% | 2004 India Shining vs Congress counter campaign; clip of "Congress vice president" Rahul Gandhi | TV clip | news outlet (clip) | NONE | news archives (clip is likely from 2013, see E) | 2 |
| ~87% | BJP had 4 presidents 1998-2004 | none | history | NONE | BJP party records | 2 |
| ~97% | "our detailed BJP report card" says BJP did a phenomenal job | own earlier episode | own back catalogue | NAMED (self) | Think School BJP report card video | 3 |

**B. Unsourced load-bearing numbers**
- Every seat count (the whole spine) is shown as a graph with no source line; the numbers are right in most checks I can do from memory, but the ECI is never named.
- 1.4 lakh Emergency arrests; 16,000 Bhopal deaths; inflation figures; Vajpayee-era 6-8% growth.
- The 687M vs 101M census split that carries the "unite the majority" thesis.

**C. Research moves**
- Built a 40-year timeline from election results plus archive news clips (E: about 25 clips).
- Applied the channel's own SAP framework from an earlier AAP episode (E).
- Pulled one census table (1991 religion) to quantify the strategy (E).
- Used oil-price and inflation history to explain anti-incumbency (E).
- Used an Indian-current-events analogy for an old event (26/11 convict walking free) (E).
- Closed with a self-reference to the channel's BJP report card (E).

**D. Research path reconstruction**
1. News peg: 2024 results.
2. ECI Lok Sabha results 1952-2019 for the seat graph.
3. Wikipedia-style histories of the 1970s: 1971 war, 1973 oil shock, Navnirman, JP movement, Emergency.
4. Emergency arrest numbers (Shah Commission via news articles).
5. Janata Party and BJP founding (party histories).
6. 1984 assassination and Bhopal (news archives, BBC clips).
7. Rajiv-era events: Bofors, Shah Bano, Kashmir 1987, Ayodhya locks.
8. Census 1991 religion data.
9. 1996-99 government instability, Pokhran, Kargil clips.
10. 2004 India Shining campaign, 2014 Modi wave clips.
11. Own SAP framework and report-card episode for lessons.

**E. Suspect claims**
- (TOP) 1979 oil shock "because another Arab Israeli war broke out" [~31%]: the 1979 shock followed the Iranian Revolution, not an Arab-Israeli war (X). Error: wrong cause. Check: EIA or Federal Reserve History "Oil Shock of 1978-79".
- (TOP) Omission of the 1992 Babri demolition and 2002 Gujarat riots in a 37-minute history of BJP's rise, and no mention that BJP fell to 240 seats (below majority) in the 2024 result used as the hook (X). Error: one-sided omission. Check: ECI 2024 results; standard histories.
- (TOP) Congress "lost assembly elections" in 6 named states a year later [~44%]: West Bengal had a Left government since 1977 and Tamil Nadu's 1984-85 vote went to the AIADMK-Congress alliance (X, check). Error: stretched list. Check: ECI state results 1985-87.
- 1973 oil "$2.9 to $16" [~16%]: the commonly cited jump is about $3 to about $12 (X, check). Error: wrong number. Check: EIA historical crude prices.
- Family planning operations placed before the 1974 protests [~19%]: the forced sterilisation drive is mostly dated to the Emergency (1976) (X). Error: chronology. Check: Shah Commission report.
- Rath Yatra placed after the 1991 election [~55%]: it ran in 1990 (X). Error: chronology.
- "Rajiv wanted to please the Muslim majority" [~48%]: slip for minority. Error: misspeak (caption can be right; the speaker slipped).
- Rahul Gandhi clip as "Congress vice president" used for the 2004 campaign [~85%]: he became vice president in 2013 (X). Error: archive clip from the wrong year. Check: clip source date.
- Yogi Adityanath listed as an RSS-nurtured leader [~57%]: his base is the Gorakhnath Math and Hindu Yuva Vahini (X, lead). Error: misattribution.
- Ukraine war "could have finished in just 3 months" without NATO [~78%]: counterfactual stated as fact. Error: opinion as fact.
- "GDP growth touched 6 to 8% in his tenure" [~82%]: 8% was only one year (2003-04); the average was lower (X, check). Error: cherry-picked peak. Check: MoSPI back series.
- Bhopal 4,000 vs 10,000 vs 16,000 deaths [~41-43%]: three numbers, three definitions (immediate, months, long term). Error: mixed definitions.

**F. Story bank**
- Incidents: 2 seats vs 404 [~2%] (hook paradox); a 24-year-old Modi in the Gujarat protest [~21%] (foreshadowing); Emergency arrests incl. Advani and Vajpayee [~24%] (emotion); Indira's assassination [~36%]; Union Carbide CEO leaves on bail [~43%] (anger); Shah Bano [~46%] (turning point); Rath Yatra and the tricolour at Lal Chowk [~55%] (amplification); Vajpayee's 13-day government and the one-vote loss [~67-71%] (drama); Pokhran and Kargil [~70-74%] (leadership proof); India Shining failure [~83%] (twist).
- Analogies: BJP as a "political startup" [~4%] (frame for the whole video); RSS as BJP's "HR department" [~57%] (memorable, leaky); Bhopal CEO leaving is like a 26/11 convict walking out [~43%] (exact emotion, leaky facts); India Shining is like selling an AC to a villager with no electricity [~85%] (exact).
- Worked examples: oil up 30% (2022) vs 300% (1973) to scale the shock [~17%]; 687M Hindus vs 101M Muslims to show why majority mobilisation was hard [~62%].
- Twists and knots: "how did 2 seats become 303?" opens [~4%], closes at 2014 [~92%]; "what happened between 1971 and 1977?" opens [~12%], closes with 3 reasons; "Janata won, so why did Congress return?" [~29%], closes [~33%]; 1999 stable government, then the 2004 loss twist [~82%].
- Emotion: "people were hungry and angry" repeated [~19%, ~32%].

**G. Language bank**
- "political startup" [~4%]
- "as students of business" [~5%]
- "something crazy must have happened" [~12%]
- "people were hungry and angry" [~19%]
- "cherry on the cake" [~31%]
- "it's a long story for another case study" [~36%]
- "but but but" [~82%]
- "this is the power of relatability in politics" [~87%]
- "I repeat four decades" [~95%]
- "what remains to be seen is" [~97%]

**H. What a copycat would miss**
- A named framework (SAP) turns 40 years of events into 3 repeated beats, applied twice (1989-99 and 2014). The second pass is fast because the viewer already knows the frame (I).

**I. Loophole and fix**
- Political history told only from the winner's side, with key omissions and a wrong cause for the 1979 shock. Rule: for any party or leader story, list the 5 most cited controversies and either cover them or say plainly why they are out of scope; source every seat count to ECI on screen.

---

### 124. How MBAs failed Boeing? | Business Case study (AnOqz5TsumU, est. Apr 2024, 27:52, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~1% | 2 crashes, 346 dead (Lion Air, Ethiopian) | TV clips | news outlet (clip) | NONE | KNKT (Indonesia) and EAIB (Ethiopia) final reports; NTSB | 1 (on air: none) |
| ~3% | Jan door plug blow-out, loose bolts, a tyre fell off, a fuel leak | clips | news outlet (clip) | NONE | NTSB preliminary report on Alaska 1282 (Jan 2024); FAA statements | 1 (on air: none) |
| ~5% | 970 "cases" in 10 years; Boeing on verge of bankruptcy | none | none | NONE | Aviation Safety Network / NTSB CAROL database (lead; "cases" undefined) | 3 |
| ~8% | "If it's not Boeing, I'm not going" | archive clip | interview | NONE | popular saying, news archives | 3 |
| ~17% | product-driven vs business-driven businesses | "my billionaire guests have told me at the podcast" | interview/podcast | VAGUE (own podcast) | Think School podcast episodes (lead) | 3 |
| ~19% | Apple 1976-85: months on plastic casing, perfect manual, Apple II double competitors' price | none | book | NONE | Walter Isaacson, "Steve Jobs" (2011) (lead) | 2 |
| ~23% | iPhone launch Jan 2007, ship June; Jobs tells Cook to change the screen | none (dramatised dialogue) | book / news | NONE | NYT, 21 Jan 2012, "How the U.S. Lost Out on iPhone Work"; Isaacson biography | 2 |
| ~29% | found a factory in China, hired 8,700 engineers | none | news | NONE | same NYT 2012 article (8,700 industrial engineers in China) | 2 |
| ~31% | Jobs called Corning's CEO; Gorilla Glass | documentary clip | documentary | NONE | Isaacson biography; Corning history page | 2 |
| ~32% | glass switched in 150 days; 1.4M iPhones shipped; 200M sold 4 years later | none | company filing | NONE | Apple 10-K FY2007-FY2011 unit sales | 1 (on air: none) |
| ~40% | Boeing founded 1916, Navy planes, first airliner 1933, 707 in 1958 | documentary clips | documentary | NONE | boeing.com history pages | 1 |
| ~43% | 1970s specs: A300 247 pax/4,600 mi; DC-10 220/3,800; TriStar 400/4,600; 747 460/9,200 mi | none | company spec sheets | NONE | manufacturer spec sheets; Jane's All the World's Aircraft (lead) | 2 (on air: none) |
| ~46% | 1965: revenue $2B, put $1B+ into 747; 28 months, 4,500 engineers | archive clip + narrator | company history | NONE | Boeing history; Joe Sutter's memoir "747" (lead) | 2 |
| ~52% | 787 cost $32B = 12.54x Reliance profit, 8.38x Tata Motors profit | none | own calculation | NONE | Seattle Times 787 cost estimates; Reliance and Tata Motors results (bseindia.com) | 2 (on air: none) |
| ~53% | 1,100 planes to break even; India fleet 771 (Dec 2023) | none | own calculation | NONE | analyst estimates (lead); DGCA fleet data / CAPA India (lead) | 2 |
| ~58% | stock 1975-95: $0.4 to $18 (+4,400%); revenue figures garbled | none | company filing | NONE | Boeing 10-Ks; split-adjusted price history (possible caption error in revenue) | 1 (on air: none) |
| ~61% | 1996 market share: Boeing 53%, Airbus 18%, McDonnell Douglas 19% | none | none | NONE | Airbus / Boeing order books 1996 (lead) | 2 (on air: none) |
| ~62% | Boeing bought McDonnell Douglas for $13B; Harry Stonecipher became president and COO | none | company filing / news | NONE | Boeing press release 1996-97; NYT archive | 1 |
| ~65% | Japanese firms built 35% of 787 structure; Alenia did fuselage sections | none | news | NONE | Boeing 787 supplier list; Seattle Times | 2 |
| ~68% | outsourced 70% to 50+ partners; budget $8-20B to $32B | none | news / academic | NONE | Seattle Times; HBR / academic case on 787 supply chain (lead) | 2 |
| ~71% | 50,000 layoffs 1999-2003; clips on 12,000 job cuts and Machinists strike | clips | news outlet (clip) | NONE | news archives (clips from 2020 and 2008) | 2 |
| ~73% | $61B buybacks 1998-2018 = 81.8% of profits | none | company filing | NONE | Boeing 10-K cash flow statements (sec.gov) | 1 (on air: none) |
| ~76% | HQ moved "20,000 miles" from commercial division | none | news | NONE | Boeing 2001 move Seattle to Chicago (about 1,700 miles) | 2 |
| ~78% | American Airlines bought only Boeing for 15 years, then Airbus in 2011 | none | news | NONE | AA order press release, July 2011 | 1 (on air: none) |
| ~80% | $2.5B 737 MAX vs $20B new plane | none | news | NONE | Seattle Times / Bloomberg investigations (lead) | 2 |
| ~84% | certification 5-9 years; "Federal Aviation Association" | none | regulator | NONE | FAA (Administration) | 1 |
| ~88% | Lion Air sensor pushed nose down 26 times, 10 minutes | "a report on Lion aircraft" | regulator / investigation | VAGUE | KNKT final report on PK-LQP, Oct 2019 | 1 |
| ~92% | stock down 49% in 5 years | none | own calculation | NONE | NYSE price history | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- Hook: "970 cases in 10 years" and "verge of bankruptcy" (no source, no definition).
- Payoff numbers: $61B buybacks at 81.8% of profits; 70% outsourced; $2.5B vs $20B.
- The relatability conversions (12.54x Reliance profit, 1.4x India's fleet).

**C. Research moves**
- Taught a framework first (product-driven vs business-driven) with Apple stories from a biography and a NYT investigation (I).
- Built a Boeing timeline from the company's own history and documentaries (E: clips).
- Compared 4 competing 1970s jets on two specs (E).
- Converted a dollar cost into Indian company profits and Indian fleet size (E: own calculation).
- Read investigation material on MCAS (E: "a report on Lion aircraft").
- Explained EPS buyback maths with a $100 / 100 shares toy example (E).

**D. Research path reconstruction**
1. News peg: Jan 2024 Alaska door plug and follow-on incidents.
2. Long-form pieces "how Boeing lost its way" (The Atlantic, Seattle Times, documentaries such as "Downfall").
3. Apple product-obsession stories (Isaacson; NYT iPhone glass article).
4. Boeing history pages and 747 documentary for the "billion dollar bet".
5. Aircraft spec comparison tables.
6. 787 cost and break-even estimates; Indian fleet size (DGCA/CAPA); Reliance and Tata Motors profits for conversion.
7. McDonnell Douglas merger history.
8. Boeing buyback totals from 10-Ks or an analysis article.
9. 737 MAX and MCAS explainers; KNKT report.
10. Stock price fall; lessons.

**E. Suspect claims**
- (TOP) "MBAs failed Boeing" (title thesis): the CEO during both MAX crashes, Dennis Muilenburg, was an aerospace engineer (X). The culture shift is usually traced to the merger and finance-led leadership, not MBA degrees. Error: label as cause (oversimplified causation). Check: Boeing leadership bios; Seattle Times and Bloomberg investigations.
- (TOP) "12.54x the profit of Reliance" [~52%]: $32B / 12.54 = about $2.55B, which looks like one quarter of Reliance profit, while 8.38x Tata Motors fits a full year (I: quarter vs year mix). Error: mixed units. Check: Reliance and Tata Motors FY24 annual net profit on bseindia.com.
- (TOP) "970 cases in 10 years" and "verge of bankruptcy" [~5%, ~92%]: undefined count; Boeing was strained but not near bankruptcy in early 2024 (X). Error: unsourced and stretched. Check: Aviation Safety Network database query; Boeing 10-K 2023 liquidity.
- iPhone glass story [~23-32%]: blends the NYT 2012 account (Chinese factory, 8,700 engineers) with the Isaacson account (Jobs calls Corning's CEO, Wendell Weeks) and adds dialogue with Tim Cook (X). Error: conflation plus dramatised quotes. Check: both sources side by side.
- 747 range "9,200 miles" [~44%]: 747-100 range is about 9,800 km (about 6,100 miles) (X). Error: wrong unit (km read as miles). Check: Boeing 747 spec sheet.
- 1996 market shares Boeing 53 / Airbus 18 / MD 19 [~61%]: Airbus was much larger than MD by 1996 (X, check). Error: wrong numbers. Check: 1996 order and delivery shares.
- HQ "20,000 miles" away [~76%]: Seattle to Chicago is about 1,700 miles (X). Error: wrong number (or caption error).
- Tyre falling off listed as a Boeing failure [~3%]: wheel loss is often airline maintenance, not manufacturing (I). Error: misattribution.
- Clips of "12,000 US jobs" (2020) and the Machinists strike (2008) used for 1999-2003 layoffs [~71%]: wrong-year clips (I). Error: archive clip misuse.
- "Federal Aviation Association" [~84%]: Administration. Error: wrong name.
- "80 years" in the hook vs "70 years" at [~56%]: internal inconsistency.

**F. Story bank**
- Incidents: Alaska door plug, imagined fuel leak at 30,000 ft [~3-4%] (fear hook); Jobs vs Cook backstage on scratched screens [~25%] (product obsession); Gorilla Glass found in weeks [~30%]; 747 "billion dollar bet" with more than half of revenue [~46%]; Harry Stonecipher becoming COO of the buyer [~62%] (twist: small company runs big one); American Airlines' first Airbus order (2011) [~78%] (wake-up call); MCAS pushing the nose down 26 times [~88%] (tragedy).
- Analogies: US firms outsourcing to India to win Indian clients -> Boeing outsourcing to Japan for ANA/JAL orders [~66%] (exact, local); "the small Company CEO became the head" of the big one [~62%] (plain-language reversal).
- Worked examples: EPS with $100 profit and 100 shares, then 50 [~74%] (clean); $32B vs Reliance and Tata Motors profits [~52%]; 1,100 planes vs India's 771 [~53%].
- Twists and knots: "one big mistake" opens [~10%], named only at [~61%] (merger) and [~80%] (MAX shortcut); "how did trusted Boeing become a failure?" closes at [~92%].
- Emotion and humour: Paytm sponsor "change nahi hai" 90s nostalgia [~13%]; "bro what are you saying" objection voice [~19%]; sarcasm "healthy business practice" [~73%].

**G. Language bank**
- "you need to watch this episode very very carefully" [~0%]
- "scary as hell right" [~4%]
- "I mean the multi-billion dollar question" [~7%]
- "listen to these lines very very carefully" [~18%]
- "bro what are you saying" [~19%]
- "Steve Jobs said no means no" [~35%]
- "you know how much money that is" [~52%]
- "I repeat 70%" [~68%]
- "this is where the problem started" [~62%]
- "thin line between cost cutting and compromise" [~98%]

**H. What a copycat would miss**
- The framework is taught with a different company (Apple) before Boeing appears, so the viewer judges Boeing with a lens they already hold. The 747 bet (50% of revenue) is then set against the MAX shortcut (81% of profit to buybacks) as a mirror pair (I).

**I. Loophole and fix**
- Strong narrative, weak sourcing: the hook number is undefined, the conversion mixes a quarter with a year, and the title's villain (MBAs) is not proven. Rule: every relatability conversion must use the same period on both sides (annual vs annual), and a title's causal claim must be backed by at least one named primary or investigative source.

---

### 125. Blinkit's Genius Strategy that stunned Amazon | Business Case Study (OGs2YsqvWDg, est. Jun 2024, 28:07, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~1% | Blinkit about 40-50% of Zomato's size; could beat Zomato in months | TV analyst clip | news outlet (clip) | NONE | CNBC-TV18 / ET Now analyst segments (lead) | 2 |
| ~3% | 2022 Think School video on Dunzo and Zepto unit economics | own earlier episode | own back catalogue | NAMED (self) | Think School 2022 quick-commerce video | 3 |
| ~5% | Bombay Shaving Co sold more on Blinkit than Amazon one day; 0% to 10% to 100%+ | "LinkedIn post by Shantanu Deshpande" | social media post (founder) | NAMED | linkedin.com post by Shantanu Deshpande (2024) | 3 |
| ~16% | dark store setup Rs 25-40 lakh, 2,000-2,500 sq ft, 34 staff, AOV Rs 350-400, gross margin 15-20% (2022) | "according to this Economic Times article" | news outlet | NAMED | economictimes.indiatimes.com (2022 dark-store economics piece) | 2 |
| ~21% | rider Rs 25-35k a month, 20-30 deliveries a day; Rs 40 per delivery | none | own calculation (assumption) | NONE | news and rider surveys (lead) | 3 |
| ~24% | a Mumbai dark store touched 600 orders a day | "according to Moneycontrol Pro's research" | news outlet | NAMED | moneycontrol.com/pro (2022) | 2 |
| ~27% | DMart gross margin 16% | none | company filing | NONE | Avenue Supermarts annual report (bseindia.com) | 1 (on air: none) |
| ~33% | AOV: Zepto 450-500, Instamart 500-550, BB Now 500, Blinkit Rs 635 | "if you see this picture" | company filing / news | VAGUE | Zomato Q4FY24 shareholder letter (Blinkit AOV); news for others | 1 |
| ~35% | 3 C's of e-commerce: convenience, cost, catalog | none | framework (own or borrowed) | NONE | common e-commerce framing (lead) | 3 |
| ~38% | potatoes Rs 30 at DMart vs Rs 40 on Blinkit; mom's objection | personal experience | personal experience | NAMED (mom) | own | 3 |
| ~39% | "spoke to hundreds of other people" | own polling | survey/poll (informal) | VAGUE | none (no sample shown) | 3 |
| ~40% | India 1 / 2 / 3: 30M households, 300M people at $3,000, 1B at $1,000; Mexico, Indonesia, Sub-Saharan Africa | "this Blume Ventures report" | consultancy / VC report | NAMED | Blume Ventures Indus Valley Annual Report 2024 (indusvalleyannualreport.com) | 2 |
| ~43% | India 1 consumes 89% of beauty, 70% of dining, 79% of F&B; 120M people consume 3x the rest | chart | VC report | VAGUE (implied Blume) | Blume Indus Valley report charts | 2 |
| ~45% | iPhone India revenue to beat HUL's whole portfolio in 2024 | graph | VC report / company filings | VAGUE | Apple India RoC filing (via Tofler) vs HUL annual report | 1 (on air: none) |
| ~55% | Amul milk Rs 70 on Amazon vs Rs 80 on Blinkit; Thums Up Rs 38 vs Rs 45; car charger Rs 377 vs Rs 449 | screenshots | field check (app prices) | NAMED (apps) | own app screenshots (one day) | 3 |
| ~62% | low-performing dark store gets 1,000-1,200 orders a day; Blinkit average 1,400 | "when we spoke to our ground sources" | field visit / interview | VAGUE | unnamed operators | 3 |
| ~64% | Blinkit per-order revenue Rs 115, cost Rs 100, contribution Rs 15 (2.4%) | "a financial report from JM Financial" | broker report | NAMED | JM Financial institutional equities report on Zomato (2024) | 2 |

**B. Unsourced load-bearing numbers**
- The Rs 40 delivery cost and Rs 18,000 packer salary that make the 2022 store "cash burning" are assumptions.
- The 2022 thesis maths (Rs 550 AOV is the sweet spot) rests on assumed costs.
- "120M people consume 3x the rest of 1.3B combined": a chart reading, not a stated figure.

**C. Research moves**
- Thesis tracking: re-ran the channel's own 2022 unit economics with new data (E).
- Used a founder's LinkedIn post as fresh proof of the shift (E).
- Pulled numbers from ET and Moneycontrol Pro articles (E).
- Took the India 1/2/3 segmentation from the Blume report (E).
- Did a live price check on two apps (E).
- Called "ground sources" for orders per store (E).
- Copied a broker's unit-economics table and re-explained it per order (E).
- Taught fixed vs variable cost and contribution margin with toy numbers (E).

**D. Research path reconstruction**
1. Re-watch own 2022 Dunzo/Zepto episode and its maths.
2. LinkedIn search: founders on quick-commerce share (Shantanu Deshpande post).
3. ET article on dark-store setup cost and staffing.
4. Moneycontrol Pro on orders per day per store.
5. Zomato quarterly shareholder letter for Blinkit AOV and news for rivals' AOV.
6. Blume Indus Valley Annual Report 2024 for India 1/2/3 and consumption shares.
7. App price comparisons (Amazon vs Blinkit) on a few SKUs.
8. Calls with dark-store operators ("ground sources").
9. JM Financial report for current per-order economics.
10. Lessons: listing advice, thesis habit, Zomato data moat.

**E. Suspect claims**
- (TOP) "We would still have 6.84 lakh" [~30%]: Rs 12.6L minus Rs 6.12L salaries = Rs 6.48L (I: digit swap). Error: own-calculation slip. Check: redo the arithmetic.
- (TOP) "India 1 = 30M households, average income $155,000" [~40%]: Blume's India 1 is about 120M people with per-capita income around $15,000 (X, check) (possible caption error). Also "120M people consume 3x the rest combined" stretches category shares (beauty, dining) into total consumption. Error: wrong number plus category-to-total stretch. Check: Blume Indus Valley Annual Report 2024, India 1 slides.
- (TOP) Price premium proof from 3 SKUs on one day [~55%]: not a systematic sample; and "Blinkit gets Amazon's margin plus 19%" assumes Blinkit's cost equals Amazon's price (I). Error: cherry-picked sample plus leaky logic. Check: a 30-SKU basket on both apps, same pin code, same hour.
- Amul milk Rs 70 vs Rs 80 then "2 rupees difference" [~55%]: internal mismatch (possible caption error).
- JM Financial revenue line "44.4 cr = Rs 74 per order" [~67%]: does not fit the other lines (Rs 19 per order = Rs 105.6 cr), so it is probably Rs 414.4 cr (possible caption error).
- Fixed vs variable lesson [~72%]: calls packer salaries fixed, while the broker table counts dark-store operation as a per-order cost inside contribution margin (I). Error: definitional mismatch.
- "Spoke to hundreds of people" [~39%]: no sample, no method. Error: unverifiable survey.

**F. Story bank**
- Incidents: the Bombay Shaving Co day when Blinkit beat Amazon [~5%] (hook proof); the channel's own 2022 prediction coming true [~33%] (credibility payoff); mom says "quick commerce is a gimmick" [~39%] (objection voice).
- Analogies: today's Blinkit is like Amazon 10 years ago for D2C brands (boAt, Mamaearth, Noise) [~7%] (exact for founders); India 1/2/3 as Mexico/Indonesia/Sub-Saharan Africa [~41%]; India 3 watches YouTube free, India 2 has Prime for music, India 1 pays Netflix on autopay [~47-50%] (very strong, self-explaining).
- Worked examples: 2022 dark store (Rs 400 AOV, 20% margin, Rs 40 delivery, 600 orders, 34 staff) [~17-27%]; same store at Rs 550 AOV [~29%]; rent Rs 1 lakh over 10,000 vs 1 lakh orders [~78%]; contribution margin Rs 30 x 1,000 vs 2,000 orders [~83%].
- Twists and knots: "land mine to a gold mine" in 2 years? opens [~9%], closes at [~87%]; "AOV jumped from 400 to 635, how?" opens [~34%], closes with 3 superpowers [~51-62%].
- Emotion and humour: "20 freaking minutes" [~37%]; "bro 2 rupees difference is no big deal" [~55%]; self-plug "or just subscribe to Think School" [~92%].

**G. Language bank**
- "would you believe me if I told you" [~0%]
- "as usual as a business nerd" [~8%]
- "let's start from the basics" [~15%]
- "you'll have to understand some math" [~16%]
- "this clearly looks like a cash burning store" [~25%]
- "you will tell me bro what are you saying" [~38%]
- "cherry on the cake" [~62%]
- "just take a screenshot" [~66%]
- "please rewind and listen to the example again" [~80%]
- "this is the food for thought" [~95%]

**H. What a copycat would miss**
- The episode is a sequel to the channel's own prediction. Revisiting a falsifiable 2022 number (Rs 550 AOV) and showing it was crossed (Rs 635) gives the channel authority that no single new source could (I).

**I. Loophole and fix**
- The best parts rest on one broker table, one VC report and three app screenshots; arithmetic slips and caption-level number mismatches go unchecked. Rule: rebuild every table total by hand before air, and run price comparisons on a fixed basket (20+ items, same pin code, same time), not on hand-picked items.

---

### 126. How Jaishankar made India powerful using India Middle East corridor? | Geopolitical (Ayy-__ghfUI, est. Apr 2024, 18:24, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~2% | Jaishankar shielded India so it could buy discounted Russian oil, "curbed inflation in 2021" | narrator + Jaishankar clips | interview / official statement | NONE (clips) | MEA press briefings (mea.gov.in); clips: Washington 2+2 press conference (Apr 2022), GLOBSEC (Jun 2022) | 1 |
| ~11% | Sep 2023 G20: India, US, UAE, Germany, Italy, EU signed IMEC | narrator + clips | official statement | NONE | IMEC MoU text, White House fact sheet (9 Sep 2023); MEA | 1 (on air: none) |
| ~13% | MBS, Netanyahu, Biden praised the corridor | clips | official statement | NONE | leaders' speeches (clips) | 1 |
| ~14% | corridor countries have GDP of $47T | none | multilateral | NONE | IMF World Economic Outlook database (sum of member GDPs) | 1 (on air: none) |
| ~26% | EU and US are top trade partners, more than $100B goods | none | govt statistic | NONE | Ministry of Commerce export-import data bank (tradestat.commerce.gov.in) | 1 (on air: none) |
| ~29% | Mumbai to Greece via Suez takes 15-16 days | none | none | NONE | shipping-line schedules (lead) | 3 |
| ~29% | 65% of India's crude imports from Iraq and Saudi pass through Suez | none | none | NONE | PPAC / DGCI&S import data by origin (ppac.gov.in) | 1 (on air: none) |
| ~33% | Cape route adds 8,900 km and 2 weeks | none | none | NONE | sea-distance calculators; UNCTAD Review of Maritime Transport (lead) | 2 |
| ~35% | 30% of container volumes and 12% of world trade use this route; canal 190 km, 80 km single lane | narrator + Ever Given clip | regulator / news | NONE | Suez Canal Authority (suezcanal.gov.eg); UNCTAD | 1 (on air: none) |
| ~37% | Ever Given blocked Suez for 6 days; 19,000 ships a year, 400 m ship, 18,000 containers | news clip | news outlet (clip) | NONE | Suez Canal Authority; news archives (Mar 2021) | 2 |
| ~42% | Houthis attacking ships | news clip | news outlet (clip) | NONE | news archives (Dec 2023 onward) | 2 |
| ~45% | Red Sea crisis: shipping cost +40-60%, delays 20 days, insurance +15-20% | none | none | NONE | Drewry World Container Index; FIEO / Commerce Ministry statements (lead) | 2 (on air: none) |
| ~47% | Suez toll $400,000-700,000 per ship | none | regulator | NONE | Suez Canal Authority toll calculator | 1 (on air: none) |
| ~54% | IMEC route: Mundra/JNPT to Jebel Ali, rail via Saudi and Jordan to Haifa, ship to Europe | map, no source | official statement | NONE | IMEC MoU; MEA explainer | 1 (on air: none) |
| ~60% | 40% faster, 30% cheaper; trains at 120 km/h, 4x ships | none | none | NONE | analyst and media projections (lead: think-tank papers, ORF / Carnegie) | 3 |
| ~69% | 95% of communication data flows through undersea cables | none | industry | NONE | TeleGeography submarine cable FAQ | 2 (on air: none) |
| ~71% | Houthis "attacked the undersea cables in March", 3 cables cut | news clip | news outlet (clip) | NONE | operator statements (HGC, Seacom), Reuters (Feb-Mar 2024) | 2 |
| ~74% | "blind a nation for 24 hours" | "they say" | quote | VAGUE | unknown saying | 3 |
| ~78% | China aims for 60% of undersea cable market by 2025; HMN Tech | chart | think tank / news | NONE | CSIS / Reuters reporting on HMN Tech (lead) | 2 (on air: none) |
| ~81% | TEAS cable 20,000 km Mumbai to Marseille via UAE and Saudi | none | company / official | NONE | project announcements (lead) | 2 |
| ~91% | "no friends, only interests" | "a wise saying" | quote | VAGUE | Palmerston, 1848 ("eternal interests") (lead) | 3 |
| ~95% | "diplomacy is telling people to go to hell..." | none | quote | NONE | often credited to Churchill (disputed) (lead) | 3 |

**B. Unsourced load-bearing numbers**
- "30% cheaper and 40% faster": the core promise of the episode, no source, stated as fact.
- "65% of crude passes through Suez".
- "$47 trillion GDP" corridor.
- "40-60% higher shipping cost" from the Red Sea crisis.

**C. Research moves**
- Built a hero montage from minister clips (E).
- Walked one persona (a Mumbai cloth trader) along the old and new routes on a map (E).
- Pulled choke-point facts for Suez from news clips (E).
- Added a second, hidden layer (undersea data cables) to deepen the case (E).
- Cross-linked earlier episodes (solar grid, solar ingots, lithium) (E).
- Deferred a third layer (hydrogen) to avoid overload (E).

**D. Research path reconstruction**
1. News peg: Jaishankar's viral clips and IMEC at the G20 (Sep 2023).
2. MEA / White House IMEC announcements for signatories and route.
3. Suez Canal basics: traffic share, length, tolls (Suez Canal Authority, news).
4. Ever Given 2021 and Red Sea / Houthi 2024 coverage for risk and cost rises.
5. Explainers on IMEC benefits ("40% faster, 30% cheaper").
6. Submarine cable maps (TeleGeography) and news of Red Sea cable cuts.
7. China vs US cable rivalry (HMN Tech reports).
8. IMEC cable plan (TEAS).
9. Quotes for lessons (Palmerston, diplomacy witticism).

**E. Suspect claims**
- (TOP) 65% of crude from Iraq and Saudi "pass through the Swiss canal" (Suez) [~29%]: Gulf crude reaches India across the Arabian Sea from the Persian Gulf; it does not use Suez (X). Error: wrong geography. Check: PPAC crude imports by country; any shipping map.
- (TOP) "30% cheaper, 40% faster" stated as present fact [~60%]: these are projections for a corridor that was only an MoU, with missing rail links and extra ship-rail-ship handling (X, check). Error: projection as fact. Check: IMEC MoU text (no numbers), think-tank feasibility notes.
- (TOP) Israelis and Arabs "never had such a wonderful relationship" and "we are building it together" [~58%, ~62%]: said months into the Gaza war, which stalled Saudi-Israel normalisation and IMEC work (X). Error: outdated framing. Check: news on IMEC status, early 2024.
- "Helped India curb inflation in 2021" [~2%]: the discounted oil came after Feb 2022 (X). Error: wrong year.
- Houthis "attacked the undersea cables in March" [~71%]: the Feb 2024 cuts were widely linked to a dragged anchor from a ship the Houthis had hit, and the Houthis denied targeting cables (X, check). Error: cause stated more firmly than evidence. Check: operator statements, Reuters.
- Signatory list leaves out Saudi Arabia and France [~11%] (X). Error: omission.
- "80 km, half of the canal, is single lane" [~35%]: 80 of about 190 km is not half (I). Error: arithmetic slip.
- "Single route" for US and EU trade [~26%]: US trade also moves across the Pacific (I). Error: stretched.

**F. Story bank**
- Incidents: Jaishankar's "Europe in an afternoon" and "Europe's problems" clips [~2-7%] (hero hook, national pride); Ever Given stuck for 6 days [~37%] (proof the route is fragile); Houthi attacks [~42%] (why now); Red Sea cable cuts [~71%] (second-layer twist).
- Analogies: Suez toll "almost like toll tax" [~47%] (exact); cable choke point "just like" the Red Sea maritime choke point [~72%] (good parallel); an Instagram reel to a friend in the US travels under the ocean [~66%] (makes data cables tangible); "giving away our lifeline to our rivals" [~80%].
- Worked examples: one Mumbai cloth trader's container, old route vs IMEC legs [~27%, ~54%] (persona reused); oil revenue math absent here.
- Twists and knots: "99% of India only knows up to this point" opens [~9%], IMEC revealed [~10%]; "150-year-old problem" opens [~34%], closes [~58%]; "the story doesn't end here" opens the cable layer [~65%].
- Emotion: pride in diplomacy; fear of being "blinded for 24 hours" [~74%].

**G. Language bank**
- "99% of India only knows up to this point" [~9%]
- "a golden instrument of growth" [~10%]
- "cherry on the cake" [~15%]
- "as usual let's start with the basics" [~26%]
- "I repeat 65%" [~29%]
- "bro what are you saying" [~34%]
- "we are breaking the 150-year-old bottleneck" [~58%]
- "the story doesn't end here" [~65%]
- "it's already information overload" [~84%]
- "in geopolitics there are no friends only interests" [~91%]

**H. What a copycat would miss**
- One persona travels both routes, so the "before vs after" is felt on one map. The hidden second layer (cables) turns a trade story into a security story at the midpoint, which re-hooks the viewer (I).

**I. Loophole and fix**
- A planned corridor is sold with projected savings as facts, during a war that froze it, plus a geography error on crude routes. Rule: every project claim carries its status (MoU, funded, under construction, operating) and the date it was checked; projected savings name who projected them.

---

### 127. What is BJP promising in 2024 elections? | BJP Manifesto Explained in Detail (dKaklg_-Zu8, est. late Apr 2024, 26:32, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | BJP released manifesto 14 Apr 2024; Congress "Nyay Patra" | news clips | news outlet (clip) | NONE | BJP Sankalp Patra PDF (bjp.org); INC manifesto PDF | 1 |
| ~5% | "spent 2 weeks reading every line", "hundreds of pages of research" | own claim | own research | NAMED (self) | n/a | n/a |
| ~6% | equity research report on the manifesto; 5-step method | "equity research report by Phillip Capital" | broker report | NAMED | PhillipCapital India research note on BJP manifesto (Apr 2024) | 2 |
| ~19% | PMAY launched 2016; 2.95 crore rural pucca houses by Mar 2024 | none | budget/scheme document | NONE | PMAY-G dashboard (pmayg.nic.in) | 1 (on air: none) |
| ~21% | 200 sq ft house x 25 kg cement per sq ft = 5 t; 30M houses = 150 Mt; 30 Mt a year; 7-8% demand growth | narrator + "logical conclusion by Phillip report" | broker report / own calculation | NAMED (partly) | Phillip Capital note; cement-per-sq-ft rule of thumb (lead) | 2 |
| ~23% | UltraTech, Ambuja, ACC control 63% of market | none (implied Phillip) | broker report | VAGUE | company investor decks; CMA / ICRA cement capacity data | 1 (on air: none) |
| ~24% | "none of this is investment advice" | own disclaimer | n/a | n/a | n/a | n/a |
| ~26% | highways 28 km a day = 10,220 km a year = 51,100 km in 5 years | none | govt statistic | NONE | MoRTH annual report; PIB releases | 1 (on air: none) |
| ~28% | 1,000 t cement per km of 7 m road; 51 Mt for highways | none | own calculation | NONE | IRC concrete pavement norms (lead) | 2 |
| ~29% | India cement consumption 373 Mt a year (2023) | "according to infarex" (possible caption error) | industry / rating agency | NAMED (unclear name) | rating-agency cement reports (ICRA, CRISIL, CareEdge) (lead) | 2 |
| ~30% | Adani cement capacity 77.4 Mtpa ("7 27.4", caption), UltraTech 146 Mtpa; together 223.5 | none | company filing | NONE | Adani Cement and UltraTech investor presentations | 1 |
| ~32% | India built 25M houses and 50,000 km highways; cement stocks at highs | TV clip | news outlet (clip) | NONE | CNBC-TV18 / ET Now clip (lead) | 2 |
| ~34% | 13.17 Mt steel needed for sanctioned houses | "according to the government sources" | govt statistic | VAGUE | Ministry of Steel / PMAY documents (lead) | 1 |
| ~35% | steel demand 120 Mt (FY23) to 190 Mt by FY30, best case 230 Mt; capacity 135 Mt | none | govt policy | NONE | National Steel Policy 2017 (steel.gov.in); JPC data | 1 (on air: none) |
| ~38% | beneficiaries: APL Apollo, JTL, Surya Roshni, Hi-Tech Pipes (+ Tata Steel added by host) | "according to Phillip Capital" | broker report | NAMED | Phillip Capital note | 2 |
| ~40% | pipes: DI, HSAW, plastic, ERW; companies Jindal SAW, Welspun, Electrosteel, Maharashtra Seamless, Ratnamani | none (implied Phillip) | broker report | VAGUE | Phillip Capital note; company reports | 2 |
| ~43% | more air traffic helps credit card sector | "according to Phillip Capital" | broker report | NAMED | Phillip Capital note | 2 |
| ~49% | pharma Research Linked Incentive; Syngene, Suven, Ami Organics | none | govt policy / broker | NONE | Dept of Pharmaceuticals RLI consultation paper (lead) | 1 |
| ~50% | PM e-Bus; Ashok Leyland, Tata Motors, JBM Auto, Olectra | none | govt scheme | NONE | PM-eBus Sewa guidelines (mohua.gov.in) | 1 (on air: none) |
| ~53% | 20% ethanol blend needs about 10 billion litres | none | govt policy | NONE | NITI Aayog Roadmap for Ethanol Blending 2020-25 | 1 (on air: none) |
| ~54% | corn is grown at scale in the US not India; rice and wheat needed for food; "only sugar left" | none | none | NONE | USDA / Ministry of Agriculture maize data; Food Ministry ethanol feedstock orders | 1 (on air: none) |
| ~59% | RERA: 70% of buyer funds into escrow; delay interest; documents on website | story ("Sunrise Apartments") | law | NONE | RERA Act 2016, sections 4(2)(l)(D) and 18 (indiacode.nic.in) | 1 (on air: none) |
| ~71% | UCC: Muslim woman gets half; Christian widow one-third; Parsi restrictions | none | law | NONE | Indian Succession Act 1925; Law Commission consultation paper on family law (2018) | 1 (on air: none) |
| ~76% | 50M cases stagnant; Supreme Court case takes 13.5 years | TV clip | news outlet (clip) | NONE | National Judicial Data Grid (njdg.ecourts.gov.in) | 1 |
| ~77% | 21 judges per million | chart | govt statistic | NONE | Law Ministry replies in Parliament (sansad.in) | 1 (on air: none) |
| ~78% | 5.8 million cases pending (2023), cleared 1.8 million a year, 3 years to clear | none | govt statistic | NONE | NJDG | 1 (on air: none) |
| ~81% | government is party to nearly 50% of pending cases | none | govt statistic | NONE | Law Ministry / Vidhi Centre for Legal Policy reports | 1 (on air: none) |
| ~81% | officer spends Rs 7 lakh to deny a Rs 700 benefit | none | anecdote | NONE | unknown (lead: court remarks reported in news) | 3 |
| ~94% | manifesto PDF in description | own | document | NAMED | bjp.org | 1 |

**B. Unsourced load-bearing numbers**
- 63% market share for three cement firms (core of the cement opportunity).
- Steel capacity 135 Mt vs demand 190-230 Mt (core of the steel opportunity).
- 5.8 million pending cases vs the clip's 50 million (core of the litigation point).
- The Rs 7 lakh vs Rs 700 anecdote.

**C. Research moves**
- Read the primary document (manifesto PDF) and shared it (E).
- Anchored the analysis on one broker report and its 5-step method (E).
- Back-of-envelope demand maths from a policy target (houses x sq ft x kg) (E).
- Compared demand with industry capacity from company decks (E).
- Mapped value chains to listed companies, with a "not investment advice" disclaimer (E).
- Explained laws with invented stories (Sunrise Apartments, Fisheries vs Infrastructure) (E).
- Linked a separate past episode for each policy (E).

**D. Research path reconstruction**
1. Download the BJP manifesto PDF (14 Apr 2024).
2. Search "BJP manifesto sectors stocks to benefit" and find the PhillipCapital note.
3. PMAY-G targets and progress.
4. Construction rules of thumb (cement per sq ft, cement per km of road).
5. MoRTH highway construction pace.
6. Cement consumption and capacity (rating agencies, company investor decks).
7. Steel demand and capacity (National Steel Policy, Ministry of Steel).
8. Pipe makers and ERW / DI pipe companies from the broker note.
9. NITI ethanol roadmap.
10. RERA Act sections; UCC inheritance rules.
11. NJDG pending cases, judges per million, government litigation share.
12. National Litigation Policy explainers.

**E. Suspect claims**
- (TOP) "UltraTech, Ambuja and ACC control 63% of the market" [~23%]: their combined capacity (about 223 Mtpa, said on air) is closer to 35-40% of India's installed capacity of roughly 600 Mtpa (X, check). 223.5 / 373 Mt consumption is about 60%, so capacity was divided by consumption (I). Error: wrong denominator. Check: CMA / ICRA installed capacity; company decks.
- (TOP) "Capacity 135 Mt, so we cannot meet demand" [~36%]: compares 2030 demand with 2023 capacity, and India's crude steel capacity in FY23 was about 160 Mt (X, check). Error: mixed time periods. Check: Joint Plant Committee FY23 capacity and production; National Steel Policy 2017.
- (TOP) "5.8 million cases pending" [~78%] vs the clip's "50 million" [~76%]: India had over 5 crore (50M) pending cases in 2023 (X); 5.8 million is probably a lakh/crore slip. Error: unit error, internal inconsistency. Check: NJDG summary page.
- "Only sugar is left; corn is a US crop" [~54%]: India grows over 30 Mt of maize and in Dec 2023 the government capped sugar diversion to ethanol, pushing maize and FCI rice (X, check). Error: outdated. Check: Food Ministry orders Dec 2023; NITI roadmap.
- "$1 billion ethanol demand" [~55%]: 10 billion litres is worth several billion dollars (I) (possible caption error for "10 billion litres"). Error: wrong unit.
- "Five steps" (4 described) [~16%] and "five most important promises" (4 listed) [~93%]: counting slips. Error: internal inconsistency.
- 1,000 t of cement per km assumes all new highways are concrete [~28%] (I). Error: hidden assumption.
- "RERA not implemented across the country" [~69%]: RERA is a central law notified in almost all states; the issue is weak enforcement (X, check). Error: stretched.

**F. Story bank**
- Incidents: manifesto release montage [~0%] (news peg); cement stocks rallying clip [~32%] (proof the method works).
- Analogies: the manifesto as "a blueprint of both your threats and opportunities" [~4%]; Sunrise Apartments, Rs 100 cr project, Rs 70 cr advances diverted to a luxury project [~59-66%] (strong worked allegory); Fisheries vs Infrastructure ministry fight over a coastal port [~87%] (exact for inter-department litigation).
- Worked examples: 200 sq ft x 25 kg = 5 t a house x 30M = 150 Mt [~21%]; 28 km a day x 365 x 5 x 1,000 t = 51 Mt [~26%]; RERA escrow 70% of Rs 70 cr = Rs 49 cr [~66%]; Rs 10,000 tax discrepancy settled by fine [~83%]; Rs 1 lakh contract dispute sent to mediation [~84%].
- Twists and knots: "how does Modi's housing promise affect me?" opens [~20%], closes with cement demand [~32%]; homework "what will more airports need?" left open for comments [~44%].
- Emotion and humour: "mainstream media is busy doing you know what" [~5%]; Rs 7 lakh spent to save Rs 700 [~81%] (outrage).

**G. Language bank**
- "the mainstream media is busy doing you know what" [~5%]
- "2 weeks to read every single line" [~5%]
- "in this chaos of power and propaganda" [~7%]
- "let's cut through the chase" [~7%]
- "none of what we are saying is investment advice" [~24%]
- "it is absolutely mindboggling" [~27%]
- "here's where I have a homework for you" [~44%]
- "a thin line between governance and vote bank politics" [~57%]
- "let's understand this using a story" [~59%]
- "bro you just presented the BJP manifesto" [~95%]

**H. What a copycat would miss**
- The video turns a political document into a step method the viewer can reuse (intent, value chain, materials, companies), then proves it once with cement in full detail before going fast through the rest (I).

**I. Loophole and fix**
- Market-share and capacity claims use the wrong denominator or mismatched years, and lakh/crore slips change a number by 10x. Rule: for any "X controls Y% of the market", state whether it is capacity, production or sales share, and use the same year for demand and capacity; read crore/lakh/million aloud twice and check against the primary dashboard.

---

### 128. Understanding the gaps in the STUDY ABROAD MARKET (Dq_lv8G3KmE, est. Feb-Mar 2024, 19:27, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | Think School angel investments (three startups named, names unclear in captions) | own | personal experience | NAMED (self) | n/a | 3 |
| ~2% | "going through these hundreds of pages of research" | own claim | own research | VAGUE | n/a | n/a |
| ~6% | US Embassy issued record 140,000+ student visas in 2023 | news clip | govt statement (clip) | NONE | US Embassy and Consulates in India press release (in.usembassy.gov) | 1 |
| ~7% | 6.4M students abroad worldwide; 1.3M Indians | none | govt / multilateral | NONE | MEA reply in Parliament (Indian students abroad); UNESCO UIS / OECD for global | 1 (on air: none) |
| ~8% | Indian students spent $37B (2019), $47B (2022), $70B expected (2025) | none | consultancy report | NONE | RedSeer / HolonIQ study-abroad sizing via ET or BS (lead) | 2 (on air: none) |
| ~10% | $70B is 5x Jio revenue ("$1 billion", caption) and 1.6x Tata Motors revenue ($42B) | none | own calculation | NONE | Jio Platforms and Tata Motors annual reports | 1 (on air: none) |
| ~11% | 1.5M students in 2025 means $46,666 or Rs 38.8 lakh each a year | none | own calculation | NONE | own maths | n/a |
| ~13% | only 22M pay income tax, 74M file, 4.5M (0.3%) pay 80% | "our Indus Valley report episode" | VC report / govt statistic | NAMED (self, Blume) | Income Tax Dept time-series data (incometaxindia.gov.in); Blume Indus Valley report | 1 |
| ~16% | India 1 = 30M households, "$115,000 per person"; India 2 and 3; 89/70/79% consumption shares | "Blume Ventures put out this report" | VC report | NAMED | Blume Ventures Indus Valley Annual Report 2024 | 2 |
| ~25% | 8.5 lakh of 13 lakh students in US, UK, Australia, Canada; course-country mapping | none | govt / industry | NONE | MEA data; IDP / ICEF Monitor reports (lead) | 2 (on air: none) |
| ~30% | per-student spend: $2,500 pre-admission, $27,500 tuition, $9,000 housing, $6,000 living (of $45,000) | "look at this chart" | consultancy report | VAGUE | study-abroad market report (lead: RedSeer / Leverage Edu / University Living reports) | 2 |
| ~34% | median US STEM salary $64,000; PPP: $100,000 = Rs 23 lakh | "we checked that" | govt statistic / multilateral | VAGUE | US BLS STEM wage tables; World Bank PPP conversion factor (data.worldbank.org) | 1 |
| ~40% | IIMs, IITs and top PG colleges serve under 1 lakh of these 8.5 lakh | none | none | NONE | AISHE / institute intake data (lead) | 1 (on air: none) |
| ~41% | Scaler, Masters' Union, Mesa School target this | none | company | NONE | company sites | 3 |
| ~47% | TOEFL/IELTS cost Rs 16-17k; 5 free score sends then Rs 250 each; 78 IELTS centres vs 1.3M takers a year | none | company | NONE | IDP / British Council India IELTS pages; ETS TOEFL fees page | 1 (on air: none) |
| ~50% | Duolingo English Test Rs 5,000, online, unlimited free score sends | "we made a case study on Duolingo" | company / own back catalogue | NAMED (self) | englishtest.duolingo.com | 1 |
| ~52% | HDFC Credila, Avanse, Auxilo: Rs 27,000 cr study-abroad loan book (Jun 2023); NBFCs 70-75% share; loans up to Rs 70 lakh at 11-12.7% | none | rating agency / company | NONE | CRISIL Ratings report on education-loan NBFCs (2023) (lead); company disclosures | 2 (on air: none) |
| ~58% | agents earn $2,500-3,500 commission per student ("$33,500", caption) | a named industry field survey on student recruitment | survey/poll (industry) | NAMED | industry survey report (lead: ICEF Monitor / BridgeU / Navitas agent surveys) | 2 |
| ~59% | Niyo Global zero forex markup vs HDFC/ICICI 2% | none | company | NONE | bank fee schedules; Niyo site | 1 |
| ~62% | housing is 20% of spend; "when I spoke to my friends" | personal network | personal experience | VAGUE | own | 3 |
| ~63% | universities house only 16-20% of students | none | none | NONE | HESA (UK) / university housing data (lead) | 2 (on air: none) |
| ~66% | PBSA costs $20-23k a year (Rs 16-19 lakh); GSA, Unite, Scape, Vita; Stanza Living in India | none | company | NONE | operator websites | 3 |
| ~74% | last-minute booking costs 20-30% more: $6,000 becomes $7,500 | none | own calculation | NONE | own maths | n/a |
| ~75% | gap worth $6.5B in top 5 regions | none | consultancy | NONE | University Living or RedSeer sizing (lead) | 3 |
| ~76% | University Living: founded 2015, 30% share, 48-hour booking, guarantor, 15,000 properties, 2M beds, 515 cities | none | company statement | NONE | universityliving.com press releases | 3 |
| ~86% | OneVasco (visa), insurance, job platforms, EasyTransfer, Flywire | none | company | NONE | company sites | 3 |
| ~93% | a friend's father's packaged dal brand entering the US | personal network | personal experience | NAMED (friend) | own | 3 |

**B. Unsourced load-bearing numbers**
- $37B to $70B market size (the hook) with no report named.
- The $45,000 per-student spend split (the whole map rests on it).
- University Living's "30% market share" and bed counts (company self-claims, not marked as such).
- "78 IELTS centres vs 1.3M takers".

**C. Research moves**
- Wallet decomposition: split one student's yearly spend into stages and sized each (E).
- Reused the India 1/2/3 and income-tax-base blocks from the Blume report (E: near word-for-word repeat of #125).
- PPP conversion to compare a US salary and fee with India (E).
- Named one startup per gap from company websites (E).
- Interviewed friends abroad about housing pain (E).
- Used a personal network anecdote for the food gap (E).
- Opened the channel's own deal flow (pitch-deck email) (E).

**D. Research path reconstruction**
1. News peg: US Embassy record visas 2023.
2. MEA numbers on Indians studying abroad; global totals.
3. Study-abroad spend reports (RedSeer-type sizing, via news).
4. Blume Indus Valley report for India 1 and tax data (reused from earlier episode).
5. Country and course split (IDP, ICEF, Leverage Edu reports).
6. Per-student spend chart.
7. World Bank PPP factor; US salary data.
8. Test fees and centres (IELTS, TOEFL, Duolingo pages).
9. Education loan market (CRISIL report, NBFC disclosures).
10. Agent commission survey.
11. Housing: PBSA operator sites, University Living press releases; friends abroad.
12. Post-admission vendors; packaged food gap.

**E. Suspect claims**
- (TOP) India 1 = 30M households at "$115,000 per person" [~16%] (and "$155,000" in #125): Blume's India 1 per-capita income is closer to $15,000 (X, check). Error: wrong number (possible caption error, but it is wrong in both videos). Check: Blume Indus Valley Annual Report 2024.
- (TOP) 13 lakh students counted as India 1 because they spend Rs 30-40 lakh a year [~21%]: the same video says the NBFC loan book is Rs 27,000 cr and loans go up to Rs 70 lakh, so many families fund this with debt (I). Error: spending treated as income. Check: education-loan disbursal share of students; MEA and RBI data.
- (TOP) Salary vs PPP [~34%]: says median STEM salary is $64,000, then runs PPP on $100,000 (I). US BLS puts the STEM median near $100,000 (X, check), so the $64,000 line is either a new-grad figure or wrong. Error: internal inconsistency. Check: BLS "STEM employment" table.
- "78 IELTS centres for 1.3M takers" [~48%]: no source; IDP and British Council run many venues (X, check). Error: unsourced and likely low.
- Housing baseline $6,000 at [~74%] when housing was $9,000 at [~30%] ($6,000 was groceries) (I). Error: internal mismatch.
- University Living "30% market share" [~76%]: company self-claim, not marked as one (I). Error: self-claim as fact.
- "Rs 250 per extra score report" [~47%]: TOEFL charges about $25 per extra report (X, check). Error: likely wrong number.
- Jio revenue "$1 billion" [~10%]: possible caption error for about $13B.

**F. Story bank**
- Incidents: Think School's own angel portfolio [~0%] (meta-hook, authority); record US student visas clip [~6%]; University Living becoming the guarantor [~79%] (clever-solution proof); friend's father's 3-minute dal makhani [~93%] (personal texture).
- Analogies: PBSA vs PG vs homestay "just like our college and PG spaces in India" [~64%] (exact for Indian viewers); the gold mine "is only 22 million people" [~13%] (strong reframe); Stanza Living as the Indian version of PBSA [~68%].
- Worked examples: $70B / 1.5M students = Rs 38.8 lakh each [~11%]; $27,500 tuition = Rs 22.9 lakh, Rs 45 lakh for 2 years [~31%]; PPP $100,000 = Rs 23 lakh, $46,000 = Rs 10.5 lakh [~35-37%]; late booking $6,000 to $7,500 [~74%].
- Twists and knots: "seems boring right? gold mine" [~5%]; "is this enough to find a gap? absolutely not" [~29%]; "another mammoth expense nobody tapped" opens [~61%], closes with housing [~68-84%].
- Emotion and humour: "which is absolutely ridiculous" [~74%]; invitation to email pitch decks [~95%].

**G. Language bank**
- "slice and dice the data" [~4%]
- "seems boring right well guess what" [~5%]
- "you know how much $70 billion is" [~9%]
- "I don't know if you sense this but" [~11%]
- "now is this enough to find a gap" [~29%]
- "so let's go deeper" [~29%]
- "bro why don't you apply purchase power parity" [~36%]
- "listen to this very very carefully" [~62%]
- "I went even deeper" [~65%]
- "please leave your feedback on this new format" [~98%]

**H. What a copycat would miss**
- The map follows the money in the order the student spends it (before, during, after admission), and every stage ends with a named company to study. The viewer leaves with a reusable research template, not just facts (I).

**I. Loophole and fix**
- Recycled blocks carry the same wrong India 1 figure; company self-claims and unsourced market sizes sit next to official numbers with no label. Rule: never reuse a research block without re-checking it against the source; tag every company-provided number as "company claim".

---

### 129. Where has BJP failed during the Modi Era? | Decoding the BLACK PAPER of the Indian Economy (Hur59sjE5wo, est. Apr 2024, 19:31, views: not in repo)

Date note: the Black Paper came out 8 Feb 2024, but the video cites an Indian Express chart it calls "recent" (I think it is the 3 Apr 2024 investigation, X), so upload is likely April 2024.

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | Congress released a 54-page Black Paper on 8 Feb 2024; Kharge; "Anyay Kaal" | narrator + news clips | founder/official statement (party document) | NAMED | INC Black Paper PDF (inc.in) | 1 |
| ~8% | media covered only the White Paper | own claim | own observation | NONE | Finance Ministry White Paper on the Indian Economy, Feb 2024 (finmin.nic.in) | 1 |
| ~12% | 75% of leaders say AI makes jobs easier; 55% see more opportunities | "an interesting survey by HP" | survey/poll | NAMED | HP Work Relationship Index (2023) | 2 |
| ~22% | PM promised 2 crore jobs a year | news clip | official statement | NONE | 2013-14 campaign speeches (news archives) | 2 |
| ~24% | unemployment highest in 45 years; 2 unemployed people die by suicide every hour | "according to the black paper" | party document | NAMED | Black Paper; underlying: PLFS 2017-18 (mospi.gov.in); NCRB ADSI report | 1 |
| ~25% | unemployed rose from 1 cr (2012) to 4 cr (2022); youth unemployment 6% to 15% | "according to the black paper" | party document | NAMED | Black Paper; underlying: CMIE / PLFS (lead) | 2 |
| ~27% | own cross-check: unemployment 5.42% (2013), 5.27% (2019), 8.03% (2023) | "we crosschecked all of our sources" | govt / multilateral / private tracker | VAGUE | 2013 and 2019 match ILO modelled estimates (World Bank WDI SL.UEM.TOTL.ZS); 8.03% looks like CMIE (X, check) | 2 |
| ~29% | under-30 workforce 10.34 cr (2016-17) to 7 cr (2022-23); a third of graduates unemployed | "the black paper also points out" | party document | NAMED | Black Paper; underlying CMIE CPHS (lead) | 2 |
| ~32% | real wages +0.8% agri, +0.2% non-agri, negative in construction (2014-15 to 2022-23) | "Congress says" | party document | NAMED | Labour Bureau "Wage Rates in Rural India" (labourbureau.gov.in) | 1 |
| ~40% | GST 2021-22 Rs 14.83 lakh cr; 64% from bottom 50%, 33% middle 40%, 3% top 10% | "the Congress says" | party document | NAMED | Black Paper; underlying Oxfam India "Survival of the Richest" (Jan 2023) (X, lead) | 2 |
| ~44% | 5% of population files, 1.5% pay tax; China 10%, US 43%; 0.3% pay 80% | "another chart" | govt statistic / VC report | NONE | Income Tax Dept data; Blume Indus Valley report (reused) | 1 (on air: none) |
| ~50% | GST amended 900+ times in 6 years; 97 notifications, 195 circulars, 23 instructions, 19 orders | "the black paper accuses" | party document | NAMED | CBIC notifications archive (cbic-gst.gov.in) | 1 |
| ~51% | "we couldn't find a relevant source to cross check" | admitted gap | none | n/a | CBIC archive would answer it | n/a |
| ~52% | own survey of Quantum Leap MSME community: 90% say GST made life better | "a small survey with the msme community" | survey/poll (informal) | NAMED | Rajiv Talreja's community (sample size not given) | 3 |
| ~61% | target manufacturing 25% of GDP; share fell 16% (2015) to 13% (2022) | none | govt / multilateral | NONE | World Bank WDI NV.IND.MANF.ZS; MoSPI national accounts | 1 (on air: none) |
| ~69% | PM Fasal Bima Yojana reached under 50% of target farmers | Black Paper | party document | NAMED | Agriculture Ministry / PMFBY dashboard (pmfby.gov.in) | 1 |
| ~70% | Nirbhaya: Rs 12,000 cr approved, Rs 2,521 cr used till 2023 | Black Paper | party document | NAMED | Ministry of WCD replies in Parliament (sansad.in) | 1 |
| ~73% | ED/CBI cases on opposition: 54% under UPA vs 95% under BJP | "the Congress says" | party document / news | NAMED (Congress) | Indian Express analysis of CBI and ED cases (Sep 2022) (X, lead) | 2 |
| ~77% | 25 opposition leaders joined BJP, 23 "saw their cases drop" | "Indian Express has recently published a chart" | news outlet | NAMED | Indian Express investigation (Apr 2024) | 2 |
| ~80% | more on ED/CBI in a YouTuber's video | "my friend Mohak Mangal has covered this" | interview/podcast (YouTube) | NAMED | Mohak Mangal YouTube channel | 3 |
| ~83% | Manipur: 35,000 displaced, 1,700 houses burned, 60 dead, 200 injured since May 2023 | narrator + news clip | official statement / news | NONE | Manipur CM statement, 8 May 2023 (early figures); MHA / Supreme Court filings for later figures | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- The channel's own unemployment "cross-check" (5.42 / 5.27 / 8.03) with no source named, which is the video's main verdict.
- Manufacturing share 16% to 13%.
- Tax-filer shares vs China and US.
- Manipur toll.

**C. Research moves**
- Read the primary document (Black Paper, 54 pages) and picked 6 claims (E).
- Cross-checked one claim with outside data (unemployment) (E).
- Reinterpreted one claim with a second dataset (GST shares via the income-tax base) (E).
- Admitted a failed check, then ran an informal community survey (E).
- Used an investigative news chart (Indian Express) for the agency-misuse claim (E).
- Referred viewers to another YouTuber for depth (E).
- Paired with the channel's White Paper episode for balance (E).

**D. Research path reconstruction**
1. Download the Black Paper PDF (8 Feb 2024).
2. Recall the channel's White Paper episode to find what it missed.
3. Unemployment: World Bank / ILO series and CMIE (cross-check).
4. NCRB suicide data and PLFS (via the Black Paper's own citations).
5. GST share claim (Oxfam India via the Black Paper); income-tax base (Blume, IT Dept).
6. GST notifications count: search failed; ran a survey instead.
7. Manufacturing share (World Bank WDI).
8. Scheme utilisation (Parliament answers cited by the Black Paper).
9. Indian Express ED/CBI investigations.
10. Manipur numbers from news.

**E. Suspect claims**
- (TOP) Own unemployment "cross-check" [~27%]: 5.42% (2013) and 5.27% (2019) match ILO modelled estimates, while 8.03% (2023) looks like CMIE, a different survey with a different definition; PLFS 2022-23 shows about 3.2% (X, check). Error: two series spliced into one trend, then "regardless of how you measure it". Check: World Bank WDI SL.UEM.TOTL.ZS 2013-2023; PLFS annual reports; CMIE.
- (TOP) Indian Express "23 of 25 saw their cases drop" [~77%]: the investigation reported "relief" (cases closed, stalled or in cold storage), not 23 dropped cases (X, check). Error: stretched. Check: Indian Express, 3 Apr 2024.
- (TOP) Manipur "60 dead" [~83%]: that is the early May 2023 figure; by early 2024 the toll was over 200 and displacement far above 35,000 (X, check). Error: outdated number. Check: MHA / Supreme Court status reports.
- Quantum Leap survey "90% better" [~52%]: unknown sample, a single community run by a business coach (who sponsors #138), no method (I). Error: convenience sample.
- the poor "don't even have an income worth 7 lakh" (1.2 billion people) [~46%]: confuses the tax rebate threshold with poverty (I). Error: definition stretch.
- "The last point that the white paper points out" [~82%]: slip for Black Paper. Error: misspeak.
- GST 64/33/3 split [~40%]: comes from a modelled Oxfam estimate, not tax data (X, lead). Error: model presented as data.

**F. Story bank**
- Incidents: two sisters in Mumbai who died by suicide over jobs (clip) [~24%] (emotion, handled briefly); Kharge releasing the Black Paper [~0%]; Manipur burning [~83%] (emotion, "your state could be next").
- Analogies: "bipolar reporting gives a bipolar population" [~93%] (memorable line); few other analogies, this is a decode format.
- Worked examples: GST shares reread through the tax base [~44%].
- Twists and knots: "which document is the ultimate truth?" opens [~10%], closes with "both did good and bad" [~93%]; GST twist: the Congress stat "almost looks like BJP is doing a great job" [~41%].
- Emotion and humour: direct address "if the Congress leaders are watching" [~41%]; "humbly to all the BJP leaders" [~34%]; bot filter ask for comments [~55%].

**G. Language bank**
- "Yes you heard it right" [~2%]
- "now we have two schools of thoughts" [~3%]
- "you should be very happy about these arguments" [~7%]
- "we at Think School wanted to show you" [~9%]
- "bro all of this is because of covid" [~27%]
- "here's the message I want to put out humbly" [~34%]
- "terrorism is an exaggerated word for this" [~39%]
- "we actually couldn't find a relevant source" [~51%]
- "although I want to believe it" [~76%]
- "both are stupid statements" [~94%]

**H. What a copycat would miss**
- The balance is built into the order: each claim is first stated in the accuser's words, then checked, then given a verdict, and the host scolds both parties in turn. Admitting one failed check earns trust for the others (I).

**I. Loophole and fix**
- The one independent check splices two data series, and the strongest news claim is stretched. Rule: a cross-check must use one series end to end (same source, same definition); when a check fails, say so and do not replace it with an informal poll from one community.

---

### 130. Did Russia win the war against US & EU? | Economic Case Study (Q073TTZx7aM, est. Apr 2024, 23:30, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~2% | Biden announcing sanctions; war clips | news clips | news outlet (clip) | NONE | White House remarks (Feb 2022) | 1 |
| ~4% | Russia faces "177,000" sanctions | none | tracker | NONE | Castellum.AI sanctions dashboard (about 17,000 in early 2024) (possible caption error) | 2 |
| ~5% | IMF raised Russia's 2024 growth forecast by 1.5 pts to 2.6% | narrator + clip | multilateral | NAMED (IMF) | IMF World Economic Outlook Update, Jan 2024 (imf.org) | 1 |
| ~7% | record-low unemployment; "one of the fastest growing among G7" | clip + narrator | news | NONE | Rosstat; IMF WEO | 1 |
| ~11% | GfG "90 challenge" worked "according to sources" | sponsor | none | VAGUE | sponsor | 3 |
| ~24% | licence raj: in 1991 you could not start a watch company | none | none | NONE | history of HMT and Titan (Titan launched 1987) | 2 |
| ~30% | Russia's economy grew 1.8% (clip) | news clip | news outlet (clip) | NONE | Rosstat | 1 |
| ~33% | half of imports from EU/G7 collapsed; China replaced them: "$12-15B" with under $3B from China (2019) vs $7B+ from China now | chart | govt / think tank | NONE | Bruegel / BOFIT / Kiel Russia trade trackers (lead); China customs data | 2 (on air: none) |
| ~39% | almost 10% of GDP on war-related output (FY23) | none | none | NONE | SIPRI military expenditure database; Russian budget (lead) | 1 (on air: none) |
| ~40% | war-related industrial output +35% in 2023, civilian flat; 6% of GDP in 2024 | "according to the bank of Finland Institute" | central bank institute | NAMED | BOFIT Weekly / Russia reports (bofit.fi) | 1 |
| ~42% | 520,000 new military-industry jobs; 3.5M work in the sector (2.5% of population); paid more than lawyers | none | news | NONE | Reuters / Bloomberg reporting citing Russian officials (lead) | 2 (on air: none) |
| ~44% | Dutch disease, "watch our Saudi Arabia episode" | own back catalogue | own back catalogue | NAMED (self) | n/a | 3 |
| ~48% | 1 million Russians left | none | none | NONE | estimates by researchers and media (lead) | 3 |
| ~52% | Russia earned $275B from oil and gas before the war | chart | govt statistic | NONE | Russian Finance Ministry / IEA Oil Market Report (lead) | 1 (on air: none) |
| ~54% | Jaishankar: Europe imported 6x India's energy | clip ("our foreign minister") | official statement | NAMED (person) | MEA transcript (2022) | 1 |
| ~56% | in 2021 Russia sold 17.5% of world oil, 47% of palladium, 16.7% nickel, 13% aluminium, a quarter of potash | none | govt statistic | NONE | USGS Mineral Commodity Summaries; IEA; BP / Energy Institute Statistical Review | 1 (on air: none) |
| ~58% | oil from $70-80 to $110+ after the invasion | graph | market data | NONE | EIA Brent spot price (eia.gov) | 1 (on air: none) |
| ~60% | worked revenue: 1M bbl x $80 = $80M vs 0.8M x $110 = $88M; with 10% discount $79.2M | none | own calculation | NONE | own maths | n/a |
| ~63% | Russia's exports to EU fell 68%; oil up 30% | none | govt statistic | NONE | Eurostat; EIA | 1 (on air: none) |
| ~64% | EU spent "(missing) billion" in 2019 and EUR 83.3B in 2023 on Russian fossil fuels; $30B gap filled by China (+45% in 2022) | none | think tank / govt | NONE | CREA fossil fuel tracker (energyandcleanair.org); Eurostat; China customs | 2 (on air: none) |
| ~70% | shadow fleet route Russia, Black Sea, ship-to-ship in Laconian Gulf (Greece), then India | "CNN actually put out a map" | news outlet | NAMED | CNN investigation (2023) | 2 |
| ~73% | at least 187 shadow tankers | "according to the KSE estimates" | academic / think tank | NAMED | KSE Institute Russian oil tracker reports (kse.ua) | 2 |
| ~74% | Russia became China's top crude supplier in 2023; India's second biggest supplier | news clips | news outlet (clip) | NONE | China General Administration of Customs; Kpler / Reuters for India | 1 |
| ~75% | Moscow made $178B from oil in 2023, maybe $200B in 2024, $55B more than 2019 | "according to the Kyiv School of Economics" | academic / think tank | NAMED | KSE Institute reports | 2 |
| ~77% | Russia GDP -1.2% (2022), +3.1% (2023); Ukraine -29% (2022), +4.9% (2023) | none | govt statistic | NONE | Rosstat; State Statistics Service of Ukraine; IMF WEO | 1 (on air: none) |
| ~79% | rouble 80 to 136 per dollar (Mar 2022) to 102 now; "25% down since 2019" | chart | central bank | NONE | Central Bank of Russia rates (cbr.ru) | 1 (on air: none) |
| ~82% | a Russian buys a $20M Abu Dhabi penthouse in a day | "a friend of mine told me" in Abu Dhabi | personal experience | NAMED (friend) | own | 3 |
| ~86% | peak inflation 17.8% in Apr 2022 | graph | govt statistic | NONE | Rosstat / CBR | 1 (on air: none) |
| ~87% | rouble down 25% vs yuan, so potatoes went from 100 to 125 roubles, "25% inflation" | none | own calculation | NONE | Rosstat CPI by item | 1 (on air: none) |
| ~90% | after WWI: 5M unemployed in US, 4.5M Germany, 2M Britain | documentary clip | documentary | NONE | archive documentary | 3 |

**B. Unsourced load-bearing numbers**
- "Almost 10% of GDP on war output" (said next to BOFIT's "6% in 2024", but not from BOFIT).
- Commodity shares (17.5% of world oil etc.) that carry reason 3.
- Import-partner chart with no time unit.
- The potato "25% inflation" that carries the risk section.

**C. Research moves**
- Started from the expert-consensus vs outcome gap using IMF forecast revisions (E).
- Named think-tank and central-bank research (BOFIT, KSE) and one investigative map (CNN) (E).
- Taught a concept with an Indian hypothetical (North Korea style rule over the Cauvery dispute; millets) (E).
- Did worked revenue maths for oil under sanctions (E).
- Added a counterpoint section with 3 risks (E).
- Used a personal anecdote (Abu Dhabi penthouse) as capital-flight evidence (E).
- Called back an earlier concept episode (Dutch disease, Saudi) (E).

**D. Research path reconstruction**
1. News peg: "Russia economy growing despite sanctions" at the 2-year mark.
2. IMF WEO Jan 2024 forecast revision.
3. Sanctions count tracker (Castellum.AI).
4. Russia trade by partner charts (think-tank trackers).
5. BOFIT reports on war-related output.
6. News on defence-sector jobs and wages, emigration.
7. Oil and gas revenue charts; commodity export shares.
8. Jaishankar clip on Europe's energy imports.
9. CREA / EU spending on Russian fuels; China and India purchases.
10. CNN shadow-fleet investigation; KSE tanker count and revenue estimates.
11. Rosstat GDP, CBR rouble and inflation charts.
12. Post-war depression history clip; India lessons.

**E. Suspect claims**
- (TOP) Rouble down 25% vs yuan, so potatoes went from 100 to 125 roubles, "a direct inflation rate of 25%" [~87%]: a currency fall does not raise the price of locally grown potatoes one-for-one; Russian CPI in 2023 was about 7-8% (X, check). Error: concept error (exchange rate treated as domestic inflation). Check: Rosstat CPI 2023 and potato price index.
- (TOP) "Almost 10% of GDP on war-related output in FY23" vs BOFIT "6% in 2024" [~39-40%]: two different metrics (output vs spending) and a figure with no source; Russia's 2024 defence budget is around 6% of GDP (X, check). Error: mixed metrics. Check: BOFIT report; SIPRI; Russian federal budget 2024.
- (TOP) Commodity shares "17.5% of world oil, 16.7% nickel, 13% aluminium" [~56%]: Russia's share of world oil output is about 11-12% and of aluminium about 5-6% (X, check). Error: inflated numbers. Check: USGS Mineral Commodity Summaries 2022; Energy Institute Statistical Review.
- "One of the fastest growing among the G7" [~7%]: Russia is not in the G7 (X). Error: wrong grouping.
- Shadow fleet lets "European traders show oil is from Panama" [~68%]: the shadow fleet mainly avoids the G7 price cap and Western insurance; the flag does not change the cargo's origin on papers that easily (I). Error: oversimplified mechanism.
- Dutch disease applied to war production [~44%]: Dutch disease is about a resource-export boom lifting the currency and hurting other exports; the war story is labour crowding-out (I). Error: concept stretched.
- "Could not start a watch company before 1991" [~24%]: Titan (Tata-TIDCO) launched in 1987 (X). Error: factual.
- "177,000 sanctions" [~4%]: possible caption error for about 17,000.
- Import chart "$12-15B" with no time unit [~34%] and the closing "$7B export opportunity China grabbed" [~96%] may be a monthly figure read as a total (I). Error: undefined unit.

**F. Story bank**
- Incidents: Western experts predicting collapse vs IMF upgrade [~1-5%] (hook paradox); Jaishankar's "matter of principle" reply to Europe [~54%] (pride); CNN map of a ship-to-ship transfer off Greece [~70%] (scene); Abu Dhabi penthouse bought in a day [~82%] (capital flight, personal); post-WWI unemployment [~90%] (history warning).
- Analogies: if India were North Korea, the state would ban rice and sugarcane and force millets over the Cauvery dispute [~17-19%] (vivid, exact for "state-run"); millet demand flowing from shop to wholesaler to farmer [~21%] (market signal chain); shadow ship changing flag and papers [~68%]; potatoes priced in roubles [~87%] (simple but wrong mechanism).
- Worked examples: 1M barrels at $80 vs 0.8M at $110 vs 10% discount [~59-61%] (clean, teaches "less volume, same revenue").
- Twists and knots: "how did Russia not collapse?" opens [~7%], closes with 3 reasons [~38-77%]; "how is the government getting the money?" opens [~50%], answered by oil; "does this mean Russia is booming? Not really" [~78%] opens the counterpoint.
- Emotion and humour: dark humour in the Cauvery hypothetical [~18%]; envy that China took a $7B gap [~96%].

**G. Language bank**
- "but you know what guys somehow" [~4%]
- "this is so shocking that" [~5%]
- "for those who don't know there are two types" [~15%]
- "if India was a dictatorship nation like North Korea" [~17%]
- "does this ring a bell to you" [~44%]
- "do you see something strange in the story guys" [~50%]
- "the entire freaking world" [~56%]
- "let me explain" [~58%]
- "why I'm saying this with so much confidence" [~89%]
- "I am extremely envious of the Chinese" [~96%]

**H. What a copycat would miss**
- The video wins trust by turning on its own thesis at the 78% mark ("not really"), so the viewer gets both the surprise and the caution. The state-vs-market concept planted early returns in the risk section ("now Russia is acting like a state-run economy") (I).

**I. Loophole and fix**
- Good named sources (IMF, BOFIT, KSE, CNN) sit next to unsourced commodity shares and a wrong inflation mechanism. Rule: currency moves and inflation must be shown with the official CPI, never derived; any "X% of world supply" uses one named dataset and year (USGS or Energy Institute).

---

### 131. Can India beat China in the Energy race? | Detailed Case Study (iqs1qw80rUs, est. Feb 2024, 18:35, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | "government is the Godfather of the market" | own maxim | own framing | NAMED (self) | n/a | n/a |
| ~3% | after the ethanol blending news, sugar stocks rose 14% in 2 weeks: Ugar 87 to 100, Dalmia Bharat Sugar 332 to 446, Balrampur 365 to 370 | none | market data | NONE | NSE/BSE historical prices (event date not given) | 1 (on air: none) |
| ~6% | capex raised 11.1% to Rs 11,11,111 cr | budget speech clip | budget document | NONE | Interim Budget speech, 1 Feb 2024 (indiabudget.gov.in) | 1 |
| ~8% | FY24 cement growth almost 16%; India Cements, ACC, Grasim rising | TV analyst clip | news outlet (clip) | NONE | TV clip (lead: CNBC-TV18) | 2 |
| ~11% | 1 Feb 2024 announcement: rooftop solar for 1 crore houses, 300 free units a month | narrator + clips | budget / official statement | NONE | Budget speech 1 Feb 2024; PM Surya Ghar Muft Bijli Yojana (pmsuryaghar.gov.in) | 1 |
| ~14% | Waaree Renewables, Adani Green, Insolation Energy shares rose | none | market data | NONE | NSE/BSE price history | 1 (on air: none) |
| ~24% | household uses 350 units a month at Rs 6.5 per unit: Rs 2,275 a month, Rs 27,300 a year | none | own calculation (assumption) | NONE | CEA / state tariff orders (lead) | 1 (on air: none) |
| ~26% | 3 kW system Rs 1.8 lakh; subsidy Rs 30,000 per kW for 2 kW + Rs 18,000 for the 3rd = Rs 78,000 | none | budget/scheme document | NONE | PM Surya Ghar subsidy rules (MNRE, mnre.gov.in) | 1 (on air: none) |
| ~28% | plus inverter Rs 50,000 and misc Rs 20,000 = Rs 1.72 lakh net; payback 6.3 years; 25-year life; net metering | none | own calculation | NONE | MNRE benchmark costs (lead) | 1 (on air: none) |
| ~39% | silicon panels work at 80% after 25 years; 1,000x cheaper than gallium arsenide | none | none | NONE | panel warranty sheets; NREL (lead) | 2 (on air: none) |
| ~44% | since 2021, 2/3 of India's solar cells came from imports | none | govt statistic | NONE | MNRE / Ministry of Commerce import data (lead) | 1 (on air: none) |
| ~46% | silica is 60% of Earth's crust, in 95% of rocks; refining steps to 97-99% then 99.99% | none | academic / explainer | NONE | USGS silicon fact sheet; IEA PV supply chain report | 1 (on air: none) |
| ~53% | silica mined in 60+ countries; 2018 top producers US, Netherlands, Spain, Oman | none | govt statistic | NONE | USGS Mineral Commodity Summaries (industrial sand) | 1 (on air: none) |
| ~55% | China 69% of silicon; world 9 Mt in 2023, China 6.6 Mt, Russia 620 kt, India 60 kt | chart | govt statistic | NONE | USGS Mineral Commodity Summaries 2024, Silicon | 1 (on air: none) |
| ~57% | 75% of world polysilicon made in China (2020); China above 80% of ingots, wafers, cells, modules | chart | multilateral | NONE | IEA "Special Report on Solar PV Global Supply Chains" (2022) | 1 (on air: none) |
| ~59% | India imported 100% of wafers from China in 2021; own polysilicon/ingot/wafer output near zero | none | govt / multilateral | NONE | IEA 2022 report; MNRE | 1 (on air: none) |
| ~63% | Adani polysilicon factory in Gujarat (Dec 2022); India's first ingot plant; 2 GW by 2025 | none | company statement | NONE | Adani Enterprises press releases and investor decks | 1 (on air: none) |
| ~65% | India cell capacity about 6 GW; "we couldn't find the biggest manufacturers" | admitted gap | none | n/a | MNRE ALMM List-II (cells) would answer it | 1 |
| ~67% | solar cell exports $108M (Jan-Aug 2022) to $1.3B (Jan-Aug 2023), 12x | none | govt statistic | NONE | DGCI&S / tradestat export data (HS 8541) | 1 (on air: none) |
| ~70% | Xinjiang forced labour; US stopped importing from China | news clips | news outlet (clip) | NONE | BBC "Xinjiang Police Files" (2022); US UFLPA (cbp.gov) | 1 |
| ~72% | US took 98.5% of India's solar cell exports (Dec 2023) | none | govt statistic / industry | NONE | tradestat; Mercom / JMK Research (lead) | 1 (on air: none) |
| ~74% | 25% import duty on cells | none | budget document | NONE | Basic customs duty notification, Apr 2022 (CBIC) | 1 (on air: none) |
| ~80% | module capacity 15 GW to 38 GW in 3 years, 110 GW by 2026; module exports up "364" in FY23 | none | industry / govt | NONE | MNRE ALMM List-I; JMK / IEEFA reports (lead) | 2 (on air: none) |
| ~82% | top module players named "as mentioned in this table" | table | industry | VAGUE | ALMM List-I | 1 |

**B. Unsourced load-bearing numbers**
- The 6.3-year payback (the household hook).
- The sugar-stock event study (the Godfather proof).
- Export jump $108M to $1.3B and the US 98.5% share (the opportunity payoff).
- Module capacity path 15 to 38 to 110 GW.

**C. Research moves**
- Event study: news announcement then stock price moves (E).
- Household payback maths with scheme subsidy rules (E).
- Value-chain walk (silica to module) with the country share at each step (E).
- Pulled production data at each stage (USGS-type, IEA-type charts) (I).
- Export data and trade-policy context (UFLPA, customs duty) (E).
- Crowdsourced a gap from viewers ("drop them in the comments") (E).
- Named listed companies "to study", with a company list in the description (E).

**D. Research path reconstruction**
1. News peg: rooftop solar for 1 crore homes (Jan-Feb 2024).
2. Stock price reactions to the news; earlier precedents (ethanol and sugar, capex and cement).
3. Scheme rules: subsidy per kW, free units (MNRE / scheme portal).
4. Household bill and system cost assumptions; payback.
5. How silicon solar works (explainers).
6. USGS silicon production by country (2023).
7. IEA solar PV supply chain report for polysilicon to module shares.
8. India import dependence (MNRE, IEEFA, JMK).
9. Adani polysilicon and ingot plans (company releases).
10. Export data, US share (tradestat, Mercom).
11. Xinjiang clips and US import bans.
12. Module capacity growth; list of manufacturers (ALMM).

**E. Suspect claims**
- (TOP) Payback 6.3 years [~30%]: adds a Rs 50,000 inverter on top of a Rs 1.8 lakh 3 kW price that usually already includes the inverter in Indian rooftop quotes (I, check). Without the double count, payback is about 4 years (Rs 1.02 lakh / Rs 27,300). Error: likely double counting. Check: MNRE benchmark cost per kW; vendor quotes on the PM Surya Ghar portal.
- (TOP) "Sugar stocks shot up 14% in 2 weeks" [~3%]: the three examples rise 15%, 34% and 1.4%, and no event date is given (I). Error: cherry-picked, undated. Check: NSE price history around the dated ethanol announcement.
- (TOP) Solar "cell" exports $108M to $1.3B and US 98.5% [~67-72%]: Indian export reports of this period are mostly about modules, and cells and modules use different HS codes (X, check). Error: possibly mixed product definitions. Check: tradestat HS 854142 (cells) vs 854143 (modules).
- "We couldn't find the biggest cell makers" [~65%]: the MNRE ALMM List-II names them (X). Error: research gap that a primary list fixes.
- China "69% market share" vs 6.6 of 9 Mt (73%) said in the same breath [~55%] (I). Error: internal mismatch (different years?).
- "On 1st February 2024 ... the prime minister" [~11%]: PM's announcement was 22 Jan 2024; 1 Feb was the Finance Minister's budget speech (X). Error: wrong date and speaker.
- 350 units a month household [~24%]: far above a typical Indian home; it is the output of a 3 kW system, chosen to fit the maths (I). Error: hidden assumption.
- Module exports "jumped by 364" [~81%]: unit missing (percent?). Error: undefined unit.

**F. Story bank**
- Incidents: sugar stocks after ethanol news, cement after capex [~3-9%] (proof of the Godfather rule); budget speech clip [~6%]; Xinjiang police files clip [~70%] (twist: China's human-rights problem becomes India's export chance).
- Analogies: government as "the Godfather of the market" [~0%, ~91%] (channel IP, reused in #134); lithium is to EVs and oil to IC engines as "silicon is for solar panels" [~41%] (exact); "problem solved, right? Well not really" [~43%].
- Worked examples: Rs 27,300 yearly bill vs Rs 1.72 lakh net cost, 6.3-year payback, 18.7 free years [~24-31%] (strong, but see E).
- Twists and knots: how does a Rs 1.8 lakh panel make sense for a Rs 30,000 a month family? opens [~23%], closes [~30%]; "what will we do with all the sunlight?" opens [~62%], closes with Adani and cells [~63-66%]; "if China leads, why are our exports rising?" opens [~68%], closes with Xinjiang [~72%].
- Emotion: national rivalry with China; "atmanirbhar" pride [~85%].

**G. Language bank**
- "whenever the Godfather speaks those that listen prosper" [~0%]
- "you don't believe me take the example" [~3%]
- "this is absolutely insane isn't it" [~14%]
- "this breaks the question" [~23%]
- "let's do the math and understand this better" [~24%]
- "silicon is so so crazy" [~39%]
- "problem solved right well not really" [~43%]
- "the agitating question over here is" [~62%]
- "the moral of the story is" [~78%]
- "with all this drama" [~90%]

**H. What a copycat would miss**
- The video opens and closes on one maxim (the Godfather rule), proves it with past stock moves, and then walks the value chain step by step with "who controls this step" as the repeated question. The repeated question is the spine (I).

**I. Loophole and fix**
- Household maths has a likely double count, and an admitted research gap could be closed in minutes with the government's own manufacturer list. Rule: for any sector map, start from the regulator's official list (ALMM, licences, registrations) before saying "we couldn't find"; build payback maths from the official benchmark cost and show every line item.

---

### 132. Why is Kerala Falling Into an ECONOMIC crisis? Why did Supreme Court intervene? | Explained in Detail (j7u7AErcYB8, est. Mar 2024, 17:14, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | Kerala "nearly bankrupt", salary delays, "1 lakh 10,000 crore" loss | news clips | news outlet (clip) | NONE | Kerala Budget documents (finance.kerala.gov.in); news (The Hindu, Mathrubhumi) | 2 |
| ~4% | Kerala FM Balagopal wrote to Union FM Sitharaman | news clip | official statement | NONE | Kerala govt press releases | 1 |
| ~6% | salaries of 3.5 lakh employees delayed; welfare of 55 lakh on hold | narrator | news | NONE | news reports (Mar 2024) | 2 |
| ~7% | the channel's 2022 episode used "RBI's research" warning about states | own back catalogue + RBI | central bank | NAMED (RBI, self) | RBI Bulletin, June 2022, "State Finances: A Risk Analysis" (rbi.org.in) | 1 |
| ~20% | Net Borrowing Ceiling set by the 15th Finance Commission at 3% of GSDP (FY23, FY24); Maharashtra toy example | none | regulator / budget document | NONE | 15th Finance Commission report (fincomindia.nic.in); Ministry of Finance NBC letters (Art. 293(3)) | 1 (on air: none) |
| ~23% | Kerala NBC FY24 Rs 32,442 cr; Rs 3,140 cr cut for past excess; Rs 29,302 cr left | none | govt / court filings | NONE | Kerala's Original Suit in the Supreme Court (2024); MoF communications reported in news | 1 (on air: none) |
| ~25% | 70% (then "75%") of NBC allowed in first 9 months; "Rs 2,852 cr" (caption garbled); used in 6 months; needs Rs 15,000 cr more | none | regulator | NONE | MoF borrowing rules; SC hearing reports | 1 (on air: none) |
| ~29% | Centre told SC Kerala is among the most financially unhealthy states | news clips | court/judgment (filings) | NONE | Union of India's note in Supreme Court, State of Kerala v Union of India (2024) | 1 |
| ~34% | capital outlay % of expenditure: Maharashtra 13.4%, TN 12.14%, Kerala "88.2%" (caption, likely 8.82%) | none | central bank | NONE | RBI "State Finances: A Study of Budgets" appendix tables | 1 (on air: none) |
| ~35% | Rs 100 of capital outlay returns Rs 250 long run | none | central bank / academic | NONE | RBI estimates of capital outlay multiplier (State Finances report) (lead) | 1 (on air: none) |
| ~38% | committed expenditure: TN 64%, Maharashtra 56%, Gujarat 46%, Kerala 70%; 2021 average 54.9% vs Kerala 82% | none | central bank | NONE | RBI State Finances report | 1 (on air: none) |
| ~45% | interest/revenue receipts 2021-22: states 13.38% vs Kerala 19.98%; today Kerala 19, Maharashtra 11, TN 20, Karnataka 14, Gujarat 14; FC target 10% | chart | central bank | NONE | RBI State Finances report; Finance Commission | 1 (on air: none) |
| ~52% | Kerala got Rs 53,137 cr revenue deficit grants (2020-25), among the highest | "as recommended by the 15th Finance commission" | budget/scheme document | NAMED | 15th Finance Commission report | 1 |
| ~55% | tax per Rs 100 of state income: 12.4 (1975-86), 8.2 (after 2018), 6.9 (Covid) | none | govt statistic | NONE | Kerala Economic Review (State Planning Board); RBI state data | 1 (on air: none) |
| ~56% | Kerala lost Rs 25,000 cr by not handling IGST | none | none | NONE | CAG audit reports on Kerala GST (lead) | 1 (on air: none) |
| ~60% | divisible pool share: toy Rs 1,000 cr, 35.1% devolved; Kerala 1.92%, Maharashtra 6.3%, Karnataka 3.6% | "according to the 15th Finance commission" | budget/scheme document | NAMED | 15th FC report, inter-se shares table | 1 |
| ~65% | Kerala's share fell from 3.85% (1990s) to 1.92% | "Kerala over here argues" | official statement | NAMED (Kerala) | 10th and 15th FC reports | 1 |
| ~69% | 14th FC gave 17.5% weight to 1971 population; 15th FC made it zero | chart | budget/scheme document | NONE | 14th and 15th FC criteria tables | 1 (on air: none) |
| ~83% | off-budget borrowing 22% of Kerala's total; Maharashtra, Gujarat near zero; Sikkim, Telangana high | chart | central bank / audit | NONE | RBI State Finances report; CAG State Finances Audit Report (lead) | 1 (on air: none) |
| ~85% | Mar 2022: Centre counts off-budget borrowing inside the NBC | none | regulator | NONE | Ministry of Finance letter to states, Mar 2022 (reported) | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- The 4 peer ratios (capital outlay, committed expenditure, interest/revenue, deficits) that carry reason 1: shown as charts, RBI not named in the body.
- Rs 25,000 cr IGST loss (reason 2).
- 22% off-budget borrowing share (Kerala's side).

**C. Research moves**
- Self-referenced an earlier RBI-based warning (thesis tracking, like #125) (E).
- Taught one rule (NBC) with a toy example, then did Kerala's exact ceiling maths (E).
- Peer-ratio benchmarking: 4 indicators across 4-5 states (E).
- Read Finance Commission tables for grants, shares and criteria weights (E).
- Gave the state's side of the argument after the Centre's (E).
- Invented a PSU ("National Rail Infrastructure Ltd") to explain off-budget debt (E).

**D. Research path reconstruction**
1. News peg: Kerala salary delays and its Supreme Court suit (early 2024).
2. Re-read own 2022 episode based on the RBI Bulletin risk study.
3. NBC rules (Finance Commission, Ministry of Finance).
4. Kerala's NBC numbers from news on the SC case.
5. RBI "State Finances: A Study of Budgets" for the 4 indicators across peer states.
6. 15th FC report: revenue deficit grants, inter-se shares, criteria weights.
7. Kerala tax-to-GSDP history (Kerala Economic Review).
8. IGST loss claim (CAG or news).
9. Off-budget borrowing data (RBI/CAG) and the Mar 2022 rule.
10. Lessons framed for every state.

**E. Suspect claims**
- (TOP) "Kerala is penalised for controlling its population" [~72%]: the 15th FC added a 12.5% "demographic performance" weight to reward states that cut fertility, which the video leaves out (X). Error: one-sided omission. Check: 15th FC report, chapter on horizontal devolution criteria.
- (TOP) NBC maths [~25%]: says 70%, then uses 75%; "75% of Rs 29,302 cr" is about Rs 22,000 cr, not Rs 2,852 cr (I; possible caption error). Also the NBC is fixed by the Union Finance Ministry using the FC path, not by the FC itself (X). Error: internal inconsistency plus wrong authority. Check: MoF NBC letter for FY24; 15th FC fiscal path.
- (TOP) Kerala lost Rs 25,000 cr because it "could not follow the new igst regime" [~56%]: no source; a contested political claim (X, lead). Error: unsourced allegation as fact. Check: CAG reports on Kerala GST; Kerala Assembly answers.
- Title promise "Why did Supreme Court intervene?": the court case gets two clips and no explanation of the suit or its outcome (X: the court referred the question to a larger bench on 1 Apr 2024). Error: title not delivered.
- Kerala's real off-budget vehicle (KIIFB) is never named; a made-up PSU is used instead (I). Error: omission.
- "Divisible pool usually ranges 30-40%" [~61%]: the devolved share is 41% under the 15th FC (X). Error: mixed definitions (pool vs devolution share).
- Interest chart shows TN at 20%, worse than Kerala's 19% [~47%], which weakens "Kerala is the worst" (I). Error: cherry-picked framing.
- "Just like Sri Lanka" [~3%]: no shared metric shown. Error: stretched comparison.

**F. Story bank**
- Incidents: delayed salaries and welfare [~6%] (hook); Centre vs Kerala clips in Delhi and the SC [~28-31%] (conflict).
- Analogies: committed expenditure as a Rs 1 lakh salary with Rs 40,000 of rent, groceries, utilities [~37%] (exact); Rs 70,000 of a Rs 1 lakh salary on fixed costs while friends spend Rs 55,000 [~42%] (peer comparison made personal); interest as Rs 1.5 lakh of a Rs 2 lakh salary going to home-loan interest [~45%]; off-budget borrowing via a made-up rail PSU [~74-81%] (clean allegory); "king of Dubai" as a fellow overspender [~93%] (unexplained).
- Worked examples: Maharashtra Rs 1 trillion GSDP x 3% = Rs 30 billion [~21%]; Rs 1,000 cr pool x 35.1% x 1.92% = Rs 6.7 cr [~62-64%]; Rs 30,000 cr limit + Rs 10,000 cr PSU loan [~80%].
- Twists and knots: "most literate state near bankruptcy" opens [~2%]; "bro, the Centre must have discriminated" objection [~52%], answered with grants, then reversed: "what is Kerala's justification?" [~59%] gives the state's side.
- Emotion: "your state could be next" [~8%]; "Hindu Muslim propaganda" vs real indicators [~91%].

**G. Language bank**
- "in a shocking update" [~2%]
- "a sharp citizen of economics" [~9%]
- "pay very close attention to this" [~33%]
- "you can use the same framework" [~33%]
- "you know what bro the center must have" [~52%]
- "this is where we started digging even further" [~55%]
- "this is something that makes a lot of sense" [~60%]
- "all you need to understand is a simple story" [~75%]
- "you cannot give a kneejerk reaction" [~89%]
- "a kind request to you is" [~92%]

**H. What a copycat would miss**
- The viewer is handed a 4-ratio toolkit and told to run it on their own state. The video works as a lesson, not a news report, because each ratio gets a household-budget translation before the state numbers (I).

**I. Loophole and fix**
- Both sides are shown, but the state's strongest argument is presented without the Finance Commission's counter-weight, and the title's court angle is skipped. Rule: when giving "their side", also give the official answer to it; every title question must be answered on screen.

---

### 133. How IBC changed Indian Banking Forever saving 3 Lakh Crores? | Economic Case Study (OBY2L3fUP1A, est. Mar 2024, 19:18, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~1% | London High Court declared Mallya bankrupt; Rs 9,000 cr dispute | news clips | news outlet (clip) | NONE | UK High Court bankruptcy order (Jul 2021) (lead); news | 2 |
| ~3% | Nirav Modi Rs 11,400 cr bank fraud | news clip | news outlet (clip) | NONE | PNB stock exchange filing (Feb 2018) | 1 |
| ~4% | Go First filed for bankruptcy but is "still in business" | narrator + clip | news | NONE | NCLT orders on Go First (2023-24) | 1 (on air: none) |
| ~5% | previous episode on 2017-18 banking crisis | own back catalogue | own back catalogue | NAMED (self) | n/a | 3 |
| ~7% | 2016 Arun Jaitley announced the IBC; ordinance amendment clip | news clips | official statement | NONE | IBC 2016 text (ibbi.gov.in); PRS India bill summary | 1 |
| ~9% | IBC saved Rs 3.16 lakh cr for banks; "lakhs of jobs" | none | regulator | NONE | IBBI Quarterly Newsletter (realisations under resolution plans) | 1 (on air: none) |
| ~10% | Sanjeev Sanyal speaks about it often | named champion | official statement | NAMED (person only) | Sanyal speeches/interviews | 3 |
| ~22% | 7 acts governed insolvency before 2016 | chart | law | NONE | SICA 1985, RDDBFI 1993, SARFAESI 2002, Companies Act (Bankruptcy Law Reform Committee report 2015) | 1 (on air: none) |
| ~37% | civil courts, DRT, company law board each handled one piece | none | law | NONE | BLRC report 2015 | 1 (on air: none) |
| ~45% | banking crisis clip (2018) | news clip | news outlet (clip) | NONE | RBI Financial Stability Reports | 1 |
| ~47% | 4.3 years to resolve; 26 cents on the dollar | none | multilateral | NONE | World Bank Doing Business, "Resolving Insolvency", India (DB2016-17) | 1 (on air: none) |
| ~50% | 71.6 cents by "2021"; 1.6 years | none | multilateral | NONE | World Bank Doing Business 2020 (published Oct 2019) | 1 (on air: none) |
| ~53% | anyone owed Rs 1 cr can file at NCLT; moratorium; IRP; CoC; 180 days, up to 270 | none | law | NONE | IBC sections 7, 9, 14, 16, 21, 12 (ibbi.gov.in) | 1 (on air: none) |
| ~70% | Rs 500 cr at 12% over 10 years = "Rs 71 lakh a month"; at 6% over 20 years = "Rs 35 lakh" | none | own calculation | NONE | EMI formula | n/a |
| ~79% | Bhushan Steel debt Rs 15,000 cr (2011) to Rs 55,000 cr; overdue Rs 8,000 cr; RBI's 12 large accounts (2017); claims Rs 62,000 cr; Tata Steel bought 72.65% for Rs 35,200 cr; 68% recovery | graph | regulator / company filing | NONE | RBI press release 13 Jun 2017; Tata Steel exchange filing (May 2018); IBBI case data | 1 (on air: none) |
| ~85% | recovery 26.5% to 71.6% and time 4.3 to 1.6 years "in 2021" | none | multilateral | NONE | World Bank Doing Business 2020 | 1 (on air: none) |
| ~92% | process takes 653 days (2023) vs 330-day limit; 1,570 days in 2017 | none | regulator | NONE | IBBI Quarterly Newsletter (average time of CIRPs) | 1 (on air: none) |
| ~95% | too few, too inexperienced NCLT judges | none | news | NONE | NCLT vacancy data, Parliament replies (lead) | 1 (on air: none) |
| ~96% | average recovery fell to 32% | none | regulator | NONE | IBBI: realisation as % of admitted claims | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- Title and hook number Rs 3.16 lakh cr (IBBI not named).
- The before/after spine 26 cents to 71.6 cents and 4.3 to 1.6 years (World Bank not named).
- 653 days and 32% in the challenges section.

**C. Research moves**
- Pitched to exam students (UPSC, law, economics) and placed in an "economic series" (E).
- Built a sustained allegory (housing society with 3 committees and a water leak) and mapped each IBC step back to it (E).
- Used one real case (Bhushan Steel to Tata Steel) as proof (E).
- Worked debt-restructuring maths (E).
- Added a "challenges in 2024" section (E).

**D. Research path reconstruction**
1. News clips of famous defaults (Mallya, Nirav Modi, Go First).
2. Own banking-crisis episode for context.
3. IBC basics (IBBI website, PRS India).
4. Bankruptcy Law Reform Committee report for the pre-2016 mess.
5. World Bank Doing Business India pages for time and recovery.
6. IBBI quarterly newsletter for Rs 3.16 lakh cr, timelines and realisation.
7. Bhushan Steel case (RBI dirty dozen list, Tata Steel filing, news).
8. NCLT capacity problems (news).
9. Framing for students and entrepreneurs.

**E. Suspect claims**
- (TOP) "Recovery rose from 26% to 71.6%" vs "recovery has gone down to 32%" [~50%, ~96%]: the first pair is the World Bank Doing Business indicator for a hypothetical model case; the 32% is IBBI's actual realisation on admitted claims (X). Two different metrics told as one trend. Also Doing Business 2020 was published in 2019 and the series was stopped in 2021 after data irregularities (X). Error: mixed metrics, wrong year. Check: World Bank DB2020 India profile; IBBI newsletter.
- (TOP) "Go First ... still in business" [~4%]: Go First stopped flying in May 2023 and stayed grounded through the IBC process (X). Error: factual. Check: NCLT orders; DGCA.
- (TOP) Restructuring EMI [~70%]: Rs 500 cr at 12% over 10 years is about Rs 7.2 cr a month, and at 6% over 20 years about Rs 3.6 cr (I: EMI formula), so "Rs 71 lakh" and "Rs 35 lakh" are off by 10x (lakh vs crore). The halving point still holds. Error: own-calculation unit slip.
- "Four incredible superpowers" with 3 explained [~86%] (I). Error: internal count slip.
- Bhushan "68% recovery" [~83%]: commonly reported near 63% of admitted claims (X, check). Error: possibly rounded up. Check: IBBI case data.
- "Saved lakhs of job losses" [~9%]: no data. Error: unsourced.
- Pre-2016 forums leave out BIFR, the main body for sick companies (X). Error: omission.

**F. Story bank**
- Incidents: Mallya, Nirav Modi, Go First [~1-4%] (familiar villains as hook); Go First paradox "bankrupt yet operating" [~4%] (open loop, but wrong); Bhushan Steel bought by Tata Steel [~79-83%] (proof).
- Analogies: housing society with garden, maintenance and security committees, a water leak, and a building that collapses [~24-35%] (excellent, mapped step by step); "central authority" = NCLT [~53%]; "a plumber who single-handedly manages the chaos" = IRP [~60%]; "Think Fisher" sold to IndiGo or Air India [~69%] (channel-brand stand-in).
- Worked examples: Rs 1 lakh cr stuck, Rs 26,000 cr recovered vs Rs 71,600 cr [~48-51%]; debt restructuring 12%/10 years vs 6%/20 years [~70%]; liquidation of 3 aircraft and an office for Rs 330 cr [~75%].
- Twists and knots: "how can a bankrupt airline still run?" opens [~4%], never properly closed; "is there a real example?" opens [~78%], closes with Bhushan [~83%].
- Emotion and humour: "just because they have a stupid name" [~27%]; "it was your money and my money" (depositors) [~90%].

**G. Language bank**
- "if you're a UPSC law or an economic student" [~0%]
- "something that Sanjeev Sanyal speaks about very often" [~10%]
- "let's start from the basics" [~20%]
- "all you need to understand is a simple story" [~23%]
- "just because they have a stupid name" [~27%]
- "ladies and gentlemen the game actually changes" [~67%]
- "something magical happens" [~68%]
- "bro all this is theory" [~78%]
- "for those people here's a classic story" [~79%]
- "our competition is not the old version of India" [~94%]

**H. What a copycat would miss**
- The allegory is told in full first, with no legal words, and only then is each legal step mapped back to a part of it ("in our housing society context"). The viewer learns the law twice, once as a story and once as a process (I).

**I. Loophole and fix**
- The headline improvement uses a World Bank model-case indicator while the closing problem uses IBBI's actual data, so the trend is not real. Rule: never put a survey or model indicator and an administrative statistic on the same before/after line; keep one source and one definition for any trend.

---

### 134. Why is Bajaj betting on CNG while everyone else is focused on EVs? | Business Case Study (Z2uCmS3qgpo, est. early-mid 2024, 16:50, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~2% | (transport) emits 12% of India's energy-related CO2 | none | multilateral | NONE | IEA India energy outlook (lead) | 1 (on air: none) |
| ~3% | Gadkari: India will become a fuel exporter | clip | official statement | NONE | MoRTH / PIB speeches | 1 |
| ~6% | "the government is the Godfather of the market" | own maxim (callback) | own framing | NAMED (self) | n/a | n/a |
| ~7% | CNG share of passenger vehicle sales 3.5% (2019) to 11% (2022), 18% in 5 years | "if you look at the market reports" | consultancy / industry body | VAGUE | SIAM / Vahan dashboard (vahan.parivahan.gov.in); ICRA / CRISIL notes | 1 |
| ~9% | Bajaj 79% (CNG 3W) and Maruti 75% (CNG 4W) share; Maruti CNG sales 4x in 6 years; Tata wants CNG = EV | none | company filing / industry | NONE | Vahan; company investor presentations | 1 (on air: none) |
| ~11% | Rajiv Bajaj: world's first CNG motorcycle in calendar 2024 | clip | founder/official statement | NONE | Bajaj Auto earnings call (Jan 2024) | 1 |
| ~17% | Toothsi: host's own aligners; 2.5 lakh smiles; US FDA cleared | sponsor (personal testimonial) | personal experience | NAMED | sponsor | 3 |
| ~29% | CNG compressed to 1% of volume | none | explainer | NONE | PPAC / IGL explainers | 2 |
| ~32% | CNG CO2 10% lower than diesel, 25% lower than petrol | none | none | NONE | IEA / PCRA comparisons (lead) | 2 (on air: none) |
| ~34% | Alto 800: 31.5 km per kg CNG vs petrol (caption garbled); 45% cheaper | none | company spec | NONE | ARAI-certified mileage (Maruti brochure) | 1 (on air: none) |
| ~35% | 2,000 km a month: petrol Rs 9,642 vs CNG 63.3 kg = Rs 4,811; Rs 50,000 a year saved | none | own calculation | NONE | own maths; IGL / IOCL fuel prices | 1 (on air: none) |
| ~38% | 1998 Supreme Court ordered Delhi autos and buses to CNG (or LPG) | none | court/judgment | NONE | M.C. Mehta v Union of India, order of 28 Jul 1998 | 1 (on air: none) |
| ~46% | Bajaj had made autos for 40 years; diesel 1997; first CNG auto 1999; Mahindra 2001, TVS 2008 | none | company history | NONE | Bajaj Auto annual reports and press archive (lead) | 2 (on air: none) |
| ~51% | 67% of autos run on CNG; Bajaj 79% share, 4x next 10 combined; 1.92 lakh units FY23 vs "4838" rest (caption) | none | govt statistic | NONE | Vahan registrations by fuel and maker | 1 (on air: none) |
| ~55% | Bajaj 1,700 3W dealerships and service centres; Piaggio 35% smaller network | none | company filing | NONE | Bajaj Auto annual report FY23; Piaggio India (lead) | 1 (on air: none) |
| ~58% | CNG 3W 2.41 lakh vs CNG 4W 3.18 lakh units (FY23), 32% more | chart | industry body | NONE | SIAM / Vahan | 1 (on air: none) |
| ~62% | CNG penetration in cars only 11% | none | industry body | NONE | SIAM / Vahan | 1 (on air: none) |
| ~65% | Tata targets 25% of CNG market by 2030 | none | company statement | NONE | Tata Motors investor day (lead) | 1 (on air: none) |
| ~66% | retrofit for Rs 50,000, save Rs 50,000 a year | none | none | NONE | retrofit kit price lists (lead) | 3 |
| ~73% | CNG bike Rs 0.77 per km vs Rs 1.5-1.6 petrol; 101.8 km per kg | none | company statement / news | NONE | Bajaj Auto launch material (Freedom 125, Jul 2024) | 1 (on air: none) |
| ~80% | 2022: 25 lakh petrol PVs sold, only 4.2 lakh CNG | chart | industry body | NONE | SIAM / Vahan | 1 (on air: none) |
| ~83% | 67,845 petrol and diesel stations vs 6,088 CNG stations | none | govt statistic | NONE | PPAC retail outlet data (ppac.gov.in); PNGRB CGD data (pngrb.gov.in) | 1 (on air: none) |
| ~85% | autos wait 3-4 hours at CNG stations in Pune | "back in Pune I have seen" | personal experience | NAMED (self) | own | 3 |
| ~87% | target 17,700 CNG stations by 2030 | none | regulator | NONE | PNGRB CGD bidding round commitments | 1 (on air: none) |
| ~89% | Sep 2018: EVs and CNG vehicles exempt from permits | "the Indian Ministry of Transport announced" | regulator | NAMED | MoRTH notification, Oct 2018 (egazette.gov.in) | 1 |
| ~91% | world's first CNG terminal at Bhavnagar by 2026 | none | company / official statement | NONE | Gujarat Maritime Board approvals; developer press releases (lead) | 2 (on air: none) |

**B. Unsourced load-bearing numbers**
- 3.5% to 11% to 18% CNG share (the hook trend), "market reports" only.
- 79% Bajaj and 75% Maruti shares.
- The Rs 50,000 a year family saving.
- CNG station gap (6,088 vs 17,700 target), which is the "opportunity for you".

**C. Research moves**
- Started from a government push plus a founder clip (E).
- Fuel-cost maths per km and per family (E).
- Built a first-mover timeline from a 1998 court order to rivals' entry dates (E).
- Compared distribution networks (E).
- Ended with "opportunities for you" from government targets (E).
- Used a personal observation (Pune queues) as demand proof (E).

**D. Research path reconstruction**
1. News peg: Bajaj's CNG motorcycle announcement; Gadkari statements.
2. Market reports on CNG share (SIAM, rating agency notes).
3. Company shares and sales (Vahan, investor decks).
4. CNG basics and emissions (PPAC, IEA).
5. Mileage and fuel prices for cost maths (ARAI, IGL).
6. 1998 Supreme Court CNG order.
7. Bajaj CNG auto history and rivals' entry years.
8. FY23 3W and 4W CNG sales; dealership counts (annual reports).
9. CNG bike economics.
10. Fuel station counts and 2030 target (PPAC, PNGRB).
11. Permit exemption and Bhavnagar terminal.

**E. Suspect claims**
- (TOP) Family saving of Rs 50,000 a year [~35-37%]: assumes 2,000 km a month (24,000 km a year), far above typical family use, and the petrol mileage is garbled (I). Error: hidden assumption inflates the payoff. Check: average annual km (SIAM / insurer data); ARAI mileage; Delhi fuel prices on the date.
- (TOP) petrol gases "contribute to the greenhouse effect" while CNG gives mainly CO2 and water [~31%]: NOx and CO are mainly local pollutants, and CNG has methane-slip and NOx issues too (X). Error: science error. Check: IPCC / EPA greenhouse gas definitions.
- (TOP) "Sep 2018 exemption covers EVs and CNG vehicles" [~89%]: the Oct 2018 MoRTH notification exempted battery, ethanol and methanol vehicles; CNG may not be included (X, check). Error: possible misread of a regulation. Check: e-Gazette notification text.
- "25 lakh petrol PVs, only 4.2 lakh CNG" [~80%] vs 3.18 lakh CNG 4W at [~58%]: two different numbers for similar periods (I). Error: internal inconsistency.
- 67,845 petrol and diesel stations [~83%]: PPAC counts were well above 80,000 by 2023 (X, check). Error: outdated.
- Title "while everyone else is focused on EVs" vs the body: Maruti, Tata and Hyundai are all pushing CNG (I). Error: title contradicts body.
- "Visit your State's website for CNG dealership" [~88%]: CNG stations are run by city gas distribution licensees (IGL, MGL, Gujarat Gas), not state websites (X). Error: wrong pointer.
- "4838" competitor units [~53%]: possible caption error for about 48,380 (fits 2.41 lakh total).

**F. Story bank**
- Incidents: Rajiv Bajaj promising the first CNG bike [~11%] (hook proof); 1998 Supreme Court order [~38%] (origin); Bajaj launching a CNG auto within a year while rivals waited 2 and 9 years [~48-49%] (first-mover payoff); Pune autos queuing 3-4 hours [~85%] (personal proof of the gap).
- Analogies: "Godfather" callback [~6%, ~40%] (assumes the viewer knows it); retrofit as "win win win" chain: customer saves, carmaker invests, government imports less [~68%].
- Worked examples: Alto petrol vs CNG for 2,000 km a month [~35%]; CNG bike Rs 0.77 vs Rs 1.5 per km [~73%].
- Twists and knots: "why is CNG the next game-changing fuel?" opens [~15%], closes [~33%]; "if CNG is cheaper, why does it sell less?" opens [~80%], closes with the station gap [~83-87%].
- Emotion and humour: sponsor testimonial about the host's own teeth [~17%]; "absolutely ridiculous" queue wait [~86%].

**G. Language bank**
- "if you're a Think School student you know" [~6%]
- "the government is the Godfather of the market" [~6%]
- "not one not two but three automobile revolutions" [~14%]
- "let's start from the basics" [~27%]
- "Bajaj Auto did something absolutely magical" [~45%]
- "I repeat Bajaj Auto alone" [~51%]
- "a win win win situation" [~68%]
- "now I don't know if you noticed this but" [~80%]
- "it is absolutely ridiculous" [~86%]
- "drop a comment and let the community know" [~94%]

**H. What a copycat would miss**
- The thesis is one sentence the channel has taught before ("listen to the Godfather"), and the video only proves it with one dated precedent (1998 order to 1999 launch). Short, because the frame is already in the viewer's head (I).

**I. Loophole and fix**
- Savings and science claims are loose, and the regulation cited may not cover CNG. Rule: savings maths states the usage assumption (km a year) next to the result and uses a typical value; any "the ministry exempted X" claim quotes the gazette notification line.

---

### 135. Electoral Bonds: Biggest scam in Indian History? | Explained in 15 mins (_NTh5l9HJBY, est. late Mar 2024, 16:57, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | SC struck down the scheme on 15 Feb 2024; SBI told to disclose data | narrator + news clips | court/judgment | NONE | ADR v Union of India, Supreme Court judgment, 15 Feb 2024 (main.sci.gov.in) | 1 |
| ~11% | UK and Japan in recession; Big Tech layoffs | sponsor read | news | NONE | ONS UK; Japan Cabinet Office | 1 |
| ~12% | WEF: 85 million jobs lost by 2025 due to AI | sponsor read | multilateral / think tank | NAMED (WEF) | WEF Future of Jobs Report 2020 | 2 |
| ~19% | introduced in Union Budget 2017-18 by Arun Jaitley | narrator + clip | budget document | NONE | Budget speech 2017-18; Electoral Bond Scheme notification, Jan 2018 | 1 (on air: none) |
| ~27% | solar maker thought experiment: 100% duty, $100 to $200, European rival at $150 | own hypothetical | own calculation | n/a | n/a | n/a |
| ~42% | 5 features: anyone can buy; Rs 1,000 / 10,000 / 1 lakh / 1 cr; no limit; parties with 1% votes; SBI only, no cash; 15 days or PM fund | none | budget/scheme document | NONE | Electoral Bond Scheme 2018 notification (egazette) | 1 (on air: none) |
| ~48% | 28,030 bonds worth Rs 16,518 cr sold 2018-2024 | "a report by the Association of democratic reforms" | think tank / NGO | NAMED | ADR report (adrindia.org) | 2 |
| ~49% | BJP encashed Rs 6,060.5 cr (Apr 2019-Jan 2024), 47.5% share; TMC Rs 1,6xx cr; Congress Rs 1,421.9 cr | "papers that have been released by the SBI" | regulator / bank disclosure | NAMED | ECI website disclosures of SBI data (14 and 21 Mar 2024) | 1 |
| ~53% | SC's 3 reasons: right to information; quid pro quo; unlimited corporate donations | narrator | court/judgment | NONE | SC judgment, 15 Feb 2024 | 1 (on air: none) |
| ~63% | 14 of top 30 buyers faced action by probe agencies | none ("in Twitter you must have seen") | news | VAGUE | The Hindu / Indian Express data analyses (Mar 2024) (lead) | 2 |
| ~66% | Vedanta bought bonds 2019-22; ED probe in 2022 | none | news | NONE | news reports (lead) | 2 |
| ~67% | ED probe on Future Gaming in 2022 (assets "49.92 cr", likely Rs 409.92 cr); 5 days later bought Rs 100 cr | none | news | NONE | ED press releases; ECI data; news | 1 (on air: none) |
| ~69% | Haldia Energy booked by CBI in 2020; bought Rs 377 cr | none | news | NONE | CBI FIR reports; ECI data | 1 (on air: none) |
| ~77% | Qwik Supply Chain: 3rd largest buyer, Rs 410 cr (FY22-24); share capital Rs 13.99 cr, paid-up Rs 129.99 cr ("261 cr total"); FY22 profit Rs 21.72 cr | none | company filing | NONE | MCA21 filings (via Tofler / Zauba) | 1 (on air: none) |
| ~81% | Qwik makes warehouses and has links to Reliance; Reliance denies it is a subsidiary | "according to Hindu business line" | news outlet | NAMED | Hindu BusinessLine (Mar 2024); Reliance statement | 2 |
| ~84% | before 2017, companies could give 7.5% of 3-year average net profit | none | law | NONE | Companies Act 2013, section 182 (pre-2017) | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- 14 of top 30 donors faced probes (the quid-pro-quo evidence) is attributed to "Twitter".
- Qwik Supply's capital and profit numbers (the shell-company evidence).
- The WEF "85 million" (sponsor read, half the statistic).

**C. Research moves**
- Read the judgment's reasoning (via summaries) and explained its 3 grounds (E).
- Used the ADR report and the SBI/ECI disclosure files ("dug deeper into the papers") (E).
- Matched donors with probe dates from news analyses (E).
- Checked one company's filings (share capital, profit) against its donations (E).
- Built a businessman thought experiment to explain why donors want secrecy (E).
- Hedged correlation vs causation openly (E).

**D. Research path reconstruction**
1. SC judgment, 15 Feb 2024 (news, judgment summary).
2. Scheme rules (2018 notification).
3. ADR report on totals.
4. ECI disclosure files of SBI data (party-wise encashment).
5. News data journalism matching donors with ED/CBI/IT actions (The Hindu, Indian Express, Newslaundry).
6. Company deep-dives: Future Gaming, Vedanta, Haldia Energy, Qwik Supply (MCA filings, BusinessLine).
7. Companies Act section 182 history.
8. Counterarguments (cash would still flow).
9. Host's opinion and "you decide".

**E. Suspect claims**
- (TOP) "Against the Right to Information Act" [~58%]: the court held the scheme violated voters' right to information under Article 19(1)(a), not the RTI Act (X). Error: wrong legal basis. Check: judgment text.
- (TOP) BJP "47.5%" placed right after the Rs 16,518 cr (2018-24) total [~49-51%]: the 47.5% is BJP's share of the Apr 2019-Jan 2024 disclosed data, a smaller base (I). Error: mixed denominators. Check: ECI disclosure totals vs ADR totals.
- (TOP) Qwik Supply Rs 13.99 cr + Rs 129.99 cr said to make "261 cror in total" [~78%]: the parts do not add to 261 (I), and the Rs 410 cr vs Rs 360 cr in one year are not reconciled. Error: arithmetic and labelling. Check: MCA21 balance sheets FY22-FY23.
- WEF "85 million jobs lost due to AI" [~12%]: the same report projected 97 million new roles, and it was about automation broadly (X). Error: half-statistic (sponsor copy).
- until a court rules "we cannot draw a correlation" [~74%]: correlation can be shown from data; courts decide causation or guilt (I). Error: concept slip.
- Denominations list leaves out Rs 10 lakh [~43%] (X). Error: omission.
- Vedanta timeline [~66%]: the ED action date given loosely (I). Error: vague date. Check: ED records, news.

**F. Story bank**
- Incidents: Future Gaming buys Rs 100 cr of bonds 5 days after an ED probe [~67%] (the sharpest proof); Qwik Supply's small capital vs big donations [~77%] (puzzle); Reliance's denial [~81%] (balance).
- Analogies: electoral bonds work "like coupons or gift cards" [~42%] (exact for the mechanism); "you are a solar panel maker" thought experiment [~27-37%] (strong, explains why secrecy creates cash); quid pro quo "something for something" [~59%].
- Worked examples: $100 to $200 panel cost vs $150 rival [~27%]; Rs 1 cr bond redeemed in 15 days [~46%].
- Twists and knots: "safe instrument or biggest scam?" opens [~4%], left for the viewer [~96%]; "if it curbed black money, why unconstitutional?" opens [~52%], closes with 3 reasons [~53-93%].
- Emotion and humour: "a kind request to all the haters" [~9%]; donate Rs 10 lakh to AAP and "supporters will start hating me" [~22%].

**G. Language bank**
- "as usual let's break through this chaos" [~7%]
- "a kind request to all the haters" [~9%]
- "I repeat business and politics are two interdependent pillars" [~25%]
- "let me explain" [~26%]
- "my question to you is what would you do" [~31%]
- "don't worry about it I'll explain it" [~55%]
- "mind you we cannot prove" [~64%]
- "here's where the facts get hazy" [~82%]
- "if you ask me my humble opinion is" [~94%]
- "now you can decide what is ethical" [~96%]

**H. What a copycat would miss**
- The video first makes the viewer sympathise with a donor's need for secrecy (the solar maker), then shows how that same secrecy enables extortion. Both sides are felt, not just listed (I).

**I. Loophole and fix**
- Strong primary data (ADR, ECI files) is mixed with "Twitter" and loose arithmetic, and the legal ground is misnamed. Rule: quote the judgment's own words for its reasons; every share uses its stated base and period; data journalism is credited by outlet and date.

---

### 136. How JIO's Masterplan Beat Disney & became the King of Indian OTT? | Business Case Study (ijUZnhYv8CQ, est. Mar 2024, 24:08, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | "20 Feb 2024" Disney-Reliance JV; $8.5B | narrator + news clips | news / company filing | NONE | RIL and Disney joint press release, 28 Feb 2024 (ril.com; stock exchange filing) | 1 (on air: none) |
| ~3% | JV owns 35% of OTT market, 120 TV channels, 30,000 content assets, 750M viewers | narrator + clips | company statement | NONE | same press release (100+ channels, 30,000+ assets, 750M viewers) | 1 |
| ~5% | Reliance controls 63.16%, Disney 36.84% | none | company filing | NONE | RIL press release (RIL 16.34%, Viacom18 46.82%, Disney 36.84%) | 1 (on air: none) |
| ~6% | Nov 2021: Prime 22.3M "views", Netflix 6.1M, Disney+ Hotstar 51M; Jio nowhere | "look at this chart" | industry / consultancy | VAGUE | likely subscriber estimates (lead: Media Partners Asia / Statista / Ormax) | 2 |
| ~15% | merger tutorial: Think Media + WTF Media; Nikhil Kamath invests $10M | own hypothetical | own calculation | n/a | n/a | n/a |
| ~27% | Ambani has 73% of Viacom18; Viacom18 $4B, Disney Star $3.1B, RIL $1.4B in, total $8.5B | none | company filing | NONE | RIL press release; RIL annual report (Viacom18 stake) | 1 (on air: none) |
| ~31% | Disney valued India business at $5.4B in 2021-22, now $3.9B | none | news | NONE | Reuters / Bloomberg deal coverage (lead) | 2 (on air: none) |
| ~33% | Disney India timeline: 2004 entry, Hungama, UTV buyout 2012, production exit 2016, Fox deal $71.3B | narrator + news clip | news / company filing | NONE | Disney 10-K filings (sec.gov); news archives | 1 (on air: none) |
| ~38% | Star India: 77 channels, 700M audience, 9 languages | none | company statement | NONE | Star India / Disney Star corporate pages (lead) | 2 (on air: none) |
| ~39% | mom watches Star Plus, grandma Star Vijay, we watch Star Sports | personal family | personal experience | NAMED (self) | own | 3 |
| ~42% | Disney+ Hotstar 30% OTT share by 2021; HBO, Marvel, GoT content | none | industry | NONE | industry trackers (lead) | 2 (on air: none) |
| ~46% | 2017: $2.6B deal for 5 years of IPL; IPL 2020 opening 7.2M views | none | company / sports body | NONE | BCCI media rights press release (Sep 2017: Rs 16,347.5 cr); Disney Star releases | 1 (on air: none) |
| ~48% | CSK vs KKR peaked at 5.5M concurrent; ~80% of revenue cricket-driven | TV clips | news outlet (clip) | NONE | Hotstar press releases (lead) | 2 |
| ~54% | Hotstar annual pack "$14.99" (likely Rs 1,499), Super "4.99" (likely Rs 499) | none | company | NONE | Hotstar pricing pages (archive.org) (possible caption error) | 1 |
| ~56% | bundles: Prime with Jio and Airtel; Netflix only Vodafone postpaid; Hotstar with all three | "when we looked deeper" | company | VAGUE (own check) | telecom plan pages (archive.org) | 1 |
| ~61% | Hotstar revenue Rs 1,670 cr (2021), loss Rs 600 cr; loss Rs 343 cr FY22 | chart | company filing | NONE | Novi Digital Entertainment RoC filings (MCA, via Tofler) | 1 (on air: none) |
| ~63% | Jun 2022: Viacom18 won IPL digital rights 2023-27 ("$2.89B") | none | sports body | NONE | BCCI media rights e-auction results (Jun 2022: digital Rs 23,758 cr) | 1 (on air: none) |
| ~65% | JioCinema streamed IPL 2023 free; world records; 449M viewers in 2023 | clips + narrator | news / company statement | NONE | Viacom18 / JioCinema press releases | 2 |
| ~68% | Hotstar lost 23.8M subscribers Oct 2022-Sep 2023 | none | company filing | NONE | Disney 10-K FY2023 (Disney+ Hotstar paid subscribers) | 1 (on air: none) |
| ~69% | Apr 2023: Reliance got HBO rights; Succession, House of the Dragon, Last of Us | none | company / news | NONE | JioCinema-WBD announcement (Apr 2023) | 1 (on air: none) |
| ~70% | NBCUniversal deal: The Office, Friends, Brooklyn 99 | none | company / news | NONE | Viacom18-NBCU announcement (2023) | 1 (on air: none) |
| ~73% | Star Sports operating loss $444M in first 9 months of FY23 | none | news | NONE | news citing Disney filings (lead) | 2 (on air: none) |
| ~73% | Disney stock $82.4, lowest in 9 years (clip says "3 years") | narrator + CNBC-style clip | news outlet (clip) | NONE | NYSE price history | 1 |
| ~78% | Jio media build-up: Balaji stake 2017, JioMusic-Saavn 2018, JioCinema into Viacom18 2022; Viacom18 38 channels, 9 languages | chart | company filing | NONE | RIL annual reports and exchange filings | 1 (on air: none) |
| ~83% | 250+ companies under Reliance; AJIO, BookMyShow, Netmeds, Hamleys | chart | company filing | NONE | RIL annual report subsidiaries list | 1 (on air: none) |
| ~89% | Jio could snatch about $18B of revenue from Airtel | none | own calculation | NONE | Bharti Airtel annual report (total revenue) | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- The 2021 "Disney was king" chart (51M vs 22.3M vs 6.1M) that sets up the reversal.
- The valuation drop $5.4B to $3.9B (the puzzle the video promises to solve).
- 23.8M subscribers lost (correct-looking, but Disney's 10-K is not named).
- "$18B from Airtel" (the payoff of reason 3).

**C. Research moves**
- Taught a concept first (merger valuation) with in-group characters (Think Media, WTF Media, Nikhil Kamath) and then mapped it to the real deal (E).
- Built Disney's India timeline from news and filings (E).
- Compared content libraries, pricing and telecom bundles across 3 platforms (E: "when we looked deeper").
- Read the platform's losses (company filings) (E).
- Framed Reliance's moves as "3 snatches" (IPL, HBO, NBCU) (E).
- Mapped the Reliance ecosystem chart for the profit logic (E).

**D. Research path reconstruction**
1. News peg: Reliance-Disney JV press release (Feb 2024).
2. OTT subscriber or viewership chart for 2021.
3. Merger valuation explainer (to build the toy example).
4. JV stake maths from the press release.
5. Disney India valuation history (Reuters / Bloomberg).
6. Disney India timeline (UTV, Hungama, Fox deal).
7. Hotstar's model: AVOD + SVOD, pricing pages, telecom bundles.
8. Hotstar losses (RoC filings via Tofler).
9. IPL media rights auctions (2017, 2022) and JioCinema free streaming.
10. Disney 10-K for subscriber loss; HBO and NBCU deal news.
11. Disney stock and Star Sports losses (news).
12. Reliance media timeline and ecosystem chart.

**E. Suspect claims**
- (TOP) 2021 chart of "views" [~6%, ~59%]: 51M, 22.3M and 6.1M look like subscriber counts, not views (I). Error: metric mislabelled. Check: Disney 10-K Q4 FY2021 Disney+ Hotstar subscribers; Media Partners Asia estimates.
- (TOP) Disney's value: "$3.1B holding value" [~28%] and "dropped to $3.9B" [~31%] in the same story (I). Error: internal inconsistency (two different measures not explained). Check: RIL press release; Reuters deal coverage.
- (TOP) "NBC has the rights to ... Friends" [~71%]: Friends is a Warner Bros Television show (X). Error: misattribution. Check: Viacom18-NBCU press release list.
- Date "20th of February 2024" [~0%]: the binding deal was announced 28 Feb 2024 (X) (possible caption error).
- "Outbid Disney's $2.89 billion" [~63%]: the digital rights price paid by Viacom18 was about Rs 23,758 cr (about $2.9-3.0B) (X); the line mixes who bid what. Error: garbled attribution.
- Disney stock "lowest in 9 years" vs the clip's "lowest in more than 3 years" [~73-74%] (I). Error: clip from a different date.
- "Snatch $18 billion in revenue from Airtel" [~89%]: that is about Airtel's whole revenue, not a contestable amount (I). Error: stretched.
- Valuation formula = NPV of assets + IP/brand + PV of cash flows [~16%]: adding cash-flow value to asset and brand value double counts (I). Error: concept leak.
- "Ambani has 73% of Viacom18" [~27%]: stake changed during 2023-24 (X, check). Error: undated stake. Check: RIL annual report FY24.

**F. Story bank**
- Incidents: JV announcement [~0%] (news peg); IPL streamed free on JioCinema [~65%] (twist, the first snatch); HBO and NBCU deals [~68-71%] (snatches 2 and 3); Hotstar's 23.8M subscriber fall [~68%] (consequence, hedged "if this is because of the IPL or not").
- Analogies: Think Media and WTF Media merger with Nikhil Kamath as the cash investor who ends with control [~15-26%] (strong, playful, exact for control via two stakes); Star India as Disney's "Golden Goose" and "crown jewel" [~37%]; YouTube as the AVOD example [~51%]; in-house ads as "backward integration but in advertising" [~86%]; "an offer they could not refuse" [~82%] (Godfather echo).
- Worked examples: $10M + $5M + $15M = $30M valuation; 60/40 then 50/33/17 split [~17-26%].
- Twists and knots: how did Jio beat "a 100-year-old giant" in 2 years? opens [~7%], closes [~89%]; "why did Disney's value drop by $1.5B?" opens [~32%], closes with losses and lost rights [~60-73%]; "why would Reliance buy a loss-maker?" opens [~83%], closes with 3 superpowers [~89%].
- Emotion and humour: family TV beat [~39%] (relatable, Tamil grandma); "wouldn't you switch from Airtel to Jio?" [~88%] (viewer pulled in); "fascinating and frightening" [~97%].

**G. Language bank**
- "if you don't believe me look at this chart" [~6%]
- "something crazy has happened" [~7%]
- "as students of business" [~9%]
- "now I don't know if you noticed this equation" [~31%]
- "this is some unreal timing" [~40%]
- "cherry on the cake were the bundles" [~56%]
- "there was a twist in the tail" [~62%]
- "this is the third snatch" [~72%]
- "an offer that they could not refuse" [~82%]
- "profit profit and profit" [~92%]

**H. What a copycat would miss**
- The toy merger is built so that the outside investor (Nikhil) ends with control through two stakes, which is exactly how Reliance gets 63.16% with a 16% direct stake. The toy is not just simple, it has the same twist as the real deal (I).

**I. Loophole and fix**
- Charts with mislabelled metrics and two different Disney values weaken the central puzzle. Rule: every chart names its metric (subscribers, MAU, views) and source on screen; when two values of the same thing appear, explain the difference or use one.

---

### 137. How Did Adani Group Bounce-back from the Hindenburg Fiasco? | Detailed Business Case Study (TXaRvGshcM8, est. Feb 2024, 21:50, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | Hindenburg report 24 Jan 2023: fraud, manipulation, shell companies | narrator + Reuters-style clips | news outlet (clip) / short-seller report | NONE | Hindenburg Research report (hindenburgresearch.com, Jan 2023) | 1 |
| ~3% | group lost $110B in 10 days; Adani's wealth $121B to $61B | none | rich list / market data | NONE | Bloomberg Billionaires Index; NSE market cap data | 2 (on air: none) |
| ~4% | wealth back from $37.7B to about $101B in a year | none | rich list | NONE | Bloomberg Billionaires Index | 2 (on air: none) |
| ~5% | record cash Rs 4,895 cr "= $5.5B"; 5-year EBITDA CAGR 26.3%; H1 EBITDA +47%, best half ever | "when we looked deeper" | company statement (investor deck) | VAGUE | Adani Portfolio "Credit Update" investor presentation, H1 FY24 (adani.com) | 3 (company self-report) |
| ~9% | Adani net worth $19B (2019) to $120B+ (2022); lowest group stock +98% in 3 years | chart, table | rich list / market data | NONE | Bloomberg; NSE price history | 2 (on air: none) |
| ~10% | APSEZ 94% of private ports; largest coal trader; largest CGD; largest private thermal | none | company statement | NONE | Adani company annual reports (self-claims) | 3 |
| ~17% | allegation 1: share pledging; Think Tech / Shreya worked example | narrator | short-seller report / own calculation | NONE | Hindenburg report (leverage section) | 1 (on air: none) |
| ~30% | allegation 2: 5 of 7 listed companies have current ratio below 1 | "the Hindenburg report pointed out" | short-seller report | NAMED | Hindenburg report | 1 |
| ~31% | other allegations "easily addressed" in our special episode | own back catalogue | own back catalogue | NAMED (self) | n/a | 3 |
| ~33% | Adani stocks rally, up to 20% intraday | TV clip | news outlet (clip) | NONE | NSE price data | 2 |
| ~48% | prepaid $2.15B share-backed loans by 12 Mar; $500M Ambuja loan repaid | narrator + clip | company statement / news | NONE | Adani Group stock exchange statements (Mar 2023) | 1 (on air: none) |
| ~53% | called off the Rs 20,000 cr FPO after full subscription, returned money | none | company filing | NONE | Adani Enterprises exchange filing (1 Feb 2023) | 1 (on air: none) |
| ~55% | GQG Rs 15,446 cr in 4 companies; US DFC $553M for Colombo port; IHC $400M in Adani Enterprises; QIA 2.7% of Adani Green for $474M | none | company filing / news | NONE | exchange filings; DFC press release (Nov 2023); Reuters | 1 (on air: none) |
| ~60% | EBITDA 9M FY24 +58%; debt/EBITDA 3.8 to 2.5; D/E 0.67 vs 1.52; DSCR 1.47 to 2.12 | none | company statement | NONE | Adani Portfolio Credit Update presentations | 3 (company self-report) |
| ~65% | core infra 82.8% of EBITDA, +23%; Rs 7 lakh cr capex plan | none | company statement | NONE | Adani investor presentations | 3 |
| ~67% | may sell 43.97% Adani Wilmar stake; FMCG margin 2-3% vs ports 62%, power 37.7% | none | company filing | NONE | AEL shareholding; company results (EBITDA margins) | 1 (on air: none) |
| ~68% | Adani Enterprises EBITDA +99%; "we couldn't find" why | admitted gap | company filing | n/a | AEL quarterly results presentation (segment EBITDA) | 1 |
| ~71% | airports Q3 FY24: new routes, airlines, flights (numbers garbled); Navi Mumbai on track for Dec 2024 | narrator + clip | company statement | NONE | AEL Q3 FY24 results presentation; CIDCO | 3 |
| ~74% | "market research says" 85M passengers; 0.1 trips per capita, 0.6 by 2032 | "the market research says" | consultancy | VAGUE | CAPA India / ICRA aviation outlook; AAI traffic data (lead) | 2 |
| ~77% | India turned net importer of copper; imports Rs 11,636 cr FY23 vs Rs 1,9xx cr FY18; EVs use 2.5x copper | none | govt statistic / industry | NONE | Ministry of Mines annual report; tradestat; International Copper Association | 1 (on air: none) |
| ~80% | Sterlite Thoothukudi made 40% of India's copper, shut after protests | narrator + clip (Vedanta statement) | company statement / news | NONE | Vedanta annual report; Madras HC and SC orders | 1 (on air: none) |
| ~83% | Mundra copper smelter 500,000 t, $1.2B | none | company statement | NONE | Kutch Copper / AEL press releases | 3 |
| ~86% | cancelled road assets ($375M) and DB Power deal | none | news / company filing | NONE | AEL exchange filings (DB Power termination, Feb 2023) | 1 (on air: none) |
| ~89% | "Supreme Court has already given a clean sheet" | none | court/judgment | NONE | Vishal Tiwari v Union of India, SC judgment 3 Jan 2024 | 1 (on air: none) |
| ~93% | lesson from "a very close friend of mine, Neil" | personal network | personal experience | NAMED (friend) | own | 3 |
| ~96% | "once a great man said" bricks and castle | quote | quote | VAGUE | David Brinkley quote (lead) | 3 |

**B. Unsourced load-bearing numbers**
- The hook's recovery numbers (record cash, EBITDA +47%) come from the company's own investor decks, not named and not marked as self-reported.
- Every ratio in the comeback (debt/EBITDA, D/E, DSCR) is company-reported.
- The "SC clean chit" (the trust payoff).

**C. Research moves**
- Restated the short-seller's allegations, then explained each with a toy company (Think Tech, promoter Shreya) reused 3 times (pledge, margin call, vicious cycle) (E).
- Read company credit presentations for ratios (I: numbers match that deck format).
- Built a timeline of prepayments, FPO refund and investor deals from filings and news (E).
- Deep-dived 2 flagship projects (airport, copper) with demand and import data (E).
- Admitted a gap (why AEL EBITDA rose 99%) (E).
- Lessons from a friend and a quote (E).

**D. Research path reconstruction**
1. Hindenburg report (Jan 2023) and the crash coverage.
2. Bloomberg wealth charts for the fall and recovery.
3. Adani Portfolio credit update decks (cash, EBITDA, ratios).
4. Exchange filings and news on prepayments and the FPO refund.
5. Investor deals (GQG, DFC, IHC, QIA) from news.
6. Segment margins and Wilmar stake (results, shareholding).
7. Airport plans (company, CIDCO); aviation per-capita forecasts.
8. Copper import data, Sterlite closure history, Mundra smelter.
9. Cancelled deals (DB Power).
10. SC judgment Jan 2024; lessons.

**E. Suspect claims**
- (TOP) "Supreme Court has already given a clean sheet" [~89%]: on 3 Jan 2024 the court declined to move the probe from SEBI to an SIT and asked SEBI to finish its pending probes; that is not a clean chit on the allegations (X). Error: overstated court outcome. Check: judgment text, Vishal Tiwari v Union of India (2024).
- (TOP) The allegations are recast as share pledging and current ratio, while the core claims (offshore shell entities, stock manipulation, accounting) are called "easily addressed" in another episode [~16-31%] (I). Error: straw man (weakest allegations answered, strongest skipped). Check: Hindenburg report contents; SEBI probe status.
- (TOP) "Cash balance Rs 4,895 cr which is $5.5 billion" [~5%]: Rs 4,895 cr is about $0.6B; $5.5B would be about Rs 45,000+ cr (I) (possible caption error). Error: unit mismatch. Check: Adani H1 FY24 credit update.
- IHC "$400M into Adani Enterprises" listed as a post-crisis investor [~57%]: IHC's $400M was its subscription to the FPO that was called off and refunded (X, check). Error: wrong timing.
- Company self-claims ("94% of private ports", "largest CGD", EBITDA ratios) told as facts (I). Error: self-claim as fact.
- "Profit margin" of ports 62% and power 37.7% [~67%]: these look like EBITDA margins (I). Error: wrong metric name.
- Sterlite "shut down due to protests" [~80%]: leaves out the May 2018 police firing that killed 13 protesters, the reason the plant was closed (X). Error: omission.
- "Navi Mumbai on track for Dec 2024" [~72%]: a company target stated as a schedule (I). Error: projection as fact.

**F. Story bank**
- Incidents: the 10-day crash [~3%] (hook); FPO cancelled and money returned [~53%] (trust move); $2.15B prepaid ahead of schedule [~49%] (turning point); GQG's Rs 15,446 cr bet [~55%] (credibility); Sterlite closure and the Mundra smelter [~80-83%] (national angle).
- Analogies: Think Tech and promoter Shreya pledging shares, then margin call, then vicious cycle [~18-47%] (one toy reused 3 times, very teachable); "vicious cycle into virtuous cycle" [~51%] (cycle diagram); current ratio as "twice the money needed for the next year" [~29%]; "Indians take one flight every 10 years" [~74%].
- Worked examples: 60M shares x Rs 500 = Rs 3,000 cr; 3M pledged = Rs 150 cr for a Rs 100 cr loan; crash to Rs 100 means 12M more shares needed [~18-41%]; current ratio 50/25 = 2 [~29%].
- Twists and knots: "the report may have been good for them" opens [~5%], closes with ratios and investors [~63%]; "how did EBITDA grow 99%?" opens [~68%], left open (gap admitted).
- Emotion: "an attack on India" clip [~2%]; "a very big win for India also" [~76%] (patriotic frame).

**G. Language bank**
- "in the next one year something magical happened" [~4%]
- "when we looked deeper we realized" [~5%]
- "please skip to this time stamp" [~17%]
- "remember this example because we will use it later" [~23%]
- "was it risky absolutely yes" [~24%]
- "absolutely stunning to me as a student of business" [~34%]
- "listen to this very very carefully" [~37%]
- "Yes you heard that right" [~68%]
- "the sad fact over here is" [~69%]
- "once a great man said" [~96%]

**H. What a copycat would miss**
- One toy company carries three finance concepts in sequence, so the viewer never meets a new character when the idea gets harder. Skip-ahead timestamps let experts move on without losing beginners (I).

**I. Loophole and fix**
- The comeback is told almost entirely from the company's own decks, the court outcome is overstated, and the hardest allegations are set aside. Rule: in any controversy story, list the accuser's top 3 allegations in their own words and give the status of each from an independent source (regulator, court); mark every company-deck number as "company-reported".

---

### 138. Can MODI's GOLDEN TEAM hit the 10 Trillion dollars GDP dream for India? | Economic Case Study (hjVama9Id8M, est. late 2023 to early 2024, 23:48, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | Modi: India went from 10th to 5th largest; "35-45 trillion by 2047 according to the IMF" | clips | official statement / news | NONE (clip) | PM's US Congress address (Jun 2023); IMF WEO (projects only ~5 years ahead) | 1 |
| ~2% | CEOs pledging investment in India | clips | founder/official statement | NONE | CEO statements (clips, dates mixed) | 2 |
| ~7% | China liberalised 1978 (Deng); economy now almost 5x India | documentary clip + narrator | documentary / multilateral | NONE | World Bank WDI GDP (current US$) | 1 (on air: none) |
| ~10% | India liberalised 1991, "13 years late"; Manmohan Singh clips | archive clips | documentary | NONE | 1991 budget speech (indiabudget.gov.in) | 1 |
| ~14% | China's hectic growth came "exactly 30 years after liberalization", 2008-2023 | none | own framing | NONE | World Bank WDI GDP growth (China) | 1 (on air: none) |
| ~18% | India eyes $100B annual FDI | clip | news outlet (clip) | NONE | DPIIT FDI factsheets | 1 |
| ~18% | 3 challenges blocking superpower status | "a report from the Blume Ventures" | VC report | NAMED | Blume Ventures Indus Valley Annual Report (2023) | 2 |
| ~29% | growth chart: 3.1% after 2008 then 8.5%; -5.8% Covid then 9.1%; today 6%, China 4.7%, US 1.4%, world 2.7% | chart | govt statistic / multilateral | NONE | MoSPI national accounts; IMF WEO | 1 (on air: none) |
| ~31% | 5th in GDP, 140th in per capita; Mexico 6x, China 5x, Indonesia 2x, Bangladesh "$9 ahead" | "look at this picture" | multilateral | VAGUE | IMF WEO database (GDP per capita, current prices) | 1 |
| ~33% | GDP split: 60% private consumption, 11% government, GFCF India 29% vs China 43% | graph | govt statistic / multilateral | NONE | MoSPI; World Bank WDI NE.GDI.FTOT.ZS | 1 (on air: none) |
| ~37% | loom example: 20 looms x 100 m, new loom Rs 10 lakh adds 200 m (+10%) | own hypothetical | own calculation | n/a | n/a | n/a |
| ~47% | India GFCF never above 35% (2001-2023); China above 40% since 2003 | graph | multilateral | NONE | World Bank WDI | 1 (on air: none) |
| ~49% | China invests 40% of $18T = $7.2T, over 2x India's $3.5T GDP; India about $1T, 1/7th | none | own calculation | NONE | own maths on WDI | n/a |
| ~52% | private credit/GDP: India 23.8% (1991) to 54.7% (2020); China 182%, Korea 164%, Vietnam 115% | graph | multilateral | NONE | World Bank WDI FS.AST.PRVT.GD.ZS | 1 (on air: none) |
| ~53% | 182% of China's "$8 trillion" GDP = $32.76T; India 54% of $3T = $1.62T; 20x | none | own calculation | NONE | own maths ("$8 trillion" is a slip or caption error for $18T) | n/a |
| ~57% | gross NPAs 5% to 15% (2015-2018) | none | central bank | NONE | RBI Financial Stability Report (GNPA ratio) | 1 (on air: none) |
| ~59% | 2019 corporate tax cut to 22%; Rs 1.5 lakh cr revenue forgone | news clips | news outlet (clip) / budget | NONE | Taxation Laws (Amendment) Ordinance, Sep 2019; Finance Ministry statement | 1 |
| ~65% | Ravi's textile cash-flow gap (Rs 1 lakh in, Rs 1.5 lakh out, 60-day credit) | own hypothetical | own calculation | n/a | n/a | n/a |
| ~73% | MSMEs over 29% of GDP and 50% of exports | none | govt statistic | NONE | MSME Ministry annual report (msme.gov.in) | 1 (on air: none) |
| ~74% | MSME loans at 15-50%; Rs 5-10k processing on Rs 50k loan | none | none | NONE | RBI expert committee on MSMEs (2019) (lead) | 1 (on air: none) |
| ~77% | MSME credit gap $530B | none | multilateral | NONE | IFC "Financing India's MSMEs" (2018) or SME Finance Forum (lead) | 2 (on air: none) |
| ~78% | OCEN; land banks; own episodes | own back catalogue | own back catalogue | NAMED (self) | iSPIRT OCEN docs; Gujarat land bank portal | 3 |
| ~80% | 1.5% pay tax, 0.3% pay 80%; affluent class smaller than Australia | chart | govt statistic / VC report | NONE | Income Tax Dept data; Blume report | 1 (on air: none) |
| ~85% | government debt/GDP above Mexico and China, near Brazil | graph | multilateral | NONE | IMF Fiscal Monitor (general government gross debt) | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- "China's boom came 30 years after liberalisation" (the hook's whole hope-then-twist rests on it).
- GFCF 29% vs 43% and private credit 54.7% vs 182% (hurdles 1 and 2), shown as World Bank-style charts with no source said.
- $530B MSME credit gap.
- The "$35-45 trillion by 2047 according to the IMF" clip.

**C. Research moves**
- Anchored on one VC report's 3 challenges (Blume) and re-explained each (E).
- GDP decomposition and cross-country ratios (World Bank-type data) (I).
- Two invented micro-businesses to explain macro terms (loom mill for GFCF, Ravi for MSME cash flow) (E).
- Scale shocks by converting ratios to dollars (China's investment = 2x India's GDP) (E).
- Defended a policy with an election-timing argument (E).
- Linked 4 earlier episodes (White Paper, banking crisis, OCEN, land banks) (E).
- Closed the 3 hurdles into a loop (low tax base, government debt, low capex) (E).

**D. Research path reconstruction**
1. Clip montage: PM's US Congress speech, IMF and CEO statements.
2. China vs India GDP history (World Bank WDI).
3. Blume Indus Valley report: the 3 challenges.
4. IMF growth table (India vs China, US, world).
5. IMF per-capita ranking.
6. MoSPI GDP by expenditure; World Bank GFCF by country.
7. World Bank private credit to GDP by country.
8. RBI FSR on NPAs; 2019 corporate tax cut coverage.
9. MSME data (Ministry, IFC credit gap).
10. Income-tax base (reused); IMF government debt comparison.
11. Solutions from own past episodes.

**E. Suspect claims**
- (TOP) China's boom came "exactly 30 years after liberalization" (2008 to 2023) [~14%]: China's fastest growth ran from the 1980s to 2007, and growth slowed after 2010 (X). Error: invented pattern used as a forecast for India. Check: World Bank WDI NY.GDP.MKTP.KD.ZG, China 1978-2023.
- (TOP) Corporate tax cut "not to please corporates or win votes", proved by timing (Sep 2019, after the election) [~62-63%] (I). Error: motive asserted from timing alone (opinion as proof). Check: none can prove motive; present it as the government's stated rationale (Finance Ministry statement, Sep 2019).
- (TOP) MSME loans "15, 30 and sometimes 50% interest" because processing costs are 10% of a Rs 50k loan [~74-76%] (I): a one-time fee does not become a 30-50% yearly rate, and no source is given. Error: leaky logic plus unsourced. Check: RBI MSME expert committee report (2019); SIDBI MSME Pulse.
- "$35-45 trillion by 2047 according to the IMF" [~1%]: the IMF does not publish 2047 projections (X). Error: misattributed forecast (clip). Check: IMF WEO horizon.
- Gross NPAs "5% to 15%" [~57%]: the all-bank GNPA peak was about 11% (Mar 2018); about 15% was public sector banks (X, check). Error: mixed scope. Check: RBI FSR Jun 2018.
- "Bangladesh is $9 ahead of us" [~32%]: unclear figure (possible caption error). Check: IMF WEO per capita.
- Title "Modi's Golden Team": no team is discussed in the body (E). Error: title promise not delivered.
- "MSMEs 50% of exports" [~73%]: ministry figures are about 43-45% (X, check). Error: rounded up.

**F. Story bank**
- Incidents: PM's speech to the US Congress [~5%] (hope); Deng's 1978 reforms and India's 1991 reforms (archive clips) [~7-13%] (parallel); farmers asking why Rs 1.5 lakh cr went to corporates, not MSP [~61%] (emotion, counterargument).
- Analogies: "this graph is an illusion" (GDP rank vs per-capita rank) [~31%] (strong reframe); Indian Textiles Ltd loom [~37-41%] (exact for GFCF); Ravi's cash-flow gap [~65-72%] (exact for working capital); the affluent class is smaller than Australia, the rest like the poorest African countries [~81%]; "China can approve land for Apple tomorrow" [~92%]; "sone ki chidiya" past [~97%].
- Worked examples: 40% of $18T = $7.2T vs India's $3.5T GDP [~49%]; private credit 182% of $18T vs 54% of $3T, 20x [~53%]; Ravi's Rs 1 lakh deficit [~70%].
- Twists and knots: "do you believe India can be a superpower?" opens [~2%]; "this is great news, well not really" [~18%] flips it; the 3 hurdles close into one loop [~88%].
- Emotion: national aspiration; "we will again miss the train" [~97%].

**G. Language bank**
- "I have a question for you" [~2%]
- "this is fantastic right ... well not really" [~18%]
- "I repeat India will not become an economic superpower" [~19%]
- "you have my personal guarantee" [~27%]
- "this graph is an illusion" [~31%]
- "hiding a very critical problem in plain sight" [~31%]
- "what the hell is this gross fixed capital formation" [~36%]
- "this is a disastrous difference" [~47%]
- "this again begs the question" [~55%]
- "if you're a Think School student you already know" [~86%]

**H. What a copycat would miss**
- The three hurdles are not a list; the last one (tiny tax base, so government debt) feeds back into the first (low capital formation). Closing the loop makes the diagnosis feel complete and gives the ending its weight (I).

**I. Loophole and fix**
- An invented historical pattern (China's boom 30 years after reform) carries the hook, and a policy motive is "proved" by timing. Rule: any "history repeats in N years" claim must be checked against the actual growth series before air; motives are reported as stated rationale with a source, never as proven.

---

### 139. Aam Aadmi Party Honest Report Card: Did they really change Delhi? | Political Case study (AuDbtP_iCJ8, est. early 2024, 21:53, views: not in repo)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | AAP won Delhi (2015); Kejriwal beat a 3-time CM by about 22,000 votes | news clips | news outlet (clip) | NONE | ECI Delhi assembly results 2013, 2015, 2020 | 1 |
| ~2% | previous AAP marketing episode | own back catalogue | own back catalogue | NAMED (self) | n/a | 3 |
| ~8% | health index: Delhi 5.4 (rank 11), Kolkata 21st, Chennai 67th, Mumbai 76th | sponsor read | survey/poll (index) | NONE | a global "healthiest cities" index (lead) | 3 |
| ~8% | "every second guy below 30" has early hair loss | sponsor read | none | NONE | sponsor claim | 3 |
| ~16% | promise list document in the description; BJP report card | own document | own research | NAMED (self) | AAP manifestos 2015 and 2020 (aamaadmiparty.org) | 1 |
| ~22% | promised 900 health centres, 30,000 beds (4,000 maternity), 5 beds per 1,000 | "2015 and 2019 manifestos" | founder/official statement (manifesto) | NAMED | AAP Delhi manifestos 2015 and 2020 | 1 |
| ~24% | built 783 clinics (Mohalla, polyclinics etc.) and 14,000 beds | none | govt statistic | NONE | Delhi Economic Survey; Delhi Health Dept (delhi.gov.in) | 1 (on air: none) |
| ~26% | Delhi had 2.9 beds per 1,000 in 2020 | "according to a World Health Organization report" | multilateral | NAMED | WHO does not usually publish city figures; likely Delhi Economic Survey / Statistical Handbook (lead) | 2 |
| ~27% | asks AAP leaders to send updated bed data for a pinned comment | own | n/a | n/a | n/a | n/a |
| ~28% | health spending CAGR 20% (AAP) vs 14% (Congress) | graph | budget document | NONE | Delhi budget documents (Finance Dept) | 1 (on air: none) |
| ~30% | promised 500 schools, 20 colleges, Rs 10 lakh education loan guarantee | manifesto | founder/official statement | NAMED | AAP manifesto 2015 | 1 |
| ~33% | built 60 schools and 20,000 classrooms ("equal to 500 schools", AAP says); ratio 1:66 to 1:45; education CAGR 22% vs 13% | none | govt statistic / party claim | NONE | Delhi Economic Survey; Directorate of Education; budget documents | 1 (on air: none) |
| ~39% | Delhi govt does not control police | none | law | NONE | GNCTD Act; MHA | 1 |
| ~40% | promised 10,000 Mahila Suraksha Dal, 5,000 bus marshals, SOS, CCTV | manifesto | founder/official statement | NAMED | AAP manifestos | 1 |
| ~42% | 8,000 bus marshals; CCTV in 96% of buses; Delhi first in cameras: 1,826.6 per sq mile | none | think tank / news | NONE | Comparitech CCTV city study (2021); DTC data | 2 (on air: none) |
| ~45% | Delhi first in rate of FIRs for crimes against women (2022); 10% of CCTVs offline | none | govt statistic | NONE | NCRB "Crime in India 2022" (ncrb.gov.in); RTI-based news for CCTV | 1 (on air: none) |
| ~48% | free power up to 200 units; 50% off for 200-400 units, capped (said Rs 850) | none | regulator / scheme | NONE | Delhi power subsidy orders; DERC tariff orders (derc.gov.in) | 1 (on air: none) |
| ~53% | discoms not reimbursed on time | none | news | NONE | DERC orders; news (lead) | 2 (on air: none) |
| ~56% | target 20% solar by 2025; 9% in 2023 | none | govt policy | NONE | Delhi Solar Policy 2016; Delhi Economic Survey | 1 (on air: none) |
| ~60% | Delhi needs 3.3 billion litres a day, supplies 2.34 billion | none | govt statistic | NONE | Delhi Jal Board; Delhi Economic Survey (figures usually in MGD) | 1 (on air: none) |
| ~61% | only 251 of 1,742 unauthorised colonies have piped water | none | govt statistic | NONE | Delhi Jal Board coverage data | 1 (on air: none) |
| ~65% | 20,000 litres of free water a month delivered; groundwater over-drawn | none | govt statistic | NONE | DJB; Central Ground Water Board Delhi reports | 1 (on air: none) |
| ~69% | promised 500+ km metro; network 392 km; 85 feeder buses (2022) | none | company statement | NONE | DMRC network data (delhimetrorail.com) | 1 (on air: none) |
| ~72% | Delhi pollution and Diwali smog | news clips | news outlet (clip) | NONE | CPCB AQI bulletins | 1 |
| ~78% | sewage 792 MGD generated, STP capacity 667 MGD at 71%; 565 treated, 227 untreated into Yamuna | none | regulator | NONE | DPCC / DJB STP status reports; NGT filings | 1 (on air: none) |
| ~81% | only 30% of waste segregated at source | none | govt statistic | NONE | MCD / Delhi govt SWM data (lead) | 1 (on air: none) |
| ~82% | promised 33% less air pollution; 206 days outside "poor" in 2022 vs 109 days below 200 in 2015 | none | regulator | NONE | CPCB annual AQI day counts; CAQM | 1 (on air: none) |
| ~88% | debt Rs 29,6xx cr = 8.62% of GSDP (2011-12) vs Rs 41,481.5 cr = 4.59% (2022) | none | govt statistic | NONE | RBI State Finances report; Delhi budget documents | 1 (on air: none) |
| ~92% | interest/revenue 13.03% to 6.64% (2011 to 2022) | none | central bank | NONE | RBI State Finances report | 1 (on air: none) |
| ~94% | fiscal deficit Rs 3,942 cr (2013-14) to surplus Rs 113 cr (2017-18) | "as per the CAG report" | audit (CAG) | NAMED | CAG State Finances Audit Report, Delhi (cag.gov.in) | 1 |

**B. Unsourced load-bearing numbers**
- Delivery numbers for every promise (783 clinics, 14,000 beds, 60 schools, 8,000 marshals, 392 km): no source on air for most.
- Water coverage (251 of 1,742 colonies) and the sewage gap.
- Debt and interest ratios (RBI not named; only the fiscal deficit cites CAG).

**C. Research moves**
- Promise audit: collected manifesto promises and grouped them into 6 categories (E).
- For each, promise, status, verdict, nuance (E).
- Apples-to-apples comparison: Delhi under AAP vs Delhi under Congress, not vs other states (E).
- Used budget CAGRs to compare priorities across regimes (E).
- Cited the CAG once for state finances (E).
- Invited the party to send better data and put the full document in the description (E).

**D. Research path reconstruction**
1. AAP manifestos (2015, 2020) and the earlier BJP report card template.
2. Delhi Economic Survey and Health Dept for clinics and beds.
3. Bed-per-1,000 figure (attributed to WHO).
4. Delhi budget documents for health and education CAGRs.
5. Education data (Directorate of Education).
6. Women's safety: bus marshal news, CCTV city rankings (Comparitech), NCRB 2022.
7. Power subsidy orders; discom dues news; Delhi Solar Policy.
8. Water: DJB supply and colony coverage; groundwater reports.
9. DMRC network length; feeder buses.
10. Pollution: CPCB AQI days; DPCC sewage data; waste segregation.
11. RBI and CAG state finance reports for debt, interest, deficit.

**E. Suspect claims**
- (TOP) "Only 251 of 1,742 unauthorised colonies have piped water" [~61%]: Delhi Jal Board reports claimed much wider coverage by 2023 (X, check); 251 may be an old baseline. Also demand 3.3 vs supply 2.34 billion litres [~60%] looks like a unit mix-up (Delhi water is usually quoted as about 1,000-1,300 MGD, i.e. 4.5-6 billion litres) (I). Error: outdated or wrong unit. Check: DJB / Delhi Economic Survey 2023.
- (TOP) Air pollution "promised 33% reduction, and successful" measured by days with AQI below 200 [~82%]: the promise is about pollution levels, the proof is a day count, and weather and NCR-wide measures are not separated (I). Error: metric mismatch plus causal credit. Check: CPCB annual PM2.5 averages 2015 vs 2022.
- (TOP) An "honest report card" that leaves out the Delhi excise policy case (minister Manish Sisodia arrested Feb 2023) and the Nov 2023 discharge of bus marshals [~42%] (X). Error: one-sided omission. Check: news archives; Delhi govt orders on marshals.
- "according to a World Health Organization report" Delhi had 2.9 beds per 1,000 [~26%]: city-level bed counts come from the state's own surveys (I, check). Error: likely misattribution.
- Sewage maths [~79%]: 71% of 667 MGD capacity is about 474 MGD, while 565 is 71% of the 792 MGD generated (I). Error: two different "71%" mixed.
- "2015 and 2019 manifestos" [~22%]: Delhi assembly polls were 2015 and 2020 (X). Error: wrong year.
- Debt/GSDP comparison [~88%]: Delhi's police and land costs sit with the Centre, so its debt ratios are not like a full state's (I). The video itself says it avoids state comparisons, which is right, but does not explain why the ratios look so good. Error: missing context.
- "Instead of giving you my own opinion" [~97%] right after "without a doubt AAP performed brilliantly" [~95%] (E). Error: internal contradiction.

**F. Story bank**
- Incidents: Kejriwal beating a 3-time CM [~1%] (underdog hook); Diwali smog clip [~73%] (emotion).
- Analogies: few; "Delhi is still a toxic gas chamber" [~84%]; "freebie king vs revolution" framing [~3%]; "a conflict between humanity and legality" (water to unauthorised colonies) [~63%] (handed to the viewer).
- Worked examples: classrooms vs schools [~33%]; power subsidy slabs [~48%]; sewage balance 792 vs 565 vs 227 [~79%].
- Twists and knots: "is he really revolutionary or faking it?" opens [~5%], left to the viewer [~97%]; women's safety: "100% credit" [~45%] then "still the most unsafe city" [~45%] (credit then criticism inside one category).
- Emotion: Delhi residents asked to comment from lived experience [~98%].

**G. Language bank**
- "while some call him the freebie king" [~3%]
- "is he faking his revolution" [~5%]
- "on the basis of data and not propaganda" [~17%]
- "if any AAP leader is watching this episode" [~27%]
- "for this I will give them 100% credit" [~45%]
- "bro so what if middle class people are benefiting" [~52%]
- "a major conflict between humanity and legality" [~63%]
- "it's not right to comment on this until 2025" [~57%]
- "by a large large large extent" [~84%]
- "instead of giving you my own opinion" [~97%]

**H. What a copycat would miss**
- Each category mixes credit and criticism in the same breath ("100% credit... but still the most unsafe city"), so neither side can call the video biased. The fixed 4-beat pattern (promise, status, verdict, nuance) makes a 30-item audit easy to follow (I).

**I. Loophole and fix**
- The audit is only as good as its status numbers, and several are old, unsourced or in the wrong unit, while major controversies are left out. Rule: every status line carries a source and a date; an "honest report card" must include the top controversies of the term in a separate row, with their legal status.

---

### 140. Guide to make your product addictive | Duolingo Business Case Study (BanDS5A-hLU, est. Feb 2024, 21:41, views: not in repo)

Note: captions marked "English" (not auto-generated) for this file.

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0% | Vineeta: you need a huge TAM; Ritesh: big brain plus big heart | "a podcast with the sharks of Shark Tank India" | interview/podcast | NAMED | Think School podcast episode with Shark Tank India judges | 3 |
| ~4% | Byju's losses rose 1.8x, Rs 4,564 cr (FY21) to Rs 8,245 cr (FY22); edtech about 9,000 of 18,000 startup layoffs | news clip | news outlet (clip) | NONE | Byju's FY22 filings (MCA); layoff trackers (Inc42 / Entrackr) | 1 |
| ~6% | edtechs spent Rs 20-50k to sell a Rs 10,000 course | "when digging deeper ... we found" | none | VAGUE | investigative reports on edtech CAC (lead: The Ken, Morning Context) | 3 |
| ~9% | best friend Mayur on a 180-day streak | personal | personal experience | NAMED (friend) | own | 3 |
| ~13% | Duolingo clips: 100 courses in 40+ languages, 74M MAU, #1 education app, $1B valuation | founder / news clips | interview / news | NONE | Duolingo shareholder letters (investors.duolingo.com) | 1 |
| ~16% | started 2011 by a CS professor and a student; later "in 2012 Luis and his student Severin" | none | company history | NONE | Duolingo S-1 (2021), sec.gov | 1 (on air: none) |
| ~17% | 800 million downloads; 2 million test takers | none | company statement | NONE | Duolingo shareholder letters; DET site | 1 (on air: none) |
| ~18% | Jan 2024: top language apps 26.7M downloads, Duolingo 16.3M, more than next 10 combined | none | industry data | NONE | Appfigures / Sensor Tower / Statista app download data (lead) | 2 (on air: none) |
| ~23% | Luis's 3 observations: language easier than physics, 1B+ TAM, $500 courses; a waiter gets a 30% raise with English | none | interview | NONE | Luis von Ahn interviews and talks (lead) | 2 |
| ~32% | over 50% of free-course sign-ups never finish | none | none | NONE | MOOC completion studies (lead) | 2 (on air: none) |
| ~32% | Duolingo retained-user share 68% (Oct 2023) vs Brainly, Babbel; Royal Match 66%, Candy Crush 64% | none (chart) | industry data | NONE | data.ai / Sensor Tower / Statista retention chart (lead) | 2 (on air: none) |
| ~34% | Hook model: trigger, action, variable reward, investment | "the hooked model" from Nir Eyal's book Hooked | book | NAMED | Nir Eyal, "Hooked" (2014) | 2 |
| ~37% | persona notifications (Duo, Lily); sent 24 hours after the last session; stop after 7 days with a passive-aggressive note | none | company statement | NONE | Duolingo blog posts on notifications (blog.duolingo.com) | 1 (on air: none) |
| ~43% | Duolingo memes ("beg for your life in Spanish") | social clips | social media post | NONE | social media | 3 |
| ~47% | 1948: Skinner's two rats, fixed vs variable rewards; pigeons pecked 2.5 times a second for 16 hours, 87,000 times in 14 hours | none | academic paper | NONE | Ferster and Skinner, "Schedules of Reinforcement" (1957); Skinner 1948 "Superstition in the pigeon" | 1 (on air: none) |
| ~53% | Google Pay scratch cards as variable reward | personal / common experience | personal experience | NONE | own | 3 |
| ~58% | IKEA effect; Facebook 5,000 friends | none | academic | NONE | Norton, Mochon and Ariely (2012), "The IKEA effect" | 1 (on air: none) |
| ~64% | 3 million users with a 365+ day streak (2023) | none | company statement | NONE | Duolingo shareholder letter (2023) | 1 (on air: none) |
| ~65% | leagues: 30 users, weekly, top 10 promoted, bottom 5 demoted, 10 leagues, Diamond tournament | none | company product | NONE | Duolingo help centre | 1 (on air: none) |
| ~75% | DET launched 2016; Ritesh's "big heart" callback | none | company history | NONE | Duolingo English Test history | 1 (on air: none) |
| ~76% | 1.3M Indian students abroad (2022); over 50% prefer English-speaking countries | none | govt statistic | NONE | MEA reply in Parliament | 1 (on air: none) |
| ~79% | IELTS/TOEFL Rs 16-17k; 5 free score sends then Rs 250 each | none | company | NONE | IDP / British Council / ETS fee pages | 1 (on air: none) |
| ~82% | Luis had to travel abroad from Guatemala to take TOEFL | none | interview | NONE | von Ahn interviews | 2 |
| ~84% | only 78 IELTS centres vs 1.3-1.4M takers a year, about 17,9xx per centre | none | none | NONE | IDP / British Council India test-centre lists | 1 (on air: none) |
| ~86% | DET: adaptive, under 1 hour, video interview, Rs 5,000 (1/3 the cost), results in 2 days, unlimited sends, 5,000+ programs, takers from 1,200 Indian cities (2022) | none | company statement | NONE | englishtest.duolingo.com; Duolingo India press releases | 1 (on air: none) |

**B. Unsourced load-bearing numbers**
- The retention comparison with Candy Crush and Royal Match (the hook's "stunning" stat), metric not defined.
- 16.3M of 26.7M downloads.
- The edtech CAC (Rs 20-50k for a Rs 10k course) that sets up the whole thesis.
- 78 IELTS centres vs 1.3-1.4M takers.

**C. Research moves**
- Started from the host's own podcast insight (TAM, big heart) (E).
- Diagnosed a sector crash (edtech) and turned it into one principle (retention beats acquisition) (E).
- Used a personal friend's behaviour as the discovery moment (E).
- Applied a book framework (Hooked) step by step to one app (E).
- Told psychology experiments as stories (Skinner) (E).
- Teardown of product features (notifications, XP, streaks, leagues) from using the app (I).
- Built the expansion section (DET) from official fee pages and company claims (E).
- The IELTS block here was reused almost word for word in #128 (E).

**D. Research path reconstruction**
1. Own Shark Tank India podcast notes.
2. Edtech crash news (Byju's results, layoff trackers).
3. Edtech CAC estimates from long-form reporting.
4. Duolingo company data (S-1, shareholder letters, founder interviews).
5. App download and retention rankings (Sensor Tower / data.ai / Statista).
6. Nir Eyal's "Hooked" for the framework.
7. Duolingo blog on notification timing and personas.
8. Skinner reinforcement experiments (psychology texts or articles).
9. IKEA effect paper; streak and league features (Duolingo help pages).
10. DET vs IELTS/TOEFL pricing and centres; MEA student numbers.

**E. Suspect claims**
- (TOP) "1948 experiment ... two rats ... variable reward" [~47%]: Skinner's 1948 paper was "Superstition in the pigeon"; variable-ratio schedules were reported in Ferster and Skinner (1957); the pigeon peck counts have no source (X). Error: misdated and blended experiments. Check: the two primary texts.
- (TOP) "78 IELTS test centres vs 1.3-1.4M takers" [~84%]: no source, and the same line reappears in #128; IELTS in India runs through two providers with many venues (X, check). Error: unsourced and likely low. Check: IDP and British Council India test-location lists.
- (TOP) Retention "68% vs Royal Match 66% vs Candy Crush 64%" [~32%]: the retention type (day 1, day 30, share of retained users) is not defined, and categories differ (I). Error: undefined metric. Check: the source chart (data.ai / Sensor Tower), its definition and date.
- Founding "2011" [~16%] vs "in 2012 Luis and his student" [~27%]: founded 2011, public launch 2012 (X). Error: internal inconsistency (minor).
- "Rs 250 per extra score report" [~80%]: TOEFL extra reports cost about $25 (X, check). Error: likely wrong number (repeated in #128).
- Duolingo clip MAU numbers from different years (10M vs 74M) [~13-14%] (I). Error: mixed-year clips.
- "Over 50% of free-course sign-ups never finish" [~32%]: true but understated; MOOC completion is usually far lower (X, lead). Error: weak benchmark.

**F. Story bank**
- Incidents: Shark Tank judges' advice on the host's podcast [~0%] (authority hook); Byju's losses and edtech layoffs [~4%] (problem); best friend Mayur's 180-day streak [~9-11%] (personal discovery, humour); Luis travelling to another country to take TOEFL [~82%] (founder's own pain); Duolingo memes [~43%] (culture proof).
- Analogies: Duo's last notification is "like our mothers taunting us" [~41%] (exact, very Indian); variable reward = Google Pay scratch cards [~53%] and casino sounds [~57%] (exact); IKEA effect = not deleting a 5,000-friend Facebook account [~59%] (exact); streak = Snapchat streak [~62%]; leagues = game rankings [~65%].
- Worked examples: Rs 3,000 product with Rs 2,000 CAC (66%) [~6%]; 9 pm yesterday, 9 pm today notification [~38%].
- Twists and knots: how does a free app beat Candy Crush on retention? opens [~20%], closes with the 4-step hook loop [~71%]; "big heart" from the podcast opens [~2%], closes at DET [~76%] (full-circle ending).
- Emotion and humour: "the most insincere guy I have ever met" [~10%]; "beg for your life in Spanish" meme [~44%].

**G. Language bank**
- "recently I did a podcast with the sharks" [~0%]
- "the slow poison for these edtech companies" [~6%]
- "the most insincere guy I have ever met" [~10%]
- "I found a gold mine of product design" [~12%]
- "please take notes from this episode" [~21%]
- "the magic of addictive learning comes in" [~47%]
- "the result was even crazier" [~52%]
- "the beauty of psychology is that" [~63%]
- "the hook of the hook model gets complete" [~71%]
- "the big heart factor comes into play" [~76%]

**H. What a copycat would miss**
- Every abstract psychology idea is paired with an app the Indian viewer already uses (GPay, Snapchat, Facebook, Finshots, a mother's taunts), so the framework feels like self-recognition, not theory (I).

**I. Loophole and fix**
- The psychology history is blended and the comparison stats are undefined, and a weak block (IELTS centres) is reused in a later video without a re-check. Rule: name the exact study (author, year, title) for every experiment told as a story; every benchmark comparison states the metric definition and the date of the chart.

---

## Batch summary (videos 121 to 140)

Counts below come from the 496 source-ledger rows in this file (counted by script, E). The "source type" is the type of the source behind the claim (its real home), so a number said with no source still gets the type of the body that would publish it.

### 1. Source-type table

| source type (grouped) | rows | note |
|---|---|---|
| company filing / statement / history | 71 | annual reports, investor decks, press releases, brand histories |
| govt statistic or document | 65 | MoSPI, ECI, census, NCRB, ministries, state surveys |
| own calculation / own framing / own back catalogue | 42 | per-order, per-family, conversion maths; Godfather, SAP, India 1/2/3 |
| news clip (outlet not named) | 35 | every one of the 35 has attribution NONE |
| news outlet / wire | 34 | only 5 outlets named in 20 videos (ET, Moneycontrol Pro, Indian Express, BusinessLine, CNN) |
| none (no real source exists or can be traced) | 30 | sponsor claims, loose sayings, unsourced counts like "970 cases" |
| founder/official statement (incl. party documents, manifestos) | 28 | Black Paper, manifestos, minister clips |
| consultancy / broker / VC report | 19 | Blume, JM Financial, PhillipCapital, rating agencies |
| industry body / industry data | 19 | WGC-type data, SIAM/Vahan, app-download trackers |
| regulator | 17 | IBBI, PNGRB, FAA/KNKT, MNRE, Suez Canal Authority |
| multilateral | 15 | IMF, World Bank, IEA |
| central bank | 13 | RBI, Bank of Finland (BOFIT), CBR |
| personal experience | 12 | friends, family, mom, Pune queues, Abu Dhabi |
| budget/scheme document | 11 | Budget speeches, Finance Commission, scheme rules |
| history / explainer (no named source) | 11 | general history retold |
| interview/podcast/talk | 10 | own podcast, founder interviews, TED |
| documentary | 10 | newsreels and archive documentaries |
| court/judgment | 8 | named as institutions; no judgment is ever quoted |
| law/statute | 7 | IBC, RERA, Companies Act |
| rich list / market data | 6 | Bloomberg or Forbes wealth, stock prices |
| survey/poll | 5 | HP, WEF, an industry field survey, 2 informal polls |
| academic paper | 5 | only as real homes; no paper named on air except a book |
| quote | 5 | "a great man said", "they say" |
| book | 4 | "Hooked" (named), biographies (not named) |
| think tank / NGO | 4 | ADR, KSE |
| social media post | 2 | one founder LinkedIn post |
| field visit / field check | 2 | app price check, "ground sources" (both #125) |
| investigative / short-seller report | 2 | Hindenburg |
| parliament answer | 1 | Lok Sabha records (never cited on air) |
| audit (CAG) | 1 | Delhi state finances (#139) |

**Attribution level (E)**
| attribution | rows | share |
|---|---|---|
| NONE | 379 | 76% |
| NAMED (external source) | 61 | 12% |
| NAMED (self: own episode, own claim) | 17 | 3% |
| VAGUE ("reports", "market research says", "ground sources") | 30 | 6% |
| n/a (own toy examples) | 9 | 2% |

- Real-home tier: 291 rows tier 1, 123 tier 2, 65 tier 3 (E). In 223 rows a primary source exists that the channel did not name ("on air: none") (E).
- **Named external sources per video (E):** 129: 14, 125: 7, 130: 7, 127: 6, 139: 5, 135: 4, 128: 3, 132: 3, 140: 3, 121: 2, 134: 2, 137: 2, 122: 1, 133: 1, 138: 1, and **zero** in 123, 124, 126, 131, 136.
- Reading (I): naming is defensive. The channel names sources when the topic is politically contested (#127, #129, #135, #139) or when it shows a dense table (#125, #130). Narrative business and geopolitics episodes (BJP history, Boeing, IMEC, solar, Jio-Disney) name no data source at all.

### 1b. Research-effort claims and documents shown (E)
- #127: "2 weeks to read every single line", "hundreds of pages of research", one broker report found that way; manifesto PDF in the description; offers the Congress manifesto later "due to limitation of time".
- #128: "going through these hundreds of pages of research"; shares the channel's own angel-investing research.
- #129: the 54-page Black Paper read and linked as "study material"; admits one failed cross-check.
- #135: "dug deeper into the papers" from the SBI; a list of companies in the description.
- #139: "a document with all of the promises" in the description.
- #131: "a long list of entities" in the description; asks viewers to name cell makers it could not find.
- #125: "one of the most valuable reports"; "countless research papers" promised for the next war; "ground sources".
- #132, #136, #137: "we started digging even further", "when we looked deeper", "we studied multiple possibilities".
- No video in this batch shows a court judgment's text, a filing page, or a page count for anything other than the Black Paper (54 pages) (E).

### 2. Top named sources (named 2+ times, or very important once)

| source | videos | used for | real home |
|---|---|---|---|
| Think School's own back catalogue | 123, 125, 127, 128, 129, 130, 132, 133, 134, 137, 138, 139, 140 | premises, branded frames (SAP, Godfather, India 1/2/3), thesis tracking (2022 predictions) | the channel's earlier videos |
| Blume Ventures, Indus Valley Annual Report | 125, 128, 138 (its tax-base chart reused in 129) | India 1/2/3, consumption shares, income-tax base, 3 macro hurdles | indusvalleyannualreport.com |
| Broker reports: JM Financial (125), PhillipCapital (127) | 125, 127 | Blinkit per-order unit economics; manifesto-to-sector method and stock names | broker research notes (institutional portals) |
| Party and official documents: BJP manifesto, Congress Black Paper, AAP manifestos | 127, 129, 139 | promise lists, claims to check | bjp.org, inc.in, aamaadmiparty.org |
| Kyiv School of Economics (KSE Institute) | 130 (twice) | shadow tankers, Russian oil revenue | kse.ua Russian oil tracker |
| Bank of Finland Institute (BOFIT) | 130 | war-related industrial output | bofit.fi |
| IMF | 130 (138 via clip) | Russia growth forecast; per-capita rank (not named) | imf.org WEO database |
| World Gold Council | 122 | Chinese consumer gold demand | gold.org Gold Demand Trends |
| RBI research (2022) and 15th Finance Commission | 132 | state-finance risk warning; grants, shares, criteria | rbi.org.in Bulletin Jun 2022; fincomindia.nic.in |
| CAG | 139 | Delhi fiscal deficit turnaround | cag.gov.in State Finances Audit Report |
| ADR and SBI/ECI disclosure files | 135 | bonds sold, party-wise encashment | adrindia.org; eci.gov.in |
| Named news outlets: Economic Times, Moneycontrol Pro, Indian Express, Hindu BusinessLine, CNN | 125, 129, 130, 135 | dark-store costs and orders; ED/CBI pattern; shadow fleet map; Qwik-Reliance link | outlet archives |
| Hindenburg Research report | 137 | allegations restated (only the weakest two explained) | hindenburgresearch.com |
| Founder and creator voices: Shantanu Deshpande (LinkedIn), Mohak Mangal (YouTube), Shark Tank judges (own podcast), Sanjeev Sanyal | 125, 129, 140, 133 | fresh proof, depth pointer, opening insight, policy champion | social posts and videos |
| Books and talks: Nir Eyal "Hooked", Tony Fadell TED | 140, 121 | framework spine; lesson | the book; ted.com |
| Supreme Court (as an institution) | 132, 134, 135, 137 | news peg or verdict, never quoted | main.sci.gov.in judgments |
| "World Health Organization report" | 139 | Delhi beds per 1,000 (likely misattributed) | Delhi Economic Survey (lead) |
| Sponsor-read surveys: HP, World Economic Forum | 129, 135 | AI-job stats in sponsor lead-ins | HP Work Relationship Index; WEF Future of Jobs 2020 |

### 3. Research-move table

| research move | videos | count |
|---|---|---|
| News peg plus TV/archive clip montage (outlets unnamed) | all 20 | 20 |
| Own back catalogue as premise (frames, earlier episodes, thesis tracking) | 123, 125, 126, 127, 128, 129, 130, 132, 133, 134, 137, 138, 139, 140 | 14 |
| Concept tutorial with an invented toy entity, often Think-branded (Think Tech, Think Media, Think Fisher, Sunrise Apartments, Ravi, loom mill, rail PSU, solar maker, North Korea India) | 125, 127, 130, 132, 133, 135, 136, 137, 138 | 9 |
| Government / multilateral dataset pulls (ECI, census, World Bank, IMF, RBI, FC, NCRB, USGS, IEA, WGC) | 122, 123, 129, 130, 131, 132, 133, 138, 139 | 9 |
| Personal network or own experience as evidence (mom, friends, family, podcast guests, Pune, Abu Dhabi) | 124, 125, 128, 130, 134, 136, 137, 140 | 8 |
| Back-of-envelope maths (unit economics, payback, demand from targets, EMI, oil revenue, EPS) | 124, 125, 127, 128, 130, 131, 133, 134 | 8 |
| Timeline built from news archives and company histories | 121, 122, 123, 124, 133, 134, 136, 137 | 8 |
| One anchor secondary report re-explained (Blume, JM Financial, PhillipCapital, Hooked, BOFIT/KSE) | 125, 127, 128, 130, 138, 140 | 6 |
| Company filings or investor decks (10-K, RoC, shareholder letters, credit decks) | 124, 125, 133, 135, 136, 137 | 6 |
| Peer or cross-country comparison table | 124, 125, 132, 136, 138, 139 | 6 |
| Relatability conversion (big number to Reliance profit, India's fleet, household budget, burgers) | 122, 124, 128, 132, 134, 138 | 6 |
| Counterpoint or "current challenges" section | 129, 130, 132, 133, 135, 139 | 6 |
| Read a primary document end to end (manifesto, Black Paper, disclosure files, short-seller report) | 127, 129, 135, 137, 139 | 5 |
| Crowdsourcing or homework for viewers (name cell makers, airports homework, send data, send decks) | 127, 128, 131, 134, 139 | 5 |
| Value-chain or market map (policy to materials to companies; wallet decomposition) | 127, 128, 131, 134 | 4 |
| Investigative journalism cited (Indian Express, CNN, BusinessLine, KNKT report) | 124, 129, 130, 135 | 4 |
| Admitted research gap on air | 129, 131, 137 | 3 |
| Explicit correlation-vs-causation hedge | 129, 135, 136 | 3 |
| Book or talk framework as the spine or lesson | 121, 140 | 2 |
| Promise-vs-delivery scorecard / claim-check-verdict | 129, 139 | 2 |
| Informal survey or poll | 125, 129 | 2 |
| Live price check on apps | 125 | 1 |

### 4. Error-pattern table

| error type | videos | count |
|---|---|---|
| Hook or payoff number unsourced on air | 121, 122, 123, 124, 126, 128, 131, 133, 134, 136, 137, 138, 140 | 13 |
| Mixed definitions, metrics or spliced series (retail vs resale, ILO vs CMIE, World Bank model case vs IBBI actuals, views vs subscribers, EBITDA called profit) | 121, 122, 123, 125, 129, 130, 132, 133, 136, 137, 139, 140 | 12 |
| Internal inconsistency inside one video (two values for one thing, "five steps" with four) | 122, 124, 127, 128, 131, 133, 134, 136, 139, 140 | 10 |
| Unit, lakh/crore or arithmetic slip | 122, 124, 125, 126, 127, 133, 135, 137, 139 | 9 |
| Wrong date, wrong cause or conflated events (1945 vs 1974 petrodollar, 1979 shock cause, two iPhone-glass accounts, Skinner 1948) | 122, 123, 124, 126, 131, 133, 136, 140 | 8 |
| Mixed or missing time period, outdated number (quarter vs year, 2030 demand vs 2023 capacity, May 2023 Manipur toll) | 121, 122, 124, 127, 129, 131, 134, 139 | 8 |
| One-sided omission (Babri and 2002 in a BJP history, FC demographic weight, Hindenburg's core claims, Thoothukudi firing, Delhi excise case) | 121, 123, 126, 132, 133, 137, 139 | 7 |
| Cherry-picked window or sample (2007 start, 3 SKUs, undated stock moves) | 121, 122, 123, 125, 131, 132 | 6 |
| Concept error (currency fall as domestic inflation, Dutch disease stretched, GHG science, valuation double count, correlation vs causation) | 125, 130, 134, 135, 136, 138 | 6 |
| Court, law or regulation misstated ("RTI Act", "SC clean chit", permit exemption, NBC authority) | 127, 132, 134, 135, 137 | 5 |
| Archive clip from the wrong year or context | 123, 124, 136, 138, 140 | 5 |
| Projection or plan stated as fact | 126, 134, 137, 138 | 4 |
| Title promise not delivered or contradicted by the body | 124, 132, 134, 138 | 4 |
| Vague or wrong attribution of a quote or source ("a great man said", "WHO report") | 121, 126, 137, 139 | 4 |
| Wrong denominator or share base (63% cement, BJP 47.5%) | 121, 127, 135 | 3 |
| Company self-claim told as fact | 128, 137, 140 | 3 |
| Opinion, motive or counterfactual stated as fact | 123, 130, 138 | 3 |
| Unverifiable informal survey | 125, 129 | 2 |

### 5a. Best 10 analogies
1. Housing society with garden, maintenance and security committees and a water leak that nobody fixes -> the pre-IBC bankruptcy system; each IBC step mapped back to it (#133).
2. India 3 watches YouTube free, India 2 has Prime for the music, India 1 pays Netflix on autopay -> India 1/2/3 spending (#125).
3. Think Media + WTF Media merger where Nikhil Kamath's cash gives him control through two stakes -> how Reliance gets 63.16% with a 16% direct stake (#136).
4. Duolingo's last notification "like our mothers taunting us" -> persona triggers (#140).
5. Indonesia paid in Pakistani rupees -> why the world needed a trusted reserve currency; paid off later when the US prints money (#122).
6. If India were North Korea, the state would ban rice and sugarcane over the Cauvery dispute and force millets -> state-run vs market-run economy (#130).
7. Committed expenditure as Rs 40,000 of rent, groceries and utilities out of a Rs 1 lakh salary -> state finance ratios (#132).
8. India Shining "like selling an air conditioner to a villager" with no electricity -> marketing that ignores the customer (#123).
9. "You are a solar panel maker" who wants the party that will cut import duty, but secretly -> why donors want anonymity and why cash flows (#135).
10. Ravi sells on 60-day credit but buys raw material in cash -> the MSME working-capital gap (#138).
- Close runners-up: heavy box suitcases vs trolley bags (#121); Google Pay scratch cards as variable reward (#140); Mumbai flat falling from Rs 1 cr to Rs 70 lakh (#122); "this graph is an illusion" GDP rank vs per-capita rank (#138).

### 5b. Best 10 real incidents
1. Future Gaming buys Rs 100 cr of bonds 5 days after an ED probe (#135, proof with a hedge).
2. The day Bombay Shaving Co sold more on Blinkit than on Amazon (#125, fresh founder proof).
3. Vajpayee's government falls by one vote in 1999 (#123, drama).
4. Ever Given blocks the Suez Canal for 6 days (#126, fragility proof).
5. Adani prepays $2.15B and refunds a fully subscribed FPO (#137, turning point).
6. Hotstar loses 23.8M subscribers after IPL goes free on JioCinema (#136, consequence).
7. Luis von Ahn has to leave Guatemala to sit the TOEFL (#140, founder pain behind the product).
8. Union Carbide's CEO gets bail within hours and leaves India (#123, anger).
9. Louis Vuitton's lock challenge that Houdini never took (#121, proof of quality).
10. Saudi Arabia strikes oil after 3 years and 10 dry wells (#122, archive scene).
- Use with care: the Jobs-to-Cook "change the screen" scene (#124) is a dramatised blend of two accounts.

### 5c. Best 15 phrases (all under 10 words)
1. "if this is very very clear to you" (#122, #124, #127 and most others)
2. "this breaks the question" (#121, #129, #131, #132)
3. "bro what are you saying" (#124, #125, #126)
4. "cherry on the cake" (#123, #125, #126, #136, #137)
5. "I repeat" plus the number (#122, #124, #126, #134, #138)
6. "let's start from the very basics" (#122, #126, #133)
7. "all you need to understand is a simple story" (#132, #133)
8. "this is fantastic right ... well not really" (#138)
9. "Yes you heard that right" (#129, #137)
10. "the moral of the story is" (#131, #138)
11. "now I don't know if you noticed this" (#134, #136)
12. "for now it is information overload" (#121, #126)
13. "the government is the Godfather of the market" (#131, #134)
14. "please rewind and listen to the example again" (#125)
15. "in order to make YouTube baba happy" (closing line in all 20)

### 6a. Five rules for the research skill (with evidence)
1. **One trend, one series.** Never splice two sources or definitions into one before/after line; name the metric (subscribers vs views, EBITDA vs profit, model case vs actuals). Evidence: #129 (ILO + CMIE), #133 (World Bank Doing Business + IBBI), #136 (views vs subscribers), #137 (EBITDA called profit), #125 (category share as total).
2. **Same period on both sides, date on every number.** Conversions and comparisons use matching periods; every number carries its year and window; fast-moving counts (tolls, coverage, casualties) are re-checked on the day. Evidence: #124 (quarter vs year), #127 (2030 demand vs 2023 capacity), #122 (central bank tonnages), #129 (Manipur May 2023 toll), #139 (colony water coverage).
3. **Hand-check every total and unit before air.** Redo the arithmetic, read lakh, crore and million twice, and check units (troy ounce, km vs miles, MGD vs litres). Evidence: #125 (6.84 vs 6.48), #127 (5.8M vs 50M cases), #133 (EMI off by 10x), #137 (Rs 4,895 cr called $5.5B), #122, #124, #135, #139.
4. **Controversies: accuser's top claims plus official status from primary text.** List the strongest allegations in the accuser's words, give each claim's status from the court or regulator's own document, and never paraphrase a ruling more strongly than its text. Evidence: #137 ("clean chit", core Hindenburg claims skipped), #135 ("RTI Act"), #132 (FC demographic weight left out), #123 and #139 (major omissions).
5. **Label self-claims, projections and reused blocks.** Company deck numbers are "company-reported", plans carry their status (MoU, funded, operating), and any block reused from an old episode is re-verified. Start any sector map from the official registry before saying "we couldn't find". Evidence: #126 (IMEC savings), #128 (University Living), #137 (Adani decks), #140 (DET claims), #125/#128 (wrong India 1 income reused), #128/#140 (IELTS centres reused), #131 (MNRE ALMM list), #137 (AEL segment results).

### 6b. Five rules for the script skill (with evidence)
1. **Teach the concept with a toy that has the same twist as the real case, then map it back step by step.** Evidence: #136 (toy investor gains control like Reliance), #133 (housing society mapped to each IBC step), #137 (one toy company carries pledging, margin call and the vicious cycle), #132, #138.
2. **Plant early, pay off late.** A story or concept planted in the first third must return as proof later. Evidence: #122 (Pakistan rupee callback), #130 (state-run concept returns in the risk section), #140 ("big heart" opening returns at the end), #124 (747 bet mirrored by the MAX shortcut).
3. **Pair every abstract idea with something the Indian viewer already uses or feels.** Evidence: #140 (mother's taunts, GPay, Snapchat, Facebook), #125 (YouTube, Prime, Netflix), #121 (trolley bags), #132 (salary, rent, EMI), #136 (family TV channels).
4. **Use a countable spine and a named frame, and turn on your own thesis once.** Count reasons or superpowers aloud, reuse branded frames, and give credit and criticism inside the same section; flip late with "well not really". Evidence: #123 (SAP applied twice), #131 and #134 (Godfather), #136 (3 snatches), #139 (100% credit then "still the most unsafe city"), #130 and #138 ("not really").
5. **Voice the viewer's objection, answer with data, keep hedges visible.** Use the "bro, what are you saying" objection, then the number; say "we couldn't find" and "these could be isolated events" where true. Evidence: #124, #125, #126, #132, #129 (failed check admitted), #135 and #136 (correlation hedges).

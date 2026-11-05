# Think School forensics: videos 181 to 200 (Layer 1 reader)

Reader: Layer 1 agent, 4 Nov 2026. Brief: `docs/skill_build_log/01_forensics_brief.md`. Plan: `docs/skill_build_log/00_request_and_plan_2026-11-04.md`.
Inputs: the 20 transcripts (`ts_split/181.txt` to `200.txt`, read in full, every word) and the earlier structure notes `channels/thinkschool/analysis_notes/batch_181-200.md` (used only to avoid repeating structure analysis).

## How to read this file

- **Positions** are `[~N%]`: the place in the transcript (line position), because Think School captions have no timestamps.
- **Views, likes, comments:** not available. There is no Think School data file with views in the repo (checked `channels/thinkschool/`). Cards say "views n/a".
- **Dates** are inferred from clues inside each video (tag I). The batch runs from about Jan 2023 (#200) to about mid 2023 (#181).
- **Tags:** E = evidence (a line, a count, my own arithmetic on the transcript numbers). I = inference (my reading). "(recall)" = a fact from my background knowledge, not web-checked in this layer: Layer 2 must verify it. "(lead)" = my best guess for where the source lives.
- **Tier codes:** 1 = primary (the body that made the number); 1s = primary but self-reported and unaudited (founder, company marketing, sponsor); 2 = reliable secondary; 3 = weak or unnamed; own = the channel's own maths or own check.
- **Source types** use the brief's list. Two extensions were needed and are marked as such: `own earlier video` (a callback to a past Think School episode used as the source) and `law/act` (a statute named as the source).
- **Caption errors:** auto-captions mishear numbers and names ("credit sues" = Credit Suisse, "Gophers" = Go First, "Swiss Canal" = Suez Canal, "Google FM/Coco FM" = Kuku FM, "web of systemd" = Vaibhav Sisinty). Where a number looks misheard I say "possible caption error". Numbers marked [?] are uncertain.
- No em dashes or en dashes are used in this file.

---

### 181. Building a MILLION DOLLAR Global Brand from Madhya Pradesh: How? (HAsBtOjGOYQ, ~mid 2023 (I), 20:18, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~0% | India makes 30% of world tea, drinks ~80% of it | founder's own voice in cold open | founder/official statement | NAMED (Anubhav Dubey) | Tea Board of India production stats (teaboard.gov.in); FAOSTAT / International Tea Committee bulletin (lead) | 1s |
| ~1% | CSB sells 4.5 lakh kulhad chai a day, "nobody sells more" | founder voice | founder/official statement | NAMED | company claim only; no public dataset | 1s |
| ~5% | 3 lakh cups a day, 485 stores, ~Rs 150 cr revenue (2022), zero outside money | exclusive founder interview | interview/podcast | NAMED | MCA21 filings of the operating company (via MCA master data / Tofler) (lead) | 1s |
| ~10% | cost per cup: milk 3.55, leaves 0.78, spices 0.4, kulhad 1.4, sugar 0.34, power 0.75 = 7.22; price 15; gross margin 51.8% | interview ("In 2023, this is what...") | interview/podcast | NAMED (implied founder) | company costing sheet, not public | 1s |
| ~12% | milk cost up 34% in 5 to 7 years | none | none | NONE | Dept of Consumer Affairs price monitoring (consumeraffairs.nic.in) (lead) | 3 |
| ~17% | tea drinking falls 20% in summer | none | none | NONE | none known | 3 |
| ~23% | 4-box "cost vs profit" menu grid used by every restaurant | none ("no matter which restaurant") | academic paper (implied) | NONE | Kasavana and Smith 1982 menu engineering (popularity x contribution margin) (lead) | 3 |
| ~33-43% | three combos with prices and margins (chai+pakoda, pasta+iced tea, coffee+fries+sandwich) | menu + interview | interview/podcast | VAGUE | CSB menu (store, Zomato listing) for prices; margins from founder | 1s |
| ~44% | stores: 3 (2016), 27 (2018), 65 (2019), 88 (2020), ~200 (2021), 400 (2022) | none | interview/podcast (implied) | VAGUE | company press releases, news archive (lead) | 1s |
| ~49-53% | franchise cost Rs 16 lakh (6 fee + 10 setup); 9-12% margin on supplies | interview (implied) | interview/podcast | VAGUE | CSB franchise brochure / website (lead) | 1s |
| ~55-63% | one-store P&L: sales 5.75 lakh/month, 4% royalty Rs 23,000, net Rs 1.125 lakh (19.5%), break-even 14.2 months | interview (implied) | interview/podcast | VAGUE | franchise disclosure, not public | 1s |
| ~65% | Jan 2023: 209 stores profitable, 276 new, 19 shut in 5 years | interview (implied) | interview/podcast | VAGUE | company | 1s |
| ~79% | Mira Road East rent Rs 35,000 (2019); store next door Rs 70,000 a year later | "while I was interviewing Anubhav" | interview/podcast | NAMED | anecdote; rent listings on 99acres / MagicBricks (lead) | 1s |
| ~83-85% | no store shut in COVID, nobody fired; franchises sold in UK, Canada, Dubai | interview (implied) | interview/podcast | VAGUE | company; news on overseas outlets (lead) | 1s |

**B. Unsourced load-bearing numbers**
- Hook: "30% of world supply" and "80% consumed at home" (founder voice, no data).
- "Summer consumption down 20%" (sets up the problem).
- The payoff assumption: "average gross margin of Rs 50 per customer" at 300 footfall [~45%]. This "if" carries the "2.5x more profit" result.
- Store expenses "1 to 1.5 lakh" in the chai-only maths, then "2 lakh" in the combo maths.

**C. Research moves**
- Exclusive founder interview (anchor document: the interview itself). The only founder-access video in the batch.
- Bottom-up unit economics: one cup, then one combo, then one store, then the network.
- Menu price collection and combo arithmetic said aloud.
- Generic framework lookup: menu engineering grid; four franchise models (FOFO, COCO, FOCO, COFO).
- Risk list built from interview answers (labour, weak stores, rent, shutdowns).
- No filing check, no competitor numbers (Chaayos, Chai Point named nowhere).

**D. Research path reconstruction**
1. Pitch the founder for an interview (access, not search).
2. Prepare cost questions per ingredient; record answers.
3. Pull menu prices (in store or Zomato/Swiggy listing).
4. Compute gross margin per item and per combo in a sheet.
5. Ask for store count by year and the January 2023 status split.
6. Read the franchise brochure (fee, setup, royalty, supply).
7. Rebuild a one-store monthly P&L and break-even.
8. Search "menu engineering matrix" and "types of franchise models" for frameworks.
9. Ask for risks and stories (rent, COVID).
10. Write three lessons from the three mechanisms.

**E. Suspect claims**
1. (TOP) "Combined revenue around Rs 150 cr" does not fit the video's own numbers. 485 stores x Rs 5.75 lakh x 12 = about Rs 335 cr of system sales (E, own calc). The brand's own take (4% royalty + Rs 15-20k supply margin + franchise fees) is closer to Rs 35 cr a year (E, own calc). Error: mixed definitions (system sales vs company revenue). Check: MCA21 annual filings for the company behind the brand; query "Chai Sutta Bar Pvt Ltd revenue FY22".
2. (TOP) Cups per day: founder says 4.5 lakh [~1%], narrator says 3 lakh [~5%]. "Nobody sells more than us" is unverifiable. Error: internal inconsistency. Check: company press interviews 2022-23.
3. (TOP) "India produces 30% of the world's tea": India is nearer one fifth; China is far larger (recall). Error: stretched number in the hook. Check: FAOSTAT tea production; Tea Board of India annual production.
4. Break-even "14.2 months" is just Rs 16 lakh / Rs 1.125 lakh (E). It assumes full profit from month one, no ramp-up. Error: stretched.
5. Combo 3: 220 - 194 = 26, not 25 (E). Minor arithmetic.
6. Menu grid: the classic matrix is popularity vs contribution margin, not "cost vs profit". Error: misattributed framework. Check: Kasavana and Smith (1982).
7. "3x less footfall, 2.5x more profit": built on the Rs 50 assumption and a raised expense line. Error: assumption presented as result.

**F. Story bank**
- Real incidents: founder's cold-open boast (hook, ~0%); Mira Road East rent doubling beside a CSB store (proof of footfall power, ~79%); COVID: no store shut, no one fired (emotion, ~83%); overseas franchises UK, Canada, Dubai (payoff, ~85%).
- Analogies: a small tailor has no rent or staff, a chai store does [~13%] -> why chai alone cannot fund a store (exact). Chai's three traits: habit, drunk in groups, always with a snack [~16-21%] -> footfall plus upsell logic (exact).
- Worked examples: 1,000 cups x Rs 8 = Rs 2.4 lakh a month, minus 1.5 lakh = Rs 90,000 (the problem) [~13%]; 300 customers x Rs 50 = Rs 4.5 lakh, minus 2 lakh = Rs 2.5 lakh (the fix) [~45%]; combo maths "8 + 31 = 39" [~30%]; one-store P&L [~58-62%].
- Twists and knots: "how can a Rs 10-15 product make millions?" opens ~3%, closes ~65%; "this is just one store, how did a bootstrapped firm scale?" opens ~44%, closes ~63%; "can it scale infinitely?" opens ~66%, closes ~86%.
- Emotion: founder sacrificing margins in COVID [~83%].

**G. Language bank**
- "as luck would have it" [~4%]
- "specifically for the Think School community" [~7%]
- "how on earth can you build" [~8%]
- "let me break this down in simple terms" [~25%]
- "So, do you see?" [~31%]
- "Now, the question over here is" [~44%]
- "If this is very very clear to you" [~53%]
- "nothing can scale infinitely without risk" [~66%]
- "make YouTube a little happy" [~98%]

**H. What a copycat would miss**
The problem is proved with real maths first (chai alone loses money), so the combo idea lands as a reveal. Every step is said aloud, so the viewer can redo it.

**I. Loophole and fix**
Every number comes from one self-interested founder, and the channel never reconciles cups, stores and revenue. Rule: for founder-access stories, reconcile founder numbers with MCA filings and a top-down check (stores x average sales) before airing, and say "the company says".

---

### 182. The New GAME Changer technology for India: REVEALED! (fLXsf4SWdsI, ~2023 (I), 19:02, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | MSMEs ~29-30% of GDP | news clip | news outlet | VAGUE | Ministry of MSME Annual Report (msme.gov.in); MoSPI MSME GVA share | 2 |
| ~3% | Kingfisher got thousands of crores, banks wrote off | none | none | NONE | SBI consortium filings; news archive | 3 |
| ~3% | some Adani firms had 2x liabilities vs assets yet got loans | "in the adani yesterday we saw" | news outlet (implied, post-Hindenburg) | VAGUE | Hindenburg report 24 Jan 2023; company annual reports (lead) | 3 |
| ~5% | over 80% of MSMEs get no formal finance | "a study commissioned by the international Finance Corporation" | multilateral | NAMED | IFC "Financing India's MSMEs" (Nov 2018, with Intellecap), ifc.org (lead) | 1 |
| ~9% | MSMEs 30% of GDP (10 yrs), >40% of exports (3 yrs), 100M+ jobs | none | none | NONE | Ministry of MSME Annual Report 2022-23; PIB Parliament answers | 3 |
| ~11% | Nandan Nilekani launched OCEN at Global Fintech Fest 2020 | narration | founder/official statement | VAGUE | iSPIRT OCEN launch notes (ocen.dev); GFF 2020 archive (lead) | 3 |
| ~15% | MSME credit gap "882 trillion rupees" [?]; 110M jobs | news clip | news outlet | VAGUE | possible caption error; compare IFC 2018 (Rs 20-25 lakh cr) | 3 |
| ~36% | MSMEs pay 15-30% interest | none | none | NONE | TransUnion CIBIL-SIDBI MSME Pulse (lead) | 3 |
| ~37% | credit gap $200B (2012) -> over $300B now | "a report by ifsc" (caption, likely IFC) | multilateral | NAMED (misheard) | IFC 2012 "MSME Finance in India" and IFC 2018 report | 1 |
| ~38% | only 16% of small firms get formal finance | none | none | NONE | IFC 2018 (lead) | 3 |
| ~39% | moneylenders charge 3-5% per week | none | none | NONE | NSO All India Debt and Investment Survey 2019 (lead) | 3 |
| ~40-51% | loan document list; 20 days to 6 months | none (process walk-through) | none | NONE | SIDBI / bank MSME loan checklists (lead) | 3 |
| ~50% | subsidy checks are "fast tracked because of bribing" | none | none | NONE | none; an allegation | 3 |
| ~56-58% | Rs 25,000 to process a Rs 5 lakh loan (5%); under 1% for Rs 100 cr | none | own calculation | NONE | iSPIRT OCEN material on cost to serve (lead) | own |
| ~68-72% | OCEN layers: identity (Aadhaar, DigiLocker), payment (UPI), data (DEPA) | none | none | NONE | NITI Aayog DEPA draft (Aug 2020); ocen.dev docs | 3 |
| ~83% | 7 lenders (ICICI, Kotak...), ~3,500 loans, Rs 13.8 cr, smallest Rs 160 | news clip | news outlet | VAGUE | OCEN pilot updates; Mint / ET coverage (lead) | 2 |
| ~84-85% | pilot Rs 15 cr, Rs 160 to 10 lakh, average ~Rs 40,000, "within minutes" | narration built on the clip | news outlet | VAGUE | as above | 2 |
| ~92-95% | study list: OCEN website, "a detailed conversation", Lendingkart blog | named on air | founder/official statement | NAMED | ocen.dev; lendingkart.com blog | 3 |

**B. Unsourced load-bearing numbers**
- "Rs 25,000 to process a Rs 5 lakh loan": the core of "why banks don't lend". No source.
- "30% of GDP, 40% of exports, 100M jobs": the stakes. No source, no year.
- "Moneylenders 3-5% per week".
- The $300B gap is "named" to a misheard report with no year.

**C. Research moves**
- News-clip montage (TV and an iSPIRT-style explainer clip).
- Read the IFC MSME finance report (two editions implied: 2012, 2018).
- Bank loan process walk-through (document checklist), likely from bank or SIDBI pages.
- Read OCEN site / iSPIRT docs for the three layers.
- Pilot numbers taken from a clip, then an average derived: Rs 13.8 cr / 3,500 = ~Rs 39,400 (E, own calc), said as "about 40,000".
- Persona run twice (Ravi before, Ravi in 2025).

**D. Research path reconstruction**
1. News peg: "OCEN goes live 2023" (news search).
2. Search "MSME credit gap India IFC report" (ifc.org PDF).
3. Search MSME share of GDP, exports, jobs (Ministry of MSME annual report, PIB).
4. Search "documents required MSME loan" (bank and SIDBI pages).
5. Read ocen.dev and iSPIRT explainers for the stack.
6. Read DEPA / account aggregator explainers (NITI Aayog, Sahamati).
7. Search "OCEN pilot loans disbursed" (news).
8. Pick a reading list: OCEN site, a long conversation, a Lendingkart blog.
9. Build persona maths (Ravi Rs 1 lakh cycle) and the 2025 re-run.

**E. Suspect claims**
1. (TOP) Clip "MSME credit gap ~882 trillion rupees" [?]: impossible (larger than India's GDP many times over). Possible caption error or clip error. Error: wrong number. Check: IFC 2018 report; Parliamentary Standing Committee on Finance MSME report (2022) gives Rs 20-25 lakh crore (see #196).
2. (TOP) "Ravi in 2025" bank offers at 4%, 5% and 7% for unsecured MSME loans: below the 2023 repo rate (6.5%, recall) and banks' cost of funds. Error: illustration outside real ranges. Check: RBI repo rate history; MSME Pulse lending rates.
3. (TOP) "Fast tracked because of bribing": allegation with no source. Error: rumour as fact. Check: drop, or cite a named survey.
4. Turnaround "20 days to 6 months" [~51%] vs "15 days to 3 months" [~63%]. Error: internal inconsistency (E).
5. Moneylenders "3-5% per week" is 156-260% a year; "per month" is more common (recall). Error: possible wrong unit. Check: NSO AIDIS 2019 interest-rate tables.
6. "Launched at Global Fintech Fest 2020": OCEN was announced by iSPIRT in mid 2020 (recall). Check the launch date.
7. "Tirupur Textiles ... based out of Chennai": Tirupur is a different city. Minor.

**F. Story bank**
- Real incidents: Kingfisher write-offs vs a shop refused Rs 50,000 (hook contrast, ~3%); OCEN pilot's smallest loan Rs 160 (proof, ~83%); a teen subscriber's T-shirt brand worn on air (emotion, ~96%).
- Analogies: "a country of contradictions" frame [~2%]. No homely analogy.
- Worked examples: Ravi buys in cash, sells on 60-day credit: Rs 50,000 paper profit, Rs 1 lakh cash hole [~27-33%]; cost to serve 5% vs under 1% [~56-58%]; Ravi 2025 gets three offers through an app [~75-78%].
- Twists and knots: "why don't MSMEs get loans?" opens ~6%, closes ~66%; "how will OCEN fix it?" opens ~67%, closes ~85%.
- Emotion and humour: "destroy that like button" outro.

**G. Language bank**
- "we live in a country of contradictions" [~2%]
- "most people will say bro" [~6%]
- "the truth is far far beyond your perception" [~7%]
- "cherry on the cake" [~22%, ~89%]
- "I repeat they purchase in cash" [~26%]
- "do you see the problem" [~32%]
- "destroy that like button" [~99%]

**H. What a copycat would miss**
The same persona is run before and after the policy, so the viewer sees the reform as a change in one man's month, not a diagram.

**I. Loophole and fix**
Big numbers are hung on a misheard report with no year, and the 2025 offers are fantasy rates. Rule: every report is cited with title, year and page; every illustrative rate sits inside real market ranges (cite repo rate and current MSME rates).

---

### 183. The SECRET Superpower of India they HIDE from you! (fkgJFRHS26g, ~mid 2023 (I), 20:13, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~4% | India dependent on Middle East oil for 70 years | none | none | NONE | PPAC import data (ppac.gov.in) | 3 |
| ~5% | 1973: oil $20 -> $60 a barrel | "if you look at this graph" | none | VAGUE | EIA history; Energy Institute Statistical Review price series | 3 |
| ~7% | Biden remark -> MBS cut 2% -> inflation in India | news clips | news outlet | VAGUE | OPEC+ release 5 Oct 2022 (opec.org); MoSPI CPI | 2 |
| ~12% | ISA is an alliance of 100 countries | narration + Modi clip | founder/official statement | VAGUE | isolaralliance.org member list | 2 |
| ~13% | PM: India could become key energy supplier | "according to the Prime Minister himself" | founder/official statement | NAMED | PIB speech transcript (lead) | 1 |
| ~24% | 2021: 176,000 TWh energy used, 76% fossil (~135,000 TWh) | chart (implied) | think tank (data portal) | NONE | Our World in Data energy mix (Energy Institute data) | 2 |
| ~31% | only 34,000 TWh of renewable "capacity" | none | none | NONE | OWID | 3 |
| ~31-32% | solar LCOE -82% ($378 -> $68/MWh), wind -38% ($86 -> $53) "in the past three decades" | "if you look at this chart" | multilateral (IRENA via OWID) | NONE | IRENA Renewable Power Generation Costs 2019; OWID chart 2009-2019 | 2 |
| ~36% | wind needs 40-50 km/h | none | none | NONE | turbine cut-in specs (NREL, IEA) | 3 |
| ~39-41% | Torrid Zone countries; 300 sunny days | map | none | NONE | MNRE "300 sunny days" line (mnre.gov.in) | 3 |
| ~45% | GHI 4.8-8 kWh/m2 in tropics vs below 4.8 outside | "as you can see in this map" | multilateral (World Bank) | NONE | Global Solar Atlas, globalsolaratlas.info (World Bank / Solargis) | 1 |
| ~52% | solar LCOE India 6-8 cents vs Russia 26 cents | map | none | NONE | IRENA / Lazard LCOE (lead) | 3 |
| ~58% | One Sun One World One Grid in 3 phases | explainer | budget/scheme document | NONE | MNRE OSOWOG note; ISA site | 2 |
| ~62% | 50 STAR centres by 2030 | "according to this brochure" | budget/scheme document (ISA brochure) | NAMED | ISA STAR-C brochure, isolaralliance.org | 1 |
| ~64% | grid lets day-side power reach night-side (Chile to Australia) | "National investment promotion and facilitation agency" | founder/official statement (Invest India) | NAMED | investindia.gov.in article on OSOWOG | 2 |
| ~74% | India pledged $2B concessional solar finance by 2025 | none | none | NONE | MEA / PIB, ISA Founding Conference Mar 2018 (lead) | 3 |
| ~77% | EXIM: $187M to 9 countries by Feb 2019; 27 projects $1.46B approved | none | govt statistic (implied EXIM) | NONE | EXIM Bank line-of-credit data (eximbankindia.in) | 3 |
| ~85% | a rooftop firm ("euron" [?]) has lowest lifetime cost, robotic cleaners | "we found one company" | founder/official statement (company claims) | VAGUE | company site (name uncertain, possible caption error) | 1s |
| ~91% | no STAR centres found in India | "when I searched for Star centers" | personal experience (own desk check) | NAMED (self) | ISA site plus web search | own |
| ~92% | few solar entrepreneurs knew the scheme | "my market research with solar entrepreneurs" | field visit/vox pop | NAMED (self) | own interviews | own |
| ~93% | procurement page in description | named | budget/scheme document | NAMED | ISA tenders page (lead) | 1 |

**B. Unsourced load-bearing numbers**
- Hook: "$20 to $60 a barrel in 1973".
- "300 sunny days", "6-8 cents vs 26 cents", "2 to 4 times lower LCOE": the "India's edge" payoff.
- "$2 billion pledge".

**C. Research moves**
- Archival clip montage (1973 embargo, Modi at ISA, solar village).
- Data-portal charts (OWID energy mix; IRENA cost decline via OWID).
- World Bank Global Solar Atlas map for GHI; an LCOE map.
- Read the ISA STAR-C brochure and an Invest India explainer.
- EXIM credit-line figures (old, Feb 2019).
- Field and desk checks: searched for STAR centres; interviewed solar entrepreneurs. Rare primary research.

**D. Research path reconstruction**
1. Peg: India's energy dependence (search "1973 oil embargo India inflation").
2. OWID: world energy consumption and fossil share.
3. OWID/IRENA: "cost of solar fell" chart.
4. Search "Tropic of Cancer Capricorn solar potential" and Global Solar Atlas GHI map.
5. Search "LCOE by country solar map".
6. isolaralliance.org: OSOWOG, STAR-C brochure.
7. Invest India explainer on the global grid.
8. EXIM / MEA on lines of credit.
9. Search Indian rooftop solar companies.
10. Search for STAR centres in India (nothing found); call solar entrepreneurs.
11. Find procurement portal; write skepticism points.

**E. Suspect claims**
1. (TOP) Solar cost fall "in the past three decades": $378 -> $68 and $86 -> $53 match the IRENA 2010-2019 decade series shown on OWID (recall). Error: wrong time frame. Check: OWID "price of electricity from new power plants"; IRENA Renewable Power Generation Costs 2019.
2. (TOP) 1973 oil "$20 to $60": in money of the day the price went from about $3 to about $12 (recall). Error: wrong number or unlabelled real vs nominal. Check: EIA oil-shock history; Energy Institute Statistical Review crude prices (money of the day vs today's dollars).
3. (TOP) "Biden made a statement, MBS cut output, India saw inflation": the OPEC+ cut (5 Oct 2022) came before Biden's "consequences" remark (recall), and Indian CPI was easing in late 2022. Error: causal reversal + correlation as cause. Check: OPEC release 5 Oct 2022; Reuters on Biden's CNN interview (11 Oct 2022); MoSPI CPI.
4. Torrid Zone list includes Nepal, which lies north of the Tropic of Cancer. Error: geography.
5. Wind "minimum 40-50 km/h": mixes cut-in speed (roughly 11-14 km/h) with rated speed (recall). Error: mixed definitions.
6. "34,000 TWh of capacity": energy and capacity mixed. Error: wrong unit.
7. EXIM Feb 2019 figure used in a 2023 video. Error: outdated.
8. "Financing insured by the ISA itself to a large extent": stretched (ISA runs risk-mitigation initiatives, recall). Check ISA facility documents.
9. Company praise with no disclosure and no checkable data. Error: unverified company claim.

**F. Story bank**
- Real incidents: 1973 Arab embargo (hook, ~5%); Biden vs MBS spat (proof, ~7%); Gujarat's first all-solar village (clip, ~3%); host disagrees with the PM (credibility, ~14%); the search for STAR centres that finds nothing (twist, ~91%); entrepreneurs who never heard of the scheme (~92%).
- Analogies: booking solar like booking Urban Company [~85%] (exact); ISA countries as the "Middle East" of solar (PM's frame, leaky).
- Worked examples: Russia pays 4x India per kWh [~52%].
- Twists and knots: "if everyone has sun, what is India's edge?" opens ~38%, closes ~53%; "is it real?" closes in the skepticism block ~91-95%.
- Emotion: "we are slowed down by fights we are not in" [~10%].

**G. Language bank**
- "although I do not agree with this" [~14%]
- "in simple words" [~39%]
- "Now the question over here is" [~37%]
- "the points of skepticism that we found" [~91%]
- "keep an eye on the government" [~97%]
- "doesn't just remain as a marketing gimmick" [~98%]

**H. What a copycat would miss**
The presenter disagrees with the PM early and ends with a skepticism block built on his own checks. That turns a government-PR topic into a watchdog piece and buys trust for the hopeful middle.

**I. Loophole and fix**
Chart numbers are quoted without their year range, and 2019 data is shown as current. Rule: every chart number states its period and source year; anything older than 2 years is refreshed or labelled "as of".

---

### 184. What's wrong with Chinese Economy? (le_o1UklXUs, ~Apr-Jun 2023 (I), 18:05, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~2% | "$550 billion hole", four biggest banks | news clip | news outlet | VAGUE | bank filings; clip source unknown (lead) | 2 |
| ~3% | village banks in Henan and Anhui crashed | "Chinese media reported" | news outlet | VAGUE | Reuters / Caixin, mid 2022 (lead) | 2 |
| ~4% | five banks crashed | none | none | NONE | Reuters 2022 (lead) | 3 |
| ~5% | China grew 2.99% in 2022 | none | govt statistic (implied) | NONE | NBS China (stats.gov.cn) | 3 |
| ~9% | FDI 0 -> $110B (1970-2008); 800M out of poverty | none | none | NONE | UNCTAD FDI stats; World Bank poverty data | 3 |
| ~15% | FDI growth +29% -> -3.2% in 2009 | chart (implied) | none | NONE | MOFCOM / UNCTAD | 3 |
| ~18% | stimulus 4 trillion yuan (~$586B) | none | none | NONE | State Council, Nov 2008; Reuters | 3 |
| ~25% | deposit rates capped 2.3%, lending 5.31% | none | central bank (implied) | NONE | PBoC benchmark rates (Dec 2008) | 3 |
| ~31% | shadow banking $6T, 69% of economy | news clip | news outlet | VAGUE | Moody's China shadow banking monitor (lead) | 2 |
| ~44% | shadow credit ~25 trillion yuan by 2016 | "If you see this chart" | none | NONE | PBoC total social financing; Moody's (lead) | 3 |
| ~51% | claims on banks/NBFIs fell from 2016, gone by 2018 | chart | none | NONE | PBoC / IMF Article IV (lead) | 3 |
| ~66% | new flat sales +20% (2018); completed homes -26% floor space; presales +22% revenue | none | none | NONE | NBS; Reuters 2019 presale reports (lead) | 3 |
| ~68-71% | Evergrande built new projects instead of finishing; completed stock ~"16th" [?] of under-development | "our China Everrand episode"; graph | own earlier video | VAGUE | Evergrande annual reports (HKEX) | 2 |
| ~75% | home prices in 100 cities fell 6th month in a row, Dec 2022 | "According to the sales" [?] | industry body (implied) | VAGUE | China Index Academy 100-city survey (lead) | 2 |
| ~79% | Henan rural banks froze deposits; 400,000 affected | news clips | news outlet | VAGUE | Reuters / BBC, July 2022 | 2 |
| ~80% | ~4,000 small lenders hold a quarter of banking | none | none | NONE | PBoC Financial Stability Report; Bloomberg (lead) | 3 |
| ~81% | real estate ~30% of GDP | none | none | NONE | Rogoff and Yang (2020) "Peak China Housing", NBER w27697 | 3 |
| ~89% | SMEs give 60% of China's GDP | none | none | NONE | MIIT / State Council SME statistics (lead) | 3 |
| ~92% | India's "exposure" to China fell 28% to $15.32B in 2022-23 | none | govt statistic (implied) | NONE | Ministry of Commerce export data, tradestat.commerce.gov.in | 3 |

**B. Unsourced load-bearing numbers**
- Hook: "five banks crashed", "2.99% growth".
- "Lending rates capped at 5.31%" (the cause in the chain).
- "Real estate ~30% of GDP" (why the crisis is big).
- Payoff: "India's exposure decreased 28% to $15.32B".

**C. Research moves**
- News-clip montage; callback to own Evergrande episode (a year earlier).
- Charts on shadow credit and Evergrande's project gap.
- Restating Chinese finance as an Indian local government with crore targets.
- Personas and toy firms (builder in two phases, 100 flats, Mina).
- Domino structure: each "wave" causes the next.

**D. Research path reconstruction**
1. Peg: Henan bank protests and Evergrande (news search).
2. Background: China's rise to 2008 (World Bank, UNCTAD).
3. Search "China 2008 stimulus 4 trillion yuan".
4. Search "China local government borrowing limits" and "interest rate caps China".
5. Search "China shadow banking size" (Moody's, news).
6. Search "China deleveraging campaign 2016".
7. Search "China presales property crisis" (Reuters, Bloomberg).
8. Reuse own Evergrande research and charts.
9. Search "China home prices 100 cities December 2022".
10. Search "India exports to China 2022-23".
11. Write the lesson (opinion).

**E. Suspect claims**
1. (TOP) "India's exposure to China decreased 28% to $15.32 billion": that matches India's exports to China in FY23 (recall), while imports from China rose to a record (~$98B, recall). So dependence grew. Error: cherry-picked and mislabelled metric. Check: tradestat.commerce.gov.in country-wise trade, FY22 vs FY23.
2. (TOP) Henan bank failures blamed on mass defaults by homebuyers and firms: the Henan freeze was tied to fraud by the banks' controlling shareholder (recall). Error: wrong cause. Check: Reuters / Caixin reporting July 2022; regulator statements.
3. (TOP) "Banks had to cap lending rates at 5.31%": 5.31% was the PBoC benchmark one-year lending rate (Dec 2008); the lending-rate ceiling had been removed in 2004 and only a floor remained (recall). Error: mixed definitions. Check: PBoC rate history; IMF papers on China's rate liberalisation.
4. Formal loan at "5.8%" [~38%] vs "5.31%" earlier; shadow loans "18%" unsourced. Inconsistent.
5. Presale story with a 20% discount: a simplified invention, not how presales typically worked. Error: stretched.
6. "800 million lifted out of poverty" placed before 2008: the World Bank figure runs to about 2020. Error: time-frame mix.
7. Lesson "the government must never interfere with the free market": opinion presented as the lesson; China's own rise was state-led. Error: ideology as conclusion.
8. The real mechanism for local borrowing (1994 Budget Law ban, then LGFVs) is never named. Gap.

**F. Story bank**
- Real incidents: Henan depositor protests (hook ~0%, proof ~79%); Evergrande, high-rises blown up (proof ~52%); 2008 stimulus (~18%); 2016 deleveraging speech clips (~47%).
- Analogies: a T-shirt firm with unsold stock stops ordering from its Chinese vendor [~14%] -> export demand collapse (exact); "the free market is like nature", killing all mosquitoes [~94%] (leaky); an Indian local government with crore targets [~20-24%] (good localisation).
- Worked examples: local govt target Rs 1,000 cr needs Rs 500 cr, cap Rs 50 cr, deficit Rs 150 cr [~20-24%] (arithmetic correct, E); bank lends Rs 50 cr off balance sheet at 18% [~37%]; builder needs Rs 400 cr in two phases [~56%]; 100 flats of Rs 1 cr sold at Rs 80 lakh [~62%]; Mina's house $300k -> $280k cuts spending $70k -> $65k [~84%].
- Twists and knots: "one critical mistake" opens ~5%, closes ~94%; "most people thought the problem was solved" [~52%] -> real estate twist.

**G. Language bank**
- "not one not two but three crisis" [~3%]
- "Yes, you heard that right." [~18%]
- "In simple words" [~20%]
- "let's try to understand this using a story" [~55%]
- "So, do you see the problem over here?" [~70%]
- "the free market is like nature" [~94%]
- "a regulator and not a participant" [~96%]

**H. What a copycat would miss**
Each wave is the cause of the next, so 18 minutes feel like one falling line of dominoes. The Indian-crore restatement makes Chinese finance feel local.

**I. Loophole and fix**
The chain is neat, but several links are wrong and the lesson is ideology. Rule: in causal-chain videos, check each link against a primary source on its own, keep the lesson in proportion to the evidence, and give the strongest counter-view in one line.

---
### 185. Economic CRISIS in America: Big Signal for India? (qapDyBW_S-w, ~June 2023 (I), 20:17, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~4% | X-date 1 June 2023; ceiling suspended | news clips | news outlet | VAGUE | US Treasury letters (home.treasury.gov); Fiscal Responsibility Act 2023 | 2 |
| ~6% | 77% is the "limit of safety" for debt/GDP | none | academic paper (implied) | NONE | World Bank WPS5391 (2010) "Finding the Tipping Point" (Caner, Grennes, Koehler-Geib) (lead) | 3 |
| ~6% | debt/GDP: India 83%, UK 99%, US 134% | none | multilateral (implied) | NONE | IMF World Economic Outlook / Fiscal Monitor, general govt gross debt | 3 |
| ~7% | highest US debt/GDP in 150 years | "if you look at this graph" | none | VAGUE | FRED GFDEGDQ188S; CBO historical debt series | 3 |
| ~8% | ceiling raised 78 times since the 1960s | none | govt statistic (implied) | NONE | US Treasury "Debt limit" page | 3 |
| ~16-18% | GrowthSchool: 500,000 learners, 4.7 rating, Kunal Shah and Sequoia | sponsor read | founder/official statement (sponsor) | NAMED | sponsor | 1s |
| ~32-34% | debt/GDP WWI 3.5% -> 30.2%; WWII 103%; 35.2% (2007); 98.2% after COVID; ~113 now | graph | govt statistic (implied) | NONE | CBO debt held by public history; FRED | 3 |
| ~35% | spending +50% FY19 -> FY21 | none | none | NONE | OMB historical tables / CBO | 3 |
| ~38% | public debt $31.4T = 134% of GDP | none | none | NONE | Treasury "Debt to the Penny"; BEA GDP | 3 |
| ~40% | interest $475B (FY22) -> $663B projected (2023) | none | govt statistic (implied CBO) | NONE | CBO Budget and Economic Outlook, Feb 2023 | 3 |
| ~41% | $663B is more than GDP of Sweden, Norway, Israel | none | multilateral (implied) | NONE | World Bank GDP data | 3 |
| ~49% | S&P downgrade 2011 with negative outlook | news clips | news outlet | VAGUE | S&P release 5 Aug 2011 | 2 |
| ~70% | Sri Lanka defaults on $51B external debt | news clip | news outlet | VAGUE | Sri Lanka Ministry of Finance / CBSL, April 2022 | 2 |
| ~73% | Sri Lanka bond rates 4% -> 16% | none | none | NONE | CBSL policy rates and T-bill yields (lead) | 3 |
| ~89% | default: 1.5M jobs lost in a week, 8M long run, stocks -22 to 27% | "experts predict" | think tank | VAGUE | Moody's Analytics debt-limit scenarios (Mar 2023); White House CEA note (May 2023) (lead) | 3 |
| ~95% | Japan holds $1.1T, China $859B of Treasuries | none | govt statistic (implied) | NONE | US Treasury TIC "Major Foreign Holders" table | 3 |
| ~97% | Argentina and Zimbabwe use the dollar instead of their own currency | none | none | NONE | IMF AREAER (exchange arrangements) | 3 |

**B. Unsourced load-bearing numbers**
- Hook: "77% safe limit", "US 134%", "78 times".
- "$663 billion interest" (the scare number) and the jobs and stock projections (the default stakes).

**C. Research moves**
- News-clip montage (debt-ceiling deal, X-date).
- Official series implied: CBO interest outlays, Treasury debt limit history, TIC holdings, FRED debt/GDP.
- Relatable scale: interest compared with whole countries' GDP.
- Analogue precedent: Sri Lanka 2022 for a hypothetical US default; 2011 near-default for the downgrade.
- Toy models: $1 trillion bond split into units; AAA vs AA; Country A vs Country B.

**D. Research path reconstruction**
1. Peg: June 2023 debt-ceiling deal (news).
2. Search "safe debt to GDP threshold" (World Bank 77% paper).
3. IMF data for India, UK, US debt/GDP.
4. Treasury page: how many times the limit was raised.
5. FRED / CBO: debt/GDP history and interest outlays.
6. Search "2011 S&P downgrade US" (news).
7. Search "Sri Lanka default 2022" (news, IMF).
8. Search "what happens if US defaults jobs stock market" (Moody's, CEA).
9. TIC table for foreign holders.
10. De-dollarisation clips; write the "someday" prediction.

**E. Suspect claims**
1. (TOP) Debt/GDP "134%" [~6%, ~38%] clashes with "close to 113" [~34%] in the same video. 134% looks like the Q2 2020 COVID spike in FRED's total public debt series (recall), not 2023. Error: internal inconsistency / wrong date. Check: FRED GFDEGDQ188S; IMF Fiscal Monitor April 2023.
2. (TOP) The downgrade lesson (AAA 1% -> AA 1.45%, so the US pays more): after the 2011 downgrade, Treasury yields fell as money fled to safety (recall). The precedent they cite contradicts the mechanism. Error: theory not checked against the precedent. Check: FRED DGS10, Aug 2011.
3. (TOP) "Experts predict 1.5M jobs in a week, 8M long run, stocks -22 to 27%": figures from different scenarios and authors merged, none named. Error: vague attribution / mixed scenarios. Check: Moody's Analytics March 2023 note; CEA blog May 2023.
4. "Dropped to double A": S&P cut to AA+. Minor.
5. "Argentina and Zimbabwe use the dollar": Ecuador, El Salvador and Panama are dollarised; Argentina uses the peso (recall). Error: factual.
6. Sri Lanka "4 to 16%": looks like the policy rate (raised to about 15.5%) rather than bond yields, which went far higher (recall). Error: mixed definitions.
7. Country B: one notch down doubles the rate (3% -> 6%). Error: stretched.
8. The 77% threshold comes from a paper on developed economies and is applied to India too. Error: misapplied benchmark.
9. "Tax cuts" listed as a reason spending rose. Error: mixed cause.

**F. Story bank**
- Real incidents: 2011 near-default and downgrade (proof, ~49%); Sri Lanka 2022 default with petrol and medicine shortages (analogue, ~70%); de-dollarisation clips (stakes, ~92%).
- Analogies: countries take loans like you take a home loan [~20%] (exact); "America sneezes, the world catches a cold" [~3%, ~95%].
- Worked examples: $1 trillion bond in 1 million units bought by China, Japan, Blackstone and citizens; $30B interest a year [~23-27%] (arithmetic correct, E); AAA 1% vs AA 1.45% on $1T = $10B vs $14.5B [~52%]; Country A (AA -> AAA, $450M -> $225M) vs Country B (AA -> A, $300M -> $600M) [~56-60%].
- Twists and knots: "most people think the problem is over" [~4%] opens; "what happens if the US defaults?" opens ~12%, closes ~98% with "someday".
- Emotion: "economic catastrophe of our own making" (clip).

**G. Language bank**
- "what the hell is a debt ceiling" [~12%]
- "not once not twice but for 78 times" [~8%]
- "in simple words" [~22%]
- "most people will be like yeah bro" [~51%]
- "that's not how economics Works" [~52%]
- "If this is very very clear to you" [~66%]
- "someday this is bound to happen" [~96%]
- "only time will tell" [~97%]

**H. What a copycat would miss**
The Sri Lanka analogue gives a real picture of default when the US case has none. The "someday" ending keeps the stakes alive after the news turned into a non-event.

**I. Loophole and fix**
The headline ratio contradicts itself, and the downgrade mechanism ignores what actually happened in 2011. Rule: use one named data series for each ratio across the script, and when citing a precedent, check what the precedent showed in the data.

---

### 186. How Bangalore became the SILICON valley of Asia? | Business case study (cjhlcIOgUy4, ~May 2023 (I), 17:49, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | Bengaluru 2nd after Beijing among APAC tech hubs | news clip | news outlet | VAGUE | CBRE / JLL tech-hub rankings (lead) | 2 |
| ~4% | over 80% of all global IT offices are in Bangalore | none | none | NONE | NASSCOM / Zinnov GCC reports | 3 |
| ~5-6% | 1991-92: Rs 16 cr exports, 13 firms, under 2,000 staff; now 1,400 firms, 40 lakh jobs, Rs 6.3 lakh cr exports (> GDP of Bihar, Odisha), 40% of India's IT exports | none | none | NONE | Karnataka IT/BT dept; STPI Bengaluru export data; MoSPI GSDP | 3 |
| ~19-21% | Mysore Economic Conference 1911; compulsory primary education 1913 | none | book (implied history) | NONE | Mysore Gazetteer; Visvesvaraya histories (lead) | 3 |
| ~23% | 1951 literacy: India 18.3%, Bengaluru 43% | none | govt statistic (implied Census) | NONE | Census of India 1951 | 3 |
| ~28% | 40 of India's 77 R&D bodies were in Bangalore | none | none | NONE | Heitzman, "Network City" (2004) (lead) | 3 |
| ~31% | US held two thirds of world gold | none | none | NONE | World Gold Council historical holdings | 3 |
| ~33% | US wages 574 (1910) -> 3,180 (1950s) | none | govt statistic (implied) | NONE | US Historical Statistics (Census / BLS) | 3 |
| ~35% | Indian annual wage Rs 265 (1950); Chinese wages 3% of US (1970s) | none | none | NONE | Labour Bureau; academic (lead) | 3 |
| ~57% | software demand +12% a year vs coders +4-5% | none | none | NONE | (lead) 1980s OECD / NASSCOM | 3 |
| ~58% | duty cuts: hardware 135% -> 60%, software 100% -> 60% | none | budget/scheme document (implied) | NONE | 1984 Computer Policy; 1986 Software Policy (MeitY archive) | 3 |
| ~67% | TCS revenue 2012 $10.2B | news clip | news outlet | VAGUE | TCS annual report | 2 |
| ~71% | Karnataka taxes "lowest at just 0.25%" [?] | none | none | NONE | Karnataka sales tax on computers (lead) | 3 |
| ~73-74% | by 2003, 6 MNCs a month; 2022 IT exports $65B | none | none | NONE | Karnataka IT dept; news archive (lead) | 3 |
| ~78% | Tel Aviv is world #2 tech city | news clip | news outlet | VAGUE | Startup Genome GSER | 2 |
| ~79-81% | Israel's 3 policy traits | "our Israel case study" | own earlier video | NAMED | Think School Israel episode | 3 |
| ~82-84% | Karnataka Startup Policy 2015: 20,000 startups by 2020, 50 incubators, Rs 3 lakh per project, VAT/GST refund, patent cost refund | none | budget/scheme document | NONE | Karnataka Startup Policy 2015-2020 PDF, startup.karnataka.gov.in | 3 |
| ~85% | 2021: startups raised $41.7B; Bangalore 62% | none | consultancy/broker report (data platform) | NONE | Tracxn / Inc42 annual funding report 2021 (lead) | 3 |
| ~87-88% | world #8 ecosystem; 40 of 104 unicorns; 3 of 4 decacorns | none | consultancy/broker report (ranking) | NONE | StartupBlink / Startup Genome; Inc42 unicorn tracker (lead) | 3 |

**B. Unsourced load-bearing numbers**
- Every hook number ("80% of global IT offices", "40 lakh jobs", "Rs 6.3 lakh cr", "40% of India's IT exports").
- The literacy gap (18.3% vs 43%) that proves "education first".
- The payoff stats (62% of funding, 40 of 104 unicorns).

**C. Research moves**
- Deep historical root (1911, 1913, IISc land grants).
- Policy documents (1980s software policy duty cuts; Karnataka Startup Policy 2015).
- A borrowed precedent: own Israel episode.
- Archival clips (microprocessor era, 1991 reforms, TCS).
- Global trend layer: US wage inflation and offshoring.
- Almost nothing is named on air.

**D. Research path reconstruction**
1. Peg: Bengaluru tech-hub ranking (news).
2. Search "Bangalore software exports 1991 vs today" (STPI, Karnataka IT dept).
3. Search "Mysore Economic Conference 1911", "Mysore compulsory education 1913".
4. Census 1951 literacy, India vs Bangalore.
5. Search "public sector units Bangalore HAL BEL ITI history".
6. Search "US wages 1910 1950" and "offshoring history".
7. Search "1984 computer policy India customs duty".
8. Search "software technology parks Bangalore history".
9. Reuse own Israel case-study notes.
10. Read Karnataka Startup Policy 2015 PDF.
11. Funding and unicorn stats (Tracxn / Inc42).

**E. Suspect claims**
1. (TOP) "Over 80% of global IT offices exist in Bangalore" and "40 lakh" IT jobs in the city: far above known figures (India's entire IT-BPM workforce was about 54 lakh in FY23, recall). Error: stretched or garbled. Check: NASSCOM Strategic Review 2023; Karnataka IT/BT dept.
2. (TOP) Exports "Rs 6.3 lakh crore" [~6%] and "$65 billion" [~74%] do not match (Rs 6.3 lakh cr is about $77-79B at Rs 80-82 a dollar, E). "More than the GDP of Bihar and Odisha" is borderline (recall). Error: internal inconsistency. Check: Karnataka Economic Survey 2022-23; MoSPI GSDP.
3. (TOP) Software Technology Parks credited to the Karnataka government: STPI was a central Department of Electronics scheme (1991), Bangalore among the first (recall). Error: misattribution (Centre vs state). Check: stpi.in history.
4. US wages "6x" and "five times more on labour": nominal numbers, not adjusted for prices. Error: nominal vs real. Check: BLS CPI history.
5. "Mysore presidency": it was the princely state of Mysore. Minor.
6. The offshoring story skips Bangalore's real turning point: Texas Instruments' 1985 centre with a satellite link (recall). Gap: missing incident.
7. Apple example (assembly in Mexico) is invented, not Apple's real chain. Leaky.
8. "8th best startup ecosystem": the ranking is unnamed; rankings differ a lot. Error: unnamed ranking.

**F. Story bank**
- Real incidents: Maharaja's 1911 economic conference (root, ~19%); compulsory education in 1913 (~21%); land for IISc (~22%); HAL, BEL, ITI, BHEL set up in the city (~26%); Rajiv Gandhi-era duty cuts (~58%); 1991 reforms (~65%); founders of Flipkart, CRED, Zerodha (~75%).
- Analogies: "if education is strong, talents are skilled, then industries come" [~24%] (a chain, exact); waves of opportunity (education -> PSU -> electronics -> IT -> startups) [~95%]; Apple's chain split across countries [~37-42%] (leaky).
- Worked examples: wage multiples only.
- Twists and knots: "neither the financial capital nor poor, so what did it do?" opens ~6%, closes ~97%; "most people think it began in the 1990s" twist [~16%].
- Emotion: relay of leaders, not one hero [~97%].

**G. Language bank**
- "what the hell did Bengaluru do differently" [~7%]
- "you would be surprised to know" [~16%]
- "This is a story that dates back to 1900s" [~18%]
- "if education is strong talents are skilled" [~24%]
- "and to top it all off" [~65%]
- "long story short" [~83%]
- "it's not one leader one Visionary" [~97%]

**H. What a copycat would miss**
The twist "the seeds were planted before independence" resets the viewer's timeline. The relay-of-leaders moral turns a city story into a policy lesson for every state.

**I. Loophole and fix**
Almost no number has a named source, and several are inflated or clash. Rule: city-scale claims come from one named official series (state IT dept, NASSCOM, STPI), with city vs state stated, and every currency conversion is checked.

---

### 187. Why Gofirst Bankruptcy is a GENIUS business strategy? | Business Case Study (hOX0YQXTc_E, ~May 2023 (I), 17:28, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~2% | Go First owes over $800M to creditors | news clip ("Reports say") | news outlet | VAGUE | Go First NCLT petition (May 2023) (lead) | 2 |
| ~4% | filed for bankruptcy 2 May 2023 | narration | court/judgment (implied) | NONE | NCLT Delhi order, 10 May 2023 | 3 |
| ~12-16% | GrowthSchool: 500,000 learners; "I spoke to the founder" | sponsor read | founder/official statement (sponsor) | NAMED | sponsor | 1s |
| ~18% | airline costs: fuel 30%, lease 16%, interest 5.2%, salaries 11.8% | "this is the breakup" (chart) | none | NONE | IndiGo annual report / Go First DRHP cost mix (lead) | 3 |
| ~21% | Mumbai ATF Rs 70/L (Jun 2021) -> Rs 141 (Jul 2022) -> Rs 89 now | none | company filing (implied IOCL price list) | NONE | IOCL ATF price history (iocl.com) | 3 |
| ~26-29% | OPEC cut 2M barrels a day; oil +35% in March; ATF over 40% of costs | news clips | news outlet | VAGUE | OPEC release 5 Oct 2022 | 2 |
| ~30% | 2023 net margin 0.6%; 2019 3.1% | "the International Air transport Association put out a forecast" | industry body | NAMED | IATA Industry Outlook Dec 2022 (iata.org) | 1 |
| ~33-36% | profit Rs 150 / 120 cr (2018, 2019); Rs 152.08 cr profit -> Rs 1,807.91 cr loss; "debt" Rs 11,463 cr | "if you look at their balance sheet" | company filing | VAGUE | Go First DRHP (May 2021); MCA filings; NCLT petition | 1 |
| ~37% | 2018 order for 144 A320neo | none | none | NONE | Airbus orders and deliveries database | 3 |
| ~40-41% | 15% of P&W GTF fleet grounded; Go First 7% -> 50% in 3 years | news clips | news outlet | VAGUE | Go First statements; arbitration filings (lead) | 2 |
| ~44-45% | grounded: 10% (2018), 26% (2021), 34% (2022), 40% (Q1 2023), 50% (Apr 2023) | none | none | NONE | Go First NCLT petition (lead) | 3 |
| ~48% | Go First suing P&W for $1.1B | none | court/judgment (implied) | NONE | SIAC emergency arbitration; US court filings (lead) | 3 |
| ~51% | 15+ airlines folded in two decades, none flew again | none | none | NONE | DGCA scheduled-operator lists; news (lead) | 3 |
| ~62% | NCLT moratorium 180 days, extendable to 270 | none | law/act | NONE | IBC 2016 Section 12 and 14 (ibbi.gov.in) | 3 |
| ~80-82% | EMI Rs 97 cr (8,000 cr, 8%, 10 yr) vs Rs 31.63 cr (4,000 cr, 5%, 15 yr) | own maths | own calculation | NAMED (self) | own calc (verified correct, E) | own |
| ~83% | Delta saved $9.3B, Northwest $4.2B, American $8B via restructuring | none | none | NONE | Chapter 11 case records; news archive (lead) | 3 |

**B. Unsourced load-bearing numbers**
- The fleet-grounding series (the cause of the collapse).
- "15 airlines folded, none flew again" (the stakes).
- US airline savings (the proof that the thesis works).
- Recovery "one tenth" in liquidation (the reason creditors prefer resolution).

**C. Research moves**
- Read a balance sheet or offer document (profit and loss numbers to two decimals).
- Commodity price history (ATF from oil-company price lists).
- Industry-body forecast (IATA).
- Built a grounding timeline from news and company statements.
- Read the insolvency law (IBC timelines).
- Foreign precedent: US Chapter 11 airline cases.
- EMI maths with real formula (both EMIs check out, E).

**D. Research path reconstruction**
1. Peg: Go First files under IBC (news, 2-3 May 2023).
2. Search "airline cost structure fuel lease share" (annual reports).
3. IOCL ATF price history.
4. IATA industry outlook for margins.
5. Go First DRHP / MCA filings for profit and loss.
6. Search "Go First Pratt and Whitney engines grounded" (news, company statement).
7. Read IBC CIRP basics (IBBI, NCLT).
8. Search "Delta Northwest American Airlines Chapter 11 savings".
9. Build Queen Fisher and EMI examples.
10. Add "what could go wrong".

**E. Suspect claims**
1. (TOP) The whole frame borrows US Chapter 11 (the debtor stays in control and bargains). Under IBC the board is suspended, a resolution professional runs the firm, and the creditors' committee decides (recall). Error: wrong legal model. Check: IBC 2016 Sections 17, 21, 30; NCLT Go First order. Later outcome to verify (X in Layer 2): NCLT ordered Go First's liquidation in Jan 2025 (recall).
2. (TOP) "Debt of Rs 11,463 cr": Go First's petition described total dues to all creditors, including operational creditors and lessors (recall). Error: mixed definitions (liabilities vs debt). Check: NCLT petition reporting (Business Standard, Mint, May 2023).
3. (TOP) The grounding series clashes with the clip in the same video (7% -> 50% over three years) and with Go First's own statement (recall: 7% Dec 2019, 31% Dec 2020, 50% Dec 2022). Error: internal inconsistency, unsourced series. Check: Go First statement, 2-3 May 2023.
4. "The moratorium pauses salaries": under CIRP the firm stays a going concern and salaries are paid as process costs. Error: wrong legal detail. Check: IBC Section 14, 20; CIRP regulations.
5. "IndiGo and Lufthansa quickly fixed the issue": IndiGo also grounded many A320neos over GTF engines. Error: stretched.
6. 144 A320neo "in 2018": the orders were placed in 2011 and 2016 (recall). Error: wrong date.
7. "Biden would make a statement ... which would lead to an oil production cut": same reversed order as #183. Error: causal reversal (repeat pattern).
8. "With all planes flying, margin 3.1%": the global IATA margin is used as Go First's margin. Error: mixed scope.

**F. Story bank**
- Real incidents: Go First's collapse and flight cancellations (hook, ~0-4%); a P&W engine blowing up on a Boeing 777 (clip, ~40%, a different engine, leaky); IndiGo and Lufthansa engine trouble (~43%); lessors asking for planes back (~66%); US airline restructurings (precedent, ~83%).
- Analogies: insolvency powers as "superpowers" [~61%]; planes sold "for pennies on the dollar" [~74%]; "RBI will roast them" for lending to a bleeding firm [~88%].
- Worked examples: "Queen Fisher" with Rs 8,000 cr debt recovers Rs 800 cr in liquidation [~54-58%]; a creditor who lent Rs 2,000 cr gets Rs 200 cr [~75%]; 50% haircut and longer tenure: EMI Rs 97 cr -> Rs 31.63 cr [~80-82%]; Bank of Baroda lends Rs 500 cr to save a Rs 1,400 cr loan [~88-90%].
- Twists and knots: "how can bankruptcy be good?" opens ~7%, closes ~93%; "what could go wrong?" closes ~95%.
- Humour: "Queen Fisher" as a thin Kingfisher stand-in.

**G. Language bank**
- "our sense is that go first going bankrupt" [~6%]
- "how the hell can bankruptcy be a good thing" [~7%]
- "If this is very very clear to you" [~32%]
- "three incredible superpowers" [~61%]
- "let's start with the technical meaning" [~61%]
- "pennies on the dollar" [~74%]
- "RBI will roast them" [~88%]
- "five unreal benefits" [~91%]
- "just like things could go right in theory" [~95%]

**H. What a copycat would miss**
The contrarian reframe works because it switches to the bank's point of view: why a creditor would rather restructure than liquidate. That turns a legal process into a strategy game.

**I. Loophole and fix**
A confident thesis built on a foreign legal model, with no base rate for Indian airline insolvencies (Kingfisher, Jet Airways). Rule: for any contrarian "strategy" thesis, state the base rate of similar cases in the same legal system, and model the law of the country in question.

---

### 188. Has BJP Failed Karnataka? | Karnataka Model Case study (098cgN5PH0s, ~Apr 2023 (I), 20:11, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | Karnataka votes on 10 May | news clip | news outlet | VAGUE | ECI press note | 2 |
| ~21% | 15th Finance Commission indicative debt targets 33-35% | "this horizontal line represents the indicative targets" | parliament answer (commission report) | NAMED | 15th Finance Commission report (fincomindia.nic.in) | 1 |
| ~22% | FRBM Act 2005 ceiling 25% of GSDP | "India's fiscal responsibility and budget management act 2005" | law/act | NAMED (misattributed) | Karnataka Fiscal Responsibility Act 2002 (as amended); central FRBM Act 2003 | 1 |
| ~23% | Karnataka debt/GSDP 18.78% (2017), 19.87% (2019), 26.61% (2021), 24.2% (FY23 est.) | none | central bank (implied) | NONE | RBI "State Finances: A Study of Budgets" 2022-23; Karnataka MTFP | 3 |
| ~27% | interest/revenue receipts should be under 10% | "according to RBI" | central bank | NAMED | RBI State Finances (lead); 12th FC used 15% | 1 |
| ~28-30% | IP/RR: Bihar 8.6, Chhattisgarh 8, Odisha 4.3, Kerala 18.8, TN 21, Punjab 21.3, WB 20.8; Karnataka 14.3 -> 15.15 | none | central bank (implied) | NONE | RBI State Finances 2022-23 appendix tables | 3 |
| ~33% | fiscal deficit allowed 3.5% of GSDP | "as per the guidelines" | parliament answer (commission norms) | VAGUE | 15th FC / Ministry of Finance borrowing ceilings 2022-23 | 2 |
| ~34-35% | FD 2022: Gujarat 1.51, TN 3.8, Karnataka 2.84; FY24 budget 2.6 | none | budget/scheme document | NONE | Karnataka Budget 2023-24 speech (finance.karnataka.gov.in) | 3 |
| ~36% | RBI flagged Karnataka's revenue collection | "in one of the documents" | central bank | VAGUE | RBI State Finances (lead) | 2 |
| ~41-49% | old tax vs GST juice maths (Rs 152.46 vs Rs 135.52) | own example | own calculation | NAMED (self) | GST rate schedule (cbic-gst.gov.in) | own |
| ~51% | "we've made a separate video" on GST | own earlier video | own earlier video | NAMED | Think School GST episode | 3 |
| ~58-60% | 5-year compensation at 14% growth; ended June 2022 | none | law/act | NONE | GST (Compensation to States) Act 2017 | 3 |
| ~61-62% | revenue growth pre vs post GST: Karnataka 12.6 -> 3.3; Maharashtra 9.5, Gujarat 7.2, UP 11.3, Telangana 12.2, TN 6 | "as you can see from this table" | none | VAGUE | RBI State Finances box on GST, or PRS "State of State Finances" (lead) | 3 |
| ~72-73% | GER: Karnataka 32, TN 51.4, Delhi 48, Gujarat 21.3; NEP target 50 | none | govt statistic (implied AISHE) | NONE | AISHE 2019-20 (aishe.gov.in); NEP 2020 | 3 |
| ~73-74% | 1.41 lakh vacant teacher posts; only ~60% of 15-16 year olds reach class 11 | none | none | NONE | UDISE+; Deccan Herald reports (lead) | 3 |
| ~76% | NEP: a state should spend 6% of its GDP on education; Karnataka 2.07% | none | budget/scheme document | NONE | NEP 2020 para 26.1; RBI State Finances | 3 |
| ~77% | a state should spend 3% of GDP on health; Karnataka 0.7% of GSDP | none | none | NONE | National Health Policy 2017 (2.5% of GDP; 8% of state budgets) | 3 |
| ~78% | infant mortality 3x Kerala; 46% more infant deaths than TN | none | govt statistic (implied SRS) | NONE | SRS Bulletin 2020 (censusindia.gov.in) | 3 |
| ~79% | 97% institutional deliveries, two thirds in public facilities | "national Family Health survey 5" | survey/poll | NAMED | NFHS-5 Karnataka fact sheet (rchiips.org/nfhs) | 1 |
| ~82% | social-sector spend: all states 42.4%, Karnataka 38.8% | "rbi's latest report on total social sector expenditure" | central bank | NAMED | RBI State Finances 2022-23 | 1 |
| ~87-89% | EoDB rank 8 (2017) -> 19 (2019) -> 1; 187 reforms, 100% done | "the central government's department for promotion of trade and Industry released a ranking" | govt statistic | NAMED | DPIIT Business Reform Action Plan results (eodb.dpiit.gov.in) | 1 |
| ~90% | Karnataka got 48% and 41% of India's FDI in Q1, Q2 FY22 | none | govt statistic (implied DPIIT) | NONE | DPIIT FDI factsheets (state-wise by RBI regional office) | 3 |

**B. Unsourced load-bearing numbers**
- The state-by-state ratios (debt, interest, deficit, GER) have no document named on screen, though they look like RBI and AISHE tables.
- The GST revenue-growth table (the "one big concern").
- The 6% education and 3% health benchmarks (the "terrible job" verdict).

**C. Research moves**
- Built a reusable scorecard: financial vs social indicators.
- Read RBI State Finances (named twice), the 15th Finance Commission report, NFHS-5, DPIIT BRAP.
- Every metric: definition, toy example, benchmark, peer states.
- GST mechanics worked out by hand.
- Cross-links to own Gujarat and GST episodes, and the upcoming Bengaluru video.

**D. Research path reconstruction**
1. Peg: Karnataka election date (news).
2. Choose indicator families (financial, social, business).
3. RBI State Finances 2022-23: debt/GSDP, IP/RR, FD, social spend by state.
4. 15th FC report for targets; state FRBM law for the 25% ceiling.
5. Karnataka budget 2023-24 for the FD estimate.
6. GST compensation law; table of pre vs post GST revenue growth.
7. AISHE for GER; UDISE+ / news for teacher vacancies.
8. NEP 2020 and National Health Policy for benchmarks.
9. SRS bulletin for infant mortality; NFHS-5 fact sheet.
10. DPIIT BRAP rankings; DPIIT FDI factsheets.
11. Write the neutral "you choose" ending and the reading list.

**E. Suspect claims**
1. (TOP) "India's FRBM Act 2005, ceiling 25%": the 25% debt ceiling sits in Karnataka's own Fiscal Responsibility Act (2002, amended), and the central FRBM Act is from 2003 (recall). The same chart also shows 15th FC targets of 33-35%, so two benchmarks clash. Error: misattributed law. Check: Karnataka FR Act text; 15th FC report, Volume I.
2. (TOP) "Karnataka ranks number one" in ease of doing business: BRAP 2020 (released June 2022) dropped numeric ranks and put states into categories; Karnataka was one of several "Top Achievers" (recall). Error: ranking misread. Check: DPIIT BRAP 2020 results.
3. (TOP) NEP's 6% of GDP is a national target for total public spending (Centre + states), not each state's GSDP; the National Health Policy target is 2.5% of GDP, not 3% (recall). Error: definitional. Check: NEP 2020 Chapter 26; NHP 2017 para 3.
4. "Mandated limit of 10" for interest/revenue receipts: no RBI mandate; benchmarks vary (12th FC used 15%, recall). Error: invented mandate.
5. NEP GER target "50 as of 2020": the target is 50% by 2035. Error: wrong date.
6. FDI shares 48% and 41% are booked by the RBI regional office of the company, which inflates HQ states. Error: missing caveat.
7. IGST: "the centre might allocate a certain amount to the producer state": GST is destination-based; no such allocation. Error: leaky mechanism.
8. The title asks "Has BJP failed?", but there is no before-and-after by government term. Gap.

**F. Story bank**
- Real incidents: media TRP debates (hook jab, ~3%); clips of missing bicycles, shoes and sanitary pads in schools (~65%); strike by state employees (~66%).
- Analogies: government debt like a home loan from HDFC [~26%] (exact); a state with $50B GDP and $200B debt "using public funds to erase poverty" [~16%].
- Worked examples: Gujarat Rs 100 / Rs 500 = 20% [~20%]; Rs 400 interest / Rs 1,000 revenue = 40% [~26%]; Maharashtra 340 - 250 = 90 [~32%]; juice price Rs 152.46 vs Rs 135.52 (both correct under their steps, E) [~41-49%]; chips made in Chennai, sold in Patna [~52%]; Sikkim GER 60% [~70%].
- Twists and knots: "how should a citizen judge a state?" opens ~5%, closes ~97%; "one big concern" (GST) opens ~36%, closes ~62%.
- Emotion: "do what Indian media must be doing" [~5%].

**G. Language bank**
- "pull up our socks" [~5%]
- "do what Indian media must be doing" [~5%]
- "If this is very very clear to you" [~17%]
- "please skip to this timestamp" [~40%]
- "as usual let's try to understand this" [~52%]
- "long story short" [~83%]
- "in the same God damn table" [~94%]
- "choose the candidate of your choice" [~97%]

**H. What a copycat would miss**
Each metric is taught (definition, toy numbers, benchmark, peer states) before Karnataka's number appears, so the viewer can redo the scorecard for any state. Neutral framing protects the channel in an election.

**I. Loophole and fix**
Benchmarks are misattributed or mixed, and a category result is read as a rank. Rule: every benchmark names the exact document, clause and year; every ranking states its method (rank vs category); national targets are never applied to one state without saying so.

---

### 189. How AI will KILL Indian businesses? : Business case study (VzUmLAUPSQo, ~Apr 2023 (I), 19:25, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~16-23% | GrowthSchool free ChatGPT workshop by Vaibhav Sisinty | sponsor read | founder/official statement (sponsor) | NAMED | sponsor | 1s |
| ~24% | definition of a general purpose technology | none | academic paper (implied) | NONE | Bresnahan and Trajtenberg (1995); Lipsey, Carlaw and Bekar (2005, OUP) | 3 |
| ~29-30% | spinner 100 m of yarn an hour vs machine 10,000 m; 2 workers do the work of 100 | none | none | NONE | economic history texts, e.g. Allen (2009) (lead) | 3 |
| ~35% | Jamsetji Tata put his mill in Nagpur to use railways | "our jamshedji Tata episode" | own earlier video | NAMED | Tata Central Archives (Empress Mills, 1877) | 3 |
| ~36% | British cotton imports 13M lb -> over 1B lb a year in 150 years | none | none | NONE | Mitchell, British Historical Statistics (lead) | 3 |
| ~44-46% | GPTs per century 1, 1, 2, 4, 7; 2 so far this century | "This is a chart" | academic paper (implied) | NONE | Lipsey, Carlaw and Bekar (2005) GPT list (lead) | 3 |
| ~48-49% | world GDP $210B (year 1000, caption "1080"); $3.4T (1900) -> $108.1T (2015) | "a graph" | think tank (data portal) | NONE | Our World in Data "World GDP over the last two millennia" | 2 |
| ~50% | population 300M -> 1.6B (1900) -> 8B | none | think tank (data portal, implied) | NONE | OWID population; UN WPP | 2 |
| ~52% | GDP per capita $1,526 -> $12,035 [?] in 100 years | "the third graph" | think tank (data portal) | NONE | OWID GDP per capita (Maddison Project) | 2 |
| ~60-65% | five adopter types | "the second diagram" | book (implied) | NONE | Everett Rogers, Diffusion of Innovations (1962) | 3 |
| ~71-73% | UPS avoids left turns since 2004; saves 10M gallons a year | news clips | news outlet | VAGUE | UPS press room; ORION fact sheet | 2 |
| ~78% | UPS cut 747,000 km, 190,000 L fuel, 20,000 t CO2 | "UPS announced" | founder/official statement | VAGUE | UPS sustainability report (lead) | 1s |
| ~85% | Think School uses AI to test regional content; Midjourney thumbnail by a friend | "my friend ansh Mera" | personal experience | NAMED | own team | own |
| ~87-88% | "Simplified" AI writer; "dribble" as an AI design tool | none | founder/official statement (company sites) | NONE | company sites | 1s |

**B. Unsourced load-bearing numbers**
- Spinner vs machine output (the proof that GPTs multiply output).
- The GPT-per-century chart (the claim that "the world now changes every 10 years").
- UPS savings (the proof that early adopters win).

**C. Research moves**
- History as prediction: steam engine as the precedent for AI.
- Data-portal charts (OWID world GDP, population, GDP per capita) used to pre-empt the "it's just population" objection.
- Borrowed frameworks: GPT theory; Rogers' adoption curve; own enablers/users/ignorers split.
- Corporate case (UPS) from news clips.
- Personal experience: the channel's own AI use.
- Callback: own Jamsetji Tata episode.

**D. Research path reconstruction**
1. Peg: ChatGPT and Midjourney hype (news).
2. Search "general purpose technology definition" (economics papers).
3. Search "steam engine productivity spinning" (history texts).
4. Search "list of general purpose technologies history" (Lipsey et al.).
5. OWID: world GDP, population, GDP per capita charts.
6. Search "diffusion of innovations adopter categories".
7. Search "UPS no left turns ORION savings" (UPS press, news).
8. List AI tools by profession (tool directories).
9. Add own examples (regional content test, thumbnail).

**E. Suspect claims**
1. (TOP) "Barnes and Noble went bankrupt because they ignored the internet": Barnes and Noble never went bankrupt; Borders did (2011) (recall). Error: wrong company. Check: Borders Chapter 11 filing Feb 2011; Barnes and Noble sale to Elliott 2019.
2. (TOP) UPS numbers clash: "10 million gallons a year" (clip) vs "190,000 litres" saved (narration), and the timeline treats the old no-left-turn rule as something "a decade of machine learning" discovered; ORION came later, about 2012-2016 (recall). Error: internal inconsistency + timeline. Check: UPS ORION fact sheet; UPS press releases 2013-2016.
3. (TOP) A count of GPTs per century plus "overlap these graphs" is used as proof of causation. Error: correlation as cause; the count is a classification choice. Check: Lipsey et al. (2005) list and their caveats.
4. Steam engine credited with spinning productivity: early spinning machines were hand or water powered; steam came later (recall). Error: conflated inventions.
5. "Dribbble" called an AI tool: it is a design portfolio site. Error: factual.
6. Obama "launched a game-changing campaign on Twitter": the 2008 campaign is known more for its own social network, email and Facebook. Error: stretched.
7. Rogers' "innovators" are early users; the video names inventors (Zuckerberg, Jobs). Error: leaky mapping.

**F. Story bank**
- Real incidents: steam engine and textile mills (precedent, ~27%); Jamsetji Tata's Nagpur mill (callback, ~35%); Blockbuster vs Netflix, Indian kings vs three-masted ships, Barnes and Noble vs Amazon (~40%); UPS no-left-turn rule (proof, ~68-78%); the channel's own Midjourney thumbnail (personal, ~85%).
- Analogies: parents buy smartphones because their Nokia is gone [~64%] -> late majority (exact and funny); grandparents as laggards [~64%]; India's free left turn vs the US free right turn [~75%] (exact localisation).
- Worked examples: 2 workers with a machine = 100 without [~30%]; a mill 10-50 km from a port vs 200 km after railways [~33%].
- Twists and knots: "did steam kill jobs or create them?" opens ~37%, closes "it did both"; the "it's just population" objection [~50%] answered by the per-capita chart [~52%].
- Humour: the Nokia line.

**G. Language bank**
- "it's going to kick you out" [~13%]
- "make you or break you" [~14%]
- "did steam engine kill jobs" [~37%]
- "it did both" [~37%]
- "If this is very very clear to you" [~59%]
- "they replace people who don't know" [~95%]

**H. What a copycat would miss**
History is used as a forecast: the steam-engine story makes the AI argument feel inevitable, and the "it's just population" objection is raised and killed with a second chart.

**I. Loophole and fix**
A big claim rests on one chart of counts, and famous examples contain slips. Rule: never let a classification chart carry a causal claim, and check every famous "winner and loser" example against company records.

---
### 190. How Ratan TATA's GENIUS strategy is turning TATA Tech into a LEGEND? : Tata technologies case study (BlDYS_2X5wI, ~Mar-Apr 2023 (I), 17:26, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | EV cost will equal petrol in two years | news clip (Gadkari) | founder/official statement | VAGUE | PIB / news on Gadkari speeches (lead) | 2 |
| ~4% | profit +23% to ~$50M; revenue +15.5% | news clip | news outlet | VAGUE | Tata Technologies results | 2 |
| ~5% | first Tata IPO in 18 years, after TCS | none | none | NONE | NSE / BSE IPO records | 3 |
| ~6% | TCS shares up 2,600% | none | none | NONE | NSE price history, adjusted for bonuses | 3 |
| ~11-13% | Kuku FM audiobook on Ratan Tata used "while doing the research"; 2.5M+ paid subscribers, 4.5 rating | sponsor read | founder/official statement (sponsor) | NAMED | Kuku FM | 1s |
| ~18-19% | revenue Rs 2,380 cr (FY21) -> Rs 3,011 cr (Q3 FY23); profit Rs 239 cr -> Rs 407 cr; zero debt | "as you can see" | company filing | VAGUE | Tata Technologies DRHP (filed with SEBI, Mar 2023) | 1 |
| ~22-24% | current ratios: Reliance 1.11, Adani Ports 1.29, Tata Tech 1.87, KPIT 2.51, Tata Elxsi 4.13, LTTS 3.27; "1.5 to 3 is very good" | none | company filing (implied) | NONE | annual reports; DRHP peer table; screener.in | 3 |
| ~42% | ER&D could cut a Tesla's cost by 4.5% | none | none | NONE | none (invented) | 3 |
| ~52-62% | aerospace tool harmonisation: -20% manufacturing cost, -35% tool storage, -30% inventory, ~80% [?] saving | "we have a case study" | founder/official statement (company case study) | VAGUE | tatatechnologies.com case studies | 1s |
| ~68-71% | backhoe loader redesign -> +120% sales in India | "a leading construction company" | founder/official statement (company case study) | VAGUE | tatatechnologies.com case studies | 1s |
| ~72% | company set up in 1989 | none | none | NONE | DRHP "history" section | 3 |
| ~75-77% | 5% EV share tipping point -> 25-30% in 5 years; 48% [?] of world cars EV by 2029 | "this Bloomberg graph" | consultancy/broker report | NAMED | Bloomberg / BNEF EV tipping-point analysis (2022); BNEF EV Outlook | 2 |
| ~79-81% | EV sales in August; 2030 targets 30% cars, 70% commercial, 40% buses, 80% 2W/3W | news clips | news outlet | VAGUE | NITI Aayog; Vahan dashboard | 2 |
| ~85-86% | 72.75% of revenue from top 5 clients (Dec 2022); Tata Motors + JLR ~40% | none | company filing (implied DRHP) | NONE | DRHP risk factors | 3 |
| ~92-93% | Karnataka deal to upgrade 150 ITIs; work with TN, Assam, UP | none | founder/official statement | NONE | Karnataka govt / company press releases 2022 | 3 |

**B. Unsourced load-bearing numbers**
- "TCS +2,600%" (the hook promise that Tata Tech could be the next TCS).
- The peer current ratios (the "strong financials" claim).
- The ER&D "4.5%" saving (the mechanism example).

**C. Research moves**
- Read the offer document (DRHP) for financials and client concentration.
- Peer comparison of one ratio (current ratio).
- Company marketing case studies used as evidence for each vertical.
- A consultancy chart (Bloomberg EV tipping point).
- Sponsor audiobook listed as research.
- Industry primer before the company story.

**D. Research path reconstruction**
1. Peg: Tata Technologies DRHP / IPO news (Mar 2023).
2. Read DRHP: financials, debt, client concentration, risk factors.
3. Screener / annual reports for current ratios of peers and big names.
4. Search "what is ER&D outsourcing" (industry primers, NASSCOM).
5. tatatechnologies.com case studies (aerospace, heavy machinery).
6. Bloomberg EV tipping-point article.
7. Budget and EV policy clips (FAME, Gadkari).
8. Search "Tata Technologies ITI Karnataka" (news).
9. Write risks and mitigations.

**E. Suspect claims**
1. (TOP) Revenue and profit "growth" compares full-year FY21 with a nine-month period (to Q3 FY23) as if both were years (recall: DRHP FY22 revenue was about Rs 3,530 cr). Error: period mismatch. Check: DRHP restated financial statements.
2. (TOP) Current ratio benchmark: an asset-light services firm is compared with Reliance and Adani Ports, and among true peers Tata Tech has the lowest ratio (1.87 vs 2.51-4.13, E) yet is called "very very strong". Error: cherry-picked comparison. Check: DRHP peer comparison table.
3. (TOP) "48% of the passenger cars in the world are expected to be EVs by 2029" [?]: mixes share of new sales with share of all cars on the road. Error: stock vs flow. Check: BNEF Electric Vehicle Outlook 2022/2023.
4. Title says "Ratan Tata's genius strategy", but no Ratan Tata strategy is shown; the Ratan Tata audiobook is both sponsor and "research". Error: title-content mismatch; sponsor as source.
5. "Pioneer in the EV revolution" and "mastered the art of making low-cost EVs" (clip): company PR tone, no data. Error: unverified company claim.
6. Case-study results (20%, 35%, 30%, 120%) are company marketing with unnamed clients. Error: self-reported numbers presented as fact.

**F. Story bank**
- Real incidents: TCS IPO as the precedent (hook, ~5%); Karnataka ITI upgrade deal (risk fix, ~92%).
- Analogies: 100 different screws -> one screw for tool harmonisation [~55%] (simple, exact); an ER&D firm as an outsourced R&D department [~31-42%].
- Worked examples: hypothetical Tesla choosing aluminium vs steel vs polymers [~31-42%]; current ratio 1.87 "for every rupee owed" [~22%]; backhoe cabin big enough to sleep in [~70%] (human detail).
- Twists and knots: "is it the next TCS?" opens ~82%, closes ~95% ("before you jump to conclusions").

**G. Language bank**
- "very few of them actually taught us" [~7%]
- "for those who don't know" [~21%]
- "If this is very very clear to you" [~25%]
- "a very very primitive example" [~55%]
- "before you jump to any kind of conclusion" [~82%]
- "what the hell could be a risk" [~83%]

**H. What a copycat would miss**
A plain "how this industry works" primer comes before the company, and a risks block keeps an IPO video from sounding like a buy call.

**I. Loophole and fix**
Company marketing and a sponsor audiobook stand in for research, and the headline numbers mix periods. Rule: for IPO or company videos, use only the offer document's restated tables, compare like periods, and label company case-study numbers "the company says". Never list a sponsor product as a research source.

---

### 191. The Dollar System Explained | How Dollar Printing Impacts the Global Economy (0PluOhrvB3A, ~Mar 2023 (I), 18:30, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | US inflation 8.6% in May, 40-year high | news clip | news outlet | VAGUE | BLS CPI (bls.gov) | 2 |
| ~7% | Weimar printed "over 500 billion" [?] marks; 4.2 trillion marks bought $1 | none | none | NONE | Reichsbank data; Fergusson, "When Money Dies" (lead) | 3 |
| ~8% | Venezuela printed 4 trillion bolivars; inflation "over 4,200" [?] | none | none | NONE | BCV; IMF WEO | 3 |
| ~9% | US "printed" $3T in 3.5 months in 2020 | none | central bank (implied Fed balance sheet) | NONE | FRED WALCL (Fed total assets) | 3 |
| ~10% | US inflation peaked under 9% | none | govt statistic (implied) | NONE | BLS CPI, June 2022 (9.1%) | 3 |
| ~15-22% | Coding Invaders: 93% placement; 20,000+ placed at 10-25 LPA; 300+ hiring partners | sponsor read | founder/official statement (sponsor) | NAMED | sponsor | 1s |
| ~24% | RBI lends to HDFC, which lends to you | "our RBI episode" | own earlier video | NAMED | Think School RBI episode | 3 |
| ~29-31% | Mr Jackson: $300k, 20 years, 7% (Apr 2022) -> 9.25% (Jan 2023): EMI $2,326 -> $2,748 (+18%) | own maths | own calculation | NAMED (self) | own calc (EMIs verified correct, E) | own |
| ~48% | Fed rate stable 1.5-2.5% until 2020, then 0.05% | "if you see this graph" | central bank (implied) | VAGUE | FRED FEDFUNDS | 3 |
| ~70% | the US printed 35% of all its currency ever in 2020 | news clip | news outlet | VAGUE | FRED M1SL (series break May 2020) | 3 |

**B. Unsourced load-bearing numbers**
- Hook: "$3 trillion in 3.5 months" and "inflation got exported".
- The dated mortgage rates (7% in April 2022, 9.25% in January 2023) that drive the whole Mr Jackson story.
- The clip claim "35% of all currency ever made".

**C. Research moves**
- Almost entirely model-based: one family, one car brand, one T-shirt firm.
- Archival clips (Weimar, Venezuela, US stimulus).
- One central-bank chart (Fed funds rate).
- EMI maths with the real formula (correct, E).
- Callbacks to own RBI and reserve-currency episodes.

**D. Research path reconstruction**
1. Peg: US inflation and Fed hikes (news).
2. Search "Weimar hyperinflation marks per dollar", "Venezuela hyperinflation".
3. Search "how much money did the US print in 2020" (news, Fed balance sheet).
4. Build an EMI sheet for a US mortgage at two rates.
5. FRED chart of the Fed funds rate.
6. Search "quantitative easing explained".
7. Build the VW and Forever 19 toy stories.
8. Link the old reserve-currency episode for the "why".

**E. Suspect claims**
1. (TOP) Clip "the US printed 35% of all the currency it has ever made in 2020" is a known misreading: M1 jumped mostly because the Fed moved savings deposits into M1 in May 2020 (recall). Error: definitional / viral misinformation. Check: Fed H.6 release notes on the M1 redefinition; FRED M1SL.
2. (TOP) Mr Jackson's EMI rises when the Fed hikes: most US mortgages are 30-year fixed, so existing payments do not change; and a 9.25% mortgage in Jan 2023 is far above actual US rates (about 6.2-6.5%, recall) though dated as real. Error: Indian floating-rate model applied to the US; invented numbers with real dates. Check: Freddie Mac PMMS weekly rates.
3. (TOP) Mechanism 2 says the euro rose and "Germany will have to print more money": since 1999 the ECB, not Germany, controls euro money, and in 2022 the euro fell below parity with the dollar (recall). Error: factual + wrong direction. Check: ECB euro reference rates 2022; ECB mandate.
4. QE is defined as "lowering rates and creating dollars", and the Fed "buys a bond from Bank of America at 0.1% interest". Error: mixed definitions (policy rate, QE, lending).
5. Weimar "over 500 billion marks": circulation by late 1923 was in the hundreds of quintillions (recall). Possible caption error or channel error.
6. Yearly loss "$564" and gain "$1,160": $422 x 12 = $5,064 and $930 x 12 = $11,160 (E). Possible caption error (digits dropped).
7. Car "$200,000" vs "$25,000" in the same story. Possible caption or script slip.
8. Fed rate "stable 1.5-2.5% until 2020": true only for 2018-19; rates were near zero 2009-2015 (recall). Error: cherry-picked window.

**F. Story bank**
- Real incidents: Weimar 1923 and Venezuela (hook, ~1-8%); 2020 US stimulus clips (~70%); the Instagram Reels pivot announcement (channel news, ~94%).
- Analogies: Fed -> Bank of America -> Mr Jackson mirrors RBI -> HDFC -> you [~24%] (leaky for fixed US mortgages); "take 1 EUR = $1 to keep the maths simple" [~59%] (an honest simplification).
- Worked examples: EMI $2,326 -> $2,748 -> $1,818 (all three correct, E) [~29%, ~50%]; buyers can pay $160k, sellers need $165k: "this is what recession looks like" [~36-42%]; VW sells for $220k in the US vs EUR 200k in Germany [~59-63%]; Forever 19 T-shirts EUR 10,000 = $10,500 after the euro rises [~85%].
- Twists and knots: "why no hyperinflation in the US?" opens ~10%, closes ~92% (reserve currency, deferred to an old episode).
- Humour: "make YouTube Baba happy" [~98%].

**G. Language bank**
- "guess what" [~9%]
- "even a civil engineer like me" [~20%]
- "as usual let's try to understand this" [~25%]
- "this is what recession looks like" [~42%]
- "the Dark Truth of us printing dollars" [~59%]
- "If this is very very clear to you" [~73%]
- "the two magical ways" [~93%]

**H. What a copycat would miss**
One recurring family and one car brand carry the viewer through four steps of a hard idea, and the end recap repeats the chain in one breath.

**I. Loophole and fix**
Almost no real data, toy models with real dates, and a viral false stat from a clip. Rule: label toy models "simplified", keep any dated number inside real ranges, check the country's real mechanism (fixed vs floating loans), and check every clip claim like a script claim.

---

### 192. How did Credit Suisse fail so fast? What can Indians learn from this Economic case study? (kyCopA4K41w, ~late Mar 2023 (I), 19:29, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~2% | shares -60%; UBS buys the 167-year-old bank for $3B | news clips | news outlet | VAGUE | UBS / Credit Suisse release, 19 Mar 2023 | 2 |
| ~5% | -99% since the 2007 peak; 0.86 CHF while filming | none | none | NONE | SIX exchange price history | 3 |
| ~6% | once held "1.3 trillion Swiss franc in deposits" | none | company filing (implied) | NONE | Credit Suisse annual report 2005 (total assets) | 3 |
| ~13-14% | total assets 1.3T CHF (2005) -> 818B (2020) -> 531B (2022) | "we track their total assets since 2005" | company filing | VAGUE | Credit Suisse annual reports (archived investor site) | 1 |
| ~16-17% | revenue: wealth management 37%, Swiss bank 32%, investment bank 15%, asset management | none | company filing (implied) | NONE | Credit Suisse annual report 2022, segment data | 3 |
| ~19% | billions set aside for litigation every year | "this graph" | company filing (implied) | VAGUE | annual reports, litigation provisions note | 2 |
| ~22-27% | 2014: $2.6B fine and guilty plea (US tax evasion); 2017: over $5B RMBS settlement; 2019 spying; CEO Thiam out 2020 | news clips + narration | news outlet | VAGUE | US DOJ releases (justice.gov) 2014, 2017; FINMA report 2021 | 2 |
| ~34% | Archegos loss $5.5B | clip + narration | news outlet | VAGUE | Credit Suisse Archegos report (Paul Weiss, July 2021) | 2 |
| ~37% | Greensill: $10B of client funds frozen | narration | news outlet | VAGUE | Credit Suisse statements, Mar 2021 | 2 |
| ~38% | "asset management" fell 27%: 740B -> 540B CHF | none | company filing (implied) | NONE | Q4 2022 results: Wealth Management assets under management | 3 |
| ~40% | ~100B CHF outflows in Q4 2022 | none | company filing (implied) | NONE | Q4 2022 results (net asset outflows) | 3 |
| ~43% | pre-tax loss 3.3B CHF vs 600M in 2021 | none | company filing (implied) | NONE | Q4 2022 results | 3 |
| ~46% | callback: CDS explained in the earlier Credit Suisse episode | "our previous credit shoes episode" | own earlier video | NAMED | Think School episode (about 5 months earlier) | 3 |
| ~62-63% | 1-year CDS: 67 bps (June 2022) -> ~500 -> 3,460 bps | "this chart" | consultancy/broker report (market data, implied) | NONE | Bloomberg / Refinitiv CDS data via Reuters, FT (lead) | 3 |
| ~65% | over 1,000 bps means a high chance of default | none | none | NONE | rule of thumb | 3 |
| ~67% | SNB 50B CHF credit line | none | central bank (implied) | NONE | SNB / FINMA statement 15 Mar 2023 | 3 |
| ~72-74% | UBS paid 3B CHF (0.76 CHF a share) vs 8B value; SNB 100B liquidity; UBS takes first 5B of losses, government next 9B | none | founder/official statement (implied) | NONE | Swiss Federal Council / SNB / FINMA releases, 19 Mar 2023 | 3 |
| ~75%, ~89% | ~16B CHF of AT1 bonds wiped out (15.8B) | "written off by Regulators" | regulator | VAGUE | FINMA statement, 23 Mar 2023 | 2 |
| ~92% | BFSI ~40% of TCS revenue; Infosys similar | none | company filing (implied) | NONE | TCS / Infosys annual reports FY22, segment revenue | 3 |
| ~94% | RBI follows Basel III, which was "missing" at SVB and partly at CS | none | central bank (implied) | NONE | RBI Basel III master circular; BIS | 3 |

**B. Unsourced load-bearing numbers**
- Hook: "-99% from peak" and "1.3 trillion in deposits".
- The CDS spike to 3,460 bps (the moment of panic).
- The India section: "40% of TCS revenue" and "Basel III protects us".

**C. Research moves**
- Long-run series from annual reports (total assets 2005 to 2022): the "rot started early" proof.
- Litigation provisions used as a clue trail.
- Scandal timeline from news archives (2014, 2017, 2019, 2021).
- Market data (CDS chart).
- Official rescue terms (SNB, Swiss government, FINMA).
- Two explainer modules with "skip to timestamp" (CDS, AT1); callback to the earlier episode.

**D. Research path reconstruction**
1. Peg: CS share crash and UBS deal (news, March 2023).
2. Annual reports: total assets 2005-2022, segment revenue, litigation provisions.
3. Search "Credit Suisse scandals timeline" (DOJ, FINMA, news).
4. Search "Credit Suisse Greensill Archegos losses".
5. Q4 2022 results: outflows, losses, AuM.
6. Search "Credit Suisse CDS spread March 2023" (Reuters, Bloomberg).
7. Rescue terms: SNB, Federal Council, FINMA releases.
8. Search "AT1 bonds write off Credit Suisse".
9. TCS / Infosys BFSI share; RBI Basel III circular.
10. Study list with RBI and CDS links.

**E. Suspect claims**
1. (TOP) "1.3 trillion Swiss franc in deposits": the 1.3T is total assets; the video itself says "we track their total assets". Error: mixed definitions (assets vs deposits). Check: Credit Suisse 2005 annual report balance sheet.
2. (TOP) "Basel III norms... missing in case of SVB and to some extent Credit Suisse": Credit Suisse was Basel III compliant (CET1 about 14% at end 2022, recall); it failed on confidence and liquidity. Error: wrong cause. Check: CS Q4 2022 capital ratios; FINMA's report on the CS crisis.
3. (TOP) BFSI "close to 40%" of TCS revenue: TCS reported roughly 31-32% in FY22-23 (recall). Error: overstated. Check: TCS annual report FY22 segment revenue.
4. "Asset management was their highest income generating business" clashes with "wealth management 37%"; the 740B -> 540B figure is Wealth Management assets under management (recall). Error: mislabelled division.
5. CDS example: 15,000 people insure 10,000 bond units, and "15,000 borrowers" is said. Leaky (naked CDS left unexplained).
6. CDS 3,460 bps needs a dated source; quoted peaks differ by vendor and day. Check: Reuters / Bloomberg, March 2023.
7. The AT1 explainer misses two load-bearing points: AT1 holders were wiped while shareholders got paid, and India's own precedent (Yes Bank AT1 write-off, 2020, recall). Gap.
8. "Keep an eye on the CDS rates of your banks": most Indian banks have no liquid CDS market; not doable for a retail viewer. Loophole.

**F. Story bank**
- Real incidents: 2014 US tax-evasion guilty plea (~24%); 2017 RMBS settlement (~25%); 2019 spying on departing executives, CEO exit (~27%); Bulgaria money-laundering clip (~21%); Greensill and Archegos (~31-37%); SVB contagion (~43%); the UBS shotgun deal (~72%).
- Analogies: CDS as insurance on a bond unit, with the insurer betting on probability like normal insurance [~51-60%] (exact); AT1 as a high-interest bond with no fixed maturity and a write-off clause [~80-88%] (exact).
- Worked examples: Adani Ports $1M bond in 10,000 units of $100; Nithya buys one [~49-53%]; insurer collects $30,000, pays $10,000 [~57%]; insuring a $100,000 bond costs $670 then $34,600 [~64%]; Rs 1 lakh bond pays Rs 10,000 vs AT1 Rs 15,000 [~83%]; a millionaire with $10M pulls out at a 1% risk of failure [~41%].
- Twists and knots: "the rot started before the headlines" [~13%]; "but but but" [~30%] before Greensill; "the final nail in the coffin" [~43%].

**G. Language bank**
- "it will blow your mind" [~4%]
- "but but but" [~30%]
- "the final nail in the coffin" [~43%]
- "please skip to this timestamp" [~46%]
- "even a 15 year old" [~47%]
- "just stay with me" [~47%]
- "listen to this very very carefully" [~53%]
- "moral of this number story" [~68%]

**H. What a copycat would miss**
Tracking total assets back to 2005 shows the decline long before the crisis, so the collapse feels earned, not sudden. Litigation spending is used as a trail of clues.

**I. Loophole and fix**
The India section asserts safety and gives a tip no Indian viewer can use. Rule: every "impact on India" claim needs one Indian data point (RBI Financial Stability Report, Indian bank exposure, an Indian precedent), and every tip must be something a retail viewer can actually do.

---

### 193. How INDIAN SUPER CROP MILLETS can make Indian farmers RICH? : Millets ft @DigvijayLifestyle (Vh8FaokLWus, ~Mar 2023 (I), 21:33, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~2% | UN declared 2023 the International Year of Millets; Global Millets Conference | news clips | news outlet | VAGUE | UNGA resolution 75/263; PIB, 18 Mar 2023 | 2 |
| ~3% | 60% of Indians work in agriculture; agriculture 18% of economy | none | none | NONE | PLFS 2021-22 (MoSPI); Economic Survey 2022-23 | 3 |
| ~4% | 10,881 farmer suicides in 2021, 29 a day | none | govt statistic (implied NCRB) | NONE | NCRB "Accidental Deaths and Suicides in India" 2021 (ncrb.gov.in) | 3 |
| ~12-18% | Traya: 52% of hair-loss reporters had a nutrition gap; 2.5 lakh users; 93% success; host "tried it myself" | sponsor ("according to tria's data") | founder/official statement (sponsor) | NAMED | sponsor | 1s |
| ~22% | 1960s: India asked for 10M t of wheat; LBJ; "3 million died from hunger in the 1960s" | documentary clip | documentary | VAGUE | clip origin unknown (lead) | 3 |
| ~31% | rice-wheat system on 9.2M ha; Punjab is 5.03M ha (1.8x) | none | none | NONE | ICAR rice-wheat consortium studies (lead); Punjab area (Census) | 3 |
| ~32% | rice is a staple for 70% of Indians | none | none | NONE | NSS consumption surveys (lead) | 3 |
| ~36%, ~62% | water per kg: potato 500-1500 L, wheat 900-2000, soybean 1100-2000, rice 1900-5000, millets 650-1200 | "this chart" | multilateral (implied) | NONE | FAO crop water data / Water Footprint Network (lead) | 3 |
| ~40% | by 2030, 40% of India may have no drinking water | news clip | govt statistic (implied NITI Aayog report) | VAGUE | NITI Aayog Composite Water Management Index 2018 | 2 |
| ~41-42% | irrigation used to be 60% surface / 30% groundwater; now reversed | clip + narration | none | NONE | CGWB / Ministry of Jal Shakti (lead) | 3 |
| ~43-46% | groundwater development 2011: AP 37 [?], TN 77, Delhi 137, Haryana 133, Rajasthan 137, Punjab 172; safe/semi-critical/critical/over-exploited bands | "this map", "this table" | govt statistic | NONE | CGWB "Dynamic Ground Water Resources of India 2011" (cgwb.gov.in) | 1 |
| ~55% | over 5 billion pounds of pesticides used yearly worldwide | news clip | news outlet | VAGUE | US EPA pesticide sales and usage report (lead) | 2 |
| ~57% | agriculture ~16% of India's GHG; 37% of that from rice | none | none | NONE | India's Third Biennial Update Report to UNFCCC (2021) | 3 |
| ~65-66% | millets take heat up to 42 C; rice needs 1,050 mm vs ragi 350 mm | "this table" | none | NONE | ICAR-IIMR (millets.res.in) (lead) | 3 |
| ~71-78% | millets: lower GI, gluten free, "10 times more calcium than wheat and rice" | guest ("my brother" Digvijay) | interview/podcast (guest creator) | NAMED | ICMR-NIN Indian Food Composition Tables 2017 | 3 |
| ~86% | Odisha Millet Mission began 2017 | CM Naveen Patnaik clip | founder/official statement | NAMED | millets.odisha.gov.in | 2 |
| ~88% | ragi area 3,116 ha -> 43,993 ha (14x) | none | govt statistic (implied OMM) | NONE | Odisha Millet Mission progress reports (lead) | 3 |
| ~90% | incentives Rs 5,000/ha (SMI), Rs 2,500/ha (line sowing) | none | budget/scheme document | NONE | OMM operational guidelines | 3 |
| ~91% | Odisha raised millet MSP from Rs 1,900 to Rs 3,295 | none | none | NONE | CACP / PIB kharif MSP releases (ragi) | 3 |
| ~94% | Odisha's first millet export to UAE | none | news outlet (implied) | NONE | Odisha govt / news, 2023 (lead) | 3 |

**B. Unsourced load-bearing numbers**
- Hook: "60% in agriculture", "10,881 suicides".
- The water-per-kg chart (the core of "millets save water").
- The MSP jump and the 14x area jump (proof the Odisha model works).

**C. Research moves**
- News-clip montage plus a reused Green Revolution clip block (shared with #199).
- Official datasets implied: NCRB, CGWB 2011 groundwater map, a water-use table.
- Guest-expert segment (a lifestyle creator) for nutrition.
- State model inside a national topic (Odisha), from scheme documents.
- An entrepreneur checklist at the end; callback to own Sikkim episode.

**D. Research path reconstruction**
1. Peg: UN Year of Millets and the Global Millets Conference (news).
2. NCRB farmer-suicide figure; agriculture share of GDP and jobs.
3. Reuse own Green Revolution research from the Sikkim video.
4. Search "rice wheat cropping system area India".
5. Search "water required per kg rice wheat millets" (FAO, water-footprint tables).
6. CGWB groundwater development map (2011 edition).
7. Search "rice methane emissions India share".
8. Search millet traits (ICAR-IIMR).
9. Record the guest's nutrition segment.
10. Odisha Millet Mission site: area, incentives, procurement, exports.
11. Write the entrepreneur checklist.

**E. Suspect claims**
1. (TOP) "Odisha has increased the minimum support price of millets from Rs 1,900 to Rs 3,295": MSP is fixed by the Centre; ragi MSP was Rs 1,900 in 2017-18 and Rs 3,295 in 2020-21 (recall). Odisha procured at MSP. Error: misattribution (Centre vs state). Check: PIB kharif MSP releases for those years.
2. (TOP) "Millets are pest free crops, they do not attract pests at all": overstated; millets have pests and diseases (shoot fly, blast), they just need fewer chemicals. Error: overstated. Check: ICAR-IIMR crop protection pages.
3. (TOP) "10 times more calcium than wheat and rice": true for ragi (finger millet), not for millets in general (recall). Error: overgeneralised. Check: ICMR-NIN IFCT 2017 calcium values by millet.
4. Groundwater map is 2011 data in a 2023 video; newer CGWB assessments exist. Error: outdated. Check: CGWB 2022 assessment.
5. "10,881 farmers": NCRB's 10,881 covers farmers/cultivators plus agricultural labourers (recall). Error: definitional.
6. "60% of the Indian population working in agriculture": PLFS puts it near 45% of workers (recall). Error: stretched.
7. Clip "3 million died from hunger in the 1960s": no source; likely wrong. Error: unverified clip (reused in #199).
8. Odisha ragi area 3,116 -> 43,993 ha is likely programme coverage, not statewide area. Error: mixed definitions (lead).
9. "37% of agri emissions from rice": livestock is the bigger share in India's inventory (recall). Check BUR-3.
10. The guest is a lifestyle creator; claims about skin and chronic disease need a medical source. Error: weak authority.
11. "This is a story that dates back to 1980s" [~20%] then talks about the 1960s. Slip.

**F. Story bank**
- Real incidents: 10,881 farmer suicides (hook, ~4%); 1960s food crisis and US wheat aid (history, ~22%); Green Revolution (~25%); groundwater over-exploitation map (proof, ~46%); Odisha Millet Mission led by tribal women (~86%); first export to UAE (~94%).
- Analogies: millets use water "almost like growing potatoes" [~62%]; Odisha's model compared with UP's One District One Product [~85%]; "the saviour" rice-wheat system [~34%] turned villain (irony arc).
- Worked examples: 9.2 / 5.03 = 1.8x Punjab (correct, E) [~31%]; groundwater development % explained as extraction / availability [~44%].
- Twists and knots: "if rice-wheat saved us, why is it dangerous?" opens ~34%, closes ~58%; "the irony is that the rice wheat system" [~50%].
- Emotion: farmers' distress; "the food we eat is turning into poison" [~7%].

**G. Language bank**
- "for those who don't know" [~27%]
- "this very same rice wheat system" [~34%]
- "it will blow your mind" [~35%]
- "the irony is that the rice wheat system" [~50%]
- "cherry on the cake" [~65%]
- "listen to this very very carefully" [~80%]
- "this is already information overload" [~94%]

**H. What a copycat would miss**
The irony arc (the system that saved India now harms it) gives a policy topic a story spine, and the state model turns it into a checklist for a would-be entrepreneur.

**I. Loophole and fix**
Policy credit is given to the wrong government, health claims come from a non-expert, and the map is 12 years old. Rule: for every scheme number, name which government owns it; use the newest official assessment; health claims need ICMR-NIN or peer-reviewed sources.

---

### 194. How did Silicon Valley Bank fail? : Business case study (wO7copUXogI, ~mid Mar 2023 (I), 23:50, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~2% | 16th largest US bank; ~21 Indian startups exposed; stock -80% in a week, -60% in a day | news clips | news outlet | VAGUE | FDIC; SVB 10-K; news (lead) | 2 |
| ~4% | shut on "10th of March 2022" [sic]; largest failure since 2008, second largest ever | narration | news outlet (implied) | NONE | FDIC failed bank list (fdic.gov) | 3 |
| ~11-12% | founded 1983; banker to Airbnb, Fitbit, Pinterest | "Reports say" | news outlet | VAGUE | SVB 10-K; news | 2 |
| ~14-15% | inflation peaked at 9.1%; 2.5% -> 5% -> 9.1% | "according to the Bureau of Labor Statistics" | govt statistic | NAMED | BLS CPI (bls.gov) | 1 |
| ~29-30% | Mr Jackson v2: $300k, 7% -> 9.25%: EMI $2,336 -> $2,720 (+16.7%), $392 more, $4,704 a year | own maths | own calculation | NAMED (self) | own calc (inconsistent, see E) | own |
| ~34% | US rate 0.08% in 2020-22 | none | central bank (implied) | NONE | FRED effective fed funds rate | 3 |
| ~37% | families paying ~$450 more a month | news clip | think tank (implied) | VAGUE | Moody's Analytics inflation-cost estimate (lead) | 2 |
| ~38% | Fed hiked 425 bps in a year | none | central bank (implied) | NONE | FOMC statements | 3 |
| ~41% | global VC funding $681B in 2021 | none | consultancy/broker report (data platform) | NONE | Crunchbase / CB Insights / KPMG Venture Pulse 2021 (lead) | 3 |
| ~41% | deposits $61.76B (end 2019) -> $189.2B (end 2021) | none | company filing (implied) | NONE | SVB Financial Group 10-K (sec.gov EDGAR) | 3 |
| ~44% | Q4 deposit rates: Bank of America 0.96%, industry 1.17%, SVB 2.33% | none | consultancy/broker report (bank data, implied) | NONE | S&P Global Market Intelligence / filings, Q4 2022 (lead) | 3 |
| ~46-52% | $91B held to maturity, $26.1B available for sale; ~$80B in MBS | "as you can see in this chart"; "according to the stats" | company filing | VAGUE | SVB 10-K 2022 | 2 |
| ~47-50% | HTM vs AFS explained | guest "sushant bindal" | interview/podcast (guest creator) | NAMED | guest | 3 |
| ~60% | 97% of MBS over 10 years; yield 1.56% | none | company filing (implied) | NONE | SVB 10-K 2022 | 3 |
| ~66% | HTM value $91B -> $76B ($15B paper loss) | none | company filing (implied) | NONE | SVB 10-K 2022, fair value note | 3 |
| ~77-80% | deposits -$20B in three quarters; 8 Mar 2023: sold $21B of AFS at 1.79% vs 3.9% 10-year; tried to raise $2.25B | "in a surprise disclosure" | company filing | VAGUE | SVB mid-quarter update, 8 Mar 2023 (8-K) | 2 |
| ~81% | Founders Fund, Coatue, USV told firms to pull cash | none | news outlet (implied) | NONE | Bloomberg / WSJ, March 2023 | 3 |
| ~82% | FDIC took $175B of deposits; Deposit Insurance National Bank of Santa Clara | none | regulator (implied) | NONE | FDIC press release, 10 Mar 2023 | 3 |

**B. Unsourced load-bearing numbers**
- The deposit-rate gap (0.96% vs 2.33%), used as the reason for the deposit boom.
- The HTM paper loss ($15B), the centre of the story.
- The India impact (only the clip's "21 startups").

**C. Research moves**
- Read the bank's 10-K and its 8 March 2023 update (deposits, HTM/AFS, yields, the sale).
- Named government data (BLS).
- Guest expert for an accounting concept.
- Three acts, each opened and closed.
- Reused explainer module (Mr Jackson from #191) and two "skip to timestamp" modules.
- Toy bank ("Think Bank") with celebrity investors.

**D. Research path reconstruction**
1. Peg: SVB shut by regulators (news, 10 Mar 2023).
2. BLS CPI chart; Fed hike path.
3. Reuse the Mr Jackson rate-hike module.
4. SVB 10-K: deposits 2019-2022, securities, yields, unrealised losses.
5. Search "SVB deposit rate vs peers" (bank data articles).
6. Ask a finance creator to explain HTM vs AFS.
7. Build the MBS toy model.
8. SVB 8 March 2023 update: bond sale and capital raise.
9. News on VCs telling startups to withdraw.
10. FDIC release; India startup exposure clip.

**E. Suspect claims**
1. (TOP) The deposit-rate story is out of time: SVB's 2.33% vs Bank of America's 0.96% are late-2022 numbers, used to explain the 2020-21 deposit boom, which came from the VC funding boom while much of SVB's deposit base paid little (recall). Error: timeline mismatch / wrong cause. Check: SVB 10-K 2021, interest-bearing vs non-interest-bearing deposits.
2. (TOP) "They could borrow money from the Federal Reserve at just 0.08 and give loans at 3%": SVB funded itself with deposits, not Fed loans; its loss came from buying long bonds with short-term deposits. Error: mixed definitions. Check: SVB 10-K funding mix.
3. (TOP) The reused Mr Jackson module drifted: EMIs "$2,336 -> $2,720" do not match the correct values ($2,326 -> $2,748, used in #191, E), and $2,720 - $2,336 = $384, not the $392 said. Error: arithmetic drift in a reused module. Check: own EMI calc.
4. "On 10th of March 2022": should be 2023. Error: wrong date.
5. "The interest that the Federal Reserve charges the commercial banks is what you call repo rate": an RBI term applied to the Fed. Error: mixed definitions.
6. "If this mortgage-backed security is a held to maturity instrument then Elon cannot sell": HTM is the holder's accounting choice, not a feature of the security. Error: mixed definitions.
7. BLS "highest inflation in the last decade": it was a 40-year high. Error: understated.
8. Missing load-bearing facts: the very high share of uninsured deposits, depositor concentration, the $42B withdrawn in one day (9 Mar), and the 2018 rule rollback (recall). Gap.
9. India impact rests on "which I think they are". Gap.

**F. Story bank**
- Real incidents: SVB's collapse (hook, ~0%); the 8 March surprise bond sale and capital raise (twist, ~78-80%); VC funds telling startups to pull money (~81%); FDIC takeover and the new Santa Clara bank (~82%); Powell's Senate testimony (clip, ~18%).
- Analogies: HTM bonds like a fixed deposit you can break only at a cost [~50%] (exact localisation); MBS lock-in like a mutual-fund exit load [~59%]; "startup winter" [~79%].
- Worked examples: diaper pack $3 -> $2.80 after hikes [~32%]; a startup with $100M earns $2.33M at 2.33% [~45%]; Think Bank sells $1B of MBS to Elon Musk, Bill Gates, Bank of America and Citibank [~53-58%]; Elon's $250M unit falls to $150M, yield 3% -> 5% (correct, E) [~64%].
- Twists and knots: three "phases" open ~12%, close ~82%; "why did startups freak out?" [~66%] opens phase three.
- Emotion: "a catch-22 situation" [~88%].

**G. Language bank**
- "please skip to this timestamp" [~19%]
- "here's sushant bindal to give you" [~48%]
- "now again this is a little complex" [~62%]
- "the third phase of the drama starts" [~79%]
- "let's call it the startup winter" [~79%]
- "a catch-22 situation" [~88%]

**H. What a copycat would miss**
Three acts, each with one mechanism, and Indian anchors (FD, exit load) for US accounting terms. The long runtime holds because each act ends on a question the next act answers.

**I. Loophole and fix**
It misses the run mechanics that actually killed SVB, and its reused module carries wrong numbers. Rule: keep a verified module library with locked, re-checked numbers; for bank failures always include funding mix, uninsured share and the run timeline from the regulator's own review (Fed review of SVB, April 2023).

---
### 195. How Putin's Genius STRATEGY is making RUSSIA SUPER-POWERFUL? : Geopolitics Case study (YWara0eQsDk, ~Feb-Mar 2023 (I), 19:27, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~2% | Arctic holds a quarter of the world's undiscovered oil and gas | news clip | news outlet | VAGUE | USGS Circum-Arctic Resource Appraisal 2008 | 2 |
| ~5-7% | 11,300 sanctions; $300B of reserves frozen; over 1,000 firms exited; output -2.1% | none | none | NONE | Castellum.AI sanctions tracker; Yale CELI company list; Rosstat 2022 GDP | 3 |
| ~9% | inflation could hit 23% | news clip | news outlet | VAGUE | Russian government / CBR 2022 forecasts | 2 |
| ~13-16% | 13,000 vs 8,000 miles; two weeks saved; Russia invested $29B | none | none | NONE | Russian NSR development plan to 2035 (lead); sea-distance tables (lead) | 3 |
| ~20-27% | GrowthSchool: "linkedin's top startup", 3.5 lakh learners, named instructors | sponsor read | founder/official statement (sponsor) | NAMED | sponsor | 1s |
| ~30% | Suez carries 12% of world trade and 30% of container traffic | none | none | NONE | Suez Canal Authority; UNCTAD Review of Maritime Transport | 3 |
| ~31-35% | Suez route 21,000 km / 13,000 miles; Cape 5,500 miles longer; NSR 8,000 miles | map | none | NONE | sea-distance calculators (lead) | 3 |
| ~41% | a cruise ship sank after hitting an iceberg (Antarctica) | news clip | news outlet | VAGUE | MV Explorer, 2007 (lead) | 2 |
| ~46% | Arctic warming 2x, "new study says 4x" | news clip | academic paper | VAGUE | Rantanen et al. 2022, Communications Earth & Environment | 2 |
| ~49-51% | Arctic anomaly rose to +3 C; 0.73 C per decade vs 0.19 globally (3.8x) | "this graph" | academic paper | NONE | Rantanen et al. 2022 | 3 |
| ~57% | Barents Sea warming 7x the world | "these Maps" | academic paper | NONE | Rantanen et al. 2022, Figure 1 | 3 |
| ~63-66% | voyage maths: 480 miles a day; $160k/day charter; $4.32M vs $2.656M; ~$16M a ship a year | own maths | own calculation | NAMED (self) | own calc (arithmetic correct, E) | own |
| ~70% | the US could choke Malacca and slow 50% of China's trade | none | none | NONE | CSIS ChinaPower (lead) | 3 |
| ~73% | Ever Given cost $400M an hour | news clip ("according to a report") | news outlet | VAGUE | Lloyd's List estimate, Mar 2021 | 2 |
| ~79% | Russia targets 80M tons of NSR cargo by 2030 | none | founder/official statement (implied) | NONE | Presidential decree May 2018 (80 Mt target) | 3 |
| ~81% | USGS 2008: 30% of undiscovered gas, 13% of undiscovered oil | "according to the U.S Geological Survey assessment of 2008" | govt statistic | NAMED | USGS Fact Sheet 2008-3049 (pubs.usgs.gov) | 1 |
| ~82% | 90B barrels = 16x Norway, 3x US reserves; 1,669 tcf gas = 99% of Russia's, 2,354% of Norway's, 500% of US reserves | none (derived) | own calculation | NONE | USGS plus Energy Institute Statistical Review proved reserves | own |
| ~83% | 200 nautical mile resource rights | "by U.N laws" | law/act | VAGUE | UNCLOS Part V | 2 |
| ~86% | $29B by 2035 for the route | none | none | NONE | Russian NSR plan (lead) | 3 |

**B. Unsourced load-bearing numbers**
- Hook: "11,300 sanctions", "$29 billion", "13,000 vs 8,000 miles".
- The $160k charter rate and 20 mph speed that drive the "$16M saved" payoff.
- "80 million tons by 2030".

**C. Research moves**
- Map-led storytelling (routes, chokepoints, military bases).
- Climate science from one peer-reviewed paper (shown via graphs and maps, unnamed).
- Named government data (USGS 2008).
- A per-voyage cost model in round numbers.
- Comparison of resources with other countries' reserves.
- Study list pointing to own BRI and "how the US became a superpower" episodes.

**D. Research path reconstruction**
1. Peg: Russia's Arctic military build-up (news).
2. Sanctions tracker and Yale list for the "thrashed" setup.
3. Search "Northern Sea Route vs Suez distance".
4. Search "Suez Canal share of world trade".
5. Search "Arctic warming four times faster study" (Rantanen 2022).
6. Albedo feedback explainer.
7. Charter-rate number; build the voyage cost model.
8. Search "chokepoints Malacca Bab el Mandeb Suez Gibraltar"; Ever Given cost estimate.
9. USGS 2008 Arctic resource appraisal; reserves of Norway and US.
10. Search "Russia Northern Sea Route investment 2035".
11. Map of Arctic military bases.

**E. Suspect claims**
1. (TOP) "90 billion barrels... 16 times the reserves of Norway and three times the reserves of U.S": undiscovered, probabilistic resources are compared with proved reserves. Error: mixed definitions (resources vs reserves). Check: USGS 2008 fact sheet vs Energy Institute Statistical Review.
2. (TOP) The "$16M a ship a year" saving ignores icebreaker escort fees, ice-class ship premiums, insurance, slower speeds in ice and a short summer season; "20 miles an hour" and "$160k a day" are high-end inputs. Error: one-sided calculation. Check: Northern Sea Route tariffs; Clarksons charter-rate history.
3. (TOP) "The smoothest line of shipping with no choke points": the Bering Strait and Vilkitsky Strait are chokepoints, and Russia controls access. Error: overstated. Check: NSR route maps.
4. The NSR "crosses Norway Sweden and Finland": it passes north of Norway; Sweden and Finland have no Arctic Ocean coast. Error: geography.
5. "By 2030 Russia is eyeing 80 million tons": the 2018 decree set 80 Mt for 2024 (recall). Error: wrong date.
6. An Antarctic cruise sinking is used as evidence of Arctic ice risk. Error: leaky evidence.
7. "More than 1,000 companies... have exited": the Yale list counts firms that cut back as well as those that left. Error: stretched.
8. No India angle, though India has stakes (Arctic Policy 2022, the Chennai-Vladivostok corridor, ONGC Videsh in Vankor) (recall). Gap.

**F. Story bank**
- Real incidents: sanctions on Russia (setup, ~5%); Ever Given blocks Suez, March 2021 (proof, ~73%); Somali piracy (~75%); Antarctic cruise sinking (clip, ~41%); Russia's nuclear icebreakers (clip, ~4%).
- Analogies: "a golden trade route" [~13%]; melting snow as a self-feeding loop [~54%] (exact); "bittersweet" news [~44%].
- Worked examples: 20 mph x 24 h = 480 miles a day; 13,000 / 480 = 27 days vs 16.66 days; $160k x 27 = $4.32M vs $2.656M (all correct, E) [~63-66%].
- Twists and knots: "how can a sanctioned Russia rise?" opens ~11%, closes ~92% ("what remains to be seen").

**G. Language bank**
- "the world has thrashed Russia" [~5%]
- "a golden trade route" [~13%]
- "bittersweet news for the world" [~44%]
- "this is a vicious cycle of global warming" [~54%]
- "If this is very very clear to you" [~55%]
- "what remains to be seen" [~92%]

**H. What a copycat would miss**
Each route is drawn step by step on a map, so geography does the storytelling. Climate data is used as a business input, which gives a fresh angle on a familiar topic.

**I. Loophole and fix**
A one-sided cost model and mixed resource categories, with no India stake. Rule: every "X will save $Y" model lists the costs on the other side; every resource comparison uses the same category; add the India angle or say why there is none.

---

### 196. How Paytm is secretly KILLING Phonepe and Bharatpe? : Detailed Business CaseStudy (7TcG9cPj2gA, ~Feb 2023 (I), 20:07, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1-3% | PhonePe raised $700M at $5.5B; 447M users; ~50% share; Paytm adds 6-7 lakh merchants a month; 8-9 lakh devices a quarter | news clips | news outlet | VAGUE | company releases; NPCI UPI app market share | 2 |
| ~5-6% | Paytm IPO India's biggest; stock down 70-80% | news clips | news outlet | VAGUE | NSE data; SEBI filings | 2 |
| ~9% | Q4 FY22: loans up 4.5x; 6.8M loans | news clip | founder/official statement | VAGUE | Paytm Q4 FY22 shareholder letter (BSE filing) | 1s |
| ~15% | smallcase: green energy basket and Rs 35,000 cr capex in Budget 2023 | sponsor read | founder/official statement (sponsor) | NAMED | Budget 2023-24 speech (indiabudget.gov.in) | 1s |
| ~19% | demonetisation voided 80% of currency | none | none | NONE | RBI Annual Report 2016-17 (about 86% by value) | 3 |
| ~30% | customer acquisition cost "perhaps more than" Rs 1,000; commissions Rs 2-30 | none ("perhaps") | own calculation (estimate) | NONE | Paytm DRHP / annual report marketing costs (lead) | own |
| ~45% | Final Cut Pro cost about Rs 25,000 | "if you look at my case" | personal experience | NAMED (self) | Apple App Store price | own |
| ~55% | Aug 2022: PhonePe 1 lakh, BharatPe 3 lakh, Paytm 30 lakh soundboxes | "as of this August 2022 report" | news outlet (unnamed report) | VAGUE | Paytm operating updates; ET / Inc42 Aug 2022 (lead) | 3 |
| ~65% | MSME credit gap Rs 20-25 trillion; MSMEs 30% of GDP | "a report by the Parliamentary standing committee on finance" | parliament answer (committee report) | NAMED | Standing Committee on Finance report on MSME credit (2022), loksabha.nic.in | 1 |
| ~76% | Jan 2023: disbursals +327% to Rs 3,920 cr; 3.9M loans | "paytm said" | company filing | NAMED | Paytm operating update, Jan 2023 (BSE / NSE) | 1s |
| ~80% | PhonePe 47% of UPI volume | none | govt statistic (implied NPCI) | NONE | NPCI UPI ecosystem statistics (npci.org.in) | 3 |
| ~81% | PhonePe sold 1M two-wheeler policies in 9 months | none | founder/official statement (implied) | NONE | PhonePe press release (lead) | 1s |

**B. Unsourced load-bearing numbers**
- The soundbox count (30 lakh vs 1-3 lakh) is the payoff number, from an unnamed report.
- Customer acquisition cost of Rs 1,000 (the reason retention matters).
- PhonePe's 47% share.

**C. Research moves**
- Read company operating updates (Paytm loans, devices).
- A named parliamentary committee report for the MSME credit gap.
- A borrowed framework (entry, retainer, upsell) from Apple, plus the presenter's own MacBook story.
- Competitor scan (PhonePe's four bets, named specialist rivals).
- Recap timeline from 2016.

**D. Research path reconstruction**
1. Peg: Paytm's Q3 FY23 numbers vs its stock crash (news, Jan-Feb 2023).
2. Recap: demonetisation 2016, UPI launch, PhonePe's rise (news archive).
3. Paytm shareholder letters: devices, loans, merchants.
4. Search "soundbox devices Paytm PhonePe BharatPe 2022" (news report).
5. Search "MSME credit gap standing committee" (Lok Sabha report).
6. NPCI UPI app shares.
7. PhonePe's new businesses (press releases).
8. Pick a framework (Apple ecosystem) and a personal example.
9. Write lessons.

**E. Suspect claims**
1. (TOP) The "Paytm is far ahead" thesis skips a live regulatory risk: RBI had barred Paytm Payments Bank from onboarding new customers in March 2022 (recall), a year before the video. Later outcome to verify (X in Layer 2): RBI's January 2024 action on Paytm Payments Bank. Error: missing risk. Check: RBI press release, 11 Mar 2022.
2. (TOP) Soundbox counts come from an unnamed "August 2022 report". Error: unnamed source for the payoff number. Check: Paytm Q1 / Q2 FY23 shareholder letters; the original news report.
3. (TOP) Lending is described as Paytm pricing and approving loans; Paytm distributes loans for partner banks and NBFCs, who carry the credit risk (recall). Error: mixed definitions (distributor vs lender). Check: Paytm annual report FY23, "loan distribution".
4. Demonetisation "80%": RBI put it near 86% by value (recall). Minor.
5. Customer acquisition cost "more than a thousand rupees": an estimate used as an anchor.
6. "To use this sound box you need to have the paytm app": the box announces payments made to a Paytm merchant QR from any UPI app; the lock-in is the QR plus the rental. Error: leaky mechanism. The rental itself (a subscription revenue line) is never mentioned. Gap.
7. Clip "PhonePe raised $700M at $5.5B" is from late 2020; by early 2023 PhonePe was raising at about $12B (recall). Error: outdated clip used as current.

**F. Story bank**
- Real incidents: the host's confession that he wrote Paytm off (hook, ~7%); demonetisation night (history, ~19%); crowded shop owners checking payment screens, so the soundbox was born (~51%); the cashback wars (~33-37%).
- Analogies: Apple's iPhone (entry), iMessage and FaceTime (retainers), the next iPhone (upsell) -> Paytm QR, soundbox, loans [~42-50%] (exact in spirit); switching a payment app in "120 seconds" vs a bank account vs Instagram followers [~28%] (exact).
- Worked examples: the presenter's MacBook + Rs 25,000 Final Cut Pro + three years of habit [~45%]; Mr Pandey with Rs 5 lakh monthly inflow asks for Rs 30,000 [~73%]; Mr Sundar with Rs 1 lakh inflow asks for Rs 3 lakh [~75%].
- Twists and knots: "what is the secret project?" opens ~11%, closes ~60%; "is PhonePe out of the race?" opens ~79%, closes ~88%.
- Humour: "within a jiffy" (caption "chiffy") [~37%].

**G. Language bank**
- "most people including myself were looking down" [~7%]
- "what I strangely discovered" [~7%]
- "boom you can switch" [~28%]
- "If this recap is very very clear" [~22%]
- "two freaking years" [~54%]
- "most people will be like yeah bro" [~56%]
- "always jump to the next curve" [~92%]
- "please let me know in the comment section" [~98%]

**H. What a copycat would miss**
An everyday framework (Apple, the presenter's own laptop) explains a B2B fintech move, and the admission "I was wrong about Paytm" makes the reversal believable.

**I. Loophole and fix**
Strategy is praised without the regulator and credit-risk side. Rule: every "company X is winning" video checks regulator actions in the last 24 months (RBI, SEBI, NPCI) and says who carries the risk.

---

### 197. How Lithium Ore discovery in J&K will be a game changer for India? : Can India Replace China? (EZkZe-BuXf8, ~Feb 2023 (I), 15:57, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~4-5% | GSI found 5.9M tonnes of lithium in Reasi, J&K (9 Feb 2023) | "the Geological Survey of India released a sensational report" | govt statistic | NAMED | Ministry of Mines PIB release, 9 Feb 2023; GSI Central Geological Programming Board | 1 |
| ~12% | GrowthSchool "ranked as the ninth best startup in India by LinkedIn" | sponsor read | founder/official statement (sponsor) | NAMED | LinkedIn Top Startups India 2022 | 1s |
| ~32-34% | range vs storage chart: lead acid saturates at 100 miles, NiMH 175, Li-ion 350 | "this chart" | none | NONE | unknown chart (lead) | 3 |
| ~37-38% | efficiency: Li-ion over 99%, lead acid 70%, lithium metal 90%, NiCd 85% | none | none | NONE | Battery University (batteryuniversity.com) (lead) | 3 |
| ~39-40% | energy density Wh/kg: lead acid 30-50, NiCd 45-80, NiMH 60-120, Li-ion 50-260 | none | none | NONE | Battery University BU-107 | 3 |
| ~41% | no alternative to Li-ion for 10-15 years | "scientists believe" | academic paper (vague) | VAGUE | none | 3 |
| ~47-48% | US 6.8 Mt, Australia 6.3 Mt, China 4.5 Mt; world 80 Mt; 80% in Argentina, Bolivia, Chile, Australia | none | govt statistic (implied USGS) | NONE | USGS Mineral Commodity Summaries 2020, Lithium (pubs.usgs.gov) | 3 |
| ~52%, ~59% | 70% of India's lithium batteries come from China; imports Rs 170 cr raw, Rs 8,800 cr batteries | none | none | NONE | DGCI&S / tradestat import data | 3 |
| ~56-58% | Tianqi 2nd largest SQM holder; Ganfeng 51% of an Argentine project; Chinese in Bolivia; 51% of Greenbushes | none | company filing (implied) | NONE | SQM, Ganfeng, IGO annual reports | 3 |
| ~71-72% | China has 148 of 200 battery megafactories; 6 of top 10 makers; "102 of 107" [?] | none | consultancy/broker report | NONE | Benchmark Mineral Intelligence megafactory tracker (lead) | 3 |
| ~74-75% | India has one refinery yet to start; under 1% recycling | none | none | NONE | news (lead) | 3 |
| ~77-80% | JVs: Munoth + Tianjin Lishen; Exide + SVOLT (caption "Excel"); Exide + Leclanche; Toshiba-Suzuki-Denso in Gujarat; Tata recycling | none | news outlet (implied) | NONE | company press releases | 3 |
| ~82-85% | Budget 2023: duty exemption on Li-ion cell machinery; CBU car duty 70%; VGF for 4,000 MWh of storage; VGF up to 20% | "in this year's budget", "our finance minister also announced" | budget/scheme document | NAMED | Budget speech 2023-24 (indiabudget.gov.in) | 1 |
| ~87% | FAME II Rs 10,000 cr (Apr 2019); 7,000 buses, 5 lakh 3W, 55,000 cars, 10 lakh 2W; Rs 5,172 cr in 2023-24 | none | budget/scheme document | NONE | Ministry of Heavy Industries FAME II notification; Budget 2023-24 | 3 |

**B. Unsourced load-bearing numbers**
- "70% from China" (the dependence that the find supposedly ends).
- The USGS-style country figures used to size the J&K find.
- The battery comparison numbers (efficiency, density).

**C. Research moves**
- Named government release (GSI / Ministry of Mines).
- Technical tables (Battery University style) for the "why lithium" block.
- USGS lithium data (2020 edition).
- Ownership chain research: Chinese stakes in foreign mines.
- Value-chain walk-through to test the hype.
- Budget speech read for policies.
- Audience question to the viewer.

**D. Research path reconstruction**
1. Peg: GSI lithium find, 9 Feb 2023 (PIB, news).
2. Search "why lithium for batteries energy density" (Battery University).
3. Search "lithium reserves by country" (USGS MCS).
4. Search "lithium triangle" and "China stakes lithium mines SQM Greenbushes".
5. Search "India lithium battery imports from China".
6. Search "China battery megafactories share" (Benchmark).
7. Search "India lithium refining recycling" and "lithium cell JV India".
8. Budget 2023-24 speech: customs, VGF, FAME.
9. Write "what remains to be seen".

**E. Suspect claims**
1. (TOP) Apples vs oranges: J&K's 5.9 Mt is an inferred (G3) resource tonnage, while the 80 Mt world and 6.3 Mt Australia figures are USGS lithium-content resources (recall). Putting them side by side suggests India found an Australia-sized deposit. Error: mixed definitions / wrong unit. Check: Ministry of Mines release wording (9 Feb 2023); USGS MCS lithium chapter.
2. (TOP) G3 inferred resources are called "reserves" in the narration and the title calls the find a "game changer"; the caveat comes only at ~66%. Error: mixed definitions. Check: UNFC classification (G3 = prospecting stage).
3. (TOP) "80% of the known lithium deposits just in four countries": with the video's own USGS 2020 figures, Bolivia + Argentina + Chile + Australia is about 53 of 80 Mt, about 67% (recall values). And the data is three years old. Error: overstated, outdated. Check: USGS MCS 2023.
4. Li-ion "over 99%" efficiency: that is coulombic efficiency; round-trip energy efficiency is lower (about 90-95%, recall). Error: mixed definitions. Check: Battery University.
5. "After hydrogen and helium the lightest metal we have is lithium": hydrogen and helium are not metals. Minor.
6. "Out of 107 lithium battery manufacturers in the world 102 of them are based in China" [?]: garbled and unsourced.
7. Later outcome to verify (X in Layer 2): the Reasi lithium block auction drew too few bids and was annulled in 2024 (recall), which supports the video's own hype check.

**F. Story bank**
- Real incidents: GSI announcement (hook, ~4%); "Saudi Arabia of lithium" in California (clip, ~45%); China's stakes in SQM and Greenbushes (proof, ~56-58%).
- Analogies: oil = black gold, lithium = white gold [~6%] (exact enough); the battery value chain from mine to recycling [~68%].
- Worked examples: lead-acid storage +60% gives range +10% [~33%].
- Twists and knots: "does this make us independent?" opens ~65%, "well not really guys" [~66%], closes ~76%; "you tell me" audience question [~53%].
- Emotion: "we are very very close to 3 million" [~97%].

**G. Language bank**
- "this is not literal gold" [~6%]
- "very few of them actually told us" [~7%]
- "If this is very very clear to you" [~41%]
- "you tell me something guys" [~42%]
- "the big daddies of geopolitics" [~44%]
- "well not really guys" [~66%]
- "having lithium and using lithium" [~67%]

**H. What a copycat would miss**
A celebrated headline is punctured halfway with a value-chain walk. The video feels smarter than the news without sounding negative.

**I. Loophole and fix**
The key number is compared with the wrong kind of number, which inflates the find. Rule: for any mineral find, state the resource class (UNFC G1 to G4), ore vs contained metal, and grade before any comparison.

---

### 198. How India fooled America and Pakistan to become a NUCLEAR POWER? : Geopolitical case study (WD2nz_IKyJM, ~early 2023 (I), 21:08, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~1% | 11 May 1998, 15:45, three tests; Clinton: 149 nations signed CTBT | archival clips | documentary (archive) | NAMED (speakers) | PIB statement 11 May 1998; White House archive | 2 |
| ~6-7% | Nixon sent the Seventh Fleet with the 75,000-ton USS Enterprise | "Indian intelligence reports indicated" | none | VAGUE | US Navy history; Bass, "The Blood Telegram" (2013) (lead) | 3 |
| ~15% | Fat Man 10,000 lb; 80,000 killed | archival clip | documentary | VAGUE | Atomic Heritage Foundation / US DOE | 2 |
| ~21% | tests: US 1945, USSR 1949, UK 1952, France 1960, China 1964 | none | none | NONE | Arms Control Association fact sheet | 3 |
| ~22-27% | NPT 1968; India's counter-proposal rejected; 191 signed except India, Pakistan, Israel; North Korea left | none | none | NONE | UNODA NPT page | 3 |
| ~30% | 1962: India lost about 43,000 sq km | clip + narration | documentary | VAGUE | MEA / Lok Sabha answers (Aksai Chin about 38,000 sq km plus 5,180 ceded by Pakistan) | 3 |
| ~37-39% | Bhabha, Tata funding, TIFR, Trombay (1954); Shastri's go-ahead; SNEPP | none | book (implied) | NONE | Perkovich, "India's Nuclear Bomb" (1999); BARC history | 3 |
| ~40% | Bhabha: bomb in 18 months | "in a 1965 interview to all India radio" | interview/podcast (archive) | NAMED | AIR broadcast, Oct 1964 (lead) | 2 |
| ~41% | Bhutto: "we will eat grass" | "and I quote" | interview/podcast (archive) | NAMED | Bhutto's 1965 statement (press interview) (lead) | 2 |
| ~43% | Bhabha and Shastri died in Jan 1966; Shastri "due to suspicious reasons" | none | none | NONE | official records; Air India 101 inquiry | 3 |
| ~48% | Operation Searchlight killed 3M Bengalis; 10M refugees | archival clip + narration | documentary | VAGUE | UNHCR refugee data; academic estimates (vary widely) | 3 |
| ~53-56% | Enterprise with 70+ aircraft; British ships; INS Vikrant with ~20 fighters; Soviet fleet of 2 cruisers, 2 destroyers, 6 subs | none | none | NONE | naval histories; Soviet admirals' accounts (lead) | 3 |
| ~57% | Nixon considered dropping a nuclear bomb on India in 1971 | "it's not me who's saying this is the New York Times itself" | news outlet | NAMED | NYT archive (lead; not found in my recall) | 2 |
| ~58% | 7 Sep 1972 Indira approves work; 75 BARC scientists | none | book (implied) | NONE | Perkovich (1999); BARC | 3 |
| ~71-72% | 1995 CIA spotted Pokhran preparations; tests aborted; 1996 13-day government | none | news outlet (implied) | NONE | NYT report, Dec 1995 (lead) | 3 |
| ~75-78% | 8 April 1998 go-ahead; secrecy; Shakti 1-5 on 11 and 13 May | "the rest as we saw in the parmanu movie" | documentary (feature film) | NAMED (film) | PIB 1998; Chengappa, "Weapons of Peace" (2000) | 3 |
| ~89% | Kuku FM audiobook used "during the research of this video"; 2.3M paid subscribers | sponsor read | founder/official statement (sponsor) | NAMED | Kuku FM | 1s |
| ~92-95% | study list: documents on 1962, 1965, 1971 wars; on US and China support for Pakistan; a nuclear scientist's article on Pokhran | named generally | book (documents) | VAGUE | likely K. Santhanam or R. Chidambaram accounts (lead) | 3 |

**B. Unsourced load-bearing numbers**
- "3 million Bengalis killed" (the moral stakes of 1971).
- "43,000 sq km lost" (the China threat).
- The Soviet fleet make-up (the rescue twist).

**C. Research moves**
- Chronology built from archival news clips and popular history.
- Named quotes from archives (Bhabha's 18 months, Bhutto's "eat grass").
- A newspaper cited for the biggest claim (NYT).
- A feature film and a sponsor audiobook used as sources.
- No document or declassified record named on air.

**D. Research path reconstruction**
1. Peg: nuclear-war fears (Ukraine, Taiwan) and the Pokhran anniversary.
2. Archival clips: Hiroshima, Nagasaki, the 1998 announcement.
3. Search "NPT 1968 India refused why".
4. 1962 and 1965 wars (encyclopaedic summaries).
5. Search "Homi Bhabha 18 months bomb", "Bhutto eat grass quote".
6. Search "Bhabha Shastri death January 1966".
7. 1971 war, Seventh Fleet, Soviet fleet (popular history).
8. Search "Nixon nuclear India 1971" (news).
9. Smiling Buddha 1974; 1995 CIA detection; Pokhran-II.
10. Watch "Parmanu"; listen to the sponsor audiobook.
11. Pick study documents.

**E. Suspect claims**
1. (TOP) "Nixon actually considered dropping a nuclear bomb in India... the New York Times itself": I know of no such NYT report; the Seventh Fleet deployment is documented, a nuclear-strike plan is not (recall). Error: misattributed / unverified. Check: NYT TimesMachine search "Nixon India nuclear 1971"; FRUS 1969-1976 Volume XI.
2. (TOP) The deaths of Bhabha and Shastri are called "suspicious" as fact, twice [~43%, ~94%]. Error: rumour as fact. Check: official causes (Shastri: heart attack in Tashkent; Bhabha: Air India 101 crash on Mont Blanc); say "theories exist" if used at all.
3. (TOP) "The Pakistani army killed 3 million bengalis": contested; scholarly estimates run from about 300,000 to 3 million (recall). Error: contested number as fact. Check: Bangladesh government figure vs academic studies.
4. Bhutto called "the then president of Pakistan" in 1965: he was foreign minister. Error: wrong title.
5. "Finally Bangladesh got its independence in March 1971" after the December war: the liberation was 16 Dec 1971 (the declaration was 26 March). Error: date.
6. "Durabji Tata actively financed research": Sir Dorabji Tata died in 1932; funds came from the Sir Dorabji Tata Trust and J.R.D. Tata (recall). Error: misattribution.
7. "1940s India when World War I just ended": World War II. Slip.
8. The Soviet fleet as "the reason why the Britain Americans backed out": contested causal claim. Check: naval historians.
9. A feature film (Parmanu) as a source for operational detail. Error: weak source.
10. "It was quite obvious and true that Pakistan was being supported by China or U.S" [~81%]: an "or" inside a "true" claim. Error: hedged assertion presented as fact.

**F. Story bank**
- Real incidents: Vajpayee's 11 May 1998 announcement (hook, ~1%); Hiroshima and Nagasaki (~15%); 1962 war (~30%); Bhabha's 18-month claim (~40%); Bhutto's "eat grass" vow (~41%); two deaths in January 1966 (~43%); 1971: Seventh Fleet vs Soviet fleet (~53-56%); Smiling Buddha 1974 (~60%); 1995 CIA detection (~71%); Pokhran-II teams dodging US satellites (~76%).
- Analogies: the NPT as a "big boys" club that keeps others out [~25%].
- Worked examples: none numeric.
- Twists and knots: "how did India get past the superpowers?" opens ~11%, closes ~80%; repeated "but shockingly" setbacks (1966 deaths, Emergency, 1995 detection) reset the tension.
- Emotion: "it takes guts" [~94%]; share "as a tribute" [~98%].

**G. Language bank**
- "Yes you heard that right" [~6%]
- "not taught in schools and colleges" [~10%]
- "all the big boys have nuclear bombs" [~25%]
- "nobody gives a fish about Justice" [~26%] (caption word as written)
- "it's not me who's saying this" [~57%]
- "the rest as we saw in the parmanu movie" [~76%]
- "it takes guts" [~94%]

**H. What a copycat would miss**
A relay of heroes with a setback between each (deaths, Emergency, CIA detection) gives a long chronology the shape of a thriller.

**I. Loophole and fix**
Emotion beats evidence: a film, rumours and an unverified newspaper claim. Rule: history videos anchor every key claim to a declassified record, an official document or a named historian; rumours are labelled "claim" and never used as twists.

---

### 199. How Sikkim's GENIUS strategy turned it into the fastest growing state in India?: Case Study (KDsGPYETAd4, ~Jan-Feb 2023 (I), 20:15, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~2% | Sikkim won an FAO "Oscar for best policies" | news clip | multilateral | VAGUE | FAO / World Future Council Future Policy Award 2018 | 2 |
| ~4% | per capita NSDP: Sikkim Rs 4.2 lakh, Gujarat 2.12, Maharashtra 1.9 | none | govt statistic (implied) | NONE | MoSPI; RBI Handbook of Statistics on Indian States | 3 |
| ~5% | 2004-2012 GSDP growth: Maharashtra 435%, Gujarat 654%, Sikkim 1,670% | none | none | NONE | MoSPI GSDP series (lead) | 3 |
| ~8-9% | 100% organic in 2016; Punjab output +150%, Sikkim +250% since 2003 | clip + narration | none | NONE | Sikkim Agriculture Department (lead) | 3 |
| ~15% | 1960s wheat aid; "3 million died from Hunger" (reused clip) | documentary clip | documentary | VAGUE | clip origin unknown | 3 |
| ~17% | food grain output +30% in 1967 | "this graph" | govt statistic (implied) | NONE | Ministry of Agriculture time series | 3 |
| ~23% | only 0.1% of pesticide reaches its target | "the study showed" | academic paper | VAGUE | Pimentel (1995), J. Agricultural and Environmental Ethics | 3 |
| ~25% | pesticide-exposed farmers have 70% higher Parkinson's risk | "a study found" | academic paper | VAGUE | Ascherio et al. (2006), Annals of Neurology | 3 |
| ~31% | 24 Feb 2003: CM Pawan Chamling's assembly declaration | archival clip | documentary | NAMED | Sikkim Legislative Assembly records | 2 |
| ~36% | yields drop 20-50% on conversion; 3 years to convert | none | none | NONE | NPOP standards (APEDA); yield meta-analyses (Seufert et al. 2012) | 3 |
| ~38-54% | corn study: costs Rs 30,299 vs 21,655/acre; returns 41,436 vs 27,697; profit 11,136 vs 4,614; price Rs 2,100 vs 1,200 per quintal; yield -10.41%, profit +141.33% | "we found a comprehensive study that was conducted in Andhra Pradesh" | academic paper | VAGUE (no author, no year) | an Indian agricultural-economics paper (lead); prices paid by the NGO Sahaja Samrudha | 2 |
| ~56-60% | fertiliser imports stopped 2004; subsidy cut 10% a year; 2014 ban; 2018 ban on non-organic produce imports; compost subsidies | none | budget/scheme document (implied) | NONE | Sikkim Organic Mission documents; FAO Future Policy Award case study | 3 |
| ~63% | fine up to Rs 1 lakh or 3 months in jail | "under the state's law" | law/act | VAGUE | Sikkim Agricultural, Horticultural Input and Livestock Feed Regulatory Act 2014 | 2 |
| ~64% | certification Rs 8,400 a hectare; state spent Rs 66 cr | none | none | NONE | Sikkim Organic Mission (lead) | 3 |
| ~65% | output 200,000 t (2003) -> 700,000 t (2016) | none | none | NONE | Sikkim Agriculture Department (lead) | 3 |
| ~77% | APEDA ran buyer-seller meets | named body | founder/official statement (APEDA) | NAMED | apeda.gov.in | 2 |
| ~79% | Northeast agri exports +85.34% in 6 years; $2.52M (2016-17) -> $17.2M (2021-22) | none | govt statistic (implied) | NONE | PIB, Ministry of Commerce release, 2022 | 3 |
| ~80-82% | Sikkim GSDP CAGR 12.66% (2015-16 to 2020-21); poverty -22 [points]; agri GDP +26% vs Punjab 13%; 66,000 families | none | govt statistic (implied) | NONE | MoSPI; Planning Commission (Tendulkar) poverty estimates | 3 |
| ~95% | study list: the research paper; Sikkim sources; a book (title unclear) | named generally | book | VAGUE | lead | 3 |

**B. Unsourced load-bearing numbers**
- Hook: the per-capita and growth comparisons (1,670% vs 435-654%).
- The production jump (200,000 -> 700,000 t, "+250%").
- Payoff stats (exports, GSDP CAGR, poverty fall).

**C. Research moves**
- One academic cost-benefit table as the backbone, walked through line by line and scaled to 500 acres.
- State law and scheme documents (bans, penalties, certification).
- Reused Green Revolution clip block (shared with #193).
- Two named-ish studies on pesticides (target rate, Parkinson's).
- Outcome stats from government releases.

**D. Research path reconstruction**
1. Peg: Sikkim as the first fully organic state (FAO award clip).
2. MoSPI per-capita NSDP and growth by state.
3. Green Revolution background (reuse).
4. Search "pesticides only 0.1% reach target", "pesticide Parkinson's risk study".
5. Search "Sikkim organic mission 2003 declaration".
6. Search "organic vs conventional farming cost benefit study India" (finds the corn paper).
7. Sikkim Organic Mission documents: phases, bans, certification cost.
8. Sikkim regulatory act 2014 for penalties.
9. APEDA and PIB for exports.
10. MoSPI / Planning Commission for GSDP and poverty.
11. Pick the reading list.

**E. Suspect claims**
1. (TOP) Title and hook: Sikkim's growth is "primarily" due to organic farming. Agriculture is a small part of Sikkim's GSDP; the surge came mostly from hydropower and manufacturing (pharma units with tax breaks) (recall). Error: misattributed cause. Check: MoSPI sector-wise GSDP for Sikkim; Sikkim Economic Survey.
2. (TOP) The backbone study is one corn study from Andhra Pradesh with prices from one NGO buyer. Sikkim's hill crops (cardamom, ginger, maize) and markets differ, and there is no evidence Sikkim's government used this study ("this is the kind of Economics that the government of Sikkim explained to the farmers" [~54%]). Error: out-of-context study + invented link. Check: find the paper and its date; Sikkim farm-income surveys.
3. (TOP) The export figures are for the whole Northeast region, not Sikkim, and $2.52M -> $17.2M is a rise of about 580%, not 85.34% (E; the PIB line itself looks inconsistent, recall). Error: region vs state + arithmetic. Check: PIB 2022 release text.
4. Table maths: 27,697 - 21,655 = 6,042, not the 4,614 profit used; 15,698 / 21,655 = 72.5%, not 68.01% (E). Possible caption error or a different cost concept in the paper.
5. "250 percent in a span of just 10 years" for 2003-2016 (13 years). Error: wrong span.
6. Poverty fall 2004-2012 credited to a policy that finished in 2016. Error: correlation as cause.
7. One-sided: no mention of reported yield falls, farmer complaints, or produce imports from neighbouring states. Gap.
8. The reused "3 million died from hunger in the 1960s" clip (also #193). Error: unverified clip reused.

**F. Story bank**
- Real incidents: FAO Future Policy Award (hook, ~2%); Chamling's 2003 assembly declaration (~31%); the 2014 chemical ban with jail penalty (~57%, ~63%); the "Sikkim Organic" umbrella brand (~71%); Kisan Bazaar with no middlemen (~74%); APEDA buyer-seller meets with foreign importers (~77%).
- Analogies: the fertiliser vicious cycle [~26-30%] paired with the organic virtuous cycle [~83-85%] (exact pairing); exports as "the Golden Goose" [~68%].
- Worked examples: the per-acre table scaled to 500 acres: Rs 55.68 lakh vs Rs 23.07 lakh, a Rs 32.61 lakh gap (multiplication correct, E) [~51%].
- Twists and knots: "why would a farmer accept 20-50% lower yields?" opens ~36%, closes ~54%; "who will buy at double the price?" opens ~67%, closes ~79%.
- Emotion: early share request "if you love the story" [~10%].

**G. Language bank**
- "you will be shocked to know" [~3%]
- "for the next 50 freaking years" [~18%]
- "the perfect recipe for a catastrophe" [~30%]
- "this is why ladies and gentlemen" [~43%]
- "who is going to buy these products" [~67%]
- "the Golden Goose of Sikkim" [~68%]
- "it will blow your mind" [~68%]

**H. What a copycat would miss**
A vicious cycle paired with a virtuous cycle, plus the objection "who will pay double?", gives a policy story suspense and a clean payoff.

**I. Loophole and fix**
The headline cause and the export number are not about Sikkim's organic policy at all. Rule: before crediting a policy with growth, check the sector split of GSDP; never present region data as state data; use studies from the same place and crop.

---

### 200. How Vajpayee's MASTERSTROKE saved the Indian economy? : National Pension Scheme case study (2nIRHB3FtOc, ~Jan 2023 (I), 15:21, views n/a)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| ~6%, ~37% | pensions as % of own tax revenue: UP 36.49, Bihar 58.9, HP 79.93, Gujarat 15.33, Maharashtra 12.98, Telangana 11.8, Punjab 34.24, Assam 40.04 | "this chart" | central bank (implied) | VAGUE | RBI "State Finances: A Study of Budgets" 2022-23 | 2 |
| ~9% | Rajasthan and Chhattisgarh went back to OPS | none | news outlet (implied) | NONE | state government orders, 2022 | 3 |
| ~22% | 69 lakh pensioners in 2021 | none | govt statistic (implied) | NONE | Department of Pension and Pensioners' Welfare (lead) | 3 |
| ~27-28% | pension bill: Centre Rs 3,272 cr (1991) -> Rs 1.9 lakh cr (58x); states Rs 3,131 cr -> Rs 3.86 lakh cr (125x) | none (ThePrint implied) | news outlet | NONE | ThePrint article (2023) using RBI data | 3 |
| ~29% | Rajasthan: Rs 23,000 cr pensions + Rs 60,293 cr salaries = 56% of own revenue | "according to the print" | news outlet | NAMED | ThePrint (2023) | 2 |
| ~41% | central transfers are 42.7% (Punjab), 52.1% (UP), 75% (Bihar) of revenue | "this chart published by RBI" | central bank | NAMED | RBI State Finances 2022-23 | 1 |
| ~47% | NPS: 10% employee + 10% employer; fund managers listed | none | budget/scheme document (implied) | NONE | PFRDA (pfrda.org.in) | 3 |
| ~51-52% | 60% lump sum; the other 40% "will stay in the market" at 10% | none | own calculation | NAMED (self) | PFRDA exit regulations | own |
| ~58% | 5-year returns: corporate bonds 9-11%, govt 10-11%, equity 13-16% | none | regulator (implied NPS Trust) | NONE | NPS Trust returns (npstrust.org.in) | 3 |
| ~65-66% | subscribers on 31 Oct 2022: Centre 23.3 lakh, states 59.0 lakh, corporate 15.9 lakh, unorganised 25.5 lakh; AUM Rs 7,94,870 cr | none | regulator (implied PFRDA) | NONE | PFRDA monthly NPS statistics, Oct 2022 | 3 |
| ~70% | "Punjab alone has 8.5 million government employees" | none | none | NONE | Punjab Finance Department (lead) | 3 |
| ~85-93% | IDFC First: 6.25% vs 3-3.5%; Rs 1,02,796 vs Rs 60,832 on Rs 20 lakh; zero fees on 28 services | sponsor read | founder/official statement (sponsor) | NAMED | IDFC First rate card | 1s |
| ~94-96% | study list: an RBI document, a ThePrint article, an NPS document | named | central bank | NAMED | rbi.org.in; theprint.in; pfrda.org.in | 1 |

**B. Unsourced load-bearing numbers**
- "8.5 million government employees in Punjab" (the "why politicians push OPS" argument).
- The NPS subscriber and AUM figures (true-looking, unnamed).
- The 58x and 125x pension-bill growth (from ThePrint, not named at that point).

**C. Research moves**
- Read RBI State Finances (named; charts on pensions and transfers).
- A named news analysis (ThePrint) as the second anchor.
- Same persona run through both schemes.
- Regulator data on NPS (subscribers, AUM).
- Meta argument about why complex downsides lose to simple upsides.

**D. Research path reconstruction**
1. Peg: OPS revival promises (Rajasthan, Chhattisgarh, HP) (news).
2. RBI State Finances 2022-23: pension share of own tax revenue; central transfers share.
3. Search "pension bill 1991 vs 2021 states" (ThePrint).
4. Rajasthan budget: salaries and pensions.
5. Search "how OPS works dearness allowance" (government pages).
6. PFRDA: NPS rules, fund managers, subscriber data.
7. NPS Trust returns.
8. Build the Ansh Mehra persona for both schemes.
9. Write the "accounting illusion" twist.
10. Sponsor segue to savings.

**E. Suspect claims**
1. (TOP) NPS exit: the 40% must buy an annuity from an insurer (annuity rates were about 5.5-7%), it does not "stay in the market" earning 10% (recall). Error: wrong mechanism, inflated pension. Check: PFRDA (Exits and Withdrawals) Regulations 2015.
2. (TOP) Rajasthan's "56%" adds salaries and pensions, then the video says the "10 lakh families" of pensioners "preempt 56 percent". Error: conflation. Check: ThePrint article; Rajasthan budget 2022-23.
3. (TOP) Pensions as a share of own tax revenue (a small base in poorer states) is used to say "more money is being paid as pensions than for the actual development". Error: shock denominator; total revenue receipts or total spending is the fair base. Check: RBI State Finances, pensions as % of revenue receipts.
4. "Punjab alone has 8.5 million government employees": off by an order of magnitude (it is in lakhs, recall). Error: wrong number (possible script error).
5. Employer contribution "10%": the Centre raised its NPS share to 14% from April 2019 (recall). Error: outdated.
6. "Mini Sri Lankas": a state cannot run out of foreign currency or default abroad like a country. Error: leaky analogy.
7. Dependence on central transfers is framed as caused by pensions; poorer states rely on Finance Commission devolution by design. Error: correlation as cause.
8. "21,000 rupees x 10 lakh = 2,500 crores per month" only works with Rs 25,000 (E). Possible caption error.
9. Later events to verify (X in Layer 2): the Unified Pension Scheme announced Aug 2024 (an assured 50% pension) partly undercuts the "masterstroke" framing (recall).

**F. Story bank**
- Real incidents: Rajasthan and Chhattisgarh going back to OPS (hook, ~9%); the 1991 vs 2021 pension bill (~27%); the "15-minute video" meta point (~74%).
- Analogies: NPS as a government-monitored portfolio management service [~49%] (fair); states as "mini Sri Lankas" [~43%] (leaky).
- Worked examples: Ansh Mehra's OPS pension = 50% of Rs 50,000 + 4% DA = Rs 26,000 (correct, E) [~16-21%]; 10 lakh pensioners x Rs 25,000 = Rs 2,500 cr a month [~24%]; NPS corpus Rs 2 cr -> Rs 1.2 cr lump sum + Rs 80 lakh earning Rs 8 lakh a year [~51%].
- Twists and knots: "if OPS is bad, why do politicians push it?" opens ~68%, closes ~82% (the first-years accounting illusion and the 20-year lag).
- Emotion: "share this video... to educate the citizens" [~13%].

**G. Language bank**
- "making ridiculous promises" [~3%]
- "let's try to understand this using a story" [~15%]
- "mini SRI lankas of our country" [~43%]
- "all thanks to welfarism" [~43%]
- "taking a 15 minutes YouTube video" [~74%]
- "keep an eye on the state's finance" [~84%]

**H. What a copycat would miss**
The same named person runs through both schemes, and the accounting-illusion twist (going back to OPS makes budgets look better for a few years) explains why a bad policy can win votes.

**I. Loophole and fix**
Scheme mechanics are simplified into a wrong promise, and denominators are chosen to shock. Rule: scheme explainers quote the scheme's own rule book for every mechanic (exit, annuity, contribution rates, as of the current year), and every ratio uses the fairest denominator with the alternative noted.

---
## Batch summary (videos 181 to 200)

### 1. Source-type table

338 ledger rows across 20 videos (10 to 22 rows per video), counted by script from the tables above (E). When a row's attribution is NONE, the "source type" is my reading of where the number most likely came from (86 rows carry "(implied)").

| source type | rows | what it mostly is in this batch |
|---|---|---|
| none | 88 | numbers spoken with no source and no clear home |
| news outlet | 49 | TV news clips in montages; outlets almost never named |
| founder/official statement | 31 | 11 sponsor reads; company and founder claims; leaders' clips; govt agencies (Invest India, APEDA) |
| govt statistic | 28 | NCRB, CGWB, MoSPI, BLS, USGS, GSI, DPIIT (mostly unnamed) |
| company filing | 20 | annual reports, DRHP, 10-K, operating updates (mostly implied) |
| central bank | 15 | RBI State Finances, Fed, PBoC, SNB |
| interview/podcast | 13 | the #181 founder interview, two guest creators, archive interviews (#198) |
| budget/scheme document | 12 | Union Budget 2023-24, Karnataka Startup Policy, OMM, NPS, ISA brochure |
| academic paper | 11 | GPT theory, Rantanen 2022, pesticide studies, the corn study (#199) |
| own calculation | 9 | EMIs, voyage costs, combo margins |
| multilateral | 8 | IFC, World Bank solar atlas, IRENA via OWID, FAO |
| documentary | 8 | archival clips; one feature film (Parmanu) |
| consultancy/broker report | 7 | Bloomberg/BNEF, CDS data, startup trackers |
| think tank | 6 | Our World in Data charts, Moody's estimates |
| book | 6 | popular histories, adoption theory |
| own earlier video | 6 | callbacks used as the source (extension to the list) |
| law/act | 5 | FRBM, GST compensation act, IBC, UNCLOS, Sikkim input act (extension) |
| regulator | 4 | FINMA, FDIC, PFRDA |
| personal experience | 3 | own AI use, own MacBook, own STAR-centre search |
| parliament answer | 3 | 15th Finance Commission report, Standing Committee on Finance |
| industry body | 2 | IATA, China Index Academy |
| court/judgment | 2 | NCLT filing, P&W arbitration |
| field visit/vox pop | 1 | #183 interviews with solar entrepreneurs |
| survey/poll | 1 | NFHS-5 |
| audit (CAG), wire, magazine, social media, Wikipedia | 0 | never named in this batch |

**Attribution:** NONE 184 rows (54%), VAGUE 89 (26%), NAMED 65 (19%) (E).
- Of the 65 NAMED rows, 11 are sponsor reads and 20 are the channel itself (own maths, own checks, own earlier videos) or the #181 founder. Only 34 NAMED rows point to an outside source.
- Only 19 rows are both NAMED and tier 1 primary. Six of those are in one video (#188). Eleven videos have zero NAMED primary sources: #181, #184, #185, #186, #189, #190, #191, #192, #193, #198, #199 (E).

**Tier:** tier 3 = 200 rows (59%), tier 2 = 71 (21%), tier 1s (self-reported) = 30 (9%), tier 1 = 24 (7%), own = 13 (4%) (E).

### 2. Top named sources (named 2+ times, or very important once)

| source | named in | used for | real home |
|---|---|---|---|
| RBI "State Finances: A Study of Budgets" | #188 (3x), #200 (2x) | state debt, interest, social spend, pensions, central transfers | rbi.org.in, Publications |
| IFC MSME finance reports (2012, 2018) | #182 (2x, once misheard "IFSC") | MSME credit gap, share with no formal finance | ifc.org |
| Parliamentary Standing Committee on Finance | #196 | MSME credit gap Rs 20-25 trillion (cross-checks #182's $300B) | loksabha.nic.in committee reports |
| USGS | #195 (CARA 2008, named), #197 (MCS 2020, implied) | Arctic resources; lithium by country | pubs.usgs.gov |
| Geological Survey of India / Ministry of Mines | #197 | J&K lithium (G3 inferred resource) | PIB release, 9 Feb 2023 |
| Union Budget 2023-24 speech | #197, #196 (sponsor) | customs, VGF, FAME, capex | indiabudget.gov.in |
| IATA | #187 | airline net margins | iata.org industry outlook |
| BLS | #194 | US CPI | bls.gov |
| NFHS-5 | #188 | institutional deliveries | rchiips.org/nfhs |
| DPIIT ease-of-doing-business (BRAP) | #188 | state rankings | eodb.dpiit.gov.in |
| 15th Finance Commission | #188 | state debt targets | fincomindia.nic.in |
| ThePrint | #200 (2x) | pension and salary bill | theprint.in |
| Bloomberg / BNEF | #190 | EV 5% tipping point | about.bnef.com |
| ISA brochure, Invest India | #183 | STAR centres; global grid | isolaralliance.org; investindia.gov.in |
| OCEN site, Lendingkart blog | #182 | study materials | ocen.dev; lendingkart.com |
| Company sources (Go First balance sheet, Tata Tech case studies, Credit Suisse annual reports, SVB disclosure, Paytm updates) | #187, #190, #192, #194, #196 | financials and claims | company IR pages, SEC EDGAR, BSE/NSE |
| Own earlier Think School videos | #184, #186, #188, #189, #191, #192, #193, #195 | background modules (Evergrande, Israel, Gujarat, GST, Jamsetji, RBI, reserve currency, Sikkim, BRI) | channel archive |
| Kuku FM audiobooks (sponsor) | #190, #198 | said aloud as "research" | sponsor app |
| The New York Times | #198 | the Nixon nuclear claim (unverified) | NYT archive |
| A feature film (Parmanu) | #198 | Pokhran-II operation detail | none (fiction) |

### 3. Research-move table

| research move | videos | ids |
|---|---|---|
| TV news-clip montage as cold open and as mid-video "evidence" | 19 | all except #181 (founder audio instead) |
| Study materials list at the end | 17 | all except #181, #186, #196 |
| Own maths said aloud (persona, toy firm, unit or voyage maths) | 13 | 181, 182, 184, 185, 187, 188, 191, 192, 194, 195, 196, 199, 200 |
| Official government, central bank or regulator data | 10 | 183, 185, 188, 193, 194, 195, 196, 197, 199, 200 |
| Maps and charts on screen as evidence | 9 | 183, 184, 185, 189, 191, 192, 193, 195, 200 |
| Benchmarking (legal limit, peer, famous yardstick) | 9 | 184, 185, 186, 188, 190, 193, 195, 199, 200 |
| Callback to an own earlier episode | 8 | 184, 186, 188, 189, 191, 192, 193, 195 |
| Borrowed management or economics framework | 7 | 181, 182, 184, 187, 188, 189, 196 |
| Analogue precedent (other country or era) | 7 | 184, 185, 186, 187, 189, 191, 193 |
| Policy or law document read | 7 | 186, 187, 188, 193, 197, 199, 200 |
| Timeline built from news archives | 6 | 186, 187, 192, 196, 198, 199 |
| Company filing or offer document read | 5 | 187, 190, 192, 194, 196 |
| Skepticism or hype-check block | 5 | 183, 187, 190, 196, 197 |
| Academic study as evidence | 4 | 185, 189, 195, 199 |
| Personal experience as evidence | 4 | 189, 191, 193, 196 |
| Reused explainer module or clip block | 4 | 191 and 194 (Mr Jackson); 193 and 199 (Green Revolution clips) |
| "Skip to this timestamp" modular explainers | 3 | 188, 192, 194 |
| Guest expert | 2 | 193 (lifestyle creator), 194 (finance creator) |
| Sponsor product named as research | 2 | 190, 198 |
| Founder interview / exclusive access | 1 | 181 |
| Field interviews and an on-the-ground existence check | 1 | 183 |

### 4. Error-pattern table

| error type | videos | ids |
|---|---|---|
| Mixed definitions (assets vs deposits, resources vs reserves, ore vs contained metal, liabilities vs debt, energy vs capacity, distributor vs lender, national vs state target) | 13 | 181, 183, 184, 185, 187, 188, 191, 192, 193, 194, 195, 196, 197 |
| Wrong or outdated date / time frame | 12 | 183, 184, 187, 188, 193, 194, 195, 196, 197, 198, 199, 200 |
| Internal inconsistency (two numbers for one thing, broken arithmetic) | 11 | 181, 182, 185, 186, 187, 189, 191, 192, 194, 199, 200 |
| Overstated or stretched | 9 | 181, 183, 185, 186, 187, 189, 193, 195, 197 |
| Correlation as cause, wrong cause, causal reversal | 9 | 183, 184, 187, 189, 191, 192, 198, 199, 200 |
| Misattribution (wrong body, law, person, outlet) | 7 | 182, 186, 188, 189, 190, 193, 198 |
| Factual slip (geography, name, title) | 7 | 183, 185, 186, 189, 195, 197, 198 |
| Missing load-bearing fact or risk | 8 | 184, 186, 187, 192, 194, 195, 196, 199 |
| Cherry-picked comparison or one-sided model | 6 | 184, 190, 191, 195, 199, 200 |
| Rumour or unverified clip presented as fact | 6 | 182, 191, 193, 196, 198, 199 |
| Sponsor or company self-report used as evidence | 6 | 181, 183, 190, 193, 196, 198 |
| Wrong legal or market mechanism (a foreign model applied) | 5 | 187 (Chapter 11 for IBC), 188 (IGST), 191 (US fixed mortgages, ECB), 194 (Fed lending, "repo"), 200 (NPS annuity) |
| Possible caption errors (not counted as channel errors) | 6 | 182 (882 trillion), 189 (year "1080"), 191 ($564, $1,160, "500 billion"), 197 (FAME figure), 199 (table), 200 (Rs 21,000) |

**Cross-video patterns (E):**
- The same causal reversal appears twice: "Biden spoke, so Saudi cut output" (#183, #187).
- The reused Mr Jackson module drifted: correct EMIs in #191, wrong EMIs and a broken difference in #194.
- The same unverified Green Revolution clip ("3 million died from hunger in the 1960s") runs in #193 and #199.
- Sponsor claims change between reads: GrowthSchool "500,000" learners (#185, #187) vs "3.5 lakh" (#195); "LinkedIn's top startup" (#195) vs "ninth best" (#197); Kuku FM "2.5 million" (#190) vs "2.3 million" (#198) paid users.
- A good cross-check exists: the MSME credit gap is "$300B" in #182 and "Rs 20-25 trillion" in #196, which roughly agree.
- The presenter's friend "Ansh Mehra" (#189) is reused as the persona in #200.
- Contrarian theses that later outcomes may have overturned (all to verify in Layer 2, X): Go First liquidation ordered Jan 2025 (#187); RBI action on Paytm Payments Bank Jan 2024 (#196); J&K lithium block auction annulled 2024 (#197); Unified Pension Scheme Aug 2024 (#200).

**Layer 2 priority queue (most load-bearing checks):**
1. #181: Chai Sutta Bar revenue vs MCA filings; cups per day.
2. #183: IRENA solar cost series period (2010-2019?); 1973 oil price in money of the day.
3. #184: India's FY23 exports vs imports with China; cause of the Henan bank freeze.
4. #185: US debt/GDP 2023 (IMF, FRED); Treasury yields after the Aug 2011 downgrade.
5. #186: Bengaluru IT jobs and exports (NASSCOM, Karnataka IT dept); who created STPI.
6. #187: IBC control model vs Chapter 11; Go First total liabilities vs debt; grounding series; outcome.
7. #188: source of the 25% debt ceiling; BRAP 2020 categories vs rank; NEP and NHP targets.
8. #189: Barnes and Noble vs Borders; UPS ORION timeline and savings.
9. #190: Tata Tech DRHP period comparison; peer current ratios.
10. #191: M1 redefinition (May 2020); US mortgage rates Apr 2022 and Jan 2023; euro vs dollar 2022.
11. #192: Credit Suisse 2005 total assets vs deposits; CET1 ratio 2022; TCS BFSI share.
12. #193: ragi MSP 2017-18 and 2020-21; calcium by millet type.
13. #194: SVB deposit cost by year; funding mix; the run timeline.
14. #195: USGS undiscovered vs proved reserves; NSR cargo target year.
15. #197: Ministry of Mines wording (G3, tonnage); USGS lithium resources by country.
16. #198: NYT and the Nixon nuclear claim; 1971 death-toll range.
17. #199: Sikkim GSDP by sector; PIB Northeast export release.
18. #200: PFRDA annuity rule; Centre's NPS contribution rate; Punjab staff count.

### 5. Best of the batch

**Best 10 analogies**
1. Parents buy a smartphone only because their Nokia is gone -> the late majority (#189).
2. India's free left turn vs the US free right turn -> why UPS avoids left turns (#189).
3. Held-to-maturity bonds are like a fixed deposit you can only break at a cost (#194).
4. A CDS is insurance on one bond unit; the insurer wins on probability like any insurer (#192).
5. 100 different screws vs one screw -> tool harmonisation (#190).
6. A small tailor has no rent or staff; a chai store does -> why chai alone cannot pay the bills (#181).
7. Apple's iPhone, iMessage and the next iPhone -> Paytm's QR, soundbox and loans (#196).
8. Oil was black gold; lithium is white gold (#197).
9. A T-shirt company with unsold stock stops ordering from its Chinese vendor -> FDI and exports collapse (#184).
10. The fertiliser vicious cycle paired with the organic virtuous cycle (#199); runner-up: the rice-wheat "saviour" that became a villain (#193).

**Best 10 real incidents**
1. Rent next to a Chai Sutta Bar store doubled in one year at Mira Road East (#181).
2. The presenter searched for ISA "STAR centres" in India and found none; most solar entrepreneurs had never heard of the scheme (#183).
3. Henan depositors protesting frozen bank accounts (#184, with the cause caveat).
4. UPS's no-left-turn routing (#189).
5. Credit Suisse's 2014 guilty plea and the 2019 spying on its own executives (#192).
6. SVB's surprise 8 March 2023 bond sale and capital raise, then VCs telling startups to pull money (#194).
7. The Ever Given blocking the Suez Canal, March 2021 (#195).
8. Bhabha's "bomb in 18 months" claim and Bhutto's "we will eat grass" vow (#198).
9. The Pokhran-II team hiding preparations from US satellites (#198).
10. Sikkim's 2003 assembly declaration, then the 2014 chemical ban with fines and jail (#199). Runner-up: Jamsetji Tata placing his mill in Nagpur to use the railways (#189).

**Best 15 phrases (short connectors and turn words, never whole lines)**
1. "Now, the question over here is" (#181, ~44%)
2. "If this is very very clear to you" (#181, ~53%; in most videos)
3. "let me break this down in simple terms" (#181, ~25%)
4. "we live in a country of contradictions" (#182, ~2%)
5. "most people will say bro" (#182, ~6%)
6. "I repeat they purchase in cash" (#182, ~26%)
7. "although I do not agree with this" (#183, ~14%)
8. "not one not two but three crisis" (#184, ~3%)
9. "Yes, you heard that right." (#184, ~18%; #198, ~6%)
10. "please skip to this timestamp" (#188, ~40%)
11. "it did both" (#189, ~37%)
12. "the final nail in the coffin" (#192, ~43%)
13. "even a 15 year old" (#192, ~47%)
14. "having lithium and using lithium" (#197, ~67%)
15. "most people including myself were looking down" (#196, ~7%)

### 6. Rules this batch proves

**5 rules for the research skill**
1. **Reconcile self-reported numbers.** Every founder, company or sponsor number gets a filing check (MCA, DRHP, 10-K, exchange filing) and a top-down sanity check, and is voiced as "the company says". Evidence: #181 (revenue fits neither system sales nor company take), #190 (marketing case studies), #196 (unnamed device report), sponsor stats that change between #185, #195, #197.
2. **Same category, same period, same series.** Compare reserves with reserves, ore with ore, assets with assets, sales share with sales share; state the period of every chart; keep one named series per ratio in the whole script. Evidence: #192 (assets called deposits), #195 (resources vs proved reserves), #197 (ore tonnage vs contained lithium), #187 (liabilities called debt), #185 (134% vs 113%), #190 (12 months vs 9 months).
3. **Date-stamp and refresh.** Any figure older than two years is refreshed or labelled "as of"; dated toy numbers must sit inside real ranges for that date. Evidence: #183 (2019 EXIM, a 2010-2019 cost series called three decades), #193 (2011 groundwater map), #197 (USGS 2020), #200 (10% vs 14% contribution), #191 and #194 (a 9.25% US mortgage dated Jan 2023).
4. **Check clips like script lines, and label rumours.** TV clips, viral stats, films and "reports say" lines go through the same check; rumours are called claims or cut. Evidence: #191 ("35% of all dollars"), #193 and #199 ("3 million died"), #182 ("882 trillion", "bribing"), #198 (NYT, "suspicious deaths", a feature film as a source).
5. **Use the rule book of the right jurisdiction, then test each causal link.** Legal, scheme and market mechanics come from the governing document of that country (IBC, PFRDA, CACP, US mortgage norms, ECB mandate); each link of a causal chain gets its own primary source, and contrarian theses get a base rate and a later-outcome check. Evidence: #187, #200, #193, #191, #194; causal errors in #183, #184, #199; later outcomes for #187, #196, #197.

**5 rules for the script skill**
1. **Paradox first, then the question list as contents.** Open on a paradox or a reversal ("bankruptcy is genius", "I was wrong about Paytm"), then speak 3 to 5 questions; the last one is lessons, India impact or study materials. Evidence: #181, #187, #191, #196, #197, and the question stack in all 20.
2. **One named persona, round numbers, maths said aloud, then the same persona again after the change.** Evidence: #182 (Ravi before and after OCEN), #200 (Ansh Mehra under OPS then NPS), #181 (one cup, one combo, one store), #191 (Mr Jackson). Lock verified numbers in a module library so reuse does not drift (#194).
3. **Localise every foreign idea with an Indian everyday anchor.** FD for held-to-maturity, exit load for lock-in, the free left turn, an HDFC home loan for state interest, an Indian local government in crores for China. Evidence: #194, #189, #188, #184.
4. **Build a skepticism beat before the end, and let the presenter disagree or admit a mistake.** Evidence: #183 (disagrees with the PM, then the STAR-centre check), #187 ("could also go wrong"), #190 (three risks), #196 (the confession), #197 ("well not really"). Cut tips the viewer cannot act on (#192's CDS tip).
5. **Use a chain or a cycle so each section causes the next, and signpost every turn.** Waves (#184), vicious vs virtuous cycles (#199), the melting-ice loop (#195), three phases (#194); turn words "Now the question over here is", "If this is very very clear to you", "but but but", plus one voiced objection ("most people will say bro") answered with data (#185, #189, #199).

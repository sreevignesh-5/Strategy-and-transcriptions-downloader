# Think School forensics: videos 141 to 160 (Layer 1 read)

- **What this is:** the Layer 1 forensic read of Think School videos 141 to 160, done for the channel-skills build (brief: `docs/skill_build_log/01_forensics_brief.md`; plan: `docs/skill_build_log/00_request_and_plan_2026-11-04.md`). Read 4 Nov 2026.
- **Input:** 20 English auto-caption transcripts (no timestamps), every word read. Earlier structure notes for the same videos: `channels/thinkschool/analysis_notes/batch_141-160.md`. This file does not repeat their structure analysis; it adds sources, research path, errors and the story bank.
- **Positions:** `[~N%]` is the position of the line inside the transcript text (character offset divided by length, computed by script), because these captions have no timestamps.
- **Views, likes, dates:** there is no Think School data file in the repo (no views, likes, comments or upload dates). Dates below are **approximate, inferred** from dates said on air (I). Numbering runs newest to oldest: #142 cites "the white paper video" (#143), #143 cites "the BJP report card" (#150), #144 cites Milky Mist (#147) and the BJP review (#150).
- **Tags:** E = evidence from the transcript. I = our inference. No web search was done in this layer. Where a claim is marked wrong or likely wrong, the basis is background knowledge and the "Check:" line gives the exact primary source for Layer 2 to confirm. Nothing here is an X (web-verified) fact yet.
- **Caption errors:** auto-captions mishear numbers ("99.5%" for 9.5%, "crystal" for CRISIL, "Ken" for The Ken). These are flagged as possible caption errors, not channel errors.
- **Source-type labels** follow the brief. A few extra labels are used where none fits: market data, law/regulation, party document, rating agency, tracker, sponsor claim, promo video.

---

### 141. Are Farmer demands BASELESS or is the govt exploiting the farmers? MSP Economic Case Study (Snx57b5p5VU, ~13-16 Feb 2024 (I), 19:03, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~1%] | Delhi police ban gatherings before farmers' march | news clip, outlet not shown | news outlet | NONE | wire copy, Feb 2024 (lead) | 2 |
| [~4%] | Rahul Gandhi halts his march to join protest | news clip | news outlet | NONE | news archive, Feb 2024 (lead) | 2 |
| [~26%] | FCI buys rice and wheat at MSP for PDS | none | govt statistic | NONE | FCI procurement data, fci.gov.in; DFPD annual report | 1 |
| [~28%] | MSP announced for 23 crops, mostly rice and wheat bought | none | govt statistic | NONE | CACP price policy reports, cacp.da.gov.in; PIB MSP releases | 1 |
| [~29%] | under 7% of farmers benefit from MSP | none | govt statistic | NONE | Shanta Kumar High Level Committee report 2015 ("6%") (lead); NSSO SAS 77th round (2019) | 1 |
| [~31%] | UP only 3.6% of farmers sell at MSP; Punjab nearly all | none | survey/poll | NONE | NSSO Situation Assessment Survey state tables (lead) | 1 |
| [~32%] | MSP set "for 20 crops twice a year" | news clip | news outlet | NONE | clashes with "23 crops" on air | 2 |
| [~34%] | CACP costs A2 and FL; MSP = 1.5 x (A2+FL) | "commission for agricultural cost and prices" | regulator | NAMED | CACP Kharif and Rabi price policy reports | 1 |
| [~39%] | C2 + 50% formula | "Swaminathan commission report" | budget/scheme document | NAMED | National Commission on Farmers reports 2004-06 (agriwelfare.gov.in) (lead) | 1 |
| [~48%] | C2+50% gives 9 to 40% higher MSP | "this chart" | own calculation | NONE | CACP per-crop C2 vs A2+FL cost tables (lead) | 2 |
| [~51%] | MSP would rise 25-30%, "economics doesn't speak" of it | clip of an unnamed expert | interview/podcast | NONE | TV debate, Feb 2024 (lead) | 3 |
| [~53%] | all-crop MSP law costs ₹40 lakh crore, 80% of budget, 6x defence | none | none | NONE | govt sources quoted in media (lead); Union Budget 2024-25 for denominators | 3 |
| [~54%] | 23 crops cost ~₹10 lakh crore = 1.4x defence, = capex | none | none | NONE | media estimates Feb 2024 (lead); Budget at a Glance 2024-25 | 3 |
| [~73%] | agriculture is 11% of exports | none | govt statistic | NONE | DGCI&S / Dept of Commerce; APEDA | 1 |
| [~78%] | 23 crops worth ₹15 lakh cr; 1/3 kept back; govt buys ₹4-5 lakh cr; private ₹5-6 lakh cr at 25% below MSP | "the critics point out" | think tank | VAGUE | farm economists' op-eds, Feb 2024 (lead) | 2 |
| [~84%] | 2019 corporate tax cut gave up ₹1.5 lakh crore | "the farmers say" | budget/scheme document | VAGUE | Ministry of Finance release, 20 Sep 2019 (₹1.45 lakh crore) | 1 |
| [~85%] | real cost to govt only ₹21,000 crore for 2023 | "a crystal study" (CRISIL, possible caption error) | consultancy/broker report | NAMED | CRISIL Market Intelligence and Analytics note, Feb 2024 (lead) | 2 |
| [~87%] | lakhs of tonnes of grain rotting in MP | news clip | news outlet | NONE | TV report, date unknown | 2 |
| [~88%] | India at 100th on the hunger index | same clip | news outlet | VAGUE | Global Hunger Index, globalhungerindex.org | 2 |

**B. Unsourced load-bearing numbers**
- ₹40 lakh crore (all crops) and ₹10 lakh crore (23 crops) [~53%]: the core of the "government's case". No author, no year.
- "Less than 7% of farmers" [~29%] and UP "3.6%" [~31%]: the problem statement.
- "9 to 40%" uplift from the C2 formula [~48%].
- The ₹15 lakh crore to ₹6.25 lakh crore chain [~78%], credited only to "the critics".

**C. Research moves**
- One toy price (₹3,000 MSP vs ₹2,000 cost and market) carried through both sides.
- Read CACP cost terms (A2, FL, C2) and the Swaminathan formula; built the Priya opportunity-cost example (own calculation).
- Made a large cost relatable with budget, defence and capex comparisons.
- Mirror-image lists: 5 government reasons vs 3 farmer counters (from news explainers and op-eds).
- One consultancy number (CRISIL) as the counter-anchor.
- Clips as proof (grain rotting, hunger rank).
- Anchor document: none single; CACP reports and the Swaminathan report anchor the concepts.

**D. Research path reconstruction**
1. News: "farmers protest Feb 2024 demands MSP legal guarantee" (wires, NDTV) for the demand list.
2. Explainers: "MSP calculation A2+FL C2" (CACP site, Indian Express Explained).
3. "Swaminathan commission C2 plus 50 percent".
4. "how many farmers benefit from MSP" (Shanta Kumar committee; NSSO SAS state shares).
5. "cost of legal MSP guarantee lakh crore" (news estimates).
6. Union Budget 2024-25 totals for defence and capex comparisons.
7. "CRISIL legal MSP cost 21,000 crore".
8. Counter-argument op-eds (price-floor logic, private buying below MSP).
9. Archive clips for grain wastage and hunger rank.
10. Script as two-sided case, end with "you decide".

**E. Suspect claims**
- (TOP) "₹40 lakh crore = 80% of budget, 6x defence" and "₹10 lakh crore = 1.4x defence, equal to capex" [~53%-54%]. Why suspect: no source; the two numbers measure different things (value of output vs fiscal cost); 10 / 6.2 is about 1.6x defence (2024-25 BE) and capex BE is ₹11.1 lakh crore. Type: unsourced; mixed definitions; arithmetic error. Check: query "legal MSP guarantee cost estimate lakh crore Feb 2024"; Budget at a Glance 2024-25 (indiabudget.gov.in).
- (TOP) Priya's land rent: "₹20,000" first, then "₹20,000 per month", giving ₹2.4 lakh a year for one acre [~41%-43%]. Why suspect: farm rent for one acre is usually tens of thousands of rupees a year, not a month. Type: unit/definition error. Check: CACP cost of cultivation, "rental value of owned land" per hectare.
- (TOP) "Less than 7% of farmers see any benefit" [~29%]. Why suspect: this is the Shanta Kumar committee figure (2015, based on 2012-13 data), a decade old. Type: outdated. Check: NSSO SAS 77th round report on sale at MSP.
- "still at the 100th spot on the hunger index" in a clip presented "as I speak today" [~87%-88%]. Why suspect: 100th was the 2017 rank; 2023 rank was 111th. Type: outdated. Check: globalhungerindex.org India page.
- Clip says MSP for "20 crops", narration says 23 [~32%]. Type: mixed definitions. Check: PIB MSP release (22 crops plus sugarcane FRP).
- "the government will have to decrease the MSP" to rock bottom [~60%]. Why suspect: MSP has never been cut by rule; it rises each year. Type: stretched claim.
- Farmers' "government becomes a monopoly and sells at a profit" [~95%] contradicts the earlier "government cannot sell at a profit" [~63%]; neither is tested. Type: internal inconsistency.

**F. Story bank**
- Incidents: Feb 2024 march and police ban [~1%] (hook, news peg); continuity with the 2020 protest [~2%]; Rahul Gandhi halting his march [~4%] (stakes); grain rotting in MP [~87%] (proof); 2019 corporate tax cut [~84%] (fairness counter).
- Analogies: government as "the saviour" of a safety net [~25%] (fair). No strong metaphor in this video (I).
- Worked examples: rice at ₹3,000 MSP vs ₹2,000 cost and market [~19%] (floor price); Priya with ₹2 lakh of equipment, FD at 5% and one acre [~41%] (opportunity cost; unit error); 500 vs 1,000 tons [~58%] (oversupply incentive); wheat at ₹5,000 vs world ₹4,000 [~73%] (export competitiveness).
- Knots: "why is the government not fulfilling demands" opens [~5%], closes with 5 reasons [~51%-77%]; "what is the counterargument" opens [~77%], closes [~97%]. No twist ending.
- Emotion and humour: "labeled as anti-national" [~3%]; "people like you and me will start protesting" [~64%].

**G. Language bank**
- "cut through the clutter" [~7%]
- "in simple words" [~19%]
- "if this is very very clear to you" [~38%]
- "now I know this sounds very complicated" [~41%]
- "long story short" [~48%]
- "you know how much money that is" [~53%]
- "well you tell me guys" [~62%]
- "this brings us to the next question" [~77%]
- "decide ... which side you want to favor" [~98%]
- "make YouTube happy" [~99%]

**H. What a copycat would miss:** the same toy price (₹3,000 vs ₹2,000) is reused in every argument on both sides, so the viewer can test each claim with one number in their head.

**I. Loophole and fix:** the three cost numbers that decide the debate (₹40 lakh crore, ₹10 lakh crore, ₹21,000 crore) are never sourced or reconciled, and they measure different things. **Rule:** when a debate turns on a cost estimate, show every estimate's author, year and what it measures (value of output vs net fiscal cost) in one table before taking a side.

---

### 142. How RBI saved India from a Banking Crisis? Economic Case Study (gaJR-aMqAnY, ~Feb 2024 (I, after the white paper video), 15:21, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~2%] | SVB and Signature Bank closures | clip of a US official | founder/official statement | NONE | White House remarks, 13 Mar 2023 (lead) | 1 |
| [~3%] | SBI up 20% from low; FY23 most profitable year for banks | news clips | news outlet | NONE | RBI Report on Trend and Progress of Banking 2022-23 | 2 |
| [~7%] | PNB crisis 2018 | news clip | news outlet | NONE | PNB exchange filing, Feb 2018 | 2 |
| [~14%] | 85 million will lose jobs to AI by 2025 (sponsor read) | "world economic Forum has estimated" | multilateral | NAMED | WEF Future of Jobs Report 2020 (85M displaced, 97M created) | 1 |
| [~22%] | research base of the episode | "research papers from the Columbia University and CSEP" | academic paper | NAMED | CSEP working paper on India's NPA cycle, csep.org (lead); Columbia paper (lead) | 1 |
| [~25%] | PSB NPAs 25% (1992), under 5% (2008), 15% (2018) | "this graph" | central bank | NONE | RBI Report on Trend and Progress of Banking; dbie.rbi.org.in | 1 |
| [~31%] | GDP per capita growth 27% (1980s), 16% (1990s), 67.2% (2000s) | "this graph" | multilateral | NONE | World Bank WDI, NY.GDP.PCAP.KD | 1 |
| [~34%] | promoter chased by bankers "waving chequebooks" | "according to the Center for social and economic progress" | think tank | NAMED | original: Raghuram Rajan's note to the Estimates Committee, Sep 2018 | 1 |
| [~35%] | bank credit ₹7.5T (2002), ₹15T (2005), ₹33T (2009); growth 15.2% to 31.4% | "this chart" | central bank | NONE | RBI Handbook of Statistics, SCB credit tables | 1 |
| [~41%] | loan classes: standard, substandard, doubtful, loss | "the RBI instructs banks" | regulator | NAMED | RBI Master Circular on IRAC norms | 1 |
| [~43%] | asset quality forbearance from Aug 2008 | none | regulator | NONE | RBI restructuring circular, 27 Aug 2008 | 1 |
| [~61%] | AQR: NPAs 5% (2015) to ~10% (2016) to 15% (2018) | none | central bank | NONE | RBI Financial Stability Reports 2015-2018 | 1 |
| [~64%] | "too many loans to well-connected promoters" | Rajan (paraphrase and clip) | founder/official statement | NAMED | Rajan note to Estimates Committee, 2018 | 1 |
| [~73%] | recapitalisation ₹3.19 trillion ($38B) 2015-19; ₹2.11 trillion "in 2018" | none | govt statistic | NONE | Dept of Financial Services / PIB recap releases | 1 |
| [~76%] | PSBs cut from 27 (2017) to 12 | none | govt statistic | NONE | PIB merger releases 2019-20 | 1 |
| [~78%] | PCA framework | "the Indian government introduced" | regulator | NAMED | RBI PCA framework (2002, revised 2017 and 2021) | 1 |
| [~81%] | Basel III took 6 years (2013-19) | none | regulator | NONE | RBI Basel III capital regulations master circular | 1 |
| [~85%] | Basel III 9% vs RBI 11.5% | none | regulator | NONE | BCBS Basel III text (bis.org); RBI master circular | 1 |
| [~88%] | IBC clips; IBC saved "lakhs of crores" | news clips | news outlet | NONE | IBBI quarterly newsletter, ibbi.gov.in | 1 |

**B. Unsourced load-bearing numbers**
- The NPA arc 25% / 5% / 15% [~25%] (the spine of the story).
- Credit boom numbers [~35%].
- "Forbearance continued for 10 long years" [~56%].
- Basel 9% vs RBI 11.5% [~85%] (the "double layer" payoff).
- "saved our banks lakhs of crores" [~92%].

**C. Research moves**
- Declared the anchor papers before the first concept (Columbia, CSEP).
- Built a 30-year NPA timeline.
- Decade-by-decade growth comparison to explain banker optimism.
- Provisioning explained with the channel as the borrower ("Think School Pvt Ltd").
- Used Rajan's own words through clips.
- Numbered fixes stack (recap, mergers, PCA, Basel III, IBC).
- Deferred IBC to a future video because of comments (audience feedback loop).

**D. Research path reconstruction**
1. News: "no Indian bank failed 2023 SVB".
2. Find a review paper: CSEP and Columbia papers on India's twin balance sheet problem.
3. RBI series for PSB gross NPAs, 1992-2018.
4. "RBI asset quality forbearance 2008 restructuring".
5. Rajan's 2018 note to the Estimates Committee for quotes.
6. "PSB recapitalisation total 2015-2019" (PIB).
7. "public sector bank mergers 27 to 12".
8. "RBI PCA framework", "Basel III RBI 11.5%".
9. IBC clips.
10. Script with the Think School borrower example.

**E. Suspect claims**
- (TOP) "If Basel III says 9% ... RBI says 11.5%" [~85%]. Why suspect: Basel III minimum total capital is 8% plus a 2.5% conservation buffer (10.5%); RBI's is 9% plus 2.5% (11.5%). One side includes the buffer and the other does not, and the 9% is wrong for Basel. Type: wrong number; mixed definitions. Check: BCBS Basel III framework (bis.org) vs RBI Master Circular on Basel III capital.
- (TOP) "the banks that failed in America did not have" Basel III and "in 2022 when all other banks were failing" [~87%]. Why suspect: US applied Basel III to large banks; mid-size banks such as SVB were exempted from some rules after the 2018 rollback; the failures were in March 2023. Type: oversimplified; wrong date. Check: Federal Reserve "Review of the Supervision and Regulation of Silicon Valley Bank" (Apr 2023).
- (TOP) Provisions are "kept aside in the bank reserves" and "cannot be used for lending" [~50%]. Why suspect: a provision is a charge against profit (it reduces capital), not a cash reserve like CRR. Type: unit/definition error (concept). Check: RBI IRAC master circular, provisioning section.
- "This practice of forbearance continued for 10 long years" [~56%]. Why suspect: RBI withdrew restructuring forbearance from 1 April 2015, about 7 years after Aug 2008. Type: stretched claim. Check: RBI notification on withdrawal of regulatory forbearance.
- GDP per capita "shot up by 16%" in the 1990s after "just 27%" in the 1980s [~31%]. Why suspect: words and numbers point opposite ways; the 1990s figure looks too low. Type: caption error (possible); wrong number. Check: World Bank WDI.
- "The Indian government introduced ... PCA" [~78%]. Why suspect: PCA is an RBI framework. Type: misattribution.
- "In 2018 alone close to ₹2.11 trillion" [~74%]. Why suspect: ₹2.11 lakh crore was the Oct 2017 plan for two years (FY18-FY19). Type: wrong date. Check: PIB recap announcement, 24 Oct 2017.
- Chequebook quote credited to CSEP [~34%]. Why suspect: it is Rajan's 2018 line, quoted by CSEP. Type: misattribution (secondary as primary).
- WEF: 85 million "will lose their jobs ... merely due to AI" [~14%]. Why suspect: WEF said 85M jobs may be displaced and 97M created by a shift in the division of labour. Type: stretched claim.

**F. Story bank**
- Incidents: SVB and Signature failures, 2023 [~2%] (hook contrast); PNB 2018 [~7%] (reversal: Indian banks were weak once); promoter chased by bankers with chequebooks [~34%] (emotion, proof of the boom); CWG and Adarsh scam clips [~58%] (context); Rajan's asset quality review [~60%] (twist: the NPAs were hidden).
- Analogies: banks failing "like a house of cards" [~6%]; Basel III as "international fire regulation but for banks" [~83%] (good; leaky because capital is a cushion, not a wall); bad loans as "silent killers" [~56%]; RBI's "double layer protection" [~85%].
- Worked examples: ₹10 crore lent, ₹2 crore unpaid = 20% NPA [~23%]; Think School Pvt Ltd misses EMIs for 90 days, ₹8 lakh outstanding, 15% provision = ₹1.2 lakh [~45%-50%] (teaches provisioning; concept leak).
- Knots: "what on Earth did the RBI do" to protect your money [~11%] closes [~73%-96%]; "did it happen only because of 2008?" [~29%] closes with forbearance [~44%].
- Emotion and humour: the unexplained "₹400 crore house" aside for the RBI governor [~72%].

**G. Language bank**
- "did you ever notice that" [~0%]
- "you would be shocked to know" [~5%]
- "fail like a house of cards" [~6%]
- "what on Earth did the Reserve Bank" [~11%]
- "this might sound like a boring banking term" [~44%]
- "let's make it super simple" [~44%]
- "if you've understood this" [~43%]
- "hidden in plain sight" [~61%]
- "the burning question over here is" [~70%]
- "the beauty of economics" [~71%]
- "the fun fact is" [~86%]
- "make YouTube baba happy" [~97%]

**H. What a copycat would miss:** the sources are named before the first concept, and one dull rule (forbearance) is turned into the hidden villain; the hidden-cause reveal is what holds the middle of the video.

**I. Loophole and fix:** regulatory ratios and the US comparison are stated from memory and are wrong in detail. **Rule:** quote every regulatory ratio from the regulator's own circular with its parts named (minimum, buffer, total), and back every foreign comparison with the foreign regulator's own report.

---

### 143. Decoding the WHITE PAPER of the Indian economy? Economic case study (iUF-Wh1Iu7w, ~9-12 Feb 2024 (I), 25:23, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | white paper tabled 8 Feb 2024; 60 pages | narration and FM clip | budget/scheme document | NAMED | "White Paper on the Indian Economy", Ministry of Finance, Feb 2024 (finmin.gov.in) | 1 |
| [~4%] | Congress: "numbers are internationally verified" | clip, speaker unnamed | founder/official statement | NONE | news, 8 Feb 2024 | 2 |
| [~10%] | 90% of FDs pay under 8%; Wint pays up to 9.5% (caption "99.5%") | sponsor read | sponsor claim | NONE | sponsor | 3 |
| [~12%] | DICGC cover up to ₹5 lakh | sponsor read | regulator | NAMED | DICGC, dicgc.org.in | 1 |
| [~16%] | average inflation 8.2% (2004-14); double digits FY10, FY11, FY13 | white paper | budget/scheme document | NAMED | White Paper, inflation section | 1 |
| [~24%] | GNPA 16% to 7.8% under Vajpayee; 12.3% by Sep 2013; hidden loans add 6.7 points; 19% | white paper | budget/scheme document | NAMED | White Paper; RBI FSR | 1 |
| [~29%] | forex cover 17 months (Mar 2004) vs 6 months (Sep 2013) | white paper | budget/scheme document | NAMED | White Paper; RBI Weekly Statistical Supplement | 1 |
| [~38%] | FCNR(B) raised $26.6B = 12x the 1991 IMF bailout | white paper | budget/scheme document | NAMED | White Paper; RBI releases on FCNR(B) swap, Nov-Dec 2013 | 1 |
| [~42%] | Lehman and 2008 crisis | news clips | news outlet | NONE | archive | 2 |
| [~45%] | India grew 3.9% in 2008 and 8.5% in 2009 | "IMF charts" | multilateral | NAMED | IMF World Economic Outlook database | 1 |
| [~48%] | fiscal deficit at least 4.5% of GDP FY09-FY14; 3.44% pre-Covid; 9.18% Covid (caption "99.18%"); 6.4% now | white paper | budget/scheme document | NAMED | White Paper; Budget documents | 1 |
| [~58%] | capex share 31% (2004), 16% (2014), 28% now | "this graph" | budget/scheme document | NAMED | White Paper; Budget at a Glance | 1 |
| [~59%] | highways: UPA 16,000 km in 10 years vs NDA 24,000 km | "the white paper also states" | budget/scheme document | NAMED | White Paper; MoRTH annual reports | 1 |
| [~62%] | UPA overspent on revenue expenditure | "the reports from the Reserve Bank of India" | central bank | VAGUE | RBI reports on government finances (lead) | 1 |
| [~65%] | 2008 farm loan waiver ₹52,000 crore = 0.9% of GDP | clips and white paper | budget/scheme document | NAMED | White Paper; CAG audit of ADWDRS (2013) | 1 |
| [~66%] | waiver raised neither investment nor income; banks cut lending; moral hazard | "a study by the World Bank" | academic paper | NAMED | Kanz (2016) / Gine and Kanz (2018), World Bank Policy Research Working Papers (lead) | 1 |
| [~70%] | Fadnavis promised ₹30,000 cr waiver; "₹36,000 crore" waived; Maharashtra small-farmer debt over ₹1 lakh cr | news clips, "while editing" | news outlet | NONE | 2017 news (Maharashtra and UP waivers) | 2 |
| [~73%] | unspent social funds: NDA ₹37 crore vs UPA ₹94,0?? crore [?] | white paper | budget/scheme document | NAMED | White Paper table (caption unclear) | 1 |
| [~80%] | RBI given 2-6% inflation target in 2016; average 5% in 2014-23 | white paper | budget/scheme document | NAMED | RBI Act amendment 2016; MPC framework | 1 |
| [~83%] | FDI 2005-14 vs 2015-24 (caption garbled); reserves cover 10.6 months | white paper | budget/scheme document | NAMED | White Paper; DPIIT FDI factsheet | 1 |
| [~85%] | capex ₹1.9 lakh cr (2014) to ₹9.5 lakh cr (2023-24) | white paper | budget/scheme document | NAMED | Budget at a Glance 2024-25 | 1 |
| [~87%] | revenue spending CAGR 14.2% to 9.9% (caption "99.9%") | white paper | budget/scheme document | NAMED | White Paper | 1 |
| [~87%] | highways 12 km/day (2014) to 28 km/day (2023) | white paper | budget/scheme document | NAMED | MoRTH annual report | 1 |
| [~94%] | GNPA 12.3% (2014) to 3.2% (2023) | "because of IBC" | central bank | NONE | RBI Financial Stability Report, Dec 2023 | 1 |
| [~97%] | Congress released a "black paper" | narration | party document | NAMED | Congress "Black Paper", 8 Feb 2024 | 1 |

**B. Unsourced load-bearing numbers**
- "saved our banks tens of thousands of crores" every year [~92%].
- Raju's ₹22,761 [~18%]: own calculation, method not shown.

**C. Research moves**
- Read the 60-page anchor document and picked "the seven most important points" [~15%].
- Turned each point into a worked example: Raju (inflation), 10 borrowers (GNPA), Arjun (FCNR(B)), ₹100 earned vs ₹120 spent (fiscal deficit).
- Defined revenue vs capital expenditure before using the capex numbers.
- Added a balance insert found while editing (BJP-state loan waivers).
- Brought one outside academic study (World Bank) to support the waiver critique.
- Attached the paper in the description; named the rival "black paper" without analysing it.

**D. Research path reconstruction**
1. Download the White Paper PDF on 8 Feb 2024 (Ministry of Finance).
2. Skim chapters, shortlist 7 explainable points.
3. Pull the paper's own chart or number for each point.
4. "FCNR(B) 2013 swap window explained" for the concept.
5. "India 2008 farm loan waiver World Bank study".
6. While editing: "BJP state farm loan waiver 2017 Maharashtra" clips.
7. "Congress black paper Kharge" for the rebuttal mention.
8. Budget at a Glance for the capex series.
9. Clips: FM tabling, Congress rebuttal, Lehman.

**E. Suspect claims**
- (TOP) "the Congress government came up with" FCNR(B) accounts in September 2013 [~30%]. Why suspect: FCNR(B) deposits existed for decades; what came in Sep 2013 was RBI's special swap window under Governor Rajan. Type: misattribution; wrong date. Check: RBI press release on the FCNR(B) swap window, 4 Sep 2013.
- (TOP) GNPA numbers blend dates and definitions: "12.3% as of September 2013" [~25%] later becomes "12.3% in 2014" [~94%]; PSB ratios and all-bank ratios are mixed; 3.2% is an all-SCB figure (Sep 2023). Type: mixed definitions; wrong date. Check: White Paper GNPA table; RBI FSR Dec 2023.
- (TOP) Capex measured two incompatible ways: "31% / 16% / 28%" of total spending [~58%] and later "12% ... 14.5% ... as a percentage of GDP" [~86%]. Type: mixed definitions; internal inconsistency. Check: White Paper capex tables; Budget at a Glance.
- Fiscal stimulus "tax cuts, infrastructure projects and lowering interest rates" [~44%]. Why suspect: rate cuts are monetary policy, not fiscal. Type: unit/definition error (concept).
- "India needs a lot of dollars ... for our exports" [~34%]. Why suspect: forex is needed for imports. Type: stretched claim (logic slip).
- NDA highways "from 1997 to 2002" [~59%]. Why suspect: NDA governed 1998-2004. Type: wrong date. Check: White Paper highway section.
- Raju: 8.2% for 10 years gives about ₹22,000, not ₹22,761; savings "₹1,300" vs ₹24,000 - ₹22,761 = ₹1,239 [~18%]. Type: arithmetic error (small).
- "Waived off farm loans worth over 36,000 crore" follows a Maharashtra clip [~70%]. Why suspect: ₹36,359 crore was UP's 2017 waiver; Maharashtra's was about ₹34,000 crore. Type: misattribution (possible splice of two clips). Check: news Apr-Jun 2017.
- IBC "saved tens of thousands of crores every year" [~92%] here vs "lakhs of crores" in #142 [~92%]. Type: internal inconsistency (across videos); unsourced.
- Caption errors, not channel errors: "99.5%" (9.5%), "99.18%" (9.18%), "99.9%" (9.9%), "$5.3 billion" (likely $305.3 billion), "596.52673200" (garbled $596.5 billion). Type: caption error.

**F. Story bank**
- Incidents: FM tabling the white paper, 8 Feb 2024 [~0%] (hook); Congress rebuttal clip [~4%] (balance); Lehman 2008 clips [~42%] (context); the 2008 loan waiver announcement [~63%]; Fadnavis waiver clip [~70%] (balance insert).
- Analogies: "the Indian economy was bleeding" [~2%]; debt is fine if used like Gadkari's highways [~51%] (good debt vs bad debt).
- Worked examples: Raju earning ₹12,000 and spending ₹10,000 [~17%]; 10 borrowers of ₹1 crore, 3 default = 30% GNPA [~20%]; Arjun deposits $10,000 at 3% [~31%], and 10,000 Arjuns give $100M; government earns ₹100, spends ₹120 = ₹20 deficit [~47%].
- Knots: FCNR(B) "seems like a genius move right? well guess what" [~38%-39%] (twist: the bill landed on the next government in 2016); "what has the BJP done so special" opens [~5%], closes [~78%-94%].
- Emotion: "just fascinated by how well a government body" [~76%] (tone tell: admiration of the anchor document).

**G. Language bank**
- "as much as I want to stay unbiased" [~4%]
- "without giving you any of my opinions" [~5%]
- "the disclaimer is that" [~7%]
- "you decide by yourself who is right" [~8%]
- "this is a very very big deal" [~17%]
- "now how this was hidden" [~28%]
- "guess what" [~39%]
- "while editing the video we found" [~68%]
- "the moral of the story is" [~71%]
- "long story short" [~77%]
- "it's already information overload" [~93%]
- "if you want a video ... comment below" [~97%]

**H. What a copycat would miss:** the neutrality frame is earned by one inserted counter-fact (BJP-state waivers), placed exactly where the paper's attack is strongest.

**I. Loophole and fix:** a partisan government document is decoded on its own numbers; the rival document is only named. **Rule:** when the anchor is a one-sided document, take its 3 biggest claims and test each against the primary dataset (RBI, CGA, MoRTH) and the rival document before presenting them.

---

### 144. How KEJRIWAL's GENIUS strategy beat BJP & Congress & made him the KING of Delhi? Case study (AZf9bOKjzv4, ~Feb 2024 (I), 21:33, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~2%] | AAP to contest 350 Lok Sabha seats (2014) | news clip | news outlet | NONE | 2014 news | 2 |
| [~3%] | Sheila Dikshit CM for 15 years | none | govt statistic | NONE | Delhi govt / ECI records | 1 |
| [~7%] | Kejriwal beat Dikshit by over 25,000 votes | news clip | news outlet | NONE | ECI results 2013, New Delhi seat (eci.gov.in) | 1 |
| [~15%] | Indians spend 7.3 hours a day on phones (sponsor read) | none | sponsor claim | NONE | unknown survey (lead) | 3 |
| [~17%] | 50,000+ editors trained; 80% placed (sponsor) | sponsor | sponsor claim | NONE | sponsor | 3 |
| [~24%] | scams montage incl. "IPL spot fixing in 2011" | montage | news outlet | NONE | news archive | 2 |
| [~29%] | CWG had athletes from 71 countries | none | govt statistic | NONE | CWG 2010 official report | 1 |
| [~32%-36%] | Anna Hazare fast, Freedom Park, 2,500 detained in Mumbai | news clips | news outlet | NONE | 2011 news archive | 2 |
| [~38%] | Lokpal at centre, Lokayuktas in states | none | law/regulation | NONE | Lokpal and Lokayuktas Act 2013; PRS India | 1 |
| [~62%] | promises: 50% power bill cut, 700 litres free water, 500 schools | none | party document | NONE | AAP 2013/2015 manifestos (lead) | 1 |
| [~74%] | ₹20 crore crowdfunded; donor list published | none | party document | NONE | AAP website donor list (archived); ADR, adrindia.org | 1 |
| [~77%] | 30,000 autos carried AAP posters | none | news outlet | NONE | 2013 news reports (lead) | 2 |
| [~83%-86%] | 28 of 70 seats (2013), 49 days, 67 of 70 (2015) | none | govt statistic | NONE | ECI results | 1 |

**B. Unsourced load-bearing numbers**
- ₹20 crore raised and the public donor list [~74%] (the brand-persona proof).
- 30,000 autos [~77%].
- The video carries few numbers (about 10); it runs on archive narrative (I).

**C. Research moves**
- Built a 2008-2015 timeline from news archives and clips.
- Coined a framework after the fact (SAP: sentiment identification, amplification, proposition of a revolution) [~54%].
- Checked the framework on one more party (BJP's 2014 campaign) [~58%].
- Listed brand-persona props from news coverage (muffler, sweater, WagonR, credentials).
- Split "marketing case study" from a promised "performance review".
- Mapped to business analogies (Alibaba vs eBay, Milky Mist vs Amul, Zerodha).

**D. Research path reconstruction**
1. "AAP rise Delhi 2013 how Kejriwal won" (long reads).
2. Context timeline: 26/11, CWG, 2G, coal (CAG 2012), Anna Hazare 2011.
3. Jan Lokpal bill explainer (PRS India).
4. AAP formation, Nov 2012; Team Anna split.
5. Campaign tactics: muffler, WagonR, crowdfunding, auto posters (feature stories).
6. Results from ECI for 2013 and 2015.
7. Frame as a marketing framework; add business analogies.

**E. Suspect claims**
- (TOP) "did they pass the Lokpal Bill ... again no" [~87%]. Why suspect: the Delhi Assembly passed the Delhi Jan Lokpal Bill in Dec 2015; it stalled awaiting central approval. Type: omission. Check: Delhi Assembly records Dec 2015; PRS India.
- (TOP) "10 long years ... with a majority government" [~8%]. Why suspect: the first term (2013-14) was a 49-day minority government with Congress support. Type: stretched claim. Check: ECI 2013 results.
- (TOP) "IPL spot fixing in 2011" [~24%]. Why suspect: the IPL spot-fixing scandal broke in May 2013. Type: wrong date.
- "This protest went on till August 2012" [~41%]. Why suspect: the big fasts were Apr and Aug 2011; Team Anna disbanded in Aug 2012. Type: stretched claim.
- "spending 7.3 hours per day on their phones" [~15%]. Type: unsourced (sponsor read).
- Kejriwal reconnected cut power "because Kejriwal promised free electricity" [~79%]. Why suspect: the 2012 reconnection drive was a protest against inflated bills, before the poll promise (I). Type: correlation as cause.

**F. Story bank**
- Incidents: Dikshit defeated by over 25,000 votes [~7%] (hook); 2011 World Cup vs a nation in crisis [~22%] (contrast); 26/11 resignations [~25%]; Anna Hazare's fast [~32%]; AAP launch [~48%]; Kejriwal reconnecting cut power lines himself [~79%] (persona proof); the 49-day resignation [~85%] (twist); 67 of 70 comeback [~86%] (payoff).
- Analogies: a protest has a "shelf life", like attention moving from the Russia-Ukraine war to Israel-Palestine [~43%] (accurate attention-cycle point); Kejriwal looked like "a neighborhood uncle in Delhi" [~70%]; the WagonR as "the classic symbol of Indian middle class" [~71%]; Alibaba vs eBay, Milky Mist vs Amul, Zerodha [~96%] (leaky: politics is not a market share game).
- Worked examples: none numeric; the SAP framework is applied twice (AAP, BJP).
- Knots: "how did a newbie beat a three-time chief minister" [~52%] closes [~83%]; "did they pass the Lokpal bill" [~83%] left open, pushed to a future episode [~88%].
- Emotion: "the dirty world of politics" [~10%]; "humiliating margin" (clip) [~7%].

**G. Language bank**
- "this is a story that dates back to" [~21%]
- "let me take you back to 2011" [~23%]
- "then something crazy happened" [~41%]
- "this is where ladies and gentlemen" [~45%]
- "how on Earth did a newbie" [~52%]
- "I would define this as the" [~54%]
- "do you see how" [~63%]
- "yes you heard that right" [~74%]
- "cherry on the cake" [~76%]
- "lesson number one" [~90%]
- "you don't need a million dollars" [~95%]

**H. What a copycat would miss:** the disclaimer ("we disagree with their freebies and old pension scheme") plus "watch this as a business case study" lets a political story run without a verdict.

**I. Loophole and fix:** the framework is coined after the fact and confirmed only on winners (AAP, BJP), never tested on a party that used it and lost. **Rule:** when we coin a framework, test it on at least one failure case and show that test.

---

### 145. Will Paytm CRASH or Make a COMEBACK? Why is RBI hitting Paytm? Business case study (7JXkKVA5RAA, ~early Feb 2024 (I), 15:30, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | RBI barred Paytm Payments Bank's core services, 31 Jan 2024 | narration and clips | regulator | NAMED | RBI press release, 31 Jan 2024, rbi.org.in | 1 |
| [~2%] | "persistent non-compliance" | "what the Reserve Bank has stated in its order" | regulator | NAMED | same release | 1 |
| [~3%] | stock fell 36% in 2 days to ₹487; $2B lost | none | market data | NONE | NSE/BSE prices, 1-2 Feb 2024 | 1 |
| [~4%] | 300M wallets, 30M bank accounts, 8M FASTags affected | none | founder/official statement | NONE | Paytm disclosures / news (lead) | 2 |
| [~5%] | earlier actions: 2018 and 2022 onboarding bans, PA licence rejected, ₹5.4 cr penalty, ED raids | "this chart by the Ken" | magazine/long-form | NAMED | The Ken, the-ken.com (Feb 2024); RBI releases Mar 2022 and Oct 2023 | 2 |
| [~7%] | ED searches in the Chinese loan app case | news clips | news outlet | NONE | ED press release, Sep 2022 | 2 |
| [~8%] | government is "punishing the pioneers" | "Ashneer Grover interestingly said" | social media post | NAMED | Ashneer Grover on X, Feb 2024 | 3 |
| [~18%] | Amitabh Bachchan and Michael Jackson went broke (sponsor read) | sponsor | sponsor claim | NONE | sponsor | 3 |
| [~25%] | payments bank deposits capped at ₹2 lakh | none | regulator | NONE | RBI payments bank guidelines (cap raised to ₹2 lakh in 2021) | 1 |
| [~28%-31%] | FDs via a partner bank (IndusInd); loans via Aditya Birla Finance, Tata Capital | none | founder/official statement | NONE | Paytm app and One97 disclosures (lead) | 2 |
| [~38%] | 29 Feb deadline | none | regulator | NONE | RBI release (later extended to 15 Mar 2024) | 1 |
| [~43%-45%] | handles @paytm, @ybl (Yes Bank), @okhdfcbank | none | personal experience | NONE | NPCI list of TPAPs and PSP banks, npci.org.in | 1 |
| [~51%] | 2.8B of "its 12 billion transactions" in Dec 2023 | none | govt statistic | NONE | NPCI UPI ecosystem statistics, npci.org.in | 1 |
| [~53%] | Yes Bank or ICICI may benefit | "industry experts speculate" | news outlet | VAGUE | news, Feb 2024 | 3 |
| [~56%] | 37M merchants | none | company filing | NONE | One97 shareholder letter Q3 FY24 | 1 |
| [~62%] | ₹300-500 cr hit; lending is 20%+ of revenue | none | company filing | NONE | One97 exchange filing, 1 Feb 2024; Q3 FY24 results | 1 |
| [~65%] | licence 2015, operations 2017 | "this chart" | regulator | NONE | RBI in-principle approvals, Aug 2015 | 1 |
| [~66%-74%] | KYC clause opened bank accounts by default; agents paid ₹50 per account; MLM chains; ₹20,000/month posters | "this Ken article from 2018" | magazine/long-form | NAMED | The Ken, 2018 investigation | 2 |
| [~77%-78%] | MHA ban on Chinese apps; Alibaba money; MeitY data fears | news clips | news outlet | NONE | news 2020-2022 | 2 |
| [~80%] | Ant held ~9.89% (caption "99.89%") in Dec 2023 | none | company filing | NONE | One97 shareholding pattern, Dec 2023 (BSE) | 1 |
| [~82%-83%] | data-security probe Feb 2022; auditor Mar 2022; new users barred | none | regulator | NONE | RBI press release, 11 Mar 2022 | 1 |
| [~85%] | "persistent non-compliances and continued material supervisory concerns" | "the audit report stated and I quote" | regulator | NAMED | RBI release, 31 Jan 2024, quoting the external auditors' report | 1 |

**B. Unsourced load-bearing numbers**
- 300M wallets, 30M accounts, 8M FASTags [~4%] (the stakes in the hook).
- 2.8B of 12B transactions [~51%] (the size of the switching problem).
- "2 to 3 months just to set up" a nodal account [~52%].
- ₹300-500 crore impact [~62%] (from Paytm's own filing, not credited).

**C. Research moves**
- Read the RBI order and quoted it.
- Used The Ken's timeline chart and its 2018 investigation for the dark side.
- Decoded UPI handles from what any user sees on their phone (personal check).
- Self-insert MLM example ("if I became an agent I would hire you").
- Checked shareholding (Ant) for the China angle.
- Admitted unknowns: "we don't have the details" [~86%].

**D. Research path reconstruction**
1. RBI press release, 31 Jan 2024.
2. Price and market-cap fall (NSE data, news).
3. The Ken's Paytm coverage: 2018-2023 timeline and the 2018 agent story.
4. "payments bank vs bank RBI guidelines".
5. "how UPI works PSP bank handle ybl paytm".
6. NPCI monthly statistics for Dec 2023.
7. Paytm exchange filing on the business impact.
8. China angle: Ant stake, ED raids, MHA app bans.
9. Ashneer Grover's post for a counter-view.

**E. Suspect claims**
- (TOP) UPI money moves "via PTM to a nodal account", and the handle suffix shows "your nodal account is with" that bank [~41%-45%]. Why suspect: a UPI handle shows the app's PSP bank; money moves bank to bank through NPCI, not through an app's nodal account (nodal and escrow accounts belong to wallets and payment aggregators). Type: unit/definition error (concept). Check: NPCI UPI procedural guidelines; RBI FAQs on Paytm Payments Bank (Feb 2024).
- (TOP) "2.8 billion transactions out of its 12 billion" [~51%]. Why suspect: about 12 billion was all of UPI in Dec 2023, not Paytm's own volume. Type: wrong number (wrong denominator). Check: NPCI UPI product statistics Dec 2023; NPCI UPI ecosystem statistics.
- (TOP) "The Indian government has continuously taken actions": investigation, auditor, onboarding ban [~82%-83%]. Why suspect: these were RBI supervisory actions; a "Feb 2022 investigation" is not in RBI releases. Type: misattribution; wrong date. Check: RBI press release, 11 Mar 2022.
- Loans "partnered" by the payments bank [~31%]. Why suspect: payments banks cannot lend; loan distribution is by One97 Communications. Type: mixed definitions (entity mix-up). Check: One97 annual report FY23.
- "a Paytm QR code anywhere ... it won't work" [~47%] vs later "Paytm QR, soundbox ... will continue" [~97%]. Type: internal inconsistency (the later line is the accurate one).
- Ant "99.89%" [~80%]. Type: caption error (9.89%).
- The 29 Feb deadline was extended to 15 Mar 2024 after publication. Type: outdated (fast-moving item).

**F. Story bank**
- Incidents: RBI order of 31 Jan 2024 [~0%] (hook); two-day stock crash [~3%]; ED raids [~7%]; Ashneer Grover's counter-view [~8%] (raises the stakes for startup India); Paytm as "a savior for India during demonetization" [~64%] (sympathy beat); 2018 KYC default-account story [~66%] (dark secret); agent MLM with ₹20,000 a month posters [~71%-74%] (proof).
- Analogies: a nodal account is "like an interim escrow account" [~41%] (leaky); government as "the Godfather" and "the big daddy" [~92%-93%].
- Worked examples: paying the fruitwala by UPI [~40%]; agent MLM: I earn ₹50, give you ₹30, keep ₹20 [~72%-73%]; a loan "in just 5 minutes" vs branch visits [~35%].
- Knots: "will you be affected if you use" Paytm UPI and FASTag [~12%] closes [~36%-62%]; why did the government "take such a hard step" [~63%] closes with 3 reasons [~90%]; "can Paytm make a comeback" left open [~97%].
- Emotion: the viewer's voice, "you might say dude but I don't have" [~36%].

**G. Language bank**
- "Paytm is in trouble" [~0%]
- "interestingly said" [~8%]
- "one of the craziest case studies of the year" [~12%]
- "you might say dude but" [~36%]
- "as it turns out you definitely will" [~37%]
- "this is a very very big deal" [~50%]
- "obviously this is a logistical nightmare" [~59%]
- "tells us something very very interesting" [~66%]
- "and you know what this led to" [~71%]
- "the catch over here is" [~74%]
- "and I quote" [~85%]
- "always listen to what the big daddy tells you" [~93%]

**H. What a copycat would miss:** "will this affect you" comes before "why did RBI act", so personal stakes carry the viewer through the regulatory history.

**I. Loophole and fix:** the most practical part (how UPI money moves) is explained wrong, and a system-wide number is read as one company's number. **Rule:** confirm any payments or banking flow against the operator's own procedural document (NPCI, RBI FAQ), and check every "X out of Y" against the dataset's own row and column labels.

---

### 146. Why India has a POOR CREDIT RATING Despite being the fastest growing ECONOMY? Detailed CaseStudy (ow5LxMPuRz0, ~Jan 2024 (I, Atal Setu opened 12 Jan 2024), 19:01, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~2%] | India the fastest growing major economy | clips of analysts and leaders | news outlet | NONE | IMF World Economic Outlook, Oct 2023 | 2 |
| [~6%] | US debt crossed its World War II level | "this graph" | govt statistic | NONE | CBO / FRED, federal debt held by the public % of GDP | 1 |
| [~6%-7%] | Japan, China, Singapore above 100% of GDP; India 81% | none | multilateral | NONE | IMF Fiscal Monitor / WEO, general government gross debt | 1 |
| [~8%] | India rated below Peru, Philippines, Kazakhstan | none | rating agency | NONE | Moody's, S&P, Fitch sovereign rating lists | 1 |
| [~9%] | Moody's cut India to lowest investment grade, negative outlook | news clips | news outlet | NONE | Moody's press release, 1 Jun 2020 (Baa3) | 1 |
| [~12%] | finance ministry research paper on rating agencies | "put out an entire research paper" | budget/scheme document | NAMED (no title) | Economic Survey 2020-21, Vol 1, Ch 3, "Does India's Sovereign Credit Rating Reflect its Fundamentals? No!" (indiabudget.gov.in) (lead) | 1 |
| [~38%-40%] | Big Three rate countries AAA to D; "a report card but for governments" | news clips | news outlet | NONE | agencies' rating scale definitions | 2 |
| [~58%] | S&P: Philippines BBB+, India BBB- | "this chart" | rating agency | NONE | S&P Global Ratings sovereign list | 1 |
| [~59%] | 10-year yields: Philippines 6.3%, India 7-7.5% | none | market data | NONE | CCIL/RBI; Bangko Sentral ng Pilipinas | 1 |
| [~63%] | India 10x Philippines' population, 9x its GDP | none | multilateral | NONE | World Bank WDI | 1 |
| [~67%-75%] | rating vs GDP growth and inflation; India below the trend line | "this badass research paper ... in 2021" | budget/scheme document | NAMED | Economic Survey 2020-21 Ch 3 figures | 1 |
| [~78%] | never has the 5th largest economy been rated this low | same paper (paraphrase) | budget/scheme document | NAMED | same | 1 |
| [~85%-87%] | Moody's: 5 quantitative, 13 qualitative of 18 parameters | "this table for Moody's" | rating agency | NAMED | Moody's Sovereign Ratings Methodology; Economic Survey table | 1 |
| [~89%] | Fitch weights (GDP per capita 12.4, debt/GDP 4.5) "for illustrative purposes only" | "Fitch says" | rating agency | NAMED | Fitch Sovereign Rating Criteria (SRM coefficients) | 1 |
| [~91%-93%] | agencies penalise public sector banks; Jan Dhan success | "the ministry also points out" | budget/scheme document | NAMED | Economic Survey 2020-21 Ch 3 | 1 |

**B. Unsourced load-bearing numbers**
- "thousands of crores in extra interest" every year [~10%]: the hook's stakes, never computed on real debt.
- The yield comparison 6.3% vs 7.5% [~59%] (no date, no source).

**C. Research moves**
- Anchored the whole episode on one government document.
- Taught one chart format, then reused it for all 10 graphs ("in just 5 minutes") [~68%].
- Built bond and yield hypotheticals (an Atal Setu bond, a Bharatmala bond) with own calculations.
- Compared India with one peer (Philippines) on rating and yield.
- Pre-empted partisan objections with the 20-year history.

**D. Research path reconstruction**
1. News: "India credit rating below Philippines why".
2. Find the Economic Survey 2020-21 chapter on ratings.
3. Pull its 10 graphs and the Moody's and Fitch methodology tables.
4. Current agency ratings for India, Philippines, Peru, Kazakhstan.
5. 10-year yields for India and the Philippines.
6. IMF debt to GDP for the US, Japan, China, Singapore, India.
7. Build the bond examples.
8. Clips: Moody's 2020 cut, "fastest growing" quotes.

**E. Suspect claims**
- (TOP) The cost logic: India pays 7.5% vs the Philippines' 6.3% because of ratings [~59%-63%]. Why suspect: local-currency 10-year yields mostly follow inflation, policy rates and domestic savings; India borrows almost entirely in rupees from domestic investors, so the rating gap explains little of this spread. Type: correlation as cause; cherry-picked comparison. Check: RBI and BSP policy rates and CPI for Jan 2024; Economic Survey 2020-21 Ch 3 caveats.
- (TOP) "this downgrading of India has been happening" for 20 years [~81%]. Why suspect: India was upgraded in this period (S&P to investment grade 2007; Moody's to Baa2 in 2017) and cut once (Moody's, 2020); the Survey's claim is "rated below fundamentals", not "downgraded". Type: stretched claim (wrong word, changes the meaning). Check: Moody's and S&P India rating histories.
- (TOP) "debt levels which are more than 100%" (China) [~6%]. Why suspect: IMF general government gross debt for China was about 77-83% in 2023 (higher only on the IMF's "augmented" measure). Type: wrong number; mixed definitions. Check: IMF Fiscal Monitor Oct 2023 table.
- Paper named only as "the finance ministry ... research paper" from 2021 [~12%, ~67%]. Type: misattribution (vague, no title or author).
- "the West became an opportunist" [~37%]. Type: opinion as fact.
- A downgrade from AAA to BB that halves bond prices [~45%] is an extreme toy case, and "yield" here is current yield, not yield to maturity. Type: oversimplified.
- "at B2 is the second lowest investment grade" [~9%]: likely "Baa2" (a 2017 clip). Type: caption error.

**F. Story bank**
- Incidents: Moody's 2020 downgrade clips [~9%]; the Atal Setu (opened Jan 2024) used as the bond example [~24%] (topical local hook).
- Analogies: bond yield as the rental yield on a house bought for ₹2 crore and resold for ₹1 crore [~30%-34%] (exact for current yield; leaky for yield to maturity); a credit rating as "a report card but for governments" (clip) [~40%]; investors telling "Modi ji, listen" they already get 4% [~49%] (dialogue device).
- Worked examples: a ₹20,000 crore bond in 10,000 units of ₹2 crore at 3% for 30 years [~24%-27%]; a downgrade drops the price to ₹1.5 crore, so the yield is 4% [~46%]; ₹10,000 crore at 3% vs 4% for 30 years = ₹9,000 vs ₹12,000 crore interest [~54%]; Philippines ₹630 crore vs India ₹750 crore a year [~61%].
- Knots: "why is India being discriminated" [~13%] closes with the methodology flaws [~85%-95%]; "will the agencies change" left open [~96%].
- Emotion and humour: "both these arguments are stupid" [~81%]; "like what nonsense is this" [~90%] (combative tone).

**G. Language bank**
- "but you know what guys" [~7%]
- "you must have seen this word ... in news debates" [~23%]
- "let's understand ... using a story" [~23%]
- "the catch over here is" [~30%]
- "ladies and gentlemen the entire game changes" [~47%]
- "just so you realize the cost of this" [~53%]
- "some people over here might say bro" [~55%]
- "this badass research paper" [~67%]
- "you tell me guys" [~77%]
- "you will be shocked to know" [~78%]
- "I repeat only five parameters" [~85%]
- "what remains to be seen is" [~96%]

**H. What a copycat would miss:** "learn one graph, read all ten" turns a dense annex into a 5-minute tutorial, so the viewer leaves with a skill, not just a claim.

**I. Loophole and fix:** the video adopts the ministry's case without the agencies' reply (low per-capita income, high general government debt and interest burden are their stated reasons). **Rule:** for any "they are unfair to India" story, quote the other side's own stated reasons from their latest rating report, then test each one with data.

---

### 147. How A Poor Boy Built A 2000Cr Dairy Company And Beat Giants: Business Case Study (-98fnc4VAo8, ~Jan 2024 (I, before #144), 21:28, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | Milky Mist sells ₹2,000 crore of dairy products | none | founder/official statement | NONE | MCA filings via Tofler (lead); company statements | 2 |
| [~2%-3%] | milk perishes in 4 days; margins 3-5% | none | founder/official statement | NONE | founder conversations; dairy sector notes by CRISIL or ICRA (lead) | 2 |
| [~4%] | 1960s imports of 50,000 t milk powder; net exporter by the 1990s | "this graph" | govt statistic | NONE | NDDB history, nddb.coop; DAHD statistics (lead) | 1 |
| [~4%-6%] | Operation Flood 1970-1996; India the largest milk producer | clips | documentary | NONE | NDDB | 1 |
| [~11%-13%] | Satish Kumar, 17, school dropout, 1992; 30 paise to ₹1 margin per litre | none | interview/podcast | NONE | conversation with the founder's team (implied at [~97%]) | 1 |
| [~29%] | margins: milk under 5%, curd 20%, paneer ~20%, ghee 22%, ice cream over 35% | "this table" | consultancy/broker report | NONE | dairy sector reports (lead); company data | 2 |
| [~34%] | shelf life rises from 7 days to 30 days to 6 months to 1 year | "this chart" | none | NONE | FSSAI norms and product labels (lead) | 2 |
| [~36%] | fridge ownership under 20% in 1995 | none | survey/poll | NONE | NSSO consumer durables / NFHS-1 (lead) | 1 |
| [~37%] | 1991 reforms | budget speech clip | founder/official statement | NONE | Budget speech 1991 | 1 |
| [~43%] | 7.5 lakh small dairy farmers with 2 animals each | none | govt statistic | NONE | DAHD Basic Animal Husbandry Statistics; NDDB ("about 8 crore farmers") | 1 |
| [~49%] | Erode milk belt fed by Cauvery water | "this map" | own calculation | NONE | TN dairy statistics (lead) | 3 |
| [~52%-58%] | farmer programme: bank loans, 24/7 vet helpline, feed at zero profit, weekly digital pay | none | founder/official statement | NONE | company (primary access) | 1 |
| [~64%] | helping partners made Japan the 2nd largest economy | none | none | NONE | (judgment) | 3 |
| [~69%] | India has 324 five-star hotels | none | govt statistic | NONE | Ministry of Tourism classified hotels list (lead) | 1 |
| [~76%] | 20,000 chillers given to retailers; Coca-Cola cooler clip | none / clip | founder/official statement | NONE | company claim | 2 |
| [~81%] | outsourcing logistics hurt quality, so they insourced | "when we spoke to the stakeholders" | interview/podcast | NAMED (as stakeholders) | primary interviews | 1 |
| [~90%] | 250+ trucks and tankers with GPS | none | founder/official statement | NONE | company claim | 2 |

**B. Unsourced load-bearing numbers**
- ₹2,000 crore (the title number) [~0%].
- The margin table [~29%] (the core of the value-addition argument).
- "7.5 lakh small dairy farmers" [~43%].
- 324 five-star hotels [~69%]; 20,000 chillers [~76%].

**C. Research moves**
- Primary access to the founder's team and dairy stakeholders (the only video in this batch with this).
- Principle first: an idli value-addition model built in-house before the company appears.
- Margin and shelf-life table.
- Historical context (Operation Flood, 1991 reforms).
- A choice explained with an insider detail (drivers switching off the refrigeration).

**D. Research path reconstruction**
1. Founder conversation (or company deck) for the origin story and numbers.
2. "Milky Mist revenue" (company statements, filings via Tofler).
3. "dairy product margins milk curd paneer ghee ice cream" (sector reports).
4. "Operation Flood NDDB milk powder imports" history.
5. "refrigerator penetration India 1995".
6. "number of dairy farmers in India average herd size" (DAHD, NDDB).
7. "number of five star hotels in India" (Ministry of Tourism).
8. Stakeholder calls on the cold chain.
9. Idli economics worked out in-house.

**E. Suspect claims**
- (TOP) "7.5 lakh small dairy farmers" with two cows each [~43%]. Why suspect: India has about 8 crore (80 million) dairy farming households; 7.5 lakh is about 100 times too small. Possible caption error for "7.5 crore", or a unit error. Type: wrong number; caption error (possible). Check: DAHD Annual Report; NDDB "about 8 crore farmers".
- (TOP) Shelf life numbers clash: "perish in 4 days" [~2%], "shelf life of just 2 days" [~14%], chart "7 days" [~34%]. Why suspect: raw, pasteurised and packaged milk are not separated. Type: internal inconsistency. Check: FSSAI and product labels.
- (TOP) "vegetarians can only have paneer and tofu" [~40%]. Why suspect: dal, legumes, milk, curd and soy are the main vegetarian protein sources in India. Type: stretched claim (false generalisation).
- "one of the first companies to build" a cold chain [~79%]. Why suspect: cooperatives and MNCs ran cold chains earlier. Type: unsourced (a "first" claim).
- ₹2,000 crore revenue, no year [~0%]. Type: single source as fact (company-reported). Check: MCA filings for FY23 and FY24.
- Helping partners turned Japan into the "second largest economy" [~64%]. Type: correlation as cause.
- The founder is thanked for his time [~97%] and no sponsor or partnership is disclosed in the transcript (I). Not an error, but a trust point for our own scripts.

**F. Story bank**
- Incidents: a 17-year-old joins his father's loss-making milk business in 1992 [~11%] (hook, emotion); a cow collapsing at night with no vet [~53%] (emotion); first customers are 5-star hotels in Bangalore [~66%] (proof); drivers switch off truck refrigeration mid-trip [~84%] (twist that drives insourcing); return trucks bring Kashmir apples back to Tamil Nadu [~89%] (clever payoff).
- Analogies: the value-addition ladder rice to batter to idli [~18%-24%] (exact mapping); chillers like Coca-Cola's coolers [~76%] (exact); "a market full of sharks" [~0%].
- Worked examples: rice at ₹50/kg with 30% margin; batter from ₹110 inputs sold at ₹240 (54%); 60 idlis sold as 20 plates of ₹40 = ₹800 (78.75%) [~18%-24%] (arithmetic correct).
- Knots: "how did he beat giants" [~10%] closes [~90%]; "a very easy time ... absolutely not" [~41%] opens 3 supply problems, closes [~62%]; "why not outsource logistics?" [~80%] closes with the driver story [~84%].
- Emotion: "won't you be loyal to that company" [~61%]; the thank-you to the founder [~97%].

**G. Language bank**
- "if you're someone who wants to learn" [~0%]
- "in a market full of sharks" [~0%]
- "just so you know" [~2%]
- "this boy that I'm talking about" [~8%]
- "this seems like a simple statement right" [~17%]
- "so hear me out" [~17%]
- "something magical happens again" [~22%]
- "this looks perfect isn't it" [~41%]
- "well absolutely not" [~41%]
- "my question to you is" [~61%]
- "good companies ... great companies collaborate" [~62%]
- "any seasoned businessman would ask" [~80%]
- "that is what even we were wondering" [~80%]

**H. What a copycat would miss:** the principle (value addition) is proven on idli before the company appears, so the company's move feels like proof of a law the viewer already believes.

**I. Loophole and fix:** almost every company number comes from the company side, with no filing check and no rival numbers. **Rule:** in a founder-access story, check revenue, margins and fleet claims against MCA filings or a credit rating rationale (CRISIL, ICRA, CARE), and label which numbers are company-reported.

---

### 148. What is the HIDDEN SECRET behind the Iran-Pakistan Conflict: Geopolitical Case Study (HtUiNw8K3XE, ~late Jan 2024 (I), 17:11, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | Iran struck Pakistan on 16 Jan 2024; Pakistan hit back 2 days later | narration and clips | news outlet | NONE | wire reports, Jan 2024; ISPR and Iranian statements | 2 |
| [~2%] | "first external land attack on Iran since the 1980s" | clip | news outlet | NONE | news, Jan 2024 (lead) | 2 |
| [~5%-6%] | Imran Khan jailed; at least 100 TTP attacks | clips | news outlet | NONE | news | 2 |
| [~8%] | Shah supported Pakistan in 1965 and 1971 | clip and narration | news outlet | NONE | diplomatic histories (lead) | 2 |
| [~14%] | communication skills raise job prospects by 60% (own course ad) | sponsor | sponsor claim | NONE | none | 3 |
| [~29%] | Iran first to recognise Pakistan; Shah first head of state to visit | none | book | NONE | Pakistan MoFA history pages (lead) | 2 |
| [~34%-35%] | 1979 revolution | archive clips | news outlet | NONE | archive | 2 |
| [~46%] | Iran backed the USSR in Afghanistan; US and Pakistan "incubated" the Taliban in the 1980s | none | none | NONE | (wrong, see E) | 3 |
| [~50%] | Taliban killed 8 Iranian diplomats and a journalist (1998) | clips | news outlet | NONE | 1998 news archive | 2 |
| [~56%] | ~900 km border; the Goldsmid Line | none | book | NONE | CIA World Factbook (909 km) | 2 |
| [~59%] | Balochistan gives 40% of Pakistan's gas | none | govt statistic | NONE | Pakistan Energy Yearbook; OGRA (lead) | 1 |
| [~62%-63%] | 7,000 disappeared; Pakistan second last on "the UN's gender gap report" | clip | news outlet | NONE | WEF Global Gender Gap Report, weforum.org | 1 |
| [~66%] | $1 trillion of resources in Balochistan | none | none | NONE | widely repeated estimate, origin unclear (lead) | 3 |
| [~67%] | poverty 65% (Balochistan), 80% (Sistan-Baluchestan) vs 28% national | none | multilateral | NONE | Pakistan MPI report (UNDP/PIDE); Statistical Centre of Iran (lead) | 1 |
| [~79%] | Jaish al-Adl attack on 15 Dec 2023 killed 11 police | none | news outlet | NONE | wire, Dec 2023 | 2 |
| [~81%-85%] | Iranian strike killed two children; Pakistani strike killed nine | clips | news outlet | NONE | ISPR and Iranian officials via wires | 2 |
| [~94%] | "raising a snake in your backyard" | none | none | NONE | echoes Hillary Clinton's 2011 remark in Islamabad (lead) | 3 |
| [~96%] | "war is a funny game" | "as once a great man said" | none | VAGUE | the film WarGames (1983), not a "great man" (lead) | 3 |

**B. Unsourced load-bearing numbers**
- $1 trillion of resources [~66%].
- Poverty 65% / 80% / 28% [~67%] (the core grievance).
- 40% of Pakistan's gas [~59%].

**C. Research moves**
- Built a 1947 to 2024 timeline from history summaries and news archives.
- Used maps throughout (Goldsmid Line, Gwadar, Chabahar).
- Heavy clip use as evidence and pacing.
- One repeated thesis: they had "no real problem", their "bosses were fighting".
- India-centred lessons at the end.

**D. Research path reconstruction**
1. News: "Iran strikes Pakistan 16 Jan 2024 Jaish al-Adl".
2. "Iran Pakistan relations history" (encyclopedias, explainers).
3. "Iran support Pakistan 1965 1971 war".
4. "1979 Iranian revolution Pakistan relations Afghanistan".
5. "1998 Mazar-i-Sharif Iranian diplomats killed".
6. "Balochistan resources gas share poverty".
7. "Baloch long march Islamabad Dec 2023" clips.
8. Lessons drafted from the thesis.

**E. Suspect claims**
- (TOP) "While Iran was backing the Soviet Union" in Afghanistan [~46%]. Why suspect: after 1979 Iran opposed the Soviet invasion and backed Shia mujahideen groups. Type: wrong number (wrong history). Check: academic histories of the Soviet-Afghan war; UN General Assembly votes of 1980.
- (TOP) Pakistan and the US were "incubating a militant group" known today as the Taliban in the 1980s [~46%]; repeated in #152 [~32%]. Why suspect: in the 1980s the US and Pakistan backed the mujahideen; the Taliban formed in 1994, backed by Pakistan. Type: mixed definitions (conflation). Check: Ahmed Rashid, "Taliban" (2000); US Congressional Research Service reports.
- (TOP) Khomeini expelled Americans because they were "selling Iranian oil to the world" [~39%]. Why suspect: oil nationalisation was 1951 (Mossadegh) and the 1953 coup; 1979 had wider causes. Type: oversimplified.
- Pakistan second last on "the UN's gender gap report" [~63%]. Why suspect: the report is the World Economic Forum's. Type: misattribution (clip). Check: WEF Global Gender Gap Report 2023.
- Balochistan "accounts for 40% of Pakistan's entire gas production" [~59%]. Why suspect: the share has fallen as Sindh fields grew. Type: outdated (possible). Check: Pakistan Energy Yearbook 2022.
- "as once a great man said" [~96%]. Type: misattribution (film line).
- Iran is "already at war with the West" [~6%]. Type: stretched claim.
- For the US war is "an instrument of economic growth" [~97%]. Type: opinion as fact.

**F. Story bank**
- Incidents: Jan 2024 strikes [~0%] (hook); the Shah's support in 1965 and 1971 [~8%] (twist: friend turned foe); the 1979 revolution [~34%]; Iranian diplomats killed in 1998 [~50%] (turning point); the Rask police station attack, Dec 2023 [~79%] (trigger); the Baloch long march [~70%] (emotion).
- Analogies: proxy alignment as "their bosses were fighting" [~48%] (works as a frame); the relationship status "it's just complicated" [~25%]; funding militants as "raising a snake in your backyard" [~94%] (strong moral, origin uncredited); the US "escapes the crime like a wizard" [~11%].
- Worked examples: none numeric.
- Knots: "how did best friends become arch enemies" [~25%] closes [~53%]; "why did Iran suddenly fire missiles" [~79%] closes [~81%]; the "no real problem" refrain at [~41%], [~48%], [~73%] and [~86%].
- Emotion: "this seems like such a lame excuse isn't it" [~86%]; enforced disappearances [~62%].

**G. Language bank**
- "you will be shocked to know" [~8%]
- "escapes the crime like a wizard" [~11%]
- "you can just say that it's just complicated" [~25%]
- "it just looked perfect" [~29%]
- "this seems like a fair point right" [~39%]
- "well guess what" [~39%]
- "so do you realize" [~41%]
- "long story short" [~53%]
- "cherry on the cake" [~59%]
- "but the catch was" [~71%]
- "and the funny part is" [~73%]
- "these are the dark but brutal lessons" [~98%]

**H. What a copycat would miss:** one refrain repeated four times ("they had no real problem") turns a messy 75-year history into one thesis the viewer can retell.

**I. Loophole and fix:** history is squeezed into a US-blame thesis, and two of the errors (Iran backing the USSR, the Taliban's origin) are exactly the facts that support the thesis. **Rule:** check every historical alliance claim against an academic history or a government archive, and check hardest the claims that support our own thesis.

---

### 149. Why Gujarat's Gift City is a GAME CHANGER for INDIA? Economic Case Study (eCoOsDrbics, ~late Dec 2023 to Jan 2024 (I, liquor rule eased 22 Dec 2023), 21:53, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%-2%] | cold open praising GIFT City and Modi | promo montage | promo video | NONE | GIFT City / party promotional video (lead) | 3 |
| [~5%] | GFCI ranks GIFT City as progressive | clip | think tank | NAMED | Global Financial Centres Index (Z/Yen), longfinance.net | 2 |
| [~12%-13%] | corporate tax: India 25.17%, Dubai 0%, Malaysia 3%, Singapore 17% | none | govt statistic | NONE | Income Tax Dept; UAE Ministry of Finance; LHDN Malaysia; IRAS Singapore | 1 |
| [~23%-24%] | IP cases take 4-6 years in India vs 3-18 months in Delaware | none | none | NONE | Delaware Court of Chancery statistics (lead); DAKSH India (lead) | 3 |
| [~27%-28%] | 40M+ cases pending; 70,000+ in the SC; pendency +2.8% a year; an SC case takes 13.5 years | news clips | news outlet | NONE | National Judicial Data Grid, njdg.ecourts.gov.in; SC statistics | 2 |
| [~45%] | Tata Motors and ICICI raised money through ADRs | none | company filing | NONE | SEC EDGAR 20-F filings | 1 |
| [~57%-58%] | GIFT a pillar of the $5T goal; 23 international banks (JP Morgan, Barclays, HSBC) | clips | news outlet | NONE | IFSCA annual report, ifsca.gov.in | 1 |
| [~61%] | the IFSC is treated as foreign territory under forex law | none | law/regulation | NONE | FEMA (IFSC) Regulations 2015; IFSCA Act 2019 | 1 |
| [~63%-64%] | 10-year tax holiday out of 15; no GST; no stamp duty | none | law/regulation | NONE | Income Tax Act s.80LA; GST notifications; Gujarat stamp duty notification | 1 |
| [~65%] | single window clearance | none | regulator | NONE | IFSCA single window IT system | 1 |
| [~78%] | fund managers deduct 100% of income for 10 years | none | law/regulation | NONE | Income Tax Act s.80LA | 1 |
| [~79%] | dispute resolution with SIAC | none | founder/official statement | NAMED | SIAC / GIFT City arbitration announcements (lead) | 2 |
| [~86%] | IFSC monthly turnover $62.8B; banking assets $48B; $632B banking transactions | none | regulator | NONE | IFSCA bulletins / PIB (lead) | 1 |
| [~91%] | alcohol now allowed; one utility tunnel for the city | none | law/regulation | NONE | Gujarat notification, 22 Dec 2023; GIFT City site | 1 |
| [~96%] | missing products: forwards, swaps, SPACs (caption "SPSS") | "we spoke to the MD of kotak" | interview/podcast | NAMED | primary interview (lead: Nilesh Shah) | 1 |

**B. Unsourced load-bearing numbers**
- Tax rates for Dubai, Malaysia, Singapore [~12%] (the base of the "startup flipping" problem).
- Delaware vs India case timelines [~23%].
- IFSC turnover, assets and transactions [~86%] (the "results" payoff).

**C. Research moves**
- Stacked four problems before revealing the solution.
- Self-insert tax structure (Think School India vs "Think Singapore") with a full calculation.
- ADRs and US-stock apps explained with hypotheticals; offered a timestamp skip.
- Read IFSC tax and forex rules.
- Interviewed an industry MD for the challenges section.

**D. Research path reconstruction**
1. "GIFT City IFSC explained tax benefits" (IFSCA site, GIFT City site).
2. "corporate tax rate Singapore UAE Malaysia" (tax tables).
3. "startup flipping India" (news, policy reports).
4. "court pendency India NJDG" clips; Delaware Chancery speed.
5. "how ADR works Indian companies" and "how Indian apps buy US stocks" (broker FAQs).
6. "IBU GIFT City", "NSE IFSC US stocks".
7. "GIFT IFSC banking assets turnover 2023" (IFSCA data).
8. Expert call: Kotak Mutual Fund MD.
9. Gujarat liquor permission, Dec 2023.

**E. Suspect claims**
- (TOP) "Malaysia stands at 3%" [~12%]. Why suspect: Malaysia's corporate tax is 24%; 3% is the Labuan offshore regime. Type: wrong number (regime confusion). Check: LHDN Malaysia corporate tax page; Labuan FSA.
- (TOP) "Dubai stands at 0%" and UAE and Qatar "used their oil money to nullify their taxes" [~3%, ~12%]. Why suspect: UAE federal corporate tax of 9% applies to financial years from 1 June 2023; Qatar levies 10%. Type: outdated; wrong number. Check: UAE Ministry of Finance corporate tax law; Qatar General Tax Authority.
- (TOP) The startup-flipping royalty example [~15%-20%]. Why suspect: it ignores Indian withholding tax on royalties, transfer pricing rules and anti-avoidance rules (GAAR, place of effective management), and presents the structure as an easy legal saving. Also "scenario A ... 2.17 crores" is a caption error for 25.17. Type: oversimplified; omission. Check: Income Tax Act s.9, s.195, s.92; India-Singapore DTAA.
- HDFC "opened their own branches in the US" [~33%]. Why suspect: HDFC Bank's overseas branches are in Bahrain, Hong Kong, Dubai and GIFT City, not the US (I). Type: wrong number (wrong example). Check: HDFC Bank annual report, overseas branches.
- if the US broker fails "Indian laws will not protect you" [~53%]. Why suspect: US SIPC protection covers broker failure for customers. Type: stretched claim (half-truth).
- IFSC results here [~86%] vs #153 ("$58 billion" banking transactions by July 2023) [#153 ~85%]. Type: internal inconsistency (across episodes). Check: IFSCA bulletin for the same month.
- "GIFT city is India's first smart city" [~59%]. Type: single source as fact (promoter's marketing claim).

**F. Story bank**
- Incidents: foundation laid in 2008 during the global crisis [~4%] (contrast hook); Gujarat relaxing the liquor rule (Dec 2023) [~91%] (proof of the lifestyle push); the Kotak MD conversation [~96%] (insider insight).
- Analogies: "an offshore zone within onshore India" [~61%]; the single utility tunnel, "no need to excavate the roads" [~91%] (concrete and exact).
- Worked examples: Think School India with ₹100 crore profit paying ₹90 crore royalty to Think Singapore [~15%-20%]; "Wut's Idly Company" needing a dollar loan for a New York store [~31%], reused at [~67%]; a Think School ADR at ₹10,000 a share and ₹80 per dollar = $125 [~44%]; the "Indian Wall Street company" app holding Apple shares in its own name [~48%].
- Knots: four problems opened [~12%-55%] and closed one by one [~63%-82%]; "are we ready to compete with Dubai and Singapore" [~86%] left open.
- Emotion: "10 freaking years" [~5%]; "absolutely mind-blowing" [~85%].

**G. Language bank**
- "but you know what guys" [~4%]
- "sounds crazy isn't it" [~6%]
- "even though I have a lot of disagreements" [~8%]
- "let's understand this using a story" [~14%]
- "this is a lot of money right" [~16%]
- "please skip to this time stamp" [~40%]
- "you might say bro what are you saying" [~47%]
- "here's the catch guys" [~48%]
- "this master stroke of Indian government" [~63%]
- "cherry on the cake" [~72%]
- "three magical superpowers" [~82%]
- "a revolutionary idea or ... a revolution itself" [~98%]

**H. What a copycat would miss:** all four problems are told with the channel itself or a fictional idli chain as the victim, so the solution lands as relief for "us", not as a policy note.

**I. Loophole and fix:** tax comparisons are from memory and out of date, and the tax-avoidance example skips the rules that block it. **Rule:** take every tax rate from the tax authority's own page with an "as of" date, and list the anti-avoidance rules next to any tax-structure example.

---

### 150. The Honest BJP Report Card (Analysed with Stats): Were the Promises Fulfilled? (e58amA-TqiM, ~late Dec 2023 to early Jan 2024 (I, "next 5 months", "as of December 2023"), 26:36, views: not in repo data)

**A. Source ledger** (the densest video in the batch; main rows only)

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~4%] | read "countless reports" and the whole manifesto | own research | party document | NAMED | BJP Sankalp Patra 2019, bjp.org | 1 |
| [~14%] | full tracker in the description | own document | own calculation | NAMED | description link | 2 |
| [~18%] | terror strikes 9,321 (2004-13) vs 2,132 (2014-Aug 2022), down 77% | none | govt statistic | NONE | MHA annual reports / Parliament answers (lead) | 1 |
| [~19%] | Kashmir incidents 959 to 654 (-32%); civilian deaths -14% | none | govt statistic | NONE | MHA J&K data (lead) | 1 |
| [~21%] | Manipur violence "since May this year" | news clip | news outlet | NONE | news 2023 | 2 |
| [~23%] | police modernisation ₹18,000+ crore (later ₹18,636 crore) | none | budget/scheme document | NONE | MHA scheme for Modernisation of Police Forces (lead) | 1 |
| [~24%] | 152.4 police per lakh vs "UN recommended" 222 | "the answer given by the government in Parliament" | parliament answer | NAMED | Lok Sabha/Rajya Sabha answer citing BPR&D data (sansad.in) | 1 |
| [~26%] | 16,833 stations; 257 without a vehicle; 638 without a phone; 143 without wireless (2020) | none | govt statistic | NONE | BPR&D Data on Police Organisations, 1.1.2020 (bprd.nic.in) | 1 |
| [~27%] | crimes against women 2.44 lakh (2012) to 4.28 lakh (2021), "42.96%" | "the national crimes record Bureau" | govt statistic | NAMED | NCRB Crime in India, ncrb.gov.in | 1 |
| [~29%] | crime rising 2020-22 in UP, MP, Haryana | NCRB | govt statistic | NAMED | NCRB Crime in India 2022 | 1 |
| [~32%] | defence exports up 10x since 2016-17; 85 countries | none | govt statistic | NONE | PIB / Ministry of Defence | 1 |
| [~40%-42%] | farmer income "9,000 to 18,000"; real growth +7.5%, +0.44%, -1.5% | none | survey/poll | NONE | NSSO SAS 70th and 77th rounds; an economist's analysis (lead) | 1 |
| [~46%-47%] | food grain 311 MMT; storage 145 MMT (53%); "130%" abroad; losses "up to 30%" | "according to the sources mentioned" | govt statistic | VAGUE | Dept of Agriculture estimates; FCI/DFPD storage data; NABCONS 2022 loss study | 1 |
| [~49%-51%] | land records 94% digitised; PMKSY 47.46%; 1.9M in PM-KMY | none | govt statistic | NONE | DILRMP MIS; PMKSY and PM-KMY dashboards | 1 |
| [~55%] | average growth: UPA 6.8% vs NDA 5.7% | "this chart" | govt statistic | NONE | MoSPI national accounts (back series) | 1 |
| [~56%] | inflation 5.1% vs 8.1% | none | govt statistic | NONE | MoSPI CPI; RBI | 1 |
| [~58%-61%] | FRBM cap 3%; FD averages: Modi-1 3.6%, Modi-2 6.5%, Vajpayee 5.3%, MMS-1 4%, MMS-2 5.2% | none | budget/scheme document | NONE | RBI Handbook of Statistics, Centre's fiscal deficit table | 1 |
| [~61%] | FDI $500B, 65% more than under the UPA | "according to the Finance Minister" | founder/official statement | NAMED | FM statement / PIB (lead) | 1 |
| [~63%] | debt must not exceed 40% of GDP for developing countries | "this UN paper" | multilateral | VAGUE | unidentified paper (lead) | 3 |
| [~64%] | public debt 75% (FY20), 88.5% (FY21), 81% (FY23) | "this chart" | multilateral | NONE | IMF WEO, general government debt | 1 |
| [~65%-66%] | interest = 21.6% of spending and 39.1% of revenue receipts (2021-22); RBI says under 10% for states | none / "the RBI recommendation" | budget/scheme document | VAGUE | Union Budget 2021-22 actuals; RBI State Finances report | 1 |
| [~68%] | Make in India: 25% of GDP and 100M jobs by 2022 | none | budget/scheme document | NONE | Make in India / National Manufacturing Policy 2011 | 1 |
| [~69%] | manufacturing share fell from 15% to just above 13% | "this chart" | govt statistic | NONE | MoSPI GVA by sector | 1 |
| [~69%-71%] | manufacturing jobs 51M to 27.3M (-46%); farm jobs 145.6M to 151.8M; services 119.7M to 127M | none | survey/poll | NONE | CMIE Consumer Pyramids Household Survey (reported 2021) | 2 |
| [~75%-77%] | NH: 60,000 km promised; 50,000 km added; 1,45,155 km now; 12.1 to 28.6 km a day | "as for the official data" | govt statistic | VAGUE | MoRTH annual report 2022-23 | 1 |
| [~79%] | Guinness record: 75 km of continuous bituminous road (Amravati-Akola) | clip | news outlet | NONE | NHAI release, Jun 2022 | 1 |
| [~80%] | 58,812 km rail electrified = 90% of broad gauge (31 Mar 2023); 37,011 km since 2014 | none | govt statistic | NONE | Indian Railways / CORE, PIB | 1 |
| [~81%-82%] | Eastern DFC fully operational; Western DFC 70% | none | govt statistic | NONE | DFCCIL, dfccil.com | 1 |
| [~83%-84%] | major port capacity about 871 to 1,610+ MTPA; turnaround under 24 h vs 42 h | none | govt statistic | NONE | MoPSW annual report; Indian Ports Association | 1 |
| [~85%-87%] | BharatNet deadline now 2025; renewables 69% of the 175 GW goal; piped water 72%; metro in 22 cities | none | govt statistic | NONE | USOF/BBNL; MNRE; JJM dashboard; MoHUA | 1 |
| [~90%-91%] | PMAY-G 2.1 of 2.94 crore houses (72%) as of 6 Jan 2023; urban 51% | none | govt statistic | NONE | PMAY-G AwaasSoft; PMAY-U MIS | 1 |
| [~92%-93%] | 56.2% use LPG/PNG; poorest 20% with electricity 53% to 86% | "the fifth National Family Health survey" | survey/poll | NAMED | NFHS-5 India report, rchiips.org | 1 |
| [~94%] | 78% of adults have a bank account (2021) | none | multilateral | NONE | World Bank Global Findex 2021 | 1 |
| [~94%] | 95.4% of surveyed households have toilet access | none | survey/poll | NONE | NSO / NFHS (lead) | 1 |
| [~95%] | poverty fell to 10% in 2021 | "as per the UNDP estimates" | multilateral | NAMED | World Bank PIP at $2.15, or UNDP-OPHI MPI 2023 (16.4%) (lead) | 1 |
| [~97%] | women's reservation bill passed | none | law/regulation | NONE | Constitution (106th Amendment) Act 2023 | 1 |

**B. Unsourced load-bearing numbers**
- Terror strikes 9,321 vs 2,132 [~18%] (the security verdict).
- Post-harvest losses "up to 30%" and "130%" storage abroad [~47%].
- The farmer real-income series [~42%].
- CMIE job numbers, unnamed [~69%].
- Port turnaround times [~84%].

**C. Research moves**
- Manifesto-to-data audit: list every promise, find a dataset, keep a tracker document.
- 5-category scorecard with tallies.
- Parliament answers, NCRB, NFHS, ministry dashboards.
- UPA vs NDA averages as the default benchmark.
- Tested the "policing is a state subject" objection by checking BJP-ruled states [~28%-29%].
- Taught real vs nominal income before using it.
- Openly reported missing data ("we tried fetching the data for 2023" [~26%]; "we couldn't find any data" [~33%]).

**D. Research path reconstruction**
1. Download the 2019 BJP manifesto; list promises by category.
2. For each promise, search the ministry dashboard, PIB release or Parliament answer.
3. Security: MHA terror data; BPR&D police data (via a Parliament answer); NCRB.
4. Agriculture: SAS farmer income; FCI storage; scheme dashboards.
5. Economy: MoSPI GDP and CPI; RBI fiscal tables; IMF debt; FM statement on FDI.
6. Make in India: MoSPI GVA; CMIE employment.
7. Infrastructure: MoRTH, Railways, MoPSW, MNRE, JJM.
8. Social: PMAY, NFHS-5, Findex, poverty estimates.
9. Build the tracker document; note the gaps.

**E. Suspect claims**
- (TOP) Crimes against women from 2.44 lakh to 4.28 lakh is "a 42.96% increase" [~27%]. Why suspect: (4.28 - 2.44) / 2.44 = 75%; 43% is the change divided by the new value. Registered crime also rises with better reporting after the 2013 law changes. Type: arithmetic error; mixed definitions (reported vs actual). Check: NCRB Crime in India 2012 and 2021 tables.
- (TOP) "United Nations recommended ratio of 222" [~24%]. Why suspect: no UN body has set such a standard; it is a repeated myth, even in some official replies. Type: rumour as fact. Check: UNODC statements on police-population ratios; BPR&D notes.
- (TOP) Poverty: UNDP measures poverty at the "$1.25 a day mark if I'm not wrong", and "$1.25 ... that's less than ₹150 a day" [~96%]. Why suspect: UNDP uses a multidimensional index; $1.25 is the old World Bank line (2005 PPP); PPP dollars cannot be converted at the market rate, so the ₹150 test is wrong. Type: mixed definitions; unit/definition error. Check: World Bank Poverty and Inequality Platform; UNDP-OPHI Global MPI 2023.
- "Post harvest losses of up to 30%" [~47%]. Why suspect: the NABCONS 2022 study found cereal losses of about 4-6%; 30% fits some fruits and vegetables. Type: cherry-picked comparison (upper bound used). Check: NABCONS report for MoFPI (2022).
- "according to this UN paper" debt must stay under 40% of GDP [~63%]. Why suspect: the paper is not identified; published thresholds differ widely. Type: misattribution (vague). Check: identify the paper.
- "I'm assuming that for central also" about 10% [~66%]. Type: unsourced (an on-air assumption used as a benchmark).
- "the RBI recommends" 2 to 6% inflation [~56%]. Why suspect: the target (4%, band 2-6%) is set by the government under the RBI Act. Type: misattribution.
- Manufacturing jobs fell from 51M to 27.3M, "just before the pandemic" [~69%]. Why suspect: these are CMIE survey numbers (unnamed) that clash with PLFS, and 2020-21 is during the pandemic. Type: single source as fact; wrong date. Check: CMIE release 2021; PLFS 2020-21.
- "burning for one full month" [~23%]. Why suspect: by late 2023 the Manipur violence had run about 8 months. Type: stretched claim (understatement).
- Nominal farmer income "from 9,000 to 18,000" [~40%]. Why suspect: NSSO SAS gives ₹6,426 (2012-13) and ₹10,218 (2018-19) a month. Type: unsourced; wrong number (likely). Check: NSSO SAS 77th round.
- Agriculture: 3 of 7 promises met, "so this is again a success" [~52%]. Type: internal inconsistency.
- Port turnaround "less than 24 hours" vs "42 hours in 2014" [~84%]. Why suspect: average major-port turnaround fell from about 4 days to about 2 days; under 24 h may be a subset. Type: cherry-picked comparison (possible). Check: MoPSW annual report; Indian Ports Association.
- Caption errors: "9783 km" (likely 91,287 km in 2014) [~77%]; "decrease increase" [~18%]. Type: caption error.

**F. Story bank**
- Incidents: Manipur violence clips [~21%] (emotion and balance); CAA and NRC protests [~34%]; the NHAI Guinness record clip [~79%] (proof); the women's reservation bill [~97%] (close).
- Analogies: real vs nominal income: income +100% and prices +100% means no gain [~40%] (exact).
- Worked examples: the $1.25 = ₹150 a day test [~96%] (wrong, see E).
- Knots: four questions in the hook [~5%] answered category by category; "where was this ₹18,636 crore spent?" [~30%] left open and put to BJP politicians.
- Emotion: "respectfully ask the government what about Manipur" [~20%]; "how can a person survive" on ₹150 a day [~96%].

**G. Language bank**
- "2024 is a big big deal" [~0%]
- "the ultimate question over here is" [~2%]
- "we went through countless reports and stats" [~4%]
- "read and eliminate all kinds of biases" [~14%]
- "I want to respectfully ask the government" [~20%]
- "you would be shocked to know" [~25%]
- "we tried fetching the data for 2023" [~26%]
- "this is an absolutely fair point" [~28%]
- "if a BJP politician is watching this video" [~30%]
- "I just want to leave the verdict to you" [~56%]
- "I'm assuming that" [~66%]
- "if I'm not wrong" [~96%]
- "clouding your judgment with my bias" [~98%]

**H. What a copycat would miss:** the honesty signals (gaps admitted, a direct question to the ruling party, the "state subject" objection tested) build more trust than any single number.

**I. Loophole and fix:** 70+ numbers, many from undated dashboards, with arithmetic and definition errors on the most emotional lines (crime, poverty). **Rule:** for a report-card video, every number gets a row in a published tracker (source, date, definition), and every percentage change is recomputed by script before recording.

---

### 151. The Genius Strategy of Coca Cola to beat Pepsi | Business War: PEPSI VS COCA COLA (b9rLMlN5QnU, ~early Jan 2024 (I, "the new year is finally here"), 15:36, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~3%] | Crystal Pepsi sold $474M in year one; 2.4% of the US soft drink market | none | magazine/long-form | NONE | 1993 trade press (Beverage Digest, NYT), often via Wikipedia (lead) | 3 |
| [~5%] | Time named it among the "top 10 failures of all time" | "Time magazine" | magazine/long-form | NAMED | TIME, "Top 10 Bad Beverage Ideas" (2010) (lead) | 2 |
| [~5%-7%] | an executive admits an "epic fail"; people did not buy again | clip, speaker unnamed | interview/podcast | NONE | David Novak interviews and book (lead) | 2 |
| [~16%] | 90% refund if 90% done in 90 days (sponsor) | sponsor | sponsor claim | NAMED | sponsor | 3 |
| [~20%] | the clear craze; Tab Clear test markets | clips and narration | news outlet | NONE | 1992-93 news | 2 |
| [~26%-27%] | P&G clear soap after 100 years; translucent Game Boy; iMac | clips / none | company filing | NONE | company histories (lead) | 2 |
| [~29%-30%] | shares: Coca-Cola 19.7%, Pepsi 17.8%, Diet Coke 8.7%, Diet Pepsi 5.7% | none | industry body | NONE | Beverage Digest 1992 (lead) | 2 |
| [~32%] | a new Pepsi product usually took 3 years; Crystal took 9 months | none | none | NONE | (lead: Kumar and Novak interviews) | 3 |
| [~38%] | the Super Bowl peaks at 100M viewers | none | govt statistic | NONE | Nielsen ratings | 2 |
| [~39%-40%] | 2021 Super Bowl ads returned 360% on average | "according to Kanto research" (Kantar, caption) | consultancy/broker report | NAMED | Kantar study, 2021 (lead) | 2 |
| [~40%] | a 30-second ad costs $7M | none | news outlet | NONE | broadcaster ad-rate reports, 2023 | 2 |
| [~44%-52%] | R&D head Surinder Kumar warned of a UV "shoe polish" taste; had to copy Pepsi without the recipe | "in the words of Surinder" | interview/podcast | NAMED (person, not outlet) | Surinder Kumar interviews (lead) | 2 |
| [~58%] | research on product congruence | "multiple research papers" | academic paper | VAGUE | Mandler (1982); Meyers-Levy and Tybout (1989) (lead) | 1 |
| [~63%] | Vim's "100 lemons" is not in the ingredients | own check of label and website | personal experience | NAMED (own check) | product back label; brand website | 1 |
| [~69%] | 12 oz Pepsi 150 calories vs Crystal 130 | none | company filing | NONE | 1990s nutrition labels (lead) | 2 |
| [~72%-84%] | Tab Clear launched to die and take Crystal Pepsi down ("kamikaze") | none | book | NONE | Sergio Zyman, "The End of Marketing as We Know It" (1999) (lead) | 2 |

**B. Unsourced load-bearing numbers**
- $474M and 2.4% [~3%] (the hook paradox).
- 3 years vs 9 months [~32%] (the "rushed launch" cause).
- The 1992 cola shares [~29%].

**C. Research moves**
- Built a context montage of the clear craze across industries.
- One consultancy study (Kantar) for Super Bowl economics.
- An Indian-origin character (Surinder Kumar) as the hero inside the failure.
- Translated an academic idea (congruence) with three Indian products.
- Checked a product label themselves (Vim).

**D. Research path reconstruction**
1. "Crystal Pepsi failure why" (long reads, Wikipedia).
2. "clear craze 1990s products".
3. "cola market share 1992".
4. "Super Bowl ad ROI Kantar", "Super Bowl ad cost".
5. "Surinder Kumar Crystal Pepsi interview".
6. "product congruence consumer research".
7. "Tab Clear kamikaze Zyman".
8. Indian examples: the Vim label; Dettol vs Savlon.

**E. Suspect claims**
- (TOP) Time put it "among the top 10 failures of all time" [~5%]. Why suspect: Time's list was "Top 10 Bad Beverage Ideas". Type: stretched claim. Check: TIME archive (2010 list).
- (TOP) 7Up and Sprite use green bottles because "the real reason" is UV protection [~46%-47%]. Why suspect: Sprite moved to clear bottles in 2022-23 for recycling; colour is also branding. Type: outdated; stretched claim. Check: Coca-Cola press release, July 2022.
- (TOP) "the trend of light beer" as part of the clear craze [~26%]. Why suspect: light beer is about calories; the clear drinks were Zima and clear malt beverages. Type: wrong number (wrong example).
- "Within just 9 months ... pulled out" [~4%]. Why suspect: national launch Dec 1992, reworked and dropped by early 1994 (I). Type: wrong date (compressed timeline). Check: 1993-94 news archive.
- Super Bowl ROI "360%" from 2021 used for a 1993 decision [~40%]. Type: cherry-picked comparison (anachronistic support stat).
- The title credits Coca-Cola's "genius strategy", but Tab Clear's effect is asserted, not measured (I). Type: correlation as cause.

**F. Story bank**
- Incidents: the 1993 Super Bowl launch [~42%]; Surinder Kumar told to copy Pepsi without the secret recipe [~52%] (emotion, underdog inside a failure); WWII kamikaze clips [~75%]; the Tab Clear launch [~79%] (twist).
- Analogies: the kamikaze pilot as a product launched to die and take the rival with it [~72%] (vivid and exact); congruence through a silent electric sports car vs a roaring one [~60%]; Vim's "100 lemons" [~63%]; Dettol's sting vs Savlon [~65%] (three Indian mappings of one theory).
- Worked examples: none numeric.
- Knots: "what exactly went wrong" [~43%] closes with two reasons [~86%]; "how did Coca-Cola kill Pepsi's opportunity" [~6%] closes [~79%-86%].
- Emotion and humour: "it has to freaking roar" [~62%]; "scared the hell out of Coca-Cola" [~3%].

**G. Language bank**
- "it scared the hell out of" [~3%]
- "but you know what within just 9 months" [~4%]
- "something shocking happened" [~4%]
- "this is a story that dates back to" [~19%]
- "10 times crazier than IPL" [~38%]
- "for those who don't know" [~37%]
- "so hear me out" [~57%]
- "my question to you is" [~61%]
- "I know it's not logical but" [~62%]
- "Coke went into attack mode" [~71%]
- "the world will ... call you a fool" [~97%]

**H. What a copycat would miss:** three everyday Indian products make a 1990s American marketing theory feel obvious to an Indian viewer.

**I. Loophole and fix:** the story leans on uncited magazine-level facts and a 2021 ROI stat for a 1993 decision. **Rule:** for a foreign historical case, cite sources from that period (trade press of the year, the executives' own books), and never use a stat from a different decade as support.

---

### 152. How the Red Sea War will affect the Indian Economy? EXPLAINED IN 8 mins (nqqPFXv8pAk, ~late Dec 2023 to early Jan 2024 (I), 13:44, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~1%] | IDF images of a hostile aerial target; Houthi attacks | clips | news outlet | NONE | wires, Dec 2023 | 2 |
| [~2%] | Galaxy Leader hijacked on 19 Nov | none | news outlet | NONE | wires, 19-20 Nov 2023 | 2 |
| [~5%] | 37 attacks on commercial ships | none | news outlet | NONE | US CENTCOM tallies; maritime security firms (lead) | 2 |
| [~7%-8%] | an India-bound ship hit; Indian Navy surged warships | clips | news outlet | NONE | Indian Navy statements, Dec 2023 | 2 |
| [~14%] | basmati costs could rise 15-20% | clip | news outlet | NONE | news (lead) | 2 |
| [~30%-36%] | Houthi history; Iran and Hezbollah back them; Saudi and US back the government | none | book | NONE | CFR backgrounder; reference works (lead) | 2 |
| [~38%] | Houthis now target other countries' ships | "several reports say" | news outlet | VAGUE | news | 3 |
| [~45%-49%] | Red Sea ~2,000 km; Cape route adds 8,900 km and 2 weeks; Bab-el-Mandeb 26 km wide | none | govt statistic | NONE | US EIA chokepoints page; shipping analyses (lead) | 2 |
| [~51%-52%] | $1T of goods a year; 30% of containers; 7-10% of oil; 8% of LNG | none | govt statistic | NONE | US EIA World Oil Transit Chokepoints; Suez Canal Authority (lead) | 1 |
| [~54%-55%] | Ever Given held up ~$9.6B a day ($400M an hour), $54B in 6 days | none and clip | news outlet | NONE | Lloyd's List estimate, Mar 2021 (lead) | 2 |
| [~59%-60%] | 20% of our exports, $200B, pass this route | none | none | NONE | GTRI or Commerce ministry notes (lead) | 2 |
| [~65%-67%] | war-risk insurance up from 0.2% to 0.5% per voyage | "Bloomberg says" | news outlet | NAMED | Bloomberg, Dec 2023 | 2 |
| [~69%] | Red Sea traffic down 40% in 3 weeks | "this chart" | tracker | NONE | Clarksons / IMF PortWatch / Lloyd's List (lead) | 2 |
| [~72%-80%] | Panama: 6% of sea trade; 38-40 ships a day; 50% fewer in Dec; depth 27 m to 25 m; ships need 26 m | clips / none | regulator | NONE | Panama Canal Authority advisories, pancanal.com | 1 |
| [~87%-88%] | freight to Europe and US up 20-40%; EU is India's 2nd largest export market | none | industry body | NONE | FIEO / GTRI statements (lead) | 2 |
| [~89%-91%] | Kanpur ships ₹300 cr a month to Europe; ₹5,500 cr last year; ₹100 cr held back | none | news outlet | NONE | local news quoting an exporters' body (lead) | 2 |
| [~91%] | basmati exports ₹38,524 cr ($4.7B) in FY23 | none | govt statistic | NONE | APEDA export statistics, apeda.gov.in | 1 |
| [~92%-93%] | basmati freight $600 to $2,000 per 20-ton container | "the former president of all-India rice exporters Association" | industry body | NAMED (role) | AIREA statement via news (lead) | 2 |

**B. Unsourced load-bearing numbers**
- 37 attacks [~5%].
- "20% of our exports or $200 billion" [~59%] (India's stake).
- Traffic down 40% [~69%].
- The Kanpur figures [~89%-91%].

**C. Research moves**
- Map-led geography (Yemen, Bab-el-Mandeb, Suez, Cape route, Panama).
- Chokepoint statistics.
- A precedent (Ever Given) to size the risk.
- Per-ship insurance maths ($100M ship at 0.2% vs 0.5%).
- A second, compounding crisis (the Panama drought).
- India sector impacts from local news; a cross-reference to the channel's own Adani episode.

**D. Research path reconstruction**
1. News: "Houthi attacks Red Sea Galaxy Leader".
2. "who are the Houthis" backgrounders.
3. "Bab el Mandeb share of global trade containers oil LNG" (EIA).
4. "Cape of Good Hope extra distance days".
5. "Red Sea war risk insurance premium Bloomberg".
6. "Red Sea traffic drop chart" (Clarksons, PortWatch).
7. "Panama Canal drought restrictions Dec 2023".
8. "Red Sea impact India exports basmati Kanpur" (ET, Mint, TOI).
9. APEDA basmati export data.

**E. Suspect claims**
- (TOP) Panama: "the depth of the sea has gone down" from 27 m to below 25 m, and ships "require a minimum of 26 m" [~79%-80%]. Why suspect: these numbers look like Gatun Lake's water level above sea level (about 87 ft falling to about 79 ft), not ship draft; Neopanamax draft is about 15 m (50 ft) and was cut to 44 ft. Type: unit/definition error. Check: Panama Canal Authority draft advisories, 2023.
- (TOP) "20% of our exports or $200 billion" [~59%-60%]. Why suspect: 20% of India's roughly $450B goods exports is about $90B; $200B may be total trade (exports plus imports) on the route. Type: internal inconsistency; mixed definitions. Check: GTRI note on the Red Sea (Dec 2023 / Jan 2024); Commerce ministry statements.
- (TOP) "Iran and Russia on one side" vs the US, Israel and UAE [~10%]. Why suspect: Russia and the UAE are not parties to the Red Sea fighting. Type: oversimplified.
- "Taliban was used as a proxy army" by the US [~32%]. Why suspect: repeats the #148 conflation (it was the mujahideen). Type: mixed definitions (conflation).
- Kanpur "₹300 crores every single month" vs "₹5,500 crores" a year [~90%]. Why suspect: 300 x 12 = 3,600. Type: internal inconsistency.
- "The houthis are not attacking Russian ships at all" because Russia is Iran's ally [~34%]. Type: single source as fact (speculation).
- Title "EXPLAINED IN 8 mins" for a 13:44 video. Type: stretched claim (title promise).

**F. Story bank**
- Incidents: the Galaxy Leader hijack [~2%] (hook); the Indian Navy deployment [~8%] (stake for India); the Ever Given blockage of 2021 [~54%] (precedent); the Panama "traffic jam in the sea" [~73%] (compounding); Kanpur goods held back [~91%] (local stake); basmati freight more than tripling [~93%] (payoff).
- Analogies: the Red Sea as "a massive water highway" [~44%]; chokepoints; the route as "a lifeline to Europe" [~59%].
- Worked examples: a $100M ship: insurance from $200,000 to $500,000 per voyage [~66%-67%].
- Knots: "why is this random rebel attack so so critical" [~40%] closes [~59%]; "how is the business in India being affected" [~61%] closes [~93%]; the outlook left open [~96%].
- Emotion: "in this crazy world ... nothing is impossible" [~97%].

**G. Language bank**
- "the Red Sea is officially at war" [~0%]
- "What followed next was so crazy" [~4%]
- "we all know what happens" [~15%]
- "as usual let's start from the basics" [~29%]
- "when we look deeper we found out" [~34%]
- "if this is very very clear to you" [~40%]
- "a massive water highway" [~44%]
- "you can imagine what a month-long blockade could do" [~57%]
- "this route is like a lifeline" [~59%]
- "as far as I know" [~96%]

**H. What a copycat would miss:** the order is actors, geography, global stakes, India stakes, outlook, and it ends on two named Indian products (Kanpur leather, basmati), so the viewer leaves with a concrete loss.

**I. Loophole and fix:** physical facts (canal depth, draft) and India's exposure number are wrong or inconsistent. **Rule:** take physical limits from the canal or port authority's own notices and India-exposure numbers from a named trade body, and reconcile any "% of exports" with its dollar figure before recording.

---

### 153. Is Gujarat model a Miracle or a Disaster? Indian Governance case study (wm86VOSf3rc, ~Dec 2023 to Jan 2024 (I), 20:55, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%-3%] | praise clips; riot clips; "shining lights" | promo and news montage | promo video | NONE | promotional and news footage | 3 |
| [~4%] | 2001: GDP growth 1.1%; farm growth 1%; 1/3 of villages short of water | none | govt statistic | NONE | Gujarat Socio-Economic Review, DES Gujarat (lead) | 1 |
| [~5%-6%] | GSDP ₹92,274 cr (FY01) to ₹22.6 lakh cr (FY23), up 2,349% | none | govt statistic | NONE | MoSPI state GSDP (current prices); RBI Handbook of State Statistics | 1 |
| [~6%-7%] | 4th largest state; 77% of petroleum exports; 33% of drug output; 33% of goods exports | none | govt statistic | NONE | DGCI&S state-wise exports; Gujarat govt data (lead) | 1 |
| [~9%-10%] | Vibrant Gujarat since 2003; Tata group clip | clips | news outlet | NONE | VGGS website | 2 |
| [~20%-23%] | Bhuj quake 7.7, ~20,000 dead (clip: 30,000); 2002 riots ~1,000 dead, 2,500 hurt; $4.5B loss | none and clips | govt statistic | NONE | Govt of Gujarat earthquake report; MHA reply 2005 on riot toll (lead) | 1 |
| [~27%] | GSEB 2000: revenue ₹6,280 cr, loss ₹2,246 cr, interest ₹1,227 cr | none | company filing | NONE | GSEB annual accounts; power-reform case studies (lead) | 1 |
| [~31%] | 26 drought years between 1950 and 2000 | none | govt statistic | NONE | Gujarat drought records (lead) | 1 |
| [~33%] | 6 departments; 6 to 12 months for clearances | none | none | NONE | (lead) | 3 |
| [~38%] | 11% average growth over two decades | clip | news outlet | NONE | MoSPI | 2 |
| [~41%-42%] | VGGS pledges: ₹66,000 cr (2003), ₹1.06 lakh cr (2005), ₹4 lakh cr, ₹12.34 lakh cr | "this chart" | govt statistic | NONE | iNDEXTb / Gujarat Industries Dept (lead) | 1 |
| [~42%-43%] | Reliance ₹10,606 cr Hazira (2003); Aditya Birla ₹3,000 cr (2007); Tata Nano (2009) | none | news outlet | NONE | MoU lists (lead) | 2 |
| [~58%-62%] | Nano deal in "15 days"; 6,600 jobs; Tata-Airbus ₹22,000 cr; "a few days became three days" | none and clips | founder/official statement | NONE | 2008 news (Ratan Tata); MoD release, Oct 2022 | 1 |
| [~68%-70%] | Narmada main canal 458 km; Sujalam Sufalam 332 km; 2.2M ha; SAUNI fills 115 dams | none | govt statistic | NONE | SSNNL; Gujarat Water Resources Dept | 1 |
| [~72%] | food grain from "5.7 billion tons" to "9.75 billion" | none | govt statistic | NONE | Gujarat agriculture statistics (million tonnes) | 1 |
| [~73%-75%] | T&D losses 35.27% to 20.13%; first profit ₹203 cr (2005); ₹533 cr (2010-11) | none | company filing | NONE | GUVNL annual reports | 1 |
| [~77%] | 60 SEZs over 31,900 ha by June 2010 | none | govt statistic | NONE | sezindia.nic.in | 1 |
| [~85%] | GIFT banking transactions $58B by July 2023; services exports $1M (FY16) to $614M (FY20) | none | regulator | NONE | IFSCA | 1 |

**B. Unsourced load-bearing numbers**
- GSDP up 2,349% [~5%] (the hook).
- The VGGS pledge series [~41%-42%].
- GSEB losses [~27%] and the T&D loss cut [~73%].

**C. Research moves**
- Before/after design (2001 vs FY23).
- Problem stack (power, water, clearances) before the fixes.
- State utility financials.
- Investment-pledge time series.
- Project facts (canal lengths, dam counts).
- Reused the GIFT City material from #149.
- Ratan Tata clip as testimony.

**D. Research path reconstruction**
1. "Gujarat GSDP 2001 vs 2023" (MoSPI).
2. "Bhuj 2001 earthquake deaths", "2002 riots toll economic loss".
3. "GSEB losses 2000 reform profit 2005" (GUVNL, case studies).
4. "Gujarat single window land bank GIDC".
5. "Tata Nano Sanand land days" (2008 news).
6. "Narmada canal length SAUNI Sujalam Sufalam".
7. "Vibrant Gujarat MoU value by year".
8. Reuse the GIFT City notes; Dholera basics.

**E. Suspect claims**
- (TOP) "Its GDP shot up by 2,349%" from ₹92,274 crore to ₹22.6 lakh crore [~5%-6%]. Why suspect: this is nominal (current-price) growth over 22 years, not inflation-adjusted; the same channel teaches real vs nominal in #150. Type: mixed definitions (nominal vs real). Check: MoSPI GSDP at constant prices.
- (TOP) The VGGS "investment" chart [~41%-43%]. Why suspect: these are MoU pledges; realised investment is a small share. They say "proposed" once, then call it investment. Type: mixed definitions (pledge as outcome). Check: Gujarat govt replies on MoU implementation; industrial reports.
- (TOP) "The state introduced a centralized online portal" for single window, "post 2001" [~47%]. Why suspect: Gujarat's online single-window portal came in the mid-2010s; in the early 2000s the single window was iNDEXTb. Type: wrong date (anachronism). Check: iNDEXTb history; Gujarat Single Window Clearance Act 2017.
- Quake toll "nearly 20,000" [~21%] vs clip "at least 30,000" [~23%]. Type: internal inconsistency.
- Nano deal "wrapped up in just 15 days" [~58%] vs Ratan Tata's clip "a few days became three days" [~62%]. Type: internal inconsistency.
- Food grain "5.7 billion tons ... 9.75 billion tons" [~72%]. Why suspect: Gujarat's output is in million tonnes. Type: unit/definition error (or caption error).
- The power turnaround credits interest renegotiation and technology, and leaves out Jyotigram Yojana (2003 feeder separation), the reform most often cited (I). Type: omission.
- The title asks "Miracle or a Disaster?" but no disaster-side data (HDI, nutrition, wages) is shown. Type: cherry-picked comparison (one-sided).
- "Gujarat had one major river Narmada" [~65%]. Why suspect: the Tapi, Mahi and Sabarmati also flow through Gujarat. Type: stretched claim.

**F. Story bank**
- Incidents: the Bhuj earthquake, 2001 [~20%]; Godhra and the riots [~21%]; Tata Nano leaving Singur for Sanand [~57%-62%] (proof of speed); the Tata-Airbus plant [~59%]; GSEB's first profit [~74%].
- Analogies: a government that is "customer obsessed" like a company [~91%]; land banking as reversing the usual order, acquire first, allot instantly [~55%] (exact).
- Worked examples: "would you wait" a year to set up a ₹500 crore plant? [~34%].
- Knots: "what exactly happened post 2001" [~37%] closes [~80%]; "did they just invest ... absolutely not" [~44%].
- Emotion: "whether or not you like it" [~8%]; "this was the pathetic condition of Gujarat" [~34%].

**G. Language bank**
- "very few people know that" [~4%]
- "but you know what" [~5%]
- "whether or not you like it" [~8%]
- "this is a story that dates back to" [~20%]
- "now you tell me" [~34%]
- "would you wait no right" [~34%]
- "has been absolutely crazy" [~40%]
- "well absolutely not" [~44%]
- "cherry on the cake" [~50%]
- "a simple but genius strategy" [~55%]
- "you will be stunned to know" [~85%]
- "get the basics right before you aim" [~90%]

**H. What a copycat would miss:** the order "basics first (power, water, land), then mega projects" is also the first lesson, so the structure of the video is its moral.

**I. Loophole and fix:** a "Miracle or Disaster" title with only miracle evidence, nominal growth as the headline, and pledges counted as investment. **Rule:** for any "model" or "turnaround" story, use real (constant-price) growth, realised (not pledged) investment, and at least three counter-indicators before any verdict.

---

### 154. What's happening to BYJU'S? Business Case Study (s8NWNIGObjU, ~late Nov to Dec 2023 (I, after the ED notice of Nov 2023), 20:36, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | started in 2011 with 25 students | none | founder/official statement | NONE | founder interviews (lead) | 3 |
| [~3%] | 150 million students | clip of Byju Raveendran | founder/official statement | NAMED (via clip) | company statements | 3 |
| [~4%-5%] | Prosus left the board; FEMA probe | clips | news outlet | NONE | news 2023; ED press release, Nov 2023 | 2 |
| [~6%-7%] | loss $327M / ₹4,564 cr; losses up 15x | clips | news outlet | NONE | FY21 filings via news | 2 |
| [~7%] | valuation $22B (2022) to under $3B | none | news outlet | NONE | investor markdowns via news (lead) | 2 |
| [~21%] | 2016: 5.5M downloads, 250,000 paid subscribers | "the company claimed" | founder/official statement | NAMED | 2016 press releases | 3 |
| [~21%-22%] | users 40M (2019), 80M (2021), ~150M now | none | founder/official statement | NONE | company statements | 3 |
| [~22%-23%] | revenue ₹110 cr (2016), ₹500 cr (2018), ₹2,428 cr (2021), ₹3,569 cr (2022) | "as per the last audit" | company filing | VAGUE | Think & Learn Pvt Ltd filings on MCA (via Entrackr, Inc42) | 1 |
| [~25%] | "sweet spot ... unit economics and the economies of scale" | "said in a statement and I quote" | founder/official statement | NAMED | company statement, 2022 | 1 |
| [~26%-27%] | losses ₹49 cr (2016) to ₹4,588 cr (2021), 18x; FY22 ₹2,253 cr | "as per the most recent filings" | company filing | VAGUE | MCA FY21 and FY22 financials | 1 |
| [~28%-30%] | promotion 32% of costs; FY21 marketing ₹2,250.9 cr vs revenue ₹2,428.3 cr | "this table" | company filing | NONE | FY21 annual report | 1 |
| [~34%-38%] | sales pitch in schools, malls, temples; ₹1 lakh weekly targets; fear selling | "according to Hindu Frontline" | magazine/long-form | NAMED | Frontline (The Hindu group) investigation | 2 |
| [~35%] | a chai-stall pitch | "according to rest of the world.org" | magazine/long-form | NAMED | Rest of World article | 2 |
| [~41%-42%] | 110 complaints; 54 unaware of loans; average ticket ₹66,000 | "an investigation by Ken" | magazine/long-form | NAMED | The Ken | 2 |
| [~44%] | first-loss guarantees to lending partners | none | law/regulation | NONE | RBI digital lending guidelines on FLDG (2022-23) | 1 |
| [~57%] | multi-year fees booked in year one | "according to money control" | news outlet | NAMED | Moneycontrol | 2 |
| [~60%] | Deloitte asked to defer 40% of FY21 revenue | none | company filing | NONE | FY21 audited accounts; news | 1 |
| [~62%-63%] | India revenue -38%; US +133%; Middle East +103% | "this chart" | company filing | NONE | FY21 segment data (lead) | 1 |
| [~64%-66%] | WhiteHat $300M; Epic $500M; Aakash $950M; 17 other deals | clips / none | news outlet | NONE | news archives | 2 |
| [~71%] | $1.2B Term Loan B | none | news outlet | NONE | news, Nov 2021 | 2 |
| [~83%-87%] | TLB timeline Nov 2021 to the 6 Jun 2023 default | "according to Economic Times" | news outlet | NAMED | Economic Times timeline | 2 |
| [~88%] | Western base rate from 0.2% to 5.85% | none | central bank | NONE | Federal Reserve / SOFR series | 1 |
| [~90%] | TLB price from 99 to 49 cents | "this graph" | market data | NONE | loan pricing services via news (lead) | 2 |
| [~92%] | Deloitte and 3 board members quit; BCCI case; ED alleges ₹9,000+ cr FEMA breach | none | news outlet | NONE | ED press release, Nov 2023; NCLT filings | 2 |
| [~97%] | "20 years to build a reputation" | "Warren Buffett once said" | founder/official statement | NAMED | widely attributed Buffett quote | 2 |

**B. Unsourced load-bearing numbers**
- The valuation drop [~7%].
- Acquisition prices [~66%].
- The TLB price chart [~90%].
- India -38% vs US +133% [~62%-63%].

**C. Research moves**
- Read company filings (revenue, losses, marketing split).
- Used three investigative outlets (Frontline, Rest of World, The Ken) for the sales side, all named on air.
- Explained the accrual principle with a Think School course example.
- Built an amortisation schedule for a Term Loan B.
- Followed an Economic Times timeline for the debt drama.
- Stacked 5 challenges, each making the last one worse.

**D. Research path reconstruction**
1. "BYJU'S crisis timeline" (ET, Moneycontrol).
2. Filing coverage (Entrackr, Inc42) for FY16-FY22.
3. "Byju's sales practices investigation" (Frontline, Rest of World, The Ken).
4. "Byju's loans parents FLDG".
5. "Deloitte Byju's revenue deferral".
6. "Byju's acquisitions WhiteHat Aakash Epic price".
7. "Byju's Term Loan B $1.2 billion default".
8. "Byju's TLB price cents on the dollar".
9. ED FEMA notice, Nov 2023.

**E. Suspect claims**
- (TOP) FY22 loss "₹2,253 crores" [~27%] and revenue "₹3,569 crores" [~23%]. Why suspect: these look like standalone (Think & Learn) numbers; the consolidated FY22 loss was much larger (about ₹8,245 crore) on revenue of about ₹5,298 crore (I). Type: mixed definitions (standalone vs consolidated). Check: BYJU'S FY22 consolidated financials (filed Jan 2024); MCA.
- (TOP) The war "pushed the interest rates of Western countries" up, "from 0.2% to 5.85%" [~88%]. Why suspect: hikes were mainly a response to post-pandemic inflation (the war added energy prices); the Fed funds range peaked at 5.25-5.50%. Type: correlation as cause; wrong number (unclear base). Check: FOMC statements 2022-23; SOFR series.
- (TOP) "First loss and deposit guarantee" [~44%]. Why suspect: FLDG means First Loss Default Guarantee, and RBI capped it at 5% in June 2023. Type: unit/definition error (misnamed term). Check: RBI FLDG guidelines, 8 Jun 2023.
- "From title sponsorships in IPL" [~28%]. Why suspect: BYJU'S was the Team India jersey sponsor and an IPL partner, not the IPL title sponsor (I). Type: wrong number (wrong example). Check: BCCI and IPL sponsor lists.
- India revenue "declined by 38% from 2020 to 2021" during the pandemic boom [~62%]. Why suspect: likely a result of the revenue restatement, not a fall in demand (I). Type: mixed definitions (restated vs reported).
- Clip "₹4,564 crore" vs narration "₹4,588 crore" [~7%, ~27%]. Type: internal inconsistency (small).
- "17 other companies" [~66%]. Type: unsourced.

**F. Story bank**
- Incidents: the SRK and Messi deals [~29%]; salesmen at temples and chai stalls [~34%-35%] (emotion); parents unaware they had taken loans [~41%]; Deloitte's exit [~92%]; the June 2023 default and the lawsuit against lenders [~87%].
- Analogies: marketing is "a double-edged sword" [~95%]; an acquisition "shopping spree" [~63%].
- Worked examples: a Think School course of ₹40,000 for 2 years = ₹20,000 revenue each year [~55%]; a ₹60,000 three-year course booked in one year [~59%]; Company X's $100M Term Loan B at 5%, 1% repaid a year, $95M bullet at the end [~73%-77%] (arithmetic correct).
- Knots: "how did this company incur such heavy losses" [~27%] opened, closed through 5 challenges [~28%-92%]; "will they repay by March?" left open [~91%].
- Emotion: parents frightened that their child would fail [~38%]; "Yes you heard that right" (courses bought on loans) [~41%].

**G. Language bank**
- "the Press has gone crazy" [~5%]
- "listen to this case study very very carefully" [~8%]
- "this is a story that dates back to" [~19%]
- "and I quote" [~25%]
- "but you know what guys" [~26%]
- "now is this bad well well not really" [~30%]
- "absolutely yes" [~31%]
- "this snowballed into a catastrophe" [~31%]
- "Yes you heard that right" [~41%]
- "this is where things go really crazy" [~50%]
- "went on a shopping spree" [~63%]
- "marketing is a double-edged sword" [~95%]

**H. What a copycat would miss:** each challenge is first defended ("is following up a problem? not at all") before the damage is shown, which keeps the tone fair while the case builds.

**I. Loophole and fix:** company numbers come from news summaries that mix entity levels and years. **Rule:** for a company-failure story, take every year's numbers at the same entity level (consolidated) from the filing itself, and label any standalone number.

---

### 155. Can Google Gemini beat ChatGPT? Google vs Microsoft Business case study (fubBvMdSWjE, ~mid Dec 2023 (I), 18:55, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | Gemini launched 6 Dec 2023 | clips | news outlet | NONE | Google blog, 6 Dec 2023 (blog.google) | 1 |
| [~3%] | Google search share 91%; 4.2B users | none | tracker | NONE | StatCounter Global Stats | 2 |
| [~4%] | ChatGPT 180M users, 23x smaller than Google | none | tracker | NONE | Similarweb estimates (lead) | 2 |
| [~6%] | 100M weekly active users | clip of Sam Altman | founder/official statement | NAMED (via clip) | OpenAI DevDay, 6 Nov 2023 | 1 |
| [~7%-8%] | Instagram 2.5 years, TikTok 9 months, ChatGPT 5 days to 1M and 60 days to 100M | "this chart" | consultancy/broker report | NONE | UBS note, Feb 2023, based on Similarweb (via Reuters) | 2 |
| [~10%] | US DOJ antitrust case against Microsoft | clip | court/judgment | NONE | US DOJ archive (1998) | 1 |
| [~11%] | Bard flop: stock -10%, $100B lost in a week | none | market data | NONE | Nasdaq prices, 8-9 Feb 2023 | 1 |
| [~13%] | Gemini launch: stock +5%, +$80B in a day | none | market data | NONE | Nasdaq, 7 Dec 2023 | 1 |
| [~23%-24%] | 2022 revenue: YouTube ads 10.5%, network 11.7%, search 58.1% | "the revenue breakdown of Google" | company filing | NONE | Alphabet 10-K 2022, abc.xyz/investor | 1 |
| [~25%-26%] | search share 91.85% (clip: about 92%) | none | tracker | NONE | StatCounter | 2 |
| [~28%] | Microsoft's diversified revenue | "this chart" | company filing | NONE | Microsoft 10-K FY23 | 1 |
| [~30%] | DeepMind bought in 2014 for $500M | none | news outlet | NONE | news, 2014 | 2 |
| [~31%] | Google led on AI research papers (2021) | "this chart" | academic paper | NONE | Stanford AI Index / Zeta Alpha (lead) | 2 |
| [~31%-32%] | Microsoft's $1B in OpenAI (2019) | clip | news outlet | NONE | Microsoft release, Jul 2019 | 1 |
| [~36%-37%] | Google built a similar chatbot 2 years earlier, held back for safety | none | news outlet | NONE | WSJ reports on LaMDA (lead) | 2 |
| [~43%] | Google's "code red" | none | news outlet | NONE | NYT, Dec 2022 | 2 |
| [~68%-70%] | demos: a handwritten physics answer; an omelette from a photo | "this official Google Document" | company filing | NAMED | Gemini launch materials, 6 Dec 2023 | 1 |
| [~73%] | Google compute 5x OpenAI by end 2023, 20x by 2024 | none | consultancy/broker report | NONE | SemiAnalysis, "Google Gemini Eats The World" (Aug 2023) (lead) | 2 |
| [~79%-80%] | privacy policy: public information used to train AI models | "Google's privacy policy says" | company filing | NAMED | Google Privacy Policy, July 2023 update (policies.google.com) | 1 |
| [~83%-86%] | 30 of 32 benchmarks; MMLU 90.4% vs human experts 89.8% | none | company filing | NONE | Gemini technical report, Dec 2023 | 1 |
| [~98%] | timing as the most underrated variable | "I will attach a TED Talk" | interview/podcast | NAMED (no title) | likely Bill Gross, TED 2015 (lead) | 2 |

**B. Unsourced load-bearing numbers**
- 4.2B users and 180M users [~3%-4%] (the "23 times smaller" objection).
- Bard: -10% and $100B [~11%].
- Compute 5x and 20x [~73%] (the third "superpower").

**C. Research moves**
- Read company filings for revenue mix.
- Used growth trackers for user numbers.
- Read the launch document and the privacy policy text (primary).
- Read the technical report's benchmark table.
- Planted a chart early and paid it off at the end [~28%, ~89%].
- Built one everyday analogy for a technical idea.

**D. Research path reconstruction**
1. Gemini launch blog and technical report.
2. Alphabet and Microsoft annual reports (10-K).
3. "ChatGPT fastest growing app 100 million 2 months UBS".
4. "Bard demo error Alphabet $100 billion".
5. "Google LaMDA chatbot held back WSJ".
6. "Google compute vs OpenAI SemiAnalysis".
7. "Google privacy policy AI training public data July 2023".
8. "Gemini Ultra MMLU human expert".

**E. Suspect claims**
- (TOP) Gemini Ultra "scored an impressive 90.4%" on MMLU, above human experts [~85%]. Why suspect: Google reported 90.0% using chain-of-thought with 32 samples, compared with GPT-4's 5-shot score; critics called this apples to oranges. Type: cherry-picked comparison; wrong number (small). Check: Gemini technical report, Table 2.
- (TOP) The Bard loss is told two ways: "fell by 10% ... in just a single week" [~11%] and "in just one day ... stock went down by 11%" [~45%-46%]. Why suspect: Alphabet fell about 7.7% on 8 Feb 2023 (about $100B). Type: internal inconsistency. Check: Nasdaq daily prices.
- (TOP) "Their $60 billion search engine business" [~44%]. Why suspect: the video's own chart puts search at 58% of about $280B revenue, about $162B in 2022. Type: wrong number; internal inconsistency.
- ChatGPT was "originally built only for text" and then got DALL-E and plugins [~63%]. Why suspect: GPT-4 (Mar 2023) was released with image input. Type: oversimplified.
- Gemini Ultra is "something that ChatGPT does not have yet" [~65%]. Type: stretched claim.
- The demo is hedged: "if the real version is as crazy" [~72%]. Good practice; the launch video was later reported to be edited (I).
- "Added $8 billion" [~49%] vs "$80 billion" [~13%]. Type: caption error (likely).
- Compute 5x / 20x [~73%]. Type: single source as fact (one analyst estimate).

**F. Story bank**
- Incidents: the ChatGPT launch, Nov 2022 [~34%]; Google's unreleased chatbot [~36%] (twist: they had it first); "code red" [~43%]; the Bard demo error [~47%] (humiliation beat); the Gemini demo [~68%].
- Analogies: natively multimodal = a smartphone; bolted-on = a Canon camera with calling added [~55%] (vivid; partly leaky for GPT-4); Microsoft "all of its eggs in the same basket" [~28%]; the virtuous cycle of users and data [~39%].
- Worked examples: user arithmetic, 4.2B vs 180M = 23x [~4%].
- Knots: the revenue chart planted with "keep this in mind" [~28%] and paid off [~89%]; "why didn't Google launch its own version first" [~35%] closes [~37%]; "has OpenAI lost the battle? absolutely not" [~87%].
- Emotion: "a line that will blow your mind" in the fine print [~79%]; "we know nothing about it" (clip) [~79%].

**G. Language bank**
- "this is a very very big step" [~1%]
- "and we all know why" [~2%]
- "most people would argue that" [~4%]
- "this is because ladies and gentlemen" [~5%]
- "keep this in mind because we'll come back" [~28%]
- "this is a story that dates back to" [~29%]
- "a mistake so blunderous" [~38%]
- "and guess what" [~39%]
- "I know this sounds complex but don't worry" [~51%]
- "you tell me will this" [~56%]
- "hidden in the fine print" [~79%]
- "I repeat no company" [~92%]
- "timing is the most underrated variable" [~97%]

**H. What a copycat would miss:** the planted revenue chart turns "who has the better AI" into "who can afford to lose", a second-level insight delivered at the end.

**I. Loophole and fix:** the big claims rest on the vendor's own benchmark and one analyst's estimate. **Rule:** in tech-war stories, state the test method on both sides of any benchmark, and name the tracker and say "estimate" for every compute or user number.

---

### 156. Was Abrogation of Article 370 good for India? Political Case Study (pQfUPjo2RQs, ~mid Dec 2023 (I, after the 11 Dec 2023 ruling), 16:29, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | SC unanimously upheld the abrogation on 11 Dec 2023 | narration and clips | court/judgment | NAMED | SC judgment "In Re: Article 370", 11 Dec 2023 (sci.gov.in) | 1 |
| [~3%] | Congress "respectfully disagree" | clip | founder/official statement | NONE | news | 2 |
| [~8%] | land prices to rise; industrial zones allotted; FDI "flooding in" | clip | news outlet | NONE | news (lead) | 3 |
| [~27%-29%] | Instrument of Accession; accepted 27 Oct 1947 | none | book | NONE | Instrument of Accession text (National Archives of India) | 1 |
| [~33%-36%] | RTE Act not applied in J&K until 2019 | none | law/regulation | NONE | J&K Reorganisation Act 2019 schedules; J&K state RTE Act (lead) | 1 |
| [~37%] | RTE execution poor even after 2019; sources in the description | own research | news outlet | NONE | description links | 2 |
| [~40%] | children of women who married non-residents lost property rights | none | law/regulation | NONE | Article 35A and J&K permanent resident rules | 1 |
| [~46%-47%] | literacy: Uttarakhand 87.6, HP 86.6, Punjab 83.7, J&K 77.3 | "according to this 2018 article" | news outlet | VAGUE | NSO 75th round, "Household Social Consumption: Education" (2017-18) | 1 |
| [~48%] | HDI: Punjab 0.72, HP 0.72, J&K 0.68 | "according to the SBI report" | consultancy/broker report | NAMED | SBI Research Ecowrap (2019) (lead) | 2 |
| [~49%-50%] | factories 2017-18: Kashmir 135, HP 3,141, Uttarakhand 3,198, Punjab 13,570 | none | govt statistic | NONE | Annual Survey of Industries 2017-18 (MoSPI) | 1 |
| [~50%] | J&K's first ever FDI came only in 2023 | none | founder/official statement | NONE | J&K govt statements on the Emaar mall (2023) | 3 |
| [~53%-55%] | tourists 2017: HP 19.1M / 470K foreign; Uttarakhand 34.3M / 133K; J&K 14.2M / 79K | none | govt statistic | NONE | India Tourism Statistics 2018 (Ministry of Tourism) | 1 |
| [~57%-58%] | before 1989: 800,000 visitors and 68,000 foreigners; then 10,000 a year | "this graph" | govt statistic | NONE | J&K Tourism Dept (lead) | 1 |
| [~61%] | 2016-17: 130 days of curfew; ₹6,054 cr private + ₹6,713 cr PSU = ₹13,000 cr lost | none | industry body | NONE | Kashmir Chamber of Commerce and Industry estimate (lead) | 2 |
| [~66%-69%] | tourism up; 3 proposals (2 IT towers, 1 mall); 400 film shoots since 2019 | clips | news outlet | NONE | news 2023 | 2 |
| [~70%] | 445 stone pelting incidents; 369 encounters; security deaths (digits missing [?]) | none | govt statistic | NONE | MHA data / Parliament answers (lead) | 1 |
| [~72%-73%] | 19,9?? km of roads upgraded [?]; 8.57 to 15.75 km a day | none | govt statistic | NONE | J&K PWD / PIB (lead) | 1 |
| [~74%-75%] | 20,000 MW potential, 3,500 MW used; 21 new projects adding 5,186 MW | none | govt statistic | NONE | J&K Power Development Dept (lead) | 1 |
| [~76%-77%] | 6,000 acres for industry; 292 industrial zones [?] | none | govt statistic | NONE | J&K Industries Dept (lead) | 1 |
| [~78%] | GSDP doubled from ₹1 lakh cr to over ₹2.25 lakh cr in 4 years | none | govt statistic | NONE | MoSPI GSDP; J&K Economic Survey | 1 |
| [~79%] | investment of ₹21,534 crore last year [?] | none | govt statistic | NONE | PIB / MHA reply (lead) | 1 |
| [~93%] | first multiplex in Srinagar in 2022 | none | news outlet | NONE | INOX opening, Sep 2022 | 2 |

**B. Unsourced load-bearing numbers**
- GSDP "doubled" [~78%] (the "it is working" proof).
- ₹21,534 crore investment [~79%].
- Factory counts [~49%-50%].
- Curfew losses [~61%].
- "First ever FDI" [~50%].

**C. Research moves**
- Peer-state benchmarking (J&K vs Himachal, Uttarakhand, Punjab) on literacy, HDI, factories and tourism.
- History from the 1947 documents.
- Before/after on security, roads, power and GSDP.
- Objection tested with data (the "Kashmir is for tourism" argument checked against tourism numbers) [~52%-55%].
- Opportunity mapping for capitalists.
- Attached a report covering both sides [~86%].

**D. Research path reconstruction**
1. News of the SC judgment, 11 Dec 2023.
2. "Article 370 explained Instrument of Accession" (PRS, explainers).
3. "central laws not applicable in J&K before 2019 RTE".
4. "J&K vs Himachal literacy HDI factories" (NSO, SBI Ecowrap, ASI).
5. "J&K tourist arrivals history" (J&K Tourism, Ministry of Tourism).
6. "Kashmir curfew losses 2016 KCCI".
7. "J&K four years after 370 data" (PIB, MHA replies).
8. "J&K GSDP 2018-19 2022-23".
9. Business opportunities: multiplexes, franchises, tourism.

**E. Suspect claims**
- (TOP) GSDP "has doubled from 1 lakh crores" to over ₹2.25 lakh crore in 4 years [~78%]. Why suspect: J&K's GSDP was already about ₹1.5-1.6 lakh crore (current prices) in 2018-19 (I), and the growth shown is nominal. Type: wrong number; mixed definitions (nominal vs real). Check: MoSPI GSDP at current and constant prices; J&K Economic Survey 2022-23.
- (TOP) "Kashmir has seen an investment ... of 21534 crores" last year [~79%]. Why suspect: the figure reported for 2022-23 was about ₹2,153 crore of realised investment (I, from memory), so this may be a 10x caption or script error. Type: caption error (possible); wrong number. Check: PIB / MHA Lok Sabha reply 2023 on investment in J&K.
- (TOP) The Instrument of Accession "gave J&K a special status" [~29%], and the reserved subjects change from "defense, foreign affairs and communications" [~27%] to "Foreign Affairs finance and communication" [~32%]. Why suspect: those IoA terms were standard for acceding states; the special status came from Article 370 (1949-50). Type: mixed definitions (conflation); internal inconsistency. Check: IoA text; Constituent Assembly debates on Article 306A/370.
- "Kashmir just had 135 factories" [~49%]. Why suspect: ASI covers J&K as a whole with many more units (I); Kashmir vs J&K may be mixed. Type: wrong number (possible). Check: ASI 2017-18 state table.
- "first ever foreign direct investment only after" 2019 [~50%]. Type: single source as fact (official claim).
- "Kashmir did not accept it for 10 long years" (RTE) [~36%]. Why suspect: J&K had its own state RTE law (I). Type: omission. Check: J&K Gazette, state RTE Act.
- Investment opportunities are pitched with no risk line for investors [~89%-95%] (I). Type: omission.

**F. Story bank**
- Incidents: the SC verdict [~0%] (hook); Hari Singh and the 1947 tribal invasion [~25%]; the 1989 violence and the tourism collapse [~57%]; Kargil, 1999 [~58%]; the first multiplex in Srinagar, 2022 [~93%] (payoff).
- Analogies: a Mumbai resident can buy land in Tamil Nadu but not in J&K [~39%] (exact); the "Switzerland of India" objection [~52%].
- Worked examples: a developer who can only lease loses capital appreciation [~43%].
- Knots: the dual audience, "whether you are a capitalist or a nationalist" [~10%]; "why are people like Omar Abdullah opposing this move" [~80%] closes with two objections [~84%].
- Emotion: the gender discrimination in property rights [~40%]; "I was absolutely surprised to know" [~40%].

**G. Language bank**
- "regardless of who is right or wrong" [~6%]
- "from a capitalist standpoint" [~6%]
- "whether you are a capitalist or a nationalist" [~10%]
- "this is a story that dates back to" [~22%]
- "one point to be noted over here" [~37%]
- "I was absolutely surprised to know" [~40%]
- "it's absolutely astounding" [~49%]
- "you would be shocked to know" [~50%]
- "some people over here might say bro" [~52%]
- "Fair Point" [~53%]
- "only time will tell" [~75%]
- "two objections that I could find" [~80%]

**H. What a copycat would miss:** the two-audience hook (capitalist and nationalist) lets the video satisfy both camps and end on "what you can do", not on a verdict.

**I. Loophole and fix:** the post-2019 numbers are official claims that are not cross-checked, and two headline numbers (GSDP, investment) look wrong. **Rule:** in a policy-impact story, use the same official series before and after (same dataset, same prices), and label numbers that come from the implementing authority as "official claim".

---

### 157. Is India Winning or Losing the Electric War? Business Case Study (0QWC_N6Hi5s, ~Dec 2023 (I), 24:35, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%-1%] | read 500 pages while helping Nikhil Kamath research a podcast | own research | personal experience | NAMED | Nikhil Kamath's WTF podcast EV episode (lead) | 2 |
| [~2%] | EVs at least 10% of new car sales | clip | news outlet | NONE | IEA Global EV Outlook 2023 (14% in 2022) | 2 |
| [~5%] | the "Chinese storm" in EVs; BYD | clips | news outlet | NONE | news | 2 |
| [~7%] | India EV market to grow at 90% CAGR this decade | clip | news outlet | NONE | Economic Survey 2022-23 (49% CAGR) (lead) | 2 |
| [~18%] | Earth breached a critical temperature threshold | clip | news outlet | NONE | Copernicus C3S, 2023 | 2 |
| [~19%-20%] | under 100 years of fuel; oil and gas last ~50 years | none and clip | industry body | NONE | Energy Institute Statistical Review (reserves-to-production ratios) | 2 |
| [~22%] | oil at $116, highest in 8 years | clip | news outlet | NONE | news, Mar 2022 | 2 |
| [~22%] | desirability, viability, feasibility | none | book | NONE | IDEO design-thinking model (uncredited) | 2 |
| [~24%-34%] | EV value chain with EBITDA margins (cells 15-20%, packs and BMS 20%, software 15-20%, OEMs 8-10%, charging 8-10%, MaaS) | "this chart" | consultancy/broker report | NONE | Blume Ventures EV report (named later) (lead) | 2 |
| [~36%] | the battery is 35-50% of EV cost | none | consultancy/broker report | NONE | BNEF / IEA (lead) | 2 |
| [~40%] | cell cost: cathode 51%, anode 12%, electrolyte 4%, separator 7% | none | consultancy/broker report | NONE | BNEF data via a Visual Capitalist chart (lead) | 3 |
| [~43%-44%] | 96% of lithium from Australia, Chile, China, Argentina | "this graph" | govt statistic | NONE | USGS Mineral Commodity Summaries 2023 | 1 |
| [~45%] | China processes 55% of lithium | clip | news outlet | NONE | IEA Critical Minerals Market Review | 2 |
| [~48%] | Australia ships over 90% of its lithium to China | "this chart" | govt statistic | NONE | Australian Resources and Energy Quarterly | 1 |
| [~51%-53%] | 51% of the biggest WA hard-rock mine (2013); 2nd largest SQM holder; Ganfeng 51% of an Argentine project; Bolivia consortium | none and clips | company filing | NONE | Tianqi/Talison; SQM filings; Ganfeng releases; YLB, Jan 2023 | 1 |
| [~55%] | China: 60% of lithium refining; 75% of Li-ion batteries (2022) | none | multilateral | NONE | IEA Global EV Outlook 2023 | 1 |
| [~56%-57%] | 148 of 200 megafactories in China; Europe 21; North America 11; India 0 | none | tracker | NONE | Benchmark Mineral Intelligence gigafactory tracker (lead) | 2 |
| [~59%] | China holds over 66% of recycling capacity | none | consultancy/broker report | NONE | Circular Energy Storage / IEA (lead) | 2 |
| [~61%] | DRC produces over 72% of cobalt | "this chart" | govt statistic | NONE | USGS MCS 2023 | 1 |
| [~62%-63%] | China owns or co-owns 15 of 19 cobalt operations in DRC | none | news outlet | NONE | New York Times investigation, Nov 2021 | 2 |
| [~66%] | lead-acid 30-50 Wh/kg vs Li-ion 150-250 Wh/kg | none | book | NONE | battery reference works (lead) | 2 |
| [~69%-70%] | GST 5% on EVs vs about 48% on petrol cars | clip | govt statistic | NONE | GST Council rate schedule | 1 |
| [~73%] | India imports 100% of lithium (₹170 cr) and ₹8,800 cr of lithium batteries; 70% from China | none | govt statistic | NONE | Ministry of Mines / Commerce reply in Parliament (lead) | 1 |
| [~87%-92%] | TCO tables: Activa ₹2.32 lakh vs Ather ₹1.87 / 2.35 lakh; Maxima ₹10.66 lakh vs Euler ₹6.33 / 8.07 lakh; Ace vs Ace EV ₹15 / 12 lakh gap | "this chart" | consultancy/broker report | NONE (Blume named after) | Blume Ventures EV report (lead) | 2 |
| [~93%] | four cold-start problems | "this report by Blue menes" (Blume Ventures, caption) | consultancy/broker report | NAMED | Blume Ventures EV report | 2 |

**B. Unsourced load-bearing numbers**
- EBITDA margins by segment [~24%-34%] (the opportunity map).
- Cell cost split [~40%].
- Megafactory counts [~56%-57%].
- "15 of 19" cobalt operations [~63%].
- India's import numbers [~73%].
- The TCO tables until Blume is named [~87%-92%].

**C. Research moves**
- Claimed 500 pages of reading for a podcast brief (credibility hook).
- Value-chain map with margins; bill of materials for a cell.
- Supply geography stage by stage: mining, refining, cells, recycling.
- A team member's question used as the next research step [~57%].
- Vicious-to-virtuous viability cycle with FAME subsidies.
- TCO comparisons from a VC report; company list in the description.

**D. Research path reconstruction**
1. VC and consultancy EV reports (Blume Ventures; possibly others).
2. "EV value chain EBITDA margins India".
3. "battery cell cost breakdown cathode 51%" (BNEF, Visual Capitalist).
4. USGS lithium and cobalt production tables.
5. "Australia lithium exports China share".
6. "China lithium refining share IEA", "gigafactories by country Benchmark".
7. "China cobalt Congo mines New York Times".
8. "India lithium imports value China share" (Parliament replies).
9. "FAME II subsidy TCO EV vs petrol India" (Blume).

**E. Suspect claims**
- (TOP) "Cobalt and lithium are irreplaceable", and cobalt "prevents these batteries from catching fire" [~68%]. Why suspect: LFP cells (no cobalt, no nickel) dominate Indian two- and three-wheelers and were about 40% of global EV batteries in 2023, and they are the safer chemistry; cobalt-rich cathodes run hotter; sodium-ion is emerging. Type: outdated; wrong number (technical claim). Check: IEA Global EV Outlook 2024, battery chemistry shares.
- (TOP) TCO "with subsidy" numbers [~87%-92%]. Why suspect: FAME-II subsidy was cut on 1 June 2023 (₹15,000 to ₹10,000 per kWh; cap 40% to 15% of price), so these columns are likely out of date at publication. Type: outdated. Check: Ministry of Heavy Industries notification, June 2023; date of the Blume report.
- (TOP) "Australia does not have refining capabilities at all" [~54%]. Why suspect: Australia has lithium hydroxide plants (Kwinana, Kemerton) running since 2022. Type: outdated; wrong number. Check: Australian Resources and Energy Quarterly.
- "less than 100 years of fuel left" [~19%]. Why suspect: reserves-to-production ratios are not depletion dates; reserves keep growing. Type: unit/definition error (concept).
- "after hydrogen and helium lithium is the lightest metal" [~65%]. Why suspect: hydrogen and helium are not metals; lithium is simply the lightest metal. Type: stretched claim (science slip).
- "expected to grow at ... 90% this decade" (clip) [~7%]. Why suspect: the Economic Survey 2022-23 used 49%. Type: single source as fact.
- "We will not tax the EV companies" [~80%]. Why suspect: EVs pay 5% GST. Type: stretched claim.
- "The only 30-minute explainer" for a 24:35 video [~8%]. Type: stretched claim (promise mismatch, small).

**F. Story bank**
- Incidents: helping Nikhil Kamath with podcast research [~0%] (credibility hook); Tianqi buying 51% of the biggest Western Australian mine in 2013 [~51%]; the Bolivia consortium deal [~53%].
- Analogies: the BMS as "the brain" and "the CPU of batteries" [~27%-29%]; lithium mines as "the oil mines of the 1940s" [~46%]; Australia selling lithium through China is like "Saudi Arabia is selling oil to the US", who sells it to the world [~48%] (sharp); the government as "the Godfather of the market" [~77%].
- Worked examples: Honda Activa vs Ather 450X total cost of ownership [~89%]; Tata Ace vs Ace EV [~92%].
- Knots: "what is that one product" [~34%] closes "the battery" [~35%]; "what if we strangle China using cobalt?" [~60%] closes "15 of 19" [~63%]; the team member's recycling question [~57%] closes "66% in China" [~59%]; "will EVs be adopted easily?" [~93%] closes with the cold-start problems [~97%].
- Emotion: "astounding and disturbing at the same time" [~61%]; "now isn't this stupid" [~48%].

**G. Language bank**
- "we ended up reading 500 pages" [~1%]
- "we found something absolutely fascinating" [~1%]
- "what they don't realize is that" [~3%]
- "the only 30-minute explainer that you would require" [~8%]
- "if you haven't guessed it already" [~35%]
- "this is where the drama lies" [~41%]
- "96% I repeat 96%" [~43%]
- "I found something absolutely mindboggling" [~47%]
- "now isn't this stupid" [~48%]
- "I started digging even deeper" [~49%]
- "one of my team members asked me" [~57%]
- "makes sense right but but guess what" [~59%]
- "even I thought so but as it turns out" [~93%]

**H. What a copycat would miss:** the detective rhythm ("I found", "digging even deeper", "one of my team members asked me") turns a supply-chain lecture into a chase, and each beat closes one escape route from China.

**I. Loophole and fix:** battery chemistry and subsidy facts are a year out of date, and the key tables come from one VC report and uncredited infographics. **Rule:** date-stamp every technical claim to the latest IEA or USGS edition, and when a VC or consultancy report supplies a table, name it on screen and check one row against a primary source.

---

### 158. How WeWork's SHOCKING Mistake made it go BANKRUPT from 47 Billion dollars? Business Documentary (QP20QMad1eE, ~Nov 2023 (I, after the 6 Nov 2023 filing), 22:56, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%] | WeWork filed for Chapter 11 on 6 Nov 2023 | clips | court/judgment | NONE | US Bankruptcy Court (D.N.J.) filing; WeWork release | 1 |
| [~2%] | share price $100 (2022) to $1.6, -98.44% | none | market data | NONE | NYSE prices (split-adjusted after the 1-for-40 reverse split, Sep 2023) | 1 |
| [~3%-4%] | valued at $47B in 2019 without a dollar of profit | clips | news outlet | NONE | SoftBank Jan 2019 round coverage | 2 |
| [~5%] | Neumann "walked away with more than a billion dollars" | interview clip | interview/podcast | NONE | Neumann TV interview (lead) | 2 |
| [~14%] | in recessions rents stay stable or rise | "this graph" | none | NONE | unknown | 3 |
| [~20%-22%] | Green Desk: 5,000 sq ft, 15 units at $1,000, landlord paid $7,500, receptionist $2,500 | none | book | NONE | Neumann interviews; Reeves Wiedeman, "Billion Dollar Loser" (lead) | 2 |
| [~30%-31%] | Fed cut to near zero, held "for one full decade" | clips and graph | central bank | NONE | FRED, federal funds rate | 1 |
| [~40%-41%] | 23 locations in 8 cities in 4 years; UK and Israel | clips | news outlet | NONE | news, 2014 | 2 |
| [~42%] | revenue $436M (2016), $886M (2017), $1.82B (2018), $3.5B (2019) | none | company filing | NONE | WeWork S-1 (Aug 2019), SEC EDGAR; 2019 results | 1 |
| [~44%] | operating losses $0.9B, $1.6B, $3.3B; over $15B since 2016 | "this chart" | company filing | NONE | S-1 and 10-K filings | 1 |
| [~46%] | locations: 23 (2014), 429 (2019), 777 (2023) | none | company filing | NONE | WeWork 10-K / 10-Q 2023 | 1 |
| [~48%-49%] | SoftBank $18.5B by 2019 = ₹1.44 lakh cr, more than Mongolia's or Madagascar's GDP | none | own calculation | NONE | SoftBank disclosures; World Bank GDP | 2 |
| [~52%] | WeLive projected at 21% of revenue by 2018; only 2 locations | none | news outlet | NONE | 2014 investor deck as reported by the press (lead) | 2 |
| [~56%-57%] | remote work 23% to 59%; office use falling 1.4% a year 2009-19 | clips / "this graph" | survey/poll | NONE | Pew Research 2020; office-use source unknown (lead) | 2 |
| [~59%] | 2,400 layoffs, 19% of staff (2019) | clip | news outlet | NONE | news, Nov 2019 | 2 |
| [~61%-64%] | Neumann was landlord to WeWork; loans "over $300 million"; $5.9M for the "We" trademark | none | company filing | NONE | S-1, related party transactions | 1 |
| [~64%] | the scrapped IPO meant forgoing ~$10B | clip | news outlet | NONE | news, 2019 | 2 |
| [~82%-85%] | merged with BowX SPAC at "$8 billion"; raised "$1.8 billion" | none | company filing | NONE | BowX / WeWork 8-K and releases, Mar and Oct 2021 | 1 |
| [~93%-94%] | HDFC Bank recorded even tea and coffee spending | "this book on HDFC bank" | book | VAGUE | likely Tamal Bandyopadhyay, "A Bank for the Buck" (lead) | 2 |

**B. Unsourced load-bearing numbers**
- "rental income either remains stable" in a recession [~14%] (the logical turn of the origin story).
- The Green Desk numbers [~20%-22%].
- Office utilisation trend [~57%].
- SPAC raise of $1.8B [~85%].

**C. Research moves**
- Read the S-1 and later filings for revenue, losses, locations and related-party deals.
- Founder lore for the origin story.
- Macro context (2008, near-zero rates) through clips.
- Indianised hypotheticals: Adani Infra as the landlord; a SPAC sponsored by Mukesh Ambani, Sundar Pichai and Satya Nadella.
- Currency conversion plus a country-GDP comparison.
- A book anecdote for the lesson.

**D. Research path reconstruction**
1. News: "WeWork bankruptcy Nov 2023".
2. WeWork S-1 (2019) for revenue, losses and related-party items.
3. "WeWork Green Desk origin story".
4. "WeWork locations by year".
5. "SoftBank total investment WeWork $18.5 billion".
6. "WeLive projection 21% of revenue".
7. "WeWork BowX SPAC valuation cash raised".
8. "office utilisation decline before the pandemic" chart.
9. Book: the HDFC Bank story (lesson).

**E. Suspect claims**
- (TOP) In a recession rent "either remains stable or sometimes even shoots up" [~14%]. Why suspect: in 2008-10 Manhattan office asking rents fell sharply and vacancies rose; the claim drives the "why demand existed" logic and has no source. Type: unsourced; wrong number (likely). Check: CBRE or Cushman & Wakefield Manhattan office reports, 2008-2010.
- (TOP) "personal loans from his own company" worth over $300 million [~63%]. Why suspect: the S-1 shows smaller company loans (repaid) and large bank credit lines secured by his shares; the $300M+ figure seems to mix the two (I). Type: mixed definitions (conflation). Check: S-1, "Certain Relationships and Related Party Transactions".
- (TOP) The SPAC deal "with a valuation of $8 billion" and "raised 1.8 billion dollars" [~83%, ~85%]. Why suspect: the deal valued WeWork at about $9B with about $1.3B of new cash (I, from memory). Type: wrong number. Check: WeWork / BowX releases, Mar and Oct 2021.
- Near-zero rates "remained that way for one full decade" [~31%]. Why suspect: the Fed was near zero from Dec 2008 to Dec 2015 (7 years), then rose to about 2.4% by 2019. Type: stretched claim.
- The Fed was "giving out hundreds of millions of dollars to Banks" at almost 0% [~32%]. Type: oversimplified.
- Paytm "found it difficult to raise money" [~71%]. Why suspect: Paytm raised ₹18,300 crore in its 2021 IPO. Type: wrong number (wrong example).
- Clip "in 2018 as they saw the world coming down" [~23%]. Type: caption error (2008).
- "429 locations in 2019" [~46%]. Why suspect: WeWork reported about 528 locations at end-2019 (I). Type: wrong number (possible). Check: WeWork 10-K.

**F. Story bank**
- Incidents: the bankruptcy filing [~0%] (hook); Neumann's interview denying he profited [~5%] (conflict); splitting one floor into 15 units at Green Desk [~20%] (origin); the barista-and-foosball office tour clip [~25%]; the 2019 IPO collapse [~64%] (turning point); 2,400 layoffs [~59%]; landlords undercutting WeWork [~87%]; HDFC Bank's tea-and-coffee ledger [~94%] (lesson).
- Analogies: WeWork as the anti-Apple, "how not to build a business" [~7%]; "its own Achilles heel" [~89%]; $18.5B as more than the GDP of Mongolia and Madagascar [~49%].
- Worked examples: Adani Infra floors at ₹10 crore a year, a 30% discount, a 15-year lease [~35%-40%]; Alpha Acquisition Corp with Ambani, Pichai and Nadella raising $200M to buy 75% of Beta Corp [~70%-78%].
- Knots: "how did WeWork rise ... with no profits at all" [~7%] closes [~42%]; "what exactly went wrong" [~42%] closes with 4 reasons [~57%]; "how on Earth can a shell company go IPO", "valid question" [~71%-72%] closes [~76%].
- Emotion: "stupid and useless side ventures" [~51%]; "hosted lavish parties" [~58%].

**G. Language bank**
- "but did you know back in 2019" [~2%]
- "fun fact" [~4%]
- "this teaches you how to build a disastrous company" [~6%]
- "this is a story that dates back to" [~9%]
- "some people might say bro" [~13%]
- "that's what even I thought but surprisingly" [~13%]
- "this is where wework became an opportunist" [~34%]
- "it was a win-win win situation" [~40%]
- "you know how much money that is" [~49%]
- "you know what's the crazy part" [~54%]
- "valid question" [~72%]
- "so hear me out" [~72%]
- "do you see what happened over here" [~78%]

**H. What a copycat would miss:** Indian names inside every hypothetical (Adani Infra, Ambani, Pichai, Nadella) make a New York real-estate story feel local without changing any fact.

**I. Loophole and fix:** the macro turn ("rents rise in recessions") and the self-dealing numbers are unsourced and likely wrong. **Rule:** any counter-intuitive claim that the story's logic depends on must show a named dataset on screen, and related-party numbers must come only from the company's own filing.

---

### 159. How Adani's Genius strategy of Transhipment Port is making India powerful? Business Case Study (_2-JIfqStOc, ~Oct to Nov 2023 (I, first ship arrived Oct 2023), 14:16, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~2%] | Adani Group market cap jumped over ₹76,000 crore | clip | news outlet | NONE | news (lead) | 2 |
| [~4%-5%] | Adani: largest port company by 2030; India to add $1T every 12-18 months | clip of Gautam Adani | founder/official statement | NAMED (via clip) | Adani AGM speech (lead) | 1 |
| [~10%] | Vizhinjam costs over ₹7,600 crore | none | budget/scheme document | NONE | Vizhinjam International Seaport Ltd (VISL), Kerala govt | 1 |
| [~27%-28%] | ships over 10,000 TEU save at least 30% per TEU vs ships under 4,000 TEU | none | industry body | NONE | ITF-OECD; Maritime India Vision 2030 (lead) | 2 |
| [~30%-31%] | hubs in Singapore, Shanghai, Busan, Dubai; China has 6+; India has none | none | govt statistic | NONE | MoPSW; port rankings (lead) | 2 |
| [~31%-32%] | 62% of India's transhipment cargo handled abroad; Colombo 16% | none | govt statistic | NONE | MoPSW / Maritime India Vision 2030 (lead) | 1 |
| [~35%-36%] | over 80% via Colombo and South-East Asia, costing $200M a year | clip | news outlet | NONE | news (lead) | 2 |
| [~40%-42%] | up to $200 per TEU; $200-220M of lost revenue; ₹1,000 cr a year saved | none | govt statistic | NONE | MoPSW / Sagarmala statements (lead) | 1 |
| [~47%-55%] | Sivakasi makes 90-95% of India's fireworks; orders from Russia and Poland routed via Colombo; Chinese ships refuse; China's ₹45,000 cr market | "this Mint article" | news outlet | NAMED | Mint (date unknown) | 2 |
| [~64%-65%] | 10 nautical miles from the east-west route that carries 30% of world trade | none | budget/scheme document | NONE | VISL; Kerala govt | 1 |
| [~70%-71%] | max ship sizes: Chennai 5,000 TEU, Kochi 4,500, Mundra 8,000, JNPT 6,500 | none | govt statistic | NONE | port authorities (lead) | 2 |
| [~74%-76%] | natural depth up to 24 m; ships of 20,000-24,000 TEU and 400 m; only such port in India | none | founder/official statement | NONE | VISL / Adani Vizhinjam Port | 1 |
| [~80%-82%] | Mumbai dredging cost +154% in a decade; Mundra ₹450 cr a year; Vallarpadam ₹110 cr a year | none | govt statistic | NONE | port annual reports; CAG (lead) | 2 |
| [~85%] | 15,000 jobs by 2025 | none | founder/official statement | NONE | Kerala govt (lead) | 3 |
| [~87%] | container traffic 2020: India 17M TEU vs China 245M | none | multilateral | NONE | World Bank WDI (IS.SHP.GOOD.TU); UNCTADstat | 1 |
| [~89%] | phase 1 1M TEU; later 6.2M TEU = 70% of India's transhipment | none | founder/official statement | NONE | VISL | 1 |
| [~93%] | started in 2015, due in 2019, delayed by COVID and the war | none | news outlet | NONE | Kerala govt; news | 2 |

**B. Unsourced load-bearing numbers**
- The transhipment shares 62% / 16% / 80% [~31%-36%] (the core dependence argument).
- $200-220M a year [~41%].
- Ship-size limits by port [~70%-71%].
- Dredging costs [~80%-82%].
- 15,000 jobs [~85%].

**C. Research moves**
- Concept first: direct vs transhipment service, then TEU.
- Hub comparison (Singapore, Colombo, Jebel Ali).
- Cost-of-dependence maths.
- An editing-stage example from a Mint article (Sivakasi).
- A port-depth comparison table.
- India vs China container traffic.
- Cross-references to the channel's own Maldives and highway episodes.

**D. Research path reconstruction**
1. News: "Vizhinjam port first ship Oct 2023".
2. Basics: "what is a transhipment port, what is TEU".
3. "India transhipment cargo Colombo share cost" (MoPSW, Maritime India Vision 2030).
4. "Vizhinjam natural depth sedimentation advantages" (VISL).
5. "Indian ports maximum vessel size TEU".
6. "dredging cost Mundra Vallarpadam Mumbai".
7. "India vs China container port throughput World Bank".
8. While editing: the Mint article on Sivakasi exports.

**E. Suspect claims**
- (TOP) Dependence shares disagree: "62% of our transshipment cargo is handled" abroad and "Colombo alone handles 16%" [~31%-32%] vs a clip saying "over 80% ... through Colombo and Southeast Asia" [~35%]. Why suspect: Colombo is usually cited as handling about 45% of India's transhipped containers. Type: internal inconsistency; wrong number (likely). Check: Maritime India Vision 2030 (MoPSW); Sri Lanka Ports Authority data.
- (TOP) Sivakasi: "these large ships are Chinese ships", they refuse fireworks because "they have a 45,000 crore market" [~52%-53%]. Why suspect: the big mainline carriers are mostly MSC, Maersk, CMA CGM and others (COSCO is Chinese); fireworks are often refused because of dangerous-goods (Class 1) rules, not trade rivalry. Type: rumour as fact; correlation as cause. Check: the Mint article's own wording; carrier dangerous-goods policies under the IMDG Code.
- (TOP) "Adani's Genius strategy" (title). Why suspect: Vizhinjam is a Kerala government port built under PPP, with heavy state funding and central viability gap funding; Adani is the concessionaire (I). Type: misattribution (over-credit). Check: Kerala govt concession agreement with Adani Vizhinjam Port (2015).
- Delay blamed on "COVID and the Russia-Ukraine war" [~93%]. Why suspect: Cyclone Ockhi (2017), quarry stone shortages and the 2022 fishermen's protest also delayed it. Type: omission. Check: news 2017-2023.
- Mundra limited to 8,000 TEU and JNPT to 6,500 TEU [~70%-71%]. Why suspect: Mundra handled 15,000+ TEU ships by 2023 (I). Type: outdated (possible). Check: APSEZ releases.
- "There is no littoral sedimentation in this port" [~77%], then "this sedimentation is very less" [~82%]. Type: internal inconsistency (first claim overstated).

**F. Story bank**
- Incidents: Gautam Adani's 2030 target [~4%]; Sivakasi exporters refused by big ships [~47%-55%] (emotion and proof; the editing insert); the project delay [~93%].
- Analogies: sea lines of communication as "the important highways in the ocean" [~62%]; the container "you must have seen in the highways" [~26%].
- Worked examples: a Mumbai trader shipping 2,000 motors to Germany, direct vs through Jebel Ali [~17%-20%] (clean teaching example); capturing 15% of China's ₹45,000 crore market would double India's fireworks industry [~55%].
- Knots: why build our own when Singapore and Colombo exist, "is it not a waste of money" [~36%-38%] closes with 3 reasons [~46%]; "why aren't we using JNPT or Mundra?" [~59%] closes [~83%].
- Emotion: "the sad fact of all is" [~52%].

**G. Language bank**
- "what the heck is a transshipment port" [~15%]
- "as usual, let's start with the basics" [~16%]
- "for those who don't know" [~26%]
- "this is exactly what even I was wondering" [~38%]
- "when we look deeper, we found" [~39%]
- "while editing this video, I found" [~46%]
- "so I thought I should let you know" [~46%]
- "the catch over here is" [~50%]
- "the sad fact of all is" [~52%]
- "another question that popped up in our mind" [~59%]
- "if you watched our Maldives episode" [~62%]
- "the most exciting question of all" [~84%]

**H. What a copycat would miss:** the host voices the viewer's objection ("is it not a waste of money?") before giving the reasons, so the reasons land as answers, not promotion.

**I. Loophole and fix:** the key dependence numbers contradict each other, and a dramatic industry anecdote is passed on unchecked. **Rule:** when two of our own numbers for the same thing disagree, stop and reconcile them from the ministry document before scripting; any "X refuses Y because Z" needs X's or the regulator's own statement.

---

### 160. What India needs to learn from Turkiye's economic crisis? Economic case study (ocdFuuAaApE, ~Nov 2023 (I, policy rate "now 35%", set 26 Oct 2023), 18:27, views: not in repo data)

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0%-2%] | bread queues; lira lost half its value this year; rates raised from 8.5% to 15% | clips | news outlet | NONE | wires, Jun 2023; CBRT release, 22 Jun 2023 | 2 |
| [~2%-3%] | lira: 4 (2014), 23.1 (Jun 2023), 28.1 (Oct 2023) per dollar | "this graph" | market data | NONE | CBRT exchange rates, evds2.tcmb.gov.tr | 1 |
| [~4%] | inflation peaked at 80%, now 61% | "this graph" | govt statistic | NONE | TurkStat, tuik.gov.tr | 1 |
| [~7%] | BJP vs Congress over Karnataka freebies | clip | news outlet | NONE | news, 2023 | 2 |
| [~13%-14%] | 2001: economy -9.4%; inflation 68.5%; $1 = 1.65M lira; six zeros removed | none | govt statistic | NONE | TurkStat; CBRT (redenomination on 1 Jan 2005) | 1 |
| [~17%] | IMF bailout of $16B | none | multilateral | NONE | IMF Turkey stand-by arrangements 2001-02, imf.org | 1 |
| [~19%-20%] | FDI record $22.1B (2007); growth 11.2% (2011) | "this chart" | multilateral | NONE | World Bank WDI; CBRT balance of payments | 1 |
| [~32%] | current account deficit $20B to $40B to $70B (2011) | none | central bank | NONE | CBRT balance of payments | 1 |
| [~37%] | external debt 38% (2011) to 54% (2019) of GDP | "this chart" | multilateral | NONE | World Bank International Debt Statistics; Turkish Treasury | 1 |
| [~38%] | reserves ~$110B to just over $60B (2014-19) | none | central bank | NONE | CBRT reserves (gross vs net) | 1 |
| [~40%] | 40% of gas and ~80% of wheat imports from Russia | clip | news outlet | NONE | wires, 2022 | 2 |
| [~43%] | Turkey imports over 80% of its energy | none | multilateral | NONE | IEA Turkey country profile | 1 |
| [~49%] | RBI raised repo by 35 bps | clip | news outlet | NONE | RBI MPC statement, Dec 2022 | 1 |
| [~60%] | rates cut from ~19% (2021) to under 10% (2023) | none | central bank | NONE | CBRT policy rate history | 1 |
| [~70%] | hikes from 8.5% to 15% to 30% to 35% | none and clips | central bank | NONE | CBRT 2023 decisions | 1 |
| [~73%] | ₹50 lakh loan over 20 years: EMI ₹37,574 at 6.6% vs ₹41,822 at 8.0% | "these charts" | own calculation | NONE | own calculation (recomputed: correct) | 1 |
| [~75%] | inflation fell from 80% to 40% | none | govt statistic | NONE | TurkStat | 1 |
| [~80%] | India CAD $22B (Q3 2022) to $8.2B (Q3 2023) | "this chart" | central bank | NONE | RBI balance of payments releases | 1 |
| [~87%-89%] | India GDP $3.5T, 9.1% growth (caption "99.1%"); FD 6.4%; trade deficit $266B in FY23, up $75B | none | govt statistic | NONE | MoSPI; Budget; Commerce ministry | 1 |
| [~95%-96%] | NPS from 2004 under Vajpayee; states returning to the old scheme | none | law/regulation | NONE | PFRDA; state notifications | 1 |

**B. Unsourced load-bearing numbers**
- "A 600% decline in just 9 years" [~3%] (the hook).
- Inflation "has come down from 80% to 40%" [~75%] (the payoff of the rate hikes).
- External debt and reserves [~37%-38%].

**C. Research moves**
- A foreign crisis used as a mirror for India.
- 2001 to 2023 timeline from data and clips.
- Concept revision (current account balance) with a worked example.
- Vicious-cycle diagram (imports, borrowing, printing, inflation, depreciation).
- Rate-hike mechanism explained with a movie-ticket chain.
- EMI sensitivity calculation (own, correct).
- Side-by-side India comparison on 3 dimensions.
- A quiz device for returning viewers ("if you're a Think School student").

**D. Research path reconstruction**
1. News: "Turkey lira crisis 2023 rate hike".
2. CBRT and TurkStat series for the lira, inflation and policy rate.
3. "Turkey 2001 crisis IMF bailout redenomination".
4. "Erdogan boom 2003-2013 FDI growth".
5. "Turkey current account deficit history", "external debt % of GDP".
6. "Turkey energy imports Russia gas wheat".
7. "Erdogan rate cuts before the 2023 election".
8. RBI balance of payments data; an EMI calculator.
9. OPS vs NPS state reversals.

**E. Suspect claims**
- (TOP) "That's a 600% decline in just 9 years" [~3%], with "in 2014 four liras were equal to $1" [~2%]. Why suspect: a currency cannot lose more than 100% of its value; going from 4 to 28.1 per dollar is about an 86% loss (the dollar's price rose about 600%); and the lira was about 2.2 per dollar in 2014 (4 came around 2018). Type: unit/definition error; wrong date. Check: CBRT USD/TRY series for 2014.
- (TOP) In 2003 Erdogan was "elected as the president of Turkey" [~18%]. Why suspect: he became prime minister in 2003 and president in 2014; a later clip says "he became prime minister" [~62%]. Type: wrong number (wrong office); internal inconsistency.
- (TOP) Inflation "has come down from 80% to 40%" [~75%]. Why suspect: Turkish CPI was about 61% in Oct 2023, which the video's own hook says [~4%]. Type: wrong number; internal inconsistency. Check: TurkStat CPI, Oct-Nov 2023.
- "even we import more than 80% of our energy" [~92%]. Why suspect: India imports about 85% of its crude oil, but its total energy import dependence is far lower because coal is mostly domestic. Type: mixed definitions (crude vs total energy). Check: IEA India energy balance; PPAC.
- The 2001 crisis framed around the dot-com bust and 9/11 [~10%]. Why suspect: Turkey's Feb 2001 crisis was a domestic banking and currency crisis. Type: correlation as cause.
- The six-zero redenomination presented as a 2001 step [~14%]. Why suspect: it took effect on 1 Jan 2005. Type: wrong date.
- "Turkey's interim president took several steps" [~15%]. Why suspect: the 2001 programme was led by Economy Minister Kemal Dervis under PM Ecevit. Type: misattribution.
- "To pay off these debts ... printing money" [~36%]. Why suspect: foreign-currency debt cannot be repaid by printing lira; the core mistake was rate cuts and credit growth. Type: oversimplified.
- The movie-ticket chain ends with "the cost of goods decreased" [~55%]. Why suspect: tighter money slows price rises (disinflation); it rarely cuts prices. Type: unit/definition error (concept) (I).
- India's CAD "$22 billion in Q3 of 2022" [~80%]. Why suspect: RBI data give $30.9B for Jul-Sep 2022 and $18.2B for Oct-Dec 2022; calendar and fiscal quarters seem mixed (I). Type: mixed definitions. Check: RBI balance of payments releases.
- "An ideal 3 to 5%" fiscal deficit [~88%]. Why suspect: the FRBM target is 3%. Type: stretched claim.

**F. Story bank**
- Incidents: bread queues and people leaving Turkey [~0%] (hook); the Feb 2023 earthquake [~4%]; the 2005 removal of six zeros [~14%]; Erdogan's rate cuts before the election [~60%] (twist); the hikes to 35% after it [~70%] (payoff); the Karnataka freebies clip [~7%] (the India mirror).
- Analogies: the movie-ticket chain for how rate hikes cool prices [~55%] (memorable; leaky as noted); the vicious cycle [~33%].
- Worked examples: a current account of 50 + 30 - 100 - 40 + 10 - 5 = -55 [~27%-29%] (correct); a ₹50 lakh home loan whose EMI rises from ₹37,574 to ₹41,822 [~73%] (correct).
- Knots: "everything looks great right" ... "the numbers became misleading" [~21%] closes [~43%]; "what did Turkey do?" [~46%] closes "the complete opposite" [~47%-60%]; "what is this madness?" [~60%] closes "elections elections and elections" [~61%].
- Emotion and humour: "elections elections and elections" [~61%]; a government that "increases your EMI ... no right" [~67%].

**G. Language bank**
- "Turkey's economy is in shambles" [~0%]
- "a classic example of how politics ruined" [~5%]
- "this is a story that started in 2001" [~10%]
- "if you're a think school student you already know" [~15%]
- "so tell me" [~15%]
- "this is where the numbers became misleading" [~21%]
- "let's do a quick revision" [~25%]
- "here's where it gets super interesting" [~45%]
- "what is this madness" [~60%]
- "very simple elections elections and elections" [~61%]
- "you tell me ... no right" [~67%]
- "don't be misled by the GDP headlines" [~90%]
- "politics should never ever triumph over economy" [~97%]

**H. What a copycat would miss:** returning viewers are quizzed on the "standard steps" as Think School students, which rewards loyalty and sets up the shock when Turkey does the opposite.

**I. Loophole and fix:** the India side of the mirror uses loose numbers (energy share, CAD quarters), and the Turkey side has date and definition errors. **Rule:** in any "what India must learn from X" story, build the X-vs-India table from the same data type and period (both from IMF WEO, or both from the central banks), and recompute every percentage change.

---

## Batch summary (videos 141 to 160)

### 1. Source-type table

Counted by script from the 400 ledger rows above (one row can hold several numbers; type = the kind of source the fact comes from, named or implied). E.

| source type | rows | NAMED | VAGUE | NONE |
|---|---|---|---|---|
| news outlet (mostly anchor clips) | 86 | 4 | 4 | 78 |
| govt statistic | 69 | 2 | 2 | 65 |
| budget/scheme document (white paper, Economic Survey, schemes) | 27 | 20 | 2 | 5 |
| founder/official statement | 27 | 9 | 0 | 18 |
| company filing | 24 | 2 | 2 | 20 |
| regulator | 18 | 7 | 0 | 11 |
| multilateral (IMF, World Bank, WEF, IEA, UNDP) | 16 | 3 | 1 | 12 |
| none (no traceable source) | 13 | 0 | 1 | 12 |
| consultancy/broker report (CRISIL, Kantar, UBS, Blume, SBI Research) | 12 | 4 | 0 | 8 |
| central bank | 12 | 0 | 1 | 11 |
| law/regulation | 10 | 0 | 0 | 10 |
| book | 9 | 0 | 1 | 8 |
| interview/podcast | 8 | 4 | 0 | 4 |
| survey/poll (NSSO, NFHS, CMIE) | 7 | 1 | 0 | 6 |
| market data | 7 | 0 | 0 | 7 |
| magazine/long-form (The Ken, Frontline, Rest of World, TIME) | 7 | 6 | 0 | 1 |
| sponsor claim | 6 | 1 | 0 | 5 |
| industry body | 6 | 1 | 0 | 5 |
| own calculation | 5 | 1 | 0 | 4 |
| tracker (StatCounter, Similarweb, Benchmark) | 5 | 0 | 0 | 5 |
| academic paper | 4 | 2 | 1 | 1 |
| party document | 4 | 2 | 0 | 2 |
| rating agency | 4 | 2 | 0 | 2 |
| think tank | 3 | 2 | 1 | 0 |
| personal experience | 3 | 2 | 0 | 1 |
| court/judgment | 3 | 1 | 0 | 2 |
| promo video | 2 | 0 | 0 | 2 |
| social media post | 1 | 1 | 0 | 0 |
| documentary | 1 | 0 | 0 | 1 |
| parliament answer | 1 | 1 | 0 | 0 |
| **total** | **400** | **78 (20%)** | **16 (4%)** | **306 (77%)** |

- Tier mix (our grading of the real home): tier 1: 224 rows; tier 2: 142; tier 3: 34. E.
- Reading (I): the facts mostly live in tier-1 places, but on air 77% are spoken with no source. Names appear in two situations only: when one document anchors the episode (#143, #146, #150) and when an investigative outlet supplies the dark side (#145, #154). Government statistics are almost never named (65 of 69 rows).

### 2. Top named sources (named 2+ times, or very important once)

| source as named on air | videos | used for | real home |
|---|---|---|---|
| White Paper on the Indian Economy (Ministry of Finance) | #143 (about 20 rows) | the whole episode: inflation, GNPA, forex, capex, highways | finmin.gov.in / indiabudget.gov.in, Feb 2024 PDF |
| "Finance ministry research paper" (likely Economic Survey 2020-21 Ch 3) | #146 | rating-vs-fundamentals graphs; Moody's and Fitch method tables | indiabudget.gov.in/economicsurvey (Vol 1, Ch 3) |
| RBI (orders, circulars, reports) | #142, #143, #145 | PPBL order and quote; loan classes; "RBI reports" on spending | rbi.org.in press releases; master circulars; dbie.rbi.org.in |
| The Ken | #145 (twice), #154 | sanctions timeline; 2018 KYC and agent story; 110 complaints analysed | the-ken.com |
| BJP 2019 manifesto (Sankalp Patra) | #150 | promise list for the audit | bjp.org |
| NCRB | #150 (twice) | crimes against women; crime in BJP-ruled states | ncrb.gov.in, Crime in India |
| NFHS-5 | #150 | LPG use; electricity among the poorest 20% | rchiips.org (NFHS-5 India report) |
| Parliament answer | #150 | police per lakh; police station facilities | sansad.in (Lok Sabha / Rajya Sabha Q&A) citing BPR&D |
| Frontline, Rest of World, Moneycontrol, Economic Times | #154 | sales tactics; revenue recognition; TLB timeline | frontline.thehindu.com; restofworld.org; moneycontrol.com; economictimes.com |
| Columbia University and CSEP papers | #142 | the NPA story and the chequebook quote | csep.org (lead); Rajan's 2018 note to the Estimates Committee |
| CACP and the Swaminathan Commission | #141 | A2+FL and C2 cost definitions | cacp.da.gov.in; National Commission on Farmers reports |
| CRISIL | #141 | "real cost ₹21,000 crore" counter-estimate | CRISIL MI&A note, Feb 2024 (lead) |
| World Bank study | #143 | 2008 loan waiver had no lasting benefit | World Bank Policy Research Working Papers (Kanz; Gine and Kanz) |
| IMF charts | #143 | 2008-09 growth dip and recovery | IMF WEO database |
| UNDP | #150 | poverty "10% in 2021" (probably the wrong body) | World Bank PIP or UNDP-OPHI Global MPI |
| SBI report | #156 | state HDI comparison | SBI Research Ecowrap (lead) |
| Blume Ventures report | #157 | value-chain margins, TCO tables, cold-start problems | blume.vc reports (lead) |
| Bloomberg | #152 | Red Sea war-risk insurance | bloomberg.com, Dec 2023 |
| Mint | #159 | Sivakasi fireworks routed via Colombo | livemint.com |
| Kantar | #151 | Super Bowl ad ROI | kantar.com (lead) |
| Google's own documents | #155 | launch demos; privacy-policy text on AI training | blog.google; policies.google.com |
| Supreme Court | #156 | the 11 Dec 2023 ruling | sci.gov.in |
| Primary interviews | #147 (founder's team, dairy stakeholders), #149 (MD of Kotak Mutual Fund) | the non-obvious insight (insourcing logistics; missing GIFT products) | the channel's own calls |

### 3. Research-move table

| research move | count | videos |
|---|---|---|
| news clips used as evidence and pacing | 20 | all |
| hypothetical worked example with round numbers (own calculation) | 12 | 141, 142, 143, 145, 146, 147, 149, 152, 154, 158, 159, 160 |
| one anchor document read and decoded | 8 | 142, 143, 145, 146, 150, 155, 157, 158 |
| timeline built from news archives | 8 | 142, 144, 145, 148, 151, 154, 158, 160 |
| before/after or peer benchmark (UPA vs NDA, India vs peer, state vs states) | 8 | 143, 146, 149, 150, 153, 156, 159, 160 |
| viewer objection voiced, then tested with data | 7 | 146, 150, 155, 156, 158, 159, 160 |
| companion document in the description | 7 | 142, 143, 149, 150, 156, 157, 159 |
| cross-reference to the channel's own episodes | 6 | 142, 143, 144, 152, 157, 159 |
| big number made relatable (defence budget, 1991 bailout, Mongolia's GDP, EMI) | 6 | 141, 143, 146, 152, 158, 160 |
| maps | 5 | 147, 148, 152, 157, 159 |
| the channel itself as the protagonist of a hypothetical | 4 | 142, 145, 149, 154 |
| company filings read | 4 | 145, 154, 155, 158 |
| investigative journalism as the "dark side" source | 4 | 145, 154, 157 (uncredited NYT), 159 |
| framework coined or named (SAP, kamikaze, viability cycle, vicious cycle) | 4 | 144, 151, 157, 160 |
| personal check or experience (UPI handles, Vim label, a book, 500 pages) | 4 | 145, 151, 157, 158 |
| Indian names inside a foreign story's hypotheticals | 3 | 151, 155, 158 |
| expert or founder interview | 3 | 147, 149, 157 (podcast research) |
| found-while-editing balance or example insert | 2 | 143, 159 |
| research gaps admitted on air | 2 | 145, 150 |
| parliament answers and official dashboards | 2 | 150, 156 |

### 4. Error-pattern table

Counted by script from the "Type:" labels in the E sections (191 labels across 156 suspect claims; a claim can carry two labels). Every video has 3 TOP claims. E (count), I (judgment of each claim until Layer 2 verifies).

| error type | count | videos |
|---|---|---|
| wrong number (incl. wrong example, wrong history) | 27 | 142, 145, 146, 147, 148, 149, 150, 151, 154, 155, 156, 157, 158, 159, 160 |
| mixed definitions (nominal vs real, standalone vs consolidated, PSB vs all banks, crude vs total energy) | 21 | 141, 142, 143, 145, 146, 148, 150, 152, 153, 154, 156, 158, 160 |
| stretched claim | 21 | 141, 142, 143, 144, 146, 147, 148, 149, 150, 151, 152, 153, 155, 157, 158, 160 |
| internal inconsistency (two numbers for one thing, in a video or across videos) | 19 | 141, 143, 145, 147, 149, 150, 152, 153, 154, 155, 156, 159, 160 |
| wrong date | 12 | 142, 143, 144, 145, 150, 151, 153, 160 |
| misattribution | 12 | 142, 143, 145, 146, 148, 150, 159, 160 |
| unit/definition error (concept) | 11 | 141, 142, 143, 145, 150, 152, 153, 154, 157, 160 |
| outdated | 10 | 141, 145, 148, 149, 151, 157, 159 |
| caption error (not a channel error) | 9 | 142, 143, 145, 146, 147, 150, 155, 156, 158 |
| unsourced | 8 | 141, 143, 144, 147, 150, 154, 158 |
| oversimplified | 8 | 142, 146, 148, 149, 152, 155, 158, 160 |
| correlation as cause | 7 | 144, 146, 147, 151, 154, 159, 160 |
| single source as fact | 7 | 147, 149, 150, 152, 155, 156, 157 |
| omission | 6 | 144, 149, 153, 156, 159 |
| cherry-picked comparison | 6 | 146, 150, 151, 153, 155 |
| arithmetic error | 3 | 141, 143, 150 |
| opinion as fact | 2 | 146, 148 |
| rumour as fact | 2 | 150, 159 |

Patterns behind the counts (I):
- The errors cluster in the **explainer middle**, not the hook: concept explanations given from memory (provisioning #142, UPI flow #145, fiscal stimulus #143, Panama depth #152, rate hikes #160, battery chemistry #157).
- **Same quantity, two numbers** is the most fixable pattern: #153 vs #149 (GIFT City), #142 vs #143 (IBC savings), #159 (transhipment shares), #160 (inflation 61% vs 40%), #153 (Nano 15 days vs 3 days), #155 (Bard loss).
- **The video's own lesson is broken elsewhere:** #150 teaches real vs nominal; #153 headlines a nominal 2,349%; #156 a nominal "doubling".
- **Thesis-supporting history** is where history errors sit (#148 Iran and the USSR, Taliban origin; repeated in #152).
- **Foreign tax and regulation numbers** go stale fast (#149 UAE 0%, Malaysia 3%; #157 FAME-II; #145 deadline).

### 5. Best of the batch

**Best 10 analogies**
1. Kamikaze pilot: a product launched to die and take the rival's product down with it (#151 [~72%]).
2. Bond yield as the rental yield on a house resold at half price (#146 [~30%-34%]).
3. Natively multimodal = a smartphone; bolted-on = a Canon camera with calling added (#155 [~55%]).
4. Value addition as a ladder: rice to batter to idli, 30% to 54% to 78.75% margin (#147 [~18%-24%]).
5. Australia selling lithium through China is like Saudi selling oil to the US who sells it to the world (#157 [~48%]).
6. Basel III as international fire regulation for banks (#142 [~83%]).
7. Proxy alignment as "their bosses were fighting" (#148 [~48%]).
8. Funding militants as raising a snake in your backyard (#148 [~94%]; origin uncredited).
9. Product congruence through a silent electric sports car, Vim's "100 lemons" and Dettol's sting (#151 [~60%-65%]).
10. A protest's "shelf life", like attention moving from Ukraine to Gaza (#144 [~43%]).
Runners-up: the movie-ticket chain for rate hikes (#160, leaky); GIFT City as "an offshore zone within onshore India" (#149); the single utility tunnel vs dug-up Mumbai roads (#149); the government as "the Godfather" of a market (#145, #157).

**Best 10 real incidents**
1. Pepsi's R&D head asked to copy Pepsi without being given the recipe (#151 [~52%]).
2. Milky Mist drivers switching off truck refrigeration mid-trip, which forced insourcing (#147 [~84%]).
3. Return trucks bringing Kashmir apples back to Tamil Nadu (#147 [~89%]).
4. Bankers chasing a promoter "waving chequebooks" before 2008 (#142 [~34%]).
5. BYJU'S salesmen pitching at temples and chai stalls (#154 [~34%-35%]).
6. Kejriwal reconnecting cut power lines himself (#144 [~79%]).
7. Tata Nano moving from Singur to Sanand on a land promise kept in days (#153 [~57%-62%]).
8. Google's chatbot held back two years, then the Bard demo error that cost about $100B (#155 [~36%, ~47%]).
9. Erdogan cutting rates before the 2023 election and hiking to 35% after it (#160 [~60%-70%]).
10. Paytm agents recruiting sub-agents for ₹50 per account, an MLM chain (#145 [~71%-74%]).
Runners-up: the Galaxy Leader hijack (#152); HDFC Bank recording even tea and coffee spend (#158); one floor split into 15 desks at Green Desk (#158); Sivakasi fireworks refused by big ships (#159, unverified cause); the 1998 killing of Iranian diplomats (#148).

**Best 15 phrases** (frequency counted by script across the 20 transcripts; E)
1. "this is a story that dates back to" (8 videos)
2. "if this is very very clear to you" (7 videos, 11 times)
3. "long story short" (12 videos, 17 times)
4. "as it turns out" (11 videos, 17 times)
5. "for those who don't know" (11 videos)
6. "so the question over here is" (10 videos, 16 times)
7. "but you know what guys" (9 videos, 14 times)
8. "cherry on the cake" (8 videos)
9. "you would be shocked to know" (7 videos)
10. "you tell me ... no right" (7 videos)
11. "some people over here might say bro" (5 videos)
12. "the catch over here is" (6 videos)
13. "while editing the video we found" (#143, #159)
14. "hear me out" (#147, #151, #158)
15. "what remains to be seen is" (4 videos); outro "make YouTube baba happy" is in all 20 (the like-button line), and "lesson number one" opens the lessons in 10.

### 6. Rules this batch proves

**5 rules for the research skill**
1. **Reconcile before you record.** Any quantity that appears twice (inside one script or across our past scripts) must carry one number with one source; if two sources disagree, show both and say why. Evidence: #149 vs #153 (GIFT City), #142 vs #143 (IBC), #159 (62% / 16% / 80%), #160 (61% vs 40%), #153 (15 days vs 3 days), #155 (Bard loss).
2. **Recompute every derived number by script and name its type.** Percent changes, "x times", real vs nominal, per-month vs per-year, PPP vs market rate. Never say a decline above 100%. Evidence: #150 (42.96% should be 75%), #160 (600% decline), #153 (2,349% nominal), #156 (nominal "doubling"), #141 (₹20,000 a month rent), #150 ($1.25 = ₹150).
3. **Mechanisms and rules come from the operator's own document, dated.** Regulatory ratios, payment flows, physical limits, tax rates and subsidies are quoted from the regulator, operator or tax authority with an "as of" date. Evidence: #142 (Basel 9% vs 11.5%), #145 (UPI nodal account), #152 (Panama 26 m), #149 (UAE 0%, Malaysia 3%), #157 (FAME-II, LFP), #143 (FCNR(B) origin).
4. **Name second-hand sources on screen and check one row against the primary.** Investigative outlets, VC and consultancy tables, infographics and analyst estimates are named, tagged "estimate" or "single source", and spot-checked. Evidence: done well in #154 (Frontline, Rest of World, The Ken, Moneycontrol, ET) and #145 (The Ken); done badly in #157 (Blume named late, NYT and BNEF uncredited), #155 (SemiAnalysis unnamed), #150 (CMIE unnamed), #159 (Mint anecdote passed on unchecked).
5. **A one-sided anchor needs its rival.** When the anchor is a government paper, a manifesto, a company or an official claim, test its top 3 claims against the primary dataset and the other side's own stated reasons; history claims that support our thesis get an academic or archive check. Evidence: #143 (black paper only named), #146 (agencies' reasons absent), #147 (company numbers only), #153 (no disaster-side data), #156 (official claims), #159 (Adani over-credited), #148 and #152 (thesis-supporting history errors).

**5 rules for the script skill**
1. **One toy number, carried all the way.** Pick one simple hypothetical (a price, a bond unit, a bag of rice) and reuse it in every argument, on both sides. Evidence: #141 (₹3,000 vs ₹2,000), #146 (₹2 crore bond), #147 (₹50 rice to ₹800 of idli), #154 (Company X's $100M loan).
2. **Teach the law on an everyday Indian object before the case, and make "us" the protagonist.** Evidence: #147 (idli before Milky Mist), #151 (Vim, Dettol, a roaring sports car), #155 (Canon camera), #160 (movie tickets); the channel as the borrower or company in #142, #145, #149, #154; Indian names inside foreign stories in #158.
3. **Voice the viewer's objection before the reason, and plant early what you pay off late.** Evidence: #159 ("is it not a waste of money?"), #158 ("surely rents fall in a recession?"), #146 ("bro, the US has the reserve currency"), #156 ("Kashmir is for tourism"); planted chart paid off in #155 [~28%, ~89%].
4. **Put one balance insert exactly where the source is strongest, and defend before you attack.** Evidence: #143 (BJP-state waivers found while editing), #150 (Manipur, "a BJP politician watching"), #156 (RTE still badly run), #154 ("is following up a problem? not at all"), #144 (disclaimer on freebies).
5. **Run the middle as a chase with named helpers.** "I found", "I dug deeper", "a team member asked me", "when we spoke to", "while editing I found", each beat closing one door. Evidence: #157 (lithium to refining to recycling to cobalt), #147 ("when we spoke to the stakeholders"), #149 (Kotak MD), #143 and #159 (editing inserts). Pair it with a dual-audience hook when the topic splits people (#156 capitalist or nationalist).

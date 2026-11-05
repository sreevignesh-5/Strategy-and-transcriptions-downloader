# NukeIt long-form forensics (Layer 1): sources, research path, errors, story bank, language bank

Reader: Layer 1 forensic reader, 4 Nov 2026. Brief: `docs/skill_build_log/01_forensics_brief.md`.
Scope: all 12 talking long-form videos of YouTube @NukeIt_Official (the brand quiz Y2C-jaKBiFU is a game, so it has no transcript).
Every transcript was read to the end. No web search was done in this layer.

## 0. How to read this file

**Transcripts used and timestamp rules**
| Video | Text | Times |
|---|---|---|
| AWpD714clhI, 3WdBlJcdeSo, dll7jEI4cBA, 7wi1If5Xz1g, 0mmOUEluVG4, twjVzCNhnME | Our Whisper Tanglish (`longform_tanglish/<id>.txt`) | Real [m:ss] |
| 0zqJ-rUnI4A (Gold) | Gemini `gemini-code-1792502090773.txt` for wording (Whisper machine-translated 1:46 and 5:53-6:18) | Real [m:ss] from our Whisper copy (the Gemini SRT stretches 7:10 to 9:14) |
| KS7AELgcSwA (Who Runs India) | Gemini `gemini-code-1792501923456.txt` for wording | Real [m:ss] from raw Whisper `longform_tamil_script_whisper/KS7AELgcSwA.txt` (Gemini stretches 6:52 to 10:04). Lines inside the merged Whisper block 1:02-1:33 are marked "~" |
| wcAjXgILKyU, 13BPK6LvtBs, EsR0MeKh0mU, Va2KQnDwaHc | Gemini SRT only | "[~m:ss]" = Gemini SRT time, 0% to 9% longer than the real video |

- `[cite: N]` markers in Gemini files are ignored. Lines tagged `[unclear]` are never quoted. `[?]` numbers are marked uncertain.
- GTA 6 lines 7:18-7:46 are in English in both Whisper copies. They may be Whisper translation, so they are paraphrased only.
- Jana Nayagan song lyrics (6:37 onward) are not touched.
- Quotes are under 10 words. Tanglish is kept exactly as written in the transcript.

**Ledger columns**
- **at**: time of the claim.
- **source as said on air**: the words that point to a source, or "none".
- **source type**: from the brief's list. Three extra labels were needed: **law/statute** (an Act, rule, order or notification), **market data** (share prices, exchange rates, commodity prices), **trade tracker** (box office and rights estimates from trade sites and trade handles).
- **attribution**: NAMED (exact source said on air or in the description), VAGUE ("reports padi", "solgiraargal", "experts solvaanga"), NONE.
- **real home**: where a researcher should check it. "(lead)" = my best guess at the home.
- **tier**: the tier of the source NukeIt most likely used, judged from wording, numbers and description (1 primary, 2 reliable secondary, 3 weak or unnamed). The real home column always gives the Tier 1 place to go.
- "(from description)" = a source or claim that appears only in the YouTube description.

**Tags used in this file**
- **E** = evidence from a transcript or data file. **I** = my inference. **K** = my own background knowledge, not checked on the web in this layer: Layer 2 must verify every K item.
- **(TOP)** = one of the 3 most load-bearing suspect claims in that video.
- **Post-cutoff**: events dated after mid-2026 that this reader cannot judge from memory (GTA 6 India prices, the RCB sale, the May 2026 gold appeal, the Feb 2026 tariff deal, TN RTE 2026 counts). Layer 2 must check them first.

**What is new here vs the earlier cards** (`strategy_decode/cards/longform_batch_1.md`, `longform_batch_2.md`, `research_method.md` section 1, playbook Appendix C): the earlier cards decoded structure, retention and voice, and flagged about 25 errors. This file adds the source ledger with real homes, the research path, 95 suspect-claim entries (68 of them not in the earlier notes; a few are "likely right, but check" items), the story bank and the language bank. Errors already in Appendix C are marked "(known)" and not re-argued.

**Channel numbers (E, `video_meta.json`, Oct 2026 snapshot):** median views of all 13 long-forms 14,033; subscribers 87,600.

---

### 1. The Truth About Banks Nobody Explains (AWpD714clhI, 10 Oct 2026, 8:08, 12,843 views)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 2:36-2:46 | CRR is 3%, so ₹3 of every ₹100 is kept | "RBI oru rule pottirukkaanga" | regulator | NAMED (RBI) | RBI home page "Current Rates" panel and the monetary policy statement that set it, rbi.org.in | 1 |
| 1:48 | Savings earn 3-4% | none | none | NONE | RBI DBIE, weighted average deposit rates, dbie.rbi.org.in | 3 |
| 1:53 | Loans at 9%, 12%, 18% | none | none | NONE | RBI DBIE lending rates; bank rate cards | 3 |
| 2:05-2:13 | RBI sets loan rules, prints money, controls nationalised banks | none | regulator | NONE | RBI Act 1934 and Banking Regulation Act 1949, indiacode.nic.in; note: notes are printed by BRBNMPL and SPMCIL | 3 |
| 3:11-3:50 | ₹100 -> ₹97 -> ₹94.1 -> total ₹291 digital money | "Finance-la ... money multiplier-nu solvaanga" [3:58] | own calculation | VAGUE | Textbook concept; better: Bank of England Quarterly Bulletin 2014 Q1 "Money creation in the modern economy" | own |
| 4:24 | Starting a bank needs ₹500 cr minimum capital | none | regulator | NONE | RBI "On tap licensing of universal banks in the private sector" guidelines (Aug 2016), rbi.org.in notifications (known: may be stale) | 3 |
| 4:41 | PMC Bank, Mumbai and Pune, Sept 2019 | none | news outlet | NONE | RBI press release on directions under Section 35A, 23-24 Sept 2019, rbi.org.in | 2 |
| 5:02-5:10 | ₹8,800 cr loan book, about ₹6,500 cr to one real estate company | none | news outlet | NONE | MD Joy Thomas's letter to RBI and the Mumbai Police EOW FIR, reported by PTI, ET, Indian Express (Oct 2019) | 2 |
| 5:19 | 21,000 dummy accounts to hide it from RBI | none | news outlet | NONE | EOW FIR figure (about 21,049 fictitious accounts), via ET / IE, Oct 2019 (lead) | 2 |
| 5:24-5:27 | Withdrawal cap ₹1,000, then ₹10,000 | none | regulator | NONE | RBI press releases on PMC withdrawal limits, Sept-Nov 2019 | 2 |
| 5:37-5:38 | "This is called NPA" | "finance-la ... solluvaanga" | none | VAGUE | RBI Master Circular on IRAC norms (NPA = loan overdue 90 days) (known: term misused) | 3 |
| 6:07-6:13 | DICGC, RBI subsidiary, pays up to ₹5 lakh, principal plus interest | names DICGC | regulator | NAMED | dicgc.org.in FAQ; DICGC Act 1961; limit raised to ₹5 lakh on 4 Feb 2020 | 1 |
| 6:22-6:26 | Experts say split ₹20 lakh into ₹5 lakh blocks across banks | "financial experts ellaam ... solvaanga" | none | VAGUE | Derived from the DICGC per-bank limit (own logic) | 3 |
| 6:30-6:37 | SLR 18% | none | regulator | NONE | RBI "Current Rates" panel | 1 |
| 6:46 | RBI is the lender of last resort | names RBI | regulator | NAMED | RBI functions page | 1 |
| 6:53 | PMC merged with "Unity Finance Bank" | none | regulator | NONE | RBI scheme of amalgamation of PMC into Unity Small Finance Bank, Jan 2022 press release | 2 |
| 5:57-6:02 | Indian banking is "one of the safest" regulated systems | none | none | NONE | Would need IMF FSAP for India or the Basel RCAP review | 3 |
| 7:04 | 140 crore people trust the system | none | govt statistic | NONE | UN World Population Prospects / MoHFW projections | 3 |
| (from description) | "₹5 lakh per depositor, per bank"; "check official RBI and DICGC sources"; "HDIL connection" | description | regulator | NAMED | dicgc.org.in | 1 |

**B. Unsourced load-bearing numbers**
- Hook [0:15]: money credited to you leaves for "vera oruthar account" the next second. No number, but it is the hook claim and it is a stretch (see E).
- Payoff number ₹291 [3:50]: own arithmetic, correct for a 3% CRR-only model (100 + 97 + 94.09 = 291.09).
- ₹500 cr minimum capital [4:24], PMC ₹8,800 / ₹6,500 cr [5:02-5:05], 21,000 accounts [5:19]: all spoken with no source.
- The ₹10 lakh hospital bill and ₹5 crore balance [5:30-5:33] are imagined illustrations, said like facts.

**C. Research moves**
- Read RBI's current rates (CRR, SLR) and DICGC's limit. Anchor: the RBI rates panel and dicgc.org.in.
- Built a worked ledger: ₹100 walked through two loans (own calculation).
- Built a failure case from 2019 news archives (PMC and HDIL).
- Named three walk-on borrowers by city (Coimbatore, Madurai, Bangalore) to make it local.
- Converted a rule into advice (₹20 lakh split into 4 banks).

**D. Research path reconstruction**
1. Pick the evergreen "where does my deposit go" question, paired with the same-day Instagram reels ("bank keeps only 3%") (I).
2. Search "RBI CRR rate now" -> RBI home page or a Mint / ET explainer -> 3%; same for SLR 18%.
3. Search "how banks create money money multiplier example" -> textbook-style explainer sites -> design the ₹100 ledger.
4. Search "minimum capital to start a bank in India" -> RBI on-tap licensing guidelines or a news explainer -> ₹500 cr.
5. Search "PMC Bank scam HDIL loan amount" -> ET / IE / Mint archives, Sept-Oct 2019 -> ₹8,800 cr, ₹6,500 cr, 21,000 accounts, ₹1,000 cap.
6. Search "DICGC insurance limit" -> dicgc.org.in FAQ or Budget 2020 news -> ₹5 lakh, RBI subsidiary.
7. Search "PMC Bank merger" -> RBI press release, Jan 2022 -> Unity Small Finance Bank (said wrong on air).
8. Script: myth, 3 characters, ₹100 walk, failure, 3 safety layers, trust.
9. Description: chapters, DICGC "per depositor, per bank", and a disclaimer that points to RBI and DICGC.

**E. Suspect claims**
- (TOP) Hook [0:15]: credited money "goes to another person's account" the next second. Why suspect: deposits are not moved out of your account; the bank lends against its total deposits and your balance stays yours. Error type: hook overstated vs body (the body at [2:27] even says the ₹100 stays yours). Check: RBI financial education material on how deposits work (rbi.org.in, "Financial Education" pages).
- (TOP) Money multiplier with CRR only [2:46-3:50]. Why suspect: with SLR 18% also in force, a bank can lend at most about 79% of each new deposit to customers, not 97%; and the modern central-bank view is that loans create deposits, not the reverse. Error type: leaky model presented as fact. Check: "Money creation in the modern economy" (Bank of England, 2014) and RBI's own SLR rule; recompute 100 x (1 - 0.03 - 0.18).
- (TOP) "NPA" used for the withdrawal cap [5:37] (known). Error type: concept mislabel.
- "Minimum capital ₹500 crore" [4:24] (known). Error type: possibly stale rule. Check: latest RBI universal bank licensing guidelines.
- RBI "prints" money and "controls all nationalised banks" [2:05-2:13]. Why suspect: printing is done by BRBNMPL and SPMCIL; RBI regulates all banks, private ones too. Error type: stretched definition. Check: RBI currency management pages.
- 21,000 dummy accounts [5:19]. Likely right (about 21,049 in the EOW FIR, K), but no source said. Check: EOW FIR reporting, Oct 2019.
- Withdrawal caps ₹1,000 and ₹10,000 [5:27]. The real sequence went higher (₹25,000, ₹40,000, ₹50,000 later) (K). Error type: incomplete. Check: RBI press releases on PMC, Sept-Nov 2019.
- "Unity Finance Bank" [6:53] (known). Error type: name error.
- "One of the safest regulations in the world" [5:59]. Error type: unsourced superlative. Check: IMF FSAP India.
- CRR 3% [2:46]. Right as of the Nov 2025 cut (K), but the research file notes an RBI move on 7 Oct 2026, 3 days before upload. Check: RBI policy statement, Oct 2026.

**F. Story bank**
- Real incidents:
  - PMC Bank crash, Mumbai and Pune, Sept 2019, retired teachers and daily-wage savers locked out [4:41-5:35], 58% to 69% of runtime. Job: fear and stakes.
  - PMC rescue by merger [6:53], 85%. Job: reassurance, closes the PMC loop.
- Analogies:
  - RBI = cricket umpire [2:05] -> regulator who sets rules and penalises. Mostly exact; leaky because RBI is also a player (it lends to banks).
  - Bank = "intermediate broker" [1:53] and "money making machine" [1:34] -> spread business. Exact enough.
  - Creating money = "keyboard-la type panni" [4:00] -> loans create digital deposits. Good image; overstated, because banks are still limited by capital and reserves.
  - Home cash in the *beero* [5:54] -> the panic reaction. Cultural and exact.
- Worked examples:
  - ₹100 deposit, 3% CRR, Priya the Madurai student gets ₹97, a bike buyer gets ₹94 -> total ₹291 digital vs ₹100 cash [3:11-3:50]. Teaches fractional reserve banking.
  - ₹20 lakh split into four ₹5 lakh deposits [6:22]. Teaches the DICGC per-bank limit.
- Twists and knots:
  - "Appo bank ellaam fraud panraangala?" opens [0:27], closes at the trust thesis [7:04-7:18].
  - "Want to start a bank too?" opens [4:17], closes with the ₹500 cr punch [4:24-4:30].
  - "What happens if the model slips?" opens [4:34], closes with PMC [4:41-5:43].
- Emotion and humour:
  - The "dopamine" list (shopping, lover, food) [0:02-0:09].
  - Deadpan: "Yes kandippa start pannalaam" [4:22], then the ₹500 cr catch.
  - Hospital bill fear [5:33].

**G. Language bank**
- "Appo bank ellaam fraud panraangala?" [0:27] (provocation question)
- "So, let's nuke it." [0:39] (signature)
- "Mudhalla namakku irundha periya myth-a pirikkalaam." [0:40] (myth-bust opener)
- "So, ithu oru money making machine." [1:34] (named idea)
- "Surukkamaa sollanumna" [2:17] (summary turn)
- "athuthaan kedaiyaathu" [2:28] (kill the guess)
- "Inga thaan CRR ulla varudhu" [2:33] (concept entry)
- "Yes kandippa start pannalaam" [4:22] (fake agreement before the catch)
- "Athu yen theriyumaa" [4:27] (re-hook question)
- "Ithukku peyar thaan finance-la" [5:37] (naming formula)
- "beero-kulla adukki vechuralaamaa nu mattum yosikkaatheenga" [5:54] (reassurance turn)
- "Last, RBI. The lender of last resort." [6:46] (list closer)
- CTA: "keezha comment-la sollunga" [7:59]; "Marakkaama neenga indha maathiri content-ku follow pannikkonga" [8:03]

**H. What a copycat would miss**
- The fear-then-relief arc: PMC makes you scared, then three numbered safety layers give you back control, with one action (split ₹20 lakh). The worry is created and then solved inside 3 minutes.

**I. Loophole and fix**
- Weakest point: the core model ignores SLR, so the viewer's takeaway (97% is lent) is wrong under today's rules; and the hook claims something the body denies.
- Rule: when a video teaches a mechanism, run the model with every rule that applies (CRR and SLR, tax and fees), and the hook must be true in the body's own words.

---

### 2. The Genius Business Strategy Behind GTA 6 (3WdBlJcdeSo, 25 Sep 2026, 8:22, 47,512 views)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 0:00 | 7 stars' films in a year collect less than this game | none | own calculation | NONE | Box office trackers (Sacnilk, Box Office India) for each star's yearly total | 3 |
| 0:00 | ₹10,000 cr made 3 days before launch | none | none | NONE | No public pre-order revenue; Take-Two only reports net bookings per quarter (ir.take2games.com) | 3 |
| 0:11 | 45 lakh gamers paid in advance (amount `[?]`) | none | none | NONE | Not public | 3 |
| 0:16 | ₹7,500 standard vs ₹9,500 Ultimate; 9 in 10 bought Ultimate | none | none | NONE | PlayStation Store India / Xbox Store India for prices; the edition mix is not public | 3 |
| 0:55 | GTA 5 made $815M on day one | none | company filing | NONE | Take-Two press release, 18 Sept 2013, ir.take2games.com | 2 |
| 1:06 | $1 billion in 3 days, record | none | company filing | NONE | Take-Two press release, 20 Sept 2013; Guinness World Records entry | 2 |
| 1:11 | 225 million copies sold | none | company filing | NONE | Take-Two quarterly earnings release ("sold-in over X million units") | 2 |
| 1:46 | GTA Online about ₹80 cr a week | none | none | NONE | Analyst estimates only; Take-Two reports "recurrent consumer spending" as a share, not per game | 3 |
| 1:50 | ₹42,000 cr `[?]` so far | none | none | NONE | Same as above | 3 |
| 2:48 | A year of rumours at ₹12,000-14,000 | "Internet full-aa ... rumor paravittu" | social media post | VAGUE | Reddit / X threads (lead) | 3 |
| 3:06 | Almost 90% bought the Ultimate edition | none | none | NONE | Not public | 3 |
| 3:25 | Digital-only, so "100% profit margin" | none | none | NONE | Take-Two 10-K (digital share of net bookings; platform fees) | 3 |
| 4:29-4:52 | Nestlé in 1970s Japan sold coffee candies to children; Japan became the biggest coffee market | "prasiddhamaana case study irukku" | book | VAGUE | Clotaire Rapaille, *The Culture Code* (2006) tells this story (K); International Coffee Organization data for market rank | 3 |
| 5:13 | ₹9,500 cr `[?]` from pre-sales | none | none | NONE | Not public | 3 |
| 5:19-5:22 | Take-Two stock price is falling | none | market data | NONE | NASDAQ: TTWO price history | 2 |
| 5:27 | "Buy the rumor, sell the news" | "stock market-la oru famous principle" | none | VAGUE | Market adage | 3 |
| 5:36-5:44 | Take-Two promised revenue from ₹56,000 cr to ₹68,000 cr; GTA 6 fills the ₹12,000 cr gap | "Take-Two, Wall Street-kku oru direct promise" | company filing | VAGUE | Take-Two quarterly earnings release and call: fiscal-year net bookings outlook, ir.take2games.com | 2 |
| 7:37 | "$40 billion" company (English segment) | none | market data | NONE | Market capitalisation on NASDAQ | 2 |
| 7:39 | "$8 billion net booking" at release (English segment) | none | company filing | NONE | Take-Two outlook in the earnings release | 2 |
| 7:47 | Global X Video Games ETF holds Take-Two, chipmakers, publishers | names the ETF | company filing | NAMED | Global X fund page and fact sheet (HERO), globalxetfs.com | 1 |
| 8:04 | TTWO about ₹17,000 a share; buy fractional shares for ₹100-500 via "RBI certified apps" | none | none | NONE | RBI Liberalised Remittance Scheme master direction; IFSCA for GIFT City platforms | 3 |
| (from description) | "R&D & Scripting: Prabhakaran, Anush"; "not SEBI-registered investment advisers" | description | none | NONE | n/a | n/a |

**B. Unsourced load-bearing numbers**
- Hook: ₹10,000 cr [0:00], 45 lakh gamers [0:11], 9 in 10 on ₹9,500 [0:16]. None has a source, and they do not reconcile (known drift).
- Payoff: ₹10 piracy then vs ₹9,500 now [7:08-7:15]. The ₹9,500 price is unsourced.
- Mid-video: ₹80 cr a week [1:46] and 90% Ultimate [3:06] carry the "it's a business, not a game" thesis with no source.

**C. Research moves**
- Read a launch record from 2013 company press releases ($815M, $1B in 3 days).
- Read the latest Take-Two earnings outlook and converted it to rupees.
- Applied named pricing theory (anchoring, decoy) to the two editions.
- Borrowed a famous marketing anecdote (Nestlé Japan) as the second case.
- Personal confession as evidence (tea shops, San Andreas, net centres).
- Benchmarked against Tamil and Indian cinema stars in line 1.
- Collaboration: an investing channel (Breaking Money) supplied the stock and ETF segment (from description and [0:45]).

**D. Research path reconstruction**
1. Peg: GTA 6 pre-order window (launch 19 Nov 2026 per the research file; video went up 55 days before) (E, earlier card).
2. Search "GTA 6 price India PS5 pre order" -> PlayStation Store or gaming news (IGN India, 91mobiles) -> two edition prices. The research file has ₹5,999 / ₹7,499 marked CHECK, so the store was not the anchor (I).
3. Search "GTA 6 pre orders numbers revenue" -> gaming press and social posts -> 45 lakh, ₹10,000 cr (no official source exists) (I).
4. Search "GTA 5 first day sales record" -> Take-Two 2013 press release / Guinness -> $815M, $1B.
5. Search "GTA 5 copies sold 2026" -> Take-Two latest earnings release -> 225M.
6. Search "GTA Online shark cards revenue" -> gaming press quoting analysts -> ₹80 cr a week.
7. Search "decoy pricing examples" -> marketing explainers (the medium vs large popcorn example is the classic one) (I).
8. Search "Nestle Japan coffee candy children" -> blogs retelling Rapaille's *The Culture Code* (I, K).
9. Search "Take-Two guidance GTA 6 fiscal 2027" -> earnings call coverage (CNBC, Reuters) -> ₹56,000 cr to ₹68,000 cr, $8B.
10. Hand over to Breaking Money for ETF and fractional share options (Global X fund page; Indian apps that sell US shares).
11. Convert every dollar figure to rupees, except the 2013 history.

**E. Suspect claims**
- (TOP) ₹10,000 cr / ₹10 crore `[?]` / ₹9,500 cr `[?]` / 45 lakh buyers (known drift). 45 lakh x ₹9,500 is at most about ₹4,275 cr. Check: Take-Two Q2 FY27 earnings release (net bookings, pre-order commentary), ir.take2games.com.
- (TOP) "Japan world-oda biggest coffee market aanadhu" [4:52]. Why suspect: the US is the largest coffee market; Japan is a large importer but not the biggest (K). Error type: wrong superlative inside an anecdote. Check: International Coffee Organization consumption by country (ico.org). The candy story itself comes from a consultant's book, not a Nestlé document: Error type: anecdote as fact. Check: Nestlé Japan corporate history; Rapaille, *The Culture Code*.
- (TOP) "100% profit margin" on digital sales [3:25]. Why suspect: console stores take a platform fee (commonly about 30%, K), and development and marketing costs remain. Error type: wrong mechanism. Check: Take-Two 10-K, cost of revenue and digital share.
- "Almost 90%" bought Ultimate [3:06]. No public source; probably invented or from a social post. Error type: unsourced statistic. Check: Take-Two never discloses edition mix; drop it or say "reports suggest".
- Rockstar "allowed" piracy to build loyalty [4:55-5:09]. Why suspect: Rockstar used DRM and fought piracy; loyalty from piracy is a story, not a strategy on record. Error type: motive invented, correlation as cause. Check: Rockstar / Take-Two statements on piracy (news archives, 2008 GTA IV PC DRM).
- "RBI certified apps" for US fractional shares [8:04]. Why suspect: RBI does not certify investing apps; overseas investing runs under the LRS, and GIFT City platforms fall under IFSCA (K). Error type: wrong regulator. Check: RBI LRS master direction; IFSCA circulars.
- "Go to NASDAQ and buy TTWO" [7:31] (known). Error type: compliance risk (buy call).
- "3 days before launch" [0:00] while launch was 55 days away (earlier card). Error type: wrong date framing. Check: Rockstar Newswire launch date.
- GTA Online ₹80 cr a week [1:46]. Plausible only as an analyst estimate. Error type: estimate as fact. Check: Take-Two "recurrent consumer spending" disclosures.

**F. Story bank**
- Real incidents:
  - GTA 5 launch week, Sept 2013: $815M day one, $1B in 3 days [0:55-1:06], 11-13%. Job: scale proof.
  - Nestlé Japan coffee candies, 1970s [4:31-4:52], 54-58%. Job: proof by analogy (weak source).
  - Take-Two share price falling despite pre-sales [5:19-5:27], 64%. Job: twist.
- Analogies:
  - PUBG Royal Pass and gun skins = GTA Online shark cards [1:31-1:34]. Exact.
  - One-time cinema hit vs steady subscription income [2:00-2:12]. Exact.
  - Tea shop ₹10 vs ₹15 [2:24-2:30] -> price sensitivity of "conservative spenders". Exact and personal.
  - Medium vs large popcorn [3:09] -> decoy pricing. Exact (classic decoy).
  - KFC on in-game fried chicken, Kingfisher on an in-game flight [6:14-6:27] -> in-game advertising. Leaky: Kingfisher Airlines shut in 2012 (K), so it is a strange real brand to pick.
  - Kohli and Dhoni Nike ads in an in-game feed [6:58] -> virtual ad inventory.
- Worked examples:
  - A car that takes 40 missions or can be bought for cash [1:39-1:44]. Teaches pay-to-skip.
  - Three viewpoints on one launch: game release, earnings event, collection day [5:49-5:53]. Teaches stakeholder lens.
- Twists and knots:
  - "13 years: a profitable decision?" opens [0:40], first answer [1:23-1:29], reopened by each trigger.
  - "Pre-sales are huge, so why is the stock falling?" opens [5:19], closes [5:27-5:34].
  - "What if GTA 6 flops?" opens [5:57], closes with "they won't even need the cards" [7:01-7:05].
- Emotion and humour:
  - The "biggest fool" jab [0:32] (line has `[?]`, paraphrased).
  - "And namma pasanga enna pannaanga theriyumaa" [3:04] (teasing the audience).
  - Nostalgia confession: first bike, first car, parents not home, ₹10 net centre [3:31-4:16].
  - Callback climax: ₹10 piracy then, ₹9,500 and a queue now [7:08-7:15].

**G. Language bank**
- "Idhula twist ennanna" [0:16] (twist marker)
- "₹500-ku sattai vaanganaale, pathu neram trial paakkura" [0:25] (wallet jab)
- "So, let's nuke it with Breaking Money." [0:45] (signature, collab version)
- "2013-ku rewind panni pogalaam" [0:53] (time jump)
- "Aana ingadhaan oru mukkiyamaana kelvi varugiradhu" [1:15] (re-hook)
- "Idhu thaan avargaludaiya real business-e" [1:29] (reveal)
- "Oru simple example-oda sollanaa" [1:38] (simplifier)
- "Basically naan oru conservative spender" [2:24] (confession)
- "And you know what?" [2:52, 3:24] (English twist marker)
- "Simple-aa sollanumnaa" [3:09] (simplifier)
- "Aana idhu ungalukku nallaave theriyum" [4:27] (complicity line)
- "Aana Wall Street-ukku idhu oru earnings event" [5:51] (lens flip)
- "Idhellaam okay" [5:56] (pivot)
- "Ennaa avanukku thaan 3 trump cards irukku" [6:00] (count-out)
- "But yosichu paarunga" [6:14] (imagine prompt)
- "Line-laye nikka vaithaargal." [7:15] (payoff punch)
- CTA: "NukeIt-a subscribe panni vechukkonga" [8:13]; description: "GAMER or INVESTOR?"

**H. What a copycat would miss**
- The confession is the proof: the host's own ₹10 tea habit and San Andreas childhood make the decoy feel personal, so the viewer recognises himself being played. Without the first-person memory, the triggers are just a marketing lecture.

**I. Loophole and fix**
- Weakest point: every India-specific number (prices, buyers, edition mix, pre-sales) is unsourced and internally inconsistent, and the ending is a stock tip.
- Rule: for a hype product, use only the company's own filings and the official store page for prices; if a number is not public, say so on air ("Rockstar hasn't said"); never end on what to buy.

---

### 3. What Happens When Rich & Poor Kids Studied Together? (dll7jEI4cBA, 1 Aug 2026, 5:51, 4,024 views)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 0:03 | 2007: Delhi's top private schools told poor children will study free | none | budget/scheme document | NONE | Delhi government freeship order (2007) as described in Rao (2019), *American Economic Review* 109(3) | 1 |
| 0:34 | 17 private schools, 2,000+ children monitored | "monitor seigiraar" (the researcher) | academic paper | VAGUE | Rao, G. (2019) "Familiarity Does Not Breed Contempt: Generosity, Discrimination, and Diversity in Delhi Schools", AER, aeaweb.org | 1 |
| 0:48 | TN this year: 83,000 free seats, about 2.5 lakh `[?]` applications, a record | none | govt statistic | NONE | TN School Education Department press release; rteadmission.tnschools.gov.in; The Hindu / DT Next coverage | 2 |
| 1:14-1:23 | RTE Act: 25% entry-level seats in private unaided schools, fees paid by government | "Government-oda Right to Education Act padi" | law/statute | NAMED | RTE Act 2009, Section 12(1)(c) and 12(2), indiacode.nic.in | 1 |
| 1:31-1:38 | Minority-run schools are exempt | none | court/judgment | NONE | Supreme Court, *Pramati Educational and Cultural Trust v Union of India* (2014) | 1 |
| 1:42-1:50 | Join at LKG or class 1 only; free until class 8 | none | law/statute | NONE | RTE Act Sec 12; Tamil Nadu RTE Rules 2011 | 1 |
| 1:50-2:14 | 1-3 km radius, online booking, lottery if oversubscribed | none | law/statute | NONE | TN RTE rules and the yearly admission notice on the portal | 1 |
| 2:16-2:41 | A natural experiment; alphabetical seating put rich and poor children side by side | "Gautam Rao idhu oru natural experiment-aa paarthaar" | academic paper | NAMED | Rao (2019), research design section | 1 |
| 3:03-3:12 | No effect in Maths or Hindi; a small English gap | "Economist Gautam Rao ... solliyirundhaar" | academic paper | NAMED | Rao (2019), test score tables | 1 |
| 3:57-4:10 | Volunteering test: rich children helped at weekends | (study) | academic paper | NAMED | Rao (2019), prosocial behaviour outcomes | 1 |
| 4:11-4:22 | Real cash sharing: 45% more | (study) | academic paper | NAMED | Rao (2019), dictator game results | 1 |
| 4:22-4:35 | Relay race with ₹50-200 prizes: less discrimination in picking teammates | (study) | academic paper | NAMED | Rao (2019), discrimination game | 1 |
| 4:41-5:08 | Free seats raise efficiency, cut wasted talent, create more future taxpayers | none | none | NONE | No source; would need an education-returns study | 3 |
| 5:30 | Portal rteadmission.tnschools.gov.in | names the link | budget/scheme document | NAMED | the portal itself | 1 |
| (from description) | "A Harvard University study led by economist Gautam Rao tracked 2,364 students"; "over 2.5 lakh parents applied for RTE seats in Tamil Nadu" | description | academic paper | NAMED | Rao (2019) | 1 |

**B. Unsourced load-bearing numbers**
- Hook: 83,000 seats and 2.5 lakh `[?]` applications [0:48] (no source said; the record claim needs a dated TN release).
- Payoff: "45% more" money shared [4:18] (named study, but the base is unclear, see E).
- The economy payoff [4:41-5:08] has no number at all.

**C. Research moves**
- Read one academic paper and retold its design and results (the anchor: Rao 2019, AER).
- Read the RTE Act and the state's rules; turned them into "3 rules".
- Used a fresh state statistic as the local peg (TN 2026 applications).
- Handed the viewer an official link (civic CTA).

**D. Research path reconstruction**
1. Peg: TN RTE admissions 2026 news (record applications) (I).
2. Search "rich and poor students study together study Harvard" -> Harvard Gazette / VoxDev / NBER summary of Rao's paper.
3. Read the paper (or its summary): Delhi 2007 policy, 2,364 students, alphabetical seating, test results, three behaviour games.
4. Search "RTE Act section 12 25 percent reimbursement" -> indiacode or education ministry FAQ.
5. Search "RTE minority schools exempt" -> news on the 2014 Pramati judgment.
6. Search "Tamil Nadu RTE admission rules distance" -> rteadmission.tnschools.gov.in notice.
7. Search "Tamil Nadu RTE applications 2026" -> The Hindu / DT Next -> 83,000 seats, about 2.5 lakh.
8. Add a macro "economy" layer from general reasoning (no source) (I).
9. Close with the portal link in speech and description.

**E. Suspect claims**
- (TOP) "45% adhigamaa" money shared [4:18]. Why suspect: the base is unclear (45% more than whom, and in which game?) and I do not recall this number from the paper (K, weak). Error type: possible stretched or misread result. Check: Rao (2019) AER tables for the dictator game, aeaweb.org.
- (TOP) The economy payoff: free seats will "bayangaramaaga" improve market growth and the next generation of taxpayers [5:03-5:08]. Why suspect: the study measured behaviour and test scores, not earnings or taxes. Error type: study stretched past its findings. Check: Rao (2019) conclusion; any long-run follow-up of the same cohort.
- (TOP) TN "record" of 2.5 lakh `[?]` applications for 83,000 seats [0:48]. Why suspect: number tagged `[?]`, no date. Error type: unverified local statistic. Check: TN School Education Department release, 2026 admission round.
- "1-3 km" as the rule [1:50-1:56]. Why suspect: TN uses a neighbourhood limit of 1 km for primary, extendable (K, weak); the video gives a range as one rule (earlier card also noted). Check: TN RTE Rules 2011, Rule on neighbourhood.
- "Telugu, Hindi" schools as minority [1:32-1:38]. Linguistic minorities count, but only if the school holds minority status. Error type: simplification. Check: TN minority school notification.
- "Delhi 2007" for the notice [0:03]. Delhi's freeship quota predates the 2009 RTE Act and started at 20% in some schools (K, weak). Error type: possible mixed policy. Check: Rao (2019) policy background section.

**F. Story bank**
- Real incidents:
  - Delhi 2007: wealthy parents get the notice [0:03-0:34], 1-10%. Job: hook (fear).
  - Rao's alphabetical seating [2:28-2:41], 42-46%. Job: proof that the test was fair.
- Analogies: none strong (E, earlier card). The tests are told as games.
- Worked examples:
  - Volunteering, money sharing and a relay race with ₹50-200 prizes [3:57-4:35]. Teach empathy and less discrimination.
- Twists and knots:
  - "Did marks fall?" opens [0:57], closes [3:03-3:45]: no.
  - "Actually kadhai innum mudiyalla" [3:46] opens the character tests, closes [4:39].
- Emotion: hope; civic duty ("a poor boy's life can change") [5:35-5:42].

**G. Language bank**
- Signature position: [1:06] (the line is `[unclear]`, so it is not quoted)
- "Rombave simple-aa solluren" [1:13] (simplifier)
- "Rule one, minority exception" [1:31] (count-out)
- "Rule two, entry level only" [1:42]
- "Actually kadhai innum mudiyalla" [3:46] (re-hook)
- "Test 1, volunteering" [3:57]; "Test 2, money" [4:11] (count-out)
- "Avangalukku neengale guide pannalaam." [5:26] (civic CTA)
- "Namma government-oda official link ennanna," [5:28] (source hand-off)
- "Description-lume thaaren, check panni paarunga." [5:33] (proof pointer)

**H. What a copycat would miss**
- The fear is the parents', but the proof is the children's behaviour: the video wins the argument with game results (sharing cash, picking teammates), which are easier to picture than test scores.

**I. Loophole and fix**
- Weakest point: the best-sourced video in the batch (a named AER paper, the Act, the portal) is the least viewed; the research was strong but the story lived in Delhi, and the economy payoff overreaches the paper.
- Rule: a named study must only be used for what it measured; if the payoff needs "economy" or "taxes", find a second source or cut it. Put a Tamil family at the centre of a foreign study.

---

### 4. Why Are Students Protesting at Jantar Mantar? NEET Explained (7wi1If5Xz1g, 23 Jul 2026, 4:46, 6,088 views)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 0:26-0:28 | Before 2016, 40+ different medical entrance exams | none | none | NONE | Supreme Court orders on NEET (2013 CMC Vellore; 2016 Sankalp Charitable Trust) via sci.gov.in; MCI notification Dec 2010 | 3 |
| 0:44-0:46 | Capitation: seats sold for ₹2-5 lakh in black money | none | none | NONE | SC judgments on capitation (TMA Pai 2002, Islamic Academy 2003); news investigations | 3 |
| 1:02 | NEET held in 13 languages, Tamil included | none | regulator | NONE | NTA NEET-UG information bulletin, neet.nta.nic.in | 2 |
| 1:12-1:19 | Tamil-medium share 14.44 before NEET, 1.7% `[?]` after | "AK Rajan committee report padi" | govt committee report | NAMED | "High Level Committee on the impact of NEET" report, Govt of Tamil Nadu, 2021 (tn.gov.in, lead) | 1 |
| 1:32-1:45 | US: no entrance exam; MCAT `[?]` after a 4-year degree, 7.5 hours, physics plus psychology and reasoning | none | regulator | NONE | AAMC "What's on the MCAT exam", students-residents.aamc.org | 3 |
| 1:47-1:58 | UK: school maths plus UCAT `[?]`, a 2-hour aptitude test, no science questions | none | regulator | NONE | ucat.ac.uk test format page | 3 |
| 2:09-2:11 | Wrong physics questions were asked; the Rajan committee says so | "Idha naan sollala, Rajan committee-ye" | govt committee report | NAMED | AK Rajan report | 1 |
| 2:23 | 20 lakh+ candidates a year | none | regulator | NONE | NTA NEET-UG result press note | 2 |
| 2:31 | 1,29,000 seats in total | none | regulator | NONE | NMC MBBS seat matrix, nmc.org.in; Lok Sabha answers on MBBS seats | 3 |
| 2:42-2:49 | Per 100 seats: 39 government, 46 private, 15 abroad | none | own calculation | NONE | NMC college list by type; NMC foreign medical graduate data | own |
| 3:17-3:47 | 5-10% upper middle class can reach all 100; 90-95% only the 39 | none | none | NONE | No source (income distribution data would be PLFS / NSSO) | 3 |
| 4:00-4:05 | Paper leaked a day before; sold for ₹30-35 lakh | "endru solraanga" | news outlet | VAGUE | CBI chargesheet and court filings (for 2024); 2026 news for the new leak (lead) | 3 |
| 4:07-4:09 | It has happened 5 times | none | none | NONE | News archive compilation | 3 |
| 4:20-4:39 | Doctors we asked: keep NEET but organise it; or an exit exam after 4 years | "Naanga engalukku therindha doctors-ta visaarikkumbodhu" | interview/podcast | VAGUE | NMC Act 2019 Section 15 (NExT exit exam) for the policy side | 3 |
| (from description) | "publicly available reports, committee findings, Supreme Court observations"; Dharmendra Pradhan; Sonam Wangchuk | description | none | VAGUE | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Core: 1,29,000 seats [2:31] and the 39 / 46 / 15 split [2:45-2:49] carry the "three doors" payoff, with no source.
- "90 to 95% of the people" [3:44] is the emotional payoff, with no source.
- Leak price ₹30-35 lakh and "5 times" [4:03-4:09]: hearsay ("solraanga").

**C. Research moves**
- Read a state committee report (AK Rajan) for the anti-NEET side.
- Compared three countries' doctor selection (India, US, UK) from exam-body pages.
- Built a scale-to-100 model of seats (own calculation).
- Asked doctors the team knows (informal expert interview).
- Took news coverage of the leak.

**D. Research path reconstruction**
1. Peg: Jantar Mantar protests and the paper leak news, July 2026 (description).
2. Search "why NEET was introduced capitation" -> news explainers -> 2 reasons.
3. Search "AK Rajan committee report Tamil medium students percentage" -> The Hindu summary / TN govt PDF -> 14.44 and 1.7.
4. Search "NEET exam languages" -> NTA bulletin -> 13.
5. Search "how are doctors selected in USA UK" -> AAMC MCAT page, UCAT site -> 7.5 hours, 2 hours.
6. Search "NEET 2026 candidates MBBS seats" -> NTA press note, NMC seat matrix -> 20 lakh, 1,29,000.
7. Build the 100-seat split and the "three doors" (own).
8. Search "NEET paper leak price" -> news -> ₹30-35 lakh, "5 times".
9. Call doctors in the team's circle (I).
10. End on a binary comment question.

**E. Suspect claims**
- (TOP) Capitation seats sold for "2 lakh-ilirundhu 5 lakh varaikkum" [0:46]. Why suspect: reported capitation for MBBS seats ran to tens of lakhs or more (K), so ₹2-5 lakh looks 10x or more too low. Error type: wrong unit or possible caption error (lakh vs crore, or "20-50 lakh"). Check: Supreme Court capitation judgments; pre-2016 news investigations (India Today, The Hindu).
- (TOP) 1,29,000 seats with "15 abroad" inside an Indian seat count [2:31-2:49] (earlier card noted the method problem). Why suspect: NMC's MBBS count for 2025-26 is closer to 1.2 lakh (K, weak), and foreign seats are not part of it. Error type: mixed definitions. Check: NMC seat matrix and MoHFW Lok Sabha answer, 2026.
- (TOP) "U.S.-la ... entrance exam-ne onnu kidaiyaadhu" [1:32], then describes the MCAT [1:35]. Why suspect: the MCAT is the entrance exam to US medical schools; the line contradicts itself (the same error is in reel #44, Appendix C). Error type: self-contradiction. Check: AAMC admissions requirements.
- "14.44" without a unit and 1.7% `[?]` [1:12-1:19] (known). Check: AK Rajan report table on medium of instruction, and which years are compared.
- UK "School Maths plus UCAT" [1:49]. Why suspect: UK medicine needs A-level chemistry and usually biology, not just maths (K). Error type: simplification. Check: UCAS / university entry requirements.
- "5 thadavai" (5 leaks) [4:09]. No source, no years. Error type: unsourced count. Check: news archive of NEET irregularities (2015 AIPMT re-test, 2024 leak, 2026).
- "40 plus types of examination" [0:28]. Plausible but no source. Check: SC 2016 order text.

**F. Story bank**
- Real incidents:
  - Jantar Mantar protests and the leak "one day before" [0:00, 4:00], 0% and 84%. Job: peg and second side.
- Analogies:
  - "Moonu door" (three doors) to MBBS [2:53] -> access by money. Exact as a picture; leaky because "abroad" is not an Indian seat.
- Worked examples:
  - Scale 1,29,000 seats to 100 [2:42] -> 39 / 46 / 15 -> middle class has one door [3:02-3:10].
- Twists and knots:
  - TN protests to scrap it, the North to fix it [0:00-0:09], closes at [3:50-4:14].
- Emotion: the middle-class student who fails the cut-off and must re-write [3:10-3:14].

**G. Language bank**
- "Idhu yen-endru therindhukolla vendumendraal" [0:17] (why-pivot)
- "Mudhalil NEET-e yen vandhadhu endru therindhukolla vendum" [0:18] (history first)
- "Aanaa inga enna prachanai-nnaa" [1:10] (problem turn)
- "Idha naan sollala, Rajan committee-ye idha mention panniyirukkaanga." [2:11] (trust line)
- "Ippa-thaan indha video-voda oru main-aana part-kke varom." [2:20] (re-hook)
- "Indha available seats-a naan 100-aa eduthukkiren" [2:42] (scale-to-100 device)
- "Ippa idhu ellaame irukkattum" [4:17] (pivot)
- CTA: "Ippa neenga sollunga" [4:41]; "NEET venumaa vendaamaa" [4:42]

**H. What a copycat would miss**
- The "both sides" frame is carried by a geographic contradiction (TN vs the North), which keeps a political topic neutral; and the trust line "Idha naan sollala" hands blame to a named report.

**I. Loophole and fix**
- Weakest point: the payoff model (100 seats, 3 doors, 90-95%) is built from unsourced numbers and mixes foreign seats into an Indian count.
- Rule: a scale-to-100 model must start from one official count (NMC), keep categories that add up to that count, and show the source on screen.

---

### 5. Can Jana Nayagan REALLY Cross ₹1,000 Crore? (0mmOUEluVG4, 21 Jul 2026, 7:02, 8,354 views)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 0:07 | Budget about ₹500 cr | "endru sonnaargal" | trade tracker | VAGUE | Producer statements; trade handles on X; Cinema Express / Pinkvilla (lead) | 3 |
| 0:48-0:52 | OTT rights about ₹120 cr, highest in Tamil cinema | "Reports padi" | trade tracker | VAGUE | Trade reports; the platform deal is not disclosed | 3 |
| 0:54 | Satellite rights about ₹55 cr | (same) | trade tracker | VAGUE | same | 3 |
| 0:57 | OTT plus satellite = ₹175 cr | own sum | own calculation | NONE | n/a | own |
| 1:08-1:16 | Film footage leaked online (TV news clip, Tamil and English) | news clip | news outlet | NAMED (clip on screen) | Tamil TV news archives (lead) | 2 |
| 1:23 | Other OTT platforms offered only ₹50 cr | none | trade tracker | NONE | Trade reports | 3 |
| 1:45-2:01 | Five rights: theatrical, OTT, satellite, audio, overseas | none | none | NONE | Industry practice; producers council explainers | 3 |
| 2:09 | Ticket money splits four ways: govt, theatre owner, distributor, producer | a friend explains (line `[unclear]`); description lists host "Suresh: First Selfie" | interview/podcast | VAGUE | Guest from the Tamil cinema channel First Selfie (from description) | 3 |
| 2:16-2:29 | ₹160 `[?]` ticket includes 18% GST: ₹24 to govt, ₹136 net | none | own calculation | NONE | GST rate notification for cinema tickets, cbic-gst.gov.in | own |
| 2:33-2:38 | Producer keeps only ₹55-70 | none | own calculation | NONE | n/a | 3 |
| 2:55-3:31 | Commission model vs minimum guarantee (₹60 cr example); 50-50 overflow | none | interview/podcast | NONE | Trade interviews; distributor agreements (not public) | 3 |
| 3:55-4:02 | Multiplex sliding scale: 50-50 in week 1, theatre share rises later; single screens flat | none | none | NONE | PVR INOX annual report (distributor share disclosures), trade explainers | 3 |
| 4:22-4:26 | TN government caps tickets at ₹160-200 | none | law/statute | NONE | Tamil Nadu government order on cinema ticket rates (tn.gov.in, lead) | 3 |
| 4:31-4:39 | Bangalore ticket at ₹800; below 75 seats there is no cap | "naanga Bangalore-kku direct-aa travel panni paathom" | field visit/vox pop | NAMED (own) | Karnataka Cinemas (Regulation) amendment rules 2025, ₹200 cap with a small-screen exemption (K, lead) | 1 |
| 4:39-4:42 | Leo's Hindi version made only ₹40-60 cr | none | trade tracker | NONE | Sacnilk, sacnilk.com | 3 |
| 5:06-5:09 | 2.0 budget about ₹550 cr, worldwide gross about ₹700 cr | none | trade tracker | NONE | Producer (Lyca) statements; trackers | 3 |
| 5:13 | News channels called 2.0 a blockbuster | news | news outlet | VAGUE | n/a | 3 |
| 5:32-5:41 | Budget ₹500 cr; OTT ₹50 cr in talks; satellite ₹64 cr | "solgiraargal" | trade tracker | VAGUE | Trade reports | 3 |
| 5:48 | Needs over ₹35 cr a day for 28 days | none | own calculation | NONE | n/a | own |
| 6:17-6:20 | Fans who pay ₹170 may pay ₹500 | none | none | NONE | Assumption | 3 |
| (from description) | "publicly available trade reports, industry practices, and reasonable assumptions where official figures are unavailable"; "R&D and Scripting: Prabhakaran"; hosts include "Suresh: First Selfie" | description | none | VAGUE | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Hook: budget ₹500 cr [0:07] ("sonnaargal") and the ₹1,000 cr target.
- Core: ₹160 `[?]` ticket [2:16], ₹55-70 to producer [2:38], ₹300-350 cr still to recover [4:13].
- Payoff: ₹35 cr a day for 28 days [5:48] (own maths on trade numbers).

**C. Research moves**
- Collected trade-reported rights deals (OTT, satellite) and the budget.
- Took the leak from TV news.
- Brought in a guest from a cinema channel (First Selfie) to explain ticket splits (from description).
- Pulled GST out of a ticket price and followed one ₹160 ticket to the producer (own calculation).
- Field trip: travelled to Bangalore to check a ticket price and the seat rule.
- Compared with a past film (2.0) and a past Vijay film's Hindi run (Leo).
- Built a break-even model (28 days x ₹35 cr).

**D. Research path reconstruction**
1. Peg: Jana Nayagan release buzz and the leak news (I).
2. Search "Jana Nayagan budget", "Jana Nayagan OTT rights price" -> trade handles on X, Pinkvilla, Cinema Express -> ₹500 cr, ₹120 cr, ₹55 cr.
3. Record or source the TV news clip on the leak.
4. Talk to a cinema-business guest (First Selfie) for rights types, ticket splits, commission vs MG, sliding scale (from description, I).
5. Search "GST on cinema ticket" -> GST rate -> compute ₹24 and ₹136.
6. Search "Tamil Nadu cinema ticket price limit" -> TN order or news -> ₹160-200.
7. Travel to Bangalore; check a premium-screen price and the small-screen rule.
8. Search "Leo Hindi collection", "2.0 budget worldwide collection" -> Sacnilk / trade.
9. Model break-even: budget minus non-theatrical, divided over 28 days.
10. Leave the verdict open; ask for comments on final gross and city ticket price.

**E. Suspect claims**
- (TOP) Satellite ₹55 cr [0:54] vs ₹64 cr [5:39] (earlier card). Error type: internal inconsistency. Check: one trade source, dated, used once.
- (TOP) Ticket split ignores Tamil Nadu's local body entertainment tax [2:16-2:38]. Why suspect: TN levies a local body entertainment tax on top of GST (K, rate has changed over the years), so the producer's share is lower than shown. Error type: missing deduction. Check: TN Local Authorities Entertainments Tax Act and the current rate; cinema bill breakdowns.
- (TOP) "Recover aaga innum roughly 300-la irundhu 350 crore vendum" [4:13] then "1000 crores gross" [5:45]. Why suspect: the two break-even figures come from different, unexplained subtractions; the Instagram teaser said "minimum 800 crore" (earlier card). Error type: model not shown, numbers drift. Check: write the model out (budget, minus non-theatrical, divided by the producer's net share per rupee of gross).
- 18% GST on a ₹160 ticket [2:20]. Right for tickets above ₹100 after the Sept 2025 GST change (K); a ₹100-or-less ticket is taxed lower. Check: CBIC rate notification.
- "75 seats-kku keezhe irundhaa price limit-e kidaiyaadhu" [4:36-4:39]. Plausible (Karnataka's 2025 cap exempts small premium screens, K) but stated from one visit. Check: the Karnataka gazette notification.
- TN cap "₹160-200" [4:26]. The research file could not verify a ₹190 cap (earlier card). Check: the TN government order.
- The forecast outcome: the backlog records a lifetime of about ₹325 cr (earlier card), so the "chance of history" line [6:28] did not hold. Error type: emotion forecast; no base rate given.

**F. Story bank**
- Real incidents:
  - The leak of the film's footage [1:08-1:16], 16-18%. Job: twist (the OTT deal falls).
  - The Bangalore trip [4:31-4:39], 64%. Job: ground-truth proof.
  - 2.0 (2018): called a blockbuster, thin margin [4:58-5:22], 71-76%. Job: reality check.
- Analogies:
  - Distributor in the commission model = "delivery boy" [2:58] -> pure middleman. Exact.
  - MG model = distributor pays an advance and takes all risk [3:14-3:25]. Exact.
- Worked examples:
  - One ₹160 `[?]` ticket -> ₹24 GST -> ₹136 net -> ₹55-70 to producer [2:16-2:38].
  - ₹60 cr MG advance [3:14].
  - 28 days x ₹35 cr [5:48].
- Twists and knots:
  - "1,000 cr: will it or won't it?" opens [0:03]; left open on purpose [6:32].
  - "Does your ticket money all go to the producer?" opens [2:03], closes [2:38].
- Emotion: the farewell film; fans watching 3-4 times [6:07]; "One last dance" [6:36] before the songs (not transcribed).

**G. Language bank**
- "Jana Nayagan padam 1,000 crore adikkumaa adikkaadhaa" [0:03] (fan question hook)
- "budget approximately ₹500 crore endru sonnaargal" [0:07] (hedge)
- "Reports padi indha movie-udaiya OTT rights" [0:48] (source hedge)
- "Aanaal inga thaan oru periya problem start aachu." [1:06] (twist)
- "Kind of oru delivery boy maari" [2:58] (analogy)
- "Padam flop aachunaa producer-e kaali" [3:08] (stakes punch)
- "Public-aaga release aagala" [3:38] (honest limit)
- "Ippodhu indha math-a Jana Nayagan-ukku apply panni paarunga." [4:09] (apply step)
- "Possible-e kidaiyaadhu" [4:30] (verdict)
- "Idhukkaaga naanga Bangalore-kku direct-aa travel panni paathom" [4:31] (field proof)
- "profit margin very very thin" [5:20]
- "Adhu verum gross thaan" [5:57] (myth fix)
- "Aanaa idhukkaana answer release-kku appuram thaan theriyum" [6:32] (open ending)

**H. What a copycat would miss**
- The fan is invited to do the maths, not just hear it: one ticket is followed to the producer, so the "₹1,000 cr" headline becomes a sum the viewer can redo with their own city's price (the description asks for it).

**I. Loophole and fix**
- Weakest point: every input is a trade rumour, the two key numbers change inside the video, and a state tax is missing, so the forecast was soft (and the result fell far short).
- Rule: for a box office forecast, label every input "trade report" with a date, keep one value per input, include every tax, show a base rate (how many Tamil films ever crossed the target), and give a range, not a yes or no.

---

### 6. India's Secret Gold Move (0zqJ-rUnI4A, 14 May 2026, 7:10, 14,033 views)

Times from our Whisper copy; wording from the Gemini copy where Whisper is translated.

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 0:02-0:32 | On 10 May the PM asked: avoid trips abroad for a year, cut petrol, work from home weekly, buy Made in India, no gold for a year | PM named (speech) | founder/official statement | NAMED | PIB speech text, pib.gov.in; PM's official YouTube | 1 |
| 0:35-0:41 | Next day Titan, Kalyan Jewellers fell up to 10%; thousands of crores of market cap lost | none | market data | NONE | NSE / BSE price history for TITAN, KALYANKJIL, nseindia.com | 2 |
| 0:50-0:55 | RBI quietly brought 168 tonnes of gold home from abroad | none | regulator | NONE | RBI "Half Yearly Report on Management of Foreign Exchange Reserves", rbi.org.in > Publications | 2 |
| 0:57-1:04 | RBI holds 880 t; 77% (680 t) stored in India | none | regulator | NONE | Same RBI report (gold held abroad vs domestically) | 2 |
| 1:28 | April 2025: Trump put 26% on India | none | law/statute | NONE | US Executive Order 14257 annex (2 Apr 2025), federalregister.gov | 2 |
| 1:32-1:38 | August: +25%, "51%" total | none | law/statute | NONE | EO of 31 Jul 2025 (25% rate) and EO 14329 of 6 Aug 2025 (+25% for Russian oil) (K) | 2 |
| 1:43-1:46 | Feb 2026 interim deal cut it to 18% | none | law/statute | NONE | USTR / India Commerce Ministry joint statement (lead, post-cutoff) | 2 |
| 2:16-2:22 | US-Iran war disturbed Hormuz, "34% of the world's crude" | none | multilateral | NONE | US EIA "World Oil Transit Chokepoints", eia.gov | 3 |
| 2:27-2:31 | Crude $70 -> $126 in 5 days; $105 today | none | market data | NONE | Brent daily price, EIA or ICE | 2 |
| 2:33 | India imports 85% of its crude | none | govt statistic | NONE | PPAC "Snapshot of India's Oil and Gas data", ppac.gov.in | 2 |
| 2:48-2:53 | Panicked investors pulled out $21B (also "over 20 billion") | none | govt statistic | NONE | NSDL FPI Monitor, fpi.nsdl.co.in | 2 |
| 2:55-3:00 | Forex reserves fell almost $38B in 9 weeks | none | regulator | NONE | RBI Weekly Statistical Supplement, table on foreign exchange reserves | 2 |
| 3:01-3:06 | Rupee all-time low ₹95.36 | none | market data | NONE | FBIL reference rate / RBI reference rate archive | 2 |
| 3:16-3:26 | Forex = country's bank account (dollars, euros, gold, bonds), run by RBI | none | none | NONE | RBI WSS components of reserves | 3 |
| 3:55-4:04 | Import cover: India 11 months, Bangladesh 3, Pakistan 2 | none | multilateral | NONE | RBI; Bangladesh Bank; State Bank of Pakistan; IMF country reports | 3 |
| 4:06-4:18 | Sri Lanka 2022: under 1 month of cover, economy fell, prices rose | none | multilateral | NONE | Central Bank of Sri Lanka annual report 2022; IMF | 2 |
| 4:30-4:46 | $1 was ₹84 last year, ₹95 now; a $1,000 iPhone from ₹84,000 to ₹95,000 | none | own calculation | NONE | RBI reference rates | own |
| 5:04-5:10 | Dubai trip ₹1 lakh -> ₹1.13 lakh | none | own calculation | NONE | n/a | own |
| 5:16-5:21 | Oil is "second largest import", gold next | none | govt statistic | NONE | Commerce Ministry Export Import Data Bank, tradestat.commerce.gov.in | 3 |
| 5:23-5:25 | 800-900 t of gold imported last financial year | none | industry body | NONE | Commerce Ministry data; World Gold Council India, gold.org | 3 |
| 5:29 | 50% of it goes to weddings | none | industry body | NONE | World Gold Council India reports (bridal share of jewellery demand) | 3 |
| 5:32 | Its value: $72B | none | govt statistic | NONE | tradestat.commerce.gov.in (HS 7108) | 3 |
| 5:35-5:38 | Postpone 30% -> save $22B | none | own calculation | NONE | n/a | own |
| 6:08-6:15 | Gold buyers pay 3% GST and 15-20% making charges | none | law/statute | NONE | GST rate for gold, cbic-gst.gov.in; jeweller price lists | 3 |
| 6:18-6:26 | RBI buys gold via "currency swap deal", so no dollars leave | none | none | NONE | RBI Annual Report and forex reserves report (how RBI adds gold) | 3 |
| 6:44-6:49 | In 2022 Russia could not use its gold reserves in the war | none | news outlet | NONE | US / EU sanctions on the Bank of Russia, Feb 2022 (Treasury, Council of the EU) | 3 |
| (from description) | "RBI quietly brought back 168 tonnes"; "publicly available reports, news, economic discussions, and market data at the time of scripting"; tags say "rbi 850 tons gold" | description | none | VAGUE | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Hook: 168 t, 880 t, 77% / 680 t [0:52-1:04]: no source, though the RBI report is the obvious home. The tags say 850 t, so a draft number survived somewhere (E).
- Core: $38B in 9 weeks [2:58], ₹95.36 [3:06], $21B outflow [2:49].
- Payoff: 30% of $72B = $22B saved [5:32-5:38].

**C. Research moves**
- Started from a dated official speech (the peg) and the next-day market reaction.
- Read RBI's gold and forex data.
- Built a timeline from news archives (Apr 2025 -> Aug 2025 -> Feb 2026 -> May 2026).
- Compared India with three neighbours (import cover) and one crash case (Sri Lanka 2022).
- Converted macro numbers into wallet numbers (iPhone, Dubai trip, petrol) (own calculation).
- Explained one mechanism (RBI vs household gold buying) and one historical lesson (Russia 2022).

**D. Research path reconstruction**
1. Peg: the PM's 10 May 2026 appeal (speech clip or PIB text).
2. Search "Titan Kalyan shares fall Modi gold" -> Moneycontrol / ET Markets -> up to 10%.
3. Search "RBI gold repatriation 2026 tonnes" -> RBI forex reserves report or news -> 168 t, 880 t, 77%.
4. Search "Trump tariff India timeline" -> Reuters / news -> 26%, +25%, interim deal 18%.
5. Search "crude oil price Iran war Hormuz" -> Reuters / EIA -> $70 to $126, $105, 34%.
6. Search "India crude import dependence" -> PPAC -> 85%.
7. Search "FPI outflow 2026", "forex reserves fall 9 weeks", "rupee record low" -> NSDL, RBI WSS, news.
8. Search "import cover Bangladesh Pakistan months" -> news / IMF -> 3 and 2 months; Sri Lanka 2022.
9. Build wallet examples (iPhone, Dubai trip) (own).
10. Search "India gold imports tonnes value FY26" -> Commerce Ministry / WGC -> 800-900 t, $72B, 50% weddings.
11. Search "why RBI buying gold" -> explainers -> "currency swap" and Russia 2022 (weak sources) (I).
12. Conclusion: both moves good.

**E. Suspect claims**
- (TOP) RBI buys gold "currency swap deal use panni", so "dollar India-va vittu veliya pogaadhu" [6:18-6:26]. Why suspect: RBI buys gold with its foreign currency reserves on the international market (K); the dollars do leave as payment, but total reserves do not fall because gold replaces them. "Currency swap" is a different tool. Error type: wrong mechanism. Check: RBI Annual Report (foreign exchange reserves section) and the half-yearly forex report.
- (TOP) "26% + 25% = 51%" [1:28-1:38] (known). The video's own example uses 50% [1:58].
- (TOP) Russia "couldn't use its gold" [6:44-6:49] (known). What was frozen was foreign currency reserves held abroad; Russia's gold was mostly at home but could not be traded in Western markets (K).
- "34% of the world's crude" via Hormuz [2:18]. Why suspect: EIA puts the flow at about a fifth of world petroleum liquids consumption (K); "a third" is closer to the share of seaborne crude trade. Error type: mixed definitions. Check: EIA chokepoints page; IEA Hormuz fact sheet.
- "Second largest import oil" [5:19] (known; oil is the largest).
- "800 to 900 tons" imported, "50% for weddings", "$72B" [5:25-5:32]. Why suspect: the 50% bridal figure usually refers to jewellery demand, not imports (K); the tonnage range is wide. Error type: mixed definitions. Check: WGC "India Gold Market Update"; tradestat.commerce.gov.in HS 7108.
- iPhone ₹84,000 -> ₹95,000 [4:38-4:46]. Why suspect: Apple sets Indian prices with duties and taxes, and many iPhones are now assembled in India (K), so the price is not $ x rate. Error type: leaky worked example. Check: Apple India price history.
- "Bangladesh 3 months, Pakistan 2 months" [4:01-4:06]. Plausible for some months; no date. Error type: undated comparison. Check: Bangladesh Bank and SBP reserve data for the same month.
- 168 t repatriated [0:52]. Post-cutoff for this reader. The tags say "850 tons" (E). Check: RBI half-yearly forex report, March 2026 edition.

**F. Story bank**
- Real incidents:
  - The PM's 10 May appeal [0:02-0:32], 0-7%. Job: hook and peg.
  - Jeweller stocks crash the next day [0:35-0:43], 8-10%. Job: proof that it mattered.
  - RBI's silent gold move [0:50-1:04], 12-15%. Job: the contradiction knot.
  - Sri Lanka 2022 [4:06-4:18], 57-60%. Job: fear by comparison.
  - Russia 2022 [6:44-6:49], 94-95%. Job: the "real reason" (misframed).
- Analogies:
  - Forex reserve = the country's bank account, "international savings account" [3:16-3:19] -> reserve assets. Exact enough.
  - Tariff on a $100 product becomes $150 [1:54-2:04] -> who pays and why sales fall. Simplified (assumes full pass-through).
- Worked examples:
  - iPhone at ₹84 vs ₹95 a dollar [4:35-4:50]. Teaches currency pass-through (leaky).
  - Dubai trip ₹1 lakh -> ₹1.13 lakh [5:06-5:10]. Consistent maths (95/84 = 1.13).
  - Postpone 30% of $72B gold imports -> $22B [5:35-5:38].
- Twists and knots:
  - PM says don't buy gold, but RBI brings gold home: why? opens [1:05-1:16], closes [6:55-6:59].
  - "Three reasons" for the appeal opens [1:20], closes [3:00].
- Emotion: fear (Sri Lanka), relief ("India ippa andha stage-la illa" [4:20]).

**G. Language bank**
- "May 10-aam thedhi Prime Minister Modi" [0:02] (dated peg opener)
- "Aanaa inga niraiya perukku theriyaadha oru vishayam ennanna" [0:45] (secret reveal)
- "RBI silent-aa oru periya move panniyirukkaanga" [0:50]
- "Neraya perukku nyaabagam irukkumnu nenaikkiren" (Gemini) [1:26] (memory hedge)
- "Adha oru simple-aana example-oda solren" [1:51] (simplifier)
- "Reason 2" [2:16]; "Reason 3" [2:38] (count-out)
- "Forex reserve-a country-yin bank account-aa vaithukkollalaam" [3:16] (analogy)
- "Aanaa India ippa andha stage-la illa" [4:20] (reassurance)
- "Sari, ippa, rupees weak aanaa enna nadakkum?" [4:28] (wallet turn)
- "namma Indian rupee thaan weak-aayirukku" [4:50] (myth fix)
- "Idhu purely oru consumption expense" (Gemini) [6:15]
- "Ippa yosichu paarunga" [6:35] (imagine prompt)
- "Modi gold vaangaadhu endru sonnadhu nalladhukku-thaan" [6:57] (verdict)
- CTA: "Indha maadhiri news-kku pinnaadi, world politics niraiyave irukkum" [7:01-7:03]; "NukeIt-ku subscribe pannunga" [7:06] (name tagged `[?]` in Whisper)

**H. What a copycat would miss**
- The video is built on one contradiction between two arms of the state (PM: don't buy gold; RBI: buying gold), and every macro number is followed within seconds by a wallet number. Without the contradiction, it is a dry macro list.

**I. Loophole and fix**
- Weakest point: the "real reason" section, the payoff, rests on a wrong mechanism (currency swap) and a misframed incident (Russia's gold).
- Rule: the payoff claim gets the strictest check in the video. For any central bank mechanism, cite the central bank's own document (RBI Annual Report, forex report), never an explainer.

---

### 7. IPL Is NOT Cricket, It's a ₹50,000 Crore Business Empire (twjVzCNhnME, 8 May 2026, 5:57, 324,218 views)

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 0:06, 4:32-4:36 | A team that lost 17 years sold for ₹16,660 cr; Aditya Birla bought it, March 2026 | none | news outlet | NONE | United Spirits / Diageo stock exchange filing on the RCSPL sale (bseindia.com, nseindia.com); buyer's press release | 2 |
| 0:13, 4:40 | Biggest deal in Indian sports history | none | none | NONE | Compare with past franchise deals (news) | 3 |
| 0:20-0:23 | IPL 2026 total revenue about ₹13,000 cr in 7 weeks (weeks `[?]`) | none | none | NONE | BCCI annual report (IPL income), bcci.tv; or a consultancy valuation report | 3 |
| 0:26-0:34 | 2025: 1,500 Indian films, box office ₹13,395 cr | none | consultancy/broker report | NONE | Ormax Media "India Box Office Report 2025", ormaxmedia.com (lead) | 2 |
| 0:39, 4:58 | Winner gets ₹20 cr; owner keeps only ₹10 cr | none | founder/official statement | NONE | BCCI / IPL prize money announcement, iplt20.com | 2 |
| 1:03-1:08 | 75% of IPL revenue is broadcast rights: ₹9,678 cr | none | own calculation | NONE | BCCI media rights e-auction result, June 2022: ₹48,390 cr for 2023-27 (÷ 5 = ₹9,678 cr), bcci.tv | 1 |
| 1:11-1:23 | BCCI keeps 50% for domestic cricket; 50% split over 10 teams; ₹425 cr each, win or lose | none | news outlet | NONE | Central rights distribution as reported (ET, Moneycontrol, lead) | 2 |
| 1:27-1:55 | Revenue split: 12% team sponsorship, 5% central sponsors, 4% title (line `[unclear]`), 3% tickets, 1% merchandise | none | none | NONE | Not a BCCI disclosure; likely an explainer graphic (lead) | 3 |
| 1:42 | Central partners: Dream11, CEAT, RuPay | none | founder/official statement | NONE | iplt20.com sponsors page for the 2026 season | 2 |
| 1:48 | Title sponsors: DLF IPL, TATA IPL | none | founder/official statement | NONE | BCCI title sponsorship announcements | 2 |
| 2:13-2:19 | SRK owns only 55% of KKR; Juhi Chawla and Jay Mehta group 45% | none | company filing | NONE | Knight Riders Sports Pvt Ltd shareholding, MCA filings (mca.gov.in); news | 2 |
| 2:21-2:28 | Preity Zinta owns 23% of Punjab Kings; Mohit Burman (Dabur family) 4.5% `[?]` | none | company filing | NONE | KPH Dream Cricket Pvt Ltd, MCA filings; news | 2 |
| 2:41-2:47 | CSK FY2024 revenue about ₹676 cr | none | company filing | NONE | Chennai Super Kings Cricket Ltd annual report FY24 | 1 |
| 2:50-2:56 | BCCI's ₹425 cr = 63% of CSK revenue | none | own calculation | NONE | n/a (425/676 = 62.9%) | own |
| 3:04-3:16 | 8 jersey sponsors (Etihad, Ashok Leyland front, FedEx back), about ₹100 cr | none | news outlet | NONE | CSK annual report (sponsorship income); sponsor announcements | 2 |
| 3:17-3:20 | Tickets and merchandise about ₹150 cr | none | company filing | NONE | CSK annual report | 2 |
| 3:23-3:28 | Home matches: 80% of ticket money to the home team, 20% to BCCI | none | none | NONE | IPL franchise agreement (not public) | 3 |
| 3:50 | CSK net profit 2024 about ₹229 cr (line `[unclear]`; number seen in the Tamil-script copy too) | none | company filing | NONE | CSK annual report FY24 | 2 |
| 4:03-4:16 | Team B: tickets and merch ₹45-60 cr; jersey about ₹110 cr; net profit ₹222 cr; "3%" gap to CSK | none | company filing | NONE | Royal Challengers Sports Pvt Ltd financials (United Spirits annual report, subsidiary section), diageoindia.com | 2 |
| 4:26-4:30 | Team B never won in 17 years, first win 2025 | none | news outlet | NONE | iplt20.com results archive | 2 |
| 5:03 | ₹10 cr is "0.08 percentage" of their total revenue | none | own calculation | NONE | n/a | own |
| 5:12-5:22 | IPL earns ₹13,000 cr directly but impacts society by ₹50,000 cr; ₹37,000 cr to hotels, restaurants, MSMEs | none | none | NONE | No known study; an economic impact report would be needed | 3 |
| 5:25-5:28 | Coke, Dream11, Swiggy, Zomato pay for this | none | none | NONE | TAM AdEx / BARC ad volume reports | 3 |
| (from description) | "RCB became worth ₹16,660 crore"; "publicly available sources, industry reports, media publications, and reasonable assumptions as of 2026"; "R&D & Scripting: Prabhakaran, Fakir" | description | none | VAGUE | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Title and payoff: "₹50,000 crore" [5:16]. No source anywhere, and it is the title number.
- Hook: ₹16,660 cr [0:06]; ₹13,000 cr [0:23]; ₹13,395 cr box office [0:34]; ₹20 cr prize [0:39].
- Core: ₹425 cr per team [1:23]; the revenue pie percentages [1:03-1:55].

**C. Research moves**
- Used one deal (the media rights auction) and did per-year maths (₹48,390 cr ÷ 5).
- Read two team P&Ls (CSK annual report; RCB via its parent's filings) and compared them side by side.
- Built a revenue pie of the whole league.
- Ownership look-up for two famous owners (SRK, Preity Zinta).
- Benchmarked league revenue against the whole Indian film industry (Ormax-style total).
- Withheld one team's identity (Team B) for about 2 minutes.

**D. Research path reconstruction**
1. Peg: IPL 2026 mid-season plus the March 2026 RCB sale news (I).
2. Search "RCB sale price buyer" -> exchange filing coverage (ET, Mint) -> ₹16,660 cr, Aditya Birla.
3. Search "India box office 2025 total" -> Ormax report coverage -> ₹13,395 cr, 1,500 films.
4. Search "IPL media rights 2023-27 value" -> BCCI June 2022 press release -> ₹48,390 cr -> ÷ 5 (own).
5. Search "IPL revenue breakdown percentage" -> explainer articles or infographics -> 75/12/5/4/3/1.
6. Search "IPL central pool per team" -> news -> ₹425 cr.
7. Search "KKR ownership", "Punjab Kings ownership" -> news / MCA -> 55/45, 23%.
8. Search "CSK annual report FY24 revenue profit" -> CSK AR / Moneycontrol -> ₹676 cr, ₹229 cr.
9. Search "RCB revenue profit FY24" -> United Spirits AR / news -> ₹222 cr.
10. Search "IPL prize money 2026" -> IPL site -> ₹20 cr.
11. Search "IPL economic impact" -> source unknown -> ₹50,000 cr (I).
12. Script: Team A vs Team B, reveal, the stars, "Neengalum naanume".

**E. Suspect claims**
- (TOP) "₹50,000 crore" economic impact, with "₹37,000 cr" to hotels and MSMEs [5:12-5:22]. Why suspect: no source on air, in the description, or in the earlier notes; the split looks derived (50,000 - 13,000) rather than measured. Error type: unsourced title number. Check: search for an IPL economic impact study (BCCI, a consultancy such as D&P Advisory, Brand Finance); if none, drop the number from the title.
- (TOP) ₹425 cr per team vs 50% of ₹9,678 cr = ₹484 cr (earlier card). Error type: internal inconsistency. Check: BCCI annual report central rights distribution.
- (TOP) "17 varushamaa thotrukkonde" as the hook [0:00-0:06] while the body says the team won in 2025 [4:30] before the sale. Error type: hook overstated vs body. Check: iplt20.com 2025 final result; sale announcement date.
- Dream11 as a central partner [1:42]. Why suspect: India's online gaming law of Aug 2025 banned real-money gaming, and Dream11 stepped away from cricket sponsorships (K). Error type: likely outdated. Check: iplt20.com 2026 sponsors page.
- "Mohit Burman ... 4.5%" [2:28] (`[?]`). Burman is usually reported as the largest owner (about 48%, K). Error type: possible caption error. Check: MCA filings of KPH Dream Cricket.
- "0.08 percentage" [5:03] (earlier card): works only against league revenue. Error type: wrong base.
- Home ticket 80/20 split [3:23-3:28]. No public source. Error type: unsourced claim. Check: IPL franchise agreement terms as reported.
- The revenue pie [1:03-1:55]. Why suspect: BCCI does not publish such a split; percentages add to exactly 100. Error type: unsourced framework. Check: BCCI annual report; drop or label as estimate.
- "Aditya Birla ... vaangirukkaanga" [4:36] (DO NOT SAY: say "agreed" until closing is filed). Post-cutoff.
- IPL vs total box office [0:20-0:34]. Why suspect: league revenue (media rights, sponsors) vs ticket sales only, so the comparison mixes kinds of money. Error type: cherry-picked comparison. Fix: compare with the film industry's total revenue (FICCI-EY report).

**F. Story bank**
- Real incidents:
  - The RCB sale for ₹16,660 cr after a first title [0:06, 4:32-4:44], 2% and 76-79%. Job: hook and reveal.
  - The media rights auction (implied by ₹9,678 cr) [1:03-1:08], 18%. Job: proof.
- Analogies:
  - A business that loses 17 years would shut down [0:00-0:04] -> why sport is different. Exact as a contrast.
  - "visibility thaan money-e" [5:10] -> brand value. Named idea.
- Worked examples:
  - CSK's ₹676 cr built from three sources (425 + 100 + 150) [2:41-3:20]. Adds up.
  - Team B within "3%" of CSK's profit despite no trophies [4:14-4:16].
- Twists and knots:
  - "Who is Team B?" opens [2:34], closes visually [4:44].
  - "Prize is only ₹20 cr, so where is the money?" opens [0:39], closes [4:58-5:10].
  - "Who pays the brands?" opens [5:30], closes "Neengalum naanume" [5:33].
- Emotion: cricket as childhood emotion [5:34-5:37]; "you and me" pay [5:33].

**G. Language bank**
- "Kandippaa andha business-a izhuthu moodiruvaanga" [0:04] (obvious answer before the twist)
- "Indian sports history-laye idhu thaan biggest deal" [0:13] (superlative)
- "ungalukku puriyum maadhiri simple-aaga solgiren" [0:16] (simplifier)
- "Ivar thothaalum sari, jeyichaalum sari" [1:23] (win-or-lose refrain, again at [2:59])
- "Aanaal avar verum 55%-a thaan own panraaru" [2:13] ("verum" shrink)
- "team A, CSK, team B naan last-aa solgiren" [2:34] (withheld identity)
- "Indha stadium ticketing-la irukka twist-e" [3:23] (twist marker)
- "Aanaal inga iruvarukkume oru periya thiruppam irukku" [4:20] (turn)
- "And indha team vera yaarume illa." [4:44] (reveal line)
- "Yenna inga visibility thaan money-e" [5:10] (named idea)
- "Neengalum naanume" [5:33] (you-pay payoff)
- CTA: "Indha IPL-il yaar jeippaargal endru comment-il sollungal." [5:54]

**H. What a copycat would miss**
- The video turns the viewer's own team loyalty into the final line: after 5 minutes of crores, the last answer to "who pays?" is "you and me". The withheld Team B keeps RCB and CSK fans watching to the same reveal.

**I. Loophole and fix**
- Weakest point: the title number (₹50,000 cr) has no source, and the hook's "17 years losing" is contradicted by the body.
- Rule: the title and hook numbers must be the best-sourced numbers in the script; if a number only exists as a derived guess, it cannot be in the title.

---

### 8. Who Really Runs India? From Councillor to PM (KS7AELgcSwA, 22 Apr 2026, 6:52, 105,913 views)

Wording from Gemini; times from raw Whisper (real).

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| 0:01-0:12 | A "hire" with lakhs of salary, 34 free flights, first-class train, VIP treatment, 50,000 units of power, ₹5 cr fund | none | law/statute | NONE | Salary, Allowances and Pension of Members of Parliament Act 1954 and rules; Lok Sabha "facilities to members" page (sansad.in); MPLADS guidelines, mplads.gov.in | 2 |
| 0:26-1:00 | Street vox pops: who to call for drains and power cuts | own interviews | field visit/vox pop | NAMED (own) | own footage | own |
| 1:33-1:56 | 2 kinds of voting; we cast 3 direct votes (local, state, central) | none | law/statute | NONE | Constitution of India; Election Commission of India, eci.gov.in | 2 |
| 1:58 | India has 28 states | none | govt statistic | NONE | knowindia.india.gov.in | 2 |
| 2:07 | Tamil Nadu has 25 corporations | none | govt statistic | NONE | TN Municipal Administration and Water Supply Department orders (tn.gov.in) | 3 |
| 2:12 | Chennai has 200 wards | none | govt statistic | NONE | Greater Chennai Corporation, chennaicorporation.gov.in | 2 |
| 2:22-2:26 | Councillor eligibility and salary (on screen only) | on-screen graphic | law/statute | NONE | TN Urban Local Bodies Act 1998 and rules | 3 |
| 2:37-2:53 | 200 councillors elect the Mayor (indirect); Mayor handles flyovers, drains, city budget | none | law/statute | NONE | TN Urban Local Bodies Act (as amended for indirect mayor polls) | 2 |
| 3:00-3:10 | Perambur: 1 ward = councillor; 5-7 wards = MLA | none | own calculation | NONE | GCC ward-to-assembly mapping | 3 |
| 3:24-3:40 | MLA eligibility, salary, perks (on screen); MLA "responsible" for police station, highway, govt hospital, ration shop | none | law/statute | NONE | TN legislators' salary Act; TN department structure | 3 |
| 3:52-4:08 | MP: basic ₹1,24,000; "constitution" allowance ₹87,000; office ₹70,000; ₹5 cr a year; 34 flights; 50,000 units; rent-free Delhi bungalow | none | law/statute | NONE | Ministry of Parliamentary Affairs notification of 24 Mar 2025 (salary ₹1.24 lakh from 1 Apr 2023) (K); sansad.in members' allowances; MPLADS | 2 |
| 4:17-4:21 | CM: elected by majority MLAs; monthly salary ₹2 lakh | none | law/statute | NONE | TN Ministers' Salaries and Allowances Act | 3 |
| 4:24-4:41 | CM controls state police, heavy industries, state budget; Z+ security; CM Relief Fund | none | none | NONE | TN government business rules; cmprf.tn.gov.in | 3 |
| 4:47-4:51 | Governor appointed by the President | none | law/statute | NONE | Constitution, Article 155 | 1 |
| 4:52 | Governor basic salary ₹3.5 lakh | none | law/statute | NONE | Governors (Emoluments, Allowances and Privileges) Act 1982, as amended 2018 | 2 |
| 5:09-5:15 | PM: full military control, nuclear access, "RBI modhakondu" India is in their control | none | none | NONE | Nuclear Command Authority (CCS press release, 4 Jan 2003, pib.gov.in); RBI Act 1934 | 3 |
| 5:19-5:22 | PM perks: free estate; ₹600 cr budget only to protect him | none | budget/scheme document | NONE | Union Budget, MHA demand: Special Protection Group allocation, indiabudget.gov.in | 3 |
| 5:37-5:47 | President: Supreme Commander; only they can cancel a death sentence; no law without their signature | none | law/statute | NONE | Constitution, Articles 53(2), 72, 111 | 2 |
| 5:51 | President's salary ₹5 lakh a month | none | law/statute | NONE | President's Emoluments and Pension Act 1951, as amended 2018 | 2 |
| 5:53 | Rashtrapati Bhavan on 320 acres | none | none | NONE | rashtrapatibhavan.gov.in (estate size) | 3 |
| 5:57 | Customised Mercedes car | none | news outlet | NONE | News reports | 3 |
| 6:03-6:17 | A city voter casts 1 local vote; a village voter casts 4 (ward member, panchayat president, union, district) | none | law/statute | NONE | TN Panchayats Act 1994; TN State Election Commission, tnsec.tn.gov.in | 2 |
| 6:27-6:33 | 2024: Dharmapuri 81% turnout, Chennai Central 53% | none | govt statistic | NONE | ECI 2024 Lok Sabha constituency-wise turnout, results.eci.gov.in | 2 |
| (from description) | "R&D: Prabhakaran, Bharath, Meena"; "the last 60 seconds will change how you see elections" | description | none | NONE | n/a | n/a |

**B. Unsourced load-bearing numbers**
- Hook: the perks list (34 flights, 50,000 units, ₹5 cr) [0:01-0:12]: correct-looking official numbers (K), but no source said.
- Payoff: Dharmapuri 81% vs Chennai Central 53% [6:27-6:33].
- Several salaries (councillor, Mayor, MLA, CM eligibility) are only on screen (E: "idhudhaan" points at graphics), so the transcript cannot show their sources.

**C. Research moves**
- Vox pops in Chennai (proof that viewers don't know whom to ask).
- Read salary Acts and notifications for MPs, the Governor and the President.
- Mapped the structure from the Constitution and state Acts (direct vs indirect).
- One local worked example (Chennai, Perambur) standing for the state.
- Read ECI turnout data for a city-vs-village contrast.
- Three people credited for R&D (from description), the most of any video.

**D. Research path reconstruction**
1. Peg: TN assembly election 2026 (the #tvk tag, upload 22 Apr 2026) (I).
2. Film vox pops: "who is responsible when..." (own).
3. Search "direct vs indirect election India" -> civics explainers / ECI.
4. Search "Tamil Nadu number of corporations", "Chennai wards" -> TN government / GCC.
5. Search "MP salary 2025 revised allowances" -> MoPA notification coverage (PIB, news) -> ₹1,24,000, ₹87,000, ₹70,000.
6. Search "MPLADS amount", "MP free flights electricity" -> mplads.gov.in, Lok Sabha facilities page.
7. Search "CM salary Tamil Nadu", "Governor salary", "President salary" -> news explainers -> ₹2 lakh, ₹3.5 lakh, ₹5 lakh.
8. Search "SPG budget PM security" -> Union Budget coverage -> ₹600 cr.
9. Search "village panchayat election how many votes" -> TNSEC -> 4 ballots.
10. Search "Dharmapuri turnout 2024", "Chennai Central turnout 2024" -> ECI -> 81%, 53%.
11. Build the ladder (eligibility, salary, perks, power) with on-screen cards; save the twist and "you decide" for the end.

**E. Suspect claims**
- (TOP) PM has "full military control", "nuclear bomb kaana access", and "RBI modhakondu, India ve ivangaloda control" [5:11-5:15] (earlier card noted). Why suspect: RBI is a statutory body under the RBI Act; the supreme command of the forces is the President's (Art 53(2)); the PM chairs the political council of the Nuclear Command Authority (K). Error type: stretched power claims. Check: RBI Act 1934 Section 7; CCS press release, 4 Jan 2003.
- (TOP) "600 kodi rooba verum avara protect panradhukkaana budget" [5:20-5:22]. Why suspect: SPG allocations have been in the ₹400-600 cr range in recent budgets (K, weak); no year given. Error type: undated budget number. Check: Union Budget Expenditure Profile, MHA demand, SPG line, for the year cited.
- (TOP) MP "office allowance 70,000" and "constitution allowance" [3:55-3:57]. Why suspect: the allowance is the constituency allowance; ₹70,000 may be an older rate of that allowance, while the office expense allowance is a separate line (K, weak). Error type: misnamed and possibly stale. Check: MoPA notification of 24 Mar 2025; sansad.in members' allowances page.
- "5 lendhu 7 ward oda head vandhu MLA" [3:05] (earlier card). Chennai's 200 wards spread over about 20 assembly seats (K), so about 10 wards a seat. Error type: wrong ratio.
- MLA "responsible" for the police station, state highway, government hospital, ration shop [3:32-3:40]. Why suspect: these are run by state departments under ministers, not by an MLA. Error type: wrong mechanism (influence said as responsibility). Check: TN government business rules.
- "Rashtrapati Bhavan 320 acres" [5:53]. Usually given as about 330 acres for the estate (K, weak). Check: rashtrapatibhavan.gov.in.
- "Tamil Nadu 25 corporations" [2:07]. Plausible after the 2024 upgrades (K, weak); the count changes. Check: TN MAWS department list.
- Dharmapuri 81% / Chennai Central 53% [6:27-6:33]. Likely right (K). Check: ECI 2024 statistical report.
- "Tamil YouTube history laye" first decode [~1:20]. Error type: unfalsifiable claim of being first.

**F. Story bank**
- Real incidents: the 2024 turnout gap (Dharmapuri vs Chennai Central) [6:27-6:33], 94-96%. Job: twist before the payoff.
- Analogies:
  - Hiring an employee with huge perks without knowing his job [0:01-0:22] = electing a representative. Exact and the best hook in the batch.
  - Tamil cine actors as examples for each post [~1:18] (said; the mapping is visual, not in the transcript).
- Worked examples:
  - Chennai: 200 wards -> 200 councillors -> 1 Mayor [2:10-2:53].
  - Perambur ward vs MLA area vs city [2:58-3:10].
- Twists and knots:
  - "Who should fix your street drain?" opens [0:26], answered rung by rung.
  - The Governor teased as "a head of state most don't know" [4:42-4:46], revealed [4:47].
  - Village voters have more votes, but city voters vote less [6:00-6:33].
  - Payoff: "more power than all of them is with you" [6:44-6:47].
- Emotion and humour:
  - "Kekkavey muttaalthanamaa irukku la?" [0:22] (absurdity).
  - "idhukudhaan ellaarum MP aaganumnu nenaikkiraanga pola" [4:10] (deadpan jab).
  - Vox pop shrug "Theriyadhu pa adhellam namakku." [~1:00].

**G. Language bank**
- "Ippo neenga oru person ah velaikku appoint panreenga" [0:01] (second-person hypothetical opener)
- "Kekkavey muttaalthanamaa irukku la?" [0:22] (absurdity check)
- "Idhadhaan varsha varsham election la pannittu irukkom." [~0:24] (the turn)
- "Paatheengala?" [1:02] (proof after vox pop)
- "Tamil YouTube history laye indha hierarchy ah" [~1:20] (claim of first)
- "Simple ah solren" [~1:31] (simplifier, used 3 times)
- "Mayor, PM, CM, President ivangalalaam yaaru select pannuvaa?" [1:46] (question re-hook)
- "Appo Mayor kum MLA kum enna vidhyaasam?" [2:53]
- "ivlo neram naan sonnadhellaam onnumey illa" [3:41] (escalation line)
- "idhukudhaan ellaarum MP aaganumnu nenaikkiraanga pola" [4:10] (jab)
- "aana real power adhu illa" [4:24] (turn)
- "innum poikkittey irukkum" [5:27] (list trail-off)
- "idhula oru periya twist irukku" [6:00] (twist marker)
- "Aana election appo enna nadakkudhu theriyuma?" [6:22]
- "ivanga yaarnu decide panradhu neenga dhaan" [6:47] (payoff, viewer's power)

**H. What a copycat would miss**
- The ladder has a fixed rhythm (eligibility, salary, perks, power) for each rung, with the numbers on screen and the voice kept short, so 8 offices fit in 7 minutes; and the job-offer hook makes the viewer the employer before any office is named.

**I. Loophole and fix**
- Weakest point: the PM rung overstates powers (RBI, military), and the money numbers (SPG ₹600 cr, MP allowances) are undated, while on-screen salary cards carry no source.
- Rule: every on-screen number card carries its source and date in small text; every power claim names the Article or Act that grants it.

---

### 9. Don't Buy Land Until You Know This One Thing (wcAjXgILKyU, 12 Jul 2025, 6:21, 20,980 views)

Times are Gemini SRT times ("~"), about 6% longer than the real video.

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0:00 | Owning a house is the one dream of 1/3 of Indians | none | none | NONE | No known survey (lead: Census 2011 house ownership tables; housing finance surveys) | 3 |
| ~0:05-0:26 | Renters: moved 5 houses, owners' demands, religious preference, rent plus power bill | street interviews | field visit/vox pop | NAMED (own) | own footage | own |
| ~0:41 | People buy fake DTCP-approved plots | none | regulator | NONE | DTCP Tamil Nadu approved layouts; TNRERA, rera.tn.gov.in | 3 |
| ~0:47-0:53 | Losses of ₹25 lakh and ₹10 lakh (TV debate clips) | "Neeya Naana show la" | documentary | NAMED | Vijay TV *Neeya Naana* episode (Hotstar / YouTube) | 3 |
| ~1:00 | McDonald's is the "world's most profitable brand" | none | none | NONE | Kantar BrandZ / Interbrand rankings | 3 |
| ~2:17 | "not in the burger business" ... "real estate business" (film clip) | none (clip unlabelled) | documentary | NONE | Film *The Founder* (2016); the real line is Harry J. Sonneborn's (K) | 3 |
| ~2:22 | McDonald's real estate portfolio worth $30B+ | none | company filing | NONE | McDonald's 10-K (property and equipment), corporate.mcdonalds.com/investors | 3 |
| ~2:27 | Ambani's land x 10 still would not equal it | none | none | NONE | none | 3 |
| ~2:32-2:41 | Ray Kroc said "we are not in hamburger business..." | names Ray Kroc | book | NAMED (wrong person) | Documented line: Harry Sonneborn, in John F. Love, *McDonald's: Behind the Arches* (1986); the Kroc version comes from an anecdote in Robert Kiyosaki's *Rich Dad Poor Dad* (K) | 3 |
| ~2:54-2:58 | 39,000+ outlets, 85% franchised | none | company filing | NONE | McDonald's 10-K (restaurant count, franchised share) | 3 |
| ~3:02 | McD owns the land of most stores | none | company filing | NONE | McDonald's 10-K (owned vs leased sites) | 3 |
| ~3:07-3:13 | 35-40% of revenue from rent and real estate, more than burger revenue | none | company filing | NONE | McDonald's 10-K revenue note (franchised revenues: rents, royalties, initial fees) | 3 |
| ~3:18-3:29 | Normal franchise failure 20-30%; McD 0.5-1% | none | none | NONE | No reliable source known | 3 |
| ~3:45-3:57 | McD studies road plans, population, infrastructure, income, logistics before choosing a site | none | none | NONE | McDonald's real estate department descriptions (books, company careers pages) | 3 |
| ~4:23-4:36 | Knight Frank and local trends: land near new McD outlets in Gujarat, Kolkata, Pune, Coimbatore rose 2-10x in 3-5 years | "according to Knight Frank ... data padi" | consultancy/broker report | NAMED | Knight Frank India research, knightfrank.co.in/research (no McD study known, K) | 3 |
| ~5:14 | Track McDonald's and Devyani press announcements | names companies | company filing | NAMED | Westlife Foodworld (McD West and South) investor updates, westlife.co.in; Devyani filings on BSE | 1 |
| ~6:26-6:33 | "Close to Chennai" plots sold 50 km away | none | personal experience | NONE | TNRERA complaints; consumer forum cases | 3 |
| (from description) | "McDonald's ₹25 lakh crore strategy"; "land near McDonald's grows 2x-10x in 5 years"; "Content Scripting, R&D: Prabhakaran K, Thilak, Mavoc" | description | none | NONE | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Hook: "1/3 of the people" [~0:00].
- Core proof: 0.5-1% failure rate [~3:29] (the guess-kill reveal) and "2 to 10x" [~4:36] (the investment payoff). The 2-10x has a named source that is very unlikely to exist in this form.
- Scale: "$30 billion" [~2:22] vs the description's "₹25 lakh crore" (about $300B): a 10x mismatch (earlier card).

**C. Research moves**
- Vox pops with renters, plus TV debate clips (Neeya Naana) for the pain.
- Borrowed a film clip (*The Founder*) as the proof line.
- Read or reused McDonald's company facts (outlets, franchise share, rent revenue).
- Named a consultancy (Knight Frank) for a land-price effect.
- Turned the lesson into a 4-step checklist with an on-screen list.

**D. Research path reconstruction**
1. Pain first: film renters, pull Neeya Naana loss clips (own, TV archive).
2. Search "McDonald's real estate business model" -> business blogs, YouTube explainers, *The Founder* clip -> "not in the burger business", $30B.
3. Search "McDonald's number of restaurants franchised percentage" -> an older article -> 39,000, 85% (outdated vs the 10-K).
4. Search "McDonald's revenue from rent" -> explainers or the 10-K -> 35-40%.
5. Search "McDonald's franchise failure rate" -> blogs -> 0.5-1% vs 20-30%.
6. Search "how McDonald's chooses locations" -> blogs -> site factors.
7. Search "land price increase near McDonald's India" -> no clear source; attributed to "Knight Frank and local trends" (I).
8. Search for Indian QSR expansion news (Westlife, Devyani) as the thing to track.
9. Write the 4 steps and the "don't trust a logo" disclaimer.

**E. Suspect claims**
- (TOP) "Knight Frank ... data padi", land 2-10x in 3-5 years after McDonald's arrives [~4:23-4:36]. Why suspect: I know of no Knight Frank study on McDonald's openings (K); a 2-10x range across Gujarat (a state) and three cities is not a single dataset; and it is correlation (McD picks growing areas) told as cause. Error type: named source likely misattributed; correlation as cause. Check: knightfrank.co.in research archive; ask Knight Frank India; compare with any academic "McDonald's effect" study.
- (TOP) Ray Kroc's "real estate" line [~2:32-2:41]. Why suspect: the documented line belongs to Harry J. Sonneborn, McDonald's first president, and the film *The Founder* gives it to Sonneborn speaking to Kroc; the popular Kroc version traces to an undated classroom anecdote in Robert Kiyosaki's *Rich Dad Poor Dad* (K). Error type: misattributed quote (a self-help anecdote used as a founder quote). Check: John F. Love, *McDonald's: Behind the Arches* (1986); Quote Investigator.
- (TOP) "39,000 plus outlets ... 85% franchise" [~2:54-2:58]. Why suspect: McDonald's reports about 95% of its restaurants are franchised and over 40,000 restaurants (K). Error type: outdated numbers. Check: McDonald's 10-K for FY2024.
- McD failure rate 0.5-1% vs 20-30% for normal franchises [~3:18-3:29] (earlier card). Error type: unsourced statistic. Check: any McDonald's franchisee survival data; US SBA franchise failure studies.
- "World's most profitable brand" [~1:00]. Error type: unsourced superlative. Check: Kantar BrandZ.
- "Ambani oda land ah 10 times panna kooda" [~2:27]. Error type: unfalsifiable comparison.
- "$30 billion" real estate [~2:22]. Why suspect: a book value at cost, not market value (K); the description says ₹25 lakh crore. Error type: mixed definitions and internal mismatch. Check: McDonald's 10-K property note.

**F. Story bank**
- Real incidents:
  - Neeya Naana land-loss confessions [~0:47-0:53], 12-13%. Job: emotion and proof of pain.
  - McDonald's founding-era real estate model (Sonneborn / Kroc) [~2:17-2:41], 34-40%. Job: the reveal.
- Analogies:
  - Exam: copy the first-rank student, not the 75-mark boy [~1:23-1:52] -> buy land next to a proven site picker. Exact and the frame of the whole video; it returns at the end [~5:38].
  - Sherlock Holmes [~3:51] -> McDonald's site research.
  - "Where do you see yourself in 5 years" interview question [~4:13] -> future value thinking.
  - Sivaji: when Rajini walks, the town develops behind him [~4:40-4:52] -> development follows McD. Fun but restates the correlation-as-cause problem.
- Worked examples: none with numbers; a 4-step checklist [~5:09-5:35].
- Twists and knots:
  - "Which brand uses this dark strategy?" opens [~0:56], closes [~1:57] ("namma McDonald's thaan").
  - Failure-rate guess "Oru 15 illa oru 10?" [~3:26], killed [~3:29].
  - "Disclaimer before you choose" opens [~5:43], subscribe parked inside, closes [~5:54].
- Emotion: renter's pain; "adhu pala peroda kanavu" (land is many people's dream) [~6:41].

**G. Language bank**
- "Sontha veedu." [~0:05] (one-word emotion, repeated)
- "Neeya Naana show la poi polambittu iruppanga" [~0:47] (TV callback jab)
- "oru dark strategy ah naan unkitta share panna poren" [~0:56] (secret tease)
- "trust me" [~1:04]
- "First oru kutti story lendhu start pannalaam." [~1:19] (story entry)
- "Right side aa illa left side aa?" [~1:36] (choice question)
- "avanga real business ey food illa, it's real estate" [~2:13] (flip)
- "sumaara guess pannunga paapom" [~3:23] (guess game)
- "Adhaan illa, verum 0.5 to 1% thaan." [~3:29] (guess kill)
- "Sherlock Holmes maadhiri" [~3:51]
- "magic laam illa, pure research and plan thaan" [~4:55]
- "appodhan indha maadhiriyaana business contents unga table ku varum" [~5:48] (house subscribe line)
- "thayavu seidhu maattikaadheenga" [~6:33] (protective plea)
- "adhu pala peroda kanavu" [~6:41] (emotional close)

**H. What a copycat would miss**
- The exam-copying frame turns a US company fact into a personal shortcut ("copy the topper"), and the closing disclaimer ("don't trust a logo alone") protects the viewer, so the video reads as advice, not a stock pitch.

**I. Loophole and fix**
- Weakest point: the two numbers that make the advice actionable (0.5-1% failure, 2-10x land gain) are either unsourced or pinned on a source that does not appear to hold them.
- Rule: if a claim is attributed to a named firm, the script must link the exact report and page; if no report exists, it becomes "local brokers say" with a warning, or it is cut. Never present location correlation as cause.

---

### 10. This Chocolate Was BANNED in the US but Loved in India! (13BPK6LvtBs, 4 Jul 2025, 5:41, 14,826 views)

Times are Gemini SRT times ("~"), close to real.

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0:00 | We bought it for ₹30 as kids | none | personal experience | NONE | Old pack MRP | own |
| ~0:00 | US banned it as unsafe for children | none | regulator | NONE | US FDA import alert on confectionery with embedded non-nutritive objects; fda.gov | 3 |
| ~0:04 | India revenue over ₹150 cr in 2024 | none | none | NONE | Ferrero India Pvt Ltd financials on MCA (product split not disclosed) | 3 |
| ~0:15 | Surpassed Cadbury; 37% of India's children's confectionery market | none | none | NONE | Euromonitor / Nielsen (paid data); no public source known | 3 |
| ~0:24 | Owner is "Ferrero Rocher" | none | none | NONE | ferrero.com (the company is Ferrero; Ferrero Rocher is a product) | 3 |
| ~0:36-0:42 | Rivals sit in the fridge; Kinder Joy sits outside at kids' reach | none | personal experience | NONE | Shop observation | own |
| ~0:48 | "Kinder" means kids in German | none | none | NONE | Dictionary | 3 |
| ~1:11-1:49 | 1974, Italy, Easter eggs; Michele Ferrero builds Kinder Surprise | none | company filing | NONE | Ferrero corporate history, ferrero.com; kinder.com brand history | 3 |
| ~2:21-2:25 | Big hit in Italy, Germany, UK, France | none | none | NONE | Ferrero history | 3 |
| ~2:36-2:42 | US 1938 Food, Drug and Cosmetic Act bans non-nutritive objects in food | "Food, Drug, and Cosmetic Act padi" | law/statute | NAMED | 21 U.S.C. 342(d)(1); FDA import alert text | 1 |
| ~3:00-3:06 | Memes: "guns legal, Kinder Surprise illegal" | "memes, trolls, videos" | social media post | VAGUE | Social posts | 3 |
| ~3:13 | 2011: about 60,000 eggs seized | none | news outlet | NONE | US Customs and Border Protection statement (2011-12), cbp.gov; news coverage | 2 |
| ~3:20 | Two people detained at the border, $2,500 fine | none | news outlet | NONE | 2012 news (Seattle case; possible fine per egg) (K) | 2 |
| ~3:45 | Kinder Joy launched in 2011 | none | none | NONE | Ferrero: Kinder Joy launched 2001 (known) | 3 |
| ~3:59 | US made it legal only in 2017 | none | none | NONE | Ferrero's US launch announcement (2017), on shelves 2018 (K) | 3 |
| ~4:18-4:31 | Gems panda toy, Cheetos discs, Sunfeast Chandramukhi stickers | none | personal experience | NONE | Old ads and packs | own |
| ~4:54-5:09 | FOMO: collect till you get every character | none | none | NONE | Concept | 3 |
| ~5:25-5:37 | Boys and girls versions; Deepavali and Raksha Bandhan editions | none | news outlet | NONE | Ferrero India campaign coverage (afaqs, exchange4media) | 3 |
| (from description) | "Fact Checker: Mavoc"; "Kinder Joy Credits - Thilagaraj Stores" (props); "US FDA laws in 1938"; "Ferrero captured 37% of India's kids' candy market" | description | none | NAMED | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Hook: ₹150 cr India revenue [~0:04], 37% share [~0:15], "30 times" [~0:10]. None sourced.
- Proof: 60,000 eggs seized [~3:13], $2,500 fine [~3:20].
- The dates 2011 and 2017 carry the "redesign beat the law" payoff.

**C. Research moves**
- Company history read from the brand's own story (1974, Michele Ferrero).
- Read the law (the 1938 Act) to explain the ban.
- News archive for the smuggling and seizure story.
- Personal memory of Indian collectible promotions as comparison.
- Physical props bought from a local store (from description: "Thilagaraj Stores").
- A named fact checker in the credits (from description).

**D. Research path reconstruction**
1. Hook idea: "banned in the US" (a common internet fact) (I).
2. Search "Kinder Joy India revenue market share" -> marketing blogs / LinkedIn posts -> ₹150 cr, 37% (I: no primary source).
3. Search "Kinder Surprise history" -> Ferrero site / Wikipedia -> 1974, Easter, Michele Ferrero.
4. Search "why Kinder Surprise banned in US" -> FDA explainers -> 1938 FD&C Act.
5. Search "Kinder eggs seized border" -> 2011-12 news -> 60,000; $2,500.
6. Search "Kinder Joy launch year", "Kinder Joy US launch" -> got 2011 (wrong) and 2017.
7. Recall Indian collectibles (Gems, Cheetos discs, Sunfeast stickers).
8. Explain FOMO with Harry Potter toys.
9. Buy props; film the eggs.

**E. Suspect claims**
- (TOP) "Kinder Joy nu 2011 la launch panraanga" [~3:45] (known; 2001).
- (TOP) "2017 la thaan US la idha legal ey aakuraanga" [~3:59]. Why suspect: the US did not change the law; Kinder Surprise is still not allowed, and Kinder Joy entered the US because its design already complied (announced 2017, on sale 2018, K). Error type: wrong mechanism and date framing. Check: Ferrero North America press release (2017); FDA import alert still listing Kinder Surprise.
- (TOP) ₹150 cr revenue and 37% market share [~0:04-0:15]. Why suspect: no public source; Ferrero does not split Indian revenue by product (K). Error type: unsourced statistic in the hook. Check: Ferrero India Pvt Ltd annual financials (MCA); Euromonitor (paid).
- Owner "Ferrero Rocher" [~0:24] (earlier card). Error type: entity error.
- "Two people detained, $2,500 fine" [~3:20]. Why suspect: the well-known 2012 case involved a possible fine of $2,500 per egg (K), not a single fine. Error type: stretched detail. Check: 2012 news (KING 5 / Seattle Times) and CBP statement.
- "Cadbury ah surpass panni" [~0:15]. Error type: unsourced ranking.

**F. Story bank**
- Real incidents:
  - The 1974 Easter-egg idea in Italy [~1:11-1:49], 21-32%. Job: origin story.
  - US ban and the "guns legal, eggs illegal" memes [~2:36-3:06], 46-55%. Job: humour and conflict.
  - Smuggling: 60,000 eggs seized in 2011, two people detained [~3:13-3:20], 57-59%. Job: proof the ban was real.
- Analogies:
  - Smuggling eggs "like drugs" [~3:13] -> how absurd the ban felt. Exact as humour.
  - Collecting toys "like buying a lottery ticket" [~5:09] -> variable reward. Exact.
- Worked examples:
  - "One egg = chocolate plus a toy", so parents save on toys [~1:58-2:11]. Teaches a parent's pain point.
  - Hermione first, keep buying until Harry Potter [~4:58-5:14]. Teaches FOMO.
- Twists and knots:
  - "How did they make us pay 30x?" opens [~0:10], answered through the psychology section.
  - "Banned, then legal?" opens [~0:00], closes [~3:59].
- Emotion: childhood "core memory" [~4:06]; nostalgia for Gems, Cheetos and Chandramukhi stickers [~4:18-4:31].

**G. Language bank**
- "pirichu paapom" [~0:22] (promise)
- "vera yaarum illa namma Ferrero Rocher thaan" [~0:24] ("vera yaarum illa" reveal; note the entity error)
- "Oru business success aagaradhukku ennallam theva ninaikkireenga?" [~0:54] (question stack opener)
- "namma 1974 ku time travel pannanum" [~1:11] (time jump)
- "idhu verum chocolate mattum illa, it's a behavioural design" [~2:17] (named idea)
- "Aana ingadhaan ivangalukku real problem ey start aagudhu." [~2:32] (turn)
- "Literally drugs ah smuggle panra maadhiri" [~3:13] (humour)
- "Ingadhaan Ferrero avangaloda brilliant aana idea va implement panraaru" [~3:26] (solution turn)
- "core memory aavey aayiduchi" [~4:06]
- "Nalla notice panni paatheenganna" [~4:44] (observation prompt)
- "Idhukku reason thaan FOMO" [~4:54] (naming formula)
- CTA: "comment la sollunga" [~4:34]; "namma almost 1 lakh people ah reach panna porom" [~4:39] (milestone ask)

**H. What a copycat would miss**
- The ban is the hook, but the money lesson is the parent's pain point (toys are expensive, an egg is cheap) plus the collector's itch; the video sells "behavioural design", not the ban.

**I. Loophole and fix**
- Weakest point: a credited fact checker did not catch a wrong launch year, a wrong owner name, or the "US made it legal" framing, and the hook numbers are unsourced.
- Rule: a fact-check pass must cover every date, every company name and every hook number against the company's own site or filings, and keep a log (claim, source, date).

---

### 11. They're STEALING Your Food! Shrinkflation (EsR0MeKh0mU, 27 Jun 2025, 4:28, 10,438 views)

Times are Gemini SRT times ("~"), about 5% longer than the real video. Two voices (description: Swetha, Riyas, Masvood).

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0:00 | Boomer still costs ₹1 after 20 years | none | personal experience | NONE | Pack MRP (old vs new) | own |
| ~0:22 | 4-7% inflation every year | none | govt statistic | NONE | MoSPI CPI, mospi.gov.in | 3 |
| ~0:31-0:36 | A litre of milk: ₹36 ten years ago, ₹58 now | none | personal experience | NONE | Aavin / Amul price revision notices; Department of Consumer Affairs price monitoring, fcainfoweb.nic.in | 3 |
| ~0:52-0:58 | HUL cut Dove soap from 100 g to 90 g at the same price | none | none | NONE | Pack images; news (lead) | 3 |
| ~1:14-1:29 | Toblerone changed its shape to cut cost; it backfired | none | news outlet | NONE | Mondelez statement, Nov 2016 (BBC coverage) | 2 |
| ~1:39-1:45 | American Airlines in the 80s removed one olive from salads and saved about $40,000 a year | none | news outlet | NONE | Robert Crandall anecdote (1987), widely reported (K) | 2 |
| ~1:50 | Boomer weighed 6-7 g twenty years ago, 3.4 g now | none | none | NONE | Old and new pack labels | 3 |
| ~1:57-2:11 | ₹5 Dairy Milk is smaller; golden wrapper gone; it melts less now | props | personal experience | NONE | Old vs new packs | own |
| ~2:34-2:54 | Less cocoa butter, vegetable oil and stabilizers added for heat and shelf life | none | none | NONE | Cadbury Dairy Milk India ingredient label; FSSAI chocolate standard (Food Product Standards, cocoa products) | 3 |
| ~2:59 | Our test: bought in the morning, still not melted at night | own test | field visit/vox pop | NAMED (own) | own | own |
| ~3:22-3:28 | Listed ingredients = legal; adulteration is not | none | law/statute | NONE | FSS Act 2006; FSS (Labelling and Display) Regulations 2020, fssai.gov.in | 3 |
| ~3:28-3:56 | Adulteration: sugar syrup in "pure" honey, water in milk | none | regulator | NONE | FSSAI DART book (detect adulteration at home); CSE honey investigation (Dec 2020) | 3 |
| ~4:00-4:10 | OTT apps cut the device limit per account | none | news outlet | NONE | Netflix sharing rules (2023); Prime Video India device rules (2025) (lead) | 3 |
| (from description) | "Fact Checker: Mavoc"; "real Indian examples like Dairy Milk and Boomer gum"; "even OTT platforms" | description | none | NONE | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Hook: Boomer ₹1 for 20 years [~0:00] and its weight 6-7 g to 3.4 g [~1:50].
- Proof: milk ₹36 to ₹58 [~0:31-0:36]; Dove 100 g to 90 g [~0:58].
- The foreign anecdotes (Toblerone, $40,000 olive) are the only well-known, checkable items.

**C. Research moves**
- Product props and an at-home test (melt test).
- Pack comparison from memory (old vs new sizes).
- Reused famous global anecdotes (Toblerone, American Airlines).
- Defined three named ideas (shrinkflation, skimpflation, adulteration) and drew the legal line between them.
- Skit format: the second voice asks and objects.

**D. Research path reconstruction**
1. Hook object: Boomer at ₹1 (own memory) (I).
2. Search "shrinkflation examples" -> global lists (Toblerone, AA olive) on explainer sites.
3. Search "shrinkflation India HUL" -> news or social posts -> Dove 100 g to 90 g (lead).
4. Search "Boomer chewing gum weight" -> pack labels -> 3.4 g.
5. Search "skimpflation meaning" -> explainers; "Dairy Milk recipe change vegetable fat" -> social posts (I).
6. Buy packs; run the melt test (own).
7. Search "adulteration examples FSSAI" -> FSSAI materials -> honey, milk.
8. Search "OTT device limit" -> news -> Netflix / Prime.
9. Close with a comment ask on products viewers noticed.

**E. Suspect claims**
- (TOP) Dairy Milk "cocoa butter oda sethu vegetable oil layum mix panraanga" to stop melting and extend shelf life, called skimpflation [~2:34-3:12]. Why suspect: a brand-specific allegation with no label or regulator source; Indian rules allow a small share of vegetable fat in chocolate (K), and a heat-tolerant recipe may be for climate, not cost. Error type: allegation as fact; motive inferred. Check: the current Dairy Milk India label; FSSAI chocolate standard; Mondelez India statements.
- (TOP) Boomer 6-7 g to 3.4 g [~1:50]. No source. Error type: unsourced number in the hook payoff. Check: pack photos with dates (old ads, archive images).
- (TOP) Milk ₹36 to ₹58 "10 years" [~0:31-0:36]. Why suspect: no brand or city; Aavin and Amul prices differ widely. Error type: mixed definitions (which milk?). Check: Aavin price notices; DoCA retail price data for Chennai.
- Dove 100 g to 90 g [~0:58]. No date or source (earlier card). Check: HUL pack history.
- "4 to 7 percentage" inflation every year [~0:22]. Error type: range not tied to an index. Check: MoSPI CPI annual averages.
- Toblerone "production cost vandhuttu rombavey kammi aachu" [~1:18]. The change cut weight per bar at the same price; the cost saving is inferred (K). Error type: stretched detail.

**F. Story bank**
- Real incidents:
  - American Airlines olive cut (1987) [~1:39-1:45], 35-37%. Job: proof that tiny cuts pay.
  - Toblerone's gaps (2016) and the backlash [~1:14-1:29], 26-31%. Job: shows customers do notice.
- Analogies: "hidden inflation" [~1:34] as the named idea.
- Worked examples: the ₹5 Dairy Milk now vs 10 years ago (props) [~1:57-2:05].
- Twists and knots:
  - "Why is Boomer still ₹1?" opens [~0:00], killed at once ("adhaan illa") [~0:03], explained [~1:50].
  - "Is this adulteration?" opens [~3:18], answered [~3:22].
  - "Only products, or services too?" opens [~3:56], closes [~4:10].
- Emotion and humour: sarcasm "Chae ivangalaam evlo nallavanga la" [~0:03]; the melt test banter [~2:59].

**G. Language bank**
- "Chae ivangalaam evlo nallavanga la" [~0:03] (sarcastic guess)
- "apdinu nenachingana adhaan illa" [~0:03] (guess kill)
- "idhuku perudhaan shrinkflation" [~0:16] (naming formula)
- "Intha chocolate nyaabagam irukka?" [~1:14] (prop prompt)
- "hidden inflation nu mey solraanga" [~1:34]
- "enakku rombavey shocking ah irundhadhu paatheenganna" [~1:57] (confession)
- "Aana edho onnu miss aagudhu." [~2:30] (second voice)
- "Appo idhellaam kalappadam illayaa?" [~3:18] (objection)
- "Actually kalappadam laam illa." [~3:22] (correction)
- CTA: "Marakkama subscribe pannidunga." [~4:30]; "comment pannunga, ellaarume therinjikkalaam" [~4:35]

**H. What a copycat would miss**
- The second voice does the viewer's job: it notices, objects ("is this adulteration?") and gets corrected, so three jargon words are learned through a conversation, with props the viewer owns.

**I. Loophole and fix**
- Weakest point: the Indian examples (Boomer weight, Dove, milk, Dairy Milk recipe) are memory and allegation; only the foreign anecdotes are checkable.
- Rule: every "they cut it" claim needs a dated before-and-after (pack photo with date, label text, company statement); without it, show it as a question, not a fact.

---

### 12. This One Family Controls Pepsi, KFC, Pizza Hut & More! (Va2KQnDwaHc, 25 Jan 2025, 5:28, 197,539 views)

Times are Gemini SRT times ("~"), about 8% longer than the real video.

**A. Source ledger**
| at | claim (short) | source as said on air | source type | attribution | real home | tier |
|---|---|---|---|---|---|---|
| ~0:00-0:14 | One family manages Pepsi, 7UP, Mountain Dew, Mirinda, Tropicana, Aquafina, Sting, KFC, Pizza Hut, Lipton | none | company filing | NONE | Varun Beverages and Devyani International annual reports | 2 |
| ~0:17 | Kollywood's yearly revenue is ₹3,500-4,000 cr | none | none | NONE | FICCI-EY media and entertainment report; Ormax box office report | 3 |
| ~0:26 | The family's business is valued 16x that | none | own calculation | NONE | n/a | own |
| ~0:31 | 1 in 4 carbonated drinks you drink is theirs | none | none | NONE | VBL investor presentation (market share), Nielsen | 3 |
| ~0:59-1:13 | PepsiCo franchises to local bottlers because each country's rules are complex | none | none | NONE | PepsiCo 10-K (franchise bottler model) | 3 |
| ~1:26-1:37 | VBL does 90% of Pepsi bottling and distribution in India | none | company filing | NONE | VBL annual report / investor presentation (share of PepsiCo beverage volume in India), varunbeverages.com | 2 |
| ~1:37 | 39 bottling plants and 100+ warehouses | none | company filing | NONE | VBL annual report | 2 |
| ~1:43 | 1 million+ retail outlets in India | none | company filing | NONE | VBL annual report | 2 |
| ~1:48 | Also sells in Sri Lanka, Nepal | none | company filing | NONE | VBL annual report | 2 |
| ~2:04 | Sting at ₹20 became a hit vs Red Bull, Monster | none | news outlet | NONE | VBL earnings call transcripts | 2 |
| ~2:39-2:44 | Devyani manages 58% of KFC and 62% of Pizza Hut outlets in India | none | company filing | NONE | Devyani DRHP (2021) and investor presentations, dil-rjcorp.com | 2 |
| ~2:46-2:51 | Yum! Brands owns KFC and Pizza Hut | none | company filing | NONE | Yum! Brands 10-K | 2 |
| ~2:56 | Also runs Costa Coffee, Vaango | none | company filing | NONE | Devyani annual report | 2 |
| ~3:02-3:13 | Started 1991; top-5 QSR operator; 1,900 restaurants; Nigeria, Nepal, Middle East | none | company filing | NONE | Devyani annual report | 2 |
| ~3:24-3:30 | Rival Jubilant FoodWorks owns Domino's, Burger King, McDonald's | none | none | NONE | Jubilant FoodWorks annual report (known: wrong) | 3 |
| ~3:35-3:46 | Listed 2021 at ₹90; "116%" oversubscribed; now ₹180 | none | market data | NONE | NSE IPO subscription data; NSE price, nseindia.com | 2 |
| ~3:51 | In 2023 acquired 274 KFC outlets in Thailand | none | company filing | NONE | Devyani BSE disclosure on the Thailand acquisition | 2 |
| ~4:11-4:23 | Ravi Kant Jaipuria, founder of RJ Corp; VBL and Devyani sit under it | none | company filing | NONE | rjcorp.in | 2 |
| ~4:28-4:47 | Since the 1940s in bottling; bottled Gold Spot, Thums Up, Limca for some states | none | none | NONE | Profiles (Forbes, ET), lead | 3 |
| ~4:37 | Gold Spot appears in the film *Lucky Baskhar* | names the film | documentary | NAMED | the film (2024) | 3 |
| ~4:47-5:13 | FDI was complex, so PepsiCo tied up with VBL to enter India | none | none | NONE | PepsiCo India history (1988-1990 entry) | 3 |
| ~5:16-5:22 | A European dairy partner; Creambell ice cream for India | none | none | NONE | RJ Corp / Devyani Food Industries site | 3 |
| ~5:25-5:30 | Also hospitals, real estate, education | none | company filing | NONE | rjcorp.in | 2 |
| ~5:34-5:40 | "Overall worth" $16.7B = ₹1.38 lakh cr | none | magazine/long-form | NONE | Forbes real-time billionaires (Ravi Jaipuria's personal net worth), forbes.com (lead) | 2 |
| (from description) | "financial estimates provided are sourced from the website"; "58.8% of KFC outlets and 62% of Pizza Hut"; "Ravi Jaipuria"; "not a PROMOTION" | description | none | VAGUE | n/a | 3 |

**B. Unsourced load-bearing numbers**
- Hook: Kollywood ₹3,500-4,000 cr [~0:17] and "16 madangu" [~0:26] (known: 34x).
- Payoff: $16.7B / ₹1.38 lakh cr [~5:34-5:40]: what is being measured is never said (see E).
- Middle: 58% / 62% [~2:39] (description says 58.8%: a rounding drift).

**C. Research moves**
- Read company material (VBL and Devyani reports or websites); the description says one "website" was the source.
- IPO and share price look-up (₹90, ₹180).
- Family history from profiles.
- Benchmarked against Kollywood revenue (hook).
- Built the whole video on a film's family tree (Leo).

**D. Research path reconstruction**
1. Hook idea: "who really runs Pepsi and KFC in India?" (I).
2. Search "Varun Beverages PepsiCo India share bottling" -> VBL website / investor deck -> 90%, 39 plants, 100 warehouses.
3. Search "Devyani International KFC Pizza Hut share of outlets" -> Devyani DRHP or website -> 58.8%, 62%, 1,900, 1991.
4. Search "Devyani IPO price subscription" -> news -> ₹90, 116 (times, said as %).
5. Search "Devyani Thailand KFC acquisition" -> news -> 274 outlets.
6. Search "Ravi Jaipuria family history bottling" -> profiles -> 1940s, Gold Spot, Thums Up, Limca.
7. Search "Ravi Jaipuria net worth" -> Forbes -> $16.7B -> convert to rupees.
8. Search "Kollywood annual revenue" -> news -> ₹3,500-4,000 cr; compute "16x" (wrong).
9. Fill the rival from memory (Jubilant), without a check (I).
10. Map the companies to *Leo* characters.

**E. Suspect claims**
- (TOP) "Ivangaloda overall worth ... 16.7 billion USD" [~5:34]. Why suspect: $16.7B matches a personal net worth figure (Forbes-style, K) rather than RJ Corp's business value or revenue; the description calls it a "₹1.38 lakh crore business empire". Error type: mixed definitions (net worth vs company value). Check: Forbes real-time profile for Ravi Jaipuria on the date; VBL and Devyani market caps.
- (TOP) Jubilant owns "Domino's, Burger King, Mc-D" [~3:30] (known).
- (TOP) "16 madangu" [~0:26] and "116%" [~3:41] (known).
- "Naalu la oru product" (1 in 4 carbonated drinks) [~0:31]. Why suspect: no source; PepsiCo's share of Indian carbonated drinks is debated. Error type: unsourced share. Check: VBL investor presentation; Nielsen.
- "1 million retail outlets" [~1:43]. Why suspect: VBL reports a much larger outlet reach in recent years (K, weak). Error type: possibly outdated. Check: VBL annual report.
- "Ravi Kant Jaipuria" vs the description's "Ravi Jaipuria" (earlier card). Check: rjcorp.in.
- "1940s" bottling roots and Gold Spot / Thums Up / Limca bottling [~4:28-4:47]. Plausible family history but no source (K, weak). Check: RJ Corp history page; Forbes profile.
- "2023 la Thailand la iruka 274 KFC outlets" [~3:51]. Check the year and store count: Devyani BSE disclosure.
- PepsiCo used VBL "to tackle" FDI rules [~4:52-5:08]. Why suspect: PepsiCo entered India around 1988-1990 through its own joint venture; VBL became a franchisee in the 1990s (K). Error type: simplified history. Check: PepsiCo India history; VBL DRHP history section.

**F. Story bank**
- Real incidents: the family's Gold Spot bottling past, tied to *Lucky Baskhar* [~4:37-4:42], 78%. Job: nostalgia proof.
- Analogies:
  - *Leo* family: Varun Beverages = Leo, Devyani = his sister Elisa, Ravi Jaipuria = the father Antony Das; PepsiCo and Yum! = the bosses behind each [~0:40, 1:21, 2:16, 4:02]. Near exact: Varun and Devyani are the Jaipuria children's names (K), so the map is real, not forced.
  - "QSR na ... namma saapdra fast food kadai thaan" [~2:34] -> jargon made plain.
- Worked examples: the brand list itself (10 brands one family runs) [~0:00-0:14].
- Twists and knots:
  - "Who is this family?" opens [~0:00], closes [~4:11] (about 71% in, after scaling SRT time to the real length).
  - "How did they get these brands?" opens [~4:23], closes [~5:13].
  - Fake lesson: "eat more fast food? No" [~5:48-5:52], then the real lesson (diversify).
- Emotion and humour: a fan's wink at the Vijay film; the fake-lesson joke.

**G. Language bank**
- "Intha oru family thaan" [~0:00] (hidden-owner opener)
- "Leo movie reference ah vechu solren" [~0:40] (cinema frame promise)
- "appothaan ... unga table ku varum" [~0:44] (house subscribe line)
- "PepsiCo pathi oru thani video ve podalam" [~0:54] (series ask)
- "Ippo namma movie kulla polam." [~1:18] (frame entry)
- "Seri padathula annannuku oru sister irupangala" [~2:11] (frame turn)
- "vera onnum illa namma saapdra fast food kadai thaan" [~2:34] (jargon to plain)
- "Seri ellam okay, adhu epdi" [~3:57] (pivot question)
- "Actually adhooku answer namma Antony Das thaan." [~4:02] (reveal through the frame)
- "Actually adhuku namma 1940s ku ponum." [~4:28] (time jump)
- "No, adha solla varala." [~5:52] (fake-lesson kill)

**H. What a copycat would miss**
- The film frame is not decoration: the *Leo* family tree is the company structure (parent, son's company, daughter's company, foreign bosses), so the viewer remembers the corporate map by remembering the film.

**I. Loophole and fix**
- Weakest point: a single unnamed "website" fed the numbers, the rival was filled from memory, and the closing number mixes a person's net worth with a group's value.
- Rule: for any "who owns what" video, every ownership and share number comes from the company's own annual report or exchange filing; every "x times" and "%" is recomputed; and "worth" must say whose worth (person, group, listed company) and on what date.

---

## Batch summary (12 long-form videos)

### 0. The 10 most important findings
1. **NukeIt almost never says where a number comes from.** Of 231 sourced claims in the ledgers, 25 (11%) are NAMED, 17 (7%) VAGUE and 189 (82%) carry no attribution at all (E, counted from the ledgers above). Trust is built with hedge words ("kittathatta", "padi", "solgiraargal") and on-screen cards, not citations.
2. **The free Tier 1 homes exist for most claims, but NukeIt mostly used Tier 2 and Tier 3.** Tier as used: T1 26, T2 71, T3 115, own maths 19 (E). The real homes are public and free: RBI (rates panel, WSS, forex report), BCCI media rights release, CSK and RCB filings, VBL and Devyani reports, McDonald's and Take-Two filings, ECI turnout, MP salary notification, NTA and NMC, Commerce Ministry trade data.
3. **Best sourced is not best viewed.** RTE (dll7jEI4cBA) has 12 of 14 claims at Tier 1 (a named AER paper, the Act, the portal) and is the lowest-viewed video (4,024). IPL (twjVzCNhnME) names no source at all and is the top video (324,218) (E). Sourcing protects the channel; the topic and story bring the views.
4. **The worst errors sit in the title, hook and payoff numbers**, the places viewers remember: IPL's title "₹50,000 crore" has no source anywhere; GTA's ₹10,000 cr hook drifts three ways; Pepsi's "16 madangu" is really about 34x; Kinder's ₹150 cr and 37% are unsourced; Gold's payoff mechanism ("currency swap") is wrong (E and K).
5. **68 suspect-claim entries beyond the earlier notes (95 in all)**, the most load-bearing new ones: McDonald's "real estate" line is Harry Sonneborn's, not Ray Kroc's (K); McDonald's is about 95% franchised, not 85% (K); "Knight Frank data" for 2-10x land gains near McDonald's is very likely misattributed; Japan is not the world's biggest coffee market (K); RBI does not buy gold through "currency swap deals" (K); Hormuz "34% of world crude" mixes seaborne share with total; Dream11 as a 2026 IPL partner is likely outdated after the Aug 2025 gaming law (K); "100% profit margin" on digital games ignores platform fees; "RBI certified apps" names the wrong regulator; NEET capitation "₹2-5 lakh" looks far too low; "US legalised Kinder in 2017" is wrong framing; Ravi Jaipuria's "$16.7B worth" mixes personal net worth with a group's value.
6. **Error patterns repeat:** unsourced hook or payoff statistic (8 videos), internal number drift (6), wrong entity or misattribution (6), wrong mechanism (5), stale numbers (5), mixed definitions (5), correlation as cause or a study stretched past its findings (4), leaky worked model (4).
7. **The research path is the same almost every time:** a dated peg (speech, deal, release, protest) -> one anchor document or deal -> news and trade colour -> own arithmetic that follows one rupee, ticket or seat -> a Tamil benchmark -> a payoff about the viewer. Own arithmetic appears in 8 of 12 videos: it is both their best teaching tool and their main error source.
8. **Ground truth is the strongest trust device they have:** a Bangalore field trip (Jana Nayagan), Chennai vox pops (Who Runs India, Land), props and a melt test (Shrinkflation, Kinder), a cinema-channel guest (First Selfie in Jana Nayagan), doctors the team asked (NEET) and an investing-channel collab (Breaking Money in GTA). 7 of 12 videos use at least one.
9. **Credits show a small team, and a credited fact checker did not catch errors:** 2025 descriptions credit "Fact Checker: Mavoc" (Kinder, Shrinkflation), yet Kinder shipped 2011 for 2001 and "Ferrero Rocher" as the owner; 2026 videos mostly credit R&D to Prabhakaran alone or with one partner; disclaimers grew from 1 line (Pepsi, 2025) to 6 paragraphs (IPL, 2026) instead of on-screen sources (E, descriptions).
10. **The story engine is a cast plus a ledger:** the hits map a system onto people the viewer already knows (Leo's family = the Jaipuria companies; an employer hiring an MP; Team A vs a withheld Team B; RBI as umpire), and the language is a small, fixed set of turn words ("Aana inga thaan", "Idhula twist ennanna", "Simple-aa sollanumnaa", "Sari, ippo", "verum ... thaan", "vera yaarum illa", "Paatheengala?", "Ippa yosichu paarunga").

### 1. Source-type table (231 claims; description-only rows excluded)

| Source type | Count | Share | Videos (ids) | Note |
|---|---|---|---|---|
| none (asserted, no identifiable source) | 57 | 25% | all 12 | Heaviest in GTA (10), Kinder (8), Pepsi (7), IPL (6) |
| company filing (annual report, press release, exchange filing, company site) | 30 | 13% | 3WdBlJcdeSo, twjVzCNhnME, wcAjXgILKyU, 13BPK6LvtBs, Va2KQnDwaHc | Never named on air |
| law/statute (Act, rule, order, notification) | 22 | 10% | dll7jEI4cBA, 0mmOUEluVG4, 0zqJ-rUnI4A, KS7AELgcSwA, 13BPK6LvtBs, EsR0MeKh0mU | 12 of them in Who Runs India |
| regulator (RBI, DICGC, NTA, NMC, FDA, FSSAI, DTCP) | 19 | 8% | AWpD714clhI, 7wi1If5Xz1g, 0zqJ-rUnI4A, wcAjXgILKyU, 13BPK6LvtBs, EsR0MeKh0mU | Banks is the only one that names RBI on air |
| news outlet (incl. TV news clips) | 19 | 8% | 9 videos | Never a named outlet |
| own calculation | 15 | 6% | 8 videos | Main teaching device and main error source |
| govt statistic (ECI, PPAC, NSDL, MoSPI, Commerce, state data) | 11 | 5% | AWpD714clhI, dll7jEI4cBA, 0zqJ-rUnI4A, KS7AELgcSwA, EsR0MeKh0mU | None named on air |
| trade tracker (box office, rights) | 7 | 3% | 0mmOUEluVG4 | "Reports padi", "sonnaargal" |
| personal experience | 7 | 3% | wcAjXgILKyU, 13BPK6LvtBs, EsR0MeKh0mU | Childhood prices, pack sizes |
| market data (share prices, FX, crude) | 6 | 3% | 3WdBlJcdeSo, 0zqJ-rUnI4A, Va2KQnDwaHc | |
| academic paper | 6 | 3% | dll7jEI4cBA | All Rao (2019), named |
| field visit / vox pop / own test | 4 | 2% | 0mmOUEluVG4, KS7AELgcSwA, wcAjXgILKyU, EsR0MeKh0mU | Always NAMED (own) |
| founder/official statement | 4 | 2% | 0zqJ-rUnI4A, twjVzCNhnME | PM speech; BCCI/IPL |
| budget/scheme document | 3 | 1% | dll7jEI4cBA, KS7AELgcSwA | |
| interview/podcast (guest, experts asked) | 3 | 1% | 7wi1If5Xz1g, 0mmOUEluVG4 | Doctors (unnamed); First Selfie guest |
| multilateral (EIA, IMF, central banks abroad) | 3 | 1% | 0zqJ-rUnI4A | |
| documentary / TV show / film clip | 3 | 1% | wcAjXgILKyU, Va2KQnDwaHc | Neeya Naana, *The Founder*, *Lucky Baskhar* |
| social media post | 2 | 1% | 3WdBlJcdeSo, 13BPK6LvtBs | Rumours, memes |
| book | 2 | 1% | 3WdBlJcdeSo, wcAjXgILKyU | Rapaille (I), Love (I) |
| govt committee report | 2 | 1% | 7wi1If5Xz1g | AK Rajan, named |
| industry body (WGC) | 2 | 1% | 0zqJ-rUnI4A | |
| consultancy/broker report | 2 | 1% | twjVzCNhnME, wcAjXgILKyU | Ormax (lead, unnamed); Knight Frank (named, suspect) |
| court/judgment | 1 | 0.4% | dll7jEI4cBA | Pramati 2014 (implied) |
| magazine/long-form | 1 | 0.4% | Va2KQnDwaHc | Forbes net worth (lead) |

**Attribution by video (E)**
| Video | Claims | NAMED | VAGUE | NONE | Tier 1 / 2 / 3 / own |
|---|---|---|---|---|---|
| AWpD714clhI Banks | 18 | 3 | 3 | 12 | 4 / 5 / 8 / 1 |
| 3WdBlJcdeSo GTA 6 | 21 | 1 | 4 | 16 | 1 / 7 / 13 / 0 |
| dll7jEI4cBA RTE | 14 | 7 | 1 | 6 | 12 / 1 / 1 / 0 |
| 7wi1If5Xz1g NEET | 14 | 2 | 2 | 10 | 2 / 2 / 9 / 1 |
| 0mmOUEluVG4 Jana Nayagan | 20 | 2 | 6 | 12 | 1 / 1 / 15 / 3 |
| 0zqJ-rUnI4A Gold | 26 | 1 | 0 | 25 | 1 / 12 / 10 / 3 |
| twjVzCNhnME IPL | 23 | 0 | 0 | 23 | 2 / 13 / 6 / 2 |
| KS7AELgcSwA Who Runs India | 23 | 1 | 0 | 22 | 1 / 11 / 10 / 1 |
| wcAjXgILKyU Land | 17 | 5 | 0 | 12 | 1 / 0 / 15 / 1 |
| 13BPK6LvtBs Kinder Joy | 18 | 1 | 1 | 16 | 1 / 2 / 12 / 3 |
| EsR0MeKh0mU Shrinkflation | 13 | 1 | 0 | 12 | 0 / 2 / 8 / 3 |
| Va2KQnDwaHc Pepsi family | 24 | 1 | 0 | 23 | 0 / 15 / 8 / 1 |
| **Total** | **231** | **25 (11%)** | **17 (7%)** | **189 (82%)** | **26 / 71 / 115 / 19** |

Descriptions add sources in 5 videos (Banks: RBI and DICGC; RTE: Rao's 2,364 students; Kinder: the 1938 law; Jana Nayagan: "trade reports" and the guest; Pepsi: "the website").

### 2. Top named sources (named 2+ times, or very important once)

| Source (as named) | Times | Used for | Real home |
|---|---|---|---|
| Gautam Rao / "Harvard study" | 5 on air + description | All of RTE's proof (design, marks, behaviour games) | Rao (2019), *American Economic Review* 109(3), aeaweb.org |
| RBI | 2 as source (Banks), many as actor | CRR rule; lender of last resort; Gold's repatriation | rbi.org.in (rates panel; WSS; Half Yearly Report on Forex Reserves; Annual Report) |
| AK Rajan committee | 2 (NEET) | Tamil-medium share; wrong physics questions | Govt of Tamil Nadu High Level Committee report on NEET (2021), tn.gov.in (lead) |
| DICGC | 1 on air + description | ₹5 lakh insurance | dicgc.org.in |
| Right to Education Act | 1 | 25% seat rule | RTE Act 2009 Sec 12, indiacode.nic.in |
| US Food, Drug and Cosmetic Act 1938 | 1 + description | Why Kinder Surprise is banned | 21 U.S.C. 342(d)(1); FDA import alert |
| Knight Frank | 1 (important, suspect) | Land 2-10x near McDonald's | knightfrank.co.in/research (no matching study known) |
| Ray Kroc | 1 (important, wrong) | "Real estate business" quote | Sonneborn's line, in Love (1986) |
| *Neeya Naana* (Vijay TV) | 1 | Land-loss victims | Episode archive (Hotstar / YouTube) |
| "Reports padi" / "sonnaargal" (trade) | 4 (Jana Nayagan) | Budget, OTT, satellite | Trade handles, Sacnilk, Cinema Express (Tier 3) |
| Own field work ("naanga ... paathom", vox pops, tests) | 4 videos | Ticket price rule, civic awareness, renter pain, melt test | own |
| Breaking Money / First Selfie (collab, guest) | 2 videos | Investing segment; ticket-split explainer | partner channels (from description) |
| rteadmission.tnschools.gov.in | 1 + description | Where to apply | the portal |
| PM's 10 May speech | 1 | Gold peg | pib.gov.in |

**Unnamed but repeated real homes the skill should go to first:** company annual reports and exchange filings (CSK, RCSPL via United Spirits, VBL, Devyani, Jubilant, McDonald's 10-K, Take-Two IR), BCCI press releases, ECI results, Lok Sabha / MoPA salary notifications, NTA and NMC, PPAC, NSDL, Commerce Ministry tradestat, World Gold Council, NSE price history, FSSAI.

### 3. Research-move table

| Move | Videos | Count |
|---|---|---|
| Read a regulator rule, statute or official data | AWpD714clhI, dll7jEI4cBA, 7wi1If5Xz1g, 0mmOUEluVG4, 0zqJ-rUnI4A, KS7AELgcSwA, 13BPK6LvtBs, EsR0MeKh0mU | 8 |
| Own arithmetic or a worked model (follow ₹100, one ticket, $100, 100 seats) | AWpD714clhI, 0mmOUEluVG4, 0zqJ-rUnI4A, twjVzCNhnME, 7wi1If5Xz1g, Va2KQnDwaHc, KS7AELgcSwA, 3WdBlJcdeSo | 8 |
| Built a dated timeline from news archives | AWpD714clhI, 3WdBlJcdeSo, 0zqJ-rUnI4A, twjVzCNhnME, 13BPK6LvtBs, Va2KQnDwaHc, 7wi1If5Xz1g | 7 |
| Compared two or more entities side by side | twjVzCNhnME, 7wi1If5Xz1g, 0zqJ-rUnI4A, 0mmOUEluVG4, Va2KQnDwaHc, KS7AELgcSwA | 6 |
| Applied a named concept (decoy, multiplier, FOMO, shrinkflation, franchise real estate, "visibility is money") | 3WdBlJcdeSo, AWpD714clhI, 13BPK6LvtBs, EsR0MeKh0mU, wcAjXgILKyU, twjVzCNhnME | 6 |
| Read company filings or the company's own site | 3WdBlJcdeSo, twjVzCNhnME, wcAjXgILKyU, Va2KQnDwaHc, 13BPK6LvtBs | 5 |
| Benchmarked against Tamil cinema or a known total | 3WdBlJcdeSo, twjVzCNhnME, Va2KQnDwaHc, 0mmOUEluVG4 | 4 |
| Used TV, film or news clips | 0mmOUEluVG4, wcAjXgILKyU, 7wi1If5Xz1g (I), 0zqJ-rUnI4A (I) | 4 |
| Converted foreign money to rupees | 3WdBlJcdeSo, 0zqJ-rUnI4A, Va2KQnDwaHc | 3 |
| Looked up share prices or market data | 3WdBlJcdeSo, 0zqJ-rUnI4A, Va2KQnDwaHc | 3 |
| Personal confession or memory as evidence | 3WdBlJcdeSo, 13BPK6LvtBs, EsR0MeKh0mU | 3 |
| Guest, collab partner or experts asked | 7wi1If5Xz1g, 0mmOUEluVG4, 3WdBlJcdeSo | 3 |
| Read one named study or committee report in depth | dll7jEI4cBA, 7wi1If5Xz1g | 2 |
| Vox pops | KS7AELgcSwA, wcAjXgILKyU | 2 |
| Field trip or own physical test | 0mmOUEluVG4, EsR0MeKh0mU | 2 |
| Props bought for the shoot | 13BPK6LvtBs, EsR0MeKh0mU | 2 |
| Collected trade rumours or social posts | 0mmOUEluVG4, 3WdBlJcdeSo | 2 |
| Handed the viewer an official link | dll7jEI4cBA (portal), AWpD714clhI (description points to RBI, DICGC) | 2 |
| Moved numbers to on-screen cards (not spoken) | KS7AELgcSwA, wcAjXgILKyU | 2 |

### 4. Error-pattern table (from the E sections)

| Error type | Videos (ids) | Count of videos | Example |
|---|---|---|---|
| Unsourced statistic carrying a hook, title or payoff | twjVzCNhnME, 3WdBlJcdeSo, wcAjXgILKyU, 13BPK6LvtBs, EsR0MeKh0mU, Va2KQnDwaHc, 7wi1If5Xz1g, AWpD714clhI | 8 | IPL's ₹50,000 cr title number |
| Internal inconsistency / number drift | 3WdBlJcdeSo, 0mmOUEluVG4, twjVzCNhnME, 0zqJ-rUnI4A, wcAjXgILKyU, Va2KQnDwaHc | 6 | Satellite ₹55 cr vs ₹64 cr |
| Wrong entity, name, misattributed quote or source | AWpD714clhI, 13BPK6LvtBs, Va2KQnDwaHc, wcAjXgILKyU, 3WdBlJcdeSo, KS7AELgcSwA | 6 | Kroc for Sonneborn; "RBI certified apps" |
| Wrong mechanism / concept mislabel | AWpD714clhI, 3WdBlJcdeSo, 0zqJ-rUnI4A, KS7AELgcSwA, 13BPK6LvtBs | 5 | RBI gold via "currency swap" |
| Stale or outdated number or rule | AWpD714clhI, wcAjXgILKyU, twjVzCNhnME, KS7AELgcSwA, Va2KQnDwaHc | 5 | McD "85% franchised" |
| Mixed definitions | 0zqJ-rUnI4A, 7wi1If5Xz1g, Va2KQnDwaHc, wcAjXgILKyU, EsR0MeKh0mU | 5 | Net worth called business value |
| Unsourced superlative or unfalsifiable claim | AWpD714clhI, wcAjXgILKyU, KS7AELgcSwA, twjVzCNhnME, 3WdBlJcdeSo | 5 | "Ambani's land x 10" |
| Arithmetic, unit or base error | Va2KQnDwaHc, twjVzCNhnME, 7wi1If5Xz1g, 3WdBlJcdeSo | 4 | "116%" for 116x |
| Correlation as cause, study stretched, motive invented | wcAjXgILKyU, dll7jEI4cBA, 3WdBlJcdeSo, EsR0MeKh0mU | 4 | Land rises "because" McD came |
| Rumour, trade estimate or allegation as fact | 0mmOUEluVG4, 3WdBlJcdeSo, twjVzCNhnME, EsR0MeKh0mU | 4 | "Bought" for an agreed sale |
| Leaky worked model or example | AWpD714clhI, 0zqJ-rUnI4A, 0mmOUEluVG4, 7wi1If5Xz1g | 4 | Multiplier without SLR; no TN entertainment tax |
| Hook overstated vs body | AWpD714clhI, twjVzCNhnME, 3WdBlJcdeSo | 3 | "17 years losing", but won in 2025 |
| Apples-to-oranges benchmark | twjVzCNhnME, Va2KQnDwaHc, 3WdBlJcdeSo | 3 | League revenue vs box office only |
| Wrong date or date framing | 13BPK6LvtBs, 3WdBlJcdeSo | 2 | Kinder Joy 2011 for 2001 |
| Misframed historical incident | 0zqJ-rUnI4A | 1 | Russia's "gold" frozen |
| Compliance risk (buy call) | 3WdBlJcdeSo | 1 | "buy TTWO" |
| Possible caption error (not a channel error) | twjVzCNhnME, 7wi1If5Xz1g, 0mmOUEluVG4, 3WdBlJcdeSo | 4 | "Mohit Burman 4.5%" |

### 5. Best 10 analogies, best 10 real incidents, best 15 phrases

**Best 10 analogies**
1. *Leo*'s family = the Jaipuria group: Leo = Varun Beverages, sister = Devyani, father Antony = Ravi Jaipuria, foreign bosses = PepsiCo and Yum! (Va2KQnDwaHc [~0:40-4:02]). Near exact.
2. Hiring a man with huge perks without knowing his job = electing an MP (KS7AELgcSwA [0:01-0:22]).
3. Copy the exam topper, not the 75-mark boy = buy land next to McDonald's (wcAjXgILKyU [~1:23-1:57]).
4. RBI = the cricket umpire (AWpD714clhI [2:05]).
5. Forex reserves = the country's "international savings account" (0zqJ-rUnI4A [3:16-3:19]).
6. MBBS seats scaled to 100, "three doors" (7wi1If5Xz1g [2:42-2:53]).
7. Medium vs large popcorn = the decoy edition (3WdBlJcdeSo [3:09]).
8. ₹10 vs ₹15 tea shop = the price-sensitive buyer (3WdBlJcdeSo [2:24-2:30]).
9. Distributor = "delivery boy" in the commission model (0mmOUEluVG4 [2:58]).
10. A bank creates money by typing on a keyboard (AWpD714clhI [4:00]).
Backups: PUBG Royal Pass = shark cards (3WdBlJcdeSo [1:31]); eggs smuggled "like drugs" (13BPK6LvtBs [~3:13]); collectibles as a lottery ticket (13BPK6LvtBs [~5:09]); Rajini's walk in *Sivaji* = a town that grows behind McD (wcAjXgILKyU [~4:40]).

**Best 10 real incidents**
1. PMC Bank collapse, Mumbai and Pune, Sept 2019 (AWpD714clhI [4:41]).
2. RCB sold for ₹16,660 cr after its first title (twjVzCNhnME [4:32]) (post-cutoff; say "agreed" until closing is filed).
3. GTA 5 makes $1B in 3 days, Sept 2013 (3WdBlJcdeSo [1:06]).
4. 60,000 Kinder eggs seized at the US border, 2011 (13BPK6LvtBs [~3:13]).
5. American Airlines removes one olive and saves $40,000 a year, 1987 (EsR0MeKh0mU [~1:39]).
6. Sri Lanka's reserves fall under 1 month of imports, 2022 (0zqJ-rUnI4A [4:06]).
7. PM's 10 May appeal and the jeweller stocks' fall the next day (0zqJ-rUnI4A [0:02-0:41]).
8. Delhi's 2007 free-seat notice and Rao's alphabetical seating (dll7jEI4cBA [0:03, 2:28]).
9. 2.0 (2018) called a blockbuster with a thin margin (0mmOUEluVG4 [4:58]).
10. Dharmapuri 81% vs Chennai Central 53% turnout, 2024 (KS7AELgcSwA [6:27]).
Backups: Toblerone's gaps, 2016 (EsR0MeKh0mU); the Bangalore ₹800 ticket trip (0mmOUEluVG4); Neeya Naana land losses (wcAjXgILKyU); Nestlé's coffee candies in Japan (3WdBlJcdeSo, weak source).

**Best 15 phrases** (exact Tanglish, under 10 words)
1. "So, let's nuke it." (AWpD714clhI [0:39])
2. "Idhula twist ennanna" (3WdBlJcdeSo [0:16])
3. "Aana ingadhaan oru mukkiyamaana kelvi varugiradhu" (3WdBlJcdeSo [1:15])
4. "Inga thaan CRR ulla varudhu" (AWpD714clhI [2:33])
5. "Surukkamaa sollanumna" (AWpD714clhI [2:17])
6. "Actually kadhai innum mudiyalla" (dll7jEI4cBA [3:46])
7. "Idha naan sollala, Rajan committee-ye idha mention panniyirukkaanga." (7wi1If5Xz1g [2:11])
8. "Ivar thothaalum sari, jeyichaalum sari" (twjVzCNhnME [1:23])
9. "And indha team vera yaarume illa." (twjVzCNhnME [4:44])
10. "Neengalum naanume" (twjVzCNhnME [5:33])
11. "ivlo neram naan sonnadhellaam onnumey illa" (KS7AELgcSwA [3:41])
12. "Adhaan illa, verum 0.5 to 1% thaan." (wcAjXgILKyU [~3:29])
13. "Sari, ippa, rupees weak aanaa enna nadakkum?" (0zqJ-rUnI4A [4:28])
14. "Idhukkaaga naanga Bangalore-kku direct-aa travel panni paathom" (0mmOUEluVG4 [4:31])
15. "Aanaa idhukkaana answer release-kku appuram thaan theriyum" (0mmOUEluVG4 [6:32])

### 6. Rules this batch proves

**5 rules for the research skill**
1. **Source the title, hook and payoff numbers first, at Tier 1, or cut them.** The worst unsourced numbers are exactly these (twjVzCNhnME ₹50,000 cr; 3WdBlJcdeSo ₹10,000 cr; Va2KQnDwaHc 16x; 13BPK6LvtBs ₹150 cr and 37%; wcAjXgILKyU 2-10x).
2. **One number, one dated source, one value through the whole script and description.** Drift in 3WdBlJcdeSo, 0mmOUEluVG4 (₹55 vs ₹64 cr), twjVzCNhnME (₹425 vs ₹484 cr), 0zqJ-rUnI4A (51% vs 50%; 880 t vs "850" in tags), wcAjXgILKyU ($30B vs ₹25 lakh cr).
3. **A mechanism or power claim must come from the institution's own document** (RBI Annual Report, the Act and its section, the company's 10-K). Failures: 0zqJ-rUnI4A (currency swap), AWpD714clhI (NPA, multiplier without SLR), KS7AELgcSwA (PM and RBI), 3WdBlJcdeSo (RBI apps, 100% margin), 13BPK6LvtBs (US "legalised").
4. **Recompute every ratio, multiple, unit and base, and check every date and name against the primary site.** Failures: Va2KQnDwaHc (16x, 116%, Jubilant), twjVzCNhnME (0.08%), 7wi1If5Xz1g (capitation lakh), 13BPK6LvtBs (2011, Ferrero Rocher), wcAjXgILKyU (Kroc), AWpD714clhI (Unity).
5. **A named source must hold the exact claim, and a study is used only for what it measured; date every fast-moving number.** Failures: wcAjXgILKyU (Knight Frank), dll7jEI4cBA (economy payoff beyond Rao), 3WdBlJcdeSo (piracy loyalty), twjVzCNhnME (Dream11), wcAjXgILKyU (85% franchised), KS7AELgcSwA (undated SPG and allowances).

**5 rules for the script skill**
1. **Follow one unit of money (or one seat) through the system** so the viewer can redo the sum: ₹100 deposit (AWpD714clhI), one ₹160 ticket (0mmOUEluVG4), a $100 export (0zqJ-rUnI4A), 100 seats (7wi1If5Xz1g), CSK's ₹676 cr in three parts (twjVzCNhnME). Show every rule in the model (tax, reserves) so the lesson stays true.
2. **Map the system onto a cast the viewer already knows** (a film family, an umpire, an employer, an exam topper, 3 named characters). The three biggest hits use a cast or a ladder (twjVzCNhnME, Va2KQnDwaHc, KS7AELgcSwA); also AWpD714clhI, wcAjXgILKyU.
3. **Withhold one identity or answer and pay it late (70% to the end)**: Team B = RCB at 4:44 of 5:57 (twjVzCNhnME); the family name at about 71% (Va2KQnDwaHc); "are banks frauds?" opened at 0:27 and paid at 7:04, 87% (AWpD714clhI); "who has the most power?" paid at 6:44, 98% (KS7AELgcSwA).
4. **Prove it with ground truth at least once, and use "Idha naan sollala, [X] solraanga" only with a real named X**: field trip (0mmOUEluVG4), vox pops (KS7AELgcSwA, wcAjXgILKyU), props and a test (EsR0MeKh0mU, 13BPK6LvtBs), named committee (7wi1If5Xz1g).
5. **Kill a guess early and end on the viewer's power or wallet, never on a stock tip**: guess kills "adhaan illa" (EsR0MeKh0mU [~0:03], wcAjXgILKyU [~3:29]), "No, adha solla varala" (Va2KQnDwaHc [~5:52]); endings "Neengalum naanume" (twjVzCNhnME), "neenga dhaan" (KS7AELgcSwA), split ₹20 lakh (AWpD714clhI); avoid "buy TTWO" (3WdBlJcdeSo).

### 7. Language atlas (exact Tanglish, with [m:ss])

**Connectors and turn words**
| Word or frame | Job | Examples |
|---|---|---|
| "Aana / Aanaa / Aanaal" | the turn | "Aana ingadhaan oru mukkiyamaana kelvi" (3WdBlJcdeSo [1:15]); "Aanaal inga thaan oru periya problem" (0mmOUEluVG4 [1:06]); "Aanaa inga enna prachanai-nnaa" (7wi1If5Xz1g [1:10]) |
| "Inga thaan / Ingadhaan" | this is where it starts | "Inga thaan CRR ulla varudhu" (AWpD714clhI [2:33]); "Ingadhaan Ferrero ... implement panraaru" (13BPK6LvtBs [~3:26]) |
| "twist" frames | twist marker | "Idhula twist ennanna" (3WdBlJcdeSo [0:16]); "ticketing-la irukka twist-e" (twjVzCNhnME [3:23]); "idhula oru periya twist irukku" (KS7AELgcSwA [6:00]) |
| "Sari / Seri" | pivot to the next question | "Sari ippo ellaarum ore nerathula" (AWpD714clhI [4:06]); "Sari, ippa, rupees weak aanaa" (0zqJ-rUnI4A [4:28]); "Seri ellam okay, adhu epdi" (Va2KQnDwaHc [~3:57]) |
| "So" | consequence | "So, ithu oru money making machine." (AWpD714clhI [1:34]); "So idhanaal Americans" (0zqJ-rUnI4A [2:06]) |
| "Actually" | correction or deeper layer | "Actually kadhai innum mudiyalla" (dll7jEI4cBA [3:46]); "Actually kalappadam laam illa." (EsR0MeKh0mU [~3:22]); "Actually adhuku namma 1940s ku ponum." (Va2KQnDwaHc [~4:28]) |
| "Next" | chapter marker | twjVzCNhnME [1:27], [1:37], [2:02]; KS7AELgcSwA [3:19] |
| Simplifier | promise of plain words | "Simple-aa sollanumnaa" (3WdBlJcdeSo [3:09]); "Rombave simple-aa solluren" (dll7jEI4cBA [1:13]); "Simple ah solren" (KS7AELgcSwA [~1:31]); "Surukkamaa sollanumna" (AWpD714clhI [2:17]) |
| "verum ... thaan" | deadpan shrink | "Aanaal avar verum 55%-a thaan own panraaru" (twjVzCNhnME [2:13]); "verum 0.5 to 1% thaan" (wcAjXgILKyU [~3:29]) |
| "vera yaarum illa" | reveal | "And indha team vera yaarume illa." (twjVzCNhnME [4:44]); "vera yaarum illa namma Ferrero Rocher thaan" (13BPK6LvtBs [~0:24]) |
| "theriyumaa?" | re-hook question | "Athu yen theriyumaa" (AWpD714clhI [4:27]); "Aana election appo enna nadakkudhu theriyuma?" (KS7AELgcSwA [6:22]) |
| Imagine prompt | invite the viewer to picture it | "Ippa yosichu paarunga" (0zqJ-rUnI4A [6:35]); "But yosichu paarunga" (3WdBlJcdeSo [6:14]) |
| Set-aside pivot | drop the last layer | "Idhellaam okay" (3WdBlJcdeSo [5:56]); "Ippa idhu ellaame irukkattum" (7wi1If5Xz1g [4:17]) |
| Naming formula | give the idea a name | "Ithukku peyar thaan finance-la" (AWpD714clhI [5:37]); "idhuku perudhaan shrinkflation" (EsR0MeKh0mU [~0:16]); "Idhukku reason thaan FOMO" (13BPK6LvtBs [~4:54]) |
| Count-out | numbered layers | "Character 1, Depositors" (AWpD714clhI [1:42]); "Trigger 1" (3WdBlJcdeSo [2:47]); "Reason 2" (0zqJ-rUnI4A [2:16]); "Rule one, minority exception" (dll7jEI4cBA [1:31]); "Test 1, volunteering" (dll7jEI4cBA [3:57]) |
| Time jump | go back to the origin | "2013-ku rewind panni pogalaam" (3WdBlJcdeSo [0:53]); "namma 1974 ku time travel pannanum" (13BPK6LvtBs [~1:11]) |
| Proof check | after a demo | "Paatheengala?" (KS7AELgcSwA [1:02]) |
| Escalation | the next rung is bigger | "ivlo neram naan sonnadhellaam onnumey illa" (KS7AELgcSwA [3:41]); "aana real power adhu illa" (KS7AELgcSwA [4:24]) |

**Hedges and trust lines**
- Hedges: "approximately ₹500 crore endru sonnaargal" (0mmOUEluVG4 [0:07]); "Reports padi" (0mmOUEluVG4 [0:48]); "roughly 550 crore" (0mmOUEluVG4 [5:06]); "kittathatta 676 crores" (twjVzCNhnME [2:41]); "endru solraanga" (7wi1If5Xz1g [4:05]); "nyaabagam irukkumnu nenaikkiren" (0zqJ-rUnI4A [1:26], Gemini).
- Honest limits: "Public-aaga release aagala" (0mmOUEluVG4 [3:38]); "answer release-kku appuram thaan theriyum" (0mmOUEluVG4 [6:32]).
- Trust lines: "Idha naan sollala, Rajan committee-ye" (7wi1If5Xz1g [2:11]); "Right to Education Act padi" (dll7jEI4cBA [1:14]); "Food, Drug, and Cosmetic Act padi" (13BPK6LvtBs [~2:36]); "according to Knight Frank ... data padi" (wcAjXgILKyU [~4:23]); "naanga Bangalore-kku direct-aa travel panni paathom" (0mmOUEluVG4 [4:31]); "Description-lume thaaren, check panni paarunga." (dll7jEI4cBA [5:33]).
- Inference (I): the same "padi" hedge is used for a Tier 1 Act and for a suspect consultancy claim, so the viewer cannot tell strong from weak sources by ear.

**CTA lines**
- Early subscribe with a benefit: "appodhan indha maadhiriyaana business contents unga table ku varum" (wcAjXgILKyU [~5:48]); same line in Va2KQnDwaHc [~0:44].
- Comment asks: "keezha comment-la sollunga" (AWpD714clhI [7:59]); "comment la sollunga" (13BPK6LvtBs [~4:34]); binary: "NEET venumaa vendaamaa" (7wi1If5Xz1g [4:42]); "Indha IPL-il yaar jeippaargal" (twjVzCNhnME [5:54]); description: "GAMER or INVESTOR?" (3WdBlJcdeSo); prediction plus city ticket price (0mmOUEluVG4 description).
- Series asks: next video on credit cards (AWpD714clhI [7:49]); "PepsiCo pathi oru thani video ve podalam" (Va2KQnDwaHc [~0:54]).
- Milestone ask: "namma almost 1 lakh people ah reach panna porom" (13BPK6LvtBs [~4:39]).
- Civic ask: "Avangalukku neengale guide pannalaam." (dll7jEI4cBA [5:26]).
- Follow and subscribe: "follow pannikkonga" (AWpD714clhI [8:03]); "NukeIt-a subscribe panni vechukkonga" (3WdBlJcdeSo [8:13]); "Marakkama subscribe pannidunga." (EsR0MeKh0mU [~4:30]).

**Opening rhythms (first 30 to 60 seconds, beat by beat)**
| Video | Beats |
|---|---|
| AWpD714clhI | 3 small pleasures -> one universal moment (the credit SMS) -> twist claim -> bank-run question -> "Appo bank ellaam fraud panraangala?" [0:27] -> promise -> "So, let's nuke it." [0:39] |
| 3WdBlJcdeSo | one very long star roll-call line [0:00] -> short number line [0:11] -> "Idhula twist ennanna" [0:16] -> wallet jab [0:25] -> insult provocation [0:32] -> the 13-year question [0:40] -> signature [0:45] |
| dll7jEI4cBA | dated scene (2007 Delhi notice) [0:03] -> researcher [0:34] -> result tease [0:39] -> Tamil Nadu pivot [0:43] -> record number [0:48] -> 3-question stack [0:54] -> signature (unclear line) [1:06] |
| 7wi1If5Xz1g | two short opposing chants (TN "NEET vendaam" [0:02], North "NEET vendum" [0:09]) -> clip -> "Idhu yen-endru therindhukolla vendumendraal" [0:17] |
| 0mmOUEluVG4 | fan question [0:03] -> "bigger problem" budget [0:07] -> stakes maths [0:18] -> "learn the income streams" [0:37] |
| 0zqJ-rUnI4A | dated official event [0:02] -> 4 short asks [0:07-0:24] -> "above all, no gold" [0:27] -> next-day crash [0:35] -> "niraiya perukku theriyaadha" [0:45] -> hidden RBI move with 3 numbers [0:50-1:04] -> question -> signature |
| twjVzCNhnME | hypothetical business question [0:00] -> obvious answer [0:04] -> twist with ₹16,660 cr [0:06] -> superlative [0:13] -> IPL vs all Indian films [0:20-0:34] -> the ₹20 cr prize joke [0:39] |
| KS7AELgcSwA | second-person job offer [0:01] -> 6 short perk lines [0:03-0:12] -> who is he? [0:15] -> "Kekkavey muttaalthanamaa irukku la?" [0:22] -> "we do this every election" -> vox pop quiz [0:26-1:00] -> "Paatheengala?" [1:02] -> promise -> claim of first -> signature |
| wcAjXgILKyU | dream statistic [~0:00] -> renter vox pops [~0:05-0:26] -> 3 "theriyadhu" lines [~0:36] -> TV loss clips [~0:47] -> "dark strategy" tease [~0:56] -> brand riddle [~1:00] -> promise -> signature [~1:16] |
| 13BPK6LvtBs | childhood price plus US ban [~0:00] -> paradox (same reason, India revenue) [~0:04] -> "30 times" question [~0:10] -> market share [~0:15] -> owner reveal [~0:24] -> early subscribe [~0:29] |
| EsR0MeKh0mU | question about a ₹1 object [~0:00] -> sarcastic guess and kill [~0:03] -> price-first habit [~0:07] -> mechanism [~0:11] -> name it [~0:16] |
| Va2KQnDwaHc | 10-brand roll call [~0:00-0:14] -> "this one family" -> Kollywood benchmark [~0:17] -> "16 madangu" [~0:26] -> 1 in 4 [~0:31] -> 3 questions [~0:36] -> *Leo* frame promise [~0:40] -> early subscribe [~0:44] |

- Pattern (E): 10 of 12 first lines name an everyday object or habit, a Tamil star or film, or a news event (the two exceptions, IPL and Who Runs India, open with a hypothetical question, and both are hits). 7 of 12 have a twist, a kill or a contradiction inside the first 20 seconds (Banks, GTA, NEET, Jana Nayagan, IPL, Kinder, Shrinkflation). The "let's nuke it" signature is in the transcript text of 5 (Banks, GTA, Land; Gold and Who Runs India in the Gemini copies), sits on an `[unclear]` line in RTE, becomes a pun in Kinder ("so nuke joy" [~0:29]) and is absent in 5 (NEET, Jana Nayagan, IPL, Shrinkflation, Pepsi).
- Rhythm (I): list openings use 4-6 very short lines in a row (KS7AELgcSwA perks, 0zqJ-rUnI4A asks, Va2KQnDwaHc brands), then one long line that carries the twist. Single-scene openings (dll7jEI4cBA, 3WdBlJcdeSo) start with one very long line, then cut to short punches.

### 8. Team and process evidence (from descriptions)
- 2025 credits: "Content Scripting: Prabhakaran K, Thilak, Swetha Srinivasan; Fact Checker: Mavoc" (13BPK6LvtBs, EsR0MeKh0mU); "Content Scripting, R&D: Prabhakaran K, Thilak, Mavoc" (wcAjXgILKyU); no credits on Va2KQnDwaHc, which says figures are "sourced from the website".
- 2026 credits: "R&D & Scripting: Prabhakaran" (0zqJ-rUnI4A, 0mmOUEluVG4); "Prabhakaran, Fakir" (twjVzCNhnME); "R&D: Prabhakaran, Bharath, Meena" (KS7AELgcSwA); "Prabhakaran, Anush" (3WdBlJcdeSo). AWpD714clhI, dll7jEI4cBA and 7wi1If5Xz1g list no research credit.
- Disclaimers replaced citations: one line on Va2KQnDwaHc (2025); long legal disclaimers on twjVzCNhnME, 0zqJ-rUnI4A, 0mmOUEluVG4 and a SEBI disclaimer on 3WdBlJcdeSo (2026). Only AWpD714clhI's disclaimer names the primary sources to check (RBI, DICGC).
- Inference (I): the team is small, the founder does most research himself, the fact check is a single pass, and no source log is published. Our skill should keep a claim log, put the source on the on-screen card, list sources in the description, and keep the disclaimer short.

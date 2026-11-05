# NukeIt Layer 2: verification log (5 Nov 2026)

One agent, targeted checks (user rule: save tokens). Each line: claim, what NukeIt said, what the original source says, verdict, guardrail. Reader-agent web checks from Layer 1 (tagged X in the forensics files) are listed at the end.

## Checked on 5 Nov 2026

| # | Video | NukeIt said | Original source says | Verdict | Guardrail |
|---|---|---|---|---|---|
| 1 | Land (wcAjXgILKyU) | McDonald's has "39,000 plus outlets", "85% franchise" | McDonald's FY2025 10-K: 45,356 restaurants at year-end 2025, about 95% franchised (43,317). https://www.sec.gov/Archives/edgar/data/63908/000006390826000035/mcd-20251231.htm | WRONG / OUTDATED | Company counts come from the latest 10-K or annual report, with the year said |
| 2 | Reels #38, #62, #63 (UPI) | Apps earn "commission on every rupee" (mall analogy) | Until now UPI P2M carried zero MDR. New: DFS FAQ of 15 Sep 2026 sets 0.4% MDR on P2M payments above ₹2,000 (capped at ₹300; ₹5 flat for rail, telecom, insurance, fuel), payments up to ₹2,000 stay free (over 95% of P2M volume). NPCI deferred the start to "after Diwali", date to be notified. Repo copy: `channels/nukeit/research/source_documents/longform_upi_mdr/` | WRONG when posted; partly true soon, for large payments only | Analogies must match the current rule; laws change, so check the dated notice and its start date on the day of scripting |
| 3 | Gold (0zqJ-rUnI4A) | Hormuz carries "34% of world crude" | EIA: about 20 million barrels a day in 2024, about 20% of global petroleum liquids consumption, and about a quarter of seaborne oil trade; Q1 2026 flows fell about 30% to 14.6 mb/d. https://www.eia.gov/todayinenergy/detail.php?id=65504 | MIXED DEFINITIONS | Every share says "of what"; use EIA's own wording |
| 4 | Gold (0zqJ-rUnI4A) | RBI buys gold "through currency swap deals", so dollars do not leave India | RBI Half Yearly Report on Forex Reserves (Oct 2025 to Mar 2026): gold 880.52 t (680.05 t in India); no swap mechanism described; purchases are paid from foreign currency assets. https://rbi.org.in/Scripts/PublicationsView.aspx?id=23811 | UNSUPPORTED (wrong mechanism) | A mechanism must come from the institution's own report |
| 5 | IPL (twjVzCNhnME) | Title: "₹50,000 crore business empire", "₹50,000 cr economic impact" | The only BCCI-commissioned impact study (KPMG, IPL 2015) put the GDP contribution at ₹1,150 crore and total output at ₹2,650 crore. No study found for ₹50,000 crore. https://www.domain-b.com/industry/Sports/20151030_anurag_thakur.html | UNSOURCEABLE title number | Title, hook and payoff numbers need a named Tier 1 source or they are cut |
| 6 | Kinder Joy (13BPK6LvtBs) | "2017-la US-la idha legal aakuraanga" | The law did not change. Kinder Surprise stays banned under the 1938 FD&C Act rule on non-nutritive objects; Ferrero announced in May 2017 a Kinder Joy format that keeps the toy separate, sold from late 2017 (Black Friday) or early 2018 (sources differ). https://fortune.com/2017/05/22/kinder-egg-usa-debut/amp | WRONG MECHANISM | Say exactly what changed (the product, not the law) |
| 7 | NEET (7wi1If5Xz1g) | Capitation seats sold "2 lakh to 5 lakh" | Business Standard (2014): capitation asked for an MBBS seat ₹25 to 50 lakh; management-quota totals are now about ₹65 lakh to ₹1.4 crore (fee guides, estimates). https://www.business-standard.com/article/management/medical-capitation-fee-zooms-as-seats-go-under-knife-114062800094_1.html | WRONG (about 10x too low) or CAPTION ERROR; check the audio | Unit gate: lakh vs crore; sanity-check every money number against one known benchmark |
| 8 | Who Runs India (KS7AELgcSwA) | MP "office allowance 70,000" | MoPA / Lok Sabha gazette of 24 to 27 Mar 2025 (effective 1 Apr 2023): constituency allowance ₹70,000 raised to ₹87,000; office expense ₹60,000 raised to ₹75,000; salary ₹1,24,000. https://mpa.gov.in/sites/default/files/Gazette_Notification_by_LSS.pdf | OUTDATED and misnamed | Rates and allowances: latest gazette, the right name, the year |
| 9 | Banks (AWpD714clhI), reels #4, #10, #47, #58, #59 | Bank keeps 3%, lends 97% | RBI current rates: CRR 3.00%, SLR 18.00%, repo 5.25% (mid 2026). So a bank can lend at most about 79% of a new deposit, and deposits stay the bank's debt to you (DICGC cover ₹5 lakh). https://rbi.org.in/ | LEAKY MODEL | Put every rule in the model (CRR and SLR), and always add the safety fact |
| 10 | Context check | Was UPI MDR live on 5 Nov 2026? | NPCI deferred the 15 Oct 2026 start to after Diwali; no new date in results on 5 Nov 2026 (Khaleej Times, Inc42) | STATUS: not yet started | Never say a fee "has started" without the start notice |

## Reader checks from Layer 1 (X, 4 Nov 2026)

| Reel | Finding | Source |
|---|---|---|
| #19 plain packs | "55%" is 0.55 percentage points over 34 months (all ages), about a quarter of a 2.2-point fall; India does not use plain packs | Australian post-implementation review, Feb 2016 (oia.pmc.gov.au) |
| #46 loan countdown | 48/27/11/5/4 is RBI's mix of personal-loan money, said as "% of people" | RBI sectoral credit data, Oct 2025 |
| #5 height | The 1.10 cm fall (men 15 to 25) is NFHS-3 to NFHS-4 (2005-06 to 2015-16), from a PLOS ONE paper of 17 Sep 2021, said as new | pubmed.ncbi.nlm.nih.gov |
| #16 petrol | ₹108 hook was RIGHT (₹107.77 in Chennai, June 2026). The excise figure inside the build-up was too low | dtnext.in, 5 Jun 2026 |

## Verdict counts (14 checks)
WRONG or WRONG MECHANISM 5, OUTDATED 2 (one also WRONG), MIXED DEFINITIONS 2, UNSOURCEABLE 1, UNSUPPORTED 1, LEAKY MODEL 1, CORRECT 1, STATUS 1.

## Round 2 checks (5 Nov 2026, same session)

| # | Video | NukeIt said | Original source says | Verdict | Guardrail |
|---|---|---|---|---|---|
| 11 | GTA 6 (3WdBlJcdeSo), reel #29 | pre-sales of ₹10,000 crore / ₹9,500 crore; "3 days before launch" numbers | Take-Two confirmed the 19 Nov 2026 date but will not reveal pre-order numbers (CEO: "unprecedented"); only tracker estimates exist (Newzoo: about $180M digital in one June week). https://www.pcgamer.com/games/grand-theft-auto/take-two-wont-reveal-raw-gta-6-preorder-numbers-because-it-doesnt-know-what-they-mean-its-just-never-happened-before/ | UNSOURCEABLE (tracker at best) | Never state a number the company has not published; label trackers |
| 12 | GTA 6 (3WdBlJcdeSo) | Japan is "the world's biggest coffee market" | ICO-based rankings put the US first by volume; Japan is about 4th or 5th | WRONG superlative | Superlatives need the ranking body's table |
| 13 | IPL (twjVzCNhnME) | RCB sold for ₹16,660 crore | United Spirits board approved the sale on 24 Mar 2026 to an Aditya Birla Group and Times Internet led consortium (with Bolt Ventures and Blackstone's BXPE), subject to approvals | CORRECT (say "agreed" until closing) | Verify before calling an error; deal status words matter |
| 14 | IPL (twjVzCNhnME) | Dream11 as an IPL 2026 partner | BCCI ended its Dream11 association after the 2025 online gaming law; Dream11's team deals (KKR, Gujarat Titans) ended; new sponsors for 2026 | OUTDATED | Re-check sponsors and partners after any law change |
| 15 | UPI reels #38, #62, #63 | who pays for free UPI is missing | PIB, 19 Mar 2025: Cabinet approved ₹1,500 crore for FY 2024-25: small merchants get zero MDR plus a 0.15% incentive on P2M payments up to ₹2,000 | OMISSION (the main "who pays" fact) | The research must find who pays for anything called free |
| 16 | Reel #1 Karex | prices "increased" | Reuters, 21 Apr 2026: Karex plans to raise prices 20 to 30% because of the Iran war (a plan, not yet done) | STRETCHED (plan told as done) | Keep the source's verb: "plans to", "warns" |
| 17 | Pepsi family (Va2KQnDwaHc) | the family's "overall worth" is $16.7B | $16.7B is an estimate of Ravi Jaipuria's personal net worth (Forbes, Oct 2024: $17.3B), not the group's value | MIXED DEFINITIONS | Net worth, market cap, revenue and group value are different numbers |
| 18 | Reel #7 TOTO | 51% of TOTO's profit comes from the chip-tool unit | Advanced ceramics made about 54% of operating profit in the year to March 2026 (about 40% the year before) | CORRECT in size; the "AI's biggest winner" framing is stretched (NVIDIA's profit is many times larger) | Keep absolute vs share apart |
| 19 | Reel #2 Underwear Index | a recession rule | Origin: a 2008 NPR retelling of Alan Greenspan's remark; a 2012 study found weak support in the US and none across 56 other countries | STRETCHED (folk indicator as a rule) | Label folk indicators "a famous idea, weak evidence" |
| 20 | Reel on torn notes | ₹6,372 crore as the cost of replacing torn notes | RBI Annual Report FY2024-25: ₹6,372.8 crore is the year's whole security-printing bill (up about 25%) | MIXED DEFINITIONS (total bill told as one use) | Read the line item the number comes from |

## Verdict counts after round 2 (25 checks)
WRONG, WRONG MECHANISM or WRONG superlative 6; OUTDATED 3; MIXED DEFINITIONS 4; STRETCHED 4; UNSOURCEABLE 2; UNSUPPORTED 1; LEAKY MODEL 1; OMISSION 1; CORRECT 3 (TN petrol, RCB sale, TOTO share).

## Note on URL checks
Shell access to these sites is blocked in this cloud session, so URLs were confirmed only where they appeared in live web-search results on 5 Nov 2026. Others in the source atlas are official homepages, marked "(not opened)".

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

## Note on URL checks
Shell access to these sites is blocked in this cloud session, so URLs were confirmed only where they appeared in live web-search results on 5 Nov 2026. Others in the source atlas are official homepages, marked "(not opened)".

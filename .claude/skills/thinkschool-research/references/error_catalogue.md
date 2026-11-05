# Think School error catalogue: what the channel gets wrong, and the guardrail for each

Read in L5 and run section 4 on every claim. Evidence: all 199 transcripts read in full (Layer 1, 4 Nov 2026: `channels/thinkschool/research/skill_decode/forensics_*.md`, about 4,300 source-ledger rows) and live checks (`verification_log.md`, 5 Nov 2026). E = evidence, I = our reading.

## 1. Headline facts (E)
- **Sources are rarely said on air:** 54% to 83% of sourced claims per batch carry no source; about 7% name a real document or dataset. TV clips stand in for citations (57 clip rows in one batch of 20).
- **The hidden research stack is mostly primary:** DRHPs, CAG audits, Lok Sabha answers, RBI and MoSPI data, IMF and World Bank reports, company filings, plus think-tank trackers (CREA, SIPRI, CRFB) and investigative outlets (The Ken, Frontline, Rest of World). About 41% to 75% of facts have a Tier 1 or Tier 2 home.
- **The channel is strongest when one primary document carries the video** (the Zepto prospectus, the CAG audit of the BMC, a Lok Sabha answer, the Texas lawsuit against BlackRock). Those videos also name the most sources.
- **Errors cluster in the explainer middle**, where concepts are told from memory, and in reused modules that carry old errors forward.

## 2. The 14 error patterns
| # | Pattern | Evidence (E) | Example | Guardrail |
|---|---|---|---|---|
| 1 | Mixed definitions, wrong base, unit or period | the top type in every batch (34 instances in 18 videos of one batch) | revenue said as profit; capacity vs energy; production vs reserves; GMV vs revenue; liabilities as debt; assets as deposits | For every number: entity, metric, unit, period, base. One formula across peers, said once |
| 2 | Series drift (one quantity, different values across videos) | 6 cases in batch 001-020; 11 of 19 in 161-180 | AI lab revenue $120B, $97B, $75B; India's debt 81% vs 58.2% a month apart; BJP vote share 30% vs 37.36% | A house fact sheet: one value, one definition, one date per recurring series |
| 3 | Internal inconsistency (two values in one video) | 14 of 20 in batch 021-040 | £25 to 30B vs £9.8B; NIM 3% vs 3.35% | Run a duplicate check on the ledger before scripting |
| 4 | Wrong mechanism or rule told from memory | many batches | US Chapter 11 for an Indian insolvency; US mortgages as floating-rate; NPS pensions earning 10% "in the market"; provisions called a cash reserve; "lowering interest rates" as fiscal stimulus | Mechanisms come from the rulebook (the Act, RBI master direction, the scheme text), quoted word for word before simplifying |
| 5 | Arithmetic and unit slips | 9 of 20 in two batches | $800M as ₹72,000 crore (10x); lakh for crore; a 28.35 g ounce for gold (troy ounce is 31.1 g); "2 million GB" for 2 zettabytes; +42.96% that should be about +75%; $1.25 PPP converted at the market rate | Recompute every conversion; PPP vs market rate; troy ounce; lakh, crore, lakh crore |
| 6 | Chronology and history errors (often where they support the thesis) | 13 of 20 in batch 041-060; history-heavy videos worst | the 1979 oil shock blamed on an Arab-Israeli war (it followed the Iranian revolution); Operation Shakti told in reverse; Beijing Olympics dated 2018; Hitler's death placed after the atomic bombs | Build a dated timeline from 2 sources before writing history |
| 7 | Wrong superlative ("biggest, first, never, all failed") | many | Saudi "biggest oil reserves" (OPEC 2025: Venezuela); Pakistan "fifth largest" nuclear power (SIPRI 2025: 7th); WorldCom as biggest US bankruptcy (Lehman was larger); "no PM ever tried" coal gasification (plants existed) | Every superlative needs the ranking source, the metric and the year |
| 8 | Stale facts told as current | 7 to 10 videos per batch | UAE corporate tax 0% after it changed; FAME-II numbers; draft IPO terms; old valuations in clips | Date every number; search "latest" once per series |
| 9 | Clips from the wrong year or context | 5 videos in one batch | a 2013 clip used for 2004; a 2008 Sensex clip as 2011 proof; clips that post-date the event | Log each clip's outlet and date; the clip must match the claim's date |
| 10 | Contested or folk claims as fact; quotes untraced or inverted | several per batch | a formal 1974 "dollar-only" oil deal; Dior "for one franc"; a WarGames line credited to "a great man"; Mahan and Bezos quotes untraced | Label contested claims; trace quotes to their first publication |
| 11 | One-sided controversies and missing counter-evidence | 7 videos in batch 101-120 | the SC order of Jan 2024 called a "clean chit"; only Hindenburg's two weakest allegations explained; RBI's 99.3% demonetisation finding left out | Strongest other side, the institution's own words, and the accused's reply |
| 12 | Interested parties and sponsors as sources | several | IFFCO's nano urea claims read as a study; Kuku FM audiobooks called "research"; sponsor stats changing between reads; a sponsor returning as the model solution | "Company says" and "sponsor says" labels; never as proof |
| 13 | Contrarian thesis with no base rate | batch 181-200 | a Go First case overtaken by liquidation (NCLT, 20 Jan 2025); Paytm Payments Bank; J&K lithium auction | Base rates, a "what would prove me wrong" line, and a follow-up check |
| 14 | Title promises more than the body | several | "Lakshadweep" never covered; "Billionaire" on a $740M figure; "end of Adani?" never answered | The title claim check: every title word backed by the ledger |

## 2b. Round 2 checks (5 Nov 2026; full list in `channels/thinkschool/research/skill_decode/verification_log.md`, 16 checks)
- **Two historical events merged:** the 1973 and 1979 oil shocks (1979 followed Iran's revolution, not an Arab-Israeli war).
- **Treaty terms told wrong:** the JCPOA capped Iran's enrichment at 3.67%; it did not stop it.
- **Superlative without its date:** WorldCom was the biggest US bankruptcy only until Lehman (2008).
- **Stale tax rules:** UAE corporate tax 9% since June 2023; Saudi Arabia VAT 15% since July 2020 (no "zero taxes").
- **History told in reverse:** the CIA failed to detect Pokhran-II (1998).
- **Law vs enforcement:** FERA was passed in 1973 (Indira Gandhi); the 1977 Janata government enforced it.
- **"First time" claims that already happened:** India's fertility fell to 2.0 in NFHS-5 (2019-21).
- **Viral chart misread:** "35% of all dollars printed in 2020" came from the May 2020 M1 redefinition.
- **Contrarian theses overtaken:** Go First (liquidation, Jan 2025), Paytm Payments Bank (RBI curbs, Jan to Mar 2024).

## 2c. Test run 3 catches (5 Nov 2026, PVR INOX dossier: `channels/thinkschool/research/dossiers/2026-11-05_pvr-inox-popcorn/`)
- **Lease accounting changes the margin:** the same quarter's EBITDA margin is 33.6% reported (Ind AS 116, rent moved below EBITDA) and 14.0% adjusted. For retail, cinemas, airlines and restaurants, always say which basis.
- **A company KPI is not revenue:** average ticket price ₹273 and spend per head ₹161 include GST and use their own base; revenue per guest is about ₹229 and ₹152. Never mix a KPI with a revenue line in one sum.
- **Admissions are visits, not people:** 36.6 million admits are guest visits; one person can be many. Say "visits".
- **Company ratios that do not reconcile:** film hire 43.9% and food cost 21.2% plus fixed costs exceed the deck's own expenses by ₹21.9 crore. Use the company's totals for the bottom line; call the split "about"; say the gap once.
- **Conflicting yearly totals in the press:** FY26 revenue was reported as ₹6,646 or ₹6,742 crore and profit as ₹332.8 or ₹386.8 crore (different bases, a one-time gain). Take totals from the filing, never from a headline.
- **Charts lose their labels in text extraction:** the new-screen split (64 / 21 / 15%) could not be matched to its labels from the text; rendering the PDF page as an image settled it. Read charts as images.
- **Draft-stage slips caught by the fact trace:** a per-guest walk that did not sum (₹62 written for ₹67), an unranked superlative ("America's biggest chain"), a number not in the ledger (population), an editorial verb ("the government gave up"). Write every per-unit walk as a table first, then the prose.

## 3. What Think School does right (keep)
One anchor document with a red-flag line; peer tables after normalising definitions (the Zepto filing); saying what was read on air; labelling uncertainty ("ballpark", "my hypothesis"); correcting its own earlier video; a toy model with a named character before the real numbers; first-hand data from the host's own business and founder access.

## 4. The L5 error test (run on every claim)
1. Tier 1 source opened and read (not a clip, not a snippet)?
2. Entity, metric, unit, period, base written down; one formula across peers?
3. Same value in this video and in the house fact sheet?
4. Mechanism or rule quoted from the rulebook?
5. Every conversion recomputed (currency, PPP, units, lakh and crore, ounces)?
6. Dated, and checked against a 2-source timeline?
7. Superlative backed by the ranking body's latest table?
8. Latest value searched once?
9. Clip date and outlet match the claim?
10. Contested claim labelled; quote traced to the first publication?
11. Strongest counter-evidence and the accused's reply recorded?
12. Interested-party and sponsor claims labelled and kept out of the proof?
13. Contrarian thesis tested against a base rate, with a "what would prove me wrong" line?
14. Every title word backed by a ledger id?
15. Basis said for every company number: reported or lease-adjusted (Ind AS 116 / IFRS 16), standalone or consolidated, KPI or revenue line, visits or people, with or without taxes?
16. Does every per-unit or per-person walk add up, and reconcile to the company's own totals (any gap said once)?

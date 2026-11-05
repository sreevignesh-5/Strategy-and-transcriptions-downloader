# Think School Layer 2: verification log (5 Nov 2026)

One agent, targeted checks (user rule: save tokens). The 10 forensics files (all 199 transcripts, every word) list about 1,000 suspect claims with the exact check for each; these are the load-bearing ones checked live.

| # | Video | Think School said | Original source says | Verdict | Guardrail |
|---|---|---|---|---|---|
| 1 | #042 | Pakistan is the "fifth largest" nuclear power, ahead of the UK and France | SIPRI Yearbook 2025 (Jan 2025): Russia 5,459, US 5,177, China 600, France 290, UK 225, India 180, Pakistan 170. Pakistan is 7th | WRONG | Rankings come from the ranking body's latest table (SIPRI), with the year |
| 2 | #002 | Saudi Arabia has the biggest oil reserves | OPEC Annual Statistical Bulletin 2025 (end 2024): Venezuela about 303.7 bn barrels, Saudi Arabia about 267.2 bn, Iran about 208.6 bn. Venezuela has led since the 2011 bulletin | WRONG superlative (Saudi leads production and exports, not proven reserves) | "Biggest" needs the metric: reserves vs production vs exports |
| 3 | #119 | demonetisation and black money, without RBI's own finding | RBI Annual Report 2017-18 (29 Aug 2018): ₹15.31 lakh crore of ₹15.41 lakh crore returned (99.3%) | OMISSION of the key primary fact | Read the institution's own report before judging a policy |
| 4 | #187 (2023) | a contrarian case for Go First | NCLT ordered Go First's liquidation on 20 Jan 2025 after 20 months of insolvency and no viable plan (owed ₹6,521 crore to lenders) | THESIS OVERTAKEN | Contrarian theses need base rates (airline revivals under IBC) and a "what would prove me wrong" line |
| 5 | Context | (NukeIt check reused) McDonald's franchise share | McDonald's 10-K FY2025: 45,356 restaurants, about 95% franchised | reference fact | Company counts from the latest 10-K |

## Reader findings (Layer 1, counted, E)
| Batch | Unsourced on air | Top error type | Examples |
|---|---|---|---|
| 001-020 | 76% of 494 | series drift and mixed definitions (12 of 20) | AI lab revenue $120B, $97B, $75B in three videos; Nvidia profit $72B vs $120B; "biggest" claims (WorldCom as biggest US bankruptcy; Lehman was larger) |
| 021-040 | 64% none, 18% vague | internal inconsistency (14 of 20) | £25 to 30B vs £9.8B in one video; "first, never, all failed" claims that skip history (coal gasification plants existed; Russia runs BN-600 and BN-800) |
| 041-060 | 83% none | chronology (13 of 20), arithmetic (9) | $800M said as ₹72,000 crore (10x); Greenland ice "6,324 Empire State Buildings" about 35x low; Iran "stopped" enrichment under the JCPOA (it was capped) |
| 061-080 | 67% none | mixed definitions (about 25 cases in 15 videos), dates (about 27) | "2 million GB" for 2 zettabytes; clips that post-date the event they explain |
| 081-100 | (table) | mixed definitions (34 instances, 18 videos) | GMV vs revenue; evacuated vs saved; monthly vs annual |
| 101-120 | 78% none | mixed definitions (10 of 20), broken worked examples (7) | the 1979 oil shock blamed on an Arab-Israeli war (it followed the Iranian revolution); India's debt 81% in one video, 58.2% a month later |
| 121-140 | 76% none | splicing different measures into one trend (12) | lakh read for crore; a 28.35 g ounce for gold (gold uses the 31.1 g troy ounce) |
| 141-160 | 77% none | concepts stated from memory in the explainer middle | provisions called a cash reserve; "lowering interest rates" listed as fiscal stimulus; a +42.96% rise that should be about +75% |
| 161-180 | 58% none | two numbers for one fact (11 of 19) | Operation Shakti told in reverse; Beijing Olympics dated 2018 |
| 181-200 | 54% none, 26% vague | mixing kinds of number (13 of 20) | US Chapter 11 rules used for an Indian insolvency; US mortgages told as floating-rate |

Note: the reader-agent checks marked "(recall)" or "(bg)" in the forensics files are background-knowledge flags; only the rows above were checked live on 5 Nov 2026. Think School has no views or dates in this repo, and www.youtube.com is blocked in this cloud session.

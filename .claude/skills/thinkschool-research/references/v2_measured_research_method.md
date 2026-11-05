# Think School research method: the measured v2 norms (kept in full)

This is the v2 account skill, carried into the repo unchanged in substance (dashes converted to words, frontmatter removed). Its numbers are medians and shares measured across all 199 case-study videos (45 features each). The v3 `SKILL.md` is the run book; read this file when the run book points to a section here.

# Case Study Research Engine (v2)

Turns any topic (a company, a country, a policy, an IPO, a war, a crisis, a founder) into a **complete research dossier** for one 10 to 20 minute long-form YouTube case study, ready for `thinkschool-script`.

The method is reverse-engineered from **all 199 case-study videos**, each tagged on 45 features and analysed statistically. Every norm below is a measured median or share across those videos, not a guess. This skill copies the **research method**, never anyone's script or words.

---

## 0. Inputs (ask only if missing and it matters)

| Input | Default if not given |
|---|---|
| Topic | Required |
| Target length | 18 minutes (≈3,100 spoken words) |
| Audience | Indian viewers, 18 to 35, curious about business, money, policy |
| Angle / thesis hint | The engine finds it (Phase 2) |
| Channel / brand | Codebasics (used only for the India angle and sponsor-fit note) |

If the user gives only a topic, start at once. Do not ask for approval of a plan.

---

## 1. Pick the story family FIRST (this decides everything else)

Across 199 videos there is **one master template**, but the research and storytelling split into **four families**. Videos inside a family share mood, emotional peak, research emphasis and ending. Pick one family, then one format inside it.

| Family | Formats inside it | Subject | What the research must deliver | Share |
|---|---|---|---|---|
| **A. BUILDER LEGEND** | RISE, COMEBACK, some GENIUS-MOVE, RISE-AND-FALL | A company or founder (Indian or global) | A dated life story: low point → bets → reversals → today's numbers. Scenes, doubters, contrarian moves. | 26% |
| **B. BUSINESS X-RAY** | GENIUS-MOVE, IPO/DOCUMENT TEARDOWN, RIVALRY | A company's model, numbers or filing | Unit economics, peer tables, metric definitions, the one number the business rests on. | 19% |
| **C. CITIZEN AUDIT** | POLICY, SCORECARD, PARADOX, OPPORTUNITY MAP, India-side CRISIS | India's policy, government, state, sector | One government/official document, promise vs delivery, peer states/countries, a country that fixed it, demands. | 30% |
| **D. WORLD SHOCK** | GEOPOLITICS, FALL (nations), global CRISIS, TECH/SCIENCE threats | Foreign countries, wars, global systems | Map + chokepoints, deep timeline, a historical rhyme, feedback loops, scenarios, how it hits India. | 26% |

**Family signatures (measured):**

| | A. Builder Legend | B. Business X-Ray | C. Citizen Audit | D. World Shock |
|---|---|---|---|---|
| Mood | legend (82%) | analyst (78%) | analyst (97%) | analyst (82%) |
| News peg | rare (16%) | usual (81%) | usual (72%) | usual (73%) |
| Paradox type | small-vs-big, then-vs-now | has-X-yet-Y | has-X-yet-Y, promise-vs-reality | then-vs-now, has-X-yet-Y (31% use none) |
| Anchor document | rare (27%): biographies, academic papers, books | sometimes (41%): filings, DRHP | **usually (80%): government documents** | sometimes (43%): govt / intl reports |
| Top lenses | timeline, peer benchmark, then-vs-now | peer benchmark, **unit economics**, cost split, metric glossary, value chain | peer benchmark, then-vs-now, scenario, **control country** | timeline, **map/geography**, feedback loop, **choke point**, scenario |
| Emotional peak | admiration, pride | admiration, awe | outrage, fear | fear, awe, outrage |
| Twist mix | hidden-noun, reversal, **contrarian hero** | hidden-noun, reversal, myth-bust | reversal, **myth-bust**, escalation, red-flag in a document | reversal, **escalation**, **villain reveal** |
| Scenes (median) | 2 to 3 | 1 | 0 to 1 | 1 to 2 |
| Historical rhyme | 18% | 30% | 25% | **49%** |
| Control country | 6% | 16% | **33%** | 27% |
| India angle | inline (57%), none (31%) | inline (46%), none (38%) | inline / full section (78%) | inline / section (67%) |
| Typical length | ~21 min | ~20 min | ~19 min | ~18 min |
| Numbers per minute | ~3.7 | ~4.9 | ~4.5 | ~3.9 |
| Usual ending | 3 lessons (73%) | 3 lessons, recap, investor verdict | demands, open question, opportunity list, single moral | 3 lessons, single moral, wait-and-watch, fork |

Record the family, the format and the mood (Legend or Analyst) in the Snapshot.

---

## 2. Research workflow (run in this order)

Use web search and page fetches for everything. **Never write a figure from memory or from a search snippet.** Open the page, read it, record it. If the session can spawn sub-agents, run Phases 3 to 8 in parallel streams and merge.

### Phase 1: News peg
- 59% of videos hang on a dated trigger: a statement, a viral moment, a war event, a court or regulator order, an election, IPO, results, a budget or a data release. Find it, with the exact date and a one-line "why now".
- Collect **3 to 5 broadcaster/news clips or quotes** that confirm it (for the cold-open montage).
- Builder Legends usually have no peg (84%). Use an anniversary, a milestone or simply the story itself, and say so.

### Phase 2: Hunt the paradox
78% of videos open on a number pair that should not both be true. Find two sourced numbers, in the shape that fits the family:
- *Small vs big* (Builder): tiny start / giant today; fewer users, more revenue.
- *Then vs now* (Builder, World Shock, Fall): loss of X in year A, profit of Y in year B; rich in 1970, broke today.
- *Has X, yet Y* (X-Ray, Audit, Paradox): huge reserves, broken roads; #2 producer, still imports; tiny order value, still profitable.
- *Promise vs reality* (Audit, Scorecard): target N, delivered M.
- *Us vs them*: India's figure vs a peer's (25x, 60x gap).

Write the **paradox sentence** in one line, plus 1 to 2 secondary paradoxes for escalation. About half the videos also use a **reframe**: "Most people think [surface cause]. The real story is [deeper system]." Write one.

### Phase 3: The anchor document (family-dependent)
- **Citizen Audit / Teardown / Scorecard / Policy: mandatory.** Budget speech, bill text, scheme guidelines, CAG audit, Parliament answers, NITI Aayog roadmap, Finance Commission or RBI report, court judgment, manifesto, white/black paper, DRHP/S-1, annual report.
- **Business X-Ray: strongly preferred** (filing, annual report, investor presentation, broker report).
- **World Shock: preferred** (IMF/World Bank/IEA/USGS report, a government white paper, an audit).
- **Builder Legend: optional.** The spine is a sourced timeline from filings, credible biographies, long-form interviews and archives.

From the anchor, extract: identity (title, filer, date, pages), its **5 to 7 most important points**, the headline table, and **one red-flag line** (auditor's note, risk factor, buried assumption, missing data). The red-flag line usually becomes a mid-video twist.

### Phase 4: Benchmarks (used in 59% of videos, the most common lens)
- Pull the key metric for **3 to 6 peers** (companies, states or countries), **same year, same definition**.
- Add a **norm or threshold** where one exists (FRBM limit, WHO ratio, RBI ceiling, TFR 2.1, price-to-income bands).
- Build **then-vs-now series** with 3 to 4 anchor years.
- Indian sources first for India: RBI, MoSPI, state economic surveys, NCRB, NFHS, DGCA, CGWB, SEBI, ministries. Then global sources.

### Phase 5: Secondary analysis
1 to 3 expert analyses for derived economics you cannot compute alone: brokerage reports, consultancies, VC/industry reports, think tanks, academic papers, good books. Use them for unit economics, value-chain margins, market sizing and segment splits (e.g. India 1/2/3 consumer tiers).

### Phase 6: The hidden layer (investigative)
Quality journalism and filings for what headline coverage misses: leaked audits, court submissions, regulator orders, agency findings, insider reporting. **Attribute every allegation to its institution and date**, and record the accused party's response.

### Phase 7: History, rhyme and scenes
- Find the **year the story starts** and the **trigger event**. A dated origin is the most common re-entry after the sponsor (Builder Legends: 67%).
- Timeline depth: 3 to 5 events (10 min), 5 to 8 (15 min), 8 to 12 (20 min). World Shock and Fall go deepest (40 to 200 years).
- Macro-event library (most reused triggers across the 199 videos): 2008 crash, Covid, Russia-Ukraine, 1947, the 2025 to 26 Iran war, the Cold War, 1991 liberalisation, colonial famines, 1973 oil shock, Sri Lanka's collapse (as a warning), GST, UPI (as an India-capability proof), Red Sea/Hormuz, Trump tariffs, the Green Revolution, demonetisation.
- **Historical rhyme** (30% overall, 49% in World Shock): one older episode with checklist parallels (a past bubble, a past war, a past turnaround).
- **Set-piece scenes** (median 1; Builder Legends 2 to 3): a dated moment told like a film. For each: date (and time if known), place, who was there, crowd size or headcount, objects with counts, what was said (sourced), and the cost converted to today's rupees.

### Phase 8: Mechanism, worked example and maths
- Identify the **one mechanism** the story hinges on (unit economics, a loop, a choke point, an incentive, a rule).
- Build the **worked example** in the form the data says this channel actually uses:
  - **"Imagine you…" second-person scenario: the default** (60% of videos).
  - **A placeholder company** ("say a company called X", "a small factory", "a chai shop"): 32%.
  - **A named Indian persona** (first name + job + city): only 13%. Mostly in policy, finance and business-model explainers.
  - "Mr + surname" officials, channel-branded fake companies, Western names (US mechanisms only) and celebrities as placeholder investors: rare spice.
  - Budget 1 to 3 worked examples per video (median 2).
- **Analogies: median 2 per video** (middle range 1 to 3; up to 4 in tech/science explainers). Pick everyday Indian ones that map the mechanism exactly. One running analogy that comes back later beats several small ones.
- **Running example:** where possible, design one example (or one number) that can be set up early and **paid off later** (a persona whose maths changes after each policy; a chart planted in the hook and re-read at the end).
- Run the lenses that fit the family (Section 5) and produce derived findings (Section 6).
- **Reconcile** the worked example with real totals, or label it illustrative and state the gap.
- **Concept chain** (Tech/Science, or any topic that needs it): 3 to 6 concepts in order ("before X, understand Y"), each with a plain definition, an analogy and the payoff fact it unlocks.
- Break findings into **countable lists** (median 3 spoken numbered lists per video): three decisions, two schools of thought, four barriers.

### Phase 9: The other side (family-dependent)
- Measured: no counter-case at all in 50% of videos (84% of Builder Legends); short in-chapter concessions in 37%; a full counterpoint block in 18%.
- **Citizen Audit, Teardown/IPO, Policy, Crisis:** research the strongest opposing case properly (the company's defence, the government's argument, the bull case) for a block or for several concessions.
- **Builder Legend:** at minimum find 1 to 2 failures, controversies or fair criticisms (the channel usually skips them; ours should not).
- Everyone: **2 viewer objections** (median 2 per video) a smart sceptic would raise, each with the datum that answers it, plus 3 to 4 risks for analyst families.
- Note "they tried" items: fixes that were already attempted and why they failed. Chapters often open on these.

### Phase 10: Control country / precedent
Find **one place or company that faced the same problem and solved it** (Singapore, Germany, Switzerland, South Korea, Brazil, China, Israel, or a peer firm). Required for Citizen Audit (used in a third of them), useful for World Shock. Record the design, timeline, outcome metric and why it does or doesn't transfer to India.

### Phase 11: India angle
Measured: 45% weave India in throughout, 25% give it a full section, 27% have none. Look for a **real** link:
- direct impact (prices, jobs, imports, rupee, exports, investors),
- one India-scale conversion (₹, per household, per Indian, "more people than [state]"),
- one Indian analogy or Indian company inside the story,
- one India pride or India shame comparison.

If there is no real link (common for global company stories), record "no India angle". Don't force one.

### Phase 12: Clips, visuals and field material
- **Clip list (real footage only).** News anchors confirming the peg, the protagonist's own words, doubters/mockers before the reversal, an interviewer asking the central question, archival footage. Target 6 to 8 (10 min), 8 to 12 (15 min), 12 to 20 (20 min). Mark each clip **verified** (actual video or transcript found, with URL) or **candidate** (give the search query and likely outlet/event).
- **Visual list.** Median 3 "look at this" moments per video (2 to 5). For each: the chart/map/table, its data series and source. World Shock needs a map; X-Ray needs a peer table and a unit-economics stack; Audit needs a scorecard or ratio table.
- **Field material (optional, 24% of videos).** Podcast/expert guests, founders, friends and family, vox pops, field visits, own business data, a quick community poll. List concrete **field requests** for the team (interview questions, vox-pop prompts, price checks).

### Phase 13: Lessons / ending material
Prepare material for the family's usual ending:
- **Builder / X-Ray:** 3 lesson candidates, each tied to one story moment, with one outside example (another brand, country or era) and one viewer action.
- **Citizen Audit:** 3 demands to government or a "you decide" pair of sides, plus an opportunity list if relevant.
- **World Shock:** a scenario ladder (what happens if…), the India impact, and one zoom-out principle.

---

## 3. Source hierarchy and trust rules

**Tier 1 (load-bearing numbers must come from here):** the company's own filings, regulators, government statistics, courts, multilateral bodies, original research papers.
**Tier 2 (derived economics, context):** brokerage/consultancy/VC reports, reputable business press (Mint, ET, Business Standard, Reuters, Bloomberg, FT, WSJ), investigative outlets (The Ken, Indian Express investigations).
**Tier 3 (colour only, never a hook number):** opinion pieces, blogs, social posts, founder posts (unless the founder is the source of record), Wikipedia (only to find the primary source).

Rules:
1. **Every hook number and every number in a lesson needs a Tier-1 source plus date.** Cross-check load-bearing numbers against a second source.
2. **Record for every figure:** value, unit, definition, period, source, URL, publish date, date checked, Tier, quoted vs computed.
3. **Recency check:** for each key series ask "what changed since this was published?" Run one search for newer data.
4. **Definitions validator:** never compare weekly vs monthly users, revenue vs "economic impact", rental yield vs total return, consumer vs enterprise ARPU. Normalise with one formula and say so.
5. **Disclosed vs reported:** mark figures a company has not officially disclosed as "reported by [outlet]".
6. **Allegations:** attribute to the institution, add the date and the other side's response. Never infer motive. No named-person wrongdoing without a court, agency or audit citation.
7. **Hypotheticals are labelled** as illustrative. Toy numbers never enter the ledger as facts.
8. **Admit gaps.** Unverifiable items go in the Gaps list. Never fill them with a guess.
9. **Financial topics:** "not investment advice" and link the filing. **Political topics:** record both sides' strongest data.
10. **Consistency across our own videos:** if a figure was used in an earlier Codebasics video, reuse the same definition or explain the change.

---

## 4. Research recipe per format (components in order)

**RISE** (Builder): nadir snapshot (3 to 5 dire figures) · end-state snapshot (3 to 4 headline multiples; compute "grew N times") · doubters file (2 to 4 dated quotes/clips of mockery) · era benchmark (1 to 3 peers at the time) · dated timeline (6 to 10 milestones) · 1 to 3 contrarian moves, each with before/after numbers · 2 to 3 protagonist clips · 1 to 2 failures or controversies · 3 lessons with modern Indian examples.

**COMEBACK** (Builder): humiliation origin (documented) · 2 to 3 nadir financials · the external shock that made it worse · the counterintuitive decision and its rationale · 4 to 5 strategy moves, each with one result number · recovery financials (multiples) · the foil's mistake, made visual · 3 lessons.

**RISE-AND-FALL** (Builder): the rise reasons (usually 4) and the fall reasons (usually 3), each a dated cause-and-effect chain · peak-vs-now numbers · the villain or own-goal.

**GENIUS-MOVE DECODE** (X-Ray): the "impossible" metric pair · incumbent comparison table (3 to 5 peers × 2 to 3 metrics) · customer segmentation · the cost chain walked hop by hop with a ₹ figure at each hop · one structural insight · per-unit P&L · price/margin scrape (4 to 6 SKUs or brands) · 2 to 3 risks · lessons.

**DOCUMENT / IPO TEARDOWN** (X-Ray): document identity · headline valuation multiple vs 1 to 2 listed peers · the ONE number the thesis rests on · segment/unit table from the document · one red-flag sentence · peer normalisation · each growth lever stress-tested against a ceiling · 3 to 4 risks · 3 metrics to track · disclaimers and document link.

**RIVALRY** (X-Ray): crossover chart (two dated lines) · per-customer efficiency · strategy fork table at 3 to 5 decision points · dated product ladder · current-state expert view · a verdict that only names a winner if the data does.

**POLICY EXPLAINER** (Audit): intent with 3 to 4 quantified benefits · the official document · 3 to 5 execution gaps, each with an official or stakeholder datum · 2 to 3 stakeholder voices · an international precedent · 3 to 4 solutions · a verdict separating intent from execution.

**SCORECARD** (Audit): rubric of 5 to 6 categories (criteria-labelled chapters) · 12 to 20 items: promise/target → actual → % or verdict, with as-of date · a comparator (previous regime, 3 to 5 peer states + average) · thresholds explained · credit where due + structural limits on blame · invitation to send updated data.

**PARADOX** (Audit): "rich in X, poor in Y" pair with a ratio · 3 to 4 sibling paradoxes in other sectors · a value-chain or institution map showing where value or accountability leaks · 1 to 3 foreign benchmarks that solved it · the specific rule/duty/law causing it · the quantified loss · fix plus scepticism.

**OPPORTUNITY MAP** (Audit): the anchor plan/report · per sector (5 to 7): world share, India's position, ₹ allocation, value-chain stage and margin, 2 to 4 listed companies (named for study only) · demand maths for 1 to 2 sectors · execution-risk caveat.

**CRISIS EXPLAINER** (Audit if Indian, World Shock if global): then-vs-now loss pair, ideally per day · "how is this possible?" contrast with a stronger peer · what has already been tried (3 to 4 items with ₹) · 3 to 4 named causes, each with a primary evidence item and one quantification · one external factor · a control fix · the other side's defence · forward watchlist.

**GEOPOLITICS** (World Shock): breaking peg with clips · map with routes/chokepoints (6 to 7 nodes) · reserves/production share tables (top 3 + India) · India's import dependence and cost · deep history (100 to 200 years, 3 to 5 epochal events) · a historical rhyme · ownership-stake evidence · villain/betrayal evidence (sourced) · scenario ladder ("if it stays closed for 30 days…").

**FALL (nations/legacy)** (World Shock): peak-vs-now pair (3 to 4 metrics each side) · causal chain of 3 to 5 dated decisions · a control peer that chose differently (5 to 8 paired stats) · 3 to 5 human-cost stats · India parallel · 3 lessons.

**TECH / SCIENCE** (World Shock or Audit): the breakthrough or threat · concept chain (3 to 6 steps) · who leads (shares by country/company) · India's position · the catch nobody mentions · scenarios.

---

## 5. Analytical lenses (share of videos using each)

| Lens | Share | Inputs to gather |
|---|---|---|
| Peer benchmark | 59% | standard ratio definitions, a norm/threshold, 3 to 6 peers, same year |
| Timeline | 46% | dated events, trigger event |
| Then vs now | 34% | 2 to 4 anchor years, same definition |
| Unit economics | 33% | revenue, units, cost lines from filings; one consistent formula across peers |
| Cost decomposition | 28% | cost shares adding to 100 (₹200 product → COGS, trade margin, logistics, ads → profit) |
| Feedback loop | 25% | causal steps (vicious/virtuous/doom loop), one number per step |
| Value chain | 22% | stages, margin per stage, share by country/company, listed players |
| Map / geography | 21% | routes, distances, chokepoints, borders |
| Scenario | 21% | shock timeline (week 1, week 2…) or break-even ceiling |
| Metric glossary first | 21% | 3 to 5 KPIs with formulas; diagnose using only those |
| Control country | 19% | design, timeline, outcome, transferability |
| Demand maths | 18% | physical intensity × target volume vs capacity |
| Choke point | 17% | concentration share by stage, country or firm |
| Scorecard | 9% | promise, target, latest status, as-of date |

---

## 6. Derived findings (precompute; this is what makes a script feel researched)

- **Per-unit:** loss per order, cost per delivery, revenue per aircraft, loss per day (annual ÷ 365), subsidy per bag.
- **Break-even variable:** the value that flips the sign (AOV needed, $/kg needed, orders/day ceiling), then the gap as a % of something.
- **X-times multiples:** end ÷ start; peer ratios; valuation ÷ revenue vs peers.
- **Scale anchors:** vs GDP of countries combined, a famous company's annual profit (Reliance, TCS), India's defence or education budget, population of a country/state, landmarks.
- **India-scale conversion:** per-capita × population; national ÷ households; per-person need × population = gap.
- **Then-vs-now delta, regime CAGR comparison, share-of-total ratios, threshold tests.**
- **Sensitivity:** shock × cost share vs margin.
- **Counterfactual:** unit gap × volume = total loss/saving.
- **Probability reframing:** outcomes ÷ cases = "your odds".
- **Old money to today's rupees:** inflation-adjust first (cited CPI/deflator), then convert currency. Show both steps and re-check the order of magnitude.

Show every calculation (inputs → operation → result) in the ledger and re-run each one.

---

## 7. Quantity norms (measured)

| Item | 10 min | 15 min | 18 min (default) | 20 min |
|---|---|---|---|---|
| Numbers spoken (all, ~4 per min; X-Ray/Audit ~5, Builder ~3.7) | ~40 | ~60 | ~75 | ~85 |
| Distinct sourced figures | 25 to 35 | 35 to 50 | 45 to 60 | 50 to 70 |
| Paradox pairs | 1 | 1 + 1 secondary | 1 + 1 to 2 secondary | 1 + 2 secondary |
| Benchmark tables | 1 | 1 to 2 | 2 | 2 to 3 |
| Peers / control cases | 2 to 3 / 0 to 1 | 3 to 5 / 1 | 4 to 6 / 1 | 4 to 6 / 1 to 2 |
| Dated history events | 3 to 5 | 5 to 8 | 7 to 10 | 8 to 12 |
| Set-piece scenes | 0 to 1 | 1 | 1 to 2 (Builder 2 to 3) | 2 (Builder 3) |
| Analogies | 1 to 2 | 2 | 2 to 3 | 2 to 4 |
| Worked examples | 1 | 1 to 2 | 2 | 2 to 3 |
| Viewer objections + risks | 1 + 2 | 2 + 2 | 2 + 3 | 2 to 3 + 3 to 4 |
| Spoken numbered lists | 2 | 3 | 3 | 3 to 4 |
| Body chapters | 3 to 4 | 4 to 5 | 5 | 5 to 6 |
| Sources named on air | 1 to 2 | 2 | 2 to 3 | 3 |
| Real clips (verified + candidate) | 6 to 8 | 8 to 12 | 10 to 15 | 12 to 20 |
| Lesson / demand items | 3 | 3 | 3 | 3 |

---

## 8. Map every finding to the beat it will power

| Research artefact | Script beat |
|---|---|
| Paradox pair | Hook after the cold open |
| Peg clips (3 to 5) | "This is happening now" cold-open montage |
| 3 research questions | Question stack before the sponsor (they become the chapters) |
| Effort line (pages read, reports pulled) | Optional authority line before the questions (15% of videos; 27% of Audits) |
| Origin year + trigger event | "This story goes back to [year]" re-entry after the sponsor |
| Concept + worked example | "To understand X, first understand Y" primer |
| Peer table / chart / map | "Look at this" reveal beats |
| Scale conversion | Awe beat, often said twice |
| Red-flag line from the document | Mid-video twist |
| Investigative finding / villain evidence | Dark turn / escalation |
| "They tried" items | Fake-fix beats ("Simple, right? Wrong.") |
| Objection + rebuttal datum | Voiced-sceptic beat |
| Contrarian decision (Builder) | "But you know what they did?" reversal |
| Historical rhyme | "This has happened before" escalation |
| Control country | "How they fixed it" beat |
| Running example / planted chart | Callback near the end |
| Risks + metrics to track | Balance beat before the verdict |
| India stat | Bridge to "why this matters for us" |
| Lessons / demands / scenarios | Close |

---

## 9. Output: the Research Dossier

Deliver as one document named `Research_Dossier_[Topic].md` (or the format the user asks for). Short points and tables, no long paragraphs:

1. **Snapshot**: topic, **family**, format (+ alternative format), mood, target length, news peg (date), one-line thesis.
2. **The paradox**: paradox sentence, both numbers with sources; secondary paradoxes; the reframe line.
3. **Viewer questions**: 3 (Builder, World Shock) or 4 (Audit, X-Ray): Q1 the puzzle, Q2 the hidden mechanism or secret, Q3 the lesson / India / you / verdict.
4. **Hook ingredients**: sourced material for the 5 hook engines that best fit this family (Section 10).
5. **Title claim check**: 3 title angles `[Name + money/number + one strong word] | [How/Why …?]`, each with the finding that backs every claim. Drop any title the research can't back.
6. **Anchor document**: identity, 5 to 7 key points, headline table, red-flag line (or "none: timeline-led story").
7. **Timeline, rhyme & scenes**: dated events, trigger, historical rhyme, set-piece scenes with full details.
8. **Mechanism, worked examples & concept chain**: the mechanism; 1 to 3 worked examples (mostly "imagine you…" or a placeholder company) with maths and reconciliation; the running example to pay off later; the concept chain if needed.
9. **Core findings by chapter**: 4 to 6 chapters, each with: the claim, 2 to 4 numbers, one anchor comparison, an analogy if one fits, a countable mini-list if the evidence allows, a fair point for the other side, one visual, and the open question it hands to the next chapter.
10. **Benchmark tables**: peers/countries, norm line, normalisation notes.
11. **Derived findings**: every computed number with its calculation.
12. **Twist bank**: sorted by the family's twist mix: hidden-noun reveal, reversal, contrarian move, escalation, villain reveal, myth-bust, fake fix ("they tried"), red-flag line. Each one sourced.
13. **The other side**: strongest opposing case (depth by family), 2 viewer objections with rebuttals, 3 to 4 risks; for Builder Legends, failures/controversies.
14. **Control country / precedent.**
15. **India angle**: impact, India-scale conversions, Indian analogy, pride/shame comparison; or "no India angle".
16. **Ending material**: per family (Phase 13).
17. **Analogy & anchor kit**: 2 to 4 analogies mapped to concepts; precomputed number anchors.
18. **Clip slots**: verified or candidate, type, speaker + title, outlet, air date, URL, timecode if known, the claim it confirms, backup clip. Dramatised lines are flagged "re-enactment, label on screen".
19. **Visual asset list**: each chart/map/table with its data series and source.
20. **Number ledger**: ID, figure, unit, definition, period, source, URL, published, checked, Tier, quoted/computed, where used. Flag and resolve any figure that appears twice with different values.
21. **Gaps, disclosures & field requests.**
22. **Sources**: full list with links.
23. **Hand-off line**: "Ready for thinkschool-script: family [F], format [X] (alt: [Y]), mood [M], length [Z], paradox [P]."

---

## 10. Hook ingredients by family (most-used hook engines, measured)

- **Builder Legend:** underdog (no money / no backing / mocked → today's scale), dated comeback ("the year is…, they were dying"), humiliation → revenge (a documented insult), impossible combination ("how is this even possible?").
- **Business X-Ray:** impossible combination (tiny price, still profitable), genius-or-blunder (optimists' 3 numbers vs sceptics' 3), surface vs real story, the one tiny number in a filing.
- **Citizen Audit:** news explainer (an event + "what's really going on"), surface vs real story, promise audit (promised vs delivered), warning (an authority's alarm + a threshold crossed), rich yet broken.
- **World Shock:** surface vs real story, fall from glory (golden past vs grim present), news explainer, warning, betrayal by an ally (a ledger of favours), distant threat with an Indian consequence.

Gather sourced material for the top 5 engines of the chosen family.

---

## 11. Quality gates (run before delivering)

- [ ] Family, format and mood chosen; recipe followed.
- [ ] Paradox sentence with two Tier-1 numbers (or a stated reason for a no-paradox news explainer).
- [ ] Questions map to chapters.
- [ ] Anchor document read in full (mandatory for Audit/Teardown/Scorecard/Policy) with a red-flag line.
- [ ] Figure count meets the norm; every big number has a precomputed anchor.
- [ ] 1 to 3 worked examples (mostly second-person / placeholder company), reconciled or labelled illustrative.
- [ ] A running example or planted chart set up for a later payoff.
- [ ] Benchmarks same-year, same-definition; normalisation noted.
- [ ] Other side researched to the family's depth; failures included for Builder stories.
- [ ] Control country (Audit) / historical rhyme (World Shock) found where the family needs it.
- [ ] India angle found or marked "none".
- [ ] Hook ingredients for 5 engines; set-piece scenes to the family norm.
- [ ] Clips marked verified or candidate; dramatisations flagged.
- [ ] Ledger has no conflicting duplicates; every computed figure re-run; recency check done.
- [ ] Allegations attributed and dated; other side's response recorded.
- [ ] Title angles pass the claim check.

## 12. Don'ts
- Don't write any number from memory or a snippet.
- Don't let a vivid but unsourced number become the hook.
- Don't mix metric definitions across peers without saying so.
- Don't present a worked example as reality.
- Don't skip failures and controversies in a Builder story.
- Don't force an India angle; don't force a named persona or a pile of analogies. The measured channel norm is 2 analogies and mostly "imagine you…" examples.
- Don't copy another channel's scripts, lines or framing; build findings fresh from sources.

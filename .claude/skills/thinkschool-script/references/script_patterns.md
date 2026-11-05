# Think School script patterns: 13 structures across 199 videos, with writing instructions

Built in master round 1 (5 Nov 2026). Every one of the 199 transcripts was given one pattern label from its own structure signals (year order, numbering density, clip opens, question-stack position, how it ends) read next to its structure note (`docs/skill_build_log/master_v2/pattern_labels.json`; 4 by title rule, checked). Two exemplars were re-read in full to confirm beat positions (#001 Tata JLR, #073 Labubu). Think School has no view counts in this repo, so patterns are ranked by how often the channel uses them, not by views. E = evidence, I = our reading. Our identity: Codebasics by default; never Think School's name, sign-off or signature opener.

**Use in P1.** Pick the pattern, then the family playbook (`v2_measured_script_method.md` section 2) for mood and ending. Rotate patterns: never two in a row.

---

## 0. Measured fingerprints (E)

| Pattern | Videos | Median words | Opens on a date % | Opens on a clip % | Year back-jumps (median) | First "the question is" at | Numbering per 1,000 words | Ends on lessons % |
|---|---|---|---|---|---|---|---|---|
| T1 In-medias-res chronicle | 28 | 3,610 | 43 | 32 | 2 | 12% | 2.9 | 79 |
| T2 Framework X-ray | 20 | 3,580 | 25 | 10 | 1 | 12% | 3.3 | 65 |
| T3 Debate, steelman, verdict | 19 | 3,484 | 32 | 21 | 3 | 15% | 2.7 | 32 |
| T4 Crisis explainer | 18 | 3,338 | 44 | 33 | 2 | 19% | 1.7 | 17 |
| T5 Numbered diagnosis (traps, cracks, sins) | 17 | 3,126 | 41 | 41 | 2 | 11% | 3.7 | 53 |
| T6 Historical saga to today | 16 | 3,048 | 31 | 38 | 3 | 14% | 2.2 | 56 |
| T7 Opportunity map | 16 | 3,586 | 19 | 12 | 1 | 31% | 2.8 | 19 |
| T8 Document teardown | 14 | 3,518 | 50 | 29 | 1 | 51% | 1.9 | 7 |
| T9 Map-led geopolitics with escalation | 14 | 2,655 | 21 | 36 | 1 | 13% | 2.3 | 29 |
| T10 Promise audit / scorecard | 12 | 3,231 | 33 | 0 | 2.5 | 33% | 2.8 | 25 |
| T11 Control-country lessons | 12 | 3,173 | 25 | 25 | 3 | 12% | 3.1 | 67 |
| T12 Rivalry / business war | 8 | 2,885 | 38 | 0 | 1 | 16% | 2.1 | 38 |
| T13 Investigation / exposé | 5 | 3,053 | 40 | 0 | 1 | 7% | 2.8 | 40 |

Speaking speed (measured on all 199 videos): 173 words a minute; median video 3,273 words. Scale the beat word columns to the brief's target and let `scripts/check_script.py` gate the draft.

Reading the table: chronicles and control-country stories end on lessons; teardowns and opportunity maps put the question stack late (after showing the document or market); sagas and debates jump between years the most (non-linear).

## 0b. The pattern picker

| Topic | Pattern | Family |
|---|---|---|
| A company, founder or brand comeback or rise | T1 | A Builder Legend |
| How a business really makes money; a marketing playbook | T2 | B Business X-Ray |
| A decision people argue about (demerger, ONOE, MSP) | T3 | C or B |
| This month's shock (AI bubble, recession, war, bank collapse) | T4 | D World Shock |
| Why a company or project is failing | T5 | B or C |
| A country or institution's long arc to today | T6 | D or C |
| A sector to build in (budget goldmines, solar, millets) | T7 | C Opportunity |
| An IPO, budget, white paper, manifesto, audit | T8 | B or C |
| A chokepoint, war or region | T9 | D |
| A government's or party's promises | T10 | C |
| What India can learn from another country's rise or fall | T11 | C or D |
| Two companies or leaders fighting | T12 | B |
| A scam, mafia or hidden network | T13 | C |

**Narrative shapes:** T1 opens at the end and rewinds (non-linear, then chronological); T6 is chronological with time jumps; T2, T5, T7, T10 are chapter-wise (numbered); T3 is two-sided; T9 is map-led; T13 is a mystery with evidence.

---

### T1. In-medias-res chronicle (open on the reversal, rewind, rebuild)
**Examples (E):** #001 Tata JLR, #009 BMW, #033 Amazon, #043 Infosys, #046 Dior, #069 Nvidia, #083 Apple, #117 Ferrari, #121 Louis Vuitton, #147 Hatsun.
**Measured beats (#001, 3,024 words):** archival clip plus "The year is 1999" and the humiliation scene 0 to 10%; the reversal teased (nine years later he comes back as a buyer) 10%; the payoff numbers up front (£388M loss to £1.675B profit) 11%; question stack ("The question is... And what are the business lessons...") 13%; sponsor 14 to 22%; re-entry "This is a story that dates back to 1998" 23%; chronological build (Indica, 115,000 bookings, the crash, the recall) 23 to 40%; the diagnosis of the rival's mistake, taught with luxury-brand identity and an Indian analogy (Maruti making an E-Class on a Ciaz platform) 45 to 60%; the twist (the 2008 recession hits) 60%; the contrarian decision (put in £1B more) 68%; numbered moves ("five gaps") 72 to 80%; payoff numbers 80 to 82%; three lessons, each with an Indian example 82 to 98%.

| Beat | % | Words (18 min) | What to write |
|---|---|---|---|
| Cold open in the darkest moment | 0 to 8 | 250 | A real clip or quote, "The year is [year]", the humiliation or near-death. |
| The reversal and the payoff numbers | 8 to 12 | 120 | "Little did they know..." Then before/after numbers. |
| Question stack | 12 to 14 | 70 | 3 questions; the last is "most importantly, the lessons". |
| Sponsor (if any) | 14 to 22 | 260 | Bridged from the story's own problem. |
| Re-entry: "This is a story that dates back to..." | 22 to 25 | 80 | The origin year and the stakes. |
| Rise and first fall | 25 to 45 | 650 | Dated scenes, one hard number per scene. |
| The diagnosis (why the rival failed) | 45 to 60 | 500 | A mental model taught with an everyday example and an Indian analogy. |
| Twist | 60 to 65 | 150 | A shock right after the win (recession, war, lawsuit). |
| The contrarian move | 65 to 80 | 500 | The decision nobody expected, then numbered moves. |
| Payoff | 80 to 83 | 100 | Revenue and profit, then "That is how...". |
| Three lessons | 83 to 98 | 450 | Maxim, "In this case", an outside proof, a viewer action. |
| Sign-off | 98 to 100 | 50 | Our fixed sign-off. |

**Writing instructions:**
1. The cold open is the lowest point, not the birth.
2. Give the ending's numbers in the first 12%: the viewer stays to learn how.
3. The re-entry line is the hinge into chronology.
4. Every era: one date, one decision, one number, one consequence.
5. The diagnosis chapter must teach a reusable idea with 3 brand examples and 1 Indian analogy.
6. The twist arrives after the first success.
7. Lessons: each one has a maxim, the case moment, a second brand that proves it, and an action for the viewer.
**Better than the channel (I):** the channel's chronology slips most in history-heavy videos (#001 says the deal was 1.5 billion pounds in one place and 1.15 in another: one value only, the deal was about $2.3B / £1.15B); build a 2-source timeline first.
**Round 4 test notes (PVR INOX comeback, `channels/thinkschool/scripts/longform/PVR_INOX_Comeback_T1_DRAFT.md`):**
- **Comeback without a rival:** when no rival's mistake drives the story, the diagnosis chapter becomes the money X-ray of the survivor (follow one customer's rupee: what it keeps from each part). The reusable idea still needs an outside proof.
- **Sequence is not cause:** "it sold X, and then the debt fell" implies X cleared the debt. Give the size of each move against the size of the change ("the sale explains only part of a ₹790 crore fall"). The checker cannot see this; read for it.
- **Lessons need researched proof:** each lesson's second brand (a dated number from its own filing) must already be in the brief. Without it the draft falls back to generic analogies (a restaurant, an airline), which is weaker than the channel. The research readiness check now flags a lessons beat with fewer than 2 ids.
- **Re-entry from the origin, not the crisis:** after the cold open (the lowest point), re-enter at the founding scene ("This is a story that dates back to 1997"), then walk forward to the crisis again with one dated scene per era.
- **A same-industry cautionary tale is the strongest third lesson:** the rival or peer that did the opposite and failed (here a cinema chain that grew on debt and became a bad loan).

### T2. Framework X-ray (teach a model, prove it on 3 cases, then the dark side)
**Examples (E):** #073 Labubu hype flywheel, #140 Duolingo Hook model, #108 Trump SAP framework, #123 BJP marketing, #094 Pulse candy, #174 Decathlon, #114 Meesho, #006 Tim Cook, #125 Blinkit, #161 second-order business.
**Measured beats (#073, 3,470 words):** stats plus a clip montage 0 to 9%; 3 questions with "most importantly" plus a promise ("by the end you will never fall for hype") 9 to 10%; sponsor 10 to 19%; the frame ("the flywheel of hype marketing") 20%; step 1 the spark with 3 cases (Labubu, Stanley, Prime) 21 to 30%; step 2 amplification with a cross-reference to another creator's insight 30 to 40%; step 3 scarcity 40 to 50%; step 4 the secondary craze 50 to 55%; step 5 cultural lock-in 55 to 61%; the turn "This sounds so fancy, right?... well, this is where" 61%; the dark side with data (Prime UK sales down about 70%) 61 to 72%; the counter-example (Air Jordan) 72 to 79%; a named theory (Social Identity Theory, Tajfel and Turner, 1979) 79 to 89%; verdict and moral ("hype fades, meaning stays") 89 to 98%.
**Writing instructions:**
1. Name the framework and its number of steps before the first step.
2. Prove every step with the main case plus 2 other brands (the same 3 brands across steps).
3. Each step ends with a takeaway sentence starting "So the takeaway for step N is...".
4. The turn at about 60% questions the framework itself.
5. Add the counter-example that survives, explained by a named academic theory with authors and year.
6. Verdict on the main case, then a moral line.
**Better than the channel:** say where the framework comes from (ours, a book, a paper); keep the sponsor numbers out of the proof.

### T3. Debate, steelman, verdict (genius or blunder)
**Examples (E):** #062 Tata Motors demerger, #095 One Nation One Election, #141 MSP, #038 delimitation, #031 honest politicians, #035 Vijay blueprint, #116 Ambani wedding, #187 Go First.
**Shape:** hook with the controversy, 3 to 4 questions, the basics, the strongest case for (named benefits with numbers), "the opposition says" (their strongest case with numbers), a worked example on each side, the verdict that separates intent from execution, or "you decide".
**Writing instructions:** steelman both sides with their own institutions' documents; one worked example per side (a ₹ example the viewer can follow); a referee table at the end; label opinion as opinion; for politics, end on a question. **Better than the channel:** #187 called Go First's bankruptcy a "genius strategy" and was overtaken by liquidation (NCLT, Jan 2025): add a "what would prove me wrong" line and a follow-up date.

### T4. Crisis explainer (news peg, mechanism, impact on India, what next)
**Examples (E):** #014 America's AI panic, #020 the AI capex gap, #084 recession, #194 SVB, #032 El Niño, #039 food crisis, #048 Iran war, #088 trade war.
**Shape:** a clip of the shock; "how did we get here"; one mechanism taught with a named everyday character (Dave's espresso machines for vendor financing, Mr Jackson's EMI); the numbered risks; how it hits India and the viewer's wallet; scenarios; an open close (lessons only 17% of the time).
**Writing instructions:** pick one everyday character and keep him through every mechanism; each risk gets a number with its source and date; India impact uses rupee examples (memory price spikes, EMI); end with what to watch (3 indicators) rather than a prediction.

### T5. Numbered diagnosis (the N traps, cracks or sins)
**Examples (E):** #010 Air India's 4 traps, #011 Chandra's 3 cracks, #044 France's 3 sins, #068 IndiGo's 3 traps, #109 Nike, #158 WeWork, #154 Byju's, #066 E20's 4 gaps, #102 Make in India's 5 problems.
**Shape:** the external shock first, the promise or plan, the named number of traps (each with one mechanism and one number), the attempted fix, and the verdict or lessons.
**Writing instructions:** say the count and the noun before trap 1 ("4 traps"); each trap: name, mechanism in plain words, one number, one comparison (Dubai hub, Lufthansa load factor); put the hardest trap last; the fix chapter tests whether the fix addresses each trap by name.

### T6. Historical saga to today (chronological with jumps)
**Examples (E):** #047 Iran and America, #045 Saudi power, #049 Japan, #065 Xi Jinping, #054 Venezuela, #076 and #122 the dollar, #086 BCCI, #101 and #198 nuclear India.
**Shape:** today's event, then "to understand this we have to go back to [year]", eras in order, each ending on a decision that caused the next, then back to today, then the root cause.
**Writing instructions:** a 2-source dated timeline before writing (history errors cluster here: the 1979 oil shock followed the Iranian revolution, not an Arab-Israeli war; Pokhran-II was missed by the CIA); one human scene per era (the Persepolis party, about $100M then); convert old money to today's rupees and show the formula; end with the root cause in one line.

### T7. Opportunity map (where to build or invest)
**Examples (E):** #051 Budget's 7 goldmines, #128 study-abroad gaps, #131 rooftop solar, #157 EVs, #193 millets, #181 chai franchise, #182 OCEN.
**Shape:** the market size, the problem or gap, the value chain or segment map, then each opportunity with its micro-template (the concept in simple words, who dominates, the budget or demand number, the companies or ways to join).
**Writing instructions:** keep the same micro-template for every opportunity; a unit-economics example for one (the household solar payback: ₹27,300 a year saved vs ₹1.72L net cost); end with risks; never a stock tip; "not investment advice".

### T8. Document teardown (IPO, budget, white paper, audit, manifesto)
**Examples (E):** #018 Zepto IPO, #026 SpaceX IPO, #104 Swiggy, #120 Hyundai, #115 and #090 budgets, #143 white paper, #129 black paper, #019 BMC CAG audit.
**Shape:** the hype, the strength stat, "we read N pages for you", the method signpost ("philosophy first, numbers next"), the business model in one example, metric primers each followed by a reading, peers on one definition, 3 to 4 red flags (including one line from the document), a balanced verdict and 3 numbers to track.
**Writing instructions:** quote the document's own line for every red flag, with page or section; one metric primer at a time (contribution per order, AOV), each immediately applied; peers on the same year and definition; the question stack can come late (median 51%), after the viewer has seen the document.
**Better than the channel:** draft terms are labelled draft; reread the final prospectus before publishing.

### T9. Map-led geopolitics with escalation scenarios
**Examples (E):** #002 Saudi and the Houthis ("starts and ends with this map"), #004 the Arctic, #053 Greenland, #152 the Red Sea, #162 Maldives, #126 IMEC, #148 Iran and Pakistan.
**Shape:** the shock; "this story starts and ends with this map"; the chokepoints and lifelines with distances; the timeline; the cost asymmetry maths (cheap drones vs costly interceptors); the old pact; the betrayal or shift; India's stake; 3 escalation scenarios.
**Writing instructions:** every map beat names the distance or share (26 km wide, 12% of trade) with its source; one maths problem per video; India's stake in rupees or share of imports; scenarios as a ladder (level 1, 2, 3) with a trigger for each.

### T10. Promise audit / scorecard
**Examples (E):** #150 BJP report card, #139 and #091 AAP, #153 Gujarat model, #188 Karnataka, #165 highways, #082 Digital India, #156 Article 370.
**Shape:** the claim, the method (categories, with a tracker document in the description), each promise checked with the government's data and a second source, a score per category, the other side, and the viewer's verdict.
**Writing instructions:** list the promises verbatim from the manifesto; for each, the status word (met, partly, not met, cannot verify) and the dataset; check rival states too (fairness); publish the tracker; never call a side the winner.

### T11. Control-country lessons (what India can learn)
**Examples (E):** #028 Switzerland, #055 Singapore's anti-corruption, #118 Germany's Mittelstand, #077 Malaysia's middle-income trap, #025 and #113 Britain, #160 Turkey, #070 China's debt.
**Shape:** the other country's surprising state, how it got there (3 to 4 decisions or sins), a comparison table with India on each decision, and 3 lessons or demands for India.
**Writing instructions:** compare like with like (per capita, PPP vs market rate said once); each decision gets one India number beside it; lessons are specific (a law, a ratio), not slogans.

### T12. Rivalry / business war
**Examples (E):** #059 Tesla vs Uber, #064 Musk vs Altman, #155 Gemini vs ChatGPT, #151 Coke vs Pepsi (Crystal Pepsi), #170 Jio vs Airtel, #196 Paytm vs PhonePe.
**Shape:** the giant's mockery or the market war; the two philosophies; each side's moves in turn; the decisive mistake; the scoreboard; the lesson.
**Writing instructions:** describe each side's philosophy in one sentence first; alternate the sides (move, counter-move); one decisive mistake with its date; a scoreboard with market share from one source.

### T13. Investigation / exposé (evidence, allegation, reply)
**Examples (E):** #016 medical seat mafia, #135 electoral bonds, #111 SEBI and Hindenburg, #137 Adani's recovery, #119 black money.
**Shape:** the victim's scene; the system explained; scam 1, 2, 3, each with the mechanism in 3 steps and the source (court, regulator, news report); the accused's reply; what would fix it.
**Writing instructions:** every allegation names its institution and date; quote the accused's reply; separate "proven", "alleged" and "reported"; never assign motive; the fix is a rule, not a person.

---

## How to beat Think School with any pattern
1. One value per number across the video, its cards and the house fact sheet.
2. Sources said on air for the hook number, the red flag and every allegation.
3. Toy models reconciled with the real total, or labelled illustrative.
4. Superlatives only with the ranking body and year.
5. A pattern rotation log in the script header, so the channel never feels formulaic.

# Think School script method: the measured v2 norms (kept in full)

This is the v2 account skill, carried into the repo unchanged in substance (dashes converted to words, frontmatter removed). Its numbers are medians and shares measured across all 199 case-study videos (45 features each). The v3 `SKILL.md` is the run book; read this file when the run book points to a section here.

# Case Study Script Writer (v2)

Writes a complete, shoot-ready **10 to 20 minute long-form case-study script** from a research dossier, in the storytelling pattern reverse-engineered from **all 199 case-study videos**. Each video was tagged on 45 features and the patterns were measured statistically. The norms below are medians and shares from that corpus, weighted toward the newest (2026) style.

It copies **structure, pacing and craft**, never anyone's words. Every line is written fresh, and the script carries **our own channel identity** (Codebasics by default), not another creator's name, sign-off or branding.

---

## 0. Inputs

| Input | Rule |
|---|---|
| Research dossier | Required, from `thinkschool-research`. If the user gives only a topic, run that skill first. **Never invent numbers.** Every figure must exist in the dossier's number ledger. |
| Family + format + mood | From the dossier Snapshot. Families: A Builder Legend, B Business X-Ray, C Citizen Audit, D World Shock. |
| Length | 10, 15, 18 (default) or 20 minutes. Speaking pace ≈ 173 words/minute. |
| Sponsor | Optional. If none is given, insert a `[SPONSOR SLOT]` of the right length with a suggested topic bridge. |
| Presenter | Default: Codebasics host. Use the presenter's name only inside voiced viewer objections ("[Name], but isn't…?"). |

---

## 1. Output format

Deliver in this order, with no preamble and no commentary apart from the trace table:

1. **5 hook options**: five different hook engines (Section 5), each 3 to 5 lines, each naming the paradox it uses. Lead with the top engines for the family.
2. **3 title options**: `[Name + money/number + one strong CAPS word] | [How/Why …?]`. Every claim must be backed by the dossier.
3. **The script (Version A)**: labelled BEATS with timestamps, e.g. `[00:00] COLD OPEN`, `[00:40] HOOK`, `[01:30] QUESTION STACK`, `[02:00] SPONSOR`, `[03:20] RE-ENTRY`, `[03:30] BASICS`, `[06:00] CHAPTER 1: …`, `[15:10] SUMMARY + LESSONS`, `[17:40] SIGN-OFF`. Cue tags go on their own lines:
   - `[SOT: type | speaker, title | outlet, date | 4 to 12s | confirms: … | verified/candidate]` real clips
   - `[RE-ENACTMENT: label on screen: "Dramatisation"]` acted lines (1 to 2 max)
   - `[VISUAL: chart/map/table: what it shows: ledger IDs]`
   - `[ON-SCREEN TEXT: …]` numbered labels, running maths, example name cards
   - `[MUSIC STING]` at reveals and before the sponsor
4. **Version B**: a second full script with a different hook engine and chapter order in the same family (or the dossier's alternative format). For targets over 15 minutes, deliver Version A first and write Version B only after A is reviewed (scripts are reviewed one at a time).
5. **Fact trace table**: every number → ledger ID → source.
6. **Stats line**: words, runtime, clips, visuals, twists, worked examples, analogies, scenes, objections.

Deliver long scripts as a file (Markdown by default, `.docx` if asked).

---

## 2. Family playbook (choose by the dossier's family)

The corpus has **one master template** (Section 3). The families change the mood, the emotional peak, the chapter logic and the ending.

| | **A. Builder Legend** | **B. Business X-Ray** | **C. Citizen Audit** | **D. World Shock** |
|---|---|---|---|---|
| Formats | Rise, Comeback, Rise-and-Fall, some Genius-Move | Genius-Move, IPO/Doc Teardown, Rivalry | Policy, Scorecard, Paradox, Opportunity Map, Indian Crisis | Geopolitics, Fall of nations, global Crisis, Tech threats |
| Mood | story, film-like | analyst, numbers-first | analyst, civic, sharp | analyst, tense, map-led |
| Emotional peak | admiration, pride | admiration, awe | outrage, fear | fear, awe, outrage |
| Top hook engines | underdog, dated comeback, humiliation→revenge, impossible combination | impossible combination, genius-or-blunder, surface-vs-real, one tiny number | news explainer, surface-vs-real, promise audit, warning, rich-yet-broken | surface-vs-real, fall from glory, news explainer, warning, betrayal, distant threat |
| Questions | 3; last = lessons | 4; last = lessons or verdict ("should you invest?") | 4; last = India / what you can do / verdict | 3 to 4; last = India impact / where this is heading |
| Re-entry after sponsor | "This story goes back to [year]…" (67%) | "To understand X, first understand Y" / basics (81%) | "To understand…" / "let's start from the basics" (65%) | "goes back to [year]" or "it starts with this map" |
| Chapter logic | chronological: origin → contrarian moves → setbacks → scale | model decode: metric primer → reading 1 → reading 2 vs rivals → risks | criteria/reasons: promise → gaps → evidence → other side → fix | map → origin → mechanism → escalation → scenarios |
| Twist mix | hidden noun, reversal, **contrarian hero** | hidden noun, reversal, myth-bust | reversal, **myth-bust**, escalation, document red flag | reversal, **escalation**, **villain reveal**, historical rhyme |
| Scenes | 2 to 3 | 1 | 0 to 1 | 1 to 2 |
| Other side | brief: 1 to 2 fair criticisms | concessions in chapters + risks block for IPOs | concessions + a full block (both sides) | concessions; scenarios do the balancing |
| India angle | woven in (or none) | woven in (or none) | throughout, often its own section | woven in or a section on impact |
| Summary line before ending | yes (71%) | often (57%) | sometimes (38%) | sometimes (39%) |
| Ending | 3 lessons (73%) | 3 lessons, recap, investor verdict | 3 demands, "you decide", opportunity list, single moral | 3 lessons for India, single moral/zoom-out law, wait-and-watch hope, fork |
| Comment prompt | rarely | rarely | often (pick a side, insider testimony) | rarely |
| Typical length | ~21 min | ~20 min | ~19 min | ~18 min |
| Numbers per minute | ~3.7 | ~4.9 | ~4.5 | ~3.9 |

---

## 3. Master skeleton (all families)

| Beat | Position | What it must do |
|---|---|---|
| COLD OPEN | 0 to 3% | Newer style: open on clips, not on yourself. News clips (40% of recent videos), the protagonist's own words (20%), or a dated scene ("The year is…", 11%). The host's first line comes within 10 seconds. A formal address line is optional. Never open with a channel intro. |
| HOOK / PARADOX | 3 to 10% | Two numbers that should not both be true (78% of videos), escalated with 3 to 5 stacked facts. Pure news explainers may skip the paradox and open on the event's stakes. |
| REFRAME | ~8% | About half the videos: "Most people think X. The real story is Y." |
| STAKES | ~9% | Why it matters for India or for you (61% put an India stake in the hook; Audits 90%). |
| TEASER (optional) | before questions | 14%: "what I found shocked me" / a time skip / a hidden-noun tease. |
| QUESTION STACK | ~11% | "The question is," + 3 or 4 questions (median 3; Audit and X-Ray 4). Last one flagged "and most importantly". They become the chapters. |
| SPONSOR | 12 to 21% | 87% have one, placed right after the stack. About 80 seconds, labelled. |
| RE-ENTRY | ~21% | One line, by family (Section 2). |
| SETUP | 21 to 33% | A basics primer (one concept, one worked example) and/or dated history. |
| CORE CHAPTERS | 33 to 87% | **Median 5 chapters (range 4 to 6).** Twists at ~30%, ~50%, ~65 to 75%, plus a late catch. Scenes at the emotional peaks. |
| OTHER SIDE | inside chapters or 80 to 92% | By family (Section 2). |
| SUMMARY LINE | 85 to 95% | "That is how [X], by A, by B and most importantly by C, became/lost…", restating the paradox as solved. |
| ENDING | ~87 to 96% | By family (Section 2 and Section 11). |
| SIGN-OFF | last 2 to 4% | Our fixed sign-off. |

Runtime share: hook ≈ 12% · sponsor ≈ 9% · setup ≈ 12% · core ≈ 53% · ending ≈ 13%.

---

## 4. Word budgets

| Beat | 10 min (~1,700) | 15 min (~2,600) | 18 min (~3,100, default) | 20 min (~3,450) |
|---|---|---|---|---|
| Cold open | 60 to 80 | 90 to 130 | 110 to 140 | 120 to 160 |
| Hook + escalation + reframe + stakes | 130 to 190 | 180 to 250 | 200 to 260 | 220 to 280 |
| Teaser (optional) |: | 30 to 50 | 30 to 60 | 40 to 70 |
| Question stack (+ effort line) | 40 to 60 | 60 to 80 | 70 to 90 | 70 to 100 |
| Sponsor | 150 to 180 | 220 to 260 | 260 to 300 | 300 to 340 |
| Re-entry + setup | 180 to 220 | 280 to 340 | 320 to 380 | 360 to 420 |
| Chapters | 3 to 4 × 200 to 280 | 4 to 5 × 250 to 330 | 5 × 280 to 340 | 5 to 6 × 280 to 340 |
| Other side / risks / scenarios | 60 to 100 | 120 to 180 | 150 to 220 | 180 to 240 |
| Summary line | 20 to 40 | 30 to 50 | 40 to 60 | 40 to 60 |
| Ending (lessons / demands / scenarios) | 150 to 200 | 220 to 280 | 240 to 300 | 260 to 320 |
| Comment + sign-off | 40 to 60 | 50 to 80 | 60 to 90 | 70 to 100 |

With no sponsor, add those words to the core and let the hook run to about 20%. Tech/Science topics may give up to 40% of runtime to a 3 to 6-step concept chain, with a check-in after each step and one honest line that it is simplified.

---

## 5. Hook engines (measured frequency across 199 videos)

Every hook needs one number pair (or a sharp event) and, usually, one India/you stake. Rhythm: 2 to 4 long evidence sentences stacked with "and / on top of that / in fact", then a 3 to 8-word landing line.

| Engine | Share | Family | Shape |
|---|---|---|---|
| Surface vs real story | 14% | C, D, B | trending event → "most people are asking the wrong question" → name the deeper system or villain with a coined label |
| News explainer | 11% | C, D | the event + clips → the stakes in numbers → "what's really going on?" |
| Underdog without resources | 11% | A | the incumbent's arsenal → "no money, no experience, no backing" → "and yet" → today's scale |
| Impossible combination | 10% | A, B | scale of need or price → "imagine paying ₹X…" → someone did it far cheaper and still profitably → "how is that even possible?" |
| Fall from glory | 7% | D, Rise-and-fall | today in three grim numbers → "here's why that's shocking" → the golden past in money images |
| Warning | 6% | C, D | an authority's alarm → "people called it crazy until…" → a threshold India is crossing |
| Promise audit | 6% | C | the launch promise → the official success claim → 3 lived-reality images with numbers |
| Dated comeback | 6% | A | "The year is [YEAR] and [X] is dying" → humiliating numbers → one bet → today it beats the rival |
| Genius or blunder | 6% | B, C | the event and valuation → optimists' 3 numbers vs sceptics' 3 → "so which is it?" |
| Rich yet broken | 4% | C | abundance stat → failure stat → "we should look like [Singapore], right?" → deflation |
| Humiliation → revenge | 3% | A | the giant mocks the hero (sourced) → "little did they know" → the reversal number |
| Distant threat, Indian consequence | 3% | D | "nobody is telling you about…" → a map → last time's Indian toll → "it's forming again" |
| Personal doorway | 3% | B, C | a short host anecdote → the industry numbers → the insight |
| Betrayal by an ally | 2% | D | the moment the friend turned → rewind to the ledger of favours → "why turn now?" |
| Also: strange object, late name reveal, one tiny number, small act → big shock, same-day contradiction, hypocrisy audit, twin starts / foreign mirror | rare |: | use when the dossier's hook ingredients fit |

Optional add-ons: the subject's own voice first; a delayed name reveal; a quick quiz to the viewer before the reveal; the host's own wrong first reaction; a voiced sceptic answered with a number.

---

## 6. Question-stack templates

Intro: "The question is," or "we need to answer [three/four] questions". Q1 restates the paradox as how/why; Q2 digs into the hidden mechanism or secret; Q3/Q4 cover consequence, lessons, India or you, flagged "and most importantly". Answer them **in order** as chapters. Mid-body answers may raise new questions ("this still doesn't explain…"). The ending answers the last question unless it is a cliffhanger.

| Format | Q1 | Q2 | Q3 (+Q4) |
|---|---|---|---|
| RISE | How did [weak SUBJECT] become [dominant] despite [obstacle]? | What did [founder] see that [giant] never did? | What lessons must we learn? |
| COMEBACK | How did [SUBJECT] go from [nadir] to [today]? | What single decision turned it? | Lessons from this comeback |
| GENIUS-MOVE | How does [SUBJECT] make money doing [impossible thing]? | What exactly is the model? | Can others copy it? + Lessons |
| IPO / TEARDOWN | How did a [N]-year-old company reach [valuation]? | Is there any version of the maths where one [unit] makes money? | Hidden risks? + Should you invest or stay away? |
| RIVALRY | How did [challenger] beat [king] in [N] years? | What was the winning strategy? | How did [king] lose despite [resources]? + Lessons |
| POLICY | What exactly is [POLICY] and how will it work? | Will it deliver [benefit] or is it a gimmick? | Why do critics fear it? + Masterstroke or disaster? |
| SCORECARD | What was promised? | How much was delivered? | Better or worse than [predecessor]? + What should citizens demand? |
| PARADOX | Why does [rich SUBJECT] still [fail]? | What exactly is broken? | Who fixed this elsewhere? + What must India do? |
| OPPORTUNITY | Why is [sector] the next big thing? | What has [government/leader] done to make it real? | Risks? + Where are the opportunities for people like you and me? |
| CRISIS | What exactly is happening at [SUBJECT]? | Why can't it be fixed easily? | What does it mean for you / India? |
| GEOPOLITICS | What is really happening in [REGION]? | Why is [place/object] so important? | Why now? + How will it hit India? |
| FALL | How did a rich [SUBJECT] become [broken]? | What exactly went wrong? | What must India learn? |

---

## 7. Chapter plans (% of runtime, sponsor included)

**A. BUILDER LEGEND: RISE**: cold open on mockery or present dominance (0 to 3) · then-vs-now contrast (3 to 8) · payoff teaser (8 to 10) · questions (10 to 11) · sponsor (11 to 21) · origin: why everyone called it impossible (21 to 28) · contrarian first move + primer (28 to 40) · first win (40 to 45) · twist: crisis or giants invade (45 to 55) · second game-changing insight (55 to 70) · scale engine; rivals copy (70 to 82) · payoff numbers + summary line (82 to 87) · 3 lessons (87 to 96) · sign-off.

**A. COMEBACK**: darkest year (0 to 4) · humiliation/villain scene (4 to 8) · time-skip teaser + payoff numbers (8 to 13) · questions (13 to 15) · sponsor (15 to 24) · why it was failing (myth-bust) (24 to 37) · hidden-noun reveal: what the saviour saw (37 to 45) · turnaround moves 1 to 3 with a mid-way setback and a contrarian response (45 to 78) · payoff (78 to 84) · lessons (84 to 96).

**A. RISE-AND-FALL**: peak vs now (0 to 8) · questions (8 to 10) · sponsor · reasons for the rise (usually 4, chronological) · the turn · reasons for the fall (usually 3, each a cause→effect chain) · villain or own goal · 3 lessons.

**B. GENIUS-MOVE**: impossible result (0 to 4) · paradox (4 to 8) · questions (8 to 12) · sponsor (12 to 21) · origin problem + primer (21 to 30) · first proof under pressure (30 to 50) · sceptic objection: "anyone could do this" (50 to 55) · structural decode with one running example (55 to 80) · flywheel / "it gets wilder" (80 to 86) · summary line · lessons + action exercise.

**B. IPO / TEARDOWN**: hype clips (0 to 3) · strength stat (3 to 5) · hidden-risk tease + "we read N pages for you" (5 to 6) · questions (6 to 8) · disclaimer (8 to 9) · sponsor (9 to 15) · method signpost: philosophy first, numbers next (15 to 17) · history/philosophy (17 to 45) · metric primer + reading 1 (45 to 70) · metric primer + reading 2 vs rivals (70 to 87) · 3 risks incl. a "won't the money fix it? Wrong." beat (87 to 96) · balanced verdict + 3 metrics to track.

**B. RIVALRY**: giant mocks underdog (0 to 4) · number contrast (4 to 8) · flip payoff (8 to 10) · questions · sponsor · underdog's broken past (21 to 35) · the giant's blind spot (35 to 55) · counter-moves (55 to 78) · the giant's reaction (78 to 85) · payoff · lessons.

**C. POLICY**: event clips (0 to 4) · intent and promised benefits (4 to 9) · questions (9 to 12) · sponsor · basics primer (21 to 30) · gaps 1 to 3, each with official evidence and a fake fix (30 to 75) · the other side: the government's/critics' strongest case (75 to 85) · a country that did it well (85 to 90) · verdict separating intent from execution + demands or "you decide".

**C. SCORECARD**: trigger event · verdict-tease paradox · questions · sponsor · "what good looks like" framework · criteria 1 to 5 (~11% each): number → benchmark → mini-verdict · "put together" summary · final grade + who should care · "score it yourself" prompt.

**C. PARADOX**: mystery/myth (0 to 3) · paradox stated twice (3 to 10) · questions incl. India (10 to 13) · sponsor · "poor by design" reframe + primer · the leaks 1 to 3 · curse twist · how [peer country] solved it · India mirror · demands or lessons.

**C. OPPORTUNITY MAP**: India pride vs shame contrast · hidden-asset teaser · stakes · questions · sponsor · myth-bust primer · the plan + mechanism · "problem solved?" fake fix · barriers 1 to 2 · reassurance · where to play: sectors, schemes, companies to study.

**D. GEOPOLITICS**: leader quote / news clips (0 to 4) · paradox: weak beats strong, wasteland coveted, ally betrays (4 to 9) · questions (9 to 11) · sponsor · "it starts with this map" (22 to 32) · origin of the relationship (32 to 45) · mechanism: routes, money, distances (45 to 60) · escalation / villain reveal (60 to 72) · historical rhyme or "here's our theory" (72 to 82) · scenario ladder with India impact (82 to 90) · zoom-out principle (90 to 96).

**D. FALL (nations)**: past glory (0 to 3) · present collapse stats (3 to 6) · reframe: not X but N decisions (6 to 8) · questions · sponsor · decision 1 + primer · escalation stack · decision 2: mechanism + case · fake fix → doom loop · decision 3: an own goal · current fallout · lessons for India.

**D. CRISIS / TECH**: news clips · loss escalation · contradiction · questions incl. "what this means for you" · sponsor · mechanism primer or concept chain · cause 1 · "it gets worse": cause 2 · hidden document / twist · historical rhyme · the other side · scenarios + India/you.

---

## 8. Inside one chapter (250 to 400 words)

1. **Open** (20 to 50 words): a handoff question, a numbered label, a "but here's where…" pivot, a time-jump ("By this time, three big things had changed…"), or a **"they tried" fake fix** ("So why not just X? Well, they tried.").
2. **Model** (60 to 150): a worked example ("imagine you…" or "say a company called X") or a running analogy, with round numbers.
3. **Real mapping** (60 to 120): "Now scale this up": 2 to 4 real figures and one anchor comparison. Point at a visual.
4. **Turn** (20 to 60): a "Do you realize…" consequence line, an escalation, or a reversal.
5. **Close** (20 to 40): a one-line takeaway ("This is the reason why…" / "That is how…" / "This is gap number two"), then the question that opens the next chapter.

**Across the video, not in every chapter:** about 3 spoken numbered lists ("firstly… secondly… last and most importantly…"), 2 to 4 quick concessions to the other side where fair, and 1 to 2 SCENE beats.

**SCENE beat:** a dated moment told like a film: date and time, place, crowd size, objects with counts, what was said (sourced), and the cost in today's rupees. Stack 4 to 6 concrete details in short sentences, then turn to the viewer: "Now put yourself in [person]'s place." Then cut to the consequence.

**Countries and companies as characters** (0 to 1 per video; about 1 in recent videos): a country or company "speaks" one casual Indian-English line to make its position obvious. It is obviously imagined narration, never put in a real person's mouth and never presented as a quote.

---

## 9. The explanation engine (measured norms)

**Teaching one idea, in order:**
1. Pin it to one word.
2. Promise it will be simple.
3. Give a worked example or an everyday analogy.
4. Describe the plain action, then name it: "This is called [term]."
5. Scale up to the real volume.
6. Give the real figure.
7. Compare it with a benchmark.
8. Give the so-what: "Do you realize…" → "X isn't A, it's B."
9. If it was dense, add a comprehension check.

**Worked examples** (median 2 per video):
- **Default: second person.** "Imagine you run a small shop…", "Let's say you earn ₹50,000 a month…". Used in 60% of videos.
- **Placeholder company:** "say a company called X", "a small factory", "a chai stall". Used in 32%.
- **Named Indian person** (first name + job + city): only 13%, mostly for policy, finance and business-model mechanics in analyst videos.
- **Rare spice:** "Mr + surname" for officials, a channel-branded fake company, celebrities as placeholder investors, Western names only for US mechanisms.
- Always label toy numbers as a simple example.

**Running example:** set up one example, number or chart early and **pay it off later** ("Remember the shop? Now watch what happens when…"; "remember this chart from the start?"). Strong videos do this at least once.

**Analogies: median 2 per video** (1 to 3; up to 4 in tech explainers). Use everyday Indian life (chai stalls, kirana vs 10-minute apps, FDs and EMIs, housing societies, a leaking roof, an Activa vs a goods train, IPL). One long analogy carried through a chapter beats several small ones. At most one fresh "X of Y" shorthand made for the topic ("the Zerodha of [sector]").

**Numbers as spoken:**
- About 4 per minute (Builder ~3.7, X-Ray ~4.9).
- Lakh/crore for India; dollars with a crore bridge abroad.
- **Anchor every big number within 1 to 2 sentences**: per day / per order / per family; X times; GDP of countries combined; N times a famous Indian company's profit; population equivalents; a ladder ending on the subject.
- Round numbers in examples; precise ones for real data.
- Say the maths aloud ("into", "divided by", "minus", "equal to").
- "just / only" before small numbers; "a staggering / massive" before big ones.
- Repeat the most shocking figure once.
- Never let two values of the same figure appear.

---

## 10. Pacing, twists and audience pulse (measured)

**Twists:** median 3 per video; 4+ in 2026 and in Builder stories. Place them at ~30% (the obvious fix fails / first success crashes), ~50% (escalation), ~65 to 80% (big reversal, villain or hidden-noun reveal, or contrarian hero move: the emotional peak) and ~85 to 92% (late catch).

Most common twist types:
- reversal (63% of videos)
- hidden-noun reveal (61%)
- escalation (50%)
- myth-bust (40%)
- villain reveal (24%)
- contrarian hero (23%)
- fake fix (22%)
- document red flag (11%)
- historical rhyme (10%)

**Other recurring moves worth using:**
- **Concede, then flip:** argue one side fairly, then "No, no, no."
- **Fake ending:** "I thought the story ended here…"
- **Viewer quiz** before a reveal.
- **Lesson planted mid-story** and repeated at the end.
- **Honest admission on air** when something couldn't be verified.
- **Callbacks to our own earlier videos.**

**Per-video counts to hit (medians):**

| Device | Median | Where it goes |
|---|---|---|
| Voiced viewer objections ("Now you might say, bro…") | 2 | 40 to 70% |
| Comprehension checks ("If this is very, very clear, let's move on") | 3 | after each primer |
| Visual cues ("Look at this chart") | 3 (2 to 5) | one every 3 to 5 minutes |
| Sources named on air | 2 to 3 | at every allegation and contested figure |
| Scenes | 1 (Builder 2 to 3) | emotional peaks |
| Numbered lists | 3 | in the chapters |

**Re-hook cadence:** a small re-hook every 40 to 60 seconds; a major question or twist every 1.5 to 2.5 minutes. Never go 3 to 4 minutes without one.

**Emotional peak by family:** Builder → admiration/pride at the contrarian win; X-Ray → awe at the model; Audit → outrage at the gap; World Shock → fear at the escalation.

---

## 11. Endings (by family, measured)

**Summary line first** (50% overall; 71% of Builder stories): "That is how [subject], by [A], by [B] and most importantly by [C], [became/lost] [outcome]." Reuse the cold-open image if possible.

**Ending types:**

| Ending | Share | Best for |
|---|---|---|
| 3 lessons | 39% | Builder (73%), X-Ray, Fall, Rivalry |
| Single moral / zoom-out law ("when you step back, this isn't about X, it's about Y") | 9% | World Shock, Paradox; rising in 2026 |
| Open question / "you decide" with both sides | 9% | Policy, politics |
| Recap verdict | 8% | Scorecard, X-Ray |
| Wait-and-watch hope | 7% | World Shock, Crisis, Tech |
| 3 demands to government | 7% | Citizen Audit |
| Opportunity list (where to play) | 5% | Opportunity Map, Budget |
| Fork ("only two things can happen…") | 5% | Crisis, Teardown, Geopolitics |
| Investor verdict (not advice + 3 metrics to track) | 3% | IPO |
| Inspirational (end on the protagonist's real clip) | 3% | Builder tributes |
| Series cliffhanger ("Part 2 will answer the last question") | rare | only when announced |

**Lesson anatomy** (each 60 to 110 words, three of them, the third "last and most importantly"):
1. A fresh maxim: antithesis, good-vs-great, simile, "X isn't A, it's B", "never confuse A with B", proportionality, "advantage is a deadline, not destiny", system-over-hero.
2. "In this case, …": tie it to one story moment.
3. One outside proof: another brand, country or era.
4. A viewer action: a self-audit question or a concrete step.

**Comment prompt** (25% of videos; Citizen Audit 43%): use it when the topic is debatable. Types: pick a side, insider testimony ("if you live in [city], what's the mood?"), philosophical, topic request, homework.

**Fixed sign-off (our own, identical every video, about 40 to 50 words):** comment question if used → "If this changed how you see [topic], send it to one friend who should watch it" → subscribe to Codebasics for deep dives on business, money and tech → "See you in the next case study." Never borrow another creator's sign-off wording or order, and don't repeat the sponsor after the sign-off.

---

## 12. Voice rules

- **Indian English**, simple words, spoken rhythm: lakh/crore, "isn't it?", "right?", "itself", "-ji" in imagined dialogue, Hindi words dropped in naturally (kirana, babus, jugaad). At most one imagined Hinglish line at a time. Light Hinglish markers (arre, yaar) only where they fit.
- **Sentences:** about 15 words on average. After a long build-up (25+ words), land a 2 to 6-word punch, roughly every 6 to 7 sentences. About 1 in 3 sentences starts with So / Now / And / But.
- **One rhetorical question a minute**, answered in the next sentence starting with "Well,".
- **Energy words** (absolutely, massive, crazy, shocking, legendary, superpower) roughly every 40 to 60 seconds, always next to a number or a vivid image. Double for emphasis ("very, very important") once every 6 to 8 minutes.
- **Sarcasm at institutions and the powerful, never at viewers.** Blame systems, not individuals, unless a court, agency or audit says otherwise.
- **Identity tag before a personal opinion** ("As a founder, this hurt to read.").
- **Sources on air:** name the source for every allegation and every contested or surprising figure. Links go in the description. Hedge unverified claims with "reportedly", "if this report is true", "the company denies this".
- **Short generic connectives you may use** (don't overuse any): "The question is", "But you know what?", "And this is where", "Do you realize", "Look at this", "Long story short", "For those who don't know", "I repeat", "Simple, right? Wrong.", "If this is very, very clear, let's move on", "This story goes back to…". Everything else is written fresh.

**Calibration (flat → target voice, original examples):**
- Flat: "The town has a large budget but poor roads." → Target: "Riverbend has ₹900 crore sitting in fixed deposits. Nine hundred crore. And yet, one rain and your car needs a mechanic. So is Riverbend poor? Not at all. It's a rich town with poor-town problems."
- Flat: "Raising prices would not solve the problem due to competition." → Target: "Simple solution, right? Charge more. Wrong. The moment this lamp costs ₹50 extra, the customer opens another app and buys the next one in thirty seconds."
- Flat: "Small suppliers struggle when payments are delayed." → Target: "Imagine you run a small pickle unit. You spend ₹2 lakh on mangoes every month, but your buyer pays you after 45 days. So on paper you're profitable. In real life you're broke."
- Flat: "The ferry company expanded and then went bankrupt." → Target: "In three years the ferry company added twelve routes, bought four boats, signed two airport tie-ups and hired a film star for its ads. Then the diesel bill arrived. Game over."
- Flat: "Some believe the scheme failed." → Target: "Everyone is calling this scheme a flop. The idea was fine. The paperwork killed it. And that is a very different problem to fix."
- Flat: "Critics may argue the delay is normal." → Target: "Now you might say, bro, 19 days is how business works. Fair. But let me show you what those 19 days do to a small seller, and then you tell me."

---

## 13. Sponsor block (if used)
- Right after the question stack (87% of videos), about 80 seconds, about 9% of runtime.
- **Always labelled** ("This video is supported by…" / "Before we move on, a quick word from our sponsor"). Indian ad rules require disclosure.
- Best bridge: tie it to the topic (growing in 2026), a research-process line, or a one-line personal story.
- Inside: pain number → "that's exactly where [product] comes in" → 3 to 5 features → "the best part is" offer → link in the description.
- Return with the family's re-entry line.

---

## 14. Clips and visuals
- 8 to 12 clip slots for 15 to 20 minutes (6 to 8 for 10). About half in the first 2 minutes; 2 to 4 clusters in the body (scene-setter, twist, the protagonist's entrance, a crisis); 0 to 1 in the ending.
- **Seam rule:** the host line ends on a full claim → the clip repeats or completes it → the next host line adds a new number, twist or question. Never recap a clip.
- Best Builder opener: a short line in the protagonist's own voice that states the conflict, then 2 to 3 doubter bites, then the reversal.
- Every clip must be in the dossier's clip list, marked verified or candidate. Host lines must still work if a candidate clip can't be found. Never present an invented quote as footage; tag dramatisations.
- Use field material (vox pops, interviews) only if the team actually gathered it, and admit the sample size.
- Every "Look at this" points to a `[VISUAL]` with ledger IDs.

---

## 15. Final checks
- [ ] Family playbook followed: mood, emotional peak, chapter logic and ending match the family.
- [ ] Hook from the family's top engines; paradox (or event stakes) within 60 to 90 seconds; India/you stake where real.
- [ ] 3 to 4 questions; chapters answer them in order; the ending answers the last one.
- [ ] Word count within budget; runtime stated.
- [ ] ~5 chapters; ~3 twists (4 for Builder/2026 style) at the right positions; re-hook every 40 to 60 seconds.
- [ ] ~2 worked examples, mostly "imagine you…" or a placeholder company; ~2 analogies; one running example paid off later.
- [ ] Every big number anchored and in the ledger; no conflicting values.
- [ ] ~2 voiced objections, ~3 comprehension checks, ~3 visual cues, 2 to 3 sources named on air.
- [ ] Scenes to the family norm; ~3 numbered lists across the video.
- [ ] Other side and India angle at the family's depth; nothing forced.
- [ ] Summary line (if the family uses one) + the family's ending + optional comment prompt + fixed sign-off.
- [ ] Sponsor labelled; clips real; re-enactments flagged; titles pass the claim check.
- [ ] No sentence copied from any existing video; no other creator's name, branding or sign-off.

## 16. Don'ts
- Don't open with a channel intro or "in today's video".
- Don't force a named persona, a pile of analogies, an India section or a counterpoint block where the family doesn't use one.
- Don't leave a term undefined or a big number unanchored.
- Don't stack two dense concepts without an example or a check-in between them.
- Don't read long quotes; real voices come through clips.
- Don't run a joke longer than a line or two; no real profanity.
- Don't state a contested political verdict as settled.
- Don't end a chapter without a takeaway line or the next question.
- Don't leave the hook's image or number unpaid at the end.
- Don't invent facts. If the dossier lacks something a beat needs, write `[RESEARCH NEEDED: …]` and keep going.

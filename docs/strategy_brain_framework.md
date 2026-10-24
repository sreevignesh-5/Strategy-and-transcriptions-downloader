# Channel Strategy Brain: the analysis framework (v1, 24 Oct 2026)

**What this is.** The design for a universal "strategy brain" skill. Give it the transcripts of any channel (plus any metadata you have) and it decodes, lens by lens, *what the channel does, how it does it, and why it wins*, then explains it so a 10-year-old understands. The same framework then produces three things per channel: a **Mission page** (HTML), a **Research skill** and a **Scripting skill**.

**What it was built from (all in this repo).**
- NukeIt: 68 reels read line by line, 12 long-form transcripts, metadata for 13 long-form videos and 154 Shorts (`channels/nukeit/`), the scripting playbook (`channels/nukeit/playbook/nukeit_scripting_playbook.md`) and the topic method (`channels/nukeit/playbook/topic_selection_method.md`).
- Epaphra: 41 long-form case-study transcripts and the 9 batches of per-video decode cards (`channels/epaphraa/research/strategy_decode/cards/`), plus the 106-video classification (`channels/epaphraa/data/longform_all_106_classified.tsv`) and `video_meta.json`.
- Think School: 199 transcripts, `channels/thinkschool/findings.md` and the user's own `channels/thinkschool/research_engine/Case_Study_Machine.html` ("45 things checked in each"). That page is the depth bar: every pattern is a counted share of videos, not an opinion.

**How to read the tags in this file.**
- **E (EVIDENCE):** in a transcript or a data file in this repo, with numbers.
- **I (INFERENCE):** my reading of the evidence. It can be wrong.
- **X (EXTERNAL):** general platform knowledge or a fact from outside the repo. Check it before quoting it in a deliverable.
- Quotes are short Tanglish snippets with timestamps, copied from `transcripts/longform_tanglish/`. Lines tagged `[unclear]` are never quoted. Numbers tagged `[?]` are treated as uncertain.

---

## Contents

1. Who the strategist is (the 12-seat expert panel)
2. The 15 ground rules of evidence
3. Inputs: what to collect, and what each level of data unlocks
4. The pipeline: 8 passes and the 5-round improvement loop
5. The lens checklist (30 lenses in 6 layers)
6. The measurement kit (what to count, and how)
7. The scoring rubric
8. The "explain it to a 10-year-old" rules and glossary
9. Output templates (decode card, Mission page, Research skill, Scripting skill, Strategy brain skill)
10. Red flags of shallow analysis, and the quality gates
11. Calibration: the framework applied to NukeIt and Epaphra
12. Known gaps and data to collect next

---

## 1. Who the strategist is: the 12-seat expert panel

The skill should not think like one person. It should run every channel past a panel of 12 specialists, each with one killer question. A finding is strong when two or more seats agree on it from different evidence.

| # | Seat | Their one killer question | What they catch that others miss |
|---|---|---|---|
| 1 | **YouTube growth strategist** | "Why would a stranger click this, and why would YouTube show it to the next stranger?" | Packaging, browse vs search vs suggested traffic, session time, series |
| 2 | **Instagram / Shorts native** | "What does line 1 make my thumb do?" | First 3 seconds, sends and shares, loop and rewatch, platform differences |
| 3 | **TV producer** | "Where are the act breaks, and why does nobody change the channel at the ad?" | Cold opens, act structure, re-hooks before breaks, sponsor placement |
| 4 | **News editor / journalist** | "Why this story, why now, why us?" | News values (timeliness, proximity, prominence, conflict, impact, human interest, novelty), peg timing, sourcing |
| 5 | **Advertising creative director** | "What is the single-minded proposition, and what are the brand codes?" | Positioning, signature phrases, distinctive assets, one-line promise |
| 6 | **Behavioural psychologist** | "Which mental shortcut is being pulled, and is it honest?" | Curiosity gap, loss aversion, contrast, social proof, identity, persuasion ethics |
| 7 | **Storyteller / screenwriter** | "What does the hero want, what stops them, what changes?" | Beats, open loops, held-back reveals, payoff, bookends, callbacks |
| 8 | **Teacher / explainer** | "Could a 10-year-old repeat the main idea after one watch?" | Analogies, toy models, number framing, chunking, cognitive load |
| 9 | **Data analyst** | "Compared to what? Is the gap bigger than the noise?" | Baselines, small samples, confounds, reposts, age of video |
| 10 | **Cultural anthropologist** | "Which shared memory, phrase or object is doing the work here?" | Language mix, cinema and cricket codes, family dynamics, regional pride |
| 11 | **Business analyst** | "How does this channel make money, and what does that make it do?" | Sponsors, affiliates, founder agenda, format economics |
| 12 | **Lawyer / trust and safety** | "What could get this channel sued, demonetised, or distrusted?" | Investment advice, defamation, ad disclosure, misinformation, sensitive topics |

**How the panel is used:** after the per-video cards are done (Pass 2), every lens in section 5 names which seats must sign off on it. When a seat disagrees, the disagreement goes in the output as a "both sides" note (the honest-confidence rule, rule 15 below).

---

## 2. The 15 ground rules of evidence

These are the rules that separate a 50-year strategist from a confident guesser. Every rule here was learned from a real mistake or correction in this repo.

1. **Tag every claim E, I or X.** No untagged claims in the final output.
2. **Always say "compared to what".** A number alone means nothing. Every performance claim states the baseline: channel median, era median, quartile, or the video's neighbours. E: Epaphra's 41 explainers have a median of 178,318 views; NukeIt's 53 unique reel scripts have their own medians.
3. **Use medians and quartiles, not means.** One viral video breaks a mean. E: NukeIt's top 2 reels are 57.5% of all 68 reels' views (Karex 1.7M, Underwear Index 1.1M), so pillar P1's total views say almost nothing about a typical P1 reel.
4. **Respect the noise floor.** Measure how much the same content swings on its own, then ignore gaps smaller than that. E: identical NukeIt reposts swung 2.2x to 5.6x either way (TOTO went from 28.4K to 119K with near-identical words). So the playbook only treats gaps of 10x or more as strong evidence about the script, and gaps under about 5x as not proof.
5. **Collapse duplicates before counting.** Count each repost group once (its best version). E: NukeIt's "follow-ask penalty" (8.2K with an ask vs 16.5K without) disappeared when reposts were collapsed (23.9K vs 18.4K). It was an artefact.
6. **Normalise for age.** A 2-day-old video and a 2-year-old video cannot be compared on raw views. Use views per day, the era median, and a "provisional" tag for anything under about 30 days old. E: Epaphra's trw_V6MEDuA was 1.95 days old at capture and is tagged "PROVISIONAL MISS".
7. **Split by era.** Channels change. E: Epaphra's 2026 explainers have a median of 209,656 (28 videos) against 94,254 for 2023-2025 (13 videos). A "short videos underperform" finding (under 12 minutes: median 94,254, 11 videos) is mostly an era effect, because the old videos were the short ones. Always check whether a pattern survives inside one era.
8. **Small groups give direction, not law.** Say the group size every time. Below 5 per group, say "anecdote".
9. **Correlation is not causation, and order is not known unless dated.** E: 12 of NukeIt's 13 long-form videos have a Short on the same topic, but which came first is unknown, so "he tests in Shorts first" must not be claimed as fact.
10. **Transcript quality limits what you can claim.** Report the unclear share per file. E: Epaphra v2 transcripts are 6.8% `[unclear]`; the weakest file (1PtRiRbdQ2s) is 32%. In a file with a big unclear middle, do not decode the middle; say so. Gemini timestamps on some NukeIt files run about 5% long, so mark them "~".
11. **Watch for silent metadata changes.** E: Epaphra's trw_V6MEDuA carries two titles captured with the same 73,333 views ("How Reliance Built an Empire With Other People's Money" and "The Ambanis' Real Superpower Isn't Money, It's Trust."), which points to a title test or change. Never analyse a title without checking it is the current one.
12. **Recalculate every number the creator says.** E: in the TN Budget video, the income items add to ₹66.8, not the ₹66.9 he says (a rounding gap), and the named spending items add to ₹93.3 of ₹100. The strategist reports this as craft (rounding is fine on camera) and as risk (a sourced fact log is still needed).
13. **Separate reach from engagement.** A video can lose on views and win on comments. E: the Epaphra TN Budget video is 0.71x the median for views but rank 5 of 41 for comment rate (0.469%). Never call it a flop without saying which metric.
14. **Say what is unknown.** Thumbnails, CTR, retention curves, traffic sources, ad spend and the founder's plans are usually not in the data. List them as gaps, never fill them with guesses dressed as facts. E: the NukeIt omni-bus topic scored 38/40 and was still wrong, because the founder had already used it as his own example on a call.
15. **The honest-confidence rule.** Never say "100% sure". Every recommendation says which part is evidence (the pattern) and which part is judgment (the specific pick), and where it is weak.

**Confidence grades** (attach one to every finding):
- **A (strong):** 2+ independent signals agree, groups of 6+, gap well above the noise floor, holds inside one era.
- **B (likely):** one clear signal with a plausible mechanism, or a strong pattern in small groups.
- **C (hypothesis):** a single case, or a mechanism with no performance test. Worth testing, not worth betting on.

---

## 3. Inputs: what to collect, and what each level of data unlocks

### 3.1 Data levels

| Level | What you have | What it unlocks |
|---|---|---|
| **L0** | Transcripts only | Hook, structure, devices, language, persona, research style, CTA, sponsor reads, density, pacing proxies. No performance claims at all. |
| **L1** | + titles, upload dates and times, views, durations | Hit vs miss contrasts, topic pillars, cadence, peg timing, packaging patterns, era trends |
| **L2** | + likes, comments, descriptions, tags, chapters, subscriber count | Engagement rates, CTA effects, sponsor disclosure, internal linking, affiliate model, chapter-based structure |
| **L3** | + Shorts / reels / podcast data for the same channel | Format portfolio, cross-format feeding, platform differences |
| **L4** | + comments text, thumbnails, community posts | Comment triggers in practice, audience language, thumbnail grammar, objections |
| **L5** | + YouTube Studio analytics (only if the channel shares them) | Real CTR, average view duration, retention curves, returning viewers, traffic sources |

**Rule:** the skill must state the level at the top of every output ("This analysis is L2: no thumbnails, no retention data") and grey out the lenses that level cannot support.

### 3.2 Derived metrics (compute these for every video)

| Metric | Formula | Why |
|---|---|---|
| x median | views / channel median (same format) | Fair hit measure |
| Era multiple | views / median of the same year (or of the 4 previous uploads) | Removes channel growth |
| Rank | rank out of N in the set | Easy to read |
| Tier | hit = top quartile, miss = bottom quartile, average between | Same rule as the Epaphra cards |
| Views per day | views / days since upload at snapshot | Rough velocity; unfair to old videos |
| Like rate | likes / views | Satisfaction and core-audience share; low on viral hits that travel far |
| Comment rate | comments / views | Debate and participation |
| Comments per 1K views | comment rate x 1,000 | Easier to say out loud |
| Words per minute | words / minutes | Pace |
| Numbers per minute | numerals / minutes | Density (Think School runs about 4 a minute) |
| Time to topic, stake, first number, promise, first payoff | timestamps | Hook speed |
| Payoff position | timestamp of core answer / runtime | Where the main answer lands (Epaphra's Tiredness video: about 14%) |
| Longest gap without an open question | seconds | Sag detector (NukeIt: 15 s or more loses attention in reels) |
| Re-hook interval | median seconds between turn phrases | Pacing |
| English-root share | English-root words / clean words | Language mix (rough, plus or minus 10 points) |
| Direct address ratio | "neenga/unga/you" vs "namma/naama/we" | Preacher vs companion voice |

### 3.3 Snapshot hygiene
- Record the snapshot date for every number. Views keep changing.
- Record the timezone. Upload time in IST = unix timestamp + 5:30.
- Keep the raw files untouched. Analysis scripts go in `research/analysis_scripts/` so any number can be re-run.

---

## 4. The pipeline: 8 passes and the 5-round improvement loop

### 4.1 The 8 passes

| Pass | Name | What happens | Output |
|---|---|---|---|
| 0 | **Inventory** | List every video, format and data file. Classify each video (case study, how-to, podcast, personal, etc.) and record what is excluded and why. | Inventory table (like `longform_all_106_classified.tsv`) |
| 1 | **Baseline** | Compute medians, quartiles, tiers, era medians, upload hour and weekday counts. | Baseline table at the top of every card file |
| 2 | **Per-video decode cards** | Read every transcript fully. Fill the 13-section card (section 9.1) for every video. Batches of about 5 videos per reader. | `research/strategy_decode/cards/batch_NN.md` |
| 3 | **Contrast mining** | Put hits next to misses on every card field. Ask: what do hits have that misses lack, and what do misses have that hits avoid? Then check each pattern against the noise floor, era and group size. | Pattern table with confidence grades |
| 4 | **Lens synthesis** | Fill all 30 lenses (section 5) at channel level, using the cards and the pattern table. | Lens report |
| 5 | **Panel review** | Each of the 12 seats reads the lens report and adds one challenge or one missed angle. | Challenge log |
| 6 | **Build the three deliverables** | Mission page, Research skill, Scripting skill (templates in section 9). | 3 files |
| 7 | **Replication test** | A fresh reader uses ONLY the Research and Scripting skills to produce one topic and one script, then scores it with the channel's own checklist. Whatever the skill failed to tell them is a gap in the skill. | Test script + gap list |

### 4.2 The 5-round improvement loop (the user's "do it 5 times, analyse, redo")

| Round | Role | Question | Typical fixes |
|---|---|---|---|
| R1 | **Builder** | Is every lens filled, with evidence? | Fill empty lenses; add missing numbers |
| R2 | **Skeptic** | Is every number traced to a file and recalculated? Is every claim tagged? | Remove untraceable claims; downgrade confidence |
| R3 | **Rival strategist** | What else could explain each pattern? (Era, age, peg, reposts, collab traffic, ads, one outlier) | Add confounds; split by era; re-grade |
| R4 | **Replicator** | Can a new writer make a channel-faithful script from the skill alone? | Add templates, word budgets, worked examples, banned moves |
| R5 | **Teacher** | Can a 10-year-old follow the Mission page? Does it obey the user's format rules (no dashes, no emojis, simple words, short points)? | Rewrite in plain words; add the "in one line" boxes; cut jargon |

Each round writes a short change log ("R3: downgraded 'Friday uploads win' from B to C, because Tue median 199,260 vs Fri 191,151 is inside the noise"). The final output says how many rounds ran.

---

## 5. The lens checklist (30 lenses in 6 layers)

Every lens has the same six parts:
- **Look for:** the question this lens answers.
- **Find it:** where in the transcripts and metadata the signal is.
- **Good looks like:** the bar a strong channel clears.
- **Output:** what the strategist must write.
- **Worked example:** from NukeIt, Epaphra or Think School.
- **Shallow trap:** the lazy version of this lens to avoid.

The six layers: **A. Market** (who and why), **B. Topic engine** (what and when), **C. Packaging** (the click), **D. Script craft** (the watch), **E. Distribution and growth** (the spread), **F. Business, risk and replication** (the money, the danger, the copy).

---

### Layer A. Market: who is this for and why do they choose it

#### Lens 1. Audience and job-to-be-done
- **Look for:** who watches, and what "job" they hire the video to do: understand the news, feel smart, settle an argument, make a money decision, feel less alone, get a laugh, prepare for a career.
- **Find it:** direct-address lines describing the viewer ("ungalukkum idhu thoni irukkalaam"); examples chosen (salaried techie, student, parent, voter); the problems named in the first 60 s; ages and life stages in stories; what the payoff lets the viewer DO afterwards; comment asks (they reveal who the creator thinks is watching). Metadata: tags, description links (demat accounts imply investors; course links imply students).
- **Good looks like:** one primary viewer you can describe in one sentence, plus one or two secondary viewers, each with a clear job. The job shows up in the hook, the examples and the payoff of most videos.
- **Output:** a viewer profile table: who, age band, money situation, what they worry about, what they want from this channel, the job (functional, emotional, social), and evidence lines.
- **Worked example:** E: Epaphra's oldest explainer (VI5kWyxfpTc) targets young salaried viewers who "work from morning to night for a company" ([0:41] "kaalaiyilirundhu night [?] varaikku oru company-kkaaga velai paarthu"). Contains a `[?]`, so treat the exact wording as uncertain. I: Epaphra's 2026 hits serve three jobs: "help me decide with my money" (Gold 340,022; Don't Invest in Your 20s 394,856), "make sense of my state" (TN politics and economy), and "name what hurts" (dark skin 486,051; no real friends 205,481).
- **Shallow trap:** "The audience is Tamil youth." That is a demographic, not a job.

#### Lens 2. Positioning and promise
- **Look for:** the one sentence the channel owns in the viewer's head, and the promise repeated across videos.
- **Find it:** channel sign-offs and mission lines; "naan innaikku motivate panna maatten"-type promises; the recurring frame in titles; what the creator says other channels do ("niraiya per YouTube video pottirukkiraargal").
- **Good looks like:** fill in this sentence with evidence: "For **[viewer]** who **[need]**, **[channel]** is the **[frame]** that **[unique benefit]**, because **[proof]**."
- **Output:** the positioning sentence, the promise in the creator's own words (2-3 quotes), and the "not this" line (what the channel refuses to be).
- **Worked example:** E: NukeIt's own sign-offs call it "business, marketing and current affairs" and "business and economics breakdown"; the decode notes read the founder as "a marketer first" who asks "who is making money from this, and how are they nudging you?". E: Epaphra on the TN Budget: [0:05] "Yennaa naanume adha paakka maranthutten" (I missed it too) and the stated mission of speaking only in "educational language" ([20:53]). E: Epaphra Tiredness [0:46] "Science-a vechu innaikku neenga therinjukka poreenga" (anti-guru, science promise).
- **Shallow trap:** copying the channel's "About" text as its positioning.

#### Lens 3. Moat (why a copycat cannot just take the audience)
- **Look for:** what is hard to copy. Types: access (places, people), expertise (founder's career), language and cultural translation, format IP (named frameworks, recurring cast), trust earned over time, speed, production, community, money (sponsors fund depth).
- **Find it:** field visits and interviews; credentials asides ("Naan oru 4.5 varusham paatha velai", NukeIt reel #8); named frameworks; recurring cast; collaborations; podcast guests.
- **Good looks like:** at least two moats that reinforce each other.
- **Output:** a moat table: moat, evidence, how hard to copy (1-5), what a newcomer can use instead.
- **Worked example:** E: Epaphra's Zoho video was shot at Zoho HQ with a fresher, an 8-year pro and the 7th employee ("you are the 7th person to join this whole company", [12:04]): access a newcomer cannot buy. E: the chess video features Gukesh. I: NukeIt's moat is the two-voice cast (Swetha/Prasanna skits: median 33.5K vs 14.7K solo across 14 vs 39 unique scripts) plus the founder's marketing lens.
- **Shallow trap:** calling "good content" a moat.

#### Lens 4. Competitive landscape and white space
- **Look for:** who else covers the same topics in the same language, how this channel differentiates, and what gaps remain open.
- **Find it:** lines that reference other creators or "everyone is talking about"; the week's other videos on the same peg; collaborations (who the channel allies with); topics the channel avoids.
- **Good looks like:** the channel names its difference out loud (a tool, a frame, a depth) and avoids head-on fights in crowded news windows, or wins them with a sharper angle.
- **Output:** a map: competitor type, their default angle, this channel's angle, open gaps for us.
- **Worked example:** E: in the TN Budget video Epaphra says many others already listed the schemes ([4:18]) and positions his as a "judge any budget yourself" tool. E: that video got 0.71x the median in a crowded news week (I: crowding is a likely factor, not proven). E: Think School's own weaknesses (titles that over-promise, rarely named sources) were flagged as openings in `findings.md` 1.9.
- **Shallow trap:** listing competitors without saying how the channel beats them.

---

### Layer B. Topic engine: what they choose, how they know it will work, and when

#### Lens 5. Topic sources (where ideas come from)
- **Look for:** the pipes ideas flow through: news, official data releases, budgets, elections, IPOs, film releases, sports seasons, festivals, viral social moments, audience DMs and comments, the channel's own past hits, competitor hits, global stories translated to local, personal life events, sponsors.
- **Find it:** the first 30 s ("Konja naalaikku munnaadi Prime Minister...", "May 10-aam thedhi Prime Minister Modi..."); description links (official PDFs); "neenga kettinga" lines; tags (election party names); dates compared with known events.
- **Good looks like:** a mix of 3+ pipes, each with a known lead time, and one pipe the channel owns (for example, audience questions or a state budget).
- **Output:** a source table with the share of videos from each pipe and the median performance per pipe.
- **Worked example:** E: NukeIt Gold opens on [0:02] "May 10-aam thedhi Prime Minister Modi Indian people kitta oru periya request vaikkiraar". E: Epaphra's Reliance video landed the same day as the Jio Platforms IPO (0 days after). E: Epaphra's TN Budget video links the official budget highlights PDF in the description.
- **Shallow trap:** "They pick trending topics." Which trends, from which pipe, with what lead time?

#### Lens 6. Topic pillars and portfolio balance
- **Look for:** the 4-8 recurring buckets, how often each is used, and how each performs per unique video.
- **Find it:** hand-label every video with a pillar (the NukeIt `reel_labels.tsv` method), then compute count, median, unique-script median.
- **Good looks like:** 2-3 "bread and butter" pillars with steady medians, 1-2 "lottery ticket" pillars with high variance, and a deliberate rule for mixing them.
- **Output:** a pillar table (count, median, best, worst, unique median) plus the mix rule.
- **Worked example:** E: NukeIt reels: P2 (your money and the system) and P3 (India data contrast) are the steadiest at about 38K per unique script; P4 (policy and civic debate) 12,900 and P5 (brand and founder stories) 10,700 are the weakest; P1 (hidden economics of everyday or taboo objects) holds 63% of views but mostly from 2 reels. E: Epaphra by format: case studies and explainers median 178,318 (41), podcasts 172,028 (35 with view data, best 1,271,023), self-help how-to 91,540 (16, but best 1,132,305 for the English-speaking "SWEAT" video).
- **Shallow trap:** reporting pillar totals (driven by outliers) instead of medians.

#### Lens 7. Timing: evergreen vs pegged, and peg lag
- **Look for:** the share of evergreen vs news-pegged videos, how many days after (or before) the event each pegged video lands, and whether pegged videos do better for a typical video.
- **Find it:** event references in the first minute; "ippo ellaarume ... pesitte irukkaanga"; tags; upload date vs event date (event dates usually need an external source: mark X).
- **Good looks like:** pegged videos land inside the search window (0-7 days for news, before the decision date for deadlines); evergreen videos fill the gaps; and some "trend-framed evergreen" videos use a news hook on a timeless idea.
- **Output:** a timing table: label (timeless, trend, data-peg, seasonal, own-series), count, median, unique median, typical lag.
- **Worked example:** E: NukeIt reels: pegged reels have a median of 24,000 per unique script vs 14,700 for timeless (20 vs 25 scripts). E: NukeIt's long-form hits: IPL 324,218 was posted mid-season (8 May 2026); Who Runs India 105,913 in TN election week (22 Apr 2026); but Pepsi 197,539 had no peg. E: Epaphra's TN Budget came 6 days after the budget (event date is X, from PRS India). E: Epaphra's "How to Choose a Leader" (16 Apr 2026) got 3,200 comments on 289,174 views, the most comments of the 41 (I: the run-up to the TN election).
- **Shallow trap:** "News videos do better" without the lag, the group sizes or the counter-example.

#### Lens 8. Validation: how they know a topic will work before making it
- **Look for:** the signals a channel uses (or could use) to de-risk a topic: a proven Short or reel on the same subject, a past hit's sequel, audience requests, competitor outliers, search demand, the size of the "emotion object".
- **Find it:** same-topic pairs across formats; series references ("innoru video-ve naan pannirukken"); comment asks that request topics; titles reusing a winning formula.
- **Good looks like:** most long videos sit on at least one prior signal; one-trick ideas are kept short.
- **Output:** a validation map: video, prior signal, result; plus the channel's implied "go / no-go" test.
- **Worked example:** E: NukeIt Shrinkflation Short 1.1M vs long-form 10K; Kinder Joy Short 786K vs long-form 15K: a one-trick idea that wins short does not carry long. E: NukeIt's topic method prefers sequels to proven hits (IPL 324K, so CSK without Dhoni). E: Epaphra's Tiredness video (391,297) reused the demand proven by "Dopamine Detox" (26 Aug 2024, 434,956) and its tags.
- **Shallow trap:** treating every hit as a fresh idea instead of a sequel or a format run.

#### Lens 9. The angle engine (the "flip")
- **Look for:** the twist that turns a topic into a video. The same topic can be a flop or a hit depending on the angle.
- **Find it:** the thesis line (usually 0:30-1:30), the title's verb, the payoff line. Write it as: "Most people think **X**. Actually **Y**. That matters to you because **Z**."
- **Good looks like:** the flip is surprising, true, provable inside the video, and lands on the viewer's life (wallet, body, family, identity, vote).
- **Angle types to classify against:** myth bust; hidden owner or hidden maker; hidden cost ("you pay"); system map (who earns at each step); lineup of culprits; judge-it-yourself tool; insider access or quest; witness (camera goes where you are afraid to go); contrarian "Don't X"; self-diagnosis ladder; paradox (two true numbers that should not both be true, Think School's 78%).
- **Output:** the flip sentence for every video, the angle type, and the median per angle type.
- **Worked example:** E: Epaphra Tiredness: [0:53] "...tiredness oru emotion, and ovvoru emotion-kkum oru kadamai irukkum" (tiredness is an emotion with a duty). E: Epaphra's back-to-back contrarian titles "Don't get married" (25 Aug 2026, 367,188) and "Don't Invest Your Money in Your 20s" (1 Sep 2026, 394,856) were both top 5. E: NukeIt IPL: [0:06] "17 varushamaa thotrukkondu irundha oru team-a 16,660 crore koduthu sale pannirukkaanga" (a team that lost for 17 years sold for ₹16,660 crore): a paradox flip.
- **Shallow trap:** confusing the topic ("gold") with the angle ("both Modi and RBI are right").

#### Lens 10. Series, sequels and format runs
- **Look for:** recurring formats, follow-ups, numbered series, "part 2"s, internal links, collaborations that repeat.
- **Find it:** "innoru video", "next video-la", series teases, repeated title formulas, two videos with the same opener in a short window.
- **Good looks like:** each hit spawns a sequel or a format run while the audience is warm, and the channel stops a run when it fatigues.
- **Output:** a series table with dates and medians, plus "run fatigue" signals.
- **Worked example:** E: NukeIt's Banks video promises a credit-card video next. E: Epaphra's TN Budget links his TN debt video ([20:32-20:35]). E: an Epaphra card flags a "title-formula collision": a "Dark Reality of" video two days after an 875,281-view podcast (I: possible fatigue).
- **Shallow trap:** ignoring sequencing and analysing each video alone.

---

### Layer C. Packaging: the click

#### Lens 11. Titles (and thumbnail text, if available)
- **Look for:** title formulas, length, question marks, numbers and ₹, CAPS words, emojis, local script, names, the promise, and whether the body delivers it.
- **Find it:** titles in metadata; changes across snapshots; thumbnail text only at L4 (never invent it).
- **Good looks like:** a small set of repeatable formulas; the strongest asset of the video (a shock number, a Tamil sentence, a famous name, a personal stake) is IN the title; the body pays off the exact promise.
- **Output:** a title formula table (formula, count, median), a promise-delivery check per video, and the title rules.
- **Worked example:** E: Epaphra's #1 explainer is "கறுத்து போயிட்டியா? The Curse Of Dark Skin In Tamil Nadu" (486,051): the only Tamil-script title of the 41, and the exact sentence relatives say. E: Think School: 84% of 199 titles split with `|` or `:`, 76% contain `?`. E: NukeIt long-form titles carry emoji and "#tamil" (for example "India's Secret Gold Move [shocked-face emoji] #tamil"; 7 of the 13 long-form titles in `longform_video_list.tsv` carry an emoji, all from 2026). I: Epaphra cards repeatedly find the best stake buried (TN Budget's "your FD funds the debt" appears at 16:48, not in the title).
- **Shallow trap:** grading titles on taste. Grade them on formula, delivery and performance.

#### Lens 12. The first 30 seconds (the "click-confirmation" window)
- **Look for:** whether the opening confirms the title's promise fast, then raises the stakes.
- **Find it:** timestamps 0:00-0:30: time to topic, time to stake, time to first number, time to the promise line.
- **Good looks like:** the title's promise is echoed within 10 s; a personal stake by 30 s; a question the viewer now needs answered.
- **Output:** a "first 30 s" table for hits vs misses with the four timings.
- **Worked example:** E: Epaphra Tiredness states the problem by 0:26 and the answer arrives about 1:10. E: Epaphra Zoho's company name is first said clearly at [4:01] (I: thumbnail and title did the click work, the intro did not).
- **Shallow trap:** reading only the first line.

---

### Layer D. Script craft: why people keep watching

#### Lens 13. Hook science
- **Look for:** what line 1 makes the viewer silently DO (guess, check themselves, compare two prices, stare at something odd, feel caught), and the mechanism that follows.
- **Hook types to classify against:** guess ladder with the obvious guess killed; contradiction or paradox; shock number in a local unit; personal confession; cold scene with a time and place; identity sort ("you are X or Y"); offer or self-check; news clip, agree, then twist; fantasy skit that teaches a principle; question.
- **Find it:** lines 1-6 and their timestamps; the first "Aanaa / Illa / Actually".
- **Good looks like:** a private task in line 1 about something personal, physical, everyday or fandom-related; the viewer's next thought said out loud and answered within 1-2 lines; a deeper question opened at once.
- **Output:** a hook table per video (type, line-1 task, killed guess yes/no and when, first number, first stake) and the median per hook type.
- **Worked example:** E: NukeIt reels that say a guess out loud and kill it have a median of 143K (6 scripts) vs 16.5K for the other 47. Reel #1 runs "Petrol? Illa. Alcohol? Illa. Condom? Yes." (about 6-9 s). Reel #2: "Kanjathanamaa? Illa, idhukku per dhaan Men's Underwear Index." E: same script, different hook: TOTO quiz hook 119K vs answer-first 1.3K. E: Epaphra Tiredness opens with scale ([0:00] 8 billion people, 24 hours) then a contradiction (a gym thought tires you, 2 hours of Instagram does not).
- **Shallow trap:** naming the hook type without testing whether that type actually wins on this channel.

#### Lens 14. Narrative architecture (beats, open loops, re-hooks, payoff)
- **Look for:** the beat map, the question stack, chapters, held-back reveals, where twists land (as % of runtime), where the core answer lands, bookends and callbacks.
- **Find it:** chapter metadata; question lines ("Yen?", "Eppadi?", "the question is"); promise-to-pay lines ("adhu naan last-aa solren"); callbacks to the opening.
- **Story frames to classify against:** system map (5+ players and the money between them); quest with mentors; witness; audit with a verdict; lineup of culprits; countdown; problem, mechanism, fixes; rise and fall; myth bust.
- **Good looks like:** a promised question stack that becomes the chapters; a re-hook at least every 60-90 s in long-form (every 3-10 s in reels); one long loop held for most of the video and paid off near the end; the ending calls back to the opening.
- **Output:** a beat-map template with timings and word budgets, the list of open loops with open and close timestamps, twist positions, payoff position, and the story frame median.
- **Worked example:** E: Epaphra TN Budget holds [2:18] "Indha kadanukkum namakkum oru periya sambandham irukku appadinnu, adhu naan last-aa solren" for about 13.5 minutes and pays it at [16:48] "Anga dhaan oru periya twist, adhu vera yaarum illa, naanum neengalum dhaan". E: NukeIt long-form hits each cast the system as characters and hold one back (Pepsi's Jaipuria father until about 4:02; IPL's Team B revealed around 4:44). E: Think School: 3-4 explicit questions become chapters, twists every 3-4 minutes.
- **Shallow trap:** describing the story as "engaging" instead of listing the loops and their timestamps.

#### Lens 15. Explanation devices (how hard ideas become easy)
- **Look for:** toy models with named characters, everyday analogies, cinema mappings, "per ₹100" framing, "follow ₹100 through the system", physical pictures for abstract science, named frameworks, step-by-step spoken arithmetic.
- **Find it:** "For example", "vechukonga", "maadhiri", "simple-aa sollanum appadinnaa", named people (Priya in Madurai), cinema names.
- **Good looks like:** one picture per hard idea, from the viewer's own world; round numbers first, then the real figure.
- **Output:** a device bank: device, example, video, timestamp, which idea it explained.
- **Worked example:** E: Epaphra Tiredness turns science into pictures (a laptop with 100 tabs, a draining battery, caffeine as a block on a receptor). E: Epaphra TN Budget turns the state budget into "out of every ₹100". E: NukeIt Banks follows ₹100 to ₹97 to ₹94; NukeIt Pepsi maps a corporate family onto Leo characters.
- **Shallow trap:** "uses analogies". Which, where, for what idea?

#### Lens 16. Information density
- **Look for:** numbers per minute, concepts per minute, words per minute, and number ledgers (stretches with too many numbers and no story).
- **Find it:** count numerals in clean lines; count named concepts; time the longest stretch without a question.
- **Good looks like:** enough proof to feel credible, never so much that it becomes homework. Each number gets a comparison.
- **Output:** density table for hits vs misses, plus the channel's "sweet spot" with ranges.
- **Worked example:** E: NukeIt top reels use about 3-4 numbers; reel #16 with 15+ numbers got 5 comments; the Gold long-form with 30+ numbers got 14K. E: Epaphra TN Budget has about 72 numerals (the densest card in its batch) and 0.71x the median for views. E: Think School runs about 4 numbers a minute. I: density works when each number carries a picture or a comparison.
- **Shallow trap:** "more data = more credibility".

#### Lens 17. Retention and pacing
- **Look for:** beat lengths, re-hook interval, pattern interrupts (skits, clips, vox pops, language switches, humour), sponsor position, and sags.
- **Find it:** turn phrases per minute ("aanaa", "but", "actually", "inga dhaan", "idhula twist ennanna"); longest beat; sections with no question.
- **Good looks like:** no beat over about 90 s in a 10-minute video; a turn phrase every 40-60 s; the core answer early when the topic is self-help, held late when the topic is a mystery.
- **Output:** a pacing chart per video (beats on a timeline), the median re-hook interval, sag list.
- **Worked example:** E: Epaphra Tiredness: 12 beats in 8:22, none over 90 s, "aanaa/but" 23 times. E: Epaphra Zoho: after 11:46 there are about 19 minutes of one-on-one wisdom with no new open loop, and the like rate (2.35%) and comment rate (0.071%) are below the median (I: the sag is a likely cause, C grade).
- **Shallow trap:** guessing retention from "it felt fast".

#### Lens 18. Emotion map
- **Look for:** which feelings the video moves through, in what order, and how it ends (peak-end rule: viewers remember the peak and the end).
- **Feelings to tag per beat:** curiosity, surprise, shock, fear, anger, injustice, pride, nostalgia, humour, guilt, relief, hope, empowerment, belonging.
- **Find it:** confession lines, jokes, stakes lines, ending lines.
- **Good looks like:** an early laugh or shock, rising stakes, a twist peak, and an ending feeling the viewer wants to pass on (gratitude, pride, "you decide", "you pay").
- **Output:** an emotion strip per video (beat by beat), and the channel's signature emotional arc.
- **Worked example:** E: Epaphra Tiredness ends on relief and a nudge: [8:11] "You only live once appadinnu solluvaanga, but you only die once". E: NukeIt Who Runs India ends on a bookend "neenga dhaan" (you decide); reel #5 ends on gratitude to parents (131K).
- **Shallow trap:** "it is emotional".

#### Lens 19. Persuasion principles (and whether they are used honestly)
- **Look for:** the classic levers (X, general knowledge: Cialdini's principles and behavioural economics):
  - reciprocity (free useful tool), commitment (small asks first), social proof (everyone is doing it), authority (science, studies, experts), liking (confession, humour, "naanume"), scarcity (deadline, "before it changes"), unity (we, our state, our language);
  - contrast and anchoring (₹5,000 shoes vs ₹400 underwear), loss aversion (what you lose), curiosity gap, identity, in-group and out-group, concreteness, specificity (precise decimals).
- **Find it:** "Naan sollala, scientists solraanga"; "namma"; deadlines; precise numbers; "naanume appadi dhaan irundhen".
- **Good looks like:** levers that serve the truth of the video, never cover for an overclaim.
- **Output:** a lever table: lever, line, timestamp, honest or overclaim.
- **Worked example:** E: NukeIt reel #45 used "Naanga sollala, scientists solraanga" on a claim the study did not support (being seen as smart, not being smart): the playbook calls this an overclaim. E: Epaphra uses inclusive "namma/naama" 81 times vs "neenga" 10 in Tiredness (unity, a companion voice).
- **Shallow trap:** listing principles from a textbook without a line from the transcript.

#### Lens 20. Language mix and cultural codes
- **Look for:** the ratio of Tamil grammar to English nouns, formal vs colloquial endings, code switches, and the cultural objects that do the work (cinema, cricket, family, food, festivals, proverbs, local places, politics).
- **Find it:** the English-root share; switches into full English passages; references to films, actors, cricketers, proverbs (Avvaiyar), places (Madurai, Coimbatore, GST Road).
- **Good looks like:** a register the core viewer speaks at home; English only for terms people already use; at least one cultural anchor per big idea.
- **Output:** a language profile (share, register, typical sentence length, signature code-switches) and a cultural code bank.
- **Worked example:** E: Epaphra's estimated English-root share ranges from about 25% (TN Budget) to about 49% (Zoho). E: NukeIt measures money in cinema ("IPL ≈ the box office of all Indian films"). E: Epaphra's Zoho veteran uses "Vidaamuyarchi" (a film title) as the Tamil word for grit ([18:23]).
- **Shallow trap:** "speaks Tanglish".

#### Lens 21. Persona, voice and parasocial trust
- **Look for:** the creator's archetype (smart anna, curious friend, insider, witness, teacher, skeptic), vulnerability, consistency, signature phrases, recurring cast, and the trust devices that make viewers feel they know the creator.
- **Find it:** "naan" lines; confessions; jokes at their own cost; host ID lines; signature openers and sign-offs; cast names.
- **Good looks like:** a persona that is stable across videos, that admits ignorance, and that the viewer would trust with a money decision.
- **Output:** a persona card (archetype, three adjectives, signature phrases with counts, trust devices, what the persona never does).
- **Worked example:** E: Epaphra's research confession "padikka padikka dhaan" appears in 3 of 41 transcripts; "simple-aa sollanum appadinnaa" in 7 of 41. E: NukeIt's "So, let's nuke it" appears in Banks [0:39], GTA [0:45] ("...with Breaking Money") and others, but is absent or inaudible in IPL and Pepsi, so the playbook calls it a brand tag, not a hit ingredient.
- **Shallow trap:** treating a catchphrase as the reason a video hit.

#### Lens 22. Research method and credibility
- **Look for:** the evidence ladder used (official data, filings, court papers, studies, expert reports, news clips, field visits, vox pops, interviews, own maths), the anchor document, how sources are spoken, admitted gaps, and errors.
- **Find it:** "report padi", "data solludhu", "study pannirukkaanga", description links; clips; field visits; the numbers themselves (recalculate).
- **Good looks like:** one anchor primary document per video; every hook number from a Level 1 source; the effort shown on camera; gaps admitted.
- **Output:** a research profile (layers used and how often, anchor documents, sourcing language, error log) and a source hierarchy for the Research skill.
- **Worked example:** E: Epaphra TN Budget: official budget highlights PDF, NIPFP multipliers (₹2.45 capex vs ₹0.38 transfers per ₹1), a Nigeria dams study, scheme history from 1989 to 2026. E: Epaphra's oldest explainer (VI5kWyxfpTc) has 0 numerals and no source at all, and is rank 41 of 41 (9,317). E: Think School's 7 research layers and its "45-60 sourced facts" research box.
- **Shallow trap:** "well researched".

---

### Layer E. Distribution and growth: how it spreads

#### Lens 23. Comment, share and save triggers
- **Look for:** what gives the viewer a reason to comment (binary question, guess game, identity, debate, keyword gate), to share (a named friend type, parents, a tribe, a cause), and to save (fixes list, checklist, framework).
- **Find it:** CTA lines and their timestamps; endings; comment and like rates per video.
- **Good looks like:** the CTA is chosen for the goal (reach vs comments vs DM list) and grows out of the payoff.
- **Output:** a CTA table: type, line, comments per view, video tier; plus the rules.
- **Worked example:** E: NukeIt comments per view: keyword gates up to 0.72% (#47), ending on an unanswered question 0.35% (#36), description pointers 0.005-0.008%. E: NukeIt keyword gates (NUKE reels: 277K views, 227 comments) did not lift the Banks long-form (12.8K). E: Epaphra TN Budget's "Thangamagan Thittam" comment bait helped a 0.469% comment rate (rank 5). E: Epaphra Tiredness has 13,832 likes (rank 3) but a 0.061% comment rate (rank 37): a save-and-like video, not a debate video.
- **Shallow trap:** treating raw comment counts as quality (they mostly track reach).

#### Lens 24. Algorithm signals (what the platform probably rewards)
- **Look for:** the platform signals the channel is optimised for, read through proxies.
  - CTR proxy: views vs subscriber base; a low like rate on a hit means it travelled past subscribers.
  - Watch-time proxy: payoff position, density, sags, length.
  - Satisfaction proxy: like rate.
  - Session proxy: internal links, series teases, end-of-video "next video" lines.
  - Returning viewers proxy: series, signature, recurring cast.
  - Shares proxy: share CTAs and share-worthy payoffs.
- **Find it:** derived metrics (section 3.2) and CTA lines. X: YouTube has said publicly that it aims at viewer satisfaction, and Instagram's head has said watch time, likes per reach and sends per reach are major ranking signals. Re-check these before quoting.
- **Good looks like:** the channel's videos give the platform clear signals: fast click confirmation, a held loop, a satisfying end, a next step.
- **Output:** a signals table per video (proxy values) and the channel's "algorithm fit" verdict, clearly marked as proxy-based.
- **Worked example:** E: NukeIt IPL like rate 1.2% vs Who Runs India 4.0% (decode notes): I: the IPL video travelled far beyond subscribers. E: Epaphra Zoho 2.35% likes and 0.071% comments on a paid collab (I: paid promotion could add views without likes; there is no data to confirm it).
- **Shallow trap:** claiming CTR or retention numbers that you do not have.

#### Lens 25. Posting cadence and timing
- **Look for:** uploads per week and month, gaps, the weekday and hour pattern, peg lag, crowding (several big videos close together), and whether timing differences are bigger than the noise.
- **Find it:** upload timestamps (IST), the classification file, neighbour videos.
- **Good looks like:** a stable slot the audience learns, deliberate bursts around events, no self-cannibalising clusters.
- **Output:** a cadence table (by month, weekday, hour), the peg-lag table, crowding notes, and a verdict on whether timing matters on this channel (usually: slot consistency matters, the exact day does not).
- **Worked example:** E: Epaphra: 24 of 41 explainers were uploaded in the 15:00 IST hour; weekdays Fri 17, Tue 11. Median by weekday: Tue 199,260 (11) vs Fri 191,151 (17): no real difference. Uploads (all formats) jumped to 11 in Sep 2026 vs 3-6 in most other 2026 months. E: NukeIt reels (raw, reposts included, 8-12 per weekday): Tue median 29,150 vs Wed 6,372; afternoon (12-17 h) 14,700 vs morning 9,543; I: these gaps are inside the repost noise floor (2.2-5.6x), so they are C-grade at best.
- **Shallow trap:** "post on Tuesday at 3 pm" from 10 videos.

#### Lens 26. Format portfolio and the cross-format flywheel
- **Look for:** every format the channel runs (long-form, Shorts, reels, podcast, collabs, Q&A, live), the role of each (reach, depth, trust, money), and how they feed each other.
- **Find it:** format classification; same-topic pairs; "watch the full video" lines; platform comparisons of the same script.
- **Good looks like:** each format has a job; short formats test topics and drive discovery; long formats build trust and earn sponsors; podcasts give access and guests.
- **Output:** a portfolio table (format, count, median, best, job), a flywheel diagram described in words, and platform differences.
- **Worked example:** E: NukeIt: Shorts median 60K vs Instagram reels median 12.35K; the same Campa script got 775K as a Short vs 38K as a reel, while the Men's Underwear script got 1.1M on Instagram vs 162K as a Short (I: Instagram rewards line 1 about the viewer's own body or money; a hypothesis, not a rule). E: Epaphra runs case studies (41), podcasts (35 with views, best 1,271,023) and self-help (16).
- **Shallow trap:** analysing one format and calling it the channel.

#### Lens 27. Experimentation and A/B behaviour
- **Look for:** reposts with changes, title changes, hook variants, format pilots, and whether the channel learns from them.
- **Find it:** repeated scripts; two titles for one ID; near-identical videos; "first time trying" lines.
- **Good looks like:** one change per test, judged against the noise floor, and the winner adopted.
- **Output:** a test log: what changed, result, multiple, verdict (signal or noise).
- **Worked example:** E: NukeIt Jio: #57's utility statement 3.5K vs #13's Swetha offer with the same body 63.9K (18x, a strong signal). E: Epaphra trw_V6MEDuA shows two titles at one view count (I: a title test).
- **Shallow trap:** reading every repost difference as a lesson.

#### Lens 28. Growth stage and trajectory
- **Look for:** where the channel is (subscriber band, views per subscriber, era medians), what changed when it grew, and what usually comes next.
- **Find it:** subscriber snapshots, era medians, first breakout video, format shifts over time.
- **Good looks like:** a clear before and after: what the channel did differently once it started winning.
- **Output:** a timeline of eras with medians and the "turning point" videos, plus the next-stage risk.
- **Worked example:** E: Epaphra: 905,000 subscribers (23 Oct 2026); 2026 explainer median 209,656 vs 94,254 before; the 2023 explainer (VI5kWyxfpTc, 9,317) has no story, no number, no local anchor, which the cards call "the clearest before picture". E: NukeIt: 87.6K subscribers; long-form moved from evergreen brand stories (2025) to news pegs through a money lens (2026).
- **Shallow trap:** analysing the channel as if it had always been the same.

---

### Layer F. Business, risk and replication

#### Lens 29. Monetisation and sponsor integration
- **Look for:** sponsors, affiliate links, courses, where the ad sits, how it bridges in and out, whether it is themed to the topic, disclosure, and the effect on engagement.
- **Find it:** "Adhukku munnaadi indha video-va sponsor panradhu"; "now back to the video"; description links with utm tags; "#ad".
- **Good looks like:** the ad sits right after the core reveal or at peak curiosity, is themed to the topic, is short, is clearly labelled, and returns as a useful step in the story.
- **Output:** a sponsor table (brand, position, length, bridge lines, theme match, disclosure), plus the integration template.
- **Worked example:** E: Epaphra Tiredness: a Zoho Workplace read at 1:27-1:51 right after the core reveal, bent to the topic (for "tired" people), with an open loop paid at [5:12] when Zoho To Do becomes Fix 1. E: Epaphra's Zoho collab runs a 5.5-minute integration inside a mentor quest. E: Think School: sponsor right after the question stack in 87% of videos.
- **Shallow trap:** "has sponsors".

#### Lens 30. Risk (misinformation, controversy, legal, platform) and replicability
This lens has two halves.

**30a. Risk**
- **Look for:** numbers that do not add up, overclaims, investment advice, defamation exposure, undisclosed ads, sensitive topics (caste, religion, gender, crime), partisan politics, copyrighted clips, platform age restriction.
- **Find it:** recalculation; claims vs evidence; buy calls; political lines; description disclosures.
- **Good looks like:** every risky claim is sourced; "not advice" lines where needed; politics explained as structure, both sides shown.
- **Output:** a risk register (risk, line, timestamp, severity 1-5, fix).
- **Worked example:** E: NukeIt GTA ended with a stock buy call ("Go to NASDAQ and buy TTWO"), flagged as a compliance risk (X: SEBI rules bar unregistered advice). E: NukeIt's NEET (6,088) and RTE (4,024) debates underperformed for reach. E: Epaphra handles politics through tools and history ("judge any budget yourself") and credits welfare ([14:41-15:01]).

**30b. Replicable vs personality-dependent**
- **Look for:** for every tactic, can someone else use it?
- **Tags:** **R** (replicable by anyone), **A** (adapt: needs our own version), **P** (personality or access dependent: cannot copy).
- **Output:** a replication table: tactic, tag, why, what to use instead for P items.
- **Worked example:** I: "out of every ₹100" framing = R; the killed-guess hook = R; Swetha/Prasanna banter = A (needs a second voice with chemistry); Epaphra's Zoho HQ access and Gukesh feature = P; Epaphra's ex-Zoho stories = P.

---

## 6. The measurement kit (what to count, and how)

### 6.1 Counts to run on every transcript (after removing `[unclear]` lines)
| Signal | How to count | Notes |
|---|---|---|
| Words, words per minute | split clean lines on spaces | Tanglish code-mixed words count as one |
| Numerals per minute | regex `[0-9][0-9,.]*` plus spelled numbers ("lakh", "crore", "billion" each as one) | Skip timestamps |
| Question density | `?` per minute, plus question words ("yen", "eppadi", "enna", "why", "how") | Proxy for open knots |
| Turn phrases | "aanaa", "aana", "but", "actually", "inga dhaan", "idhula twist", "innoru vishayam", "seri ellam okay" | Re-hook interval = median gap between hits |
| Direct address | "neenga/unga/ungal/you/your" vs "namma/naama/nammal/we/our" | Preacher vs companion |
| First-person | "naan/naanum/naanume/en/I/my" | Confession density |
| Sourcing words | "report", "data", "study", "research", "padi", "solraanga", "according" | Credibility style |
| CTA words | "comment", "share", "subscribe", "follow", "link", "description" | CTA type and position |
| Sponsor bridge | "sponsor", "back to the video", "#ad" | Ad position |
| Cultural anchors | a hand list per region: actors, films, cricketers, places, festivals, foods, proverbs | Anchor density |

### 6.2 Connector bank to seed the scripting decode (Tanglish)
Taken from the NukeIt playbook section 4 and the Epaphra cards: "Aana / Aanaa" (the turn), "Actually," (the flip), "Yen? Yenna..." (self Q and A), "Appo...?" (the viewer's question), "Inga dhaan" (hero's entry), "Idhoda logic rombave simple" (promise of simplicity), "vechukonga / vechuppom" (hypothetical), "Verum" (deadpan shrink), "Idhukku per dhaan" (the named idea), "padikka padikka dhaan" (research confession), "simple-aa sollanum appadinnaa" (simplifier), "Adhukku munnaadi" (delay or sponsor bridge), "now back to the video" (sponsor exit). The skill should extend this bank for every new channel and count each phrase.

### 6.3 Timing markers to record per video
`t_topic`, `t_stake`, `t_first_number`, `t_killed_guess`, `t_promise`, `t_sponsor_in`, `t_sponsor_out`, `t_core_answer`, `t_longest_loop_open`, `t_longest_loop_close`, `t_first_cta`, `t_end`. Payoff position = `t_core_answer / t_end`.

---

## 7. The scoring rubric

### 7.1 Lens scores (channel level)
Score each of the 30 lenses 0-4:

| Score | Meaning |
|---|---|
| 0 | Absent or harmful (for example, no sources, broken promises, a buy call) |
| 1 | Present but weak or inconsistent (used in under a third of videos, or used badly) |
| 2 | Competent (used in most videos, roughly the genre norm) |
| 3 | Strong (a clear, repeatable system that beats the genre norm, with evidence it helps) |
| 4 | Signature (a moat: distinctive, consistent, and linked to the channel's best results) |

Every score needs one evidence line and a confidence grade (A/B/C). A score with no evidence line is invalid.

### 7.2 Weights for the Strategy Strength Index (out of 100)
| Layer | Lenses | Weight |
|---|---|---|
| A. Market | 1-4 | 15 |
| B. Topic engine | 5-10 | 25 |
| C. Packaging | 11-12 | 15 |
| D. Script craft | 13-22 | 25 |
| E. Distribution and growth | 23-28 | 12 |
| F. Business, risk, replication | 29-30 | 8 |

Layer score = (sum of its lens scores / (4 x number of lenses)) x weight. Index = sum of layer scores. **Use the index to compare channels and to track a channel over time, never as proof that a channel is "good".** Topic engine and script craft carry half the weight because, on the evidence in this repo, topic choice and the first seconds explain the biggest gaps (NukeIt: killed-guess hooks 143K vs 16.5K; system-map long-form topics 106K-324K vs debate topics 4K-6K).

### 7.3 Video-level pre-publish score (used inside the Scripting skill)
Each channel's Scripting skill gets its own 10-14 item checklist built from that channel's evidence (the NukeIt playbook's 12-item, 24-point checklist is the model: 20+ shoot, 15-19 fix the two lowest, under 15 rewrite). Items must be things the writer can check on paper: stake in line 1, killed guess by about 8 s, a knot at least every 10 s, 3-4 numbers, one analogy, payoff answers the hook in its own words, CTA matches the goal, claim check. Plus "automatic fails" (answer in line 1, an unrecalculated number, a buy call).

### 7.4 Topic score (used inside the Research skill)
Each channel's Research skill gets its own tests scored 1-5 (the NukeIt 8 tests are the model: mass hook, system, timing, data, wallet, founder fit, safety, novelty, total out of 40), plus hard filters that override the score (the omni-bus lesson: a 38/40 topic was still wrong).

### 7.5 Replicability score
For each tactic: R = 2, A = 1, P = 0. Replicability % = sum / (2 x number of tactics). Report it with the list, so the user sees which parts of a channel can actually be copied.

---

## 8. The "explain it to a 10-year-old" rules and glossary

### 8.1 Rules
1. **One idea per sentence.** Under 20 words where possible.
2. **Lead with the "in one line" box,** then the detail.
3. **Every term gets a picture** from daily life (see the glossary).
4. **Every number gets a comparison** ("2.7 times a normal video").
5. **Show, then tell:** a quote or an example before the rule.
6. **No dashes, no emojis.** Use colons, commas and full stops (user's standing rule).
7. **Say "we think" for inferences and "the data shows" for evidence.**
8. **End each section with "So what do we do?"**: one action.

### 8.2 Glossary (kid language)
| Term | Say it like this |
|---|---|
| Hook | The first few seconds that make you stop scrolling, like a friend shouting your name. |
| Open loop / knot | A question the video asks and makes you wait to hear the answer, like a cliffhanger in a TV serial. |
| Re-hook | A new surprise in the middle so you do not leave, like a teacher saying "and now the best part". |
| Payoff | The answer you were waiting for. |
| Killed guess | The video says what you were thinking ("Is it petrol? No!") and then surprises you. |
| Peg | The news event that makes a topic hot this week. |
| Evergreen | A video that works any week, like a recipe. |
| Pillar | A box of topics the channel keeps coming back to. |
| Angle | The surprising way of looking at a topic. Gold is the topic; "both sides are right" is the angle. |
| Packaging | The title and thumbnail, like the cover of a book. |
| CTR | Out of 100 people who see the video's cover, how many click. |
| Retention / watch time | How long people keep watching. |
| Like rate | Out of 100 viewers, how many pressed like. |
| Comment rate | Out of 1,000 viewers, how many wrote a comment. |
| Median | The middle video when you line them all up from smallest to biggest. |
| Noise floor | How much views jump around even when nothing changes, like the weather. |
| Baseline | What "normal" looks like for this channel. |
| Era | A period when the channel was different, like a school year. |
| Positioning | The one thing people remember the channel for. |
| Moat | What makes it hard for others to copy, like a castle's water ditch. |
| Persona | The kind of person the creator acts like on camera (a big brother, a friend, a teacher). |
| Parasocial trust | When viewers feel they know the creator like a friend. |
| Social proof | "Everyone is doing it, so it must be right." |
| Authority | "A scientist said it, so I believe it." |
| Scarcity | "It is ending soon, so I want it now." |
| Sponsor read | The part where the creator talks about a company that paid them. |
| Format run | Making two or three videos in the same style while people still like it. |
| Flywheel | When one kind of video helps another kind grow, like Shorts sending people to long videos. |
| Overclaim | When a video promises more than it proves. |

---

## 9. Output templates

### 9.1 Per-video decode card (13 sections)
This is the Epaphra card format (12 sections) plus one new section for the panel. Fill all 13 for every video.

```
## Card N: <id> "<title>"
1. Basics: id, title (current and any past titles), upload date, weekday, IST time, duration,
   views / likes / comments, like rate, comment rate, x median, era multiple, rank, tier,
   age in days, views per day, tags, chapters, transcript quality (% unclear), format.
2. Topic and peg: subject, pillar, evergreen or pegged, the peg (E), days after event (X if external),
   why this topic for this audience (I).
3. Angle: one-line flip ("Most think X, actually Y, matters because Z") with quotes, promise, stakes.
4. Hook (first 30-60 s): opening lines with timestamps, hook type, t_topic, t_stake, t_first_number,
   t_promise, first pattern interrupt, does it confirm the title.
5. Structure: beat map table (time, beat, job, length), where the core answer lands (% runtime),
   question stack and chapters, story frame.
6. Storytelling devices: stories, characters, analogies, cultural references, humour,
   contrast pairs, callbacks.
7. Research and evidence: evidence types, key numbers, numerals count, sourcing language,
   recalculation check, unverified claims.
8. Retention mechanics: open loops (open and close times), re-hooks, questions to viewer,
   direct address counts, pacing changes, sags.
9. Persona and voice: tone, language mix estimate, sentence length, signature phrases, energy.
10. Monetisation and CTA: sponsor, position, bridge in and out, CTAs with timestamps, ending line.
11. Payoff: repeatable takeaway, practical advice, emotional landing.
12. Why it performed as it did: EVIDENCE (numbers vs baselines), INFERENCE (lettered hypotheses
    with grades), single most replicable lesson.
13. Panel notes (new): the 2-3 seats with the strongest view on this video, one line each;
    tactic tags R / A / P; risks.
```

### 9.2 Cross-video pattern table (Pass 3)
| Pattern | Hits with it | Misses with it | Median with / without | Group sizes | Above noise floor? | Holds in one era? | Grade |
|---|---|---|---|---|---|---|---|

### 9.3 The Mission page (HTML): section by section

**Title:** two to four words, for example "Mission: Epaphra" or "NukeIt Strategy Mission". Built with the `artifact-design` contract (colour tokens on `:root`, dark mode, mobile at 16px gutters, no horizontal scroll). Evidence chips on every claim: `E`, `I`, `X`, and a grade badge `A/B/C`.

| # | Section | What goes in it | Must include |
|---|---|---|---|
| 1 | **Hero: the mission in one line** | "How <channel> wins: <one sentence>" | Snapshot date, data level (L0-L5), number of videos read |
| 2 | **Scoreboard** | 4-6 stat tiles | Subscribers, videos analysed, median views, best video, like and comment medians |
| 3 | **Who it is for** | Viewer profile and jobs (Lens 1) | 3 jobs with example videos |
| 4 | **The winning formula** | One-sentence formula plus a 5-step picture | The formula is testable (each step is checkable) |
| 5 | **How they choose topics** | Sources, pillars table, timing table, validation map (Lenses 5-8) | Medians per pillar, peg lag, the go / no-go test |
| 6 | **How they pick the angle** | Angle types with medians, 5 flip sentences (Lens 9) | One hit and one miss per angle type |
| 7 | **When they post** | Cadence and timing (Lens 25) | A clear "matters / does not matter" verdict with the noise note |
| 8 | **Packaging** | Title formulas and the promise check (Lenses 11-12) | Best and worst title with numbers |
| 9 | **The script blueprint** | Beat map with timings and word budgets (Lens 14) | A timeline bar (hook, promise, sponsor, chapters, payoff, CTA) |
| 10 | **Hook library** | Hook types ranked by evidence (Lens 13) | Template line plus a real example per type |
| 11 | **What keeps people watching** | Loops, re-hooks, pacing, density, emotion map (Lenses 15-18) | Re-hook phrases, numbers per minute, the sag rule |
| 12 | **Voice and trust** | Persona card, language profile, persuasion levers (Lenses 19-21) | Signature phrases with counts |
| 13 | **How they research** | Evidence ladder, anchor documents, credibility moves (Lens 22) | Source hierarchy |
| 14 | **How it spreads** | CTAs, algorithm proxies, format flywheel, tests (Lenses 23-24, 26-27) | Comments per view table |
| 15 | **Money** | Sponsor and affiliate model (Lens 29) | Integration template |
| 16 | **What fails** | Ranked failure list with evidence | The noise-floor caveat |
| 17 | **Risks** | Risk register (Lens 30a) | Severity and fixes |
| 18 | **Copy this, adapt this, skip this** | Replication table (Lens 30b) | Replicability % |
| 19 | **How we beat them** | 8-12 enhancement rules | Each rule tied to a weakness with evidence |
| 20 | **Scorecard** | 30-lens scores and the index (section 7) | Grade per score |
| 21 | **Evidence appendix** | Per-video table, method, gaps, data caveats | Links to the cards and data files |
| 22 | **Glossary** | Kid-language terms (section 8.2) | Only the terms used on the page |

Every section opens with an "In one line" box and closes with "So what do we do?".

### 9.4 Research skill template (`SKILL.md`)

```markdown
---
name: <channel>-research
description: Finds, scores and fact-checks new video topics in <channel>'s proven style
  (<pillars in a few words>). Give a time window or a theme; get a ranked, sourced topic brief
  with angles, pegs and posting windows. Use whenever the user asks for <channel> topics,
  ideas, research, a brief or "what should we make next".
---

# <Channel> research engine

## 0. Read first (every time)
- The Mission page and the decode cards (paths). The topic backlog (never re-pitch).
- The channel's past titles (no repeats unless the angle is clearly new).

## 1. What a winning <channel> topic is (from the evidence)
- The 4-6 traits of hits, each with numbers and grade (from Lenses 5-10).
- The 4-6 traits of misses, each with numbers.

## 2. Where ideas come from (the source pipes)
- Pipe, lead time, how to scan it, example hit from that pipe.
- Calendar of known pegs for the next 8 weeks (festivals, budgets, results, releases, seasons).

## 3. Long list (round 1)
- Run 3+ parallel scans, each through a different lens (for example: local politics and economy,
  consumer and brands, culture and sports, the audience's own questions, sequels to our hits).
- 15-25 candidates, each with: one-line topic, peg and date, the emotion object, the wallet or life stake.

## 4. Score (round 2)
- The channel's own tests, 1-5 each (built from the evidence; NukeIt's 8 tests are the model).
- Show the table.

## 5. Hard filters (override the score)
- Already done / founder already used it / partisan / fan war / forecast the event can overtake /
  one-trick idea for long-form / no money or life mechanism / legal risk (investment advice).

## 6. Angle (round 3)
- For each pick: "Most think X. Actually Y. Matters to you because Z."
- Angle type (from the channel's proven angle types) and the hit it copies.
- Paradox numbers (two true numbers that should not both be true), both sourced.

## 7. Research dossier per pick
- Peg (date, source). Anchor primary document (5-7 key points and 1 red-flag line).
- 10-25 Level 1 facts, each with source, link, publish date, check date.
- Benchmark table (2-3 peers or a control). Origin timeline (year it starts, 5-10 dated events).
- One mechanism with a toy model in the channel's culture. A comparison for every big number.
- 2 viewer objections with answers. Counterpoint. Local or personal angle (only if real).
- Gaps list: anything that could not be proven.

## 8. Fact-check (round 4)
- A separate skeptical check per pick: re-open every source, recalculate every number, fix the angle
  if a fact breaks it. Fast-moving items listed for a re-check before recording.

## 9. Mix and deliver
- Mix rules (for example: one per pillar; NOW vs TIMELESS labelled; posting window per pick).
- Honest-confidence note: evidence vs judgment for each pick.
- Output format: the brief layout the user approved (voice, length, no dashes, no emojis).

## 10. Quality bar
- Every number sourced and dated. No number from memory. The user's depth rules (read everything,
  iterate 3-5 times, think in both directions).
```

### 9.5 Scripting skill template (`SKILL.md`)

```markdown
---
name: <channel>-script
description: Writes shoot-ready <channel> scripts (<formats and lengths>) from a research dossier,
  using the decoded hook, structure, voice and CTA formula. Use whenever the user asks for a
  <channel> script, hook, opening, rewrite or "make this a video".
---

# <Channel> script writer

## 0. Inputs and reading
- Input: a dossier from <channel>-research (refuse to invent facts without one).
- Read: the Mission page section 9-12 and the playbook.

## 1. The formula in one line
- <testable formula from the evidence>

## 2. Length and word budget
- Words per minute (measured), target length, total words, numbers per minute, beats.

## 3. Beat map (with timings and word counts)
| # | Beat | Time | Words | Job | House phrases and devices | Example from a hit (timestamp) |
- One row per beat: hook, killed guess / contradiction, promise and question stack, sponsor slot,
  chapters (each: open, example, real numbers, turn, close), long-loop payoff, ending, CTA.

## 4. Hook library (ranked by the channel's evidence)
- For each type: mechanic, fill-in template in the channel's language, evidence (median, n),
  rules, when not to use it.

## 5. Curiosity mechanics
- How knots open and close, reveal order, re-hook phrases and interval, twist positions,
  max time without a question.

## 6. Explanation devices
- Analogy bank, toy-model rules (named local person, round numbers first), number rules
  (units, per-day, per-₹100, comparisons, max numbers per minute).

## 7. Voice and language
- Register (grammar vs English nouns), sentence length, direct-address ratio, connector bank
  with counts, signature phrases (brand tags vs hit ingredients), what the persona never says.

## 8. Sponsor integration template
- Position, length, bridge-in line, theme bend, open loop paid later, bridge-out line, disclosure.

## 9. Endings and CTAs
- Ending types and when to use each; CTA chosen for the goal (reach / comments / list),
  with comments-per-view evidence.

## 10. What fails (automatic rewrites)
- Ranked list with evidence.

## 11. Pre-shoot checklist (score 0-2 each) and automatic fails
- 10-14 checkable items; thresholds (shoot / fix / rewrite).

## 12. Output format
- 5 hook options (different types) and 3 title options.
- The script: one line per sentence, timestamps, on-screen text, visual and b-roll cues, clip cues.
- A proof table: every number, its source, link and date.
- The checklist score and what was fixed.

## 13. Worked example
- One full decoded hit (line by line: function, knot state, connector, viewer thought, visual),
  so the writer sees the formula working.
```

### 9.6 The Strategy brain skill template (the universal skill this framework becomes)

```markdown
---
name: channel-strategy-brain
description: A senior strategist (YouTube, Instagram, TV, journalism, advertising, behavioural
  psychology, storytelling, data) that decodes ANY channel from its transcripts and optional
  metadata: who it is for, how it chooses topics and angles, when it posts, how it packages,
  hooks, structures and voices its videos, how it spreads and earns, what is risky and what can
  be copied. Explains everything so a 10-year-old understands, separates evidence from inference,
  and then builds the channel's Mission page, Research skill and Scripting skill. Use whenever the
  user gives transcripts or a channel and asks to decode, analyse, reverse-engineer, compare,
  replicate or "find out why it works".
---

# Channel strategy brain

## 0. Start
- Ask (or detect): channel name, platforms, which videos, which data level (L0-L5).
- Create channels/<name>/ from channels/_template/. Keep everything in the repo.

## 1. The panel (12 seats) and the 15 ground rules
- (copy sections 1 and 2 of docs/strategy_brain_framework.md, or read that file)

## 2. Pipeline
- Passes 0-7 (section 4.1). Batches of about 5 videos per reader for cards.
- The 5-round loop (section 4.2) with a change log.

## 3. Lenses
- All 30 lenses (section 5). Grey out the ones the data level cannot support.

## 4. Measurement kit and scoring
- Section 6 counts; section 7 rubric; confidence grades on every finding.

## 5. Explain it simply
- Section 8 rules; every section opens with "In one line" and ends with "So what do we do?".

## 6. Outputs
- Decode cards, pattern table, lens report, Mission page, <name>-research SKILL.md,
  <name>-script SKILL.md, replication test, gaps list. Templates in section 9.

## 7. Quality gates
- Section 10. Do not hand over until every gate passes.
```

---

## 10. Red flags of shallow analysis, and the quality gates

### 10.1 Red flags (if you see one, redo that part)
1. A claim with no number and no quote.
2. A number with no baseline ("got 200K views", so what?).
3. Means instead of medians, or totals driven by one outlier.
4. A "pattern" from fewer than 5 videos with no "anecdote" label.
5. A gap smaller than the measured noise floor treated as proof.
6. Reposts or duplicates counted as separate evidence.
7. Old and new videos compared on raw views (no age or era control).
8. "Correlation, so causation" (Shorts came first, so he tests in Shorts).
9. Inventing thumbnails, CTR, retention or traffic sources.
10. Quoting `[unclear]` lines, or trusting `[?]` numbers.
11. Describing a video as "engaging", "well-researched", "emotional" or "high quality" with nothing checkable behind it.
12. Naming persuasion principles from a textbook with no line from the transcript.
13. Treating a catchphrase or signature as the reason for a hit, without checking whether misses use it too.
14. Topic and angle confused ("gold" is a topic, not a strategy).
15. Only hits analysed. Every lesson needs a miss that lacks it.
16. Only one format analysed and called "the channel".
17. Posting-time advice from a handful of videos.
18. A recommendation with no evidence-vs-judgment note.
19. Copying the creator's personality or access as if it were a technique (P items in the "copy this" list).
20. Numbers the creator said, repeated without recalculation.
21. Ignoring transcript quality (a decode of a section that is mostly unclear).
22. Ignoring metadata changes (titles that changed).
23. A beat map with no timestamps.
24. An emotion map with no beats.
25. A Scripting skill without word budgets, templates and a worked example (a new writer cannot use it).
26. A Research skill without hard filters (the omni-bus mistake will repeat).
27. Jargon left unexplained, or dashes and emojis in user-facing text.
28. No list of gaps and unknowns.
29. No risk section (compliance, politics, misinformation).
30. Only one round of review.

### 10.2 Quality gates before hand-over
| Gate | Pass condition |
|---|---|
| G1 Coverage | Every in-scope transcript read fully; every card has all 13 sections |
| G2 Traceability | Every number links to a file, or is marked X with a source |
| G3 Baselines | Every performance claim has a baseline, group size and grade |
| G4 Contrast | Every lesson has hit and miss evidence |
| G5 Confounds | Era, age, reposts, peg and collab checked for every A-grade claim |
| G6 Replication | A test script written from the skills alone scores at the "shoot" threshold on the channel's own checklist |
| G7 Simplicity | Every Mission page section has "In one line" and "So what do we do?"; a non-expert can follow it |
| G8 Format | No dashes, no emojis, user's voice and layout rules followed |
| G9 Gaps | Unknowns listed, with what data would close each one |
| G10 Rounds | Change log shows 5 rounds (R1-R5) |

---

## 11. Calibration: the framework applied to NukeIt and Epaphra

These two short scorecards show what a finished lens looks like. They are calibration examples, not the final Mission pages. Scores are mine (I), backed by the evidence lines.

### 11.1 NukeIt (L3: reels, Shorts and long-form metadata; 12 long-form and 68 reel transcripts)

**In one line:** NukeIt wins when it takes something you own, use or love (a daily brand, cricket, your vote, an embarrassing object), makes you guess, kills your guess, and shows who makes money from it.

| Lens | Score | Evidence | Grade |
|---|---|---|---|
| 9 Angle | 4 | System-map long-form hits (IPL 324,218; Pepsi family 197,539; Who Runs India 105,913) vs debates (NEET 6,088; RTE 4,024) | A |
| 13 Hook science | 4 | Killed-guess reels median 143K (6) vs 16.5K (47); TOTO quiz 119K vs answer-first 1.3K | A (large gaps), groups small |
| 6 Pillars | 3 | P2 and P3 about 38K per unique script; P4 12,900; P5 10,700 | B |
| 7 Timing | 3 | Pegged reels 24,000 vs timeless 14,700 per unique script (20 vs 25); IPL mid-season, Who Runs India election week | B |
| 8 Validation | 3 | Sequel rule (IPL to CSK); one-trick Shorts do not carry long (Shrinkflation 1.1M Short vs 10K long) | B |
| 23 CTAs | 3 | Keyword gate up to 0.72% comments per view; description pointers 0.005-0.008%; gates did not lift long-form (Banks 12.8K) | B |
| 25 Cadence | 1 | Reels almost daily (median gap 1 day, 11 May to 17 Oct 2026); weekday gaps are inside the noise | C |
| 26 Portfolio | 3 | Shorts median 60K vs reels 12.35K; platform flips (Campa 775K Short vs 38K reel) | B |
| 27 Experiments | 3 | Jio hook swap 18x; repost swings 2.2-5.6x show the noise floor | A |
| 30a Risk | 2 | GTA buy call; reel #45 overclaim; playbook fact-check log exists | A |

**So what do we do?** Keep the killed-guess hook and the system map; keep one-trick ideas as Shorts; never judge a repost gap under 5x; fix compliance lines before reuse.

### 11.2 Epaphra (L2: 41 long-form explainer transcripts plus metadata for 106 long-form videos)

**In one line:** Epaphra wins when he takes a feeling or a money worry every Tamil viewer has, flips its meaning with one surprising truth, proves it with research turned into pictures, and talks like a fellow learner ("naanume").

| Lens | Score | Evidence | Grade |
|---|---|---|---|
| 1 Audience job | 3 | Hits cluster on "name what hurts" (dark skin 486,051) and "help me decide with money" (Don't Invest in Your 20s 394,856; Gold 340,022) | B |
| 9 Angle | 4 | Contrarian "Don't X" run: 367,188 then 394,856 on back-to-back Tuesdays; Tiredness flip (391,297, rank 3) | B |
| 11 Titles | 3 | Tamil-sentence title is #1 of 41; the cards repeatedly find the best stake buried below the title (TN Budget) | B |
| 14 Architecture | 3 | Long loops held and paid (TN Budget [2:18] to [16:48]); Zoho's 19-minute stretch with no new loop and below-median engagement | B |
| 15 Explanation | 4 | "Out of every ₹100", laptop with 100 tabs, battery, receptor block | A (consistent across cards) |
| 22 Research | 3 | Official PDFs, NIPFP, studies, field visits; the 2023 video with 0 numbers is rank 41 of 41 (9,317) | B |
| 23 Engagement | 3 | "How to Choose a Leader" 3,200 comments; Did DMK 1,600; Tiredness high likes (13,832) but low comments (0.061%) | B |
| 25 Cadence | 2 | 24 of 41 in the 15:00 IST hour; Tue 199,260 vs Fri 191,151 medians (no real difference); Sep 2026 burst of 11 uploads | B (slot), C (day) |
| 28 Growth | 3 | 2026 median 209,656 vs 94,254 before; 905,000 subscribers | A |
| 29 Monetisation | 4 | Zoho read right after the core reveal, themed, loop paid at [5:12]; Zoho collab as a mentor quest | A |
| 30b Replication | mixed | "Per ₹100" = R; killed-guess style flips = R; Zoho HQ access and Gukesh = P | I |

**So what do we do?** Copy the flip, the pictures and the "per ₹100" device; put the personal stake in the title and the first 30 seconds; place the sponsor right after the first payoff; keep a fresh open loop at least every few minutes in long videos.

---

## 12. Known gaps and data to collect next

| Gap | Affects lenses | How to close it |
|---|---|---|
| No thumbnails for either channel | 11, 12, 24 | Save thumbnails at each snapshot (L4) |
| No CTR, retention curves, traffic sources | 12, 17, 24 | Only from the creator's Studio (L5); otherwise keep proxies and say so |
| No comment text | 1, 23, 28 | Pull top comments per video (L4) to see what viewers actually react to |
| Epaphra Shorts and Instagram not in the repo | 26 | Pull Shorts and reels metadata and transcripts (L3) |
| Epaphra's 16 self-help and 37 podcast videos not transcribed | 6, 26, 28 | Transcribe a sample of the top and bottom podcasts and self-help videos |
| NukeIt Shorts have no dates | 8, 25, 26 | Pull Shorts upload dates to settle "which came first" |
| Event dates for pegs are mostly external | 7 | Keep a dated peg log with sources per video |
| Title and thumbnail change history | 11, 27 | Snapshot metadata weekly for new uploads |
| Sponsor deal terms and paid promotion | 24, 29 | Ask the founder; otherwise mark as unknown |
| NukeIt reel post times only analysed raw | 25 | Re-run by unique script (collapse reposts) before any timing claim |

**Where the outputs should live (suggestion for the orchestrator):** the universal skill at `docs/skills/channel-strategy-brain/SKILL.md` (it reads this file), and per channel at `channels/<channel>/skills/<channel>-research/SKILL.md` and `channels/<channel>/skills/<channel>-script/SKILL.md`, with the Mission page at `channels/<channel>/briefs/<channel>_mission.html`. This keeps everything in GitHub, as the user asked.

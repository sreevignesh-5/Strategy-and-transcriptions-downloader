# Kallaway Marketing (@kallawaymarketing): master strategy decode

**In one line:** Kallaway wins when he takes a problem every creator has (hooks, storytelling, how the algorithm thinks), names the hidden mechanism with one everyday picture, and fixes it in a few ordered steps proved on real videos, often his own.

Decoded 10 Nov 2026 by Claude (one agent) from all 103 long-form transcripts, read in full, one card per video (`research/skill_decode/cards.md`). Numbers: `contrasts.md` (made by `research/analysis_scripts/kallaway_contrasts.py`), labels: `labels.json`, web checks: `verification_and_errors.md`.

---

## 0. Read me first

| Item | Value |
|---|---|
| Sources | 103 transcripts (559,643 words), YouTube's rounded view counts, titles, lengths |
| Data level | L1: views rounded (for example "60K"), dates approximate ("1 year ago"), no likes or comments for 101 videos, no CTR or retention |
| Tier rule (whole file) | hit = top quartile (118K or more), miss = bottom quartile (42K or less), provisional = under 30 days (4 videos), NA = no view count (6 videos). 93 videos carry a tier |
| Age | Upload order is known; exact dates are not. Eras use upload order: newest 46, middle 53, oldest 4 |
| Tags | E = evidence from the files; I = our judgment, graded strong / likely / a hint; X = external with URL and date |
| Voice | A channel we STUDY (third person for him). Our scripts carry OUR identity: by default the user's own Tanglish content-analysis channel (Sree, @sreevignesh05), switchable in the script skill |
| Quote policy | Quotes under 15 words, never his sign-off ("Peace"), product names (Sandcastles, Wavy World, Short Form Academy) or branded lines in our scripts |

**Two traps in these numbers:** (1) the top 2 videos hold 27.3% of all views, so we use medians, never means; (2) a random group of 8 videos can land anywhere from 0.78x to 1.62x the channel median by luck (noise floor, `contrasts.md`), so small-group gaps inside that band mean nothing.

## 1. The answer (what worked, and what people are willing to watch)

### 1.1 What people are willing to watch (topic jobs)

| Pillar | n | Median views | vs channel (60K) | Hits / misses | Biggest example | Grade |
|---|---|---|---|---|---|---|
| Hooks (how to write the first lines) | 8 | 206K | 3.4x | 5 / 0 | 2byPP_9F0-Q, 1.1M | strong (above the noise floor for n=8) |
| Storytelling and scripting | 13 | 107K | 1.8x | 5 / 0 | t5Z-Q1bg1tU, 3.0M | strong |
| Personal brand (how to be known) | 7 | 102K | 1.7x | 3 / 0 | auPtvaoibgk, 149K | likely (at the noise line) |
| Psychology and how algorithms think | 9 | 81K | 1.35x | 4 / 1 | 8cQidXgtGmU and h_yQswsXwhY, 1.2M each | likely (holds 2 of the 3 biggest videos) |
| AI tools, other craft, trends | 23 | 59K to 71K | about 1x | mixed | Vcqgw5zWtDQ, 376K | a hint |

**In plain words:** people come for the craft of attention (hooks, stories, how the feed decides). Every creator, beginner or pro, has that pain, so the audience is huge, and the promise is small enough to use today.

### 1.2 What people skip

| Pattern | n | Median | vs channel | Hits / misses | Grade |
|---|---|---|---|---|---|
| Money, sales and business-owner strategy | 12 | 36K | 0.59x | 0 / 8 | strong (below the noise floor) |
| Money promise in the title ("6-Figures", "Get Rich", "$25M/Year") | 10 | 36K | 0.60x | 0 / 6 | strong (overlaps the row above) |
| Mindset and "my year" reflections | 4 | 24K | 0.39x | 0 / 4 | likely (all 4 in the bottom quartile; small n) |
| Generic growth lists (lies, truths, mistakes for "small creators" with no new mechanism) | 17 | 49K | 0.82x | 2 / 7 | likely |
| Company teardown of a brand few people know (Wander) | 1 | 17K | channel low | 0 / 1 | a hint |

His own words agree (g_6TIu7zHDw): "anytime I talk specifically about making more money those videos don't perform very well". He names the fix himself: go "one standard deviation away" from the money pain (teach the craft, the viewer connects it to money).

### 1.3 What worked (craft patterns)

| # | Pattern | Hit evidence | Miss evidence | Grade |
|---|---|---|---|---|
| W1 | **One everyday picture carries the mechanism** (the algorithm is "one giant matchmaker"; a casino vs a vending machine; a dopamine ladder; social media went from variety show to TV network) | 8cQidXgtGmU 1.2M, KyC8r-zitVE 377K, jtmstMt4WLc 684K, maS69HnjXME 231K; flag median 377K (n=5) | The picture fails on a weak pillar: wheel and ball (vb-2eZX_B0M, anti-virality, 23K), video game (sCcU6eKY8iQ, money, 33K) | likely (picture + strong pillar) |
| W2 | **Proof on a real video, dissected line by line** (his Stanley short, his Sphere short, his floor-plans win next to his storytelling flop, other creators' shorts frame by frame) | own-hit flag median 206K (n=6, 3 hits, 0 misses): t5Z-Q1bg1tU 3.0M, LmXpbP7dD48 886K, xnOe8aA9Pmw 330K | Lessons with no real example: V923wjDhscA ("Evidence-Based" with no evidence) 39K | likely (5 of 6 are also hooks or story topics) |
| W3 | **Ordered fixes for one skill, bad line then fixed line said aloud** | 2byPP_9F0-Q 1.1M (4 hook mistakes), wgXGimZvDa4 157K (7 storytelling mistakes) | Mistake lists with no single skill: tVZOS5Z019U 28K, cAEYGdSnt9M 41K | likely |
| W4 | **A coined name the viewer can repeat** (dopamine ladder, story locks, story loops, audience matching, the four horsemen) | jtmstMt4WLc 684K, pcnrzBwoVUk 148K; he teaches it as "term branding" | Coined names on money topics: "super UGC" 35K, "creator money ladder" 21K | likely |
| W5 | **Mechanism titles beat count titles** (no number in the title: median 70K, n=54; a number: 53K, n=39) | "How Social Media Algorithms Actually Work" 1.2M, "The Psychology of Killer Hooks" 218K | "44 Tricks..." 82K, "18 Psychology Tricks" NA, "6 Cheat Codes" 40K | a hint |
| W6 | **Trend videos need a dated peg or named, dated examples** | XxzV82GNolg 254K (US TikTok rebuild in line 1), Vcqgw5zWtDQ 376K (John Deere, Dr. Squatch x Sydney Sweeney, OpenAI x Jony Ive) | Trend lists built on opinion: ceRZVxO8KF8 38K, DSDNiug5EH4 29K, ONquL-tGn-M 32K | likely |
| W7 | **Short and dense can win** (length does not predict views: under 15 min 73K, 15 to 22 min 62K, 22+ min 59K, all inside the noise) | t5Z-Q1bg1tU 11 min, 3.0M; wgXGimZvDa4 13.6 min, 157K | Long is not punished either: o2nP0lfIsso 37 min, 215K | strong for "length is not the lever" |

### 1.4 Why we think it works (I)

1. **Biggest honest audience:** hooks and stories are pains for every creator, while money and business-owner topics shrink the audience to people who already sell something (his own "TAM resonance" idea, _60qFNsymcs). Test: a hooks video and a money video with the same structure in the same month.
2. **One picture = comprehension:** he rates comprehension at 40% of a cult following (auPtvaoibgk). A picture lets a beginner repeat the idea after one watch. Test: the same mechanism with and without the picture.
3. **Real proof keeps skeptics:** he says the viewer runs a "BS detector" (g_6TIu7zHDw); a dissected real video is proof you can check. Test: compare videos where the proof is shown vs only claimed.
4. **Ordered fixes give a sense of progress:** each fix closes one loop and opens the next ("re-buy-in", wgXGimZvDa4).

### 1.5 Copy, adapt, cannot copy

| Item | Tag | How we use it |
|---|---|---|
| Mechanism + one picture + ordered fixes + bad vs good lines | R (replicable) | The core of `kallaway-script` |
| Term branding, 2-1-3 order, story loops, re-hook lines, but/therefore joints, say it twice | R | Script craft rules |
| Outlier mining, idea Legos, shock score on TRUE facts, story lenses, sweet-spot matrix | R | `kallaway-research` topic engine |
| His proof (a million followers, his own viral shorts) | A (adapt) | We prove on our own reels data or on famous, checked videos (Tamil and Indian creators first) |
| Sandcastles, Wavy World, Short Form Academy plugs, "Peace." | P (do not copy) | Never in our scripts |
| Ex-rapper rhythm, his face and studio | P | We keep our own voice; we copy only the jagged-line rule |

### 1.6 What we do not know

| Unknown | Why it matters | What would close it |
|---|---|---|
| CTR, retention, thumbnails | Packaging may explain some hits | Not public |
| Exact dates | Age confound for the "middle" era | yt-dlp metadata from a home PC |
| Title changes over time | He renames videos (packaging tests) | Wayback snapshots |
| Whether his self-reported numbers are true | Some proofs are only his word | Not checkable; we tag them |

### 1.7 So what do we do?

1. **Pick topics from the craft of attention** (hooks, stories, why a reel worked, how the feed thinks), told through one Tamil everyday picture; keep money one step away.
2. **Prove every rule on a real, checked video** (ours, or a famous Tamil, Indian or global creator's), shown and dissected; never invented numbers, even in examples.
3. **Write in ordered fixes with bad and fixed lines said aloud**, a coined name per idea, and a re-hook at every joint; length follows the content.

## 2. Baselines (compared to what)

| Metric | Value (E) |
|---|---|
| Videos | 103 read; 93 with a tier |
| Median views | 60K (Q1 42K, Q3 118K) |
| Top 2 share of all views | 27.3% (3.0M and 1.2M) |
| Median length | 22.4 min |
| Median spoken words | 5,042 (spoken words only) |
| Speaking speed | 226 words a minute (English) |
| Eras by upload order | newest 46: median 64K (11 hits, 7 misses); middle 53: 57K (10 hits, 16 misses); oldest 4: 156K |
| Noise floor | group of 5: 0.70x to 1.97x; 8: 0.78x to 1.62x; 12: 0.80x to 1.41x; 17: 0.83x to 1.35x |

**Our scripts are Tanglish, not English.** Measured Tanglish speeds: the user's own reels 186 words a minute (75 reels, median 180 words in 59.5 s, words Q1 to Q3 137 to 222, read-only from the sister repo); NukeIt long-form 152 words a minute. A 15-minute Tanglish long video is about 2,300 words, not Kallaway's 3,400.

## 3. Layer A: market

**Lens 1. Audience and job (E):** entrepreneurs and creators who want reach that turns into business; the job is "make my videos work" (hooks, scripts, algorithm), with money as the hidden goal. **Lens 2. Promise (E):** "I'll explain exactly how", backed by his own numbers. **Lens 3. Moat (I):** 1,000+ hours of his own shorts as a lab, a software product that indexes outliers, and a large back catalogue of coined terms. **Lens 4. White space (I):** almost nobody does this depth in Tanglish; Tamil creators get English theory or generic tips. So what: our channel can own "content science in Tanglish" with Tamil examples.

## 4. Layer B: the topic engine (how he chooses, and how he knows)

**Lens 5. Topic sources (E):** outliers in his own niche (outlier score = views / channel average, pirnGDCZD3Y), his own experiments (100-day channel, Callaway Marketing account), comments ("I use the comments to guide what videos I create"), news pegs (US TikTok), and borrowed concepts from other fields (game theory, power of suggestion, Pavlov, casino). **Lens 6. Pillars (E):** see 1.1 and 1.2. **Lens 7. Timing (E):** evergreen craft wins; the only pegged hit is XxzV82GNolg. Annual "trends for 2025/2026" videos: median about 53K. **Lens 8. Validation (E):** he says he only makes ideas that pass an outline uniqueness check (7I50PECz7SU: "if I don't have unique points in the outline I'm not moving forward"), a shock score (true facts only), and the novelty, applicability and uniqueness 1 to 10 scores (YD2vbag4X8Y). **Lens 9. The angle engine (E):** story lenses (t5Z-Q1bg1tU: common lens, rarer lens, rarest lens); the sweet spots (ECQB_attJUg: common idea + big audience + unique lens, or uncommon idea + big audience + normal lens; uncommon + uncommon is "too niche"). **Lens 10. Series (E):** he re-teaches the same core ideas in new frames (audience matching appears in 10+ videos; hooks in 9). So what: the research skill scores topics with his own tests plus our pillar data.

## 5. Lens 25. When he posts

Weekly to twice weekly; exact days unknown (L1). Not used as advice (n/a at this data level).

## 6. Layer C: packaging

**Lens 11. Titles (E):** winners name a mechanism or a psychology word ("Psychology", "Neuroscience", "Algorithms Actually Work", "Game Theory", "Dopamine Ladders"); a "Give me N mins" time-box worked once at 1.1M (2byPP_9F0-Q) and once at 44K (i7upRL4H1FM), so it is not the lever. Money words in titles: median 36K. Count titles: 53K vs 70K without. **Lens 12. First 30 seconds (E):** his intro formula is written in his own videos: context, common belief, contrarian take, proof, plan (7I50PECz7SU, z8j3PupS5gc), list starts within about 55 s, hook lines 2 to 4, topic in line 1 (2byPP_9F0-Q: "delay" is mistake 1). So what: our Tanglish intros follow the same 5 parts with the topic in line 1.

## 7. Layer D: script craft

**Lens 13. Hook library (E):** 9 hook formats (_Z11mjFh2zY), 6 power words (S9FlxFv9dxg), 5 desire templates (8VolLwMCLuY), the 3-step formula context lean, stun line, contrarian snapback (LmXpbP7dD48), the 4 hook mistakes (2byPP_9F0-Q), 6 archetypes (xnOe8aA9Pmw). All in `kallaway-script/references/hook_library.md`.

**Lens 14. Architecture (E):** 10 structure families (S1 to S10, `labels.json`), medians in 1.3 and `contrasts.md`; best: S4 techniques (82K, 5 hits, 0 misses) and S1 mechanism (77K, 5 hits); weakest: S6 reframe lists (38K, 5 of 8 misses, except h_yQswsXwhY 1.2M) and S8 my story (34K). Long-form spine: hook, body, re-hook, body, outro, with 4 to 5 re-hooks on YouTube and at most 2 in a 60 to 90 s short (0f6_pRAIJjI); peaks every 2 to 5 minutes (wgXGimZvDa4).

**Lens 15. Explanation devices (E):** one picture per mechanism; say it twice, the second time simplest (35SPFdc1eXY, 0f6_pRAIJjI); a toy story told twice, flat then looped (KyC8r-zitVE); viewer tests (blurred images, grayscale feed, jtmstMt4WLc); live dissection of a real video.

**Lens 16. Density (E):** 226 words a minute, median 1.1 numbers a minute (measured), a named idea about every 2 to 3 minutes (cards).

**Lens 17. Retention devices (E):** numbered roadmap; story loops (3 to 4 per short, 8 to 10+ per long, SDHKQbKC7gA); re-hook lines ("but here's the problem with that", "which is exactly why"); a bonus for those still watching (pNIYikmYsyw at 82%); 2-1-3 point order (7I50PECz7SU).

**Lens 18. Emotion (E):** curiosity and relief more than fear; anger lists underperform (DFSU-YPRTs8 26K). **Lens 19. Persuasion (E):** proof ladder (g_6TIu7zHDw), embedded truths ("when you try" not "if you try"), thought narration, negative frames (pcnrzBwoVUk); dishonest edges: invented numbers in example hooks, fake podcasts presented as a hack (E9 in the error catalogue). **Lens 20. Language (E):** simple American English, 6th-grade words, staccato in hooks, jagged sentence lengths; our version: Tanglish connectors (Aana, Actually, Inga dhaan, Yenna, So, Adhanaala). **Lens 21. Persona (E):** the calm "content engineer" who admits failures (his storytelling-video flop, his Taylor Swift detour). **Lens 22. Research method (E):** idea mining, 360 research, "mine what's interesting", shock score, 3 research gap questions (1q__Vs2JqbI), workflow mapping (oRYfJ_yxz6M); weakest point: dates, platform rules and psychology scope (`verification_and_errors.md`).

## 8. Layer E: distribution

**Lens 23. Share and comment triggers (E):** his signal map: shares = remarkable + emotion, saves = dense info, likes = consensus, comments = contrarian (yrqysKjqtfw). **Lens 24. Algorithm signals (E, his model):** share rate and watch time; audience matching. **Lens 26. Flywheel (E):** shorts for reach, YouTube for depth, newsletter for trust (I4bES-sGzdM). **Lens 27. Experiments (E):** his 100-day channel and the Callaway Marketing account are public tests. **Lens 28. Growth stage (E):** older uploads hold the biggest hits; newest era median 64K vs middle 57K (inside the noise).

## 9. Layer F: money, risk, replication

**Lens 29. Money (E):** every video plugs his software, community or academy; 3 sponsored videos (median 31K, 1 hit: Cnk9NQ8JpCs, 147K, an Anthropic-sponsored Claude video). **Lens 30a. Risks (E):** invented example numbers; self-reported proof; deceptive hacks; platform rules that go stale. **Lens 30b. Replicable vs personal:** see 1.5.

## 10. Hits vs misses side by side

| Hit (views) | Its twin miss (views) | The difference (I) |
|---|---|---|
| 8cQidXgtGmU algorithm as a matchmaker (1.2M) | vb-2eZX_B0M the viral trap as a wheel and ball (23K) | Same "one picture" device; the hit explains a universal mystery, the miss argues against what the viewer wants (virality) |
| 2byPP_9F0-Q 4 hook mistakes (1.1M) | tVZOS5Z019U 7 deadly pitfalls (28K) | One skill and bad vs fixed lines vs general pitfalls with a title the body never uses ("10,000+ videos") |
| XxzV82GNolg trends with a dated TikTok peg (254K) | ONquL-tGn-M AI trends with no peg (32K) | Dated, concrete event vs prediction |
| KyC8r-zitVE casino and the same story told twice (377K) | p4W23V_LLvE value = contrast x relevance (44K) | Story you can feel vs formula you must imagine |
| auPtvaoibgk cult-like brand with twin fans in a room (149K) | Lf7ZXu4WiUs get rich (33K) | A measurable picture vs a money promise with an old playbook |
| t5Z-Q1bg1tU 6 techniques, each with a famous proof (3.0M) | 96HQjrqA_s4 9 tactics with long borrowed clips (55K) | Same lesson set; the hit is short, each idea one line plus proof, his own short dissected |

## 11. Top 20 replicable rules (ranked by evidence)

1. Choose topics in the craft of attention (hooks, stories, feed mechanics) before money or mindset. (strong)
2. Name the hidden mechanism and give it one everyday picture. (likely)
3. Prove each rule on a real, checked video and dissect it line by line. (likely)
4. For one skill, teach ordered fixes with a bad line and the fixed line said aloud. (likely)
5. Put the topic in line 1; no "you won't believe this" openers (2byPP_9F0-Q mistake 1). (likely)
6. Intro = context, common belief, contrarian take, proof, plan; the first point starts by about 55 s. (likely, his stated method)
7. Order points 2-1-3: second-best first, best second. (his stated method; untested by us)
8. Join beats with "but" and "therefore" (Tanglish: "aana", "adhanaala"), never "and then". (X: Parker and Stone, 2011)
9. Re-hook at every joint: close one loop, open the next pain. (likely)
10. Coin a name for every idea, and define it in one line. (likely)
11. Say it twice: the exact term, then the simplest picture. (likely)
12. Vary sentence lengths (the jagged edge), staccato in the hook. (his stated method; matches our zigzag rule)
13. Trend videos need a dated peg or 3 named, dated examples. (likely)
14. Keep money one step away: teach the craft, let the viewer connect it to income. (strong, matches his own words)
15. Use the sweet spots: common idea + big audience + rare lens, or rare idea + big audience + plain lens. (his model; a hint in our data)
16. Shock score only on facts that passed 3 to 5 checks. (house rule + his rule)
17. Never invent a number, even in a demo hook. (from the error catalogue)
18. Length follows content; short and dense can win. (strong)
19. Close with a recap that restates every picture, and a high note. (likely)
20. Mindset, "my year" and anger lists are low priority. (likely)

## 12. Panel (12 seats): challenges and answers

| Seat | Challenge | Answer |
|---|---|---|
| YouTube growth | Hits may be older videos with more time | Checked: hooks and storytelling lead inside both eras (`contrasts.md`, pillar x era); kept |
| Shorts native | His long-form lessons may not transfer to 60 s Tanglish reels | Kept both formats: reel patterns come from his own short-form teaching (9 hooks, 7 short structures, 3 to 4 loops) |
| TV producer | Where is the act break? | Re-hook rules and peaks every 2 to 5 min added to the beat maps |
| News editor | Trend videos are weak; why keep the pattern? | Kept with a rule: a dated peg or 3 dated examples, else drop |
| Ad creative | His plugs are everywhere; does that hurt? | Sponsored median 31K (n=3, inside noise for n=3); our scripts carry at most one native CTA |
| Psychologist | Several psychology claims are wrong | Error catalogue E5; one-definition term sheet |
| Storyteller | Lists are not stories | Story loops and the casino "same story twice" device go into every pattern |
| Teacher | Too many frameworks for a beginner | The script skill picks ONE pattern and ONE picture per video |
| Data analyst | Many fields tested, small groups | Grades lowered where n < 5 or inside the noise floor; 9 groupings tested |
| Cultural anthropologist | American examples will not land in Tamil Nadu | Analogy bank uses Tamil everyday life (tea kadai, bus stand, cinema, cricket, kolam) with English terms kept |
| Business analyst | His real goal is selling software | Noted; our skills never copy product plugs |
| Lawyer | Fake podcasts, undisclosed accounts, health claims in example hooks | Banned in our skills (E9, E1) |

## 13. Scorecard (0 to 4, strength of his strategy)

| Layer | Score | One line |
|---|---|---|
| A Market | 3 | Clear audience and job; money audience is narrower than his best topics |
| B Topic engine | 3 | Strong outlier and lens method; repeats topics often |
| C Packaging | 3 | Mechanism titles win; count and money titles lag |
| D Script craft | 4 | The best-documented craft in the corpus: he teaches his own engine |
| E Distribution | 3 | Flywheel stated, not measured by us |
| F Risk | 2 | Invented example numbers, self-reported proof, deceptive hacks |
| **Strategy Strength Index** | **18 / 24** | For comparison only, not proof |

## 14. Change log (5 rounds)

- R1 Builder: all lenses filled; L1 limits greyed (timing, CTR, retention).
- R2 Skeptic: every number traced to `contrasts.md`; "one picture" downgraded from strong to likely after 2 misses (23K, 33K).
- R3 Rival: age confound checked with the pillar x era table; "personal brand" kept at likely (borderline noise).
- R4 Replicator: test in 2 patterns after the build (see `docs/skill_build_log/kallaway/test_runs.md`).
- R5 Teacher: "In one line" first and "So what do we do?" last in every main section.

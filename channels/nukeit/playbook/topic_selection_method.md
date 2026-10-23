# How we pick NukeIt topics

This is the method used for the Oct 2026 briefs. Use it every time the user asks for new topics.

- Long-form brief: `../briefs/nukeit_topic_brief.html` (final) and `../briefs/archive/nukeit_topic_brief_v1_2026-10-20.html` (first version, which has the scoring table).
- Reels brief: `../briefs/nukeit_reels_brief.html`.
- Research behind them: `../research/longform_topic_research_and_factcheck_2026-10-20.md` and `../research/reels_topic_research_and_factcheck.json`.
- Every topic already researched, with its status: `../research/longform_topic_backlog.md`. **Check it first**, so nothing is re-researched or re-pitched by mistake.

## 1. The quality bar (the user's own words)

The user wants depth for topic and research work. In chat 2 and chat 3 the user said:
- "Don't leave any single word, any single data, any single thing" (read every transcript fully).
- "take do three to four iterations again and again" and "think in both direction".
- "Take time, take how much time you want. Do multiple checks."
- "top notch research should be happening. You use all the credits" and "It should be fresh, angle should be fresh, topic should be fresh".

So, for topic work:
- Read all the source material in full first. Analyse, then act.
- Research from several independent angles at the same time (parallel researchers).
- Score with independent judges, then fact-check every pick with a separate, skeptical checker.
- Iterate before showing the user. Depth beats speed here.
- For small layout or wording fixes, the opposite applies: do them fast, change nothing else, and list what changed.

## 2. The 4 rounds (long-form)

| Round | What happens | First run (v1) | Second run (final brief) |
|---|---|---|---|
| 1. Long list | 3 researchers scan trends in parallel: (a) Tamil entertainment, sports and tech; (b) Tamil Nadu politics and economy; (c) India consumer and business | 20 candidates | 14 candidates across Diwali/sale-season, trending and timeless |
| 2. Score | Score every candidate 1-5 on the 8 tests below (total out of 40) | Table in section 3 | Scored on the same founder pattern |
| 3. Pick | One pick per topic area, so the set matches the channel's variety | 5 areas: sports business, money system, brand, politics, consumer | 3 NOW + 3 TIMELESS, all different areas |
| 4. Fact-check and fix | Parallel checkers verify every hook number. Rewrite any angle that a fact breaks | e.g. the UPI fee turned out postponed, so the video led on "the fee that is coming"; the IPL retention deadline was not announced; Campa's share used NielsenIQ, not Reliance's claim | e.g. the 30-day lowest-price rule from 1 Jan 2027 became the "why now"; the UPI split was credited to PTI |

The reels brief used the same idea, run as one automated workflow (chat 3, 23 agents):
1. **Understand:** decode all 68 reels, scan Instagram rules and peers, scan dated news, check the wedding hook.
2. **Ideate:** 4 lenses (pillar replicator, trend-jacker, Tamil culture, money utility) gave 32 ideas.
3. **Judge:** 3 independent judges, then a synthesis picked 6 plus 5 reserves.
4. **Verify:** one skeptical fact-checker per idea (11 in all). Every idea came back "fix", with a corrected angle.

The workflow script is saved inside `archive/session-export-2026-10-21.zip`, at `29da89a2-26a4-49ff-a15b-5d90a56e7049/workflows/scripts/nukeit-shorts-topics-wf_10a90709-5aa.js`. It can be reused as a template for the Workflow tool.

## 3. The 8 tests (score each 1-5)

| Test | Question to ask |
|---|---|
| Mass hook | Is there a mass Tamil emotional hook (cricket, cinema, a daily brand, your vote, your money)? |
| System | Is there a whole system of players and money, deep enough for a long video, not a one-trick Short? |
| Timing | Is there a news peg in the next 2-6 weeks? (Timeless topics score lower here, and that is fine.) |
| Data | Can the key numbers be verified? |
| Wallet | Does it hit the viewer's own wallet? |
| Founder fit | Does it fit the founder's marketing lens ("who makes money here, and how are they nudging you")? |
| Safety | Is it low risk (politics, fan wars, legal)? 5 = safe. |
| Novelty | Is it new for the channel? |

**Worked example: the v1 scores (20 Oct 2026, copied from the v1 brief)**

| Topic | Mass hook | System | Timing | Data | Wallet | Founder fit | Safety | Novelty | Total /40 |
|---|---|---|---|---|---|---|---|---|---|
| A. Omni-bus fares | 5 | 5 | 5 | 4 | 5 | 5 | 4 | 5 | 38 |
| B. Who pays for UPI | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 4 | 38 |
| D. ₹2,500 & TN debt | 5 | 5 | 4 | 5 | 5 | 4 | 2 | 5 | 35 |
| C. CSK's Dhoni problem | 5 | 5 | 4 | 5 | 3 | 5 | 4 | 3 | 34 |
| E. Campa vs Coke & Pepsi | 5 | 4 | 3 | 4 | 4 | 5 | 5 | 4 | 34 |
| Jio IPO (needs 5-day turnaround) | 5 | 4 | 3 | 5 | 4 | 5 | 3 | 5 | 34 |
| Lalithaa Jewellery for Dhanteras | 4 | 3 | 5 | 4 | 4 | 5 | 4 | 4 | 33 |
| Sivakasi fireworks economy | 4 | 4 | 5 | 4 | 3 | 4 | 3 | 5 | 32 |
| Jailer 2 vs Jana Nayagan box office | 5 | 4 | 5 | 3 | 2 | 3 | 2 | 2 | 26 |

Lesson from this table: the top score (omni-bus, 38) was still wrong, because the founder had already used it as his own example on the call. A high score is not enough. Always run the hard filters in section 6.

## 4. Mix rules

- **One pick per topic area.** The user: "all five topics should be in different niche ... check the variety of his channel and replicate the same thing."
- **Mix NOW and TIMELESS, and label each one.** The user: "make some timeless content also, like how you made that cola thing."
  - Final long-form brief: 3 NOW + 3 TIMELESS.
  - Reels brief: 4 NOW + 2 TIMELESS.
- **NOW** = tied to a dated news peg or festival, with a posting window. **TIMELESS** = works any week (like Campa).

## 5. Prefer sequels to proven hits

The safest bet the numbers allow is a sequel to something that already worked:

| Proven hit | Sequel we picked |
|---|---|
| "IPL Is NOT Cricket" long-form, 324K (our best ever) | CSK without Dhoni |
| "This One Family Controls Pepsi, KFC..." long-form, 198K | Sun TV: one family owns Jailer 2 and 3 cricket teams |
| "Why Campa Cola Is Suddenly Everywhere?" Short, 775K, with no long video yet | Campa vs Coke and Pepsi |
| Trick Shorts: Apple store 789K, Zomato 50% off 299K, decoy effect 150K | Who pays for your Diwali sale discount? |
| Childhood-brand Shorts: Kinder Joy 786K, Boomer 1.1M | Arun Ice Cream vs Aavin (Hatsun) |

**Shorts as a test:** 12 of the 13 long-form videos have one or more Shorts on the same topic. This is a correlation only. Which came first is unknown (playbook section 1.7), so do not claim "he tests in Shorts first" as fact.

**Long-form needs a system:** the three long-form hits each map 5 or more players and the money between them (IPL, the Pepsi family, Who Runs India).

## 6. Hard filters (check every pick)

- **DO NOT PITCH: Diwali omni-bus fares.** The founder used it as his own example on the call (user, chat 2). This also covers reel idea tre-02.
- **Never take a political side.** Explain structure and power, show both sides, keep it neutral. A topic with a safety score of 2 needs extra care or should be dropped (the TN ₹2,500 debt topic was not carried into the final brief).
- **No opinion debates without a money mechanism.** NEET (6K) and RTE (4K) were trending but flopped: there was no money reveal.
- **No forecasts the event can overtake.** The Jana Nayagan ₹1,000 crore forecast got 8K; the release overtook it (the film ended around ₹325 crore).
- **One-trick ideas stay Shorts.** Shrinkflation: Short 1.1M vs long-form 10K. Kinder Joy: Short 786K vs long-form 15K.
- **No repeats, unless the angle is clearly new.** Do not redo a subject NukeIt already made, unless it comes with a clearly new angle or a fresh hook. The user's example: Sun TV again, but "in a different angle, different direction, having the hook as Anirudh and Kavya Maran marriage". Check:
  - the long-form list (`../data/longform_video_list.tsv`) and Shorts titles (`../data/shorts.json`);
  - the "already-used IG topics" list (finding A.31 in `../research/reels_channel_decode_and_trends.md`);
  - the backlog (`../research/longform_topic_backlog.md`).
- **Avoid fan-war topics and tracker-only numbers as the core.** Jailer 2 vs Jana Nayagan (26/40) was dropped for this.
- **No stock tips.** SEBI rules bar unregistered creators from investment advice. Add a "not investment advice" line to any share-price topic (MRF).

## 7. The honest-confidence rule

When the user asks "are you sure this fits NukeIt?", answer the way chat 2 did:

- **Evidence:** the patterns. Which kinds of videos hit and which flopped comes straight from the scripts and the view numbers.
- **Judgment:** the specific topics. We can't know what the founder is already planning, who his sponsors are, or what he said on a call. (That is how the omni-bus pick slipped through.)
- **Both sides:** say plainly where a pick is weak, for example "CSK overlaps a little with the IPL video".

Never say "100% sure". Say which part is evidence and which part is judgment.

## 8. Before you hand over the brief

- Every number checked, with a source link, and dated. Tracker or estimate numbers labelled.
- Fast-moving items listed for re-check before recording (fee start dates, auction dates, box office).
- Brief format and voice: follow `../../docs/claude_memory/nukeit-deliverable-preferences.md` (short, point-wise, "we/our" voice, NukeIt-style titles, no dashes).

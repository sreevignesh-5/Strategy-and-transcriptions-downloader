# Topic selection method and platform rules (copied from the repo)

Sources: `channels/nukeit/playbook/topic_selection_method.md` (the method that produced the approved Oct 2026 briefs) and `channels/nukeit/research/reels_channel_decode_and_trends.md` Part B summary (Instagram ranking, Apify peer scrape, 20 Oct 2026). Read in Mode A.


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

---

# Instagram ranking and peers (summary as written by the research agent, 20 Oct 2026)

Research on Instagram Reels best practice in 2026 for Indian and Tamil business explainers. Sources: Instagram and Meta's own pages, trade press, two large 2026 datasets, and a scrape of 30 recent reels each from 6 peer accounts plus 80 NukeIt reels (Apify, pulled 2026-10-20, about $1).

How ranking works (Mosseri, the head of Instagram): watch time, likes per reach and sends per reach are the top signals. Sends (DM shares) carry more weight with people who don't follow you. Watch time is counted in seconds watched, not completion %, so long reels aren't penalised (Feb 2025). In a 24 Sep 2026 video series he named four principles: originality, recency, testing small creators on non-followers, and bigger AI models. He advised watching engagement rate and using Trial Reels to experiment. The "sends are worth 3-5x a like" figure has no primary source; treat it as unverified.

Risks: reposts and watermarked clips are not recommended. Accounts that repost 10+ pieces of others' content in 30 days stop being recommended (rule extended to photos and carousels on 30 Apr 2026). Instagram's recommendation guidelines exclude political/social-issue content from non-follower reach by default (since 2024; Meta said in Jan 2025 it would ease this). They also exclude exaggerated health claims, misleading business models, clickbait and engagement bait. This matters for NukeIt's NEET, RTE, petrol-VAT and health reels.

New tools: Skip Rate and Share Rate in Insights (Apr 2026); Trial Reels; topic-based "Your Algorithm" controls; free Meta AI dubbing, including Tamil-to-Hindi/Telugu/Kannada (since 16 Jan 2026); episodic Series (test since Jun 2026).

Length: Socialinsider's study of 9.77M organic brand reels (H1 2026) puts the best median views at 45-60s (10,374). 60-90s and 120-180s are close behind, under 30s gets about half, and reels over 3 minutes drop out of the Reels tab. Hooks: specific-number claims, a named entity plus a curiosity gap, and contrarian lines lead. Setups longer than about 4 seconds underperform. No rigorous public study compares skits with talking heads.

Internal and peer evidence: NukeIt's 11 two-person "Swetha" skits have a median of 63.9K views versus 10.7K for its solo reels, and its top 3 reels are all skits. Labour Law Advisor's skit on UPI charges got about 9x its median. Named-recipient share prompts are everywhere among the leaders (Madan Gowri's "Tag your 2 AM Call" got 4.28M).

NukeIt's own data: 20.7K followers. It posts 2-6 versions of each idea, mostly off the profile grid, probably as Trial Reels (an inference, not confirmed). The winning version takes 5-25x the views of the others. Median is 7.5K views over 80 reels and 3.4K in October; October numbers are still rising. Scraped counts disagree with the transcript PDF for some reels.

Peer medians (last 30 reels): Madan Gowri 1.19M (Tamil, daily, share/tag captions); Finance with Sharan 301K (money news-jacking); Labour Law Advisor 69K (Hindi skits and parody, 80-160s reels); Ankur Warikoo 41K (career listicles; his Nirma business story got 2.1K); Think School 18K (now podcast clips, very uneven); Money Pechu 14K (Tamil, 5-6 stock clips a day). Peer captions also show which October 2026 money stories are live (unverified): rupee weakness and RBI steps, the repo hike to 5.5%, Gold ETF FoF pauses before Dhanteras, Zoho's no-hike decision, LTCG talk, UPI MDR, and Vijay as CM. The Anirudh-Kavya Maran wedding is still unconfirmed (reported for 10-11 Nov 2026 in Greece). SEBI's Jan 2025 rules bar unregistered creators from giving stock advice.

> **SUPERSEDED (21 Oct 2026):** this says the Anirudh-Kaviya wedding was not confirmed. The separate wedding check in the same run (`kaviya` in `reels_topic_research_and_factcheck.json`) found that the **reception is officially announced for 21 Nov 2026 in Chennai** (Telangana CMO post on X, 16 Oct 2026). The couple have not confirmed it themselves, so say "announced". The Greece ceremony (10-11 Nov) is still only "reported".


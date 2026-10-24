# NukeIt long-form video cards: batch 1

Six long-form videos decoded one by one: Banks, GTA 6, Rich & Poor Kids (RTE), NEET, Jana Nayagan, India's Gold Move.

Analysis only. Written 24 Oct 2026 from the files in this repo. No new web research was done for this batch.

---

## How to read these cards

**Sources used**
- Transcripts: `channels/nukeit/transcripts/longform_tanglish/<id>.txt` (our Whisper Tanglish) for all six. For the gold video, the Gemini copy `longform_tanglish/Nuke by me transcripts/gemini-code-1792502090773.txt` was also read, because `transcripts/README.md` says it is cleaner.
- Raw Whisper JSON (`transcripts/longform_tamil_script_whisper/<id>.json`) for speech seconds and segment timing.
- Numbers: `channels/nukeit/data/video_meta.json` (views, likes, comments, dates, durations, titles, descriptions, tags). Snapshot taken 20 Oct 2026.
- Proxies for posting time: `data/reel_post_times_ist.tsv` and `data/reel_labels.tsv` (the Instagram teaser reels for each video), `data/shorts.json` (YouTube Shorts on the same topic).
- Context and cross-checks: `playbook/longform_channel_decode_notes.md`, `playbook/nukeit_scripting_playbook.md` (sections 1.7 and Appendix C), `playbook/topic_selection_method.md`, `research/reels_channel_decode_and_trends.md`, `research/longform_topic_backlog.md`, `research/longform_topic_research_and_factcheck_2026-10-20.md`.

**Conventions**
- `[m:ss]` = timestamp in our Whisper copy. These match the YouTube chapter times in the descriptions (checked for Jana Nayagan and RTE), so they are reliable.
- The Gemini SRT for the gold video has stretched timings: its last cue is at 9:14, but the video is 7:10 long. So for gold, times come from Whisper and wording from Gemini. Gemini-only lines are marked "(Gemini)".
- Lines tagged `[unclear]` in the transcript are never quoted. Numbers tagged `[?]` are marked as uncertain.
- Quotes are kept to short phrases (house phrases, hook words, re-hook markers). Everything else is paraphrased in English with a timestamp, so you can open the transcript at that point for the full line.
- **Evidence** = read directly from a file. **Inference** = my judgement from that evidence.

**Channel baseline (13 long-form videos, `video_meta.json`)**
- Median views 14,033. Median like% 3.97. Median comment% 0.447.
- Tier rule used in every card:
  - **Hit:** 2x median or more (28,066+ views). IPL 324K, Pepsi family 198K, Who Runs India 106K, GTA 6 47.5K.
  - **Average:** 0.7x to 2x median (9,823 to 28,065). Land 21K, Kinder 14.8K, Gold 14.0K, Banks 12.8K, Shrinkflation 10.4K.
  - **Miss:** below 0.7x median (under 9,823). Quiz 9.2K, Jana Nayagan 8.4K, NEET 6.1K, RTE 4.0K.
- Video age is not controlled. At the snapshot, Banks was 10 days old and Gold was 159 days old.
- **No upload time is stored** for long-form videos (only a date). For each video I give the posting time of the Instagram teaser posted the same day, from `reel_post_times_ist.tsv`. Two of those teasers say the full YouTube video is ready and ask viewers to comment for the link, so the long-form was live by that time. Treat this as an upper bound, not the exact time.

---

## Batch at a glance

| # | Video | Upload (day) | Length | Views | x median | Rank of 13 | Like % (rank) | Comment % (rank) | Tier |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AWpD714clhI The Truth About Banks | 10 Oct 2026 (Sat) | 8:08 | 12,843 | 0.92 | 8 | 2.51 (10) | 0.179 (11) | Average (only 10 days old) |
| 2 | 3WdBlJcdeSo GTA 6 strategy | 25 Sep 2026 (Fri) | 8:22 | 47,512 | 3.39 | 4 | 1.40 (12) | 0.149 (12) | **Hit** |
| 3 | dll7jEI4cBA Rich & poor kids (RTE) | 1 Aug 2026 (Sat) | 5:51 | 4,024 | 0.29 | 13 | 5.12 (2) | 0.447 (7) | Miss (lowest of 13) |
| 4 | 7wi1If5Xz1g NEET / Jantar Mantar | 23 Jul 2026 (Thu) | 4:46 | 6,088 | 0.43 | 12 | 4.19 (6) | 0.871 (3) | Miss |
| 5 | 0mmOUEluVG4 Jana Nayagan ₹1,000 cr | 21 Jul 2026 (Tue) | 7:02 | 8,354 | 0.60 | 11 | 5.72 (1) | 0.982 (1) | Miss on reach, top engagement |
| 6 | 0zqJ-rUnI4A India's Secret Gold Move | 14 May 2026 (Thu) | 7:10 | 14,033 | 1.00 | 7 | 4.77 (5) | 0.435 (8) | Average (it is the median) |

**The same topic in short form** (YouTube Shorts have no dates in `shorts.json`, so which came first is unknown)

| Video | Best YouTube Short on the same topic | Instagram teaser reels: views (comments) | Long-form views ÷ best Short |
|---|---|---|---|
| Banks | 48K "How Much Is In Your Bank Account?" (others 6.1K, 4.9K) | 167K (101), 110K (126), 7,323 (53), 6,475 (10), 3,492 (6), 3,269 (7) | 0.27 |
| GTA 6 | 11K "The Genius Business Strategy Behind GTA 6" (others 3.8K, 2.5K) | 18.4K (37), 4,810 (10) | **4.3** |
| RTE | 20K "What Happens When Rich & Poor Kids Study Together?" (other 16K) | 13.5K (22), 10.1K (0) | 0.20 |
| NEET | 71K "Why Is Everyone Demanding #BanNEET?" (other 15K) | 9,543 (10), 8,211 (7) | 0.09 |
| Jana Nayagan | 305K "Will Vijay Create History With Jana Nayagan?" (other 21K) | 23.2K (53), plus the Hindi-market clip 112K (9) | 0.03 |
| Gold | 32K "Why Modi Wants Indians To STOP Buying Gold" (other 23K) | 11.3K (40), 21.1K (10) | 0.44 |

**Evidence:** GTA 6 is the only topic in this batch where the long-form beat every Short and reel on the same topic.

---

# Card 1: The Truth About Banks Nobody Explains (AWpD714clhI)

## 1. Basics
- **ID:** AWpD714clhI
- **Title now:** "The Truth About Banks Nobody Explains | In Tamil". The stored title starts with an invisible character (U+2060).
  - `longform_video_list.tsv` has a different title: "Where Does Your Bank Deposit Really Go? The Truth About Banks".
  - Inference: the title was changed, or tested, after upload.
- **Upload:** Saturday 10 Oct 2026. No time is stored.
  - IST proxy: Instagram bank reels the same evening, at 18:11 (long-form intro clip), 19:31 (rapid-fire A) and 20:25 IST.
  - The 19:31 reel ends by asking viewers to comment NUKE for the full video's link, so the long-form was live by 19:31 IST.
- **Duration:** 8:08 (488 s). Whisper found 464 s of speech (95%).
- **Numbers:** 12,843 views, 322 likes, 23 comments.
  - Like% 2.51 (channel median 3.97; rank 10 of 13).
  - Comment% 0.179 (median 0.447; rank 11 of 13).
- **Tier:** Average. 0.92x median, rank 8 of 13.
  - Caveat: the video was only 10 days old at the snapshot (about 1,284 views a day), so it may still climb.
- **Hosts:** not listed in the description. Description chapters: 00:00, 00:44, 02:21, 04:13, 05:48.

## 2. Topic & peg
- **Subject:** the money system. How deposits become loans, fractional reserve banking, CRR and SLR, deposit insurance, and one bank failure.
- **Evergreen.** No dated news appears in the script.
  - The failure case, PMC Bank, is from September 2019, about 7 years old.
  - The research file (C.11) notes an RBI repo hike on 7 Oct 2026, 3 days before upload. The video never mentions it.
  - Inference: there was no news peg. The topic was chosen to pair with the Instagram "your bank keeps only 3%" reels posted the same day.
- **Why this topic for a Tamil audience (inference):**
  - Everyone has a savings account and worries about losing it.
  - The founder's CA and audit background suits a "your money" topic (the reels decode, A.24, notes 4.5 years in CA/Big-4 audit).
  - The script makes it local: a Coimbatore showroom, a Madurai student, a Bangalore techie, and the habit of keeping cash in the home *beero* (steel cupboard).

## 3. Angle
- **Thesis (paraphrase of [1:08] to [1:27] and [7:04]):**
  - A bank is not a vault.
  - It is a profit business whose only product is your money.
  - The whole system runs on trust.
- **Promise [0:29]:** an end-to-end look at how banks work, how they earn, and what they do with your deposits.
- **Stakes:**
  - If everyone asks for their money back at once, no bank can pay [0:26].
  - PMC depositors could not withdraw their own money even for a hospital bill [5:24 to 5:35].
  - What you lose if you skip the video: you won't know that only ₹5 lakh per bank is insured.

## 4. Hook (first 30-60 s)
**The opening, in order**
1. [0:02] A relatable observation: everyone has something that gives them dopamine ("dopamine tharum"): shopping, talking to a lover, food.
2. [0:11] Everyone feels joy at one message: the "credited" SMS.
3. [0:15] The twist: the money credited to your account moves to someone else's account the very next second.
4. [0:26] If everyone asks for their money back, no bank can repay.
5. [0:27] The provocation: "Appo bank ellaam fraud panraangala?" (so are all banks frauds?).
6. [0:29] The promise.
7. [0:39] The signature: "So, let's nuke it."

**What kind of hook**
- **Type:** a relatable cold open, then a contradiction, then a provocative question. No number in the first 30 s.
- **How fast the topic is stated:** money in your account by 0:15, banks by 0:26, the full promise by 0:29.
- **First pattern interrupt:** [0:40 to 0:51], about 9 s with no speech right after "let's break our big myth" (myth-a pirikkalaam). Then it jumps back to a childhood memory.
  - Inference: a visual or b-roll beat sits here.
- **Cross-check:** the playbook puts the signature at 0:39. Confirmed.

## 5. Structure (beat map)

| Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:39 | Dopamine, the credited SMS, money leaves the next second, the bank-run question, "fraud?", promise, signature | Hook, stakes, promise | 39 s |
| 0:40-1:35 | Childhood belief: the cashier locks your ₹1 lakh in a vault. Reality: there is no such vault, and a bank is a profit business whose product is your money ("money making machine") | Myth bust, reframe | 55 s |
| 1:36-2:20 | "Gamified" cast of 3 characters: Depositor (saves for 3-4%), Bank (a broker lending at 9/12/18%), RBI (the cricket umpire) | Simplifier device | 44 s |
| 2:21-4:05 | You deposit ₹100. CRR keeps 3%, and 97% is lent out (to a Coimbatore showroom, a Madurai student, a Bangalore techie). Priya's ₹97 becomes a new deposit, then ₹94 is lent on. Result: ₹291 of digital money against ₹100 of cash. This is the money multiplier | **Core answer** (lands 3:46-4:05, about 46-50% in) | 104 s |
| 4:06-4:33 | What if everyone withdraws at once? (trust). Joke: want to start a bank? You need ₹500 cr minimum capital | Tension, humour | 28 s |
| 4:34-5:51 | Failure case, PMC Bank, Sept 2019: ₹8,800 cr of loans, about ₹6,500 cr to one real-estate firm, 21,000 dummy accounts, withdrawal caps of ₹1,000 and ₹10,000, a ₹10 lakh hospital bill | Fear, stakes | 77 s |
| 5:52-7:03 | Turn: don't stash your cash at home. 3 safety layers: DICGC ₹5 lakh (so split ₹20 lakh across banks), SLR 18%, RBI as lender of last resort (PMC was merged into another bank) | Reassurance, practical tip | 71 s |
| 7:04-7:48 | Thesis: banking is the trust of 140 crore people, and banks help the country grow (part of this section is `[unclear]`) | Moral | 44 s |
| 7:49-8:08 | Tease of a credit-card video, comment ask, follow, subscribe | CTA | 19 s |

- **Sub-questions:** 3 promised at [0:29] (how banks work, how they earn, what they do with deposits), plus the implied fourth: what if my bank fails?
- **Countable spines:** 3 characters and 3 safety layers.

## 6. Storytelling devices
- **Characters:** the 3-character cast [1:40 to 2:17].
  - A named persona: Priya, a student in Madurai [3:03, 3:11].
  - Two walk-on borrowers: the Coimbatore showroom owner and the Bangalore techie [2:58 to 3:06].
- **Personal or childhood frame:** the school-age belief in a vault where your ₹1 lakh is locked away [0:51 to 1:05].
- **Analogies and metaphors:**
  - RBI as the umpire on a cricket ground ("umpire maathiri") [2:05].
  - The bank as a "money making machine" [1:34] and as an "intermediate broker" [1:53].
  - Creating money as typing on a keyboard ("keyboard-la type panni") [4:00].
  - "Gamified" as the teaching promise [1:36].
- **Humour:** a deadpan beat [4:19 to 4:24].
  - "You're thinking you could start a bank too?"
  - "Yes, sure", then "only ₹500 crore minimum capital".
- **Tamil culture:** stuffing cash into the *beero* [5:54]; the cricket umpire. No Tamil cinema reference anywhere (evidence; the hits use cinema mappings).
- **Third-party story:** PMC victims named by type: retired teachers, daily-wage workers, small business owners [4:45].
- **Callbacks:**
  - CRR's 3% comes back inside the SLR layer [6:33].
  - The PMC rescue comes back inside the RBI layer [6:53].
- **Contrast pairs:** vault vs business; ₹100 of cash vs ₹291 of digital money; panic vs 3 safety layers.

## 7. Research & evidence
- **Evidence types:**
  - RBI rules: CRR 3%, SLR 18%, DICGC ₹5 lakh, lender of last resort.
  - One historical failure case with loan figures (PMC).
  - A worked rupee example (₹100, ₹97, ₹94).
  - Jargon definitions: money multiplier, NPA.
  - Not used: named reports, studies, vox pops, field visits, news clips.
- **Sourcing language:** authority comes from rules and jargon, not documents.
  - "RBI oru rule pottirukkaanga" (RBI has set a rule) [2:36].
  - "Finance-la ... solvaanga" (in finance they call it) [3:58, 5:37].
  - "financial experts ... solvaanga" [6:22].
- **Count:** about 49 numeric mentions and about 20 distinct figures (about 2.5 per minute).
- **How numbers are introduced:**
  - One small round amount (₹100) is walked through the system.
  - A percentage is turned straight into rupees (3% of ₹100).
  - Crore figures give scale (₹8,800 cr, ₹6,500 cr).
  - One personal-stake figure makes it hurt (a ₹10 lakh hospital bill).
- **Fact flags:**
  - From playbook Appendix C: the ₹500 cr minimum capital is likely outdated (about ₹1,000 cr now; verify), and "NPA" is misused for the withdrawal caps.
  - Said "Unity Finance Bank" [6:53]; the real name is Unity Small Finance Bank (transcripts README).

## 8. Retention mechanics
- **Main open loop:** "are banks frauds?" [0:27] is answered only at [7:04 to 7:18] (it's trust). The loop stays open about 6.5 minutes.
- **Re-hooks:**
  - [0:40] myth bust.
  - [2:21 to 2:28] "will they keep your ₹100 safe? No".
  - [2:33] "this is where CRR comes in" ("Inga thaan CRR ulla varudhu").
  - [4:06] "Sari ippo ellaarum ore nerathula..." (what if everyone withdraws at the same time).
  - [4:27] "do you know why?" ("Athu yen theriyumaa").
  - [4:34] "if this model slips even a little, do you know what happens?"
  - [5:52] the "don't panic" turn.
  - Spacing: about one every 45 to 90 s.
- **Direct address:** "unga account" [0:15], "neenga" [2:21, 4:19]. About 8 rhetorical questions in all.
- **Pacing changes:** a game-like cast at 1:36. An on-screen ledger around 3:16 to 3:50, where the speaker says "look at the screen" (that line carries `[?]`, so it is paraphrased).
- **Weak spot (inference):** the 44 s thesis block at 7:04 to 7:48 is abstract and partly `[unclear]`, right before the CTA. That is a drop-off risk.

## 9. Persona & voice
- **Signature phrases:**
  - "So, let's nuke it." [0:39].
  - "Surukkamaa sollanumna" (to put it briefly) [2:17].
  - "theriyumaa?" (you know?) [4:27, 4:34].
  - "Sari ippo" (okay, now) [4:06].
- **Tone:** a friendly teacher who scares you, then calms you.
- **Language mix:** about 37% English words in our token count. Finance terms stay in English (CRR, SLR, deposit, loan, NPA); the connecting sentences are Tamil.
- **Sentences:** about 8.6 words per transcript line. About 140 words per minute of speech.
- **Energy:** moderate, with one comic beat.

## 10. Monetisation & CTA
- **Sponsor:** none in the transcript or the description.
- **CTAs:**
  - A series tease: the next video will decode how credit cards work [7:49 to 7:56].
  - A comment ask: what other topics like this should we make [7:59].
  - "follow pannikkonga" [8:03], then "Subscribe pannikkonga" [8:06].
  - The description asks: how much of your savings is insured?
- **Funnel:** the Instagram rapid-fire reels (19:31 that evening and 10:01 the next morning) end with "comment NUKE for the link" (167K views and 101 comments; 110K and 126 comments).
- **Ending line:** the subscribe ask. No emotional close.

## 11. Payoff
- **Takeaway the viewer can repeat:** the bank keeps only about 3% as cash; the rest is lent, and digital money multiplies. But ₹5 lakh per bank is insured.
- **Practical advice:**
  - Split big savings into ₹5 lakh blocks across banks (₹20 lakh across 4 banks) [6:22 to 6:26].
  - Don't pull out your cash in panic [5:52 to 5:57].
- **Emotional landing:** reassurance and trust in the system.

## 12. Why it performed as it did
- **Evidence:**
  - 12,843 views, 0.92x median, in 10 days.
  - Like% and comment% are both in the bottom quarter of the channel.
  - The Instagram rapid-fire reels (that evening and the next morning) got 167K and 110K, and the YouTube Short "How Much Is In Your Bank Account?" got 48K. So the long-form got about a quarter of its own Short.
  - The reels decode (A.11) says the bank teasers delivered the full payoff in the reel (keep 3%, lend 97%).
- **Hypothesis (inference):**
  1. The reel spent the reveal. The long-form's core twist (₹100 cash vs ₹291 digital) is the same idea the viewer already got for free.
  2. There is no mass Tamil emotion object and no cinema mapping.
  3. The first 11 s talk about dopamine before money comes in.
  4. There is no news trigger.
  5. The video is young.
  - The low like% doesn't mean wide reach here (unlike GTA or IPL), because total views are low too.
- **Most replicable lesson:** when a teaser reel gives away the reveal, the long-form must open on a new, bigger unanswered question (for example, "your money locked for months, like PMC", up front), not repeat the reel's twist.

---

# Card 2: The Genius Business Strategy Behind GTA 6 (3WdBlJcdeSo)

## 1. Basics
- **ID:** 3WdBlJcdeSo
- **Title:** "The Genius Business Strategy Behind GTA 6 #tamil" (with an emoji before #tamil).
- **Upload:** Friday 25 Sep 2026. IST proxy: the Instagram teaser posted the same day at 19:02 (18.4K views, 37 comments). A second teaser followed on 30 Sep at 17:58 (4,810).
- **Duration:** 8:22 (502 s). Speech 497 s (99%).
- **Numbers:** 47,512 views, 663 likes, 71 comments.
  - Like% 1.40 (rank 12 of 13). Comment% 0.149 (rank 12 of 13).
  - Views equal 54% of the 87.6K subscriber count.
- **Tier:** **Hit.** 3.39x median, rank 4 of 13. The best 2026 video after IPL and Who Runs India.
  - 25 days old at the snapshot, about 1,900 views a day (the fastest of these six).
- **People:**
  - Hosts (description): Prabhakaran, Swetha Srinivasan, Anush, Akshay.
  - R&D and scripting: Prabhakaran and Anush.
  - A collaboration with the finance channel Breaking Money.
- **Data note:** `channel_follower_count` reads 876 for this record (the others read 87,600). Likely a scrape error.

## 2. Topic & peg
- **Subject:** gaming business model and pricing psychology.
- **News-pegged:** the GTA 6 pre-order hype.
  - The research file gives the launch date as 19 Nov 2026, so this video went up **55 days before launch**, inside the pre-order window. The reels decode also calls 25-30 Sep "GTA6 during the pre-order hype".
  - The date pre-orders opened is not in the repo.
- **Why this topic for a Tamil audience (inference):**
  - A whole generation played Vice City and San Andreas in ₹10 net centres, with borrowed or pirated CDs.
  - The GTA 6 price is now a real purchase decision for those same young men.
  - Comparing it with Tamil stars' box office ties the game to the audience's cinema obsession.

## 3. Angle
- **Thesis (paraphrase):** GTA 6 is not a game launch. It is a 13-year psychological business plan that turned our childhood piracy into loyalty, and that loyalty into a ₹9,500 sale.
- **Promise [0:37 to 0:45]:** it shows why making us wait 13 years was a profitable decision.
- **Stakes (inference):** you are the target of the anchor and the decoy. If you don't watch, you pay for them without noticing. A second stake for investors: how to profit from the launch (the Breaking Money segment).

## 4. Hook (first 30-60 s)
**The opening, in order**
1. [0:00] A roll-call of seven stars: Rajini, Ajith, Shah Rukh Khan, Allu Arjun, Dulquer, Yash and Vijay. Their films' combined collection for a year is smaller than what "this game" made 3 days before launch, ₹10,000 crore.
2. [0:11] 45 lakh gamers paid in advance (the amount on this line is tagged `[?]`).
3. [0:16] "Idhula twist ennanna" (here's the twist): 9 in 10 buyers skipped the ₹7,500 version and paid ₹9,500.
4. [0:25] A relatable jab: we try on a ₹500 shirt ten times, yet they sold us a ₹9,500 product we never even saw.
5. [0:32] The provocation (line tagged `[?]`, so paraphrased): anyone who thinks this is just a game launch is the world's biggest fool.
6. [0:40] The question: was making us wait 13 years truly a profitable decision?
7. [0:45] The signature: "So, let's nuke it with Breaking Money."

**What kind of hook**
- **Type:** a shock number, measured against Tamil cinema, then a twist, then a provocation, then a question.
- **How fast the topic is stated:** "this game" at 0:00, but the name GTA is first spoken at 0:55 ("GTA 5 release").
  - Inference: the name is held back in speech because the title and thumbnail already carry it.
- **First pattern interrupt:** about 5 s with no speech after the signature (0:45 to 0:53), then a time jump: "2013-ku rewind panni pogalaam" [0:53].

## 5. Structure (beat map)

| Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:52 | Stars vs ₹10,000 cr, 45 lakh gamers, decoy twist, ₹500 shirt, "fool" provocation, the 13-year question, signature with Breaking Money | Hook | 52 s |
| 0:53-1:22 | 2013 rewind: GTA 5 made $815M on day one and $1B in 3 days, faster than Avengers or Avatar; 225M copies sold; "the key question" is why wait 13 years | Scale, then the question | 30 s |
| 1:23-2:19 | The real business, GTA Online: like the PUBG Royal Pass; a car takes 40 missions to unlock or can simply be bought; about ₹80 cr a week; investors prefer steady cash over one-time cinema hits; like Netflix and car subscriptions | **First core answer** (about 17% in) | 57 s |
| 2:20-3:26 | Psychology: the tea-shop confession (₹10 vs ₹15). Trigger 1, the rumoured ₹12,000-14,000 price as an anchor. Trigger 2, the ₹9,500 decoy (90% bought it), like medium vs large popcorn. Trigger 3, digital only, so no CD sharing and a 100% margin | Mechanism 1 | 67 s |
| 3:27-4:28 | Trigger 4, emotion: San Andreas nostalgia (first bike, first car, cheat codes, parents not home, the ₹10 net centre, borrowed CDs, a pirated generation); "you know this well" | Nostalgia confession | 62 s |
| 4:29-5:10 | Second case study: Nestlé in 1970s Japan sold coffee-flavoured candies to children, and 20 years later Japan was the biggest coffee market. Rockstar let piracy slide to earn our loyalty | Proof by analogy | 42 s |
| 5:11-5:55 | Wall Street: pre-sales, the Take-Two share price falling, "buy the rumor, sell the news", revenue guidance ₹56,000 cr to ₹68,000 cr, a ₹12,000 cr gap that GTA 6 must fill; the three-viewpoint line | Investor lens | 45 s |
| 5:56-7:17 | What if GTA 6 flops? 3 trump cards: brands inside the game world (KFC, Kingfisher), music deals, an in-game social feed (Kohli and Dhoni ads). They won't even need them. Climax callback: ₹10 piracy then, a ₹9,500 queue now | Escalation, payoff | 82 s |
| 7:18-8:12 | Investor segment (Breaking Money): Take-Two shares, a video-games ETF, Sony and Nvidia, fractional shares for ₹100-500 | Collab payload | 55 s |
| 8:13-8:22 | Subscribe to both channels | CTA | 9 s |

- **Where the answer lands:** the headline question is answered early (GTA Online at 1:23 to 1:29). The video then stacks new layers on top. The emotional answer comes at the climax (7:08 to 7:16, about 85% in).
- **Countable spines:**
  - "4 Psychological Triggers" [2:44].
  - "3 trump cards" [6:00].
  - "three levels" of investing [7:30], but only partly delivered.
- **Chapters:** about 9 beats. No chapter list in the description; it has a 10-point bullet list instead.

## 6. Storytelling devices
- **Personal confessions:**
  - "Basically naan oru conservative spender" [2:24], with two tea shops, ₹10 and ₹15, and he always picks the ₹10 one.
  - San Andreas is the reason for his first bike ride, car ride and pub visit [3:31 to 3:39].
  - Playing while parents were out [3:53], the ₹10 net centre [4:10], a CD borrowed from a friend [4:13].
- **Third-party story:** Nestlé's coffee candies in Japan [4:31 to 4:52].
- **Analogies:**
  - The PUBG Royal Pass [1:31].
  - A one-time cinema hit vs steady income [2:03].
  - Netflix and car subscriptions [2:12].
  - Medium vs large popcorn in the theatre [3:09].
  - Avengers and Avatar box office [0:59].
  - KFC on in-game fried chicken and Kingfisher on an in-game flight [6:18, 6:24].
  - A Kohli or Dhoni Nike ad inside the game feed [6:58].
  - A closing "heist" line [7:16] (tagged `[?]`).
- **Cinema and culture:** seven stars in line 1; Hollywood comparisons; the net-centre culture of the 2000s.
- **Humour:**
  - The "biggest fool" jab.
  - "namma pasanga enna pannaanga theriyumaa" (guess what our boys did) [3:04].
- **Callback:** the ₹10 net-centre piracy returns at the climax ("₹10 kuduthu thiruttuthanamaaga" [7:08]), set against paying ₹9,500 and standing in line [7:11 to 7:15].
- **Contrast pairs:**
  - ₹10 piracy vs ₹9,500.
  - One-time hit vs recurring cash.
  - The three-viewpoint line: for us a game release [5:49], for Wall Street "an earnings event" [5:51], for Rockstar "a collection day" [5:53].

## 7. Research & evidence
- **Evidence types:**
  - Launch records: GTA 5's $815M on day one, $1B in 3 days, 225M copies.
  - Revenue claims: GTA Online about ₹80 cr a week, and ₹42,000 cr in total (tagged `[?]`).
  - Prices: ₹7,500, ₹9,500, and the rumoured ₹12,000-14,000.
  - The 90% Ultimate share.
  - Company guidance: Take-Two's revenue from ₹56,000 cr to ₹68,000 cr; a $40B company; $8B in net bookings; a ₹17,000 share price.
  - Business theory: anchoring, decoy pricing, "buy the rumor, sell the news".
  - A case study (Nestlé).
  - Not used: vox pops, named reports.
- **Sourcing language:**
  - "the internet was full of the rumour" [2:48].
  - "stock market-la oru famous principle irukku" [5:24].
  - "Take-Two, Wall Street-kku oru direct promise" [5:36].
  - Nothing is attributed to a named source.
- **Count:** about 67 numeric mentions and about 30 distinct figures (about 3.6 per minute).
- **How numbers are introduced:** US data is converted into ₹ crore, except the GTA 5 history, which stays in dollars. Big numbers are always set against something Tamil (star collections, tea prices, a shirt).
- **Fact flags:**
  - The pre-sales number drifts: ₹10,000 cr [0:00], then "₹10 crore `[?]`" [0:11], then "₹9,500 crore `[?]`" [5:13]. The playbook (Appendix C) already flags this drift.
  - The maths doesn't add up: 45 lakh buyers at ₹9,500 or less is at most about ₹4,275 cr, not ₹10,000 cr (my calculation).
  - India prices: the video says ₹7,500 and ₹9,500. The research file has ₹5,999 and ₹7,499 reported, with status CHECK.
  - "3 days before launch" clashes with a launch 55 days after upload.
  - "Go to NASDAQ and buy TTWO" [7:31] is a stock buy call, a compliance risk (playbook Appendix C). The description carries a SEBI disclaimer.
  - The English lines at 7:18 to 7:44 may be Whisper translation (the Tamil-script copy is also English), so they are paraphrased only.

## 8. Retention mechanics
- **Re-hooks (the densest of the batch):**
  - [0:16] the twist.
  - [1:15] "Aana ingadhaan oru mukkiyamaana kelvi" (but here comes the key question).
  - [2:20] a change of gear: put the numbers aside and look at the psychology.
  - [2:47 to 3:13] triggers 1 to 3, counted out loud.
  - [2:52] and [3:24] "And you know what?"
  - [3:04] "guess what our boys did".
  - [3:27] despite all these factors, the key thing is emotion.
  - [4:27] "Aana idhu ungalukku nallaave theriyum" (but you know this well), leading into the case study.
  - [5:19] despite all this, the share price is falling.
  - [5:56] "Idhellaam okay", then "what if it flops?".
  - [6:14] "But yosichu paarunga" (but think about it).
  - [7:01] a reversal: they won't use any of these cards.
  - Spacing: about every 25 to 60 s.
- **Open loop:** "why 13 years?" is set at [0:40] and [1:19], answered at [1:23 to 1:29], then reopened by each trigger.
- **Direct address and questions:** "neenga" [1:44, 6:14 to 6:23]. About 10 rhetorical questions.
- **Pacing changes:** numbers, then psychology (2:20), then a slower personal monologue (3:27), then the case study, then Wall Street, then the hypothetical (6:00), then the English investor segment.

## 9. Persona & voice
- **Signature phrases:**
  - "So, let's nuke it with Breaking Money." [0:45].
  - "Idhula twist ennanna" [0:16].
  - "Simple-aa sollanumnaa" (to put it simply) [3:09].
  - "And you know what?", twice.
- **Tone:** a provocateur and a nostalgic friend. Multiple hosts (4 in the description).
- **Language mix:** about 40% English words. This is pushed up by the possibly machine-translated English at 7:18 to 7:44.
- **Sentences:** about 8 words per transcript line. About 155 words per minute of speech, the fastest of the batch.
- **Energy:** high.

## 10. Monetisation & CTA
- **Sponsor:** no paid sponsor read.
- **Collaboration:** Breaking Money is named at [0:45].
  - Inference: they run the investing segment at 7:18 to 8:12 (Take-Two shares, a video-game ETF, Sony and Nvidia, fractional shares "₹100 or ₹500" through apps [8:04]).
- **Bridge in:** from the "heist worked" line [7:16] to "if you want to profit from every GTA sale" [7:27].
- **Bridge out:** a subscribe ask for both channels.
  - "NukeIt-a subscribe panni vechukkonga" for business, marketing and current affairs [8:13].
  - Then Breaking Money for finance [8:17] (that line is `[unclear]`).
- **Description CTA:** comment "GAMER or INVESTOR?".
- **Ending line:** the subscribe ask for both channels.

## 11. Payoff
- **Takeaway the viewer can repeat:** Rockstar let us pirate GTA as kids to buy our loyalty, and now we pay ₹9,500 and stand in line for it.
- **Practical advice:**
  - Spot the anchor (a high rumoured price) and the decoy (the Ultimate edition) when you buy.
  - An investor angle (shares and ETFs), which is a compliance risk.
- **Emotional landing:** nostalgic amusement, and admiration for having been played.

## 12. Why it performed as it did
- **Evidence:**
  - 47,512 views (3.39x median, rank 4).
  - Like% 1.40 and comment% 0.149 are close to IPL's 1.25% and 0.148%, the pattern the decode notes read as reach far beyond subscribers.
  - The long-form beat its own Short (11K) and its Instagram teaser (18.4K).
  - The tags are 29 GTA-specific search phrases.
- **Hypothesis (inference):**
  1. A worldwide search wave for "GTA 6" in the pre-order window, captured by a search-friendly title.
  2. A childhood object for the Tamil 1990s and 2000s generation.
  3. A Tamil cinema scale comparison in line 1. This is the "fandom as Trojan horse" move from the reels decode, A.27.
  4. A system with countable layers (4 triggers, 3 trump cards).
  5. Collaboration cross-promotion with Breaking Money. Not measurable from our data.
- **Most replicable lesson:** take a global hype object your audience grew up with, open by measuring it against Tamil cinema, and decode the price psychology behind the purchase they are about to make.

---

# Card 3: What Happens When Rich & Poor Kids Studied Together? (dll7jEI4cBA)

## 1. Basics
- **ID:** dll7jEI4cBA
- **Title:** "What Happens When Rich & Poor Kids Studied Together? #tamil" (emoji).
  - `longform_video_list.tsv` says "Study Together". Inference: a small title edit.
- **Upload:** Saturday 1 Aug 2026. IST proxy: the Instagram teaser posted the same day at 17:40 (13.5K views, 22 comments). A second teaser followed on 2 Aug at 10:07 (10.1K, 0 comments).
- **Duration:** 5:51 (351 s). Speech 335 s (95%).
- **Numbers:** 4,024 views, 206 likes, 18 comments.
  - Like% 5.12 (rank 2 of 13). Comment% 0.447 (rank 7, exactly the median).
- **Tier:** **Miss.** 0.29x median, the lowest of all 13. 80 days old.
- **Short form:** the YouTube Shorts on the same topic got 20K and 16K, about 5x the long-form.
- **Hosts:** not listed. Description chapters: 00:00, 01:09, 02:00, 02:59, 03:58, 04:43.

## 2. Topic & peg
- **Subject:** education policy (the RTE Act's 25% free-seat quota), through a behavioural-economics study (Harvard economist Gautam Rao).
- **Pegs:**
  - Tamil Nadu's 2026 RTE admissions record: about 83,000 free seats and about 2.5 lakh applications [0:48]. The 2.5 lakh is tagged `[?]`. The date of the record is not in the repo.
  - The Delhi 2007 policy and the study are evergreen.
- **Why this topic for a Tamil audience (inference):**
  - Tamil parents' private-school aspiration and fee burden.
  - This year's record demand.
  - The class anxiety of richer parents ("will my child's marks fall?").

## 3. Angle
- **Thesis (paraphrase):** rich parents feared their children would suffer sitting next to poor children. The data says marks did not fall, and the rich children became kinder.
- **Promise [0:54 to 1:05]:** what happened in the Harvard study, whether the children's marks were affected, and what free seats do for the economy in the long run.
- **Stakes:**
  - For better-off parents, their child's marks.
  - For poorer families, a free private seat they might miss. The CTA [5:08 to 5:26] frames the viewer as the person who can tell such a family.

## 4. Hook (first 30-60 s)
**The opening, in order**
1. [0:03] A story cold open: in 2007, parents at Delhi's top private schools get a notice that underprivileged children will now study free in their child's classroom ("underprivileged kids-um padikkappogiraargal").
2. This one transcript line runs to 0:34, with about 20 s of no new speech.
   - The Instagram teaser of this opening goes on: the parents grew scared and even went to court.
   - The description lists "Why rich parents went to court".
   - Inference: that fear-and-court beat is in this gap, probably dramatised.
3. [0:34] A researcher tracks 2,000+ children in 17 private schools.
4. [0:39] The results changed the wealthy parents' mindset ("mindset-e total-aa maathiruchu").
5. [0:43] The pivot: this is not just Delhi; in Tamil Nadu the scheme is now in huge demand.
6. [0:48] The record number of applications.
7. [0:54 to 1:05] A 3-question stack.
8. [1:06] The signature, on a line tagged `[unclear]`.

**What kind of hook**
- **Type:** a historical story cold open, then a result tease, then a local statistic, then a question stack.
- **How fast the topic is stated:** within the first 15 s.
- **First pattern interrupt:** the gap inside 0:03 to 0:34, then the Tamil Nadu pivot at 0:43.

## 5. Structure (beat map)

| Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:53 | 2007 notice, parents' fear (gap), 2,000+ children tracked, mindsets changed, TN record demand | Hook | 53 s |
| 0:54-1:06 | 3 questions + signature | Promise | 13 s |
| 1:07-2:15 | RTE rules: 25% free seats at entry level, paid by the government from our taxes. Rule 1: minority schools are exempt. Rule 2: entry level only (LKG or class 1), then free until class 8. Rule 3: distance 1-3 km, apply on the online portal, lottery if oversubscribed | Explainer | 69 s |
| 2:16-2:47 | Study design: a natural experiment; seats allotted by alphabetical order put a rich child next to a poor child (some lines `[unclear]`) | Method | 32 s |
| 2:48-3:45 | Result 1, marks: no impact in Maths or Hindi; a small English gap, explained by English support at home; the fear was baseless | **Core answer** (lands 3:00-3:45, about 51-64% in) | 58 s |
| 3:46-4:39 | Re-hook. Result 2, character tests: volunteering (making greeting cards at weekends), sharing real cash (45% more), a relay race with ₹50-200 prizes (less discrimination) | Second answer | 54 s |
| 4:39-5:07 | Economy: efficiency, wasted talent, the next generation of taxpayers | Big picture | 29 s |
| 5:08-5:51 | Civic CTA: guide families who don't know, the official portal link, comment, subscribe | CTA | 43 s |

- **Sub-questions:** 3.
- **Countable spines:** 3 rules [1:28] and 3 tests [3:57 to 4:22].

## 6. Storytelling devices
- **Stories:**
  - A historical third-party story (Delhi 2007).
  - The researcher as a character (Gautam Rao).
  - The tests told as mini-games: volunteering, money sharing, a relay race.
- **Analogies and metaphors:** none strong. The alphabetical seating is explained as the mechanism, not as a metaphor.
- **Contrast pairs:** rich vs underprivileged; fear vs data; English-speaking homes vs local-language homes [3:16 to 3:25].
- **Cinema, culture, humour, personal confession:** none (evidence).
- **Re-hook phrase:** "Actually kadhai innum mudiyalla" (actually the story isn't over) [3:46].

## 7. Research & evidence
- **Evidence types:**
  - A named academic study (Harvard, the economist Gautam Rao, a natural experiment).
  - The law (RTE Act, 25%).
  - State numbers (TN's 83,000 seats, about 2.5 lakh applications).
  - The official portal address [5:30].
  - Not used: vox pops, cinema, field visits.
- **Sourcing language:**
  - "Government-oda Right to Education Act padi" (as per the RTE Act) [1:14].
  - The study's findings are reported as test results.
- **Count:** about 19 numeric mentions and about 12 distinct figures (about 2.1 per minute, the lowest of the batch).
- **How numbers are introduced:** few and simple. Mostly rule thresholds (25%, 1-3 km, class 8).
- **Fact flags:**
  - "45% adhigamaa" [4:18]: the base is unclear.
  - Study size: the transcript says 2,000+ children in 17 schools; the description says 2,364 students.
  - 2.5 lakh is tagged `[?]`.
  - The 1-3 km distance is stated as a general rule; check Tamil Nadu's own rule.

## 8. Retention mechanics
- **Re-hooks:**
  - [0:39] the result tease.
  - [0:54] the question stack.
  - [1:28] "3 rules".
  - [2:48] "now to what the wealthy parents feared".
  - [3:46] "the story isn't over".
  - [4:39] "what does our country gain from this?"
- **Weak spot:** 1:07 to 2:15 is 69 s of rules with no open question.
  - The playbook says a stretch of 15 s or more with no open question loses attention.
  - Inference: this block, 18 to 38% into the video, is the likely drop-off zone.
- **Suspense:** partly spoiled. Line [0:39] already says the results changed the parents' minds.
- **Direct address:** "ungal kuzhandhaigal" (your children) inside the rules [1:40 to 1:44]; "neengale guide pannalaam" (you can guide them yourself) [5:26].

## 9. Persona & voice
- **Signature phrases:**
  - "Rombave simple-aa solluren" (I'll say it very simply) [1:13].
  - The nuke signature at [1:06], on an `[unclear]` line.
- **Tone:** a calm, civic-minded teacher.
- **Language mix:** about 39% English words.
- **Sentences:** about 7 words per transcript line. About 135 words per minute of speech.
- **Energy (inference from the text):** low to moderate, with no punchline beats.

## 10. Monetisation & CTA
- **Sponsor:** none.
- **Civic CTA:**
  - Help parents who don't know about the scheme [5:11 to 5:26].
  - The official link, rteadmission.tnschools.gov.in [5:30], also in the description [5:33].
- **Comment and subscribe:** the comment ask [5:44] and the subscribe ask ("business and economics breakdown") [5:47] are both on tagged lines.
- **Funnel:** the Instagram teasers stop mid-sentence (cliffhanger cuts, per reels decode A.11) and drew 22 and 0 comments.

## 11. Payoff
- **Takeaway the viewer can repeat:** rich children's marks did not drop when they studied with poor children, and they became more generous and less discriminating.
- **Practical advice:** the RTE rules (minority schools excluded; join at LKG or class 1; within 1-3 km; apply on the portal; lottery) and the portal link.
- **Emotional landing:** hope and civic duty.

## 12. Why it performed as it did
- **Evidence:**
  - 4,024 views, the lowest of 13.
  - But like% 5.12 is the second highest. Inference: the few who watched (mostly subscribers) liked it.
  - The Instagram teasers got 13.5K and 10.1K; the Shorts got 20K and 16K.
- **Hypothesis (inference):**
  1. A policy topic with no money reveal for the viewer. `topic_selection_method.md` lists RTE (4K) under "No opinion debates without a money mechanism".
  2. The hero study is about Delhi, not Tamil Nadu.
  3. No Tamil emotion object.
  4. A 69 s rules block early on.
  5. Instagram limits social-issue content for non-followers (research B.7), which weakens the funnel.
  6. It was posted just before a long posting gap: almost nothing went up on Instagram between 4 Aug and 25 Sep (research B.29), and the next long-form came 55 days later (GTA 6, 25 Sep). So channel momentum was low.
- **Most replicable lesson:** for a policy story, lead with the parent's wallet (fees saved, seats you can claim) and a Tamil family as the main character. Keep the rules to about 20 s, and put the surprising result before the explanation.

---

# Card 4: Why Are Students Protesting at Jantar Mantar? NEET Explained (7wi1If5Xz1g)

## 1. Basics
- **ID:** 7wi1If5Xz1g
- **Title:** "Why Are Students Protesting at Jantar Mantar? | NEET Explained #tamil" (emoji).
  - The description also lists two other titles: "NEET: Good or Bad? The Debate India Is Having Right Now" and "NEET Controversy Explained | Modi Government vs Students?".
  - Inference: titles were being tested.
- **Upload:** Thursday 23 Jul 2026. IST proxy: the Instagram teaser posted the same day at 08:18 (9,543 views, 10 comments). A second teaser followed on 25 Jul at 09:56 (8,211).
- **Duration:** 4:46 (286 s), the shortest of the batch. Speech 279 s.
- **Numbers:** 6,088 views, 255 likes, 53 comments.
  - Like% 4.19 (rank 6). Comment% 0.871 (rank 3 of 13).
- **Tier:** **Miss.** 0.43x median, rank 12 of 13. 89 days old.
- **Short form:** the Short "Why Is Everyone Demanding #BanNEET?" got 71K, about 11.7x the long-form.
- **Hosts:** not listed.

## 2. Topic & peg
- **Subject:** an education-policy debate (NEET).
- **News-pegged:** the Jantar Mantar protests in Delhi, which the description calls "ongoing" at upload, plus the NEET paper leak.
  - The description names Education Minister Dharmendra Pradhan's statements and Sonam Wangchuk's support.
  - The exact dates of the protests and the leak are not in the repo.
- **Timing:** posted 2 days after the Jana Nayagan long-form (21 Jul).
- **Why this topic for a Tamil audience:**
  - Tamil Nadu is the centre of the anti-NEET movement.
  - The AK Rajan committee is Tamil Nadu's own.
  - The script centres on Tamil-medium and government-school students' access to MBBS [1:21 to 1:26].

## 3. Angle
- **Thesis (paraphrase):** Tamil Nadu protests to scrap NEET while the North protests to run it properly. The real problem is 20 lakh students fighting for seats that 90-95% of them can only reach through one door.
- **Promise [0:17]:** explain why the two sets of protests differ, starting from why NEET came at all.
- **Stakes:** a middle-class aspirant has access to only one door, the government seats [3:02 to 3:10].

## 4. Hook (first 30-60 s)
**The opening, in order**
1. [0:00] Tamil Nadu protests against NEET ("NEET vendaam").
2. [0:05] The North protests for NEET, conducted properly ("NEET vendum", "properaa vaikkanum").
3. The lines repeat at 0:02 and 0:09.
   - The Instagram teaser of this opening contains an English clip line.
   - Inference: protest or news clips are cut in here.
4. [0:17] "Idhu yen-endru therindhukolla vendumendraal" (to understand why), followed by the history.

**What kind of hook**
- **Type:** a contradiction plus a news clip.
- **How fast the topic is stated:** at 0:00.
- **No signature line** anywhere in the video.
- **First pattern interrupt:** [0:09 to 0:17], about 6 s with no narration (the clip).

## 5. Structure (beat map)

| Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:16 | TN: no NEET. North: NEET, but run properly | Hook | 17 s |
| 0:17-0:58 | Why NEET came: 40+ different exams before 2016; capitation-fee seats sold for ₹2-5 lakh in black money | Background (pro side) | 42 s |
| 0:59-1:28 | Why many oppose it: exam in 13 languages including Tamil, yet per the AK Rajan committee the Tamil-medium share fell to 1.7% `[?]` | Con side | 30 s |
| 1:29-2:19 | World comparison: the US has no school-exit entrance exam (MCAT after a 4-year degree, 7.5 h, with psychology and reasoning); the UK uses school maths plus a 2-hour aptitude test (UCAT); India picks on marks alone and asked wrong physics questions | Contrast | 51 s |
| 2:20-3:49 | "The main part of this video": 20 lakh+ candidates vs 1,29,000 seats; 100 seats = 39 government, 46 private, 15 abroad ("moonu door", three doors); the middle class gets 1 door, the upper middle class all 3 | **Core answer** (about 49-79% in) | 90 s |
| 3:50-4:16 | The North's reason: the paper leaked a day before; sold for ₹30-35 lakh; it has happened 5 times; the government must take responsibility | Second side | 27 s |
| 4:17-4:40 | Doctors the team asked: keep NEET but run it properly, or hold an exit exam after 4 years of MBBS | Expert voice | 24 s |
| 4:41-4:46 | "Ippa neenga sollunga": NEET, yes or no, or run it properly? Comment | CTA | 5 s |

- **Sub-questions:** 3 (why NEET came, why it is opposed, why the North protests), plus the world comparison.
- **Countable spines:** 2 reasons NEET came [0:20], 3 doors [2:53], 2 doctor answers [4:22].

## 6. Storytelling devices
- **Stories and personal confessions:** none.
- **Metaphor:** the "three doors" [2:53], with seats scaled to 100 [2:42] ("100-aa eduthukkiren", let me take them as 100).
- **Contrast pairs:**
  - Tamil Nadu vs the North.
  - India vs the US vs the UK.
  - The middle class vs the upper middle class.
  - Before vs after NEET.
- **Authority device:** "Idha naan sollala" (I'm not the one saying this): it's the Rajan committee [2:11].
- **Expert voice:** doctors the team asked, unnamed [4:20].
- **Cinema, humour, callbacks:** none.

## 7. Research & evidence
- **Evidence types:**
  - A state committee report (AK Rajan).
  - Exam facts (13 languages; MCAT 7.5 h; UCAT 2 h).
  - Seat and candidate counts.
  - The capitation-fee range.
  - The leak price and its frequency.
  - Doctors consulted.
- **Sourcing language:**
  - "AK Rajan committee report padi" (as per the AK Rajan committee report) [1:12].
  - "Rajan committee-ye idha mention panniyirukkaanga" [2:11].
  - "solraanga" (people say) for the leak price [4:05].
- **Count:** about 31 numeric mentions and about 15 distinct figures (about 3.1 per minute).
- **How numbers are introduced:** the scale-to-100 device turns 1,29,000 seats into a picture you can count.
- **Fact flags:**
  - "14.44" [1:12] has no unit, and the 1.7% is tagged `[?]`.
  - "MCAT" and "UCAT" are `[?]` guesses (transcripts README).
  - The 15 "abroad" seats sit inside an Indian seat count (a method problem; inference).
  - The leak price and "5 times" are not attributed to anyone.
  - The description promises "Coaching industry & rising costs", but the script never covers coaching (evidence: the transcript).

## 8. Retention mechanics
- **Re-hooks:**
  - [0:17] the "to understand why" pivot.
  - [0:59] "now let's see why so many oppose it".
  - [1:29] "Sari, all over the country..." (okay, how do other countries pick doctors?).
  - [2:20] "Ippa-thaan indha video-voda oru main-aana part-kke varom" (now we come to the main part of this video).
  - [4:17] "Ippa idhu ellaame irukkattum" (leave all that aside).
- **Rhetorical questions:** about 5.
- **Direct address:** "neenga" [4:41]; "ungalukku innum oru option" (you still have one more option) inside the 3:17 run-on line.
- **Pacing:** one 30 s run-on line (3:17 to 3:47) carries the whole upper-middle-class argument. Inference: it is dense and hard to follow.

## 9. Persona & voice
- **Signature phrases:** none. "Sari" works as a turn marker [1:29].
- **Tone:** a neutral explainer, careful to stand behind sources ("Idha naan sollala").
  - Inference: a defensive neutrality on a politically charged topic.
- **Language mix:** about 40% English words.
- **Sentences:** about 6 words per transcript line. About 138 words per minute of speech.
- **Energy:** moderate.

## 10. Monetisation & CTA
- **Sponsor:** none.
- **CTA:** only a binary comment ask, "NEET venumaa vendaamaa" (NEET, yes or no?) [4:42]. No subscribe ask in the transcript.
- **Description:** asks three questions (continue, reform, or replace) and calls the video "both sides".
- **Ending line:** the comment ask.

## 11. Payoff
- **Takeaway the viewer can repeat:** 90-95% of aspirants can only reach 39 of every 100 seats.
- **Practical advice:** none for the viewer. The doctors' two fixes are policy ideas.
- **Emotional landing:** unresolved. Opinion is invited instead of a verdict.

## 12. Why it performed as it did
- **Evidence:**
  - 6,088 views (0.43x median, rank 12).
  - Comment% 0.871 is third of 13, with 4.8 likes per comment, the most comment-heavy ratio in the batch.
  - The Short got 71K.
- **Hypothesis (inference):**
  1. A debate the Tamil audience has heard for years, with no new money reveal (topic method hard filter).
  2. The neutral ending gives no answer to take away.
  3. The shortest video, with no signature, no subscribe ask and no cinema.
  4. Posted 2 days after the Jana Nayagan video and its teasers, so the two competed for the same viewers' attention.
  5. Instagram's limits on political and social content weaken the funnel (research B.7).
- **Most replicable lesson:** debates earn comments, not reach. If you cover one, build it around a money mechanism (here, the coaching industry the description promised) or keep it as a Short.

---

# Card 5: Can Jana Nayagan REALLY Cross ₹1,000 Crore? (0mmOUEluVG4)

## 1. Basics
- **ID:** 0mmOUEluVG4
- **Title:** "Can Jana Nayagan REALLY Cross ₹1,000 Crore? #tamil" (emoji).
- **Upload:** Tuesday 21 Jul 2026.
  - IST proxy: the Instagram teaser at 19:33 the same day (23.2K views, 53 comments). It says a full YouTube video is ready and asks viewers to comment "CM" for the link, so the long-form was live by 19:33 IST.
  - The Hindi-market clip from this video followed on 22 Jul at 15:53 (112K).
- **Duration:** 7:02 (422 s). A tribute song runs from 6:37 to the end. Speech 386 s.
- **Numbers:** 8,354 views, 478 likes, 82 comments.
  - Like% 5.72 (rank 1 of 13). Comment% 0.982 (rank 1 of 13).
- **Tier:** **Miss on reach.** 0.60x median, rank 11 of 13. But it has the best engagement on the channel. 91 days old.
- **Short form:** the Shorts "Will Vijay Create History With Jana Nayagan?" (305K) and "Will Jana Nayagan Hit ₹1,000 Crore?" (21K).
- **People:**
  - Hosts (description): Prabhakaran, Swetha Srinivasan and Suresh of First Selfie (a guest from another channel).
  - R&D and scripting: Prabhakaran.
- **Data note:** `channel_follower_count` reads 876 here too (likely a scrape error).
- **Chapters:** the description has 8 chapters, and they match our Whisper timestamps within a second or two.

## 2. Topic & peg
- **Subject:** film economics.
- **News-pegged:** posted **2 days before** the 23 Jul 2026 release (reels decode).
  - Also in the news: footage from the film leaked, and the OTT offer fell (dates not in the repo).
  - Vijay was sworn in as Tamil Nadu's Chief Minister on 10 May 2026, 72 days earlier (research file), so this was his farewell film.
- **Why this topic for a Tamil audience:** Vijay is the biggest mass star, it is his "last film", and fans argue about box-office numbers.

## 3. Angle
- **Thesis (paraphrase):** ₹1,000 crore is gross, not profit. With a ₹500 cr budget and an OTT deal hurt by the leak, even ₹1,000 cr barely breaks even, unless fans watch it again and again.
- **Promise [0:33 to 0:37]:** learn every way a film earns money, then judge for yourself whether it can reach 1,000.
- **Stakes:**
  - Headline "1,000 crore" claims mislead the public [5:55 to 6:00].
  - The producer's money is at risk.
  - For fans, their repeat tickets decide the outcome [6:14 to 6:20].

## 4. Hook (first 30-60 s)
**The opening, in order**
1. [0:03] "Namma Vijay anna-vudaiya Jana Nayagan padam 1,000 crore adikkumaa adikkaadhaa" (will our Vijay anna's Jana Nayagan hit ₹1,000 crore or not).
2. [0:07] The bigger problem: the budget is said to be about ₹500 crore.
3. [0:18] If that is true and the film doesn't make 1,000 crore, there is no profit (paraphrased; the line has a `[?]`).
4. [0:33] To know whether it will, first understand every way a movie earns.

**What kind of hook**
- **Type:** a fandom question, then stakes (the budget), then a promise to teach the mechanism.
- **How fast the topic is stated:** at 0:03.
- **No signature line.**
- **First pattern interrupts:**
  - About 6 s with no speech at 0:07 to 0:18 and again at 0:23 to 0:33 (inference: film visuals or music).
  - A news clip about the leak at 1:10 to 1:16 (Whisper translated it, so it is not quoted).

## 5. Structure (beat map)

| Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:36 | ₹1,000 cr question, ₹500 cr budget, no profit below 1,000 | Hook | 36 s |
| 0:37-1:05 | Money before release: OTT ₹120 cr ("Tamil cinema-laye highest", the highest in Tamil cinema), satellite ₹55 cr, together ₹175 cr | Setup | 29 s |
| 1:06-1:36 | "Aanaal inga thaan oru periya problem start aachu" (but this is where a big problem began): footage leak (news clip), OTT offer down to about ₹50 cr, no deal yet | Twist | 31 s |
| 1:37-2:02 | 5 rights: theatrical, OTT (Amazon, Netflix), satellite (Sun TV, Vijay TV), audio (Spotify, YouTube), overseas (US, UK) | Explainer list | 26 s |
| 2:03-2:47 | Ticket split 4 ways (government, theatre owner, distributor, producer): a ₹160 `[?]` PVR ticket, ₹24 GST, ₹136 net, ₹55-70 to the producer | Follow one ticket | 45 s |
| 2:48-3:48 | Producer vs distributor: commission model (the distributor as a "delivery boy") vs minimum guarantee (a ₹60 cr example); who carries the risk; extra profit split about 50-50 | Mechanism | 61 s |
| 3:49-4:08 | Multiplex sliding scale (50-50 in week 1, then more to the theatre) vs flat single-screen terms; so the first weekend matters | Mechanism | 20 s |
| 4:09-4:57 | "Ippodhu indha math-a Jana Nayagan-ukku apply panni paarunga" (now apply this maths to Jana Nayagan): ₹300-350 cr still to recover from theatres; TN caps tickets at ₹160-200; field trip to Bangalore (₹800 tickets, no cap under 75 seats); the Hindi market is key (Leo's Hindi version made only ₹40-60 cr) | Apply + field proof | 49 s |
| 4:58-5:23 | Reality check: Rajinikanth's 2.0 (2018) had a budget of about ₹550 cr and made about ₹700 cr gross, yet margins were "very very thin" | Failure case | 26 s |
| 5:24-6:00 | Final calculation: about ₹1,000 cr gross needed; ₹35 cr a day for 28 days; next time you see "₹1,000 cr blockbuster", it's just gross, and less than half reaches the producer | **Core answer** (about 78-85% in) | 37 s |
| 6:01-6:35 | Angle flip: "Namma Thalapathy thaan" (our Thalapathy himself) is the film's big advantage: fans will watch his last film 3-4 times and pay up to ₹500 instead of ₹170; the answer will only come after release | Emotional turn, open loop | 35 s |
| 6:36-7:02 | Tribute: a spoken farewell phrase, then a song (lyrics not transcribed) | Emotional close | 27 s |

- **Sub-questions:** about 4 implied (income streams, ticket split, distributor deals, theatre shares), then the final sum.
- **Countable spines:**
  - 5 rights [1:37 to 2:03].
  - A 4-way ticket split [2:09].
  - 2 deal models [2:51].
  - 2 theatre types [3:51].

## 6. Storytelling devices
- **Follow one ticket:** ₹160 `[?]`, then ₹24 GST, then ₹136 net, then ₹55-70 to the producer [2:16 to 2:38].
- **Analogies:**
  - The distributor as "Kind of oru delivery boy" [2:58].
  - A ₹60 cr minimum-guarantee example [3:14].
- **Field visit:** "Bangalore-kku direct-aa travel panni paathom" (we travelled to Bangalore ourselves to check) [4:31].
- **Failure case:** 2.0 [4:58 to 5:22]. The news channels called it a record-breaking blockbuster [5:13], but the profit was thin [5:20].
- **Cinema references:** Vijay ("Namma Vijay anna" [0:03], "Namma Thalapathy" [6:05]), Leo [4:42], Rajinikanth's 2.0, Sun TV, Vijay TV, PVR.
- **Two-host banter:** "Illa illa neengale mudichurungal" (no, no, you finish it) [5:26], a hand-off between hosts.
- **Myth bust:** a ₹1,000 cr headline is gross only [5:55 to 6:00].
- **Emotional flip:** repeat viewing and celebration [6:03 to 6:28], then a tribute ending.

## 7. Research & evidence
- **Evidence types:**
  - Trade reports (OTT ₹120 cr, satellite ₹55 cr).
  - A news clip (the leak).
  - Industry deal structures (commission vs minimum guarantee; sliding scale).
  - The TN ticket-price cap.
  - A field visit (Bangalore's ₹800 ticket and the 75-seat rule).
  - A historical comparison (2.0).
  - An arithmetic model (28 days × ₹35 cr).
- **Sourcing language:**
  - "Reports padi" (as per reports) [0:48].
  - "solgiraargal" (they say) [5:32, 5:36].
  - The news channels' claims are quoted only to be debunked [5:13].
- **Count:** about 61 numeric mentions and about 28 distinct figures (about 4.0 per minute). 16 `[unclear]` marks, the most in the batch.
- **How numbers are introduced:** almost every claim is turned into a split of one ticket or one budget. The GST is pulled out of the ticket price before the shares are shown.
- **Fact flags:**
  - Satellite rights are ₹55 cr at [0:54] but ₹64 cr at [5:39], which is inconsistent.
  - ₹160 `[?]` is inferred from the speaker's own maths (transcripts README).
  - The TN ₹190 cap could not be verified (research file).
  - The outcome: the film ended at about ₹325 cr lifetime (`longform_topic_backlog.md`), so reality answered the forecast with "no".
  - The Instagram teaser gave break-even as "minimum 800 crore", while the long-form says about ₹1,000 cr gross.
  - The tag list includes "jantar mantar" (from the NEET video posted 2 days later). Inference: the tags were edited later, or copied over.

## 8. Retention mechanics
- **Re-hooks:**
  - [1:06] the leak problem.
  - [2:03] does your ticket money go fully to the producer? No.
  - [3:49] the theatre owner's game.
  - [4:09] apply the maths to Jana Nayagan.
  - [4:31] the field trip.
  - [4:58] the 2.0 reality check.
  - [5:28] "Ippa Jana Nayagan-udaiya final calculation-kku varalaam" (now to Jana Nayagan's final calculation).
  - [6:01] the angle flip.
- **Open loop left open on purpose:** "the answer will only be known after release" [6:32]. The description then asks viewers to comment their predicted final collection and their city's ticket price.
  - Inference: this design drives comments (comment% 0.982 is the channel's highest).
- **Direct address:** "neenga" [2:16, 5:55]; "paarunga" (look) [4:09].

## 9. Persona & voice
- **Signature phrases:** no nuke line. The fan-insider possessives: "Namma Vijay anna", "Namma Thalapathy".
- **Tone:** an analyst who is also a fan, with two hosts and a guest.
- **Language mix:** about 42% English words.
- **Sentences:** about 6.7 words per transcript line. About 139 words per minute of speech.
- **Energy:** moderate, rising at the flip.

## 10. Monetisation & CTA
- **Sponsor:** none.
- **Collaboration:** First Selfie (a Tamil cinema channel; host Suresh), credited in the description.
- **CTA in the video:** none. The video ends on the tribute song.
- **CTA in the description:** comment the final collection and your city's ticket price; subscribe for "business and movie economics breakdowns".
- **Funnel:** the Instagram teaser's keyword comment ("CM").
- **Ending line:** the spoken farewell phrase at [6:36], then music.

## 11. Payoff
- **Takeaway the viewer can repeat:** a ₹1,000 crore headline is gross; the producer keeps less than half, and of your ticket only about ₹55-70 reaches the producer.
- **Practical advice:** read box-office claims critically. (No money action for the viewer.)
- **Emotional landing:** fan pride and farewell.

## 12. Why it performed as it did
- **Evidence:**
  - 8,354 views (0.60x median, rank 11).
  - Like% 5.72 and comment% 0.982, both #1 of 13.
  - The 305K Short and the 112K Instagram Hindi-market clip took the fandom reach.
- **Hypothesis (inference):**
  1. A forecast with a 2-day shelf life. The 23 Jul release answered the question, and the film ended near ₹325 cr, so search after release went to results, not predictions. `topic_selection_method.md` lists this: "No forecasts the event can overtake".
  2. Fans engaged deeply, but non-fans had little reason to click.
  3. The audio is muddy in places (16 `[unclear]` marks, a news clip, several voices).
  4. No subscribe ask, and a song ending.
  5. A high number load (4 a minute).
- **Most replicable lesson:** take a star release and turn it into an evergreen mechanism ("Where does your ₹160 ticket go?"). Use the "will it hit ₹X" forecast only for Shorts and teasers.

---

# Card 6: India's Secret Gold Move (0zqJ-rUnI4A)

## 1. Basics
- **ID:** 0zqJ-rUnI4A
- **Title:** "India's Secret Gold Move #tamil" (emoji).
  - The description's headline is "Why Modi Wants Indians To STOP Buying Gold", which is also the title of the 32K Short.
  - Inference: a title variant.
- **Upload:** Thursday 14 May 2026. IST proxy: the Instagram teaser at 18:04 the same day (11.3K views, 40 comments). An RBI-gold reel followed on 15 May at 16:58 (21.1K).
- **Duration:** 7:10 (430 s). Speech 423 s (98%).
- **Numbers:** 14,033 views, 670 likes, 61 comments.
  - Like% 4.77 (rank 5). Comment% 0.435 (rank 8).
- **Tier:** **Average.** Exactly 1.00x median: it is the channel's median video, rank 7 of 13. 159 days old.
- **Short form:** the Shorts got 32K and 23K.
- **People:** host Prabhakaran only; R&D and scripting, Prabhakaran (description).

## 2. Topic & peg
- **Subject:** macroeconomics (forex reserves, the rupee, gold imports), told through the viewer's wallet.
- **News-pegged:** Modi's appeal of 10 May 2026, posted **4 days later**.
  - Also in the news: the RBI bringing 168 tonnes of gold home, oil prices after the US-Iran war, US tariffs.
- **Why this topic for a Tamil audience (inference):**
  - Gold means weddings and family savings.
  - Titan and Kalyan are household jewellery names.
  - Gulf and Dubai trips are common.

## 3. Angle
- **Thesis (paraphrase):** Modi tells you not to buy gold while the RBI quietly brings gold home, and both are right. Your gold sends dollars out; the RBI's gold is a safe investment kept in India.
- **Promise [1:05 to 1:17]:** the real reason behind this economic crisis, broken down very simply.
- **Stakes:**
  - A weak rupee makes your iPhone, petrol and Dubai trip costlier [4:28 to 5:14].
  - Sri Lanka in 2022 is the worst case [4:06 to 4:18], though "India ippa andha stage-la illa" (India isn't at that stage now) [4:20].

## 4. Hook (first 30-60 s)
**The opening, in order**
1. [0:02] News-quote open: on May 10 the Prime Minister made a big request of Indians.
2. The list of asks [0:07 to 0:24]: avoid foreign trips for a year, cut petrol use, work from home one day a week, buy Made in India.
3. [0:27] Above all, don't buy gold for a year ("gold-e vaangaadheenga").
4. [0:35 to 0:41] The next day, Titan and Kalyan shares crashed up to 10%, and thousands of crores of market value vanished in a day.
5. [0:45] "Aanaa inga niraiya perukku theriyaadha oru vishayam" (but here's something most people don't know).
6. [0:50] The RBI silently made a big move ("RBI silent-aa oru periya move").
7. [0:52] It brought 168 tonnes of gold home from vaults abroad.
8. [0:57 to 1:04] The RBI now holds 880 tonnes, 77% of it in India.
9. [1:05] If people mustn't buy gold, why did the RBI bring gold in?
10. The signature "So let's nuke it" is in the Gemini copy only. Whisper has a garbled `[?]` line at [1:17] in the same spot.

**What kind of hook**
- **Type:** a news-quote open, then a market shock, then a contradiction (the government says don't buy, the RBI buys).
- **How fast the topic is stated:** at 0:02 (the appeal), with gold at 0:27.
- **First pattern interrupt:** [0:07 to 0:16], about 5 s with no narration.
  - The Instagram teaser of this opening contains an English news-anchor line about Modi's appeal.
  - Inference: that news clip sits here.
- **Cross-check:** the playbook says the nuke signature is "absent or inaudible" in Gold. The Gemini copy has it, so the playbook line needs a fix.

## 5. Structure (beat map)

| Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:34 | Modi's 10 May asks: trips, petrol, work from home, Made in India, no gold | Hook (news) | 34 s |
| 0:35-1:04 | Jewellery shares crash 10%; the RBI quietly brings home 168 t; 880 t, 77% in India | Shock + contradiction | 30 s |
| 1:05-1:19 | Two questions, the promise, the signature (Gemini) | Promise | 15 s |
| 1:20-3:08 | 3 reasons for the appeal: (1) US tariffs, with a $100 to $150 example; (2) the US-Iran war and oil from $70 to $126 in 5 days, 85% imported; (3) foreign investors pulling out $21B. Result: forex down $38B in 9 weeks, rupee at a record low of ₹95.36 | Cause chain | 109 s |
| 3:09-4:27 | What forex reserves are ("country-yin bank account", the country's bank account), and their 3 uses; import cover of 11 months vs Bangladesh 3, Pakistan 2, Sri Lanka 2022 under 1 | Concept + benchmark | 79 s |
| 4:28-5:15 | Wallet: $1 from ₹84 to ₹95; an iPhone from ₹84,000 to ₹95,000; petrol; a Dubai trip from ₹1 lakh to ₹1.13 lakh; every import costlier | Personal stakes (about 62% in) | 48 s |
| 5:16-5:43 | Why gold: 800-900 t imported, 50% for weddings, worth $72B; postponing 30% saves $22B | Mechanism | 28 s |
| 5:44-6:54 | Why the RBI bought: your gold = dollars out + 3% GST + 15-20% making charges, "purely oru consumption expense" (Gemini); the RBI's gold = a currency swap, raw metal, no dollar outflow. The real reason: wartime access, as happened to Russia in 2022 | **Core answer** (about 80-97% in) | 71 s |
| 6:55-7:10 | Verdict: both are right ("nalladhukku-thaan", it's for the good) [6:57 to 6:59]; subscribe | Verdict, CTA | 16 s |

- **Sub-questions:** 2 (why the appeal, why the RBI bought).
- **Countable spines:** 3 reasons [1:23 to 2:55], 3 uses of forex reserves [3:28 to 4:01], 2 reasons the RBI bought (Gemini, about 6:00 to 6:53).

## 6. Storytelling devices
- **Analogies:**
  - Forex reserves as the country's bank account and an "international savings account maadhiri" (like an international savings account) [3:16 to 3:19].
  - The tariff explained on a $100 product [1:51 to 2:04] ("simple-aana example-oda solren", I'll explain with a simple example).
- **Wallet examples:** the iPhone [4:35 to 4:46], petrol [4:54], a Dubai trip [5:06].
- **Benchmarks:** Bangladesh, Pakistan, Sri Lanka 2022 [4:01 to 4:18]; Russia 2022 [6:44].
- **Contrast pairs:** Modi vs the RBI; your gold (consumption) vs the RBI's gold (investment); India vs Sri Lanka.
- **Cinema, humour, personal story:** none (evidence).
- **Callback:** the ending returns to the opening contradiction and resolves it ("both are right").

## 7. Research & evidence
- **Evidence types:**
  - A government speech (news clip).
  - The stock-market reaction.
  - RBI reserve data (168 t, 880 t, 77%).
  - Trade-policy tariff rates.
  - Oil prices and the 85% import dependence.
  - Foreign investor outflows ($21B) and the forex drain ($38B in 9 weeks).
  - The record-low rupee (₹95.36).
  - Import cover by country.
  - Gold import volume and value.
  - GST and making charges.
- **Sourcing language:** almost none in speech ("Neraya perukku nyaabagam irukkum" (Gemini), many will remember). The description says "publicly available reports".
- **Count:** about 60 numeric mentions and about 35 distinct figures (about 4.9 per minute, the highest of the batch).
- **How numbers are introduced:** each macro number is followed by a wallet translation. For example: the dollar from ₹84 to ₹95, so the iPhone from ₹84,000 to ₹95,000.
- **Fact flags (playbook Appendix C):**
  - "26% + 25% = 51%" [1:28 to 1:38] should be 50%. The video's own example uses 50% [1:58].
  - "second largest import oil": oil is the largest import.
  - Russia's frozen assets were forex reserves held abroad.
- **Transcript issues:** Whisper machine-translated 5:53 to 6:18 and 1:46, so those parts are not quoted from Whisper.

## 8. Retention mechanics
- **Re-hooks:**
  - [0:45] the "most people don't know" line.
  - [1:05] the question pair.
  - [1:25], [2:16] and [2:38] reasons 1 to 3.
  - [3:09] "Sari": how does this hit daily life?
  - [4:28] "Sari, ippa, rupees weak aanaa enna nadakkum?" (okay, now what happens when the rupee weakens?).
  - [5:16] why gold.
  - [5:44] why did the RBI buy.
  - [6:33] "to the real reason".
  - [6:35] "Ippa yosichu paarunga" (now think about it).
- **Turn marker:** "Sari" (okay) starts about 4 to 5 chapters.
- **Open loop:** "why did the RBI bring gold home?" is set at 0:50 to 1:05 and answered at 5:44 to 6:53. It stays open more than 5 minutes.
- **Direct address:** "neenga Dubai poreengannaa" (if you go to Dubai) [5:06].

## 9. Persona & voice
- **Signature phrases:**
  - The nuke line (Gemini).
  - "Simple-aa sollavendumnaa" (to put it simply) [3:15].
  - "Sari" turns.
- **Tone:** a calm economics teacher, reassuring, and neutral on politics ("both are right").
- **Language mix:** about 44% English words in the Gemini copy (Whisper's 48% is inflated by translated lines).
- **Sentences:** about 5.4 words per Whisper line (short, punchy lines). About 134 to 143 words per minute of speech.

## 10. Monetisation & CTA
- **Sponsor:** none.
- **CTA:** one subscribe ask at the end, framed as "there's a lot of world politics behind news like this" [7:01 to 7:06].
- **No comment ask** in the transcript.
- **Funnel:** the Instagram teasers are cliffhanger cuts (reels decode A.11: Modi gold "2 reason irukku").
- **Ending line:** the subscribe ask.

## 11. Payoff
- **Takeaway the viewer can repeat:** your gold is a spend that pushes dollars out of India; the RBI's gold is an investment kept at home. Both moves protect the rupee.
- **Practical advice:** postponing gold purchases helps (the 30% that saves $22B). Expect import prices (phones, petrol, foreign trips) to rise.
- **Emotional landing:** reassurance (India is not Sri Lanka) and a sense of national purpose.

## 12. Why it performed as it did
- **Evidence:**
  - 14,033 views, exactly the channel median.
  - Like% 4.77.
  - The direct-peg Instagram reels got 11.3K and 21.1K. The reels decode (A.18) says direct news pegs that month did worse than mood-pegged evergreen reels.
  - The Shorts got 32K and 23K.
- **Hypothesis (inference):**
  1. The 4-day peg gave the video a floor.
  2. But it opens on a news quote, which the reels decode (A.12) ranks as the weakest hook type.
  3. Its macro-first order delays the wallet hit until 4:28 (62% in).
  4. No Tamil cinema or mass-emotion object, unlike the hits.
  5. Probably many rival explainers in the same news week (not measurable here).
- **Most replicable lesson:** in a macro story, put the wallet translation (iPhone, petrol, wedding gold) in the first 30 s, and make the contradiction (Modi vs the RBI) the title promise.

---

## Cross-batch patterns (from these six)

**Evidence**
1. **Only GTA 6 hit (3.39x median).**
   - It is the only video that opens by measuring the topic against Tamil cinema, the only one with a personal nostalgia confession, and the only one riding a global search wave.
   - It is also the only one whose long-form beat its own Shorts (4.3x).
2. **Engagement is inverse to reach in this batch.**
   - The three misses lead on like% (Jana Nayagan 5.72, RTE 5.12, NEET 4.19).
   - Jana Nayagan and NEET also lead on comment% (0.982 and 0.871).
   - GTA and Banks are at the bottom on both. GTA's 1.40% matches the IPL hit's 1.25%.
3. **No paid sponsor in any of the six.** Two use creator collaborations: Breaking Money (GTA) and First Selfie (Jana Nayagan).
4. **"So, let's nuke it" appears in 4 of 6:**
   - Banks 0:39, GTA 0:45, RTE 1:06 (`[unclear]` line), Gold about 1:17 (Gemini only).
   - It is absent from NEET and Jana Nayagan.
   - Correction for the playbook: Gold has it in the Gemini copy.
5. **Every video has a countable spine:**
   - Banks: 3 characters and 3 layers.
   - GTA: 4 triggers and 3 trump cards.
   - RTE: 3 rules and 3 tests.
   - NEET: 3 doors.
   - Jana Nayagan: 5 rights and a 4-way split.
   - Gold: 3 reasons and 3 uses.
   - So the spine alone does not separate the hit from the misses.
6. **Three use a failure case for stakes:** PMC (Banks), 2.0 (Jana Nayagan), Sri Lanka and Russia (Gold).
7. **Number density doesn't track performance:** RTE has 2.1 a minute and Gold 4.9 a minute, both are average or below, and GTA sits in between at 3.6.
8. **Posting days:** Thu ×2, Sat ×2, Fri, Tue.
   - On 5 of 6 upload days, the Instagram teaser went up between 17:40 and 19:33 IST. NEET's went up at 08:18.
   - Two teasers prove the long-form was live by about 19:30 IST.

**Inference (hypotheses to test across all 12 talking videos)**
- The hit answers its headline question early (17% in) and then keeps adding layers. The misses hold the core answer until 46-97% in. With only six videos, this is a hypothesis, not a rule.
- A topic does well in long-form when it is search-led and grew up with the audience (GTA). It is used up in short form when it is a single reveal (Banks' 3%), a fandom forecast (Jana Nayagan) or a debate (NEET).

## Data issues found in this batch
- No upload time (IST) is stored for long-form videos. Fix: re-pull with yt-dlp `timestamp` or from the YouTube API.
- `channel_follower_count` is 876 instead of 87,600 for GTA 6 and Jana Nayagan.
- Titles differ between `longform_video_list.tsv` and `video_meta.json` (Banks, RTE). So titles may have been changed after upload.
- The Gemini SRT timings for the gold video are stretched (they end at 9:14 for a 7:10 video).
- Possibly machine-translated English in Whisper: GTA 7:18 to 7:44, Gold 1:46 and 5:53 to 6:18, Jana Nayagan 1:10 to 1:16.
- Video ages run from 10 days (Banks) to 159 days (Gold), so views are not like-for-like.

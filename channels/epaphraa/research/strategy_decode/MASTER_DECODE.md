# Epaphra (@epaphraa): master strategy decode

**What this is.** One file that pulls together every per-video card (9 batches, 41 case-study videos), the channel numbers file and the strategy brain framework. It answers, lens by lens: how Epaphra picks topics and knows they will work, when he posts and why, the angle formula, the research method, the script blueprint (beat by beat, with seconds and word counts), the hook library, retention devices, voice, storytelling, evidence, CTAs and sponsors, what makes a hit or a miss, what can be copied, and the 20 rules that matter most. It ends with 3 fully annotated example scripts.

**Written:** 24 Oct 2026. Analysis only. This is the input for the Epaphra Mission page, the Epaphra research skill and the Epaphra scripting skill.

---

## 0. Read me first

### 0.1 Sources (all read in full)
- `channels/epaphraa/research/strategy_decode/cards/batch_01.md` to `batch_09.md` (41 video cards, 12 sections each).
- `channels/epaphraa/research/strategy_decode/channel_data_and_timing.md` (all 104 dated long-form uploads: cadence, slots, formats, titles, sponsors, podcast, engagement drift).
- `docs/strategy_brain_framework.md` (the 30 lenses, 15 evidence rules, scoring rubric, templates).
- `docs/strategy_skill_requirements_from_user.md` (what the user wants in the final pages and skills).
- New counts for this file, run on the 41 transcripts and the TSV (scripts in `scratchpad/tools/master/`: `beats.py`, `all41.py`, `lnmap.py`). These give words per beat, words in the first 60 seconds, numbers per minute, first-number time and "you vs we" ratios.

### 0.2 Data level
**L2.** We have transcripts (41 case studies), titles, upload times, views, likes, comments, tags, descriptions and chapters. We do **not** have thumbnails, click-through rate, retention curves, traffic sources, comment text, Shorts or Instagram data, or ad spend. Every "why it worked" line is an inference unless it is a count.

### 0.3 Tags used in this file
- **E** = evidence (a count, a timestamp or a number from the repo files).
- **I** = inference (my reading; can be wrong).
- **X** = external fact (outside the repo; check before reuse).
- **Grade A** = strong (2+ signals, groups of 6+, holds inside one era). **B** = likely. **C** = hypothesis.
- **R / A / P** = replicable by anyone / adapt (needs our own version) / personality or access dependent.

### 0.4 One tier rule for the whole file
The batch cards used 5 different tier rules. This file uses one:
- **Hit** = top quartile of the 41 (283,029 views or more). 10 videos.
- **Miss** = bottom quartile (96,072 views or fewer). 10 videos.
- **Average** = the 21 in between.
- Every claim also gets an era check, because the channel grew: 2024 median 63,486 (n=4), 2025 median 133,587 (n=8), 2026 median 209,656 (n=28).

| Hits (10) | Views | x median | Misses (10) | Views | x median |
|---|---|---|---|---|---|
| Dark skin (YGVdJ1ILQ30) | 486,051 | 2.73 | IT in 5 mins (6c0vhEi70pQ, 2024) | 94,254 | 0.53 |
| Don't Invest in Your 20s (LC7v1onTPtI) | 394,856 | 2.21 | Everything Expensive (Vm5bmuawqRM) | 91,848 | 0.52 |
| Tiredness Is a Lie (Q9Jw_QdRd5I) | 391,297 | 2.19 | Talent Stack (1PtRiRbdQ2s, 2025) | 89,415 | 0.50 |
| Why Do Men Rape? (d0VGwJeFVwA) | 373,532 | 2.09 | Sterlite Reopen? (-6pfUvkCP8Y) | 86,427 | 0.48 |
| Don't get married (r-9U-U9Wu34) | 367,188 | 2.06 | 5 AI Proof Skills (V6Sf196hAOU, 2025) | 84,650 | 0.47 |
| 8 AI Tools (h_R3FafQrU8, 2025) | 357,348 | 2.00 | Ambanis / Reliance (trw_V6MEDuA, 2 days old, provisional) | 73,333 | 0.41 |
| Should You Buy Gold in 2026? (PRMgf_IE6VU) | 340,022 | 1.91 | Smart People Stay Poor (enjynopqx3w, 2025) | 49,674 | 0.28 |
| Chess Superpower (4Ix09pTY6BY) | 315,785 | 1.77 | Buying Things You Don't Need (oaFX4bIWuQk, 2024) | 32,718 | 0.18 |
| Government Keeps You Poor (kfw_aRvB0JE) | 306,153 | 1.72 | $1.4B Selling Water (mN8ZJef6fhA, 2024) | 17,648 | 0.10 |
| How to Choose a Leader (iYBzPI0sHx4) | 289,174 | 1.62 | Money and Wealth (VI5kWyxfpTc, 2023) | 9,317 | 0.05 |

**E:** 9 of 10 hits are from 2026. 7 of 10 misses are from before 2026. So any hit-vs-miss gap must be re-checked inside 2026. This file does that every time.

### 0.5 Two traps in the numbers (read before trusting any metric)
1. **The like-rate break (E).** Every explainer from 25 Aug 2026 on has a like rate between 0.59% and 2.20% (cohort median 1.33%, n=11). The 30 earlier ones run 2.35% to 6.57% (median 4.36%). Views rose at the same time. **I:** paid promotion or a big jump in cold browse traffic. So never compare a late-2026 like rate with an older one. Judge likes inside the cohort.
2. **Reach and engagement fight each other (E).** Across the 41, views vs like rate Spearman = -0.53; views vs comment rate = -0.42. The 10 hits have a median like rate of 2.12% and comment rate of 0.087%. The 10 misses have 5.05% and 0.206%. A low like rate on a hit is normal: it travelled past the fans.

### 0.6 Quote policy
The transcripts are the creator's copyrighted speech. Under the copyright rule I work under, this file carries **one** verbatim Tanglish line (section 7.1, the Tiredness flip). Everywhere else it gives a close English paraphrase plus the `[m:ss]` timestamp and, for the 3 example scripts, the transcript line numbers `L#`, so the exact words can be read straight from `channels/epaphraa/transcripts/longform_tanglish/<id>.txt`. Short vocabulary markers (1 to 4 words, such as the connector "aanaa") are listed as vocabulary, not quotes. Lines tagged `[unclear]` are never used. Numbers tagged `[?]` are marked uncertain.

---

## 1. The mission in one line, and the formula

**In one line:** Epaphra wins when he takes something every Tamil viewer lives with (their skin, their tiredness, their wedding, their gold, their vote, their salary), says the sentence they hear at home, flips its meaning with one surprising truth, proves it with research he visibly did himself (often by going somewhere or testing something), turns every number into a household picture, and talks like a fellow learner who was wrong too.

**The formula (testable, each step can be checked on paper):**
1. **Topic:** a personal stake (body, money, family, identity, vote), not a concept or a company from the outside.
2. **Hook:** a concrete scene or sentence in the first 10 seconds, a twist by 30 seconds, one shock number, a question stack, a credibility line, the launch line by about 1:20.
3. **Flip:** "Most think X. Actually Y. It matters to you because Z."
4. **Proof:** one running household model, numbers as rupees or "per ₹100", plus one thing done in the field (a visit, a phone call, an experiment, an expert).
5. **Shape:** numbered stages or culprits, a twist at about 55 to 70%, the verdict at about 67 to 88%, a long loop paid at about 85 to 90%.
6. **Close:** permission, not orders, plus one concrete action or share target, then the sign-off.

**Twelve headline findings (E with numbers, grade in brackets):**
1. **Personal topics beat outside-in topics.** 0 of 10 hits are a concept or company explainer; 8 of 10 misses are (6 concepts or jargon, 2 companies). Inside 2026, personal myth-bust videos have a median of 227K (n=9) vs 136K for "how the system works" maps (n=9). [A for direction, B for size]
2. **The "Don't X" command is 2 for 2:** "Don't get married" 367,188 and "Don't Invest Your Money in Your 20s" 394,856, on back-to-back Tuesdays. [B, n=2]
3. **The only Tamil-script title is the #1 video** (dark skin, 486,051, 2.73x). The title is the taunt relatives say. [C, n=1]
4. **Semi-pegged beats pure news.** 2026 medians: evergreen topic with a timely hook 247K (n=8), evergreen 227K (n=11), pure news 126K (n=9). [B]
5. **Tamil Nadu politics wins comments, not reach.** Median comment rate 0.589% (about 4x the channel), median views 199K. "How to Choose a Leader": 3,200 comments, 1.107%, #1 of 41. [A]
6. **Story-first openings beat news-first openings inside 2026:** 227K (n=13) vs 174K (n=12). My labels; the gap (1.3x) is small. [C]
7. **More numbers do not mean more views.** Inside 2026, views vs numbers per minute Spearman = -0.23. The #1 video uses about 6 numbers in 19 minutes; the densest (CTC, 7.4 a minute) is 0.82x. [B]
8. **Faster, fuller first minutes go with views.** Inside 2026, views vs clean words in the first 60 s Spearman = +0.39. Hits median 181 words in the first minute vs 160 for misses. [C, transcript gaps reduce word counts]
9. **The house slot is Tuesday or Friday 15:30 IST** (24 of 41 in the 15:00 hour, 14 at exactly 15:30). The exact day does not change views: Tue median 199,260 (n=11) vs Fri 191,151 (n=17). Consistency is the rule, not a magic hour. [A for the habit, C for any effect]
10. **15 to 20 minutes is the working length** (case-study median 274K, n=14), but inside 2026 length does not predict views (Spearman -0.13). Topic decides, not length. [B]
11. **Sponsors do not hurt views when bridged from the topic.** 2026 sponsored median 182K vs 216K unsponsored; 4 of 10 hits and 5 of 10 misses carry a read. The worst case is a long read placed as the answer to the video's own question (INDmoney, 226 s, 18% of runtime, 0.52x). [B]
12. **Comments follow identity conflict plus an ending question or a keyword prompt, not a plain ask.** Leader (no spoken ask) 1.107%; Sterlite (no ask, open dilemma) 0.616%; "Don't Invest" (explicit ask) 0.051%; "Government Keeps You Poor" (two one-word keyword prompts) 2.3x its cohort. [B]

**So what do we do?** Copy the topic filter, the flip, the household-picture habit and the proof-by-doing. Put the stake in the title. Do not copy the long civic maps or the jargon titles.

---

## 2. Baselines (the "compared to what")

| Metric (41 case studies) | Value | Source |
|---|---|---|
| Median views | 178,318 | TSV |
| Q1 / Q3 views | 96,072 / 283,029 (interpolated) | TSV |
| Mean views | 196,365 | TSV |
| Median like rate / comment rate | 3.53% / 0.155% | TSV |
| Median length | 1,034 s (17:14) | TSV |
| Median clean words per video | 2,396 (unclear lines removed) | all41.py |
| Median clean words per minute | 149 (hits 153, misses 141) | all41.py |
| Median digit-numbers per minute | 2.4 (hits 2.45, misses 1.6) | all41.py |
| Median first digit-number | about 9 s in hits, 29 s in misses | all41.py |
| Era medians | 2023-2025: 94,254 (13). 2026: 209,656 (28). 1 Jan to 24 Aug 2026: 178,318 (17). 25 Aug to 21 Oct 2026: 276,883 (11) | TSV |
| Upload hour | 24 of 41 in 15:00-15:59 IST, 14 at exactly 15:30 | video_meta |
| Weekdays | Fri 17, Tue 11, Wed 6, Thu 3, Sat 2, Mon 1, Sun 1 | video_meta |
| Subscribers | 905,000 on 23 Oct 2026 | README |
| Snapshot | one capture, about 23 Oct 2026 | README |

**Noise floor (I):** we have no reposts for Epaphra, so we cannot measure the same-content swing directly. Borrowing the NukeIt rule from the framework (identical reposts swing 2.2x to 5.6x), treat any gap under about 1.5x between small groups as direction only.

---

## 3. Layer A: market (who it is for, and why they choose it)

### Lens 1. Audience and job-to-be-done
**In one line:** a young Tamil salaried or student viewer (about 20 to 30) who wants to stop feeling fooled: by family pressure, by money myths, by politicians, by their own brain.

| Viewer | Evidence (E) | Job (I) | Example hits |
|---|---|---|---|
| Young salaried earner or fresher | CTC, credit cards, "your 20s", gig vs IT salary, 62 LPA story, EMI lines in many hooks | Help me decide with my money | Don't Invest in Your 20s 394,856; Gold 340,022 |
| Young Tamil adult under family pressure | Marriage spend, dark-skin taunts, relatives' questions, "study well, get marks" | Name what hurts, give me words to push back | Dark skin 486,051; Don't get married 367,188 |
| Newly political Tamil voter | Leader video before polling, DMK debt, budget, delimitation; he speaks to people who got into politics after the new CM ([4:37] delimitation) | Make sense of my state without a party telling me | Leader 289,174; DMK 271,766 |
| Self-improver (older layer) | Tiredness, friends, parasocial, social media | Understand my own behaviour, science not motivation | Tiredness 391,297 |
| Parents of daughters and of students (secondary) | Megha's path Keeladi to Chennai IT job; chess family sacrifice | Protect my child | Rape 373,532; Chess 315,785 |

**Shallow trap avoided:** "Tamil youth" is a demographic. The jobs above are what the payoffs let the viewer do. Score 3/4, grade B.

### Lens 2. Positioning and promise
- **E:** the current About block in every recent description: the world is a system, most of us were never taught how it works; research-backed stories for an Indian audience; not surface level.
- **E:** the launch line "right into the system" appears in 9 of 41 transcripts (from May 2026 on).
- **E:** anti-guru promise in Tiredness ([0:39]: he says he is not here to motivate; [0:46]: you will learn it with science).
- **E:** neutrality promise on politics (Leader [8:29-8:33]: nobody should tell you whom to vote for; DMK [19:49-19:52]: no personal opinion, unbiased data).
- **Positioning sentence (I):** For young Tamils who feel the system is rigged and nobody explained it, Epaphra is the friend who went and studied it for a week and comes back with the plain truth, because he shows the research, admits his own mistakes and never takes a party side.
- **"Not this" line (I):** not a guru, not a party, not a stock tipper, not a finance expert (he says this himself in Gold [1:39] and [14:05]).
- Score 3/4, grade B.

### Lens 3. Moat (what is hard to copy)
| Moat | Evidence (E) | Hard to copy (1-5) | What a newcomer uses instead |
|---|---|---|---|
| Access: ex-Zoho, Zoho HQ shoot, Gukesh, surgeons in an operation theatre, a Major General, a design school, an A2D collab | Zoho 268,057 (2.84x its era); Chess; Heart 263,819; Leader | 5 | Local access: a nearby factory, a hospital you know, a school you studied in, a shopkeeper |
| A research and production team | "naanum en team-um" effort line (Petrol [23:42]); team members in the Gold experiment; 20-person Velachery office (LC7 [17:10]) | 4 | One researcher plus a fact log; fewer, better videos |
| Trust built on confession and balance | Self-implication in civic sense, reversal on camera in Gold, "not an expert" | 3 | Fully copyable as a habit |
| A sponsor pipeline matched to topics | 30 of 103 uploads carry a dedicated paid read; 12 of 28 case studies in 2026 | 4 | Affiliate links and own products first |
| Podcast reach and guests | Podcasts are 41% of all-time views; Madurai Veeran 4 episodes about 2.93M | 4 | A recurring expert guest in one niche |
| Format IP: named frameworks (SCOPE, CAR, 5 stages, 4 criteria) | Many cards | 2 | Fully copyable |

Score 3/4, grade B. **I:** access plus trust reinforce each other: people let him in because he is trusted, and the access makes him more trusted.

### Lens 4. Competitive landscape and white space
- **E:** he names the competition when it is crowded: Budget [4:18] (many YouTubers already listed the schemes), so he sells "judge any budget yourself" instead.
- **E:** crowded news windows underperform: TN Budget 126,398 in budget week; Jio IPO-day video 73,333 (provisional).
- **E:** Western concept topics that English channels already cover underperform (Dunning Kruger 49,674; neuromarketing 32,718; talent stack 89,415; AI skills 84,650).
- **White space (I):** Tamil-language, Tamil-anchored versions of personal money and identity questions; field proof in Tamil Nadu places. The channel is weakest where English creators are strongest (global concepts, company stories).
- Score 2/4, grade C.

**So what do we do?** Pick the job first (decide money, name what hurts, judge my state), then the topic. Build at least one access moat of our own.

---

## 4. Layer B: the topic engine (what they choose, how they know it works, when)

### Lens 5. Topic sources (the pipes)
| Pipe | Examples (E) | Lead time (E or I) | Median views of videos from this pipe |
|---|---|---|---|
| Tamil Nadu political calendar | Leader (7 days before polling), DMK debt (17 days after the 16 June white paper), Budget (6 days after, X), Sterlite (live court case), Delimitation | 0 to 17 days | 199K (n=5), comments about 4x |
| National money rule or policy | UPI fee, E20 petrol, rupee at about 96, gold duty hike plus PM appeal | days to weeks | UPI 277K, Gold 340K, Petrol 102K, Rupee 92K |
| A viral moment or celebrity clip | Aravind Swamy interview (2024), cockroach meme (civic sense), PM's gold remark (TN brands, Gold) | days | mixed: 98K to 340K |
| Seasons and life stages | Wedding season (Married, I/X), festive gold (I/X), March appraisal (CTC, I), placement season (IT, I) | aligned to the season | Married 367K, Gold 340K, CTC 146K |
| Proven demand from his own past hits | Tiredness reuses Dopamine Detox demand (434,956, Aug 2024) and its tags | months | Tiredness 391K |
| Format runs after a hit | "Don't X" a week after "Don't X"; money cluster in Sep 2026 | 7 days | 395K |
| Audience DMs and comments | IT video built from DMs ([0:37], [1:25]); keyword comment prompts promise follow-ups (IT, DEBT, TDS) | weeks | IT 94K (2024) |
| His own life and places | Milkshake childhood (LC7), Tirunelveli parotta shop (87S), his apartment's dry tap (Water), the coffee delivery man in his studio (Gig) | none | 98K to 395K |
| Sponsor briefs | NSAT exam 28 days after Talent Stack; bond platforms on debt and inequality; design school on TN brands; AI course on AI lists | sponsor-set | 89K to 357K |
| Field access | Zoho HQ, Gukesh, a hospital OT, a school election | planned | 264K to 316K |

**E:** 2026 news-pegged median 126K vs semi-pegged 247K. **I:** the pipe he owns is the Tamil Nadu political calendar (for comments and loyalty) plus the "personal topic with a seasonal hook" pipe (for reach). Score 3/4, grade B.

### Lens 6. Topic pillars and portfolio balance
Labels are from `channel_data_and_timing.md` section 5 (manual, I). Medians are E.

| Pillar | n | Median views | Median like % | Median comment % | Role (I) |
|---|---|---|---|---|---|
| Society and culture (colourism, weddings, civic sense, water, chess) | 5 | 315,785 | 2.51 | 0.111 | Reach engine |
| Psychology (loneliness, tiredness, social media, rape psychology, parasocial) | 7 | 151,829 (2026: 290K, n=4) | 4.24 | 0.231 | Best outlier ratio (1.09x, 1.37x in 2026) |
| Money (personal finance) | 9 | 191,151 (2026: 227K) | 2.96 | 0.085 | Bread and butter, sponsor magnet |
| Tamil Nadu politics and state | 5 | 199,260 | 4.38 | 0.589 | Comment and loyalty engine |
| Economy and policy (national) | 5 | 178,318 | 3.26 | 0.186 | Average, sponsor fit (bonds, US stocks) |
| Health (with surgeons) | 1 | 263,819 | 1.33 | 0.077 | Access format |
| Companies | 4 | 143,582 | 2.77 | 0.141 | Weak (0.49x) |
| Tech, AI, careers | 5 | 94,254 | 5.49 | 0.171 | Weak except "8 AI Tools" (357K) |

**Mix rule (I, from what they actually did in 2026):** about 2 personal money or psychology videos for every civic or political one; society and culture taboo topics as the lottery tickets; companies and tech rarely, and only with a personal stake. Score 3/4, grade B.

### Lens 7. Timing: evergreen vs pegged, and peg lag
| Video | Peg | Lag (E unless marked) | Views | Comment % | Read (I) |
|---|---|---|---|---|---|
| How to Choose a Leader | TN poll on 23 April | 7 days **before** the decision | 289,174 | 1.107 | Lands while everyone is deciding |
| Did DMK make us poor? | White paper of 16 June | 17 days after | 271,766 | 0.589 | Debate still live, viral scary number |
| The Budget That Could Change TN | TN Budget of 5 Aug (X) | 6 days after | 126,398 | 0.469 | Crowded week, stake buried at 16:48 |
| ₹300 Per UPI Transaction | Fee from 15 Oct 2026 | about 22 days before the effective date | 276,883 | 0.050 | Every viewer affected, fear number in title |
| Should You Buy Gold in 2026? | PM appeal plus duty hike plus festive season (I) | "a few days" after the appeal | 340,022 | 0.035 | Search-shaped question at the peak |
| Biggest Petrol Scam | Supreme Court hearing (if 2026) | about 6 days after (I) | 101,824 | 0.282 | National topic, Tamil stake at 12:15 |
| Thoothukudi Sterlite Reopen? | Live court push, PM speech | at least 37 days after the speech | 86,427 | 0.616 | Old regional tragedy, place-name title |
| Reliance / Jio | Jio IPO opening | 0 days (same day) | 73,333 (2 days old) | 0.067 | Never answers "should I apply?" |
| Don't get married | Wedding season (I/X) | seasonal | 367,188 | 0.083 | Personal, every family pays |
| Talent Stack | Sponsor exam on 5 Feb | 28 days before | 89,415 | 0.171 | Sponsor timing, not audience timing |

**Rule (I, grade B):** a peg helps when it lands inside the decision window **and** the video answers the viewer's own decision (vote, buy gold, pay UPI). A peg without a viewer decision (budget, IPO history, Sterlite) gets comments but not reach. Score 3/4.

### Lens 8. Validation: how they know a topic will work before making it
**E (signals visible in the data):**
1. **Own past hits as demand proof:** Dopamine Detox (434,956) then Tiredness (391,297) with the same tags; "Don't get married" then "Don't Invest" 7 days later.
2. **Theme stacking across formats:** the K-shaped economy appears in a case study (8 Sep) and a Madurai Veeran podcast (26 Sep); money case studies sit next to money podcasts (Finance Boosan 18 Sep). One research effort serves 2 to 4 uploads.
3. **Comment prompts as topic research:** "comment IT" and "comment DEBT" with a promise to make the video if enough people ask (kfw [7:05], [16:27]); TDS in CTC [5:02]; "which money videos do you want" in 87S [13:07]. Free polling for the next topic.
4. **Audience DMs** (IT video).
5. **Title testing:** two titles captured for the Reliance video at the same view count (I: YouTube's title test).
6. **Celebrity or event demand:** Gukesh in the title; the poll week; the IPO day.
7. **Format retirement when it stops working:** self-help ended after the n8n tutorial flopped (41,115, 0.28x) in Oct 2025; channel-meta videos (studio tour, Q&A) sit at 0.24x to 0.33x.

**The channel's implied go / no-go test (I, built from what hits share):**
| Test | Pass looks like | Hit evidence | Miss evidence |
|---|---|---|---|
| 1. Is it about the viewer's own body, money, family, identity or vote? | "your skin", "your 20s", "your gold", "your vote" | all 10 hits | 8 of 10 misses fail |
| 2. Is there a sentence or scene every Tamil home knows? | the relatives' taunt, the wedding, the thaali chain, the ration shop | Dark skin, Married, Gold | Neuromarketing, Dunning Kruger have none |
| 3. Is there a flip that is true and provable inside the video? | "tiredness is an emotion"; "gold is insurance" | Tiredness, Gold | Money vs Wealth (no flip beyond the familiar) |
| 4. Is there a timely hook on an evergreen core? | season, poll week, PM remark, all-time high price | Gold, Married, Leader | Talent Stack (sponsor timing only) |
| 5. Can we do something no desk researcher can? | experiment, field visit, expert, phone calls | Leader, Heart, Chess, Gold | Smart People Stay Poor (none) |
| 6. Hard filters (no-go) | jargon as the hook; a foreign company with no Tamil link; channel-meta; a news topic with no viewer decision | | Talent Stack, Liquid Death, Q&A, Jio |

Score 3/4, grade B.

### Lens 9. The angle engine (the flip)
**The flip template:** "Most think **X**. Actually **Y**. That matters to you because **Z**."

| Angle type (my labels, I) | n | Median views (E) | Example hit | Example miss |
|---|---|---|---|---|
| Contrarian command ("Don't X") | 2 | 381K | Don't Invest in Your 20s 395K | none |
| Lineup of culprits / whodunit | 3 | 374K | Dark skin 486K; Rape 374K | No Water in Chennai 98K (culprit = "us", civic) |
| Witness, insider access, field quest | 4 | 278K | Leader 289K; Chess 316K | none |
| Myth bust of a personal belief | 14 | 185K (2026 subset 227K, n=9) | Tiredness 391K; Gold 340K | Money vs Wealth 9K; Talent Stack 89K |
| Self-diagnosis ladder | 3 | 152K | No Real Friends 205K | Parasocial 152K (young) |
| System map / hidden cost / follow the money | 9 | 136K (all 2026) | Government Keeps You Poor 306K | Sterlite 86K; Petrol 102K; Jio 73K |
| Utility list, summary or lessons | 6 | 96K | 8 AI Tools 357K | Liquid Death 18K; Neuromarketing 33K |

**Five flip sentences (E, paraphrased with timestamps):**
- Tiredness: tiredness is not missing energy; it is an emotion that protects your energy ([0:53]).
- Dark skin: dark was once divine (Krishna means dark, [0:45-0:48]); caste, colonial science, ads and cinema taught the curse.
- Gold: gold is a good asset but it is insurance, not an investment; jewellery is the costliest way to own it ([11:28], [13:44]).
- DMK: the scary ₹13 lakh crore is not proof welfare ruined Tamil Nadu; ₹87 of every ₹100 is already committed ([9:35], [10:59]).
- Rape: not one monster; the whole circle around her is guilty ([12:35]).

**Rule (B):** the flip must land on the viewer's life. System maps that end on "the state" or "the nation" do worse than flips that end on "you". Score 4/4.

### Lens 10. Series, sequels and format runs
- **E:** "Don't X" twice in 7 days, both top 5. Money run in Sep 2026 (395K, 306K, 191K, 340K). "Exploring Money, Episode 1" series launched on 11 Sep 2026 (87S).
- **E:** collision risk: "Dark Reality of India's Civic Sense" (149,190) came 2 days after the podcast "Dark Reality of Middle Class Trap" (875,281) with the same opener (I: possible fatigue).
- **E:** follow-ups to a hit that change the promise underperform: "8 AI Tools" 357K, then "5 AI Proof Skills" 85K, then the n8n tutorial 41K.
- **E:** internal links: Budget links the DMK debt video ([20:32]); Talent Stack and Aravind Swamy point to other videos.
- Score 2/4, grade B. **I:** runs work when the next video keeps the same emotional promise (a forbidden command, a money decision), not just the same subject word ("AI").

### Summary: how they choose topics and how they know it will work (for the research skill)
1. Start from the viewer's own life decision or wound (test 1).
2. Find the Tamil sentence or scene (test 2).
3. Find the flip that is true and provable (test 3).
4. Check the calendar for a timely hook: poll week, budget, season, a PM remark, an all-time-high price (test 4).
5. Plan one thing only we can show: an experiment, a visit, a call, an expert (test 5).
6. De-risk with signals: a past hit on the same feeling, comments asking for it, a hot run, theme stacking with a podcast.
7. Kill it if it leads with jargon, is a foreign company with no local stake, is about the channel itself, or is news with no viewer decision.

---

## 5. When they post, and why (Lens 25)

**In one line:** Tuesday and Friday at 15:30 IST, twice a week since August 2026, and news can break the slot. The habit matters; the exact day does not.

### 5.1 Cadence (E)
| Year | Long-form uploads | Case studies | Median gap | Notes |
|---|---|---|---|---|
| 2023 | 4 | 1 | then a 372-day break | test uploads |
| 2024 | 26 | 4 | 9 days | self-help era (63% of the year's views) |
| 2025 | 28 | 8 | 10 days | podcast era (69% of views) |
| 2026 (to 21 Oct) | 45 | 28 | 4 days | case-study era (49% of views) |

- **E:** from ISO week 33 of 2026, 2 case studies a week in most weeks; September 2026 had 11 long-form uploads (7 case studies, 4 podcasts), the most ever.
- **E:** 2026 case studies: Fri 13, Tue 9, Wed 4, Mon 1, Thu 1.

### 5.2 Slot (E)
- 24 of 41 case studies went live in the 15:00 IST hour; 14 at exactly 15:30; across all formats, 29 uploads at 15:30 and 12 at 15:31.
- Weekday medians (41): Tue 199,260 (n=11), Fri 191,151 (n=17), Wed 120,622 (n=6), Thu 49,674 (n=3).
- Hits: 7 of 10 in the 15:00 hour. Misses: 5 of 10. Zero Wednesday hits; 3 Wednesday misses. (C, small n, mixed with era.)

### 5.3 When the slot breaks, and why (E plus I)
| Video | Slot | Reason (I) |
|---|---|---|
| UPI | Wed 16:36 | news timing |
| Petrol | Mon 15:50 (only Monday) | catch the court hearing |
| Reliance / Jio | Wed 18:09 | IPO day, same-day release |
| DMK | Fri 19:25 | late finish on a news deadline |
| Government Keeps You Poor | Tue 20:53 | busiest month, late edit |
| Parasocial | Wed 21:13 (latest of 41) | day after the 29-minute heart video |
| Bonds collab | Fri 18:18 | sponsor schedule |

**Why 15:30 (I, grade C):** it gives YouTube 3 to 5 hours to test the video on the core audience before the Tamil evening peak (about 19:00 to 23:00). Tuesday plus Friday spaces uploads 3 to 4 days apart so each gets a clean run.

**Verdict:** copy the consistency (same two days, same time, 1 to 2 case studies a week). Do not believe a "best day": the Tue vs Fri gap (1.04x) is noise. Score 3/4 for the habit, grade A for the habit, C for any effect.

---

## 6. Layer C: packaging (the click)

### Lens 11. Titles
**E (from `channel_data_and_timing.md` section 6, case studies plus self-help, n=57, and 2026 only, n=28):**
| Title pattern | n | Median views | Outlier ratio |
|---|---|---|---|
| Starts with "Don't" | 2 | 381,022 | 1.95x |
| Tamil script in the title | 1 | 486,051 | 2.35x |
| Contains a number (2026 case studies) | 6 | 308K | 1.31x vs 0.79x without |
| Question title (2026 case studies) | 12 | 198K | 1.01x vs 0.79x without |
| "Truth / Reality / Dark" word (2026) | 9 | 205K | 0.65x vs 0.96x without |
| Jargon as the hook (Dunning Kruger, Talent Stack, Parasocial) | 3 | 49,674 to 151,829 | 0.38x to 0.52x |
| 2026, 25 characters or less | 4 | 274K | 1.59x |

- **E:** 2026 titles got shorter: median 7 words, 35.5 characters (vs 10.5 words, 52.5 characters in 2025). The "| Tamil | Epaphra" suffix was dropped after May 2026.
- **E:** Reliance had two titles at the same view count (I: title testing).

**Promise-delivery check (E from the cards):**
| Video | Title promise | What the body delivers | Like rate vs cohort |
|---|---|---|---|
| Why Smart People Stay Poor | money | creator coaching | above median but only 49,674 views |
| 87% of Money Is Fake? | scandal | calm history lesson for 8 minutes | 1.31% (37th of 41) |
| Biggest Petrol Scam | exposé | "practical compromise, no magic answer" | views 0.49x of 2026 |
| Why everyone dies of Heart Attacks? | hearts | about 29 s of chapters on hearts; sleep, gut, fistula, women's health | at cohort median |
| Don't Invest Your Money in Your 20s | don't invest | keep investing a fixed % in an index fund | 1.45% (cohort 1.72%) |
| Why Is Everything Getting Expensive? | inflation answer | rupee explainer | 0.86x cohort likes |
| Dark skin (hit) | the relatives' taunt | exactly that, then its history | at cohort median |

**Title rules (I, grade B):** (1) the strongest asset of the video goes in the title: the household sentence, the shock rupee figure, the personal stake; (2) "you" or a taboo, not a place or a concept; (3) under about 40 characters, one idea, one tension; (4) never a jargon word first; (5) a provocation is fine (Don't X) only if the body pays it within the first minutes; (6) the stake that the cards keep finding buried (your FD funds the debt at Budget [16:48]; your EMI at Water [8:06]; your price at Chips [22:11]) belongs in the title. Score 3/4.

### Lens 12. The first 30 seconds
| Video | Tier | Topic stated | First number | Personal stake | Promise line |
|---|---|---|---|---|---|
| Dark skin | hit | 0:13 (as the taunt) | about 0:20 (8th standard) | 0:13 | 1:15 |
| Tiredness | hit | 0:26 | 0:00 (8 billion, 24 hours) | 0:19 | 0:46 |
| Gold | hit | 0:09 | 0:11 (1962) | 0:52 (pawn shop gap) | 1:43 |
| Don't Invest | hit | 0:04 (misdirection reveal) | 0:16 (₹25 milkshake) | 0:04 | 2:57 |
| Rape | hit | 0:59 (crime revealed) | 0:07 (date) | 0:51 | 1:02 |
| Leader | hit | 0:02 | 0:02 (23 April) | 0:15 | 1:21 |
| Talent Stack | miss | 0:00 (marks) | late | 0:09 | concept at about 4:29 |
| Neuromarketing | miss | about 0:29 | 2:17 | weak | concept named at 2:01 |
| Sterlite | miss | 0:02 (copper) | 0:38 (40%) | 14 dead at 0:53 | 1:22 |

**Rule (B):** the title's promise is echoed in 10 to 15 seconds; a personal stake by 30 seconds; the subject has a name by about 30 seconds. The two slowest-to-name videos (Neuromarketing 2:01, Talent Stack about 4:29) are both misses. The exception: a riddle story can withhold the topic up to 83 s ("Don't get married") if the riddle itself is the stake. Score 3/4.

---

## 7. Layer D: script craft (why people keep watching)

### 7.1 Lens 13. Hook library, ranked by evidence
Classification is mine (I). Views are E. Each type gets: the mechanic, a fill-in template, evidence, and when not to use it.

| # | Hook type | Mechanic | Fill-in template (our words) | Evidence (E) | Do not use when |
|---|---|---|---|---|---|
| 1 | **The household sentence** | Open with the exact line Tamil relatives or parents say | "[Relative] first asks: '[taunt]'." Then a second personal memory of the same taunt | Dark skin 486,051 (the taunt at [0:13], lunch-box memory at [0:20-0:30]) | the line is not truly common; the topic is not personal |
| 2 | **Confession with a misdirection** | "I've been in a toxic relationship for years" turns out to be money, revealed in 4 s | "I've been [dramatic relationship] for [time]. With whom? [object]." Then a small, slightly shameful childhood story | Don't Invest 394,856 ([0:00-0:04], milkshake story [0:13-1:03]) | the reveal is not a real twist |
| 3 | **The flip of a daily feeling** | Scale fact, then a contradiction from daily life, then "not motivation, science" | "Everyone has [universal]. So why does [good thing] tire us but [bad thing] doesn't?" | Tiredness 391,297 ([0:00-0:46]) | there is no real science reveal by 90 s |
| 4 | **Composite local character whodunit** | A fictional Tamil person with a familiar life path, then a crisis, then "who did it?" | "In [village near Madurai], on [date], [name] is born..." then the call, then "we will find who did it" | Rape 373,532 (Megha, [0:05-1:04]); Rio in 87S 191,151 | the topic is light; the fiction could be mistaken for a real case (say so, as he does at [12:44]) |
| 5 | **Riddle about someone I know** | A frugal person spends lakhs on one thing; "guess what" | "Someone I know earns [X], counts every rupee... but spent [big] on one thing that lasted [short]. Not a car. Not a bike." | Married 367,188 (reveal at 83 s); CTC "akka 62 LPA" 146,032 | the answer is obvious from the title |
| 6 | **Universal "effect" story, then local pride stat** | A world story names an effect, then "the same thing is happening in Tamil Nadu" | "In [year], experts said [impossible]. Then [person] did it. Now the same is happening here: [pride stat]." | Chess 315,785 (Bannister, then 35+ of 94 GMs from TN) | no real local stat |
| 7 | **Field experiment or test** | "We did an experiment": school election, ₹1 lakh test, phone calls | "To understand this, I [ran a test / called a shop / gave my team ₹1 lakh]." | Leader 289,174 ([0:55-1:05]); Gold calls [0:52-1:17] | the test is staged or proves nothing |
| 8 | **Scene plus shock conversion** | A daily scene with a contrast, then a big gap turned into a human unit | "At a Chennai signal you see [poor] and [rich]... the gap is [N years] of work." | Government Keeps You Poor 306,153 ([0:00-0:35], 942 years) | the conversion is not checked |
| 9 | **Direct personal-stakes question** | "You have a debt and you never signed for it" | "Did you know you owe [₹ per child] right now?" | DMK 271,766 ([0:00-0:17]) | the number is not per person |
| 10 | **Trailer montage** | 20 s of the scariest later lines, then the data | Cut 4 to 5 strongest later lines, then the scale number | UPI 276,883 (trailer 0:00-0:22) | the video cannot pay off the trailer |
| 11 | **News clip, agree, twist** | Play the clip, agree, then turn it to Tamil Nadu | "[Leader] said [X]. He is right. But here is the twist: [local fact]." | TN brands 213,831; Gold uses a clip too | the clip is the whole point (Sterlite 86,427) |
| 12 | **Two-tribe identity sort** | "People who are alone are of two kinds... I was both" | "There are two kinds of [people]: [A] and [B]. I was both." | No Real Friends 205,481, comments 2.75x its era | the tribes are stereotypes that insult |
| 13 | **Weak types to avoid** | abstract question, definition, Western concept, "the thing nobody talks about" | | Money vs Wealth 9,317; IT 94,254; Dunning Kruger 49,674; Neuromarketing 32,718; Bonds 230,037 (carried by the money title) | always weak alone |

**Group medians (E, my labels):** story-first openings 2026 median 227K (n=13) vs news-first 2026 median 174K (n=12). [C]

**The one verbatim line in this file (Epaphra, Q9Jw_QdRd5I [0:53]):** "tiredness oru emotion, and ovvoru emotion-kkum oru kadamai irukkum". It shows the flip pattern at its purest: a familiar word (tiredness), a new category (emotion), and a purpose (duty) that the rest of the video explains.

Score 4/4, grade B.

### 7.2 Lens 14. Narrative architecture: the master beat map

**In one line:** cold open, twist, number, questions, credential, launch line; then an optional sponsor; then 5 to 9 numbered chapters that climb; a reversal at about 55 to 70%; the verdict at about 67 to 88%; a long loop paid at about 85 to 90%; then permission, action and the sign-off.

**Measured pace:** median 149 clean words a minute across the 41 (hits 153). Use **150 words a minute** for budgets. A 17-minute video is about 2,550 words; an 8-minute video about 1,200.

#### A. Long-form master template (17 minutes, 1,020 s)
Timings come from the hits; word budgets use 150 a minute and match the measured Gold, Dark skin and Married scripts.

| # | Beat | Time | Seconds | Words | Job | Real example (E) |
|---|---|---|---|---|---|---|
| 1 | Cold open | 0:00-0:20 | 20 | 50 | A concrete scene, person or household sentence. No "hello" | Dark skin taunt (45 words in 18 s); Gold PM clip |
| 2 | Twist and shock | 0:20-0:50 | 30 | 75 | "Aanaa..." contradiction plus one shock number in a local unit | Gold: 34,600 t, more than the top 10 countries' reserves [0:44-0:48] |
| 3 | Field proof teaser | 0:50-1:20 | 30 | 75 | A quick test, call or memory that makes the stake personal | Gold phone calls: ring bought at 33,000 to 35,000, sold at 23,000 to 25,000 |
| 4 | Question stack and humility | 1:20-1:40 | 20 | 50 | 3 to 5 viewer questions said aloud; "not an expert"; "I read for a week" | Gold [1:20-1:41] |
| 5 | Promise and long loop | 1:40-2:20 | 40 | 100 | "N things I found" plus one loop held to the end ("watch to the end") | Gold three promises plus 1991 loop [1:41-2:19] |
| 6 | Launch line | about 1:15-1:40 in hits | 2 | 7 | "Right into the system" line (9 of 41 transcripts) | Dark skin [1:17]; Heart [1:39] |
| 7 | Sponsor (optional) | 1:30-4:30 | 25-90 | 60-220 | Bridged from the topic's own problem; one open loop paid later | Tiredness 24 s at [1:27]; Married 77 s at [4:13] |
| 8 | Chapter 1: the lived harm or the paradox in numbers | 2:20-4:00 | 100 | 250 | Make the problem real with cases and one big comparison | Dark skin "marked from birth" (172 s, 377 words) |
| 9 | Chapters 2 to 6: the climb | 4:00-11:00 | 420 | 1,050 | 5 to 6 steps, each about 60 to 130 s: question, example, real number, "aanaa" turn, close. Culprits, layers, stages, or lessons | Gold origin (110 s), obsession (165 s); Dark skin culprits (108 s, 233 s, 132 s) |
| 10 | The reversal | about 9:00-11:00 (55-65%) | 60-120 | 150-300 | "I thought X, then I found Y": thesis, antithesis, synthesis | Gold: "best", then "trap", then "insurance" [9:09-11:28] |
| 11 | The verdict and the tool | 11:00-14:00 (67-82%) | 150 | 380 | The core answer plus a usable tool (rating table, rules, framework) | Gold ratings [13:29-14:04] |
| 12 | Long-loop payoff | 14:00-15:30 (85-90%) | 90 | 230 | Pay the opening loop with a local hero, a callback or a twist | Gold 1991 Nagercoil governor [15:11] |
| 13 | Action and permission | 15:30-16:30 | 30-60 | 70-150 | One concrete step; "do it if it fulfils you, just know why" | Gold: check gold's share of savings, above 50% stop adding [16:16-16:36] |
| 14 | Why I made this, CTA, sign-off | 16:30-17:00 | 25-40 | 60-90 | Comment ask (binary or keyword), "only when useful", subscribe with the name joke, "day one" sign-off | Gold [16:40-17:13], 83 words |

#### B. Short-form template (8 to 10 minutes, the Tiredness model)
| # | Beat | Time | Seconds | Words (measured in Tiredness) | Job |
|---|---|---|---|---|---|
| 1 | Scale and relatability | 0:00-0:23 | 23 | 65 | 8 billion people, same 24 hours; "maybe you've felt this" |
| 2 | Contradiction and promise | 0:23-0:53 | 30 | 83 | gym thought tires you, 2 hours of Instagram doesn't; "not motivation, science"; host ID |
| 3 | The reveal (core answer early) | 0:53-1:27 | 34 | 93 | the flip, with 2 daily examples (race kick, crush call) |
| 4 | Sponsor with a loop | 1:27-1:52 | 25 | 66 | ad bent to the topic ("for tired people like us"), "I'll show you how I use it" |
| 5 | Mechanism 1 | 1:52-3:24 | 92 | 267 | 2% vs 20% energy, glutamate, laptop with 100 tabs, ancient vs modern decisions |
| 6 | Mechanism 2 | 3:24-4:23 | 59 | 177 | "aanaa" re-hook: why can we still doom-scroll? dopamine, crush call, ice cream |
| 7 | Bridge question | 4:23-4:49 | 26 | 66 | "So how do we work amid distractions?"; top performers; empathy line |
| 8 | Fix 1 (pays the sponsor loop) | 4:49-5:30 | 41 | 121 | one task at a time, offload the 1,000 tasks, the to-do app, tick = dopamine |
| 9 | Fix 2 | 5:30-6:15 | 45 | 144 | split approval tasks (his own Zoho email story) |
| 10 | Fix 3 | 6:15-7:10 | 55 | 120 | afternoon slump, biphasic sleep, famous nappers, 20 minutes eyes closed |
| 11 | Fix 4 (myth bust) | 7:10-7:54 | 44 | 120 | coffee blocks the adenosine receptor, then the crash |
| 12 | Payoff | 7:54-8:22 | 28 | 80 | old brain in a new world; battery; a twist on "you only live once" |
| | **Total** | 8:22 | 502 | **1,402** (168 a minute) | |

**Rule (B):** self-help topics give the answer early (Tiredness: 14% in) and spend the rest on "why" plus fixes. Mystery and civic topics hold the answer late (Gold verdict 67%, Rape 85%, Delimitation 81%, Married 85%). Never do neither (Money vs Wealth: no early answer, no held loop, rank 41).

#### C. Story frames he uses (pick one per video)
| Frame | Shape | Example (E) | Median of the type |
|---|---|---|---|
| Whodunit | character, crisis, 8 to 10 suspects with "public face vs hidden truth", "who is it?", 23 s pause to guess, reveal least obvious first, verdict "everyone" | Rape 374K | see Lens 9 |
| Lineup of culprits | taunt, harm, then one culprit per chapter (capitalism, cinema, caste, colonial science) | Dark skin 486K | |
| Problem, mechanism, fixes | reframe early, then science, then 3 to 4 fixes | Tiredness 391K | |
| Question with an experiment and a double reversal | stake, test, origin, culture, "best, trap, insurance", ratings, local hero | Gold 340K | |
| Layer stack | riddle, then religion, law, economy, psychology layers with recaps | Married 367K | |
| Memoir with numbered lessons | confession, 3 lessons plus an acronym, callback to the childhood object | Don't Invest 395K | |
| Field experiment, then expert answer | the problem shown by children, the answer given by a Major General | Leader 289K | |
| Witness documentary | camera goes where you fear to go, host's tears, surgeons carry detail | Heart 264K | |
| Household audit | scary number, ₹100 tea shop model, blame flip, two-word expert verdict | DMK 272K | |
| Quest with three mentors | a real problem, three people of rising seniority, the sponsor as one step | Zoho 268K | |
| Civic system map | peg, layers of cost, follow the money, named person as facts vs allegations | Petrol 102K, Sterlite 86K | weakest for reach |

Score 3/4, grade B.

### 7.3 Lens 17. Retention devices (what keeps people watching)
**Open loops with explicit deferral (E):**
- Budget: the "this debt is linked to us, I'll tell you at the end" loop at [2:15-2:18], paid at [16:48] (about 13.5 minutes).
- DMK: the 2016 spike "later" loop at [2:37], paid at [13:47] (about 11 minutes); cliffhanger right before the sponsor at [4:44-4:46].
- Gold: the 1991 loop at [2:03-2:19], paid at [15:11] (88%).
- Delimitation: the "master plan" tease at [1:03], paid at [15:41-15:47] (81%).
- Chips: the Apple price peg at [0:00], paid at [22:21] (a 22-minute loop).
- Tiredness: the sponsor tool loop at [1:48], paid at [5:12].

**Progress bars (E):** numbered stages, culprits, lessons and acronyms in most 2026 videos: 5 stages (Parasocial, 87S), 5 legs of a chair (Government Keeps You Poor), 3 lessons plus SCOPE (Don't Invest), CAR (No Real Friends), 6 rules (Credit Cards), 4 biases plus 4 criteria (Leader), 9 suspects (Rape), 3 things I found (Gold).

**Re-hook cadence (E):** Tiredness has a turn every 40 to 60 seconds ("aanaa/but" 23 times in about 8 minutes; no beat over 92 s). Rape reveals a new suspect every 1.5 to 2.5 minutes. Sterlite repeats its dilemma question every 3 to 5 minutes.

**Re-hook moves (E, with examples):**
| Move | What it does | Example |
|---|---|---|
| "I was wrong" | the narrator's corrected belief becomes the viewer's twist | Sterlite [3:28]; Dark skin [14:08]; Gold [9:09-10:10] |
| Viewer's objection said aloud | stops the viewer leaving in disagreement | Water [8:08]; Married Gen Z objection [13:32-13:44]; Leader [3:01] (watch fully before getting angry) |
| Fake ending | "I thought that was all; then a 5th stage came" | 87S [8:01-8:03] |
| Explicit attention contract | "give me the next 4 to 5 minutes" | 87S [8:22]; CTC [1:05] |
| Segment re-target | "this part may not be for men, but a woman in your life needs it" | Heart [19:51-20:02] |
| Format break | rating skit with the team, news clip, vox pop, a 23 s pause to guess | Gold [13:29]; Rape [4:12-4:35] |
| Callback to the opening scene | brings the first person back | Gig coffee man 3 times; Married 300 guests; Don't Invest milkshake [12:35] |
| "Inga dhaan twist" | marks a twist before it lands | Credit cards [10:55]; Budget [16:48] |

**Sag rules (I, grade C):** the two known sag patterns are (1) a long stretch with no new loop (Zoho: 19 minutes of one-on-one wisdom after 11:46; like 2.35%, comment 0.071%) and (2) a long, calm civics or policy block before the new information (Delimitation: 1:07 to 10:59 is civics; Gig: 27% of runtime on policy). Keep a fresh question at least every 60 to 90 seconds. Score 3/4.

### 7.4 Lens 15. Explanation devices (how hard ideas become easy)
**The analogy bank (E, each with the idea it explained):**
| Device | Idea | Video [time] |
|---|---|---|
| Out of every ₹100 | state income and spending | Budget [0:52-3:34]; DMK tea shop ₹87 of ₹100 [8:50-9:05]; CTC ₹75 of ₹100 in hand [5:31] |
| Tea shop owner with his own cash box | state debt trap | DMK [7:42-9:30] |
| Tea shop that buys its own cow | backward integration | Reliance [5:22] |
| Empty theatre seats cost nothing to fill | why Jio went free | Reliance [6:59-7:28] |
| Friend loan of ₹10,000 + ₹5,000 + ₹2,000 | credit card billing and interest | Credit cards [3:28], reused for 10 minutes |
| Laptop with 100 tabs; brain battery | brain energy and tiredness | Tiredness [2:09-2:22], [4:57] |
| Caffeine as a block on a receptor | why coffee crashes you | Tiredness [7:31-7:34] |
| Glass elevator | a fear your gut feels even when it is safe | Parasocial [2:08-2:26] |
| Banana: eat the fruit, throw the skin | take the value, not the person | Parasocial [11:19-11:21] |
| School class size | people per MP | Delimitation [1:12-3:13] |
| Vintage RCB team | a few stars, the rest collapse (K-shaped economy) | Government Keeps You Poor [1:13] |
| Chair with 5 cracking legs | what holds the economy up | Government Keeps You Poor [7:57-8:03] |
| Pizza grows, your slice doesn't | inequality | Government Keeps You Poor [17:10-17:26] |
| Glass of water drunk in 1 second vs 10 minutes | rain timing vs rain amount | Water [6:19-6:33] |
| Taiwan is Kerala-size | scale of a tiny island's power | Chips [1:36] |
| Smile curve | where the money sits (design and brand, not assembly) | Chips [14:46] |
| A wedding is a company run for 3 days on one WhatsApp group | wedding logistics, and the sponsor bridge | Married [3:53-4:13] |
| Dhoni's number 7 | data vs information | IT [3:01-3:04] |
| A bandage on a wound | gig work as a short fix | Gig [4:44], [21:11] |
| Rupees first, percent second (₹1 lakh: 3,000 GST, 14,000 making, 700 GST) | why jewellery loses 17% | Gold [2:59-3:26] |

**Number rules (E plus I):**
1. Turn totals into per-person, per-month, per-₹100 or per-minute units (DMK per child ₹1.28 lakh; UPI 5 lakh transactions a minute; MP cost per minute; 942 years of minimum-wage work).
2. Turn percentages into rupees (UPI: a ₹3,000 shoe pays ₹12, a ₹2 lakh phone pays ₹300 [13:50-14:00]).
3. Use one round toy example before the real figure (87S: a ₹1 crore bank, a ₹1 lakh loan).
4. Use a comparison country that blocks the obvious objection (Kenya, not the West, in Rape [5:04-5:10]; Vietnam in Government Keeps You Poor).
5. Define jargon in one breath (Nifty, Stridhan, MDR, GSDP, Dalit).
Score 4/4, grade A (consistent across all 9 batches).

### 7.5 Lens 16. Information density
| Video | Tier | Digit-numbers per minute (E) |
|---|---|---|
| Dark skin | hit | 0.2 |
| Leader | hit | 0.4 |
| Tiredness | hit | 1.4 |
| Rape | hit | 2.3 |
| Don't Invest | hit | 3.3 |
| Gold | hit | 6.1 |
| CTC | average | 7.4 |
| Credit cards | average | 4.8 |
| UPI | average (upper, 1.55x) | 5.3 |
| Reliance | provisional miss | 5.4 |
| Talent Stack | miss | 0.4 |

**E:** inside 2026, views vs numbers per minute Spearman = -0.23. Hits median 2.45 a minute, misses 1.6 (but misses are older and shorter).
**Rule (I, grade B):** density is not the lever. The two biggest hits use almost no numbers; the dense hits (Gold, UPI) work because each number is a rupee in the viewer's own pocket. Sweet spot for a money video: 2 to 6 numbers a minute, each with a comparison. For an identity video: under 1 a minute, with stories instead. Score 3/4.

### 7.6 Lens 18. Emotion map
| Video | Arc (beat by beat, E from the cards) | Ending feeling |
|---|---|---|
| Dark skin | hurt (taunt), pity (lunch box), surprise (Krishna), anger (ads, cinema), understanding (biology), shock (caste ranking, colonial science, the dogs sign), responsibility | tenderness (two toddlers who only see beauty) |
| Gold | worry (PM appeal), shock (34,600 t), small anger (pawn shop gap), wonder (neutron stars), warmth (his mother), doubt (trap), relief (insurance), fun (rating skit), pride (1991 Nagercoil) | pride plus permission |
| Tiredness | guilt (Instagram), surprise (emotion), understanding (laptop), relief (fixes) | self-forgiveness |
| Rape | warmth (Megha's life), shock (the call), suspicion (suspects), being wrong (reveals), outrage (data), hope (alternate future) | grief turned to hope |
| Married | curiosity (riddle), amusement (Ambani), understanding (history), mild alarm (loans) | permission and relief |
| Leader | fun (school election), recognition (biases), respect (Major General), guilt (own apathy) | civic duty |

**Signature arc (I):** curiosity, then a sting, then understanding, then a peak of pride or shock at 85 to 90%, then permission. Peak-end: he almost always ends on a warm, shareable feeling, not on anger. Score 3/4.

### 7.7 Lens 19. Persuasion levers (and whether they are honest)
| Lever | Line (E) | Honest or overclaim |
|---|---|---|
| Liking (confession) | "I missed it too" (Budget [0:05]); "I was in both gangs" (No Real Friends [0:39]); Mercedes roadside confession (Civic sense [4:41-4:55]) | honest |
| Authority, borrowed carefully | "it is not me saying it, the report says" (AI Skills [0:26]; DMK [0:17]); Major General; surgeons | honest when named; weak when unnamed ("a Stanford study") |
| Unity | "namma/naama" 74 to 135 times in civic videos | honest |
| Loss aversion | "17,000 gone before the gold reaches your hand" (Gold [3:23-3:26]) | honest, calculated |
| Contrast and anchoring | ₹3,000 shoe vs ₹2 lakh phone; Sanskrit ₹2,500 crore vs scavengers' safety ₹349.73 crore | honest but selective |
| Scarcity | "I only make a video when it is useful" sign-off (14 of 41) | brand device |
| Social proof | "Twitter says correct, correct" (UPI [14:59]) | weak |
| Curiosity gap | withheld names (Liquid Death until 5:06; Gadkari until 12:58; caste until 10:14) | honest if paid |
| Overclaims found (E) | "$1,500 start" vs "$1,500 ad" (Liquid Death); "bonds have no such problem" vs the default-risk disclaimer; "Scam" title on a "compromise" video; "Fake" for "invisible"; "Don't invest" for "invest passively" | risk |
Score 3/4.

### 7.8 Lens 20. Language mix and cultural codes
- **E:** English-root share (rough heuristic, plus or minus 10 points) fell from about 40 to 70% (2024 to 2025) to about 10 to 30% in 2026. The most Tamil-heavy videos include the hits Dark skin (about 22%), Married (about 10 to 15%), Leader (about 10 to 15%). The most English-heavy include the misses Smart People Stay Poor (about 65 to 70%), Social Media (70 to 80% on clean lines), AI Skills (50 to 55%).
- **E:** 2026 videos use colloquial Chennai Tamil with English nouns (statement date, billing cycle, inflation). Formal written Tamil appears in the 2023 video and in news-clip quotes.
- **Cultural code bank (E):** Krishna, Rama, Draupadi; MGR, Kamal, Rajinikanth; Thirukkural, Tholkappiyam, a Tamil proverb about building a house and conducting a wedding; *moi*; *thaali*; pawn shops; parotta; Tirunelveli halwa; Cavin's milkshake; Marina; Keeladi; Ambattur; Sriperumbudur; GST Road; Vidaamuyarchi as the word for grit; Dhoni's 7; RCB; first-day-first-show; ration shops; Amma brands; "Thaimaaman / Annan / Nanban".
- **Rule (B):** keep Tamil grammar and English only for words people already use; one cultural anchor per big idea. Score 3/4.

### 7.9 Lens 21. Persona, voice and signature lines
**Persona card (I, built on E):**
- Archetype: the curious anna (older brother) who studied it for a week, admits he was wrong, and protects you. He is 25 to 26 in 2026 (Don't Invest [1:44]; Delimitation [9:25]), from Tirunelveli (87S [0:00]), an ex-Zoho employee who runs an agency and a team.
- Three adjectives: humble, fair, protective.
- Trust devices: confession before accusation; "not an expert"; reversal on camera; balance lines; shows his team and his mother.
- What he never does: take a party side; tell you whom to vote for; give a stock tip; shame the viewer without shaming himself first.

**Voice shift over time (E):** 2024 Liquid Death uses "neenga" 21 vs "namma" 2 (teacher). 2026 Water uses "namma/naama" 93 vs "neenga" 4 (fellow citizen). **Inside 2026 (E, new count):** views vs the you-to-we ratio Spearman = +0.40; 2026 top 14 median ratio 0.43 vs bottom 14 median 0.21. **I (grade C):** the most "we"-heavy 2026 videos are civic maps (DMK 135 "we" words, Rupee 134, Water 89); personal topics talk more to "you". So "we" is right for civic fairness, "you" for personal stakes.

**Signature lines (E, counts across the 41 transcripts by text search; vocabulary markers only):**
| Line (marker) | Files | Role | Hit ingredient or brand tag? |
|---|---|---|---|
| "day one" sign-off | 18 | brand close | **brand tag**: in 5 of 10 hits and about 3 of 10 misses |
| "only when useful" scarcity line | 14 | subscribe reason | brand tag |
| name-is-hard-to-search joke | about 13 | subscribe reason | brand tag |
| "simple-aa sollanum" simplifier | 13 | translation cue | craft habit |
| "right into the system" launch line | 9 (from May 2026) | brand launch | brand tag |
| "now back to the video" | 5 | sponsor exit | craft habit |
| "padikka padikka" research confession | 3 | effort signal | craft habit |
| "bayangaram" intensifier | 29 files, 131 times | emphasis | voice texture |
| "solraanga / solvaanga" hearsay verbs | 36 files, 147 times | soft sourcing | voice texture |

**Rule (A):** the catchphrases do not make hits; misses use them too. They build recognition. Score 3/4.

### 7.10 Lens 22. Research method and evidence patterns
**The evidence ladder he uses (E, from all 9 batches):**
| Level | Type | Examples |
|---|---|---|
| 1 | Official documents | TN Budget highlights PDF; white paper; Economic Survey; RBI data; Article 82 and 334A; laws of 1993 and 2013 |
| 2 | Named reports and institutions | WEF Future of Jobs; NIPFP multipliers; NITI Aayog; ILO; UNODC; Hindustan Times (dated); Pew |
| 3 | Field work | school election experiment; Ambattur visit; Zoho HQ; operation theatre; phone calls to a jeweller and a pawn shop; Tirunelveli enquiry; the ₹1 lakh team test; his mother on the phone |
| 4 | Experts | Major General Indrabalan; Dr K. R. Shanmugam; surgeons; an ex-Texas Instruments fab manager; Gukesh |
| 5 | History and culture | 1947, 1962 (flagged), 1991; Periyazhwar; Thirukkural; Stridhan; Risley's 1901 census |
| 6 | Unnamed studies and hearsay | "a Stanford study", "research says", the Tamil "-aam" hearsay suffix |
| 7 | His own maths | per ₹100, per child, interest timelines, 942 years |

**Research volume over time (E):** 0 data points (2023 to 2024 videos) to about 8 (2025) to 18 to 35 (2026). The 2026 videos combine at least three source types: field or interview, a document or report, and an international comparison.

**How he speaks sources (E):** research confession ("as I kept reading" markers in 3 files); "padi" (as per) for reports; the hearsay suffix "-aam" for second-hand claims (Sterlite [2:22], [8:35], [9:08]); "it is not me saying it"; "proven facts on one side, allegations on the other" for a named person (Petrol [13:09-13:12]).

**Error log (E, found by the cards; do not reuse without checking):**
| Video | Problem |
|---|---|
| Liquid Death | hook calls $1,500 the start money; the body says it was the ad spend |
| Bonds | ₹164 for 3 months on ₹10,000 does not match 11.5% YTM (simple interest gives about ₹288) |
| DMK | ₹13.18 lakh crore / ₹35.7 lakh crore GSDP is about 37%, not the 28% ratio cited |
| CTC | 1,70,000 vs 1,74,000 at [0:19] and [0:29]; chapter says 24 LPA, script says 28 LPA |
| Budget | income items add to ₹66.8, said as ₹66.9 (rounding) |
| Gold | "1962" (rules usually dated 1963 or 1968, X); NGC 4993 framed as the source of Earth's gold (X) |
| Rape | "Spotlight" called a Netflix series (it is a 2015 film, X) |
| Heart | colorectal cancer called the 3rd [?] and later the 4th most common |
| Government Keeps You Poor | 1,87,00,000 [?] applicants restated as "1.5 crore plus" |

**So what (I):** the research is wide and visible, which is the trust engine; but sourcing is often unnamed and there are regular small maths slips. **We beat him by naming every source and recalculating every number.** Score 3/4.

---

## 8. Layer E: distribution and growth

### Lens 23. Comment, share and save triggers
| CTA type | Example (E) | Comment rate | Verdict (I) |
|---|---|---|---|
| No ask, contested identity topic | Leader (no spoken comment ask) | 1.107% (#1) | topic is the trigger |
| Open dilemma ending, no ask | Sterlite ("whose national interest?") | 0.616% (#3) | dilemma works |
| No ask, party name in title | DMK | 0.589% | identity works |
| Comment bait inside a joke | Budget ("guess who launches the Thangamagan scheme") | 0.469% (#5) | playful bait works on politics |
| Binary ending question | Delimitation (equal voice per state or equal vote per person?) | 0.218%, 2.8x its cohort | works |
| Two one-word keyword prompts | Government Keeps You Poor (comment IT; comment DEBT) | 0.224%, 2.3x its cohort | works, and doubles as topic research |
| Plain "tell me in comments" | Don't Invest | 0.051% (rank 39) | does not work alone |
| Share with a named target | Dark skin (send it to the friend who teases); Parasocial (the friend who needs this); Leader (send it before the election); DMK (send it to whoever forwarded the scary number) | n/a (no share data) | best share mechanic, I |
| Save assets | Credit cards (prompt doc, MITC checklist); Parasocial (12-question quiz web page) | | save and return |

**Rule (B):** choose the CTA for the goal: reach videos (Gold, Don't Invest) get low comments whatever you ask; for comments, end on a binary question or a keyword prompt; for shares, name the person to send it to. Score 3/4.

### Lens 24. Algorithm signals (proxy only)
- **CTR proxy (E):** hits have low like rates (median 2.12%), which fits travel beyond subscribers.
- **Watch proxy (I):** held loops and late payoffs on 15 to 20 minute videos.
- **Satisfaction proxy (E):** title-body gaps show up as low like rates against the cohort (87S 1.31%; Kfw 0.78x cohort).
- **Session proxy (E):** internal links, series ("Episode 1"), back-to-back runs.
- **Warning (E plus I):** from 25 Aug 2026, views rose while like rates fell 3x and subscribers grew only about +5K in 2 weeks (900K Q&A on 9 Oct to 905,000 on 23 Oct). Paid promotion is possible; use Jan to Aug 2026 numbers as the clean benchmark.
- Score 2/4, grade C (no CTR or retention data).

### Lens 26. Format portfolio and flywheel
| Format | n | Median views | Best | Job (I) |
|---|---|---|---|---|
| Case study / explainer | 41 | 178,318 | 486,051 | authority, sponsors, the brand |
| Podcast (TLP) | 35 | 172,028 | 1,271,023 (Kisthenics) | reach, guests, sponsor inventory; money guests median 631K, celebrities 466K, founders 128K |
| Self-help how-to | 16 | 91,540 | 1,132,305 (Master English) | early reach (2024), retired after Oct 2025 |
| Personal, vlog, Q&A | 11 | 72,341 | 898,918 (Introvert vs 11 Strangers) | mostly weak (0.24x to 0.33x) unless it promises money or an experiment |

- **E:** the first 200K subscribers came in under 3 months with only 5 long-form videos (Silver Play Button description, 7 May 2024) and the channel said it was making reels on business tactics. **I:** short-form built the base; long-form sits on top. No Shorts data in the repo.
- **E:** themes are shared across podcast and case study in the same weeks (K-shaped economy; middle-class trap).
- Score 3/4.

### Lens 27. Experiments
- **E:** two titles for one video at one view count (Reliance). New formats tried and kept (whodunit, rating skit, school experiment, trailer cold open) or dropped (self-help, listicle titles: 0 of 28 in 2026).
- Score 2/4, grade C.

### Lens 28. Growth stage and trajectory
| Era | What changed (E) | Case-study median |
|---|---|---|
| 2023 | formal Tamil, no story, no number, category "Music", no tags | 9,317 (one video) |
| 2024 | self-help hits, short explainers, "Explore with Epaphra" name | 63,486 |
| 2025 | podcasts carry the channel; first sponsor (Jan 2025); 7 of 8 case studies sponsored | 133,587 |
| 2026 | "world is a system" positioning, 18-minute case studies, field work, Tue/Fri cadence, shorter titles | 209,656 |
| Late Aug 2026 on | views up, likes down 3x, Sep burst of 11 uploads | 276,883 |

Score 3/4, grade A for the trajectory.

---

## 9. Layer F: money, risk and replication

### Lens 29. Monetisation and sponsor integration
**E:** 30 of 103 uploads carry a dedicated paid read. Brand groups: fintech, investing and insurance 12; business software 8 (Zoho Workplace 4, Odoo 3, Hostinger 1); education 6; other 4. A standing affiliate block (Zerodha, Tickertape, Ditto) sits in 57 of 103 current descriptions. Own products: storytelling masterclass, writer app waitlist, content-creation programme waitlist.

**Two sponsor styles (E):**
| Style | Position | Examples | Length |
|---|---|---|---|
| (a) Slot after the hook | 1 to 3 minutes in (7 to 24% of runtime) | Tiredness Zoho [1:27], 24 s; Chips Zoho [2:33], 112 s; Sterlite Odoo [3:31], 86 s; Married Odoo [4:13], 77 s; DMK Wint Wealth [4:49], about 130 s; Water UPES [2:43], 79 s | 24 to 130 s |
| (b) Woven as "the tool I use" in the practical part | 33 to 70% in | CTC Axis Max Life [4:05], about 50 s; Talent Stack Newton [3:01], 76 s; Groww [5:51], 41 s; INDmoney [11:24], 226 s; Stable Money [12:01], 86 s; DOT School [13:31], 51 s | 41 to 226 s |

**The integration template (built from the best reads, E):**
1. **Bridge in from the topic's own problem**, not from "this video is sponsored": group insurance dies with your job, so a term plan (CTC [3:38-4:05]); a wedding is a company run on one WhatsApp group, so business software (Married [3:53-4:25]); no land cushion, so a bond cushion (Kfw [11:58-12:07]); tired people juggle many apps, so one suite (Tiredness [1:40]).
2. **Bend the copy to the topic** (Tiredness: "for tired people like us").
3. **One personal proof** (his Gmail-to-Zoho story, Chips [3:12-3:26]; he used INDmoney 3 years ago, Rupee [11:34]).
4. **Open a small loop and pay it later as a step in the story** (Tiredness [1:48], paid at [5:12] as Fix 1).
5. **Bridge out with a stock line** ("now back to the video" in 5 files; "let's go back"; or a thematic carry-over, as ACKO's "be prepared" flows into "the system is unprepared").
6. **Read the disclaimer** for money products (Groww, Stable, Wint).
7. **Chapter it honestly** (he sometimes names the chapter as content, for example "Understanding Bonds" for the Wint read: we should label it "Sponsor").

**What fails (E):** a 226-second read placed as the answer to the video's own question (Rupee, 0.52x, likes and comments both below cohort); a jarring bridge from a human tragedy to a CRM (Sterlite). **What does not matter (E):** sponsored vs not (182K vs 216K in 2026, mostly topic mix). Score 4/4, grade A.

### Lens 30a. Risk register
| Risk | Line or fact (E) | Severity 1-5 | Fix for us |
|---|---|---|---|
| Investment-advice look | Gold 1-to-10 ratings with the Zerodha demat link placed at the ETF recommendation (74%); 10 to 20% dollar allocation inside the INDmoney read; bonds "no such problem" vs the default disclaimer | 4 | "Not investment advice" line; no allocation numbers; keep affiliates out of rankings; consistent risk language |
| Sloppy numbers | error log in Lens 22 | 3 | fact log per video; recalculate every figure |
| Political heat | party names in tags (TVK, DMK, BJP) while the script names none | 3 | keep the script neutral; steelman both sides; never tag-bait a party we do not discuss |
| Named person allegations | Gadkari (Petrol) | 4 | his method is right: "proven facts vs allegations", rebuttal included |
| Sensitive topics | caste (Civic sense, Dark skin), sexual violence (Rape) | 4 | his method is right: no sponsor, no asks, disclaimers, fiction labelled as a representation |
| Undisclosed partnership | Smiles Hospital thanked, booking number in the description, no disclosure | 3 | always disclose |
| Title bait | Scam, Fake, Don't Invest, Heart Attacks | 3 | the body must pay the title in the first minutes |
| Paid promotion distorting signals | the like-rate break | 2 | track like rate and comments per view as an organic check |
| Third-party clips and film scenes | TV news clips, Kaakha Kaakha, Goundamani | 2 | short clips with commentary only; credit sources |

---

## 10. What makes a hit vs a miss (with numbers)

### 10.1 Hits vs misses side by side (E)
| Feature | 10 hits (median) | 10 misses (median) | Holds inside 2026? |
|---|---|---|---|
| Year | 9 of 10 in 2026 | 7 of 10 before 2026 | n/a: era is the biggest confound |
| Topic class | 0 concept or company explainers | 8 of 10 (6 concept or jargon, 2 company) | yes: 2026 misses are Sterlite (civic place), Rupee (macro), Reliance (company) |
| Length | 996 s (16:36) | 631 s (10:31) | **no**: inside 2026 length does not predict views (-0.13) |
| Clean words a minute | 153 | 141 | weak (2026: -0.09) |
| Words in the first 60 s | 181 | 160 | partly (2026: +0.39) |
| Digit-numbers a minute | 2.45 | 1.6 | **no** (2026: -0.23) |
| First number | about 9 s | about 29 s | weak (2026: -0.17) |
| Like rate | 2.12% | 5.05% | the reverse: hits travel past fans |
| Comment rate | 0.087% | 0.206% | the reverse |
| In-video sponsor | 4 of 10 | 5 of 10 | no effect |
| "Day one" sign-off | 5 of 10 | about 3 of 10 | brand tag, not a cause |
| Upload in the 15:00 hour | 7 of 10 | 5 of 10 | C, small n |

### 10.2 The pattern table (Pass 3 style)
| Pattern | Hits with it | Misses with it | Median with / without (E) | Group sizes | Above noise? | Holds in one era? | Grade |
|---|---|---|---|---|---|---|---|
| Personal stake topic (body, money, family, identity, vote) | 10 of 10 | 2 of 10 (IT placements, Talent Stack marks: a personal life stage, but led by a concept) | 2026 personal myth-bust 227K vs system map 136K | 9 vs 9 | yes (1.67x) | yes (all 2026) | A |
| Contrarian "Don't X" title | 2 | 0 | 381K vs 149K | 2 vs 55 | yes | yes | B (n=2) |
| Tamil household sentence as the hook and title | 1 | 0 (Talent Stack used a household line but in 2025) | 486K | 1 | n/a | n/a | C |
| Semi-peg (evergreen plus timely hook) | Gold, Married, Chess, Rape (I) | AI Skills | 2026: 247K vs 126K news | 8 vs 9 | yes (1.96x) | yes | B |
| Field proof (visit, test, expert) | Leader, Chess, Gold, Heart (just under) | none | witness/access type 278K | 4 | direction | yes | B |
| Jargon or concept first | 0 | 6 | 0.38x to 0.52x outlier | 6 | yes | partly (era) | B |
| Strong stake buried after minute 8 | 0 | Rupee, and the averages Budget, Water, Chips, Social media | below median | 5 | direction | yes | B |
| Title-body gap | Don't Invest (soft) | Smart People Stay Poor, 87S, Petrol | lowers likes vs cohort | 4 | direction | yes | B |
| Long sponsor as the mid-video answer | 0 | Rupee | 0.51x era | 1 | n/a | | C |
| TN politics topic | Leader | Sterlite | 199K, comment 0.589% | 5 | comments yes | yes | A (comments), B (reach cap) |

### 10.3 Why hits won (I, each tied to E above)
1. A stake inside the viewer's own life, not outside it.
2. The strongest asset in the title (a taunt, a forbidden command, a buying question, a fear number).
3. A concrete opening in 10 to 30 seconds, then a flip by 1:30.
4. Proof by doing (experiment, visit, calls, expert) or a story vehicle (Megha, Rio, the milkshake).
5. Momentum: Aug 18 to Sep 8 2026 was a hot run (178K, 367K, 486K, 395K, 306K).

### 10.4 Why misses lost (I, each tied to E above)
1. A concept or company explained from the outside (Talent Stack, Dunning Kruger, Neuromarketing, Liquid Death, Reliance).
2. Jargon or a definition as the hook; the subject unnamed for 2 to 4 minutes.
3. The best asset in the description, not the title (80% of iPhones on EMI; ₹3 in 1947 to ₹96 now).
4. Civic place names with no "you" (Sterlite, No Water in Chennai).
5. Early channel: no audience yet (2023 to 2024).
6. Title promises one thing, the body another.
7. Note the miss pattern of **high likes, low views** (Neuromarketing 6.57% likes, #1 of 41; Talent Stack 5.49%; IT 6.45%): the watchers loved it; the packaging failed. Fix the title, not the script.

---

## 11. Replicable vs personality-dependent (Lens 30b)
| Tactic | Tag | Why | What we use instead for P |
|---|---|---|---|
| Personal-stake topic filter | R | a test anyone can run | |
| The flip sentence | R | | |
| Household sentence or scene in the first 10 s | R | | |
| "Per ₹100", per child, rupees first | R | | |
| One running household model | R | | |
| Numbered stages, culprits, acronyms | R | | |
| Double reversal (best, trap, truth) | R | | |
| Whodunit with a composite local character | R | needs careful labelling as fiction | |
| Field test (phone calls, ₹1 lakh test, school experiment) | R | cheap and local | |
| Keyword comment prompts | R | | |
| Binary ending question | R | | |
| Balance lines, proven facts vs allegations | R | | |
| Tue/Fri 15:30 cadence | A | needs a team to sustain twice a week | start at once a week |
| Sponsor bridged from the topic | A | needs sponsors | affiliate or own product first |
| Confession voice ("I was wrong", "naanume") | A | must be true for us | our own real stories |
| Tamil cultural anchors | A | must be factual and ours | |
| Rating skit with the team | A | needs a second voice | our second host |
| Zoho HQ access, ex-Zoho stories | P | his career | a local company we know |
| Gukesh, Major General, surgeons | P | his access | local experts, college professors, doctors we know |
| His face, age, life milestones (car, studio, office) | P | his story | our own milestones |
| Podcast reach and Madurai Veeran franchise | P | his network | one recurring expert guest |
| Possibly paid promotion | P | money | none |

**Replicability score (framework 7.5):** 22 tactics: 12 R (24 points), 5 A (5 points), 5 P (0). 29 / 44 = **66% replicable**.

---

## 12. Three fully annotated example scripts

How to read: each row is one beat. **Time** and **Seconds** come from the transcript timestamps. **Words** = clean words in that window (unclear lines removed; `beats.py`). **L#** = line numbers inside the transcript file, so the exact Tanglish can be read there. **What is said** is a close English paraphrase (see the quote policy in 0.6). **Knot** = the open question the beat opens (O) or closes (C). **Viewer's silent thought** is my inference.

### Script 1: "Tiredness Is a Lie (Here's the Truth)" (Q9Jw_QdRd5I)
**Card facts (E):** Fri 1 May 2026, 15:41 IST; 8:22; 391,297 views (2.19x, rank 3); 13,832 likes (rank 3); comment rate 0.061% (rank 37). Sponsor Zoho Workplace. Transcript: 2 unclear lines of 190. 1,402 clean words, 168 a minute.
**Format:** problem, mechanism, fixes (short-form template B).

| # | Time | Sec | Words | L# | What is said (paraphrase) | Job | Knot | Device | Viewer's silent thought (I) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00-0:22 | 23 | 65 | L1-L9 | 8 billion people wake up with the same 24 hours; top athletes and company teams use them fully; for them a day is not enough | scale | O: why not me? | big-number scale, contrast with top performers | "Same 24 hours, but I waste mine" |
| 2 | 0:23-0:52 | 30 | 83 | L10-L22 | Just thinking of a book or the gym tires us; yet 2 hours of Instagram feels effortless; why does the brain treat the good thing as the villain? Not here to motivate you; science will explain why we are always tired; host ID | contradiction plus promise | O: why does the gym thought tire me? | daily contradiction; guilt trigger (Instagram); anti-guru promise | "That's exactly me. Tell me why" |
| 3 | 0:53-1:26 | 34 | 93 | L23-L25 | He thought tiredness meant no energy; but a runner finds energy at the end of a race, and you find energy to call your crush; the answer: tiredness is an emotion with a duty, like fear or love; it stops you wasting energy | **the core answer, at 14%** | C: the main question, early | confession ("I thought..."), two everyday examples, the flip (the one verbatim line in 7.1) | "Oh. So I'm not lazy" |
| 4 | 1:27-1:51 | 25 | 66 | L26-L35 | Before that, the sponsor: one suite for mail, docs, sheets, calls; made for tired people like us; I'll show how I use it; now back | sponsor | O: how does he use it? | topic-bent copy; small loop | "Fine, short" |
| 5 | 1:52-3:23 | 92 | 267 | L36-L77 | The brain is 2% of body weight but uses 20% of energy; thinking releases glutamate; like a laptop with 100 tabs that overheats; early humans made few decisions, we make 30,000 to 35,000 [?] a day; the junk builds up and the brain slows us down | mechanism 1 | C: why I'm tired | 2% vs 20% contrast; laptop analogy; ancient vs modern | "My brain is a laptop with too many tabs" |
| 6 | 3:24-4:22 | 59 | 177 | L78-L100 | But however tired we feel, we can doom-scroll for hours; the reason is dopamine; just imagining a reward releases it (a boy calling a girl, a girl thinking of ice cream); the modern curse is that everything triggers it | mechanism 2, re-hook | O then C: why can I scroll? | "aanaa" turn; relatable romance and food examples | "That's why I can scroll but not study" |
| 7 | 4:23-4:48 | 26 | 66 | L101-L108 | So how do we work among distractions? Use the brain carefully; top performers wear one T-shirt and plan meals; he admits most of us don't have that freedom | bridge | O: what do I do? | empathy line; celebrity habit | "Yes, I can't plan my meals" |
| 8 | 4:49-5:29 | 41 | 121 | L109-L125 | Fix 1: you can do one task at a time; the 1,000 tasks in your head drain the battery; write them down; he uses the sponsor's to-do app; each tick gives dopamine; win-win | fix 1, **pays the sponsor loop** | C: sponsor loop | battery image; product as a story step | "I'll make a list today" |
| 9 | 5:30-6:14 | 45 | 144 | L126-L141 | Another problem: tasks waiting on someone's approval keep running in your head; at his old job an urgent email waited on the manager; split it into draft, pricing, team check, approval, so you see progress | fix 2 | | personal work story | "My boss approvals, exactly" |
| 10 | 6:15-7:09 | 55 | 120 | L142-L162 | Afternoon slump; coffee doesn't fix it; many of us are biphasic sleepers; Churchill, Rockefeller and Ronaldo nap; even 20 minutes with eyes closed helps | fix 3 | | history and famous names | "So napping is normal" |
| 11 | 7:10-7:53 | 44 | 120 | L163-L181 | Myth: coffee gives energy; truth: adenosine builds up all day; caffeine only blocks the receptor; when it wears off, all of it hits at once | fix 4, myth bust | | block-on-a-receptor picture | "That's my 5 pm crash" |
| 12 | 7:54-8:22 | 28 | 80 | L182-L190 | Our brain is old, the world is new; manage the battery and you sleep well; a twist on "you only live once"; use each 24 hours; live fully | payoff | C: opening 24 hours | callback to the opening 24 hours; aphorism twist | "Nice. Saving this" |

**The neck (what makes this script work):** the answer to the title arrives in the first 90 seconds, so the viewer feels rewarded at once; then every 40 to 60 seconds an "aanaa" opens a smaller question (why can I still scroll? what do I do? what about coffee?) and each is closed with a physical picture (laptop, battery, block). The sponsor is a step in Fix 1, not an interruption.
**Why few comments (I):** it is a save-and-like video; nothing to argue about.
**What we would improve:** name the sources (no study or expert is named); check the 30,000 to 35,000 decisions figure ([?]); add one Tamil cultural anchor (none in the video).

### Script 2: "கறுத்து போயிட்டியா? The Curse Of Dark Skin In Tamil Nadu" (YGVdJ1ILQ30)
**Card facts (E):** Fri 28 Aug 2026, 15:30 IST; 19:08; 486,051 views (#1 of 41, 2.73x, 2.14x its era); like rate 1.72% and comment rate 0.111% (both at the cohort median). No sponsor. Transcript: 7 unclear lines of 353. 2,864 clean words, 150 a minute. About 6 numbers in 19 minutes.
**Format:** lineup of culprits.

| # | Time | Sec | Words | L# | What is said (paraphrase) | Job | Knot | Device | Viewer's silent thought (I) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00-0:17 | 18 | 45 | L1-L6 | A woman close to him is accomplished, with international recognition; yet the first question relatives ask is why she has turned dark (the title sentence; the line carries a [?]) | cold open | O: why do we do this? | the household sentence; success vs taunt contrast | "My relatives say this" |
| 2 | 0:18-0:33 | 16 | 57 | L7-L12 | His own memory: 8th standard, last bench, a girl threw her lunch box and walked out crying because everyone called her dark; he still sees her face | second story | | personal memory, image | "I saw this in school too" |
| 3 | 0:34-0:58 | 25 | 74 | L13-L22 | The surprise: once dark skin was praised; Krishna's name means dark; Rama and Draupadi were dark and called beautiful | twist | O: so how did it flip? | myth reversal with gods | "Wait, Krishna means dark?" |
| 4 | 0:59-1:19 | 21 | 63 | L23-L29 | How did we land here? He learned a lot; he will explain how colourism began and what colour actually says about a person; launch line | promise and launch | O: the origin | question plus promise; "right into the system" at [1:17] | "Okay, tell me" |
| 5 | 1:20-4:11 | 172 | 377 | L30-L72 | Marked from birth: after health, the baby's colour is noticed; girls are hit harder; extra jewels and dowry at marriage; a matrimony site's skin filter, removed after a court case; a 21-year-old bride's suicide; jobs asking for "presentable" | the lived harm | | cases from birth to job; escalating stakes | "This is real harm, not a joke" |
| 6 | 4:12-5:59 | 108 | 284 | L73-L109 | Culprit 1, capitalism: sell insecurity as a problem; the fairness cream ad story (sad dark girl, happy fair girl); renamed later; a men's version too; a pile of isms | culprit 1 | | brand story; contrast | "The ads did this" |
| 7 | 6:00-9:52 | 233 | 517 | L110-L175 | Culprit 2, cinema, the longest chapter (20%): hammered into our heads daily like a nail; fair heroes of the MGR and Kamal era; Rajinikanth changed heroes, heroines still chosen fair; chicken or egg; comedy shaming; social media brings progress | culprit 2, peak of cultural anger | | Tamil cinema code; metaphor (nail); balance (progress) | "Cinema really did this" |
| 8 | 9:53-12:04 | 132 | 260 | L176-L203 | Science: India's diversity; near the equator; melanin protects folate from UV; vitamin D | myth bust, calm | | biology explained simply | "So it's just melanin" |
| 9 | 12:05-14:09 | 125 | 353 | L204-L253 | Gods and ancient India, with a sensitive-topic disclaimer; gods dark and fair; varna split by work; outdoor workers darker, indoor elite fairer; colour became a caste guess; **the first ranking** at [13:59] (73%) | the origin reveal | C: how did it begin? | disclaimer; occupation logic | "So it's caste underneath" |
| 10 | 14:10-16:09 | 120 | 321 | L254-L286 | "I thought the British brought it", but it existed before; 1901 census; Risley measuring noses; north fair, south dark; scientific racism; Chennai's Black Town and White Town; the "Indians and dogs" sign | culprit 4, institutionalised | | self-correction; local geography; shock image | "And the British made it official" |
| 11 | 16:10-17:39 | 90 | 280 | L287-L321 | One week of research changed him; the subconscious is hard to change; share it, talk in your friend group; next time a friend teases, send them this video; more education, more empathy | action and **share target** | | humility; named share target | "I know exactly who to send this to" |
| 12 | 17:40-19:08 | 88 | 233 | L322-L353 | His own conditioning by family; never pass this to a child; two toddlers, one dark and one fair, see only beauty; thanks; subscribe with the name joke; sign-off | emotional close | C: back to relatives | callback to relatives; tender image | "That's how it should be" |

**The neck:** the title and the first line are the same sentence every viewer has heard. That turns a social topic into a personal memory in 13 seconds. The body then spreads the blame across five culprits (ads, cinema, biology myths, caste, the British), so viewers can share it with family without feeling accused, and it ends with a named share target.
**Why median likes but #1 views (I):** breadth and shares, not unusual intensity.
**What we would improve:** the Rajasthan, West Bengal and matrimony cases are undated and unsourced; add dates and sources. The opening person's word may be an ASR slip; check before reuse.

### Script 3: "Should You Buy Gold in 2026?" (PRMgf_IE6VU)
**Card facts (E):** Tue 6 Oct 2026, 17:24 IST; 17:13; 340,022 views in 17 days (20,001 a day, 2nd fastest of 41); like rate 0.59% and comment rate 0.035% (both the lowest of 41, inside the late-2026 like-rate break). No paid sponsor; Zerodha affiliate link mentioned at the ETF recommendation. Transcript: 3 unclear lines of 326 (the cleanest of its batch). 2,619 clean words, 152 a minute. About 105 digit-numbers (6.1 a minute).
**Format:** question with an experiment and a double reversal (long-form template A).

| # | Time | Sec | Words | L# | What is said (paraphrase) | Job | Knot | Device | Viewer's silent thought (I) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00-0:27 | 28 | 64 | L1-L9 | A Hindi clip of the appeal not to buy gold; the PM is pleading; in 1962 (flagged) holding a gold bar was a crime; yet Indians are obsessed whatever the price | news clip plus contradiction | O: who is right? | news clip, agree-then-twist; government vs obsession | "I was going to buy gold this Diwali" |
| 2 | 0:28-0:51 | 24 | 58 | L10-L15 | He had a question and found something shocking: Indians hold about 34,600 tonnes, more than the top 10 countries' reserves, with the people, not the government | shock number | | scale comparison | "We own more than America?" |
| 3 | 0:52-1:40 | 49 | 132 | L16-L28 | He phoned a jeweller: a 2 g ring costs 33,000 to 35,000 with GST; a pawn shop pays 23,000 to 25,000; neither is cheating; so how is this an investment? Should I have bought 2 years ago? Will it be good later? Where and how? He is not a finance expert | field test plus question stack plus humility | O: 4 questions | phone-call experiment; loss in rupees; "not an expert" | "I lose 10,000 the moment I buy?" |
| 4 | 1:41-2:28 | 48 | 108 | L29-L39 | He studied and found 3 things: a rating of gold forms, a clear answer on investment, which gold fits your situation; above all, a Nagercoil man's gold decision in 1991 helped build today's India; watch to the end | promise plus long loop | **O: 1991 loop (to 88%)** | numbered promise; local hero tease | "A Tamil man saved India with gold? Must see" |
| 5 | 2:29-3:59 | 91 | 207 | L40-L69 | The ₹1 lakh experiment: two team members get ₹1 lakh each; one buys jewellery (3% GST 3,000, 14% making 14,000, 5% GST on making 700, so only 83,000 of gold, 17,000 gone), the other a gold ETF (expense ratio ₹300 to 800 a year, about 99,000 [?] of gold); same day, same gold, big gap | proof by doing | C: part of "is it an investment" | team experiment; rupees first, percent second | "Jewellery loses 17% on day one" |
| 6 | 4:00-5:49 | 110 | 280 | L70-L103 | Don't be scared, quick history: gold is older than Earth (neutron stars, flagged); from galaxies to the thaali; it never rusts; emperors fought for it; anger beat: why 1.5 lakh for 10 g? The London auction sets the price; India imports all its gold; duty raised from 6% to 15% | origin plus price mechanics | O: why so costly? C: by 5:43 | humour ("don't be scared"); cosmic wonder; thaali anchor | "So the price isn't the jeweller's fault" |
| 7 | 5:50-8:34 | 165 | 404 | L104-L159 | Our obsession: India kept gold as savings; Stridhan; gold was the social security women built for themselves; gold loans of about 20 lakh crore; no salary slip needed; his mother on the phone: jewels give respect at functions | culture plus emotion | | his mother's voice; women's history | "That's why Amma buys gold" |
| 8 | 8:35-11:37 | 183 | 477 | L160-L221 | The numbers everyone quotes: gold beat Nifty over 10 and 20 years, so gold is best; the trap: the end point is an all-time high; 1980s to 2001 gold rose but lost 41% of buying power, so gold felt like a trap; deeper: 1964 to 2026 about 5.9% above inflation a year; loss odds fall the longer you hold; in crashes gold protects; so it is portfolio insurance | **double reversal and verdict (67%)** | C: is it an investment? | thesis, antithesis, synthesis; statistical-trap warning | "So it's insurance, not a jackpot" |
| 9 | 11:38-13:28 | 111 | 321 | L222-L256 | Choose your path: for one-year returns, no gold; jewellery only to wear; coins or bars for emergencies; ETF via a demat account (link in description); gold mutual fund adds about 1%; digital gold is a jeweller who might shut shop | choose-your-path advice | C: which gold for me | "if you want X, buy Y"; affiliate at the ETF moment | "I'll do an ETF" |
| 10 | 13:29-14:43 | 75 | 186 | L257-L283 | Rating skit with the team, Instagram style: jewellery 2/10, digital 5, physical 4, mutual fund 7, ETF 8; not an expert; at home wedding gold gets bought anyway; Gen Z taps buy on a green chart; insurance, never an all-gold portfolio | format break plus summary (78-82%) | C: the rating promise | team skit; humour | "Easy table, screenshot this" |
| 11 | 14:44-16:15 | 92 | 231 | L284-L315 | How gold saved India: May 1991, reserves gone, nobody helped; the RBI governor, born in Nagercoil, pledged about 46.91 t of gold for an emergency loan; it bought time for reform; gold from a galaxy saved a person and a country | **long-loop payoff (88%)** | C: 1991 loop | local hero; callback to the galaxy | "Proud. Sharing with Appa" |
| 12 | 16:16-16:39 | 24 | 68 | L316-L323 | Action: check gold's share of your savings; above 50%, no need for more; add slowly; buy wedding gold happily, but not as an investment | action plus permission | | permission, not orders | "Okay, I'm allowed" |
| 13 | 16:40-17:13 | 33 | 83 | L324-L326 | Why he made it: clarity on what gold adds to your life; comment if you got clarity; only when useful; subscribe; the name joke; sign-off | CTA | | brand close | |

**The neck:** a real rupee experiment in minute 3 makes the abstract question ("is gold an investment?") a loss you can feel (17,000 gone), and a double reversal at 53 to 67% makes the viewer feel they reasoned it out themselves. The 1991 local-hero loop holds them to 88%.
**Why the lowest likes and comments (I):** a cold search audience at a price peak, plus the late-2026 like-rate break; a balanced verdict leaves nothing to fight about.
**What we would improve:** check 1962 and the neutron-star claim (X: likely wrong); fix the "99,000 [?]" and the "12, 2 out of 10" slip; add a "not investment advice" line and keep the affiliate link out of the rating moment.

---

## 13. The 20 most important replicable rules (ranked)
Ranked by size of evidence times how often it applies. Each rule: what to do, the evidence, the grade.

1. **Pick a topic inside the viewer's own life (body, money, family, identity, vote), never a concept or company from the outside.** E: 0 of 10 hits vs 8 of 10 misses are concept or company explainers; 2026 personal myth-bust 227K vs system map 136K (n=9 each). Grade A.
2. **Write the flip before anything else:** "Most think X. Actually Y. It matters to you because Z," and say it by about 1:30. E: every top-quartile video has a one-line flip; Money vs Wealth (rank 41) has only the familiar idea. Grade B.
3. **Put the strongest asset in the title:** the household sentence, the forbidden command, the buying question or the fear rupee number. Under about 40 characters, no jargon first. E: Tamil-sentence title #1 (486K); Don't X 381K; jargon titles 0.38x to 0.52x; short 2026 titles 1.59x. Grade B.
4. **Open on something concrete in the first 10 to 30 seconds:** a scene, a person, a taunt, a confession. E: all 10 hits open concretely; story-first 2026 median 227K vs news-first 174K. Grade B/C.
5. **Stack the first 60 to 100 seconds:** scene, twist ("aanaa"), one shock number, a question stack, a credibility line ("I read for a week", "not an expert"), the promise of N things, then the launch line by about 1:20. E: 2026 first-minute words vs views +0.39; launch lines at 1:06 to 1:39 in the stronger videos, 2:08 to 2:42 in weaker ones. Grade B.
6. **Use the semi-peg:** an evergreen personal topic with a timely hook (season, PM remark, price peak, poll week). E: 2026 semi 247K vs evergreen 227K vs pure news 126K. Grade B.
7. **If you ride news, land inside the decision window and answer the viewer's own decision.** E: Leader (7 days before polling) 289K and 1.107% comments; DMK (17 days after) 272K; Reliance (same day, no "should I apply?") 73K provisional; Budget (6 days after, stake at 16:48) 126K. Grade B.
8. **Do one thing a desk researcher cannot:** a phone call, a ₹1 lakh test, a school experiment, a visit, an expert. E: Leader uses 4 numbers and still hits; Gold calls; Heart OT; Chess interviews; witness/access type median 278K. Grade B.
9. **Turn every big number into a household unit:** per ₹100, per child, per month in hand, rupees first then percent, years of work. E: consistent in all 9 batches. Grade A.
10. **Carry one everyday model for minutes:** tea shop, friend loan, laptop with 100 tabs, school class, chair with 5 legs. E: every batch-7 video and most 2026 hits. Grade A.
11. **Hold one long loop to 80 to 90% and pay it with a callback or a local hero.** E: Gold 1991 at 88%; Budget 2:18 to 16:48; Delimitation 81%; Chips 22-minute loop; DMK 2016 loop. Grade B.
12. **Give a progress bar:** numbered stages, culprits, lessons or an acronym (SCOPE, CAR). E: most 2026 videos. Grade B.
13. **Re-hook every 40 to 90 seconds** with a turn ("aanaa", "inga dhaan twist", "idhaiyum thaandi", "I was wrong") and say the viewer's objection aloud. E: Tiredness turns every 40 to 60 s; Zoho's 19 minutes with no new loop has below-median likes and comments. Grade B.
14. **Confess before you accuse.** Say "I missed it too", "I was in both gangs", "I thought the British brought it". E: present in the strongest provocative videos (Civic sense comment rate 2.35x; Dark skin; Gold reversal). Grade B.
15. **Self-help: answer early. Mystery and civic: answer late. Never neither.** E: Tiredness answer at 14% (rank 3); Rape 85%, Married 85%, Delimitation 81%; Money vs Wealth (no early answer, no loop) rank 41. Grade B.
16. **Keep density honest, not high:** 2 to 6 numbers a minute for money, under 1 for identity; each number with a comparison. E: 2026 numbers-per-minute vs views -0.23; Dark skin 0.2 a minute (#1); CTC 7.4 (0.82x). Grade B.
17. **Bridge the sponsor from the topic's own problem, keep it under about 90 seconds, and make it a step in the story;** never make it the mid-video answer to the video's question. E: Tiredness 24 s, paid at Fix 1; Rupee 226 s at 54% (0.52x). Grade B.
18. **Stay neutral on politics in the script:** no party names, steelman the official side, "proven facts vs allegations" for named people. E: Leader names no party (0 hits in a search) and gets the top comment rate; Petrol's facts-vs-allegations method. Grade B.
19. **End with permission plus one action plus a named share target; for comments, end on a binary question or a one-word keyword prompt.** E: Dark skin share target; Delimitation binary 2.8x cohort comments; Kfw keyword prompts 2.3x; a plain ask gives 0.051% (Don't Invest). Grade B.
20. **Keep the title's promise in the body, and post on a fixed slot (Tue or Fri 15:30 IST).** E: title-body gaps go with low likes vs cohort (87S, Petrol, Smart People Stay Poor); 24 of 41 in the 15:00 hour; the day itself is noise (Tue 199K vs Fri 191K). Grade B for the promise, A for the habit, C for any slot effect.

**Rules we add to beat him (from his weaknesses, E in Lens 22 and 30a):**
- Name every source on screen and in the description; recalculate every number; keep a fact log.
- Label sponsor chapters as sponsor; disclose partnerships; never place an affiliate link inside a ranking.
- Put the personal stake in the title every time (his recurring miss: the stake buried after minute 8).

---

## 14. Panel review (the 12 seats, one challenge each)
| Seat | Challenge or missed angle |
|---|---|
| YouTube growth | Without thumbnails we cannot say how much of the dark-skin win is the Tamil script vs the thumbnail; check thumbnails before copying the title rule. |
| Instagram / Shorts | The first 200K came from reels on business tactics; the decode ignores short-form because the repo has no data. Pull it. |
| TV producer | Act breaks are clean (sponsor after the hook, twist at 55 to 70%), but the long civic chapters (Delimitation 1:07 to 10:59) have no mid-act cliffhanger. |
| Journalist | Peg lag is known for only about 5 videos; build a dated peg log. Sourcing is often unnamed. |
| Ad creative | The single-minded proposition ("the world is a system") is clear, but the sign-off lines are brand tags, not hit drivers; do not over-invest in catchphrases. |
| Psychologist | Guilt topics (civic sense) earn likes and comments but not shares; identity topics with a blame spread (dark skin) travel. Spread the blame. |
| Storyteller | The best videos have a character (Megha, Rio, the coffee man, the frugal man); the weakest have none. Every video needs a person. |
| Teacher | The analogy bank is the real moat for clarity; but some videos (Credit cards 30:35) teach too much at once. |
| Data analyst | 9 of 10 hits are from 2026, and late-2026 views may include paid promotion. Several findings are n=1 to n=3. Treat grades honestly. |
| Cultural anthropologist | Tamil anchors in 2026 hits; zero cinema references in 4 of the batch-7 videos, which still did well; anchors help but are not required. |
| Business analyst | Sponsor fit shapes topics (bonds on debt, design school on brands); some topics may be sponsor-led. Our research skill must flag sponsor-led picks. |
| Lawyer / trust | Gold ratings plus a demat affiliate link, allocation advice inside a sponsor read and undisclosed hospital tie-ups are real risks to fix in our version. |

---

## 15. Scorecard (30 lenses) and Strategy Strength Index
| Lens | Score (0-4) | Evidence line | Grade |
|---|---|---|---|
| 1 Audience job | 3 | three jobs map to the hits | B |
| 2 Positioning | 3 | "world is a system", anti-guru, neutral | B |
| 3 Moat | 3 | access plus team plus trust | B |
| 4 Competition | 2 | weak on global concepts, admits crowding | C |
| 5 Sources | 3 | 10 pipes; TN calendar owned | B |
| 6 Pillars | 3 | society 316K, psychology 1.37x in 2026; companies 0.49x | B |
| 7 Timing | 3 | semi 247K vs news 126K | B |
| 8 Validation | 3 | past hits, keyword prompts, theme stacking | B |
| 9 Angle | 4 | flips in every hit; angle-type medians | B |
| 10 Series | 2 | Don't X run worked; AI follow-ups failed | B |
| 11 Titles | 3 | Tamil sentence, Don't X; jargon fails | B |
| 12 First 30 s | 3 | concrete openings; slow-to-name misses | B |
| 13 Hook | 4 | 12 hook types with evidence | B |
| 14 Architecture | 3 | loops, twist at 55-70%, payoff at 85-90% | B |
| 15 Explanation | 4 | analogy bank in all batches | A |
| 16 Density | 3 | -0.23 in 2026; numbers with comparisons | B |
| 17 Pacing | 3 | Tiredness turns every 40-60 s; Zoho sag | B |
| 18 Emotion | 3 | warm, shareable endings | B |
| 19 Persuasion | 3 | honest levers; a few overclaims | B |
| 20 Language | 3 | English share fell to 10-30% in 2026 | B |
| 21 Persona | 3 | stable humble anna; brand tags counted | A |
| 22 Research | 3 | wide ladder; unnamed sources; slips | B |
| 23 CTAs | 3 | keyword prompts, binary endings, share targets | B |
| 24 Algorithm | 2 | proxies only; like-rate break | C |
| 25 Cadence | 3 | Tue/Fri 15:30; twice a week | A (habit) |
| 26 Portfolio | 3 | podcast 41% of views; self-help retired | B |
| 27 Experiments | 2 | title test; format pilots | C |
| 28 Growth | 3 | clean era story | A |
| 29 Monetisation | 4 | 30 of 103 sponsored; bridged reads | A |
| 30 Risk and replication | 2 | advice look, slips; 66% replicable | B |

**Strategy Strength Index (framework 7.2):**
| Layer | Lenses | Sum / max | Weight | Score |
|---|---|---|---|---|
| A Market | 1-4 | 11 / 16 | 15 | 10.3 |
| B Topic engine | 5-10 | 18 / 24 | 25 | 18.8 |
| C Packaging | 11-12 | 6 / 8 | 15 | 11.3 |
| D Script craft | 13-22 | 32 / 40 | 25 | 20.0 |
| E Distribution | 23-28 | 16 / 24 | 12 | 8.0 |
| F Business and risk | 29-30 | 6 / 8 | 8 | 6.0 |
| **Total** | | | | **74 / 100** |

Use the index only to compare channels or track Epaphra over time, not as proof of quality.

---

## 16. Five-round change log for this decode
| Round | Role | What changed |
|---|---|---|
| R1 | Builder | Filled all 30 lenses from the 9 batches and the data file; added new counts (words per beat, first-minute words, numbers per minute, first-number time, you-to-we ratio) with `beats.py` and `all41.py`. |
| R2 | Skeptic | Replaced 5 different card tier rules with one quartile rule (10 hits, 10 misses); flagged rounded comment counts (3,200; 1,600); listed the error log; kept [?] numbers out of the rules. |
| R3 | Rival strategist | Re-checked every hit-vs-miss gap inside 2026. Two findings flipped or weakened: (a) "hits use more 'we'" was an era effect; inside 2026 the sign reverses (+0.40, hits talk more to "you"); downgraded to C. (b) "longer videos win" disappears inside 2026 (-0.13); rewritten as "topic decides". Numbers density moved from "helps" to "does not help" (-0.23). |
| R4 | Replicator | Added the long-form and short-form beat templates with seconds and word budgets, the hook templates, the sponsor integration steps, the go/no-go test and the 3 annotated scripts with line numbers. |
| R5 | Teacher | Put "in one line" summaries at the top, short sentences, a "so what do we do" line in key lenses; removed dashes; kept quotes to one verbatim line plus pointers. |

---

## 17. Gaps and what data would close them
| Gap | Affects | How to close it |
|---|---|---|
| No thumbnails | titles, first-30-s, the dark-skin Tamil-script finding | save thumbnails at each snapshot |
| No CTR, retention or traffic sources | every "why it held" claim; the like-rate break | creator Studio data only; otherwise keep proxies |
| No comment text | why Leader, Sterlite and DMK drew debate | pull top comments per video |
| No Shorts or Instagram data | the early growth engine, cross-format flywheel | pull Epaphra Shorts and reels |
| Podcasts and self-help not transcribed | portfolio lens, voice comparison | transcribe the top and bottom 3 podcasts |
| Most peg dates are missing or external | peg lag | build a dated peg log with sources |
| Snapshot is one capture; 8 videos under 31 days old | Gold, UPI, Delimitation, Reliance tiers | re-pull at 30 and 90 days |
| Possible paid promotion from 25 Aug 2026 | late-2026 view counts | compare comments per view and growth after promotion ends |
| Topic, peg, angle and hook labels are mine | all type medians | a second labeller; publish the label table |
| Quote policy | exact Tanglish wording is not in this file | read the lines from the transcript files using the L# and [m:ss] pointers |
| Unclear lines hide parts of several videos (Talent Stack 32%, Zoho 50 lines, Heart 58 lines, Social media 26%) | those beat maps | re-transcribe the unclear stretches |
| Facts inside the videos not independently verified | anything we reuse | fact-check before any of our scripts cite them |

---

## Appendix A. All 41 case studies (master table)
Views and counts are E. Tier uses the single rule in 0.4. Topic and peg labels are from `channel_data_and_timing.md` 5.3 (I). Hook type is my label (I). IST = upload weekday and time.

| # | id | Title (short) | Date | IST | Length | Views | x med | Tier | Like % | Cmt % | Topic | Peg | Hook type | Sponsor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | YGVdJ1ILQ30 | Dark skin (Tamil title) | 2026-08-28 | Fri 15:30 | 19:08 | 486,051 | 2.73 | hit | 1.72 | 0.111 | Society | E | household sentence plus memory | none |
| 2 | LC7v1onTPtI | Don't Invest in Your 20s | 2026-09-01 | Tue 15:30 | 19:06 | 394,856 | 2.21 | hit | 1.45 | 0.051 | Money | E | confession with misdirection | affiliate, own programme |
| 3 | Q9Jw_QdRd5I | Tiredness Is a Lie | 2026-05-01 | Fri 15:41 | 8:22 | 391,297 | 2.19 | hit | 3.53 | 0.061 | Psychology | E | scale plus daily contradiction | Zoho Workplace |
| 4 | d0VGwJeFVwA | Why Do Men Rape? | 2026-03-20 | Fri 15:31 | 14:44 | 373,532 | 2.09 | hit | 5.38 | 0.231 | Psychology | S | composite character whodunit | none |
| 5 | r-9U-U9Wu34 | Don't get married | 2026-08-25 | Tue 16:14 | 17:56 | 367,188 | 2.06 | hit | 1.71 | 0.083 | Society | S | riddle about someone I know | Odoo |
| 6 | h_R3FafQrU8 | 8 AI Tools | 2025-04-06 | Sun 15:30 | 13:30 | 357,348 | 2.00 | hit | 4.01 | 0.090 | Tech | E | concept frame plus confession | Drishti CPS IIT Indore |
| 7 | PRMgf_IE6VU | Should You Buy Gold in 2026? | 2026-10-06 | Tue 17:24 | 17:13 | 340,022 | 1.91 | hit | 0.59 | 0.035 | Money | S | news clip, contradiction, field calls | affiliate only |
| 8 | 4Ix09pTY6BY | Chess Superpower (ft. Gukesh) | 2026-05-15 | Fri 15:30 | 15:58 | 315,785 | 1.77 | hit | 2.51 | 0.067 | Society | S | universal effect plus pride stat | none |
| 9 | kfw_aRvB0JE | Government Keeps You Poor | 2026-09-08 | Tue 20:53 | 18:06 | 306,153 | 1.72 | hit | 1.24 | 0.224 | Economy | E | scene plus shock conversion | Stable Money |
| 10 | iYBzPI0sHx4 | How to Choose a Leader | 2026-04-16 | Thu 15:31 | 10:47 | 289,174 | 1.62 | hit | 4.59 | 1.107 | TN politics | N | news line plus experiment | none |
| 11 | 10KXePpMslU | ₹300 Per UPI Transaction | 2026-09-23 | Wed 16:36 | 17:26 | 276,883 | 1.55 | avg | 0.68 | 0.050 | Economy | N | trailer montage | none |
| 12 | VzFl-mFN9fs | Did DMK make us poor? | 2026-07-03 | Fri 19:25 | 19:58 | 271,766 | 1.52 | avg | 4.58 | 0.589 | TN politics | N | personal-stakes question | Wint Wealth |
| 13 | 4-MRx14-sgw | The Truth About Zoho | 2025-08-16 | Sat 15:00 | 33:06 | 268,057 | 1.50 | avg | 2.35 | 0.071 | Companies | E | confession plus return quest | Zoho (full collab) |
| 14 | Kv_0a7_6HWA | Heart Attacks | 2026-09-15 | Tue 15:30 | 29:22 | 263,819 | 1.48 | avg | 1.33 | 0.077 | Health | E | list twist plus tears | hospital partner (undisclosed) |
| 15 | sWBezjmUttc | Grow Money Without Stocks | 2025-09-26 | Fri 18:18 | 18:49 | 230,037 | 1.29 | avg | 2.96 | 0.085 | Money | E | question plus "nobody talks about" | Wint Wealth (collab) |
| 16 | 206djWHGLlQ | How Credit Cards Really Work | 2026-03-13 | Fri 15:31 | 30:35 | 226,599 | 1.27 | avg | 3.21 | 0.099 | Money | E | skit mystery | none |
| 17 | ahGWxR7SPY4 | Doing Business in TN | 2026-05-20 | Wed 15:30 | 21:50 | 213,831 | 1.20 | avg | 3.19 | 0.210 | Companies | E | news clip, agree, twist | DOT School of Design |
| 18 | 81FB1ni4CQ4 | You Have No Real Friends? | 2026-01-23 | Fri 15:30 | 13:38 | 205,481 | 1.15 | avg | 4.84 | 0.319 | Psychology | E | two-tribe sort plus confession | none |
| 19 | ftsA0zl81fg | North vs South | 2026-09-29 | Tue 15:29 | 19:18 | 199,260 | 1.12 | avg | 1.28 | 0.218 | TN politics | N | rivals did something bad | none |
| 20 | 87S_9yiorIo | 87% of Money Is Fake? | 2026-09-11 | Fri 18:02 | 13:24 | 191,151 | 1.07 | avg | 1.31 | 0.074 | Money | E | comic local character | none |
| 21 | 6BVF-erFlEQ | The Job That Beats IT Salary | 2026-08-18 | Tue 15:36 | 21:35 | 178,318 | 1.00 | avg | 3.26 | 0.139 | Economy | S | timestamped real person | none |
| 22 | YO9ROEnhsXI | Parasocial | 2026-09-16 | Wed 21:13 | 12:31 | 151,829 | 0.85 | avg | 2.20 | 0.241 | Psychology | S | twist story (fake brothers) | none |
| 23 | HhgDHkGucGA | Civic Sense | 2026-05-29 | Fri 15:38 | 17:23 | 149,190 | 0.84 | avg | 5.36 | 0.365 | Society | E | meme news plus contrast | ACKO |
| 24 | rQ-E9ero8ZU | Social Media and You | 2025-10-04 | Sat 17:37 | 13:36 | 146,561 | 0.82 | avg | 3.42 | 0.134 | Psychology | E | cafe scene plus metaphor | Jaro Education |
| 25 | g59y0PV86_0 | CTC vs In-Hand | 2026-03-03 | Tue 15:30 | 10:42 | 146,032 | 0.82 | avg | 2.72 | 0.058 | Money | E | riddle about someone I know | Axis Max Life |
| 26 | Urhz5VfgaaA | Chips race (ft. A2D) | 2026-07-24 | Fri 17:00 | 24:51 | 136,438 | 0.77 | avg | 5.43 | 0.191 | Tech | S | news peg plus riddle | Zoho Workplace |
| 27 | wTZvupTXhuQ | TN Budget | 2026-08-11 | Tue 18:00 | 21:13 | 126,398 | 0.71 | avg | 4.38 | 0.469 | TN politics | N | news plus confession plus skit | none |
| 28 | rJg3Q6UJylg | Not Poor, Trapped | 2025-06-27 | Fri 16:00 | 9:52 | 120,613 | 0.68 | avg | 4.80 | 0.119 | Money | E | shock stat plus "you" scenario | none |
| 29 | sbAoV9hqJ3U | Biggest Petrol Scam | 2026-07-06 | Mon 15:50 | 24:08 | 101,824 | 0.57 | avg | 4.11 | 0.282 | Economy | N | viral clip plus hidden cost | none |
| 30 | dKWVHO8x-Bg | Aravind Swamy lessons | 2024-10-29 | Tue 15:00 | 11:11 | 98,292 | 0.55 | avg | 4.58 | 0.100 | Money | N | celebrity peg, "he hid half" | none |
| 31 | gGWxkaQJP3Q | No Water in Chennai | 2026-08-14 | Fri 15:30 | 16:38 | 97,889 | 0.55 | avg (low) | 3.29 | 0.451 | Society | S | personal moment plus whodunit | UPES |
| 32 | 6c0vhEi70pQ | IT in 5 mins | 2024-07-12 | Fri 15:30 | 7:04 | 94,254 | 0.53 | miss | 6.45 | 0.257 | Tech | E | life-stage scene | none |
| 33 | Vm5bmuawqRM | Everything Expensive | 2026-06-19 | Fri 15:30 | 21:09 | 91,848 | 0.52 | miss | 3.62 | 0.186 | Economy | N | then-vs-now number plus clip | INDmoney |
| 34 | 1PtRiRbdQ2s | Talent Stack | 2025-01-08 | Wed 16:41 | 9:10 | 89,415 | 0.50 | miss | 5.49 | 0.171 | Tech | E | household line plus confession | Newton School |
| 35 | -6pfUvkCP8Y | Sterlite Reopen? | 2026-06-26 | Fri 15:30 | 18:46 | 86,427 | 0.48 | miss | 4.34 | 0.616 | TN politics | N | news clip plus contrarian | Odoo |
| 36 | V6Sf196hAOU | 5 AI Proof Skills | 2025-06-13 | Fri 15:30 | 17:36 | 84,650 | 0.47 | miss | 5.73 | 0.135 | Tech | S | common fear contradicted | Simplilearn |
| 37 | trw_V6MEDuA | Reliance / Ambanis (2 days old) | 2026-10-21 | Wed 18:09 | 12:19 | 73,333 | 0.41 | miss (prov.) | 1.34 | 0.067 | Companies | N | store-queue scene | none |
| 38 | enjynopqx3w | Smart People Stay Poor | 2025-10-09 | Thu 18:46 | 10:25 | 49,674 | 0.28 | miss | 4.24 | 0.155 | Psychology | E | provocation plus concept | Groww |
| 39 | oaFX4bIWuQk | Buying Things You Don't Need | 2024-11-07 | Thu 15:30 | 9:41 | 32,718 | 0.18 | miss | 6.57 | 0.321 | Psychology | E | reel plus contradiction | none |
| 40 | mN8ZJef6fhA | $1.4B Selling Water | 2024-05-29 | Wed 16:00 | 10:36 | 17,648 | 0.10 | miss | 6.32 | 0.759 | Companies | E | TV analogy plus mystery product | none |
| 41 | VI5kWyxfpTc | Money and Wealth | 2023-02-28 | Tue 14:43 | 4:18 | 9,317 | 0.05 | miss | 4.60 | 0.225 | Money | E | abstract question | none |

Peg key: N = news-pegged, S = semi (evergreen topic with a timely hook), E = evergreen.

## Appendix B. Vocabulary markers (connector and phrase bank)
Markers only (1 to 4 words), counted across the 41 transcripts where noted. Read full lines in the transcripts.
| Marker | Job | Where to see it |
|---|---|---|
| "aanaa" / "but" | the turn | Tiredness (23 times in 8 minutes) |
| "inga dhaan" / "twist" | announce a twist | Credit cards [10:55]; Budget [16:48]; twist in 5 files |
| "idhaiyum thaandi" | "beyond this", escalate | AI Tools (4 uses); Rupee [15:11] |
| "simple-aa sollanum" | simplifier | 13 files |
| "padikka padikka" | research confession | Budget [0:06]; 87S [0:48]; LC7 [2:36] |
| "naanume" | self-inclusion | Budget [0:05], [15:44] |
| "padi" | "as per" a report | 14 files |
| "-aam" suffix | hearsay, reported claim | Sterlite [2:22], [8:35], [9:08] |
| "solraanga / solvaanga" | "they say" | 36 files, 147 times |
| "bayangaram" | intensifier | 29 files, 131 times |
| "vechukonga" | "suppose", hypothetical | Budget, Gig, Married |
| "later-aa solren" | deferral, open loop | DMK [2:37]; UPI [1:55] |
| "now back to the video" | sponsor exit | 5 files |
| "right into the system" | launch line | 9 files, from May 2026 |
| "useful-aa irundhaa mattum" | scarcity before subscribe | 14 files |
| "day one" sign-off | brand close | 18 files |
| "correct-aa?" | check-in nod | UPI (8 times) |
| "Sari..." | chapter transition | Water, Gig |

## Appendix C. Method notes
- `beats.py`: assigns each transcript line's words to the line's start time; drops `[unclear]` lines; counts digit-numbers by regex (spoken number words are not counted, so true number counts are higher).
- `all41.py`: per video clean words, words per minute (over full duration, so it understates true speaking speed where clips or unclear lines sit), first-minute words, first digit-number time, numbers per minute, "you" vs "we" word counts, signature phrase file counts by regex.
- Spearman correlations inside 2026 are over 28 videos; treat them as direction (B or C), not law.
- All outputs are in `scratchpad/tools/master/` (`all41_out.tsv`).

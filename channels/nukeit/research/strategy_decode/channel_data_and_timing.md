# NukeIt: channel data and timing decode (strategy from the numbers)

Written 24 Oct 2026. Analysis only: every number below is computed from the repo data files, and every claim is marked **EVIDENCE** (a number from the data) or **INFERENCE** (my reading of the numbers). Nothing here is fresh scraping.

## 0. Read this first

**Sources used**

| File | What it gave |
|---|---|
| `channels/nukeit/data/video_meta.json` | 13 long-form videos: upload date (no time of day), length, views, likes, comments, tags, description |
| `channels/nukeit/data/shorts.json` | 154 YouTube Shorts: title and views only (no dates) |
| `channels/nukeit/data/reel_stats.json` | 68 Instagram reels: length, word count, words per second, skit/share/comment/follow flags |
| `channels/nukeit/data/reel_labels.tsv` | 68 reels: hand-coded pillar, format, peg, repost cluster, best version, teaser flag |
| `channels/nukeit/data/reel_post_times_ist.tsv` | 68 reels: posting date, weekday and IST time (decoded from shortcodes) |
| `channels/nukeit/data/instagram_reels_grid_2026-10-20.tsv` | Which 54 reels show on the public Reels tab, and the 3 pinned ones |
| `docs/STATS.md`, `channels/nukeit/playbook/longform_channel_decode_notes.md`, `channels/nukeit/research/reels_channel_decode_and_trends.md` | Earlier findings, checked and in places corrected below |
| `channels/nukeit/transcripts/longform_tanglish/*` and `reels_68_tanglish.txt` | Short Tanglish quotes for hook evidence only |

**Definitions used in every table**

- **Unique script / best version:** a repost group counts once, using its most-viewed version (11 groups, 47 unique scripts, the `best_version` column). The playbook's other count (8 groups, 53 scripts) is not used here.
- **Hit / miss (reels):** hit = best version with 100K+ views (9 scripts); middle = 20K to 99K (15); miss = under 20K (23).
- **Hit / miss (long-form):** hit = 100K+ (3 videos); middle = 20K to 99K (2); miss = under 20K (8).
- **Snapshot dates:** reels 20 Oct 2026. Long-form views are an October 2026 snapshot; I use 20 Oct 2026 to compute "age in days".

**Big caveats (read before quoting)**

1. Small samples. 47 unique reel scripts and 13 long-form videos. One or two outliers (Karex 1.7M, Underwear 1.1M, IPL 324K) move totals a lot, so medians are used throughout.
2. Shorts have **no dates**. I infer their order (see section 3.3). Treat every Shorts-by-time finding as INFERENCE.
3. Long-form has **dates but no upload time**, so no hour analysis is possible for YouTube.
4. Some reel view counts conflict with a live scrape (finding B.31 in the reels decode: DeVzpMBjIRS 110K in the PDF vs 25.3K play count; DeEbQVWDbiI 119K vs 51.6K; DZxALKivVOH 198K vs 115K). I use the `reel_labels.tsv` numbers, as all earlier docs do.
5. The 68 reels are not the whole Instagram account: the profile showed 156 posts on 20 Oct 2026, and the earliest reel in the data is 11 May 2026.

---

## 1. The 15 findings that matter (plain language)

1. **The channel is a two-speed machine.** YouTube Shorts: 154 videos, 26.4M views, median 60,000. Instagram reels: 68 videos, 4.87M views, median 12,350. Long-form: 13 videos, 775,938 views, median 14,033. (EVIDENCE)
2. **The same script does about 2.8x better on YouTube Shorts than on Instagram.** In 41 matched script pairs the median IG/YT ratio is 0.36; only 9 of 41 did better on IG (Underwear 6.8x, Bank 3.5x, Height 2.7x, Karex 1.8x). (EVIDENCE, my manual title matching)
3. **Long-form hits are rare and all are "system maps".** 3 of 13 videos made 627,670 of 775,938 views (81%): IPL 324,218, Pepsi family 197,539, Who Runs India 105,913. Single-trick and policy topics sit at 4K to 21K. (EVIDENCE)
4. **A big Short does not make a big long-form.** Jana Nayagan: Short 305,000, long-form 8,354. NEET: Short 71,000, long-form 6,088. Shrinkflation: earlier Short 1.1M, long-form 10,438. Meanwhile Who Runs India hit 105,913 with promo Shorts of only 5,100 to 6,400. (EVIDENCE) The Short seems to use up the curiosity on single-trick topics. (INFERENCE)
5. **The 16:00 to 18:00 IST "best slot" claim does not survive dedupe.** All 68 reels: 16:00-18:00 median 16,100 vs morning 9,543. But 7 of the 11 morning posts are October re-cuts. Best versions only: morning 19,750 (4), 12:00-16:00 59,800 (7), 16:00-18:00 19,900 (31), after 18:00 23,200 (5). 16:00-18:00 is simply the default slot (31 of 47 scripts, 66%), not a proven winner. (EVIDENCE; earlier claim A.20 corrected)
6. **Weekends look stronger but the sample is thin.** Best versions posted Sat/Sun: median 51,650 (12 scripts) vs weekdays 21,100 (35). 7 of the top 15 reels went out on a weekend. (EVIDENCE) Topic is confounded, so treat it as a test to run, not a rule. (INFERENCE)
7. **Hook type is the strongest single signal in the reels.** "Guess-flip" hooks (the obvious guess is killed: "Petrol? Illa. Alcohol? Illa. Condom? Yes.") median 78,600 across 8 scripts and hold 3.14M of the 4.87M views. News or quote openings median 15,900 (6 scripts, none above 25K); story or date openings 13,500 (5, none above 36K). (EVIDENCE, my hand coding)
8. **Same script, different hook: 5x to 92x spread.** TOTO 119,000 vs 1,298; Bank 167,000 vs 3,269; JioPC 63,900 vs 3,554. (EVIDENCE)
9. **Skits beat solo inside the same pillar.** P1: skit median 1,100,000 (3) vs narrator 11,800 (5). P5: skit 38,200 (3) vs story 10,419 (4). Overall best versions: skit 51,050 (12) vs non-skit 18,400 (35). (EVIDENCE)
10. **Pillars: object-economics and your-money win; policy and foreign brand stories lose, on every platform.** Reels unique medians: P2 38,150, P3 38,200, P1 33,000, P4 policy 12,900, P5 brand 10,700. Shorts: everyday-object economics median 162,000, policy 20,000. Long-form: NEET 6,088, RTE 4,024. (EVIDENCE)
11. **Timing: pre-event beats post-event; late raw news flops; mood pegs can be late.** Who Runs India went live 1 day before TN polling (105,913). Thalapathy clip 1 day before release (112,000). E85 reel 33 days after launch (8,820). But Karex went 36 to 37 days after its price news and did 1.7M because it was framed as timeless. (EVIDENCE)
12. **Cadence is bursty, and bursts of re-cuts kill the median.** May to June: a reel almost every day (median gap 1 day). Then a 54-day silence (2 Aug to 25 Sep). Then October: 24 reels, 16 of them re-cuts, median 3,999. (EVIDENCE)
13. **Off-grid reels behave like Trial Reels.** 14 of 68 reels are not on the public grid; 13 of those 14 are losing versions, median 2,338. In 5 of 6 October repost groups the last-posted version won and is the one on the grid. (EVIDENCE) That they are Trial Reels is INFERENCE.
14. **Low like % means wide reach.** Long-form: Spearman correlation between like % and views is -0.66. The hits have 1.25% (IPL), 1.40% (GTA), 2.46% (Pepsi) likes per view; the misses 4.2% to 5.7%. Reels hits median like rate 2.81% vs misses 3.47%. (EVIDENCE) A high like rate here means "only fans watched". (INFERENCE)
15. **The founder's original Shorts lane was abandoned even though it won.** Ad breakdowns (4 Shorts, median 749,000, including the two biggest Shorts ever, 2.6M and 1.4M) and marketing-psychology tricks (35 Shorts, median 91,000) are almost absent in 2026 (1 of the latest 64 Shorts). The 2026 mix added policy (13 Shorts, median 20,000). (EVIDENCE for the counts, INFERENCE for the order)

---

## 2. Scoreboard by platform

| Platform | Items | Total views | Median | Mean | Audience size | Median as % of audience |
|---|---|---|---|---|---|---|
| YouTube long-form | 13 | 775,938 | 14,033 | 59,687 | 87.6K subscribers | 16% |
| YouTube Shorts | 154 | 26,442,100 | 60,000 | 171,701 | 87.6K subscribers | 68% |
| Instagram reels (68 analysed) | 68 | 4,871,253 | 12,350 | 71,636 | 20.6K followers | 60% |
| Instagram reels, unique scripts | 47 | 4,650,036 | 21,100 | 98,936 | 20.6K followers | 102% |
| YouTube live | 1 | 4,700 | 4,700 | | | |

EVIDENCE. INFERENCE: Shorts are the reach engine; long-form is where the channel struggles to convert reach into watch time, and Instagram is the smallest of the three.

---

## 3. Posting cadence

### 3.1 Instagram reels by month

| Month (2026) | Reels | Unique scripts | Re-cuts | Active days | Total views | Median (all) | Median (unique) |
|---|---|---|---|---|---|---|---|
| May | 12 | 11 | 1 | 12 | 3,110,400 | 29,950 | 35,100 |
| June | 20 | 19 | 1 | 20 | 796,538 | 17,700 | 18,900 |
| July | 8 | 7 | 1 | 8 | 338,674 | 18,050 | 23,200 |
| August | 2 | 1 | 1 | 2 | 23,600 | 11,800 | 13,500 |
| September | 2 | 1 | 1 | 2 | 23,210 | 11,605 | 18,400 |
| October (to 17th) | 24 | 8 | 16 | 13 | 578,831 | 3,999 | 15,300 |

- Gaps between consecutive reels: median 1 day. Longest gaps: 54 days (2 Aug to 25 Sep), 9 days (8 to 17 Jul), then several 5-day gaps in late June, July and September. (EVIDENCE)
- October: 7 days had 2 or 3 reels (2, 4, 5, 7, 10, 11, 12 Oct). Before October no day had more than one. (EVIDENCE)
- INFERENCE: May was a breakout month (Karex, Underwear, Big Mac all in 10 days). June doubled the volume and the unique median nearly halved (35,100 to 18,900), because May and June carried most of the weak scripts (6 of the 9 P5 brand stories went out in May or June, and June added 2 countdown reels under 8K). More posts did not mean more views per post.

### 3.2 Long-form timeline

| Upload | Day | Length | Views | Like % | Comment % | Age (days) | Views/day | Gap since previous |
|---|---|---|---|---|---|---|---|---|
| 2025-01-25 | Sat | 5:28 | 197,539 | 2.46 | 0.274 | 633 | 312 | |
| 2025-06-27 | Fri | 4:28 | 10,438 | 4.80 | 0.901 | 480 | 22 | 153 |
| 2025-07-04 | Fri | 5:41 | 14,826 | 3.51 | 0.634 | 473 | 31 | 7 |
| 2025-07-12 | Sat | 6:21 | 20,980 | 4.85 | 0.448 | 465 | 45 | 8 |
| 2025-07-26 | Sat | 20:53 | 9,170 | 3.38 | 0.556 | 451 | 20 | 14 |
| 2026-04-22 | Wed | 6:52 | 105,913 | 3.97 | 0.276 | 181 | 585 | **270** |
| 2026-05-08 | Fri | 5:57 | 324,218 | 1.25 | 0.148 | 165 | 1,965 | 16 |
| 2026-05-14 | Thu | 7:10 | 14,033 | 4.77 | 0.435 | 159 | 88 | 6 |
| 2026-07-21 | Tue | 7:02 | 8,354 | 5.72 | 0.982 | 91 | 92 | 68 |
| 2026-07-23 | Thu | 4:46 | 6,088 | 4.19 | 0.871 | 89 | 68 | 2 |
| 2026-08-01 | Sat | 5:51 | 4,024 | 5.12 | 0.447 | 80 | 50 | 9 |
| 2026-09-25 | Fri | 8:22 | 47,512 | 1.40 | 0.149 | 25 | 1,900 | 55 |
| 2026-10-10 | Sat | 8:08 | 12,843 | 2.51 | 0.179 | 10 | 1,284 | 15 |

EVIDENCE:
- 13 videos in 624 days. Median gap 14.5 days, but the real pattern is batches: Jun to Jul 2025 (4 videos in 29 days), Apr to May 2026 (3 in 22 days), Jul to Aug 2026 (3 in 11 days), Sep to Oct 2026 (2 in 15 days). The longest silence was 270 days (26 Jul 2025 to 22 Apr 2026).
- Weekday: Saturday 5, Friday 4, Thursday 2, Wednesday 1, Tuesday 1. No Sunday or Monday uploads. Medians: Sat 12,843, Fri 31,169; the other days have 1 to 2 videos each, too few to compare.
- On a views-per-day basis the GTA video (1,900 a day in its first 25 days) is close to IPL (1,965 a day). The Bank video (1,284 a day) is only 10 days old.

INFERENCE: the April to May 2026 batch is the only batch with hits (2 of 3). The July to August batch was 3 policy or film-economics videos in 11 days and all missed. What decides a long-form is the topic type, not the cadence.

### 3.3 Shorts: inferred order and eras

`shorts.json` has no dates, but the list order lines up with dated events in reverse: index 1 is Bubble Wrap (reel posted 17 Oct 2026), index 3 JioPC (13 Oct), index 13 GTA 6 (long-form 25 Sep), indexes 19 to 20 Jana Nayagan (21 Jul), 51 to 52 IPL (8 May), 64 Councillor vs MLA (22 Apr), 105 and 107 Kinder Joy (Jul 2025), 138 the Pepsi family Short (Jan 2025). So index 1 = newest. (INFERENCE, high confidence)

| Index range | Rough period (inferred) | Shorts | Median | Total | 500K+ | 100K+ |
|---|---|---|---|---|---|---|
| 1-49 | May to Oct 2026 (overlaps the 68 reels) | 49 | 48,000 | 7,159,100 | 5 | 14 |
| 50-64 | Apr to early May 2026 | 15 | 33,000 | 1,774,000 | 2 | 4 |
| 65-93 | Aug 2025 to Apr 2026 (the long-form gap) | 29 | 42,000 | 3,385,000 | 1 | 7 |
| 94-137 | Jan to Jul 2025 | 44 | 79,500 | 10,281,000 | 6 | 15 |
| 138-154 | about Jan 2025 and before | 17 | 150,000 | 3,843,000 | 2 | 10 |

INFERENCE: older Shorts have had longer to collect views, so part of the decline is age. But the content mix also changed (section 6.2), and during the 270-day long-form silence the channel kept posting Shorts (29 Shorts, median 42,000).

---

## 4. Weekday and IST time (reels)

### 4.1 Time slot

| Slot (IST) | All reels | Median (all) | Of which re-cuts | Unique scripts | Median (unique) | Hits (100K+) |
|---|---|---|---|---|---|---|
| Before 12:00 | 11 | 9,543 | 7 | 4 | 19,750 | 1 (Burnout, Sun 09:29, 118,000) |
| 12:00-16:00 | 10 | 9,229 | 3 | 7 | 59,800 | 2 (Dream car Sat 13:25, 122,000; Thalapathy Wed 15:53, 112,000) |
| 16:00-18:00 | 36 | 16,100 | 5 | 31 | 19,900 | 5 (incl. Karex 17:30 and Underwear 16:00) |
| After 18:00 | 11 | 11,300 | 6 | 5 | 23,200 | 1 (Bank rapid-fire, Sat 19:31, 167,000) |

- By hour: 16:00-16:59 holds 26 of 68 reels (38%), 17:00-17:59 another 10. (EVIDENCE)
- EVIDENCE: the "16:00-18:00 wins" result (16,100 vs morning 9,543) comes from re-cuts: in October the team posted early variants at 09:05 to 14:18 and the final version at about 16:00 (TOTO 16:01, AI age 16:32, UPI 16:32, JioPC 17:00).
- INFERENCE: there is no proven best hour yet. 16:00-18:00 is a safe default (it has both mega-hits), and 12:00-16:00 deserves a real test, because 7 unique scripts there have a median of 59,800.

### 4.2 Weekday

| Day | All reels | Median (all) | Unique scripts | Median (unique) | Top-15 reels posted that day |
|---|---|---|---|---|---|
| Mon | 10 | 7,207 | 5 | 12,900 | 0 |
| Tue | 10 | 29,150 | 10 | 29,150 | 2 (IT notice, JioPC) |
| Wed | 9 | 6,372 | 6 | 15,110 | 2 (Thalapathy, Dual-sector) |
| Thu | 8 | 11,000 | 6 | 19,700 | 2 (Karex, Big Mac) |
| Fri | 10 | 17,050 | 8 | 19,750 | 2 (Paintings, Height) |
| Sat | 12 | 14,100 | 8 | 16,800 | 3 (Underwear, Bank, Dream car) |
| Sun | 9 | 10,700 | 4 | 101,200 | 4 (TOTO, Burnout, Bank B, Plastic notes) |
| Weekend | 21 | 13,500 | 12 | 51,650 | 7 |
| Weekday | 47 | 11,800 | 35 | 21,100 | 8 |

EVIDENCE as tabled. INFERENCE: Monday is the weakest day in both counts (no top-15 reel). Sunday's high unique median rests on only 4 scripts. Suggested test: put the strongest script of the week on Saturday or Sunday at 13:00 to 17:00, and never waste a strong script on Monday.

### 4.3 Long-form teaser timing on launch day

For every 2026 long-form after reels started, the first teaser reel went out the same day: Gold 14 May 18:04; Jana Nayagan 21 Jul 19:33; NEET 23 Jul 08:18; RTE 1 Aug 17:40; GTA 25 Sep 19:02; Bank 10 Oct 18:11. (EVIDENCE) INFERENCE: the long-form is probably published in the afternoon and the reel follows in the evening; the YouTube upload hour is not in the data.

---

## 5. News peg timing: days from event to post

Negative = posted before the event. "Event date source" says where the date comes from.

| Item | Platform | Event | Event date (source) | Posted | Days | Views | Result |
|---|---|---|---|---|---|---|---|
| Who Really Runs India | LF | TN Assembly polling | 23 Apr 2026 (stated in an Epaphraa video, `channels/epaphraa/research/strategy_decode/cards/batch_09.md`) | 22 Apr | -1 | 105,913 | Hit |
| Thalapathy Hindi-market clip | Reel | Jana Nayagan release | 23 Jul 2026 (web-verified in reels decode A.5) | 22 Jul | -1 | 112,000 | Hit |
| Jana Nayagan 1,000 crore | LF | Same release | 23 Jul 2026 | 21 Jul | -2 | 8,354 | Miss |
| Jana Nayagan teaser | Reel | Same release | 23 Jul 2026 | 21 Jul | -2 | 23,200 | Middle |
| GTA 6 strategy | LF | GTA 6 launch | 19 Nov 2026 (reels decode A.20) | 25 Sep | -55 | 47,512 | Middle (fast: 1,900/day) |
| GTA 6 teaser | Reel | Same | 19 Nov 2026 | 25 Sep | -55 | 18,400 | Miss |
| IPL is NOT cricket | LF | IPL 2026 season live; RCB sale "March 2026" [4:32] | Season's last league game 21 May (archive chat 02) | 8 May | about 13 days before league end; 5 to 9 weeks after the RCB sale | 324,218 | Hit |
| India's Secret Gold Move | LF | Modi appeal | 10 May 2026 (video [0:02]) | 14 May | +4 | 14,033 | Miss |
| Modi gold appeal teaser | Reel | Same | 10 May 2026 | 14 May | +4 | 11,300 | Miss |
| RBI gold / Modi teaser | Reel | Same | 10 May 2026 | 15 May | +5 | 21,100 | Middle |
| Head-camera AI job | Reel | AFP story | 11 Jun 2026 (A.8) | 20 Jun | +9 | 18,900 | Miss |
| E85 petrol | Reel | First E85 pump | 5 Jun 2026 (A.19) | 8 Jul | +33 | 8,820 | Miss |
| Karex condom moat | Reel | Condom price-hike warning | 21-22 Apr 2026 (A.18) | 28 May | +36 to +37 | 1,700,000 | Mega-hit (framed timeless) |
| TOTO toilet AI winner | Reel | Morningstar story | 2 May 2026 (A.20 source) | 4 Oct | about +155 | 119,000 | Hit (curiosity, not news) |
| AI age reversal | Reel | Source news | Jan 2025 (A.20) | 6 Oct | about +20 months | 19,900 | Miss |
| NEET protest | LF + reels | Jantar Mantar protests | Date not in the data files | 23 Jul | unknown | 6,088 / 9,543 | Miss |
| RTE study | LF + reels | TN RTE application record | Date not in the data files | 1 Aug | unknown | 4,024 / 13,500 | Miss |

EVIDENCE as tabled. What the pattern says (INFERENCE):

1. **Before the event, with a mass Tamil emotion, wins.** Election (-1 day) and Thalapathy release (-1 day) are both hits. People search and share before the big day.
2. **But the format must not answer the question too early.** The Jana Nayagan long-form (-2 days) missed while its own Short got 305,000: the Short gave the answer, and a 7-minute box-office calculation is not needed after that.
3. **After a news quote, 4 days is already late for raw news.** Modi gold at +4 and +5 days: 11,300 to 21,100 on reels, 14,033 on long-form.
4. **"Mood pegs" have no expiry.** Karex at +36 days and TOTO at about +155 days still hit, because the hook is a timeless paradox and the news only adds mood (Karex opens on "whether war comes or inflation comes", a timeless frame, per reels decode A.18).
5. **Raw news with a late date flops** (E85 at +33 days: 8,820).

---

## 6. Topic pillars and their performance

### 6.1 Instagram reels (hand-coded pillars in `reel_labels.tsv`)

| Pillar | Name | Reels | Total views | Median (all) | Unique | Median (unique) | Mean (unique) | Like % | Comment % | Unique scripts 50K+ |
|---|---|---|---|---|---|---|---|---|---|---|
| P1 | Hidden economics of everyday/taboo objects | 14 | 3,090,221 | 14,150 | 9 | 33,000 | 339,408 | 4.41 | 0.037 | 4 |
| P2 | Your money and the system | 19 | 922,348 | 21,400 | 12 | 38,150 | 65,679 | 2.48 | 0.050 | 5 |
| P3 | India economy/society data contrast | 7 | 361,220 | 21,100 | 6 | 38,200 | 58,320 | 3.82 | 0.063 | 3 |
| P6 | Cinema and gaming economics | 4 | 158,410 | 20,800 | 3 | 23,200 | 51,200 | 3.96 | 0.069 | 1 |
| P7 | AI and future | 5 | 45,048 | 3,089 | 2 | 19,400 | 19,400 | 3.30 | 0.036 | 0 |
| P4 | Policy and civic debate | 8 | 96,601 | 10,200 | 5 | 12,900 | 14,208 | 2.67 | 0.083 | 0 |
| P5 | Brand/business strategy and founder stories | 10 | 191,360 | 9,888 | 9 | 10,700 | 20,867 | 3.49 | 0.128 | 1 |
| X | Other (dubbed movie clip) | 1 | 6,045 | 6,045 | 1 | 6,045 | 6,045 | 2.40 | 0.033 | 0 |

EVIDENCE. Where the 9 reel hits (100K+) came from: P1 3, P2 3, P3 2, P6 1. None from P4, P5 or P7. All 5 unique P4 policy scripts are under 25K. 7 of 9 P5 brand scripts are under 15K.

INFERENCE: P1 is the jackpot pillar (huge mean, ordinary median: it either explodes or does 6K to 12K). P2 and P3 are the steady floor. P5 has the highest comment rate (0.128%) because the JioPC keyword-comment reel (182 comments) sits there, not because people love brand stories.

### 6.2 YouTube Shorts (my own coding of the 154 titles)

I coded every Short title into one of 12 groups (code list in section 15, method note).

| Group | Shorts | Median | Total | 500K+ | In latest 64 (2026) | 2026 median | In older 90 | Older median |
|---|---|---|---|---|---|---|---|---|
| Ad breakdown | 4 | 749,000 | 4,158,000 | 2 | 0 | | 4 | 749,000 |
| Everyday object -> named economic law | 9 | 162,000 | 2,331,000 | 2 | 9 | 162,000 | 0 | |
| India/world economy or society data | 12 | 126,500 | 1,998,000 | 1 | 9 | 107,000 | 3 | 223,000 |
| Marketing / consumer-psychology trick | 35 | 91,000 | 7,685,000 | 5 | 1 | 16,000 | 34 | 94,500 |
| Consumer hack or deal | 8 | 74,000 | 1,382,000 | 1 | 0 | | 8 | 74,000 |
| Your money and the system | 13 | 69,000 | 2,542,000 | 2 | 11 | 69,000 | 2 | 66,500 |
| Brand, company or founder story | 31 | 56,000 | 3,440,800 | 2 | 7 | 28,000 | 24 | 58,000 |
| Tech, AI, platform news | 13 | 47,000 | 1,043,000 | 0 | 5 | 42,000 | 8 | 64,500 |
| Career / other | 4 | 27,500 | 102,000 | 0 | 1 | 15,000 | 3 | 30,000 |
| Cinema, sports, gaming economics | 10 | 27,000 | 1,179,300 | 1 | 8 | 27,000 | 2 | 51,500 |
| Brand quiz game | 2 | 23,000 | 46,000 | 0 | 0 | | 2 | 23,000 |
| Policy, civic, politics | 13 | 20,000 | 535,000 | 0 | 13 | 20,000 | 0 | |

EVIDENCE (on my coding). Content mix by era: the oldest 17 Shorts are 14 marketing-psychology tricks; the Jan to Jul 2025 block is 13 brand stories plus 13 marketing tricks; the latest 49 are 11 your-money, 9 everyday-object, 9 policy, 7 brand.

INFERENCE:
- Policy is the worst group on YouTube too (median 20,000, zero 500K+), matching IG (P4 12,900) and long-form (NEET 6,088, RTE 4,024). It is a channel-wide loser, not an Instagram quirk.
- Everyday-object economics is the 2026 winner on both platforms (Shorts median 162,000; IG P1 holds 63% of views).
- Ad breakdowns and "why does this store/brand do X" psychology were the founder's best lane, and they have nearly disappeared. This is the biggest unused asset in the archive.

### 6.3 Long-form by topic type

| Topic type | Videos | Views | Median |
|---|---|---|---|
| System map of a mass-emotion world (IPL, Pepsi family, Who Runs India) | 3 | 324,218 / 197,539 / 105,913 | 197,539 |
| Gaming economics with a pricing-psychology twist (GTA 6) | 1 | 47,512 | 47,512 |
| Single brand trick or consumer trick (Land/McDonald's, Kinder Joy, Shrinkflation) | 3 | 20,980 / 14,826 / 10,438 | 14,826 |
| Money system or macro (Gold, Bank) | 2 | 14,033 / 12,843 | 13,438 |
| Game format (Brand quiz) | 1 | 9,170 | 9,170 |
| Film economics prediction (Jana Nayagan) | 1 | 8,354 | 8,354 |
| Policy debate (NEET, RTE) | 2 | 6,088 / 4,024 | 5,056 |

EVIDENCE. INFERENCE: matches the decode notes. A hit needs a whole structure with many players and money flowing between them, attached to something Tamil viewers already care about (cricket, daily cool drinks and KFC, the vote).

---

## 7. Title templates

### 7.1 Long-form

| Template | Videos | Views | Median |
|---|---|---|---|
| Statement / claim ("IPL Is NOT Cricket", "This One Family Controls...", "Don't Buy Land Until...", "The Truth About Banks Nobody Explains") | 8 | 324,218 / 197,539 / 47,512 / 20,980 / 14,826 / 14,033 / 12,843 / 10,438 | 17,903 |
| Question ("Who Really Runs India?", "Can Jana Nayagan REALLY Cross Rs 1,000 Crore?", "Why Are Students Protesting...?", "What Happens When Rich & Poor Kids...?", "Only 1% Can Guess...! Can you?") | 5 | 105,913 / 9,170 / 8,354 / 6,088 / 4,024 | 8,354 |

- All 2026 titles except Bank carry 😳 or 🤯 plus `#tamil` (or `#tvk`); no 2025 title has an emoji. (EVIDENCE) Era and emoji cannot be separated.
- Hit titles name a mass object plus a big rupee number or a hidden controller: "Rs 50,000 Crore Business Empire", "One Family Controls Pepsi, KFC, Pizza Hut", "From Councillor to PM". (EVIDENCE)
- INFERENCE: "Who Really Runs India?" is the only question title that hit, and it is a "who controls" question, the same idea as the Pepsi statement. Debate questions ("Why are students protesting?") and prediction questions ("Can X cross 1,000 crore?") miss.

### 7.2 Shorts (154 titles)

| Title feature | All: with | Median with | Median without | 2026 (latest 64): with | Median with | Median without |
|---|---|---|---|---|---|---|
| Starts with "Why" | 16 | 121,500 | 53,000 | 9 | 71,000 | 42,000 |
| "Nobody / don't know / shock / never" | 12 | 139,000 | 50,500 | 6 | 113,000 | 33,000 |
| Starts with "This / These" | 15 | 81,000 | 53,000 | 8 | 113,000 | 35,000 |
| "Secret / truth / trick / hidden / exposed" | 34 | 81,500 | 54,500 | 8 | 29,500 | 46,500 |
| Has 😳 | 45 | 60,000 | 60,000 | 40 | 64,500 | 31,500 |
| Has #tamil | 69 | 60,000 | 60,000 | 55 | 53,000 | 16,000 |
| Contains a number, Rs or $ | 49 | 53,000 | 60,000 | 15 | 33,000 | 48,000 |
| Starts Can / Is / Are / Will / Do | 11 | 48,000 | 60,000 | 6 | 35,500 | 43,500 |
| Starts with "How" | 11 | 31,000 | 61,000 | 4 | 25,000 | 46,500 |
| Starts What / Which / Who | 11 | 29,000 | 60,000 | 7 | 18,000 | 48,000 |

EVIDENCE. INFERENCE, with the winning templates written out:
- **"Why [everyday thing / brand / RBI] [does odd thing]?"**: Why Rich People Buy Expensive Paintings (933K), Why Apple Stores Have No Billing Counter (789K), Why Campa Cola Is Suddenly Everywhere? (775K), Why Is RBI Replacing Paper Notes? (742K).
- **"This [object/company/country] [does impossible thing]"**: This Company Increased Prices... And Nobody Left (962K), This Burger Reveals How Weak India's Currency Really Is (590K), This Country Has NO Garbage (500K).
- "How to..." and "What happens when..." are weak: they promise a process, not a paradox. "Secret/trick" words worked in 2025 but not in 2026.
- In 2026, `#tamil` titles beat titles without it (53,000 vs 16,000; 55 vs 9). The 9 without it include the 3 "Councillor/MLA/vote" promo Shorts (5,100 to 6,400).

---

## 8. Length vs views

### 8.1 Reels (unique scripts)

| Length | Scripts | Median | Mean |
|---|---|---|---|
| 30s or less | 5 | 13,500 | 35,200 |
| 31-45s | 13 | 23,100 | 60,776 |
| 46-60s | 20 | 19,750 | 166,349 |
| 61s+ | 9 | 35,100 | 39,660 |

| Words per second | Scripts | Median |
|---|---|---|
| under 2.0 | 6 | 16,600 |
| 2.0-2.5 | 7 | 12,900 |
| **2.5-3.0** | **15** | **70,400** |
| 3.0+ | 19 | 14,700 |

EVIDENCE. Hits median 45s, middle 58s, misses 48s: length does not separate them. The pace band 2.5 to 3.0 words per second holds the strongest median (Karex 2.56, Underwear 2.83, Paintings 2.96, Burnout 2.76, TOTO 2.66, Dream car 2.86). Caveat: word counts drop where audio is `[unclear]`, so the slow bands include garbled reels. INFERENCE: aim for 40 to 60 seconds at a talking pace of about 2.5 to 3 words a second; pace matters more than length.

### 8.2 Long-form

12 videos (excluding the 20:53 quiz) run from 4:28 to 8:22. Pearson correlation of length with views = -0.11, Spearman = 0.17: no relationship. Hits: 5:28, 5:57, 6:52; GTA (fast start) 8:22. (EVIDENCE) INFERENCE: 5 to 9 minutes is the house range and the topic decides the result; the one 20-minute game video (9,170) does not suggest going longer.

---

## 9. Skit vs solo

### 9.1 Reels

| Group | Reels | Median (all) | Unique | Median (unique) | Mean (unique) |
|---|---|---|---|---|---|
| Format = skit | 16 | 25,050 | 12 | 51,050 | 282,706 |
| Not skit | 52 | 11,000 | 35 | 18,400 | 35,930 |

Inside the same pillar (unique scripts):

| Pillar | Skit | Narrator | Story / other |
|---|---|---|---|
| P1 | 3 scripts, median 1,100,000 | 5, median 11,800 | quiz 1: 119,000 |
| P2 | 5, median 84,400 | 2, median 29,150 | countdown 2: 7,425; rapid-fire 1: 167,000 |
| P5 | 3, median 38,200 | 2, median 7,572 | story 4: 10,419 |
| P4 | 1: 10,300 | 2, median 18,850 | teaser 2: 11,521 |

EVIDENCE. 4 of the 9 hits are skits (Karex, Underwear, Paintings, Dream car). Skits do not rescue weak topics or re-cuts: P4 Brazil skit 10,300; AI-age skits 1,484 and 1,675; Bank "Dei" skits 3,269 and 7,323.

### 9.2 Long-form

From the descriptions: two-host videos (Prabhakaran with Swetha) IPL 324,218, Who Runs India 105,913, GTA (4 hosts) 47,512, Jana Nayagan 8,354; solo host: Gold 14,033. Others do not list hosts. (EVIDENCE) INFERENCE: too few to call, but every long-form hit in 2026 had Swetha on screen.

---

## 10. Hook types vs views

### 10.1 Reels: all 47 unique scripts coded by their opening move

| Hook type | Scripts | Median | Total | 100K+ | Example opening line (reel rank, [0:00]) |
|---|---|---|---|---|---|
| Guess-flip: the obvious guess is killed | 8 | 78,600 | 3,140,100 | 4 | "Petrol? Illa. Alcohol? Illa. Condom? Yes." (#1); "NVIDIA-vaa? Illa, oru toilet company." (#7) |
| You / your stake or identity | 5 | 70,400 | 334,250 | 2 | "Income Tax Department-lendhu notice varakoodadhunu ninaicheenganna" (#12) |
| Number contrast in line 1 | 3 | 55,300 | 162,700 | 0 | "Switzerland-la oru burger 680, adhe same burger Chennai-la 220." (#14) |
| Why-question on an object or money | 4 | 21,850 | 248,072 | 1 | "yen panakkaaranga vaangraanganu theriyuma?" (#3) |
| Fandom anchor | 4 | 20,800 | 164,300 | 1 | "Namma Vijay anna-voda Jana Nayagan padam 1000 crore adikkumaa" (#23) |
| News / quote / policy-fact open | 6 | 15,900 | 96,063 | 0 | "Modi yen gold-a target panni sonnaarnaa" (#26) |
| Bold claim or what-if | 4 | 15,100 | 123,677 | 0 | "Age reverse panna mudiyum-nu prove panniyirukkaanga." (#27) |
| Story or date open | 5 | 13,500 | 73,291 | 0 | "1970's-la, Roy Raymond-nra oru person" (#18 body) |
| Myth flip / borrowed authority | 3 | 8,200 | 26,138 | 0 | "Naanga sollala, scientists solraanga." (#45) |
| Rapid-fire repetition | 1 | 167,000 | 167,000 | 1 | "Un bank account-la evvalavu irukku? 1000." (#10, same script) |
| Would-you offer | 1 | 63,900 | 63,900 | 0 | "verum 11 rupees-ku oru naalaikku koduthaa, vaanguviyaa maattiyaa?" (#13) |
| Game | 1 | 23,100 | 23,100 | 0 | Money game (#24) |
| Unclear audio or clip | 2 | 13,722 | 27,445 | 0 | (not quoted) |

Script ranks per type: guess-flip 1, 2, 6, 7, 17, 20, 30, 31; you-stake 5, 8, 12, 46, 49; number contrast 14, 15, 16; why-question 3, 19, 38, 51; fandom 9, 23, 29, 37; news open 22, 26, 28, 34, 41, 43; bold claim 11, 27, 39, 42; story 18, 32, 33, 54, 56; myth flip 35, 45, 52; rapid-fire 4; would-you 13; game 24; unclear 25, 53.

EVIDENCE (my hand coding from the transcript opening lines; the coding is a judgement call). INFERENCE: the three openings that never reached 40K (news quote, story or date, myth flip) all start with context instead of a contradiction. The winning openings put a wrong belief or the viewer's own stake in the first sentence.

### 10.2 Same script, different hook (repost groups)

| Group | Versions | Views, in posting order | Best / worst | Winning opening |
|---|---|---|---|---|
| TOTO | 4 | 28,400 / 1,298 / 1,655 / **119,000** | 92x | 3-company quiz; answer-first lost (1,298) |
| Bank | 6 | 6,475 / **167,000** / 3,492 / 110,000 / 3,269 / 7,323 | 51x | Rapid-fire repeated question |
| JioPC | 2 | 3,554 / **63,900** | 18x | Swetha skit "vaanguviyaa maattiyaa?" |
| AI age | 4 | 1,484 / 1,675 / 3,089 / **19,900** | 13x | Narrator, subscribe ask moved out of line 1 |
| UPI | 3 | 1,946 / 1,693 / **10,700** | 6x | |
| Dress | 3 | 1,465 / 2,731 / **8,200** | 6x | |
| GTA | 2 | **18,400** / 4,810 | 4x | |
| Gold | 2 | 11,300 / **21,100** | 2x | |
| Brazil | 2 | **10,300** / 7,247 | 1.4x | |
| RTE | 2 | **13,500** / 10,100 | 1.3x | |
| NEET | 2 | **9,543** / 8,211 | 1.2x | |

EVIDENCE. INFERENCE: hook testing produces a large gain only when one version uses a guess-flip, quiz or repetition opening. Policy teasers (RTE, NEET, Gold) barely move whatever the hook, so the topic sets the ceiling and the hook decides how close you get to it.

### 10.3 Long-form hooks

| Video | Views | Opening move (quote, [m:ss]) | Type |
|---|---|---|---|
| IPL | 324,218 | "Oru business 17 varushamaa thodarndhu thotrukkonde irukkaanga appadinnaa enna aagum" [0:00] | Paradox: a 17-year loser sold for 16,660 crore |
| Pepsi family | 197,539 | "Intha oru family thaan neenga day-to-day life la consume pannitruka" [0:00] | You-stake + hidden owner |
| Who Runs India | 105,913 | "Ippo neenga oru person ah velaikku appoint panreenga" [0:00] | You-stake: politician as your employee |
| GTA 6 | 47,512 | "Rajini, Ajith, Shah Rukh Khan, Allu Arjun, Dulquer, Yash" [0:00] | Fandom + number contrast |
| Land | 20,980 | "India la 1/3 of the people ku irukura ore dream enna theriyuma?" [0:00] | Dream question |
| Kinder Joy | 14,826 | "...kuzhandhaigalukku safe illa nu US la ban pannirukaanga." [0:00] | Banned paradox |
| Gold | 14,033 | "May 10-aam thedhi Prime Minister Modi Indian people kitta oru periya request" [0:02] | News quote |
| Bank | 12,843 | "Namma life-la ovvoruvarukkum ovvoru vishayam dopamine tharum" [0:02] | Relatable feeling, then "nambuveengala?" [0:15] |
| Shrinkflation | 10,438 | "Epdi 20 varsham aagiyum intha Boomer oda vela mattum 1 ruba laye irukku?" [0:00] | Why-question (already answered by a 1.1M Short) |
| Jana Nayagan | 8,354 | "Namma Vijay anna-vudaiya Jana Nayagan padam 1,000 crore adikkumaa adikkaadhaa" [0:03] | Fandom prediction |
| NEET | 6,088 | "Tamil Nadu-il NEET vendaam endru solli poraattappattirukkiraargal" [0:00] | News / protest open |
| RTE | 4,024 | "2007, Delhi-la irukkum top private school-la padikkura pasangaludaiya parents-ukku" [0:03] | Date-story open |

EVIDENCE. INFERENCE: the same ranking as the reels. Paradox and you-stake openings top the list; news-quote and date-story openings sit at the bottom.

---

## 11. Repost behaviour

EVIDENCE:
- 11 repost groups, 32 reels; 21 of them are non-best versions with a median of 3,492 (total 221,217, 4.5% of all reel views).
- Before October repost groups were teaser pairs (Gold, NEET, RTE, GTA) or one late re-cut (Brazil: same script 38 days later, 10,300 then 7,247). In October 6 groups were tested hard: 2 to 6 versions each, posted within 3 to 46 hours.
- Public grid (20 Oct): 54 reels shown, 14 not shown. 13 of the 14 not shown are non-best versions (median 2,338). The exception is Bank rapid-fire A (167,000 in the PDF numbers), which is off the grid while its twin (110,000) is on it; this pair is also one of the view-count conflicts (caveat 4).
- In 5 of 6 October groups the last-posted version won: TOTO 4th of 4, AI age 4th of 4, UPI 3rd of 3, Dress 3rd of 3, JioPC 2nd of 2. Bank's winners were the 2nd and 4th of 6.

INFERENCE:
- The pattern fits Instagram Trial Reels: early variants go to non-followers only, stay off the grid and get 1K to 3K; the team then posts the winning hook to the grid. If they are plain reposts instead, they break Instagram's originality rule (identical content: only the original is recommended), which would explain the 1K numbers.
- Either way, re-cuts cost the October median (3,999 vs 15,300 for October's unique scripts) and burned 16 posting slots. Testing hooks is right; publishing the losers as normal posts is not.

---

## 12. How Shorts and reels feed long-form

| Long-form | LF views | Promo YT Shorts (index: views) | Promo IG reels (rank: views) | Earlier "test" Short on the same topic |
|---|---|---|---|---|
| Pepsi family (Jan 2025) | 197,539 | 138: 73,000 | none (before IG data) | none found |
| Shrinkflation (Jun 2025) | 10,438 | 112: 36,000; 114: 661,000 | none | 144: 1,100,000 (older) |
| Kinder Joy (Jul 2025) | 14,826 | 105: 20,000; 107: 56,000 | none | 145: 786,000 (older) |
| Land (Jul 2025) | 20,980 | 100: 51,000 | none | |
| Brand quiz (Jul 2025) | 9,170 | 94: 22,000; 96: 24,000 | none | |
| Who Runs India (22 Apr 2026) | 105,913 | 62: 5,100; 63: 5,500; 64: 6,400 | none (IG data starts 11 May) | later: 54 "3 Ways a CM Can Be Removed" 218,000 |
| IPL (8 May 2026) | 324,218 | 51: 33,000; 52: 37,000 | none | 56: IPL vs La Liga 663,000 (just before) |
| Gold (14 May 2026) | 14,033 | 47: 32,000; 48: 23,000 | 26: 21,100; 36: 11,300 | |
| Jana Nayagan (21 Jul 2026) | 8,354 | 19: 305,000; 20: 21,000 | 9: 112,000; 23: 23,200 | |
| NEET (23 Jul 2026) | 6,088 | 17: 71,000; 18: 15,000; 21: 18,000 | 41: 9,543; 44: 8,211 | |
| RTE (1 Aug 2026) | 4,024 | 14: 16,000; 15: 20,000 | 33: 13,500; 40: 10,100 | |
| GTA 6 (25 Sep 2026) | 47,512 | 11: 2,500; 12: 3,800; 13: 11,000 | 29: 18,400; 55: 4,810 | |
| Bank (10 Oct 2026) | 12,843 | 4: 4,900; 5: 48,000; 6: 6,100 | 4: 167,000; 10: 110,000; 47, 50, 58, 59: 3,269 to 7,323 | |

EVIDENCE (Short matches are mine, by title). What it shows:
- The promo Shorts' views do not predict long-form views. The 3 long-form hits had promo Shorts of 5,100 to 73,000; long-form misses had promo Shorts of up to 305,000.
- Keyword-comment reels pull comments but not long-form views: Bank reels 101 and 126 comments with a "NUKE" keyword; the Bank long-form had 23 comments and 12,843 views after 10 days.
- Twice a huge Short came before the long-form on the same idea (Shrinkflation 1.1M, Kinder Joy 786K). Both long-forms then missed (10,438 and 14,826).
- Once a topic-test Short probably came before a long-form hit: IPL vs La Liga (663,000) sits just before the IPL long-form in the list order. (INFERENCE from order)

INFERENCE, the funnel rule: a Short can prove that people care about a world (IPL money, politics), but if the Short gives away the single trick, the long-form has nothing left to sell. Long-form needs a topic too big for 60 seconds (a whole system), and the Shorts should tease the system, not solve it.

---

## 13. Same script on Instagram vs YouTube Shorts

41 reel scripts matched to a Short by title (my matching; Thalapathy to index 19 and Dual-sector to index 38 are the least certain).

| | Value |
|---|---|
| Pairs | 41 |
| IG views (sum) / YT views (sum) | 4,520,645 / 7,050,600 |
| Median IG/YT ratio | 0.36 |
| Pairs where IG won | 9 of 41 |
| IG/YT median by format | rapid-fire 3.48 (1), teaser 0.89 (6), quiz 0.69 (2), skit 0.32 (10), narrator 0.22 (14) |
| IG/YT median by pillar | P6 1.19 (4), P3 0.65 (5), P5 0.48 (7), P4 0.36 (5), P2 0.32 (9), P1 0.20 (9) |

Biggest IG over-performers: Underwear 1.1M vs 162K (6.79x), Bank 167K vs 48K (3.48x), Height 131K vs 48K (2.73x), Karex 1.7M vs 962K (1.77x), GTA 6 18.4K vs 11K (1.67x).
Biggest YT over-performers: Campa 38.2K vs 775K (0.05x), Gift 11.8K vs 188K (0.06x), Metro cost 7.1K vs 76K (0.09x), Big Mac 59.8K vs 590K (0.10x), Plastic notes 84.4K vs 742K (0.11x), Newspaper 6.4K vs 60K (0.11x).

EVIDENCE. INFERENCE: on Instagram people share what is funny, taboo or about themselves (underwear, your bank balance, your height). On YouTube Shorts people watch "why does X happen" curiosity (Campa, Big Mac, plastic notes). Pick the platform-first version of each idea accordingly.

---

## 14. What separates hits from misses: rules from the numbers

| Factor | Hits | Misses | Rule |
|---|---|---|---|
| Pillar (reels) | 9 of 9 from P1, P2, P3, P6 | 5 of 5 policy and 7 of 9 brand scripts under 15K to 25K | Pick everyday-object economics or your-money; avoid policy debates and foreign founder stories |
| Pillar (long-form) | System maps of mass-emotion worlds | Policy (4K to 6K), single tricks (10K to 21K) | Long-form = a system with many players and money flows |
| Hook (reels) | Guess-flip, you-stake, number contrast, rapid-fire | News quote, story or date, myth flip (none above 40K) | First sentence = a wrong belief or the viewer's own stake |
| Format (reels) | Skit median 51,050 | Narrator 15,900, story 10,419 | Two-person skit for P1 and P2 ideas |
| Pace (reels) | 2.5 to 3.0 words a second, median 70,400 | Other bands 12,900 to 16,600 | Fast but clear; no garbled audio |
| Like and comment rate | Reels hits 2.81% likes, 0.028% comments; LF hits 1.25% to 2.46% likes | Misses 3.47% likes, 0.054% comments; LF misses 4.2% to 5.7% | A low like rate signals non-follower reach; a high one means only fans watched |
| Timing | 1 day before a mass event; or a timeless paradox riding the mood | 4+ days after a news quote; 33 days after a launch | Post before the event, or frame old news as a timeless law |
| Cadence | May: 12 reels on 12 days, unique median 35,100 | October: 24 reels, 16 re-cuts, median 3,999 | One strong unique script a day beats three variants a day |
| Time and day | No proven hour; weekend unique median 51,650 vs weekday 21,100 | Monday unique median 12,900, no top-15 reel | Default 16:00 to 18:00 IST; test strong scripts on weekends 13:00 to 17:00 |
| Funnel | LF hits had small promo Shorts | LF misses had promo Shorts up to 305K | Shorts tease the system; never give away the whole answer |

---

## 15. Evidence vs inference ledger

**EVIDENCE (computed directly from the data files)**
- All counts, totals, medians, ratios, dates, weekdays, IST times, gaps, like and comment rates and correlations above.
- Event dates marked with a source in section 5. The Jantar Mantar protest date and the RTE record date are not in the data files.

**INFERENCE (my reading; test before relying on it)**
- The Shorts order (reverse chronological) and therefore every Shorts era finding.
- My Shorts topic coding (12 groups) and my reel hook coding (13 types). Shorts code by index 1 to 154: B B B Y Y Y Y T E E F F F C C C C C F F C S E Y C B E T Y Y S E E Y Y Y S S Y E E B E B C B S S C T F F T C S F S T O S M C C C S B B S M F B H M H M B H M M M H B H T B M Y B T B T T O G B G T A A Y B T F T B A B B B O M M S M M M M B T B M M M H B M M M H B O B H B B A M B M M B then M for 142 to 153 and B for 154 (M marketing trick, A ad breakdown, H hack, B brand story, E everyday-object economics, Y your money, S economy/society data, C policy, F cinema/sports/gaming, T tech/AI, G quiz, O other).
- Reel to Short title matches (section 12 and 13).
- That off-grid reels are Trial Reels.
- That big Shorts "use up" curiosity for the long-form.
- That weekends and the 12:00 to 16:00 slot help (n is small).
- That low like rate means non-follower reach (consistent with Instagram's stated ranking signals in the reels decode B.1, but not measured here).

---

## 16. Gaps in the data (what to collect next)

1. YouTube upload hour for long-form and dates for all 154 Shorts (yt-dlp `timestamp`), so cadence and time-of-day can be measured on YouTube.
2. Shares, saves, skip rate and reach split (followers vs non-followers) from Instagram Insights; these would confirm or kill the "share line" and "Trial Reels" inferences.
3. YouTube retention, CTR and traffic source per long-form, to see whether misses fail on the click (title, thumbnail) or on the watch.
4. Re-pull reel view counts to settle the PDF vs live play-count conflicts (DeVzpMBjIRS, DeEbQVWDbiI, DZxALKivVOH).
5. The 88 Instagram posts not in the 68-reel set (profile showed 156 posts), especially anything before 11 May 2026 and the hiring reel DcyFiQYPXtX (263K, 2 Sep) mentioned in finding B.29.
6. Event dates for the NEET protests and the TN RTE record, to finish the peg-timing table.

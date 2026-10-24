# NukeIt: master strategy decode (all lenses, one file)

**Written:** 24 Oct 2026. Analysis only. Built on top of every decode file in `channels/nukeit/research/strategy_decode/` and the playbook. Nothing new was scraped and no git was run.

**Data level: L3.** We have transcripts (12 long-form, 68 reels), long-form metadata (13 videos: date, length, views, likes, comments, tags, descriptions), 154 YouTube Shorts (titles and views, no dates) and 68 Instagram reels (views, likes, comments, IST post time). We do NOT have thumbnails, CTR, retention, traffic sources, shares, saves, comment text or long-form upload hour. Every lens that needs those is marked "proxy" or "gap".

**In one line:** NukeIt wins when it takes something a Tamil viewer owns, uses, loves or is slightly embarrassed by (a condom, underwear, cricket, a cool drink, the vote), makes the viewer guess, kills the guess in the first 8 seconds, and then shows who makes the money, ending on "and the one paying is you".

---

## 0. How to read this file

**Tags (same as `docs/strategy_brain_framework.md`)**
- **E** = EVIDENCE: a number from a data file or a line in a transcript, with its timestamp.
- **I** = INFERENCE: our reading of the evidence. It can be wrong.
- **X** = EXTERNAL: general platform knowledge or a fact from outside the repo. Check before quoting.
- **Grade:** A (strong: 2+ signals, gap far above noise), B (likely: one clear signal, small groups), C (hypothesis: one case or no performance test).

**Quote rule.** Quotes are short Tanglish fragments with [m:ss]. Lines tagged [unclear] are never quoted. Numbers tagged [?] are treated as uncertain. Reel timestamps are estimates (word position x length), about plus or minus 2 seconds, and are written [~m:ss]. To respect the creator's copyright, scripts are paraphrased in English beat by beat and only the working phrase (the hook words, the connector, the payoff label) is quoted.

**Source files this decode rests on**
- `cards/longform_batch_1.md` (Banks, GTA 6, RTE, NEET, Jana Nayagan, Gold)
- `cards/longform_batch_2.md` (IPL, Who Runs India, Land, Kinder, Shrinkflation, Pepsi family)
- `cards/reels_1-23.md`, `cards/reels_24-46.md`, `cards/reels_47-68.md` (all 68 reels)
- `channel_data_and_timing.md` (platform numbers, timing, pillars, titles, hooks)
- `research_method.md` (evidence types, discovery, fact-check method)
- `channels/nukeit/playbook/nukeit_scripting_playbook.md` (v2)
- `docs/strategy_brain_framework.md` (the 30 lenses, 12-seat panel, rubric)
- `docs/strategy_skill_requirements_from_user.md` (what the user wants)

### 0.1 One set of baselines and tiers (the card files used different cut-offs; this file unifies them)

| Format | Count | Median views | Hit | Average | Miss |
|---|---|---|---|---|---|
| YouTube long-form | 13 | 14,033 | 3x median or more (42,100+) | 0.75x to 3x | under 0.75x (under 10,525) |
| Instagram reels (unique scripts, best version of each repost group) | 47 | 21,100 | 100K+ (9 scripts) | 20K to 99K (15) | under 20K (23) |
| Instagram reels (all posts, raw) | 68 | 12,350 | used only for raw comparisons | | |
| YouTube Shorts | 154 | 60,000 | used for platform comparisons | | |

E: medians from `video_meta.json`, `reel_labels.tsv`, `shorts.json` as computed in `channel_data_and_timing.md` section 2.

**Why unify (I):** batch 1 called GTA a hit at 2x, batch 2 used 3x, the reel files used three different rules. The ranking does not change, but a single rule stops a reader from comparing "hits" that mean different things.

**Two unique-script counts exist.** The playbook collapses 8 repost groups (53 scripts); the data file collapses 11 (47 scripts). The killed-guess result is 143K median (6 of 53) on the playbook coding and 78,600 median (8 of 47, "guess-flip") on the data-file coding. Both say the same thing; we quote both where it matters.

### 0.2 The long-form scoreboard (E, `video_meta.json`, Oct 2026 snapshot)

| Rank | Video | Upload (day) | Length | Views | x median | Like % | Comment % | Tier |
|---|---|---|---|---|---|---|---|---|
| 1 | IPL Is NOT Cricket | 8 May 2026 (Fri) | 5:57 | 324,218 | 23.1 | 1.25 | 0.148 | Hit |
| 2 | One Family Controls Pepsi, KFC | 25 Jan 2025 (Sat) | 5:28 | 197,539 | 14.1 | 2.46 | 0.274 | Hit |
| 3 | Who Really Runs India? | 22 Apr 2026 (Wed) | 6:52 | 105,913 | 7.5 | 3.97 | 0.276 | Hit |
| 4 | GTA 6 strategy | 25 Sep 2026 (Fri) | 8:22 | 47,512 | 3.39 | 1.40 | 0.149 | Hit (25 days old) |
| 5 | Don't Buy Land Until... | 12 Jul 2025 (Sat) | 6:21 | 20,980 | 1.50 | 4.85 | 0.448 | Average |
| 6 | Kinder Joy banned in US | 4 Jul 2025 (Fri) | 5:41 | 14,826 | 1.06 | 3.51 | 0.634 | Average |
| 7 | India's Secret Gold Move | 14 May 2026 (Thu) | 7:10 | 14,033 | 1.00 | 4.77 | 0.435 | Average |
| 8 | Truth About Banks | 10 Oct 2026 (Sat) | 8:08 | 12,843 | 0.92 | 2.51 | 0.179 | Average (10 days old) |
| 9 | Shrinkflation | 27 Jun 2025 (Fri) | 4:28 | 10,438 | 0.74 | 4.80 | 0.901 | Miss (borderline) |
| 10 | Brand quiz | 26 Jul 2025 (Sat) | 20:53 | 9,170 | 0.65 | 3.38 | 0.556 | Miss (no transcript) |
| 11 | Jana Nayagan Rs 1,000 cr? | 21 Jul 2026 (Tue) | 7:02 | 8,354 | 0.60 | 5.72 | 0.982 | Miss |
| 12 | NEET protests | 23 Jul 2026 (Thu) | 4:46 | 6,088 | 0.43 | 4.19 | 0.871 | Miss |
| 13 | Rich and poor kids (RTE) | 1 Aug 2026 (Sat) | 5:51 | 4,024 | 0.29 | 5.12 | 0.447 | Miss |

E: the top 3 hold 627,670 of 775,938 long-form views (81%). Subscribers 87.6K. Like rate vs views, Spearman -0.66.

### 0.3 The reel top 10 (E, `reel_labels.tsv`, 20 Oct 2026)

| Rank | Reel | Posted (IST) | Length / words | Views | Like % | Comment % |
|---|---|---|---|---|---|---|
| 1 | Karex condom moat (skit) | Thu 28 May 17:30 | 52 s / 133 | 1,700,000 | 2.81 | 0.028 |
| 2 | Men's Underwear Index (skit) | Sat 30 May 16:00 | 47 s / 133 | 1,100,000 | 7.19 | 0.055 |
| 3 | Rich buy ugly paintings = tax (skit) | Fri 19 Jun 16:53 | 46 s / 136 | 198,000 | 2.22 | 0.005 |
| 4 | Bank 3% rapid-fire A | Sat 10 Oct 19:31 | 41 s | 167,000 | 2.37 | 0.060 |
| 5 | Taller than parents (NFHS) | Fri 17 Jul 16:33 | 43 s / 161 | 131,000 | 4.00 | 0.031 |
| 6 | Pondy dream car (skit) | Sat 6 Jun 13:25 | 28 s / 80 | 122,000 | 1.80 | 0.006 |
| 7 | TOTO toilet AI winner (quiz) | Sun 4 Oct 16:01 | 76 s / 202 | 119,000 | 2.00 | 0.011 |
| 8 | Top 10 burnout jobs | Sun 14 Jun 09:29 | 45 s / 124 | 118,000 | 3.14 | 0.079 |
| 9 | Thalapathy Hindi market (clip) | Wed 22 Jul 15:53 | 39 s / 28 readable | 112,000 | 4.48 | 0.008 |
| 10 | Bank 3% rapid-fire B | Sun 11 Oct 10:01 | 41 s / 97 | 110,000 | 1.36 | 0.115 |

E: the top 2 reels are 57.5% of all 68 reels' views. No reel and no long-form has a paid sponsor.

---

## LAYER A. MARKET: who it is for and why they choose it

### Lens 1. Audience and job-to-be-done

**In one line:** a young Tamil viewer (mostly men, salaried or studying, phone-first) hires NukeIt to "show me the money trick behind the thing I use or love, so I feel smart and have something to send to a friend".

| Viewer | Evidence lines | Job (functional / emotional / social) |
|---|---|---|
| Young Tamil men ("pasanga") | E: reel #2 is built on "pasanga" buying a 5,000 shoe but not a 400 underwear [~0:00]; reel #7 ends on the friend who scrolls reels on the toilet; GTA long-form confesses ₹10 net centre piracy [4:10]; reel #8's #1 burnout job is IT | Laugh at myself, feel smart, roast a friend |
| Salaried and IT workers | E: reel #8 (118K) "is your job here? comment" [~0:03]; reel #12 income-tax notice triggers (70.4K); reel #28 head-camera gig in Chennai and Karur | Protect my money and job |
| Savers and families | E: reel #20 gold in the bank locker; Banks long-form PMC hospital-bill story [5:24]; reel #5 "share to appa amma" | Do not lose the family's money; thank my parents |
| Fans (Vijay, cricket) | E: IPL long-form; reel #9 112K on release eve; reel #23 "CM" keyword; "Namma Vijay anna" [0:03] in Jana Nayagan | Feel inside the fandom with insider numbers |
| Voters (2026 election) | E: Who Runs India 105,913 in election week; reel #22 one day after the CM swearing-in | Know who to blame and who to vote for |

- **I:** the strongest job is social. The top reels all hand the viewer a line to repeat or a person to send it to (moat, Men's Underwear Index, "your parents fed you better", "the toilet friend"). Grade B.
- **So what do we do?** Write every script for one named viewer and one named friend they will send it to.

### Lens 2. Positioning and promise

- **Positioning sentence (I, built from E):** For young Tamil viewers who use brands, watch cricket and cinema and worry about money, NukeIt is the marketer-friend who asks "who is making money from this, and how are they nudging you?", in Tanglish, in under a minute, because the founder reads business like a marketer and casts it like a Tamil film.
- **Promise in their own words (E):** the subscribe lines promise "marketing and business breakdowns" (IPL [5:49]), "business, marketing and current affairs" (GTA [8:13]), "business and economics breakdown" (RTE [5:47]), "marketing, business & AI related content" (reel #7 [~0:06]).
- **"Not this" line (I):** not a stock-tips channel (though GTA broke this), not a political side-taker (NEET and Gold stay "both sides"), not a lecturer (the second voice keeps it a chat).
- **Era shift (E):** 2025 descriptions say "Nuke Marketing" and credit a fact checker (Mavoc); 2026 descriptions say "Nuke It", list hosts "Prabhakaran & Swetha", drop the fact-checker credit and add long legal disclaimers. **I:** a rebrand from a marketing channel to business plus current affairs.

### Lens 3. Moat

| Moat | Evidence | Hard to copy (1-5) | What a newcomer uses instead |
|---|---|---|---|
| Two-voice cast (Swetha, Prasanna) | E: skits median 51,050 (12 scripts) vs 18,400 (35); P1 skits 1,100,000 (3) vs narrator 11,800 (5); every 2026 long-form hit had Swetha on screen | 3 | Any second voice who guesses, objects or says yes |
| Marketer's lens | E: "who makes money" spine in all 3 long-form hits; ad-breakdown Shorts median 749,000 (4) | 3 | Our own marketing knowledge plus a fact log |
| Tamil cinema translation | E: Pepsi as the Leo family; IPL vs all Indian film box office; GTA vs 7 stars | 2 | Anyone fluent in Tamil cinema, if facts are right |
| Testing machine | E: 2 to 6 hook versions per script in October; 13 of 14 off-grid reels are losing versions | 2 | A hook-test log |
| Existing reach floor | E: June 2026 grid floor about 5.5K even for a contentless clip (#53, 6,045) | 5 (P) | Cannot copy; must be earned |

I: the moat is weak to medium. The craft is copyable; the follower floor and the cast's chemistry are not. Grade B.

### Lens 4. Competitive landscape and white space

- **Gap (E):** the repo has no competitor data for NukeIt (no peer channel views or topic overlap). The reels research ran an Apify scrape of 6 peer accounts (`research_method.md` 2.2), but those findings are not decoded here.
- **Allies (E):** two collabs: Breaking Money (finance, GTA) and First Selfie (cinema, Jana Nayagan).
- **White space we can see from NukeIt's own data (E + I):**
  1. Ad breakdowns: 4 Shorts, median 749,000, the 2 biggest Shorts ever (2.6M and 1.4M), and 0 of the latest 64 Shorts. Never tried on Instagram.
  2. Marketing-psychology tricks: 35 Shorts, median 91,000; only 1 in the latest 64.
  3. Tamil-brand system maps (Sun TV, Aavin, MRF, Hatsun) that follow the Pepsi-family mould: none made yet.
- **So what do we do?** Re-open the abandoned lanes before inventing new ones.

---

## LAYER B. TOPIC ENGINE: what they choose, how they know it will work, and when

### Lens 5. Topic sources (where ideas come from)

| Pipe | Example (E) | Lead time | Result |
|---|---|---|---|
| Live sports or season | IPL long-form mid-season, 45 days after the RCB sale (24 Mar), about 3 weeks before the final | weeks | 324,218 |
| Election and politics calendar | Who Runs India, 1 day before TN polling (23 Apr, X-sourced from an Epaphra video) | 1 day before | 105,913 |
| Film releases | Thalapathy clip 1 day before release; Jana Nayagan long-form 2 days before | 1 to 2 days before | 112K reel; 8,354 LF |
| Global hype objects | GTA 6, 55 days before launch, inside pre-orders | weeks before | 47,512 |
| Government quotes and policy news | Modi gold appeal +4 days; NEET protests; RTE record | 4+ days after | 4,024 to 14,033 LF |
| Business news, reframed as timeless | Karex price-hike warning, posted +36 days | weeks after | 1.7M |
| Data releases | NFHS height (131K), Big Mac Index (59.8K) | months after | data-peg median 95,400 (2 scripts) |
| Long-form promotion (LF-peg) | Bank reels same day as Bank LF | 0 days | 167K, 110K reels |
| Evergreen brand and object curiosity | Pepsi family, paintings, Pondy plate | none | 122K to 198K |

E: reels, pegged vs timeless per unique script: 24,000 vs 14,700 (20 vs 25 scripts); trend 20,500 vs timeless 13,800 (`docs/STATS.md` via research_method 4.2). **I:** pegs raise the floor; mega-hits come from timeless or mood-pegged ideas. Grade B.

### Lens 6. Topic pillars and portfolio balance

**Reels (E, unique scripts, `reel_labels.tsv`)**

| Pillar | Unique scripts | Unique median | Scripts 50K+ | Hits (100K+) |
|---|---|---|---|---|
| P1 Hidden economics of everyday or taboo objects | 9 | 33,000 (mean 339,408) | 4 | 3 |
| P2 Your money and the system | 12 | 38,150 | 5 | 3 |
| P3 India economy or society data contrast | 6 | 38,200 | 3 | 2 |
| P6 Cinema and gaming economics | 3 | 23,200 | 1 | 1 |
| P7 AI and future | 2 | 19,400 | 0 | 0 |
| P4 Policy and civic debate | 5 | 12,900 | 0 | 0 |
| P5 Brand, business strategy, founder stories | 9 | 10,700 | 1 | 0 |

**YouTube Shorts (E, our coding of 154 titles):** ad breakdown 749,000 (4); everyday object to named economic law 162,000 (9); India data 126,500 (12); marketing trick 91,000 (35); your money 69,000 (13); brand story 56,000 (31); policy 20,000 (13, the worst, zero 500K+).

**Long-form (E):** system map of a mass-emotion world 197,539 median (3); gaming with pricing psychology 47,512 (1); single trick 14,826 (3); money system or macro 13,438 (2); film forecast 8,354 (1); policy debate 5,056 (2).

- **I, the mix rule:** P1 is the lottery ticket (explodes or sits at 6K to 12K), P2 and P3 are the steady floor, P4 and P5 are losers on every platform. Grade A for "policy loses" (all three platforms agree), B for the rest.
- **So what do we do?** Fill the week with P2 and P3, take one P1 swing, and never put P4 or foreign P5 in the strongest slot.

### Lens 7. Timing: evergreen vs pegged, and peg lag

| Rule | Evidence | Grade |
|---|---|---|
| Post just BEFORE a mass event | E: Who Runs India -1 day, 105,913; Thalapathy clip -1 day, 112,000 | B |
| Never forecast the result | E: Jana Nayagan "₹1,000 crore?" -2 days, 8,354; the film ended about ₹325 cr (backlog), so the release answered the question | B |
| Raw news is stale after a few days | E: Modi gold appeal +4 days: LF 14,033, reels 11,300 and 21,100; E85 +33 days: 8,820 | B |
| Mood pegs have no expiry when framed as timeless | E: Karex +36 days, 1.7M (opens on a timeless frame: whether war or inflation comes, one product never drops; paraphrased because that line carries an [unclear] tag); TOTO about +155 days, 119,000 | B |
| A peg helps only a mass-emotion system topic | E: Gold, NEET, RTE all had pegs and missed | B |
| Inside the season, not the day | E: IPL posted mid-season (8 May), 45 days after the deal | C (one case) |

**I:** NukeIt's timing logic is "ride the state's mood, not the headline". A war-and-inflation month (May 2026) carried Karex and Underwear 2 days apart.

### Lens 8. Validation: how they know a topic will work

**What we can see (E):**
1. **Sequels to proven winners are our method, not proven theirs.** Our briefs copy IPL (CSK), Pepsi family (Sun TV), Campa Short 775K (Campa long-form).
2. **Shorts as a lab and funnel.** 12 of 13 long-forms have a Short on the same topic. Shorts have no dates, so "he tests in Shorts first" is NOT proven. One possible test: "IPL vs La Liga" Short (663K) sits just before the IPL long-form in the list order (I, from order).
3. **Hook testing on reels.** October 2026: 6 groups, 2 to 6 versions each, posted within 3 to 46 hours. In 5 of 6 groups the last-posted version won and sits on the public grid. I: this fits Instagram Trial Reels (X), not proven.

**What the evidence says about validation failing (E):** a big Short did NOT predict a big long-form.

| Topic | Best Short / reel | Long-form | Ratio |
|---|---|---|---|
| Shrinkflation | Short 1.1M (likely earlier, I) | 10,438 | 0.01 |
| Kinder Joy | Short 786K (likely earlier, I) | 14,826 | 0.02 |
| Jana Nayagan | Short 305K | 8,354 | 0.03 |
| NEET | Short 71K | 6,088 | 0.09 |
| Banks | reels 167K / 110K, Short 48K | 12,843 | 0.27 vs Short |
| Who Runs India | promo Shorts 5.1K to 6.4K | 105,913 | 16+ |
| GTA 6 | Short 11K, reel 18.4K | 47,512 | 4.3 |

- **I, the implied go / no-go test:** a long-form works when the topic is (1) a mass Tamil emotion object, (2) a system with 5+ players and money moving between them, (3) in its news window, and (4) too big to finish in 60 seconds. A Short that "solves" the topic is a warning, not a green light. Grade B.
- **So what do we do?** Use Shorts to prove people care about a WORLD (IPL money, politics), never to give away the single trick the long-form will sell.

### Lens 9. The angle engine (the flip)

**Formula:** "Most people think **X**. Actually **Y**. That matters to you because **Z** (your wallet, body, family, vote, fandom)."

| Angle type | Hit example (E) | Miss example (E) | Read |
|---|---|---|---|
| Paradox (two true numbers that should not both be true) | IPL: a team that lost 17 years sold for ₹16,660 cr [0:06], 324,218 | Kinder "banned there, loved here" 14,826 (story already told by a 786K Short) | Works when the paradox is fresh |
| Hidden owner / hidden maker | Pepsi family 197,539; Karex makes 1 in 5 condoms, 1.7M | Campa reel 38.2K (no viewer stake on IG; 775K as a Short) | Needs a daily brand |
| Viewer inside the system ("you pay / you decide") | Who Runs India 105,913; IPL ending "Neengalum naanume" [5:33] | Banks 12,843 (the reel spent the reveal) | Strongest bookend |
| Killed-guess object flip | Underwear 1.1M; TOTO 119K | Dubai DIFC 4,444 (decoys stated, not asked) | The guess must be asked |
| Myth flip on the household wallet | Bank locker 28.7K ("Renduleyume safe illa") | Vijay fines 16.5K (foreign day-care study) | Household beliefs beat state policy |
| Secret of the rich | Paintings 198K | | One 50x number |
| Self-check / identity | Height 131K; Burnout 118K | 95% loans countdown 7,759 (category, not identity) | #1 must be the viewer's group |
| Debate / both sides | Gold "both are right" 14,033 | NEET 6,088, RTE 4,024 | Comments, not reach |
| Forecast | none | Jana Nayagan 8,354 | Avoid in long-form |

- **Grade A** that angle beats topic: the same subject (banks) did 167K as a fear loop and 3.3K as a "Dei" skit; the same TOTO facts did 119K and 1,298.
- **So what do we do?** Write the flip sentence before any research. If you cannot fill "Actually Y" with one surprising, provable line, drop the topic.

### Lens 10. Series, sequels and format runs

- E: the Banks long-form teases a credit-card video [7:49]; the Big Mac reel promises "next video-la" why the rupee is undervalued [~0:56]; Pepsi asks if viewers want a separate PepsiCo video [~0:54].
- E: long-form comes in batches: Jun to Jul 2025 (4 in 29 days), Apr to May 2026 (3 in 22 days, 2 hits), Jul to Aug 2026 (3 in 11 days, all misses), Sep to Oct 2026 (2 in 15 days). Longest silence 270 days (26 Jul 2025 to 22 Apr 2026).
- E: May 2026 reels: 12 on 12 days, unique median 35,100. October: 24 reels, 16 re-cuts, median 3,999.
- I: no sequel to IPL or Pepsi family was ever made, which is the clearest unused run on the channel. Grade C.

---

## LAYER C. PACKAGING: the click

### Lens 11. Titles

**Long-form (E):** statement titles median 17,903 (8) vs question titles 8,354 (5). Hit titles name a mass object plus a big rupee number or a hidden controller: "IPL Is NOT Cricket [shocked-face emoji] It's a ₹50,000 Crore Business Empire #tamil", "This One Family Controls Pepsi, KFC, Pizza Hut & More!", "Who Really Runs India? ... From Councillor to PM". The only question title that hit is a "who controls" question. Debate questions ("Why Are Students Protesting...?") and prediction questions ("Can Jana Nayagan REALLY Cross...?") missed. All 2026 titles but Banks carry an emoji plus #tamil; 2025 titles carry none, so emoji and era cannot be separated.

**Shorts (E, 154 titles):** starts with "Why" 121,500 vs 53,000; "nobody / don't know / shock" 139,000 vs 50,500; starts with "This / These" 81,000 vs 53,000 (2026: 113,000 vs 35,000); "How" 31,000 and "What / Which / Who" 29,000 are weak. In 2026, #tamil titles 53,000 vs 16,000 without.

**Winning templates (I, from E):**
- Long-form: "[Mass object] Is NOT [what you think] [emoji] It's a ₹[N] Crore [System] #tamil"; "This One [Family / Company] Controls [3 daily brands]..."; "Who Really [Runs / Owns] [system]?"
- Shorts: "Why [rich people / RBI / a brand] [does an odd thing]?"; "This [object] [does an impossible thing]".

**Promise check (E):** Land's title ("This One Thing") hides its best asset, McDonald's, which is first said at ~1:57; NEET's description promises the coaching industry, which the script never covers; Banks and RTE titles differ between `longform_video_list.tsv` and `video_meta.json` (title changes or tests, I).

### Lens 12. The first 30 seconds

| Video | Tier | First number | Viewer's role or stake | First open question | Read |
|---|---|---|---|---|---|
| IPL | Hit | 0:00 (17 years), 0:06 (₹16,660 cr) | late (5:33) | 0:00 what happens to a loser business | Paradox does the work |
| Pepsi family | Hit | ~0:17 (Kollywood ₹3,500 to 4,000 cr) | 0:00 "you consume" | ~0:00 which family | Viewer inside |
| Who Runs India | Hit | 0:05 (34 free flights) | 0:01 you are the employer | 0:15 who did you hire | Viewer inside |
| GTA 6 | Hit | 0:00 (₹10,000 cr) | 0:25 the ₹500 shirt jab | 0:40 why wait 13 years | Star roll call |
| Land | Average | 0:00 (1/3 of people) | 0:05 your dream home | ~0:56 which brand | Brand hidden too long |
| Gold | Average | 0:35 (10% crash) | 4:28 your iPhone | 1:05 why did RBI buy | News open, wallet late |
| Banks | Average | none in 30 s | 0:15 your credited money | 0:27 are banks frauds | Feeling before money |
| NEET | Miss | none in 30 s | 3:02 middle class gets 1 door | 0:17 why the difference | Debate open |
| RTE | Miss | 0:34 (2,000+ children) | 5:08 tell a family | 0:54 3 questions | Date-story open |

- **I:** every hit has a number or the viewer's role inside the first 6 seconds. The three openings with no number in 30 s (Banks, NEET, plus RTE's late number) are all average or miss. Grade B (13 videos).
- **So what do we do?** Line 1 must hold either a paradox number or "you" as a character.

---

## LAYER D. SCRIPT CRAFT: why people keep watching

### Lens 13. Hook science (the hook library, ranked by evidence)

| # | Hook type | Template (Tanglish) | Evidence | Grade |
|---|---|---|---|---|
| H1 | **Guess ladder / quiz, obvious guess said and killed** | "[Big frame]-la endha [X]? [Guess 1]-aa? Illa. [Guess 2]? Illa. [Taboo or absurd answer]? Yes." | E: 143K median (6 of 53) vs 16.5K (47); 78,600 (8 of 47) holding 3.14M of 4.87M views; TOTO quiz 119K vs answer-first 1,298 (92x) vs dare 1,655 (72x) | A (gap far above noise; groups small) |
| H2 | **Interrogation loop** (same personal question asked again and again, every answer rejected) | "Un [account / wallet]-la evvalavu irukku?" x5 to 7, then a punchline that breaks the loop, then "Actually," and the fear number | E: Bank loop 167K and 110K vs "Dei" skit 3.3K and 7.3K on the same reveal (15x to 51x) | A |
| H3 | **Money offer to the second voice** | "Swetha, oru [thing]-a verum ₹[tiny]-ku oru naalaikku koduthaa, vaanguviyaa maattiyaa?" then "Thaaraalamaa" then "Adha dhaan [company] pannirukkaanga" | E: JioPC 63,900 vs the same body with a utility statement 3,554 (18x). Fails without a ₹ anchor: AI-age fantasy 1,484 | A (with ₹), fail without |
| H4 | **Two contrasting numbers about the viewer's own behaviour** | "[Same person] ₹[big]-ku [X] vaanguvaanga, aana ₹[small]-ku [Y] vaanga maattaanga. Yen theriyuma? [Obvious reason]-aa? Illa." | E: Underwear 1.1M; number-contrast openers median 55,300 (3); weakest when it becomes a ledger (#16 petrol, 15+ numbers, 5 comments) | B |
| H5 | **Self-check** | "Unga [height / job / balance] [condition]-naa, [big conclusion] easy-ya sollidalaam." | E: Height 131K, Burnout 118K; you-stake openers median 70,400 (5); fails when the list is a category (#46 loans 7,759) | B |
| H6 | **Viewer inside the system (long-form)** | "Ippo neenga [hire / pay / consume]... [list of perks or brands]... aana [what you don't know]." | E: Who Runs India 105,913; Pepsi family 197,539 | B |
| H7 | **Paradox number from this week's news (long-form)** | "[Thing] [N] varusham thothaalum, [record number] koduthu vaangirukkaanga." | E: IPL 324,218 | C (one case) |
| H8 | **Tamil star or brand roll call** | "[Star 1]... namma Thalapathy-nu ivlo perodu [year's total]-a vida, [X] just [time]-la ₹[N]." | E: GTA reel 18,400 vs record-stat opener 4,810 (3.8x, suggestive); GTA long-form 47,512 | C |
| H9 | **Pointing hook on an ABSURD object** | "Indha [ugly painting / 3 logos / 2 workers]..." | E: paintings 198K, 3 logos 119K, garbage workers 55.3K; fails on ordinary objects: newspaper 6,372, bubble wrap 6,138, soundbox 1,693 | B |
| H10 | **Dated event cold open** | "[Date]-la [place]-la [actor]-kku oru [notification] varudhu. Adhu ennanna..." | E: Modi gold reel 11,300 but 0.354% comments; RTE teaser 13,500 but 0.163% comments | B for comments, fail for reach |
| H11 | **Ending told first (founder story)** | "[Founder] [died / lost it all]... [how?]" | E: Victoria's Secret 35,100 at 83 s, best in its length tier | C |

**Hooks that fail (E):**
- "Nambuveengala?" dare as line 1: never above 6,500 (#50 6,475, #54 5,547, #65 1,655).
- The answer in line 1: #68 1,298 (lowest of 68), #57 3,554.
- "Dei" opener: never above 28,400 (4 reels: 28.4K, 9.1K, 7.3K, 3.3K).
- News or quote open: 15,900 median (6), none above 25K. Story or date open: 13,500 (5), none above 36K. Myth flip by borrowed authority ("Naanga sollala, scientists solraanga"): 8,200 (3).
- Abstract maxim (#40 "a business needs efficiency"): 10,100 views, 0 comments.
- A utility promise ("Indha video ungalukku dhaan", #49): 7,091.

**The mechanism (I, grade A):** in every repost group with a gap over 10x, the winner opens with a question the viewer answers silently in their head (a quiz, a repeated personal question, a money offer) and the loser opens with a statement or a dare. The body did not change. The first 5 to 8 seconds decide reach; everything after decides likes, comments and shares.

**Note on "nambuveengala" (E, from the user requirements):** the user used "nambuveengala?" inside the approved Sun TV long-form opening as a turn line. Rule: never as line 1 of a reel; fine as a mid-opening turn in long-form.

### Lens 14. Narrative architecture (beat maps with seconds and word counts)

#### 14.1 Reel beat map (45 s, 115 to 140 words; built from the top 10, playbook 1.3, verified on the cards)

| # | Beat | Time | Words | Job | House phrases | Real example |
|---|---|---|---|---|---|---|
| 1 | Hook line | 0 to 4 s | 10 to 18 | Familiar object + private task; the visual is written into the script | "Swetha, ...", two prices, "Indha 3 company-la..." | #2 [~0:00] the 5,000 shoe vs 400 underwear |
| 2 | Decoy + first reveal (knot 1 closes) | 4 to 9 s | 8 to 15 | Say the viewer's guess, kill it, give the answer | "[Guess]-aa? Illa,"; echo "Toilet company-aa?" | #1 [~0:05] the 3-rung ladder |
| 3 | Optional ask | 9 to 12 s | 6 to 10 | 3 s or less, with a reason, while knot 2 is open | "Idha first time kelvi padureengana" | #1 [~0:08] |
| 4 | Knot 2: hidden scale or hidden owner | 12 to 22 s | 20 to 30 | One hard number tied to a famous name | "Actually,"; "5 condom-la, oru condom" | #1 [~0:13] Durex made in Karex's factory |
| 5 | Mechanism + one analogy (knot 2 closes) | 22 to 30 s | 20 to 25 | How it works through one daily picture | "Idhoda logic rombave simple"; "Yen? Yenna..."; "CD maadhiriye" | #7 [~0:19] the wafer is like a childhood CD |
| 6 | Knot 3: objection or second twist | 30 to 36 s | 15 to 20 | Say the viewer's doubt, or flip again | "Appo...? Vaaippe illa."; "Aana inga dhaan innoru vishayame irukku" | #1 [~0:30] |
| 7 | Payoff | 36 to 41 s | 10 to 15 | Named idea, contrast number, #1 reveal, local hack or secret | "Idhukku per dhaan [X]" | #1 [~0:39] moat |
| 8 | Optional value line / feeling | 41 to 44 s | 8 to 12 | Turn it onto the viewer | gratitude, roast, "you pay" | #5 [~0:35] your parents fed you better |
| 9 | CTA | 44 to 48 s | 10 to 15 | Grows out of the payoff | "comment-la sollunga"; "andha friend-ukku share pannunga" | #2 [~0:39] the one-underwear friend |

**Measured budgets (E):** Karex 133 words / 52 s (2.56 words per second); Underwear 133 / 47 s (2.83); TOTO 202 / 76 s (2.66); Pondy 80 / 28 s (2.86); Burnout 124 / 45 s (2.76); Paintings 136 / 46 s (2.96). Pace band 2.5 to 3.0 words per second: median 70,400 (15 scripts) vs 12,900 to 16,600 for other bands. Length alone does not separate hits (hits median 45 s, middle 58 s, misses 48 s).

**Knot rhythm (E + I):** a new question every 3 to 10 s (#8 adds a rank about every 3 s; #2 runs three mini-knots in 47 s); never more than 2 knots open at once; the headline answer by about 8 s except in a countdown or a loop; past 60 s only with a re-hook about every 15 s (#7 at ~0:31 and ~0:47). Sag rule: 15 s or more with no open question loses attention (#15 theory stretch, #16 tax ledger, #26 number dump).

#### 14.2 Long-form beat map (5 to 7 minutes, about 800 to 1,050 spoken words; rebuilt from IPL, Pepsi family and Who Runs India)

Measured pace (E): IPL about 706 clean words in 5:57 (about 118 per minute, lowered by silent and garbled gaps); Who Runs India about 1,030 in 6:52 (about 150); Pepsi about 845 in 5:28 (about 155); Land about 990 in 6:21 (about 156); GTA about 155 per minute over 8:22; Banks about 140. So budget **about 145 words per minute**.

| # | Beat | Time (5:30 to 7:00 video) | Words | Job | Hit evidence (E) |
|---|---|---|---|---|---|
| 1 | Cold open: paradox number OR viewer inside the system | 0:00 to 0:15 | 30 to 40 | A private task in line 1 | IPL [0:00 to 0:13]; Who Runs India [0:01 to 0:18]; Pepsi [~0:00 to 0:09] |
| 2 | The obvious answer said for the viewer, then flipped | inside beat 1 | 8 to 12 | Kill the guess | IPL [0:04] "shut the business", then "Aanaa" [0:06] |
| 3 | Scale in a Tamil unit (cinema) | 0:15 to 0:40 | 40 to 60 | Make the number feel huge | IPL ₹13,000 cr vs ₹13,395 cr for all Indian films [0:23 to 0:34]; Pepsi Kollywood [~0:17]; GTA 7 stars [0:00] |
| 4 | The snap line | about 0:20 to 0:45 | 10 to 15 | One line that makes the viewer react | IPL winner gets only ₹20 cr [0:39]; Who Runs India "Kekkavey muttaalthanamaa" [0:22]; Pepsi "16 madangu" [~0:26] |
| 5 | Proof of the gap (optional) | 0:25 to 1:00 | vox pops | Street proof that people do not know | Who Runs India vox pops [0:26 to 1:02], then "Paatheengala?" |
| 6 | Promise + 3 to 4 question stack + device promise | 0:35 to 1:25 | 30 to 50 | Turn curiosity into chapters | Pepsi "yaaru? ennalam? epdi?" [~0:36] + "Leo movie reference" [~0:40]; Who Runs India eligibility, salary, perks, powers (~1:05) + "Tamil cine actors" (~1:20) |
| 7 | Optional signature and subscribe | 0:40 to 1:25 | 10 to 20 | Brand tag | Pepsi subscribe ~0:44; Who Runs India "Let's nuke it" ~1:25 |
| 8 | Chapters on a countable spine (3 to 8 items) | 1:00 to about 5:00 | 120 to 180 per chapter | Each chapter: open with a turn word, give 1 to 3 numbers, close with a "verum" shrink or a mini-twist | IPL revenue split 75/12/5/4/3/1% [1:03 to 2:02]; Who Runs India 8 offices at 20 to 30 s each; Pepsi Leo / Elsa / Antony |
| 9 | Re-hook every 25 to 90 s | throughout | 5 to 12 | Reset attention | IPL [2:09] SRK owns only 55%; [3:23] ticketing twist; [4:20] "periya thiruppam" |
| 10 | Held-back identity revealed at 60 to 80% | 3:30 to 4:45 | 30 to 50 | Pay the longest loop | IPL Team B held at [2:34], revealed on screen at [4:44] (80%); Pepsi father Antony Das ~4:02 (about 70 to 75%); Who Runs India: the hook's perk list is the MP's [4:01] (58%) |
| 11 | Core answer | 4:50 to 5:15 | 40 to 60 | The "why" in one line | IPL "visibility thaan money-e" [5:10] (82% in) |
| 12 | "You" payoff, bookend to the opening | last 30 s (90 to 97%) | 30 to 60 | Put the viewer inside the system | IPL "Neengalum naanume" [5:33] (93%); Who Runs India "neenga dhaan" (~6:47, 98%); Pepsi fake lesson then "diversify" [~5:45] |
| 13 | Thesis line + CTA | last 5 to 12 s | 15 to 25 | Repeatable line, then the ask | IPL "IPL is just not a cricket" [5:45], subscribe [5:49], comment [5:54] |

**What separates the long-form hits (E table, 12 talking videos):**

| Feature | IPL | Pepsi | Who Runs India | The other 9 |
|---|---|---|---|---|
| System with 5+ players and money between them | Yes | Yes | Yes | GTA partly (company, Wall Street, brands, gamers); Banks partly (3 characters); the rest no |
| Mass Tamil emotion object | Cricket, CSK | Cool drinks, KFC, Leo | Your vote, your street | Land (home dream), GTA (childhood game), Jana Nayagan (Vijay): yes; others weak |
| A character held back to 58%+ | Team B to 80% | Antony Das to about 70 to 75% | MP match at 58%, payoff at 96% | 0 of 9 hold a character that long (Land holds McDonald's only to about 31%; Kinder names the owner at 0:24) |
| News window | Mid-season | None | Election week | Gold, NEET, RTE, Jana Nayagan had pegs and missed |

- **Correction to batch 1's hypothesis (I):** batch 1 suggested "the hit answers its headline question early (GTA at 17%)". Batch 2 shows the opposite on the three biggest hits (IPL core 82%, Pepsi reveal about 70 to 75%, Who Runs India payoff 96%). Payoff position alone does not separate hits (misses land their core at 46% to 97%). **What does fit all 4 hits:** a mini-payoff every 20 to 90 s (each chapter closes a knot) PLUS one held-back character or "you" reveal near the end. **What fits the misses:** the big reveal was already spent (a Short or reel told it; Kinder named the owner at 0:24), or a long knot-free block (RTE 69 s of rules at 1:07 to 2:15; Gold's wallet stakes only at 62%). Grade C to B (12 videos).

### Lens 15. Explanation devices

| Device | Example (E) | Idea it explained |
|---|---|---|
| Cast the system as a Tamil film family | Pepsi: Varun Beverages = Leo Das [~1:21], Devyani = Elsa [~2:20], the Jaipuria father = Antony Das [~4:02] | A corporate group |
| Follow one amount through the system | Banks: ₹100 to ₹97 to ₹94, so ₹291 of digital money [3:50] | Money multiplier |
| Scale it to 100 | NEET: seats as 100: 39 government, 46 private, 15 abroad, "moonu door" [2:42 to 2:53] | Seat access |
| Follow one ticket | Jana Nayagan: ticket minus ₹24 GST, ₹55 to 70 to the producer [2:16 to 2:38] (the ₹160 is [?]) | Box-office split |
| A child-level choice analogy | Land: copy the first-ranker on your right in the exam = buy land near McDonald's [~1:19 to 1:57] | Following proven research |
| Everyday object | wafer like a childhood CD; chuck like a magnet (#7); genes as a ceiling (#5); UPI as a free mall entrance (#38); JioPC as Netflix for computers (#13); RBI as cricket umpire (Banks [2:05]); distributor as a "delivery boy" (Jana Nayagan [2:58]) | Tech and finance mechanics |
| Street price psychology | GTA: ₹10 vs ₹15 tea shops [2:24]; medium vs large popcorn [3:09]; trying a ₹500 shirt ten times vs a ₹9,500 game unseen [0:25] | Anchoring and decoy pricing |
| Idiom wordplay | #28: a camera on your head becomes "thalaiyila manna vaari" (mud on your own head) [~0:26] | Training robots to replace you |
| Cinema image | Land: the Sivaji walk, the town develops behind Rajini [~4:40]; Pepsi: Lucky Baskhar's Gold Spot [~4:37] | Land appreciation; old cola brands |
| Named local person and places | Banks: Priya in Madurai, a Coimbatore showroom, a Bangalore techie; Who Runs India: Perambur, Dharmapuri 81% vs Chennai Central 53% | Abstract flows made local |
| Three-viewpoint line | GTA [5:49 to 5:53]: for us a game release, for Wall Street an earnings event, for Rockstar a collection day | Same event, three money views |
| Fake lesson, then the real one | Pepsi [~5:45]: "eat more fast food? No", then diversify | A warm, funny close |

**Grade A** that explanation is a signature strength (consistent across long-form and reels). **So what do we do?** One picture per hard idea, from Tamil daily life or cinema, with round numbers first.

### Lens 16. Information density

| Video | Numbers per minute (E) | Result |
|---|---|---|
| IPL | about 9.6 | Hit |
| Gold | about 4.9 | Average |
| Who Runs India | about 4.9 | Hit |
| Land | about 4.9 | Average |
| Shrinkflation | about 4.3 | Miss |
| Pepsi | about 4.2 | Hit |
| Jana Nayagan | about 4.0 | Miss |
| GTA | about 3.6 | Hit |
| NEET | about 3.1 | Miss |
| Kinder | about 3.0 | Average |
| Banks | about 2.5 | Average |
| RTE | about 2.1 | Miss |

- E: density does not track performance in long-form. In reels, the two breakouts use about 3 numbers each; the "ledger" reels (#16 about 14 numbers, #14 7 numbers) got 5 comments each; #26's 20-second number run is a named sag.
- **I, the rule:** long-form can carry 4 to 10 numbers a minute IF each number sits on a countable spine and gets a comparison. Reels: 3 to 4 numbers, one contrast pair. Grade B.

### Lens 17. Retention and pacing

**Long-form re-hook phrase bank (E, with timestamps):**
- "Idhula twist ennanna" (GTA [0:16])
- "Aana ingadhaan oru mukkiyamaana kelvi" (GTA [1:15])
- "Aanaal inga iruvarukkume oru periya thiruppam irukku" (IPL [4:20])
- "ivlo neram naan sonnadhellaam onnumey illa" (Who Runs India [3:41])
- "Seri ellam okay, adhu epdi" (Pepsi [~3:57])
- "Actually kadhai innum mudiyalla" (RTE [3:46])
- "Sari ippo ellaarum ore nerathula..." (Banks [4:06])
- "Ippa yosichu paarunga" (Gold [6:35])
- "Ippodhu indha math-a Jana Nayagan-ukku apply panni paarunga" (Jana Nayagan [4:09])
- "Next" as a chapter marker (IPL [1:27], [1:37], [2:02], [2:31])
- "Sari" as a chapter opener (Gold, 4 to 5 chapters)

**Reel twist signposts (E):** "Aana inga dhaan innoru vishayame irukku", "Inga dhaan [X] ulla varaanga" (9 reels), "Ippo kadhaiya maathapora", "Idhula vera level matter ennannaa", "Aana adhula oru periya risk", "Actually," (10 reels).

**Measured re-hook spacing (E):** GTA every 25 to 60 s (the densest), Banks 45 to 90 s, Who Runs India one rung every 20 to 30 s. Sags found: RTE 1:07 to 2:15 (69 s of rules, the likely drop zone, I); Banks 7:04 to 7:48 (44 s abstract thesis before the CTA, partly [unclear]); IPL 0:50 to 1:03 (13 s undecodable, music or bridge, I).

**Pattern interrupts (E):** the third rung of a guess ladder; a loop-breaking punchline ("Account dhaan irukku", #10 [~0:21]); a second-voice reaction ("Thaaraalamaa vaangalen!", #13); a sound mimic of the UPI soundbox (#38); a comic scold ("Aiyaiyo! Magane!", #6); vox-pop cuts; inserted English news clips (#36, NEET, Gold); a meme sting ("we are from income tax department", #12); silent visual reveals (IPL Team B at 4:44).

### Lens 18. Emotion map

| Video | Beat-by-beat feelings (I, from E beats) | Ending feeling |
|---|---|---|
| Karex (#1) | curiosity (which product) to laugh (taboo third rung) to surprise (hidden maker) to tension (price hike, will they leave?) to smart (moat) | Smart and amused; homework |
| Underwear (#2) | self-recognition to embarrassment to laugh to "I know a fancy word" | Roasting a friend |
| Height (#5) | self-check to hope to shock (shorter) to gratitude | Love for parents |
| IPL | shock (paradox) to awe (cinema scale) to joke (₹20 cr) to "I didn't know" (SRK 55%) to suspense (Team B) to jolt (you pay) | Nostalgia and a little betrayal |
| Who Runs India | amused outrage (perks) to shame (vox pops "Theriyadhu pa") to curiosity ladder to indignation (MP perks) to twist (village 4 votes vs city 1) | Empowerment: "neenga dhaan" |
| Pepsi family | surprise to fan pride ("enga annano da power") to film-game fun to suspense (the father) to awe | Laugh at the fake lesson, then a lesson |
| NEET (miss) | conflict to background to comparison to unfairness | Unresolved: "you tell us" |
| Gold (average) | news to market shock to contradiction to macro lesson to late wallet fear | Reassurance: "both are right" |

- **I (grade B):** hits end on a feeling the viewer wants to pass on (pride, gratitude, "you decide", a roast). Misses end unresolved (NEET), reassured but flat (Gold, Banks), or on a song (Jana Nayagan).
- **I:** dark endings with no action cap engagement (#28 head-camera: 18,900 views, 9 comments).

### Lens 19. Persuasion principles (and honesty)

| Lever | Line (E) | Honest? |
|---|---|---|
| Authority hand-off | "Naanga sollala, scientists solraanga" (#45) | Overclaim: the study shows you are SEEN as smart, not made smart |
| Authority by report | "McKinsey report padi" (#8); "NFHS survey padi" (#5) | #5 calls old NFHS-based data new (I) |
| Contrast and anchoring | 5,000 shoe vs 400 underwear (#2); 9% of sales vs 51% of profit (#7) | Honest |
| Loss aversion | Bank locker: the bank pays at most 100x your yearly rent, "Appo balance 15,00,000 ungalukku loss dhaan" (#20 [~0:22 to 0:33]) | Honest per RBI rules (I) |
| Unity | "namma" 14 times in Kinder; "Neengalum naanume" (IPL) | Honest |
| Liking (confession) | GTA "Basically naan oru conservative spender" [2:24]; the ₹10 net centre [4:10] | Honest, personal |
| Pre-empting disbelief | "Neenga nambalanaalum adhu dhaan solren" (#20) | Honest when backed |
| Honest correction of hype | "Adhellaam illa," then not tested on humans yet (#27) | Builds trust |
| Skeptic line | "mottai adippaanga" (they will hike prices later, #13) | Builds trust |
| Hedge words | "kittathatta", "padi", "endru sonnaargal" | I: hedges make wrong numbers sound safe; most errors hide here |
| Boast | "Tamil YouTube history laye..." (Who Runs India ~1:56) | Unverifiable |

**Grade B:** levers mostly serve the truth; the overclaims (#45, #34 "world-laye India-la dhaan", #60 "prove panniyirukkaanga") are the risk. A trust line cannot rescue an overclaim.

### Lens 20. Language mix and cultural codes

- **Register (E):** Tamil grammar skeleton and Tamil verbs, English nouns for business ideas (moat, revenue, margin, supply chain, valuation). Breath-length chunks of about 6 to 12 words; long-form transcript lines run about 5.4 to 8.6 words.
- **English-root share (E, rough, plus or minus 10 points):** long-form about 30% to 44% (Who Runs India about 30 to 36%, Gold about 44%); reels 14% (Prasanna banter #25) to 65% (#46 loans list). Hits sit at 29% to 40% (Underwear about 29%, Karex about 35%, TOTO about 40%).
- **Formality (E):** long-form slips into formal endings ("solgiren", "irukkiraargal", "kodukkiraargal"), visible in IPL; reels stay colloquial ("pannikonga", "theriyuma").
- **Cultural code bank (E):** cinema (Leo, Sivaji, Lucky Baskhar, Vaaranam Aayiram, Chandramukhi stickers, 2.0, Jailer), stars (Rajini, Ajith, Vijay as "Namma Vijay anna" / "Thalapathy"), cricket (CSK as Team A, Kohli and Dhoni, the umpire), money objects (jatti, beero, nagai, pavun), places (Madurai, Coimbatore, Perambur, Dharmapuri, Karur, Pondy), TV (Neeya Naana), memes ("we are from income tax department"), idioms ("thalaiyila manna vaari").
- **Grade A:** the cinema-as-unit move is a channel signature; in the reels, GTA was the only topic where Instagram beat YouTube, and the card credits the Tamil star roll call.

### Lens 21. Persona, voice and parasocial trust

**Persona card**
- **Narrator (Prabhakaran, named host in 2026 descriptions):** the smart "anna" who is a marketer first. Three adjectives: curious, deadpan, protective. Credibility aside in reel #8: he says he did the CA / Big-4 audit job for 4.5 years (the exact line sits next to an [unclear] tag, so it is paraphrased).
- **Swetha:** the curious learner and the viewer's voice. She guesses ("Thalaivana?" #17), says yes ("Thaaraalamaa vaangalen!" #13), jokes ("Avlo dhaan, niraiya messages." #39), and once flips the role ("Theriyum." #3).
- **Prasanna:** colleague banter and money jokes (#20, #25).
- **Guests and collabs:** Breaking Money (GTA), First Selfie's Suresh (Jana Nayagan). GTA lists 4 hosts.

**Signature phrases and how they relate to hits (E)**

| Phrase | Where | Hit ingredient or brand tag? |
|---|---|---|
| "So, let's nuke it" (and "Let's Nuke It!", "so nuke joy", "...with Breaking Money") | Banks [0:39], GTA [0:45], RTE [1:06] ([unclear] line), Land [~1:16], Who Runs India [~1:25], Gold (Gemini copy only, about 1:17), Kinder "so nuke joy" [~0:29]; reel #50 | Brand tag. In 1 of 3 long-form hits (Who Runs India); absent or inaudible in IPL (whose 0:50 to 1:03 is undecodable, so it may be there) and Pepsi; present in 5 of the 9 others. Grade B |
| "Idhukku per dhaan [concept]" | #1 moat, #2 Men's Underwear Index and Conspicuous Consumption, #14, #15, #30, #45, #54; Shrinkflation "idhuku perudhaan shrinkflation" [~0:16] | Raises felt value (like rate: #2 7.19%, #15 5.37%), not reach. Only 2 of the top 10 use it |
| "[Guess]-aa? Illa," | #1, #2, #7, #21, #31 | Hit ingredient (3 of 5 in the top 10) |
| "Yen? Yenna..." | only #1 and #2 | Both top 2 (n=2) |
| "Verum" (deadpan shrink) | 13 reels; IPL 6 uses ("verum 55%" [2:13]) | Style |
| "Idhoda logic rombave simple" / "Simple-aa solren" | #2, #14; Who Runs India 3 uses; RTE [1:13] | Style: promise of simplicity before the mechanism |
| House subscribe line ("...appodhan indha maadhiriyaana business contents unga table ku varum") | Land [~5:48], Pepsi [~0:44] | Brand tag |
| "Idha first time kelvi padureengana" + follow ask | #1 [~0:08], #39, #48 | Ask with a reason |
| "Neenga nambalanaalum", "sathiyamaa kidaiyaadhu", "Vaaippe illa", "Paatheengala?" | #20; #14; #1; Who Runs India | Trust and rhythm |

**What the persona never does (E + I):** never takes a party side in speech (party names appear only in hashtags); never shames the viewer (the roast goes to "andha friend"); mocks the rich, the brands and the system, not the viewer.

**Direct address (E):** IPL almost never says "neenga" until "Neengalum naanume" [5:33], which makes it land harder; Land says "neenga" 9 times; Kinder uses "namma" 14 times (shared childhood). **I:** companion voice ("namma") for nostalgia; direct voice ("neenga") for stakes.

### Lens 22. Research method and credibility

**The 14 evidence types NukeIt puts on screen (E, `research_method.md` 1.1):** company financials (CSK FY2024 about ₹676 cr [2:41]); a revenue split of a whole system (IPL 75% from TV rights [1:03]); ownership stakes (SRK 55% [2:13]); regulator rules (CRR 3% [2:46], DICGC ₹5 lakh [6:13]); government data (RBI 880 tonnes [1:03], NFHS); named studies (Gautam Rao, Arthur Lewis, Abhijit Banerjee); consultancy and index reports (McKinsey, The Economist's Big Mac Index, Knight Frank); a historical case inside the video (PMC Bank 2019, Nestle Japan 1970s); cross-country comparisons (Bangladesh 3 months of import cover); a Tamil-scale benchmark (IPL vs all Indian films); worked arithmetic (₹100 to ₹291); ground truth (a Bangalore field trip in Jana Nayagan [4:31]; doctors asked in NEET [4:20]; vox pops); news clips; market and stock moves.

**How sources are spoken (E):** rarely. Across the 6 batch-2 long-forms only 2 spoken sources appear (Knight Frank in Land; the 1938 FD&C Act in Kinder). The rest is asserted or shown on screen ("idhudhaan" 8 times in Who Runs India). Hedge words do the trust work.

**The error log (E, playbook Appendix C plus cards):**

| Video | Error | Type |
|---|---|---|
| Gold | 26% + 25% called 51% (the video's own example uses 50%); oil called the "second largest" import; Russia's "gold" frozen | Arithmetic; ranking; wrong asset |
| Pepsi | Jubilant credited with Burger King and McDonald's; "116%" oversubscribed (about 116 times); "16 madangu" (about 34x) | Brand fact; unit; multiple |
| Banks | ₹500 cr minimum capital (now about ₹1,000 cr, verify); "NPA" for withdrawal caps; "Unity Finance Bank" | Stale rule; wrong term; name |
| GTA | ₹10,000 cr, then a [?] figure, then ₹9,500 cr; 45 lakh x ₹9,500 is at most about ₹4,275 cr; "buy TTWO" | Drift; maths; buy call |
| IPL | half of ₹9,678 cr over 10 teams is about ₹484 cr, not ₹425 cr; "0.08%" only works against league revenue | Maths; denominator |
| Jana Nayagan | satellite rights ₹55 cr at [0:54] and ₹64 cr at [5:39] | Inconsistency |
| Kinder | "launched in 2011" (2001) | Date |
| Reels | #16 central excise about 12 (about 20 to 22); #43 import bill off by about 100x; #55 "1 million" (1 billion dollars); #32 "10x" (about 5x); #46 "95% of you" is the sum of its own list; #7/#21/#68 electrostatic then electromagnetic; #19 55% youth-smoking drop unsupported | Units, multiples, overclaims |

- **I (grade A):** the hits are not better sourced than the misses (Banks is as well sourced as IPL: 12,843 vs 324,218). Research quality is a trust and risk issue, not the reach lever. The reach lever is topic and hook.
- **So what do we do?** Our research job is "find the system with a mass Tamil emotion, then find the 5 to 20 numbers that map it", and our fact-check must be stricter than NukeIt's on-screen style.

---

## LAYER E. DISTRIBUTION AND GROWTH: how it spreads

### Lens 23. Comment, share and save triggers

**Comments per view, the fair comparison (E)**

| CTA type | Example | Comments per view |
|---|---|---|
| Keyword gate | "NUKE-nu comment pannunga" (#47); "Jio" (#57, #13); "CM" (#23) | 0.72%, 0.34%, 0.28%, 0.23% |
| Ending on an unanswered contradiction | #36 "why did RBI bring gold home?" | 0.354% |
| Unanswered "why" / provocation | #29 GTA, #55 | 0.20%, 0.21% |
| Choice game or banter | #24 money game, #25 Prasanna | 0.16% |
| Local adoption question | #42 "would you book it if it came to our town?" | 0.15% |
| Personal story ask | #45 "has anyone judged you like this?" | 0.146% |
| Self-ID ask inside the hook | #8 "is your job here?" | 0.079% |
| Opinion question ("enna ninaikkireenga") | #15, #18, #31 | 0.065%, 0.028%, 0.025% |
| Roast-a-friend share | #2, #7 | 0.055%, 0.011% |
| Homework comment | #1 "name an Indian company with a moat" | 0.028% |
| Off-topic puzzle | #11 "how many 100s on the note?" | 0.006% |
| Description or next-video pointer | #3, #6, #14 | 0.005% to 0.008% |

**Long-form (E):** personal-list ask Shrinkflation "which products did you notice" 0.901% (2x the median); collectibles ask Kinder 0.634%; open forecast Jana Nayagan 0.982% (the channel's highest); binary NEET "venumaa vendaamaa" 0.871%; fan prediction IPL 0.148% (the lowest).

**Shares (E, correlation only):** unique scripts with a share CTA median 29,100 vs 15,700 (10 vs 43). Share forms: roast a specific friend (the one-underwear friend, the toilet-scrolling friend); an emotional target (parents, #5); an identity tag ("90's kids", #27); a cause (bring it to India, #39); a share ask inside the hook (#12 at [~0:06], 70.4K).

**Funnel (E):** keyword gates make comments and DM lists, not long-form views: the NUKE reels (#4 and #10: 277K views, 227 comments) fed a Banks long-form of 12,843 (23 comments) in 10 days; the CM gate fed Jana Nayagan's 8,354.

- **So what do we do?** Choose the CTA for the goal: keyword or unanswered question for comments; a named-friend share for reach; never the description.

### Lens 24. Algorithm signals (proxies only)

| Proxy | Evidence (E) | Read (I) |
|---|---|---|
| Reach beyond subscribers | IPL 324,218 = 3.7x subscribers at 1.25% likes; GTA 1.40%; Karex 2.81% vs reel median 3.11% | Low like rate on a hit = strangers watched. Long-form like % vs views Spearman -0.66 |
| Satisfaction | Underwear 7.19% likes on 1.1M | The rare hit that strangers also loved |
| Watch-time | No retention data. Payoff positions and sags only (lens 14, 17) | Proxy only |
| Session | Next-video teases (Banks, Big Mac) | Not measurable |
| Distribution floor | June grid floor about 5.5K; off-grid reels median 1,820 to 2,338; but off-grid #4 got 167K | Off-grid does not cap reach by itself |
| Platform limits | X: Instagram limits political and social-issue content for non-followers by default (research finding B.7) | Fits P4 stuck at 8.2K to 13.5K |

### Lens 25. Posting cadence and timing (when they post and why)

**Long-form (E):**
- No upload hour is stored. The same-day Instagram teaser times give an upper bound: Gold 18:04, Jana Nayagan 19:33, RTE 17:40, GTA 19:02, Banks 18:11 (first clip; the 19:31 reel's NUKE gate proves the long-form was live by then), NEET 08:18. I: long-form likely goes live in the afternoon or early evening on launch day, with the teaser after.
- Weekdays: Saturday 5, Friday 4, Thursday 2, Wednesday 1, Tuesday 1, never Sunday or Monday. Weekday does not separate hits (Fri, Sat, Wed) from misses (Fri, Fri, Sat).
- Batches, then silence. Views per day: IPL 1,965; GTA 1,900; Banks 1,284 (10 days); Who Runs India 585; Pepsi 312 (633 days).

**Reels (E):**
- Default slot 16:00 to 18:00 IST: 31 of 47 unique scripts (66%), median 19,900. Best versions by slot: morning 19,750 (4), 12:00 to 16:00 59,800 (7), after 18:00 23,200 (5).
- The old claim "16:00 to 18:00 wins" (16,100 vs 9,543 for mornings, all 68) came from re-cuts: 7 of the 11 morning posts are October variants. Corrected: **no proven best hour.** Grade C.
- Weekday (best versions): weekend 51,650 (12) vs weekdays 21,100 (35); 7 of the top 15 went out Sat or Sun; Monday 12,900 (5), no top-15 reel. Grade C (small cells, topic confounded).
- Cadence: May 12 reels / 12 days, unique median 35,100; June 20 reels, 18,900; 54-day gap (2 Aug to 25 Sep); October 24 reels, 16 re-cuts, median 3,999.

**The "why then" logic (I, from lens 7):** they post on the state's mood (election week, IPL season, a war-and-inflation month, a release eve), not on a fixed calendar. Our Tamil peg calendar (research_method 4.5, I): Pongal releases (Jan), IPL season (Mar to May) and auction (Dec), elections, Purattasi (mid-Sep to mid-Oct), Deepavali and Dhanteras (Nov), muhurtham season, pilgrimage season, Chennai rains (Oct to Dec), IT appraisals (Oct), RBI meetings.

- **Verdict:** slot habit matters a little (consistency); the exact hour and day are not proven. Timing relative to the EVENT matters a lot.

### Lens 26. Format portfolio and the cross-format flywheel

| Format | Count | Median | Best | Job (I) |
|---|---|---|---|---|
| YouTube Shorts | 154 | 60,000 | 2.6M (ad breakdown) | Reach engine and lab |
| Instagram reels | 68 (47 unique) | 12,350 (21,100 unique) | 1.7M | Shareable, taboo and personal ideas |
| YouTube long-form | 13 | 14,033 | 324,218 | Trust and depth; the weakest converter |

**Same script, two platforms (E, 41 matched pairs):** median IG/YT ratio 0.36; Instagram won 9 of 41. Instagram wins: Underwear 6.8x, Bank 3.5x, Height 2.7x, Karex 1.8x, GTA 1.7x. YouTube wins: Campa (IG 0.05x), Gift (0.06x), Big Mac (0.10x), plastic notes (0.11x), newspaper (0.11x).
- **I (grade B):** Instagram rewards line 1 about the viewer's own body, money or a taboo (things you send). YouTube Shorts rewards "Why X?" curiosity about a brand or object (things you search or browse).
- **Flywheel (I):** Shorts prove a world matters; reels build the share and comment habit; long-form only wins when the topic is too big for 60 seconds. Today the flywheel leaks: reels and Shorts often spend the long-form's reveal.

### Lens 27. Experimentation and A/B behaviour

| Test | Versions (views) | What changed | Gap | Verdict (E + I) |
|---|---|---|---|---|
| TOTO | 28,400 / 1,298 / 1,655 / 119,000 | Quiz vs answer-first vs dare vs clean quiz | 72x to 92x | Signal: hook form decides |
| Bank | loop 167K and 110K vs skit 3.3K and 7.3K vs cold open 6,475 | Format | 15x to 51x | Signal |
| JioPC | 3,554 / 63,900 | Utility statement vs Swetha ₹11 offer | 18x | Signal |
| AI age | 1,484 / 1,675 / 3,089 / 19,900 | Swetha fantasy, then early follow ask removed | 6.4x last step | Borderline; two things changed |
| UPI | 1,946 / 1,693 / 10,700 | Nothing between v1 and v3 | 5.5x, same words | The noise floor |
| Dress | 1,465 / 2,731 / 8,200 | Hook, twist line, ask position | 1.9x, 3.0x | Noise; several changes at once |
| Bank skit twins | 3,269 / 7,323 | Nothing | 2.2x | Noise |

- **Grade A:** NukeIt does test hooks, and the big gaps are real. **Weakness (E):** several tests changed 2 or 3 things at once (AI age, Dress), and the losing variants stayed public (16 of October's 24 posts), dragging the month's median to 3,999.
- **Rule:** one change per test; only gaps over about 5x count; prefer 10x before calling it a script effect.

### Lens 28. Growth stage and trajectory

- E: 87.6K YouTube subscribers; 20.6K Instagram followers (68 of 156 posts in the data, nothing before 11 May 2026); the long-form median is 16% of subscribers; Shorts 68%.
- **Eras (E):**
  1. 2025: "Nuke Marketing", evergreen brand stories, Friday or Saturday weekly long-form for a month (Jun to Jul), Shorts heavy on marketing tricks (oldest 17 Shorts median 150,000).
  2. Gap: 270 days with no long-form; 29 Shorts, median 42,000.
  3. 2026: "Nuke It", news-pegged system maps, Swetha on screen, reels from May, two long-form hits in 3 weeks (Apr to May), then policy misses (Jul to Aug), then GTA and Banks.
- **Next-stage risk (I):** the channel drifted from its winning lanes (ad breakdowns, marketing tricks, system maps) toward policy and re-cuts. Grade B.

---

## LAYER F. BUSINESS, RISK AND REPLICATION

### Lens 29. Monetisation and sponsor integration

- **E:** no paid sponsor in any of the 68 reels or 12 long-form transcripts. Pepsi's description opens "This video is not a PROMOTION - Just a business case study!!!". Shrinkflation's description lists a brand-enquiry email. Two creator collabs: Breaking Money (GTA: an investor segment at 7:18 to 8:12 with a stock buy call and a double subscribe) and First Selfie (Jana Nayagan).
- **I:** the visible business is audience building and collab reach; no sponsor template can be decoded from NukeIt itself. If one is added, the framework's template (sponsor right after the first payoff, themed to the topic, labelled, with an open loop paid later) comes from Epaphra and Think School, not NukeIt (X to this channel).

### Lens 30a. Risk register

| Risk | Line / where (E) | Severity 1-5 | Fix |
|---|---|---|---|
| Stock buy call | GTA "Go to NASDAQ and buy TTWO" [7:31], via apps [8:04] | 5 | X: SEBI's 29 Jan 2025 circular bars unregistered advice. Explain how it works; add "not investment advice"; never name a stock to buy |
| Arithmetic and unit errors | Gold 51%, Pepsi 16x, GTA drift, #43 100x | 4 | Claim log; recompute every multiple |
| Overclaims | #45 "makes you smart"; #34 "world-laye India-la dhaan"; #60 "proved" | 3 | Hook must not claim more than the body proves |
| Old data called new | #5 NFHS (I) | 2 | Put the year on screen |
| Sensitive content without care | #18 opens and ends on the founder's suicide, no care line (E: none in transcript) | 3 | Add a care line or choose another frame |
| Tag riding | IPL carries "tn politics", "tvk vijay"; Jana Nayagan's tags include "jantar mantar" | 2 | Use relevant tags only |
| Politics reach limits | NEET, RTE, freebies reels stuck under 25K | 2 | Keep politics as structure, both sides; expect low reach |
| Forecasts | Jana Nayagan ₹1,000 cr; the film ended about ₹325 cr | 3 | Explain the system, leave the outcome open |

### Lens 30b. Replicable vs personality-dependent

| Tactic | Tag | Why / what to use instead |
|---|---|---|
| Killed-guess ladder in 8 s | R | Pure script craft |
| Interrogation loop for a fear fact | R | Pure script craft |
| ₹-anchored offer to a second voice | R | Any second voice |
| Two contrasting prices about the viewer | R | Script craft |
| Self-check hook and identity countdown | R | Needs the audience's biggest group as #1 |
| Follow ₹100 through the system; scale to 100 | R | Arithmetic |
| Countable spine and held-back character | R | Structure |
| Tamil cinema as the unit of scale; film-family mapping | A | Needs real cinema fluency and factual accuracy |
| "Idhukku per dhaan" named idea | R | |
| Keyword gate, unanswered-question ending, named-friend share | R | |
| Vox pops and field checks | A | Needs a phone, a street, a day |
| Swetha / Prasanna chemistry | A | Our version: Prabha and Swetha (user rule) |
| Nostalgia confession (net centre, tea shop) | A | Must be our own true story |
| Founder's CA / audit credibility aside | P | Use our own real credential or none |
| Breaking Money style collab | A | Needs a partner channel |
| Account's follower floor (about 5.5K per grid post) | P | Must be earned |
| "Tamil YouTube history laye" boast | P | Avoid unless provable |

**Replicability score (framework 7.5):** 17 tactics in the table: R = 9, A = 5, P = 3. Score = (9 x 2 + 5 x 1) / (2 x 17) = 23 / 34 = **68%**. I: about two thirds of NukeIt's edge is copyable craft.

---

## 1. The 12-seat panel review (one challenge each)

| Seat | Challenge to this decode |
|---|---|
| YouTube growth strategist | "Without CTR and retention, you cannot say whether long-form misses fail on the click or the watch. Pull Studio data or keep every long-form claim at B or C." |
| Instagram native | "The 16:00 slot and weekend effects are confounded by Trial Reels; test the same script on two slots before claiming anything." |
| TV producer | "The 13-second dead zone in IPL (0:50 to 1:03) and the 44 s thesis block in Banks are act breaks with no re-hook. Every 60 to 90 s needs a turn." |
| News editor | "Your 'post before the event' rule rests on 2 hits. Add the peg log with dated sources before treating it as law." |
| Ad creative director | "The single-minded proposition is 'who makes money from this'. Ad breakdowns, the purest form of it, are abandoned. That is the biggest strategic leak." |
| Behavioural psychologist | "The killed guess works because the viewer commits to a guess privately and the reveal punishes it. Keep the guess real, or it becomes a trick viewers resent." |
| Storyteller | "The hits all have a character the viewer meets late. Write the cast list before the outline." |
| Teacher | "The Leo mapping and the exam-topper analogy pass the 10-year-old test; the NEET 30-second run-on line (3:17 to 3:47) does not." |
| Data analyst | "Two unique-script counts (47 and 53) and four tier rules existed. You fixed the tiers; keep reporting group sizes and the 5x noise floor on every claim." |
| Cultural anthropologist | "'Namma Vijay anna' and 'Thalapathy' are not interchangeable; the fan word signals insider status. Use the fans' word." |
| Business analyst | "No sponsor means the channel's money model is unknown. Collabs with a finance channel pushed a buy call into the script: a business choice with legal cost." |
| Lawyer | "The buy call, the suicide story and tag riding are the three items that can hurt the channel. They go in every pre-shoot check." |

---

## 2. Scorecard (framework section 7; scores are I, each with an evidence line)

| Lens | Score 0-4 | Evidence | Grade |
|---|---|---|---|
| 1 Audience job | 3 | Share targets and comment asks show one clear viewer | B |
| 2 Positioning | 3 | "Who makes money" spine; rebrand to Nuke It | B |
| 3 Moat | 2 | Cast and lens copyable; follower floor not | B |
| 4 Competition | 1 | No competitor data | C |
| 5 Sources | 3 | Season, election, release, data, mood pegs | B |
| 6 Pillars | 3 | P2/P3 floor about 38K; P4 12,900, P5 10,700 | A |
| 7 Timing | 3 | -1 day hits; +4 day news misses; mood pegs | B |
| 8 Validation | 2 | Big Shorts did not predict long-form | B |
| 9 Angle | 4 | System maps 106K to 324K vs debates 4K to 6K | A |
| 10 Series | 2 | Teases exist, no sequels made | C |
| 11 Titles | 3 | Statement 17,903 vs question 8,354; Shorts "Why" 121,500 | B |
| 12 First 30 s | 3 | Hits have a number or "you" in 6 s | B |
| 13 Hook | 4 | 143K vs 16.5K; TOTO 92x; Jio 18x | A |
| 14 Architecture | 3 | Held-back character in 3/3 hits | B |
| 15 Explanation | 4 | Leo family, ₹100 to ₹291, exam topper | A |
| 16 Density | 2 | Ledgers kill reel comments; LF density does not track | B |
| 17 Retention | 3 | Re-hook bank; sags found in misses | B |
| 18 Emotion | 3 | Hits end on a passable feeling | B |
| 19 Persuasion | 2 | Honest levers, several overclaims | B |
| 20 Language and culture | 4 | Cinema as unit; Tanglish register | A |
| 21 Persona | 3 | Stable narrator plus a working second voice | B |
| 22 Research | 2 | 14 evidence types; 15+ logged errors; rare spoken sources | A |
| 23 CTA | 3 | Keyword gates up to 0.72%; pointers 0.005% | B |
| 24 Algorithm fit | 2 | Proxy only | C |
| 25 Cadence | 1 | Bursts and gaps; re-cut floods | B |
| 26 Portfolio | 3 | Shorts 60K engine; platform flips | B |
| 27 Experiments | 2 | Big valid tests, but multi-change tests and public losers | A |
| 28 Growth | 2 | Drift away from winning lanes | B |
| 29 Monetisation | 1 | No sponsors; collab risk | B |
| 30 Risk / replication | 2 | Buy call; 68% replicable | A |

**Strategy Strength Index (weights from the framework):** A 9/16 x 15 = 8.4; B 17/24 x 25 = 17.7; C 6/8 x 15 = 11.3; D 30/40 x 25 = 18.8; E 13/24 x 12 = 6.5; F 3/8 x 8 = 3.0. **Total about 66 of 100.** Use it to compare channels and track change, not as proof of quality.

---

## 3. What makes a hit vs a miss (the numbers in one place)

| Factor | Hits | Misses | Gap | Grade |
|---|---|---|---|---|
| Long-form topic type | System map of a mass-emotion world: median 197,539 (3) | Policy debate median 5,056 (2); single trick 14,826 (3) | about 13x to 39x | A |
| Reel hook | Guess-flip median 78,600 (8); killed guess 143K (6 of 53) | News open 15,900 (6); story / date 13,500 (5); myth by authority 8,200 (3) | 5x to 9x | A |
| Same body, different hook | Quiz 119K; loop 167K; offer 63.9K | Answer-first 1,298; skit 3,269; utility 3,554 | 18x to 92x | A |
| Reel format | Skit 51,050 (12) | Non-skit 18,400 (35) | 2.8x | B |
| Reel pillar | P2 38,150; P3 38,200; P1 33,000 | P4 12,900; P5 10,700 | about 3x | A |
| Reel pace | 2.5 to 3.0 words per second: 70,400 (15) | other bands 12,900 to 16,600 | about 4x to 5x | B |
| Long-form held-back character | 3 of 3 hits | 0 of 9 others | | B |
| Peg timing | -1 day before a mass event: 105,913; 112,000 | +4 days: 11,300 to 21,100; +33 days: 8,820; forecast: 8,354 | | B |
| Short spent the reveal first | 0 of 3 long-form hits | Shrinkflation, Kinder, Jana Nayagan, Banks | | B |
| Like rate | LF hits 1.25% to 3.97%; reel hits 2.81% median | LF misses 4.2% to 5.7%; reel misses 3.47% | reach vs fans | A |
| Comment rate | LF hits 0.148% to 0.276% | Debates 0.871% to 0.982% | debates win comments | A |
| Cadence | May: 1 unique script a day, 35,100 | October: 16 re-cuts, 3,999 | | C |
| Signature line, CTA style, ending style, length | appear in hits and misses alike | | none | B (no effect) |

---

## 4. Three fully annotated example scripts

Format of each table: time, what the line does (paraphrased in English), the house phrase quoted (short), how many knots are open after it, and the viewer's silent thought. Full lines can be read in the transcripts at the timestamps given.

### 4.1 Reel #1, Karex condom moat (DY4a2CzPWzz): 1.7M views, 52 s, 133 words, 2.56 words per second, Swetha skit

**Why this example:** the channel's biggest reel; the cleanest killed-guess ladder.

| Time | Function | House phrase (quoted) | Knots open | Viewer's silent thought | Visual (I) |
|---|---|---|---|---|---|
| [~0:00] | Hook frame to Swetha: whether war or inflation comes, one product's demand never falls (paraphrased only; the line carries an [unclear] tag) | (not quoted) | 1 (which product?) | "Rice? Medicine? Petrol?" | Narrator and Swetha |
| [~0:05] | Decoy 1, killed | "Petrol? Illa." | 1 | "Okay, then alcohol" | Petrol pump cut |
| [~0:06] | Decoy 2, killed | "Alcohol? Illa." | 1 | "Then what?" | |
| [~0:07] | Taboo third rung, knot 1 closes on a laugh; knot 2 (why?) opens silently | "Condom? Yes." | 1 (why condoms?) | laughs, embarrassed | Swetha's reaction |
| [~0:08] | Follow ask, 3 s, with a reason, inside the open knot | "Idha first time kelvi padureengana" | 1 | "I did not know this" | |
| [~0:13] | Knot 2 answer: hidden maker. 1 in 5 condoms in the world is made by one Malaysian company | "5 condom-la, oru condom" | 0, then a new one (so what?) | "Never heard of Karex" | Logo |
| [~0:17] | Famous brand, unknown maker: Durex and Lifestyles, 200+ products from its factory | (paraphrased) | 1 | "Durex is not Durex?" | Brand packs |
| [~0:24] | The test: the war hit supply chains, so Karex raised prices | (paraphrased) | 1 (will buyers leave?) | "They will switch supplier" | News frame |
| [~0:30] | Knot 3: the viewer's objection, said aloud, killed in one word | "Appo... poga maattaangala? Vaaippe illa." | 1 | "Why not?" | |
| [~0:34] | Self Q and A closes knot 3: nobody matches the quality | "Yen? Yenna" | 0 | "So they are stuck" | |
| [~0:39] | Payoff: the named idea | "Idhukku per dhaan moat-nu solluvaanga." | 0 | "I know a Buffett word now" | Text on screen: MOAT |
| [~0:41] | Authority (Buffett line is partly [unclear], paraphrased) | | 0 | | Buffett photo |
| [~0:48] | Homework CTA: name an Indian company with a moat | (paraphrased) | 0 | "Asian Paints? Amul?" | |

**Beat annotations**
- The "neck" (the one thing that makes it work): two sensible guesses, then a taboo yes, all inside 8 seconds. The joke is the word itself; nobody has to explain it.
- Knot rhythm: a new question at about 0, 7, 13, 24, 30 s; never more than 1 open at a time.
- Numbers: about 3 (1 in 5, 200+, a price rise with no figure).
- Ending: smart and amused. CTA is homework, which gave 469 comments but only 0.028% per view; a keyword gate would have earned more comments, a named-friend share more reach (I).
- What we improve: name the source for "1 in 5"; give the price rise a number; end with a share line ("andha friend-ukku...") because the like rate (2.81%) says strangers watched.

### 4.2 Reel #7, TOTO toilet AI winner (DeEbQVWDbiI): 119,000 views, 76 s, 202 words, 2.66 words per second, solo quiz

**Why this example:** the same body was posted 4 times; only the hook changed. It is the channel's cleanest proof of what the first 6 seconds do.

**The A/B (E):** #21 "Dei" quiz 28,400 (Sat 20:16) → #68 answer-first 1,298 (Sun 09:31) → #65 "nambuveengalaa?" dare 1,655 (Sun 12:01) → #7 clean quiz 119,000 (Sun 16:01). Quiz vs answer-first 92x; quiz vs dare 72x.

| Time | Function | House phrase (quoted) | Knots open | Viewer's silent thought |
|---|---|---|---|---|
| [~0:00] | Visible quiz: which of these 3 companies earned most from AI? (3 logos on screen, I) | "Indha 3 company-la endha company" | 1 | "NVIDIA, obviously" |
| [~0:03] | Decoy said for the viewer, killed; absurd answer | "NVIDIA-vaa? Illa, oru toilet company." | 1 (how?) | "What?!" |
| [~0:05] | Disbelief echo: the viewer's own reaction voiced | "Toilet company-aa?" | 1 | "Yes, that" |
| [~0:06] | Delay device: subscribe ask while "how?" is open | "Adhukku munnaadi" | 1 | waits |
| [~0:12] | Who: TOTO, Japanese toilet ceramics, about 100 years (line partly [unclear], paraphrased) | | 1 | "Still, how?" |
| [~0:19] | Problem through a childhood analogy: chips start as a wafer like an old CD that must not move at all | "CD maadhiriye irukkum" | 2 (what holds it?) | "I remember CDs" |
| [~0:31] | Re-hook 1: hero's entry | "Inga dhaan TOTO company ulla varaanga." | 1 | "Here it comes" |
| [~0:34] | Mechanism with analogy 2: an electrostatic chuck grips the wafer like a magnet | "oru magnet maadhiri" | 0 | "Clever" |
| [~0:47] | Re-hook 2: second twist | "Aana inga dhaan innoru vishayame irukku." | 1 | "More?" |
| [~0:50] | Payoff, contrast pair: the chuck is only 9% of sales but 51% of profit (the transcript says "electromagnetic" here; the right word is electrostatic) | "just 9% dhaan... profit 51%" | 0 | "Wow" |
| [~0:56] | Thesis restated: in the AI era a toilet company out-earns tech companies | | 0 | |
| [~1:05] | Callback roast share: send it to the friend who scrolls reels on the toilet | "andha friend-kku indha video-va share pannu" | 0 | thinks of the friend |

**Beat annotations**
- The neck: a named decoy (NVIDIA) the viewer really would pick, killed in the same breath. The answer-first version (#68) said "not any tech company you're thinking of, a toilet company" before the viewer could guess: 1,298 views.
- Surviving 76 s: two explicit re-hooks at about 31 s and 47 s, so no stretch runs past about 15 s without a new question.
- Two analogies from the viewer's own childhood and home (CD, magnet).
- The ending calls back to the hook object (toilet), which turns a business fact into a roast.
- What we improve: fix "electromagnetic" to "electrostatic"; source the 9% / 51% split; drop the subscribe ask between "how?" and the answer (the AI-age test suggests an ask inside the knot costs reach, grade C).

### 4.3 Long-form, IPL Is NOT Cricket (twjVzCNhnME): 324,218 views, 5:57, about 706 clean words, real speech timestamps

**Why this example:** the channel's biggest long-form (23.1x median), and a pure system map with no personal story.

| Time | Beat | What happens (paraphrased) | House phrase (quoted) | Job | Knots open |
|---|---|---|---|---|---|
| [0:00] | Cold open, question | What happens to a business that loses for 17 years straight? | "17 varushamaa thodarndhu thotrukkonde" | Private task | 1 |
| [0:04] | Obvious answer for the viewer | They would shut it down | "Kandippaa andha business-a izhuthu moodiruvaanga" | Decoy | 1 |
| [0:06] | Flip: paradox number | Yet in IPL such a team was sold for ₹16,660 crore | "Aanaa idhuve IPL-la" | Kill the guess | 1 (why?) |
| [0:13] | Record claim | The biggest deal in Indian sports history | "biggest deal" | Stakes | 1 |
| [0:23 to 0:34] | Scale in cinema terms | IPL earns about ₹13,000 cr; all 1,500 Indian films of 2025 made ₹13,395 cr | "13,395 crores" | Tamil unit | 1 |
| [0:39] | Snap | The champion gets only ₹20 cr (the line carries a [?], paraphrased) | | Reaction | 2 (where is the money?) |
| [0:50 to 1:03] | Undecodable gap (all [unclear]) | Probably music or a bridge (I) | | | |
| [1:03 to 2:02] | Chapter 1, countable spine | 75% from TV rights (₹9,678 cr), half to BCCI, half split across 10 teams; 12% team sponsors; 5% central sponsors; 4% title; 3% tickets; 1% merchandise | "Verum TV-oda broadcast rights"; "Next" | Map the money | 2 |
| [1:23] | Mini-payoff | Every team gets ₹425 cr whether it wins or loses | "thothaalum sari, jeyichaalum sari" | Close a knot | 2 |
| [2:09] | Re-hook: myth fix | You think SRK owns KKR; he owns only 55% | "Aanaal avar verum 55%-a thaan" | Reset | 2 |
| [2:34] | Held-back character opened | Compare Team A (CSK) and Team B; Team B will be named last | "team B naan last-aa solgiren" | Longest loop | 3 |
| [2:41 to 3:20] | Chapter: Team A worked example | CSK about ₹676 cr: 63% from BCCI, about ₹100 cr jersey, about ₹150 cr tickets and merchandise | "kittathatta 676 crores" | Proof | 3 |
| [3:23] | Re-hook | The ticketing twist: 80% to the home team, 20% to BCCI | "ticketing-la irukka twist-e" | Reset | 3 |
| [3:56 to 4:16] | Team B numbers | Similar profit, only a 3% gap | "3%-nu thaan gap" | Build | 3 |
| [4:20] | Twist signpost | Here's the big turn | "periya thiruppam" | Reset | 3 |
| [4:32 to 4:40] | Callback to the hook | Still sold in March 2026 for ₹16,660 cr; repeats "biggest deal" | "biggest deal" | Close knot 1 | 2 |
| [4:44] | Reveal | "And this team is none other than..." then silence: revealed on screen (RCB) at 80% | "indha team vera yaarume illa" | Pay the longest loop | 1 |
| [4:51 to 5:10] | Core answer | The value is two names, Kohli and Dhoni; prize money is a tiny share; visibility is the money | "visibility thaan money-e" | The why | 1 |
| [5:12 to 5:30] | System widens | ₹13,000 cr direct, ₹50,000 cr in society; brands pay for it... and who pays the brands? | "yaar kaasu kodukkiraargal" | Final knot | 1 |
| [5:33] | "You" payoff (93%) | You and I | "Neengalum naanume" | Viewer inside | 0 |
| [5:34 to 5:43] | Emotional landing | We grew up with cricket as an emotion; between game and emotion sits a corporate structure | "Oru emotion-aave" | Feeling | 0 |
| [5:45] | Thesis line | IPL is not just cricket | "So IPL is just not a cricket" | Repeatable line | 0 |
| [5:49 to 5:57] | CTA | Subscribe for business breakdowns; comment who will win this IPL | "comment-il sollungal" | Ask | 0 |

**Beat annotations**
- The neck: a paradox number in the first 13 seconds, then one character (Team B) held back from 2:34 to 4:44, then the turn onto the viewer at 5:33.
- Chapters: about 60 s, 30 s, 85 s, 50 s, 20 s, 30 s; a re-hook every 30 to 90 s.
- Numbers: about 57 digit tokens (about 9.6 a minute), all on a countable spine, each with a comparison.
- Direct address is almost absent until "Neengalum naanume", which makes the turn land.
- What we improve: fix the maths (half of ₹9,678 cr over 10 teams is about ₹484 cr, not ₹425 cr); say "agreed" for the RCB deal; replace the fan prediction CTA (0.148% comments, the channel's lowest) with a personal-stake question; drop the political tags.

---

## 5. The 20 most important replicable rules (ranked by evidence strength and size of effect)

| # | Rule | Evidence (E) | Grade |
|---|---|---|---|
| 1 | **Line 1 hands the viewer a private task** (guess, self-check, ₹ offer, paradox). Never answer it or dare them in line 1. | Same body: quiz 119K vs answer-first 1,298 (92x) vs dare 1,655 (72x); Jio offer 63.9K vs utility 3,554 (18x); loop 167K vs skit 3,269 (51x) | A |
| 2 | **Say the obvious guess out loud and kill it by about 8 s** in the form "[Guess]-aa? Illa,". | 143K median (6 of 53) vs 16.5K; guess-flip 78,600 (8 of 47) | A |
| 3 | **Long-form = a system with 5+ players and money moving, on a mass Tamil emotion object.** | 3 system maps = 81% of long-form views; policy 4,024 to 6,088 | A |
| 4 | **Policy and debate topics earn comments, not reach.** Never put them in the strongest slot. | P4 reels 12,900; Shorts policy 20,000; NEET 0.871% and Jana Nayagan 0.982% comments on 6K to 8K views | A |
| 5 | **Test hooks with one change per test; trust only gaps over 5x (prefer 10x).** Do not publish the losers. | Same words 1.9K vs 10.7K (5.5x); identical twins 2.2x; October median 3,999 with 16 re-cuts | A |
| 6 | **Recalculate every number; one number per claim; no buy calls; ladder every rumour.** | 15+ logged errors; GTA "buy TTWO"; all 11 of our reel ideas came back "fix" | A (risk) |
| 7 | **One-trick ideas stay short; a long-form needs a layer the Short cannot carry.** Never let the Short or teaser spend the long-form's reveal. | Shrinkflation 1.1M vs 10,438; Kinder 786K vs 14,826; Jana Nayagan 305K vs 8,354; Banks reels 167K vs 12,843 | B |
| 8 | **Cast the system as characters and hold one back to 60 to 80%.** | 3 of 3 long-form hits, 0 of 9 others | B |
| 9 | **Measure money in Tamil cinema** (or a Tamil star roll call). | IPL vs ₹13,395 cr of film box office; Pepsi vs Kollywood; GTA roll call reel 18.4K vs Hollywood opener 4,810 | B |
| 10 | **Put the viewer inside the system at the open and call back at the end** ("you pay", "you decide"). | Who Runs India 105,913; Pepsi 197,539; IPL "Neengalum naanume" [5:33] | B |
| 11 | **Time it to the event: just before a mass event; raw news within days; otherwise reframe as a timeless law; never forecast an outcome.** | -1 day: 105,913 and 112K; +4 days: 11.3K to 21.1K; +33 days: 8,820; Karex +36 days framed timeless 1.7M; forecast 8,354 | B |
| 12 | **The money offer needs a rupee anchor that makes "yes" feel too good.** | ₹11 a day 63.9K vs age-reversal fantasy 1,484 | B |
| 13 | **Two-voice skit where the second voice guesses, objects or says yes.** No empty "Swetha," and no "Dei" opener. | Skit 51,050 vs 18,400; P1 skit 1.1M vs 11.8K; empty Swetha 1,484 to 1,675; "Dei" never above 28.4K | B |
| 14 | **A knot every 3 to 10 s in reels, a re-hook every 25 to 90 s in long-form; never 15 s (reel) or 60 s (long-form) without an open question.** | #15, #16, #26 sags; RTE's 69 s rules block; GTA's 25 to 60 s re-hooks | B |
| 15 | **3 to 4 numbers per reel with one contrast pair; in long-form, numbers only on a countable spine.** | Breakouts about 3 numbers; ledger reels 5 comments each | B |
| 16 | **Answer the hook's exact question, in the hook's own unit, inside the video.** | #31 broke "last-aa solren" (15.7K); #19 never answered; #12 promised 8, spoke 4 | B |
| 17 | **Choose the CTA for the goal:** keyword gate or unanswered contradiction for comments; named-friend share for reach; never the description. | Gates 0.23% to 0.72%; #36 0.354%; share CTA 29,100 vs 15,700; description 0.005% | B |
| 18 | **Write the platform-first version:** Instagram line 1 about your body, money or a taboo; Shorts title "Why [object / brand] [does odd thing]?". | IG/YT median 0.36; Underwear IG 6.8x; Campa YT 20x; Shorts "Why" 121,500 vs 53,000 | B |
| 19 | **Long-form titles are statements naming a mass object plus a rupee number or a hidden controller.** | Statement 17,903 (8) vs question 8,354 (5) | B |
| 20 | **No ask between the knot and its answer; any follow ask is 3 s or less, with a reason, after the first reveal.** | AI-age 6.4x after removing the ask (borderline); Karex's ask sits after the reveal | C |

---

## 6. What is replicable vs personality-dependent (summary)

- **Copy (R):** rules 1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20. These are writing and research craft.
- **Adapt (A):** rule 9 (our own cinema fluency, facts checked), rule 13 (our cast: Prabha and Swetha, per the user), vox pops, nostalgia confessions (our true stories only), collabs.
- **Skip (P):** the founder's CA credential aside, the account's follower floor, the "Tamil YouTube history laye" boast, Breaking Money's investor segment format.

---

## 7. The founder's mindset (how they choose, decoded)

- **E:** every hit and most Shorts winners ask one question: who makes money here, and how are they nudging you? The early Shorts lane was marketing tricks and ad breakdowns.
- **I:** the founder thinks like a marketer, not an economist. He starts from an object or brand the viewer touches, then follows the money. When the channel drifts into economist topics (policy, macro, foreign institutions), reach falls.
- **I:** the founder trusts mood over headlines: May 2026 was a war-and-inflation month and both breakouts sold "what survives a crisis" and "what men cut first in a crisis".
- **So what do we do?** For every new topic, ask the founder's question first. If there is no object, no brand and no money flow, it is not a NukeIt topic.

---

## 8. The five review rounds run on this decode (change log)

| Round | Role | Changes made |
|---|---|---|
| R1 | Builder | Filled all 30 lenses; added the 3 annotated scripts; added the scorecard and the hit/miss table |
| R2 | Skeptic | Unified 4 different tier rules into one; reported both unique-script counts (47 and 53); marked all Shorts-order claims as I; recounted the replicability table |
| R3 | Rival strategist | Withdrew batch 1's "hits answer early" hypothesis (IPL 82%, Pepsi about 70 to 75%, Who Runs India 96%) and replaced it with "mini-payoffs plus one held-back character"; downgraded the 16:00 slot and weekend claims to C; noted IPL's undecodable 0:50 to 1:03 may hide the signature line |
| R4 | Replicator | Added word budgets per beat (reel and long-form), measured words per minute, a house phrase per beat and a fill-in template per hook |
| R5 | Teacher | Added "In one line" and "So what do we do?" to the key lenses; removed jargon from the rules; checked for dashes and emojis |

Note (I): these rounds were run inside this single analysis step. The skill-building steps should run their own 5 rounds on the deliverables.

---

## 9. Gaps (what this decode cannot know, and how to close it)

| Gap | Lenses hit | How to close |
|---|---|---|
| No long-form upload hour; no Shorts dates | 8, 25, 26 | Re-pull with yt-dlp `timestamp` |
| No CTR, retention, traffic source | 12, 17, 24 | Founder's YouTube Studio only |
| No shares, saves, reach split on Instagram | 23, 24, 27 | Instagram Insights |
| No comment text, no thumbnails | 1, 11, 23 | Pull top comments and thumbnails per video |
| Reel view conflicts with live play counts (DeVzpMBjIRS 110K vs 25.3K; DeEbQVWDbiI 119K vs 51.6K; DZxALKivVOH 198K vs 115K) | all reel tables | Re-pull; until then use the TSV numbers (as all docs do) |
| Only 68 of 156 Instagram posts; nothing before 11 May 2026; the 263K hiring reel missing | 6, 28 | Pull the full account |
| Peg dates for NEET protests, RTE record, GTA pre-orders, several reels | 7 | A dated peg log with sources |
| Competitor data | 4 | Decode the 6 peer accounts already scraped |
| Video age uncontrolled (Banks 10 days, Pepsi 633 days) | all LF tables | Views at day 7 and day 30 for new uploads |
| Reel timestamps are estimates; IPL 0:50 to 1:03 and several reel openings are [unclear] | 13, 14 | Real speech timestamps; check the video for #4, #58 |
| Two unique-script counts (47 vs 53) | 6, 13 | Agree one repost grouping in `reel_labels.tsv` |

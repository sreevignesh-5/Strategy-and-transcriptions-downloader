# NukeIt reels: channel decode, Instagram rules and news hooks (20 Oct 2026)

This is the readable copy of 3 sections of the reels research workflow that ran in chat 3 on 20 Oct 2026 (23 agents).
The machine copy is `reels_workflow_full_result_2026-10-20.json` in this folder (keys `reelAnalysis`, `igTrends`, `nowTrends`).
These 3 sections are NOT in `reels_topic_research_and_factcheck.json`.

**The Apify datasets (apify/instagram-reel-scraper, 20 Oct 2026) were not saved; this is the only record.**

## How to use this file

- **Part A (channel decode):** read it before writing or pitching any reel. It says what wins, what fails, and which topics are already used.
- **Part B (Instagram rules and peers):** how Instagram ranks reels in 2026, and what 6 peer accounts are doing.
- **Part C (news hooks):** dated Oct-Nov 2026 pegs. Many dates have now passed (Jio IPO 21-23 Oct, WPL auction 28 Oct, Diwali 8 Nov). Treat them as examples of the method, and re-check any you use.
- Each finding keeps its own **source link** and **status**. Anything marked unverified, estimate or inference must be checked again before it goes on screen.

## Read these caveats first

1. **Unique-script counts.** Part A uses **47 unique scripts** (from `analysis_scripts/reels_stats.py`). The playbook uses **53** (from `analysis_scripts/verify.py`). The two group re-cuts differently. See `README.md` section 4.
2. **Skit counts differ between Part A and Part B.**
   - Part A counts 17 two-person skit reels (12 unique scripts), including Prasanna and "Dei" skits. Its best-version skit median is 51K.
   - Part B counts the 11 reels whose transcript names Swetha (`analysis_scripts/fmt.py`). Their median is 63.9K.
   - Both are right for their own definition. Say which one you use.
3. **View counts.** Part B used live play counts from the Apify scrape. For some reels these disagree with the transcript PDF (see finding B.31).
4. **Wedding status is out of date in three places** (the Part B summary, finding B.34 and finding C.2). They are marked SUPERSEDED below.
5. **Copy rules.** The text below is copied from the JSON. Only dashes were changed to hyphens. Facts were not rewritten.

## Part A: Channel decode of all 68 reels (reelAnalysis)

- Agent: `decode:reels`. Inputs: all 68 reel transcripts, the 154 YouTube Shorts (`channels/nukeit/data/shorts.json`) and the long-form metadata.
- Posting times come from decoding the Instagram shortcodes (`analysis_scripts/dates.py`, output `analysis_scripts/dates_out.txt`).

### Summary (as written by the research agent)

I read all 68 @nuke.it._ reel transcripts and decoded each Instagram shortcode into its real posting time (IST). The reels run from 11 May to 17 Oct 2026. I then cross-checked the reels against the 154 YouTube Shorts and the long-form metadata. The 68 reels hold only 47 unique scripts, because 21 are re-cuts of a script that already exists. Together they have 4.87M views, and the top 2 reels alone take 57.5% of that. The median reel gets 12.4K views, or 21.1K if you count only the best version of each script.

WHAT WINS: a cheap, intimate or taboo everyday object (condom, underwear, toilet, burger, painting, a car's number plate) is turned into a named economic law (moat, Men's Underwear Index, Big Mac Index, conspicuous consumption). It is delivered as a Swetha/Prasanna two-person skit with an elimination-ladder hook ("Petrol? Illa. Alcohol? Illa. Condom? Yes."), with the twist inside about 4-8 seconds. A follow CTA sits right after the twist, and the reel ends on a roast-a-friend share line ("andha friend-ukku share pannunga"). The two-person skit is 25% of the reels (17 of 68) but 70% of all views. The best-version median is 51K for skits against 15.9K for solo narration.

The pillar called "Hidden economics of everyday/taboo objects" (P1) has 14 reels and 3.09M views, which is 63% of the total. The next pillars are:
- **Your money & the system (P2):** 922K views, best-version median 38K. It covers banks, tax, RBI, UPI, prices and lockers.
- **India economy/society in one data contrast (P3):** 361K views, median 38K. It covers height, burnout and the dual-sector model.
- **Cinema/gaming economics (P6):** 158K views.
- **Brand/founder stories (P5):** median 10.7K. Most are foreign stories with no Indian stake.
- **Policy debates (P4):** median 12.9K. Covers NEET, RTE, maternity leave, freebies and the Brazil card.
- **AI & future (P7):** median 19.4K on only two scripts.

TIMING: The breakout month was May 2026 (12 reels, 3.11M views, median 30K). It was mood-pegged rather than news-pegged: the reels rode the Iran-war, oil, rupee and Modi-austerity anxiety with evergreen framing. Karex was posted about five weeks after the 21-22 April price-hike news. The direct news pegs that month (the Modi gold appeal and RBI gold) got only 11-21K.

Trend-pegged scripts have a higher floor: best-version median 20.5K against 13.8K for evergreen. Evergreen and mood-pegged scripts produce every mega-hit. Pre-release fandom timing works: the Thalapathy Hindi-market clip did 112K one day before Jana Nayagan's 23 July release. Late pegs flop: E85 was posted about a month after launch and got 8.8K.

There was a 54-day gap with no reels (2 Aug to 25 Sep). October brought 24 reels but a median of only about 4K, because of hook-variant spam. Those variants are re-cuts or likely Trial Reels.

WHAT FAILS:
- Same-script re-cuts: 21 of them, median 3.5K.
- Cliffhanger-cut long-form teasers with no payoff (RTE, NEET, gold, GTA, the dopamine clip): median about 10K.
- Garbled audio or clip reposts: E85, the dubbed movie clip, the newspaper reel, the Prasanna rambling skit.
- Opinion-only policy debates and foreign startup stories: 4-13K.
- Morning posts: median 9.5K against 16.1K for the 16:00-18:00 IST slot.

The hook tests within re-cut clusters prove the hook matters more than the script:
- **TOTO:** 119K with the 3-option quiz, 1.3K with the answer given first (92x).
- **Bank:** 167K with the rapid-fire repeated question, 3.3K as a skit (51x).
- **JioPC:** 63.9K as a skit, 3.6K with the narrator (18x).

CTAs:
- **Keyword-comment-for-DM (NUKE, Jio, CM):** the highest comment rates, 0.2-0.7%.
- **Binary opinion questions ("comment-la sollunga"):** only 3-14 comments.
- **Shares:** driven by identity-roast lines ("share it to the friend who sits in the toilet scrolling reels", or to your parents, or to 90s kids). This lines up with Instagram's sends-per-reach signal for reaching non-followers.

On Instagram the reels over-index on taboo, humour and personal stakes compared with YouTube: underwear does 6.8x its YouTube views, the bank reel 3.5x and height 2.7x. Plain "why does X" curiosity facts do much better on YouTube; Campa does 0.05x and Big Mac 0.10x.

Founder background: the narrator says he spent 4.5 years in CA/Big-4 audit (from the burnout reel). That explains the tax, bank and moat lens. His channel tagline moved from "valuable contents" to "business, marketing & AI" in October.

### Findings

**A.1** DATA BASE: 68 reels, but only 47 unique scripts; 21 are hook re-cuts of a script already posted. Total 4.87M views; top 2 = 57.5%. Median 12.4K across all 68 and 21.1K for the best version of each script. Exact IST post times come from decoding the shortcodes.

- Number: 68 reels / 47 unique / 4.87M views / median 12.4K (best-version 21.1K)
- Date: 2026-05-11 to 2026-10-17
- Source: <https://www.instagram.com/nuke.it._/>
- Status: computed from transcript file + shortcode decode

**A.2** PILLAR P1 (Hidden economics of everyday/taboo objects, each named as a concept) = 14 reels, 3.09M views (63% of total), avg 221K, best-version median 33K, like rate 4.4%. Reels: Karex condom moat 1.7M; Men's Underwear Index 1.1M; TOTO toilet maker as AI winner 119K (re-cuts 28.4K/1.7K/1.3K); Big Mac Index 59.8K; cigarette pack colour Pantone 448C 33K; Vijay fines / crowding-out 16.5K; deadweight loss of gifting 11.8K; dress halo effect 8.2K (re-cuts 2.7K/1.5K); newspaper size tax 6.4K. This is the ceiling pillar.

- Number: 14 reels, 3.09M total, avg 220.7K, median 14.2K (all) / 33K (best-version)
- Status: computed

**A.3** PILLAR P2 (Your money & the system: bank, tax, RBI, UPI, prices) = 19 reels, 922K views, avg 48.5K, median 21.4K (best-version 38K), like rate 2.5%. Reels: rich people buying ugly paintings to dodge tax 198K; bank account '3% only' 167K/110K (re-cuts 7.3K/6.5K/3.5K/3.3K); cheapest city for a dream car (Pondy plate) 122K; RBI plastic notes 84.4K; 8 income-tax-notice triggers 70.4K; petrol 88 vs 108 (state VAT) 47.6K; bank locker not safe 28.7K; money game 23.1K; Prasanna savings skit 21.4K; UPI business model 10.7K (re-cuts 1.9K/1.7K); 95% took a loan 7.8K; metro daily cost 7.1K. This is the most consistent floor pillar. Low like rate means it reaches far beyond followers.

- Number: 19 reels, 922K total, median 21.4K
- Status: computed

**A.4** PILLAR P3 (India economy/society in one data contrast) = 7 reels, 361K views, avg 51.6K, best-version median 38.2K. Reels: taller than your parents (NFHS) 131K; top 10 burnout jobs 118K; dual-sector model (same garbage job, 5,000 vs 3,00,000 salary) 55.3K; RBI gold / Modi appeal 21.1K + 11.3K; education spend ranking 15.7K; E85 petrol 8.8K.

- Number: 7 reels, 361K, median 21.1K
- Status: computed

**A.5** PILLAR P6 (Cinema & gaming economics) = 4 reels, 158K. Thalapathy Hindi-market clip 112K, posted the day before Jana Nayagan's 23 Jul release. Jana Nayagan 1000-crore teaser 23.2K. GTA 6 (10,000 crore in pre-sales vs Rajini/Ajith/SRK/Vijay) 18.4K. GTA 5 (13 years) 4.8K. Fandom plus a release window works; a game with no Tamil emotion does not.

- Number: 4 reels, 158K, median 20.8K
- Date: 2026-07-21/22, 2026-09-25/30
- Source: <https://www.deccanchronicle.com/entertainment/kollywood/tn-cm-vijays-swan-song-jana-nayagan-to-hit-screens-july-23-amid-record-bookings-1972427>
- Status: computed + release date web-verified

**A.6** PILLAR P5 (Brand/business strategy & founder stories) = 10 reels, 191K, best-version median 10.7K. Reels: JioPC Rs11/day 63.9K (re-cut 3.6K); Campa Cola with Ram Charan 38.2K; Victoria's Secret founder 35.1K; Tesla learning from Domino's 14.7K; Suntory belly-fat water 10.7K; Carryman 9.1K; bubble wrap began as wallpaper 6.1K; Uber started illegally 5.5K; Dubai DIFC 4.4K. Foreign stories with no Indian or wallet stake underperform. On YouTube the same stories do 2-20x better (Campa 775K on YT).

- Number: 10 reels, 191K, median 9.9K
- Status: computed

**A.7** PILLAR P4 (Policy & civic debate) = 8 reels, 96.6K, median 10.2K, like rate 2.7%. Reels: freebies good or bad 24.8K; RTE 13.5K/10.1K (0 comments); maternity leave job loss 12.9K; Brazil politician-spending card 10.3K/7.2K; NEET 9.5K/8.2K. Opinion-ending debates with no money reveal are the weakest pillar on IG, even when trending.

- Number: 8 reels, 96.6K, median 10.2K
- Status: computed

**A.8** PILLAR P7 (AI & future) = 5 reels, 45K. AI age reversal 19.9K (re-cuts 3.1K/1.7K/1.5K); the source news is from Jan 2025, recycled. Head-camera chores job training AI robots (Chennai/Karur) 18.9K, posted 9 days after the AFP story. AI works only when tied to a twist object (TOTO toilet) or an Indian job stake.

- Number: 5 reels, 45K
- Date: AFP story 2026-06-11; reel 2026-06-20
- Source: <https://www.thestar.com.my/tech/tech-news/2026/06/11/the-indian-workers-training-ai-robots-to-take-their-jobs>
- Status: computed + web-verified

**A.9** FORMAT WINNER = two-person skit (Swetha/Prasanna/'Dei'). One host asks a paradox question, the other guesses wrong, then 'Illa' and the reveal. 17 reels (12 unique), 3.39M views = 70% of all views. Best-version median 51K vs 15.9K for solo narrator explainers (16 unique). Includes #1 Karex, #2 Underwear, #3 Paintings, #6 Dream car, #11 Plastic notes, #13 JioPC, #17 Campa. Caveat: a skit does not rescue a re-cut or a weak topic (AI age skits 1.5K/1.7K; bank 'Dei' skits 3.3K/7.3K).

- Number: skit median 51K vs narrator 15.9K; 70% of views
- Status: computed

**A.10** OTHER FORMATS:
- Quiz with on-screen options (TOTO '3 companies' 119K and 28.4K; education country ranking 15.7K).
- Rapid-fire repeated question (the same 'Un bank account-la evvalavu irukku?' 7 times with escalating answers, then the 3%/97% reveal): 167K and 110K.
- Countdown/list (burnout 118K, IT notice 70.4K, loans 7.8K, metro cost 7.1K). It wins only when the list asks 'is YOUR job/you on it' and holds back #1 (IT engineers) for the end.
- Story (median 10.4K; Victoria's Secret 35.1K thanks to its dark opening twist).
- Street game 23.1K; dubbed movie clip 6.0K.

- Number: rapid-fire 167K/110K; quiz 119K; story median 10.4K
- Status: computed

**A.11** LONG-FORM TEASERS: 16 reels, median 10.7K and avg 33K, vs standalone median 13.8K and avg 83K.
- Cliffhanger-cut teasers that stop mid-sentence get about 10K and 1.6-2.9% like rates: RTE ('Adha therinjukkradhukku'), NEET ('2-vadhu vishayam'), Modi gold ('2 reason irukku'), GTA, the dopamine intro clip.
- Teasers that deliver the full payoff in the reel AND use a keyword CTA (bank 3%) reach 110-167K. The bank long-form itself got only 12.8K on YT.

- Number: teaser median 10.7K vs standalone 13.8K
- Date: bank LF 2026-10-10
- Status: computed

**A.12** HOOK PATTERNS (exact opening moves):
1) Elimination ladder: 'Swetha, [paradox]? ... Petrol? Illa. Alcohol? Illa. Condom? Yes.'
2) Visible multiple-choice: 'Indha 3 company-la ... NVIDIA-vaa? Illa, oru toilet company.'
3) Number contrast in line 1: Switzerland burger 680 vs Chennai 220; petrol 88 vs 108; salary 5,000 vs 3,00,000; car price by city.
4) 'You' identity claim: height vs parents; 'is your job here'; '95% of viewers took a loan'; IT notice; 'your bank account'.
5) Myth flip: 'naan sollala, economist solraanga'; 'reason-e vera'.
6) Fandom anchor: Thalaivana? / Vijay anna / Suriya six-pack / Rajini-Ajith vs GTA.
7) Dark-twist story (Victoria's Secret founder's death in line 1).
8) News-quote open (Modi's May 10 clip, NEET, RTE). This one does worst.

- Status: decoded from transcripts

**A.13** SECONDS TO TWIST: winners land the twist in about 4-8 seconds and the named concept within about 15 seconds:
- TOTO about 4s ('Illa, oru toilet company')
- Karex about 6s ('Condom? Yes')
- Underwear about 7s ('Men's Underwear Index')
- Paintings about 7s ('tax')
The follow/subscribe CTA comes right after the twist, as a bridge at about 8-10s. Then about 25-35s of mechanism with 2-3 hard numbers, and a share line in the last 5-8s. The rapid-fire bank reel is the one exception: it holds the reveal to about 15-20s, and the repetition itself is the pattern interrupt. Losers either give the answer first (TOTO answer-first 1.3K vs quiz 119K) or never pay off.

- Number: twist at about 4-8s
- Status: estimated from transcript word counts (about 2.5-3 words/sec)

**A.14** QUESTION STYLES: 'Yen theriyuma?' (why) and 'Endha ...?' with options work best. 'Nambuveengalaa?' (would you believe) underperforms: TOTO variant 1.7K, Uber 5.5K. 'Vaanguviyaa/pannuviyaa maattiyaa?' (would you or not) is mixed: JioPC 63.9K vs AI age 1.5K.

- Status: decoded

**A.15** HOOK A/B EVIDENCE (same script, different opening):
- TOTO: 119K vs 28.4K vs 1.7K vs 1.3K (92x spread)
- Bank: 167K / 110K vs 7.3K / 6.5K / 3.5K / 3.3K (51x)
- JioPC: 63.9K vs 3.6K (18x)
- AI age: 19.9K vs 3.1K / 1.7K / 1.5K (13x)
- UPI: 10.7K vs 1.9K / 1.7K
- Dress: 8.2K vs 2.7K / 1.5K
In every cluster a quiz, a rapid-fire repetition or a skit-with-guess opening beat a plain statement opening. Moving the subscribe CTA out of line 1 lifted AI age from 3.1K to 19.9K. The very low numbers fit Instagram Trial Reels or plain re-uploads, which are shown to non-followers only.

- Number: hook spread 5x-92x
- Date: 2026-10-02 to 2026-10-13
- Source: <https://dataslayer.ai/blog/instagram-algorithm-2025-complete-guide-for-marketers>
- Status: computed; Trial Reels is an inference

**A.16** SHARE CTA (the main growth engine): an identity-roast 'andha friend-ukku share pannunga' line, often with a humour tag:
- 'ore underwear use panra friend' (1.1M, 7.2% likes, the highest on the account)
- 'toilet-la okkaandhu reel scroll pannittu irukkura friend' (119K)
- 'unga appa amma-ku share' (131K)
- 'kodi kodiya transaction panra friend', placed at second 5 (70.4K)
- 90s kids (19.9K); rules-strict friend (16.5K); loan-taking nanban (7.8K)
Shares are the signal Instagram weights most for reaching non-followers. Reels without a share line rely on likes alone.

- Source: <https://linqia.com/insights/how-the-reels-algorithm-really-works>
- Status: decoded + platform context

**A.17** COMMENT CTA: keyword comments that trigger an automated DM with a link get the highest comment rates: NUKE (101 and 126 comments on the bank reels; 53 on a 7.3K re-cut = 0.72%), 'Jio' (182 comments = 0.28%), 'CM' (53 = 0.23%). Open nominations work at scale ('moat irukkura oru Indian company-a comment-la sollunga' = 469). So do identity checks ('unga job irukkaa' = 93). Binary opinion prompts (freebies, maternity, UPI app, Brazil tool, E85) get only 3-14 comments, and puzzles fail (100-rupee note puzzle = 5). The comment CTA is a long-form funnel tool, not a reach tool.

- Number: keyword CTA 0.2-0.7% comment rate vs about 0.03-0.08% otherwise
- Status: computed

**A.18** TIMING - MAY 2026 BREAKOUT (12 reels, 3.11M, median 30K) was MOOD-PEGGED. The Iran war, the oil shock, rupee pressure and Modi's 10 May austerity appeal set the mood. Karex was posted 28 May, about 5 weeks after the 21-22 Apr price-hike news, and framed as a timeless lesson ('war-e vandhaalum, inflation-e vandhaalum' = whether war comes or inflation comes). Underwear Index (30 May) works as a recession indicator, Big Mac (21 May) as the undervalued rupee. Direct news pegs in the same window did poorly: Modi gold appeal 11.3K (14 May), RBI gold 21.1K (15 May).

- Number: May median 30K
- Date: 2026-05-10 appeal; Karex news 2026-04-21/22; reel 2026-05-28
- Source: <https://www.euronews.com/health/2026/04/22/worlds-largest-condom-maker-warns-prices-could-rise-as-the-iran-war-impacts-supply-chains>
- Status: web-verified pegs

**A.19** TIMING - TREND vs TIMELESS (best version per script):
- Trend-pegged: 16 scripts, median 20.5K (higher floor). Examples: plastic notes 84.4K (RBI annual-report data), JioPC 63.9K, Thalapathy 112K (day before release), head-cam job 18.9K (9 days after the AFP story).
- Evergreen: 24 scripts, median 13.8K, but every mega-hit is evergreen or mood-pegged (Underwear, Paintings, Dream car, Burnout, Height). Height comes from an old NFHS-based study.
- Late pegs flop: E85 posted about 33 days after the 5 Jun launch got 8.8K; NEET/RTE pegged to protests or admissions got 8-13K.

- Number: trend median 20.5K vs evergreen 13.8K
- Source: <https://www.autocarpro.in/news/india-gets-first-e85-fuel-pump-fuel-priced-at-rs-20-cheaper-than-normal-e20-petrol-132959>
- Status: computed + web-verified

**A.20** TIMING - CADENCE:
- June: 20 reels, median 17.7K, mostly evergreen money topics.
- July: 8 reels, median 18K, the Jana Nayagan / NEET window.
- 54-day gap with no reels (2 Aug to 25 Sep).
- Sep 25-30: GTA6 during the pre-order hype (launch 19 Nov 2026).
- Oct 2-17: 24 reels, median about 4K, mostly re-cuts of old evergreen scripts (TOTO news was Jan/May 2026; AI age news Jan 2025).
Posting slot: 36 of 68 reels went out 16:00-18:00 IST, median 16.1K; morning median 9.5K, 12:00-16:00 9.2K, after 18:00 11.3K.

- Number: 16:00-18:00 IST median 16.1K vs morning 9.5K
- Source: <https://www.morningstar.com/news/marketwatch/20260502118/how-this-japanese-toilet-maker-became-an-unlikely-ai-winner>
- Status: computed

**A.21** WHAT FAILS:
1) Same-script re-cuts: 21 reels, median 3.5K, like rate 2.2%.
2) Cliffhanger teasers with no payoff: about 10K.
3) Unclear or garbled audio and clip reposts: E85 8.8K, dubbed movie clip 6.0K, the newspaper reel cut off mid-script 6.4K, the Prasanna rambling skit.
4) Opinion-only debates: NEET, RTE, maternity, freebies, Brazil card, 8-25K.
5) Foreign business stories with no Indian or wallet stake: Dubai 4.4K, Uber 5.5K, bubble wrap 6.1K, Tesla 14.7K.
6) Answer-first hooks and 'nambuveengalaa' hooks.
7) Late pegs.
8) Long gaps followed by bursts.
Length is not decisive: 35-52s holds 26 of the 47 scripts and the top 5, but a 76s TOTO reel did 119K and a 28s dream-car reel did 122K.

- Status: computed

**A.22** IG vs YOUTUBE (same scripts):
- IG over-indexes on taboo, humour and personal-stake reels: Underwear 6.8x YT views, Bank 3.5x, Height 2.7x, Karex 1.8x, TOTO 1.2x.
- YT Shorts over-indexes on 'why does X' curiosity facts: Campa 0.05x (775K on YT), Gift 0.06x, Big Mac 0.10x, Plastic notes 0.11x, Newspaper 0.11x, NEET 0.12x.
For IG-first ideas, pick topics people send to a friend, not topics people search for.

- Number: Underwear IG/YT 6.8x vs Campa 0.05x
- Status: computed from shorts.json

**A.23** FOUNDER MINDSET 1 - 'Every cheap object hides a money law.' He picks a mundane, intimate or embarrassing object (condom, underwear, toilet, burger, newspaper, cigarette pack, dress, bubble wrap). Then he names the concept: moat, Underwear Index, conspicuous consumption, Big Mac Index, halo effect, crowding-out, deadweight loss, dual-sector model, frictionless sales, principled confrontation. The label gives the viewer social currency, which makes them share it.

- Status: inferred from transcripts

**A.24** FOUNDER MINDSET 2 - 'Your wallet or body first, the economy second.' Hits open on the viewer's own stake: your bank balance, your height vs your parents, your job's burnout rank, your income-tax notice, your locker gold, your car's price, your loans. Macro topics (gold, freebies, education spend) win only when converted into 'you'. Background: the narrator says he spent 4.5 years in CA/Big-4 audit, which explains the tax, bank and moat lens.

- Status: inferred; CA/Big-4 line from burnout reel

**A.25** FOUNDER MINDSET 3 - 'One shocking number pair with a local anchor.' Switzerland 680 vs Chennai 220; TN petrol 108 vs 88 elsewhere; Pondy plate about 20 lakh vs Chennai 23.27 lakh; 9% of TOTO's sales giving 51% of its profit; 3% in your account vs 97% lent out. Always crore/lakh and Tamil Nadu or Chennai specific.

- Status: decoded

**A.26** FOUNDER MINDSET 4 - 'Mood-peg evergreen beats raw news.' He reads the national mood (war, inflation, rupee, a new CM, a big release) and posts an evergreen mechanism that fits it, often weeks after the news. Raw news explainers (NEET, RTE, E85, Modi gold) are handed to long-form; on IG they do modest numbers.

- Status: inferred

**A.27** FOUNDER MINDSET 5 - 'Tamil fandom as a Trojan horse.' He uses Vijay anna (fines, Jana Nayagan, the 'CM' keyword), Thalaivar/Ram Charan (Campa), Suriya's Vaaranam Aayiram six-pack (Suntory) and Rajini/Ajith/SRK vs GTA, timed to release windows. A cinema hook earns attention, then the money lesson lands.

- Status: decoded

**A.28** FOUNDER MINDSET 6 - 'Make it sendable and light.' Swetha/Prasanna banter, toilet and jatti humour, and roast-a-friend share lines. He stays non-partisan: debates end with 'comment-la sollunga' and present both sides (freebies: Abhijit Banerjee vs the RBI caution). Nothing preachy.

- Status: decoded

**A.29** FOUNDER MINDSET 7 - 'Shorts are a lab and a funnel.' He tests hooks on the same body (2-6 cuts per script in October) and keeps quiz, rapid-fire and skit-guess openings. Keyword-comment DM CTAs (NUKE/Jio/CM) push people to long-form. His positioning tagline moved from 'valuable-aana contents' to 'business, marketing and AI related content' in October.

- Status: decoded

**A.30** FOUNDER MINDSET 8 - 'A counter-intuitive winner beats the obvious one.' The toilet company out-earns NVIDIA, condoms are war-proof, the rich buy ugly paintings to save tax, Pondy is the cheapest place to buy a car, and fines increase late arrivals. The audience's default guess must be wrong, and the right answer must be slightly funny.

- Status: decoded

**A.31** ALREADY-USED IG TOPICS (do not repeat): Karex/condom moat; Men's Underwear Index; paintings tax; bank 3% fractional reserve; height vs parents (NFHS); dream car city price; TOTO electrostatic chuck; burnout jobs; Jana Nayagan 1000 crore / Hindi market; plastic notes; 8 IT notice triggers; JioPC; Big Mac Index; dual-sector model; petrol VAT; Campa; Victoria's Secret; cigarette Pantone; bank locker; freebies; money game; Modi gold / RBI gold; AI age reversal; head-camera AI job; GTA 5/6; crowding-out fines; education spend; Tesla x Domino's; RTE; maternity leave; gift deadweight; Suntory; UPI business model; Brazil transparency card; NEET; Carryman; E85; halo-effect dress; loan types; metro costs; newspaper size; bubble wrap; Uber; Dubai DIFC. The YT Shorts archive also covers IPL/RCB economics, Kinder Joy, shrinkflation, Pepsi/KFC family, Apple stores, hotel checkout time, Fair & Lovely, tea-shop profit and more.

- Status: compiled from transcripts + shorts.json

## Part B: Instagram ranking rules, 2026 best practice and peer accounts (igTrends)

- Agent: `scan:instagram`. Sources: Instagram and Meta pages, trade press, two 2026 datasets, and an Apify scrape (actor apify/instagram-reel-scraper) of the last 30 reels of 6 peer accounts plus 80 NukeIt reels, pulled 20 Oct 2026.
- Peer accounts scraped: Madan Gowri, Finance with Sharan, Labour Law Advisor, Ankur Warikoo, Think School, Money Pechu.

### Summary (as written by the research agent)

Research on Instagram Reels best practice in 2026 for Indian and Tamil business explainers. Sources: Instagram and Meta's own pages, trade press, two large 2026 datasets, and a scrape of 30 recent reels each from 6 peer accounts plus 80 NukeIt reels (Apify, pulled 2026-10-20, about $1).

How ranking works (Mosseri, the head of Instagram): watch time, likes per reach and sends per reach are the top signals. Sends (DM shares) carry more weight with people who don't follow you. Watch time is counted in seconds watched, not completion %, so long reels aren't penalised (Feb 2025). In a 24 Sep 2026 video series he named four principles: originality, recency, testing small creators on non-followers, and bigger AI models. He advised watching engagement rate and using Trial Reels to experiment. The "sends are worth 3-5x a like" figure has no primary source; treat it as unverified.

Risks: reposts and watermarked clips are not recommended. Accounts that repost 10+ pieces of others' content in 30 days stop being recommended (rule extended to photos and carousels on 30 Apr 2026). Instagram's recommendation guidelines exclude political/social-issue content from non-follower reach by default (since 2024; Meta said in Jan 2025 it would ease this). They also exclude exaggerated health claims, misleading business models, clickbait and engagement bait. This matters for NukeIt's NEET, RTE, petrol-VAT and health reels.

New tools: Skip Rate and Share Rate in Insights (Apr 2026); Trial Reels; topic-based "Your Algorithm" controls; free Meta AI dubbing, including Tamil-to-Hindi/Telugu/Kannada (since 16 Jan 2026); episodic Series (test since Jun 2026).

Length: Socialinsider's study of 9.77M organic brand reels (H1 2026) puts the best median views at 45-60s (10,374). 60-90s and 120-180s are close behind, under 30s gets about half, and reels over 3 minutes drop out of the Reels tab. Hooks: specific-number claims, a named entity plus a curiosity gap, and contrarian lines lead. Setups longer than about 4 seconds underperform. No rigorous public study compares skits with talking heads.

Internal and peer evidence: NukeIt's 11 two-person "Swetha" skits have a median of 63.9K views versus 10.7K for its solo reels, and its top 3 reels are all skits. Labour Law Advisor's skit on UPI charges got about 9x its median. Named-recipient share prompts are everywhere among the leaders (Madan Gowri's "Tag your 2 AM Call" got 4.28M).

NukeIt's own data: 20.7K followers. It posts 2-6 versions of each idea, mostly off the profile grid, probably as Trial Reels (an inference, not confirmed). The winning version takes 5-25x the views of the others. Median is 7.5K views over 80 reels and 3.4K in October; October numbers are still rising. Scraped counts disagree with the transcript PDF for some reels.

Peer medians (last 30 reels): Madan Gowri 1.19M (Tamil, daily, share/tag captions); Finance with Sharan 301K (money news-jacking); Labour Law Advisor 69K (Hindi skits and parody, 80-160s reels); Ankur Warikoo 41K (career listicles; his Nirma business story got 2.1K); Think School 18K (now podcast clips, very uneven); Money Pechu 14K (Tamil, 5-6 stock clips a day). Peer captions also show which October 2026 money stories are live (unverified): rupee weakness and RBI steps, the repo hike to 5.5%, Gold ETF FoF pauses before Dhanteras, Zoho's no-hike decision, LTCG talk, UPI MDR, and Vijay as CM. The Anirudh-Kavya Maran wedding is still unconfirmed (reported for 10-11 Nov 2026 in Greece). SEBI's Jan 2025 rules bar unregistered creators from giving stock advice.

> **SUPERSEDED (21 Oct 2026):** this says the Anirudh-Kaviya wedding was not confirmed. The separate wedding check in the same run (`kaviya` in `reels_topic_research_and_factcheck.json`) found that the **reception is officially announced for 21 Nov 2026 in Chennai** (Telangana CMO post on X, 16 Oct 2026). The couple have not confirmed it themselves, so say "announced". The Greece ceremony (10-11 Nov) is still only "reported".

### Findings

**B.1** Mosseri named the top three Reels ranking signals as watch time, likes per reach and sends per reach. Likes matter slightly more for followers ('connected' content); sends matter more for reaching non-followers ('unconnected'). NukeIt's reach is almost entirely non-follower (one 1.77M-view reel on a 20.7K-follower account), so sends are the signal that matters most for it.

- Number: 3 signals
- Date: 2025-01 / 2025-02
- Source: <https://www.socialsamosa.com/news-2/instagram-reveals-key-factors-for-boosting-reach-8646916>
- Status: Confirmed: several secondary reports of Mosseri's own video

**B.2** Mosseri: Instagram counts seconds watched, not completion %. Ten seconds on a 3-minute reel counts the same as ten seconds on a 15-second reel, and 'you do not need to worry about whether or not people finish watching your whole video.' Longer explainers are not penalised as long as people keep watching.

- Date: 2025-02-26
- Source: <https://onlinemarketing.de/social-media-marketing/instagram-so-wichtig-sind-watched-seconds>
- Status: Confirmed: secondary report of a Mosseri video

**B.3** Mosseri called sends per reach 'one of the most important signals we use in ranking' and told creators to make things people want to send to a friend, without forcing it. The widely repeated claim that a send is worth 3-5x a like has no primary source.

- Number: 3-5x multiplier: unverified
- Date: 2024 (repeated 2025)
- Source: <https://searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389>
- Status: Quote confirmed; multiplier unverified

**B.4** Mosseri's Sept 2026 video series named four ranking principles. (1) Originality: the original creator gets priority over reposters. (2) Recency: the feed is 'roughly in chronological order', and the share of impressions from posts under 24h old is growing. (3) Breaking content: small public creators are shown to non-followers to test response. (4) Bigger AI models that weigh more factors. His tips: track engagement rate rather than raw views, experiment and use Trial Reels, and post often without burning out.

- Date: 2026-09-24
- Source: <https://www.socialmediatoday.com/news/instagram-chief-shares-algorithm-insights-and-posting-tips/831326/>
- Status: Confirmed: trade-press summary of Mosseri's own videos

**B.5** Official Instagram rules: when two or more identical pieces of content exist, only the original is recommended. Accounts that post 10+ pieces of others' content without real changes in a rolling 30 days become ineligible for recommendations. Reels with visible watermarks are less likely to be recommended. Not recommended to non-followers: political content about laws, elections or social topics; exaggerated health claims or 'miracle cures'; misleading business models such as payday loans; clickbait and engagement bait; low-quality repurposed content.

- Number: 10 reposts / 30 days
- Date: 2024-04-30 (still current)
- Source: <https://creators.instagram.com/recommendations-and-originality>
- Status: Confirmed: primary source

**B.6** The originality penalty was extended from Reels to photos and carousels. Crediting the creator, watermarks, speed changes or screenshots don't count as transforming content. Adding commentary, humour, a voiceover or real context does. Followers still see reposts, but non-followers don't.

- Date: 2026-04-30
- Source: <https://tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator>
- Status: Confirmed: trade press citing Instagram's blog

**B.7** Political content: since Feb 2024 Instagram limits political content from accounts you don't follow by default ('governments, elections, or social topics'). Meta said on 7 Jan 2025 it would bring civic content back with 'a more personalized approach'. Reels on NEET, RTE, petrol VAT, maternity-leave law or 'CM' topics may get less reach from non-followers. Business and money framing is safer.

- Date: 2024-02 / 2025-01-07
- Source: <https://about.fb.com/news/2025/01/meta-more-speech-fewer-mistakes/>
- Status: Policy confirmed; how much it affects Indian Reels in 2026 is uncertain

**B.8** Engagement bait: Meta has demoted 'share bait', 'tag bait' and 'comment bait' since 2017 (e.g. 'share with 10 friends'), and Instagram's guidelines list engagement bait as not recommendable. Practitioner advice (Mar 2026): name a situation or recipient ('DM this to a friend who...'), never a quota. Comment-keyword-for-DM-link CTAs are used by top Indian creators with high reach (Sharan's 'Comment APP' reel: 2.06M views, 2,066 comments), so in practice they show no visible penalty.

- Date: 2026-03-03 (policy dates to 2017)
- Source: <https://influencermarketinghub.com/instagram-sends-per-reach-playbook/>
- Status: Policy confirmed; whether keyword CTAs are penalised is unknown (observation suggests not)

**B.9** Instagram added Skip Rate (share of viewers who swipe away early) and Share Rate to Reel and post Insights, next to like, save and comment rates. Not yet available for collabs, Trial Reels, crossposts or boosted posts. Use Skip Rate to diagnose hooks.

- Date: 2026-04-27
- Source: <https://onlinemarketing.de/social-media-marketing/instagram-fuehrt-neue-kpis-ein-skiprate-sharerate-insights-reels-posts>
- Status: Secondary (German trade press); no official benchmarks

**B.10** Trial Reels are shown only to non-followers first, and the creator or Instagram can then share them with followers. Mosseri presented them as a way to experiment without worrying about follower reaction. Eligibility (1K+ followers, public professional account) and 'up to 20 per day' come from third-party guides. A SocialBee tracker notes Trial Reels were limited to 30 days in April 2026; meaning unclear.

- Date: 2024-12 launch; 2026 updates
- Source: <https://postfa.st/blog/instagram-trial-reels>
- Status: Feature confirmed; limits unverified

**B.11** 'Your Algorithm' lets users see and edit the topics Instagram assigns them. Launched for Reels in the US on 10 Dec 2025, then all English-speaking users (Jan 2026), Explore (Apr 2026) and Feed (Jun 2026). Implication: name the topic clearly in on-screen text, caption keywords and hashtags so the reel gets classified correctly.

- Date: 2025-12-10 to 2026-06
- Source: <https://searchengineland.com/instagram-your-algorithm-465987>
- Status: Confirmed

**B.12** Meta AI translation and dubbing for Reels added Tamil, Bengali, Telugu, Marathi and Kannada on 16 Jan 2026, alongside Hindi, English, Spanish and Portuguese. It is free for all public Instagram accounts, keeps the creator's voice tone, and lip-sync is optional. NukeIt could dub Tamil reels for Hindi, Telugu or Kannada audiences at no cost.

- Date: 2026-01-16
- Source: <https://about.fb.com/news/2025/10/discover-reels-around-world-meta-ai-translation/>
- Status: Confirmed: primary (Meta newsroom); Tamil dubbing quality unknown

**B.13** Meta is testing 'Series': episodic Reels grouped in their own profile tab, with a tap-through to the full series from any episode. It fits NukeIt's 'Part 1 / next video' habit (e.g. the Big Mac Index reel promising a follow-up). Only select creators have it so far.

- Date: 2026-06-02
- Source: <https://techcrunch.com/2026/06/02/meta-tests-series-for-episodic-reels-on-instagram-and-facebook/>
- Status: Confirmed test; not widely available

**B.14** Reel length data: Socialinsider analysed 9,771,822 organic brand Reels (Jan-Jun 2026). Median views by length: 0-30s 4,700; 30-45s 8,564; 45-60s 10,374 (best, 0.35% engagement); 60-90s 9,790; 90-120s 8,000; 120-180s 9,000; 180s+ 4,428. Reels over 3 minutes are not placed in the Reels tab. These are brand accounts, not creators, but the pattern matches NukeIt's 40-76s range.

- Number: 45-60s = 10,374 median views
- Date: 2026-07-14
- Source: <https://socialinsider.io/blog/instagram-reels-length/>
- Status: Confirmed dataset; brand-account sample; the study's own sample description has inconsistencies

**B.15** OpusClip data (TikTok and YouTube Shorts only, Jan-Mar 2026; 13.5M processed clips, 34,635 for hook analysis): viral-tier median length 41s versus 50s overall; 80.2% of viral clips use burned-in captions; 'story-setup' openers performed worst; put the payoff in the first 3 seconds. Applying this to Instagram is an extrapolation.

- Date: 2026-04-17
- Source: <https://www.opus.pro/blog/anatomy-of-a-viral-tiktok-2026>
- Status: Vendor data; not Instagram-specific

**B.16** Hook types in 500 manually coded 1M+-view shorts (150 of them Instagram Reels; creators under 1M followers; Jan-Sep 2026): specific-number claim 14%, POV scenario 11%, contradictory pattern-interrupt 10%, curiosity gap with a named entity 9%, borrowed authority with data 8%, listicle preamble 7%. Context setups longer than about 4 seconds and teasers with no named entity underperformed. Question-plus-claim beat a pure question.

- Number: 14% specific-number
- Date: 2026-10-04
- Source: <https://fluxnote.io/blog/short-form-hook-library-500-viral-videos>
- Status: Curated sample; not peer-reviewed

**B.17** Kallaway's hook formula (via secondary summaries): context lean-in (topic plus common ground), then a scroll-stop interjection ('but...'), then a contrarian snapback. NukeIt's best hooks already follow this, e.g. 'Which of these 3 companies made the most from AI? NVIDIA? No, a toilet company.'

- Date: undated (2024-2025)
- Source: <https://sozai.app/transcript/create-irresistible-hooks-blow-content/>
- Status: Secondary summary of Kallaway's teaching

**B.18** Skit vs talking head: there is no rigorous public study, only vendor and agency claims (e.g. talking heads win for educational content; situational comedy beats polished sketch). Treat format decisions as account-specific and test them.

- Date: 2026
- Source: <https://blitzcutai.com/blog/talking-head-vs-broll-tiktok>
- Status: No reliable external data (uncertain)

**B.19** NukeIt internal format data (own analysis of the 68 transcripts): 11 two-person 'Swetha' skit reels have a median of 63.9K views versus 10.7K for 57 solo or voice-over reels, about 6x. The top 3 reels are all skits: condom-maker moat 1.77M, Men's Underwear Index 1.16M, rich people buying paintings 115K-198K. Median length is about the same (47s vs 49s).

- Number: skit median 63.9K vs solo 10.7K
- Date: 2026-05 to 2026-10
- Source: old laptop file `scratchpad\reels.txt`, now `channels/nukeit/transcripts/reels_68_tanglish.txt` (same file)
- Status: Own analysis; small sample, topic is confounded

**B.20** Peer format evidence (last 30 reels per account, scraped 2026-10-20): Labour Law Advisor's skit 'Honest Indian Tax Payer vs Neta ji on UPI Charges' (160s) got 632K, about 9x its 69K median. Ankur Warikoo's career and life listicles got 398K-629K ('5 fastest growing and 5 fastest dying jobs', '260+ careers', 'Should you tell your parents how much you earn?'), while his Nirma business story got 2.1K. Sharan's app-promo skits got 108-128K against his 301K median. Takeaway: skits work when they dramatise a relatable money conflict, not when they are ads.

- Date: 2026-09 to 2026-10
- Source: <https://www.instagram.com/labourlawadvisor/>
- Status: Own scrape (Apify); view counts at scrape time

**B.21** Named-recipient share and tag CTAs are used by the top performers. Madan Gowri's Oct 2026 'Day N' series uses one-line CTA captions: 'Tag your 2 AM Call' 4.28M views (2,432 comments), 'Comment: Amma' 1.26M, 'Share w ur Real FRIEND' 632K, 'Send this to your Family' 455K. Sharan: 'Know an NRI who missed the 7% deal? Send this to them' (280K). LLA: 'share it with someone planning a big EMI purchase this Diwali'. NukeIt's own TOTO reel: 'send this to the friend who scrolls reels on the toilet'. No controlled study measures how much a share CTA lifts sends.

- Number: 4,277,227 views ('Tag your 2 AM Call')
- Date: 2026-10-12 to 2026-10-20
- Source: <https://www.instagram.com/madangowri/>
- Status: Own scrape; effect size unquantified

**B.22** Example 1, Finance with Sharan (English): 2.9M followers, about 1 reel/day, median 301K views (last 30). What works: same-week money news-jacking (RBI rupee measures 873K; Gold ETF FoF pause before Dhanteras 323K; Zoho no salary hikes 'citing AI infra costs' 347K; LTCG scrap talk 372K), celebrity/brand money (Bollywood endorsements 817K), lifestyle money (NYC rent 1.11M; ₹80L watch collection 816K), interviews (Soundous Moufakir 1.03M), and 'Comment APP' app skits (2.06M). SEBI RIA registration number shown in bio. A 13.36M #AD reel was likely paid-boosted.

- Number: median 301K
- Date: 2026-09-09 to 2026-10-20
- Source: <https://www.instagram.com/financewithsharan/>
- Status: Own scrape (Apify)

**B.23** Example 2, Think School (English, @thethinkschool): 1.3M followers. Its Instagram is now mostly podcast clips, not its YouTube-style case studies. Median 18K, very uneven: 'Saad's secret to blowing up on Instagram' 1.05M, 'Guess the guest' (Sangakkara) 581K, sales-call breakdown 524K, while many clips get 2-4K. Third-party trackers disagree wildly (Qoruz shows 4.1K average and also 175K in another snapshot).

- Number: median 18K
- Date: 2026-09-13 to 2026-10-17
- Source: <https://www.instagram.com/thethinkschool/>
- Status: Own scrape; third-party stats conflicting

**B.24** Example 3, Labour Law Advisor (Hindi/Hinglish): 1.3M followers, about 1 reel/day, median 69K. Uses Bollywood-parody titles for policy news ('Kursi ka Chakar Babu Bhaiya' on GST 98K; 'G-Ola ka Naya Jhola' 38K), rights and legal explainers (Arrest vs Detained 361K; Big EPFO update 1.0M; 'Banks don't have your money' 95K, the same topic as NukeIt's bank reel), and 'Comment UPI/RBI/NPS' keyword CTAs. Reels often run 80-115s, up to 160s.

- Number: median 69K
- Date: 2026-09-17 to 2026-10-20
- Source: <https://www.instagram.com/labourlawadvisor/>
- Status: Own scrape (Apify)

**B.25** Example 4, Ankur Warikoo (English): 4M followers, median 41K, huge spread (486 to 629K). Career and job listicles and parent/money dilemmas travel. Plain money facts ('When are gifts not taxable' 4.5K) and business history (Nirma 2.1K) flop on his account.

- Number: median 41K
- Date: 2026-10-08 to 2026-10-20
- Source: <https://www.instagram.com/ankurwarikoo/>
- Status: Own scrape (Apify)

**B.26** Example 5, Madan Gowri (Tamil, closest Tamil reach benchmark): 2.8M followers, daily posting, median 1.19M. Hits tie into Tamil pop culture and politics: Vijay Jana Nayagan tribute 9.49M, 'Farewell Vijay Anna, All the best CM Sir' 1.69M, Delhi CJP/Jantar Mantar protest 2.69M. Also civic issues with share asks (Hosur toxic foam 863K, 'Send this to 3 friends') and 'what India can learn' explainers (Australia health-star food labels 945K; Perth infrastructure 1.39M).

- Number: median 1.19M
- Date: 2026-03 to 2026-10-20
- Source: <https://www.instagram.com/madangowri/>
- Status: Own scrape (Apify)

**B.27** Example 6, Money Pechu / Anand Srinivasan (Tamil finance): @moneypechu has 428K followers (bio: 'Everyday (7 PM) Market Update'); @anandsrinivasan has 418K. Posts 5-6 short Tamil-titled stock and gold clips a day ('Gold இன்னும் விழுமா?', 'HDFC-ல நடப்பது என்ன??'). Median only 14K, peak 'Jio IPO Market analysis' 134K. Lots of posts without designed hooks gives low per-reel reach.

- Number: median 14K
- Date: 2026-10-15 to 2026-10-20
- Source: <https://www.instagram.com/moneypechu/>
- Status: Own scrape (Apify)

**B.28** Other Tamil and Indian accounts checked. Nanayam Vikatan (Tamil business magazine) has 115K followers and posts mostly poster/image content. Finshots has 381K, mostly carousels. Abhi & Niyu has 2.6M, mixing carousels and reels. Agency lists name @financewithharish (Chennai, '1.4M') as a top Tamil Nadu finance creator, but this could not be verified. EconomIcon, listed as a Tamil Nadu business creator, is actually a Turkish account, so agency lists are unreliable.

- Date: 2026-09-14
- Source: <https://www.grynow.in/blog/top-finance-influencers-in-chennai-on-instagram.html>
- Status: Partly verified; treat creator directories as unreliable

**B.29** NukeIt platform facts (scrape and profile): 20.7K followers, verified, display name 'Nuke It | Marketing | Business', co-founders @prabha_nick_ and @swethasrinivasan._ (Swetha is the skit partner). Confirmed post dates: DYl8WgHOHRw 21 May; DY4a2CzPWzz 28 May (1.77M); DY9aIR1PYSW 30 May (1.16M); DZxALKivVOH 19 Jun; Da5EEuBvBtG 17 Jul (height); DbFkVETv2P2 22 Jul (Jana Nayagan, 308K); hiring reel DcyFiQYPXtX 2 Sep (263K, 971 comments); DeEbQVWDbiI 4 Oct (TOTO); DeUQF_4inOe 10 Oct (banks, 173K); DebtMpLgU0f 13 Oct (JioPC). Almost nothing was posted between 4 Aug and 25 Sep 2026.

- Number: 20.7K followers
- Date: 2026-10-20
- Source: <https://www.instagram.com/nuke.it._/>
- Status: Confirmed (scrape and profile)

**B.30** NukeIt runs hook and caption variant testing: 2-6 versions of each concept within 1-3 days, most of which don't appear on the public profile grid, so they are probably Trial Reels (inference). The winning version takes most of the views: banks 173K vs 25K/7.4K/6.2K/3.5K/3.3K; Jana Nayagan 308K/111K/22K; height 131K/34K/13K/1.6K; TOTO 52K/28K/1.7K/1.3K; JioPC 64K/63K/3.6K. Some concepts cap out low regardless (Halo Effect, 6 versions, best 7.8K; Dubai DIFC best 4.1K). Median across all 80 scraped posts is 7.5K; October's 32 posts have a median of 3.4K (still rising).

- Number: winner/runner-up ratio about 1.5-7x
- Date: 2026-06 to 2026-10-17
- Source: <https://www.instagram.com/nuke.it._/reels/>
- Status: Own scrape; whether these are Trial Reels is inferred, not confirmed

**B.31** Data caveat: some per-reel numbers in the transcript PDF don't match the live Apify play counts. DeVzpMBjIRS shows 110K in the PDF vs 25.3K play count; DeEbQVWDbiI 119K vs 51.6K; DZxALKivVOH 198K vs 115K. Others match (DY4a2CzPWzz, DY9aIR1PYSW, DbF3fpQPQ6X, Da5EEuBvBtG). The two sources may use different view metrics, or the PDF may have mixed up rows.

- Date: 2026-10-20
- Source: <https://www.instagram.com/reel/DeVzpMBjIRS/>
- Status: Discrepancy flagged; cause unknown

**B.32** NukeIt caption and CTA pattern: emoji plus question headline, then 'Watch till the end', then a keyword comment for the YouTube link ('Comment NUKE / CM / JioPC / NEET / GTA'), then 'Follow @nuke.it._ for hidden business breakdowns'. The comment-to-YouTube funnel shows up across peers too (Sharan 'APP', LLA 'UPI/RBI/NPS', Think School 'BUILD'). Share-specific CTAs appear in only about 11 of 68 NukeIt transcripts.

- Date: 2026-05 to 2026-10
- Source: <https://www.instagram.com/nuke.it._/>
- Status: Own analysis

**B.33** Money news peers were covering in Sept-Oct 2026 (from their captions, not independently checked): rupee down about 6% vs USD in 2026 and RBI's 3 measures; an NRI deposit drive at 6-7% that added $133B to reserves in 10 weeks and closed early; RBI repo raised from 5.25% to 5.5% ahead of Diwali EMIs; 17 fund houses pausing Gold ETF fund-of-fund (FoF) inflows before Dhanteras; Zoho no salary hikes citing AI costs; FM open to removing LTCG; UPI MDR charge debate; a big EPFO update; Jio IPO; Hormuz oil disruption; Vijay as Tamil Nadu CM with Jana Nayagan his farewell film.

- Date: 2026-09 to 2026-10-20
- Source: <https://www.instagram.com/financewithsharan/>
- Status: Unverified (creator captions); check each before scripting

**B.34** Anirudh Ravichander and Kavya Maran wedding (the hook the user suggested): as of late Aug 2026 reports, still not officially confirmed. Reported as a private destination wedding in Greece around 10-11 Nov 2026; actor Y G Mahendran's remarks in June 2026 were secondhand; Anirudh lightly dismissed the rumours in June 2025. Any reel should frame it as 'reported', and timing should target before or around 10 Nov.

- Number: 10-11 Nov 2026 (reported)
- Date: 2026-08 (reports)
- Source: <https://www.siasat.com/anirudh-kavya-maran-wedding-reported-date-destination-revealed-3526557/>
- Status: Unconfirmed

> **SUPERSEDED (21 Oct 2026):** this says the Anirudh-Kaviya wedding was not confirmed. The separate wedding check in the same run (`kaviya` in `reels_topic_research_and_factcheck.json`) found that the **reception is officially announced for 21 Nov 2026 in Chennai** (Telangana CMO post on X, 16 Oct 2026). The couple have not confirmed it themselves, so say "announced". The Greece ceremony (10-11 Nov) is still only "reported".

**B.35** SEBI rules (circular of 29 Jan 2025): stock-market educators may only use price data with a 3-month lag (covering names, tickers and screen shares). Unregistered creators cannot give investment advice or make performance claims, and SEBI-registered entities cannot associate with unregistered finfluencers. A later draft proposing a 30-day lag has not been confirmed as final. NukeIt should stay with business, economics and personal-finance explanations, not stock tips.

- Number: 3-month data lag
- Date: 2025-01-29
- Source: <https://www.storyboard18.com/social-media/sebi-cracks-down-on-finfluencers-with-new-rules-on-stock-market-education-55026.htm>
- Status: Confirmed; 30-day draft unconfirmed

**B.36** India context: India is Instagram's largest market, estimated at 413M to 553M users depending on the source (NapoleonCat, Jun 2026: about 553M). Instagram has tested opening the app directly on Reels in India and South Korea (Oct 2025) and a Reels-first feed on iOS (Oct 2026). Globally Reels are about 36.5% of Instagram time (Sensor Tower 2025).

- Number: about 553M (estimate)
- Date: 2025-10 to 2026-10
- Source: <https://stats.napoleoncat.com/instagram-users-in-india/2026/06/>
- Status: Estimates vary; Reels-first tests confirmed by trackers

**B.37** Authenticity in the AI era: in his end-2025 posts Mosseri wrote that 'authenticity is becoming infinitely reproducible' with AI, expects a shift toward rawer, less polished content, and said Instagram would label AI content and verify real media. An 'AI info' label was added to all posts in Jul 2026. On-camera, real-person skits like NukeIt's Swetha format fit this direction.

- Date: 2025-12-31 / 2026-01
- Source: <https://www.storyboard18.com/digital/instagram-chief-warns-ai-generated-content-will-flood-feeds-flags-fingerprinting-of-real-media-86899.htm>
- Status: Secondary coverage of Mosseri's posts

**B.38** Official Instagram reach tips: Reels must be 3 minutes or less to be recommended; avoid reposts and other apps' watermarks (your own logo is fine, per Mosseri); use the Remix tool to build on popular reels; put relevant keywords in captions, bio and hashtags for Search. Claims of 20-minute Reels in 2026 come only from blogs and conflict with each other.

- Number: 3 minutes
- Date: 2023-05-31 (still referenced)
- Source: <https://creators.instagram.com/blog/tips-for-improving-your-reach>
- Status: Confirmed primary; 20-minute claim unverified

## Part C: Dated news hooks for Oct-Nov 2026 (nowTrends)

- Agent: `scan:now`. Each hook notes which past NukeIt reel it must not repeat.
- Do not use hook C.21 (Diwali omni-bus fares): the user dropped omni-bus because the founder had already used it as an example.

### Summary (as written by the research agent)

I found 22 reel-ready news hooks for Oct-Nov 2026, dated and sourced. A few figures could not be checked, and the wedding date, ticket price and RTO numbers need care. Each point also notes which past NukeIt reel it must not repeat.

BACKDROP FOR EVERY MONEY TOPIC
- The US-Iran war and the Hormuz blockade (since 28 Feb 2026) are behind most price stories.
- Brent crude was about $102 on 2 Oct. The rupee is about 95 to the dollar.
- Wholesale inflation was 11.39% in September; retail inflation was 5.54%.
- RBI raised the repo rate to 5.50% on 7 Oct. It is the first hike since Feb 2023.
- C. Joseph Vijay has been TN Chief Minister since 10 May 2026. That makes cinema-pricing and freebie topics politically sensitive.

DATES TO POST AROUND
- 21-23 Oct: Jio IPO bidding.
- 28 Oct: WPL auction, Kochi.
- 6 Nov: Dhanteras.
- 8 Nov (Sunday): Diwali.
- About 10 Nov: Anirudh-Kavya Maran wedding in Greece. Reported only, not confirmed.
- Just after Diwali: the UPI merchant fee (MDR) starts.
- 15-16 Dec: IPL auction, Goa. Likely, not formally confirmed.
- 1 Jan 2027: the e-commerce 30-day "prior price" rule takes effect.

STRONGEST FITS FOR THE NUKEIT FORMAT
These match the format of their top reels (Swetha dialogue, a hidden economic idea with a name, a Tamil Nadu angle):
1. Jailer 2, "same film, three prices" (price discrimination):
   - Tamil Nadu ticket about Rs 180-190; Bengaluru up to Rs 1,600-2,000; US premiere about $27 (about Rs 2,500).
   - Overseas is 40.6% of the Rs 478 crore earned in 5 days.
2. Hook on the Anirudh-Kavya wedding, then turn to Sun TV's numbers. In Apr-Jun 2026, Sun TV earned Rs 630 crore from cricket against Rs 283 crore from TV ads. That is 2.2x, and ad revenue fell over the year. This is the fresh Sun Network angle you asked for.
3. "AI ate your RAM" (an AI tax):
   - The iPhone 17 rose from Rs 82,900 to Rs 99,900 after the iPhone 18 launch.
   - The iPhone 18 Pro costs Rs 50,600 more in India than in the US.
   - Zoho froze pay hikes because server prices went up 4x.
4. Iran war to Sivakasi:
   - Sulphur went from Rs 75 to Rs 140 a kg.
   - Crackers may cost 30-50% more, and production is down 25%.
5. Madurai fake-COD prank (Veeramani, a Rs 1.69 lakh TV). The money angle: who pays for a fake cash-on-delivery order.
6. Jio IPO, India's biggest at about Rs 30,213 crore, yet only about 2.9% of the company is on sale. Explain why so little is sold. Give no buy/sell advice.
7. UPI merchant fee, 0.4% on shop payments above Rs 2,000, put off until after Diwali. Must be a new angle versus their three earlier "how UPI earns money" reels.
8. The Rs 4,000/kg pistachio: the war is inside your Diwali dry-fruit box.

MAIN CAVEATS
- Box-office figures are Sacnilk/Koimoi trade estimates, not studio numbers.
- The wedding date and venue are reported only, and sources close to Kavya once called the reports false.
- The TN Rs 190 ticket cap was reported for Jana Nayagan; I found no general government order. For Jailer 2, about Rs 180 comes from a distributor's estimate.
- The US $27 ticket is my own estimate from advance-sales totals. Ticket ratios use about Rs 95 per dollar.
- COD return rates come from logistics-vendor blogs only.
- The WPL/IPL media-rights gap comes from lower-quality sites.
- Jio lot size is reported as 12 or 13 shares in different sources.
- No 2026 figures exist yet for Diwali bus or flight fares, Sivakasi total sales, or the central DA hike.
- The EMI example is my own calculation (Rs 50 lakh, 20 years, 8.00% to 8.25%). It is not a bank's quote.

AVOID REPEATING THESE PAST REELS
- How UPI earns money (3 reels).
- Modi's gold appeal (2) and bank-locker vs home gold.
- Will Jana Nayagan hit Rs 1,000 crore.
- Big Mac index. The iPhone price comparison is the same format, so give it a new frame.
- Gift economics. Do not do "Diwali gifts are wasteful".
- Freebies.
- Loan types.
- The Jio 11-rupee PC.

### Findings

**C.1** Jailer 2: one film, three prices. Tamil Nadu tickets are about Rs 180-190 by government rule. Bengaluru premium shows go up to Rs 1,600-2,000. US premiere tickets average about $27 (about Rs 2,500, my estimate from advance sales). So one US ticket is about 13 TN tickets, and overseas is 40.6% of the Rs 478 crore earned in 5 days. WHY REEL: price discrimination/regulation explained through Rajini. It pairs with TN's 5-shows-a-day rule change (26 May 2026). Avoid the '1000 crore' framing; they already did that for Jana Nayagan.

- Number: Rs 477.75 cr worldwide in 5 days (India gross Rs 283.75 cr, overseas Rs 194 cr); TN ~Rs 180-190 vs Bengaluru up to Rs 1,600-2,000 vs US ~$27
- Date: 2026-10-20 (Day 5 data); release 2026-10-15
- Source: <https://www.sacnilk.com/quicknews/Jailer_2_2026_Box_Office_Collection_Day_5>
- Status: Trade estimates (Sacnilk/Koimoi). Bengaluru prices from newsbytesapp; the TN Rs 180 is a distributor's estimate. US $27 is derived from ~$982K advance sales / 36,537 tickets

**C.2** Anirudh-Kavya Maran wedding as the hook, then pivot: Sun TV now earns more than twice as much from cricket as from TV ads. In Apr-Jun 2026, cricket income was Rs 629.83 cr against Rs 282.51 cr from ads, and ad revenue fell over the year. Same family: Sun Pictures produced Jailer 2 (Rs 478 cr in 5 days, Anirudh's music). Its streaming rights reportedly went to Amazon for Rs 160 cr, not to Sun's own Sun NXT. WHY REEL: the hook you asked for, giving a fresh Sun Network angle ('a TV company that isn't a TV company'). Post near 10 Nov.

- Number: Cricket Rs 629.83 cr vs ads Rs 282.51 cr (2.2x); ads down from Rs 289.94 cr; consolidated profit Rs 619 cr
- Date: Results 2026-08-12; wedding reported for 2026-11-10 (Greece)
- Source: <https://indiantelevision.com/television/sun-tv-network-q1-profit-rises-16-per-cent-as-revenue-climbs-13-per-cent/>
- Status: Sun TV numbers are from company results. Wedding date/venue are reported only (Siasat, 18 Aug 2026: https://www.siasat.com/anirudh-kavya-maran-wedding-reported-date-destination-revealed-3526557/); neither has confirmed it. The cricket figure is group-level

> **SUPERSEDED (21 Oct 2026):** this says the Anirudh-Kaviya wedding was not confirmed. The separate wedding check in the same run (`kaviya` in `reels_topic_research_and_factcheck.json`) found that the **reception is officially announced for 21 Nov 2026 in Chennai** (Telangana CMO post on X, 16 Oct 2026). The couple have not confirmed it themselves, so say "announced". The Greece ceremony (10-11 Nov) is still only "reported".

**C.3** The 'AI tax' on your phone: Apple raised the iPhone 17 from Rs 82,900 to Rs 99,900 after the iPhone 18 launch. The iPhone 18 Pro is Rs 1,64,900, Rs 30,000 more than the 17 Pro, and Rs 50,600 more than in the US. Memory chip (DRAM) prices nearly doubled because AI data centres buy them up; laptops rose 15-30%. WHY REEL: counterintuitive (an old phone got costlier), festive-purchase timing, ties AI to your wallet. Different topic from their Big Mac reel, though the price-comparison format is similar.

- Number: iPhone 17 +Rs 17,000 (+20.5%); 18 Pro Rs 1,64,900 vs ~Rs 1,14,300 in US; DRAM ~2x in a year
- Date: 2026-09-10 (prices); 2026-06-01 (memory crunch)
- Source: <https://www.communicationstoday.co.in/apple-raises-iphone-prices-sharply-in-india-with-iphone-18-launch/>
- Status: Confirmed launch prices. US comparison from Deccan Chronicle (https://www.deccanchronicle.com/amp/technology/iphone-18-pro-prices-countries-where-they-are-cheaper-than-india-1986374); memory data from Business Today/Counterpoint (https://www.businesstoday.in/amp/technology/news/story/memory-crunch-supply-shocks-set-stage-for-smartphone-laptop-price-hikes-in-india-534271-2026-06-01)

**C.4** Zoho (a Chennai-born firm) froze all 2026 pay hikes. Sridhar Vembu cited a 4x jump in server prices plus AI costs, and said the outlook for software jobs is 'grim'. The flip side: TCS added 4,258 staff in Jul-Sep (598,056 total) and runs an AI business worth $3.1B a year. WHY REEL: AI-jobs fear with a local face. The paradox: AI raises costs for software-product firms but earns money for service firms. Hook for the Tamil IT audience before appraisal season.

- Number: 4x server price rise; no pay hike; 18 months of zero headcount growth; TCS AI revenue $3.1B a year
- Date: 2026-10-12/13 (Zoho); 2026-10-08 (TCS Jul-Sep results)
- Source: <https://www.digit.in/news/general/zoho-freezes-salary-hikes-amid-rising-ai-costs-vows-to-avoid-mass-layoffs.html>
- Status: Confirmed (Vembu's X post, covered by several outlets). TCS: https://www.businesstoday.in/markets/stocks/story/tcs-adds-4258-employees-in-q2-marks-third-quarter-of-headcount-addition-560460-2026-10-08

**C.5** Iran war to Sivakasi: sulphur, a cracker raw material, went from about Rs 75/kg to Rs 140/kg at its peak (now ~Rs 100). Overall raw-material costs are up ~30%, so crackers may cost 30-50% more in some categories (15-20% at retail). A Sivakasi unit reported production down 25% with a worker shortage. Sivakasi makes ~90% of India's crackers, and 2025 sales were ~Rs 7,000 cr. The northeast monsoon started 15 Oct with Chennai rain alerts, a risk to sales. WHY REEL: a Tamil Nadu supply-chain chain reaction (Hormuz to pattasu) right before Diwali.

- Number: Sulphur Rs 75 to Rs 140/kg; prices +30-50%; production -25%
- Date: 2026-10-16 (prices); 2026-09-26 (production)
- Source: <https://lapaasvoice.com/diwali-2026-firecracker-prices-may-rise-30-50-as-costs-surge/>
- Status: Secondary sources; no official 2026 industry total yet. Production quote: https://www.newkerala.com/news/a/tamil-nadu-sivakasi-firecracker-units-ramp-up-production-628.htm

**C.6** Madurai influencer Veeramani posted his address asking followers for Diwali sweets. Pranksters flooded him with cash-on-delivery orders from Amazon, Flipkart, Swiggy and Zomato: a Rs 1.69 lakh TV, fridges, phones, and claimed screenshots of JCBs and 'tanks'. He reportedly fled home. WHY REEL: viral and local. The money angle: who pays for a fake COD order? COD has 25-40% return-to-origin rates vs 2-3% for prepaid, and that cost is built into everyone's prices. Fake COD orders have no cost to the person placing them.

- Number: Rs 1.69 lakh TV order; reportedly 15 orders in 30 minutes; COD return rate 25-40% vs prepaid 2-3%
- Date: 2026-10-13
- Source: <https://www.businesstoday.in/latest/photo/asked-for-diwali-sweets-got-rs1-69-lakh-tv-indian-influencers-prank-turns-into-nightmare-561293-2026-10-13>
- Status: Incident confirmed (DT Next, Deccan Chronicle, Gulf News). JCB/tank claims unverified; no company or police response reported. Return rates are logistics-vendor estimates

**C.7** Jio Platforms IPO opens 21 Oct: India's biggest IPO ever (~Rs 30,213 cr, above Hyundai's Rs 27,870 cr) at a ~Rs 10.3 lakh crore valuation, yet only ~2.9% of the company is sold, all as new shares. WHY REEL: very timely. Explain why Ambani sells such a small slice, and that the lot size (~Rs 13,400-13,800) makes it 'affordable'. The hook is the minimum investment. No buy/sell advice. Different topic from their Jio 11-rupee PC reel.

- Number: Price band Rs 1,065-1,119; issue ~Rs 30,213 cr; 27 crore shares; valuation ~Rs 10.3 lakh cr
- Date: Bidding 2026-10-21 to 23; listing ~2026-10-28/29
- Source: <https://www.theweek.in/news/biz-tech/2026/10/14/jio-ipo-2026-or-reliance-files-rhp-papers-latest-details-on-price-price-band-and-key-dates.amp.html>
- Status: Confirmed via red herring prospectus coverage. Lot size reported as 12 shares (Groww) or 13 (The Week); listing date varies 28 vs 29 Oct

**C.8** UPI merchant fee: NPCI was due to start a 0.4% fee (MDR) on shop payments above Rs 2,000 on 15 Oct. It is capped at Rs 300, with a flat Rs 5 for railways/telecom/insurance/fuel. On 13 Oct it was put off until after Diwali 'keeping in mind the festive season'. Person-to-person transfers and payments under Rs 2,000 stay free (~95%+ of shop payments). WHY REEL: a fresh sequel to their highest-performing UPI-business-model reels. Angle: 'UPI free era ends after Diwali', and why the timing was political. Who pays: the merchant, not you, but prices may absorb it.

- Number: 0.4% above Rs 2,000; cap Rs 300; ~4% of merchant transactions affected
- Date: 2026-10-13 (deferral); announced 2026-09-15
- Source: <https://www.theweek.in/news/biz-tech/2026/10/13/npci-defers-upi-mdr-until-after-diwali.html>
- Status: Confirmed deferral; new start date not yet notified. Cap/flat-fee details: https://morungexpress.com/npci-reveals-mdr-on-upi-payments-above-rs-2000-from-oct-15-small-merchants-continue-to-benefit

**C.9** Fake-discount trick, explained: from 1 Jan 2027, shopping sites must show a 'prior price', the lowest price in the 30 days before a sale. They also must label paid listings and stop misleading search results and manipulative design tricks (dark patterns). This Diwali's Big Billion Days / Great Indian Festival still runs under the OLD rules. WHY REEL: the price-anchoring scam (raise the price, then 'cut' it), useful for viewers during festive sales. The National Consumer Helpline logged 5,11,196 e-commerce complaints in 2025 (~29% of all).

- Number: 30-day lowest price rule; 7 new rules; 5,11,196 e-commerce complaints in 2025
- Date: Notified 2026-09-10; effective 2027-01-01
- Source: <https://www.republicworld.com/india/online-shopping-to-change-from-2027-7-new-rules-you-need-to-know-2026-09-10-136746>
- Status: Confirmed notification (Consumer Protection (E-Commerce) Amendment Rules 2026); official gazette text not checked

**C.10** Gold at Rs 1,11,040 per sovereign in Chennai (22K, Rs 13,880/g on 10 Oct), heading into Dhanteras (6 Nov). Import duty went from 6% to 15% on 13 May 2026 (~18.45% effective with GST). Demand fell ~70% in late May, and Chennai customs is bracing for smuggling again. WHY REEL: a fresh gold angle versus their two Modi-appeal reels. Show how a duty hike creates smugglers (duty arbitrage), plus the Dhanteras dilemma at 24K ~Rs 1.51 lakh/10g vs Rs 1.21 lakh last Dhanteras (+25%).

- Number: Rs 1,11,040/sovereign; duty 6% to 15%; demand -70% (IBJA, May)
- Date: 2026-10-10 (price); 2026-05-13 (duty)
- Source: <https://www.dtnext.in/news/chennai/chennai-gold-price-rises-by-rs-520-on-october-10-2026-check-todays-gold-silver-rate>
- Status: Price confirmed (DT Next). Duty/demand: https://www.businesstoday.in/amp/personal-finance/news/story/pm-modis-appeal-working-gold-demand-drops-70-after-duty-hike-rising-costs-534132-2026-05-31. Smuggling: https://www.dtnext.in/amp/story/news/chennai/duty-hike-customs-gear-up-for-surge-in-gold-smuggling-up-surveillance-at-chennai-airport (undated). No Oct 20 price found

**C.11** Festival EMI trap: RBI raised the repo rate to 5.50% on 7 Oct, its first hike since Feb 2023, citing crude prices and the rupee. The Governor said a rate cut is 'off the table'. At the same time, Amazon says 1 in 2 festive-sale buyers paid by EMI. Example: a Rs 50 lakh, 20-year loan going from 8.00% to 8.25% raises the EMI ~Rs 781/month (~Rs 1.87 lakh over the full loan), or banks stretch the tenure instead. WHY REEL: personal-money urgency; 'no-cost EMI' plus rising rates.

- Number: Repo 5.25% to 5.50%; 1 in 2 Amazon buyers used EMI; ~+Rs 781/month on a Rs 50L loan (my calculation)
- Date: 2026-10-07 (RBI); 2026-10-10 (Amazon)
- Source: <https://www.angelone.in/news/economy/rbi-increases-repo-rate-to-5-50-first-hike-since-february-2023>
- Status: RBI hike confirmed. Amazon EMI share is company-reported (https://www.medianews4u.com/amazon-great-indian-festival-2026-claims-100-yoy-growth-in-shopping-volume/). The EMI example is a calculation, not a bank quote

**C.12** Onions up 191% in a year, garlic up 98.7%, spices at a record 34.3% (wholesale prices, Sep 2026). Headline wholesale inflation is 11.39%, a 6-month high. Yet traders' body CAIT expects record festive spending of Rs 7 lakh crore (+15-18%). WHY REEL: the 'we still spend in a crisis' paradox, like their top Men's Underwear Index / condom reels. Possible named idea: the lipstick effect / festival spending. Tamil hook: Koyambedu onions at Rs 60/kg.

- Number: Wholesale inflation 11.39%; onion +191% YoY; CAIT festive estimate Rs 7 lakh cr (2025: Rs 6.05 lakh cr)
- Date: 2026-10-14/15
- Source: <https://news.webindia123.com/news/articles/Business/20261015/4511141.html>
- Status: Wholesale inflation confirmed (govt data via Business Today: https://www.businesstoday.in/latest/economy/story/wholesale-inflation-rises-to-11-39-in-september-from-augusts-9-9-on-higher-fuel-food-prices-561503-2026-10-14). CAIT figure is a trade-body projection: https://www.businesstoday.in/industry/story/festive-sales-to-cross-rs-7-lakh-crore-caits-praveen-khandelwal-says-inflation-unlikely-to-dampen-consumer-spending-561588-2026-10-14

**C.13** Your Diwali dry-fruit box has the Iran war inside it. Peshawari pistachios (used in sweets) hit a record ~Rs 4,000/kg. In-shell pistachios are +74% YoY (Rs 1,650/kg), and almonds +20-40% vs last Diwali, due to Iran/Afghan supply, freight and the weak rupee. This happened even after the GST cut from 12% to 5%. WHY REEL: tangible gifting item, global-to-local chain, timely for corporate gifting.

- Number: Pistachio ~Rs 4,000/kg (record); in-shell +74% YoY; almonds +20-40%
- Date: 2026-10-07
- Source: <https://www.freshplaza.com/asia/article/9880647/nut-and-dry-fruit-prices-rise-up-to-70-in-india-during-festive-season/>
- Status: Secondary (relays Economic Times trade quotes)

**C.14** Why your sweet-shop and hotel bills went up while your home gas didn't: the 19 kg commercial LPG cylinder rose again on 1 Oct to Rs 2,810 in Delhi (+Rs 62.50; Hyderabad Rs 3,065). Home LPG has been held at Rs 942 since 7 June. WHY REEL: an explainer on cross-subsidy and the 'hidden inflation' in Diwali sweets and tea-shop prices; a Swetha dialogue at a sweet shop.

- Number: Commercial LPG Rs 2,810 (Delhi) vs domestic Rs 942
- Date: 2026-10-01
- Source: <https://www.goodreturns.in/news/lpg-gas-cylinder-prices-hiked-october-1-2026-19-kg-commercial-lpg-prices-up-rs-62-71-50-city-wise-1538497.html>
- Status: Confirmed by multiple outlets; Chennai-specific rate not pulled

**C.15** WPL auction on 28 Oct in Kochi: 63 players retained, 27 slots open. Teams have only Rs 1.00-3.65 cr left of a Rs 15 cr total budget each. Compare: Rishabh Pant's IPL salary is Rs 27 cr vs Smriti Mandhana's Rs 3.5 cr. WHY REEL: the 'why women cricketers earn 8x less' economics. Pay follows media-rights money: IPL Rs 48,390 cr vs WPL Rs 951 cr (~50x). Timely the week of the auction.

- Number: Rs 15 cr team budget; UP Warriorz has the most left at Rs 3.65 cr; 27 slots
- Date: Auction 2026-10-28; data 2026-09-28
- Source: <https://www.newkerala.com/news/a/wpl-2027-63-players-retained-27-slots-remain-444.htm>
- Status: Retention data confirmed across outlets. Salary and media-rights comparison from lower-quality sources; verify

**C.16** IPL 2027 auction is likely on 15-16 Dec in Goa, the first in India after three overseas editions and the last small (mini) auction of the 2023-27 cycle. Retention deadline is usually late November. CSK has parted ways with coach Stephen Fleming after 18 years; Dhoni skipped IPL 2026 and has made no decision on 2027. WHY REEL: a later window (Nov-Dec). Possible angles: why franchises want small auctions, or what CSK loses or gains without Dhoni, brand value versus wins.

- Number: Dec 15-16 (likely); 3 previous auctions overseas
- Date: 2026-09-23 (announcement)
- Source: <https://www.deccanchronicle.com/sports/ipl-2027-auction-to-be-held-in-goa-in-december-1989949>
- Status: Venue confirmed by BCCI; dates 'likely', not official. Dhoni status: https://www.mykhel.com/cricket/will-ms-dhoni-play-for-csk-in-ipl-2027-latest-update-on-ex-india-captain-revealed-chennai-super-king-451815.html

**C.17** The 2026 economics Nobel went to Robert Hall and Michael Woodford for showing that the economy runs on millions of household and business decisions. Woodford's best-known idea: what a central bank SAYS steers the economy as much as what it does ('forward guidance'). Tie it to the RBI Governor saying a rate cut is 'off the table' after the 7 Oct hike. WHY REEL: an explainer that makes a Nobel useful and links it to this month's RBI news.

- Number: 12 million Swedish crowns prize; RBI repo 5.50%
- Date: 2026-10-12
- Source: <https://scmp.com/news/world/europe/article/3370605/robert-hall-michael-woodford-win-2026-nobel-prize-economics>
- Status: Confirmed. The forward-guidance framing is my interpretation of their work

**C.18** Chennai is ~15% of India's data-centre capacity and adding AI-ready campuses in Siruseri (e.g., STT GDC's 45 MW, Rs 4,200 cr). TN is now rethinking its incentives because these centres use a lot of water and power but create very few jobs. India's data-centre water use is ~150 bn litres (2025), heading to ~358 bn by 2030. WHY REEL: 'ChatGPT drinks Chennai's water'. A local, timeless-ish AI story; pairs with the server-price surge Zoho cited.

- Number: ~15% of India DC capacity; Rs 4,200 cr STT GDC; 150 bn to 358 bn litres water
- Date: 2026 (rolling coverage)
- Source: <https://www.downtoearth.org.in/science-technology/the-hidden-cost-of-chennais-data-centre-boom-can-the-city-afford-ais-water-and-power-hunger>
- Status: Mix of company releases and commentary; no official Chennai-only water figure found

**C.19** Gold loans (Rs 4.6 lakh cr) are now Rs 1.6 lakh cr larger than all credit-card debt (~Rs 3 lakh cr). Much of the growth comes from gold prices rising on the same jewellery: the average gold-loan size doubled from Rs 98K (FY23) to Rs 1.96 lakh (FY26). RBI's new tiered limits allow up to 85% of gold value on loans up to Rs 2.5 lakh (from 1 Apr 2026). WHY REEL: 'Indians swipe gold, not cards' at Diwali, a TN-relevant habit. Adjacent to their '95% took a loan' reel, so frame it as a credit-culture story.

- Number: Gold loans Rs 4.6 lakh cr vs credit cards ~Rs 3 lakh cr
- Date: 2026-05-19
- Source: <https://www.angelone.in/news/economy/gold-loans-surpass-credit-card-debt-in-india-by-1-6-lakh-crore>
- Status: Based on Zerodha Capital / bank data; other trackers give different totals

**C.20** The real cost of 'free 200 units': CM Vijay's first decision (10 May 2026) costs about Rs 1,730 cr a year (Rs 1,545 cr approved for FY27). The state's total home-power subsidy may cross Rs 10,100 cr this year. WHY REEL: a numbers follow-up to their freebies reel, so use a new angle (who actually pays, per household). Politically sensitive: keep it neutral and data-led.

- Number: Rs 1,730 cr/yr allocation; Rs 1,545.14 cr FY27; total subsidy ~Rs 10,100 cr
- Date: 2026-05-29
- Source: <https://solarquarter.com/2026/05/29/tnerc-approves-%e2%82%b91545-14-crore-subsidy-as-tamil-nadu-expands-free-electricity-benefit-up-to-500-units/>
- Status: Confirmed by the state power regulator (TNERC); the total-subsidy estimate is from power officials via The Hindu. Risk: overlaps their freebies topic

**C.21** Diwali bus-fare surge: Diwali is Sunday 8 Nov. Peak outbound days are 5-7 Nov and returns 10-11 Nov, with buses mostly from the Kilambakkam terminal. In past seasons, private omni buses charged Rs 2,000-4,400 extra on Chennai-Tirunelveli (2024). In 2025, TN fined operators Rs 43.55 lakh across 357 inspections. WHY REEL: dynamic pricing / 'why your bus ticket triples'. Very relatable for Chennai migrants.

- Number: Rs 2,000-4,400 extra (2024); Rs 43.55 lakh fines / 357 inspections (2025)
- Date: Booking opened 2026-09-09; past-year data
- Source: <https://www.dtnext.in/explainer/tnstc-deepavali-2026-bus-booking-release-date-routes-return-booking-tips>
- Status: No 2026 fare or special-bus figures yet. Past-year numbers: https://newstodaynet.com/2025/10/18/omni-buses-fined-rs-43-55-lakh-after-357-inspections/ and https://thesouthfirst.com/tamilnadu/deepavali-time-bus-fares-skyrocket-as-private-operators-make-hay/

**C.22** Gulf money and the war: about 1.1 million Indians returned from the Gulf between 28 Feb and end-April 2026 after the US-Iran war began. The World Bank sees Gulf growth falling to 1.3% in 2026 from 4.4%, and remittances (>$50B a year from the Gulf) are softening, with Kerala and Tamil Nadu most exposed. WHY REEL: an emotional, TN-relevant 'Diwali without Dubai money' angle. Older data, so use it only as a backgrounder.

- Number: ~1.1 million returnees (Feb 28-Apr); Gulf growth 1.3% (2026)
- Date: 2026-05-22
- Source: <https://finance.yahoo.com/news/analysis-indias-job-engine-strains-034227056.html>
- Status: Reuters analysis, May 2026; no newer TN-specific data found

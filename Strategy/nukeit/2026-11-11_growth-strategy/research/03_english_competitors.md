> Research report from the NukeIt growth strategy run of 11 Nov 2026 (see this folder's README).
> Kept as the research pass wrote it. Paths like `data/...` point to `data/` in this folder; only the key
> tables were kept there (raw downloads, thumbnails and caption dumps were left out for size).

## English benchmark channels for NukeIt (data pulled 11 Nov 2026)

- `raw/search*`: 12 discovery searches
- `raw/probe`: 21 candidate channels, first 20 uploads each
- `raw/tabs`: videos, Shorts and uploads lists for 13 channels
- `raw/videos`: 26 single-video pulls
- `analysis/*.json` and `*_table.md`
- `transcripts/`: 13 caption files
- `thumbs/` plus `thumbs/sheets/`: 33 thumbnails
- Scripts are in `.../scratchpad/scripts_ec/`.

**Caveats:**
- View counts from the channel lists are rounded, and dates are approximate. Videos shown as "1 year ago" can be 12-23 months old, so I left them out of every 12-month window.
- I could not get subscriber history (Social Blade returned 403). "Momentum" means median views in the last 6 months vs months 6-12.

**Full Disclosure is verified:** @FullDisclosure. (UCf_XYgupvdx7rA44Ap3uI5w, 476K subs). It is an Indian English channel on economics, careers and money, hosted by Lavina Kamath, and says on air it is in the "Zerodha Media Network".

**Left out:**
- **Magnates Media:** dormant. Its last long-form upload was 12 Sep 2025.
- **Business Casual:** nothing new in about 4 years.
- **Shivanshu Agrawal:** 2.01M subs and a 3.85M median, but the audio is Hindi.
- **Abhi and Niyu:** titles say "explained in Hindi".
- **Mohak Mangal and Finshots:** @MohakMangal returned 404 and @finshots has no videos tab, so I could not measure them.

### Channel table

"LF" means long-form. "Core" means 45 minutes or shorter.

| Channel | Subs | LF in last 90 days | LF median (last 20) | Views per sub | Median length now (40-60 videos ago) | Shorts share (180d) | Shorts median (last 30) | Momentum |
|---|---|---|---|---|---|---|---|---|
| Think School @ThinkSchool | 6.62M | 19 core + 9 over 45 min | 1.50M | 0.23 | 19.0 min (core 17.1) vs 18.6 | 57% | 80K | +33% |
| Aevy TV @aevytv | 1.63M | 3 | 864K | 0.53 | 24.5 vs 20.2 | 94% | 258K | +41% |
| Full Disclosure @FullDisclosure. | 476K | 1 | 194K | 0.41 | 21.8 | 89% | 20K | -59% |
| Backstage with Millionaires | 1.08M | 17 | 99K | 0.09 | 12.1 vs 11.6 | 13% | 20K | +29% |
| Anurag Bansal @ByAnuragBansal | 309K | 11 | 80K | 0.26 | 15.7 vs 11.2 | 72% | 20K | -26% |
| Off Angle @OffAngleTV | 58K | 12 | 20K | 0.35 | 11.9 vs 11.6 | 0% | none | +19% |
| How Money Works | 1.76M | 11 | 839K | 0.48 | 19.5 vs 14.7 | 0% (none since ~2023) | none | -13% |
| Modern MBA | 846K | 3 | 292K | 0.35 | 45.3 vs 35.0 | 0% | none | +88% |
| Company Man @companyman114 | 1.80M | 13 | 180K | 0.10 | 11.5 vs 11.7 | 0% | none | +34% |
| Johnny Harris | 8.01M | 2 core + 4 over 45 min | 3.55M | 0.44 | 43.7 (core 33) vs 24.3 | 62% | 489K | +19% |

For scale: NukeIt's long-form median is about 14K and its Shorts median about 60K.

### The most important insights

1. **Decline beats rise.** Failure or decline titles beat the channel median at all five channels with enough of them:

   | Channel | Decline | Rise |
   |---|---|---|
   | Off Angle | 2.94× (n=15) | 1.06× (n=2) |
   | Backstage | 1.63× | 0.82× |
   | Modern MBA | 1.56× | 1.00× |
   | Company Man | 1.16× | 0.72× |
   | Think School | 1.15× | 0.84× |

   "How X built…" titles also sit below median at Anurag Bansal (0.94×).
2. **India's biggest English outliers are brands people buy, with a paradox in the title.** These are views versus each channel's own median:
   - Bewakoof's end: 38.8× (Off Angle, 659K)
   - boAt failing: 14.9× (Backstage, 1.0M)
   - Milky Mist "₹11,000 Cr dairy without selling milk": 12.1× (Anurag Bansal, 1.0M). Milky Mist is a Tamil Nadu company.
   - Indian beauty brands failing: 11.5×
   - Toyota selling Maruti cars: 6.5×
3. **Two cadence models work; the middle one fails.**
   - Weekly or faster at 11-20 minutes works: Think School about 1.75 a week; Backstage, How Money Works, Company Man, Anurag Bansal and Off Angle about 1 a week.
   - So do monthly flagship videos carried by a Shorts engine (Aevy TV: 94% Shorts, 258K Shorts median, highest views per sub) or by a premium niche (Modern MBA: 45 minutes, +88%).
   - Full Disclosure is monthly with no Shorts engine, and has the steepest drop (-59%).
4. **Think School has changed recently.**
   - Podcasts and masterclasses are now in the main feed: 17 videos over 45 minutes in 180 days. They earn 0.66× the median, against 1.30× for case studies of 30 minutes or less.
   - Core length is stable at about 17 minutes.
   - The "Case Study" tag is now in only 8% of the last 50 titles, against 61% across the 199 in the repo.
   - It posts about 3 Shorts a week, with an 80K median against a 730K mean.
   - Views are still accelerating (+33%).
5. **Mid-size channels are getting longer:**

   | Channel | Earlier → now |
   |---|---|
   | How Money Works | 14.7 → 19.5 min |
   | Anurag Bansal | 11.2 → 15.7 min |
   | Aevy TV | 20.2 → 24.5 min |
   | Modern MBA | 35 → 45 min |
   | Johnny Harris | 24 → 44 min |

   The 11-12 minute weekly channels (Company Man, Backstage, Off Angle) hold steady.
6. **Shorts split by geography.**
   - Indian channels lean on Shorts: Think School 57%, Aevy TV 94%, Full Disclosure 89%, Anurag Bansal 72%.
   - US business-story channels have dropped Shorts or never used them.
   - Shorts medians sit far below the means: Full Disclosure 20K median vs a 17M "ACCA" Short; Think School 80K vs a 15M AI Short. Both look like possibly paid promotion, but I can't verify that.
   - NukeIt's 60K Shorts median already beats Anurag Bansal, Full Disclosure and Backstage (about 20K each).
7. **Anurag Bansal's Shorts are ad and marketing breakdowns**, a template that fits NukeIt's marketer founder: "Genius move by Vaseline!" 635K; "MRF's Smartest Virat Kohli Ad" 607K; a celebrity-ad Short at 1.7M.
8. **Every hook puts a paradox or peak number in the first ~10 seconds.** The explicit question comes later:

   | Channel | Video | Question at |
   |---|---|---|
   | How Money Works | Debt default | 0 s |
   | Backstage | boAt | 42 s |
   | Anurag Bansal | Toyota/Maruti | 72 s |
   | Think School | BlackRock | ~95 s, after a TV-clip montage |
   | Full Disclosure | Taxes | 102 s |
   | Aevy TV | Delhi pollution | ~102 s |
   | Modern MBA | Buffets | ~4 min |

   - Think School's 95 s is estimated from word count; the montage claims BlackRock owns more of Nvidia than Jensen Huang does.
   - Aevy TV's Delhi video opens on "94 of the 100 most polluted cities are in India" at 10 s.
   - Modern MBA's four-minute wait suits only its 45-minute audience.
9. **Sponsor placement varies:**
   - Company Man reads at 0 s.
   - Think School reads at about 1:50, right after the question and tied to the topic (Vested on the BlackRock video).
   - How Money Works and Full Disclosure read at about 8.5-10 minutes.
   - Aevy TV reads at about 21 minutes.
   - Wispr Flow sponsored Aevy TV, Full Disclosure and Anurag Bansal in the same Oct-Nov window.
10. **Zerodha's "01" media network backs three of the five India-focused channels** (Backstage, Anurag Bansal, Full Disclosure), and each says so on air. I could not find the terms or whether it takes regional-language creators.
11. **These English channels already reach Tamil viewers in Tamil audio.** Videos from Think School, Aevy TV, Backstage, How Money Works, Company Man and Johnny Harris carry a Tamil audio track, among 17-22 languages per video. This is consistent with YouTube's automatic dubbing. NukeIt has to win on native Tamil references, Tamil Nadu brands and voice, not on language alone.
12. **Thumbnails: Indian channels show a face; US business-story channels mostly don't.**
    - Host faces: Aevy TV, Full Disclosure, Anurag Bansal, Off Angle. Backstage uses founders' faces; Think School uses the protagonist's face.
    - No host face: Company Man (logos and products), Modern MBA (product photography), How Money Works (news photos with a sarcastic quote). Johnny Harris is the exception.
    - Shared elements: a brand asset or logo, 2-4 words, one red or yellow accent, and often a "?" ("Downfall?", "CRISIS?", "AI CRASH HAS BEGUN?", "GERMANY IS OVER?").
13. **Titles:**
    - Think School alone runs 87-character, 15-word, two-part titles (94% use a `|` or `:`). Every other channel sits at 33-54 characters (6-9 words).
    - Naming a brand is the norm for brand-story channels: Company Man 98%, Backstage 88%, Anurag Bansal 74%, Think School 72%.
    - Questions lift views at Think School (1.24× vs 0.90×) and Company Man (1.19× vs 0.72×).
    - India-anchored titles do better at Anurag Bansal (1.39× vs 0.96×).
14. **Repeatable formats and owned products sustain these channels:**
    - Repeatable title or series formats: Company Man's five title templates; Backstage's numbered weekly news show (which earns only 0.83×); Modern MBA's "Economics of X".
    - Owned products and assets:
      - Aevy TV: an editing school
      - Backstage: the Finanjo loan app
      - Think School: a podcast
      - Modern MBA: website write-ups
      - Company Man: Patreon plus audience topic voting
      - How Money Works: a newsletter and podcast
      - Johnny Harris: the Newpress network, and a public sources doc for every video
15. **High-cost mini-movies are fragile.** Magnates Media (1.86M subs, 658K median, 31-minute documentaries) has been silent for 14 months.

### What NukeIt can transplant
- A **"What went wrong with [brand you use]?"** series, and a **"strange Tamil Nadu business"** series in the Milky Mist pattern.
- **Hook timing:** a paradox in the first 10 seconds and the question by 45-60 seconds.
- **Length and cadence:** 10-15 minutes, with at least one long-form video a week.
- **Shorts** as marketing and ad breakdowns that point to the long-form videos.
- **Thumbnails:** the host's face plus the real brand asset, 2-3 words ending in "?", one red accent, optionally then-vs-now.
- **Titles:** brand + ₹ figure + contradiction, 60 characters or fewer.
- **Think School's explanation devices:** a toy model with a local character, maths spoken aloud, familiar comparisons for big numbers.
- **Trust:** sources in the description and "not sponsored by" disclaimers.
- **Later:** topic-matched sponsors placed after the question, and a pitch to fintech creator networks.

### What not to copy
- 40-60 minute videos or podcasts in the main feed.
- A monthly cadence without a team and a working Shorts engine.
- Think School's long "DIRTY/EVIL" titles.
- US-meme irony like How Money Works' titles.
- Off Angle's drift into society topics.
- A news roundup as the main format.
- Paid promotion to inflate Shorts.

---

## Part B: full text of `research/english_competitors/findings.md` (please save)

# English-language benchmark channels for NukeIt: what the data says

*Pulled 11 Nov 2026 with yt-dlp (flat channel lists, uploads playlists, 26 single-video pulls), youtube_transcript_api (13 caption files) and 33 thumbnails. Think School's hooks come from the repo's 199-transcript decode; I did not download its transcripts again.*

**Read the numbers with these limits in mind.**
- View counts from the channel lists are rounded.
- Dates are approximate. "1 year ago" can mean 12-23 months, so those videos are left out of every 12-month window.
- Seven collab videos had no view count in the lists; I filled them from single-video pulls.
- View statistics leave out videos less than 7 days old.
- "Momentum" is median views in the last 6 months vs months 6-12. It is a stand-in for growth, because Social Blade returned 403 and I had no subscriber history.

## 1. Selection

**The 10 profiled channels:**
1. Think School (UCKZozRVHRYsYHGEyNKuhhdA)
2. Aevy TV (UCA295QVkf9O1RQ8_-s3FVXg; English is the original audio)
3. **Full Disclosure** (UCf_XYgupvdx7rA44Ap3uI5w, @FullDisclosure., 476K). Indian English channel on economics, careers and power structures. Host Lavina Kamath; Zerodha Media Network member. Found via the search "full disclosure business documentary".
4. Backstage with Millionaires (English original audio)
5. Anurag Bansal
6. Off Angle by Aaditya Iyengar (58K, NukeIt's size)
7. How Money Works
8. Modern MBA
9. Company Man (UCQMyhrt92_8XM0KgZH6VnRg; the handle @companyman is a different, dead channel)
10. Johnny Harris

**Measured but not profiled:**
- Magnates Media: 1.86M subs. Last long-form upload 12 Sep 2025.
- Wendover: 4.92M subs, 1.05M median.
- Economics Explained: 2.89M subs, 728K median.

**Checked on their first 20 uploads only:**
- PolyMatter: 1.93M subs, 209K median.
- Business Casual: 1.15M subs. Newest upload about 4 years old.
- Varun Mayya: 1.19M subs.

**Excluded because the audio is Hindi:**
- Shivanshu Agrawal: 2.01M subs, 3.85M median. Auto-captions are Hindi on both videos checked.
- Abhi and Niyu: titles say "explained in Hindi".
- Dhruv Rathee.

**Could not be found:** @MohakMangal returned 404, and @finshots has no videos tab.

## 2. Metrics

Core = 45 minutes or shorter. Shorts are dated from the uploads playlist.

| Channel | Subs | LF 90d (core + over 45 min) | LF 180d | Shorts 90d / 180d | Shorts share, 180d | LF median, last 20 (mean) | Views/sub | Shorts median, last 30 (mean) | Length now vs 40-60 ago | Momentum |
|---|---|---|---|---|---|---|---|---|---|---|
| Think School | 6.62M | 19 + 9 | 62 | 23 / 81 | 57% | 1.50M, core 1.70M (1.66M) | 0.23 | 80K (730K) | 19.0 (core 17.1) vs 18.6 | 842K vs 634K (+33%) |
| Aevy TV | 1.63M | 3 | 7 | 46 / 102 | 94% | 864K (946K) | 0.53 | 258K (369K) | 24.5 vs 20.2 | 952K vs 677K (+41%) |
| Full Disclosure | 476K | 1 | 5 | 16 / 42 | 89% | 194K (279K) | 0.41 | 20K (592K) | 21.8 vs n/a | 155K vs 382K (-59%) |
| Backstage | 1.08M | 17 | 40 | 0 / 6 | 13% | 99K (124K) | 0.09 | 20K | 12.1 vs 11.6 | 80K vs 62K (+29%) |
| Anurag Bansal | 309K | 11 | 24 | 33 / 61 | 72% | 80K (144K) | 0.26 | 20K (137K) | 15.7 vs 11.2 | 81K vs 110K (-26%) |
| Off Angle | 58K | 12 | 24 | 0 | 0% | 20K (36K) | 0.35 | n/a | 11.9 vs 11.6 | 19K vs 16K (+19%) |
| How Money Works | 1.76M | 11 | 26 | 0 (none since ~2023) | 0% | 839K (1.04M) | 0.48 | 96K (old) | 19.5 vs 14.7 | 818K vs 941K (-13%) |
| Modern MBA | 846K | 3 | 10 | 0 | 0% | 292K (425K) | 0.35 | n/a | 45.3 vs 35.0 | 306K vs 163K (+88%) |
| Company Man | 1.80M | 13 | 26 | 0 | 0% | 180K (214K) | 0.10 | n/a | 11.5 vs 11.7 | 171K vs 128K (+34%) |
| Johnny Harris | 8.01M | 2 + 4 | 10 | 4 / 16 | 62% | 3.55M (3.57M) | 0.44 | 489K (947K) | 43.7 (core 33) vs 24.3 | 3.70M vs 3.10M (+19%) |
| Magnates Media | 1.86M | 0 | 0 | 0 | n/a | 658K (2024-25) | 0.35 | 68K | 31.1 vs 18.9 | dormant |
| Wendover | 4.92M | 6 | 13 | 0 | 0% | 1.05M | 0.21 | n/a | 18.8 vs 22.1 | -14% |
| Economics Explained | 2.89M | 15 | 28 | 0 / 2 | 7% | 728K | 0.25 | 42K | 16.4 vs 16.2 | +41% |

**Core long-form uploads per week (last 180 days):**
- Think School 1.75
- Backstage 1.48
- Economics Explained 1.05
- How Money Works 1.01
- Company Man 1.01
- Anurag Bansal 0.93
- Off Angle 0.93
- Wendover 0.51
- Aevy TV 0.27
- Modern MBA 0.27
- Full Disclosure 0.19
- Johnny Harris 0.12

**Top outliers in the last 12 months** (views ÷ the channel's 12-month median):
- **Think School** (median 768K):
  - BlackRock "$15 Trillion Money-Making Machine": 7.0×, 5.4M
  - Saudi NEOM "Dream Turned Into a Nightmare": 5.0×, 3.8M
  - "The Dirty AI lie": 4.7×, 3.6M
  - "Jaishankar… 4F": 3.6×, 2.8M
  - "12 Years of BJP" (82 min): 3.1×, 2.4M
- **Aevy TV** (806K):
  - "Why Delhi Can't Fix It's Air Pollution": 3.2×, 2.6M
  - "We went to Germany to see if it is really Dying": 1.7×, 1.38M
  - Psychedelics, Indian cities and white-skin obsession: about 1.2×, 1.0M each
- **Full Disclosure** (313K):
  - "Why Living In India Is Impossible Now": 2.9×, 899K
  - Taxes: 1.7×, 535K
  - Day trading: 1.2×, 390K
  - India's richest: 1.2×, 373K
  - Medicines: 1.1×, 342K
- **Backstage** (67K):
  - boAt failing: 14.9×, 1.0M
  - Indian beauty brands failing: 11.5×, 773K
  - Zerodha and Groww pivot: 6.6×, 443K
  - Ola lost 99%: 4.4×, 296K
  - Used-car startups failing: 3.8×, 254K
- **Anurag Bansal** (83K):
  - Milky Mist "without selling milk": 12.1×, 1.0M
  - Toyota sells Maruti cars: 6.5×, 543K
  - Pantone colour: 4.0×, 328K
  - Same product, different MRP: 3.6×, 298K
  - Nvidia's free website: 3.4×, 283K
- **Off Angle** (17K):
  - End of Bewakoof: 38.8×, 659K
  - Claude destroyed IT: 25.9×, 440K
  - Corporate jobs destroying marriages: 20.8×, 354K
  - BBQ Nation downfall: 10.8×, 183K
  - Downfall of Dubai: 7.1×, 120K
- **How Money Works** (894K):
  - Debt default: 3.4×, 3.0M
  - How Epstein got rich: 3.4×, 3.0M
  - Car market: 2.5×, 2.2M
  - Meta: 2.0×, 1.8M
  - AI data centres cancelled: 1.9×, 1.7M
- **Modern MBA** (304K):
  - Buffets: 2.8×, 836K
  - Pizzerias: 2.2×, 666K
  - Xbox's $113B: 2.1×, 650K
  - Chipotle hedge fund: 2.0×, 612K
  - Pokémon cards: 1.6×, 474K
- **Company Man** (144K):
  - Gatorade vs Powerade: 4.4×, 626K
  - Sega vs Nintendo: 2.6×, 376K
  - Fazoli's decline: 2.6×, 371K
  - Popeyes: 2.2×, 316K
  - Red Robin: 2.1×, 308K
- **Johnny Harris** (3.4M):
  - Middle East compilation (186 min): 2.3×, 7.9M
  - "Is Fascism Back?": 2.3×, 7.9M
  - US vs Iran: 1.9×, 6.5M
  - China built so much: 1.7×, 5.9M
  - China's dirty money: 1.3×, 4.5M

**Title patterns** (last 50 titles; Full Disclosure has 31; brand counts are list match plus a manual pass):

| Channel | Question | Number/₹/$ | Split by `\|` or `:` | Brand named | ALL-CAPS word | Intrigue word | "Case study" | Ellipsis | Median chars / words |
|---|---|---|---|---|---|---|---|---|---|
| Think School | 60% | 50% | 94% | 72% | 36% | 34% | 8% | 0% | 87 / 15 |
| Aevy TV | 16% | 30% | 48% | 38% | 16% | 12% | 0% | 2% | 53 / 9 |
| Full Disclosure | 48% | 10% | 42% | 42% | 23% | 10% | 0% | 6% | 52 / 9 |
| Backstage | 76% | 24% | 10% | 88% | 6% | 4% | 2% | 2% | 49 / 8 |
| Anurag Bansal | 36% | 32% | 28% | 74% | 16% | 22% | 2% | 0% | 54 / 9 |
| Off Angle | 44% | 14% | 38% | 54% | 16% | 36% | 20% | 2% | 45 / 8 |
| How Money Works | 48% | 8% | 2% | 24% | 18% | 6% | 0% | 36% | 47 / 9 |
| Modern MBA | 0% | 8% | 0% | 48% | 6% | 8% | 0% | 0% | 35 / 6 |
| Company Man | 56% | 6% | 42% | 98% | 12% | 0% | 0% | 38% | 34 / 6 |
| Johnny Harris | 4% | 18% | 0% | 24% | 14% | 12% | 0% | 0% | 37 / 6 |

Johnny Harris uses "actually/really" in 20% of titles.

**Segment lift** (last 12 months, median ÷ channel median; classified by keyword):
- **Decline vs rise titles:**

  | Channel | Decline | Rise |
  |---|---|---|
  | Off Angle | 2.94× (n=15) | 1.06× (n=2) |
  | Backstage | 1.63× (n=18) | 0.82× (n=19) |
  | Modern MBA | 1.56× (n=6) | 1.00× (n=4) |
  | Company Man | 1.16× (n=30) | 0.72× (n=5) |
  | Think School | 1.15× (n=24) | 0.84× (n=20) |

- **Think School by length:** 30 minutes or less earns 1.30× (n=71); over 45 minutes earns 0.66× (n=28).
- **Modern MBA by length:** over 45 minutes earns 2.01× (n=5).
- **Question titles:** Think School 1.24× vs 0.90×; Company Man 1.19× vs 0.72×.
- **Backstage's news series:** 0.83× (n=32).
- **Anurag Bansal, India-anchored titles:** 1.39× vs 0.96×.

## 3. Per-channel strategy

**Think School**
- **Positioning:** "Business & Geopolitical Case Studies… practical education", plus the Indian Business Podcast. The 199-video template is unchanged.
- **Feed mix:** the podcast and masterclass arm is now in the main feed (9 of 28 long-form videos in the last 90 days), and those earn 0.66×.
- **Core:** about 17 minutes, about 1.75 a week, momentum +33%.
- **"Case Study" tag:** down to 8% of titles.
- **Shorts:** about 3 a week, 80K median.
- **Thumbnails:**
  - No host face; the protagonist's face fills the frame (Fink, MBS, AI CEOs).
  - 2-4 heavy white or red words, often with "?" ("BLACKROCK THE MOST EVIL COMPANY?", "FALL OF SAUDI", "AI CRASH HAS BEGUN?").
  - Backgrounds: editorial infographic collage, cinematic location, or a red crash line.
- **Hook:**
  - Opens on a TV-clip montage, then a comparison shock.
  - "The question is…" at about 95-112 s.
  - The sponsor follows immediately (Vested, at about 108 s), tied to the topic.
- **Money:** Vested and Neurogum; source links in descriptions; few comments (0.2-0.5 per 1,000 views).
- **Tamil dub track:** yes.

**Aevy TV ("Intellectual brain food for everybody")**
- **Output:** 94% Shorts (102 in 180 days), with a 258K Shorts median built on AI and tech reactions.
- **Long-form:** one about every 4 weeks, at about 24.5 minutes. Highest views per sub in the set (0.53).
- **Formats:**
  - "Explained with data" on Indian topics
  - On-location investigations: Germany; the UK; China's Silicon Valley (3.8M, older)
  - First-person stunts: "48 hours on the dark web"
- **Thumbnails:**
  - The two hosts act out the topic with a prop: gas mask, mushroom, castle.
  - Short white text with one red word ("AQI 3000+", "GERMANY IS OVER?").
- **Hooks:**
  - Delhi: a data shock at 10 s, a ladder of numbers, the question at 102 s, then the Beijing contrast at 112 s.
  - Psychedelics: a scripted argument between the hosts; topic named at 51 s.
- **Money:**
  - Sponsors: Wispr Flow, Odoo, BorderPlus (matched to the topic), InMoney (read about 21 minutes in).
  - Its own editing school (class.aevytv.com and aevy.school), and hiring links; part of Aeos.
- **Trust and engagement:** sources listed in descriptions; high engagement (3.8% likes and 4.6 comments per 1,000 views on Delhi).
- **Tamil dub track:** yes.

**Full Disclosure (verified)**
- **Output:** 31 long-form videos in total; 5 in 180 days, against 42 Shorts.
- **Momentum:** -59%.
- **Best topics:** the viewer's own money and life (India living 899K, taxes 535K, day trading 390K).
- **Thumbnails:**
  - The host looks sceptical next to a visual metaphor (finance minister as a jigsaw; "₹24 LPA" professional rowing a dirty canal; a tweet screenshot).
  - Red-box text.
- **Hooks:**
  - Taxes: a 1970 Finance Bill document, slab maths reaching 93% by 83 s, the question at 102 s.
  - Day trading: vox-pop stories, SEBI's 73 lakh traders (78 s) and 93% (93 s), then a stack of 4 questions.
- **Zerodha note:** said on air at 3:22.
- **Sponsor:** Zoho at 8:37.
- **Shorts:** one 17M ACCA Short, possibly promoted.

**Backstage with Millionaires**
- **Output:** about 1.5 videos a week at about 12 minutes; almost no Shorts.
- **Two formats in one feed:** the weekly "Indian Startups News ###" show (0.83×) and standalone "Why is X failing?" case studies. Decline titles earn 1.63×.
- **Reach:** 0.09 views per sub, the weakest in the set.
- **Titles:** 76% questions, 88% name a startup.
- **Thumbnails:**
  - Founder faces plus the brand logo or product.
  - A then-vs-now device (2020 tower vs 2026 tower on fire).
  - "Downfall?" / "CRISIS?" / "SEBI CRACKDOWN!".
- **Hooks:**
  - boAt: peak numbers by 2 s (₹700 cr → ₹3,400 cr), "what went wrong" at 42 s.
  - Beauty brands: "I recently came across this article" at 0 s, five companies by 34 s.
- **Money:** its own Finanjo loan app; Zerodha 01 network.

**Anurag Bansal**
- **Positioning:** "how brands are built… strategies". The closest match to NukeIt.
- **Output:** about 1 long-form a week, now about 15.7 minutes; 72% of output is Shorts, which are ad breakdowns.
- **Outliers:** paradoxes about Indian brands (Milky Mist 12.1×, Toyota/Maruti 6.5×, MRP 3.6×).
- **India vs global:** India-anchored titles earn 1.39×; momentum (-26%) is dragged down by global tech topics.
- **Thumbnails:**
  - The host's face plus a brand asset (factory with logo, two cars split, Pantone book with logos).
  - A yellow or white caps question with one boxed word.
- **Hooks:**
  - Milky Mist: "Did you know…" industry facts, the company named at 86 s, the twist at 110 s, and "not sponsored by Milky Mist" at 132 s.
  - Toyota: an everyday observation at 4 s, the question at 72 s, the promise at 90 s, then "Zerodha 01" at 94 s.
  - Delivery is about 200-215 words per minute.
- **Money:** Wispr Flow.

**Off Angle (58K)**
- **Who:** a CFA, "No BS, just data".
- **Output:** 1 a week at about 12 minutes; no Shorts; 20K median.
- **Outliers:** Bewakoof 38.8×, Claude/IT 25.9×, BBQ Nation 10.8×. Decline titles earn 2.94×. 20% of titles carry a "| Business Case Study" tag.
- **Thumbnails:**
  - The host's face beside a CLOSED storefront, or an AI-generated apocalyptic scene.
  - A giant yellow word ("CHEATER", "THE END?").
- **Hook (Bewakoof):**
  - "Once upon a time…"; brand named at 15 s; myth-bust at 22 s.
  - The "sold at 80% discount" paradox.
  - "Let's dive in" at 73 s.
- **Risk:** drift into society provocation (marriage, OnlyFans).

**How Money Works**
- **Output:** 1 a week, about 19.5 minutes (up from 14.7); no Shorts since about 2023.
- **Titles:** news-pegged macro fear ("…Yet?", "WTF Is Happening To X", mock-case titles); 36% end in an ellipsis.
- **Thumbnails:** a news photo of a real person plus a sarcastic one-line quote in condensed caps.
- **Hooks:**
  - The debt video opens on the question at 0 s, with $40T at 16 s.
  - The Epstein video opens on a news clip, with $577M at 32 s.
  - Sponsors at 9-10 minutes (FlexiSpot, Incogni, Brilliant).
- **Extras:** newsletter, podcast, second channel, long source lists.
- **Tamil dub track:** yes.

**Modern MBA**
- **Output:** about 1 every 3-4 weeks, median 45 minutes; no Shorts.
- **Momentum:** +88%; videos over 45 minutes earn 2.01×.
- **Topics:** the economics of a whole category (buffets, pizzerias, barbers) and big-company blunders (Xbox's $113B).
- **Titles:** 0% questions, about 6 words.
- **Thumbnails:** no face; overhead product photography; retro "THE ECONOMICS OF…" type.
- **Hook:** a 4-minute history before the promise ("public financials to bankruptcy filings").
- **Money:** NetSuite; a companion website for each episode ("20 charts, 13 animations").

**Company Man**
- **Output:** 1 a week at a stable 11.5 minutes; no Shorts.
- **Titles:** five templates ("The Decline of X…What Happened?", "X - The Rise and Fall?", "X vs. Y", "Why They're Hated/Successful", "Bigger Than You Know"); 98% name a brand.
- **What works:** VS and decline videos lead.
- **Thumbnails:** logo plus product or mascot on brand colours; split screen for VS videos; no face.
- **Hook:** sponsor at 0 s, topic at 24 s, market-share figure at 50 s.
- **Money:** Patreon; a topic-voting site (companymanideas.com); a solo narrator over archive footage.

**Johnny Harris**
- **Output:** 3 core long-form videos in 180 days; median length now 43.7 minutes (core 33), against 24.3 before. A 186-minute compilation drew 7.9M.
- **Titles:** "The REAL reason X", "X, Explained".
- **Thumbnails:** his own face, a map with the subject country flooded in red, flag roundels, or a historical villain in red; very few words.
- **Money:** Ground News and Incogni; a public sources doc for every video; the Newpress network of spin-off channels; a new series, "The Human Element".
- **Tamil dub track:** yes.

## 4. Cross-channel insights
1. Decline titles beat the median and rise titles fall below it (segment table in section 2).
2. The biggest Indian English outliers are brands people buy, with a paradox in the title. Milky Mist (a Tamil Nadu company) reached 12.1×.
3. Two cadence models work: weekly at 11-20 minutes, or a monthly flagship carried by a Shorts engine or a premium niche. Full Disclosure is in between and down 59%.
4. Extra length has to be earned. Think School's long videos earn 0.66×; Modern MBA's earn 2.01×. Mid-size channels are getting longer.
5. Indian channels lean on Shorts; US business-story channels have dropped them. Shorts means are inflated by one hit each, so the medians are low.
6. Hooks put a paradox or peak number in the first ~10 seconds and the question by about 40-110 seconds. Only Modern MBA waits about 4 minutes.
7. Sponsor placement ranges from 0 s to 21 minutes. Wispr Flow is buying Indian English explainers as a group.
8. Zerodha's 01 network backs Backstage, Anurag Bansal and Full Disclosure.
9. Tamil auto-dub tracks are on six of the benchmark channels.
10. Indian thumbnails show a face, US business-story ones mostly don't. Both use a "?" and one accent colour.
11. Titles: only Think School goes long. Naming a brand is the norm for brand-story channels. Questions lift views at Think School and Company Man.
12. The channels that last own something beyond ad money: courses, an app, a podcast, a website, Patreon, a newsletter, a network.
13. High-cost mini-movies are fragile: Magnates Media and Business Casual have gone silent.
14. Repeatable series formats make output sustainable.

## 5. Transplant to Tamil
1. A "What went wrong with [brand you use]?" series.
2. A "strange Tamil Nadu business" series. Topic ideas to research, not claims: Tamil Nadu consumer brands, D2C brands sold in Tamil Nadu, cinema businesses.
3. Hook rule: paradox in the first 10 seconds, question by 45-60 seconds, no sponsor before the question.
4. 10-15 minutes, at least one long-form a week, no 45-minute podcasts in the main feed.
5. Shorts as ad and marketing breakdowns that point to long-form.
6. Thumbnail: host face, real brand asset, 2-3 words ending in "?", one red accent, optionally then-vs-now or a CLOSED sign.
7. Title: brand + ₹ figure + contradiction, 60 characters or fewer, phrased as a question.
8. Think School's devices: toy model with a local character, maths spoken aloud, a familiar comparison for every big number.
9. Sources listed in descriptions and "not sponsored" disclaimers.
10. Series names and audience topic voting.
11. Later: topic-matched sponsors after the question, a pitch to fintech creator networks, a newsletter.

**What not to copy:**
- Videos or podcasts over 40 minutes.
- A monthly-flagship cadence without a team and a Shorts engine.
- Long "DIRTY/EVIL" titles.
- How Money Works-style meme irony.
- Off Angle's drift into society provocation.
- A news roundup as the main format.
- Paid promotion of Shorts.

## 6. What I could not verify
- Subscriber growth (Social Blade returned 403).
- Exact views and dates beyond the 26 videos pulled individually.
- Whether the 15M Think School and 17M Full Disclosure Shorts were promoted.
- Where the Tamil audio tracks come from (auto-dub or creator upload), and whether Tamil-language videos can be auto-dubbed into other languages.
- Zerodha 01 network terms.
- Thumbnail history (the thumbnails reviewed are today's versions).
- Full Disclosure's top outlier has no English captions (I used its #3 instead).
- Johnny Harris hooks were not pulled.
- Brand counts are partly manual, and segment classification is by keyword; small-sample segments (Aevy TV, Full Disclosure) were ignored.
- Mohak Mangal and Finshots could not be found.

## 7. Data files
- `raw/search*`, `raw/probe`, `raw/tabs/<key>_{videos,shorts,uploads}.json`, `raw/videos/video_<id>.json`
- `analysis/{metrics.json, metrics_table.md, outliers.json, segments.json, title_patterns*.json, title_patterns_table.md}`
- `transcripts/` (13 JSON files plus first-120-second text)
- `thumbs/` and `thumbs/sheets/`
- Scripts in `scratchpad/scripts_ec/`

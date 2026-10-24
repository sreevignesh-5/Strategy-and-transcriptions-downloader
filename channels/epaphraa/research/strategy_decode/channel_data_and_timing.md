# Epaphra (@epaphraa): channel data, timing and format strategy (decoded from the numbers)

Scope: every long-form upload on the /videos tab. This file is the numbers half of the strategy decode. It answers: when they post, how often, what formats and topics they chose over time, what the numbers say works, how sponsors fit in, and what the podcast does for the channel.

## 0. Sources, method and caveats (read first)

**Sources used**
- `channels/epaphraa/data/video_meta.json`: 104 videos with title, unix `timestamp`, duration, views, likes, comments, tags, description, chapters.
- `channels/epaphraa/data/longform_all_106_classified.tsv`: 106 rows with category (A case study / explainer, B self-help how-to, X excluded: podcast, personal, Q&A etc.).
- `channels/epaphraa/README.md`: subscriber count 905,000 on 23 Oct 2026, category definitions.
- For sponsor placement only: a text search of `transcripts/longform_tanglish/` (41 case study transcripts) for sponsor names. No `[unclear]` line is quoted. Lines with `[?]` are cited by timestamp only, not quoted.

**Method**
- All dates and times converted from the unix `timestamp` to IST (UTC+5:30). Note: yt-dlp's `timestamp` is the public release time; for a premiere or scheduled video it is the go-live time.
- Views, likes and comments are one snapshot (scraped 23 Oct 2026). Older videos have had more time to collect views. To compare fairly across time I use an **outlier ratio**: a video's views divided by the median views of the 10 long-form uploads closest to it in time (5 before, 5 after). 1.0 = normal for that period, 2.0 = double, 0.5 = half. This removes most of the "channel grew" effect.
- The 2 rows in the TSV with no metadata (Major Indrabalan interview, Gukesh interview, both podcasts) have no date or numbers, so all tables use 104 dated videos, and 103 when the 2021 guitar cover is dropped ("2023+"). The 2021 guitar video is excluded from all performance tables.
- Comment counts like 1,000 / 1,600 / 1,700 / 3,200 look rounded by YouTube's display (1K, 1.6K...). Treat them as approximate.
- Topic area and news-peg labels for the 41 case studies are my manual labels, each with the evidence from title, tags or description shown in table 7.3. They are labels, not facts.
- Em and en dashes inside quoted video titles are shown as hyphens in this file.
- **Very recent videos are still growing:** the Ambani video (2 days old at snapshot), Vijay Varadharaj podcast (9 days), Q&A (14), Gold (17), 9 Mistakes (21), North vs South (24), Madurai Veeran ep. 33 (27), UPI (30). Their numbers are low bounds.

Every finding below is marked **EVIDENCE** (read directly from the data) or **INFERENCE** (my reading of why, which should be tested).

---

## 1. Headline findings (summary)

1. **Three eras, three formats.** 2024 = self-help era (B made 63% of 2024 views). 2025 = podcast era (podcasts were 17 of 28 uploads and 69% of 2025 views). 2026 = case study era (28 of 45 uploads are case studies, 49% of 2026 views). EVIDENCE.
2. **Cadence tripled in 2026.** Median gap between uploads: 9 days (2024), 10 days (2025), 4 days (2026). September 2026 had 11 long-form uploads, the most ever. EVIDENCE.
3. **The fixed slot is Friday or Tuesday at 15:30 IST.** 29 uploads at exactly 15:30 and 12 at 15:31 (41 of 103). In 2026, 13 of 28 case studies went out on a Friday and 9 on a Tuesday. EVIDENCE.
4. **From August 2026 the case study became a twice-a-week show** (Tuesday + Friday, plus podcasts in between). EVIDENCE: ISO weeks 33, 35, 37, 38 of 2026 each had 2 case studies.
5. **Case studies grew steadily in views:** median 63K (2024), 134K (2025), 210K (2026). EVIDENCE.
6. **Podcasts carry the biggest single hits** (Kisthenics 1.27M, Madurai Veeran 875K / 796K / 738K / 525K). Money guests (median 631K) and celebrities (median 466K) beat business founders (median 128K, 17 episodes). EVIDENCE.
7. **Society/culture and psychology topics win reach; Tamil Nadu politics wins comments.** TN politics case studies have a median comment rate of 0.59% (about 4x the channel's case-study median of 0.155%) but only 199K median views. EVIDENCE.
8. **News-pegged case studies get fewer views than evergreen ones** (2026 median 126K news-pegged vs 227K evergreen vs 247K "semi": evergreen topic with a timely hook). EVIDENCE for the numbers; the labels are mine.
9. **Titles got shorter in 2026:** median 7 words / 35.5 characters for 2026 case studies vs 10.5 words / 52.5 characters in 2025. The " | Tamil | Epaphra" suffix was dropped after May 2026. EVIDENCE.
10. **Contrarian command titles are the strongest title pattern:** "Don't get married" (367K, 1.99x) and "Don't Invest Your Money in Your 20s" (395K, 1.91x). The only Tamil-script title is the top case study by outlier ratio ("கறுத்து போயிட்டியா? The Curse Of Dark Skin In Tamil Nadu", 486K, 2.35x). EVIDENCE (small samples).
11. **Jargon used as the hook loses:** "Dunning Kruger" (0.38x), "Talent Stack" (0.41x), "(Parasocial)" (0.52x). EVIDENCE.
12. **15 to 20 minutes is the case study sweet spot** (median 274K views, 14 videos). Within 2026 there is no length effect (Spearman -0.13). EVIDENCE.
13. **Sponsors are everywhere and chosen to fit the topic:** 30 of 103 videos carry a dedicated paid integration; 7 of 8 case studies in 2025 and 12 of 28 in 2026. Fintech/insurance brands are 12 of the 30, business software 8, education 6. EVIDENCE.
14. **Engagement broke in late August 2026:** like rate on new uploads fell from 3 to 5% to about 0.6 to 1.7%, while views went up. INFERENCE: some views are probably coming from paid promotion or very broad browse traffic. Test this before copying anything (see section 10).

---

## 2. Upload cadence over time

### 2.1 Uploads per month by format (EVIDENCE)
A = case study / explainer, B = self-help how-to, Pod = podcast (TLP), Pers = personal story / vlog / Q&A / experiment. Empty months (Apr 2023 to Mar 2024, May 2025) had no long-form uploads.

| Month | Total | A | B | Pod | Pers |
|---|---|---|---|---|---|
| 2023-02 | 2 | 1 | 1 | 0 | 0 |
| 2023-03 | 2 | 0 | 2 | 0 | 0 |
| (Apr 2023 to Mar 2024) | 0 | 0 | 0 | 0 | 0 |
| 2024-04 | 3 | 0 | 1 | 0 | 2 |
| 2024-05 | 2 | 1 | 0 | 0 | 1 |
| 2024-06 | 3 | 0 | 2 | 1 | 0 |
| 2024-07 | 3 | 1 | 2 | 0 | 0 |
| 2024-08 | 2 | 0 | 1 | 1 | 0 |
| 2024-09 | 3 | 0 | 2 | 1 | 0 |
| 2024-10 | 5 | 1 | 2 | 1 | 1 |
| 2024-11 | 3 | 1 | 0 | 1 | 1 |
| 2024-12 | 2 | 0 | 1 | 1 | 0 |
| 2025-01 | 2 | 1 | 0 | 1 | 0 |
| 2025-02 | 2 | 0 | 0 | 2 | 0 |
| 2025-03 | 2 | 0 | 0 | 2 | 0 |
| 2025-04 | 2 | 1 | 0 | 1 | 0 |
| 2025-05 | 0 | 0 | 0 | 0 | 0 |
| 2025-06 | 3 | 2 | 0 | 1 | 0 |
| 2025-07 | 2 | 0 | 0 | 2 | 0 |
| 2025-08 | 4 | 1 | 1 | 1 | 1 |
| 2025-09 | 3 | 1 | 0 | 2 | 0 |
| 2025-10 | 4 | 2 | 1 | 1 | 0 |
| 2025-11 | 2 | 0 | 0 | 2 | 0 |
| 2025-12 | 2 | 0 | 0 | 2 | 0 |
| 2026-01 | 3 | 1 | 0 | 1 | 1 |
| 2026-02 | 2 | 0 | 0 | 1 | 1 |
| 2026-03 | 5 | 3 | 0 | 2 | 0 |
| 2026-04 | 1 | 1 | 0 | 0 | 0 |
| 2026-05 | 6 | 4 | 0 | 2 | 0 |
| 2026-06 | 3 | 2 | 0 | 0 | 1 |
| 2026-07 | 3 | 3 | 0 | 0 | 0 |
| 2026-08 | 6 | 5 | 0 | 1 | 0 |
| 2026-09 | 11 | 7 | 0 | 4 | 0 |
| 2026-10 (to 21st) | 5 | 2 | 0 | 1 | 2 |

### 2.2 Per year (EVIDENCE)
| Year | Uploads | A | B | Pod | Pers | Median views | Total views | Median gap between uploads |
|---|---|---|---|---|---|---|---|---|
| 2023 | 4 | 1 | 3 | 0 | 0 | 18,283 | 85,345 | (then a 372-day break) |
| 2024 | 26 | 4 | 11 | 6 | 5 | 96,273 | 5,267,556 | 9 days |
| 2025 | 28 | 8 | 2 | 17 | 1 | 137,104 | 4,970,761 | 10 days |
| 2026 (to 21 Oct) | 45 | 28 | 0 | 12 | 5 | 222,259 | 13,041,218 | 4 days |

**EVIDENCE:** 
- After 4 test uploads in Feb to Mar 2023 the channel went silent for 372 days (26 Mar 2023 to 1 Apr 2024), then restarted.
- The Silver Play Button video (7 May 2024) says the channel had "welcomed 200K curious minds" in "less than 3 months" of regular posting. But only 5 long-form videos had been posted by then (all since 1 Apr 2024).
- The May 2024 water-brand video description says "I've been creating reels on various business tactics".
- The longest gap after the restart was 45 days (29 Apr to 13 Jun 2025).

**INFERENCE:** The first 200K subscribers came mostly from short-form (Reels/Shorts on business tactics), not from long-form. Long-form was built on top of an existing short-form audience. Anyone copying this should expect long-form to be slow without a short-form engine feeding it.

**EVIDENCE (2026 weekly pattern):** In 2026 the channel posted a case study almost every week from week 16 (mid-April) on. From week 33 (mid-August) it often posted 2 case studies a week, plus podcasts. In 2026 ISO weeks 33 to 39, the weekly counts were A2, A1+P1, A2, A1+P1, A2, A2+P1, A1+P2.

**INFERENCE:** By mid-2026 this is a team operation (researcher + editor), not a solo creator. The August to September push (11 uploads in September) looks like a deliberate scale-up after the Tuesday/Friday format proved itself. The 2025 dip in case studies (8 in a year) was filled with podcasts, which are cheaper to make per minute of content.

---

## 3. When they post: weekday and IST time

### 3.1 Weekday (IST), 2023+ (EVIDENCE)
| Weekday | All | A | B | Pod | Pers | Median views | Median outlier x |
|---|---|---|---|---|---|---|---|
| Mon | 6 | 1 | 3 | 1 | 1 | 267,394 | 1.87 |
| Tue | 30 | 11 | 6 | 9 | 4 | 147,692 | 0.97 |
| Wed | 13 | 6 | 1 | 5 | 1 | 89,415 | 0.52 |
| Thu | 7 | 3 | 1 | 3 | 0 | 225,964 | 0.90 |
| Fri | 31 | 17 | 4 | 7 | 3 | 165,833 | 0.80 |
| Sat | 9 | 2 | 0 | 5 | 2 | 146,561 | 0.90 |
| Sun | 7 | 1 | 1 | 5 | 0 | 132,730 | 1.42 |

Weekday by year:
| Year | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| 2024 | 2 | 9 | 3 | 2 | 7 | 3 | 0 |
| 2025 | 0 | 9 | 4 | 4 | 4 | 3 | 4 |
| 2026 | 3 | 10 | 6 | 1 | 20 | 3 | 2 |

Case studies in 2026 only: Mon 1, Tue 9, Wed 4, Thu 1, **Fri 13**, Sat 0, Sun 0.

### 3.2 IST time of day, 2023+ (EVIDENCE)
| IST slot | n | 2024 | 2025 | 2026 | Median views | Median outlier x |
|---|---|---|---|---|---|---|
| before 15:00 | 5 | 0 | 2 | 0 | 23,117 | 0.59 |
| 15:00 to 15:24 | 8 | 6 | 2 | 0 | 103,827 | 1.50 |
| **15:25 to 15:45 (the 3:30 PM slot)** | **47** | 11 | 10 | 26 | 156,738 | 0.65 |
| 15:46 to 16:59 | 26 | 6 | 10 | 9 | 197,144 | 1.20 |
| 17:00 to 18:59 | 13 | 3 | 4 | 6 | 136,438 | 1.07 |
| 19:00 or later | 4 | 0 | 0 | 4 | 288,960 | 1.23 |

Most common exact IST release times: 15:30 (x29), 15:31 (x12), 16:00 (x8), 15:00 (x5).
Exact combinations in 2026: Friday 15:3x (14 uploads), Tuesday 15:3x (4), Saturday 16:4x (3, all podcasts or late).
Tuesday or Friday at 15:25 to 15:45: 6 uploads in 2024, 6 in 2025, 20 in 2026.

**EVIDENCE:** Late releases (19:00 or later) all happened in July to September 2026: "Did DMK make us poor?" (Fri 19:25), "How the Government Keeps You Poor" (Tue 20:53), "The Most Toxic Relationship (Parasocial)" (Wed 21:13), "How to Build Wealth in 10 Years" (Fri 19:17).

**INFERENCE:**
- **15:30 IST is the house slot.** It gives YouTube about 3 to 5 hours to test the video on the core audience before the Tamil evening prime time (roughly 19:00 to 23:00, after work and college). It also catches the after-college phone break. 16:00 was the 2025 podcast slot.
- **Tuesday + Friday** spaces two uploads 3 to 4 days apart, so each one gets a clean run before the next.
- The late uploads in Sep 2026 cluster in the busiest month. They look like a video missing its 15:30 slot because the edit finished late, not a planned time test. The late-slot medians look good only because they fall in the high-view Sep 2026 period. Do not read them as "post late". The weekday and slot medians are mixed up with era and format (for example Monday n=6 includes the 899K "1 Introvert vs 11 Strangers"). **The timing rule to copy is consistency (same slot, same days), not a magic hour.**

---

## 4. Format mix shift: self-help, then podcasts, then case studies

### 4.1 Category performance, all time 2023+ (EVIDENCE)
| Format | n | Median views | Mean views | Total views | Median like rate | Median comment rate | Median outlier x |
|---|---|---|---|---|---|---|---|
| A case study | 41 | 178,318 | 196,365 | 8,050,958 | 3.53% | 0.155% | 0.80 |
| B self-help | 16 | 91,540 | 223,296 | 3,572,729 | 5.56% | 0.157% | 1.18 |
| Podcast (TLP) | 35 | 172,028 | 274,668 | 9,613,370 | 2.50% | 0.104% | 1.19 |
| Personal / other | 11 | 72,341 | 193,438 | 2,127,823 | 4.18% | 0.183% | 0.47 |

### 4.2 By year (EVIDENCE)
| Year, format | n | Median views | Median like rate | Median comment rate | Median outlier x |
|---|---|---|---|---|---|
| 2024 A | 4 | 63,486 | 6.38% | 0.289% | 0.47 |
| 2024 B | 11 | 165,833 | 5.62% | 0.194% | 2.02 |
| 2024 Pod | 6 | 78,652 | 2.83% | 0.143% | 0.64 |
| 2024 Pers | 5 | 71,502 | 6.21% | 0.242% | 2.29 |
| 2025 A | 8 | 133,587 | 4.12% | 0.126% | 0.95 |
| 2025 B | 2 | 78,344 | 3.79% | 0.094% | 0.56 |
| 2025 Pod | 17 | 172,028 | 2.51% | 0.104% | 1.19 |
| 2026 A | 28 | 209,656 | 3.20% | 0.188% | 0.90 |
| 2026 Pod | 12 | 398,254 | 1.42% | 0.084% | 1.59 |
| 2026 Pers | 5 | 111,301 | 3.54% | 0.131% | 0.33 |

2026, leaving out videos younger than 30 days: A n=25, median 213,831; Pod n=10, median 288,910; Pers n=3, median 374,278.

### 4.3 Share of views each year (EVIDENCE)
| Year | A share | B share | Podcast share | Personal share |
|---|---|---|---|---|
| 2024 | 5% (4 videos) | **63% (11)** | 21% (6) | 11% (5) |
| 2025 | 27% (8) | 3% (2) | **69% (17)** | 1% (1) |
| 2026 | **49% (28)** | 0% | 39% (12) | 12% (5) |
| All time | 34% | 15% | 41% | 9% |

**EVIDENCE on the self-help decline:** 
- The 2024 self-help hits were "5 EASY STEPS to Master English" (1,132,305 views, 13.66x, the channel's biggest outlier), "Tell me About Yourself in English" (516,420), "How to Build REAL Confidence" (434,956), "Dopamine Detox" (432,964), "3 Easy Ways to Become more Disciplined" (309,276).
- The last two B videos flopped: "How to Fix Your LIFE" (Aug 2025, 115,573) and the n8n tutorial (Oct 2025, 41,115, 0.28x).
- No B video since 15 Oct 2025.

**EVIDENCE on the positioning change:** The current "About Me" block in every recent description says the channel is built on one idea: "the world is a system, and most of us were never taught how it works". It also says "Not surface-level. Not just for clicks." and "Research-backed stories made for an Indian audience". The 2023 descriptions opened with generic self-help hooks ("Are you tired of...").

**INFERENCE:**
- Self-help gave the early reach because it is broad and needs little research. But it is easy to copy, and every Tamil creator does it, so returns dropped.
- The podcast kept the channel alive in 2025 at low production cost while the creator rebuilt.
- 2026 is a repositioning to "systems explainer" (money, power, behaviour, culture). It is harder to copy, it attracts sponsors (fintech, software, education), and it can be made twice a week with a team.
- Case-study views climbed every year (63K, 134K, 210K median), so the bet is paying off.

---

## 5. What topics they choose (case studies only, n=41)

### 5.1 Performance by topic area (EVIDENCE, my labels)
| Topic area | n | Median views | Median like rate | Median comment rate | Median outlier x |
|---|---|---|---|---|---|
| Society / culture (colourism, weddings, civic sense, water, chess) | 5 | **315,785** | 2.51% | 0.111% | 0.95 |
| Health (heart attacks / gut health, with surgeons) | 1 | 263,819 | 1.33% | 0.077% | 0.80 |
| Tamil Nadu politics / state (election, budget, DMK debt, Sterlite, delimitation) | 5 | 199,260 | 4.38% | **0.589%** | 0.84 |
| Money (personal finance) | 9 | 191,151 | 2.96% | 0.085% | 0.80 |
| Economy / policy (national: UPI, E20, rupee, inequality, gig work) | 5 | 178,318 | 3.26% | 0.186% | 0.99 |
| Psychology (loneliness, tiredness, social media, rape psychology, parasocial) | 7 | 151,829 | 4.24% | 0.231% | **1.09** |
| Companies (Zoho, Reliance/Jio, TN brands, water brand) | 4 | 143,582 | 2.77% | 0.141% | 0.49 |
| Tech / AI / careers (AI tools, AI-proof skills, IT basics, semiconductors) | 5 | 94,254 | 5.49% | 0.171% | 0.60 |

2026 only: Society/culture 316K median (n=5), Psychology 290K (n=4, 1.37x), Health 264K (n=1), Money 227K (n=5), TN politics 199K (n=5), Economy/policy 178K (n=5), Companies 144K (n=2), Tech 136K (n=1).

**INFERENCE (what wins):**
- **Reach comes from topics that touch the viewer's own body, family or identity:** skin colour, marriage, friends, tiredness, "your 20s". These beat topics about systems far from the viewer (companies, chips, budgets).
- **Tamil Nadu politics is the comment engine.** "How to Choose a Leader" got about 3,200 comments (1.1% of views, the highest of any case study). "Did DMK make us poor?" got about 1,600. Sterlite got 532 on only 86K views. These videos build community and loyalty (and probably subscribers), but they cap reach. People argue in the comments, but only Tamil Nadu viewers care.
- **Companies and tech underperform** on this channel, unlike on Think School style channels. The audience comes for "how does this affect me", not "how did this company win".

### 5.2 News-pegged vs evergreen (EVIDENCE for numbers, labels are mine)
N = tied to a live news event; S = semi (evergreen subject with a timely hook, season, year tag, or celebrity); E = evergreen.

| Peg type | n | Median views | Median like rate | Median comment rate | Median outlier x |
|---|---|---|---|---|---|
| All years: News-pegged | 10 | 114,111 | 4.23% | 0.250% | 0.81 |
| All years: Semi | 9 | 178,318 | 3.26% | 0.139% | 0.99 |
| All years: Evergreen | 22 | 198,316 | 3.48% | 0.126% | 0.77 |
| 2026: News-pegged | 9 | 126,398 | 4.11% | 0.282% | 0.78 |
| 2026: Semi | 8 | **247,052** | 2.88% | 0.165% | **1.03** |
| 2026: Evergreen | 11 | 226,599 | 2.72% | 0.099% | 0.80 |

### 5.3 Full case study list with labels (EVIDENCE: numbers and peg evidence; labels are mine)
| Date | Views | Likes | Comments | Like % | Cmt % | Outlier x | Topic | Peg | Peg evidence | Title |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-21 | 73,333 | 984 | 49 | 1.34 | 0.067 | 0.37 (2 days old) | Companies | N | tag "Jio IPO" | The Ambanis' Real Superpower Isn't Money, It's Trust. |
| 2026-10-06 | 340,022 | 1,999 | 119 | 0.59 | 0.035 | 1.43 | Money | S | "in 2026"; pre-Diwali gold season (inference) | Should You Buy Gold in 2026? |
| 2026-09-29 | 199,260 | 2,549 | 434 | 1.28 | 0.218 | 0.65 | TN politics | N | desc: delimitation + Women's Reservation Act | North vs South : The real fight |
| 2026-09-23 | 276,883 | 1,881 | 138 | 0.68 | 0.050 | 1.20 | Economy/policy | N | desc: "government's proposed charges", Ashneer Grover, "August 2026" | ₹300 Per UPI Transaction |
| 2026-09-16 | 151,829 | 3,346 | 366 | 2.20 | 0.241 | 0.52 | Psychology | S | tags Vijay, Ajith (fan culture) | The Most Toxic Relationship (Parasocial) |
| 2026-09-15 | 263,819 | 3,505 | 204 | 1.33 | 0.077 | 0.80 | Health | E | surgeons in an operation theatre | Why everyone dies of Heart Attacks? |
| 2026-09-11 | 191,151 | 2,496 | 142 | 1.31 | 0.074 | 0.58 | Money | E | "Exploring Money - Episode 1" series | 87% of Money In India Is Fake? |
| 2026-09-08 | 306,153 | 3,795 | 687 | 1.24 | 0.224 | 0.99 | Economy/policy | E | K-shaped economy | How the Government Keeps You Poor |
| 2026-09-01 | 394,856 | 5,721 | 200 | 1.45 | 0.051 | 1.91 | Money | E | personal money lessons, SCOPE framework | Don't Invest Your Money in Your 20s |
| 2026-08-28 | 486,051 | 8,351 | 541 | 1.72 | 0.111 | **2.35** | Society | E | colourism | கறுத்து போயிட்டியா? The Curse Of Dark Skin In Tamil Nadu |
| 2026-08-25 | 367,188 | 6,292 | 305 | 1.71 | 0.083 | 1.99 | Society | S | wedding spend; Aug-Sep wedding season (inference) | Don't get married |
| 2026-08-18 | 178,318 | 5,813 | 247 | 3.26 | 0.139 | 0.99 | Economy/policy | S | gig work, opens on one delivery story | The Job That Beats An IT Salary |
| 2026-08-14 | 97,889 | 3,221 | 441 | 3.29 | 0.451 | 0.62 | Society | S | climate/water; tags El Nino, AI datacenter | No Water in Chennai |
| 2026-08-11 | 126,398 | 5,542 | 593 | 4.38 | 0.469 | 0.96 | TN politics | N | desc: "Everyone is talking about the Tamil Nadu Budget" | The Budget That Could Change Tamil Nadu's Future? |
| 2026-07-24 | 136,438 | 7,411 | 260 | 5.43 | 0.191 | 1.07 | Tech | S | semiconductors; tag "apple price hike"; collab @a2dchannel | Can India Win The World's Biggest Technology Race? |
| 2026-07-06 | 101,824 | 4,182 | 287 | 4.11 | 0.282 | 0.78 | Economy/policy | N | E20 ethanol, Nitin Gadkari debate | Biggest Petrol Scam of the decade? |
| 2026-07-03 | 271,766 | 12,451 | 1,600 | 4.58 | 0.589 | 2.10 | TN politics | N | TN debt "₹13 lakh crore", govt white paper; tags TVK, DMK | Did DMK make us poor? |
| 2026-06-26 | 86,427 | 3,755 | 532 | 4.34 | 0.616 | 0.64 | TN politics | N | desc: "the debate has returned" | Thoothukudi Sterlite Reopen? |
| 2026-06-19 | 91,848 | 3,326 | 171 | 3.62 | 0.186 | 0.64 | Economy/policy | N | rupee "nearly ₹96" per dollar | Why Is Everything Getting Expensive? |
| 2026-05-29 | 149,190 | 8,001 | 544 | 5.36 | 0.365 | 0.53 | Society | E | civic sense | Dark Reality of India's Civic Sense |
| 2026-05-20 | 213,831 | 6,811 | 450 | 3.19 | 0.210 | 0.62 | Companies | E | why TN makes products but not brands | Reality of Doing Business in Tamil Nadu |
| 2026-05-15 | 315,785 | 7,914 | 213 | 2.51 | 0.067 | 0.95 | Society | S | chess boom; features Gukesh | How India Became a Chess Superpower (ft. Gukesh & Goofygen) |
| 2026-05-01 | 391,297 | 13,832 | 239 | 3.53 | 0.061 | 1.29 | Psychology | E | tiredness as an emotion | Tiredness Is a Lie (Here's the Truth) / Tamil |
| 2026-04-16 | 289,174 | 13,267 | 3,200 | 4.59 | **1.107** | 0.84 | TN politics | N | desc: "With elections around the corner"; tag "tamilnadu election results 2026" | How to Choose a Leader (Not a Politician) |
| 2026-03-20 | 373,532 | 20,079 | 863 | 5.38 | 0.231 | 1.45 | Psychology | S | tags "quint news", "Rape india" (crime-news adjacent, inference) | Why Do Men Rape? The Psychology Behind It / Tamil (4K) |
| 2026-03-13 | 226,599 | 7,278 | 224 | 3.21 | 0.099 | 0.75 | Money | E | credit cards explained | How Credit Cards Really Work (Tamil) |
| 2026-03-03 | 146,032 | 3,971 | 84 | 2.72 | 0.058 | 0.57 | Money | E | CTC breakup; March appraisal/offer season (inference) | CTC vs In-Hand Salary - The Brutal Math Explained / Tamil / Epaphra |
| 2026-01-23 | 205,481 | 9,946 | 655 | 4.84 | 0.319 | 1.65 | Psychology | E | loneliness | You Have No Real Friends? / Tamil / Epaphra |
| 2025-10-09 | 49,674 | 2,104 | 77 | 4.24 | 0.155 | 0.38 | Psychology | E | Dunning Kruger | Why Smart People Stay Poor / Dunning Kruger Effect |
| 2025-10-04 | 146,561 | 5,011 | 196 | 3.42 | 0.134 | 1.09 | Psychology | E | social media and identity | How Social Media is Changing Who You Are |
| 2025-09-26 | 230,037 | 6,808 | 196 | 2.96 | 0.085 | 1.76 | Money | E | bonds (sponsor Wint Wealth) | The Easiest Way to Grow Money Without Stocks or Mutual Funds |
| 2025-08-16 | 268,057 | 6,294 | 191 | 2.35 | 0.071 | 2.16 | Companies | E | Zoho (sponsor Zoho) | The Truth About Zoho / What I Learned After Quitting My Job |
| 2025-06-27 | 120,613 | 5,794 | 143 | 4.80 | 0.119 | 0.80 | Money | E | lifestyle trap | You're Not Poor. You're TRAPPED. (here's how to ESCAPE) |
| 2025-06-13 | 84,650 | 4,850 | 114 | 5.73 | 0.135 | 0.56 | Tech | S | WEF Future of Jobs 2025, year in title | 5 AI Proof Skills That Will Get You Hired in 2025 |
| 2025-04-06 | 357,348 | 14,323 | 321 | 4.01 | 0.090 | 1.88 | Tech | E | AI tools list | These 8 AI TOOLS Will Change How You Live - Here's Why! |
| 2025-01-08 | 89,415 | 4,912 | 153 | 5.49 | 0.171 | 0.41 | Tech | E | talent stack | Marks Don't Matter If You Have This / Talent Stack |
| 2024-11-07 | 32,718 | 2,149 | 105 | 6.57 | 0.321 | 0.35 | Psychology | E | consumer psychology | Why You Keep Buying Things You Don't Need |
| 2024-10-29 | 98,292 | 4,506 | 98 | 4.58 | 0.100 | 1.57 | Money | N | built on a viral Aravind Swamy interview | Untold Life Lessons from Aravind Swamy Interview |
| 2024-07-12 | 94,254 | 6,079 | 242 | 6.45 | 0.257 | 0.60 | Tech | E | what is IT | Information Technology in 5 mins |
| 2024-05-29 | 17,648 | 1,115 | 134 | 6.32 | 0.759 | 0.21 | Companies | E | marketing case | $1.4 Billion by Selling Water |
| 2023-02-28 | 9,317 | 429 | 21 | 4.60 | 0.225 | 0.22 | Money | E | money vs wealth | The Surprising Truth About Money and Wealth |

**INFERENCE (how they pick topics and timing):**
1. **They ride the Tamil Nadu political calendar.** The leader video (16 Apr 2026) went out "with elections around the corner" and was tagged for election-results searches before results day. After that came "Did DMK make us poor?" on the debt white paper (3 Jul), the TN Budget (11 Aug), Sterlite (26 Jun) and North vs South / delimitation (29 Sep). Each came out while the topic was in the news. This is a **search and argument play**: tags like "tvk", "dmk", "tn election 2026" catch the search spike, and the comments explode.
2. **News pegs alone do not bring reach.** In 2026 the pure news videos had the lowest median views (126K). The best pattern is **"semi"**: an evergreen, personal topic opened with a timely hook. Examples: Gold before the festive buying season (340K in 17 days), weddings in wedding season (367K), a celebrity in the chess story (316K).
3. **They stack themes across formats.** The K-shaped economy appears in "How the Government Keeps You Poor" (8 Sep 2026) and in the Madurai Veeran episode "Hard Work Will Not Make You Rich" (26 Sep 2026); both descriptions say "K-shaped economy". Money case studies (Gold, Don't Invest in Your 20s, 87% Money Fake) sit next to the money podcasts (Finance Boosan 18 Sep, Madurai Veeran 26 Sep). One research effort serves 2 to 4 uploads. In Sep 2026 they also started a named series ("Exploring Money, Episode 1").
4. **Sponsor fit shapes some topics** (section 8): bond and investing sponsors appear in debt, inequality and rupee videos.

---

## 6. Title patterns

### 6.1 Pattern test, case studies + self-help 2023+ (n=57) (EVIDENCE)
| Pattern | n with | Median views with | Median outlier with | Median views without | Median outlier without |
|---|---|---|---|---|---|
| Question mark | 12 | 198,316 | 1.01 | 149,190 | 0.84 |
| Contains a number | 18 | 178,492 | 1.24 | 149,190 | 0.80 |
| Truth / Reality / Dark / Real / Brutal / Lie / Untold | 14 | 202,370 | 0.70 | 146,561 | 0.95 |
| Starts with "Don't" | 2 | 381,022 | **1.95** | 149,190 | 0.84 |
| Starts How / Why / What / Should / Can / Did | 17 | 263,819 | 0.95 | 147,611 | 0.79 |
| Has " / " or " | " suffix (e.g. "/ Tamil") | 17 | 98,292 | 1.09 | 172,076 | 0.84 |
| Names Tamil / Tamil Nadu / Chennai | 15 | 146,032 | 0.96 | 150,591 | 0.84 |
| Tamil script in title | 1 | 486,051 | **2.35** | 149,272 | 0.84 |
| Names India / Government / DMK / UPI / Budget | 10 | 231,458 | 0.95 | 146,561 | 0.80 |
| ALL CAPS word | 9 | 120,613 | 1.28 | 150,591 | 0.82 |
| "Easy / Steps / Ways / Tools / Skills" listicle | 7 | 309,276 | 1.94 | 149,272 | 0.82 |
| Year in title | 4 | 125,242 | 0.93 | 149,353 | 0.84 |

Case studies 2026 only (n=28): question titles 12 (median 198K, 1.01x vs 0.79x without); number in title 6 (308K, 1.31x vs 0.79x); "Truth/Reality/Dark" 9 (205K, 0.65x vs 0.96x); "Don't" 2 (381K, 1.95x); How/Why/What starts 10 (280K, 0.97x vs 0.71x); ALL CAPS 0; listicle 0.

### 6.2 Title length (EVIDENCE)
| Period | Median words | Median characters |
|---|---|---|
| 2023 to 2024 (A+B) | 9 | 45 |
| 2025 (A+B) | 10.5 | 52.5 |
| 2026 (A) | **7** | **35.5** |

2026 case studies by length: 25 characters or less n=4, median 274K, 1.59x ("Don't get married", "No Water in Chennai", "₹300 Per UPI Transaction", "Did DMK make us poor?"). 26 to 40 characters n=14, median 195K, 0.70x. 41 to 60 characters n=8, median 302K, 1.12x.

### 6.3 Title style evolution (EVIDENCE)
- 2023 to 2024: long SEO titles with a suffix: "... / in TAMIL", "... / Marketing Masterclass in Tamil", "3 EASY STEPS", "SWEAT framework in Tamil", ALL CAPS words.
- Jan to May 2026: "... / Tamil / Epaphra" or "(4K)" suffix ("You Have No Real Friends?", "CTC vs In-Hand Salary", "Why Do Men Rape?", "Tiredness Is a Lie"). "(4K)" appears from March 2026 on case studies and podcasts.
- From mid-May 2026: short, suffix-free, conversational, often a question or a provocation: "Don't get married", "No Water in Chennai", "Did DMK make us poor?", "North vs South : The real fight", "₹300 Per UPI Transaction".
- Title testing: the Ambani video has two titles in two scrapes on the same day. The TSV has "The Ambanis' Real Superpower Isn't Money, It's Trust." and video_meta has "How Reliance Built an Empire With Other People's Money". INFERENCE: they use YouTube's title A/B test (Test & Compare) or change titles within hours.

**INFERENCE (title rules that the data supports):**
1. **Talk to "you", or name a personal taboo.** "Don't get married", "Don't Invest Your Money in Your 20s", "You Have No Real Friends?", "Tiredness Is a Lie". The top case studies are all things the viewer does or is told by family.
2. **Tamil phrase + English promise** worked once, very strongly: the Tamil phrase is the exact taunt relatives say about dark skin ("have you become dark?"). It works as a recognition hook. Worth testing again, but n=1.
3. **"Dark Reality / Truth" alone is not a magic word.** On case studies it goes with a lower outlier ratio (0.65x in 2026). The podcast hits do use it ("Dark Reality of Middle Class Trap", 875K), but there the guest carries the click.
4. **Do not lead with a jargon term.** "Dunning Kruger Effect" (0.38x), "Talent Stack" (0.41x), "(Parasocial)" (0.52x). The 2024 "SWEAT framework" hit worked because the promise ("Master English") came first and the framework name was just a label.
5. **Short beats long in 2026.** Keep it under about 40 characters, with one idea and one tension.
6. Numbers help when they are shocking money figures ("₹300 Per UPI Transaction", "87% of Money In India Is Fake?") or concrete lists (2024 to 2025 "8 AI TOOLS", "3 EASY STEPS"). Listicles were dropped in 2026 (0 of 28).

### 6.4 Podcast title formula evolution (EVIDENCE)
| Period | Format | Example (views) |
|---|---|---|
| Aug 2024 to Feb 2025 | Hook / Epaphra x Guest / The ThirdLane Podcast EP: N | "One Video You Need to Watch Before Investing / Epaphra x Madurai / ... EP: 04" (737,829) |
| Feb to Sep 2025 | Hook (with ₹ figure) / TTLP ep. N / Epaphra | "From ₹300 to Millions - A Must-Watch for Every Entrepreneur! / TTLP ep. 10" (225,964) |
| Oct 2025 to Mar 2026 | Guest name + "on" + 2 to 3 themes / TLP ep. N | "MaKaPa Anand on Reality of Media Industry, Depression & Mental Pressure" (477,463) |
| May 2026 on | Provocative statement / ft. Guest / TLP ep. N | "Hard Work Will Not Make You Rich / ft. Madurai Veeran / TLP ep. 33" (524,501) |

---

## 7. Duration vs views (EVIDENCE)

| Duration | All formats n | Median views | Median outlier x | Case studies n | Case study median views | Case study median outlier x |
|---|---|---|---|---|---|---|
| under 5 min | 4 | 31,290 | 1.26 | 1 | 9,317 | 0.22 |
| 5 to 10 | 12 | 64,492 | 0.49 | 5 | 94,254 | 0.60 |
| 10 to 15 | 19 | 149,353 | 0.84 | 12 | 149,195 | 0.71 |
| **15 to 20** | 18 | **274,324** | **1.36** | 14 | **274,324** | **1.09** |
| 20 to 30 | 12 | 131,418 | 0.79 | 7 | 136,438 | 0.80 |
| 30 to 60 | 6 | 171,086 | 0.80 | 2 | 247,328 | 1.45 |
| 60+ (podcasts) | 32 | 189,612 | 1.22 | 0 | | |

- Median case study length by year: 4.3 min (2023), 10.1 min (2024), 13.6 min (2025), **18.0 min (2026)**.
- Median podcast length: 87.8 min (2024), 92.8 (2025), 90.0 (2026).
- Spearman rank correlation, duration vs views: case studies all years +0.33; case studies 2026 only -0.13 (duration vs outlier 2026 +0.15); podcasts +0.03. Number of chapters vs views (case studies): +0.01.

**INFERENCE:** The +0.33 across all years is mostly the era effect (videos got longer as the channel grew). Within 2026 length does not predict views. The working standard is **15 to 20 minutes with about 10 chapters**. The 20 to 30 minute case studies (semiconductors 24:51, petrol 24:08, everything expensive 21:10, TN business 21:50, job vs IT 21:35) are mostly policy or economy topics, and they did worse. The topic is probably the cause, not the length. For podcasts, length does not matter at all (+0.03); the guest decides the views.

---

## 8. Sponsors and brands

### 8.1 Frequency (EVIDENCE)
30 of 103 videos (2023+) carry a dedicated paid integration in the description (and, for 14 of them, a spoken read found in the transcript, marked T).

| Year | Format | Videos | Sponsored | Share | Median views sponsored | Median views not sponsored |
|---|---|---|---|---|---|---|
| 2024 | Case study | 4 | 0 | 0% | | 63,486 |
| 2024 | Podcast | 6 | 0 | 0% | | 78,652 |
| 2025 | Case study | 8 | 7 | **88%** | 146,561 | 120,613 |
| 2025 | Podcast | 17 | 3 | 18% | 234,005 | 162,154 |
| 2026 | Case study | 28 | 12 | 43% | 181,510 | 216,040 |
| 2026 | Podcast | 12 | 5 | 42% | 524,501 | 222,259 |

First dedicated sponsor: Newton School of Technology on 8 Jan 2025 (Talent Stack). Before that, 2024 monetisation was affiliate only: Amazon book links, a Ditto link at the top of the Oct 2024 "7 HARSH REALITIES" description, an own storytelling masterclass (Oct 2024), and "For sponsorships, email" (Jul 2024).

### 8.2 Brands (EVIDENCE)
| Brand group | Count | Brands (video) |
|---|---|---|
| Fintech / investing / insurance | 12 | AuraGold (gold podcast, Mar 2025), Wint Wealth x2 (bonds video Sep 2025; "Did DMK make us poor?" Jul 2026), Groww (Dunning Kruger), IndiaBonds (Madurai Veeran Dec 2025), Axis Max Life Insurance (CTC), Tickertape x2 (Madurai Veeran May 2026; Finance Boosan), ACKO (civic sense), INDmoney (everything expensive), Stable Money (government keeps you poor), Ditto + Zerodha "#partnership" (Madurai Veeran ep. 33) |
| Business software | 8 | Zoho Workplace x4 (Truth About Zoho "#ad"; productivity apps; Tiredness; semiconductors), Odoo x3 (D2C podcast; Sterlite; "Don't get married" promoting Odoo Experience 2026), Hostinger (n8n tutorial) |
| Education | 6 | Newton School of Technology, IITI Drishti CPS Indore (8 AI tools), a GenAI & ML certificate program (AI-proof skills), Jaro Education (social media), DOT School of Design (TN business), UPES (water in Chennai) |
| Other | 4 | KENT RO (studio tour), Aalamaram BUILD program (startup podcast), HashFame (Kisthenics podcast), Smiles hospital (heart attacks video: guest surgeon's hospital link, likely a partner) |

Standing affiliate block: "these are investment platforms I personally use" with Zerodha, Tickertape and Ditto appears in 57 of 103 current descriptions. INFERENCE: descriptions are a current snapshot and the block also sits on 2024 videos, so it was most likely pasted onto old videos later.

Own products promoted: storytelling masterclass (Oct 2024), writer app waitlist (Jan 2026), content creation program waitlist (Sep and Oct 2026).

### 8.3 Where the sponsor read sits in the video (EVIDENCE from transcripts)
| Video | Sponsor | First spoken mention | Share of runtime |
|---|---|---|---|
| How Social Media is Changing Who You Are | Jaro Education | [0:57] "And this video is powered by Jaro Education." | 7% |
| Dark Reality of India's Civic Sense | ACKO | [1:08] "Indha video-va sponsor panradhu Acko" | 7% |
| Thoothukudi Sterlite Reopen? | Odoo | [1:27] "Indha video-va sponsor panna Odoo-kku oru periya thanks" | 8% |
| Tiredness Is a Lie | Zoho Workplace | [1:27] "Adhukku munnaadi indha video-va sponsor panradhu" | 17% |
| Can India Win The World's Biggest Technology Race? | Zoho Workplace | [2:35] "Indha video-vai sponsor panduradhu, Zoho Workplace." | 10% |
| No Water in Chennai | UPES | [3:26] (line has a [?] tag, not quoted) | 21% |
| CTC vs In-Hand Salary | Axis Max Life | [4:05] premium figure mentioned | 38% |
| Marks Don't Matter (Talent Stack) | Newton School | [4:08] "Newton School of Technology-kku kandippaa ... apply pannunga" | 45% |
| Don't get married | Odoo Experience | [4:16] "Odoo appadingra oru software irukku" | 24% |
| Did DMK make us poor? | Wint Wealth | [4:49] "indha video-voda sponsors kitta naan ungala introduce panren" | 24% |
| Why Smart People Stay Poor | Groww | [5:57] "Which is called Groww" | 57% |
| Why Is Everything Getting Expensive? | INDmoney | [11:32] "adhukku naa use panra tool dhaan INDmoney" | 54% |
| How the Government Keeps You Poor | Stable Money | [12:38] "especially Stable Money app-la enna speciality appadinna" | 70% |
| Reality of Doing Business in Tamil Nadu | DOT School of Design | [13:40] "intha video-va sponsor panna DOT School-kkum oru periya thanks" | 63% (end credit) |

**INFERENCE:**
- **Two sponsor styles.** (a) A short "this video is sponsored by" slot in the first 1 to 3 minutes, right after the hook (Jaro, ACKO, Odoo, Zoho). (b) A woven-in "tool I use" placement at the practical "what should you do" part of the story (INDmoney in the rupee video, Stable Money in the inequality video, Groww, Wint Wealth in the bonds video). Style (b) feels like advice, not an ad.
- **Topic and sponsor are matched on purpose.** A bond platform sponsors the state-debt video ("how governments actually borrow money" is the description's bridge). A US-stocks app sponsors the falling-rupee video. A sustainability university sponsors the water-crisis video. A design school sponsors the "why TN can't build brands" video. A car insurer sponsors civic sense / roads. The Sterlite description bridges with "Whether you're managing a country or a company". Some topics may be picked because a sponsor in that category is ready to pay.
- **Sponsorship does not hurt views much.** In 2026, sponsored case studies had a median of 182K vs 216K for unsponsored. The gap is mostly because sponsored topics lean to policy. Sponsored podcasts did better (525K vs 222K), because sponsors buy the money-guest episodes, which are the biggest anyway.

---

## 9. The podcast (The ThirdLane Podcast, TLP) and its role

### 9.1 Episodes (EVIDENCE)
35 podcast uploads with data (plus 2 without metadata: Major Indrabalan, Gukesh). Numbered EP 01 (17 Aug 2024) to ep. 34 (14 Oct 2026).

| Guest type | n | Median views | Mean views | Median like rate | Median outlier x |
|---|---|---|---|---|---|
| **Money** (Madurai Veeran x4, Finance Boosan, AuraGold founder) | 6 | **631,165** | 587,146 | 2.22% | **2.71** |
| **Celebrity / creator** (Kisthenics, Tharun Kumar, MaKaPa Anand, Ashok Selvan, Rio Raj, Sudhir Srinivasan, Dhayalan) | 7 | 465,693 | 427,917 | 2.08% | 1.72 |
| Creator-entrepreneur (Rahul M) | 1 | 145,371 | | 2.78% | 2.33 |
| Life / purpose / philosophy (Vijay Varadharaj, Kaber Vasuki, Indu, Ratheesh) | 4 | 135,774 | 190,110 | 1.91% | 0.58 |
| Business founder (17 episodes: Cookd x3, A2B, Vilvah, SSR, Mr.GoliSoda, BCS...) | 17 | 127,648 | 128,781 | 2.60% | 0.90 |

Madurai Veeran episodes: 29 Nov 2024 737,829; 14 Dec 2025 795,699; 27 May 2026 875,281; 26 Sep 2026 524,501 (27 days old). These 4 episodes = 2,933,310 views, about 31% of all podcast views from 11% of episodes.

Top podcast: "Kisthenics on Why Nothing You Chase Will Make You Happy" (27 Mar 2026), 1,271,023 views, the channel's most-viewed video.
Worst: "Unfiltered Truth About Building a Company in 2025 (From Cookd VC)" (9 Dec 2025), 23,067 views (0.15x, the channel's worst outlier); "Create a business in 30 minutes" (35,197); "From Coolie to Founder" (38,673).

### 9.2 Role in the channel (INFERENCE, built on the evidence above)
1. **Reach engine and lifeboat.** In 2025, when only 8 case studies came out, podcasts brought 69% of the year's views. A 90-minute conversation costs far less research per minute than an 18-minute case study.
2. **Audience-borrowing.** Celebrity and creator guests (MaKaPa, Ashok Selvan, Tharun Kumar, Kisthenics) bring their own fans. Over time the guest list moved from business founders (2024 to 2025) to celebrities and money experts (late 2025 to 2026), following the numbers.
3. **Money is the franchise.** Madurai Veeran is a recurring "money coach" character, and every episode with him is a top-10 video. Money podcasts also get the fintech sponsors (IndiaBonds, Tickertape x2, Ditto + Zerodha, AuraGold).
4. **Theme partner for case studies.** Podcasts and case studies share themes in the same weeks (K-shaped economy, middle-class trap, wealth), so each format promotes the other.
5. **Weak engagement.** Podcast like rates are always the lowest (median 2.50% all time, 1.42% in 2026). Comment rates are too (0.104%). Viewers watch the guest and do not engage with the host. The case studies build Epaphra's own authority; the podcast builds reach and sponsor inventory.
6. The podcast also has its own Instagram (@thethirdlanepodcast) and Spotify show, both linked in every description.

---

## 10. Engagement drift and subscriber hints

### 10.1 Like rate collapse from late August 2026 (EVIDENCE)
Median like rate of new uploads by month: 2025-01 4.31%, 2026-01 3.54%, 2026-04 4.59%, 2026-07 4.58%, **2026-08 2.49%, 2026-09 1.24%, 2026-10 1.34%**.

Video by video, the turn happens on 25 Aug 2026:
| Date (IST) | Video | Views | Like rate |
|---|---|---|---|
| Fri 14 Aug 15:30 | No Water in Chennai | 97,889 | 3.29% |
| Tue 18 Aug 15:36 | The Job That Beats An IT Salary | 178,318 | 3.26% |
| Tue 25 Aug 16:14 | Don't get married | 367,188 | 1.71% |
| Fri 28 Aug 15:30 | The Curse Of Dark Skin | 486,051 | 1.72% |
| Tue 1 Sep 15:30 | Don't Invest Your Money in Your 20s | 394,856 | 1.45% |
| Tue 8 Sep 20:53 | How the Government Keeps You Poor | 306,153 | 1.24% |
| Fri 18 Sep 19:17 | How to Build Wealth in 10 Years (podcast) | 355,560 | 0.89% |
| Mon 21 Sep 16:39 | Ashok Selvan (podcast) | 465,693 | 0.73% |
| Wed 23 Sep 16:36 | ₹300 Per UPI Transaction | 276,883 | 0.68% |
| Tue 6 Oct 17:24 | Should You Buy Gold in 2026? | 340,022 | 0.59% |

Compare earlier hits: "Why Do Men Rape?" 5.38%, "Tiredness Is a Lie" 3.53%, "Kisthenics" 3.13%, "Master English" 5.05%.

**INFERENCE:** Young videos normally have a *higher* like rate than old ones, because core fans watch first. Here it is the other way round. Views went up and likes per view fell 3 to 5 times. The most likely explanations, in order:
- (a) paid promotion (Google Ads / in-feed promotion of the videos), which brings views from people who do not like or comment;
- (b) a big shift to browse or suggested traffic from outside the subscriber base;
- (c) a new audience segment.
This matters for anyone copying the channel: **the Sep to Oct 2026 view counts may overstate organic demand.** Use the outlier ratios from Jan to Aug 2026 as the cleaner benchmark. Check by comparing comment counts (harder to buy) and by watching whether these videos keep growing after promotion stops.

Supporting hint: The Q&A title (9 Oct 2026) says "900K", and the README shows 905,000 on 23 Oct 2026. That is about +5K in 2 weeks, even though the 22 uploads since 11 Aug 2026 total about 5.77M views. INFERENCE: the views are not turning into subscribers at the earlier rate, which fits (a) or (b). The "900K" in the title may be a rounded milestone recorded earlier, so treat this as weak.

### 10.2 Subscriber timeline (EVIDENCE where quoted, otherwise INFERENCE)
| Date | Subscribers | Source |
|---|---|---|
| Feb 2023 | channel's first uploads | data |
| ~Feb 2024 | start of "regular posting" | Silver Play Button description: under 3 months before 7 May 2024 |
| 7 May 2024 | 200K | Silver Play Button description |
| 9 Oct 2026 | ~900K | Q&A title "900K Q&A" |
| 23 Oct 2026 | 905,000 | README, channel_follower_count |

INFERENCE: About 700K subscribers in about 29 months (May 2024 to Oct 2026), about 24K a month on average. Growth was probably fastest during the 2024 self-help hits (the 1.13M English video) and the 2026 case-study ramp.

### 10.3 Comment-heavy videos (EVIDENCE)
Highest comment rates: "How to Choose a Leader" 1.107%, "Thoothukudi Sterlite Reopen?" 0.616%, "Did DMK make us poor?" 0.589%, "TN Budget" 0.469%, "No Water in Chennai" 0.451%, "Dark Reality of India's Civic Sense" 0.365%. Six of the top 11 comment-rate videos (2023+) are Tamil Nadu / civic case studies from 2026. The other five are small 2024 videos (Silver Play Button 14K views, $1.4B Selling Water, STAARK, Alter Ego, Fear of Failure).

---

## 11. Best and worst performers and what separates them

### 11.1 Top 15 by outlier ratio, all formats (EVIDENCE)
| # | Date | Format | Views | Outlier x | Like % | Title |
|---|---|---|---|---|---|---|
| 1 | 2024-06-07 | Self-help | 1,132,305 | 13.66 | 5.05 | 5 EASY STEPS to Master English / SWEAT framework in Tamil |
| 2 | 2025-12-14 | Podcast | 795,699 | 9.07 | 2.28 | The Truth About FD, Bonds, Real Estate & Stocks in 2026 - Madurai Veeran |
| 3 | 2024-11-29 | Podcast | 737,829 | 7.86 | 3.01 | One Video You Need to Watch Before Investing / Epaphra x Madurai |
| 4 | 2026-06-15 | Experiment | 898,918 | 6.29 | 3.90 | 1 Introvert vs 11 Strangers |
| 5 | 2024-12-05 | Self-help | 516,420 | 5.50 | 4.49 | Tell me About Yourself in English |
| 6 | 2024-09-17 | Self-help | 434,956 | 4.27 | 5.07 | How to Build REAL Confidence: 3 EASY STEPS |
| 7 | 2024-08-26 | Self-help | 432,964 | 4.25 | 4.35 | How to Stop Wasting Your Life - Dopamine Detox |
| 8 | 2026-03-27 | Podcast | 1,271,023 | 4.20 | 3.13 | Kisthenics on Why Nothing You Chase Will Make You Happy |
| 9 | 2024-10-08 | Personal | 261,806 | 4.19 | 5.06 | 7 HARSH REALITIES After College |
| 10 | 2025-11-04 | Podcast | 477,463 | 3.82 | 1.21 | MaKaPa Anand on Reality of Media Industry, Depression & Mental Pressure |
| 11 | 2024-04-20 | Personal | 156,738 | 3.64 | 5.03 | Do this If you Hate your Job / Life in Zoho |
| 12 | 2026-05-27 | Podcast | 875,281 | 3.48 | 2.17 | Dark Reality of Middle Class Trap / ft. Madurai Veeran |
| 13 | 2024-06-14 | Self-help | 309,276 | 3.04 | 5.97 | 3 Easy Ways to Become more Disciplined |
| 14 | 2026-01-06 | Personal | 374,278 | 3.00 | 3.54 | How I Made My First ₹1 CRORE! (At 24) |
| 15 | 2026-10-14 | Podcast | 440,948 | 2.84 | 1.17 | You Will Never Find Truth On The Internet / ft. Vijay Varadharaj |

### 11.2 Bottom 15 by outlier ratio (EVIDENCE)
| Date | Format | Views | Outlier x | Title |
|---|---|---|---|---|
| 2025-12-09 | Podcast | 23,067 | 0.15 | Unfiltered Truth About Building a Company in 2025 (From Cookd VC) |
| 2024-05-29 | Case study | 17,648 | 0.21 | $1.4 Billion by Selling Water / Marketing Masterclass in Tamil |
| 2023-02-28 | Case study | 9,317 | 0.22 | The Surprising Truth About Money and Wealth |
| 2025-02-19 | Podcast | 49,290 | 0.23 | How to Find Your Purpose in Life / Epaphra x Ratheesh Krishnan |
| 2024-12-18 | Podcast | 35,197 | 0.23 | Create a business in 30 minutes / Epaphra x Sanjeev |
| 2024-05-07 | Personal | 14,061 | 0.24 | The Strange Parcel by YouTube / Silver Play Button |
| 2026-02-20 | Personal | 72,341 | 0.24 | I Tested 202 Productivity Apps - These 6 Actually Work |
| 2026-10-09 | Q&A | 69,463 | 0.25 | How I'd Create Content in 2026 / 900K Q&A (14 days old) |
| 2026-02-07 | Podcast | 57,802 | 0.27 | The Truth About Franchises - Is It a Scam? |
| 2025-10-15 | Self-help | 41,115 | 0.28 | How to Land a Job Using AI (No Code Tutorial) / n8n tutorial |
| 2024-06-21 | Podcast | 47,342 | 0.31 | Freelancer to Entrepreneur to Employee / Tamil Podcast |
| 2025-08-05 | Vlog | 39,934 | 0.32 | Day in My Life & Dream Home Studio Tour |
| 2026-10-02 | Personal | 111,301 | 0.33 | 9 STUPID Mistakes I Made in 730 Days (21 days old) |
| 2025-07-18 | Podcast | 38,673 | 0.33 | From Coolie to Founder with Billion-Dollar Clients |
| 2024-09-27 | Self-help | 42,596 | 0.33 | Reality of Successful People |

### 11.3 Case studies only: top 8 and bottom 8 by outlier ratio (EVIDENCE)
Top: Dark Skin 2.35x (486K), Truth About Zoho 2.16x (268K), Did DMK make us poor? 2.10x (272K), Don't get married 1.99x (367K), Don't Invest in Your 20s 1.91x (395K), 8 AI TOOLS 1.88x (357K), Grow Money Without Stocks 1.76x (230K), No Real Friends? 1.65x (205K).
Bottom (leaving out the 2-day-old Ambani video): $1.4B Selling Water 0.21x, Money and Wealth 0.22x, Buying Things You Don't Need 0.35x, Smart People Stay Poor / Dunning Kruger 0.38x, Talent Stack 0.41x, Parasocial 0.52x, Civic Sense 0.53x, AI Proof Skills 2025 0.56x, CTC vs In-Hand 0.57x, 87% of Money Fake 0.58x.

### 11.4 What separates winners from losers (INFERENCE, each point tied to the evidence above)
1. **Personal stakes beat system stakes.** Winners are about the viewer's own life decision or identity: skin, marriage, investing in your 20s, friends, tiredness, your first ₹1 crore, your English, your confidence. Losers explain a system or concept from the outside: Dunning Kruger, talent stack, parasocial theory, civic sense, CTC maths, money creation.
2. **A contrarian command or taboo beats a neutral explainer.** "Don't get married" and "Don't Invest in Your 20s" go against what family says. "Did DMK make us poor?" names a party and asks a loaded question. "Why Do Men Rape?" names a taboo straight out.
3. **Insider access beats desk research.** "The Truth About Zoho" (an ex-employee goes back to Zoho, 2.16x), "Do this If you Hate your Job / Life in Zoho" (3.64x), the surgeons in an operation theatre (heart video), the school election experiment (leader video), "1 Introvert vs 11 Strangers" (6.29x). When Epaphra goes somewhere or does something, it outperforms.
4. **For podcasts, the guest's fame or money promise decides everything.** Money and celebrity guests get a median of 466K to 631K; business founders 128K. Founder-of-a-company-you-don't-know episodes are the worst performers on the channel.
5. **Talking about the channel itself loses.** Silver Play Button, studio tour, 900K Q&A, productivity apps, 9 mistakes all sit at 0.24x to 0.33x. The audience comes for the subject, not the creator, except when the personal story promises money ("How I Made My First ₹1 CRORE! (At 24)", 3.00x).
6. **Old-style generic self-help is dead on this channel since 2025** (0.28x to 0.56x).
7. **News-only state topics lose reach but win comments** (Sterlite 0.64x with a 0.62% comment rate; TN budget 0.96x with 0.47%).

---

## 12. Replication checklist from the numbers (INFERENCE, for the skill files)

1. **Cadence:** start at 1 case study a week, Friday 15:30 IST. Add Tuesday 15:30 when the team can hold quality. Put podcasts or extras on Wed, Sat or Sun around 16:00 to 16:45.
2. **Mix target (2026 model):** about 60% case studies, 25 to 30% podcasts, about 10% personal / experiment. No generic self-help.
3. **Topic filter, in order:** (a) does it touch the viewer's own body, money, family or identity? (b) is there a Tamil Nadu angle or a Tamil phrase? (c) is there a timely hook (season, year, news, celebrity) on an evergreen core? Pure news topics only when the debate is hot. Expect comments, not reach.
4. **Title:** 7 words / under about 40 characters, a "you" or taboo angle, a question or a "Don't" command, a shocking ₹ or % number if there is one, no jargon in front, no suffix.
5. **Length:** 15 to 20 minutes, about 10 chapters.
6. **Sponsor:** match the brand category to the topic. Put a short slot after the hook (minute 1 to 3), or weave the product in as "the tool I use" in the practical section. Fintech, insurance, business software and education are the buyers.
7. **Podcast:** book money experts and celebrities. A recurring money guest (like Madurai Veeran) is a franchise. Use the "provocative statement / ft. Guest / ep. N" title.
8. **Measure** each video against its 10 neighbours (outlier ratio), not raw views. Watch like rate as a sign of whether views are organic.

---

## Gaps and uncertainties
- No traffic-source, CTR, retention or subscriber-per-video data (needs YouTube Studio access). Every "why" above is inferred from public counts.
- No Shorts / Reels data, although the 200K-in-3-months clue says short-form drove early growth.
- The 2 podcasts without metadata (Major Indrabalan, Gukesh) are not in any table.
- News-peg and topic labels are my judgement. Real-world event dates (TN election results, Diwali 2026, wedding season, Jio IPO timing) are not confirmed from an outside source here.
- The late-August 2026 like-rate break suggests paid promotion, but that cannot be proven from this data.
- Descriptions are a current snapshot. Sponsor and affiliate blocks may have been edited after upload, so they do not prove the original upload-day setup.
- Views for the 8 videos under 31 days old are still growing.

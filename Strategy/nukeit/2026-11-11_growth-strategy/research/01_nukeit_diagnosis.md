> Research report from the NukeIt growth strategy run of 11 Nov 2026 (see this folder's README).
> Kept as the research pass wrote it. Paths like `data/...` point to `data/` in this folder; only the key
> tables were kept there (raw downloads, thumbnails and caption dumps were left out for size).

## NukeIt diagnosis, 11 Nov 2026

- `longform_exact_2026-11-11.csv` and `longform_analysis.txt`
- `shorts_timeline_2026-11-11.csv` (all 167 Shorts; 104 with exact dates, the rest interpolated) and `shorts_analysis.txt`
- `audio_tracks.json`, `playlists_2026-11-11.json`
- `raw_lf/`, `raw_shorts/` (trimmed yt-dlp JSON)
- `thumbs/` (15 thumbnails, banner, avatar), `sheet_320.jpg` and `sheet_168.jpg` (contact sheets)
- `scripts/` (re-runnable)

The repo was not touched. yt-dlp hit no 429 errors or bot checks, and Apify was not used. The Oct snapshot is treated as 20 Oct (22 days ago).

### 1. Long-form now (exact; 89.3K subs, +1.7K since 20 Oct)
| Upload | Video | Length | Views | Likes | Comments | Like% | Gain since 20 Oct |
|---|---|---|---|---|---|---|---|
| 31 Oct 26 | IRCTC "Who Profits When Trains Are Full?" | 10:36 | 30,045 | 506 | 41 | 1.68 | new (2,731/day) |
| 23 Oct 26 | Credit cards "How Credit Card(s) Really Work" | 13:24 | 55,875 | 1,086 | 82 | 1.94 | new (2,941/day) |
| 10 Oct 26 | Truth About Banks | 8:08 | 14,326 | 366 | 29 | 2.55 | +1,483 (+11.5%) |
| 25 Sep 26 | GTA 6 strategy | 7:28 (was 8:22) | 58,694 | 764 | 92 | 1.30 | **+11,182 (+23.5%)** |
| 1 Aug 26 | Rich & poor kids (RTE) | 5:51 | 4,384 | 216 | 18 | 4.93 | +360 |
| 23 Jul 26 | NEET / Jantar Mantar | 4:46 | 6,244 | 258 | 53 | 4.13 | +156 |
| 21 Jul 26 | Jana Nayagan ₹1,000 cr? | 7:02 | 8,550 | 481 | 82 | 5.63 | +196 |
| 14 May 26 | India's Secret Gold Move | 7:10 | 14,243 | 673 | 61 | 4.73 | +210 |
| 8 May 26 | IPL Is NOT Cricket | 5:57 | 324,475 | 4,044 | 481 | 1.25 | +257 |
| 22 Apr 26 | Who Really Runs India? | 6:52 | 106,863 | 4,205 | 292 | 3.93 | +950 |
| 26 Jul 25 | Brand quiz | 20:53 | 9,300 | 313 | 51 | 3.37 | +130 |
| 12 Jul 25 | Don't Buy Land… | 6:21 | 21,147 | 1,022 | 94 | 4.83 | +167 |
| 4 Jul 25 | Kinder Joy banned | 5:41 | 14,906 | 522 | 94 | 3.50 | +80 |
| 27 Jun 25 | Shrinkflation | 4:28 | 10,520 | 500 | 94 | 4.75 | +82 |
| 25 Jan 25 | One Family Controls Pepsi, KFC… | 5:28 | 197,818 | 4,865 | 541 | 2.46 | +279 |

**Long-form diagnosis**
- **Hit rate.** The median is 14,906. 5 of 15 videos reached 3x the median: IPL, Pepsi, Who Runs India, GTA and Credit cards. 5 are under 0.75x: Shrinkflation, the quiz, Jana Nayagan, NEET and RTE. The top 3 hold 72% of long-form views. The 2026 median is 22,186, and the last 4 uploads have a median of about 43K, the best run since Apr-May.
- **The two newest.** They had the fastest starts on record: Credit cards 2,941 views/day and IRCTC 2,731/day, against GTA's 1,900/day at 25 days and Banks' 1,284/day at 10 days.
  - **What they did right:** a wallet object everyone uses, with a "who profits" paradox; a series (Banks → Credit cards → IRCTC, and Credit cards did 3.9x Banks); a clean "NOT FREE" thumbnail; statement titles with no emoji or #tamil; and, for the first time, chapters, named sources and targeted tags. Like% of 1.7-1.9 shows reach beyond subscribers.
  - **Weaker:** IRCTC asks a question twice (title "Who Profits…?" and thumbnail "WHY TATKAL IS HARD?"). Comments are low (41 and 82). The promo Shorts were small: Credit cards had 3 (9,076 / 3,901 / 9,684) and IRCTC had 4 (4.6K-13.3K). The watch-page title has a grammar error: "How Credit Card Really Work in Tamil".
- **Evergreen vs stopped.** Only GTA still grows (508/day). Banks has slowed to 67/day. The other 11 videos together gained 2,867 views in 22 days, which is **130 views/day for the whole back catalogue**. IPL earns 12/day and Pepsi 13/day, so nothing compounds.
- **Cadence.** Gaps between uploads (days): 153, 7, 8, 14, 270, 16, 6, 68, 2, 9, 55, 15, 13, 8. Since 25 Sep there have been 4 uploads in 36 days, the steadiest stretch ever.
- **Length.** Length vs views Spearman is 0.11. The 10-13 minute videos had the fastest starts, so length is not a limit.
- **Topic.** System maps median 197,818 (3 videos); money system median 30,045 (3: 56K, 30K, 14K); single trick 14,906; policy debate 5,314.
- **Titles.** "?" 8,925 (6) vs 21,147 (9); emoji 14,243 vs 18,026 without; #tamil 11,396 vs 21,147 without; a mass object named in the title 55,875 (7) vs 12,382 (8).
- **Engagement.** Like% vs views Spearman -0.73; comment% vs views -0.68.
- **Metadata changes:**
  - **GTA was trimmed by 54 s** (502 → 448 s), exactly the length of the flagged Breaking Money "buy TTWO" segment. Its last chapter is now 10 s.
  - **An English (US) auto-dub track is on every upload since about 24 Oct**, including GTA retroactively.
  - **10 of the 50 newest Shorts were tagged with the wrong language**: 7 English and 3 Korean, although the audio is Tamil. Every upload since 17 Oct is tagged Tamil, but the Banks long-form is still tagged English.
  - No description links to a related NukeIt video (Who Runs India has one link).

### 2. Shorts trend (104 exact dates)
| Window | Shorts | Per week | Median | 100K+ |
|---|---|---|---|---|
| Jan-11 Feb 2025 | 26 | 4.3 | 102,774 | 13 |
| 13 Jun-6 Sep 2025 | 57 | 4.6 | 61,226 | 17 |
| 27 Mar-14 May 2026 | 24 | 3.4 | 30,596 | 6 |
| 15 May-20 Jun 2026 (peak) | 20 | 3.8 | **148,272** | 12 |
| 21 Jun-2 Aug 2026 | 14 | 2.3 | 30,198 | 2 |
| 26 Sep-23 Oct 2026 | 13 | 3.2 | 28,802 | 1 |
| **24 Oct-10 Nov 2026** | 13 | **5.1** | **11,252** | **0** |

- **The decline started after about 20 June and deepened after the blackout.** All 167 Shorts have a median of 53.6K, so the latest is about 1/5 of the historical level. Age is not the explanation: October Shorts gained only 1-37% in 22 days.
- **Blackouts with zero uploads in any format:** 11 Feb-13 Jun 2025 (122 days), **6 Sep 2025-27 Mar 2026 (202 days)**, and 2 Aug-25 Sep 2026 (about 54 days). That is about 375 of 672 days, 56%.
- **Promo vs standalone.**
  - Since 26 Sep, **13 of 26 Shorts promote a long-form: median 6,484, against 35,266 for standalone**. Promo like% is 5.3 (fans only) vs 3.2.
  - Since April the gap is 14,264 (28) vs 62,008 (49).
  - **Still working:** Toilet AI winner 111.8K, Clothing size 99.4K, JioPC 93.1K, Singapore 90.5K, Bank money 65.9K. "Why…" titles since April have a median of 80,858 (12). The best length is 40-50 s (61.5K, n=26), against 21.2K under 40 s.
- **English test.** "Why Is Singapore So Developed? | English" is a Tamil-original Short with an English dub track and an English-locale title. It has 90,452 views and 126 comments, the most comments since June. Without Studio's audio-track split, its effect cannot be measured.

### 3. Thumbnails (viewed at 1280, 320 and 168 px)
- **The formula:** host cut-out (Swetha in 11 of 15, in the same white high-neck top and a neutral stare in 10), red background in about 7, 1-4 word ALL-CAPS English text, one prop, a brand logo or a celebrity.
- **Hits** show a recognisable world plus a statement or mystery: "THE IPL SCAM NOBODY SEES" with 5 cricketers; "HE CONTROLS EVERYTHING!" with a "?" face and 4 logos; "NOT FREE" with 2 cards; "10,000 CRORE" with the GTA box.
- **Misses** are question or debate text: "SAME SCHOOL?", "GOOD OR BAD?", "₹1000 CR PODHUMA?", "CAN YOU GUESS & WIN?". **Question-text thumbnails have a median of 8,925 (6) vs 55,875 for statements (9).** This is confounded with topic.
- **Problems:**
  - Secondary labels are unreadable at 168 px: POOR KID/RICH KID, PEOPLE GOLD/RBI GOLD, the MLA/CM/MP chips, 120g/13.2g.
  - The Tamil-script badge on Banks sits under the duration stamp.
  - Collages of 4-7 faces turn into noise at small size (they only work with famous faces).
  - The GTA number is partly hidden by heads.
  - Gold's "INDIA ECONOMY CRASHING DOWN" over-claims against its title.
  - The repeated outfit and expression make videos look alike.
- **Strengths:** big text is legible at small size, the brand is consistent, and the text complements the title rather than repeating it.

### 4. Channel page (what a logged-out new visitor sees)
- **The header's first link is broken.** "Business" Instagram points to instagram.com/nuke_it__, which shows "Profile isn't available". The real account is @nuke.it._ with 21.8K followers, up from 20.6K.
- **No trailer or featured video.** The first shelf shows the 6 latest uploads, including RTE (4.4K) and NEET (6.2K). IPL, Pepsi and Who Runs India do not appear on the home page.
- **The banner and description are out of date.** They read "Brands, Business, Marketing Explained Like Never Before!" plus a nukemarketing.in email, with no Tamil, no money or current-affairs promise, and no schedule.
- **Playlists are mixed dumps.** There are 5: Business Breakdown (88 items, 7 long-form), Marketing Hacks (62/1), Current Affairs (51/5), Finance (14/2), Nuke Games (2/1). There is no series playlist, and only Finance has a description.
- **Posts are dormant.** The last post was about 3 months ago (a Jana Nayagan poll with 610 votes).
- **Other facts:** joined Jun 2018, 28.28M total views, 183 videos. Long-form is about 3% of channel views.

### 5. Repo conclusions (15) and what the fresh data says
1. Shorts are the reach engine and long-form converts weakly. **Confirmed** (long-form is 3% of views). The engine is now stalling.
2. Long-form hits are system maps of mass-emotion worlds. **Confirmed** (72% of long-form views), and extended to "who profits from your wallet object" (Credit cards 56K).
3. Policy and debate lose on every platform. **Confirmed** (RTE and NEET are still the bottom two).
4. A Short that spends the reveal hurts the long-form, and promo Shorts don't predict it. **Confirmed and sharpened** (promo 14.3K vs standalone 62.0K).
5. Post just before a mass event and never forecast. **Not retested.** GTA's +23.5% fits "a hype object inside its window".
6. Statement titles beat questions. **Confirmed** (21.1K vs 8.9K), and thumbnail text follows the same pattern.
7. #tamil and emoji help. **Confirmed for Shorts** (60.9K vs 16.5K). **Contradicted for long-form** (#tamil 11.4K vs 21.1K).
8. Low like% means reach beyond fans. **Confirmed** (Spearman -0.73).
9. The killed-guess hook and two-voice skits drive reels. **Untested** (no transcripts).
10. Ad breakdowns (749K median) and marketing tricks were abandoned. **Confirmed:** none since 2025, and the "Why [brand]" Shorts still win.
11. Length has no effect; the house range is 5-9 min. **Weakened:** 10-13 min had the best starts.
12. Shorts continued during the 270-day long-form silence (29 Shorts). **Contradicted:** there was a 202-day total blackout.
13. The Shorts list is in reverse chronological order. **Confirmed** (dates monotonic).
14. The GTA buy call is the top legal risk. **Addressed** (cut by 54 s).
15. Sequels to proven hits are the safest bets. **Still none made**, but the series effect is confirmed (Credit cards 3.9x Banks).

### 6. Top 10 problems and opportunities, ranked
1. **The Shorts collapse.** The latest 13 have a median of 11,252, against 54-60K historically and 148K in the peak. Only 1 of 26 since 26 Sep passed 100K. Shorts carry about 97% of channel views.
2. **The promo flood.** Half of Shorts since 26 Sep promote a long-form (median 6,484 vs 35,266) and do not lift it. Cap it at 1 teaser per long-form and make the rest standalone.
3. **Blackouts.** 56% of days since Jan 2025 had no upload (gaps of 122, 202 and about 54 days). Protect the current streak with a fixed weekly long-form slot.
4. **Scale the money series.** Credit cards (2,941/day) and IRCTC (2,731/day) are the best starts on record. Label it as a series and extend it, with sequels to IPL (the auction is in Dec) and Pepsi.
5. **No evergreen tail.** The back catalogue earns 130 views/day. Add search-first titles, series playlists, end-screens and description cross-links (0 of 15 have them now).
6. **Return to the winning Shorts lane.** "Why [brand/object]…" has a median of 80.9K. Ad breakdowns (749K median) have been missing since 2025. The recent winners are standalone curiosity Shorts.
7. **Thumbnails.** Question text 8.9K vs statements 55.9K, illegible secondary labels, and a repeated look. Use 2-3 word statements with one object, vary the expression, and use Test & Compare.
8. **The channel page.** Fix the broken Instagram link, add a trailer or featured hit, rewrite the banner and description (Tamil, money explainers), and replace the 88-item playlist dumps.
9. **Topic discipline.** Policy and forecast videos are still the bottom three (4.4K-8.6K), and that July-August batch preceded the blackout.
10. **The English dub and language tags.** Fix the Banks language tag (still English) and check that every upload is tagged Tamil (10 of the 50 newest Shorts were wrong). Measure the English track's share in Studio, since Singapore had 90K views and 126 comments. Low confidence.

**Caveats:** there is no CTR, retention or traffic-source data. Old Shorts views are rounded where not fetched. The two newest videos are only 11 and 19 days old.

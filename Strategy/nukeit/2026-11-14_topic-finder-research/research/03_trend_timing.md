# Agent 3 report: will a trend still be wanted 1 to 2 weeks later?

Labels: **[E]** = EVIDENCE (with number and source), **[I]** = INFERENCE (my reasoning). Today is 2026-11-14. All code and data are in `<work folder>/research/trend_study/` (the build's work folder, not kept; the tables the skill uses are copied to `../model/research/trend_study/`).

## 0. Bottom line

1. **[E]** Most news spikes are mostly over before our video could come out. I took 223 random India Wikipedia spikes from Apr to Oct 2026. Half of the topics fell to half their peak within 2 days (median half-life 2 days, and 72% fell that far within 2 days). Fourteen days after the peak, the median topic was at 4.3% of its peak, and only 28% were still at 10% of peak or more (`events_final.csv`, `summary_by_type_en.csv`).
2. **[E]** What lasts: film and series releases (77% still at 10% of peak or more at +14) and business or brand topics that people already searched before the news (52%, but see the caveat). Topics that climbed for 2 or more days before peaking also last (46%, against 23% for one-day blasts). What dies: one-off scheduled events once they are over, such as matches and results (9%); yearly days (0%); deaths and disasters (17%); politicians (12%); sports people (10%).
3. **[E]** The best single early signal is how much interest is left on day 2 or 3 after the peak. If day 2 is still at half the peak or more, 65% of topics are still at 10% of peak or more at +14. If day 2 is under 15% of the peak, only 6% are. On a time split (learn on Apr to Jul, test on Aug to Oct) this one signal scored AUC 0.84.
4. **[E]** Tamil and English behave the same for the same event. For 35 events with both a Tamil and an English Wikipedia article, median +14 was 0.036 (Tamil) and 0.038 (English), with Wilcoxon p = 0.54. Spikes that start on Tamil Wikipedia die faster (median +14 = 0.015, half-life 1 day), because most of them are deaths, memorial days and politicians.
5. **[E]** A Tamil YouTube check on one event, the TN election result of 4 May 2026, used 96 videos from 21 channels. Videos posted 0 to 3 days after the result got 1.35x their own channel median. Videos posted 8 to 14 days after got 1.16x, and 31 to 60 days after got 0.86x (Spearman rho -0.25, p = 0.03).
6. **[I]** What this means for NukeIt with a 1 to 2 week lead:
   - Never build a video around the news itself (a person, a result, a death).
   - Use the news only as the hook for a system or "who profits" story that people want anyway.
   - Use scheduled pegs and publish **before** the date.
   - Chase a fresh trend only if it passes the day-2 test.

## A. Literature (primary sources)

| Source | Finding | What it means for a 1 to 2 week lead |
|---|---|---|
| Crane and Sornette 2008, PNAS 105(41):15649, "Robust dynamic classes revealed by measuring the response function of a social system" (https://arxiv.org/abs/0803.2189, DOI 10.1073/pnas.0803685105) | **[E]** About 5 million YouTube videos. About 90% show no burst or only random activity. In the other 10% (about 500,000 videos), decay after a burst follows a power law ~1/t^p in three classes. (a) Sudden outside shock, with 80 to 100% of views on the peak day: p ≈ 1.4. (b) Outside shock that spreads: p ≈ 0.6. (c) Built up from inside, with long growth before the peak and 20% or less of views on the peak day: p ≈ 0.2. They report θ = 0.4 ± 0.1. | **[I]** My arithmetic from the exponents: compared with day 1 after the peak, a sudden shock is at 7^-1.4 = 6.6% on day 7 and 2.5% on day 14. A spreading shock is at 31% and 21%. A built-up topic is at 68% and 59%. So a topic that **built up** can survive our lead time, and a one-day shock cannot. **[E]** Our data agree in direction: built-up spikes had median +14 = 0.089, sudden spikes 0.037. |
| Szabo and Huberman 2010, "Predicting the popularity of online content", Communications of the ACM 53(8) (https://arxiv.org/abs/0811.0405) | **[E]** Early popularity predicts later popularity on a log scale. For YouTube, the correlation with day-30 views is 0.92 after about 5 days. For Digg it is 0.98 after 5 hours. Digg stories go stale fast, while YouTube videos are "still found long after" upload. Content that decays fast is easier to predict, and evergreen content gives larger errors. | **[I]** The early decay rate is a usable predictor. **[E]** Ours: log(day+3 share) against log(+14 share) gives Pearson r = 0.73 (n = 250). **[I]** On YouTube, search keeps old videos alive, which is why a timeless video with a news hook keeps earning after the news dies. |
| Lorenz-Spreen, Mønsted, Hövel, Lehmann 2019, "Accelerating dynamics of collective attention", Nature Communications 10:1759 (https://pmc.ncbi.nlm.nih.gov/articles/PMC6465266) | **[E]** Twitter top-50 hashtags stayed in the top 50 for 17.5 hours on average in 2013 and 11.9 hours in 2016. Peaks stay the same height but come sooner and fall faster. This holds in Twitter, Google Books, box office, Google Trends and Reddit, **but not in Wikipedia or publications**. Their model blames more content being produced and consumed, which uses up limited attention faster. | **[I]** Social-media chatter dies faster than our Wikipedia numbers show. Treat our persistence numbers as an **upper bound** for Instagram or X buzz. A 1 to 2 week lead only works for topics with a reason to exist beyond the buzz. |
| Leskovec, Backstrom, Kleinberg 2009, "Meme-tracking and the dynamics of the news cycle", KDD (https://www.cs.cornell.edu/home/kleinber/kdd09-quotes.pdf) | **[E]** 90 million articles from 1.65 million sites (Aug to Oct 2008). Phrase volume is nearly symmetric around the peak. Outside an 8-hour window it decays exponentially, e^(-bt), with b = 2.15 per day after the peak and 1.77 before it. Blogs peak 2.5 hours after news media. | **[I]** e^-2.15 ≈ 12%, so the median news phrase loses about 88% of its extra volume within a day. The news cycle itself lasts days, not weeks. |
| Singer et al. 2017, "Why We Read Wikipedia", WWW (https://arxiv.org/abs/1702.05379) | **[E]** About 30,000 survey responses. The topic was in the media for 30% of readers, came up in conversation for 22%, was for work or school for 16%, and was a current event for 13%. | **[I]** People do look up explanations after news (an "explainer window"), but Wikipedia shows that window is days long. |
| García-Gavilanes, Mollgaard, Tsvetkova, Yasseri 2017, "The memory remains", Science Advances 3:e1602368 (https://www.arxiv.org/abs/1609.02621) | **[E]** About 1,500 articles on plane crashes. A new crash sends more total attention to **older related events** than to the new event itself. | **[I]** News revives interest in the bigger, older story. That supports "news as hook, system or history as the video" (for example, a new IPL auction leads into IPL franchise economics). |
| Baram-Tsabari and Segev 2015, "The half-life of a teachable moment: the case of Nobel laureates", Public Understanding of Science 24(3):326-337; authors' 2018 note (https://sagepus.blogspot.com/2018/06/when-and-why-do-people-google-nobel.html) | **[E]** Search interest in laureates' names often lasts only one day, while interest in their discoveries lasts much longer. Qualitative only: I could not open the full paper for exact day counts. | **[I]** The person's name dies fast and the concept lasts longer. Make the video about the concept or system, not the name. |
| Mestyán, Yasseri, Kertész 2013, PLOS ONE 8(8):e71226 (https://arxiv.org/abs/1211.0970) | **[E]** Wikipedia activity before a film's release predicts its box office. | **[I]** Films build up before release. **[E]** Ours: films had median rise of 2 days, and 68% of their extra attention came after the peak day. |
| Candia et al. 2019, Nature Human Behaviour 3:82-91 | **[E]** Long-run attention decays in two stages (communicative memory, then cultural memory) over years. | **[I]** Not relevant at a 2 week scale. It explains why "rise and fall" and history stories stay evergreen. |
| Google Trends help, "Trending now" (https://support.google.com/trends/answer/3076011) | **[E]** Trending now shows searches that surged recently and are linked to a news story. Each trend is marked "Active" or "Ended" (back to normal), and the default chart covers the last 24 hours. | **[I]** The Trends feed tells us something is hot **now**. It cannot tell us whether it will still be hot in 2 weeks, so the skill needs the decay rules below. |

## B. Empirical study (Wikimedia, Apr to Oct 2026)

**Method.**
- **[E]** India top-per-country daily lists, 2026-04-01 to 2026-10-31. I got 204 days and 192,164 rows. Ten days returned 404 from the API: 7 May, 19 Jul, 12 and 13 Aug, 28 Sep, 4, 16, 17, 20 and 29 Oct.
- A spike event is an article entering the list after at least 7 days out of it, with one event per article (its biggest run). I dropped Main Page, Special and other namespaces, and always-on articles (in the list on 35% or more of days). This gave 14,119 candidate events, 2,922 of them with India peak views of 5,000 or more.
- Sample: 224 English Wikipedia events, a random draw stratified by month (India peak 5,000 or more, peak by 24 Oct). I added 58 Tamil Wikipedia events (every ta event with India peak 2,000 or more) and 27 business events (keyword-picked supplement, because the random draw had only 3 business events).
- For each event I fetched daily user pageviews from peak minus 35 days to peak plus 35 days.
- Ratios use a 3-day mean around day +7, +14 and +21, divided by the peak. Baseline is the median of days -30 to -8. Rise days count the unbroken climb before the peak (each day at least 10% of the spike above baseline).
- Types were labelled by me from title and date. Deaths were corrected with Wikidata date of death (P570). Code is in `s1` to `s10*.py`.
- 307 of 308 series were valid spikes (peak at least 3x baseline, or a new article). One adult/junk Tamil article was removed.

**Persistence by type, English Wikipedia.** Ratio = views divided by peak; brackets show the 25th to 75th percentile.

| Type | n | +7 median [IQR] | +14 median [IQR] | Still at 10%+ of peak at +7 / +14 | 25%+ at +14 | Still >2x baseline at +14 | Half-life (days) |
|---|---|---|---|---|---|---|---|
| Film / series / show release | 34 | 0.39 [0.22-0.55] | 0.20 [0.12-0.34] | 94% / 76% | 41% | 91% | 4 |
| Business / company* | 25 | 0.14 [0.10-0.40] | 0.10 [0.05-0.21] | 72% / 52% | 20% | 56% | 2 |
| Person in news (not death) | 98 | 0.08 [0.03-0.22] | 0.04 [0.02-0.10] | 46% / 25% | 4% | 42% | 2 |
| Policy / govt / infra launch | 17 | 0.09 [0.07-0.12] | 0.05 [0.03-0.07] | 29% / 24% | 0% | 41% | 2 |
| Sudden news (death, crime, conflict) | 18 | 0.08 [0.04-0.17] | 0.03 [0.02-0.09] | 44% / 17% | 6% | 44% | 2 |
| Recurring yearly day | 15 | 0.07 [0.04-0.10] | 0.05 [0.02-0.07] | 27% / 0% | 0% | 13% | 1 |
| Scheduled one-off (match, result, launch day) | 32 | 0.05 [0.01-0.12] | 0.02 [0.01-0.04] | 28% / 9% | 0% | 13% | 1 |
| **All, random sample** | 223 | 0.094 [0.04-0.24] | 0.043 [0.02-0.12] | 49% / 28% | 8.5% | 45% | 2 |

\* 22 of the 25 business events are the keyword supplement, not random. They lean towards big brands such as Tata, Apple, NSE and RBI Governor, which have large standing interest.

**[E]** Sub-types:
- Releases: series +14 = 0.24 (75% still at 10% or more), films 0.14 (68%).
- People: entertainment people 0.064 (41%), politicians 0.034 (12%), sports people 0.016 (10%).
- Events: election 0.028 (20%), death-related articles 0.026 (8%).
- Companies: 0.067 (42%).

Source: `summary_by_subtype_en.csv`.

**[E]** The "2x baseline" test is weak. Articles nobody read before pass it easily: Mohsina Kidwai was at 0.5% of peak at +14 but still above 2x her tiny baseline. Use "share of peak" as the main test.

**Shape and standing interest.**
- **[E]** Built-up spikes (rise of 2 days or more): n = 88, +7 = 0.21, +14 = 0.089, 46% still at 10% of peak or more at +14. Sudden spikes: n = 162, 0.075, 0.037, 23%. Source: `summary_by_shape_en.csv`.
- **[E]** Peak under 10x the normal level (big standing interest): +14 = 0.15, 67% at 10% or more. Peak 10 to 50x: 0.066, 38%. Peak over 50x (came from nothing): 0.020, 16%. Source: `summary_by_spike_size.csv`.
- **[E]** The spike part itself (views above baseline) is almost gone by +14 for every type except films. Share of the spike left at +14: film 0.18, business 0.034, person 0.012, sudden 0.009, scheduled 0.001. Source: `summary_excess_by_type.csv`.
- **[I]** So "business persists" really means "big brands are always searched". The news adds a short bump on top of steady demand. That is NukeIt's sweet spot: a timeless topic with a news hook.

**Before versus after the peak.** **[E]** Share of the extra attention (day -7 to +14) that comes before and after the peak day (`prepeak_by_type.csv`):

| Type | Before the peak day | After the peak day |
|---|---|---|
| Scheduled one-off | 33% | 33% |
| Yearly day | 22% | 23% |
| Film | 17% | 68% |
| Sudden news | 0.5% | 60% (but it fades fast) |

**[I]** For scheduled and yearly pegs, publish 0 to 3 days **before** the date.

**Early signal.** **[E]** Day +2 views as a share of the peak, against how many topics were still at 10% of peak or more at +14 (`early_signal_d2.csv`):

| Day +2 share of peak | n | Still at 10%+ of peak at +14 |
|---|---|---|
| under 15% | 63 | 6% |
| 15 to 30% | 61 | 13% |
| 30 to 50% | 54 | 33% |
| 50% or more | 72 | 65% |

Using the day +3 share instead: 6%, 20%, 46% and 81% for the same bins.
- **[E]** 5-fold AUC for "+14 at 10% of peak or more": type only 0.73, day+2 share only 0.82, type + rise + day+2 0.82.
- **[E]** Time split (learn Apr to Jul, test Aug to Oct, test n = 107): type-only table AUC 0.75 (Brier 0.196); day+2 table AUC 0.84 (Brier 0.168). Source: `s10_validate.py`.

**India-only cross-check.** **[E]** I re-measured the 31 biggest spikes (India peak 20,000 or more) using India-only list data. Median India +7 was 0.062, against 0.070 from global views. 68% were still in the India list at +7 and 32% at +14. **[I]** Global per-article ratios are a fair stand-in for India. Source: `india_list_crosscheck.csv`.

**Tamil Wikipedia.**
- **[E]** Native ta spikes (n = 57): +7 = 0.028, +14 = 0.015, half-life 1 day, 9% still at 10% of peak or more at +14.
  - By type: person (18) 0.079 / 0.031; sudden (12) 0.019 / 0.006; yearly day (13) 0.015 / 0.008; film (4) 0.29 / 0.17.
  - The mix is mostly 2026 deaths (Bharathiraja, Bhagyaraj, S. Janaki, Deva and others), memorial days and politicians after the 4 May result.
- **[E]** Paired twins (same event, ta and en articles, ta peak at least 3x its baseline, n = 35): +7 0.083 against 0.087, +14 0.036 against 0.038. The ta article was higher in 49% of pairs (Wilcoxon p = 0.54). Source: `ta_en_pairs_metrics.csv`.
- **[I]** Language does not change the decay. Topic type does.

**Tamil YouTube lag check (TN election 2026).** **[E]** Exact upload dates came from yt-dlp. Each video's views are divided by its own channel's median for Mar to Aug 2026 videos (`yt_lag_tn_election.csv`).

| Posted | n | Median vs channel median | Share above channel median |
|---|---|---|---|
| Before the result | 21 | 1.14 | 57% |
| 0 to 3 days after | 14 | 1.35 | 93% |
| 4 to 7 days after | 14 | 1.15 | 64% |
| 8 to 14 days after | 8 | 1.16 | 50% |
| 15 to 30 days after | 14 | 1.01 | 50% |
| 31 to 60 days after | 23 | 0.86 | 48% |

**[I]** For a mass Tamil event that keeps developing, a video posted 1 to 2 weeks later still does about normal, but loses the premium of being early. It is one political event with small n, so treat it as a sanity check only.

**Limits.**
- **[I]** Wikipedia measures people looking up facts, not YouTube demand, and per Lorenz-Spreen it decays slower than social media.
- **[I]** Labels are mine; 27 events have an unknown cause.
- **[E]** The Wikimedia API allowed about 8 to 10 calls a minute from this machine, then returned HTTP 429 with Retry-After of 25 to 53 seconds. Wikidata shares the same limit.

## C. Rule set for the skill (simple and testable)

**Definition.** **[I]** "Still worth a video" means interest on publish day is at least 10% of the trend's peak (WARM). HOT means at least 25%. This only answers the timing question. The NukeIt topic filter (wallet, who profits, no politics) still applies separately.

**Inputs.** Type, age in days, last 7 days of interest (Google Trends daily or Wikipedia daily views), plus a 30-day baseline if Wikipedia data is available.

**Step 1. Read the curve.**
- Peak = the highest day.
- k = days since the peak.
- c = today divided by the peak.
- Rise = days it climbed before the peak.
- Standing = peak divided by baseline. If there is no baseline, use the lowest day of the 7 and mark it low confidence.

**Step 2. Hard rules.** **[E]** from section B.
- Scheduled one-off or yearly day, already past: no news video. Only 9% and 0% were still at 10% of peak at +14.
- Scheduled date still ahead: plan to publish 0 to 3 days before it.
- Still rising (today is the highest day so far): chance it is still at 10% of peak 14 days from now, by type (`lookup_rising.csv`):
  - film 85%
  - business 54%
  - person 39%
  - policy 13%
  - scheduled 11%
  - yearly 0%

**Step 3. Lookup table.** **[E]** For a trend first seen k days after its peak with today's share c: the chance it is still at 10% of peak or more 7 / 14 days later (`lookup_spot_day.csv`, n = 250):

| Today's share c | k = 1 | k = 2 | k = 3 | k = 5 |
|---|---|---|---|---|
| 50% or more | 66% / 46% | 81% / 60% | 88% / 63% | 89% / 83% |
| 25 to 50% | 24% / 11% | 45% / 34% | 64% / 39% | 78% / 38% |
| 10 to 25% | 7% / 7% | 20% / 6% | 25% / 13% | 33% / 26% |
| under 10% | 0% / 17%* | 3% / 5% | 3% / 3% | 3% / 3% |

\* n = 6 only. **[I]** If k = 1, wait one more day before deciding: 59% of spikes are still at half their peak on day 1, so day 1 separates them poorly.

**Step 4. Points rule (one number for the skill).**
- Type: film +2, business +1, person 0, other 0, policy -1, sudden -1, scheduled -2, yearly -2.
- Day 2 or 3 share: 50% or more +3; 30 to 50% +1; 15 to 30% -1; under 15% -3.
- Climbed 2 or more days before the peak: +1.
- Peak under 10x normal (standing interest): +1.

**[E]** Observed chance by total points (n = 250; `points_rule_calibration.csv`):

| Points | Still at 10%+ of peak at +7 | at +14 |
|---|---|---|
| -3 or less | 14% | 3% |
| -2 to -1 | 27% | 12% |
| 0 to 1 | 47% | 32% |
| 2 to 3 | 77% | 36% |
| 4 or more | 98% | 80% |

- **[E]** Out-of-time test (Aug to Oct): AUC 0.89; the 4-or-more group hit 84%.
- **[I]** I chose these weights after seeing all the data, so that test number is optimistic. The clean out-of-time result is the day+2 table at AUC 0.84.

**Step 5. Decision and plain-words reason.** **[I]**
- **GO NEWS** when the +14 chance is 60% or more. Example reason: "Still at 60% of its peak two days later and it built up over 3 days. 8 in 10 trends like this were still wanted 2 weeks later."
- **HOOK ONLY** when it is 20 to 60%: make the timeless system video and use the news in the first 30 seconds.
- **SKIP NEWS ANGLE** when it is under 20%.
- Add an absolute floor so a big percentage of a tiny trend does not count. For example: Google Trends IN-TN traffic of 2000+, or Wikipedia India peak of 5,000+ per day, which is our sample's floor.

**How to test it.** **[I]**
- Log every call (date, topic, inputs, P7, P14).
- At +7 and +14, fetch the real Wikipedia or Trends value and score monthly with Brier score and hit rate.
- Also log the NukeIt video's views against the channel median at day 7. Retune the tables every quarter.

**Free signals the skill can fetch.**

| Signal | Endpoint | Status | Use |
|---|---|---|---|
| Google Trends daily RSS | `https://trends.google.com/trending/rss?geo=IN` and **`geo=IN-TN`** | **[E]** Both returned HTTP 200 on 14 Nov 2026, with 10 items each. Fields: title, `ht:approx_traffic` (for example 200+, 2000+, 5000+), pubDate, news item title, URL and source. The IN-TN feed had Tamil queries (வழக்கு, நீட், வங்கி). | Finds new trends and Tamil Nadu ones. There is no history, so poll daily and store to build our own 7-day curve. |
| Google News RSS | Tamil edition: `https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta`. Search: `https://news.google.com/rss/search?q=<query>+when:7d&hl=ta&gl=IN&ceid=IN:ta` (and `hl=en-IN&ceid=IN:en`) | **[E]** The search for தங்கம் returned 100 items with pubDate (gold falling below ₹13,000 a gram, 12 to 13 Nov). | Counting articles per day gives a news-volume curve. It also shows whether Tamil outlets are still writing on day 3 and later. |
| Wikipedia pageviews | `https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{en or ta}.wikipedia/all-access/user/{title}/daily/{start}/{end}` and `.../top-per-country/IN/all-access/YYYY/MM/DD` | **[E]** Works. About 8 to 10 calls a minute, then HTTP 429 with Retry-After; send a User-Agent. | Gives the measurements the rules need: peak, day+2 share, rise, baseline. |
| YouTube search | `https://www.youtube.com/results?search_query=<q>&sp=CAI%253D` (sorted by upload date) via `python -m yt_dlp --flat-playlist` | **[E]** Tested: returns id, title and view_count, but no dates in flat mode. The "this week" filter `sp=EgIIAw%253D%253D` was not tested. | Shows how many Tamil videos already exist on the topic and how they are doing. |
| Reddit RSS | `https://www.reddit.com/r/Chennai/top/.rss?t=week` | **[E]** HTTP 200 with 25 entries (Diwali pollution, AQI). r/TamilNadu returned 429 when called 3 s later, so wait 10 s or more between Reddit calls. | Shows what Chennai is angry or curious about. |
| GDELT | not usable | **[E]** HTTP 429 from this machine | Skip. |

## D. Scheduled pegs, 14 Nov 2026 to 14 Feb 2027

Status meaning: Verified = found a dated source (official, or several reports). Estimated = calendar maths, a single non-official source, or convention. The NukeIt angle column is all **[I]**. Start research about 2 weeks before each date.

| Date | Peg | Status and source | NukeIt angle |
|---|---|---|---|
| 15 Nov 2026 (Sun) | IPL 2027 retention deadline | Verified by reports: Outlook India, 26 Oct 2026, citing Cricinfo (https://www.outlookindia.com/sports/cricket/ipl-2027-mini-auction-date-venue-announced-goa-retention-deadline-report). One outlet says it was extended to 17 Nov; unconfirmed. | Retention economics |
| 16 Nov 2026 to ~20 Jan 2027 | Sabarimala season: opens evening of 16 Nov; Mandala Pooja 27 Dec; reopens 30 Dec; Makaravilakku 14 Jan | Estimated; no official TDB calendar found (https://hindutone.com/temples/sabarimala-mandalam-makaravilakku-2026-27-season-guide/) | Who profits from the Ayyappa season (a long window, which suits our lead time) |
| 24 Nov 2026 (Tue) | Karthigai Deepam, Tiruvannamalai Maha Deepam | Estimated; panchang sites agree, one conflicting page (https://www.drikpanchang.com/festivals/karthigai-deepam/karthigai-deepam-date-time.html?year=2026) | Lamp and temple-town economy |
| 27 Nov 2026 (Fri) | Black Friday and year-end sales | Date verified by calendar maths (US Thanksgiving is 26 Nov). Indian e-commerce participation is estimated. | Fake-discount psychology |
| 4 Dec 2026 (Fri) | RBI policy decision (meeting 2 to 4 Dec) | Verified: RBI press release, 23 Mar 2026 (https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62422) | EMIs, "where your 100 rupees goes" |
| 13, 16, 19 Dec | India vs Sri Lanka ODIs (Delhi, Bengaluru, Ahmedabad); T20Is 22, 24, 27 Dec | Verified via BCCI fixtures, seen in search results but not opened (https://www.bcci.tv/articles/2026/news/55556333/fixtures-unveiled-for-team-india-s-international-home-season-2026-27) | Background only |
| 15 Dec | Advance tax, 3rd instalment | Estimated (statutory default, not checked) | Wallet Short |
| **16 Dec 2026 (Wed)** | **IPL 2027 mini-auction, Goa** | Verified by several reports (Outlook, Crictracker) | Publish 13 to 15 Dec. IPL as a business is our biggest hit vein (324K). |
| 20 Dec 2026 (Sun) | Vaikunta Ekadasi (Srirangam) | Estimated; calendars agree, one page conflicts (https://hindutone.com/festivals/vaikuntha-ekadashi-2026-date-mukkoti-ekadashi-india/) | Temple economy Short |
| Early to mid Dec | Year-end data reports (Spotify Wrapped, Google Year in Search, Swiggy and Zomato yearly reports) | Estimated | Data pegs for Shorts |
| 25 Dec, 31 Dec, 1 Jan | Christmas; belated ITR deadline 31 Dec; "rules changing from 1 Jan"; car price hikes from 1 Jan | Holidays verified (TN list); ITR deadline and price hikes estimated | Wallet videos |
| Dec to mid Jan | Margazhi music season; northeast monsoon and cyclone season (monsoon set in over TN on 15 Oct 2026) | Season estimated. Onset verified from IMD (https://mausam.imd.gov.in/Forecast/mcmarq/mcmarq_data/press%2015102026.pdf). IMD's Oct to Dec outlook is mixed. | Floods and insurance only if it happens; no forecasts |
| 3, 6, 9 Jan 2027 | India vs Zimbabwe ODIs | Verified via BCCI fixtures (search results) | Low fit |
| 7 to 19 Jan 2027 | 50th Chennai Book Fair, YMCA Nandanam | Verified by report (https://newstodaynet.com/2026/10/10/50th-chennai-book-fair-to-be-held-from-jan-7-to-19-at-nandanam/) | Tamil publishing business |
| 14 Jan to 7 Feb | WPL 2027 season | Verified by report (https://www.newsbytesapp.com/news/sports/wpl-2027-season-dates-announced/story) | Low fit |
| 14 Jan 2027 | Pongal film releases: *Pocket Novel* (Vijay Sethupathi) on 14 Jan; *Vettuvam* (Pa. Ranjith) for Pongal | Announced, may move (https://www.dtnext.in/entertainment/cinema/vijay-sethupathis-pocket-novel-locks-pongal-release, https://www.dtnext.in/entertainment/cinema/pa-ranjiths-vettuvam-set-for-a-pongal-2027-release) | Box-office economics after release. Never a forecast (the Jana Nayagan forecast got 9K). |
| **15, 16, 17 Jan 2027** | **Thai Pongal (Fri 15), Thiruvalluvar Day (16), Uzhavar Thirunal (17)**; Jallikattu around these days | Holidays verified via TN 2027 list as reported by GoodReturns, 23 Oct 2026 (https://www.goodreturns.in/news/tamil-nadu-holidays-2027-government-announces-24-public-holidays-check-full-list-and-long-weekends-1543037.html). Jallikattu dates estimated. | Pongal shopping, bus fares, Jallikattu economy |
| 21 Jan to Feb | Border-Gavaskar Test series: 1st Test Nagpur from 21 Jan; **2nd Test Chennai 29 Jan to 2 Feb** | Verified via BCCI fixtures (search results) | Chepauk ticket and stadium economics |
| 22 Jan 2027 (Fri) | Thaipusam | Verified (TN holiday list) | Palani economy |
| 26 Jan 2027 (Tue) | Republic Day; sales around mid Jan | Day verified; sale dates estimated | Sale psychology |
| **1 Feb 2027 (Mon)** | **Union Budget 2027-28**; Economic Survey a few days earlier | Estimated: convention since 2017, not yet announced; pre-budget talks ran 12 Oct to 13 Nov (https://www.angelone.in/news/market-updates/union-budget-2027-28-finance-ministry-to-begin-pre-budget-discussions-on-october-12-2026) | Budget wallet video; prepare the evergreen parts ahead |
| 5 Feb 2027 (Fri) | RBI policy decision (meeting 3 to 5 Feb) | Verified (RBI release above) | EMIs |
| 8 to 18 Feb | TN Class 12 practicals. Theory exams: Class 12 from 3 Mar, Class 10 from 17 Mar. | Verified by report of the DGE timetable, 14 Oct 2026 (https://www.dtnext.in/news/tamilnadu/tn-class-12-public-exams-to-begin-on-march-3-class-10-exams-from-march-17) | Tuition and coaching business |
| 14 Feb | Valentine's Day | Fixed date | Gift-marketing psychology Short |
| 16 Feb 2027 | CBSE Class 10 and 12 board exams begin | Verified (https://newsonair.gov.in/cbse-releases-2027-board-exam-date-sheet-exams-begin-16th-february/) | Edtech business |

## Files (all under the trend_study folder above)

Code:
- Data pull: `s1_pull_top_india.py`, `s2_select_events.py`, `s2b_biz_supplement.py`, `s3_fetch_series.py`
- Metrics and labels: `s4a_wikidata.py`, `s4b_metrics.py`, `s4c_labels.py`, `s5_make_ta_pairs.py`
- YouTube check: `s6_yt_match.py`, `s6b_fetch_dates.py`, `s6c_yt_lag.py`
- Analysis and validation: `s7_analyze.py`, `s7b_baseline.py`, `s8_lookup.py`, `s9_prepeak.py`, `s10_validate.py`

Data and results:
- Raw and per-event: `top_india_daily.csv`, `candidate_events.csv`, `events_final.csv`, `labels.csv`
- Summaries: `summary_by_type_en.csv`, `summary_by_subtype_en.csv`, `summary_by_shape_en.csv`, `summary_by_spike_size.csv`, `summary_excess_by_type.csv`, `prepeak_by_type.csv`
- Rule tables: `early_signal_d2.csv`, `early_signal_r3.csv`, `lookup_spot_day.csv`, `lookup_rising.csv`, `points_rule_calibration.csv`
- Cross-checks: `india_list_crosscheck.csv`, `summary_by_type_ta_native.csv`, `ta_en_pairs_metrics.csv`, `yt_lag_tn_election.csv`, `yt_lag_videos.csv`

Raw downloads: `raw_top/`, `series/`, `papers_raw/` (paper PDFs and text), `feeds_raw/` (RSS samples).
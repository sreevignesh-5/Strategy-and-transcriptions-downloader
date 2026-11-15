## Status
- **findings.md was not written.** The harness refused my Write call with the message "Subagents should return findings as text, not write report files." I did not try to get around that block. The full findings.md content is in Part 2 below. Save it unchanged as `research/strategists/findings.md`.
- **Citation links:** citations in Part 2 use `[[CODE m:ss]]` placeholders. To turn them into deep YouTube links:
  - Save the text as `findings_draft.md`.
  - Run `python -I <scratch folder>/research/scripts/linkify.py findings_draft.md findings.md`. All 41 codes are mapped in that script. Section 6 of the document also lists every code with its URL.
- **What exists on disk** (all under `<scratch folder>/research/`):
  - `strategists/transcripts/`: 41 raw transcripts plus a condensed `.c.txt` version of each, about 430K words.
  - `strategists/extracts/G1…G7*.md`: per-video principle tables with timestamps and quotes. I checked 660 quotes by script: 658 match within about 40 s of the cited time, and I fixed the other 2 by hand.
  - `strategists/video_meta.tsv`: upload dates.
  - `scripts/`: search, transcript, condense, metadata, verify and linkify scripts.
- **Fetch limits:** after about 42 transcript fetches, YouTube started blocking my IP, so I stopped fetching. I did not use Apify ($0 spent).

---
# PART 1: Summary

## Strategists and sources (credentials checked)
1. **Paddy Galloway**: YouTube strategist. His own site has a MrBeast testimonial saying Paddy did consulting work for him. Hosts in 2026 name Red Bull, Jesser and the Philadelphia Eagles as clients, with "10B+" or "50B" views; these figures are inconsistent and come from hosts. He runs an accelerator, and Jenny Hoyos is an alum. 7 sources, from 2021 to Sep 2026.
2. **Derral Eves**: founder of VidSummit, executive producer of The Chosen, author of *The YouTube Formula* (Wiley 2021; 2.0 came out Sep 2026). He says MrBeast was a consulting client (Utah Business, Wikipedia). Both sources are heavily promotional.
3. **MrBeast handbook ("How to Succeed in MrBeast Production")**: 36-page onboarding document leaked in Sep 2024. MrBeast has not confirmed it publicly; two former producers confirmed it to Passionfruit and Business Insider.
4. **Chucky**: MrBeast's packaging and thumbnail lead, on YouTube's Creator Insider channel (Mar 2024 and Oct 2026).
5. **Todd Beaupré**: YouTube Senior Director, Growth & Discovery; has run the discovery team since 2014 (VidCon bio). Sources: Creator Insider "Algorithm 2026" and "Algorithms in 2025".
6. **Rene Ritchie**: YouTube Creator Liaison since 2022. Sources: NAB Show 2026, Katarina Mogus interview (Nov 2025), Collabs explainer (Jul 2026).
7. **Todd Sherman** (YouTube Shorts product lead), **Pierce** (YouTube satisfaction PM, 2022) and the auto-dubbing product lead (Feb 2026), plus YouTube Help pages and the YouTube blog.
8. **Colin and Samir**: creator-economy show that publishes its own channel data.
9. **Aprilynne Alter**: YouTube educator who runs a bootcamp. She names **no clients**, and two of her videos are sponsored by tool makers.
10. **Ed Lawrence (Film Booth)**: YouTube educator. Says he has written over 1M words of scripts; names no clients.
11. **Jenny Hoyos**: Shorts creator, about 10M views per Short on average per her host. Her long-form averaged about 50K at the time. Gave a TED talk.
12. **Jake Thomas**: title newsletter writer. A/B tested 103 titles, mostly on big channels; credentials are thin.
13. **Matt Gielen**: Little Monster founder; did algorithm research in 2016–17. Used only as an outdated baseline.
14. **Johnny Harris**: former Vox journalist. Runs a team of about 25 and makes about 30 videos a year. Source: his "How I Write" interview with David Perell.
15. **Ganesh Prasad**: Think School co-founder. Reached 1M subscribers in 11 months and 3M in about 2 years. Shares his topic and research process.
16. **Tanmay Bhat (with Varun Mayya)**: Indian creator and agency founder. Source for Indian team shapes and rupee economics.
- **Books:** *The YouTube Formula*, *Made to Stick* (SUCCESs, curse of knowledge) and *Contagious* (STEPPS).
- **Reused, not redone:** the Kallaway decode already in the repo.
- **Gap:** I found no primary-source strategist behind the big Indian or Tamil creators.

## Key facts that change the plan
- **Test & Compare winners:** YouTube picks the winner by watch-time share, not CTR. You can test up to 3 titles and/or thumbnails, and a test takes up to 2 weeks.
- **Tamil dubbing:** a Tamil video can be auto-dubbed **only into English**, with no expressive speech. Dubs keep about 75% of the original's average view duration. YouTube's advice is to dub most of what your audience watches, in a few languages, rather than a little in many.
- **Shorts view counting changed on 31 Mar 2025:** every start or replay now counts as a view, and the old metric is now called "Engaged views". NukeIt's historic 60K Shorts median was counted the old way, so compare recent Shorts against it using engaged views.
- **Shorts and long-form:** they do not hurt each other, and YouTube says channels that post both grew faster. But Shorts viewers rarely convert to long-form unless you engineer it with a reason to click plus the related-video link. Examples: Jenny gets about 10M per Short vs about 50K per long video; Samir calls a 44M-view Short "empty views".
- **No single metric:** CTR and AVD fall as a video reaches a broader audience. Many evergreen videos get most of their views a month or more after upload (Todd, 2026).

## Top 25 action rules (ranked by expected impact)
1. **Greenlight ideas on proven ceilings.** Use 3x+ outliers from Tamil, Hindi and English business, cricket-business and current-affairs channels as proof. Paddy PGOR 10:08, 42:33; Aprilynne AAI 4:01.
2. **Turn the 3 hits into named franchises and remake them**, at least monthly: "₹ Crore Business", "Who Really Owns It", "Who Runs…". Paddy PG27 26:24, 33:49; Derral DEVQ 26:19.
3. **Package before scripting.** Write 10 titles and 3 truly different thumbnails, and give the designer a thumbnail brief before production. Kill any idea you can't package. Paddy PGOR 1:14:14, 1:20:20, 56:43; Ed FBJC 5:25; MrBeast handbook.
4. **Publish 1 long-form video a week for the next 50,** at a pace you can keep for 52 weeks. 15 videos is too small a sample to learn from. Paddy PGJC 41:16, PG25 1:32:43; MKBHD/Paddy MOY 23:42.
5. **Run Test & Compare on every upload** with variants that differ a lot. Write down your predicted score out of 10 before release. Help page (Test & Compare); Todd CHT 26:28; Rene RNAB 3:27; Paddy PGOR 1:22:20, PG25 44:30.
6. **Confirm the click within about 10 s** using the thumbnail's own image or number. Open the next question by 30 s and keep the intro under 45 s. Paddy PGOR 1:45:20; Samir CSOR 21:41; Chucky CHT 12:42; Help (intro metric).
7. **Import proven English and Hindi explainer formats into Tamil** with Tamil stakes ("be a magician"). PG25 15:31, 16:53; PGOR 51:19.
8. **Run every idea through the CCN test and the 80% overlap rule.** CCN means it must work for core, casual and new viewers. Use universal words and broad descriptors, with no jargon. PGJC 14:13; PG25 41:07, 1:10:17; PGOR 1:28:24; Jake JT 3:27.
9. **Script as a chain of open questions with rupee stakes for the viewer.** Use the hook topic as the way in, then bring in the business concept ("fold in the vegetables"). Join beats with but/therefore. CSOR 55:26; PGOR 1:59:29; Johnny JHP 12:19; Rene RKM 24:13.
10. **Judge videos by views and the retention curve against your last 10 and your prediction.** Day 1 is only a packaging alarm, days 7–14 give the packaging verdict and day 28+ gives the idea verdict. Use the subscriptions feed as the clean test of the content itself. PGOR 1:40:36; Todd YT26 6:46, 36:03, 10:53; MrBeast "1 out of 10"; Help (typical retention).
11. **First hire: a thumbnail designer.** Test text-heavy Tamil thumbnails, since Paddy says Asian-language audiences click text-heavier thumbnails. PGOR 2:42; PGJC 29:47; DE26 1:28:27.
12. **Second hire: a researcher and fact-checker** who returns a sourced info doc. The strategist keeps the story and the script. JHP 1:22, 30:36, 47:00; TSK 14:22, 16:31.
13. **Use a two-column script** (voice-over on the left, visuals on the right, colour-flagged assets) **plus a "shame draft" review** (voice and rough visuals laid on a timeline to judge flow before the real edit). Editors can then work without the strategist in the edit. JHP 17:04, 19:48, 29:14.
14. **Repurpose Shorts in two ways.** Use them as a test bench for long-form topics, and as same-topic trailers that end on an open question with the related-video link set. Measure long-form views that come from Shorts. RNAB 17:39; RKM 6:44; CS13 22:18, 29:43; CSOR 1:09:38; PGSH 4:02.
15. **Diagnose the weak Shorts instead of posting more:**
    - Compare against the old median in engaged views.
    - Check the viewed vs swiped-away metric.
    - Rebuild hooks: a first frame that reads without sound, one idea per Short, a mechanism that pulls viewers to the end, a trimmed tail, and topical subjects.
    - Sources: Help 10059070; Sherman JHCI 20:12; Jenny JHCI 1:22, JHJC 2:42, 7:24, 16:18; Rene RNAB 27:48.
16. **Each month, plan one news-pegged idea and one timeless idea.** When news hits an old topic, re-promote that video. TS1M 15:50; TSK 14:22; RNAB 6:08; YT25 14:30.
17. **Run a weekly idea funnel:** 10 ideas a day go into a bank, the criteria cut most of them, the survivors become one-pagers, and the team votes. PGOR 55:21; PGJC 1:00:10; CSOR 24:21; JHJC 12:54.
18. **Test 15–20+ minute "complete story" episodes** on bigger stories, after checking your TV share. PG27 2:43, 8:48, 46:34; CS13 43:23; YT26 16:21.
19. **Multi-language, depth first.** Turn on reviewed English auto-dub now. Test a Hindi audio track on the top 5 videos by watch time and judge it on total watch time per track after 60 days. Help (auto dubbing); YTAD 3:21, 5:21; YT25 11:45; RKM 12:08; PG27 25:44.
20. **Grow regular viewers on purpose:** a consistent feel, series playlists, a no-brainer next video, and community posts and polls. Check new, casual and regular viewers monthly. Help (viewer tips); RKM 17:31, 22:12; DE26 2:54:27.
21. **Repackage the back catalogue.** Run Test & Compare on the existing 15 long-form videos, starting with the best retention. Help; PGOR 1:05:29; CS13 38:36.
22. **Collab with Tamil finance, tech, cricket and cinema-trade creators around news moments.** YouTube's study found +25–30% first-week views from collabs. YTCO 0:41, 2:02.
23. **Make accuracy part of the brand:** check every claim, put sources in the description, and correct mistakes publicly. JHP 30:36; TSK 16:31, 29:24.
24. **Spend production money on clarity** (maps, icons, on-screen numbers, clean audio), not cameras. Use AI for research, B-roll and thumbnail concepts, never for the script. PGOR 2:10:56, 2:18:20; JHP 25:10; TS1M 17:17; DE26 59:07.
25. **Monetise in order:** ads plus a sponsor deck with 1-minute integrations now, a course or memberships later, and never count on Shorts revenue. PGOR 2:26:26; CSOR 1:19:05; TSMU 3:22, 5:23; VMT 32:01; DE26 29:03.

## Main disagreements and outdated advice
- **Disagreements:**
  - **Shorts → long-form:** YouTube points to correlation, while practitioners report weak conversion.
  - **Video length:** Paddy and Colin & Samir favour longer videos for TV. Todd says YouTube is just following demand, and the Kallaway decode found length is not the lever.
  - **One topic vs freedom to experiment:** the older Gielen and Derral view is that variety fails. Todd and Rene (2026) say a bad or off-topic video doesn't hurt the channel.
  - **Smaller splits:** first-hours judgement, CTR targets, manual thumbnail swaps vs Test & Compare, 30-second retention benchmark (70% vs 90%), and comments as a signal.
- **Outdated:**
  - The 60-second Shorts limit (now 3 minutes since Oct 2024).
  - The 2022 statement that Shorts and long-form histories are kept separate.
  - "Returning viewers", now replaced by new/casual/regular viewers.
  - Manual 48-hour thumbnail swaps.
  - Gielen's 2016–17 subscriber and metadata model.
  - Titles under 50 characters (Paddy now says about 60).

---
# PART 2: Full content for `research/strategists/findings.md`

# NukeIt growth playbook: what the top YouTube strategists (and YouTube itself) actually say

Built 11 Nov 2026 for NukeIt (@NukeIt_Official): Tamil business, marketing and current-affairs explainers; 89.3K subscribers; 15 long-form videos (median about 14K views; hits 324K, 198K, 106K); 167 Shorts (historic median 60K, recent ones much weaker); a strategist who owns strategy, story, flow and scripting.

**In one line:** every serious source converges on the same loop: pick ideas with a proven ceiling, package them before you write, confirm the click in the first seconds, judge with views and retention against your own last 10 videos, and turn whatever works into a repeatable format. NukeIt's three hits already follow that loop by accident; the plan is to do it on purpose, every week.

---

## 0. Read me first

| Item | Value |
|---|---|
| Primary sources | 41 video transcripts (about 430,000 words) of strategists in their own words, YouTube staff on YouTube's own channels, YouTube Help pages, the YouTube blog, the MrBeast production handbook, 3 books |
| How they were read | Each transcript was read in full (8 parallel readers, plus the lead analyst for the newest Paddy Galloway episode). Every principle carries a timestamp. 660 extracted quotes were machine-checked against the transcripts: 658 matched within one paragraph (about 40 s) of the cited time, 2 were corrected by hand |
| Upload dates | Pulled for all 41 videos (Section 6). The window is mainly 2024 to Nov 2026; older items are flagged |
| Not used as evidence | Listicle blogs, AI summaries, third-party "algorithm secrets" posts. Secondary press only to date or locate a primary source (for example the MrBeast handbook) |
| Grades | **Official** = YouTube staff or Help page. **Data** = the speaker shows numbers or a test. **Practice** = a top practitioner's stated method, no data shown. **Opinion** = a view with reasoning only |
| Link format | `[[CODE m:ss]]` = the video at that second (codes in Section 6; `research/scripts/linkify.py` turns them into deep links) |
| Quote policy | Paraphrased; only a few 2-4 word labels the speakers coined ("glance test", "click to unpause", "empty views") are kept so you can search for them |

**Three traps.** (1) Most strategists speak from English-language, US-centric channels with big teams; every "NukeIt" line below is my translation to a Tamil explainer channel with a small team, unless stated otherwise. (2) Self-reported numbers ("we grew X by 400%") are claims, not audited data, and are marked. (3) YouTube's surfaces change every few months (Shorts length, view counting, testing tools, dubbing languages); Section 4 lists what has already changed.

---

## 1. Who we studied

### 1.1 Strategists and practitioners

| Person | Credentials (and where verified) | What we used |
|---|---|---|
| **Paddy Galloway** | YouTube strategist and consultant. His own site carries a MrBeast testimonial saying Paddy did consulting work for him, plus PrestonPlayz and LoverFella; the site's older claim is "700m views/month" for clients (https://www.paddygalloway.com/). Hosts introduce him in 2026 as working with Red Bull, Jesser and the Philadelphia Eagles, with "10B+" ([[PG27 0:00]]) or "50B" views ([[PGOR 0:00]]): host claims, inconsistent. Runs a creator accelerator (hundreds of students a year, [[PG27 11:29]]); Jenny Hoyos is an alum ([[JHJC 19:02]]) | 7 videos: Colin and Samir 2025 and 2027, Open Residency masterclass (Sep 2026), Jay Clouse (Aug 2024), his own breakdowns (Ryan Trahan 2022, Beluga 2021), a 2021 Shorts clip |
| **Derral Eves** | Founder of VidSummit, executive producer of *The Chosen*, author of *The YouTube Formula* (Wiley 2021; "2.0" released Sept 2026 per Tubefilter https://www.tubefilter.com/2026/09/28/derral-eves-youtube-formula-book/amp/). Wikipedia and Utah Business confirm VidSummit and The Chosen; he writes that MrBeast was a consulting client and later a VidSummit investor (https://www.utahbusiness.com/entrepreneurship/2023/02/02/derral-eves-founded-creatus-vidsummit-crowdfunded-tv-series-the-chosen/). His own site blocked automated reading (403) | 3-hour "YouTube has changed" stream (Sep 2026), vidIQ podcast (Sep 2025). Heavy self-promotion in both; sales claims marked |
| **MrBeast production handbook** ("How to Succeed in MrBeast Production") | 36-page internal onboarding document published by Rosanna Pansino in Sept 2024. MrBeast has not publicly confirmed it; two former MrBeast producers confirmed it to Passionfruit and Business Insider (per https://benzinga.com/z/41018088). Read via the full reproduction at https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/ and Simon Willison's notes (https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/) | Metrics (CTR, AVD, AVP), first-minute structure, "1 out of 10" scoring, critical components, communication, A-players |
| **"Chucky" (MrBeast's packaging and thumbnail lead)** | Appears on YouTube's own Creator Insider channel next to YouTube's head of discovery | 2 Creator Insider episodes (Mar 2024, Oct 2026) |
| **Aprilynne Alter** | YouTube educator (Creator Crew bootcamp per Tubefilter, Jul 2025: https://www.tubefilter.com/2025/07/18/aprilynne-alter-creator-crew-spotify/); says she has reviewed thousands of thumbnails and runs a 12-week accelerator. **Names no clients** in these videos (the "hired by MrBeast" line in her idea video refers to Jay Alto, not her). Two videos sponsored by tool makers (One of 10, Spotter) | Ideas (Jul 2024), titles (Feb 2025), thumbnails (Aug 2026) |
| **Ed Lawrence (Film Booth)** | YouTube educator; says he has written over a million words of scripts since 2019; runs script workshops; no named clients (https://podcast.creatorscience.com/guests/ed-lawrence/) | 3 videos (2021-2024) |
| **Matt Gielen** | Founder and CEO of Little Monster Media Co.; co-wrote Tubefilter's "Reverse Engineering the YouTube Algorithm" Part I (2016) and Part II (2017) (https://www.tubefilter.com/2017/02/16/youtube-algorithm-reverse-engineering-part-ii/) | 3 videos, 2017-2021: used for history and to mark what is outdated |
| **Jake Thomas** | Runs a title newsletter with a 1,400-title outlier database ([[JT 8:51]]); credentials thin beyond his own tests | "I A/B tested 103 titles" (Dec 2025) |
| **Colin and Samir** | Creator-economy show and channel; publish their own channel data | 3 episodes (Jul 2024; Jan 2026 on Open Residency; Sep 2026 Made on YouTube post-show) |
| **Jenny Hoyos** | Shorts creator; hosts cite 600M+ views in a year and about 10M average per Short; TED speaker; her long-form averaged about 50K at the time ([[JHJC 35:19]]) | 3 sources (Oct 2023; Dec 2024 with YouTube's Shorts product lead; TED Jan 2025) |
| **Johnny Harris** | Former Vox video journalist; runs a team of about 25 making about 30 documentary explainers a year ([[JHP 0:41]]) | "How I Write" with David Perell (Mar 2025); 2019 video on learning craft |
| **Ganesh Prasad (Think School co-founder)** | Think School reached 1M subscribers in 11 months and 3M in about two years ([[TS1M 10:47]], [[TSK 7:31]]); Indian business case studies plus courses | 3 sources (2022-2023) |
| **Tanmay Bhat with Varun Mayya** | Indian creators who run content teams and an agency (Moonshot) | "0 to 1 million content creator path" (Dec 2023): Indian team shapes and rupee earnings |
| **Kallaway (internal)** | Short-form hook strategist; already decoded in this repo | `channels/kallaway/research/strategy_decode/MASTER_DECODE.md`, reused, not redone |

### 1.2 YouTube's own voices

| Person / page | Role | Sources |
|---|---|---|
| **Todd Beaupré** | Senior Director, Growth and Discovery; runs the discovery product team (home feed and recommendations) since 2014 per his VidCon bio (https://vidcon.com/anaheim/speaker/9502) | Creator Insider "YouTube Algorithm 2026" (1 Sep 2026), "Algorithms in 2025" (Jan 2025), thumbnail episodes with Chucky |
| **Rene Ritchie** | YouTube Creator Liaison since July 2022 (https://tubefilter.com/2022/07/20/youtube-creator-liaison-rene-ritchie/), ex-iMore editor in chief | NAB Show AMA (Apr 2026), Katarina Mogus interview (Nov 2025), Collabs explainer (Jul 2026), host of the Todd episodes |
| **Todd Sherman** | Product Lead, YouTube Shorts ([[JHCI 0:00]]) | Shorts algorithm Q&A (Aug 2023); with Jenny Hoyos (Dec 2024) |
| **Pierce** | YouTube product manager working on satisfaction | Shorts top questions (Jul 2022: dated) |
| Auto-dubbing product lead | YouTube | Auto dubbing explained (Feb 2026) |
| **YouTube Help** | Official | Test & Compare https://support.google.com/youtube/answer/13861714 ; audience retention https://support.google.com/youtube/answer/9314415 ; new, casual and regular viewers https://support.google.com/youtube/answer/10246996 and tips https://support.google.com/youtube/answer/13615784 ; automatic dubbing https://support.google.com/youtube/answer/15569972 ; how Shorts views are counted https://support.google.com/youtube/answer/10059070 |
| **YouTube blog** | Official | Multi-language audio rollout https://blog.youtube/news-and-events/multi-language-audio/ (creators who added audio tracks saw over 25% of watch time from non-primary-language views; Jamie Oliver's views tripled) |

### 1.3 Books (key ideas, in my words)
- ***The YouTube Formula*, Derral Eves (Wiley 2021; 2.0 in Sept 2026).** The algorithm follows the viewer, so study the viewer, not the algorithm. Loop of try, fail, analyse, adjust. Win the click with title and thumbnail, then hold the viewer with a setup that keeps the promise; read analytics as viewer behaviour (CTR, retention, returning viewers). Source of the "viewer avatar" and "try-fail-analyse-adjust" habits below; the stream ([[DE26 1:24:22]]) says 2.0 adds discovery, Shorts, AI and TV.
- ***Made to Stick*, Chip and Dan Heath (2007).** Ideas stick when Simple (one core message), Unexpected (break a pattern, open a curiosity gap), Concrete (people, objects, numbers you can picture), Credible (checkable details), Emotional (make one person feel something) and told as Stories. The enemy is the curse of knowledge. For NukeIt: "₹50,000 crore" works only when made concrete (per match, per fan); jargon kills reach (Paddy makes the same point on EBITDA, [[PGOR 1:28:24]]).
- ***Contagious*, Jonah Berger (2013).** Things spread through STEPPS: Social currency, Triggers, Emotion (high-arousal: awe, anger, amusement), Public, Practical value, Stories. For NukeIt: "did you know one family controls Pepsi and KFC in India?" is social currency for WhatsApp; IPL season, the Union Budget and big IPOs are triggers to time videos.

### 1.4 Gaps
- No public, primary-source strategist for big Indian or Tamil creators was found (searches for the teams behind Dhruv Rathee, Ranveer Allahbadia, Raj Shamani returned only press profiles). Indian evidence comes from creator-operators (Think School, Tanmay Bhat) and Paddy's India cases.
- No source gives Tamil-specific data (CTR, title language, upload time). Those are flagged as **tests**, not rules.

---

## 2. Principles by area

Format: **Principle.** Who and where (grade). Evidence. *NukeIt:* application.

### a. Positioning, niche and audience
**Bottom line:** narrow channel (Tamil money-and-power stories behind things people already know), broad individual ideas.

**a1. Start narrow, expand outward; you cannot start broad and narrow later.** Paddy, [[PGOR 31:45]], [[PGJC 37:52]] (Practice). Forrest Galante was signed at 20-30K views a video on extinct animals in 2023 and now does zoo tours and big cats at millions; most 100K-1M-a-video channels started niche. *NukeIt:* keep the core; expand later into geopolitics-as-business (Think School: "mother of all business case studies", [[TSK 21:15]]), personal money stakes, Tamil Nadu companies.

**a2. Every video must work for core, casual and new viewers (CCN).** Paddy, [[PGOR 23:02]], [[PGJC 14:13]], [[PG25 8:05]] (Practice); Todd, [[YT26 27:55]] (Official): plan for core fans, casual fans and first-timers; broad-appeal videos get more views. Jesser example: same month, studio tour (core) hundreds of thousands, challenge (casual) about 1M, NBA-access video (new) 14M. *NukeIt:* the IPL video worked because a cricket fan with zero business interest still wants it.

**a3. 80% rule: about 80% of videos share about 80% of their audience; experiment one in four or five.** Paddy, [[PG25 41:07]], [[PGOR 53:19]], [[PG27 17:36]] (Practice); Aprilynne's 80%-of-existing-audience check, [[AAI 18:57]].

**a4. Treat the channel as one show: who is it for, why would they watch, is it unique to you.** [[PG25 1:08:56]]; Samir's identities / emotions / actions grid, [[CSOR 9:31]]; "a channel is a show", [[CSOR 2:23:33]] (Practice). Fastest growth lever is a second video watched, so who-it-is-for must be steady, [[CSOR 14:14]]. *NukeIt grid:* identities = Tamil students, young professionals, small-business owners, cricket and cinema fans; emotion = "now I see how the game works" plus pride it is in Tamil; action = share, watch the next one.

**a5. Lock in your competitive advantage (access, authority, a perspective only you have).** Paddy, [[PG25 29:40]], [[PG27 18:56]], [[PG27 57:26]], [[PG27 58:48]] (Opinion): with about 20M uploads a day plus AI, every obvious video gets made; generic how-to is what AI hurts. Samir: familiar enough to be recognised, different enough to stand out, [[CSOR 39:11]]. *NukeIt:* the moat is Tamil-first explanation plus Tamil Nadu angles (Think School chose English partly because South Indians felt YouTube wasn't made for them, [[TSK 12:19]]); add access over time (Tamil founders, ground reporting, primary documents).

**a6. Define the viewer by situation and psychology, not demographics; check who really watches.** Derral, [[DEVQ 17:33]], [[DEVQ 18:13]] (Practice). Jenny pictures her younger self and two nieces, [[JHJC 26:30]]. Think School: clear to a 12-year-old, useful to business graduates, [[TS1M 3:41]].

**a7. Decide whether you are a view maximiser.** Paddy, [[PGJC 18:58]], [[PGJC 19:38]] (Practice): yes if income is ads and sponsors; target narrowly if you sell a niche product; very broad viral videos can convert worse for sponsors (agency data he cites). *NukeIt:* maximise views inside the core.

**a8. YouTube (2026): the system is per video and per viewer, so trying something different does not get the channel "categorised".** Todd, [[YT26 15:40]], [[YT26 25:10]] (Official). Separate channels only when audiences have totally different interests, [[YTSQ 3:23]]. *NukeIt:* no separate channels for business vs current affairs.

### b. Ideation and topic selection
**Bottom line:** the idea sets the ceiling; build ideas from proof (outliers), your own hits, and formats that worked in English and Hindi but not yet in Tamil.

**b1. The idea sets the ceiling.** Paddy, [[PGOR 10:08]], [[PG25 7:25]], [[PG25 8:05]] (Data, his cases): an astrophotography channel at 2-3K views reached 1M+ by moving from about 5% to about 30% of its time on idea, title and thumbnail, with no production change; "I built a wildlife pond" did 25-30M vs about 10K for a pond how-to. Chucky: packaging cannot rescue a weak idea, [[CHT 18:52]].

**b2. Find ideas through outliers (3x+ the channel's own average, small channels, last year, your niche and adjacent ones).** Paddy, [[PGOR 16:11]], [[PGOR 42:33]]; Aprilynne, [[AAI 4:01]], [[AAI 6:01]] (filters: 3x multiplier, 100K+ views, channels under 500K subs; sponsored by the tool); Chucky: break outliers down to first principles and watch the content, [[CHT 42:21]]; big creators' views are inflated by familiarity, [[AAI 2:41]] (Practice). *NukeIt:* weekly outlier sweep of Tamil, Hindi and English business, finance, cricket-business and current-affairs channels.

**b3. Three sources: internal (repeat your hits), external (others' outliers), innovation (about 20%).** Paddy, [[PGOR 42:33]] (Practice). *NukeIt:* "IPL as a business" → "the ₹X crore business of …"; "one family controls Pepsi/KFC" → "hidden owners of brands you use daily"; "who runs India" → "who really runs [Tamil Nadu / cricket / cinema]".

**b4. Be a magician: a trick the audience hasn't seen is new to them.** [[PG25 8:47]], [[PG25 15:31]], [[PG25 16:53]] (Practice): a "5-minute vs 50-minute haircut" format moved to Milky Way photography; "$1 vs $10 vs $100" works in any niche. *NukeIt:* the richest vein is English and Hindi business-explainer outliers re-angled with Tamil stakes and examples (re-angle, don't translate).

**b5. Build from parts that already work: topic + format + angle, or a "Frankenstein" of proven title, thumbnail and concept.** Paddy, [[PGOR 51:19]] (Noah Kagan's series combined three hits' parts); Aprilynne, [[AAI 0:40]], [[AAI 13:31]] (angles: superlatives, stakes, time, comprehensive, comparison, transformation); Paddy's frameworks: superlatives, versus, three-step, exclusive access, [[PG25 27:37]]; the "every" format and the "entire playbook" promise, [[PG27 44:32]], [[PG27 46:34]] (Practice). *NukeIt:* "Every IPL team's business model ranked", "₹100 vs ₹10,000 vs ₹10 lakh bat: who profits".

**b6. Funnel: about 100 ideas → 10 one-pagers → 1; "can we title and thumbnail it?" alone kills about two-thirds.** Paddy, [[PGOR 55:21]], [[PGOR 56:43]], [[PGJC 1:00:10]] (Practice: 200-500 ideas per client a month from four or five people; criteria = CCN fit, feasibility, view target, packageability, creator excitement; one-pager = rough thumbnail, title, log line, why it works; team vote; if 30 of 100 survive, criteria are too soft). Jenny: 1,000-idea bank, about one in 50 approved, [[JHJC 12:54]], [[JHCI 36:55]]; Samir: 10 ideas a day, [[CSOR 24:21]]; 100 titles and log lines before launch, [[CS13 8:06]].

**b7. Glance test: one sentence, understood in a second.** Paddy, [[PGOR 35:07]], [[PGJC 27:04]] (Practice).

**b8. For business and current affairs, read the news like a newsroom, then filter for a concept worth teaching.** Think School, [[TSK 14:22]], [[TSMU 15:43]] (Practice: about 30 newspapers; keep only topics with a real business concept; frame as economic impact; storify); mix on-time and timeless, [[TS1M 15:50]]. Todd: early in a trend demand is high and supply low, [[YT25 14:30]]; Rene: old videos resurface when news, search or another creator triggers them, [[RNAB 6:08]] (Official). *NukeIt:* when news hits a topic you covered, re-promote the old video.

**b9. Test ideas cheaply first.** [[CS13 20:58]], [[CS13 22:18]] (a Squid Game Short proved the topic for a long video); Derral, [[DE26 34:33]]; pitch aloud and note the questions people ask, [[CSOR 58:08]] (Practice).

**b10. When something hits, keep digging before others do; then make the format a show.** Paddy, [[PG27 26:24]], [[PG27 27:44]], [[PG25 36:22]] (Practice: an atheist-visits-church video remade across religions for six months; channel about 5K → 175K); think less literally about what the format is, [[PG27 35:09]]. Derral: what you do after a hit decides success, [[DEVQ 26:19]]. *NukeIt:* three proven formats not yet milked.

### c. Packaging: titles, thumbnails, CTR, Test & Compare
**Bottom line:** packaging decided before the script; at least 10 titles and 3 genuinely different thumbnails; tested with Test & Compare, which picks winners by watch time.

**c1. Long-form is click-then-watch.** [[PG25 6:45]], [[PG25 12:09]]; Samir, [[CSOR 1:21]]; MrBeast handbook (CTR, AVD, AVP; titles and thumbnails set expectations the video must meet). Paddy puts the click at about half the game, [[PGOR 2:42]] (Practice).

**c2. Package before you script or shoot.** Paddy: title first, then a thumbnail brief (five images to capture) before the shoot, [[PGOR 1:14:14]]; Ed won't proceed without the package, [[FBJC 5:25]]; Johnny decides the click reason early and tries 2-3 packagings while choosing the story, [[JHP 10:19]], [[JHP 10:59]]; MrBeast handbook: no production until creative and thumbnail sketch exist (Practice).

**c3. Minimum 10 titles and 3 really different thumbnails.** Paddy, [[PGOR 1:20:20]] (once a contract clause); 30 titles, most bad, [[PG25 1:12:58]]; Johnny 7+ titles, [[JHP 47:43]]; Samir about 12 package variants, [[CSOR 15:35]]; MrBeast team sketches about 50 concepts, shoots 3, [[CHT 20:17]] (Practice).

**c4. Test & Compare on every upload; it optimises watch time, not CTR.** Help (Official): up to 3 titles, thumbnails or both; winner = highest watch-time share; a few days to two weeks; outcomes Winner / Performed same / Inconclusive; different variants finish faster; changing mid-test stops it; Help suggests testing older videos first. Todd: clicks alone reward bait viewers abandon, [[CHT 26:28]]; Rene: start at publish, test big differences first, [[RNAB 2:46]], [[RNAB 3:27]] (Official). Paddy: write expected performance first, don't flip-flop, [[PGOR 1:22:20]]. Small-channel caveat: small data sets, but build the habit, [[MOY 23:01]]; small differences teach little, [[MOY 17:36]].

**c5. Title and thumbnail complement, not repeat; together they open a curiosity gap.** Samir, [[CSOR 1:21]], [[CSOR 8:10]]; Chucky's "complementary packaging", [[CHT 36:45]]; title states, thumbnail intrigues, [[PGBL 9:31]] (Practice).

**c6. Design for a glance: 1-3 elements, readable at feed size and on TV.** Paddy's glance test, [[PGJC 27:04]]; Chucky checks at feed size, [[CHT 11:14]], visual clarity helps nearly everyone, [[CHD 28:19]]; Aprilynne's 50% test (TV crops the bottom), [[AATH 1:21]] (Practice).

**c7. Asian-language audiences often click text-heavier thumbnails.** Paddy, [[PGJC 29:47]] (Practice, observed in Singapore, Malaysia and other non-Western Asian markets). *NukeIt:* test text-heavy vs light, and Tamil-script vs English words, in Test & Compare.

**c8. Titles: fewest words that intrigue, universal words, broader frame.** Paddy: under about 60 characters (was 50; TV shows more), no jargon like EBITDA, contradiction beats keywords, [[PGOR 1:28:24]]; search is about 5-10% of views for most channels, [[PGOR 1:34:28]]. Jake Thomas (Data, mostly big channels): zooming out won about +26% CTR, [[JT 3:27]], but not so far it is "for nobody", [[JT 4:49]]; dramatic "car crash" framing won about +24-36%, [[JT 0:00]]. Broad descriptor beats insider name ("NFL player", "Mozart of Gen Z"), [[PG25 1:10:17]]; write the most boring version to avoid it, [[PG25 26:17]]. *NukeIt:* "India's richest family" over a surname; "₹50,000 crore" over "BCCI revenue model".

**c9. Exaggerate to the limit of what the video delivers, then deliver.** [[PG25 25:37]] (citing MrBeast); MrBeast handbook ("I Survived" beats "I Spent"); Ed: the intro must "undo the clickbait", [[FBJC 7:27]]; Johnny: disconnected packaging betrays, [[JHP 50:31]]; Paddy 2026: no more getting away with great packaging and no substance, [[PG27 24:24]]. *NukeIt:* every thumbnail number appears, sourced, in the video.

**c10. Re-package old videos; no algorithmic boost from changing, only a different audience reaction.** Todd, [[CHT 32:35]], [[CHT 29:13]] (Official: winners can differ between first-hour subscribers and day-30 strangers). Paddy: one swap took a video from about 1,000 to 40,000 views a day, [[PGOR 1:05:29]]; one change can lift a catalogue, [[CS13 38:36]].

**c11. Shorts packaging is the first frame.** Shorts views come almost entirely from the feed; custom thumbnails matter little, [[YTSA 4:08]], [[JHCI 40:24]].

### d. First 30-60 seconds and retention
**Bottom line:** confirm the click within about 10 s with the thumbnail's image or number, open the next question by 30 s, always keep a question open, pay off by the end.

**d1. The first minute matters most.** MrBeast handbook (losing 21M of 60M clickers in minute one was "good"). Help: the intro metric is the share still watching at 30 s; high = opening matched the package (Official).

**d2. Deliver the promise inside about 10 s; intro under about 45 s; only necessary context, drip the rest.** Paddy, [[PGOR 1:45:20]], [[PGOR 1:49:23]] (Practice: ghost-wrote about 10,000 intros; 60-70% gone in 10 s when the promise is missing; the best intro doesn't feel like one); drip-feeding context, [[PGRT 1:20]]. Chucky: expectations set inside 30 s, [[CHT 12:42]]; promise in minute two = drift, [[CHD 6:01]]. Example: 51-minute video, 16-second intro, [[PG27 51:57]].

**d3. 30-second template: confirm the click by 7 s, make it personal for about 20 s, open a new loop by 30 s; re-earn attention every 10-20 s.** Samir, [[CSOR 21:41]], [[CSOR 23:01]]; same in [[PG25 1:21:09]] (Practice).

**d4. Autoplay makes the first 5-6 silent seconds part of the packaging.** Chucky, [[CHT 13:22]], [[CHD 2:40]]. *NukeIt:* open on the thumbnail's visual, readable without sound.

**d5. A story is a chain of questions and answers; no open question = broken story.** Samir, [[CSOR 55:26]], [[CSOR 59:29]]; but/therefore, not "and then": Rene, [[RKM 24:13]]; Jenny, [[JHJC 23:07]]; Kallaway rule 8. *NukeIt (Tanglish):* "Aana…", "Adhanaala…", never "apparam…".

**d6. Stakes: make them care.** Paddy, [[PGOR 1:59:29]] (a dry investing point framed as a $3M+ retirement gap); Ed, [[FB6 8:44]]. *NukeIt:* convert each business fact into a rupee stake for the viewer.

**d7. Clickable topic as the door, then "fold in the vegetables"; reinforce the promise in the first minute and pay it off by the end.** Johnny, [[JHP 12:19]], [[JHP 12:59]]; Ed: give what they want, then what they need, [[FBJC 8:47]]; Think School: "masala" packaging, real concept inside, [[TSK 15:03]].

**d8. Re-engage mid-video; don't hide the value late.** MrBeast handbook: hype to execution in minutes 1-3, re-engagement near minute 3, minutes 3-6 fast and simple, abrupt ending once paid off. Viewers drift to the sidebar at 2-3 min when pace dips, [[CHT 18:12]]. Derral: value often sits around minute eight where nobody arrives, [[DEVQ 20:56]]; cut deviations from the promise, [[DEVQ 22:17]].

**d9. Endings: plan first, avoid conclusion language, loop to the opening, cut 2 minutes in edit.** Paddy, [[PGOR 1:43:18]]; Ed, [[FBJC 31:52]], [[FBJC 32:32]], [[FBJC 31:11]] (Practice).

**d10. Write concretely: who did what to whom; give abstract actors a face; one picture per mechanism.** Johnny, [[JHP 22:29]]; Think School's named characters ("Ravi of Tirupur Textiles"), [[TSMU 17:04]], [[TSK 15:03]]; Ed's metaphors, [[FBJC 17:37]]; Kallaway; *Made to Stick* (Concrete).

**d11. Length follows the story; the market moves longer on TV.** Paddy: average length up 51% since 2020 (100B views of data); prefers a great 24-min over a great 12-min, [[PG27 2:43]], [[PG27 8:48]]; AVD across his clients up 77% (4:35 → 8:00) 2021-25, [[PG27 12:50]] (Data, his clients). Todd: YouTube follows demand; decision fatigue grows both long TV sessions and Shorts, [[YT26 16:21]], [[YT26 17:43]] (Official). Colin and Samir: 20+ min ideal for them, [[CS13 32:30]]. Kallaway: length is not the lever. *NukeIt:* check TV share; test 15-20 min "complete story" episodes where the story is bigger.

**d12. Read retention against yourself.** Help: typical retention = your last 10 similar-length videos; move top moments earlier (Official). Paddy: curves worsen as reach broadens, drop points stay, [[PGOR 1:41:57]].

### e. Production quality and visuals
**Bottom line:** watchable, then idea and packaging, then polish; for explainers clarity is the production value.

**e1. The pendulum.** Paddy, [[PGOR 2:10:56]]. MrBeast handbook: best YouTube videos, not best-produced. Think School passed 700K subs on a OnePlus phone, white wall and a ₹1,500 mic, [[TS1M 17:17]] (Data). Ship at 80-85%: [[CS13 33:11]], [[FB6 2:40]].

**e2. Two-column script (narration left, visuals right, row every sentence or two), assets flagged in colour; a "shame draft" before editing; per-video art direction.** Johnny, [[JHP 17:04]], [[JHP 19:48]], [[JHP 29:14]], [[JHP 41:29]] (Practice). *NukeIt:* the key SOP for a strategist who scripts but doesn't edit.

**e3. Turn actors into icons on maps and "load them with motives".** Johnny, [[JHP 25:10]]. *NukeIt:* families, companies, BCCI, the state as icons; money flows as arrows.

**e4. Fact-check every assertion; publish sources; correct publicly.** Johnny, [[JHP 30:36]]; Think School's expert + amateur review, pulled and reposted a video once, [[TSK 16:31]], [[TSK 29:24]].

**e5. Confusion is the fastest way to lose viewers; sound is under-used.** Chucky, [[CHD 26:57]]; Beluga's 11 sound changes in 10 s, [[PGBL 6:09]].

**e6. TV-era videos can breathe after a tight open.** Red Bull's 31-min low-edit, unnarrated Everest video, 30M+ views, [[PG27 4:44]]; film-poster thumbnails signal "watch on TV", [[PG27 9:28]].

**e7. AI for research, ideation, thumbnail concepts, motion graphics and B-roll; humans on the script; no mass "slop".** Paddy, [[PGOR 2:18:20]], [[PG27 54:42]]; Chucky, [[CHT 34:40]]; Rene, [[RNAB 20:21]]; Derral cites YouTube's Jan 2026 CEO letter on slop; keep project files as originality proof, [[DE26 59:07]].

**e8. Learn craft by copying technique, not content.** [[JHL 11:34]]; Think School's editor notebooks on Johnny Harris effects, [[TSK 18:33]].

### f. Upload cadence and consistency vs quality
**Bottom line:** 15 long-form videos is too few; move to a sustainable weekly long-form rhythm with quality gates for the next 30-50.

**f1. Reps: 30-50 videos at 1-2 a week before heavy strategy.** Paddy, [[PGJC 41:16]] (consistency doesn't matter algorithmically, matters for learning); creators underestimate the volume needed (MKBHD about 1,800 videos), [[MOY 23:42]]; about 100 videos to find a style, [[CS13 29:02]]; MrBeast needed about 100 videos for 1,000 subs, [[CHD 41:12]].

**f2. No posting-volume unlock; fewer, better beats more, worse.** Sherman, [[YTSA 5:31]] (Official); nothing should stop you posting, [[MOY 23:01]].

**f3. Consistency is a feeling, not a topic.** Rene, [[RKM 17:31]]; Help: regular publishing, consistent topic/format, series grow regular viewers (Official).

**f4. Test cadence with average views per viewer (1 vs 2 a week).** Rene, [[RNAB 15:37]] (Official).

**f5. Sustainable for 52 weeks; constraints help.** [[PG25 1:32:43]]; Johnny cut 48 → 30 a year but kept hard deadlines, [[JHP 4:51]], [[JHP 5:32]]; Ganesh: 16-hour days, nobody should; 5-6 days a video is normal, [[TSMU 21:11]]; Ed time-boxes, [[FB6 0:40]]; MrBeast handbook: work on several videos daily.

### g. Shorts strategy
**Bottom line:** Shorts don't hurt long-form, but they rarely convert unless engineered; use them for reach, idea testing and trailers with the related-video link; judge them separately; compare with engaged views.

**g1. Shorts and long-form audiences are often different people.** Pierce (2022): histories separated; Shorts discovery not used for long-form recs outside the feed; work under way, [[YTSQ 2:01]], [[YTSQ 2:42]] (Official, dated). Jenny: about 10M Shorts vs about 50K long-form, [[JHJC 35:19]], [[JHJC 34:38]]. Rene: some viewers only see you in Shorts, [[RKM 2:03]], [[RNAB 16:58]].

**g2. No punishment; channels doing both grew faster.** [[YTSQ 0:00]] (Official, 2022 analysis); no cannibalisation, [[YTSA 7:37]]; Paddy (2021), [[PGSH 2:42]]; Derral (Sep 2026) now bullish, says the split is fixed, [[DE26 27:02]], [[DE26 45:26]].

**g3. Engineer conversion: give a reason, use the related-video link, point at it.** Rene, [[RNAB 17:39]], [[RKM 6:44]], [[RKM 29:37]] (Official). *NukeIt:* topic Shorts end on a question only the long video answers, link set.

**g4. Judge Shorts by the audience they bring.** Samir's 44M-view "empty views", [[CSOR 1:09:38]]; Paddy's "fairy dust", only Shorts that fit the long-form value proposition, [[PGSH 0:40]], [[PGSH 4:02]] (2021); Tanmay: 10M Shorts views ≈ ₹2,000 in India, [[VMT 32:01]]; Derral: one long video out-earned 20 Shorts, [[DE26 34:33]].

**g5. Test bench and same-topic support.** [[CS13 22:18]], [[CS13 29:43]] (2-3 same-topic Shorts per long video; their channel only); [[DE26 34:33]]; more shots on goal, [[VMT 22:28]], [[VMT 25:51]].

**g6. Craft: the hook is the idea; first frame works without sound; one idea; a mechanism to the end; trim the tail.** Jenny, [[JHCI 0:41]], [[JHCI 1:22]], [[JHJC 2:02]], [[JHJC 2:42]], [[JHJC 4:02]] (5th-grade words, define "profit"), [[JHCI 4:45]], [[JHJC 16:18]], [[JHJC 16:58]], [[JHJC 7:24]] (one trim: 83% → 88% retention), [[JHTED 0:04]] (question, progression, conflict, tension, fast payoff). Sherman: purpose-made beats cut-downs, [[JHCI 32:08]].

**g7. Length: what the story needs.** Sherman, [[YTSA 2:45]], [[JHCI 13:09]] (Official). Shorts up to 3 min since 15 Oct 2024 (press coverage of YouTube's announcement; Rene confirms 3 min, [[RKM 3:23]]); Jenny's 34 s is her own channel's optimum, [[JHJC 18:22]]. Rene 2026: Shorts weigh watch time less, likes more; recency weighs more, [[RNAB 27:06]], [[RNAB 27:48]].

**g8. Diagnose weak Shorts with viewed vs swiped away; compare eras with engaged views.** [[JHCI 20:12]], [[YTSA 2:04]] (Official: most flops lost people at the hook). Since 31 Mar 2025 a view counts every start or replay; the old metric is "Engaged views"; use it to compare (Help 10059070). *NukeIt:* the 60K historic median was counted the old way.

**g9. Don't delete and repost; hashtags and time of day aren't levers; keep Shorts on the main channel unless audiences differ totally.** [[YTSA 6:56]], [[YTSA 4:48]], [[RNAB 25:44]], [[JHCI 15:57]].

### h. Analytics
**Bottom line:** views and the retention curve, ranked against your last 10 and a written prediction; CTR is a day-one packaging alarm, not a grade.

**h1. No single metric; views and retention curves summarise best.** Paddy, [[PGOR 1:40:36]] (biggest channels often have the lowest CTRs). Todd: CTR only shows packaging and idea appeal; aggregates fall as reach broadens, [[YT26 10:53]]; not comparable across channels, [[YT25 6:57]]. Rene: 3% of a million beats 10% of a thousand, [[RNAB 10:53]]. Derral celebrated a 2.7% CTR on mass reach, [[DE26 38:37]].

**h2. Rank against your last 10 and your prediction.** MrBeast handbook "1 out of 10" (first hours vs previous nine). Help: typical-retention band. Paddy predicts first hour, day and week; a "2 out of 10" on an expected winner means change the thumbnail, [[PGOR 1:22:20]]; score out of 10 before experiments, [[PG25 44:30]].

**h3. When to judge: packaging alarm day 1, packaging verdict days 7-14, idea verdict after a month.** First-hour CTR predicts on established channels, [[PGJC 54:43]] (2024). Todd: many videos get most views a month+ later; learning is separate for subscribers and strangers, [[YT26 6:46]], [[YT26 4:43]] (Official). Aprilynne's pick up days 8-10, [[AAT 6:16]]; Test & Compare up to 2 weeks (Help). Rene: YouTube never gives up on a video, [[RNAB 6:08]].

**h4. Subscriptions feed = clean content test; subscribers click under about 10% of uploads.** Todd, [[YT26 36:03]], [[YT25 16:32]], [[YT26 37:24]] (Official).

**h5. New, casual and regular viewers (replaced "returning").** Help: casual = at least monthly for 1-5 of the past 12 months; regular = 6+ months; new = first time or none in a year. New viewers grow with broader topics, packaging, collabs, trends; regulars with consistent topic/format, series, community, regular publishing (Official). Derral: find what new viewers have in common; mix discovery and core videos, [[DE26 2:54:27]]. Samir's trio: CTR, AVD, returning viewers, [[CSOR 1:06:14]].

**h6. Diagnose breakouts by country, age, device (TV), new vs returning, traffic source, trend.** [[PGJC 51:22]]; Audience tab for what else viewers watch, [[CHT 44:27]].

**h7. Rules of thumb (not YouTube data): launch CTR 5-10%, about 70% still watching at 30 s, AVD over 50% on 12-min videos.** Samir, [[CSOR 1:02:52]], [[CSOR 1:05:33]]; low 30-s retention = opening didn't match the package. Colin and Samir's own target: 90%+ at 30 s, [[CS13 39:17]]. Use your own baselines first.

**h8. Satisfaction is the north star.** Todd, [[YT26 10:12]], [[YT26 11:34]], [[YT25 5:36]]; Rene, [[RNAB 8:09]] (Official: surveys, long-term value). Paddy, [[PG27 21:00]], [[PG27 24:24]].

**h9. Read comments to learn; don't steer by a loud few.** Ed, [[FB6 10:04]]; fan idea requests rarely get made, [[PG25 48:33]]; Chucky reads almost all, [[CHD 25:36]]; Rene (2026): comment counts don't affect recommendations, [[RNAB 10:13]].

### i. Team building and delegation
**Bottom line:** the strategist keeps idea selection, the package, the story and script, and final sign-off; delegate in this order: thumbnail designer → researcher-fact-checker → second editor/motion designer → Shorts pod → producer.

**i1. The creator keeps the taste decisions.** Johnny keeps selection, writing and direction and accepts being the bottleneck after delegating too much drained the work, [[JHP 46:17]], [[JHP 47:00]]; Derral: editor edits, thumbnail person designs, creator picks, shoots, approves, [[DEVQ 1:00:50]]; Tanmay: one in-house owner of intent and judgment, [[VMT 42:52]]; MrBeast edits in his head before approving, [[DEVQ 28:59]].

**i2. Hire people who built distribution themselves, not traditional marketers or TV people.** [[PGOR 2:08:55]]; [[VMT 42:52]]; [[JHP 36:43]].

**i3. Hire order (synthesis):**

| Order | Role | Why (source) | Brief they work from |
|---|---|---|---|
| 1 | Thumbnail designer (freelance first) | Packaging ≈ half the game; 3 thumbnails minimum, [[PGOR 2:42]], [[PGOR 1:20:20]]; Derral's design-trained son is his packaging edge, [[DE26 1:28:27]] | One-page package brief: title options, 3 concepts, 5 images to capture |
| 2 | Researcher + fact-checker | Johnny's researcher spends 3-4 weeks and returns a 60-80 page digest, [[JHP 1:22]]; Think School's reading team and expert check, [[TSK 14:22]], [[TSK 16:31]] | Reporting brief: questions to answer; return sourced info doc + claim-by-claim check |
| 3 | Second editor / motion designer | Weekly cadence needs two edits in flight; Tanmay (as the captions read) runs two editors plus a producer per show, [[VMT 44:13]] | Two-column script with asset flags, [[JHP 17:04]] |
| 4 | Shorts pod (editor who thinks like a strategist) | Jenny's editor also filters ideas, [[JHJC 15:36]]; pods in silos, no context switching, [[VMT 44:53]] | Shorts brief: hook, first frame, linked long video |
| 5 | Producer / channel manager | Uploads, Test & Compare, analytics log, sponsor deck, [[CSOR 1:19:05]] | Weekly scorecard |

**i4. Ideation as a team sport with a council.** Paddy's team: one sheet, one-pagers, vote on the idea you'd stake your career on, [[PGOR 56:01]], [[PGOR 1:00:05]]; ask even a new editor, [[PGJC 1:00:10]]; a peer council, [[PGJC 24:23]]; blunt "boring or not" pass with the editor, [[CSOR 1:32:00]]; peer groups sharing data, [[DEVQ 39:48]], [[RKM 34:19]].

**i5. Write the process down when you delegate.** Ganesh couldn't describe Think School's process until hiring; now five steps (trending topic, concept worth addressing, storify, expert review, amateur review), [[TSMU 17:45]], [[TSK 14:22]]; Johnny's pipeline: pitch, greenlight, reporting brief, research doc, 3-4 day writing sprint, visuals and fact-check, shame draft, rough cut, fine cut, locks, [[JHP 0:41]], [[JHP 2:05]], [[JHP 29:14]].

**i6. MrBeast handbook rules worth copying at small scale.** Name and secure each video's "critical components" first (for NukeIt: the core document, dataset or interview); video everything; written ≠ communicated until confirmed; consult experts before starting; work on several videos daily; only A-players.

**i7. Improve one variable per video and log it.** [[CHT 45:08]], [[RKM 22:53]].

### j. Collaborations, community, series and multi-language
**j1. Collabs add distribution and don't hurt other videos.** Rene (Official): Collabs puts the video in each collaborator's subs feed and opens their audiences to recommendations; YouTube's study: first-week views about +25% (similar-size partner) to +30% (30x bigger partner) vs own non-collab videos; collab around events and news; up to 10 collaborators since Jul 2026 (5 in Apr 2026), [[YTCO 0:00]], [[YTCO 0:41]], [[YTCO 1:21]], [[YTCO 2:02]], [[YTCO 2:43]], [[RNAB 14:57]]. *NukeIt:* Tamil finance, tech, cricket and cinema-trade creators on news moments (IPL auction, Budget, big IPOs).

**j2. Formats become shows; shows win on TV.** Paddy: ideas → repeatable format → show; "Top Gear, not Breaking Bad"; let it grow gradually, [[PG27 33:49]], [[PG27 41:11]]. Todd: series work on TV because of decision fatigue, [[YT26 17:43]]. Rene: "Shows for TV" plays series in order, [[RKM 4:03]]; a no-brainer next video, [[RKM 22:12]]. Each episode needs a recap open and a standalone thumbnail, [[PGRT 5:22]], [[PGRT 6:03]]. *NukeIt:* three named franchises with a title card, thumbnail grammar and a playlist each.

**j3. Community.** Help: posts, replies, premieres, consistent branding (Official); subscriber-started threads, [[RKM 16:50]]; design something specific to comment on, [[MOY 25:43]]. *NukeIt:* one debatable question per video; polls pick the next episode.

**j4. Multi-language: Tamil auto-dubs go only into English today; depth beats breadth.** Help (Official): Tamil → English only, no expressive speech; auto-dubs can't be edited but can be reviewed before publishing; set the original language correctly. Auto-dub lead (Feb 2026): dubs keep about 75% of the original's AVD; channel AVD may dip, so judge total watch time per audio track; viewers who know the original language get the original, [[YTAD 3:21]], [[YTAD 4:01]], [[YTAD 5:21]], [[YTAD 2:00]]. Todd: dub about 80% of what your audience currently watches, in a few languages; upload translated titles and descriptions, [[YT25 11:45]], [[YT25 11:05]]. Rene: dub top videos by watch time; separate channel only if culturally different; a later dub is treated as a new video for that language, [[RKM 12:08]], [[RNAB 21:41]], [[RNAB 22:21]]. YouTube blog: 25%+ of watch time from non-primary languages for creators with audio tracks. Paddy: same video with dubbing can get 4x views, [[PG27 25:44]]. Counterpoint: chasing max reach can strip niche taste, [[MOY 18:17]]. *NukeIt:* (1) English auto-dub with review on top videos; (2) test a Hindi track on the top 5 by watch time; (3) judge per-track total watch time after 60 days; (4) separate Hindi/English channel only if stories need rewriting (Think School built a separate Hindi channel, [[TS1M 12:14]]).

### k. Monetisation (as it affects growth)
**k1. Ads plus sponsors first; everything is downstream of views.** Paddy, [[PGOR 2:26:26]] (95% of creators: ads + sponsors, then digital, then physical products). Derral keeps ads about a quarter of income, [[DE26 55:42]].

**k2. Indian numbers (anecdotal, 2023).** Tanmay: long-form RPM about ₹50-150 per 1,000 monetised views; up to about ₹1 lakh per million views at the high end; finance integrations ₹15-20 lakh at about 1M views; Shorts ad revenue near zero, [[VMT 32:01]], [[VMT 32:42]], [[VMT 34:03]], [[VMT 35:26]]. Think School: one-minute integrations; brands spending ₹30-40 lakh reported about ₹1.1-1.2 crore return (his claim), [[TSK 30:47]], [[TSMU 5:23]]; 60-70% of audience 25+ lifts sponsor rates, [[TSMU 11:31]].

**k3. Systemise sponsorship.** Samir: a simple deck (who, the show, audience with proof, menu, flat prices), long-term packages, ask what success means; don't promise link conversions, [[CSOR 1:19:05]].

**k4. Education products: trust pushes acquisition cost toward zero.** Ganesh: videos built trust for the course; a one-second course reminder on every video was free advertising for 1.5 years, [[TSMU 3:22]], [[TSMU 5:23]]; free things spread, sell the curriculum to the small subset, [[CSOR 1:44:12]]. *NukeIt:* a Tamil business and money-literacy course or memberships later, once the weekly engine runs.

---

## 3. Where the experts disagree

| Topic | Side A | Side B | Reading for NukeIt |
|---|---|---|---|
| Do Shorts grow long-form? | YouTube: channels with Shorts grew faster, no cannibalisation [[YTSQ 0:00]], [[YTSA 7:37]]; Derral bullish [[DE26 27:02]]; same-topic Shorts helped Colin and Samir [[CS13 29:43]]; Tanmay: start with Shorts [[VMT 22:28]] | Jenny 10M vs 50K [[JHJC 35:19]]; "empty views" [[CSOR 1:09:38]]; "fairy dust" [[PGSH 0:40]]; YouTube (2022) kept histories separate [[YTSQ 2:42]] | Correlation isn't conversion: run Shorts as a separate funnel with the related link and measure long-form views from Shorts |
| Video length | Longer wins on TV: [[PG27 8:48]], [[CS13 32:30]] | YouTube follows demand, both grow [[YT26 16:21]]; Kallaway: length isn't the lever; Beluga's short videos, long sessions [[PGBL 4:44]] | Check TV share; length follows story |
| One topic vs freedom | Variety fails, one value proposition: Gielen [[MGVC 2:45]], Derral [[DEVQ 30:19]] | Per-video, per-viewer system; bad or off-topic videos don't hurt, they find audience slowly [[YT26 15:40]], [[RNAB 28:28]] | Clear value proposition; experiment 1 in 5 without fear |
| Judging in the first hours | MrBeast "1 out of 10" from first hours; Gielen 2017: 48-h subscriber share predicted lifetime views [[MGVC 0:00]] | Todd 2026: strangers see videos from the start; evergreen gets most views a month later [[YT26 4:03]], [[YT26 6:46]] | Early rank = packaging alarm only |
| CTR | Lifetime CTR misleads, first-hour CTR predicts [[PGOR 1:40:36]], [[PGJC 54:43]]; CTR targets [[CS13 37:53]] | CTR not comparable even across your own videos with different reach [[YT25 6:57]] | Compare CTR only at similar impression levels, day one, vs your baseline |
| Thumbnail swaps | Keep 3-4 ready, swap about every 30 min early [[DE26 48:52]] | Don't flip-flop, use the native test [[PGOR 1:22:20]]; no boost from swapping [[CHT 32:35]] | Use Test & Compare; manual swap only for clear failure |
| Effort on packaging | 10-20% of production hours [[PGOR 1:06:09]] / 30% of idea work [[PG25 8:05]] | 75-80% of effort [[CSOR 2:43]] | Both: far more than most creators spend |
| Test everything? | Paddy tests everything [[PGOR 1:22:20]] | Skips 20-30% with high conviction [[MOY 19:38]]; homogenising risk [[MOY 18:17]]; "you don't have to" [[CHD 10:04]] | Always test packaging; don't test the video's soul |
| 30-s retention | About 70% is good [[CSOR 1:01:29]] | 90%+ on their channel [[CS13 39:17]] | Use your own typical band |
| Views vs community | Self-described view maximiser [[PGOR 2:26:26]] | Community over views [[FBJC 3:24]]; broad hit imported wrong audience [[FBJC 4:45]]; "is it the right viewership?" [[CSOR 17:37]] | Maximise views inside the core |
| Data vs craft | Paddy's systems; Think School's pipeline | "Spread high-quality curiosity"; data was never the core [[JHP 1:21:54]]; "no strategy" early [[TSK 19:55]] | Data for ideas and packaging; craft for the minutes after the click |
| Comments | Best engagement signal on Shorts [[DE26 28:23]] | Comment counts don't affect recs [[RNAB 10:13]]; likes/comments/shares didn't move views in Jenny's test [[JHCI 25:05]] | Comments for learning and community, not ranking |

---

## 4. Outdated or changing advice

| Old advice | Status Nov 2026 | Source |
|---|---|---|
| Shorts hurt the long-form channel | Retired (Paddy 2021, Derral 2025-26, YouTube) | [[PGSH 2:42]], [[DEVQ 14:51]], [[YTSA 7:37]] |
| Shorts are 60 s max | Up to 3 min since 15 Oct 2024; Sherman's "60 and under" (Aug 2023) outdated | [[YTSA 3:27]], [[RKM 3:23]] |
| Shorts views need minimum watch time | Since 31 Mar 2025 every start/replay counts; old metric = "Engaged views" | Help 10059070 |
| Shorts and long-form histories separate | Said Jul 2022 with work under way; Derral (Sep 2026) says fixed; YouTube 2026 still says conversion needs a reason and link | [[YTSQ 2:42]], [[DE26 45:26]], [[RNAB 17:39]] |
| "Returning viewers" | Replaced by new / casual / regular (2025) | Help 10246996 |
| Manual 48-h thumbnail swap for core vs new viewers | Replaced by Test & Compare (titles + thumbnails, watch time); dynamic per-segment thumbnails in development | [[MOY 16:56]], [[CHD 13:25]] |
| 48-h subscriber share decides a video; metadata/tags drive ranking (2016-17) | Superseded by per-viewer ranking, satisfaction surveys, signal weights that vary by device | [[MGVC 0:00]], [[YT26 12:55]] |
| "Loyalty metrics we don't have yet" (2021) | Now exist (viewer segments) | [[MG21 11:29]] |
| Titles under 50 characters | About 60 (TV shows more) | [[PGOR 1:28:24]] |
| Fast retention editing everywhere | TV era allows slower, longer videos; intros stay tight | [[PG27 4:44]], [[PG27 52:38]] |
| Impressions about 7x views | Derral says changed | [[DE26 37:15]] |
| Collabs: 5 collaborators | 10 since Jul 2026 | [[RNAB 14:57]], [[YTCO 2:43]] |
| Auto-dub in 8 languages | 27 by Feb 2026; Tamil → English only | [[RKM 11:28]], [[YTAD 0:00]], Help 15569972 |
| Think School 2021-23 numbers and "gold rush" forecast | Context only | [[TSK 33:29]] |

---

## 5. Top 25 action rules (ranked by expected impact for NukeIt)

Ranking logic: the biggest multipliers named by the sources (idea, packaging, reps) first; then the first-30-second and diagnosis habits that compound them; then team, Shorts, distribution, money.

1. Greenlight long-form ideas only on proven ceilings (3x outliers in Tamil, Hindi or English business, finance, cricket-business, current affairs) that a casual Tamil viewer would care about. [[PGOR 10:08]], [[PGOR 42:33]], [[AAI 4:01]]
2. Turn the three hits into named franchises ("₹ Crore Business", "Who Really Owns It", "Who Runs…") and remake each at least monthly. [[PGOR 42:33]], [[PG27 26:24]], [[PG27 33:49]], [[DEVQ 26:19]]
3. Package before scripting: 10 titles, 3 truly different thumbnail concepts, a thumbnail brief before production; kill unpackageable ideas. [[PGOR 1:14:14]], [[PGOR 1:20:20]], [[PGOR 56:43]], [[FBJC 5:25]]; MrBeast handbook
4. One long-form video a week for the next 50, at a pace sustainable for 52 weeks. [[PGJC 41:16]], [[PG25 1:32:43]], [[MOY 23:42]]
5. Test & Compare on every upload with big differences; predicted score out of 10 written before release; winner = watch-time share. Help (Test & Compare); [[CHT 26:28]], [[RNAB 3:27]], [[PGOR 1:22:20]], [[PG25 44:30]]
6. Confirm the click within 10 s with the thumbnail's image or number; next question open by 30 s; intro under 45 s. [[PGOR 1:45:20]], [[CSOR 21:41]], [[CHT 12:42]]; Help (intro metric)
7. Import proven English/Hindi explainer formats into Tamil with Tamil stakes. [[PG25 15:31]], [[PG25 16:53]], [[PGOR 51:19]]
8. CCN + 80% rule on every idea; universal words, broad descriptors, no jargon. [[PGJC 14:13]], [[PG25 41:07]], [[PGOR 1:28:24]], [[JT 3:27]], [[PG25 1:10:17]]
9. Script as a chain of open questions with rupee stakes; hook topic as the door, business concept folded in; but/therefore joints. [[CSOR 55:26]], [[PGOR 1:59:29]], [[JHP 12:19]], [[RKM 24:13]]
10. Judge by views and retention curve vs last 10 and your prediction: day 1 packaging alarm, day 7-14 packaging verdict, day 28+ idea verdict; subs feed as clean content test. [[PGOR 1:40:36]], [[YT26 6:46]], [[YT26 36:03]], [[YT26 10:53]]; MrBeast handbook; Help (typical retention)
11. First hire: thumbnail designer; test text-heavy Tamil thumbnails. [[PGOR 2:42]], [[PGJC 29:47]], [[DE26 1:28:27]]
12. Second hire: researcher + fact-checker returning a sourced info doc; strategist keeps story and script. [[JHP 1:22]], [[JHP 30:36]], [[JHP 47:00]], [[TSK 14:22]], [[TSK 16:31]]
13. Two-column script SOP with asset flags plus a shame-draft review. [[JHP 17:04]], [[JHP 19:48]], [[JHP 29:14]]
14. Shorts as test bench and same-topic trailers ending on an open question with the related-video link; measure long-form views from Shorts. [[RNAB 17:39]], [[RKM 6:44]], [[CS13 22:18]], [[CS13 29:43]], [[CSOR 1:09:38]], [[PGSH 4:02]]
15. Fix recent Shorts by diagnosis: engaged views for comparison, viewed-vs-swiped, rebuilt hooks (silent-readable first frame, one idea, mechanism, trimmed tail, topical). Help 10059070; [[JHCI 20:12]], [[JHCI 1:22]], [[JHJC 2:42]], [[JHJC 7:24]], [[JHJC 16:18]], [[RNAB 27:48]]
16. Each month one news-pegged and one timeless idea; re-promote old videos when news hits. [[TS1M 15:50]], [[TSK 14:22]], [[RNAB 6:08]], [[YT25 14:30]]
17. Weekly idea funnel: 10 ideas a day, criteria cut, one-pagers, team vote. [[PGOR 55:21]], [[PGJC 1:00:10]], [[CSOR 24:21]], [[JHJC 12:54]]
18. Test 15-20+ min "complete story" episodes on bigger stories after checking TV share. [[PG27 2:43]], [[PG27 8:48]], [[PG27 46:34]], [[CS13 43:23]], [[YT26 16:21]]
19. Multi-language depth-first: reviewed English auto-dub now; Hindi-track test on top 5 by watch time; judge per-track total watch time at 60 days. Help 15569972; [[YTAD 3:21]], [[YTAD 5:21]], [[YT25 11:45]], [[RKM 12:08]], [[PG27 25:44]]
20. Grow regular viewers: consistent feel, series playlists, no-brainer next video, community posts and polls; check new/casual/regular monthly. Help 13615784; [[RKM 17:31]], [[RKM 22:12]], [[DE26 2:54:27]]
21. Repackage the back catalogue with Test & Compare, best retention first. Help; [[PGOR 1:05:29]], [[CS13 38:36]]
22. Collab with Tamil finance, tech, cricket and cinema-trade creators around news moments. [[YTCO 0:41]], [[YTCO 2:02]]; Help 13615784
23. Accuracy as brand: every claim checked, sources in description, public corrections. [[JHP 30:36]], [[TSK 16:31]], [[TSK 29:24]]
24. Spend on clarity (maps, icons, on-screen numbers, clean audio), not cameras; AI for research, B-roll, thumbnail concepts, never scripts or mass output. [[PGOR 2:10:56]], [[PGOR 2:18:20]], [[JHP 25:10]], [[TS1M 17:17]], [[DE26 59:07]]
25. Monetise in order: ads + sponsor deck with one-minute integrations now; course or memberships later; never plan on Shorts revenue. [[PGOR 2:26:26]], [[CSOR 1:19:05]], [[TSMU 3:22]], [[TSMU 5:23]], [[VMT 32:01]], [[DE26 29:03]]

---

## 6. Source index (YouTube upload dates via yt-dlp)

| Code | Speaker(s) | Title (channel) | Uploaded | URL |
|---|---|---|---|---|
| PG27 | Paddy Galloway; Colin and Samir | The New Rules of YouTube (2027) (Colin and Samir) | 2026-08-19 | https://www.youtube.com/watch?v=WyiGFFTnIS4 |
| PGOR | Paddy Galloway | 2-Hour YouTube Masterclass From The World's Highest-Paid Strategist (Open Residency) | 2026-09-14 | https://www.youtube.com/watch?v=Z2uoA3bhJT0 |
| PG25 | Paddy Galloway; Colin and Samir | The New Rules of YouTube (2025) | 2025-04-09 | https://www.youtube.com/watch?v=L9CO1FcRHCM |
| PGJC | Paddy Galloway | Meet the Man Who Solved YouTube (Jay Clouse) | 2024-08-31 | https://www.youtube.com/watch?v=HEiAiPGatwc |
| PGRT | Paddy Galloway | How Ryan Trahan's $0.01 Series Broke YouTube | 2022-06-30 | https://www.youtube.com/watch?v=EYah62QBLCQ |
| PGBL | Paddy Galloway | How Beluga Gained 4 Million Subscribers in 3 Months | 2021-10-10 | https://www.youtube.com/watch?v=c5-3gotpgz8 |
| PGSH | Paddy Galloway | Should you do YouTube Shorts? (Creator Empires Podcast) | 2021-11-08 | https://www.youtube.com/watch?v=lW8il1ck2yo |
| CS13 | Colin and Samir | 13 Years of YouTube Knowledge in 46 Minutes | 2024-07-30 | https://www.youtube.com/watch?v=7MWNGqmukmE |
| CSOR | Samir | How to Actually Dominate on YouTube in 2026 (Open Residency) | 2026-01-19 | https://www.youtube.com/watch?v=Yl_HLGoWWJE |
| MOY | Colin and Samir with Neal Mohan, Paddy, MKBHD, Jenny Hoyos, Chucky | YouTube just changed: What you need to know (Made on YouTube post-show; Creator Insider) | 2026-09-29 | https://www.youtube.com/watch?v=pbUkedxJPCE |
| YT26 | Todd Beaupré; Rene Ritchie | YouTube Algorithm 2026: What Creators Need to Know (Creator Insider) | 2026-09-01 | https://www.youtube.com/watch?v=rHLjxrbXmmY |
| YT25 | Todd Beaupré; Rene Ritchie | The YouTube Algorithms in 2025 Explained (Creator Insider) | 2025-01-23 | https://www.youtube.com/watch?v=dhYIb72L1hU |
| CHT | Chucky; Todd Beaupré; Rene Ritchie | A deep thumbnail discussion (Creator Insider) | 2024-03-07 | https://www.youtube.com/watch?v=HP-rqigfw2s |
| CHD | Chucky; Todd Beaupré; Rene Ritchie | Chucky on Dynamic Thumbnails, Video A/B and the Algorithm (Creator Insider) | 2026-10-27 | https://www.youtube.com/watch?v=Au_x7IRClH4 |
| RNAB | Rene Ritchie | Inside YouTube's Algorithm, NAB Show 2026 (Office Hours Global) | 2026-04-19 | https://www.youtube.com/watch?v=5hPeXyLVtNk |
| RKM | Rene Ritchie; Katarina Mogus | Stop Blaming the Algorithm | 2025-11-12 | https://www.youtube.com/watch?v=FHBSDRr1XB0 |
| YTCO | Rene Ritchie | Collabs on YouTube (Creator Insider) | 2026-07-29 | https://www.youtube.com/watch?v=DhpJmXEqtSs |
| YTAD | Auto-dub product lead; Rene Ritchie | YouTube Auto Dubbing Explained (Creator Insider) | 2026-02-04 | https://www.youtube.com/watch?v=90HF5s0qlm0 |
| YTSA | Todd Sherman; Rene Ritchie | YouTube Shorts Algorithm Explained (Creator Insider) | 2023-08-23 | https://www.youtube.com/watch?v=n3jsYK_-aRU |
| YTSQ | Pierce (YouTube PM) | Shorts and the Algorithm: Top Questions Answered (Creator Insider) | 2022-07-28 | https://www.youtube.com/watch?v=DY_oxuM8niQ |
| JHCI | Jenny Hoyos; Todd Sherman | A deep conversation about Shorts (Creator Insider) | 2024-12-09 | https://www.youtube.com/watch?v=_tWy-_otnUc |
| JHJC | Jenny Hoyos | Shorts Genius Shares Everything She Knows (Jay Clouse) | 2023-10-09 | https://www.youtube.com/watch?v=As7abwNhG7Y |
| JHTED | Jenny Hoyos | The Secret to Telling a Great Story in Less Than 60 Seconds (TED) | 2025-01-30 | https://www.youtube.com/watch?v=ZmNpeXTj2c4 |
| AAI | Aprilynne Alter | How to find a killer video idea | 2024-07-19 | https://www.youtube.com/watch?v=BSx1r5kj_OE |
| AAT | Aprilynne Alter | Give me 8 minutes, I'll make your titles 81% better | 2025-02-28 | https://www.youtube.com/watch?v=cF0wTWOQE1s |
| AATH | Aprilynne Alter | Give me 9 minutes, I'll make your thumbnails 81% better | 2026-08-27 | https://www.youtube.com/watch?v=KE4zqD0ONDI |
| FB6 | Ed Lawrence | 6 Years Of YouTube Knowledge In 11 Minutes (Film Booth) | 2024-04-17 | https://www.youtube.com/watch?v=YcDfY3R3RS0 |
| FBW | Ed Lawrence | This Wrecks 90% Of YouTube Videos (Film Booth) | 2021-07-22 | https://www.youtube.com/watch?v=RJmb-nI5Zf4 |
| FBJC | Ed Lawrence | Meet the Man Changing YouTube Education (Jay Clouse) | 2023-07-03 | https://www.youtube.com/watch?v=MRz5QwkAJqw |
| JT | Jake Thomas | I A/B Tested 103 YouTube Titles | 2025-12-30 | https://www.youtube.com/watch?v=ugU_Ui7QcPc |
| DE26 | Derral Eves | YouTube Has Changed… Let's Talk (live) | 2026-09-09 | https://www.youtube.com/watch?v=FyeJhTCSxM8 |
| DEVQ | Derral Eves | The YouTube Formula (vidIQ Podcasts) | 2025-09-01 | https://www.youtube.com/watch?v=2wWpJEvFcbM |
| JHP | Johnny Harris; David Perell | Johnny Harris Reveals How He Writes YouTube Videos | 2025-03-12 | https://www.youtube.com/watch?v=zq4b96m1AvM |
| JHL | Johnny Harris | How to Force Yourself to Learn Stuff | 2019-05-17 | https://www.youtube.com/watch?v=OwqVtZn5df8 |
| TS1M | Ganesh Prasad | Think School's YouTube Strategy to go from 0 to 1 Million | 2022-03-01 | https://www.youtube.com/watch?v=3rHfD9IB-24 |
| TSK | Ganesh Prasad | The Story of Think School (Konversations by InsideIIM) | 2023-06-22 | https://www.youtube.com/watch?v=qfDrrTi2uh0 |
| TSMU | Ganesh Prasad | How To Grow Your Business Like Think School (Masters' Union) | 2023-08-21 | https://www.youtube.com/watch?v=pZS16wCPma8 |
| VMT | Tanmay Bhat; Varun Mayya | Tanmay Reveals 0 to 1 Million Content Creator Path | 2023-12-17 | https://www.youtube.com/watch?v=75tkthAzZog |
| MGVC | Matt Gielen (Little Monster) | The Secret To Getting More People To Watch Your Videos (VidCon) | 2017-12-31 | https://www.youtube.com/watch?v=oj8JBt93ZlU |
| MG21 | Matt Gielen (Little Monster) | The 2021 YouTube Algorithm Simplified | 2021-01-27 | https://www.youtube.com/watch?v=ampFNmNMw0w |
| MGEX | Matt Gielen (Little Monster) | Why am I losing subscribers? Does YouTube punish experimenting? | 2020-10-05 | https://www.youtube.com/watch?v=sproFwdaI6U |

Web sources: YouTube Help pages and blog (Section 1.2); MrBeast handbook text via alexanderjarvis.com with authenticity context from Benzinga and Simon Willison; credential pages in Section 1.1. Per-video extraction tables with verified verbatim quotes: `research/strategists/extracts/G1_paddy_a.md`, `G2_paddy_b_colinsamir.md`, `G3_colinsamir_india.md`, `G4a_youtube_official.md`, `G4b_chucky_rene.md`, `G5_shorts_packaging.md`, `G6_derral.md`, `G7_johnny_thinkschool.md`.
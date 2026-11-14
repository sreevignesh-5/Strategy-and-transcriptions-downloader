STEP 4 REPORT (test as a real user, 14 Nov 2026). I changed no skill files and ran no git commands that change anything. Selftest is still 76 of 76.

TODAY'S TOPICS (Job A, CODE_LIVE; page: R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html)
- GO, India to Tamil, NOW (publish by 28 Nov): "Tata Is NOT Owned by a Billionaire. Charity Trusts Own 66% | In Tamil" (P 80, demand 1, HOOK ONLY)
- GO, India to Tamil, TIMELESS: "Your Theatre Is NOT a Movie Business. It's a Popcorn Business | In Tamil" (P 77, demand 3: about 43x outlier plus fresh requests)
- GO, India to Tamil, TIMELESS: "Your Bank Is NOT Just a Bank. It's an Insurance Shop | In Tamil" (P 75, demand 2)
- GO but cut by the page limit, Tamil Nadu, NOW: "A Hollywood Family Just Bought A2B. Why Pay ₹1,600 Crore for Sweets?" (P 70; KING 24x7 video got about 19x its usual)
- MAYBE (Step 4 weak), Tamil Nadu: ₹15 tea money map (SATURATED); Tamil Nadu: TVS family map (HOT, angle not fresh); India to Tamil: ₹299 recharge split (supply NOT CHECKED, daily cap used)
- Dropped: gold bill (Step 1: Reel 3 in our pipeline already tells the wastage line, so make that reel now); GTA 6 ₹76,000 (Step 2 G1: only gamers); Nvidia CEO (Step 1: no pillar, no Tamil wallet)
- A12: every shown GO headline has 3 publishers that agree. The bank number was corrected from "up to 45%" to "about 28% commission, about 45% with extras" after the sources disagreed. The primary sources could not all be read: the NSE PVR transcript timed out and a curl download was denied, and the IRDAI paper and the Tata Sons annual report were not read. They are listed "to read".
- A14 reply (5 lines): 3 to make, 1 tied to news, 2 timeless / top pick Tata with "You buy Tata salt every month. Who actually gets the profit?" / Tamil Nadu: A2B passed but was cut by the 3-card limit; World to Tamil: nothing (GTA only gamers, Nvidia no stake) / 987 YouTube comments read, Reddit stopped at a 429, Instagram skipped (paid, not asked) / page path. Mark picks with log_tool.py --pick.

PROBLEMS (severity; what; where; fix)
1. HIGH. The routes line is false. It says "Tamil Nadu: nothing today (nothing passed today)", but the R1 A2B was GO and was only cut by the page limit, and 2 R1 ideas were MAYBE. Where: make_page.py routes_line lines 219-230, which uses the shown-only "picks" from tf_model.py run() lines 991-995. Fix: count passing ideas per route and say "1 GO below the 3-card limit".
2. HIGH. The A7 step loses data. SKILL.md A7 runs `collect_signals.py --skip trends,news,reddit --wiki ...`, which rewrites run_dir/signals.json from scratch (collect_signals.py line 268). On the same day this wipes the A3 trends, news and Reddit that the sources point to. We escaped only because the clock had passed midnight. Fix: merge into the existing file, or write wiki.json.
3. MEDIUM. Runs that cross midnight break. tf_common.today_str (lines 51-52) sets the run folder for every script. After 00:00 the A7 output went to 2026-11-15/, and score_topics.py with no path exited 1 ("no candidates file ... 2026-11-15"). Fix: add --run-date (or TF_RUN_DATE) to all scripts, or use the newest run folder; retrain.py already has --today.
4. MEDIUM. The page puts all 3 cards on one route (R2) while an R1 GO is cut (tf_model.select_for_page lines 967-982). This works against the user's 3-route ask and CLAUDE.md's "different subject area" rule. Fix: a route-diversity swap for the last card.
5. MEDIUM. The "still hot" line contradicts itself when the size floor caps the decision: "Partly. Nearly all trends like this were still wanted 2 weeks later, so we use the news only as the hook" (tf_model.py lines 703-717). Also, k=15 days falls back to the k=7 row (n 20). Fix: name the floor ("small trend: Wikipedia peak 1,275 a day") and flag k>7 as outside the tables.
6. MEDIUM. A film or release peg that is past on publish day is forced to the "scheduled" 11% row, giving SKIP (tf_model.py lines 652-667). Report 03 says releases last, and peg_calendar.md line 13 says "publish about 21 to 28 Nov" for GTA 6. Fix: for peg_type film, use the film row or require a post-release curve.
7. MEDIUM. The Instagram ask misstates the cost. The plan of 10x50 costs 1.15 USD at 2.30 USD per 1,000 (official actor price, web-checked), but the printed question says "cost about 0.50 USD ... Shall we run it?" (collect_comments.py line 212). The default plan in SKILL.md line 92 and signal_recipes.md line 58 is over the cap. Fix: print and ask about a capped plan (4 reels x 50 = about 0.46 USD).
8. MEDIUM. Supply counts are polluted. The Tamil regex counts auto-translated titles from English channels as Tamil (Think School, Business Casual, Simplilearn, Mint). Latin entities miss Tamil-script titles ("டாடா"). The top_tamil list is not entity-filtered, so Sun Music film songs showed up for the theatre query (youtube_supply.py lines 36, 168, 192). Fix: force an English locale in yt-dlp, add Tamil aliases, and filter top_tamil.
9. MEDIUM. Chat saturation is unreliable. Web search showed no YouTube results for theatre, so the rough verdict became OPEN GAP, while CODE_LIVE found HOT (a 10.5 lakh video). See saturation_check.md line 33. Fix: when no YouTube results are visible, use NOT CHECKED.
10. MEDIUM. Chat and Code disagree on the same trend. A2B news counts gave SKIP NEWS ANGLE ("fewer than 1 in 10"); the Wikipedia curve gave HOOK ONLY (about 5 in 10). The tables were learned on Wikipedia views. Fix: cap news-count curves at HOOK ONLY, or calibrate them.
11. LOW-MEDIUM. A blocked network is still hit every time. With the proxy refused, collect_signals tried all 12 calls (about 100 s). The Fetcher stops a host only on 429 or 403 (tf_common.py lines 223-225). Fix: stop a host after its first connection error. The env_check probe cache works, so there were no repeated probes.
12. LOW-MEDIUM. There is no scripted way to get a channel's usual views for outlier proof (A9). I used 4 manual yt-dlp calls. Fix: add a youtube_supply --outlier VIDEO_ID that counts toward the same cap.
13. LOW. collect_comments picks the most-viewed of each channel's latest 15 uploads (line 261). For NukeIt that gave videos from Apr and May 2026, not fresh comments. Mr.Tamilan was listed but never read (12-video cap).
14. LOW. Theme word lists mis-tag comments: the "price rise" best quote is about forex classes, and the "brand ownership" best quote is about ITC stock trading.
15. LOW. Reddit gave 429 on the 2nd feed even 20 s apart; only r/Chennai was read.
16. LOW. Job B pages still print a 3-route "nothing today" line (make_page routes_line). Chat pages carry no "web search only (rough)" marker on the card face, and confidence reads Low in both modes.
17. LOW. Plain-words leaks: "row k 7, >=50%, n 20; 03 lookup_spot_day", "centred score -0.061", "(agent 3)", file paths, and very long Google News redirect URLs. The "Why it will work" points run together as one paragraph.
18. LOW. Eval 3 expects NEET to drop at Step 2 G2, but an honest 5-question filter drops it at Step 1. When forced past Step 1, G2 caught it correctly. Fix the eval wording.
19. LOW. retrain.py does not warn that the input is the SAMPLE file. The "No topic for today" reason is generic (make_page.py line 254).

CHECKS RUN
- env_check: CODE_LIVE.
- collect_signals: 2 Trends, 6 News, Reddit 1 ok and 1 HTTP 429 (stopped).
- collect_comments: 12 videos, 987 comments.
- youtube_supply: 6 topics, 12 of 12 requests.
- Wikipedia: 4 calls.
- score_topics: exit 0 (twice; once exit 1 without a path).
- make_page: ok.
- Page check: 0 dashes, 0 emojis, "sure" only in "never sure". Sources start at about 2.8 phone screens. No horizontal scroll in a true 390 px iframe. I looked at screenshots at 1280 px and 390 px (headless Chrome, since there is no Playwright).
- Chat simulation (zip identical to the repo; CLAUDECODE unset; proxy to 127.0.0.1:9; a Linux shim, because Windows alone gives CODE_OFFLINE):
  - Mode: CHAT_SEARCH.
  - Job C (A2B): SKIP NEWS ANGLE, labelled "inputs estimated, so JUDGMENT".
  - Job B (theatre): GO, saturation labelled "JUDGMENT (rough: web search only)", confidence Low.
- Evals:
  - Eval 4 (retrain): dry run first; used Engaged views; took the fewer-than-12 path; stayed v1.2; wrote weights_2026-11-14.json outside the repo.
  - Eval 5 (NO_CODE, ₹349 recharge, by hand): sum 216, P 72.0, matching the code, GO, "scored by hand", Low confidence, no range.
  - Eval 3 (NEET): page says "No topic for today" with the RBI peg on 4 Dec 2026.
  - Eval 9 (Instagram): printed the plan; no Apify call.
  - The skill would ask: "Instagram Tamil comments need Apify (paid). 4 reels x 50 comments, about 0.46 USD at 2.30 USD per 1,000. Shall we run it?"

FILES CREATED (no skill files changed)
- Repo run files, R = <repo>:
  - R/channels/nukeit/research/topic_finder/2026-11-14/: signals.json, signals_wiki_a7.json, comments.json, queries.json, supply.json, candidates.json, scored.json
  - R/channels/nukeit/research/topic_finder/prediction_log.csv, trend_history.jsonl, cache/ (git-ignored)
  - R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html
- Test files, all under <work folder>/tests/:
  - page_1280.png
  - page_390_iframe.png and phone390_screen1-4.png (the true 390 px view; page_390*.png are clipped by Chrome's minimum window width, so ignore them)
  - phone_frame.html
  - step4_progress.txt
  - step4/: logs, build_candidates.py, chat_sim/, evals/
  - chrome_profile/ and edge_profile/ (scratch)

NOT TESTED
- The real claude.ai sandbox: its outputs folder and the HTML artifact display.
- Any Apify run.
- Job D inside the repo (it would rewrite weights.json).
- Job E and log_tool --followup, --views and --report (they need +7 days).
- --pdf (no Playwright).
- Dark mode.
- Python 3.11 itself (3.14 was used).
- Evals 2, 6, 7 and 8 as separate runs (partly covered by Job A).
- A truly Python-less NO_CODE environment.
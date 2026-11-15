Checker fixes for the 15 Nov 2026 Job A run are done. I edited only candidates.json, then reran score_topics.py (with the repo scorer_offsets) and make_page.py. Both exited 0, with no WARN or check: lines. I did not hand-edit scored.json or the page, and I ran no git commands.

**Medium issues (all 5 were correct, all fixed)**
1. **T8 Surf Excel: fixed.** Confirmed: Upstox (11 Nov) gives no date for the hike. NewsKarnataka (7 Oct 2026) reports the same Quick Wash 1 kg change, ₹235 to ₹245, a month before Diwali. The two reports also disagree on the 500 g pack (Oct: ₹118 to ₹123; Upstox: ₹123 to ₹128), so the order of the price rounds cannot be settled. That is why we use only the 1 kg pack.
   - Dropped "Diwali Is Over" and the "after the sale" twist.
   - New title: "Surf Excel ₹235 to ₹245. Why Brands Raise Prices in Small Steps | In Tamil". The angle now names the pack.
   - Added S34 (NewsKarnataka, read) and set peg_date to 7 Oct.
   - Careful now says no report dates the new MRP, so we never say it came after Diwali.
2. **A4 Reddit fallback: fixed.** Confirmed reddit_stopped was HTTP 429. I ran the site:reddit.com recipes for the top 6 ideas (T6, T4, T1, T3, T5, T2): 6 site: searches and 3 broader retries. None returned a Reddit thread; WebSearch gave only news pages. listening.reddit now reads "2 of 4 feeds, then HTTP 429; Reddit via web search for the top 6 ideas found no new threads". No reddit evidence was added because none was found. The wrong "deviation" wording is not in any run file, so there was nothing more to correct.
3. **T7 Black Friday: fixed, now DROP at Step 1.** Confirmed in past_videos_snapshot: the 3 Nov 2026 Short "No More Fake Discounts?" and the two Price Anchor Shorts (Jan 2025, seller advice). There is no clearly new angle. repeat_of is set, new_angle_on_repeat is null, and the new_angle question is answered no.
4. **T3 petrol: fixed.** repeat_of is now "The Hidden Truth Behind Petrol Prices #tamil" (Short, 1 Jul 2026, 31,454 views). The new angle is recorded as a long sequel that adds the war and the oil companies' losses. The July Short's views were added as a why-it-works line.
5. **T6 demand: fixed.** Confirmed: the 13 matches were noise. The top quote was the EMI ad joke, and others were "very informative" and "I hope this one will be interesting". I removed the fresh_comments item and set demand to level 1. It still passes, and T6 stays GO.

**Low issues**
- **T6 premise and wording: fixed.**
  - Added The Federal, 21 Oct 2026 (S37, read), for slow FD rates.
  - The title is now "Why Your Loan Rate Rises Fast but Your FD Rate Rises Slow".
  - The angle says "EMI or loan tenure".
  - Careful is limited to loans tied to RBI's rate (EBLR).
- **T6 rule citation: fixed.** Added the RBI draft (Interest Rates on Loans and Advances) Directions, 2026 as S38 (read; para 12(i), reset "not exceeding three months"). The draft page shows no issue date, so S38 carries the page's "last updated 14 Nov 2026" date and does not confirm the checker's 12 Aug draft date. I did not read the final 2025 Directions, because the only link found may be a PDF.
- **T4 shop plan: fixed.** Careful now says "Private city shops are only a plan; a 23 Oct order kept them State-run", citing DT Next, 2 Nov 2026 (S36, read).
- **T4 tax share: fixed.** S16 (DT Next, 1 Sep 2026) says "nearly 26% of the State's own tax revenue". D6 now cites it.
- **T3 sources: fixed.**
  - I read S13 (23 May 2026): ₹92.49 is Delhi diesel and ₹110.64 is Kolkata petrol. Its title is corrected and it now carries Chennai petrol ₹105.31.
  - "First in four years" is now "the first rise since 2022", from Angel One, 15 May 2026 (S35, read).
- **T1 monsoon figure: fixed.** No 2026 IMD figure was found, so I removed 12.6% and wrote "a weak monsoon so far".
- **Page plain words: fixed.** The GO card now says "RBI's key rate" and "Loans tied to RBI's rate change at least every 3 months".
- **Page length: fixed.** Headless Chrome, scrollbar hidden: at 375 x 812 the Sources start at 2,419 px, which is 2.98 screens (was 3.01). At 360 px the Sources start at 2,528 px, which is 3.16 screens of 800 (was 3.20).
- **A5 (only 2 P2 Short ideas): not fixed.** It cannot be fixed in this run. With T7 dropped, the page now has 1 Short.

**New verdicts**
- T6 GO, P 62, demand 1
- T4 MAYBE at Step 2 (no primary read), P 71
- T1 MAYBE at Step 2, P 69
- T3 MAYBE at Step 2, P 68
- T5 MAYBE at Step 5 (demand 0), P 67
- T2 MAYBE at Step 2, P 66
- T8 (Short) MAYBE at Step 4 (supply not checked), P 60
- T7 DROP at Step 1 (repeat)
- T10 DROP at Step 1
- T9 DROP at Step 1

T6's headline 5.50% still has its 3 checks: S22 (RBI minutes, primary), S24 and S25.

**New 5-line reply**
1. One topic to make: "Why Your Loan Rate Rises Fast but Your FD Rate Rises Slow", out by 2 Dec, before RBI's 4 Dec decision.
2. Three long maybes: TASMAC's ₹50,845 crore, Chennai's water can and petrol's ₹100 split. Each needs one official source read first.
3. One Short maybe: Surf Excel Quick Wash 1 kg went from ₹235 to ₹245, and why brands raise prices in small steps.
4. We dropped Black Friday, GTA 6 and Ramayana: the first two repeat our own videos, and Ramayana has only tracker figures.
5. Reddit was partly read: 2 feeds, then a block, and web search found no threads. Instagram was skipped because it needs the paid Apify.

Log line: "When we make a topic, mark it with `log_tool.py --pick <id> --run-date 2026-11-15 --video <VIDEO_ID>`."

Files are in <scratch folder>:
- repo/channels/nukeit/research/topic_finder/2026-11-15/candidates.json (edited)
- repo/channels/nukeit/research/topic_finder/2026-11-15/scored.json (regenerated)
- repo/channels/nukeit/research/topic_finder/prediction_log.csv (still 20 rows; this run's rows replaced)
- repo/channels/nukeit/briefs/topic_finder/2026-11-15_topics.html (rebuilt)
- topic_finder/live_1115/fix_checker_1115.py (the edit script)
- topic_finder/live_1115/candidates_before_checker_fix.json (copy before the fixes)
- topic_finder/live_1115/a11_score_checkerfix.log and a13_page_checkerfix.log (run logs)
# 25 Topics for Prabha, three weeks ahead (15 Nov 2026)

The user asked for topics Prabha can publish about three weeks from now: at least one for each of the four pillars, only one trending, kept minimal, in a simple PDF a 10-year-old could follow. Columns: topic, scope (the story and why people care), why it will hit, and the hook. The user's own calls: Nvidia (the trend ends in about a week) and the Anthropic IPO (not trending in three weeks) are out. Prabha's two planned scripts (instant loan apps, and the airport and flight fees) are not to be repeated. Use our rules, not Prabha's way of thinking.

## How it ran

- **One research agent, then one checker, one at a time** (the user's rule on agents).
- **Run settings:** CODE_LIVE with `lead_days` 21 (publish around 6 Dec), in its own run folder `channels/nukeit/research/topic_finder/2026-11-15_3week/` with its own prediction log (9 rows). The YouTube cap of 12 searches a day was shared with the main cache, so most ideas could not get their Tamil YouTube count today. That is why 4 of the 6 picks are MAYBE.
- **Trending rule:** only a topic with a dated event just after publish day counts. The IPL auction (16 Dec, Goa) fits, so its window is 13 to 15 Dec.
- **The checker** read the sources again and found problems on every card except Surf Excel and Jio. All of them are fixed in `candidates.json` (`apply_check_fixes.py` in the work archive), and the run was scored again with `score_topics.py --page`.

## Result

| Pillar | Topic | Verdict |
|---|---|---|
| P1 Business story | Tata Is NOT Owned by a Billionaire. Charity Trusts Own 66% of Tata Sons | GO |
| P2 Marketing psychology | Jio Is Selling You Protection From Jio's Own Prices | MAYBE |
| P2 (Short) | Surf Excel ₹235 to ₹245. Why Brands Raise Prices in Small Steps | MAYBE |
| P3 Money system | Your Repo-Linked Loan Follows RBI Within 3 Months. Your FD Doesn't Have To | GO |
| P3 (Short) | Namakkal Sets Your Egg Price Every Morning. Why Is It Only a 'Suggestion'? | MAYBE |
| P4 Trending | KKR Bid ₹25.2 Crore for a Foreign Player. Why Does He Get Only ₹18 Crore? | MAYBE |

Dropped: Margazhi season (weak money link), the cyclone and floods idea (a forecast), and a celebrity wedding (a rumour).

## What the checker changed

- **IPL:** the ₹18 crore cap is only for overseas players at mini auctions. The 16 Dec date comes from a BCCI note to the teams, as reported, not an official release. Our `CSK_Without_Dhoni` draft uses the same auction, so make one IPL video that week, or publish CSK at least a week earlier.
- **Loan vs FD:** the 3-month reset is for bank loans tied to an outside rate, not NBFC or gold loans. Say "FD rate for new deposits". Some lenders did raise FD rates, so never say "no bank raised". Keep a "hike" and a "hold" opening ready for RBI's 4 Dec decision.
- **Tata:** on 17 Sep the board voted to take steps to list (no date; the trusts oppose). A board meeting on 26 Nov may approve buying the SP group's stake, which could lift the trusts above 66%. Recheck after it. The hook no longer leans on Tata Salt, because Tata Sons owns only about 29% of Tata Consumer.
- **Eggs:** ₹6.25 is the farm price. Last winter's high was ₹6.40 on 22 Dec 2025 (DT Next, added as S36). The records came in summer 2026.
- **Surf Excel:** say "Quick Wash 1 kg" (about 4.3%); do not attach the "up to 11%" figure to it.
- **Jio:** the lock runs till 5 Sep 2027, so about 9 months for a December buyer. No tariff hike is announced.

## The user's trim (15 Nov 2026)

After seeing the first PDF, the user asked to remove the line naming Prabha, the "In short" box and the notes below the table, and to drop Jio, Namakkal eggs and the IPL auction. The PDF now has only 3 topics: Tata (GO), the Surf Excel Short (MAYBE) and Loan vs FD (GO), with their 12 sources. There is no trending pick in it now; that was the user's call. The full 6-pick version is kept as `picks.json` in the work archive; the trimmed one is `picks_final.json`.

## Files

- PDF and HTML for Prabha: `channels/nukeit/briefs/topic_finder/2026-11-15_prabha_topics_for_6_dec.pdf` and `.html` (also copied to the user's Content folder).
- Run page: `channels/nukeit/research/topic_finder/2026-11-15_3week/2026-11-15_topics.html`.
- Work files (agent notes, checker notes, `picks.json`, `make_prabha_pdf.py`): `work_archive/scratch/topic_finder/prabha_3week/`.

## Before scripting

Count Tamil YouTube videos for the 4 MAYBE picks (the daily cap resets on 16 Nov). Recheck the IPL date on 17 Nov and 12 Dec, and Tata after 26 Nov.

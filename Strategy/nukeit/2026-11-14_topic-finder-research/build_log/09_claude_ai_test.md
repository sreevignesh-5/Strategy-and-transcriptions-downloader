# 09 claude.ai test (15 Nov 2026)

## What we did

- Uploaded `nukeit-topic-finder.zip` (36 files, skill version 1.0.0, model v1.2) to the user's claude.ai account: Customize, Skills, Add, Upload skill. It is switched on and private to the user. We did not publish it to the organisation.
- Opened a new chat (Opus 5.5 with extended thinking) and typed the user's own words, with no slash command: "NukeIt-ku indha week topic kudu".

## What claude.ai did

- The skill started by itself from those words.
- It read `SKILL.md` and ran `env_check.py`: Python 3.12.3 on Linux, weights v1.2, weights self-check passed, no internet from Python (Trends, Wikipedia and Google News all closed), so the mode was CHAT_SEARCH. Snapshot dates were read from line 1 of each file (15 Nov 2026), so their age showed 0 days, which is right.
- It ran 21 commands plus web search and took about 10 minutes.
- It made a private page "NukeIt topics, 15 Nov 2026" (a claude.ai artifact, in the user's Artifacts list), a prediction log CSV and a short reply.

## The result

| # | Topic | Route | Verdict | Why |
|---|---|---|---|---|
| T2 | Your Auto Costs More Than an AC Cab. Here's Who Takes the Money | Tamil Nadu | MAYBE (top pick) | Tamil YouTube supply not checked |
| T1 | A2B and Bodhi Tree, the ₹1,600 crore deal | Tamil Nadu | MAYBE, publish by 29 Nov | supply not checked; joint statement not read |
| T3 | The Truth About Your Recharge Price | India to Tamil | MAYBE | supply not checked; filings not read |
| T4 | Up To 80% Off Is a Trick (Short) | World to Tamil | MAYBE, publish by 25 Nov | supply not checked |
| T6 | Gold fell ₹6,160 in 8 days | Tamil Nadu | DROP at Step 1 | our jewellery wastage reel already uses this reveal |
| T5 | GTA 6 costs ₹5,999, playing it ₹71,000 | World to Tamil | DROP at Step 2 | not about most viewers' own money |
| T7 | TASMAC ₹10 per bottle | Tamil Nadu | DROP at Step 2 | not about most viewers' own money; politics inside |

- All 3 routes had a topic. Every card had why it will work, the curiosity point, what viewers get, script scope, a views range with confidence Low and a careful line. All sources sat at the end.
- Listening line: YouTube comments skipped (Chat cannot read them, so the 25 themes of 14 Nov were used); Reddit read through web search; Instagram skipped (needs Apify, which is paid); news read through web search.

## What we checked by hand

- **Top pick's numbers hold.** The DT Next page shows "Updated on: 14 Nov 2026": Uber quoted ₹408.50 for an auto and ₹289.95 for an Uber Go AC cab for the same 15 km. The new fare chart (₹50 for the first 1.8 km, then ₹25 a km) gives ₹50 + 13.2 x ₹25 = ₹380. The run called the DT Next article "undated", but the page has a date.
- **The A2B title overclaims.** The sources say Bodhi Tree agreed on 12 Nov 2026 to take a majority stake. The title says "James Murdoch's Firm Now Owns Most of A2B", and driver D8 says "now controls". We fixed the same mistake by hand in the 14 Nov run, but the skill has no rule for it.

## Problems found

1. **Medium: a deal's stage is overclaimed.** The skill has no rule saying a title must use the stage the source gives (announced, agreed, approved, closed, in force). Fix: add that rule to `SKILL.md` (A10 and A12) and to `references/plain_words.md`.
2. **Medium: no scorer calibration in Chat.** `scorer_offsets.json` lives in the repo, not in the skill. So Chat psychology scores sit on Claude's own scale, and the page marks the bands as rough. Here they were 56 to 80. Fix: ship the Claude Opus 5.5 offsets inside the skill's `model/` folder, and make A11 use them when no repo file exists.
3. **Low: wrong source label.** `make_page.py` (line 352) prints "File in our repo:" before notes that are not files, such as "chat web search notes", "joint statement, not yet located" and "to read during research". Fix: print that label only for real paths, and print "Note:" otherwise.
4. **Low: the reply ran long.** It was 6 paragraphs, about 230 words, but the skill asks for 5 short lines.
5. **By design, the user's call:** in Chat every idea ends as MAYBE. Chat cannot count Tamil YouTube videos, and our rule says fewer than 5 web results means NOT CHECKED, never OPEN GAP. `youtube_supply.py` in Claude Code makes the GO call. So claude.ai gives a shortlist, and Claude Code gives the final GO.
6. **The user's call:** GTA 6 was dropped at gate G1, even though our own GTA video did 3.9x our usual. The run said so in its reply.

## Gaps closed or narrowed

- The claude.ai upload works, and the skill starts from the user's own Tanglish words.
- A real Python other than 3.14 works (3.12.3 in claude.ai). Python 3.11 itself is still not run.
- The Shorts lane ran (1 Short card).
- The Reddit web-search fallback ran (in Chat).
- Still open: `--pdf`, Instagram (paid) and Python 3.11. The Chat prediction log has not been imported to the repo log yet: download it and run `log_tool.py --import` in Claude Code.

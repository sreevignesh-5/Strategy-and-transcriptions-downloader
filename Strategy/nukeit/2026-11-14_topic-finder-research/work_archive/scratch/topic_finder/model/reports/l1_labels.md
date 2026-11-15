I labelled all 360 rows of batch_1 and the file passes every check.

Output: <work folder>/model/labels/labels_batch_1.csv

Checks run on the final file:
- It has the exact header and one row for each of the 360 item_ids. No ids are missing, extra or duplicated.
- No cell is empty, every D1 to D12 score is 0 to 3, and every pillar, route and vein value is from the allowed list.
- All 7 flags are 0 or 1, and every note is a quoted 4 to 10 word phrase.

Score spread:
- Every driver uses all four values, 0 to 3.
- D12 is mostly 2 (279 rows), D9 is mostly 0 (299 rows), and D4 has only 3 rows scored 3.

Repeated ideas got identical scores: T0890 and T0358, T0310 and T0170, T0580 and T0369, T0008 and T0751, T0878 and T0412, plus the two Telegram items except for the forecast flag.

32 rows are marked unclear: T0187, T0011, T0493, T0496, T0529, T0197, T0049, T0077, T0648, T0799, T0655, T0073, T0635, T0151, T0811, T0382, T0510, T0534, T0910, T0760, T0019, T0188, T0943, T0848, T0101, T0181, T0837, T0405, T0261, T0487, T0712, T0319.

Hard cases and rubric ambiguities:
1. D12 anchors: an evergreen topic with no daily trigger (motivation, history, science facts) fits no anchor well, so I gave these 2. That piles up 279 rows at 2. A rolling day-by-day news update, like "Day 27" of the Iran conflict, could be 1 as a news reaction or 3 as a running saga; I used 1.
2. Choosing the pillar for money-flavoured self-help was a judgment call. I used P3 for concrete personal finance and wealth-book summaries, and none for "attract money" or success-mindset titles. I used P2 for behavioural money items such as mental accounting. Other labellers may split these differently.
3. The vein order (x_vs_y, then rise_fall, then subject) is ambiguous for "how X built an empire" case studies. Where a business-model hook leads, I used the subject vein, e.g. "₹5 Parle-G" went to fmcg_food_retail. Where the title frames rise or fall, I used rise_fall. Titles whose subtitles add "A vs B" were tagged x_vs_y only when the comparison was the main frame.
4. For D9, Indian-pride stories framed against an enemy (Pakistan war heroes, the Israel and Sri Lanka story, Tamil vs Sanskrit) were capped at 2 under the no-enemy rule. Indian-pride stories without an enemy, such as ancient Indian inventions, sat between "Indian angle" (1) and "underdog" (2), and I took the lower score, 1.
5. Gulf topics (Dubai collapse, Iran and UAE) arguably touch Tamil migrant households, but the titles do not say so, so I tagged them R3 rather than R2. For tragedy news, deciding whether pity is the main feeling (which forces D7 to 0) was hard. I flagged pity only for Rafah, the "eight lives lost" item and the sad-story item T0187.
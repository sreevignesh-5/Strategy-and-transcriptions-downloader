Batch 3 labelling is complete: all 360 rows are labelled and checked.

There was no earlier labels_batch_3.csv in the labels folder (only batch_1 and batch_2 were there), so this run started at the first row. Rows were saved in 10 chunks of 20 to 40.

File: <work folder>/model/labels/labels_batch_3.csv

Check result: 360 rows, matching the 360 item_ids in the batch, with no missing, extra or duplicate ids. There are no empty cells, every D1 to D12 score is 0 to 3, and every tag value is one the rubric allows. All 12 drivers use the full 0 to 3 range.

Marked unclear (35): T0472, T0070, T0056, T0871, T0329, T0743, T0656, T0784, T0139, T0765, T0886, T0113, T0471, T0837, T0136, T0874, T0054, T0827, T0151, T0750, T0732, T0389, T0862, T0116, T0355, T0020, T0557, T0272, T0087, T0981, T0247, T0336, T0865, T0361, T0875.

Hard cases and rubric ambiguities:
1. Pillar for personal-finance self-help (book summaries like Psychology of Money and Kakeibo, "why you stay poor", SIP compounding) sits between "none" (self-help) and P3 (money systems). I used P3 when money is the core and none for pure mindset content. Similar ideas could be split by other labellers.
2. Pillar for crime with a money flow (1MDB funding Wolf of Wall Street, Adani legal trouble, temple fund theft) is unclear because the rubric puts crime under "none". I used none for pure crime stories and P3/P4 when the money mechanism or the news is the point.
3. D12 for running sagas (a war on day 35, gold price runs, a big-star film's release trouble) is ambiguous. Each episode fades fast while the saga runs for weeks. I gave daily updates 1 (0 for same-day market or rate moves) and gave 3 only to scheduled peaks (Pongal, Diwali, Akshaya Tritiya, the budget).
4. D9 is hard for Tamil pride that is defined against another group (anti-Hindi movement, "Kannada came from Tamil", Raja Raja comparisons) and for non-Indian underdog stories (Jack Ma, Karoly Takacs). I capped these at 2 or 1. Only clear Tamil company or heroine stories with no enemy got 3.
5. Vein order (comparison, then rise_fall, then subject) is hard to apply to founder interviews and award-event clips (Hatsun, Naga, Pinnacle Award). These are not framed as a rise story, so I used the subject vein or other. Route for generic investing products and franchise ads without a named place was also a judgement call: I used none for investing products and R1 for Tamil-language franchise pitches.
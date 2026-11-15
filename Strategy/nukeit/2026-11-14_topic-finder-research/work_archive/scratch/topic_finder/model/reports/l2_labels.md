Batch 2 is fully labelled: 360 of 360 rows are in <work folder>/model/labels/labels_batch_2.csv

Resume check: there was no labels_batch_2.csv from the earlier attempt (the folder only held labels_batch_1.csv, which I did not open), so I labelled all rows from the start. I saved the rows in 9 chunks of 40 using an append script that checks each row and skips item_ids already saved.

Final check passed: 360 rows, one per item_id in the batch, no missing, extra or duplicate ids, no empty cells, every score 0 to 3, every tag and flag a valid value, and every note in quotes. I only read rubric_blind.md and batch_2.csv.

Marked unclear (26): T0789, T0636, T0340, T0800, T0948, T0856, T0190, T0670, T0604, T0537, T0245, T0050, T0272, T0570, T0952, T0090, T0831, T0216, T0715, T0497, T0151, T0986, T0885, T0862, T0668, T0003.

Hard cases and rubric ambiguities:
1. Pillar for money self-help and book summaries is fuzzy ("none" for self-help vs P3 for money). I used P3/money_systems when the core is personal money (wealth habits, investing, debt) and none/other for general mindset. After the chunks were saved, I changed three rows (T0499, T0987, T0508) to P3/money_systems so they match T0309 and T0658.
2. P3 vs P4 for "new rule" explainers (new FD rules, GST cuts, STAR 3.0 registration, maternity scheme): I used P4 when the change itself is the news and P3 plus news_peg when it is a how-to. This line is subjective.
3. D12 for running sagas: a war or election is followed for weeks, but a single daily update ("Day 26", "Trump 8pm warning") fades fast. I scored the episode, not the saga: 0 or 1 for updates, 3 only for scheduled peaks (budget, Akshaya Tritiya, a film release clash). So D12 is mostly 2 (305 of 360) and 3 is rare (4).
4. Route for foreign brands and places that Tamil viewers know well (KFC, Starbucks rival, Dubai, Listerine, Manjummel Boys, Bandipur, Tirupati) does not clearly fit R2 vs R3 or R1 vs R2. I used R3 for a story set abroad with no stated Indian stake, and R2 for Indian subjects outside Tamil Nadu, even ones with a Tamil link.
5. The vein order (x_vs_y first, then rise_fall) is a poor fit for some titles. Motivational "vs" titles (Comfort Zone vs Purpose, Gen Z vs AI Hiring) became x_vs_y. Rivalry titles (Splendor vs Pulsar, HMT vs Titan) became x_vs_y. Rival-beats-rival stories without "vs" (Rapido beat Ola and Uber, kiranas beat Big Bazaar) became rise_fall. Struggle-to-success fables were also put in rise_fall rather than other.
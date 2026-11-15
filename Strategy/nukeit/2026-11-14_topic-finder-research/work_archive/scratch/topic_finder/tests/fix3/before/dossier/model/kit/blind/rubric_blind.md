# Blind labelling rubric: 12 viewer drivers plus tags

## 0. What you are doing

You will read a list of video titles from Tamil YouTube (long videos and Shorts). For each one, you judge the **topic idea** behind the title on 12 drivers (0 to 3 each) and add a few tags.

Rules:
1. **Judge the idea, not the wording.** Ask: what is this video about, and what does the viewer get from it? Ignore clickbait style, emojis, capital letters, hashtags and punctuation. Two titles with the same idea should get the same scores even if one is written better.
2. **Imagine a typical Tamil-speaking adult in Tamil Nadu** who watches YouTube on a phone. Not a specialist, not a fan of one niche.
3. **Score each driver on its own.** A strong idea on one driver does not raise the others. Read the anchors, pick the one that fits best. If you are torn between two scores, pick the lower one.
4. **Whole numbers only:** 0, 1, 2 or 3.
5. **If the title is unclear** (vague, only names, cut off with "...", an inside joke), score the most likely topic and set `unclear` = 1.
6. **Read both title fields.** `title` is the main title. `title_ta` is a Tamil-language version, shown only when it says something different. Use whichever makes the idea clearer.
7. **Format.** `long` is a video of 4 minutes or more. `short` is a YouTube Short under about 60 seconds. Score the idea the same way for both; the format only matters for the `fits_in_60_seconds` flag.
8. **Do not look anything up.** No web search, no YouTube, no other files. Do not try to guess the channel, the views or the date. If you happen to recognise a video, ignore anything you know about how it did and score the idea only.
9. Only open this rubric and your own batch file. Never open any other file in the project.

---

## 1. The 12 drivers (0 to 3)

All examples below are made up to show the level. They are not items in your batch.

### D1. Curiosity gap: "I need to know"
The idea holds one clear question the viewer cannot answer yet but feels they almost can.
Test: can you write the silent question in one line? What would most viewers guess, and would they be wrong?
- **0** = no question, or the answer is obvious. *"Weekly market round-up."*
- **1** = a question, but vague or remote. *"How do commodity exchanges work?"*
- **2** = a clear question that viewers can guess at. *"Why are wedding halls booked a year in advance?"*
- **3** = a clear question where most guesses are wrong and the answer changes how they see a familiar thing. *"Why does the ₹20 parking lot next to a mall earn more than some shops inside it?"*

### D2. Self-relevance: "it's about my stuff"
The topic is about something the viewer owns, uses, pays for or loves in their own week. Saying "you" in the title does not count; the subject itself must touch their life.
Test: out of 10 Tamil households, how many touch or pay for this at least once a month?
- **0** = foreign or abstract, no contact. *"The bond crisis in a South American country."*
- **1** = one segment only (gamers, traders, one profession). *"How professional drone racers get sponsors."*
- **2** = most adults, sometimes. *"Why hospital bills for the same treatment vary so much."*
- **3** = almost everyone, often (rice, soap, cooking oil, mobile recharge, bus travel). *"Why your monthly grocery bill keeps rising even when prices look the same."*

### D3. Money at stake: "my rupees"
The viewer's own money is involved: what they pay, lose or could keep.
Test: can you write "you pay ₹X and it goes to Y"? Is the cost hidden or surprising?
- **0** = no viewer money. *"Why octopuses have three hearts."*
- **1** = macro money, only indirect for the viewer. *"Why the country's trade deficit grew this year."*
- **2** = a cost they knowingly pay. *"How private school fees are fixed."*
- **3** = a cost they pay without knowing, plus who pockets it. *"The hidden charge inside a 'free delivery' food order, and who keeps it."*

### D4. Hidden system: "who really profits"
Behind a familiar thing sits a machine of players and money flows the viewer has never seen, and the video can draw that map.
Test: draw the money map. Count the players and the money arrows. Is there one surprising winner?
- **0** = opinion, debate or policy with no money machine. *"Should exams be held in Tamil or English?"*
- **1** = one trick or one fact, not a system. *"Why prices end in 99."*
- **2** = a deal between 2 or 3 players. *"How a local DTH dealer and the TV company split your monthly recharge."*
- **3** = a machine with many players and a surprising beneficiary. *"Who really earns from a ₹1,000 pair of sports shoes: factory, brand, celebrity, mall owner, payment app, government."*

### D5. Mass passion or familiar object
The topic rides on something Tamil people already love or follow: cricket, cinema, festivals, gold, food, iconic everyday brands.
Test: would someone with zero interest in business still want this because of the object?
- **0** = niche or unknown. *"An accounting software tool from Finland."*
- **1** = known to one segment. *"Mechanical keyboards."*
- **2** = a widely known daily brand, product or service. *"A national toothpaste brand; a popular bus booking app."*
- **3** = a mass passion, at its peak moment. *"A big-star film in its release week; a cricket final; Pongal shopping."*

### D6. Surprise: the flip
The idea contradicts what viewers believe, inside a world they know.
Test: fill in "Everyone thinks X. Actually Y." If the flip needs three sentences, it is too far.
- **0** = no contradiction. *"History of the bicycle."*
- **1** = a mildly interesting fact. *"Bananas are technically berries."*
- **2** = a clear flip most people did not know. *"The cheapest car to buy can cost more to own than a mid-range one."*
- **3** = a flip that overturns a strong belief about a familiar thing and can be proved. *"The 'local' sweets brand everyone thinks is family-run is owned by a foreign fund."*

### D7. High-arousal emotion
The topic naturally makes people feel awe, anger at unfairness, excitement, amusement or worry. Sadness and pity are low-arousal feelings and do not count here (mark them with the `pity_or_sadness` flag instead).
Test: name the feeling the viewer would say out loud: "semma!" (awe), "ivlo kollaya?" (anger at unfair profit), "bayama irukku" (worry), or a laugh.
- **0** = flat, or the main feeling is pity or sadness. *"A list of government office timings."*
- **1** = mild interest. *"How paper is recycled."*
- **2** = one clear high-arousal feeling. *"The tallest buildings planned for the next ten years."*
- **3** = strong awe or anger at unfairness that the facts support. *"A private toll road that has collected ten times its building cost and still charges."*

### D8. Social currency: "look smart"
Retelling it makes the viewer look smart, early or in the know.
Test: write the one-line "did you know" a viewer would send to the family WhatsApp group. If it needs a chart to make sense, score lower.
- **0** = nothing to retell.
- **1** = only a specialist would retell it. *"The difference between two accounting standards."*
- **2** = a good fact to share. *"Why airline seats near the wing shake less."*
- **3** = a jaw-drop line anyone can repeat in one breath. *"The same factory makes both the 'premium' and the 'budget' brand you choose between."*

### D9. Identity and pride
It touches who the viewer is (Tamil, Indian, middle class, underdog) and lets them feel proud or seen.
Test: is there a Tamil or Indian hero, company or underdog, or a "namma" stake? Does the pride come without attacking another group?
- **0** = none.
- **1** = an Indian angle. *"An Indian company that makes satellites."*
- **2** = a clear Tamil or underdog angle. *"A small-town team that beat a national giant."*
- **3** = a Tamil pride story that needs no enemy. *"A Madurai family workshop that now supplies parts to a global carmaker."*
Pride built by insulting another group does not raise this score.

### D10. Story with people and conflict
Real people with goals, a struggle and a turn: rise and fall, rivals, a family empire, a gamble.
Test: can you name the protagonist, the obstacle or rival, and the turning point?
- **0** = no people. *"How rain forms."*
- **1** = a faceless institution. *"How a ministry plans its budget."*
- **2** = named people with a goal. *"How a young founder built a snack brand."*
- **3** = named people plus a dramatic turn (collapse, comeback, family split, betrayal). *"Two brothers who split the family business and became rivals on the same street."*

### D11. Practical value
The viewer can use it to save money, choose better or avoid a trap.
- **0** = none.
- **1** = general awareness. *"What inflation means."*
- **2** = one clear action. *"Check this one line on your electricity bill."*
- **3** = a rupee decision they will make soon. *"Which phone plan to pick before next month's price change."*

### D12. Staying power: still wanted 1 to 2 weeks later
How long would interest in this topic last after it first comes up? You do not know the upload date, so judge the topic's own shelf life.
- **0** = a one-day shock, or a forecast that will be settled within days. *"Will the market crash tomorrow?"*
- **1** = a news reaction that fades in days unless it is reframed. *"What a minister said yesterday about fuel."*
- **2** = timeless, with a daily trigger that keeps it relevant. *"Why supermarkets put everyday basics at the back of the store."*
- **3** = tied to a scheduled peak or a running saga that people follow for weeks (a season, a festival, a big launch, an election, a budget run-up). *"How festival-season sales are planned by big retailers."*

---

## 2. Tags

Pick exactly one value for `pillar`, `route` and `vein`.

### pillar (the core of the idea)
- **P1** business stories and models: a company, brand or person's business, how it makes money, who owns it, how it grew.
- **P2** marketing and consumer psychology: tricks, pricing, ads, packaging, why people buy, how brands play with the mind.
- **P3** industry deep dives and money systems: how a whole industry or money system works (banking, tax, insurance, payments, a sports league's money, a public service's money flows, the economy).
- **P4** trending: a current news event with a money, business or economy side, where the news itself is the point (a new rule, a price change, a market event).
- **none**: not about business, money or marketing (history, science, health, self-help, motivation, crime, cinema gossip, politics with no money mechanism).
If a news event is only the hook into a P1, P2 or P3 explanation, choose that pillar and set `news_peg` = 1.

### route (where the subject sits)
- **R1** directly Tamil Nadu: the subject is Tamil Nadu or Tamil people (a TN place, company, person, film, festival, politics).
- **R2** India story with a Tamil or Indian wallet angle: an India-level subject, or a foreign subject that clearly touches Indian or Tamil buyers' money or lives.
- **R3** world story with no Indian stake.
- **none**: no place at all (universal psychology, habits, science, self-help).

### vein (what the viewer would say the video is "about")
Order of choice: if the main frame is a comparison of two or more things, use `x_vs_y`. Otherwise, if the main frame is the rise and/or fall of a company, brand, person or empire, use `rise_fall`. Otherwise pick the subject vein.
- **fmcg_food_retail**: packaged goods, food, drinks, restaurants, shops, supermarkets, everyday brands.
- **rise_fall**: the rise and/or fall of a company, brand, person or empire is the story.
- **autos**: cars, bikes, EVs, auto companies.
- **local_business_earnings**: what a small or local business earns, how to start one, franchises, shop income.
- **tech_startups**: tech companies, apps, AI, gadgets, startups.
- **x_vs_y**: a comparison is the main frame ("A vs B", "which is better").
- **money_systems**: banking, tax, insurance, investing, stock market, gold as money, loans, payments, the economy.
- **politics_policy**: elections, laws, government decisions, politicians, policy debates.
- **history_geopolitics**: history, wars, countries, international relations.
- **cinema_celebrity**: films, actors, celebrities, influencers, TV.
- **sports**: cricket, football, other sports, athletes, leagues.
- **crime_scam**: crimes, frauds, scams, investigations.
- **other**: anything else (science, health, nature, self-help, motivation, psychology, travel, books).

### flags (0 or 1 each)
- **tips_or_warning_list**: the idea is a list of tips, mistakes, warnings, dos and don'ts, or "N ways to..." advice, rather than an explanation or a story.
- **forecast**: the core question is a prediction whose answer will be known soon ("Will X cross Y?", "Will the price hit Z?").
- **policy_or_politics_debate**: the core is a debate about a policy, law, government decision, party or politician, where people take sides.
- **news_peg**: the idea is tied to a dated event (a specific news story, announcement, release, budget, season, festival, election or launch) and would feel dated a few months later.
- **pity_or_sadness**: the main feeling is pity, grief or sadness (tragedy, victims, suffering).
- **fits_in_60_seconds**: the whole answer can be told well in under 60 seconds (one fact, one trick, one reveal). Set 0 if it needs a multi-step explanation or a story.

### unclear (0 or 1)
1 if the title does not make the topic clear, so your scores are a best guess.

### note
5 to 10 words on the core idea, in plain English. Example: *"who earns from a mall parking ticket"*.

---

## 3. Output format (exact)

Return one CSV file, UTF-8, comma separated, with this header line and one row for **every** item in your batch (same item_id values, any order):

```
item_id,D1,D2,D3,D4,D5,D6,D7,D8,D9,D10,D11,D12,pillar,route,vein,tips_or_warning_list,forecast,policy_or_politics_debate,news_peg,pity_or_sadness,fits_in_60_seconds,unclear,note
```

Allowed values:
- `item_id`: copied exactly from the batch file (for example T0042).
- `D1` to `D12`: 0, 1, 2 or 3.
- `pillar`: P1, P2, P3, P4 or none.
- `route`: R1, R2, R3 or none.
- `vein`: fmcg_food_retail, rise_fall, autos, local_business_earnings, tech_startups, x_vs_y, money_systems, politics_policy, history_geopolitics, cinema_celebrity, sports, crime_scam or other.
- the 6 flags and `unclear`: 0 or 1.
- `note`: wrap it in double quotes; do not use double quotes inside it.

Example row (made up):

```
T0042,3,2,3,3,1,2,2,2,0,1,1,2,P3,R2,money_systems,0,0,0,0,0,0,0,"who earns from a mall parking ticket"
```

Before you finish, check: the row count equals the batch size, every item_id appears once, and no cell is empty.

# Plain words: how the page and the reply talk

The user and the founder are busy humans. A 10-year-old should understand every line. Claude does the hard work; the page stays short. These rules come from the repo house style (CLAUDE.md section 3) and the lead's page design (14 Nov 2026). `make_page.py` and `score_topics.py` enforce some of them in code.

## 1. The rules

- **Voice:** "we/our", talking to the NukeIt team as a teammate. Never "he/his" about the founder.
- **Indian English, short:** sentences of 15 words or less on the page. One idea per line.
- **No em or en dashes, no emojis or icons.** `make_page.py` strips them and refuses a page that still has them. Use "to" for ranges ("10 to 15 minutes").
- **Numbers in Indian words:** 6,500; 78,000; 1.2 lakh; 2.1 crore (the code's `views_words` does this). Rupees as ₹.
- **Chances as natural frequencies:** "about 6 in 10", never "63%" or "0.63" on a card. The code's `in_10` rounds to the nearest 1 in 10; under 5 in 100 it says "fewer than 1 in 20"; over 95 in 100 "nearly all".
- **Never certain.** Never "sure", "guaranteed", "will definitely", "for sure", "sure shot". `score_topics.py` refuses these words in `candidates.json`. Say "likely", "about 7 in 10 like this", "confidence: Low".
- **Every number has a source and a date.** Cards cite inline as [1], [2]; all sources sit in one numbered list at the end of the page. In `candidates.json` write `[S1]`, `[S2]`; the page renumbers them.
- **Label EVIDENCE or JUDGMENT** in the Details box (the code adds the labels per step).

## 2. Words we never put on the page, and what to say instead

| Do not say | Say |
|---|---|
| CTR, click-through rate | how many people click |
| AUC, Spearman, R squared, Brier score | "picked the better of two ideas 53 times in 100 (a coin gets 50)" |
| half-life, decay | "half the interest was gone in 2 days" |
| regression, coefficients, model weights | "the views model" |
| quantile, percentile, standard deviation | "a range", "most videos like this got between X and Y" |
| lift | "34 in 100 became big hits, against 23 in 100 overall" |
| saturation | "already many Tamil videos on this" (the verdict word can stay in Details) |
| algorithm (as a cause) | "YouTube shows it to people who stayed and liked similar videos" |
| MCA filings, filed numbers | "company filings", "numbers from company reports" |
| TIDCO | "the Tamil Nadu government's company" |
| TN, TN's | "Tamil Nadu", "Tamil Nadu's" |
| NBFC | "loan company" |
| wallet stake, D2 self-relevance | "money link to Tamil viewers", "not about our viewers' own money or life" (the page drops gate codes like "G1 fit") |
| ATP, SPH | "average ticket", "snack spend per viewer" |
| YoY, CAGR, EBITDA | "on a year", "growth a year", "profit before some costs" |
| floor, baseline, table row, day 15 is outside our tables | keep these in Details; the card says "the news is small" or nothing |

`make_page.py` prints a `WARN plain words` line when one of these sits on a card face (outside Details and Sources). Rewrite that line in `candidates.json` and score again. (Review round 2, 15 Nov 2026.)

## 2b. Stage words: say what has happened, not more

Deals, rules, price changes and launches move in stages. Our words match the stage the newest dated source gives. (claude.ai test, 15 Nov 2026: a title said "Now Owns Most of A2B" for a deal that was only agreed.)

| `value.stage` | Stage the source gives | Say | Never say |
|---|---|---|---|
| `talks` | Talks, a report, "may", "plans to" | "is in talks to buy", "plans to raise"; Careful: "Only talks so far, nothing signed [S3]" | everything in the agreed row, plus "is buying", "will buy", "will own", "agreed to" |
| `announced`, `agreed` | Announced or agreed (signed, not closed) | "is buying", "agreed to buy", "is taking control of", "agreed to pay ₹1,600 crore", "who will own A2B?", "the family that owns A2B is selling" | "now owns", "now controls", "now belongs to", "took over", "takes control", "new owner", "changes hands", "completes the deal", "after Murdoch's takeover", "acquires", "acquired", "snaps up", "grabs", "sold for", "sold to", "is now Murdoch's"; in the title and card lines also "owns", "controls", "buys", "bought", "paid", "holds 51%", "has 51%", "under Murdoch", "got A2B", "cashes out"; Tanglish "vaangitaaru", "ippo X kaila", "pudhu owner", "vithuttaanga", "Murdoch-ku poiduchu" |
| `approved` | A regulator said yes, not closed | "got approval to buy" | the same as for agreed |
| `closed` | Closed or completed (a dated source says so) | "now owns", "took over", "bought" | (fine; Careful cites the source) |
| `proposed` | A rule proposed | "plans a rule", "a draft rule", "a proposed new rule" | "new rule" (unless "proposed" or "draft" comes first), "new law", "now must", "must now" |
| `in force` | A rule in force (a dated notice) | "from 1 Nov, shops must" | (fine) |
| `not a deal` | Most ideas | (anything true) | (no stage words are checked) |

- **Set `value.stage` on every idea** in `candidates.json`. Most ideas are `not a deal`: "How Reels Took Over Tamil Cinema" or "Who Really Owns Tata?" use those words about something that is not a fresh deal.
- Put the stage in Careful with its source: "The deal is agreed, not closed; we check it has closed before we publish [S3]". For a closed deal: "The deal closed on 2 Dec 2026 [S3]".
- Indian headlines often say "sells" or "acquires" on the day a deal is only signed. Read the article body for "agreed", "will", "subject to approval" or "completed".
- **What the code checks** (`score_topics.py`):
  - A missing or unknown `value.stage` is refused.
  - On `talks`, `announced`, `agreed` or `approved` there are three tiers. (1) Phrases that are almost never honest before a deal closes ("now owns", "takes control", "new owner", "after Murdoch's takeover", the Tanglish ones) are refused in all of our lines, and "now owns" in Careful too. (2) "acquires", "snaps up", "grabs", "is now Murdoch's" and "sold for" or "sold to" are refused in the title and the card lines (angle, curiosity point, what viewers get, script scope). (3) The plain verbs ("owns", "controls", "buys", "bought", "paid", "holds 51%") are refused in the title and card lines unless the same line says the deal is still going ("is selling", "agreed to", "will", "who will", "after the deal closes"); elsewhere, and on those exempt lines, they only print a `check:` line. A line that says the deal is still pending ("after the deal closes", "not closed yet") is never refused.
  - On `talks`, "is buying", "will buy" and "agreed to" are refused too, but not after "not" or "nothing" ("nothing is agreed to yet" is fine). On `proposed`, "new rule" and "now must" are refused, but not after "proposed" or "draft".
  - On `closed`, Careful must cite a source id from the sources list. Any inline `[S#]` must be in the sources list.
  - On `not a deal` nothing is blocked, but the code prints a `check:` line when the idea's words look like a company deal ("agreed to buy", "to acquire", "acquires", "majority stake", "buys 51% of", "merger", "new owners", or a peg like "Zomato buys Blinkit"); then set the real stage and score again. Everyday buying words ("to sell insurance", "who buys gold", "customer acquisition cost", "sell the brand") do not trigger it.

## 3. Card lines (limits are checked by `score_topics.py`)

| Line | Field | Limit | Good example |
|---|---|---|---|
| Topic name | `title` | 110 characters | "Gold Fell ₹5,000. So Why Didn't Your Jewellery Bill Fall? \| In Tamil" (NukeIt's own title templates, see [channel_card.md](channel_card.md)) |
| Why it will work | `value.why_it_works` | 1 to 3 points, 90 characters each, at least one with an inline `[S#]` | "Gold is the top thing Tamil viewers ask us to explain [S2]" |
| Curiosity point | `value.curiosity_point` | 110 characters | "Gold fell ₹5,000. Then why is your bill almost the same?" (the one question a Tamil viewer would ask; Tanglish is fine) |
| What viewers get | `value.viewer_gets` | 110 characters | "Next time they buy gold, they can read the bill and ask for the wastage in rupees" |
| Enough for a long video? | `scope.script_scope` | 110 characters | "Story of one bill, line by line; 8 or more checkable numbers; our flip is the bill, not the price; 5 chapters." (the code adds "Story strength N of 21") |
| Careful | `value.careful` | 110 characters | "We never say where gold goes next, and we check wastage numbers against real bills." |
| Who profits (Details) | `value.who_profits` | 200 characters | "The jeweller's wastage and making charge, plus GST on both, sit on top of the gold price" |

The code writes "Still hot on publish day?" and "Likely views" itself, from the tables and the model. Do not write them by hand (except in NO_CODE mode, see [scoring_rubric.md](scoring_rubric.md) section 10). "Still wanted" means interest on publish day is at least a tenth of the trend's peak; the page footer says so.

The `listening` lines are short too (110 characters or less each): what was read, what was skipped and why. The page shows "read", "partly read" or "skipped" and opens to them.

## 4. Natural Tanglish

- Check wording against how Tamil people really write online (Tamil Reddit, Instagram and YouTube comments). Avoid word-for-word translations.
- Requests are typed like "X pathi video podunga" and "evlo labam"; questions like "yen ivlo vilai?".
- Keep Tamil script on the page only where it helps (a quoted comment or a search phrase). PDF tools can render Tamil script wrongly; the HTML is the master copy.

## 5. The chat reply after a run (5 short lines plus the file)

One sentence per line, about 80 words for the 5 lines. The page holds every reason, so the reply does not retell them. (The first claude.ai test, 15 Nov 2026, wrote 6 paragraphs, about 230 words: too long.)

1. "N topics to make, N maybe. N tied to news, N timeless." (or "No topic for today: <one reason>. Next dated peg: <name, date>.")
2. The top pick in one line: its title and its curiosity point.
3. Routes: which of Tamil Nadu, India to Tamil, World to Tamil had nothing, and why.
4. Listening: what was read, and what was skipped (for example "Instagram skipped: needs Apify, which is paid").
5. Where the page is saved (and that every number is in the sources list).

Then attach or link the HTML page. Keep the chat reply to these 5 lines unless the user asks for more. At most two lines may follow:
- one line only for a decision the user must make (for example, "GTA 6 was dropped, but our own GTA video did 3.9x our usual: your call");
- one log line, worded as in SKILL.md A14 (in Chat it joins the download and the import in one line).

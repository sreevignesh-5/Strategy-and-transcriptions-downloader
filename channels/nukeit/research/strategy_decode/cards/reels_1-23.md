# NukeIt Instagram reels 1 to 23: video cards (strategy decode)

Analysis of the 23 most-viewed @nuke.it._ reels, one card per reel, 12 headings each. Analysis only: nothing here is a final script.

## How to read these cards

**Sources (all inside this repo)**
- Transcripts: `channels/nukeit/transcripts/reels_68_tanglish.txt` (Whisper, written in Tanglish).
- Numbers: `channels/nukeit/data/reel_labels.tsv` (views, likes, comments, length, pillar, format, peg, repost cluster, teaser flag), `reel_stats.json` (word counts, words per second), `reel_post_times_ist.tsv` (date, weekday, IST time decoded from the shortcode), `instagram_reels_grid_2026-10-20.tsv` (pinned status), `shorts.json` (YouTube Shorts on the same topics), `video_meta.json` (long-form upload dates).
- Cross-checks: `channels/nukeit/playbook/nukeit_scripting_playbook.md` (v2) and `channels/nukeit/research/reels_channel_decode_and_trends.md` (Part A decode with web-verified news dates; Part C backdrop).
- Views are as of the 20 Oct 2026 pull.

**Timestamps are estimates.** The reel transcripts have no timing. Every `[~m:ss]` is computed as (word position in the transcript ÷ readable words) × reel length. Expect an error of about ±2 seconds. Real speech-recognition timestamps would be better; treat these as a beat map, not a cut list.

**Quote rule.** Only sentences with no `[unclear]` tag are quoted. Where a key line carries an `[unclear]` tag, it is paraphrased and marked "(paraphrased, [unclear] in line)".

**Benchmarks used for the tier**
- Raw median of all 68 reels: **12,350 views**. Median of the 47 unique scripts (best version per repost group, `reel_labels.tsv`): **21,100 views**.
- Channel median like rate: **3.11%** of views (all 68). Channel median comment rate: **0.053%** of views.
- **Tier rule used here:** *hit* = at least 2x the unique-script median (42,200 views or more); *average* = 0.5x to 2x (10,550 to 42,199); *miss* = under 0.5x. By this rule ranks 1 to 16 are hits and ranks 17 to 23 are average. No reel in the top 23 is a miss. Ranks 1 and 2 are "breakouts" (over 50x the unique median).
- Repost noise floor (from the playbook): identical reposts swing up to about 5x on their own, so only gaps over 5x between versions count as strong evidence about a script change.

**Evidence vs inference.** Each card marks claims as **EVIDENCE** (read from the files, with the number) or **INFERENCE** (my hypothesis). Language-mix percentages are rough (a hand-built word list, ±10 points). Share counts and saves are not in the data, so any statement about shares is inference.

**Posting-slot context (unique scripts, computed from the two TSVs):** 31 of the 47 unique scripts went out 16:00 to 17:59 IST (median 19.9K); 7 went out 12:00 to 15:59 (median 59.8K); 4 before noon (median 19.75K); 5 at 18:00 or later (median 23.2K). The 16:00 to 18:00 slot is the house default, not a proven advantage.

---

## Card #1: DY4a2CzPWzz, "Karex condom moat"

**1. Basics**
- Rank 1. Link: https://www.instagram.com/reel/DY4a2CzPWzz/. Title (hand label, no caption in data): Karex condom moat.
- Posted Thu 28 May 2026, 17:30 IST. Length 52 s. 133 words, 2.56 words per second (`reel_stats.json`).
- 1,700,000 views; 47,800 likes (**2.81%**); 469 comments (**0.028%**).
- Tier: **breakout hit**. 137.7x the raw median, 80.6x the unique median. Pinned in position 1 of the Reels grid.
- Same topic as a YouTube Short: 962K (playbook §7, statement title).

**2. Topic & peg**
- Subject: hidden economics of a taboo object (pillar P1); the business idea of a "moat".
- Peg label: trend-framed-timeless (the only reel with this label).
- EVIDENCE: the world's largest condom maker warned of price rises as the Iran war hit supply chains (Euronews, 22 Apr 2026, cited in the decode doc A.18). The reel was posted **36 days later**. The backdrop: the US-Iran war and Hormuz blockade since 28 Feb 2026 (decode Part C), and Modi's 10 May austerity appeal (A.18).
- INFERENCE (why Tamil viewers): the word "condom" is something a Tamil family audience does not say out loud, so it gives a giggle plus a secret. War and inflation were the national worry in May 2026, so "what survives a war" felt urgent even though the lesson is timeless.

**3. Angle**
- Flip: "The product a war cannot kill is not petrol or liquor, it is the condom, because one Malaysian company has a moat."
- Promise: you will learn which product survives every crisis, and the one word investors use for it.
- Stakes (INFERENCE): without it you miss the concept (moat) that explains which companies survive price hikes.

**4. Hook**
- [~0:00] Frame to Swetha: whether war or inflation comes, one product's demand does not drop (paraphrased, [unclear] in line).
- [~0:05] "Petrol? Illa. Alcohol? Illa. Condom? Yes."
- Hook type: **question + guess ladder** (a challenge to guess) with a taboo third rung.
- Topic stated at ~0:07 (the product); the company name lands at ~0:13.
- First pattern interrupt: "Condom? Yes." at ~0:07, the taboo answer after two "sensible" guesses.

**5. Structure (beat map)**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:05 | Crisis frame to Swetha | Opens knot 1: which product? |
| 0:05-0:08 | 3-rung ladder | Kills 2 guesses, closes knot 1 with a laugh |
| 0:08-0:13 | Follow ask: "Idha first time kelvi padureengana, marakkaama Nuke It-a follow pannikonga." | Ask with a reason, while "why?" is still open |
| 0:13-0:24 | 1 in 5 condoms made by Karex, Malaysia; Durex, Lifestyles and "200 plus products" made in its factory | Hidden maker behind famous brands |
| 0:24-0:30 | War and supply chain, so Karex raised prices | Sets up a test |
| 0:30-0:38 | "Appo customers vera supplier kitta poga maattaangala? Vaaippe illa." Then "Yen?" and the answer: nobody matches its quality | Voiced objection, closed in 2 lines |
| 0:39-0:41 | "Idhukku per dhaan moat-nu solluvaanga." | Core answer: the named idea |
| 0:41-0:52 | Buffett reference (paraphrased, [unclear] in line), then the comment homework | Authority + CTA |

- Core answer lands at ~0:39. Three sub-questions: which product, why customers can't leave, what is it called.

**6. Storytelling devices**
- Character: Swetha as the listener (skit format).
- Contrast pair: famous brand (Durex) vs unknown maker (Karex).
- Authority: Warren Buffett (the "moat" idea).
- Humour: the taboo reveal. No Tamil cinema reference.
- INFERENCE: the joke never needs to be spoken; the word itself is the joke.

**7. Research & evidence**
- Evidence types: a company fact (1 in 5 condoms worldwide), a list of client brands, a recent news event ("Recent-a nadandha global war and supply chain issue"), an investor concept.
- About 3 numbers: "5 condom-la, oru condom" (a ratio, not a percentage), "200 plus products", the price increase (no figure).
- No sourcing phrase ("report padi" is absent). Numbers are simplified into a ratio a child can picture.

**8. Retention mechanics**
- Open loops: which product (0:00), why customers stay (0:30), what it is called (implicit until 0:39).
- Self Q&A: "Yen?" at ~0:34.
- Direct address: "Idha first time kelvi padureengana" puts the viewer in the scene.
- Never more than 2 open questions at once; a new question roughly every 8 to 10 s.

**9. Persona & voice**
- Signature phrases: "Idhukku per dhaan…", "Vaaippe illa".
- Tone: the smart anna explaining to a friend; calm, slightly amused.
- Language mix (rough): about 35% English (business nouns: moat, supply chain, quality), Tamil grammar and verbs.
- Short breath-length sentences, 2.56 words per second (slower than the channel's ~2.85 average).

**10. Monetisation & CTA**
- No sponsor.
- Follow ask at ~0:08 with a reason (quoted above).
- End CTA, homework comment: "Indha maadhiri moat irukkura oru Indian company-a comment-la sollunga."
- EVIDENCE: 469 comments, but only 0.028% per view, about half the channel median (0.053%).

**11. Payoff**
- Repeatable line: "1 in 5 condoms in the world comes from one Malaysian company. That is a moat."
- Practical: look for moats in Indian companies.
- Emotional landing: amused surprise, and feeling smart for knowing a Buffett word.

**12. Why it performed**
- EVIDENCE: 80.6x the unique median; like rate 2.81% is below the channel median; comment rate is half the median.
- INFERENCE: a below-median like rate on a 1.7M reel means most viewers were non-followers who watched but did not engage, so the reach came from Instagram pushing it out (most likely shares and full watches, which are not in the data). The taboo object + a crisis mood + the guess killed by ~0:08 + a named idea gave people something to send ("did you know this?").
- **Most replicable lesson:** the three-rung ladder "[Sensible guess]? Illa. [Sensible guess]? Illa. [Taboo or absurd answer]? Yes." finished inside 8 seconds, then name the concept.

---

## Card #2: DY9aIR1PYSW, "Mens Underwear Index"

**1. Basics**
- Rank 2. https://www.instagram.com/reel/DY9aIR1PYSW/. Hand label: Mens Underwear Index.
- Posted Sat 30 May 2026, 16:00 IST (2 days after #1). 47 s. 133 words, 2.83 words per second.
- 1,100,000 views; 79,100 likes (**7.19%, the highest like rate on the channel**); 605 comments (0.055%).
- Tier: **breakout hit**, 89.1x raw median, 52.1x unique median. Pinned in position 2.
- YouTube Short "Can Men's Underwear Predict a Country's Economy?": 162K. Instagram did 6.8x YouTube (decode A.22).

**2. Topic & peg**
- Subject: a recession indicator (the Men's Underwear Index) and status spending (Conspicuous Consumption). Pillar P1.
- Peg label: timeless. INFERENCE (decode A.18 agrees): it rode the same May 2026 recession and inflation mood as #1, two days later.
- INFERENCE (why Tamil viewers): every Tamil man knows the friend who wears a torn "jatti" but buys a costly phone. It is self-recognition plus mild embarrassment, and it is about young men, the core audience.

**3. Angle**
- Flip: "Men not buying a 400-rupee underwear is not stinginess, it is an economic indicator, and their phone spending is status buying."
- Promise: a fancy name for something you already do.
- Stakes (INFERENCE): you are the example; skipping means not knowing what your own habit says about the economy.

**4. Hook**
- [~0:00] "Swetha, pasanga 5000 koduthu kooda oru shoe vaanguvaanga, aana 400 koduthu oru jatti vaanga maattaanga."
- [~0:05] "Yen theriyuma? Kanjathanamaa?"
- [~0:07] "Illa, idhukku per dhaan Men's Underwear Index."
- Hook type: **two contrasting numbers + question + guess killed** (the guess "stinginess" is said and rejected).
- Topic named at ~0:07. First pattern interrupt: the word "jatti" at ~0:04, then "Kanjathanamaa?".

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:05 | 5000 shoe vs 400 underwear | Self-recognition |
| 0:05-0:09 | Decoy killed, concept named | Knot 1 closes at ~0:07 |
| 0:09-0:16 | "Idhoda logic rombave simple." In a crisis, men cut underwear first | Mechanism |
| 0:16-0:21 | "Yen?" Because it is worn inside and nobody sees it (paraphrased, [unclear] in line) | Self Q&A |
| 0:21-0:22 | "Indiya-laye idhellaam nadakkudhaa? Yes!" | Local check |
| 0:22-0:36 | "Aana pasanga eppadi phone, shoe, party-kku mattum selavu panraanga?" Status spending | Knot 3 |
| 0:36-0:38 | "Idhukku per dhaan Conspicuous Consumption." | Second named idea |
| 0:38-0:44 | Roast-a-friend share | CTA |
| 0:44-0:47 | Closing joke ([unclear], not quoted) | Laugh |

- Core answer at ~0:07 (very early), then three mini-knots. Two named concepts.

**6. Storytelling devices**
- Character: Swetha as the listener; "pasanga" (the boys) as the comic characters.
- Contrast pair: 5000 shoe vs 400 underwear; inside (unseen) vs outside (phone, watch, status).
- Humour: self-roast of Tamil men; the ending roast.
- No cinema reference; no historical story.

**7. Research & evidence**
- No source named. The index is stated as fact; its origin (often credited to Alan Greenspan) is not mentioned (INFERENCE about origin).
- 3 distinct numbers: 5000, 400, 100.
- Evidence type: concept + common observation. No data.

**8. Retention mechanics**
- Three mini-knots in 47 s: why, does it happen in India, then why phones.
- Rhetorical questions: "Yen theriyuma?", "Yen?", "Indiya-laye idhellaam nadakkudhaa?", "How much?".
- A new question about every 5 to 7 s.

**9. Persona & voice**
- Phrases: "Idhoda logic rombave simple", "Idhukku per dhaan", "Adhu dhaan pasanga".
- Tone: teasing friend. Energy high, playful.
- Language mix (rough): about 29% English. 2.83 words per second.

**10. Monetisation & CTA**
- No sponsor. No follow ask.
- End: "ore underwear use panra, illa use-e pannaadha andha friend-ukku indha reel-a share pannunga" at ~0:39.
- EVIDENCE: 605 comments (0.055%, at the median). Share count not available.

**11. Payoff**
- Repeatable: "When a recession comes, men stop buying underwear first. It is called the Men's Underwear Index."
- Practical: none; it is a party fact.
- Emotional: laughing at yourself and your friend.

**12. Why it performed**
- EVIDENCE: 7.19% like rate (best on channel) on 1.1M views; 6.8x its YouTube Short.
- INFERENCE: the hook is about the viewer's own body and wallet, the decoy is the exact thought in their head, and the share line names a real friend. Instagram rewards "send this to X" content more than YouTube's search-style titles.
- **Most replicable lesson:** put the viewer's private, slightly embarrassing habit in line 1 as a price contrast, kill the obvious explanation, and give the habit a grand English name within 8 seconds.

---

## Card #3: DZxALKivVOH, "Rich buy ugly paintings = tax"

**1. Basics**
- Rank 3. https://www.instagram.com/reel/DZxALKivVOH/.
- Posted Fri 19 Jun 2026, 16:53 IST. 46 s. 136 words, 2.96 words per second.
- 198,000 views; 4,397 likes (2.22%); 9 comments (**0.005%, among the lowest on the channel**).
- Tier: **hit**, 16.0x raw, 9.4x unique median.
- YouTube Short "Why Rich People Buy Expensive Paintings": 933K (4.7x the reel).

**2. Topic & peg**
- Subject: art as a tax shelter. Pillar P2 (your money and the system). Peg: timeless.
- INFERENCE (Tamil audience): "panakkaaranga" (the rich) and their tricks is a universal curiosity; an ugly painting selling for crores is visual outrage.

**3. Angle**
- Flip: "The rich do not buy ugly paintings for taste, they buy them to escape tax."
- Promise: a secret of how the rich move money.
- Stakes (INFERENCE): you keep paying tax while the rich use a trick you didn't know.

**4. Hook**
- [~0:00] "Swetha, indha maadhiri kevalama irukkura paintings-a, yen panakkaaranga vaangraanganu theriyuma?"
- [~0:04] "Theriyum." (Swetha says she knows, reversing her usual role.)
- [~0:04] "Actually, idha panradhe, tax vari-la irundhu thappikkiradhukkaga thaan."
- Hook type: **pointing hook + question** ("indha maadhiri" implies an ugly painting on screen; INFERENCE).
- Topic answer at ~0:05 (tax). First pattern interrupt: Swetha's "Theriyum." at ~0:04.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:04 | Point at an ugly painting, ask why the rich buy it | Knot 1 |
| 0:04-0:07 | "Actually… tax" | Knot 1 closes fast |
| 0:07-0:20 | Example 1: carry 50 lakh cash, you get caught at the airport; as a painting you don't (partly [unclear]) | Mechanism via a hypothetical |
| 0:19-0:21 | "Adhukkulla irukkum irukkum tax-e kidaiyaadhu." | Mini payoff |
| 0:21-0:31 | Example 2: buy in the US for 1 crore, years later a report values it at 50 crore | Number jump |
| 0:31-0:40 | Donate to a museum, 50 crore comes off taxable income | Core payoff |
| 0:40-0:46 | Not possible in India under section 80G; reason in the description | Description pointer |

- Two examples, one jump (1 crore to 50 crore). Core payoff at ~0:31.

**6. Storytelling devices**
- Swetha skit, with a role reversal ("Theriyum").
- Hypothetical starring "you": "oru 50 lakhs cash-a eduthuttu poraanganu vechukonga".
- Contrast pair: cash (caught) vs painting (not caught); 1 crore vs 50 crore.
- No cinema reference; no humour beyond the outrage.

**7. Research & evidence**
- Evidence types: a legal rule (US museum donation deduction; India's section 80G), hypotheticals.
- Sourcing phrase: "government rules padi".
- About 4 numbers: 50 lakh, 1 crore, 50 crore, 80G. Numbers are round and easy.
- INFERENCE: the US claim is broadly right (donors can deduct appraised value), but the reel gives no source and the airport-smuggling example is closer to money laundering than tax.

**8. Retention mechanics**
- The answer comes early; retention then rides on "how?" and the 50x jump.
- "For example" signposts a new mini-story at ~0:07 and ~0:21.
- The India loop is left open and sent to the description.

**9. Persona & voice**
- Phrases: "Actually,", "vechukonga", "For example".
- Tone: insider revealing a trick.
- Language mix (rough): about 33% English. 2.96 words per second.

**10. Monetisation & CTA**
- No sponsor, no follow ask.
- End: "adhu yen-nu description-la mention pannirukken check pannikonga".
- EVIDENCE: 9 comments (0.005%). The playbook links description pointers to the lowest comment rates (#3, #6, #14).

**11. Payoff**
- Repeatable: "Rich people buy a painting for 1 crore, get it valued at 50 crore, donate it, and cut 50 crore from their taxable income."
- Practical: none for India (explicitly not possible here).
- Emotional: outrage and "now I know their secret".

**12. Why it performed**
- EVIDENCE: 198K reach with almost no comments; the Short did 933K.
- INFERENCE: the absurd visual (an ugly painting) plus "the rich are cheating" is a strong stop-scroll; the 50x number is easy to repeat. Comments died because the India answer was sent away.
- **Most replicable lesson:** "secret of the rich" frame with an odd object on screen and one 50x number; but if you want comments, close the India loop on screen instead of sending it to the description.

---

## Card #4: DeUQF_4inOe, "Bank 3% rapid-fire A"

**1. Basics**
- Rank 4. https://www.instagram.com/reel/DeUQF_4inOe/.
- Posted Sat 10 Oct 2026, 19:31 IST. 41 s. 65 readable words, **15 [unclear] marks** (the most in the top 23).
- 167,000 views; 3,961 likes (2.37%); 101 comments (0.060%).
- Tier: **hit**, 13.5x raw, 7.9x unique median.
- Not on the Reels grid on 20 Oct (README: ranks 4 and 21 are missing). INFERENCE: it may have been a Trial Reel or hidden from the grid.

**2. Topic & peg**
- Subject: fractional-reserve banking ("your account only holds 3%"). Pillar P2. Format: rapid-fire (interrogation loop).
- Peg: LF-peg. EVIDENCE: the Banks long-form ("The Truth About Banks Nobody Explains") was uploaded **the same day**, 10 Oct 2026 (`video_meta.json`); it had 12,843 views at the pull.
- INFERENCE (Tamil audience): everyone has a bank account and fears losing savings; a backdrop of a rate hike (repo raised 7 Oct, decode Part C) made bank topics live.

**3. Angle**
- Flip: "The money in your account is not in your account; the bank keeps 3% and the rest is lent out."
- Promise: what the bank really does with your money; full answer in the long-form.
- Stakes: your own savings.

**4. Hook**
- The repeated question about how much is in "your" account (the noun is [unclear] in this cut; the clean version is #10). Rejected answers include "Kidaiyaadhu."
- Hook type: **challenge loop** (the same question asked again and again, every answer rejected).
- Topic (3%) lands at ~0:21. First pattern interrupt: the first "Kidaiyaadhu." at ~0:12.

**5. Structure**
- Same script as #10 (see Card #10 for the full beat map). Readable differences: one rejected answer is 2200 here vs 120 in #10. 15 [unclear] marks suggest music or overlapping voices on this cut (INFERENCE).
- CTA: "So full video kaana link venumna NUKE-nu comment pannunga." at ~0:35.

**6 to 9.** As #10 (same words, same voice). Readable numbers here: 1000, 2000, 2200, 4000, 400, 3%, 97%.

**10. Monetisation & CTA**
- No sponsor. Keyword gate "NUKE" for a DM link to the long-form.
- EVIDENCE: 101 comments (0.060%). #4 + #10 together: 277K views and 227 comments, yet the long-form had 12.8K views at the pull (playbook §6C). The gate drives comments, not long-form views.

**11. Payoff**
- Repeatable: "Only 3% of your money is in your account; 97% is lent out."
- Emotional: unease about the bank.

**12. Why it performed**
- EVIDENCE: 167K, the best of 6 Bank-cluster reels (others 110K, 7.3K, 6.5K, 3.5K, 3.3K).
- INFERENCE: the loop format itself (repetition plus rejection) holds attention even when the words are hard to hear; the stake is the viewer's own balance.
- **Most replicable lesson:** for a fear fact about the viewer's money, ask the same personal question 5 to 7 times, reject every answer, then break the loop with a punchline and the number.

---

## Card #5: Da5EEuBvBtG, "Taller than parents NFHS"

**1. Basics**
- Rank 5. https://www.instagram.com/reel/Da5EEuBvBtG/.
- Posted Fri 17 Jul 2026, 16:33 IST. 43 s. 161 words, **3.74 words per second (the fastest in the top 23)**.
- 131,000 views; 5,239 likes (4.00%); 40 comments (0.031%).
- Tier: **hit**, 10.6x raw, 6.2x unique median.
- YouTube Short "Are You Taller Than Your Parents? The Reason Behind It": 48K. Instagram did 2.7x YouTube.

**2. Topic & peg**
- Subject: child nutrition and height as a development signal. Pillar P3. Format: solo narrator.
- Peg label: data-peg (NFHS). The reel says the NFHS survey "ippo" (now) came out.
- INFERENCE (fact flag): the "1.1 cm shorter, men aged 15 to 25" figure matches a 2021 study comparing NFHS-3 and NFHS-4, so the data is not new; decode A.19 also calls it "an old NFHS-based study". The line tying it to people born in 2001 does not match a 15 to 25 cohort in NFHS-4 (born about 1990 to 2001). Check before reuse.
- INFERENCE (Tamil audience): every family compares a son's height with his father's; it turns statistics into a dinner-table check.

**3. Angle**
- Flip: "Your height is not only your genes; it shows how well your parents fed you in your first 1000 days."
- Promise: you can judge a country's development from your own height.
- Stakes: your own body, and your parents' sacrifice.

**4. Hook**
- [~0:00] "Namma parents-a vida namma height adhigama irundhaale, indha country develop aagirukka illaiya-nu easy-ya sollidalaam."
- [~0:04] "Unga gene, unga maximum height mattum mattum thaan decide pannum." [~0:08] "Like a ceiling."
- Hook type: **self-check** (the viewer compares themselves before line 1 ends).
- Topic stated in line 1. First pattern interrupt: the analogy "Like a ceiling." at ~0:08.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:04 | Self-check claim | Viewer tests themselves |
| 0:04-0:11 | Genes set the ceiling; do you touch it? | Analogy |
| 0:11-0:14 | "Neenga porandha first 1000 days-la thaan theriyum." | Knot: what happens in 1000 days |
| 0:14-0:24 | Poor nutrition: the body protects heart, lungs, brain, and cuts leg growth (paraphrased, [unclear] in line) | Mechanism |
| 0:24-0:32 | NFHS: men 15 to 25 are 1.1 cm shorter | Data twist |
| 0:32-0:35 | "Idha pathi full information-a comment-la pin pannirukken" | Pointer |
| 0:35-0:40 | If you are taller, your parents cared for you more than they were cared for | Emotional reframe |
| 0:40-0:43 | "So indha video-va unga appa amma-ku share pannunga." | CTA |

- Core answer at ~0:24 (data) and ~0:35 (meaning).

**6. Storytelling devices**
- Analogy: genes as a "ceiling".
- Body as a decision-maker that sacrifices leg growth to save organs (personification).
- Emotional contrast: what your parents got vs what they gave you.
- No cinema reference.

**7. Research & evidence**
- Evidence: government survey ("NFHS survey padi"), a biology mechanism (first 1000 days).
- About 4 numbers: 1000 days, 15 to 25, 1.1 cm, 2001.
- Sourcing language: "NFHS survey padi".

**8. Retention mechanics**
- Self-check keeps the viewer personally involved; "Aana" turn at ~0:09.
- The "shorter" twist at ~0:24 reverses the hopeful opening.
- Pinned-comment pointer gives a second place to engage.

**9. Persona & voice**
- Tone: caring teacher, then emotional.
- Language mix (rough): about 34% English. Fast delivery (3.74 words per second).

**10. Monetisation & CTA**
- No sponsor. Share to parents. Pinned-comment pointer.
- EVIDENCE: 40 comments (0.031%); 4.00% likes (above median).

**11. Payoff**
- Repeatable: "If you are taller than your parents, they fed you better than they were fed."
- Emotional landing: gratitude to parents.

**12. Why it performed**
- EVIDENCE: 131K; above-median like rate; IG 2.7x YouTube.
- INFERENCE: the hook is a body self-check, and the ending converts data into a feeling and a natural share target (parents), which suits Instagram.
- **Most replicable lesson:** end a data reel on an emotional reframe that names who to send it to ("unga appa amma-ku share pannunga").

---

## Card #6: DZPJ_mOOOXf, "Cheapest city dream car Pondy"

**1. Basics**
- Rank 6. https://www.instagram.com/reel/DZPJ_mOOOXf/.
- Posted Sat 6 Jun 2026, 13:25 IST. **28 s (shortest hit)**. 80 words, 2.86 words per second.
- 122,000 views; 2,193 likes (1.80%); 7 comments (0.006%).
- Tier: **hit**, 9.9x raw, 5.8x unique median.
- YouTube Short "The Cheapest City in India to Buy a Car": 333K.

**2. Topic & peg**
- Subject: on-road car price differences by state (road tax). Pillar P2. Peg: timeless.
- INFERENCE (Tamil audience): Pondicherry sits next to Tamil Nadu and the "Pondy registration" hack is street knowledge; a dream car is aspirational.

**3. Angle**
- Flip: "The cheapest place to buy your dream car is not a metro, it is Pondy."
- Promise: save about 3 lakh on a car.
- Stakes: overpaying lakhs on your biggest purchase.

**4. Hook**
- [~0:00] "Swetha, ennoda dream car naan vaanga poren." [~0:02] "Enga vaanga pora?"
- City ladder: Bangalore 23.08 lakhs, Chennai 23.27 lakhs, Hyderabad 23.08, Mumbai 22.77.
- [~0:13] "Sari, appo enga thaan cheap-aa?" [~0:15] "Pondy plate-la thaan."
- Hook type: **price ladder (guess ladder with numbers)**. Topic (Pondy) at ~0:15.
- First pattern interrupt: "Aiyaiyo! Magane!" at ~0:18 (a comic voice; INFERENCE: a parent-style scold).

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:03 | Dream car plan | Aspiration |
| 0:03-0:13 | 4-city ladder with precise decimals | Builds the question |
| 0:13-0:17 | "enga thaan cheap-aa?" then Pondy, "20 point something" | Reveal |
| 0:17-0:20 | "Number plate-la maattikka maatten Aiyaiyo! Magane!" | Comic beat |
| 0:20-0:28 | "Sari yen indha price difference?" Reason in description | Pointer |

**6. Storytelling devices**
- Skit with Swetha; a comic third voice.
- Contrast: four near-identical metro prices vs Pondy.
- Humour: the scold line.

**7. Research & evidence**
- 5 precise numbers (23.08, 23.27, 23.08, 22.77, "20 point something"). Precise decimals add credibility (playbook §3).
- No source named; the mechanism (road tax) is withheld.

**8. Retention mechanics**
- The ladder is the open loop; "Sari, appo…" sets the rhythm every 2 s.
- The "why" loop is left open on purpose.

**9. Persona & voice**
- Tone: playful buddy. Language mix (rough): about 33% English. Very short lines.

**10. Monetisation & CTA**
- No sponsor. End: "Adhukkaana reason thaan description-la mention pannirukken, po poi check pannikko".
- EVIDENCE: 7 comments (0.006%).

**11. Payoff**
- Repeatable: "The same car is about 3 lakh cheaper on a Pondy plate."
- Practical: a hack (with the joke that you might get caught).

**12. Why it performed**
- EVIDENCE: 122K at 28 s; low like and comment rates.
- INFERENCE: high completion (very short) plus a money hack people want to save or send to a friend planning a car. The withheld "why" cut comments.
- **Most replicable lesson:** a 4-step price ladder with precise decimals that ends at a local, slightly cheeky answer; keep it under 30 s.

---

## Card #7: DeEbQVWDbiI, "TOTO toilet AI winner (quiz)"

**1. Basics**
- Rank 7. https://www.instagram.com/reel/DeEbQVWDbiI/.
- Posted Sun 4 Oct 2026, 16:01 IST. **76 s**. 202 words, 2.66 words per second.
- 119,000 views; 2,384 likes (2.00%); 13 comments (0.011%).
- Tier: **hit**, 9.6x raw, 5.6x unique median. Best of the 4-version TOTO cluster (see the A/B section).
- YouTube Short "The AI Boom's Secret Winner Is a Toilet Company": 97K.

**2. Topic & peg**
- Subject: a toilet maker profiting from AI chips (electrostatic chucks). Pillar P1. Format: quiz.
- Peg label: trend. EVIDENCE: MarketWatch, 2 May 2026, "How this Japanese toilet maker became an unlikely AI winner" (decode A.20); decode says TOTO news ran in Jan and May 2026. This reel came about **155 days** after the May article, so it is a late peg that behaved like an evergreen.
- INFERENCE (Tamil audience): AI is the hot word; a toilet is the opposite of high-tech, and toilet jokes are universal.

**3. Angle**
- Flip: "The biggest AI winner is not NVIDIA, it is a toilet company."
- Promise: how a toilet maker earns from AI.
- Stakes: you think you know who wins from AI; you are wrong.

**4. Hook**
- [~0:00] "Indha 3 company-la endha company AI-naala niraiya sambaadhichirukkaanga?" (3 logos on screen; INFERENCE from "Indha 3 company").
- [~0:03] "NVIDIA-vaa?" "Illa, oru toilet company." [~0:05] "Toilet company-aa?"
- Hook type: **visible multiple-choice quiz + guess killed + disbelief echo**.
- Answer at ~0:03. First pattern interrupt: "oru toilet company" at ~0:04.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:06 | Quiz, decoy, toilet answer, echo | Knot 1 closes; "how?" opens |
| 0:06-0:12 | "Adhukku munnaadi…" subscribe ask | Delay device inside open knot |
| 0:12-0:19 | TOTO: toilet ceramics, about 100 years (paraphrased, [unclear] in line) | Who |
| 0:19-0:31 | Chips need a wafer: "Namma chinna vayasula use panna CD maadhiriye irukkum." It must not move | Analogy + problem |
| 0:31-0:34 | "Inga dhaan TOTO company ulla varaanga." | Re-hook 1 (hero's entry) |
| 0:34-0:47 | Electrostatic chuck holds the wafer "oru magnet maadhiri" | Mechanism + analogy 2 |
| 0:47-0:50 | "Aana inga dhaan innoru vishayame irukku." | Re-hook 2 |
| 0:50-0:56 | Chuck is 9% of sales but 51% of profit | Core payoff (number twist) |
| 0:56-1:05 | Toilet company beats tech companies in the AI era | Restated thesis |
| 1:05-1:16 | Toilet-scrolling friend share + "Machaa…" line | Callback CTA |

**6. Storytelling devices**
- Two everyday analogies: the wafer is like a childhood CD; the chuck holds like a magnet.
- Contrast: AI vs toilet; 9% of sales vs 51% of profit.
- Callback humour: "Eppo paathaalum toilet-la okkaandhu reel scroll pannittu irukkaan-la".
- No cinema reference.

**7. Research & evidence**
- Evidence: company segment data (9% of sales, 51% of profit), a technology explanation.
- About 4 numbers: 3 companies, 100 years, 9%, 51%.
- No sourcing phrase. Fact flag (playbook Appendix C): it says "electrostatic" then "electromagnetic"; the correct term is electrostatic.

**8. Retention mechanics**
- Two explicit re-hooks at ~0:31 and ~0:47 keep a 76 s reel alive.
- Echo line "Toilet company-aa?" voices the viewer's disbelief.
- A new knot about every 10 to 15 s.

**9. Persona & voice**
- Phrases: "Inga dhaan… ulla varaanga", "Aana inga dhaan innoru vishayame irukku".
- Tone: explainer friend with a joke at the end. Language mix (rough): about 40% English (tech words).

**10. Monetisation & CTA**
- No sponsor. Subscribe ask at ~0:06 with the new tagline "marketing, business & AI related content".
- End: toilet-scrolling friend share. EVIDENCE: 13 comments (0.011%).

**11. Payoff**
- Repeatable: "A toilet company makes 51% of its profit from an AI chip part that is only 9% of its sales."
- Emotional: surprise plus a toilet joke to send.

**12. Why it performed**
- EVIDENCE: 119K vs 28.4K, 1.7K and 1.3K for the other three versions of the same body.
- INFERENCE: the quiz with a killed NVIDIA guess wins the first 6 s; two re-hooks hold a long reel; the share line is a roast.
- **Most replicable lesson:** "Which of these 3 earned most from [hot trend]? [Obvious giant]-aa? Illa, oru [lowly object] company." Then add a re-hook every ~15 s if you go past 60 s.

---

## Card #8: DZjVXu_v6ui, "Top10 burnout jobs"

**1. Basics**
- Rank 8. https://www.instagram.com/reel/DZjVXu_v6ui/.
- Posted **Sun 14 Jun 2026, 09:29 IST (a morning post)**. 45 s. 124 words, 2.76 words per second.
- 118,000 views; 3,705 likes (3.14%); 93 comments (**0.079%**, above median).
- Tier: **hit**, 9.6x raw, 5.6x unique median.
- YouTube Short "83% of People in This Job Are Burned Out": 182K (a different headline number from the reel's 59%).

**2. Topic & peg**
- Subject: job burnout ranking. Pillar P3. Format: countdown. Peg: timeless.
- INFERENCE: the McKinsey figure (India top in burnout, 59%) matches a 2023 McKinsey Health Institute survey, so the data was old but the feeling is permanent.
- INFERENCE (Tamil audience): Chennai and Coimbatore have huge IT, BPO, banking and CA workforces; every viewer has a job to check.

**3. Angle**
- Thesis: "India is the world's number 1 burnout country, and your job is probably on this list."
- Promise: find where your job ranks; #1 held to the end.
- Stakes: your own job and health.

**4. Hook**
- [~0:00] Top 10 burnout jobs announced (paraphrased, [unclear] in line).
- [~0:03] "Ippo naan solradhula unga job irukkaa-nu, comment-la sollunga"
- [~0:07] "McKinsey report padi, India thaan world-oda number 1 burnout country-a irukku."
- Hook type: **self-check countdown + shock statistic**, with the comment ask inside the hook.
- First pattern interrupt: the personal aside at ~0:31.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:07 | List promise + self-ID comment ask | Built-in open loop |
| 0:07-0:15 | McKinsey: India #1; 59% in extreme stress | Authority |
| 0:15-0:24 | #10 journalist, #9 teacher, #8 BPO, #7 sales and marketing, #6 startup founders | Rapid ranks |
| 0:24-0:28 | 62% of founders in severe burnout | Mini stat |
| 0:28-0:34 | #5 CA and Big 4 auditors + the narrator says he did this job for 4.5 years (paraphrased, [unclear] in line) | Personal confession |
| 0:34-0:39 | #4 police, #3 doctors, #2 banking and investments | Escalation |
| 0:39-0:45 | "Number 1-la, yaar thaan irukkaanga?" then IT and software engineers | Suspense line + reveal |

**6. Storytelling devices**
- Personal confession (credibility and warmth).
- No analogies; the list is the story.
- Identity payoff (INFERENCE): #1 is probably the largest white-collar group in the audience.

**7. Research & evidence**
- Evidence: a consulting report ("McKinsey report padi"), two percentages (59%, 62%).
- About 3 real statistics plus 10 ranks. The 62% founder figure has no source.

**8. Retention mechanics**
- The countdown is an open loop to the last 5 s.
- A new rank every ~2 to 3 s.
- Suspense line before #1.

**9. Persona & voice**
- Tone: colleague who has been there. Language mix (rough): about 58% English (job titles).

**10. Monetisation & CTA**
- No sponsor. Comment ask at ~0:03. No ending CTA (ends on the #1 reveal).
- EVIDENCE: 93 comments (0.079%).

**11. Payoff**
- Repeatable: "IT engineers are number 1 in burnout in India."
- Emotional: being seen ("that's me").

**12. Why it performed**
- EVIDENCE: 118K despite a morning slot (09:29).
- INFERENCE: each rank is a self-check, so viewers wait for their job; the #1 is the audience's biggest group, so the end lands for the most people; comments are people naming their job.
- **Most replicable lesson:** a countdown only works when each rank is an identity and #1 is your largest audience group; put "is your job here? comment" in the first 5 s.

---

## Card #9: DbF3fpQPQ6X, "Thalapathy Hindi market"

**1. Basics**
- Rank 9. https://www.instagram.com/reel/DbF3fpQPQ6X/.
- Posted Wed 22 Jul 2026, 15:53 IST. 39 s. Only **28 readable words** (0.72 words per second), so most of the reel is film clips, music or unreadable speech.
- 112,000 views; 5,014 likes (**4.48%**); 9 comments (0.008%).
- Tier: **hit**, 9.1x raw, 5.3x unique median. Format: lfclip (a clip from a NukeIt long-form). Teaser flag = 1.

**2. Topic & peg**
- Subject: why a Vijay film needs the Hindi market to reach 1000 crore. Pillar P6 (cinema economics).
- EVIDENCE: posted **1 day before Jana Nayagan's 23 Jul release** (release date web-verified in decode A.5). The Jana Nayagan long-form was uploaded 21 Jul 2026 (`video_meta.json`, 8,354 views at the pull). Decode Part C: Vijay has been Tamil Nadu Chief Minister since 10 May 2026, and Jana Nayagan is billed as his farewell film.
- INFERENCE (Tamil audience): release eve of the last film of a star who is now CM is peak fandom.

**3. Angle**
- Thesis (readable part): a Thalapathy film working only in one state is not enough; the Hindi market decides 1000 crore.
- Promise and stakes: whether "our" star's last film can hit the 1000-crore mark.

**4. Hook**
- The opening is unreadable ([unclear]). Hook type: **fandom + clip** (INFERENCE from format label).
- Readable line (position in reel unknown): "Thalapathy-oda movie verum state-la mattum work aana podhaadhu".
- The 1000-crore and Hindi-market line is paraphrased ([unclear] in line).

**5. Structure**
- Cannot be mapped. 28 words over 39 s means roughly 10 to 15 s of speech; the rest is visuals (INFERENCE).

**6. Storytelling devices**
- Star and fandom; box-office as the unit of scale. Nothing else readable.

**7. Research & evidence**
- One number readable (1000 kodi). Market logic (state vs national) only.

**8. Retention mechanics**
- INFERENCE: carried by film footage and the release-eve curiosity, not by script knots.

**9. Persona & voice**
- Too little speech to judge. "Thalapathy" (fan name) rather than "Vijay".

**10. Monetisation & CTA**
- No sponsor. No readable CTA. EVIDENCE: 9 comments (0.008%).

**11. Payoff**
- Repeatable: "To cross 1000 crore, a Vijay film must work in the Hindi market."

**12. Why it performed**
- EVIDENCE: 112K and the second-highest like rate in the top 10 (4.48%), with almost no words.
- INFERENCE: timing (release eve, farewell film, CM star) plus film visuals did the work. This is a low-confidence card; do not use it as a script template (playbook Appendix D also marks #9 as undecodable).
- **Most replicable lesson:** post star-economics content in the 24 to 48 hours before a big Tamil release; the peg can carry a reel even with a thin script.

---

## Card #10: DeVzpMBjIRS, "Bank 3% rapid-fire B"

**1. Basics**
- Rank 10. https://www.instagram.com/reel/DeVzpMBjIRS/.
- Posted **Sun 11 Oct 2026, 10:01 IST** (14.5 hours after #4). 41 s. 97 words, 2.37 words per second. 0 [unclear] marks.
- 110,000 views; 1,498 likes (**1.36%, the lowest like rate in the top 23**); 126 comments (**0.115%**).
- Tier: **hit**, 8.9x raw, 5.2x unique median. Repost flag 1 (Bank cluster, not the best version).

**2. Topic & peg**
- Same as #4: fractional reserve; LF-peg (Banks long-form uploaded 10 Oct).

**3. Angle**
- "Your account holds a digital number, not your money; only 3% is there."

**4. Hook**
- [~0:00] "Un bank account-la evvalavu irukku?" answered "1000."
- The question repeats 7 times. Answers: 1000, 2000 ("Illa."), 120 ("Kidaiyaadhu."), 4000 ("Kidaiyaadhu."), 400, then two unanswered repeats.
- [~0:21] "Account dhaan irukku." (the loop-breaking punchline)
- Hook type: **challenge loop / interrogation**. Topic (3%) at ~0:23.
- First pattern interrupt: "Illa." at ~0:05; the big one is "Account dhaan irukku." at ~0:21.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:21 | 7 repeats of the question, answers rejected | Tension through repetition |
| 0:21-0:23 | "Account dhaan irukku." | Punchline (you only have the account) |
| 0:23-0:34 | "Actually unga ellaaroda bank account-laiyum verum 3% amount dhaan irukku" + 97% lent or invested | Core answer |
| 0:34-0:37 | "Unga account-la irukkradhu verum oru digital number." "Ippadiye?" | Fear landing |
| 0:37-0:41 | "So, full video-kaana link venumna, NUKE-nu comment pannunga." | Keyword gate |

**6. Storytelling devices**
- Interrogation scene (INFERENCE: two voices or one actor and a voice-over).
- Contrast: 3% vs 97%.
- Humour: the broke-joke answers (120, 400) and "Account dhaan irukku".

**7. Research & evidence**
- One mechanism, 2 key numbers (3%, 97%). No source phrase.
- INFERENCE (fact flag): 3% looks like India's cash reserve ratio, but "your account only has 3%" overstates it; deposits remain the bank's liability to you, and banks also hold other reserves. A "don't panic" line (the long-form has one) is missing here.

**8. Retention mechanics**
- The repetition itself is the open loop; the viewer waits for the "right" answer.
- "Actually," is the flip word.

**9. Persona & voice**
- Tone: provocateur. Language mix (rough): about 43% English. Short, punchy lines.

**10. Monetisation & CTA**
- No sponsor. NUKE keyword gate. EVIDENCE: 126 comments (0.115%, about 2x the median).

**11. Payoff**
- Repeatable: "Only 3% of your bank balance is actually there; the rest is lent out."
- Emotional: unease (which may explain the low like rate; INFERENCE: people do not "like" a scary fact).

**12. Why it performed**
- EVIDENCE: 110K and 167K for two near-identical cuts posted 14.5 hours apart (1.5x gap, inside the noise floor); 6.5K and 3.3K to 7.3K for other Bank formats.
- INFERENCE: the loop format, not the time slot, carried it (this one was a 10:01 morning post).
- **Most replicable lesson:** the interrogation loop: 5 to 7 rejected answers, a punchline that breaks the loop, then one fear number and a keyword gate.

---

## Card #11: DY_8zG-Pb4u, "RBI plastic notes"

**1. Basics**
- Rank 11. https://www.instagram.com/reel/DY_8zG-Pb4u/.
- Posted Sun 31 May 2026, 15:41 IST. 43 s. 123 words, 2.86 words per second.
- 84,400 views; 2,590 likes (3.07%); 5 comments (0.006%).
- Tier: **hit**, 6.8x raw, 4.0x unique median.
- YouTube Short "Why Is RBI Replacing Paper Notes?": **742K** (the reel got 0.11x of it).

**2. Topic & peg**
- Subject: RBI moving from paper to plastic notes. Pillar P2. Peg: trend.
- EVIDENCE: decode A.19 says the peg is RBI annual-report data (soiled notes destroyed, printing cost).
- INFERENCE: RBI's annual report usually comes out at the end of May, so the reel likely went out within a few days of it. Not verified in the files.
- INFERENCE (Tamil audience): cash is in everyone's pocket; Tamil Nadu heat makes "will plastic melt?" a local joke.

**3. Angle**
- "The notes in your pocket are about to turn plastic, and paper notes cost RBI thousands of crores."
- Stakes: your own money is changing.

**4. Hook**
- [~0:00] "Swetha, indha notes ellaame plastic-aa maara pogudhu."
- [~0:03] "Yes, RBI vandhu paper note-la irundhu plastic notes-ku change aaga poraanga."
- Hook type: **news flash about something in your pocket** (skit).
- Topic in line 1. First pattern interrupt: Swetha's reaction (unreadable) at ~0:02, then "First, 10 rooba, 20 rooba note vechu test panna poraanga." at ~0:07.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:07 | News flash + confirmation | Topic |
| 0:07-0:11 | Test with 10 and 20 rupee notes | Detail |
| 0:11-0:16 | "Edhukku thideernu plastic kekkura?" Paper tears and ages | Voiced objection |
| 0:16-0:25 | 23.8 billion soiled notes destroyed; 6372 crore to reprint | Data |
| 0:25-0:31 | "Actually, paper-a vida plastic 3-4 times durable-aa irukkum"; tried in 2012 | Mechanism + history |
| 0:31-0:37 | Stopped for fear the heat would melt them | Local joke |
| 0:37-0:43 | Puzzle CTA | Comment ask |

**6. Storytelling devices**
- Skit with Swetha. Local humour: "namma ooru-la adikkira veyilukku bayandhu urugidumo-nu". History reference (2012).

**7. Research & evidence**
- Evidence: central-bank data ("Last year mattum RBI 23.8 billion kizhinja notes-a destroy pannirukkaanga"), cost (6372 kodi), a durability ratio.
- About 6 numbers (10, 20, 23.8 billion, 6372 crore, 3-4x, 2012).
- INFERENCE (fact flag): India announced polymer-note trials around 2012 to 2014 but did not run them widely; and a national switch to plastic notes is a big claim that needs a dated RBI source before reuse.

**8. Retention mechanics**
- Voiced objection at ~0:11; "Idhanaala enna use irukku?" at ~0:23; "Actually," flip at ~0:25.

**9. Persona & voice**
- Tone: news-anchor friend. Language mix (rough): about 35% English.

**10. Monetisation & CTA**
- No sponsor. End: "Sari indha 100 rooba note-la ethana 100 rooba irukku-nu comment-la sollunga" (an off-topic puzzle).
- EVIDENCE: 5 comments (0.006%); the playbook ranks this CTA type among the weakest.

**11. Payoff**
- Repeatable: "RBI spent 6372 crore reprinting torn notes; plastic lasts 3 to 4 times longer."

**12. Why it performed**
- EVIDENCE: 84.4K on Instagram vs 742K as a YouTube Short.
- INFERENCE: "Why is RBI replacing paper notes?" is a search-style curiosity that YouTube rewards; on Instagram the pocket object still made it a hit, but the puzzle CTA wasted the comment chance.
- **Most replicable lesson:** a news flash works when line 1 is about an object in the viewer's pocket; end with an on-topic question, not a puzzle.

---

## Card #12: DZpPUplv8jG, "8 IT notice triggers"

**1. Basics**
- Rank 12. https://www.instagram.com/reel/DZpPUplv8jG/.
- Posted Tue 16 Jun 2026, 16:32 IST. 40 s. 108 words, 2.7 words per second.
- 70,400 views; 2,487 likes (3.53%); 29 comments (0.041%).
- Tier: **hit**, 5.7x raw, 3.3x unique median.

**2. Topic & peg**
- Subject: transactions that trigger an income-tax notice. Pillar P2. Format: list. Peg: seasonal.
- INFERENCE: mid-June is inside the income-tax return filing season (the usual deadline is 31 July).
- INFERENCE (Tamil audience): fear of the tax department is universal among salaried and small-business viewers.

**3. Angle**
- "You can get an income-tax notice without cheating; these thresholds put you on the radar."
- Stakes: a tax notice.

**4. Hook**
- [~0:00] "Income Tax Department-lendhu notice varakoodadhunu ninaicheenganna, marakkama indha 8 vishayatha note down pannikonga."
- [~0:06] "Kodi kodiya transaction panra, andha friend-ukku indha reel share pannunga."
- Hook type: **fear + list promise, with the share ask inside the hook**.
- First pattern interrupt: the share ask at ~0:06, a joke about the rich friend.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:11 | Fear promise + share ask | Save and share trigger |
| 0:11-0:17 | Savings account cash deposit over 10 lakh a year | Item 1 |
| 0:17-0:24 | Current account cash deposit over 50 lakh | Item 2 |
| 0:24-0:30 | FD over 10 lakh: "radar-kulla vandhuruveenga" | Item 3 |
| 0:30-0:39 | Mutual funds, bonds, shares over 10 lakh, then the meme line "we are from income tax department" | Item 4 + meme sting |
| 0:39-0:40 | "Maattikkittinga." | Punchline |

- EVIDENCE: the promise is 8 items, but only 4 are spoken. INFERENCE: the rest may be on screen; if not, it is a broken promise (playbook rule 1).

**6. Storytelling devices**
- Meme sting ("we are from income tax department"), a known Indian meme (INFERENCE).
- Roast target: the friend who does crores of transactions.

**7. Research & evidence**
- Evidence: tax-reporting thresholds. 5 numbers (8, 10 lakh, 50 lakh, 10 lakh, 10 lakh).
- INFERENCE: the 4 spoken thresholds match the standard reporting rules, but check the current rules before reuse.

**8. Retention mechanics**
- The list is the open loop ("8 vishayatha"). Each item is a self-check ("Unga savings account-la…").

**9. Persona & voice**
- Tone: helpful CA friend (the narrator's audit background shows). Language mix (rough): about 45% English.

**10. Monetisation & CTA**
- No sponsor. Share ask at ~0:06. Ends on the meme. EVIDENCE: 29 comments (0.041%).

**11. Payoff**
- Practical advice: the cash deposit, FD and investment thresholds.
- Emotional: relief or a nervous laugh.

**12. Why it performed**
- EVIDENCE: 70.4K; like rate 3.53% (above median).
- INFERENCE: practical, save-worthy fear content in season; the share ask at second 6 targets a type of friend.
- **Most replicable lesson:** "Notice varakoodadhunu ninaicheenganna, indha N vishayatha note down pannikonga" plus a share ask to a named type of friend inside the first 6 s; but deliver every item you promise.

---

## Card #13: DebtMpLgU0f, "JioPC Rs11/day (skit)"

**1. Basics**
- Rank 13. https://www.instagram.com/reel/DebtMpLgU0f/.
- Posted Tue 13 Oct 2026, 17:00 IST. 46 s. 152 words, 3.3 words per second.
- 63,900 views; 1,493 likes (2.34%); 182 comments (**0.285%, the best comment rate in the top 23**).
- Tier: **hit**, 5.2x raw, 3.0x unique median. Best version of the JioPC cluster (vs #57, 3,554 views).
- YouTube Short "JioPC: A Computer for ₹11 a Day?": 86K.

**2. Topic & peg**
- Subject: JioPC, a cloud computer on subscription. Pillar P5. Peg: trend.
- EVIDENCE (decode Part C): Jio Platforms' IPO bidding was 21 to 23 Oct 2026, with RHP news around 14 Oct. The reel went out 8 days before bidding opened.
- INFERENCE: Jio was in the news cycle; the reel is a product explainer that rides the brand's IPO attention.
- INFERENCE (Tamil audience): a computer for 11 rupees a day is a students' and families' money question.

**3. Angle**
- "Jio isn't selling you a computer, it is renting you one in a data centre for 11 rupees a day."
- Stakes: you may be about to overspend on a laptop.

**4. Hook**
- [~0:00] "Swetha, oru pudhu system-a verum 11 rupees-ku oru naalaikku koduthaa, vaanguviyaa maattiyaa?"
- [~0:04] "Thaaraalamaa vaangalen!" "Adha dhaan Jio pannirukkaaru."
- Hook type: **hypothetical offer with a money anchor** (skit).
- Topic at ~0:05. First pattern interrupt: Swetha's eager "Thaaraalamaa vaangalen!".

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:06 | Offer, yes, Jio reveal | Knot: how? |
| 0:06-0:13 | "Ippo Netflix eppadi work aagudhu?" | Analogy setup |
| 0:13-0:23 | JioPC streams a whole system from a data centre | Mechanism |
| 0:23-0:30 | Even a weak machine works if your internet is good | Benefit |
| 0:30-0:39 | 8 GB RAM, 500 GB, 1000 rupees for 2 months; annual plan 11 a day | Price |
| 0:39-0:42 | "Indha maadhiri kammiyaa koduthuttu adhukkapram mottai adippaanga-nu ellaarukkum theriyum." | Skeptic line |
| 0:42-0:46 | "So indha plans pathi briefa therinjikka Jio-nu comment pannunga." | Keyword gate |

**6. Storytelling devices**
- Analogy: Netflix stores films elsewhere; JioPC stores the whole computer.
- Skeptic humour: "mottai adippaanga" (they will fleece you later).
- Swetha as the eager buyer.

**7. Research & evidence**
- Product plan details (8 GB, 500 GB, 1000 rupees, 2 months, 11 a day). About 5 numbers. No source phrase.
- INFERENCE: plan specs change; verify on Jio's site before reuse.

**8. Retention mechanics**
- Offer then "how?" opens immediately. Self-asked question "Netflix eppadi work aagudhu?" at ~0:06.

**9. Persona & voice**
- Tone: honest friend who also warns you. Language mix (rough): about 26% English.

**10. Monetisation & CTA**
- No sponsor (Jio is the subject, not a sponsor; no paid-partnership language in the transcript).
- Keyword "Jio" gate. EVIDENCE: 182 comments (0.285%).

**11. Payoff**
- Repeatable: "JioPC is Netflix for computers: 11 rupees a day."
- Practical: consider before buying a laptop; beware later price rises.

**12. Why it performed**
- EVIDENCE: 63.9K vs 3,554 for #57 with a near word-for-word body and a statement hook (18x).
- INFERENCE: the Swetha offer question makes the viewer answer "yes" in their head before the topic is named.
- **Most replicable lesson:** turn a product or utility into an offer: "oru [thing]-a verum ₹[tiny]-ku oru naalaikku koduthaa, vaanguviyaa maattiyaa?"

---

## Card #14: DYl8WgHOHRw, "Big Mac Index"

**1. Basics**
- Rank 14. https://www.instagram.com/reel/DYl8WgHOHRw/.
- Posted Thu 21 May 2026, 13:17 IST. 64 s. 214 words, 3.34 words per second.
- 59,800 views; 2,432 likes (4.07%); 5 comments (0.008%).
- Tier: **hit**, 4.8x raw, 2.8x unique median. **Pinned** in grid position 3.
- YouTube Short "This Burger Reveals How Weak India's Currency Really Is": **590K** (the reel got 0.10x).

**2. Topic & peg**
- Subject: purchasing power and the rupee. Pillar P1. Peg: data-peg ("Economist-oda Jan 2026 data").
- EVIDENCE: the data cited is from Jan 2026; the reel came about 4 months later, in the May 2026 rupee and inflation mood (decode A.18).
- INFERENCE (Tamil audience): a burger price in Chennai vs Switzerland is a simple comparison; "dhrogam" (betrayal) adds emotion.

**3. Angle**
- Flip: "A cheap burger in Chennai is not good for us; it shows the rupee is undervalued, and we are underpaid, not cheap."
- Stakes: what your earnings are worth worldwide.

**4. Hook**
- [~0:00] "Switzerland-la oru burger 680, adhe same burger Chennai-la 220."
- [~0:03] "Indha difference namakku nalladhu-nu ninaicheengana, sathiyamaa kidaiyaadhu."
- [~0:06] "Idhu namakku nadakkura dhrogam."
- Hook type: **two contrasting numbers + myth flip**.
- First pattern interrupt: "dhrogam" at ~0:06.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:08 | Price contrast + myth flip | Knot: why betrayal? |
| 0:08-0:15 | 1986, an Economist editor invents the Big Mac Index | History + name |
| 0:15-0:33 | "Idhoda logic rombave simple." Same burger everywhere, so price gaps show currency gaps | Mechanism |
| 0:33-0:46 | Jan 2026: rupee about 58% undervalued; your earnings counted for less | Data + meaning |
| 0:46-0:51 | "But actually cheap kidaiyaadhu, namma rombave undervalued." | Reframe |
| 0:51-0:56 | Switzerland 48% overvalued; Taiwan 59% undervalued | Extra stats |
| 0:56-1:04 | "So, next video-la, Rupee yen ivlo undervalued-a irukku-nu full-a decode panren." Follow ask | Next-video pointer |

**6. Storytelling devices**
- Historical origin story (1986, The Economist).
- Contrast: Switzerland vs Chennai; cheap vs undervalued.
- Emotional word "dhrogam".

**7. Research & evidence**
- Evidence: a published index ("Economist-oda Jan 2026 data padi").
- 7 numbers (680, 220, 1986, 2026, 58%, 48%, 59%). The playbook warns against stacking country percentages here.
- INFERENCE: the exact 58% / 48% / 59% values are not verified in the files.

**8. Retention mechanics**
- Myth flip at ~0:03 opens the loop; "Idhoda logic rombave simple" promises simplicity before the mechanism.
- The "why is the rupee undervalued" loop is left for the next video.

**9. Persona & voice**
- Phrases: "sathiyamaa kidaiyaadhu", "Idhoda logic rombave simple". Tone: passionate teacher. Language mix (rough): about 42% English.

**10. Monetisation & CTA**
- No sponsor. Follow ask at the end: "So, marakkaama Nuke It-a follow pannikonga."
- EVIDENCE: 5 comments (0.008%).

**11. Payoff**
- Repeatable: "We are not cheap, we are undervalued: the rupee is about 58% undervalued by the Big Mac Index."
- Emotional: pride mixed with injustice.

**12. Why it performed**
- EVIDENCE: 59.8K on Instagram vs 590K on YouTube; pinned by the creator.
- INFERENCE: a macro "why does X" topic that people search for (YouTube) more than send to friends (Instagram); a 7-number middle and a next-video pointer cut comments.
- **Most replicable lesson:** the reframe line ("cheap kidaiyaadhu, undervalued") is the shareable part; keep the numbers to 3 or 4 and close the loop inside the reel.

---

## Card #15: DZHuSxTPltv, "Dual-sector garbage salary"

**1. Basics**
- Rank 15. https://www.instagram.com/reel/DZHuSxTPltv/.
- Posted Wed 3 Jun 2026, 16:08 IST. 72 s. 215 words, 2.99 words per second.
- 55,300 views; 2,972 likes (**5.37%, 2nd-best like rate in the top 23**); 36 comments (0.065%).
- Tier: **hit**, 4.5x raw, 2.6x unique median.
- YouTube Short "Why Is Human Labour So Cheap In India?": 229K.

**2. Topic & peg**
- Subject: why Indian labour is cheap (Lewis dual-sector model, skipped manufacturing). Pillar P3. Peg: timeless.
- INFERENCE (Tamil audience): unemployment among IT graduates and low wages are personal worries.

**3. Angle**
- Flip: "Two people doing the same garbage job at 5,000 vs 3,00,000 salary is not a joke, it is India's hidden economic failure."
- Stakes: your salary and job prospects.

**4. Hook**
- [~0:00] "Ivanga rendu perum ore kuppa dhaan eduthuttu poraanga" then "ivangaloda salary 5,000, ivangaloda salary 3,00,000."
- [~0:05] "Idhu onnum perumai illa, idhu namma country's hidden economic failure."
- Hook type: **pointing hook + two contrasting numbers + contradiction** (two workers on screen; INFERENCE).
- First pattern interrupt: the reversal "Idhu onnum perumai illa" at ~0:05.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:09 | Same job, two salaries; "not pride, failure" | Knot: why? |
| 0:09-0:14 | Subscribe ask inside the open knot | Delay |
| 0:14-0:28 | 1954, Arthur Lewis, dual sector model; agriculture to factory to IT | Theory |
| 0:28-0:37 | India skipped the factory step; IT jobs scarce | Twist |
| 0:37-0:50 | 43% in farming give 18% of GDP; 12% in manufacturing give 14% | Data |
| 0:50-1:00 | Too many people per job lowers wages (partly [unclear]) | Mechanism |
| 1:00-1:09 | USA: machines cheap, people's time costly; here people cheap, machines costly | Mirrored payoff |
| 1:09-1:12 | "Idha pathi neenga enna ninaikkireenganu comment-la sollunga." | Opinion CTA |

- EVIDENCE (playbook §1.6): the theory section (~0:14 to ~0:37) is a stretch with no open question, the kind that loses attention.

**6. Storytelling devices**
- Contrast pair in the hook; a historical economist; a mirrored closing line (chiasmus).

**7. Research & evidence**
- Evidence: economic theory (Lewis 1954), national employment and GDP shares.
- About 8 numbers (5,000; 3,00,000; 1954; 43%; 18%; 12%; 14%; 10).
- INFERENCE: the shares are roughly in line with official labour and GDP data, but should be dated before reuse.

**8. Retention mechanics**
- Subscribe ask placed inside the open "why?" (~0:09).
- "Aana namma India-la" turn at ~0:28; mirrored line at the end.

**9. Persona & voice**
- Tone: serious teacher. Language mix (rough): about 31% English.

**10. Monetisation & CTA**
- No sponsor. Subscribe ask early; opinion question at the end. EVIDENCE: 36 comments (0.065%, above median).

**11. Payoff**
- Repeatable: "In the USA people's time is costly; in India machines are costly and people are cheap."
- Emotional: frustration plus understanding.

**12. Why it performed**
- EVIDENCE: 55.3K with a high like rate; YouTube did 229K.
- INFERENCE: the visual contrast hook stops the scroll; the high like rate suggests viewers valued the explanation, but the theory stretch limited reach.
- **Most replicable lesson:** open on two people doing the same work for wildly different pay, then end on a mirrored one-liner the viewer can repeat.

---

## Card #16: DaNa1Dtvv5P, "Petrol 88 vs 108 VAT"

**1. Basics**
- Rank 16. https://www.instagram.com/reel/DaNa1Dtvv5P/.
- Posted Tue 30 Jun 2026, 17:45 IST. 62 s. 211 words, 3.4 words per second.
- 47,600 views; 2,208 likes (4.64%); 5 comments (0.011%).
- Tier: **hit** (just over the 42.2K line), 3.9x raw, 2.3x unique median.
- YouTube Short "The Hidden Truth Behind Petrol Prices": 31K (Instagram won here).

**2. Topic & peg**
- Subject: how petrol price is built (base, central excise, dealer, state VAT). Pillar P2. Peg: timeless.
- INFERENCE: the 2026 oil shock (Brent around $102 by Oct, decode Part C) kept fuel prices a live worry.
- INFERENCE (Tamil audience): it blames Tamil Nadu's own tax, which is local and slightly provocative.

**3. Angle**
- Flip: "Petrol costs 108 in Tamil Nadu and 88 elsewhere not because of oil, but because of the state's VAT."
- Stakes: what you pay every time you fill up.

**4. Hook**
- [~0:00] One place in India sells petrol at 88 rupees, Tamil Nadu at 108, and the reason is the government (paraphrased, [unclear] in line).
- [~0:06] "Idhu yennu simple-a solren, indha maadhiri valuable-aana contents-ku Nuke It-a follow pannikalaam."
- Hook type: **two contrasting numbers + blame**.
- First pattern interrupt: "Ippo kadhaiya maathapora 4th part-ku varuvom" at ~0:31.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:11 | 88 vs 108 + follow ask | Knot: why? |
| 0:11-0:20 | "Actually, petrol price-a 4 parts-a pirikkalaam." Part 1 base about 69 | Ledger |
| 0:20-0:31 | Part 2 central excise about 12; part 3 dealer 4 to 5 | Ledger |
| 0:31-0:36 | "Ippo kadhaiya maathapora 4th part-ku varuvom, idhu dhaan State Government's VAT tax." | Re-hook |
| 0:36-0:48 | TN hybrid VAT: 13% + 12 fixed = "23 rupees varudhu." "It's more than central tax." | Core answer |
| 0:48-0:59 | Some states use fixed or percentage only; GST would cut price but cost the government | Twist |
| 0:59-1:02 | Ends on why petrol is outside GST ([unclear] tail) | Abrupt end |

- EVIDENCE: the "88" place is never named in the audio, so the hook's own question is half-answered.

**6. Storytelling devices**
- "4 parts" structure; one re-hook phrase. No humour, no story.

**7. Research & evidence**
- Evidence: a price build-up, tax rates.
- About 14 numbers (a ledger). Playbook: "15+ numbers, 5 comments" is the warning case.
- Fact flag (playbook Appendix C): central excise is about 20 to 22 rupees a litre, not 12.

**8. Retention mechanics**
- One re-hook at ~0:31. The ledger runs about 20 s with no new question.

**9. Persona & voice**
- Phrases: "simple-a solren", "valuable-aana contents". Tone: explainer. Language mix (rough): about 45% English.

**10. Monetisation & CTA**
- No sponsor. Follow ask at ~0:06. No end CTA. EVIDENCE: 5 comments (0.011%).

**11. Payoff**
- Repeatable: "In Tamil Nadu, the state tax alone is about 23 rupees a litre, more than the central tax (as claimed)."

**12. Why it performed**
- EVIDENCE: 47.6K, high like rate (4.64%), very low comments.
- INFERENCE: a wallet-level number contrast got the stop; the ledger and missing end question capped engagement; a factual error lowers trust if noticed.
- **Most replicable lesson:** the "4 parts" breakdown works only if you cut it to 2 or 3 numbers, name both places in the hook, and end on a question.

---

## Card #17: DYhjGe7PaBm, "Campa Ram Charan"

**1. Basics**
- Rank 17. https://www.instagram.com/reel/DYhjGe7PaBm/.
- Posted Tue 19 May 2026, 20:19 IST. 59 s. 120 words, about 2 words per second. 13 [unclear] marks (playbook §1.6).
- 38,200 views; 1,840 likes (4.82%); 4 comments (0.010%).
- Tier: **average**, 3.1x raw, 1.8x unique median.
- YouTube Short "Why Campa Cola Is Suddenly Everywhere?": **775K** (the reel got 0.05x, the lowest Instagram-to-YouTube ratio listed in decode A.22).

**2. Topic & peg**
- Subject: Reliance's revival of Campa Cola. Pillar P5. Peg: trend (the ambassador news).
- INFERENCE: the peg is the Ram Charan ambassador news; its date is not in the files.
- INFERENCE (Tamil audience): Campa is a 1980s nostalgia brand, and the "Thalaivan" guess pulls in Tamil star fandom.

**3. Angle**
- "Campa is back because Ambani bought it for 22 crore and is undercutting Coke and Pepsi by 50%."
- Stakes (INFERENCE): low; it is brand trivia, not your wallet.

**4. Hook**
- [~0:00] "Swetha, Campa-voda brand ambassador yaaru theriyumaa?"
- [~0:03] Swetha guesses "Thalaivana?" then "Enna?"; [~0:04] "Ram Charan."
- Hook type: **fandom question + wrong guess** (skit).
- First pattern interrupt: the "Thalaivana?" guess at ~0:03.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:09 | Who is the ambassador? Guess, then Ram Charan | Fandom hook |
| 0:09-0:18 | 1980s Campa, then Coke and Pepsi arrive in the 90s | History |
| 0:18-0:25 | "2022-la verum 22 crores kuduthu namma Ambani vaangirukkaaru." | Twist |
| 0:25-0:42 | Reliance stores, JioMart and the kirana network take Campa across India (paraphrased, [unclear] in line) | Distribution |
| 0:42-0:49 | "Global brands-a vida 50% price kammiya vechu, 10 rupees, market share capture senjittaanga." | Pricing |
| 0:49-0:59 | Tier 2 and Tier 3 cities; ending unreadable | No clear payoff or CTA |

**6. Storytelling devices**
- Skit with a fandom guess. Contrast: 22 crore purchase vs national reach. "Verum" deadpan shrink.

**7. Research & evidence**
- Company facts (purchase price, store count, pricing). About 6 numbers. No source phrase.

**8. Retention mechanics**
- Only one real knot (who, then how). Long distribution stretch with garbled audio.

**9. Persona & voice**
- Tone: business storyteller. Language mix (rough): about 32% English.

**10. Monetisation & CTA**
- No sponsor. No readable CTA. EVIDENCE: 4 comments (0.010%).

**11. Payoff**
- Repeatable: "Ambani bought Campa for 22 crore and sells it 50% cheaper than Coke and Pepsi."

**12. Why it performed**
- EVIDENCE: 38.2K on Instagram vs 775K on YouTube.
- INFERENCE: a "why is X everywhere" curiosity suits YouTube search; on Instagram the topic has no personal stake, the audio is muddy and there is no share or comment reason.
- **Most replicable lesson:** a fandom guess ("Thalaivana?") is a good first 3 s, but a brand story needs a viewer stake or a share target to travel on Instagram.

---

## Card #18: DYzJSEWvqQ0, "Victorias Secret founder"

**1. Basics**
- Rank 18. https://www.instagram.com/reel/DYzJSEWvqQ0/.
- Posted Tue 26 May 2026, 16:20 IST. **83 s (the longest in the top 23)**. 235 words, 2.83 words per second.
- 35,100 views; 1,239 likes (3.53%); 10 comments (0.028%).
- Tier: **average**, 2.8x raw, 1.7x unique median. The playbook calls it the best in its length tier.
- YouTube Short "He Sold Victoria's Secret for $1 Million… Biggest Regret Ever": 73K.

**2. Topic & peg**
- Subject: founder story of Roy Raymond and Victoria's Secret. Pillar P5. Format: story. Peg: timeless.
- Sensitive content: the reel opens and ends on the founder's suicide. No helpline or care line is given (EVIDENCE: none in the transcript).

**3. Angle**
- "The man who started Victoria's Secret sold it for 1 million dollars and watched it become a billion-dollar company."
- Stakes: the cost of selling too early.

**4. Hook**
- [~0:00] "Ulagathula top lingerie company aana, Victoria's Secret's founder" learned it made billions and died (the method word is masked as "***" in the transcript).
- Hook type: **story cold-open with the ending told first** (a shock).
- First pattern interrupt: the death in line 1.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:08 | Ending first | Shock knot: how did it happen? |
| 0:08-0:21 | 1970s: Roy is embarrassed buying lingerie for his wife | Origin |
| 0:21-0:31 | 1977, 80,000 to open; first year 5 lakh dollars | Rise |
| 0:31-0:42 | Leslie Wexner offers 1 million dollars; Roy says OK | Turn |
| 0:42-0:45 | "Andha OK dhaan avaroda life-oda biggest regret." | Foreshadow re-hook |
| 0:45-0:58 | Wexner's operational expertise; billion-dollar brand in 10 years | Contrast |
| 0:58-1:16 | Roy watches it on TV; second business fails; divorce; death | Fall |
| 1:16-1:23 | Opinion question + subscribe ask | CTA |

**6. Storytelling devices**
- Characters: Roy Raymond, his wife, Leslie Wexner. Number ladder: 80,000 → 5 lakh dollars → 1 million → a billion.
- Foreshadowing line at ~0:42. Indian units for dollars ("5 lakh dollars").

**7. Research & evidence**
- Historical story. About 8 numbers, all dates and money milestones. No source phrase.
- INFERENCE: the broad facts match the widely reported story; check the figures before reuse.

**8. Retention mechanics**
- The ending-first hook keeps a "how?" loop open the whole way. One foreshadow re-hook.

**9. Persona & voice**
- Tone: storyteller, sombre. Language mix (rough): about 32% English.

**10. Monetisation & CTA**
- No sponsor. "Indha story-a pathi neenga enna ninaikkireenga-nu comment-la sollunga." then "Idhu maadhiriyaana content-ukku Nuke It channel-a subscribe pannikonga."
- EVIDENCE: 10 comments (0.028%).

**11. Payoff**
- Repeatable: "He sold Victoria's Secret for 1 million dollars; it became a billion-dollar brand."
- Lesson not stated (playbook §9 rule 10).

**12. Why it performed**
- EVIDENCE: 35.1K at 83 s.
- INFERENCE: a shock opening held a long story; a foreign story with no Indian stake and an unstated lesson capped reach.
- **Most replicable lesson:** for a founder story, tell the ending first and add one foreshadow line ("Andha OK dhaan… biggest regret"); then state the lesson in one line. Handle death and suicide carefully.

---

## Card #19: DaVA8E9ydYK, "Cigarette Pantone 448C"

**1. Basics**
- Rank 19. https://www.instagram.com/reel/DaVA8E9ydYK/.
- Posted Fri 3 Jul 2026, 16:33 IST. 46 s. 156 words, 3.39 words per second.
- 33,000 views; 1,623 likes (**4.92%**); 7 comments (0.021%).
- Tier: **average**, 2.7x raw, 1.6x unique median.
- YouTube Short "This Color Makes People Think About Death": 166K.

**2. Topic & peg**
- Subject: plain packaging and the "ugliest colour" Pantone 448C. Pillar P1. Peg: timeless.
- INFERENCE (Tamil audience): cigarette packs are a familiar visual; the "death colour" is a creepy fact.

**3. Angle**
- "A single colour can build a brand or destroy it."
- Stakes (INFERENCE): low; a curiosity fact.

**4. Hook**
- [~0:00] "India, Australia-la cigarette packet ippadi irukkumbodhu, yen USA-la mattum ippadi irukku-nu theriyuma?"
- [~0:04] follow ask: "Indha maadhiri valuable-aana contents-ku marakkaama Nuke It-a follow pannikkonga."
- Hook type: **pointing hook + question** (packs on screen; INFERENCE).
- First pattern interrupt: "Pantone 448C" reveal at ~0:28.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:08 | Why do US packs look different? + follow ask | Knot |
| 0:08-0:13 | Cigarettes sold as status; kids influenced | Problem |
| 0:13-0:21 | 2012, Australia notices the design sells (partly [unclear]) | Turn |
| 0:21-0:34 | Research with 1000s of people picks Pantone 448C; "death feel" | Reveal |
| 0:34-0:42 | 55% fewer young smokers; UK and France copy it | Result |
| 0:42-0:46 | "Oru color-a vachu oru brand-a uruvaakkavum mudiyum, azhikkavum mudiyum." | Aphorism |

- EVIDENCE: the USA question in the hook is never answered (playbook §5 rule 1).

**6. Storytelling devices**
- Aphorism with a mirrored structure (build / destroy). Historical case (Australia 2012).

**7. Research & evidence**
- Government policy plus consumer research. 4 numbers (2012; 1000s; 448C; 55%).
- Fact flag (playbook Appendix C): the 55% youth-smoking drop is not supported; plain-pack studies show smaller drops.

**8. Retention mechanics**
- One loop (why the US differs) that is dropped; the colour reveal carries the middle.

**9. Persona & voice**
- Tone: curious explainer. Language mix (rough): about 33% English.

**10. Monetisation & CTA**
- No sponsor. Follow ask at ~0:04. No end CTA. EVIDENCE: 7 comments (0.021%).

**11. Payoff**
- Repeatable: "Australia picked the world's ugliest colour, Pantone 448C, for cigarette packs."

**12. Why it performed**
- EVIDENCE: high like rate (4.92%) but average reach; YouTube 166K.
- INFERENCE: a nice fact with no personal stake and a broken hook promise.
- **Most replicable lesson:** answer the exact question line 1 asks; a pointing hook on an odd object needs its own loop closed.

---

## Card #20: DZuYXJ7vitn, "Bank locker not safe"

**1. Basics**
- Rank 20. https://www.instagram.com/reel/DZuYXJ7vitn/.
- Posted Thu 18 Jun 2026, 16:27 IST. 58 s. 176 words, 3.03 words per second.
- 28,700 views; 1,024 likes (3.57%); 15 comments (0.052%).
- Tier: **average**, 2.3x raw, 1.4x unique median.
- YouTube Short "Your Bank Locker Is NOT 100% Safe": 133K.

**2. Topic & peg**
- Subject: bank liability for locker contents (100x annual rent; Act of God exclusion). Pillar P2. Peg: timeless.
- INFERENCE (Tamil audience): gold jewellery ("nagai") in a bank locker is a near-universal Tamil family habit; the stake is huge.

**3. Angle**
- Myth flip: "Your gold is not safe in the bank or at home."
- Stakes: lakhs of rupees of family gold.

**4. Hook**
- [~0:00] "Prasanna, nagaiyellaam bank-la vekkiradhu safe-aa, illa veetla vekkiradhu safe-aa?"
- [~0:03] "Renduleyume safe illa." [~0:04] "Neenga nambalanaalum adhu dhaan solren."
- Hook type: **binary question + myth flip** (Prasanna skit).
- First pattern interrupt: "Renduleyume safe illa." at ~0:03.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:06 | Bank or home? Neither | Myth flip |
| 0:06-0:14 | 20 lakh of jewels, 5000 rent a year | Viewer hypothetical |
| 0:14-0:22 | Theft; the bank admits fault but won't pay in full | Conflict |
| 0:22-0:33 | RBI rule: 100x rent; "Appo balance 15,00,000 ungalukku loss dhaan." | Viewer math |
| 0:33-0:35 | "Idhu unmaiyaave nadandha oru story." | Trust claim |
| 0:35-0:51 | Natural disaster: zero, under the Act of God clause (paraphrased, [unclear] in line) | Second twist |
| 0:51-0:58 | "But, idhula oru twist ennanna…" then unreadable | Lost payoff |

**6. Storytelling devices**
- Hypothetical starring the viewer; a "true story" claim (no detail); twist signpost.

**7. Research & evidence**
- Regulator rule ("RBI rules padi"). About 7 numbers; viewer math "5,000 into 100".
- INFERENCE: the 100x rent liability and the Act of God exclusion match RBI's revised locker rules; the "true story" is not sourced.

**8. Retention mechanics**
- Two twists (~0:22 and ~0:35) and a third signposted at ~0:51 that is lost in the audio.

**9. Persona & voice**
- Phrases: "Neenga nambalanaalum", "Idhula oru twist ennanna". Tone: protective friend. Language mix (rough): about 28% English.

**10. Monetisation & CTA**
- No sponsor. The end ask (to friends) is unreadable. EVIDENCE: 15 comments (0.052%).

**11. Payoff**
- Repeatable: "If your locker is robbed, the bank pays at most 100 times your yearly rent."
- Practical advice (what to do) is lost in the [unclear] ending.

**12. Why it performed**
- EVIDENCE: 28.7K on Instagram vs 133K on YouTube.
- INFERENCE: strong stake, but the solution was garbled, so viewers had nothing to act on or share.
- **Most replicable lesson:** the household-wallet myth flip ("[A]-aa, [B]-aa? Renduleyume safe illa") plus viewer math is strong; make sure the final "what to do" line is clean audio.

---

## Card #21: DeCToafEg63, "TOTO Dei variant"

**1. Basics**
- Rank 21. https://www.instagram.com/reel/DeCToafEg63/.
- Posted Sat 3 Oct 2026, 20:16 IST (the **first** TOTO version). 76 s. 212 words, 2.79 words per second.
- 28,400 views; 1,175 likes (4.14%); 9 comments (0.032%).
- Tier: **average**, 2.3x raw, 1.3x unique median. Repost flag 1. Not on the Reels grid on 20 Oct.

**2. Topic & peg**
- Same as #7 (TOTO electrostatic chucks), 1 day earlier.

**3. Angle**
- Same as #7.

**4. Hook**
- [~0:00] "Dei, indha 3 company-la, endha company AI-naala niraya sambaadhichirukkaan?" [~0:03] "NVIDIA-vaa?" [~0:05] "Toilet company-yaa?"
- Same quiz + decoy as #7, with a "Dei," opener.

**5. Structure**
- Same beats as #7, about 1 s later each. One extra clean line: "TOTO, idhu Japan-la toilet ceramics make panra oru famous-aana company." (~0:12).
- The share CTA at the end is unreadable.

**6 to 9.** As #7. Language mix (rough): about 37% English.

**10. Monetisation & CTA**
- Subscribe ask at ~0:06; end share line unreadable. EVIDENCE: 9 comments (0.032%).

**11. Payoff**
- Same as #7.

**12. Why it performed**
- EVIDENCE: 28.4K vs #7's 119K (4.2x). Posted 20:16 on Saturday vs #7 at 16:01 on Sunday.
- INFERENCE: the gap is under the 5x noise floor, so "Dei" vs no "Dei" is not proven; the playbook notes "Dei" openers never broke 28.4K.
- **Most replicable lesson:** do not judge a hook change from one repost under 5x; log one change per repost.

---

## Card #22: DYMBgnvPbiZ, "Freebies good or bad"

**1. Basics**
- Rank 22. https://www.instagram.com/reel/DYMBgnvPbiZ/.
- Posted **Mon 11 May 2026, 11:42 IST** (the earliest reel in the data). 58 s. 169 words, 2.91 words per second.
- 24,800 views; 647 likes (2.61%); 13 comments (0.052%).
- Tier: **average**, 2.0x raw, 1.2x unique median.
- YouTube Short "The Dark Truth Behind Government Freebies": 28K.

**2. Topic & peg**
- Subject: are freebies good or bad for the economy. Pillar P4 (policy). Peg: trend.
- EVIDENCE (decode Part C): C. Joseph Vijay became Tamil Nadu Chief Minister on **10 May 2026**, and his first decision was free 200 units of power (C.20). The reel went out **1 day later**.
- EVIDENCE (decode B.7): Instagram limits political and social-topic content to non-followers by default.
- INFERENCE (Tamil audience): every Tamil voter just heard rival cash promises ("2000 rooba" vs "2500 rooba").

**3. Angle**
- Two-sided: "Freebies make people productive, not lazy, but too much pushes the state into debt."
- Promise: you decide; the reel gives both sides.

**4. Hook**
- [~0:00] "Indha aatchi vandhaa 2000 rooba tharaanga. Indha aatchi vandhaa 2500 rooba tharaanga."
- [~0:04] "Actually, indha maadhiri freebies kudukkuradhu namakku nalladhaa, kettadhaa-nu neenga solla poreenga."
- [~0:09] "So, video-va end varaikkum paarunga."
- Hook type: **contrast + challenge (you be the judge)**.
- First pattern interrupt: "Aana idhula oru periya twist irukku" at ~0:35.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:11 | Rival promises; you judge; watch to the end | Debate frame |
| 0:11-0:24 | Abhijit Banerjee study: freebies make people productive | Side A |
| 0:24-0:35 | Tamil Nadu free bus travel raised women's workforce participation | Local proof |
| 0:35-0:39 | "Aana idhula oru periya twist irukku, RBI oru periya caution kuduthirukkaanga." | Re-hook |
| 0:39-0:53 | Debt, less for roads and electricity | Side B |
| 0:53-0:58 | "naattukku freebies thevaiyaa illaiyaa-nu comment-la sollunga" | Opinion CTA |

**6. Storytelling devices**
- Parallel opening lines; expert (Nobel economist) vs regulator (RBI) contrast; a Tamil Nadu example.

**7. Research & evidence**
- Evidence: an academic study ("Abhijit Banerjee-nu oru economist panna study padi"), a state scheme, a central bank caution. Only 2 numbers (2000, 2500).

**8. Retention mechanics**
- Explicit retention ask at ~0:09; twist signpost at ~0:35.

**9. Persona & voice**
- Tone: neutral moderator (non-partisan). Language mix (rough): about 27% English.

**10. Monetisation & CTA**
- No sponsor. Opinion CTA. EVIDENCE: 13 comments (0.052%, at median).

**11. Payoff**
- Repeatable: "Freebies can help (Tamil Nadu's free bus got more women working) but too many push the state into debt."

**12. Why it performed**
- EVIDENCE: 24.8K, posted 1 day after the CM swearing-in; policy pillar median 12,900 (unique), so this is the best P4 reel.
- INFERENCE: perfect timing lifted a weak pillar, but political topics get limited reach to non-followers, and a balanced debate gives no single shocking fact to share.
- **Most replicable lesson:** for a political news peg, post within 24 hours and frame it as "you judge", but expect engagement rather than reach.

---

## Card #23: DbDr7JGvYYH, "Jana Nayagan 1000cr CM"

**1. Basics**
- Rank 23. https://www.instagram.com/reel/DbDr7JGvYYH/.
- Posted Tue 21 Jul 2026, 19:33 IST. **21 s (shortest in the top 23)**. 83 words, 3.95 words per second.
- 23,200 views; 450 likes (1.94%); 53 comments (**0.228%**).
- Tier: **average**, 1.9x raw, 1.1x unique median. Teaser for the long-form.
- YouTube Shorts on this topic: "Will Vijay Create History With Jana Nayagan?" 305K; "Will Jana Nayagan Hit ₹1,000 Crore?" 21K.

**2. Topic & peg**
- Subject: Jana Nayagan's break-even economics. Pillar P6. Peg: trend.
- EVIDENCE: the Jana Nayagan long-form "Can Jana Nayagan REALLY Cross ₹1,000 Crore?" was uploaded the **same day** (21 Jul; 8,354 views at the pull). The film released 23 Jul (decode A.5), so this is **2 days before release**.

**3. Angle**
- Flip: "Even 1000 crore may not be enough; below that, the film may not make a profit."
- Stakes: fans' pride in Vijay's farewell film.

**4. Hook**
- [~0:00] "Namma Vijay anna-voda Jana Nayagan padam 1000 crore adikkumaa, adikkaadhaa?"
- [~0:03] "1000 crore pannalanna, indha movie-naala profit-e panna mudiyaadhu-nu theriyumaa?"
- Hook type: **fan yes/no question + contradiction**.
- First pattern interrupt: the "no profit" twist at ~0:03.

**5. Structure**

| Time | Beat | Job |
|---|---|---|
| 0:00-0:06 | Will it hit 1000 crore? Without it, no profit | Fan hook + twist |
| 0:06-0:15 | Break-even about 800 crore; full YouTube video ready (paraphrased, [unclear] in line) | Teaser |
| 0:15-0:18 | "So, idhu dhaan Thalapathy-oda One last dance." | Emotional line |
| 0:18-0:21 | "So, indha video-oda link venumnaa, CM-nu comment pannunga." | Keyword gate |

**6. Storytelling devices**
- "Namma Vijay anna" (fan intimacy); "One last dance" (farewell framing).

**7. Research & evidence**
- 3 numbers (1000, 1000, 800 crore). No source. INFERENCE: the 800-crore break-even is a claim to verify.

**8. Retention mechanics**
- 21 s with one twist; the full answer is deferred to the long-form.

**9. Persona & voice**
- Tone: fellow fan. Language mix (rough): about 42% English. Fast (3.95 words per second).

**10. Monetisation & CTA**
- No sponsor. Keyword "CM" gate. INFERENCE: "CM" doubles as a fan statement (Vijay is the CM), which explains the high comment rate.
- EVIDENCE: 53 comments (0.228%).

**11. Payoff**
- Repeatable: "Jana Nayagan needs about 800 crore just to break even (as claimed)."

**12. Why it performed**
- EVIDENCE: 23.2K; next day's long-form clip (#9) got 112K; the long-form itself had 8,354 views.
- INFERENCE: a teaser with no in-reel payoff gets fans commenting "CM" but not much reach; the sibling clip with visuals won.
- **Most replicable lesson:** a keyword the fans want to type anyway ("CM") is the strongest comment trigger on the channel; pair it with one complete payoff so the reel also travels.

---

## Same-script reposts and hook A/B tests touching ranks 1 to 23

Posting order is from the shortcode times in `reel_post_times_ist.tsv`. Gaps under about 5x are noise (playbook).

**1. TOTO cluster (4 versions, all within 20 hours)**

| Order | Rank | Posted (IST) | Hook | Views | Likes % | Comments |
|---|---|---|---|---|---|---|
| 1 | #21 | Sat 3 Oct 20:16 | "Dei," + 3-company quiz + NVIDIA decoy | 28,400 | 4.14% | 9 |
| 2 | #68 | Sun 4 Oct 09:31 | Answer-first: "Neenga ninaikkura endha tech company-um kidaiyaadhu, oru toilet company." | 1,298 | 2.5% | 1 |
| 3 | #65 | Sun 4 Oct 12:01 | "nambuveengalaa?" dare | 1,655 | 2.9% | 0 |
| 4 | #7 | Sun 4 Oct 16:01 | Clean 3-company quiz + NVIDIA decoy (no "Dei") | 119,000 | 2.0% | 13 |

- EVIDENCE: quiz vs answer-first = 92x (#7 vs #68) and 22x (#21 vs #68). Quiz vs dare = 72x and 17x. Bodies are near word for word.
- EVIDENCE: #7 vs #21 = 4.2x (inside the noise floor).
- Confounder: the two losers went out at 09:31 and 12:01; the winner at 16:01. But #10 (110K) and #8 (118K) were morning posts, so time alone does not explain a 72 to 92x gap (INFERENCE).

**2. Bank cluster (6 versions)**

| Order | Rank | Posted (IST) | Version | Views | Comments (per view) |
|---|---|---|---|---|---|
| 1 | #50 | Sat 10 Oct 18:11 | Long-form "dopamine" intro clip with "nambuveengala" | 6,475 | 10 (0.15%) |
| 2 | #4 | Sat 10 Oct 19:31 | Interrogation loop A (15 [unclear]) | 167,000 | 101 (0.060%) |
| 3 | #58 | Sat 10 Oct 20:25 | Starts at "Actually 3%" (hook unreadable) | 3,492 | 6 (0.17%) |
| 4 | #10 | Sun 11 Oct 10:01 | Interrogation loop B (clean) | 110,000 | 126 (0.115%) |
| 5 | #59 | Sun 11 Oct 13:31 | "Dei" skit ("100 roovaa irukkum") | 3,269 | 7 (0.21%) |
| 6 | #47 | Mon 12 Oct 16:31 | Same "Dei" skit, word for word | 7,323 | 53 (0.72%) |

- EVIDENCE: loop vs "Dei" skit = 23x to 51x; loop vs LF intro = 26x. Loop A vs loop B = 1.5x (noise).
- EVIDENCE: #59 → #47 identical words, 2.2x (noise), but #47's 0.72% comments per view is the channel's highest.
- INFERENCE: #58 may have run without the loop (its transcript starts at "Actually"); if so it is a third "no loop" data point (playbook §2 H5 says check the video).

**3. JioPC cluster (2 versions)**

| Order | Rank | Posted (IST) | Hook | Views | Comments (per view) |
|---|---|---|---|---|---|
| 1 | #57 | Mon 12 Oct 11:45 | Narrator utility: "Pudhu system or laptop vaanga poreengannaa, indha video paathu decide pannunga" | 3,554 | 12 (0.34%) |
| 2 | #13 | Tue 13 Oct 17:00 | Swetha offer: "verum 11 rupees-ku oru naalaikku koduthaa, vaanguviyaa maattiyaa?" | 63,900 | 182 (0.285%) |

- EVIDENCE: 18x with a near-identical body (Netflix analogy, plan details, "mottai adippaanga", "Jio" gate all repeat).
- Confounder: 11:45 vs 17:00 slot (INFERENCE: smaller than the hook effect, for the same reason as TOTO).

**4. Related pairs (different scripts, same topic)**
- Jana Nayagan: #23 teaser (21 Jul 19:33, 23.2K) → #9 long-form clip (22 Jul 15:53, 112K). 4.8x, different content, so it is not a clean hook test.

**What the tests say (EVIDENCE + INFERENCE)**
- In every cluster with a gap over 10x, the winner opens with a **question the viewer answers silently** (a quiz, a repeated personal question, or a money offer) and the loser opens with a **statement or a dare**.
- The body did not change; the first 5 to 8 seconds decided reach (consistent with playbook §0).
- Reposting the same cut does not reliably help (#59 → #47 2.2x; #21 → #7 4.2x).

---

## Cross-card patterns (ranks 1 to 23)

**Formats (from `reel_labels.tsv`)**
- Skits: 8 (#1, #2, #3, #6, #11, #13, #17, #20). Narrator: 6 (#5, #14, #15, #16, #19, #22). Rapid-fire: 2 (#4, #10). Quiz: 2 (#7, #21). Countdown 1 (#8), list 1 (#12), story 1 (#18), long-form clip 1 (#9), teaser 1 (#23).
- The top 3 are all Swetha skits.

**Hook types used by the 16 hits**
- Guess ladder or quiz with the obvious guess killed: #1, #2, #6 (price ladder), #7.
- Interrogation loop: #4, #10.
- Self-check: #5, #8, #12.
- Two contrasting numbers: #2, #14, #15, #16.
- Hypothetical money offer: #13.
- Pointing hook at an odd object: #3, #15.
- News flash about your pocket: #11.
- Fandom: #9.
- EVIDENCE: none of the 16 hits opens with a dare ("nambuveengala") or with the answer.

**Timing**
- 12 of the 23 went out 16:00 to 17:59 IST, but 31 of the 47 unique scripts also did, so this is the house default, not a winning secret.
- Two top-10 hits were morning posts (#8 at 09:29, #10 at 10:01).
- Breakouts #1 and #2 were 2 days apart in late May, in the war and inflation mood.
- News-pegged reels went out close to their event: #4 and #10 on the day of and the day after the Banks long-form; #9 one day and #23 two days before the Jana Nayagan release; #22 one day after the CM swearing-in; #13 eight days before the Jio IPO opened; #11 probably within days of RBI's annual report (INFERENCE, date not in the files). In contrast #1 came 36 days after its news and #7 about 155 days after, and both still hit: a strong hook beat a fresh peg.

**CTA and engagement**
- Highest comments per view: #13 (0.285%, "Jio" gate), #23 (0.228%, "CM" gate), #10 (0.115%, "NUKE" gate), #8 (0.079%, "is your job here").
- Lowest: #3 (0.005%) and #6 (0.006%), both "check the description"; #11 (0.006%) with an off-topic puzzle.
- Highest like rates: #2 (7.19%), #15 (5.37%), #19 (4.92%), #17 (4.82%), #16 (4.64%), #9 (4.48%). A high like rate does not predict reach (#15 to #19 sit at 33K to 55K).
- No reel in the top 23 has a sponsor.

**Numbers per reel**
- The two breakouts use about 3 numbers each; the "ledger" reels (#16 with ~14, #14 with 7) got 5 comments each.

**Fact flags to fix before reuse (EVIDENCE from playbook Appendix C, plus INFERENCE marked in the cards)**
- #7/#21 electrostatic vs electromagnetic; #16 central excise (about 20 to 22, not 12); #19 the 55% youth-smoking claim; #5 old NFHS data called "new" and the 2001 cohort (INFERENCE); #10 the "only 3% is in your account" overstatement (INFERENCE); #11 the "2012 trial" and the national switch to plastic notes (INFERENCE); #12 promises 8 items but speaks 4.

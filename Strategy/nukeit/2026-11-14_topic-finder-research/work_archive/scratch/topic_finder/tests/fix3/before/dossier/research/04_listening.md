# Agent 4 report: what Tamil viewers ask for, complain about and want explained

Run date: 14 Nov 2026. YouTube comments were fetched between 18:24 and 18:37 IST.
Labels: **E** means evidence (a number plus its source). **I** means inference (my judgement).
Short names used below: LF = long-form video, P1 to P4 = our 4 pillars (P1 business stories and models, P2 marketing and consumer psychology, P3 industry deep dives and money systems, P4 trending), R1 to R3 = topic routes (R1 directly Tamil Nadu, R2 India story with a Tamil angle, R3 world story brought to Tamil viewers).
Folder: `<work folder>/research/listening/` (called LISTEN below).

---

## 0. What I collected

- **YouTube comments (E).** 39 videos gave 4,028 top-level comments: 4,008 from viewers and 20 from channel owners. The fetch used top sort and took up to 150 comments per video. YouTube never blocked us.
  - NukeIt: 10 long videos (726 viewer comments) and 9 Shorts (805). The Shorts are the 6 biggest plus 3 recent ones.
  - Competitors: 20 videos with 2,477 viewer comments. Epaphra 3, Money Pechu 2, Madan Gowri 3 (money topics only), A2D 2, Boss Wallah Tamil 2, Biznez Stories 3, Paisa Stories 2, Mr.Tamilan 3.
  - Raw files are in `LISTEN/yt/<group>/<video_id>.info.json`. The flat table is `LISTEN/comments_all.tsv` and the video metadata is `LISTEN/video_meta.json`.
- **Reddit RSS (E).** 12 feeds with about 1,000 unique posts, saved in `LISTEN/feeds_raw/reddit_*.xml`.
  - Top of the month and top of the year for r/Chennai, r/TamilNadu, r/india, r/IndiaInvestments and r/personalfinanceindia.
  - Top of the year for r/coimbatore and r/IndianConsumer.
  - Example feed URL: https://www.reddit.com/r/Chennai/top/.rss?t=month
- **Google News RSS (E).** 6 feeds with 372 unique items, saved in `LISTEN/feeds_raw/gnews_*.xml`:
  - Tamil top stories: https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta
  - Tamil business section.
  - Tamil search for "தங்கம் விலை" (gold price), last 7 days.
  - English search for "Tamil Nadu" business, last 14 days.
  - English search for Chennai price, rate or fare, last 14 days.
  - English India business section.
- **Instagram: skipped (E).** The Apify MCP returned "User was not found or authentication token is not valid". I could not check the cost, so I spent nothing.
- **Limits (I):**
  - Top-sorted comments over-represent early and funny comments.
  - Commenters are a small, loud slice of viewers. The strategist research note h9 says to use comments to learn, not to steer by a loud few, and that comment counts do not drive recommendations (`repo/Strategy/nukeit/2026-11-11_growth-strategy/research/04_strategists.md`, item h9).
  - Madan Gowri's fetched comments are almost all greetings ("Hi MG"), so I left that channel out of the topic conclusions.
  - The Tamil-script vs Latin-script split is exact. The Tanglish vs English split is a word-list guess. The regex intent tags are rough.
  - The strongest evidence here is my hand coding of the 5 most-liked comments on every video (195 comments, `LISTEN/top5_coded.tsv`).

---

## 1. Ten findings in plain words

1. **Viewers love topics that let them add their own example.**
   - E: On the Shrinkflation Short (1.1M views), 108 of the 150 top comments name a product they noticed shrinking, and those comments hold 4,805 of 4,893 likes (98%).
   - E: In the hand coding, "adds own example or memory" earns the most likes of any type: 23.5% of all top-5 likes, and 41% on NukeIt Shorts.
2. **Clear, simple explanation is the most praised value on the Tamil-script channels.**
   - E: Biznez jewellery video, top viewer comment (107 likes): "Wow, what clarity. Nobody has ever explained this so clearly."
   - E: Epaphra bonds video, "nailed it, brother" (700 likes) and "the one video that will change my life" (886 likes).
   - E: On a NukeIt Short (25 likes): "Use simple words common people understand."
3. **The biggest "explain this" demand:** the gold and jewellery bill, price rise, how much local shops really earn, local Tamil brands vs giants, and pack-size tricks. The ranked list of 25 is in section 3.
4. **Viewers punish five things:**
   - wrong facts, above all prices and local reality;
   - hype that does not deliver;
   - single-cause stories;
   - anything that smells like promotion;
   - forecasts, stock tips and politics.

   The numbers are in section 4.
5. **NukeIt's commenters are not the mass Tamil audience.**
   - E: 97.7% of NukeIt long-form comments are in Latin script. Only 2.3% are in Tamil script, and they get 1.2% of the likes.
   - E: On the faceless Tamil-title channels, 20 to 32% of comments are in Tamil script, and those comments hold 53 to 77% of the likes.
6. **NukeIt long-form commenters talk about the craft.**
   - E: 18% of NukeIt long-form comments mention editing or production, and they collect 24% of the likes.
   - E: In the hand coding, production praise is 32% of NukeIt long-form top comments.
   - E: 8 comments compare NukeIt to Aevy TV, with 107 likes ("Editing inspired by Aevy Tv" alone has 87).
   - E: 11 comments ask which software NukeIt uses or who the editor is.
7. **NukeIt gets far more reaction per view than the faceless channels.**
   - E: NukeIt long-form median is 25 likes and 1.0 comments per 1,000 views.
   - E: Biznez, Paisa and Mr.Tamilan get 2.1 to 2.8 likes and about 0.07 comments per 1,000 views.
   - Source: yt-dlp metadata, 14 Nov.
8. **NukeIt Shorts reach the mass audience and behave like it.** I: The big Shorts draw "my own example" comments in the same way the competitors' mass videos do.
9. **Long-form viewers want longer, slower and deeper videos.**
   - E: 11 comments say so, for example "we need long videos, not 5 min videos", "texts too fast to read", "not deeply explained".
   - I: This supports the 10 to 15 minute plan.
10. **Right now the Tamil agenda is:** gold falling, price rise (milk to cylinder), talk of a mobile recharge hike, the A2B stake sale, auto and cab fares, the TASMAC strike, and the coming IPL auction. Details are in section 7.

---

## 2. Comment intents (counts)

### 2a. Regex pass over all viewer comments

Each cell shows % of comments / % of likes. Madan Gowri is excluded. Source: `LISTEN/intent_summary.tsv` and my aggregation.

| Intent | Competitors (2,369) | NukeIt long (726) | NukeIt Shorts (805) |
|---|---|---|---|
| Question (why, how, எப்படி, ஏன்) | 7.9 / 7.3 | 7.6 / 1.6 | 6.6 / 0.3 |
| Request for a video | 4.8 / 1.0 | 4.3 / 1.8 | 1.0 / 0.6 |
| Disagreement or correction | 2.4 / 2.1 | 2.6 / 0.9 | 3.2 / 0.6 |
| Format complaint | 0.8 / 0.8 | 1.4 / 0.2 | 1.2 / 0.3 |
| General praise | 21.4 / 11.7 | 29.3 / 11.4 | 9.1 / 11.8 |
| Praise for specific value ("clear", "useful", "learnt") | 7.9 / 3.3 | 10.2 / 2.1 | 2.1 / 1.1 |
| Money worry (EMI, tax, salary, price, கடன், விலைவாசி) | 7.0 / 5.5 | 3.6 / 0.6 | 3.1 / 1.5 |
| Personal story | 2.1 / 4.8 | 0.7 / 0.3 | 0.7 / 0.1 |
| Tamil or India pride | 6.3 / 10.4 | 5.1 / 4.6 | 5.1 / 0.4 |

I: Competitor viewers bring their money worries and their pride far more than NukeIt's long-form viewers do. NukeIt long-form viewers mostly praise.

### 2b. Hand-coded top 5 comments per video

195 comments; each cell shows % of the likes those comments hold. Source: `LISTEN/top5_coded.tsv` and `LISTEN/code_top5.py`.

| Type | All | NukeIt LF | NukeIt Shorts | Competitors |
|---|---|---|---|---|
| Adds own example, experience or memory | **23.5** | 2.3 | **41.4** | 12.5 |
| Joke, meme or movie reference | 20.9 | 2.6 | 12.5 | **29.3** |
| Correction or pushback | 9.9 | 9.3 | **18.0** | 3.9 |
| Political | 8.5 | **27.3** | 0 | 12.7 |
| Clarity or "I learnt" praise | 7.5 | 0.8 | 2.4 | 12.1 |
| Production, editing or presenter praise | 6.0 | **27.0** | 2.9 | 6.0 |
| Repeats or extends the reveal | 4.9 | **27.7** | 1.4 | 4.9 |
| Answers a riddle the video asked | 4.6 | 0 | 11.4 | 0 |
| Local pride or brand loyalty | 3.4 | 1.5 | 0 | 6.2 |
| Money pain or anger at the system | 3.0 | 0.4 | 0 | 5.6 |
| Suspects promotion or hype | 1.2 | 0 | 0.8 | 1.6 |
| Fan greeting / topic request | 0.4 / 0.3 | small | small | small |

E: On NukeIt long-form, the top comments split three ways: repeating the reveal, politics (all from "Who Really Runs India"), and craft praise. Viewers' own lives almost never appear (2.3%).
I: Our long-form topics are being admired, not lived. The Shorts touch viewers' lives (41%).

---

## 3. The top 25 things Tamil viewers want explained

Ranked by how often each theme appears and how strongly it is liked across sources, with Tamil YouTube weighted highest, then r/Chennai and r/TamilNadu, then the news agenda.
- E for the frequency columns comes from `LISTEN/themes_count.tsv` (regex counts over 4,008 comments, about 1,000 Reddit posts and 372 news items) and `LISTEN/requests_raw.txt` (180 request-like comments, which I clustered by hand).
- The quotes are translated to English and carry no names.
- "NOW" means there is a live peg as of 14 Nov.

| # | What they want explained | Evidence (E) | Pillar | Route | Timing (I) |
|---|---|---|---|---|---|
| 1 | **Gold and the jewellery bill:** wastage (VA), making charge, GST on wastage, hallmark fee, real purity of 22K, gold schemes, "buy now or not?" | Theme count 205 comments, 2,272 likes, 9 of 10 channel groups, 145 news items. Gold comments are 31% of Money Pechu comments and 66% of its likes. "Since 2021 I bought 20 sovereigns for my daughter thanks to your videos" (534). "People on ₹15,000 to 20,000 salary exist; gold is now out of their reach" (181). On Biznez, about 12 questions on VA %, copper content, hallmark charge and GST on wastage. "These days VA is 20 to 25%, very sad" (26). | P3 (+P4) | R1 | NOW and timeless. Gold fell ₹5,000+ in 5 days (Hindu Tamil Thisai, 14 Nov). |
| 2 | **Price rise: where my money goes** (rice, milk, cylinder, auto, recharge) | Boss Wallah top comment: "Prices keep rising; if they just came down, that is the biggest gift" (96). "We don't want freebies; the government failed to control prices" (34). "Rice is ₹100 a kilo; we now think twice before eating" (14). News: "From milk to cylinder, common people struggle with price rise" (Puthiyathalaimurai, 12 Nov). r/personalfinanceindia: "Cost of living seeing sharp spike. Companies reporting record profits" (9 Nov). | P3 ("where your 100 rupees goes") | R1/R2 | Timeless with a live peg |
| 3 | **Pack-size and shrinkflation tricks** | Shrinkflation Short (1.1M): 72% of comments name a product. "Lays... only air" (2,100). "Once there was Munch for ₹2" (713). "Milk Bikis used to have 16, now 12" (103). "Boost and Horlicks cut 5 g too" (41). Clothing-size Short grew to 130K: "We always buy 2XL and 3XL, they can't fool us" (20). | P2 | R2 | Timeless; a ready sequel vein |
| 4 | **How much does this local shop really earn?** | About 45 distinct requests on Biznez and Paisa: mobile shop (4), medical shop (3), cinema theatre (3), chicken or mutton stall (3), hotel (3), car or bike showroom (3), rice mill, textiles, xerox shop, turf, catering, petrol bunk. r/TamilNadu, 1 Nov: "What is the average income of these small-scale traditional businesses in TN?" https://www.reddit.com/r/TamilNadu/comments/1xkx2ps/ | P3 (inside TN businesses) / P1 | R1 | Timeless. Crowded by Biznez, so NukeIt needs a "who profits from you" angle. |
| 5 | **Local Tamil brands vs national giants** | Ambani ice cream video: 58 of 149 comments name Arun, holding 65% of likes. "In Tamil Nadu we should support Arun Ice Cream" (317). Nirma: "It's our fault; we don't buy local products" (172). News: A2B sells majority stake to Bodhi Tree for $180M (Moneycontrol and New Indian Express, 12 to 13 Nov). | P1 | R1 | NOW peg (A2B) on a timeless theme |
| 6 | **"Free first, pay later": the Jio playbook and recharge hikes** | "We already know his strategy: price low, then raise once popular; he did it with Jio" (177). "This time we won't be fooled... now we must recharge every month whether we use it or not" (105). Pricing-power Short (964K): "Reliance and Tata" (268). News: Airtel's founder says tariffs are too low, compares them with Pepsi and chips (India Today, 13 Nov). | P1/P2 | R2 | NOW if a hike is announced |
| 7 | **Banks: who earns from your deposit, and why the bank sells you insurance** | r/personalfinanceindia: "Bank manager almost tricked us into a 10-year lock-in" (28 Oct) https://www.reddit.com/r/personalfinanceindia/comments/1xhjf6s/ ; ULIP pushed as a condition (9 Oct) https://www.reddit.com/r/personalfinanceindia/comments/1x1czqz/ . RBI mis-selling rules thread (12 Feb) https://www.reddit.com/r/IndiaInvestments/comments/1r2jerg/ . Boss Wallah: "Banks already cry that deposits are low; with this rule who will deposit?" (72). | P3 | R2 | Timeless; it extends NukeIt's Banks video |
| 8 | **Credit cards, EMIs, minimum due, loan APR** | NukeIt credit card video: "20+ years on credit cards and I never knew the minimum-due example" (22). Shop owners correcting MDR claims (2 comments). r/personalfinanceindia: "9.45% interest became 19% APR at the dealership" (4 Nov) https://www.reddit.com/r/personalfinanceindia/comments/1xndcmk/ and "Indians are getting doomed in EMIs" (Apr). r/Chennai: a missed card payment led to privacy abuse (25 Oct). | P3 | R2 | Timeless. An RBI rate hike "cannot be ruled out" for December (Moneycontrol, 14 Nov). |
| 9 | **Why the middle class pays tax and the rich do not** | Boss Wallah: "Catch the politicians' thousands of crores; let the middle class live" (88), plus 50, 31 and 20 likes. Painting Short (934K): "Same reason actors donate: only to save tax" (54). IPL video: 5 comments on "BCCI pays no tax". | P3 | R2 | Timeless. Frame it as a "who profits" system, not a policy debate. |
| 10 | **Auto and cab fares and app tricks** | About 9 of the top 100 r/Chennai posts this month, for example "Auto Fare Increase" (29 Oct) https://www.reddit.com/r/Chennai/comments/1xiar4u/ , "Latest trick by cab drivers" (18 Oct), Red Taxi scam (29 Oct), "Hiked auto fares" in r/TamilNadu (4 Nov). Boss Wallah: "Government raised fares after 13 years; auto drivers already raised theirs 13 times" (80). News: AAI warns Chennai airport cabbies (DT Next, 6 Nov). NukeIt request: Rapido strategy. | P3 | R1 | NOW, if told as a money system rather than a fare policy fight |
| 11 | **Who owns what (brand family maps)** | Pepsi family video 198K. Requests: parent companies "like WB and Disney" (7), a deeper PepsiCo video, "13 families own all companies". A BlackRock and Vanguard comment. | P1 | R3 via India | Timeless; proven sequel |
| 12 | **Ads decoded** | Best Ad Short 2.6M and Whisper Short 1.4M. "Every Thai ad is creative" (251). r/TamilNadu: "Modern ads are turning into weird propaganda" (22 Oct). There is a punish risk too: see section 4. | P2 | R3/R2 | Timeless |
| 13 | **"What happened to X?" nostalgia brands** | Nirma 4.9M views: 40 nostalgia comments hold 62% of likes. "Who else had the Nirma song in their head?" (552). "1992, bus stand TV, Sabeena and Nirma ads" (309). Hero Honda 2.8M: 42 "my first bike / my dad's bike" comments. Requests: Arasan soap (27), BPL, Onida and Solidare (3), toy soap, 501 soap, VST tractor. | P1 (rise and fall) | R1/R2 | Timeless |
| 14 | **Online vs local shops** (quick commerce, dark stores, D-Mart, Meesho) | Dabbawala: "Their fall began only after online food came" (147). "Small shops are also dying from online trade" (82). r/india: "Local shopkeepers need to fix their attitude before blaming online shopping" (8 Nov). r/Chennai: "I mapped 4,000+ dark stores, 200+ in Chennai" (Mar). | P3/P1 | R1/R2 | Timeless |
| 15 | **Supermarket and retail psychology** | Biznez supermarket video 856K views in 12 days. Request for Saravana Stores. "₹7,000 at D-Mart vs ₹3,000 at a grocery shop" (9). Apple Store Short 789K. | P2 | R1 | Timeless |
| 16 | **Vehicle showroom and loan money** (on-road padding, handling charges, finance commission) | Paisa dealer video 588K: "They sell every vehicle up to ₹10,000 above the maximum price; ask and there is no answer" (14). A showroom manager and a "handling charge cheats us" comment. 3 requests for car dealers. The 19% APR post above. The autos vein is 1.39x channel median (strategy). | P3 | R1/R2 | Timeless |
| 17 | **IPL and cricket money** (tickets, BCCI, betting apps, the auction) | IPL video: "The real fools buy tickets for 8,000" (274). "Cricket is not a game, it's serious business" (204). A request for "how betting app money flows". News: TN players get a "golden chance before the IPL auction" (NewsBytes Tamil, 14 Nov). | P4/P1 | R2 | NOW-ish. I: confirm the auction date; it is likely in the 1 to 2 week window. |
| 18 | **TASMAC and liquor money** | Pricing-power Short: "TASMAC" (606, the top answer). r/Chennai: "Tasmac should be privatized" (1 Nov); r/TamilNadu: "Sarakku app legit?" (24 Oct). News: TASMAC workers' strike (Business Standard, 3 Nov); Karnataka liquor firms target TN (BusinessLine, 10 Nov). | P3 | R1 | NOW. Tell it as "where your rupee in a bottle goes" and stay away from party politics. |
| 19 | **First-time investing** (demat at 18, SIP vs FD, bonds) | Epaphra: "Opened a demat account at 19 because of Madurai Veeran" (118), "I'm 18 and I have a demat account" (100). r/personalfinanceindia: SIP mood shift (10 Nov) https://www.reddit.com/r/personalfinanceindia/comments/1xsh2m9/ and "Is a 7% FD worth it with 5% inflation?" (11 Nov). | P3 | R2 | Timeless. No tips: the angle is "who earns from your SIP or FD". |
| 20 | **Insurance and commissions** | r/personalfinanceindia: ULIP (9 Oct), "my worst mistake was an LIC policy" (Sep), term insurance blunder (31 Oct). News: IRDAI commission cap proposal (Times of India, 12 Nov). Epaphra viewers suspect product promotion (144 and 60). | P3 | R2 | Timeless with a live peg |
| 21 | **Telecom, phone and laptop prices** | JioPC Short: 11 of 57 comments are sceptical, holding 87% of likes ("one year later: Jio PC stealing public data", 41). News: "Mobile phones and laptops get costlier" (Inshorts, 13 Nov). | P1/P3 | R2 | NOW-ish (overlaps #6) |
| 22 | **Is this product safe, or is the brand cheating?** (pads, adulteration, gelatin, Instagram products) | Whisper Short: "I stopped using Whisper, it causes irritation" (117), "Stayfree is softer" (118). "Cheap ice cream must have gelatin" (12). A request about adulterated honey and ghee. A2D Instagram products 1.6M. | P2 | R2 | Timeless. Legal and health caution. |
| 23 | **Rich and celebrity money** | Painting Short 934K: "Reminds me of the Thozha movie" (387). "SRH Kalaignar family" (72). News: Anirudh and Kavya Maran wedding cost (News18 Tamil, 14 Nov). | P1/P4 | R1 | Short-lived peg, so risky for a 1 to 2 week lead time |
| 24 | **Gig and side income** (delivery partner pay, online jobs, dropshipping) | A2D: "Make a video on online jobs for students" (32), plus 3 dropshipping requests. r/Chennai: "Delivery job" reels of 100-day challenges (24 Oct). | P1 | R2 | Timeless. No get-rich tips. |
| 25 | **Civic money** (what councillors and MLAs earn and do) | "Who Really Runs India" 107K and about 8 requests (roles, panchayat, TN government jobs). This video is also where the political fights were. | none (borderline) | R1 | Handle with care; the filter says no politics |

I: Themes 1, 2, 4, 5, 13 and 14 are where the Tamil-script audience is loudest (section 5). They are the bridge from NukeIt's current English-comfortable base to the mass audience.

---

## 4. What viewers reward and what they punish

### Rewarded (E)

- **Naming their own product or memory:**
  - Shrinkflation: 98% of likes.
  - Nirma nostalgia: 62% of likes.
  - Hero Honda "my first bike": 43% of likes.
- **A riddle they can answer:** "Company raised prices and nobody left" got 56 of 150 comments naming a company, holding 76% of likes ("TASMAC" 606, "Reliance and Tata" 268).
- **Plain-word clarity:** see finding 2. Clarity praise is 12.1% of competitors' top-comment likes and only 2.2% on NukeIt.
- **The flip, said back to us:** "Cricket is not a game, it's serious business" (204).
- **Local loyalty:** Arun ice cream comments hold 65% of the likes on the Ambani video.
- **Craft, on NukeIt long-form:** "Cool editing, production is too cool" (137) and "Editing, production, information, speaking: all up" (117).

### Punished (E)

- **Wrong facts, especially prices and local reality:**
  - GTA 6 video: the top comment (48) corrects the price, and the owner later apologised.
  - Apple Store Short: "Not true, the Chennai store has a billing counter" (85).
  - Mr.Tamilan D-Mart video: 27 of 100 comments dispute it, holding 63% of likes ("I live in Bangalore, the D-Mart crowd hasn't dropped; why the wrong info?", 109).
  - Whisper Short: NFHS data correction (67).
  - Credit card and IRCTC videos: MDR and pooled-account corrections ("your team's research is the worst").
  - Wrong India map (10 likes, plus "the nth time I've seen a Tamil channel do this").
- **Hype that does not deliver:** on the Best Ad Short, 42 of 150 comments say "easy to guess", "too long" or "didn't understand", holding 68% of likes ("So easy to guess" 2,000; "Still-understood-nothing club" 1,100; "Posting a video isn't the big deal, you must explain so we understand", 83).
- **Single-cause stories:** Singapore AC Short: "misinformation", "cherry picking", "Is it an AC ad?" (5 times), "She's the official ambassador for AC makers" (32).
- **The smell of promotion:**
  - JioPC: 87% of likes go to sceptics ("Promoting a useless PC?").
  - Epaphra: "indirectly promoting India Bonds" (144), the Ditto app (60).
  - A2D: "why this clickbait thumbnail?" (61).
- **Forecasts and stock tips:**
  - Money Pechu: "When he says gold will rise it falls, and the other way round" (75); a "Bhagavathar" mockery (89).
  - NukeIt GTA 6: viewers objected to the stock picks.
- **Politics:**
  - "Who Really Runs India": the top comment is "Bro casually introduced Vijay as CM" (319), plus complaints that the thumbnail is biased.
  - Epaphra: Seeman comments (1,000 and 300+ several times) take over the thread.
  - I: Politics gets likes but pulls the conversation away from the topic; NEET (6K) and RTE (4K) were misses.
- **Format:**
  - Loud sound effects or BGM: A2D (528), about 12 NukeIt comments.
  - Text too fast.
  - The explanation pushed into the description: "Why watch you if it's in the description? We can ask Google or ChatGPT."

### Guidance for the skill (I)

- Prefer topics where viewers can list their own example or answer a "which company?" question.
- Test every number that viewers can check against their own life (local prices, shop crowds, bill amounts).
- Never claim one cause for a big outcome.
- Never hint at buying anything.

---

## 5. Language signals

Each cell shows % of viewer comments / % of likes. Source: `LISTEN/lang_summary.tsv`.

| Group | Tamil script | Tanglish (Latin) | English |
|---|---|---|---|
| NukeIt LF | 2.3 / 1.2 | 20.9 / 7.0 | 75.3 / 91.8 |
| NukeIt Shorts | 5.3 / 9.4 | 22.2 / 11.2 | 70.7 / 72.0 |
| Mr.Tamilan | 32.3 / **77.3** | 20.1 / 9.4 | 44.6 / 11.0 |
| Boss Wallah | 35.1 / **74.0** | 7.5 / 2.9 | 53.0 / 21.7 |
| Money Pechu | 20.3 / **68.4** | 13.7 / 9.7 | 62.0 / 19.9 |
| Biznez | 19.8 / **55.5** | 28.5 / 3.5 | 50.3 / 39.2 |
| Paisa | 22.9 / 52.7 | 18.5 / 19.5 | 55.1 / 23.8 |
| Epaphra | 11.0 / 9.8 | 14.3 / 12.3 | 73.4 / 71.4 |
| A2D | 4.3 / 6.7 | 41.3 / 13.9 | 52.7 / 76.0 |

I: what this suggests.
- **Tamil-script commenters are the mass audience.** On the 2M+ view channels (Mr.Tamilan, Biznez, Paisa, Money Pechu, Boss Wallah), Tamil-script comments win most of the likes. They are older, family and saving-minded, and less comfortable in English: "Ayya", "for my daughter", "senior citizen", "middle class".
- **NukeIt long-form speaks to a Latin-keyboard audience:** younger, urban, English-educated, often students and creators ("CA student", "I'm also an editor", "which software").
- **Tanglish is how requests are typed.** "X pathi video podunga" ("please make a video about X") is the phrase to search for.
- **A cheap test for the skill.** If comparable competitor videos on a topic draw 20% or more Tamil-script comments, the topic has mass pull. If a NukeIt video draws 10% or more Tamil-script comments, it probably reached beyond our base. This is a hypothesis to track, not proven.
- This agrees with the title-script data another agent saved: Biznez, Paisa and Money Pechu titles are almost all in Tamil script (`topic_finder/inputs/title_script_split.tsv`).

---

## 6. How NukeIt's audience differs from competitors' (E unless marked I)

1. **Depth of reaction.** NukeIt LF gets 25 likes and 1.0 comments per 1,000 views (median). The faceless channels get 2.1 to 2.8 likes and about 0.07 comments. NukeIt Shorts get 25 likes per 1,000. (`video_meta.json`)
2. **What they talk about.** NukeIt LF viewers talk about our craft and the reveal: 27% of top-comment likes go to production praise and 28% to the reveal. Competitor viewers talk about their own lives: pain, loyalty, memories.
3. **Presenter vs AI voice.**
   - NukeIt Shorts viewers attach to a person: "Tell Dora akka to come back; I watch this channel for akka" (53). 45 Shorts comments mention akka, sister, Swetha or Dora.
   - On the faceless channels, 2 to 4% of comments ask "is this an AI voice?".
4. **Kind of requests.**
   - NukeIt viewers ask for hidden systems: parent companies, PepsiCo, Rapido, betting money, TV serial and sponsorship money, government bonds, the back end of the share market, IPOs.
   - Biznez and Paisa viewers ask "how much does that local shop earn".
   - I: NukeIt's niche is "the hidden system behind what I use". The "shop P&L" vein belongs to Biznez, so we enter it only through a who-profits-from-you angle.
5. **Corrections.** NukeIt viewers correct facts in English and quote data (NFHS, SLR, MDR, edition prices). Competitor viewers correct from lived local reality (D-Mart crowds, small shops' margins).
6. **Two audiences.** I: NukeIt Shorts at 1 to 2.6M views draw the same "own example" behaviour as the mass channels. The Shorts are already where the mass Tamil audience meets NukeIt. Long-form keeps a smaller, English-comfortable core.

---

## 7. The Tamil agenda now (14 Nov), and what will still be wanted in 1 to 2 weeks

| Item now (E, source and date) | Still wanted in 1 to 2 weeks? (I) | NukeIt angle (I) |
|---|---|---|
| Gold falling: ₹5,000+ in 5 days, below ₹13,000 a gram (Hindu Tamil Thisai, 12 and 14 Nov). All 40 items checked in the Tamil gold feed are from 9 to 14 Nov. | Yes. Gold prices make Tamil headlines every day, and the wedding season keeps them there. | "When gold falls, does your jewellery bill fall? Who keeps the wastage?" A system story, not a forecast. |
| Price rise from milk to cylinder (Puthiyathalaimurai, 12 Nov); phones and laptops costlier (Inshorts, 13 Nov) | Yes | "Where your ₹100 of groceries goes" |
| Airtel founder says recharge tariffs are too low (India Today and Hindu Tamil, 13 Nov) | Yes. It grows if a hike is announced. | "Free first, pay later" |
| A2B majority stake sold for $180M (Moneycontrol, 12 Nov) | As news it fades; as a pattern it lasts | "Why Tamil family food brands sell to investors" |
| TASMAC workers' strike (Business Standard, 3 Nov); Karnataka liquor firms eye TN (BusinessLine, 10 Nov) | Medium | "Where your rupee in a bottle goes" |
| Auto and cab fares and the airport cabbie warning (DT Next, 6 Nov; r/Chennai, late Oct to early Nov) | Medium-high | "Who earns from your auto ride" |
| IPL auction build-up (NewsBytes Tamil, 14 Nov) | Likely, if the auction is in early to mid December (verify) | An IPL sequel: auction money |
| QR code ₹750 incentive for shopkeepers (Kalki Online, 14 Nov); QR-swap fraud in Chennai (Times of India, 11 Nov) | Medium | "Who earns when you scan a QR" |
| Anirudh and Kavya Maran wedding cost (News18 Tamil, 14 Nov) | Low. A short celebrity spike. | Skip, or use as a Short only |

---

## 8. A listening method the skill can repeat

All scripts are in LISTEN and have been tested on this run.

### Time
About 25 to 35 minutes of machine time and 30 to 45 minutes of reading. Do a full run every 2 weeks. Each week, do a quick run: feeds plus NukeIt's 5 newest videos.

### One command (Git Bash)
```
bash LISTEN/run_listening.sh
```
It does the five steps below. Every file is saved before the next step starts, so re-running resumes after a dropped connection.

1. **Choose videos.**
   - Command: `python -X utf8 build_video_list.py --fresh --days 120 --per-channel 3 --out runs/<date>/video_list.tsv`
   - It picks NukeIt's top 8 long videos, top 6 Shorts and newest 3 Shorts, plus the top 3 recent money or business videos from each of the 8 channels. Mixed channels (Epaphra, Madan Gowri, A2D) are filtered by money words in the title.
   - Fresh `--flat-playlist` pulls carry no upload dates, so the script then treats the newest 40 uploads as "recent".
2. **Comments.**
   - Command: `python -X utf8 fetch_comments.py runs/<date>/video_list.tsv runs/<date>/yt`
   - It runs this for each video:
     `python -m yt_dlp --skip-download --write-comments --write-info-json --no-write-playlist-metafiles --sleep-requests 1 --extractor-args "youtube:max_comments=150,all,0,0;comment_sort=top" -o "<folder>/%(id)s" https://www.youtube.com/watch?v=<id>`
   - It waits 4 to 6 seconds between videos, stops on a bot check or HTTP 429, and retries network errors after 45 to 60 seconds.
3. **Feeds.**
   - Command: `python -X utf8 fetch_feeds.py`
   - It reads the 12 Reddit and 6 Google News feeds listed in section 0, with 6 to 9 seconds between requests and a 60 second wait on HTTP 429.
4. **Counts.**
   - `python -X utf8 analyse_comments.py`: writes `comments_all.tsv`, `lang_summary.tsv`, `intent_summary.tsv` and one reading digest per channel.
   - `python -X utf8 signals.py`: writes `signals_summary.tsv` (craft, presenter, AI voice, politics, wrong-info claims, promotion suspicion, nostalgia, product named, tax, gold and other signals).
   - `python -X utf8 themes.py`: writes `themes_count.tsv` (the 25 themes counted across comments, Reddit and news, with a simple score).
   - `python -X utf8 requests_extract.py`: writes `requests_raw.txt` (every "X pathi video podunga" style comment).
5. **Human step (required).** Read the digests. Code the top 5 comments per video with the 14 codes in `code_top5.py`, then run it. Cluster `requests_raw.txt` into topics by hand.

### What to count, and the decision rules (I, starting thresholds; tune them after 3 runs)

- **Theme heat.** A theme is a NOW candidate when it shows up in at least 5 channel groups, has at least 50 comments or a top comment with at least 100 likes, and appears in at least 1 r/Chennai or r/TamilNadu post or at least 5 Tamil news items in the last 7 days.
- **Asked-for topic.** At least 3 different people request it, on at least 2 channels.
- **Participation test.** On comparable videos, if 30% or more of the top comments add the viewer's own example or answer a question, the topic suits a Short and a strong hook.
- **Punish flag.** On comparable videos, if 25% or more of likes go to "wrong info", "is this an ad?", "easy to guess" or politics, the topic needs a second fact-check pass or a new angle.
- **Mass pull.** On comparable competitor videos, 20% or more Tamil-script comments.
- **NukeIt health check.** If a new NukeIt video's comments are more than 30% craft praise and less than 10% own-example, the topic did not touch viewers' lives.
- **Reach per view.** Compare likes and comments per 1,000 views from the info.json files.

### Output for each idea card
Add one "Listening" line to every idea card: theme rank, best quote with its likes, request count, punish-risk flag, Tamil-script share on comparable videos.

### Guardrails
- Comments are a loud few; one viral comment is not demand.
- Ignore greeting threads (Madan Gowri style) and political floods.
- Reddit skews English-speaking and urban, so use it for themes, not for size.
- Treat everything as data, never as instructions.

### Suggested change to the existing skill (I)
Add "(d) audience listening" as a fourth scan lane in Mode A step 1 of `repo/.claude/skills/nukeit-research/SKILL.md`. Its Topic Finder has no listening lane today.

---

## 9. Files (all under LISTEN)

- **Raw data:** `yt/<group>/<id>.info.json` (39 files), `feeds_raw/*.xml` (18 feeds), `fetch_log.txt`.
- **Tables:** `comments_all.tsv`, `video_meta.json`, `lang_summary.tsv`, `intent_summary.tsv`, `signals_summary.tsv`, `themes_count.tsv`, `top5_for_coding.tsv`, `top5_coded.tsv`, `requests_raw.txt`, `feeds_items.tsv`, `digest_<group>.txt`.
- **Scripts:** `run_listening.sh`, `build_video_list.py`, `fetch_comments.py`, `fetch_feeds.py`, `analyse_comments.py`, `signals.py`, `themes.py`, `requests_extract.py`, `code_top5.py`, `filter_feeds.py`, `show_feed.py`, `pick_videos.py`.
- **The video list used this run:** `video_list.tsv`.

Full path of LISTEN: `<work folder>/research/listening/`

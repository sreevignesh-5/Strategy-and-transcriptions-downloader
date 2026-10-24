# NukeIt Instagram reel cards: ranks 47 to 68 (the bottom 22 by views)

**Sources read in full for this file**
- `channels/nukeit/transcripts/reels_68_tanglish.txt` (reels #47 to #68, plus the sibling versions #4, #7, #10, #13, #21, #27, #29, #38, #39, #45 for repost comparisons)
- `channels/nukeit/data/reel_stats.json` (words, words per second, unclear marks, CTA flags)
- `channels/nukeit/data/reel_labels.tsv` (pillar, format, peg, cluster, best version, teaser)
- `channels/nukeit/data/reel_post_times_ist.tsv` (date, weekday, IST time)
- `channels/nukeit/data/instagram_reels_grid_2026-10-20.tsv` (which reels show on the public Reels tab)
- `channels/nukeit/data/video_meta.json` (long-form upload dates for the Bank and GTA pegs), `channels/nukeit/data/shorts.json` (YouTube Shorts versions of the same topics)
- Cross-check: `channels/nukeit/playbook/nukeit_scripting_playbook.md`, `channels/nukeit/research/reels_channel_decode_and_trends.md`, `docs/STATS.md`

**How to read the numbers**
- Views are the 20 Oct 2026 pull. Channel median (all 68 reels) = **12,350 views**. Median of the 47 unique scripts = 21,100.
- Channel median like rate = **3.11%** of views. Channel median comment rate = **0.053%** of views.
- **Tier rule used in every card:** hit = 2x the channel median or more (24,700+); average = 0.5x to 2x (6,175 to 24,699); miss = under 0.5x (below 6,175).
- **Timestamps are estimates.** The transcript has no timing. Each `~[m:ss]` is the word position divided by that reel's own speaking rate. Where most of the audio is `[unclear]` (#51, #53, #58) I give the order of beats only.
- Lines tagged `[unclear]` are never quoted. Numbers marked `[?]` would be uncertain (none of the reels in this range carry a `[?]` tag; uncertainty here comes from `[unclear]` gaps).
- "Evidence" = taken directly from the data files or transcript. "Inference" = my reading of why, not proven by the data.
- No sponsor appears in any of the 22 reels. Heading 10 says so once per card.

---

## Summary table (ranks 47 to 68)

| Rank | Code | Label | Posted (IST) | Sec | Views | Like % | Comm % | x median | Tier | On public grid? | Repost cluster |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 47 | DeZFEHuDRT- | Bank "Dei" skit A | Mon 12 Oct 16:31 | 34 | 7,323 | 3.39 | 0.724 | 0.59 | average (low) | yes | Bank |
| 48 | DaAcEe0P6W8 | Brazil card repost | Thu 25 Jun 16:46 | 64 | 7,247 | 2.93 | 0.097 | 0.59 | average (low) | yes | Brazil |
| 49 | DZUn9jyPBlY | Metro daily cost | Mon 8 Jun 16:23 | 55 | 7,091 | 3.60 | 0.056 | 0.57 | average (low) | yes | none |
| 50 | DeUG3Sdgoej | Bank long-form cold open | Sat 10 Oct 18:11 | 49 | 6,475 | 3.85 | 0.154 | 0.52 | average (low) | yes | Bank |
| 51 | DZZywOlPv89 | Newspaper size tax | Wed 10 Jun 16:34 | 49 | 6,372 | 3.48 | 0.016 | 0.52 | average (low) | yes | none |
| 52 | DemAi4bDzss | Bubble wrap wallpaper | Sat 17 Oct 17:02 | 48 | 6,138 | 3.39 | 0.179 | 0.50 | miss (borderline) | yes | none |
| 53 | DZKRp3UPhUV | Dubbed movie clip | Thu 4 Jun 15:56 | 49 | 6,045 | 2.40 | 0.033 | 0.49 | miss | yes | none |
| 54 | DZ7QfX9vBY- | Uber illegal start | Tue 23 Jun 16:28 | 46 | 5,547 | 3.41 | 0.054 | 0.45 | miss | yes | none |
| 55 | Dd6Vdt-PKNP | GTA 5, 13 years | Wed 30 Sep 17:58 | 32 | 4,810 | 3.56 | 0.208 | 0.39 | miss | yes | GTA |
| 56 | DeeRXQPCUxJ | Dubai DIFC | Wed 14 Oct 16:55 | 78 | 4,444 | 3.78 | 0.000 | 0.36 | miss | yes | none |
| 57 | DeYkUoim9g5 | JioPC narrator | Mon 12 Oct 11:45 | 44 | 3,554 | 2.67 | 0.338 | 0.29 | miss | no | JioPC |
| 58 | DeUWRCCjAoZ | Bank 3% cut | Sat 10 Oct 20:25 | 52 | 3,492 | 1.66 | 0.172 | 0.28 | miss | no | Bank |
| 59 | DeWLr7dgO2G | Bank "Dei" skit B | Sun 11 Oct 13:31 | 34 | 3,269 | 1.96 | 0.214 | 0.26 | miss | no | Bank |
| 60 | DeHbmc1E1fO | AI age, early ask | Mon 5 Oct 20:02 | 47 | 3,089 | 2.40 | 0.032 | 0.25 | miss | no | AIage |
| 61 | Dd_gc0-kxG3 | Dress (Halo) v2 | Fri 2 Oct 18:10 | 52 | 2,731 | 2.49 | 0.000 | 0.22 | miss | no | Dress |
| 62 | DeLZ9hPk2QY | UPI v1 | Wed 7 Oct 09:05 | 55 | 1,946 | 3.08 | 0.154 | 0.16 | miss | no | UPI |
| 63 | DeL948_ji8Y | UPI soundbox hook | Wed 7 Oct 14:18 | 51 | 1,693 | 2.72 | 0.118 | 0.14 | miss | no | UPI |
| 64 | DeHFfbFElqE | AI age, Swetha 10 yrs | Mon 5 Oct 16:49 | 47 | 1,675 | 3.22 | 0.000 | 0.14 | miss | no | AIage |
| 65 | DeD_xyTgTop | TOTO "nambuveengalaa" | Sun 4 Oct 12:01 | 73 | 1,655 | 2.90 | 0.000 | 0.13 | miss | no | TOTO |
| 66 | DeGZlzZDPaG | AI age, Swetha "pannuviyaa" | Mon 5 Oct 10:25 | 47 | 1,484 | 2.83 | 0.000 | 0.12 | miss | no | AIage |
| 67 | Dd_X2zziUgX | Dress (Halo) v1 | Fri 2 Oct 16:55 | 50 | 1,465 | 3.48 | 0.000 | 0.12 | miss | no | Dress |
| 68 | DeDupqKk_5L | TOTO answer-first | Sun 4 Oct 09:31 | 74 | 1,298 | 2.47 | 0.077 | 0.11 | miss | no | TOTO |

**Range facts (evidence)**
- The 22 reels together have 88,843 views (1.8% of the channel's 4.87M) and 133 comments. Their median is 3,523 views.
- 16 of the 22 are members of a repost group (Bank x4, AIage x3, TOTO x2, UPI x2, Dress x2, Brazil, GTA, JioPC). Only 6 are stand-alone scripts: #49, #51, #52, #53, #54, #56.
- The 10 reels on the public Reels tab (#47 to #56) have a median of 6,255 views. The 12 that are not on the tab (#57 to #68) have a median of 1,820.
- None of the 22 reaches the channel median. 5 are "average (low end)" (#47 to #51, 0.52x to 0.59x) and 17 are misses (#52 to #68, under 0.5x).

---

## Card #47: DeZFEHuDRT- "Bank Dei skit A"

**1. Basics**
- id DeZFEHuDRT-; label "Bank Dei skit A"; Mon 12 Oct 2026, 16:31 IST; 34 s; 85 words at 2.5 words/s; 0 unclear marks.
- 7,323 views; 248 likes (3.39%); 53 comments (**0.724%**, about 13.7x the channel median comment rate and the highest in ranks 47 to 68).
- 0.59x the channel median: **average (low end)**. On the public grid (position 7). Age at the pull: 8 days.

**2. Topic & peg**
- Subject: fractional reserve banking (P2, "Your money & the system").
- Peg: LF-peg. It promotes the long-form "The Truth About Banks Nobody Explains" (uploaded 10 Oct 2026; 12,843 views and 23 comments at the pull). Posted 2 days after the long-form.
- Why for a Tamil audience (inference): everyone has a savings account, and "where is my money" is a fear every family shares.

**3. Angle**
- Thesis: "Your ₹100 balance is not in your account: only ₹3 is; ₹97 is lent out."
- Promise: the full long-form explains how banks work and profit.
- Stakes: your money is in "someone else's account".

**4. Hook**
- ~[0:00] "Dei, unnoda bank account-la evvalavu kaasu irukku?" Second voice ~[0:03]: "100 rupaa irukkum."
- ~[0:04] "Appadinnu yaar sonnaa?" then ~[0:05] the reveal: 3 rupees here, 97 in someone else's account.
- Type: question to a character + one killed guess + shock number. Topic (bank account) is in the first 4 words.
- First pattern interrupt: the disbelief echo ~[0:12] "Ennadi solra?"

**5. Structure (beat map)**
| Time | Beat | Job |
|---|---|---|
| ~0:00-0:04 | Question and the friend's guess (₹100) | Make the viewer answer in their head |
| ~0:04-0:12 | Guess rejected, 3 vs 97 reveal | Shock |
| ~0:12-0:13 | "Ennadi solra?" | Voice the viewer's disbelief |
| ~0:13-0:20 | 97% goes to loans or "business development" | One-line mechanism |
| ~0:20-0:34 | Long-form pitch and NUKE gate | Funnel (about 40% of the runtime) |
- Core answer lands at ~0:05. One question only.

**6. Storytelling devices**
- Two-person "Dei" skit; the second voice plays the viewer. "Ennadi" is addressed to a woman, so the second voice is probably Swetha (inference).
- Concrete unit: ₹100 turned into ₹3 and ₹97 (contrast pair).
- No analogy, no cinema reference, no joke.

**7. Research & evidence**
- 4 numbers: 100, 3, 97, 97%. No source named; no "report padi" style sourcing.
- Simplification: a reserve ratio is turned into rupees out of ₹100.
- Fact flag (inference, verify before reuse): the cash reserve ratio is only one rule. Banks must also hold government securities (SLR), so "97% is lent out" is a simplification. The sibling #10 says "loan-aavo, illa vera engaiyaavadhu bank invest", which is closer.

**8. Retention mechanics**
- The only knot closes by ~0:20. No re-hook. The open loop ("bank eppadi profit panraanga") is pushed to the long-form.
- Direct address in the intimate singular ("unnoda", "un").

**9. Persona & voice**
- Friend banter. Signature: "Dei" opener; "NUKE" keyword.
- Language mix (estimate): about 30% English (bank account, balance, percentage, money, loan, business development, profit, long form video, channel, link, comment).
- Short turns, quick energy.

**10. Monetisation & CTA**
- No sponsor.
- ~[0:20] "full long form video-va Nuke It channel-la upload pannirukkom", then the gate "NUKE comment pannidunga" (comment a keyword to get the link by DM). No subscribe or share ask. The gate is the ending line.

**11. Payoff**
- Repeatable line: "Of your ₹100, only ₹3 is in the bank."
- No practical advice in the reel (deposit insurance and safety layers are held for the long-form). Emotional landing: mild alarm, left open on purpose.

**12. Why it performed as it did**
- Evidence: the word-for-word twin #59 got 3,269 views (posted 27 h earlier, Sun 13:31, not on the grid). The two "rejected-answer loop" versions of the same reveal got 167K (#4) and 110K (#10). The comment rate here (0.72%) is 6 to 12x the loop versions (0.06% and 0.115%).
- Inference: the reveal at ~0:05 spends the whole payoff before the viewer is invested. The loop versions ask "how much is in your account?" 7 times and reject every answer, so the reveal lands at about 15 to 20 s and the repetition itself is the pattern interrupt. The high comment rate says the NUKE gate converts well among the smaller, warmer audience that this grid post reached.
- **Most replicable lesson:** when one shocking fact carries a long-form promo, delay it with a rejected-answer loop. The same fact said at 0:05 got 15 to 23x fewer views than the loop.

---

## Card #48: DaAcEe0P6W8 "Brazil card repost"

**1. Basics**
- id DaAcEe0P6W8; Thu 25 Jun 2026, 16:46 IST; 64 s; 195 words at 3.05 words/s; 2 unclear marks.
- 7,247 views; 212 likes (2.93%); 7 comments (0.097%).
- 0.59x median: **average (low end)**. On the grid (position 27).

**2. Topic & peg**
- Subject: Brazil's "Transparency Card", built by the ad agency AKQA with a news portal. A politician's spending of public money appears as a notification from a card in Apple Wallet or Google Wallet (P4, policy and civic).
- Peg: timeless label. It is a repost of #39 (posted Mon 18 May, 38 days earlier). The data does not give the date of the Brazil campaign, so the days-after-news gap is unknown.
- Why Tamil (inference): anger about corruption and "where does our tax go" is universal; the phone mechanic is easy to picture.

**3. Angle**
- Thesis: "What if your phone pinged every time a politician spent your money? Brazil already does it."
- Promise: how the tool works and what it achieved. Stakes: Brazil loses over 40 billion dollars a year to corruption (stakes are Brazil's, not the viewer's).

**4. Hook**
- ~[0:00] "Oru politician namma kaasa selavu pannumbodhu notification vandhaa, epdi irukkum?"
- ~[0:03] "Yes, idha Brazil-la pannirukkaanga." Then a subscribe ask with a reason ~[0:05]: "first time kelvi padureengannaa".
- Type: hypothetical (what-if) question. Topic stated at 0:00. First interrupt: the subscribe ask at ~0:05.

**5. Structure**
| Time | Beat | Job |
|---|---|---|
| ~0:00-0:05 | What-if question, "Brazil did it" | Hook |
| ~0:05-0:09 | Subscribe ask | Follow |
| ~0:09-0:18 | Official budget vs 40 billion dollars lost | Stakes |
| ~0:18-0:26 | AKQA plus news portal built "Transparency Card" | Who |
| ~0:26-0:44 | "vera level matter": wallet card, notification within 5 s | Mechanism (core answer) |
| ~0:44-0:54 | "Result enna theriyuma?" Not solved, but 4,30,000 users and journalists use it | Honest outcome |
| ~0:54-1:04 | Comment, share, follow | CTA |
- 3 sub-questions: what, how, what happened.

**6. Storytelling devices**
- Analogy: it adds to your phone "oru credit card maadhiri".
- Honest caveat ("Corruption full-aa-laam ozhiyala") builds trust.
- Contrast: official budget vs a 40 billion dollar leak.
- What changed vs #39: "Swetha," and the joke "Avlo dhaan, niraya messages" were dropped; "udaikka" became "thadukka". No humour is left.

**7. Research & evidence**
- 3 numbers: 40 billion dollars, 5 seconds, 4,30,000 people. Named actor: AKQA. Unnamed: the news portal. Journalists' use cited as the result.
- No sourcing phrase. Fact flag: verify the 40 billion figure and the 430,000 user count before reuse.

**8. Retention mechanics**
- Re-hooks: ~[0:26] "Idhula vera level matter ennannaa", ~[0:44] "Result enna theriyuma?"
- Direct address: the viewer picks "ungalukku thevaiyaana politician".

**9. Persona & voice**
- Civic explainer. Signature phrases: "vera level", "marakkaama".
- About 35% English (estimate). Medium-length sentences, even energy.

**10. Monetisation & CTA**
- No sponsor. Subscribe at ~0:05. Comment prompt ~0:54 "India-ku thevaiyaa illaiyaa-nu comment-la sollunga".
- Share framed as civic action: share it so it can come to India. The closing follow ask is cut off in the audio.

**11. Payoff**
- Repeatable: "In Brazil your phone shows what a politician spends; journalists use the data."
- No practical step for an Indian viewer. Emotional landing: aspiration mixed with frustration.

**12. Why it performed as it did**
- Evidence: #39 (Swetha plus joke) got 10.3K, 514 likes (5.0%) and 14 comments. This plain repost got 7.2K, 2.93% likes and 7 comments: a 1.42x gap, inside the noise floor. The YouTube Shorts versions got 23K and 29K. P4 policy reels have the channel's lowest unique-script median (12,900).
- Inference: a foreign civic story with no rupee stake for the viewer, and a yes/no opinion CTA (these get 3 to 14 comments on this channel). Removing Swetha and the joke removed the only emotion; the like rate drop (5.0% to 2.9%) fits that.
- **Most replicable lesson:** a civic-tech story needs the viewer's own money in line 1 ("unga MLA unga tax-a selavu panna..."), and a repost without one logged change teaches nothing.

---

## Card #49: DZUn9jyPBlY "Metro daily cost"

**1. Basics**
- Mon 8 Jun 2026, 16:23 IST; 55 s; 134 words at 2.44 words/s; **9 unclear marks**.
- 7,091 views; 255 likes (3.60%); 4 comments (0.056%). 0.57x median: **average (low end)**. On the grid.

**2. Topic & peg**
- Subject: what one day of food, rent and travel costs in 7 metros (P2). Evergreen.
- Why Tamil (inference): many viewers move to Chennai or Bangalore for jobs; the Chennai figure invites local pride.

**3. Angle**
- No flip. Promise: a ranked list of costs. Stakes: weak (planning a move or a trip).

**4. Hook**
- The opening line is a utility promise ("this video is for you"; that line is tagged unclear, so not quoted). Clean part ~[0:02]: "metro cities-la evlo aagum-nu indha video-la solren."
- ~[0:10] subscribe ask: "So, marakkaama Nuke It-a subscribe pannikonga."
- Type: utility promise plus countdown. Topic by ~0:02. The countdown starts at ~0:13.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:10 | Promise |
| ~0:10-0:13 | Subscribe ask (before any value) |
| ~0:13-0:42 | Countdown 7 to 2, about 5 s per city |
| ~0:35 | Chennai beat: "Chennai irukku, per day-ku 1000 rupees aagudhu, per month-ku 30000, kammi dhaan" |
| ~0:42-0:49 | No. 1 Mumbai, ₹2,000 a day, ₹60,000 a month |
| ~0:49-0:55 | Share ask |
- The core answer (No. 1) lands at ~0:42. 7 mini-chapters.

**6. Storytelling devices**
- Countdown only. Local anchor: Chennai, introduced as "ours" with pride ("kammi dhaan"). No story, analogy or humour.

**7. Research & evidence**
- About 12 readable figures (Kolkata 900/27,000; 1,150/34,000; 32,000; Delhi 40,000; Bangalore 1,400/42,000; Chennai 1,000/30,000; Mumbai 2,000/60,000). Each day figure x30 matches its month figure.
- No source. **Fact flag (evidence from the transcript):** the ranking is broken. Rank 6 (34,000) is above rank 5 (32,000), and Chennai (30,000) is placed between Bangalore (No. 2) and Mumbai (No. 1) while Delhi (No. 4) is 40,000. The playbook logs the same error.

**8. Retention mechanics**
- The countdown is a built-in open loop, but there is no suspense line before No. 1, no question to the viewer and no surprise at the top (Mumbai is everyone's guess).

**9. Persona & voice**
- List reader. About 40% English (estimate: numbers, per day, per month, metro cities). Flat delivery (inference from a number-only script).

**10. Monetisation & CTA**
- No sponsor. Subscribe at ~0:10, before value. Share ask ~[0:49]: "adhigamaa travel panra unga friend-ku share pannidunga" (a named friend type). No comment prompt.

**11. Payoff**
- Repeatable: "Mumbai costs about ₹2,000 a day; Chennai about ₹1,000." Useful as a budgeting reference. Emotional: Chennai pride.

**12. Why it performed as it did**
- Evidence: 7.1K and 4 comments. The YouTube Short "Expensive Cities: What You Actually Spend" got 76K (10.7x). The channel's best countdown (#8 burnout jobs) got 118K.
- Inference: the No. 1 is obvious, there is no guess and no self-check ("is your job on it"), the ask comes before any value, the broken order hurts trust, and 9 unclear marks suggest noisy audio. Search-led YouTube Shorts viewers wanted the list; Instagram feed viewers needed a reason to stop.
- **Most replicable lesson:** a countdown works only when No. 1 is a surprise or is the viewer's own group, with a suspense line just before it ("Number 1-la, yaar thaan irukkaanga?").

---

## Card #50: DeUG3Sdgoej "Bank dopamine long-form cold open"

**1. Basics**
- Sat 10 Oct 2026, 18:11 IST; 49 s; 125 words at 2.55 words/s; 3 unclear marks.
- 6,475 views; 249 likes (**3.85%**, the second highest like rate in this range); 10 comments (0.154%). 0.52x median: **average (low end)**. On the grid (position 9).

**2. Topic & peg**
- Subject: banks lend your deposit (P2). LF-peg: this is the cold open of the Banks long-form, posted the same day the long-form went up (10 Oct). It was the first of the 6 bank reels; #4 (167K) followed 80 minutes later.

**3. Angle**
- Thesis: "The credit SMS that makes you happy: that money leaves for someone else's account the next second." Then: "So are banks frauds?"
- Promise: the video explains how banks work and earn. Stakes: if everyone asked for their money back, no bank could pay.

**4. Hook**
- ~[0:00] "Namma life-la ovvorutharukkum ovvoru vishayam dopamine tharum." ~[0:03] shopping, talking to a lover, food. ~[0:09] everyone is happy when the credit message arrives. ~[0:14] "Super illa?"
- Type: relatable observation list, then contradiction. Slow: the bank topic is not named until ~0:15.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:14 | Dopamine list, the joy of a credit SMS |
| ~0:15-0:23 | Contradiction: the money goes to another account, then an echo line of disbelief (that line is tagged unclear, so not quoted) |
| ~0:23-0:31 | Bank-run hypothetical; ~[0:29] "Endha bank-aalayum thiruppi thara mudiyaadhu." |
| ~0:31-0:33 | "Appo bank ellaam fraud panraangala?" |
| ~0:33-0:49 | Promise to explain end to end, then "So, let's Nuke It!" |
- No core answer, by design. 2 open questions (where is my money, are banks frauds).

**6. Storytelling devices**
- Relatable list (shopping, lover, food), an echo line, a bank-run hypothetical, and the long-form sign-in "let's Nuke It!".

**7. Research & evidence**
- 0 numbers, 0 sources.

**8. Retention mechanics**
- 3 rhetorical questions ("Super illa?", a disbelief echo about "someone else's account", and "fraud panraangala?"), escalating. The loop is never closed and the reel gives no route to the answer.

**9. Persona & voice**
- Storyteller and provocateur. About 25% English (estimate). Rising energy.

**10. Monetisation & CTA**
- No sponsor. No subscribe, share, comment or keyword (reel_stats flags all false). Ending line: "So, let's Nuke It!"

**11. Payoff**
- None. Emotional landing: suspicion of banks, unresolved.

**12. Why it performed as it did**
- Evidence: 6.5K and 10 comments, while the rapid-fire loop on the same topic (#4), posted 80 minutes later, got 167K. Its like rate (3.85%) beats #4 (2.4%) and #10 (1.4%).
- Inference: viewers who stayed liked it, so the failure is the first 3 seconds (a generic "dopamine" line with no money, no number and no bank). It was written for someone who has already clicked a long-form video, not for a feed.
- **Most replicable lesson:** never post a long-form cold open as a reel unchanged. Open on the money, give one mini-payoff, and add a keyword gate.

---

## Card #51: DZZywOlPv89 "Newspaper size tax (cut)"

**1. Basics**
- Wed 10 Jun 2026, 16:34 IST; 49 s; only 53 words (1.08 words/s): most of the audio after the first reason is unreadable.
- 6,372 views; 222 likes (3.48%); 1 comment (0.016%). 0.52x median: **average (low end)**. On the grid.

**2. Topic & peg**
- Subject: why newspapers are printed so large (P1, hidden economics of everyday objects). Evergreen.
- The readable reason: a British tax on newspapers about 300 years ago. (Context, inference: Britain's 1712 Stamp Act taxed papers by the sheet, so printers used bigger sheets. Verify before reuse.)

**3. Angle**
- Thesis: "Newspapers are big because of a tax." Promise: 2 reasons. Stakes: none (pure curiosity).

**4. Hook**
- "Indha newspaper ivlo perusaa irukkradhukkaana reason oru tax naala-nu theriyuma?" then "Actually, adhukku 2 reason irukku." then "Adha therinjikkradhukku munnaadi subscribe pannikonga."
- Type: pointing hook ("indha newspaper") plus "theriyuma" plus a count promise. The answer ("tax") is half given in line 1.
- Timing is unknown because of the audio gaps; by word density the hook and ask take the first third.

**5. Structure (order only)**
- Hook question, then the "2 reasons" promise, then the subscribe ask, then reason 1 ("First, 300 varushathukku munnaadi, Britain government ... oru pudhu tax"), then the audio is lost, then an unreadable "today" contrast. Reason 2 is never readable.

**6. Storytelling devices**
- Pointing at an object, an "Actually" correction, a historical government example.

**7. Research & evidence**
- 2 numbers (2 reasons, 300 years). No source.

**8. Retention mechanics**
- The "2 reasons" open loop. Whether it closes cannot be seen in the transcript.

**9. Persona & voice**
- Teacher. About 30% English (estimate).

**10. Monetisation & CTA**
- No sponsor. Subscribe ask before any value. No share or comment ask; the ending is unreadable.

**11. Payoff**
- Readable payoff: only "a British tax 300 years ago". The mechanism (tax by sheet) is not in the readable text.

**12. Why it performed as it did**
- Evidence: 6.4K, 1 comment. The YouTube Short "This Secret About Newspapers Will Shock You" got 60K (9.4x). The playbook groups it with #52 (6.1K) and #63 (1.7K) as pointing hooks on ordinary objects.
- Inference: an ordinary object, the answer partly given away in line 1, a subscribe ask in front of the content and lost audio. June's floor for grid posts was about 5.5K (lowest June reel: #54, 5,547), so this reel earned roughly the floor.
- **Most replicable lesson:** on Instagram, hold the answer back as a killed guess ("Paper cost-aa? Illa, oru tax."). A plain object needs a guess game to stop the scroll.

---

## Card #52: DemAi4bDzss "Bubble wrap wallpaper"

**1. Basics**
- Sat 17 Oct 2026, 17:02 IST; 48 s; 155 words at 3.23 words/s; 0 unclear marks.
- 6,138 views; 208 likes (3.39%); 11 comments (0.179%, 3.4x the channel median rate with no comment ask). 0.497x median: **miss (borderline)**.
- The newest reel in the data set: **3 days old at the pull**, so views may still have been rising. On the grid (position 4, first after the 3 pinned reels).

**2. Topic & peg**
- Subject: bubble wrap was invented in 1957 as a 3D wallpaper, failed, and was saved by an IBM shipping pitch in 1959 (P5, founder stories). Evergreen.
- Why Tamil (inference): a universal object everyone has popped, and a "keep going" moral for strivers.

**3. Angle**
- Thesis: "Bubble wrap was not made for packing; it was a failed wallpaper."
- Promise: the real origin. Stakes: low; the moral is "you can find the purpose after you start".

**4. Hook**
- ~[0:00] "Namma ellaarum idha pack panradhukkaaga kandupidichaanga-nu ninaichittu irukkom, aana ... reason-e vera."
- Type: myth-flip with a pointing object ("idha"). Named at ~0:04. Pattern interrupt at ~[0:08]: "Indha maadhiri vilaiyaadradhukku illa, 3D wallpaper-kaaga." (a joke about popping it).

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:04 | Myth |
| ~0:04-0:10 | 1957, two engineers, wallpaper (core answer at ~0:08) |
| ~0:10-0:21 | Nobody bought it; years without a use |
| ~0:21-0:33 | 1959 IBM damage complaints, the pitch |
| ~0:33-0:39 | Today one of the most used packing materials |
| ~0:39-0:48 | Moral: "Idhe dhaan namma business-ku and life-ku." |
- A clean 5-beat arc: invention, failure, pivot, success, lesson.

**6. Storytelling devices**
- Myth-flip, failure-then-pivot history, a third-party story (unnamed engineers, IBM), a popping joke, and a life lesson.

**7. Research & evidence**
- 3 to 4 numbers (1957, 2 engineers, 3D, 1959); IBM named; no source. Context (inference): the inventors were Alfred Fielding and Marc Chavannes; the dates match the common account.

**8. Retention mechanics**
- The hook's question is answered at ~0:08, so the rest rides on story. No rhetorical question after the hook, no re-hook beyond the "Aana" turn at ~0:10.

**9. Persona & voice**
- Mentor-storyteller. About 30% English (estimate). Reflective close.

**10. Monetisation & CTA**
- No sponsor and no CTA of any kind. Ending line: "oru vishayatha start panna apram adhukkaana purpose-a kandupidikkalaam."

**11. Payoff**
- A fact plus a life lesson. Emotional landing: encouragement.

**12. Why it performed as it did**
- Evidence: 6.1K at 3 days; the YouTube Short "How a Failed Wallpaper Became Bubble Wrap" got 24K (3.9x). P5's unique-script median is 10.7K. 11 comments with no ask.
- Inference: a well-known fun fact, an ordinary object, no rupee stake and no share ask. The moral probably drew the comments.
- **Most replicable lesson:** a moral-ending founder story should end with a share to a named person ("purpose theriyala-nu sollura friend-kku share pannunga") and open with a killed guess.

---

## Card #53: DZKRp3UPhUV "Dubbed movie clip"

**1. Basics**
- Thu 4 Jun 2026, 15:56 IST; 49 s; 35 words (0.71 words/s); 6 unclear marks. Pillar X, format movieclip, peg none.
- 6,045 views; 145 likes (2.40%); 2 comments (0.033%). 0.49x median: **miss**. On the grid (position 43).

**2. Topic & peg**
- No business topic can be read. The readable lines are Tamil-dubbed film dialogue between characters named "Dave" and "Bev" about a child (inference from the readable words). No peg.

**3. Angle**
- None detectable.

**4. Hook**
- A film-dialogue cold open. No quote is given here because every transcript line of this reel carries an `[unclear]` tag.

**5. Structure**
- Dialogue throughout. No narrator voice is detectable.

**6. Storytelling devices**
- Borrowed cinema emotion only.

**7. Research & evidence**
- 0 numbers.

**8. Retention mechanics**
- Whatever the clip itself provides; nothing scripted by NukeIt can be seen.

**9. Persona & voice**
- Not the NukeIt voice. (reel_stats flags it as a "skit" only because "Dave" is named.)

**10. Monetisation & CTA**
- No sponsor, no CTA.

**11. Payoff**
- None.

**12. Why it performed as it did**
- Evidence: 6.0K with no content of its own. In June 2026 the 20 reels posted ranged from 5,547 to 198K (median 17,700).
- Inference: a contentless clip still got about the June floor, so roughly 5.5K to 6.5K is what the account's distribution gave any grid post that month. Every reel near that number earned nothing beyond the floor.
- **Most replicable lesson:** if you use a film scene, the NukeIt narrator must cut in within 3 seconds with the money point; a clip alone earns only the floor.

---

## Card #54: DZ7QfX9vBY- "Uber illegal start"

**1. Basics**
- Tue 23 Jun 2026, 16:28 IST; 46 s; 144 words at 3.13 words/s; 3 unclear marks.
- 5,547 views (the lowest June reel); 189 likes (3.41%); 3 comments (0.054%). 0.45x median: **miss**. On the grid.

**2. Topic & peg**
- Subject: Uber's "principled confrontation" launch strategy: ignore taxi-licence rules, win millions of users fast, leave the government only bad options (P5). Evergreen.
- Tamil bridge: the auto permit.

**3. Angle**
- Thesis: "A business that started illegally is now worth 100 billion dollars." Promise: how. Stakes: none for the viewer.

**4. Hook**
- ~[0:00] "Illegal-aa start aana oru business, ippo 100 billion dollars valuation-la irukku-naa nambuveengalaa?"
- Type: "would you believe" dare plus a shock number. Local bridge at ~0:05 (auto permit = taxi medallion). The company is named at ~0:15.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:05 | Dare |
| ~0:05-0:15 | Auto permit = taxi medallion bridge |
| ~0:15-0:21 | Uber ignored every rule at launch |
| ~0:21-0:23 | Named concept: "Idhukku peru dhaan tech-la principled confrontation." |
| ~0:23-0:33 | Launch without permission, millions of users fast |
| ~0:33-0:42 | Government's dilemma: "rende option dhaan irukku" (ban it or ignore it) |
| ~0:42-0:46 | Ends mid-thought (unclear) |
- Core answer at ~0:21 to 0:42. No conclusion.

**6. Storytelling devices**
- A local analogy ("namma oorla" auto permit), a named concept (social currency), a binary dilemma.

**7. Research & evidence**
- 3 to 4 numbers (100 billion dollars, 2009, millions, 2 options). No source. Fact flag (inference, verify): Uber was founded in 2009 but its service launched in 2010; its market value has moved well above and below 100 billion dollars.

**8. Retention mechanics**
- Dare, then the concept-name reveal at ~0:21, then the dilemma at ~0:33. No question to the viewer after the hook. The ending is cut off.

**9. Persona & voice**
- Business teacher. About 40% English (estimate: illegal, business, valuation, permit, license, rules, principled confrontation, permission, millions of users, app, government, option).

**10. Monetisation & CTA**
- No sponsor, no CTA, incomplete ending.

**11. Payoff**
- The concept name and the dilemma. No Indian application is drawn (an example would be bike-taxi apps and Indian courts; this is my suggestion, not in the reel).

**12. Why it performed as it did**
- Evidence: 5.5K, the June floor. The YouTube Short "This $100 Billion Company Started Illegally" got 28K (5x). The playbook records that "nambuveengala" hooks never passed 6.5K as reels (#50 6.5K, #54 5.5K, #65 1.7K).
- Inference: a foreign story, a dare hook and no ending. The auto-permit bridge gives a picture but no stake for the viewer.
- **Most replicable lesson:** the local bridge must carry the viewer's money or job, not just a familiar image.

---

## Card #55: Dd6Vdt-PKNP "GTA 5, 13 years"

**1. Basics**
- Wed 30 Sep 2026, 17:58 IST; 32 s; 86 words at 2.69 words/s; 0 unclear marks. Teaser flag = 1.
- 4,810 views; 171 likes (3.56%); 10 comments (0.208%). 0.39x median: **miss**. On the grid (position 14).

**2. Topic & peg**
- Subject: the economics of GTA (P6). Trend peg: GTA 6 pre-order hype (launch 19 Nov 2026, per the research file). It is a cut of the long-form "The Genius Business Strategy Behind GTA 6" (uploaded 25 Sep 2026; 47,512 views, 71 comments).
- Posted 5 days after the long-form and 5 days after the sibling teaser #29 (18.4K).

**3. Angle**
- Thesis: "A game out-earned Hollywood; so why make fans wait 13 years?" Promise: the answer (in the long-form). Stakes: curiosity only.

**4. Hook**
- ~[0:00] "GTA 5 release aagi, 1st day-ve 815 million dollars collect pannirukku." Then Avengers and Avatar take months to reach that.
- Type: shock number with a Hollywood scale unit. Topic at 0:00.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:04 | Day-one record |
| ~0:04-0:11 | Hollywood comparison |
| ~0:11-0:17 | "Aana ore oru game, just 3 days-la 1 million dollars ..." (a slip) |
| ~0:17-0:22 | About 225 million copies sold |
| ~0:22-0:32 | "Aana inga dhaan oru mukkiyamaana kelvi varudhu": why wait 13 years? Ends. |
- No answer is given.

**6. Storytelling devices**
- Hollywood as the scale unit, the house re-hook phrase "Aana inga dhaan oru mukkiyamaana kelvi", and a cliffhanger.

**7. Research & evidence**
- 5 numbers (815 million, 3 days, 1 million, 225 million, 13 years). No source.
- **Fact flag (evidence, logged in the playbook):** "3 days-la 1 million" should be 1 billion dollars; the long-form says billion.

**8. Retention mechanics**
- A cliffhanger ending with no spoken route to the long-form (no "link" or keyword in the transcript).

**9. Persona & voice**
- Hype narrator. About 45% English (estimate).

**10. Monetisation & CTA**
- No sponsor and no spoken CTA. The comment rate (0.21%, 4x the median) suggests the caption carried a keyword gate; the research file lists "GTA" among caption keywords (inference).

**11. Payoff**
- None. Emotional landing: curiosity left open.

**12. Why it performed as it did**
- Evidence: 4.8K vs #29's 18.4K and 37 comments (#29 opened with a roll call of Rajini, Ajith, Shah Rukh Khan, Allu Arjun and "namma Thalapathy Vijay"): a 3.8x gap. The YouTube Shorts on the same theme were also weak: "Why Did Rockstar Make Us Wait 13 Years for GTA 6?" 3.8K and "How Rockstar Turned GTA Into a Money Machine" 2.5K.
- Inference: no Tamil anchor (Hollywood instead of Tamil stars), a pure cliffhanger, a number slip, and a second teaser drawing on the same interested pool 5 days later.
- **Most replicable lesson:** for game or cinema economics, put a Tamil star in line 1 and give one complete mini-answer before the cliffhanger.

---

## Card #56: DeeRXQPCUxJ "Dubai DIFC"

**1. Basics**
- Wed 14 Oct 2026, 16:55 IST; **78 s (the longest in this range)**; 238 words at 3.05 words/s; 0 unclear marks.
- 4,444 views; 168 likes (3.78%); **0 comments**. 0.36x median: **miss**. 6 days old at the pull. On the grid (position 5).

**2. Topic & peg**
- Subject: the Dubai International Financial Centre (2004), its UK-style courts in English, and why that made Dubai a finance hub (P5). Evergreen.
- Why Tamil (inference): many Tamil families have relatives working in the Gulf, but the script never uses that link.

**3. Angle**
- Thesis: "Dubai is not a finance hub because of tax or labour; it imported a legal system."
- Promise: the hidden third reason. Stakes: none for the viewer.

**4. Hook**
- ~[0:00] "Dubai ... financial hub-a irukkuradhukku reason, tax-a vida, ungaloda labour-a vida," and then "innum oru mukkiyamaana vishayam irukku, adhu edhu-nu theriyuma?"
- Type: eliminated-guess question, but the decoys are stated, not asked and killed. The answer (DIFC) is named at ~0:18.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:09 | Hook with two decoys |
| ~0:09-0:18 | 2004, a separate legal and regulatory zone |
| ~0:18-0:34 | DIFC, UK-based law, cases in English |
| ~0:34-0:39 | Re-hook: "paakkalaamaa?" |
| ~0:39-0:57 | Billionaires need courts: "Low tax ... mattum irundhaa, billionaires yaarum vara maattaanga." |
| ~0:57-1:06 | Proof: 50 firms in early 2024, 100+ by end 2025 |
| ~1:06-1:18 | Close: "legal system-a oru global product-aave maathittaanga." |

**6. Storytelling devices**
- Decoys (tax, labour), a contrast (low tax alone does not attract billionaires), a rhetorical "ungaloda money safe-a irukkumaa", and a strong named-idea closer.

**7. Research & evidence**
- 3 to 4 numbers (2004, 50, 100+, 2024 and 2025). Proof is introduced with "Aana idhu verum theory mattum illa". No source. Fact flag: verify what the 50 and 100+ count (the kind of firm is not stated).

**8. Retention mechanics**
- Re-hooks at ~0:34 and ~0:57. But 78 seconds of abstract content (legal, regulatory framework, dispute, capital).

**9. Persona & voice**
- Analyst. About 45% English (estimate). Long sentences.

**10. Monetisation & CTA**
- No sponsor and no CTA. 0 comments.

**11. Payoff**
- The closing line is repeatable ("they made their legal system a global product"). No practical use. Emotional landing: distant admiration.

**12. Why it performed as it did**
- Evidence: 4.4K and 0 comments; the YouTube Short "It's Not Just Tax: Why Money Flows to Dubai" got 8.8K. The research file says the best DIFC version across platforms was about 4.1K.
- Inference: an institution with no person and no rupee in it, 78 seconds long, no Indian comparison (India's GIFT City would have given one) and no CTA.
- **Most replicable lesson:** an institution story needs a person or a rupee on screen, and an Indian comparison to create stakes.

---

## Card #57: DeYkUoim9g5 "JioPC narrator variant"

**1. Basics**
- Mon 12 Oct 2026, 11:45 IST; 44 s; 175 words at **3.98 words/s (the fastest in this range)**; 0 unclear marks.
- 3,554 views; 95 likes (2.67%); 12 comments (**0.338%**, 6.4x the median rate). 0.29x median: **miss**. Not on the public grid.

**2. Topic & peg**
- Subject: JioPC, a cloud computer rented by subscription, about ₹11 a day on the annual plan (P5 label, wallet topic). Trend peg: Jio was in the news ahead of the Jio IPO (21 to 23 Oct per the research file), so this was about 9 days before that window (inference on relevance).

**3. Angle**
- Thesis: "Don't buy a laptop; Jio will rent you a computer for ₹11 a day."
- Promise: decide after this video. Stakes: wasting money on a laptop.

**4. Hook**
- ~[0:00] "Pudhu system or laptop vaanga poreengannaa, indha video paathu decide pannunga," then "because Jio adha 11 rupees-kku kudukka poraan."
- Type: utility condition with the answer in line 1. First interrupt: the Netflix question at ~0:06.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:06 | Hook plus answer |
| ~0:06-0:13 | "Ippo Netflix eppadi work aagudhu?" analogy |
| ~0:13-0:22 | Jio data center, use it over your internet |
| ~0:22-0:29 | Even a weak machine gets the chosen power |
| ~0:29-0:38 | Plan: 8 GB RAM, 500 GB, ₹1,000 for 2 months, ₹11 a day yearly |
| ~0:38-0:41 | Scepticism: "mottai adippaanga-nu ellaarukkum theriyum" |
| ~0:41-0:44 | "Jio-nu comment pannunga" |

**6. Storytelling devices**
- Netflix analogy ("padathukku badhilaa motha system-aye"), the slang "mokkaiyaa" (crappy), and the narrator voicing the viewer's suspicion ("they will fleece us later"), which builds trust.

**7. Research & evidence**
- 5 to 6 numbers (11, 8 GB, 500 GB, 2 months, 1,000). Source is the product plan, not named. Check: ₹11 x 365 is about ₹4,000 a year vs ₹6,000 a year on the 2-month plan, so the numbers are internally consistent. Verify current prices before reuse.

**8. Retention mechanics**
- One rhetorical question (Netflix). No open loop after line 1, because the answer is already given.

**9. Persona & voice**
- Street-smart friend. About 40% English (estimate). Uses the informal singular "kudukkuraan" for Jio, where #13 says "kodukkuraanga".

**10. Monetisation & CTA**
- No sponsor. Keyword gate "Jio-nu comment pannunga". No follow or share ask.

**11. Payoff**
- Repeatable: "you can rent a cloud PC for ₹11 a day". Practical: plan details. Emotional: amused scepticism.

**12. Why it performed as it did**
- Evidence: #13 (posted 29 h later, Tue 17:00, on the grid) used the same body with a Swetha offer hook ("oru pudhu system-a verum 11 rupees-ku oru naalaikku koduthaa, vaanguviyaa maattiyaa?" then "Thaaraalamaa vaangalen!") and got 63.9K and 182 comments: 18x. The comment rates are close (0.34% here vs 0.28%), so the gate works in both; the gap is reach. The YouTube Short "JioPC: A Computer for 11 a Day?" got 86K.
- Inference: the answer in line 1 removes the knot, and "if you plan to buy a laptop" filters out everyone else. Distribution may also differ (a morning, off-grid post).
- **Most replicable lesson:** turn a utility fact into an offer question for a second voice, let her say yes, then reveal the company.

---

## Card #58: DeUWRCCjAoZ "Bank 3% cut variant"

**1. Basics**
- Sat 10 Oct 2026, 20:25 IST; 52 s; only 45 words (0.87 words/s): the opening of the audio is unreadable.
- 3,492 views; 58 likes (**1.66%, the lowest like rate in this range**); 6 comments (0.172%). 0.28x median: **miss**. Not on the grid.

**2. Topic & peg**
- Fractional reserve banking, LF-peg (the Banks long-form went up the same day). Posted 54 minutes after #4 (167K).

**3. Angle**
- "Only 3% of your balance is in your account; the rest is lent or invested; your balance is just a digital number."

**4. Hook**
- Unreadable: the transcript's hook line is entirely `[unclear]`. The playbook notes it may have run without the rapid-fire loop; this cannot be checked from the text.
- The first readable line: "Actually unga ellaar bank account-laiyum verum 3% amount dhaan irukku".

**5. Structure (order only)**
- Unreadable opening (by word density, about the first half), then the 3% vs 97% reveal, then "verum oru digital number", then "Eppadi?", then the NUKE gate.

**6. Storytelling devices**
- The deadpan shrink "verum" and the reframe "digital number".

**7. Research & evidence**
- 2 numbers (3%, 97%). No source.

**8. Retention mechanics**
- "Eppadi?" opens a loop that is sent to the long-form.

**9. Persona & voice**
- Narrator. Too little readable text to estimate the language mix.

**10. Monetisation & CTA**
- No sponsor. Gate: "full video-kkaana link venumnaa, Nuke-nu comment pannunga."

**11. Payoff**
- "Your balance is a digital number."

**12. Why it performed as it did**
- Evidence: from "Actually" onward the body matches #10 (110K, posted the next morning) and #4 (167K, 54 minutes earlier). #4 is also off the grid yet got 167K, so being off the grid does not by itself cap a reel.
- Inference: the difference must sit in the unreadable opening (loop or no loop) or in distribution; the data cannot separate them.
- **Most replicable lesson:** log exactly what changed in each repost. A variant nobody can describe teaches nothing.

---

## Card #59: DeWLr7dgO2G "Bank Dei skit B"

**1. Basics**
- Sun 11 Oct 2026, 13:31 IST; 34 s; 85 words at 2.5 words/s; 0 unclear marks.
- 3,269 views; 64 likes (1.96%); 7 comments (0.214%). 0.26x median: **miss**. Not on the grid.

**2 to 11. Same script as #47**
- Word for word the same as #47, except spelling variants from transcription ("roovaa" vs "rupaa", "sonnaan" vs "sonnaa"). The hook "Dei, unnoda bank account-la evvalavu kaasu irukku?", the ₹100 guess, the 3 vs 97 reveal at ~0:05, "Ennadi solra?" at ~0:12, the long-form pitch at ~0:20 and the NUKE gate at ~0:31 are all identical. See card #47 for headings 2 to 11.

**12. Why it performed as it did**
- Evidence: 3.3K here vs 7.3K for #47, posted 27 hours later (Mon 16:31, on the grid): **2.2x with no script change**. Likes 1.96% vs 3.39%; comments 7 vs 53 (7.6x).
- Inference: the comment gap is wider than the view gap, which suggests the grid post reached more followers, who are the people most likely to want the long-form link.
- **Most replicable lesson:** identical reposts swing 2x or more on distribution alone. Treat any gap under about 5x as noise.

---

## Card #60: DeHbmc1E1fO "AI age, early CTA"

**1. Basics**
- Mon 5 Oct 2026, 20:02 IST; 47 s; 154 words at 3.28 words/s; 1 unclear mark.
- 3,089 views; 74 likes (2.40%); 1 comment (0.032%). 0.25x median: **miss**. Not on the grid. The third of 4 AI-age versions.

**2. Topic & peg**
- Subject: Retro Biosciences (backed by Sam Altman) used AI models to improve cell rejuvenation built on a 2006 Nobel-winning discovery of 4 genes (P7, AI and future).
- Peg: labelled trend, but the research file dates the source news to January 2025, about 20 months before this post.
- Why Tamil (inference): fear of ageing, and the "90s kids" identity that Tamil Instagram uses a lot.

**3. Angle**
- Thesis: "AI is not just for automation and videos; it can reverse age." Promise: how. Stakes: your own ageing.

**4. Hook**
- ~[0:00] "AI vechu inime automation, video mattum panna maattom, age-a reverse panna mudiyum-nu prove panniyirukkaar." ~[0:04] "Eppadi?"
- ~[0:05 to 0:10] follow ask: "business, marketing and AI related secrets-kku, marakkaama Nuke It-a follow pannunga."
- Type: contradiction claim plus "how?". Topic at 0:00.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:05 | Claim, "Eppadi?" |
| ~0:05-0:10 | Follow ask |
| ~0:10-0:18 | 2006 Japanese scientist, 4 genes, Nobel |
| ~0:18-0:25 | "Aana adhula oru periya risk": cells can turn cancerous |
| ~0:25-0:34 | "Inga dhaan Sam Altman invest panna Retro Biosciences company ulla varudhu"; 50 times better |
| ~0:34-0:37 | Old cells renewed within a week |
| ~0:37-0:43 | Voiced objection: "Appo 80 vayasu aalellaam 20 vayasaa maariduvaangaa?" then "not on humans yet" |
| ~0:43-0:47 | Share to 90s kids |

**6. Storytelling devices**
- Problem, risk, fix chain; the house entry phrase "Inga dhaan ... ulla varudhu"; a voiced objection; a celebrity anchor (Sam Altman); an identity tag ("90s kids").

**7. Research & evidence**
- About 6 numbers (2006, 4 genes, Nobel, 50 times, one week, 80 and 20). No source. The scientist (inference: Shinya Yamanaka) is not named.
- **Overclaim flag:** the hook says it was "proved"; the body itself says it has not been tested on humans.

**8. Retention mechanics**
- "Eppadi?" loop, a re-hook at ~0:18 ("periya risk"), another at ~0:25 ("Inga dhaan"), and the objection at ~0:37.

**9. Persona & voice**
- Explainer. About 35% English (estimate).

**10. Monetisation & CTA**
- No sponsor. Follow ask at ~0:05 (with a reason: "secrets"). Share ask at the end to "90s kids".

**11. Payoff**
- "AI made lab cells renew 50x better; humans not yet." Emotional: hope with a nostalgic joke.

**12. Why it performed as it did**
- Evidence: #27 (Tue 6 Oct 16:32, on the grid) has the same hook and body with no follow ask and got 19.9K: 6.4x (borderline under the 5x rule). The Swetha versions got 1.7K (#64) and 1.5K (#66). The YouTube Short "Can AI Reverse Your Age?" got 42K.
- Inference: the follow ask puts 5 seconds of dead air right after the knot opens; distribution may also differ.
- **Most replicable lesson:** after "Eppadi?", go straight to the first fact. Any follow ask goes after the payoff.

---

## Card #61: Dd_gc0-kxG3 "Dress (Halo) v2"

**1. Basics**
- Fri 2 Oct 2026, 18:10 IST; 52 s; 175 words at 3.37 words/s; 0 unclear marks.
- 2,731 views; 68 likes (2.49%); 0 comments. 0.22x median: **miss**. Not on the grid. The second of 3 Halo versions posted the same evening (#67 16:55, #61 18:10, #45 20:03).

**2. Topic & peg**
- Subject: the Halo effect, shown by a 2020 experiment where the same person was photographed in rich and in old clothes (P1). Evergreen.
- Why Tamil (inference): looks and "first impression" judgement are strong social pressures.

**3. Angle**
- Thesis: "Your dress makes you smart" (the study actually shows you are *seen* as smart). Stakes: being judged.

**4. Hook**
- ~[0:00] "Neenga potta dress ungala arivaali aakkum theriyumaa?" ~[0:02] "Naanga sollala, scientists solraanga."
- Type: provocative claim plus an authority line.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:03 | Hook |
| ~0:03-0:19 | Experiment: two photos, rich vs old dress, judged smart vs not |
| ~0:19-0:22 | Twist: "Aana indha rendu photo-laiyume irukkuradhu ore aalu dhaan." |
| ~0:22-0:36 | "Yen ippadi thonudhunnaa": the brain's "kutti shortcut" |
| ~0:36-0:38 | Named concept: Halo Effect |
| ~0:38-0:44 | Lesson: "people always judge a book by its cover" |
| ~0:44-0:52 | Comment prompt, then subscribe |

**6. Storytelling devices**
- An experiment with a twist (the same person), a named concept, an English idiom, the diminutive "kutti shortcut".

**7. Research & evidence**
- 2 numbers (2020, 2 dresses). "scientists solraanga" with no study named (inference: probably the 2020 Nature Human Behaviour paper on clothing cues and perceived competence).
- **Overclaim flag** (also in the playbook): the hook says it makes you smart; the study is about how others see you.

**8. Retention mechanics**
- Twist at ~0:19, re-hook at ~0:22.

**9. Persona & voice**
- Teacher. About 35% English (estimate).

**10. Monetisation & CTA**
- No sponsor. Comment prompt ~[0:44]: "Indha maadhiri ungala yaaraavadhu judge panniyirundhaa comment-la sollunga." Subscribe at the end.

**11. Payoff**
- "People judge by clothes: the Halo effect; first impressions matter for your brand and you."

**12. Why it performed as it did**
- Evidence: #67 (different hook, ask at the end) 1.5K; #61 2.7K; #45 (same hook as #61, subscribe moved right after the hook, comment ask only at the end) 8.2K and 12 comments. 3x, inside the noise floor. The research file says the Halo concept capped at about 7.8K to 8.2K across all its versions.
- Inference: the concept itself caps low on Instagram: no rupee or job outcome.
- **Most replicable lesson:** attach a psychology concept to a money or job result (an interview, a salary offer, a shop's sales) to lift it past the cap.

---

## Card #62: DeLZ9hPk2QY "UPI v1 morning"

**1. Basics**
- Wed 7 Oct 2026, 09:05 IST; 55 s; 209 words at 3.8 words/s; 0 unclear marks.
- 1,946 views; 60 likes (3.08%); 3 comments (0.154%). 0.16x median: **miss**. Not on the grid. First of 3 UPI versions.

**2. Topic & peg**
- Subject: how "free" UPI apps make money: shop soundbox rental, loan and mutual fund commissions, bill-payment commissions, and the new platform fee (P2). Labelled evergreen.
- Timing context (inference): the research file notes UPI merchant fee (MDR) talk in October 2026 among peers (unverified).

**3. Angle**
- Thesis: "UPI is free for you, yet these companies earn crores." Promise: the full business model. Stakes: you already pay (platform fee).

**4. Hook**
- ~[0:00] "Naama ellaarum daily GPay, PhonePe, Paytm-nu solli evvalavo UPI apps use pannittu irukkom," then "aana adhukku oru roovaa kooda katturadhu illa", then ~[0:06] "Appadinnaa eppadi indha company-laam kodi kodiyaa sambaadhikkuraanga?"
- ~[0:09] subscribe ask. Type: free-product paradox with a brand roll call.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:09 | Paradox |
| ~0:09-0:14 | Subscribe |
| ~0:14-0:22 | "UPI-a namma mall entrance maadhiri vechukkalaam." |
| ~0:22-0:24 | "paakkalaamaa?" |
| ~0:24-0:34 | No. 1: the soundbox, ₹100 to ₹125 a month, with a sound mimic of its voice |
| ~0:34-0:44 | No. 2: loan and mutual fund commissions |
| ~0:44-0:51 | No. 3: recharge, power bill, FASTag; plus the new platform fee |
| ~0:51-0:55 | Comment prompt |
- 3 numbered chapters.

**6. Storytelling devices**
- Mall-entrance analogy, a mimic of the soundbox's spoken payment message (humour and recognition), a roll call of brands, and a "you pay too" twist at the end.

**7. Research & evidence**
- 3 to 4 numbers (₹100 to ₹125, ₹2 lakh loan offers, 3 revenue streams). No source. Verify the soundbox rental range.

**8. Retention mechanics**
- Numbered list, "paakkalaamaa?" opener, and the platform-fee twist as the last beat.

**9. Persona & voice**
- Friendly explainer. About 35% English (estimate). Fast (3.8 words/s).

**10. Monetisation & CTA**
- No sponsor. Subscribe early. Comment prompt: "Neenga endha UPI app-a adhigamaa use panreenga-nu comment-la sollunga."

**11. Payoff**
- Repeatable: "UPI earns from shops, loans and bills, not from you (until the platform fee)."

**12. Why it performed as it did**
- Evidence: #38 (Thu 8 Oct 16:32, on the grid), with the same words (only "unakku" for "ungalukku", "Appuram" for "Appadinnaa"), got 10.7K: **5.5x with no script change**. #63 got 1.7K. The YouTube Short "UPI Is Free Then How Do They Make Money?" got 33K.
- Inference: this is the channel's cleanest proof that the posting slot or distribution alone can swing views about 5x.
- **Most replicable lesson:** never judge a script from one early-morning test post; compare only like-for-like slots.

---

## Card #63: DeL948_ji8Y "UPI soundbox hook"

**1. Basics**
- Wed 7 Oct 2026, 14:18 IST; 51 s; 186 words at 3.65 words/s; 2 unclear marks.
- 1,693 views; 46 likes (2.72%); 2 comments (0.118%). 0.14x median: **miss**. Not on the grid. Second UPI version, 5 hours after #62.

**2 and 3. Topic, peg, angle**
- Same as #62.

**4. Hook (the only change)**
- ~[0:00] "Niraya kadaila paakkura indha dabba naala dhaan namma UPI-a free-ya ..." (ends "theriyuma?")
- Type: pointing hook on the soundbox. It gives away reason No. 1 in line 1. Subscribe at ~0:04.

**5 to 11.**
- The body is the same as #62 from "UPI-a namma mall entrance" (~0:09) to the comment prompt (~0:47). See card #62.

**12. Why it performed as it did**
- Evidence: 1.7K vs 1.9K for #62's paradox hook (5 hours earlier) vs 10.7K for #38. The playbook lists the soundbox with the newspaper (#51) and bubble wrap (#52) as ordinary-object pointing hooks that fail.
- Inference: the object is too ordinary to stop a scroll, and the hook spends the first reveal.
- **Most replicable lesson:** open on the paradox ("free, yet crores") and keep the soundbox as reveal No. 1.

---

## Card #64: DeHFfbFElqE "AI age, Swetha 10 years"

**1. Basics**
- Mon 5 Oct 2026, 16:49 IST; 47 s; 143 words at 3.04 words/s; 4 unclear marks.
- 1,675 views; 54 likes (3.22%); 0 comments. 0.14x median: **miss**. Not on the grid. Second AI-age version.

**2 and 3.** Same topic and angle as #60.

**4. Hook (what changed)**
- ~[0:00] "Swetha, adutha 10 varusham mattum namma uyiroda irundhaa, ... vayasa reset pannidalaam." ~[0:05] "Eppadi?" Swetha has no reply line. Follow ask ~0:05 to 0:11.
- Type: addressed claim with a time promise.

**5 to 11.**
- Body as in #60 from "2006-la" (~0:11) to the "90s kids" share (~0:42): "Endha 90's kids ellaam vayasaayiduchu-nu feel panraangalo, avangalukku indha reel-a share pannunga." See card #60.
- Added overclaim: "in 10 years" is not supported by a body that says human tests have not started.

**12. Why it performed as it did**
- Evidence: 1.7K vs #66 1.5K, #60 3.1K and #27 19.9K.
- Inference: Swetha is named but has nothing to do, the 10-year promise is unsupported, and the follow ask comes before the content.
- **Most replicable lesson:** if Swetha is addressed, she must guess, object or say yes; otherwise drop her name.

---

## Card #65: DeD_xyTgTop "TOTO nambuveengalaa"

**1. Basics**
- Sun 4 Oct 2026, 12:01 IST; 73 s; 200 words at 2.74 words/s; **15 unclear marks (the most in this range)**.
- 1,655 views; 48 likes (2.90%); 0 comments. 0.13x median: **miss**. Not on the grid. Third of 4 TOTO posts.

**2. Topic & peg**
- Subject: TOTO, a Japanese toilet maker for about 100 years, also makes electrostatic chucks (ceramic plates that hold silicon wafers still during chipmaking); claimed 9% of sales but 51% of profit (P1).
- Trend peg: the AI chip boom. The research file dates the TOTO news to January and May 2026, months before this post.

**3. Angle**
- Thesis: "AI's future sits with a toilet company." Promise: how. Stakes: curiosity and absurdity.

**4. Hook**
- ~[0:00] "... AI-oda future oru toilet company kitta irukku-nu sonnaa nambuveengalaa?"
- Subscribe at ~0:06 to 0:13. Type: "would you believe" dare; the "toilet company" answer is given in line 1.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:06 | Dare |
| ~0:06-0:13 | Subscribe |
| ~0:13-0:22 | "TOTO, idhu Japan-la toilet ceramics make panra oru famous-aana company." |
| ~0:22-0:24 | Knot: what does TOTO have to do with AI? |
| ~0:24-0:43 | Wafers and precision (mostly unreadable) |
| ~0:43-0:59 | Re-hook "Ingadhaan TOTO company ulla varaanga"; chuck works like a magnet |
| ~0:59-1:02 | Re-hook: "inga dhaan innoru vishayame irukku" |
| ~1:02-1:08 | 9% of sales vs 51% of profit (partly unreadable) |
| ~1:08-1:13 | Roast share (unreadable) |

**6. Storytelling devices**
- Absurd contrast (toilet vs AI), a magnet analogy, and in the cleaner siblings a childhood CD analogy and a roast callback.

**7. Research & evidence**
- 3 numbers (100 years, 9%, 51%). No source. Fact flag (playbook): the siblings switch from "electrostatic" to "electromagnetic"; it is electrostatic. Verify the 9% and 51% split.

**8. Retention mechanics**
- 2 re-hooks (~0:43, ~0:59) and an absurd premise.

**9. Persona & voice**
- Narrator. About 35% English (estimate).

**10. Monetisation & CTA**
- No sponsor. Subscribe early; the end share line is unreadable here.

**11. Payoff**
- "A toilet company makes most of its profit from AI chip parts." Emotional: amusement.

**12. Why it performed as it did**
- Evidence: 1.7K vs #7's 119K (posted 4 hours later at 16:01, on the grid) and #21's 28.4K. #7's hook: "Indha 3 company-la endha company AI-naala niraiya sambaadhichirukkaanga? NVIDIA-vaa? Illa, oru toilet company." That is **72x** on the same body.
- Inference: the dare spends the surprise and gives the viewer no guess to make; 15 unclear marks also suggest noisy audio.
- **Most replicable lesson:** ask the viewer to pick, name the obvious decoy (NVIDIA), and kill it with "Illa,". A dare on the same body got 1/72 of the views.

---

## Card #66: DeGZlzZDPaG "AI age, Swetha pannuviyaa"

**1. Basics**
- Mon 5 Oct 2026, 10:25 IST; 47 s; 141 words at 3.0 words/s; 6 unclear marks.
- 1,484 views; 42 likes (2.83%); 0 comments. 0.12x median: **miss**. Not on the grid. The first AI-age version.

**2 and 3.** Same topic and angle as #60.

**4. Hook (what changed)**
- ~[0:00] "Swetha, unnoda vayasa reverse panna mudiyum-nu sonnaa, pannuviyaa, maattiyaa?" ~[0:03] "Thaaralamaa pannuvene!" Follow ask ~0:04 to 0:10.
- Type: the hypothetical-offer template (H8 in the playbook) without a price.

**5 to 11.**
- Body as in #60 from "2006-la" (~0:10) to the "90s kids" share. See card #60.

**12. Why it performed as it did**
- Evidence: 1.5K. The same "vaanguviyaa maattiyaa? Thaaraalamaa" template carried #13 JioPC to 63.9K with a ₹11-a-day price (different topics, so not a controlled test).
- Inference: "would you reverse your age?" has only one possible answer, so it creates no tension; there is no money to weigh.
- **Most replicable lesson:** the offer template needs a rupee price that makes the "yes" feel risky or too good to be true.

---

## Card #67: Dd_X2zziUgX "Dress (Halo) v1"

**1. Basics**
- Fri 2 Oct 2026, 16:55 IST; 50 s; 132 words at 2.64 words/s; 1 unclear mark.
- 1,465 views; 51 likes (3.48%); 0 comments. 0.12x median: **miss**. Not on the grid. The first Halo version.

**2 and 3.** Same topic as #61. The angle here is deception: "you can fool everyone with a dress".

**4. Hook (what changed)**
- ~[0:00] "Oru dress-a vechu ellaaraiyum yemaatha mudiyum theriyuma?" Straight into the 2020 experiment at ~0:03. No early ask.
- Type: a "you can fool people" question.

**5. Structure**
| Time | Beat |
|---|---|
| ~0:00-0:03 | Hook |
| ~0:03-0:25 | Experiment: two photos, two dresses, two judgements |
| ~0:25-0:31 | "So namma brain automatically adha nambidum", Halo Effect |
| ~0:31-0:40 | First impression, "judge a book by its cover" |
| ~0:40-0:50 | Comment prompt, then subscribe |
- **Missing vs #61 and #45:** the twist line (it was the same person in both photos) and the "why does this happen" re-hook.

**6 to 11.**
- As in #61, minus the twist. CTA: comment prompt, then "Nuke It-a subscribe pannikonga" at the end. No sponsor.

**12. Why it performed as it did**
- Evidence: 1.5K vs 2.7K (#61) vs 8.2K (#45). The full spread is 5.6x, borderline under the 5x rule.
- Inference: without the "same person" twist the experiment has no aha moment, and "yemaatha" casts the viewer as a fool or a cheat, which is less flattering than "arivaali".
- **Most replicable lesson:** keep the reveal beat of any experiment ("it was the same person"); it is the payoff.

---

## Card #68: DeDupqKk_5L "TOTO answer-first"

**1. Basics**
- Sun 4 Oct 2026, 09:31 IST; 74 s; 246 words at 3.32 words/s; 2 unclear marks.
- **1,298 views (the lowest of all 68)**; 32 likes (2.47%); 1 comment (0.077%). 0.11x median: **miss**. Not on the grid. The second TOTO post.

**2 and 3.** Same topic and angle as #65.

**4. Hook**
- ~[0:00] "AI growth naala adhigamaa laabam paatha company edhu-nu theriyuma?" Then at ~[0:03] "Neenga ninaikkura endha tech company-um kidaiyaadhu, oru toilet company."
- Subscribe at ~0:06 to 0:11. Type: a good question answered before the viewer can guess, with a generic decoy ("any tech company") instead of a named one.

**5. Structure (the cleanest TOTO transcript)**
| Time | Beat |
|---|---|
| ~0:00-0:06 | Question and immediate answer |
| ~0:06-0:11 | Subscribe |
| ~0:11-0:18 | TOTO, 100 years of toilet ceramics |
| ~0:18 | "Aana ivangalukkum AI-kkum enna sambandham?" |
| ~0:19-0:37 | Wafers: "adhu namma chinna vayasula use panna CD maadhiriye irukkum"; any movement wastes the process |
| ~0:37 | Re-hook: "Ingadhaan TOTO company ulla varaanga." |
| ~0:39-0:50 | Electrostatic chuck holds the wafer "oru magnet maadhiri" |
| ~0:50 | Re-hook: "Aana inga dhaan innoru vishayame irukku." |
| ~0:52-0:58 | 9% of sales, 51% of profit |
| ~0:58-1:05 | A toilet company beats tech companies in the AI era |
| ~1:05-1:14 | Roast share to the friend who scrolls reels on the toilet |

**6. Storytelling devices**
- Childhood CD analogy, magnet analogy, absurd contrast, the 9% vs 51% contrast pair, and a roast callback to the toilet.

**7. Research & evidence**
- 3 numbers (100 years, 9%, 51%). No source. Fact flag: it says "electrostatic" and then "electromagnetic"; use "electrostatic" throughout.

**8. Retention mechanics**
- "enna sambandham?" knot at ~0:18 and 2 re-hooks (~0:37, ~0:50). Good body pacing.

**9. Persona & voice**
- Narrator with a roast close. About 35% English (estimate).

**10. Monetisation & CTA**
- No sponsor. Subscribe early. The share ask to the toilet-scrolling friend is the ending (its last words are unclear).

**11. Payoff**
- Repeatable: "9% of TOTO's sales give 51% of its profit." Emotional: a laugh at a friend.

**12. Why it performed as it did**
- Evidence: 1.3K vs #7's 119K with near-identical body words (posted 6.5 hours later, Sun 16:01, on the grid): **92x**. The hook-word table in the playbook lists "Neenga ninaikkura ... kidaiyaadhu" as a failing hook.
- Inference: the same body can earn 1.3K or 119K. The hook form decides, since 92x is far beyond the 5x noise floor; distribution adds some of the gap, but #4 shows an off-grid post can still reach 167K.
- **Most replicable lesson:** never answer your own hook question in the next breath. Make the viewer guess a named decoy first.

---

## Same-script reposts and hook A/B tests touching ranks 47 to 68

Posting order comes from `reel_post_times_ist.tsv`. "Grid" = shown on the public Reels tab on 20 Oct.

| Script | Versions in posting order (IST) | What changed | Gap (evidence) | Verdict |
|---|---|---|---|---|
| **TOTO** | #21 "Dei" quiz, Sat 3 Oct 20:16, 28.4K (off grid) -> #68 answer-first, Sun 09:31, 1,298 -> #65 "nambuveengalaa" dare, 12:01, 1,655 -> #7 clean 3-option quiz with "NVIDIA-vaa? Illa", 16:01, 119K (grid) | Hook type only | 72x to 92x quiz vs dare/answer-first | **Strong evidence**: hook form decides |
| **JioPC** | #57 utility, answer in line 1, Mon 12 Oct 11:45, 3,554 -> #13 Swetha ₹11 offer, Tue 17:00, 63.9K (grid) | Hook type | 18x (comment rate similar: 0.34% vs 0.28%) | **Strong evidence** |
| **Bank** | #50 cold open, Sat 10 Oct 18:11, 6,475 -> #4 rapid-fire loop, 19:31, 167K (off grid) -> #58 unreadable opening, 20:25, 3,492 -> #10 loop, Sun 10:01, 110K (grid) -> #59 Dei skit, 13:31, 3,269 -> #47 Dei skit, Mon 16:31, 7,323 (grid) | Format: loop vs skit vs cold open | Loop 110-167K vs skit 3.3-7.3K (15x to 51x) | **Strong evidence** for the loop; #59 vs #47 is 2.2x with no change (noise) |
| **AI age** | #66 Swetha "pannuviyaa", Mon 5 Oct 10:25, 1,484 -> #64 Swetha "10 varusham", 16:49, 1,675 -> #60 plain + follow ask, 20:02, 3,089 -> #27 plain, no ask, Tue 16:32, 19.9K (grid) | Swetha wrapper, then the ask | 6.4x at the last step; 13x first to last | Borderline; direction: drop the empty Swetha and the early ask |
| **UPI** | #62 paradox, Wed 7 Oct 09:05, 1,946 -> #63 soundbox pointing, 14:18, 1,693 -> #38 paradox, Thu 16:32, 10.7K (grid) | Nothing between #62 and #38 | 5.5x with the same words | **The noise floor**: distribution alone can move views about 5x |
| **Dress (Halo)** | #67 "yemaatha", Fri 2 Oct 16:55, 1,465 -> #61 "arivaali" + twist, ask at end, 18:10, 2,731 -> #45 same + early ask, 20:03, 8,200 (grid) | Hook framing, twist line, ask position | 1.9x then 3x | Within noise; the concept caps low |
| **Brazil** | #39 Swetha + joke, Mon 18 May 17:20, 10.3K -> #48 plain, Thu 25 Jun 16:46, 7,247 (both grid) | Dropped Swetha and the joke | 1.42x; likes 5.0% to 2.9%; comments 14 to 7 | Noise on views; weaker felt reaction |
| **GTA** (different cuts of one long-form) | #29 star roll call, Fri 25 Sep 19:02, 18.4K -> #55 record stat, Wed 30 Sep 17:58, 4,810 (both grid) | Hook type | 3.8x | Suggestive: Tamil stars beat Hollywood numbers |

**Patterns across the tests (evidence first, then inference)**
- Evidence: in 5 of the 6 October groups the winning version is the one on the public grid (#7, #13, #27, #38, #45; within the bank skits, #47). The exception is Bank, where off-grid #4 (167K) beat grid #10 (110K). The 12 off-grid reels in this range have a median of 1,820 views. But off-grid #4 got 167K and off-grid #21 got 28.4K, so off-grid does not cap reach by itself.
- Evidence: none of the 7 group versions posted between 09:00 and 14:30 in this range won its group (#68 09:31, #62 09:05, #66 10:25, #57 11:45, #65 12:01, #59 13:31, #63 14:18). The one big morning post on the channel is #10 (10:01, 110K), the second loop version.
- Inference: NukeIt appears to test variants first (probably as Instagram trial reels shown to non-followers, as the research file suggests) and then posts the chosen version to the grid in the 16:00 to 17:00 slot. That means the losers here are partly test posts, and their views mix two effects: the hook and the test distribution. Only gaps far above 5x (TOTO 72-92x, Bank loop 15-51x, Jio 18x) can be credited to the script.
- Evidence: the comment gate ("NUKE", "Jio") gives this range its highest comment rates (#47 0.72%, #57 0.34%, #59 0.21%, #58 0.17%) whatever the reach. The 6 reels with no CTA (#50, #52, #53, #54, #55, #56) average 0.10% comments, mostly from #52, #55 and #50.

---

## What the bottom 22 teach (for the research and scripting skills)

1. **Evidence: the hook form is the biggest lever.** On identical bodies: quiz with a named decoy 119K vs dare 1.7K vs answer-first 1.3K (TOTO); offer to Swetha 63.9K vs utility statement 3.5K (Jio); rejected-answer loop 110-167K vs single-guess skit 3.3-7.3K (Bank).
2. **Evidence: ordinary-object pointing hooks sit at the floor** (#51 newspaper 6.4K, #52 bubble wrap 6.1K, #63 soundbox 1.7K), while the same topics did 24K to 60K as YouTube Shorts.
3. **Evidence: foreign institution or founder stories with no viewer stake stay near the floor** (#54 Uber 5.5K, #56 Dubai 4.4K, #48 Brazil 7.2K, #52 bubble wrap 6.1K).
4. **Evidence: a follow or subscribe ask before value appears in 10 of the 22** (#48, #49, #51, #60, #62, #63, #64, #65, #66, #68). Where it was removed with the body unchanged (#60 to #27), views rose 6.4x (borderline).
5. **Evidence: the June floor was about 5.5K for any grid post**; a contentless dubbed clip (#53) still got 6.0K. In October, with 24 reels in 16 days, the median fell to about 4K. Inference: posting many variants spreads the same audience thin.
6. **Evidence: fact slips recur in this range** (#55 "1 million" for 1 billion dollars; #49 broken ranking; #65/#68 "electrostatic" then "electromagnetic"; #60/#64 "proved" and "in 10 years" vs "not tested on humans"; #61 "makes you smart"). Inference: none of these explains low views alone, but each one is a trust risk in the comments.
7. **Inference: the single rule that would have rescued most of these reels:** let the viewer guess a named, obvious answer, kill it with "Illa,", deliver the reveal with one rupee or Tamil anchor, and keep every ask until after the payoff.

# NukeIt Scripting Playbook (v2)

**What this is based on**
- **All 68 Instagram reels, read line by line** (`channels/nukeit/transcripts/reels_68_tanglish.txt`), plus `channels/nukeit/data/reel_stats.json`.
  - The channel posted 8 scripts more than once. Each group of reposts is counted once, using its best-performing version, which leaves **53 unique scripts**. Unless a figure is marked "raw", medians are over these 53.
  - The posting order inside each repost group comes from the Instagram shortcodes, which sort by time.
- **13 long-form videos with their metadata, and 12 transcripts** (the brand quiz has none).
- **154 YouTube Shorts** (titles and views only, no dates).
- **The Think School framework research** (199 videos).
- Views are as of the 20 Oct 2026 data pull.

**How to read the evidence (read this first)**
1. **The noise floor.** Reposting the same script can change views a lot on its own:
   - The bank skit went from 3.3K (#59) to 7.3K (#47), word for word.
   - UPI went from 1.9K (#62) to 10.7K (#38) with the same hook.
   - TOTO went from 28.4K (#21) to 119K (#7) with near-identical words.

   So **a gap under about 5x between two versions is not proof that the script change caused it.** Only gaps of 10x or more count as strong evidence about the script. Examples: Jio 18x, and TOTO's quiz hook against its answer-first hook (22-90x).
2. **Raw comment counts mostly track reach.** CTAs are therefore compared per view (comments ÷ views).
3. **Groups are small.** Most comparisons below have 6-15 scripts on each side. Treat them as direction, not law.
4. **Long-form videos differ in age.** Banks was 10 days old and GTA 25 days old at the pull; Pepsi had been up 21 months.
5. **Timestamps.** IPL, GTA, Banks, Gold, Jana Nayagan, NEET and RTE use real speech-recognition timestamps. Who Runs India uses the raw Tamil-script file, because its Gemini copy stretches 6:52 into 10:04. Pepsi, Kinder, Land and Shrinkflation use Gemini timestamps, which run about 5% long, so they are marked "~".

---

## 0. The brief, restated

**The job:** decode why each NukeIt script holds attention, line by line. That means how the hook opens a question, how the body opens and closes each question ("knot"), how the narration moves, what value lands, and how the CTA is built. The goal is that new scripts can copy what works and do it better.

**What every decode must answer**
1. In the first 3 seconds, what does line 1 make the viewer do silently? (Guess, check themselves, compare two prices, stare at something odd, or feel caught.)
2. Which guess does the narrator say out loud, and on which line is it killed?
3. How many knots are open at each moment, and which line closes each one?
4. Which connector word carries the viewer from one knot to the next?
5. What can the viewer repeat to someone else afterwards: a number, a name for the idea, a secret, or a feeling?
6. Why would they comment or share, and with whom exactly?
7. What would the line-1 visual be (logos, an ugly painting, two workers side by side, a prop)?
8. Is every number right, and does the body prove what the hook claims?

**The core finding**
- **The first 8 seconds decide reach.** Line 1 hands the viewer a private task about something personal, physical, everyday or fandom-related. Then the narrator says the viewer's next thought (the guess, the objection, the disbelief) and answers it in 1-2 lines.
- **What comes after second 8 decides likes, comments and shares, not reach.** Evidence:
  - Scripts that say a guess out loud and reject it have a median of **143K views (6 scripts) vs 16.5K for the other 47**.
  - Holding back the payoff, or sending it to the description, doesn't change reach: 18.4K vs 17.7K.
  - Pace, length and unclear audio don't separate hits from misses (§1.6).

**Line-by-line decode grid** (use it for any script)

| Line | Function (hook / decoy / reveal / knot open / knot close / number / analogy / twist / label / value / CTA) | Knots open after this line | Connector | Viewer's silent thought | Visual on screen |
|---|---|---|---|---|---|

---

## 1. Core formula and beat map

### 1.1 The formula in one line
**Something the viewer owns, uses, does or worships (or an embarrassing object everyone has)** + **a private task in line 1** + **the obvious guess said out loud and killed by about 8s** + **2-3 questions the narrator asks and answers himself, each closed in 1-2 lines** + **one payoff the viewer can repeat** (a number twist, a named idea, a secret, or a feeling) + **a CTA chosen for the goal** (share to a named type of friend for reach; a keyword or an open question for comments).

### 1.2 What the top 10 actually share (9 unique scripts, since #4 and #10 are one script)

| Reel | Line-1 task | Guess said and killed? | Concept named? | Format, length, words | Payoff | CTA |
|---|---|---|---|---|---|---|
| #1 Karex, 1.7M | Guess the product war and inflation can't touch | Yes, a 3-rung ladder | Moat (~36s) | Skit, 52s, 133 | Named idea + hidden maker | Homework comment |
| #2 Underwear, 1.1M | Recognise yourself: 5000 shoe vs 400 underwear | Yes, "Kanjathanamaa? Illa" | 2 names (~6s and ~34s) | Skit, 47s, 133 | Named idea + self-roast | Roast-a-friend share |
| #3 Paintings, 198K | Look at an ugly painting | No (Swetha says "Theriyum") | No | Skit, 46s, 136 | A secret of the rich (tax) | Description pointer |
| #4/#10 Bank, 167K/110K | Say your balance | Answers rejected 7 times | No | Loop, 41s | Fear fact: 3% vs 97% | NUKE keyword |
| #5 Height, 131K | Compare your height with your parents' | No | No (an analogy) | Solo, 43s, 161 | Emotional reframe | Share to parents + pinned comment |
| #6 Pondy car, 122K | Price your dream car | City ladder: "enga thaan cheap-aa?" | No | Skit, 28s, 80 | Local hack | Description pointer |
| #7 TOTO, 119K | Pick the company that made most from AI | Yes, "NVIDIA-vaa? Illa" | No | Solo, 76s, 202 | 9% of sales vs 51% of profit | Roast-a-friend share |
| #8 Burnout, 118K | Is your job on the list? | Countdown | No | Solo, 45s, 124 | Identity #1 | Comment ask inside the hook |
| #9 Vijay, 112K | Fandom (audio unreadable) | ? | ? | Clips, 39s, 28 | Film economics | None readable |

**What this shows**
- **Line 1:** all 9 hand the viewer a private task about something personal, physical, everyday or fandom-related.
- **Killed guess:** 4 of the 9 say a guess out loud and kill it (#1, #2, #4/#10, #7). #6's city ladder does the same job.
- **Named concept:** only 2 of the 9 name a concept. A name raises the value people feel; it is not what creates reach (§5).
- **Skits:** 4 of the 9 are skits. Skits have a median of **33.5K vs 14.7K** for the rest (14 vs 39 scripts).
- **CTA:** CTAs range from homework to description pointers, so the CTA type does not decide reach.

### 1.3 Beat map for a 45-second reel (115-140 words; beats in *italics* are optional)

| # | Beat | Time | Words | What it does | House phrases and devices |
|---|---|---|---|---|---|
| 1 | **Hook line** | 0-4s | 10-18 | A familiar object plus a private task; the visual makes it land | "Swetha, war-e vandhaalum, inflation-e vandhaalum…"; two prices; "Indha 3 company-la…" with logos on screen |
| 2 | **Decoy + first reveal** (knot 1 closes) | 4-9s | 8-15 | Say the guess the viewer would make, kill it, then the answer. In a loop or countdown, the loop itself is the knot | "[Guess]-aa? Illa,"; "Petrol? Illa. Alcohol? Illa."; echo line "Toilet company-aa?" |
| 3 | *Ask* | 9-12s | 6-10 | 3 seconds or less, with a reason, while knot 2 is still open | "Idha first time kelvi padureengana" + follow; or a self-ID comment ask (#8) |
| 4 | **Knot 2: hidden scale or hidden owner** | 12-22s | 20-30 | One hard number tied to a famous name | "Actually,"; "5 condom-la, oru condom…"; Durex |
| 5 | **Mechanism + one analogy** (knot 2 closes) | 22-30s | 20-25 | How it works, through one everyday picture | "Idhoda logic rombave simple"; "Yen? Yenna…"; "CD maadhiriye" |
| 6 | **Knot 3: objection or second twist** | 30-36s | 15-20 | Say the viewer's doubt, or flip it again | "Appo… maattaangala? Vaaippe illa."; "Aana inga dhaan innoru vishayame irukku" |
| 7 | **Payoff** | 36-41s | 10-15 | One of: a named idea, a contrast number, the #1 reveal, a local hack, a secret | "Idhukku per dhaan [X]"; "just 9%… profit 51%" |
| 8 | *Value line / feeling* | 41-44s | 8-12 | Turn it onto the viewer | #5 the gratitude line; a roast; "you pay" |
| 9 | **CTA** | 44-48s | 10-15 | Grows out of the payoff (§6) | "comment-la sollunga"; "andha friend-ukku share pannunga" |

**Knot rhythm**
- A new question every 3-10 seconds: #8 adds a rank about every 3s, and #2 runs three mini-knots in 47s.
- Never more than 2 knots open at once.
- Give the headline answer by about 8s, except in a countdown or a loop.

### 1.4 Worked example: #1 Karex (1.7M; 52s; 133 words; 2.56 words per second)

| Time | What the line does | Knot state |
|---|---|---|
| 0-6s | Frame: "war-e vandhaalum, inflation-e vandhaalum", then one product whose demand never drops | Opens knot 1: which product? |
| 6-9s | "Petrol? Illa. Alcohol? Illa. Condom? Yes." A necessity, then a vice, then the taboo answer | Knot 1 closes on a laugh; knot 2 (why?) opens without being said |
| 9-13s | Follow ask with a reason: "Idha first time kelvi padureengana" | Knot 2 is still open, so skipping costs the viewer the answer |
| 13-22s | 1 in every 5 condoms is made by Karex, Malaysia; Durex and Lifestyles come from its factory ("200 plus products") | A famous brand turns out to have an unknown maker |
| 22-28s | Global war and supply chains, so Karex raised prices | Sets up a test (knot 3) |
| 28-36s | "Appo customers vera supplier kitta poga maattaangala? Vaaippe illa. Yen? Yenna…" | Knot 3 opens and closes in 2 lines |
| 36-44s | "Idhukku per dhaan moat" + Warren Buffett | Named idea |
| 44-52s | Name an Indian company with a moat | Homework comment: 469 comments, but only 0.028% per view |

### 1.5 Worked examples: #2 (the name lands early) and #7 (surviving 76 seconds)
- **#2 Underwear.** The hook contrast takes 0-5s and the decoy ("Kanjathanamaa?") lands at about 6s. Then the named idea arrives at once: "Illa, idhukku per dhaan Men's Underwear Index". After that come three mini-knots:
  - Why? → "Yen? Yenna" (it's worn inside, nobody sees it).
  - Does it happen in India? → "Yes!"
  - Then why spend on phones? → "Adhu dhaan pasanga" → Conspicuous Consumption.

  It ends with a roast-a-friend share. Its 7.2% like rate is the best on the channel.
- **#7 TOTO.** The quiz is answered by about 6s. Then:
  - At about 35s, a re-hook: "Inga dhaan TOTO company ulla varaanga".
  - At about 45s, a second twist: "Aana inga dhaan innoru vishayame irukku" (9% of sales, 51% of profit).
  - Two childhood or everyday analogies (the wafer is like a CD; the chuck holds it like a magnet).
  - A share line that calls back to the toilet.

  Each connector opens a new knot just before the previous one closes.

### 1.6 Pacing, length and audio: what the data does and doesn't say
- **The top-10 averages (46s, 116 words, 2.5 words per second) are skewed by two reels.** #4 has only 65 readable words (15 unclear marks) and #9 has 28 words. Without them the top reels average **133 words at 2.84 words per second, the same as ranks 11-68 (2.85).**
- **By pace (unique scripts), the medians don't move in one direction:**

  | Words per second | Median views | Scripts |
  |---|---|---|
  | Under 2.5 | 12.9K | 13 |
  | 2.5-2.9 | 35.1K | 15 |
  | 2.9-3.3 | 10.8K | 14 |
  | Over 3.3 | 23.2K | 11 |

  #5 runs at 3.74 words per second and is rank 5.
- **By length, long reels are not penalised:**

  | Length | Median views | Scripts |
  |---|---|---|
  | Under 35s | 10.1K | 9 |
  | 35-45s | 21.5K | 12 |
  | 45-55s | 16.5K | 17 |
  | 55-60s | 23.1K | 6 |
  | Over 60s | 35.1K | 9 |

  #14-#16 (62-72s) sit at ranks 14-16.
- **Unclear-audio marks don't predict reach.** Reels with 0-2 marks have a median of 15.2K, 3-5 marks 23.8K, and 6 or more 18.4K. #17 Campa has 13 marks on Instagram yet got 775K as a YouTube Short. The marks mostly reflect music beds and several voices talking, not reach.
- **What does lose attention is a stretch of 15 seconds or more with no open question.** Examples: the theory section in #15, the tax ledger in #16, the number dump in #26. That is a density problem, not a speed problem.
- **Production default (not a law):** 40-55s, 115-140 words, a knot every 10 seconds or less. Go past 60s only with a story arc (#18, which reveals the ending first) or a mid-reel re-hook (#7).

### 1.7 Long-form equivalent (5-8.5 minutes), rebuilt from the three hits
The hits: **IPL 324K** (8 May 2026, mid-season), **Pepsi family 198K** (Jan 2025, not tied to any news), **Who Runs India 106K** (22 Apr 2026, election week).

**The first 60 seconds**

| Block | IPL | Pepsi | Who Runs India | Rule |
|---|---|---|---|---|
| Line 1 | A team that lost for 17 years sold for ₹16,660 cr (0:06) | "this one family… you consume" + a list of brands (0:00-0:14) | A job offer with perks and no job title (0:01-0:18) | Put the viewer inside the system, or open with a paradox |
| Scale in cinema terms | IPL ≈ the ₹13,395 cr box office of all Indian films (0:20-0:34) | Kollywood's ₹3,500-4,000 cr a year (~0:17) | Promises "Tamil cine actors" as the explainer | Measure money in cinema |
| The snap | "periya joke": the winner gets only ₹20 cr (0:39) | "16 madangu" (~0:26; the real ratio is about 34x) | "Kekkavey muttaalthanamaa…" → it's what we do every election (0:22-0:24) | One line that makes the viewer react |
| Proof | - | - | Vox pops 0:26-1:00, ending "Theriyadhu pa", then "Paatheengala?" (~1:02) | Street proof |
| Question stack | Inaudible (0:50-1:03) | "yaaru? ennalam? epdi?" (~0:36) | Eligibility, salary, perks, powers (~1:05) | 3-4 questions |
| Ask or signature | - | Subscribe at ~0:44; comment ask at ~0:54 | Boast "Tamil YouTube history laye…" + "Let's nuke it" (~1:25) | Optional |

**"So, let's nuke it" is a brand tag, not a hit ingredient.**
- It appears in Banks (0:39), GTA (0:45, "…with Breaking Money"), RTE (1:06), Land (~1:12) and Who Runs India (~1:25).
- Kinder uses "so nuke joy" (~0:29).
- It is absent or inaudible in IPL, Pepsi, Gold, Jana Nayagan, NEET and Shrinkflation.

**Chapters (the middle)**
- **Cast the system as characters, and hold one back.**
  - Pepsi: Leo Das = Varun Beverages, Elsa = Devyani, and the father Antony Das = the Jaipuria family, held back until ~4:02.
  - IPL: Team A = CSK, while Team B is held back at 2:34 ("naan last-aa solgiren") and revealed around 4:44.
  - Banks: three characters, with RBI as the cricket umpire.
  - Who Runs India: "the other head of the state" is teased before the Governor is named.
- **A spine the viewer can count.**
  - IPL's revenue split: 75 / 12 / 5 / 4 / 3 / 1%.
  - GTA: 4 psychological triggers and 3 trump cards.
  - RTE: 3 rules and 3 tests.
  - Banks: 3 characters and 3 safety layers.
  - Land: 4 steps.
- **Follow one amount of money through the system.**
  - Banks: ₹100 → ₹97 → ₹94, which makes ₹291 of digital money.
  - Jana Nayagan: a ₹160 ticket leaves ₹55-70 for the producer. (₹160 is inferred from the speaker's maths, because Whisper wrote "120"; check the audio before quoting it. See `channels/nukeit/transcripts/README.md`, Known issues.)
  - Gold: a $100 product costs $150 after the tariff.
  - NEET: seats scaled to 100 (39 government / 46 private / 15 abroad), described as three doors.
- **A named local person and Tamil places.**
  - Banks: Priya studying in Madurai, a Coimbatore showroom, a Bangalore techie.
  - Who Runs India: Perambur wards; Dharmapuri's 81% turnout vs Chennai Central's 53%.
- **Proof inserts.**
  - Vox pops: Who Runs India; Land's renters and its Neeya Naana loss clips.
  - News clips: Jana Nayagan, and reel #36.
  - A field check: "Bangalore-kku direct-aa travel panni paathom" (Jana Nayagan).
  - Doctors consulted (NEET).
  - Named studies: Gautam Rao, the AK Rajan committee, Knight Frank.
- **A second case study inside the video.** GTA uses Nestlé's coffee candy in Japan. Kinder uses the Gems panda, Cheetos discs and Chandramukhi stickers.
- **A nostalgic confession.** GTA 3:27-4:27: San Andreas cheats, the ₹10 net centre, borrowed CDs, and then the turn that Rockstar knew all along.
- **A failure case for stakes.** PMC Bank (Banks), 2.0's thin margins (Jana Nayagan), Sri Lanka 2022 (Gold), the Toblerone backlash (Shrinkflation).
- **Comment asks in the middle.** Pepsi ~0:54 (asks for a spin-off topic). Kinder ~4:34 (which collectibles did you keep, plus a "1 lakh people" milestone ask).

**Re-hook every 60-90 seconds (house phrases)**
- "Idhula twist ennanna" (GTA 0:16)
- "Aana ingadhaan oru mukkiyamaana kelvi" (GTA 1:15)
- A myth fix, that SRK owns only 55% of KKR (IPL 2:09)
- The ticketing twist (IPL 3:23) and "periya thiruppam" (IPL 4:20)
- "Aana ingadhaan… real problem ey start" (Kinder ~2:32)
- "aana McD dhu sumaara guess pannunga" (Land ~3:23)
- "ivlo neram naan sonnadhellaam onnumey illa" (Who Runs India 3:41)
- "Actually kadhai innum mudiyalla" (RTE 3:46)
- "Seri ellam okay, adhu epdi" (Pepsi ~3:57)
- "Sari ippo ellaarum ore nerathula…" (Banks 4:06)
- The three-viewpoint line (GTA 5:49): for us it's a game release, for Wall Street an earnings event, for Rockstar a collection day.

**Endings**
- IPL: the thesis "IPL is just not a cricket", then "Neengalum naanume" (you and I pay), then a fan question.
- Who Runs India: a bookend. It opens with "you're hiring someone" and ends "neenga dhaan" (you decide).
- Pepsi: a fake lesson first ("…cool drinks um saapdanum, adhaaney? No…"), then the real one (diversify).
- The misses also end with wallet takeaways:
  - Banks: a "don't panic" turn, three safety layers, and a tease of the credit-card video.
  - RTE: the admission portal link.
  - Gold: "both are right".
  - Land: 4 steps and "pala peroda kanavu" (many people's dream).
  - GTA: "the heist worked", then a stock buy call (a compliance risk).
- **So the style of the ending does not separate hits from misses.**

**What separates the long-form hits**
- **What does:**
  1. A system with 5 or more actors and money moving between them, built on something Tamil viewers feel strongly about: cricket, cool drinks and KFC, their vote.
  2. The viewer is placed inside the system in line 1, and the ending calls back to it.
  3. News timing, for two of the three. Pepsi had none.
- **What doesn't:** the signature line, an early subscribe ask (Pepsi has one at ~0:44), or the type of ending.
- **Topics that hit as Shorts didn't carry long-form:** Shrinkflation Short 1.1M vs long-form 10K; Kinder Short 786K vs long-form 15K. Which came first is unknown.
- **Debates get little reach but lead long-form comments per view:** Jana Nayagan 0.98%, NEET 0.87% and Shrinkflation 0.90%, against IPL's 0.15%.

### 1.8 Long-form opening templates (approved Oct 2026)
Section 1.7 decodes NukeIt's own first 60 seconds. This section is how we turned that into our own openings for the six long-form topics in `channels/nukeit/briefs/nukeit_topic_brief.html` (chat 2, Oct 2026; see `archive/conversation_readable.md` lines 2492-2628).

**The spec for one opening**
- About 40 seconds.
- 3-6 checked numbers. Each number has a source in that topic's numbers list.
- End on 2-3 short questions, then "Let's Nuke It!" (the user's final format; it replaced "So, let's nuke it.").
- One line per sentence. Lines zigzag: long and short lines alternate. The first two lines are joined into one line.

**The user's rules for openings**
- **Tease the brand or owner, don't name it early.** Campa: say "India-voda biggest company-la onnu", not Reliance (user: "dont reavel the brand").
- **Add one dramatic but factual comparison** ("adha vida adhigam" style). Example: the ₹24,200 crore spent in the first 2 sale days is more than BCCI earns in a full IPL season (IPL 2026 league revenue over $1.8 billion, about ₹17,000 crore, per Houlihan Lokey). Every comparison needs a source.
- **When there are two sides, end on the link between them.** Arun vs Aavin: "Idhu rendukkum ennadhaan connection?"
- **When the user dictates the text, use it word for word.** Fix only spelling and facts, and list every change. (The zigzag pass broke this rule once; the dropped words are listed in `channels/nukeit/briefs/longform_openings_user_text.md`.)

**Which NukeIt opening each topic copies (Claude's table, chat 2)**

| Our topic | Copies the opening of | The moves |
|---|---|---|
| Sun TV | Pepsi family | everyday things listed (Sun TV in the morning, Suryan FM in the car, Jailer 2 at the weekend, SRH at night), then "all four are one family's business", then ₹478 crore, then "Aanaa, it's not even their main business" |
| CSK | IPL | "a top performer misses the office for a year but is kept on. What happens?", then the obvious answer, then "Aanaa, that's CSK in 2026", then the numbers |
| Campa | Kinder Joy | an 80s memory, then 30 years gone, then "Aanaa, ₹2,900 crore in 3 months", then the Reliance reveal, then "which Tamil brand beat them first?" |
| Diwali discount | Boomer (Shrinkflation) | "nenachingana, adhaan illa", then ₹24,200 crore, 6 times a normal day, then RBI's 2013 line |
| MRF | GTA 6 | Sachin, Kohli and Gill, then a ₹1,21,905 share, then "Aanaa, it started making balloons in a Chennai shed" |
| Hatsun / Arun | Kinder Joy and the land video | an Arun ice cream memory, then the ₹13,000 pushcart start, then the #1 private dairy, then Aavin's milk falling from 41 to 28 lakh litres |

**Changes the user made after this table**
- Sun TV now opens on Jailer's box office (₹604 crore in 2023, then Jailer 2's ₹478 crore in 5 days), then the "chinna side project" turn, then 43% of Sun TV's revenue coming from cricket.
- Campa hides the owner as a tease instead of revealing Reliance.
- CSK, Campa, Diwali, MRF and Arun use the user's own dictated text.

**Worked examples:** the six "Opening" boxes in `channels/nukeit/briefs/nukeit_topic_brief.html`. The user's exact dictated text is in `channels/nukeit/briefs/longform_openings_user_text.md`.

---

## 2. Hook library (ranked by evidence)

**H1. Guess ladder or quiz with the obvious guess killed** (#1 1.7M, #2 1.1M, #4/#10, #7 119K)
- **Mechanic:** a high-stakes frame, then the narrator says the guess the viewer would make and kills it. The third rung is taboo or absurd. An echo line can voice the viewer's disbelief.
- **Template:** *"[War / inflation] vandhaalum, [one thing] demand kuraiyaadhu. [Guess 1]-aa? Illa. [Guess 2]? Illa. [Taboo/absurd answer]? Yes."*
- **Evidence:**
  - The 6 scripts that say a guess and reject it (#1, #2, #4/#10, #7, #31, #47) have a median of 143K, against 16.5K for the other 47.
  - Inside the TOTO group, the quiz versions got 119K and 28.4K. The answer-first version (#68) got 1.3K and the "nambuveengala" dare (#65) got 1.7K.
- **Rules:**
  - Use 1-2 decoys, each spoken as a question and killed with "Illa,". The answer comes in the same breath.
  - The decoy must be the real first guess (NVIDIA, stinginess, petrol).
  - #31 used this exact form and then broke its promise, which held it at 15.7K. The form only works if the promise is kept.

**H2. Swetha / Prasanna question skit** (#1, #2, #3, #6, #11 84.4K, #13 63.9K)
- **Mechanic:** the second voice plays the viewer. She guesses, reacts ("Enna?"), objects, or says yes ("Thaaraalamaa vaangalen!").
- **Template:** *"Swetha, [everyday thing / money offer]… [theriyumaa / vaanguviyaa maattiyaa]?"* → she guesses or says yes → *"Illa / Adha dhaan [X] pannirukkaanga."*
- **Evidence:**
  - The 11 raw reels that open with "Swetha," have a median of 63.9K.
  - Unique scripts that open by addressing a person (Swetha, Prasanna or "Dei") have a median of 38.2K vs 14.1K.
  - **Jio test:** #57's utility statement got 3.5K; #13's Swetha offer, with the same body, got 63.9K (18x).
- **Limits:**
  - On Retro, the Swetha versions (#66 1.5K, #64 1.7K) lost to the plain versions (#60 3.1K, #27 19.9K).
  - On Brazil, the Swetha version (#39 10.3K) beat the plain one (#48 7.2K), but that gap is within the noise floor.
  - **Rule:** Swetha needs a money or everyday question she can plausibly answer. An age-reversal fantasy gives her nothing to do.
- **"Dei" openers:** used 4 times (#21 28.4K, #42 9.1K, #47 7.3K, #59 3.3K), and none has broken out.

**H3. Two contrasting numbers: the same thing at two prices** (#2 1.1M, #6 122K, #14 59.8K, #15 55.3K, #16 47.6K)
- **Mechanic:** two numbers for one item or one person, then "why?".
- **Template:** *"[Same person] ₹[big]-ku [X] vaanguvaanga, aana ₹[small]-ku [Y] vaanga maattaanga. Yen theriyuma? [Obvious reason]-aa? Illa."*
- **Rule:** strongest when the contrast is about the viewer's own behaviour (#2). Weakest when it turns into a policy ledger (#16, with 15+ numbers and 5 comments).

**H4. Self-check** (#5 131K, #8 118K; #46 7.8K)
- **Mechanic:** the viewer tests themselves before line 1 ends.
- **Template:** *"Unga [height / job / balance] [condition]-naa, [big conclusion] easy-ya sollidalaam."*
- **Why #46 lost:** it did open with a stat (95%), and its #1 (home loans, 48%) is the largest group. But it had no suspense line before #1 and no personal aside. Its "95%" is only the sum of its own list (4+5+11+27+48). And a loan type is a category, not an identity.

**H5. Interrogation loop** (#4 167K / #10 110K, one script)
- **Mechanic:** "Un bank account-la evvalavu irukku?" is asked 7 times, and every answer is rejected. The loop breaks on "Account dhaan irukku", then "Actually" brings the 3% vs 97% fear.
- **Note:** #58 (3.5K) was posted between #4 and #10, and its transcript starts at "Actually 3%". It may have run without the loop; check the video.

**H6. Countdown list** (#8 118K vs #46 7.8K, #49 7.1K)
- **Mechanic:** a built-in open loop (you have to reach #1), and every rank is a self-check.
- **What #8 has that the others don't:**
  - An authority stat (McKinsey, 59%).
  - A personal aside ("Naan oru 4.5 varusham paatha velai").
  - A suspense line ("Number 1-la, yaar thaan irukkaanga?").
  - A #1 that is the audience's biggest group (IT).
- **#49** had a broken ranking, an obvious #1 (Mumbai) and a follow ask before any value.

**H7. Myth-flip** (#20 28.7K, #30 16.5K, #15, #14, #52 6.1K; the IPL long-form)
- **Template:** *"[Belief] illa? Kandippaa [opposite] dhaan."* / *"[A]-aa, [B]-aa? Renduleyume [safe] illa."* / *"Idhu onnum perumai illa…"*
- **Rule:** flip a belief about the household wallet (gold in the locker, fines), not about state policy.
- **Note:** #30 does have a Tamil bridge in line 1 ("namma Vijay anna"). It lost on distance (an Israeli day-care study), a political peg and a fact error, not for lack of a Tamil anchor.

**H8. Hypothetical offer** (#13 63.9K; #39 10.3K)
- **Template:** *"Oru [thing]-a verum ₹[tiny]-ku oru naalaikku koduthaa, vaanguviyaa?"* → "Thaaraalamaa" → *"Adha dhaan [company] pannirukkaanga."*
- **Rule: it needs a money anchor.** The same "pannuviyaa, maattiyaa? Thaaraalamaa" template got 63.9K with ₹11 a day (#13) and 1.5K as a fantasy (#66, age reversal).

**H9. Pointing hook: "indha / ivanga" + an object on screen**
- **It works when the object is absurd or out of place:** #3 ugly painting 198K, #7 three logos 119K, #15 two garbage collectors 55K, #19 cigarette packs 33K.
- **It fails when the object is ordinary:** #51 newspaper 6.4K, #52 bubble wrap 6.1K, #63 UPI soundbox 1.7K.
- **Rule:** write the visual into the script, and test whether a stranger would stop at the frame with the sound off.

**H10. Star or brand roll call** (GTA long-form 47.5K in 25 days; #29 18.4K)
- **Template:** *"[Star 1… namma Thalapathy]-nu ivlo perodu [yearly total]-a vida, [X] just [time]-la ₹[N]."*
- **Evidence:** the roll call (#29, 18.4K) beat the record-stat opener (#55, 4.8K, posted later). The gap is 3.8x, so the direction is suggestive but not proven.

**H11. Dated event cold open** (#33 13.5K, #36 11.3K; the Gold and RTE long-forms)
- **Template:** *"[Date]-la [place]-la [actor]-kku oru [request / notification] varudhu. Adhu ennanna…"*
- **Evidence:** reach in reels is low, but comments are high: #36 ends on an unanswered contradiction and gets 0.35% comments per view, the 2nd highest on the channel.

**H12. Childhood or cinema memory** (#37 10.7K as a hook; #7's CD analogy)
- **Rule:** it is stronger as an analogy in the body than as the hook.

**H13. "Nambuveengala?" dare** (#50 6.5K, #54 5.5K, #65 1.7K; the Banks long-form opener)
- **Evidence:** never above 6.5K as a reel. On the same body, it lost to the quiz hook by 17-70x.
- **Rule:** don't use it in reels. In long-form, only with a personal stake ("your account") and proof straight after.

**H14. Viewer inside the system** (long-form: Who Runs India's job-offer list; Pepsi's "you consume")
- **Template:** *"Ippo neenga [hire / pay / consume]… [list of perks / brands]… aana [what you don't know]."*

**Other hooks with evidence**
- **Ending told first** (#18, 35K at 83s; the best in its tier).
- **Fan yes/no question** (#23, 21s; its sibling #9 got 112K).
- **Free-product paradox** (#38).
- **Fear + a list, with the share ask inside the hook** (#12, 70K).
- **News flash about something in your pocket** (#11, 84K on Instagram; 742K as a YouTube Short).

**Hooks that fail**
- **An abstract maxim** (#40, 10.1K, 0 comments).
- **The answer in line 1** (#68, 1.3K; #57, 3.5K).
- **Low-stakes trivia** (#17, 38K on Instagram; but 775K as a Short with a "Why X?" title).
- **A utility promise** like "Indha video ungalukku dhaan" (#49).
- **"Neenga ninaikkura… kidaiyaadhu"** (#68).

**Hook-word signals**

| Phrase in the hook | Where it appears | Result |
|---|---|---|
| "[Guess]? Illa" (strict form) | #1, #2, #7, #21, #31 | 3 of 5 in the top 10 |
| A rejected-answer loop | #4/#10, #47 | Top 10 and #47 |
| "Yen? Yenna" | Only #1 and #2 (#28 has a bare "Yenna") | Both top 2 |
| "nambuveengala" | #50, #54, #65 | Never above 6.5K |
| Opens with "Dei" | #21, #42, #47, #59 | Never above 28.4K |
| Opens with "Swetha," | 11 reels | Median 63.9K; includes the top 3 |

**Repost tests of the hook** (posting order from shortcodes)

| Script | Versions, in posting order | What changed | Gap |
|---|---|---|---|
| TOTO | #21 "Dei" quiz 28.4K → #68 answer-first 1.3K → #65 "nambuveengala" 1.7K → #7 clean quiz 119K | Quiz vs answer-first vs dare | Quiz wins twice; 17-90x |
| Jio | #57 utility statement ("vaanga poreengannaa… 11 rupees") 3.5K → #13 Swetha offer 63.9K | Hook type | 18x |
| Retro | #66 Swetha "pannuviyaa" 1.5K → #64 Swetha "10 varusham" 1.7K → #60 plain + ask 3.1K → #27 plain, no ask 19.9K | Swetha wrapper, then the ask | 6.4x at the last step (borderline) |
| Halo | #67 "yemaatha mudiyum" 1.5K → #61 "arivaali aakkum" + ask at the end 2.7K → #45 same + early ask 8.2K | Framing, then ask placement | Within noise |
| UPI | #62 paradox 1.9K → #63 "indha dabba" pointing 1.7K → #38 paradox again 10.7K | Nothing in the final step | 5.6x: noise |
| GTA | #29 star roll call 18.4K → #55 record stat 4.8K | Hook type | 3.8x |
| Brazil | #39 Swetha + joke 10.3K → #48 plain 7.2K | Swetha wrapper | Within noise |
| Bank skit | #59 3.3K → #47 7.3K | Nothing | 2.2x: noise |
| Bank loop | #4 167K → #58 3.5K (hook unreadable) → #10 110K | Possibly the loop | ? |

---

## 3. Curiosity mechanics

**How a knot is opened**
- Hold the subject back for one beat ("oru periya request vekkuraar" before saying what it is).
- Say the obvious answer as a decoy.
- Make the viewer the test subject (a self-check).
- Stage a contradiction: people are told not to buy gold, yet RBI brings gold home (#36).
- Put a famous brand next to an unknown maker (Durex and Karex).
- Use incongruity: AI and a toilet; Tesla and Domino's.
- Ask the viewer to guess a number: "McD dhu sumaara guess pannunga… Oru 15 illa oru 10?" → "verum 0.5 to 1%" (Land).
- Cast the system as characters and hold one back (Team B; Antony Das).
- Foreshadow mid-story: "Andha OK dhaan… biggest regret" (#18).

**How a knot is closed (always within 1-2 lines)**
- Self Q&A: "Yen? Yenna…"
- Voiced objection, then the answer: "Appo… maattaangala? Vaaippe illa."
- Disbelief echo, then the explanation: "Toilet company-aa?"
- A local check: "Indiya-laye nadakkudhaa? Yes!"
- An honest correction: "Adhellaam illa, innum… test-e pannala" (#27).
- A deadpan shrink: "Verum minimum capital ₹500 crore irukkaa" (Banks; the joke is the figure). *"Verum"* appears in 13 reels.

**Reveal order**
- What, by about 8s → who or how big (one number) → how (an analogy) → a twist (a second number) → a name or a reframe → what it means for you.
- Only a countdown, a loop or the long-form held-back identity keeps something until the end.

**Twist signposts (each one resets attention)**
- "Aana inga dhaan innoru vishayame irukku"
- "Idhula twist ennanna"
- "Ippo kadhaiya maathapora"
- "Idhula vera level matter ennannaa"
- "Aana adhula oru periya risk"
- "Inga dhaan [X] ulla varaanga" (the hero's entry)
- "Seri ellam okay, adhu epdi"
- "Actually kadhai innum mudiyalla"

**Number escalation**
- **A climbing ladder:** 80K → $5 lakh → $1M → a billion (#18).
- **A 50x jump:** 1 cr → 50 cr (#3).
- **A contrast pair:** 9% of sales vs 51% of profit (#7); 64 clicks vs 10 (#32).
- **Viewer math:**
  - "5,000 into 100" = ₹5 lakh, so you lose ₹15 lakh (#20).
  - An iPhone at ₹84,000 becomes ₹95,000 (Gold).
- **Per-day shrink:** ₹11 a day (#13).
- **Precise decimals for credibility:** 23.08L vs 23.27L (#6).
- **Cinema as the unit of scale:** IPL vs the national box office; the Pepsi family vs Kollywood.
- **Follow ₹100 through the system** (§1.7).

**Pattern interrupts**
- The third rung of a guess ladder.
- A punchline that breaks a loop ("Account dhaan irukku").
- A Swetha reaction.
- A sound mimic (the UPI soundbox line, #38).
- A comic beat ("Aiyaiyo! Magane!", #6).
- A vox-pop cut ("Theriyadhu pa", then "Paatheengala?").
- An inserted English news clip (#36, #41, Jana Nayagan).
- A meme sting ("we are from income tax department", #12).
- An odd visual in line 1.

**Humour**
- **Where it goes:**
  - One laugh in the first 10 seconds (a taboo, self-recognition, a broke joke).
  - One callback at the close (scrolling reels on the toilet; the one-underwear friend).
  - In long-form, a fake lesson before the real one (Pepsi).
- **What works:** self-deprecation (debt jokes in #25; "Naan oru conservative spender" in GTA).
- **What wastes the hook:** a joke that is set up and then dropped, as in #42 ("wives will replace husbands", never called back).

**Density**
- **Hits keep a knot open every 3-10 seconds.**
- **Reels sag wherever 15 seconds or more pass with no question.**

---

## 4. Narration and language

**Register**
- **Grammar and verbs:** a Tamil grammar skeleton with Tamil verbs.
- **Nouns:** English for business ideas (moat, revenue, margin, brand, supply chain, market cap) and English stat words.
- **Spoken units:** breath-length chunks of about 6-12 words.
- **Address:** the viewer is spoken to directly ("neenga / unga") or included ("namma"). Asides use "naan".
- **Long-form:** formal Tamil endings creep in ("solgiren", "irukkiraargal"). Reels stay colloquial.

**Connectors: the backbone of the method**

| Connector | Job |
|---|---|
| Aana | The turn |
| Actually, | The flip (10 reels) |
| Yen? Yenna… | Self Q&A |
| Appo…? | A consequence, or the viewer's question said aloud |
| Inga dhaan | The hero's entry or the climax (9 reels) |
| Eppadi? | A one-word knot |
| Idhoda logic rombave simple / Rombave simple-aa solluren | Promises it will be simple, just before the mechanism |
| For example / … vechukonga / vechuppom | A hypothetical starring the viewer or a named person |
| Sari, appo… | The rhythm of a ladder |
| Seri ellam okay, adhu epdi | Long-form re-hook |
| Paatheengala? | Lands the proof after a vox pop |
| Verum | Deadpan shrink |
| Naan sollala, [X] solraanga | Hands the claim to an authority |
| Adhukku munnaadi | A delay device |
| So, / Result, | The payoff |
| Idhukku per dhaan | The named idea |
| Adhanaala dhaan | Closes the cause-and-effect loop |

**Signature phrases**
- "Idhukku per dhaan"
- "Yen theriyuma?"
- "Vaaippe illa"
- "sathiyamaa kidaiyaadhu"
- "Neenga nambalanaalum"
- "Indha maadhiri valuable-aana contents-ku"
- "andha friend-ukku share pannunga"
- "So, let's nuke it" (and its variants: "so nuke joy"; "…with Breaking Money")
- The boast "Tamil YouTube history laye…"

**How numbers are spoken**
- **Units:** crore, lakh and rupaa; ratios ("1 in 5") beat absolutes.
- **Framing:** per day or per person; viewer math done out loud; cinema as the unit of scale.
- **How many:** the top reels use about 3-4 numbers each (#1 ≈ 3, #2 ≈ 3, #5 ≈ 4). Compare #16 with 15+ (5 comments) and the Gold long-form with 30+ (14K).
- **Don't stack** country percentages, as #14 did.

**Analogies**
- **Everyday:** a CD, a magnet, a ceiling, Netflix, a mall entrance.
- **Cinema:**
  - The Leo family tree for a corporate group.
  - The Sivaji walk for land appreciation.
  - Lucky Baskhar's Gold Spot.
  - Vaaranam Aayiram's six-pack for gym quitters.
  - Chandramukhi stickers for collectibles.
- **Street:**
  - ₹10 vs ₹15 tea (the decoy effect).
  - Medium vs large popcorn.
  - Trying on a ₹500 shirt ten times vs a ₹9,500 game unseen.
- **Idiom wordplay:** "thalaiyila manna vaari" (#28) turns the head camera into throwing mud on your own head. It is the best wordplay on the channel.

**Persona**
- **The narrator** is the smart "anna" who is a marketer first: who makes money here, and how are they nudging you?
- **Swetha** is the curious learner (reversed in #3 with "Theriyum").
- **Prasanna** brings colleague banter and money jokes.
- **Credibility asides:** "Naan oru 4.5 varusham paatha velai" (#8); the GTA confession.
- **Collaboration signature:** GTA closes with a double subscribe (NukeIt and Breaking Money).

**Trust devices**
- **Pre-empting disbelief:** "Neenga nambalanaalum…"
- **Claiming a true story:** "unmaiyaave nadandha oru story".
- **A field check, or doctors consulted.**
- **An honest correction of hype:** #27, "Adhellaam illa…".
- **A skeptic line:** "mottai adippaanga" (they'll hike prices later, #13).
- **A "don't panic" turn before the takeaway:**
  - Banks: "Itha kettu udane… close" (don't close your account after hearing this).
  - Land: "venaamnu sollala" (I'm not saying don't).
  - Jana Nayagan: "release-kku appuram thaan theriyum" (we'll know after release).
- **Trust lines cannot rescue an overclaim.** In #45, "Naanga sollala, scientists solraanga" sat on top of "your dress makes you smart". The study only shows you are *seen* as smart. Check the claim first.

---

## 5. Value and payoff

**Value types, ranked by evidence**
1. **An embarrassing everyday object hiding a named concept:** #1 moat (1.7M); #2 Men's Underwear Index plus Conspicuous Consumption (1.1M, 7.2% likes). It is the strongest pattern, but there are only two examples.
2. **An absurd pairing resolved by a business lesson:** #7, toilet × AI.
3. **A self-check that ends in an emotional reframe:** #5, your height proves your parents' sacrifice.
4. **A secret or a local hack:** #3 tax art, #6 the Pondy plate, #4/#10 the 3% fear fact, #20 the locker's 100x rule.
5. **An identity ranking:** #8.
6. **A news explainer:** #11 (84K), #16 (47.6K).
7. **Policy or debate:** #22, #31, #34. Low reach, decent comments.

**Named concepts are rare among the hits**
- Only #1 and #2 in the top 10 use "Idhukku per dhaan".
- Mid-tier reels name concepts often, at 5.5K-60K:
  - Big Mac Index (#14)
  - Dual sector model (#15)
  - Crowding-out effect (#30)
  - Frictionless sales (#32)
  - Halo effect (#45)
  - Principled confrontation (#54)
- A name raises the value people feel: #2 has 7.2% likes and #15 5.4%. It does not create reach.
- Timing varies: #2 names its idea at about 6s, straight after the decoy; #1 at about 36s.

**How the payoff is phrased**
- **The named-idea line:** "Idhukku per dhaan [concept]", one-line meaning, one authority (Buffett, McKinsey, NFHS).
- **The reframe:** a stat becomes a feeling (#5; #14's "we're not cheap, we're undervalued").
- **A mirrored line (chiasmus) or aphorism:**
  - #15: machines cheap and people's time costly there; people cheap and machines costly here.
  - #19: "uruvaakkavum mudiyum, azhikkavum mudiyum" (a colour can build or destroy a brand).
  - #52: a purpose can come after you start.
- **The thesis inversion:** "IPL is just not a cricket".
- **"You pay":** "Neengalum naanume" (IPL); the platform fee is now on you (#38).
- **The bookend:** "neenga dhaan" (Who Runs India); "pala peroda kanavu" (Land).
- **A fake lesson, then the real one:** Pepsi.
- **The three-viewpoint line:** GTA.

**Rule 1: answer the hook's question in the hook's own terms.**
- #19 asked why only the USA has different packs and never answered it.
- #31 promised India's rank and gave a percentage of GDP.
- #49 broke its own ranking.

**Rule 2: where the payoff lives affects comments, not reach.**
- Withholding the payoff doesn't cut reach: #3 (198K) and #6 (122K) sent it to the description, and the withheld group has a median of 18.4K vs 17.7K.
- What kills comments is the answer being sent to the **description or the next video**: #3, #6 and #14 get 0.005-0.008% comments per view.
- Ending on an **unanswered question** does the opposite: #36 gets 0.35%, #55 0.21%, #29 0.20%.

---

## 6. CTA library

**A. Comments per view (the fair comparison)**

| CTA type | Pattern | Evidence (comments per view) |
|---|---|---|
| Keyword gate | "link venumna, [NUKE / Jio / CM]-nu comment pannunga" | #47 0.72%, #57 0.34%, #13 0.28%, #23 0.23% (the keyword "CM" doubles as a fan wish), #10 0.12% |
| Ending on an unanswered question | Ends on the contradiction or the "why", with no CTA | #36 0.35%, #55 0.21%, #29 0.20% ("muttaal" provocation + question) |
| "What would you choose" game or banter | "Idhula neenga edha…" | #24 0.16%, #25 0.16% |
| Local adoption question | "namma ooru-la vandha book pannuveengalaa?" | #42 0.15% |
| Self-ID ask inside the hook | "unga job irukkaa-nu comment-la sollunga" | #8 0.079% |
| Opinion question | "enna ninaikkireenga" | #15 0.065% (36 comments); #18 0.028%; #31 0.025% |
| Roast-a-friend share | "[trait] panra andha friend-ukku share" | #2 0.055%; #7 0.011% |
| Homework comment | "[concept] irukkura oru company-a comment-la" | #1 0.028% |
| Off-topic puzzle | "how many 100s are printed on the note?" | #11 0.006% |
| Description or next-video pointer | "description-la mention pannirukken" | #3 0.005%, #6 0.006%, #14 0.008% |

**B. Shares and reach (correlation only)**
- Unique scripts with a **share CTA** have a median of **29.1K vs 15.7K** (10 vs 43 scripts).
- Scripts with a **comment CTA** have **23.1K vs 15.6K**.
- **Share forms:**
  - **Roast a specific friend:** the one-underwear friend (#2), the toilet-scrolling friend (#7), the friend who makes strict rules (#30), the friend who takes a loan for everything (#46).
  - **An emotional target:** your parents (#5).
  - **An identity tag:** "90's kids vayasaayiduchu" (#27).
  - **A cause:** sharing helps it come to India (#39).
  - **A share ask inside the hook:** #12 at 0-6s, aimed at the "kodi kodiya transaction" friend, 70K.
- **Endings:** a meme sting (#12) works as a closing laugh in place of an ask.

**C. Keyword gates as a funnel**
- The NUKE reels (#4 and #10, 277K views, 227 comments) led to a Banks long-form of 12.8K (only 10 days old).
- The CM gate (#23) led to Jana Nayagan's long-form at 8.4K.
- So gates produce comments and DM lists, not long-form views. Use them for engagement; don't count on them to move long-form numbers.

**D. Long-form CTAs**
- A comment ask in the middle: Pepsi ~0:54 (spin-off topic); Kinder ~4:34 (collectibles + a milestone).
- A fan or binary question at the end: IPL, NEET.
- Ask which topic to cover next, plus a series tease: Banks, then the credit-card video.
- A double subscribe in collaborations (GTA).
- A personal-list ask: Shrinkflation's "which products did you notice" got 0.90% comments per view.

**E. Where to put the follow or subscribe ask (corrected)**
- **Raw data shows a penalty that isn't real.** Raw medians are 8.2K with an ask vs 16.5K without, but 13 of the 25 reels with an ask are reposts sitting at 1.3-3.1K. With reposts collapsed, it is **23.9K with an ask (14 scripts) vs 18.4K without (39)**.
- **Early asks appear in hits:**
  - #1, after the first reveal, with a reason.
  - #7, inside the open knot ("Adhukku munnaadi").
  - #15, inside the open knot.
  - Pepsi long-form at ~0:44.
- **The repost tests point both ways, and both gaps are within or near the noise floor:**
  - Halo: the early-ask version was best (8.2K vs 2.7K / 1.5K).
  - Retro: the no-ask version was best (19.9K vs 3.1K).
- **The word doesn't matter measurably.** #7, #15 and #45 said "subscribe" on Instagram and did fine. Saying "follow" on Instagram is tidiness, not a rule.
- **Rule (craft, not data):**
  - Keep it to 3 seconds or less, with a reason ("first time kelvi padureengana").
  - Place it while a knot is open, never before the hook has landed.
  - Never let it replace the next beat.

---

## 7. Formats and when to use each

| Format | Use when | Evidence |
|---|---|---|
| **Swetha skit with a money question or an embarrassing object** | An everyday or embarrassing object hides an idea, or a ₹ offer the second voice can answer | #1 1.7M, #2 1.1M, #13 63.9K (vs 3.5K solo); skits 33.5K vs 14.7K |
| **Solo quiz → absurd answer → mechanism** | A hot topic meets a lowly object | #7 119K at 76s |
| **Self-check explainer** | Data about the body, a habit or the wallet that can end in emotion | #5 131K |
| **Countdown** | Identity lists whose #1 is the audience's biggest group | #8 118K vs #46 7.8K, #49 7.1K |
| **Price-ladder skit (short)** | A local hack with near-identical numbers | #6 122K at 28s (close the "why" on screen to win comments) |
| **Interrogation loop** | A fear fact about your own money; long-form funnel | #4/#10 167K / 110K; like rate 1.4-2.4% |
| **Myth-flip + study** | Household money beliefs | #20 28.7K, #30 16.5K |
| **Story with the ending told first** | A founder's rise and fall; can run long | #18 35K at 83s (state the lesson) |
| **Ultra-short fan teaser** | Film or star economics near a release | #23 21s (0.23% comments per view); sibling #9 112K; Short 305K |
| **News explainer with an inserted clip** | Only when line 1 lands on your wallet or something in your pocket | #11 84K; #36 11.3K (but 0.35% comments per view) |
| **Vox-pop / street-interview cold open** | Civic or "you don't know this" topics; proves the gap | Who Runs India 106K (0:26-1:02); Land's renters + loss clips |
| **Two-voice chat explainer** (long-form) | Consumer tricks with props | Shrinkflation (Dairy Milk and Toblerone props), 0.90% comments per view |
| **Choice game / banter** | Only if each option hides a real fact | #24 23K, #25 21K (low value) |
| **System-map long-form** | 5+ actors, a mass Tamil emotion object, the viewer inside, ideally on the news peg | IPL 324K, Pepsi 198K, Who Runs India 106K |
| **Ad breakdown** | Not yet tried on Instagram | The two biggest YT Shorts: 2.6M, 1.4M |

**Platform note**

| Topic | YouTube Short | Instagram reel |
|---|---|---|
| Expensive paintings | 933K | 198K |
| Campa Cola | 775K | 38K |
| RBI plastic notes | 742K | 84K |
| Big Mac burger | 590K | 60K |
| Why labour is cheap | 229K | 55K |
| Stop buying gifts | 188K | 11.8K |
| Pantone 448C | 166K | 33K |
| Bank locker | 133K | 28.7K |
| **Men's underwear** | **162K** | **1.1M** |
| **Taller than your parents** | **48K** | **131K** |
| **Bank balance loop** | **48K** | **167K** |
| **TOTO** | **97K** | **119K** |
| **Petrol** | **31K** | **47.6K** |
| **GTA** | **11K** | **18.4K** |

- **Instagram wins (bold rows):** the spoken line 1 is about the viewer's own body, behaviour or money. The YouTube titles reframed these as big-picture questions ("Can Men's Underwear Predict a Country's Economy?").
- **YouTube wins:** curiosity titles about a brand or an object.
- This is a hypothesis, not a proven rule.
- The Karex Short (962K) has a statement title, not a "Why X?" one. A recession-question Short (146K) may be another cut of it.
- Teasers can work: the Jana Nayagan Short got 305K.
- The Shorts median is 60K, against 12.35K for reels.

---

## 8. What fails, with evidence

1. **Answer-first and dare hooks.** #68 got 1.3K, #65 1.7K and #57 3.5K. "Nambuveengala" never got past 6.5K.
2. **An ordinary object in a pointing hook.** #51 newspaper 6.4K, #52 bubble wrap 6.1K, #63 soundbox 1.7K.
3. **A fantasy hypothetical with no money anchor.** #66, 1.5K.
4. **Distant topics with no stake for the viewer, even with a local bridge.** #54 compared the taxi medallion to the auto permit and still got 5.5K. Others: #56 Dubai 4.4K, #32 Tesla 14.7K, #19 Australia 33K.
5. **Policy and debate topics, for reach.** Reels #22, #31, #34, #41, #44; long-form NEET 6K and RTE 4K. They are fine for comments.
6. **Number ledgers.** #16 (15+ numbers, 5 comments), #26, and the Gold long-form (30+ numbers, 14K).
7. **Broken loops.** #19, #31, #49.
8. **The answer sent to the description or the next video.** It kills comments, not reach (#3, #6, #14).
9. **Teasers cut mid-sentence with no signpost.** #33, #40, #41. #50 is the Banks long-form cold open used as a reel, with no payoff and no gate.
10. **Two theses in one reel** (#37), **a dropped joke** (#42), **a dark ending with no action** (#28).
11. **No value at all.** #53 (a dubbed film scene) and #24/#25 (banter whose facts are unreadable).
12. **Fact errors, overclaims and compliance risk.** See Appendix C, including GTA's "Go to NASDAQ and buy TTWO" stock call.
13. **Treating reposting as a fix.** Identical reposts swing 2.2-5.6x either way.
    - Some later reposts sank: #58 got 3.5K after #4's 167K; #48 got 7.2K after #39's 10.3K.
    - Others exploded: #7, #13, #27, #38, #47.
    - Repost only with one logged change, and judge only gaps over 5x.

**Claims withdrawn from v1:**
- **Length over 60s and unclear audio as reach killers:** the data doesn't support it. Clean audio still matters for understanding.
- **The follow-ask penalty:** it came from reposts.
- **"Long-form teasers die everywhere":** the Jana Nayagan Short got 305K.

---

## 9. Enhancement rules: how to beat NukeIt today

1. **Pull every topic down to something the viewer owns or does, and phrase it as an offer or a guess.** The proven swap: #57's "Pudhu system… vaanga poreengannaa" (3.5K) became #13's Swetha ₹11-a-day offer (63.9K).
2. **Kill the guess by 8 seconds, in the exact form "[Guess]-aa? Illa,".** Use 1-2 decoys; the scripts that do this have a median of 143K vs 16.5K. Never open with "nambuveengala" or "Neenga ninaikkura… kidaiyaadhu".
3. **Line 1 needs an embarrassing object everyone has, or a Tamil anchor.** #1 and #2 have no Tamil anchor; their taboo object does the work. Vijay carries #23 and #9.
4. **Write three hooks for every body and decide with the channel's own tests.** TOTO (quiz beats answer-first and dare), Jio (offer beats utility), Halo ("arivaali" beats "yemaatha"), Retro (plain beats a Swetha fantasy), GTA (roll call beats a record stat). Log every repost with one change, and judge only gaps over 5x.
5. **Write the line-1 visual into the script.** A pointing hook needs an absurd object. Put the key number or salary on screen ("idhudhaan ivanga salary").
6. **Make Swetha the guesser or the objector, never filler.** Give her a ₹ question she can answer. Don't open with "Dei".
7. **Close the hook's loop in the hook's own words, on screen.** For a teaser, give one complete mini-payoff and hold back only the second layer. If you want comments, end on a sharp unanswered question (#36) rather than a description pointer.
8. **Use 3-4 numbers, one contrast pair, Indian units and a cinema unit for scale.** Recalculate every figure. #1 and #2 use about 3 numbers; the Gold long-form's 30+ is the warning.
9. **Pick the CTA for the goal.**
   - Reach: share to a named type of friend that calls back to the hook.
   - Comments: a keyword that doubles as a statement fans want to make ("CM"), or an open question.
   - Long-form traffic: don't count on gates (the NUKE gate got 227 comments, but Banks has 12.8K).
10. **End on a feeling taken from the channel's own best lines.** Gratitude (#5's line to your parents), a roast (#2), a callback (#7's toilet), a bookend ("neenga dhaan"), or a dream ("kanavu"). State the lesson in one line; #18 left its lesson unsaid.
11. **A local bridge must sit inside a stake for the viewer.** An auto permit for the taxi medallion is not enough (#54). Put the viewer's money or job inside the bridge.
12. **Long-form: cast the system as characters, hold one identity back for 2+ minutes, follow ₹100 through it, and put the viewer inside.** Re-hook every 60-90 seconds with the house phrases in §1.7. Add a vox pop or a field check in the first 60 seconds.
13. **Use debates for engagement, not growth.** Jana Nayagan has 0.98% and NEET 0.87% comments per view, against IPL's 0.15%. Expect low reach.
14. **Check the claim before adding a trust line.** No hook may claim more than the body proves (#45's "makes you smart"). Keep a fact log for every script (Appendix C).
15. **Compliance: no buy calls.** Remove lines like "Go to NASDAQ and buy TTWO". Explain how it works, add a "not advice" line, and never name a specific stock to buy.

---

## 10. One-page pre-shoot checklist

Score each item 0 (missing), 1 (weak) or 2 (strong).

| # | Check | Score |
|---|---|---|
| 1 | **Stake:** line 1 names something the viewer owns, uses, does or worships (body, wallet, job, habit, a daily brand, Vijay) | |
| 2 | **Hook task:** within 3s the viewer is guessing, checking themselves, comparing or staring; 10-18 words; the line-1 visual is written down | |
| 3 | **Anchor:** an embarrassing object everyone has, OR a Tamil anchor (person, place, film, object) within 5s | |
| 4 | **Killed guess:** "[Guess]-aa? Illa," by about 8s (or a loop or countdown carries the knot), and a deeper knot opens at once | |
| 5 | **Rhythm:** a knot every 10s or less, each closed in 1-2 lines with a house connector; no 15-second stretch without a question | |
| 6 | **Voiced objection or disbelief, then the answer** ("Appo…? Vaaippe illa" / an echo line) | |
| 7 | **Numbers:** 3-4 at most, one contrast pair, Indian or cinema units, recalculated, source named | |
| 8 | **One everyday, cinema or street analogy** makes the mechanism visible | |
| 9 | **Payoff:** answers the hook's exact question on screen, in its own terms; named idea optional | |
| 10 | **Ending feeling:** a laugh callback, gratitude, pride, "you pay" or "you decide", not just a fact | |
| 11 | **CTA matches the goal:** share to a named friend type (reach) / keyword or open question (comments); any follow ask is 3s or less, has a reason, and comes after the hook lands | |
| 12 | **Claim check:** the body proves the hook; no overclaim; no buy call; script at 115-140 words, or a re-hook if it runs past 60s | |

**What to do with the score (out of 24)**
- **20+:** shoot.
- **15-19:** fix the two lowest items, starting with items 1 and 2.
- **Below 15:** rewrite the hook or change the topic.

**Automatic fails**
- The answer is in line 1, or the hook is a "nambuveengala" dare.
- A pointing hook on an ordinary object.
- A fantasy hypothetical with no ₹ anchor.
- The "why" sent to the description.
- A claim the body doesn't prove.
- A number you haven't recalculated.
- A stock or investment buy call.
- An off-topic puzzle CTA.

---

## Appendix A: decodes of #48-#68

**Original scripts**
- **#49 Metro daily costs (7.1K; 55s; 9 unclear marks)**
  - Hook: "Indha video ungalukku dhaan" plus a cost-list promise, then a follow ask.
  - Body: a countdown from 7 to 1 (per day / per month). Chennai (₹30K a month) is slotted near the top with "kammi dhaan", though it is cheaper than ranks 2-4. Mumbai (₹60K) is #1.
  - CTA: share to the friend who travels a lot.
  - Why it failed: no guess, no "why", an obvious #1, a broken ranking, and the ask before any value.
  - The YouTube version ("Expensive Cities…") got 76K.
- **#50 Banks long-form cold open (6.5K; 0.15% comments per view)**
  - Flow: a dopamine list → the joy of a credit SMS → "nambuveengala?" → a run on the bank → "fraud panraangala?" → "So, let's Nuke It!", and it ends.
  - Lesson: a long-form opener needs a mini-payoff and a gate before it can work as a reel.
- **#51 Newspaper size (6.4K; 1 comment)**
  - An ordinary object in a pointing hook, with the answer half-given ("tax naala"), "2 reason irukku", and a subscribe ask before any value.
  - Britain's tax from 300 years ago, then the audio is lost.
  - The Short got 60K.
- **#52 Bubble wrap (6.1K)**
  - A myth-flip ("reason-e vera"): 1957, two engineers, a 3D wallpaper that flopped, the 1959 IBM pitch, and the moral that purpose can come later.
  - A clean arc on an ordinary object and a well-known story, with no CTA. The Short got 24K.
- **#53 Dubbed film scene (6K; 2 comments)**
  - The readable lines are movie dialogue ("Dave", "Bev") with no business content.
  - A borrowed clip with no decoded insight carries nothing.
- **#54 Uber's illegal start (5.5K)**
  - A "nambuveengalaa?" dare, the auto-permit = taxi-medallion bridge, 2009, the name "principled confrontation", and the mechanism: millions of users leave the government only two options.
  - It ends mid-thought with no CTA. A bridge without a stake doesn't travel. The Short got 28K.
- **#55 GTA 5 record (4.8K; 0.21% comments per view)**
  - A cut of the GTA long-form (0:53-1:19): $815M on day one and Hollywood comparisons, then the spoken slip "3 days-la 1 million" (it was $1 billion).
  - It ends on "Aana inga dhaan oru mukkiyamaana kelvi" (why wait 13 years?).
  - It lost to #29's star roll call. The question ending lifted comments.
- **#56 Dubai DIFC (4.4K; 0 comments; 78s)**
  - "theriyuma?" (it's not tax, not labour) → 2004 DIFC → UK law in English → billionaires need courts → 50 firms became 100+ → "legal system-a oru global product".
  - A good closing line, but abstract, with no Tamil anchor, no stake and no CTA.

**Reposts: what changed**

| Reel | Repost of | What changed | Views |
|---|---|---|---|
| #48 | Brazil #39 | Dropped "Swetha," and the "niraya messages" joke | 7.2K vs 10.3K |
| #57 | Jio #13 | Utility hook with the answer in line 1 | 3.5K vs 63.9K |
| #58 | Bank loop | Hook unreadable; body = #10's reveal | 3.5K |
| #59 | Bank skit #47 | Identical | 3.3K vs 7.3K |
| #60, #64, #66 | Retro #27 | Hook / wrapper / ask variants | §2 table |
| #61, #67 | Halo #45 | Hook framing and ask placement | §2 table |
| #62, #63 | UPI #38 | #63 used the "indha dabba" pointing hook | §2 table |
| #65, #68 | TOTO #7 | Dare hook / answer-first hook | §2 table |

## Appendix B: posting order behind the repost tests
The order comes from Instagram shortcodes, which sort by time. It explains the arrows in the §2 repost table.
- TOTO: #21 → #68 → #65 → #7.
- Retro: #66 → #64 → #60 → #27.
- Halo: #67 → #61 → #45.
- UPI: #62 → #63 → #38.
- Bank loop: #4 → #58 → #10.
- Bank skit: #59 → #47.
- Brazil: #39 → #48.
- Jio: #57 → #13.
- Related pairs that are different scripts: Gold #36 → #26; GTA #29 → #55; Jana Nayagan #23 → #9; RTE #33 → #40; NEET #41 → #44.

## Appendix C: fact-check log (fix these before any reuse)

| Source | Claim | Problem | Fix |
|---|---|---|---|
| #16 | Central excise about ₹12 | About ₹20-22 a litre since 2022 | Verify the current rate |
| #30 | "3 economists" | Gneezy and Rustichini, two authors ("A Fine Is a Price") | Two economists |
| #35 | "Deadweight Loss of Gifting" | The paper is Waldfogel 1993, "The Deadweight Loss of Christmas" | Correct the title |
| #43 | Import bill "11.5 aayiram kodi" | Off by about 100x (it is in lakh crore); E20 blending mixed up with E85 fuel | Lakh crore; separate the two |
| #46 | "95% of you have taken one of these" | 95% is the sum of the loan-type split | Reframe as the share of loans by type |
| #55 | "3 days-la 1 million" | $1 billion (the long-form says so) | Correct |
| #7, #21, #68 | Electrostatic, then electromagnetic chuck | It is electrostatic | Use one term |
| #49 | City ranking | Chennai (₹30K) placed near the top | Re-rank |
| #34 | Job losses stated as an outcome; "world-laye India-la dhaan" | The 11-18 lakh figure was a projection (TeamLease); other countries give equal or longer leave | Say "projected"; drop "world-laye" |
| #32 | "10x" revenue | $4B to $21B is about 5x | About 5x |
| #44 | US has no entrance exam | The MCAT exists (the NEET long-form says so) | Correct |
| #45 | Your dress makes you smart | The study shows you are *seen* as smart | Reword the hook |
| #19 | Youth smoking down 55% | Plain-pack studies show smaller drops | Source it or soften it |
| Pepsi | Jubilant owns Burger King and McDonald's; Devyani "116%" oversubscribed; "16 madangu" | Jubilant runs Domino's, Popeyes and Dunkin' (not BK or McD); Devyani was oversubscribed about 116 times; ₹1.38 lakh cr vs ₹4,000 cr is about 34x | Correct all three |
| Gold | 26% + 25% = 51% tariff; "second largest import oil"; Russia's gold frozen in 2022 | The August rate was 25 + 25 = 50%; oil is the largest import; Russia's frozen assets were forex reserves held abroad | Correct all three |
| Banks | Minimum capital ₹500 cr; "NPA" used for withdrawal caps | The universal-bank minimum is now ₹1,000 cr (verify); the caps came from RBI directions, while NPA means bad loans | Correct both |
| Kinder | Kinder Joy launched in 2011 | 2001 | Correct |
| GTA | 10,000 cr → "₹10 crore" → 9,500 cr; "buy TTWO" via "RBI certified apps" | The numbers drift; it is a stock buy call | Use one number; remove the buy call |

## Appendix D: data caveats and sources
- **Audio that couldn't be decoded:** #9, #24, #25, #53, and much of #4, #17, #43 and #65. They are used as evidence about topic and format, not as script templates.
- **Long-form timestamps:** Who Runs India uses raw timestamps; Pepsi, Kinder, Land and Shrinkflation are approximate ("~").
- **Not available:** share counts and covers. Posting times are decoded in `channels/nukeit/data/reel_post_times_ist.tsv` (not yet analysed). Video age is uncontrolled for long-form.
- **Hook groupings** (decoy, addressed opener, withheld payoff) were hand-coded from the transcripts.
- **Sources:**
  - `channels/nukeit/data/reel_stats.json`
  - `channels/nukeit/transcripts/reels_68_tanglish.txt`
  - `channels/nukeit/data/video_meta.json`
  - `channels/nukeit/data/shorts.json`
  - `channels/nukeit/playbook/longform_channel_decode_notes.md`
  - `channels/nukeit/transcripts/longform_tanglish/` (long-form transcripts, including `Nuke by me transcripts/`)
  - `channels/nukeit/transcripts/longform_tamil_script_whisper/KS7AELgcSwA.txt`
  - `channels/thinkschool/findings.md`
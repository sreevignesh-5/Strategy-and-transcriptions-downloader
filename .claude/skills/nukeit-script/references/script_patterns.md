# NukeIt script patterns: every structure the channel uses, with writing instructions

Built in master round 1 (5 Nov 2026) from a fresh full re-read of all 12 long-form transcripts and all 68 reels. Every reel and every long-form video was given one pattern label (`docs/skill_build_log/master_v2/pattern_labels.json`). Views are medians of unique scripts (repost copies of the same script are counted once, best version). E = evidence, I = our reading. Speakers in our scripts: **Prabha** (host) and **Swetha** (second voice).

**Use this file in P1 (outline).** Pick the pattern first, then write. Never use the same pattern for two scripts in a row: the user wants variety (chapter-wise, full story, non-linear, list, debate), and so does the feed.

---

## 0. The pattern picker

| If the topic is... | Reel pattern | Long-form pattern |
|---|---|---|
| A product or company the viewer knows, with a hidden owner or hidden profit | R1 Guess-ladder skit | L1 System X-ray with a held-back reveal |
| An everyday behaviour (cheap underwear, late fines, gifts) with a name in economics or psychology | R2 Named-idea reveal | L8 Concept plus examples plus skit |
| A shock about the viewer's own money (bank, deposits, tax) | R3 Chant interrogation, or R4 Loophole explainer | L2 Cast as characters (Depositor, Bank, RBI) |
| A rule, tax or loophole that changes what you pay | R4 Loophole or rule explainer | L7 News peg with numbered reasons |
| Something about the viewer's own body or family | R5 Self-check stake | L10 Study-led story |
| The same thing costing very different amounts | R6 Paradox comparison | L1 or L9 |
| A founder or brand with a dramatic turn | R7 Mini case story | L6 Product origin with an obstacle |
| A clever policy another country used | R8 Country hack story | L10 Study-led story |
| This week's news with money inside | R9 News peg explainer | L7 News peg with numbered reasons |
| A ranking people want to find themselves in | R10 Countdown list | L3 Hierarchy ladder |
| A public argument (freebies, NEET) | R11 Debate question | L10 Both sides civic |
| A big launch or release with money behind it | R1 or R6 | L4 Rewind with numbered triggers |
| "Will X hit Y?" (box office, target) | R6 | L9 Can-X math audit |
| A family business empire | R1 | L2 Cast as characters (film cast) |
| Who holds power (politics, hierarchy) | R10 | L3 Hierarchy ladder |
| A buying decision (land, gold, car) | R4 | L5 Problem, analogy story, case, steps |

**Narrative shapes behind the patterns** (pick one on purpose):
- **Non-linear reveal:** answer withheld, identity held back (R1, L1, L4 open on the end and rewind).
- **Chapter-wise / numbered:** reasons, triggers, steps, rungs (L3, L4, L7, R10).
- **Whole story:** one founder or one product told start to end (R7, L6).
- **Cast story:** the system becomes characters from a film the viewer loves (L2).
- **Debate:** both sides, viewer decides (R11, L10).
- **Math audit:** a forecast tested with numbers (L9).

---

## Part A. Reel patterns (45 to 60 s, about 100 to 130 words, 2.2 to 2.6 words a second; measured median 107 words in 45 s)

### R1. Guess-ladder skit (the channel's best reel shape)
**Evidence (E):** 4 unique scripts, median 120,500 views: Karex condom (DY4a2CzPWzz) 1.7M, TOTO toilet company (DeEbQVWDbiI) 119K, car price by city (DZPJ_mOOOXf) 122K, education spend (DZNEUwDPfsF) 15.7K. Measured on reels with 50K+ views: the guess dies at a median 5.8 s vs 12.8 s for the rest.
**What it is:** Swetha asks or answers a guess about a ₹ or everyday product; Prabha kills 2 wrong guesses ("Petrol? Illa. Alcohol? Illa."), the right answer lands on a shameful or surprising object, then 2 knots explain why, ending on a named idea.
**Use when:** the answer is a product, company or place the viewer would never guess, and the "why" fits in 2 knots. **Not when:** the answer is guessable, or the why needs a long history.

| Beat | Time | Words | What to write |
|---|---|---|---|
| Hook question | 0 to 3 s | 12 to 18 | Prabha: "Swetha, [condition], [one thing] mattum [surprising behaviour]." A ₹, a war, a crisis, a ranking. |
| Ladder | 3 to 8 s | 8 to 14 | 2 or 3 one-word guesses, each killed: "[Guess 1]? Illa. [Guess 2]? Illa." |
| Reveal | 8 to 10 s | 3 to 6 | "[Answer]? Yes!" The answer should make people laugh or blink. |
| Follow ask (optional) | 10 to 13 s | 10 | "Idha first time kelvi padureengana, NukeIt-a follow pannikonga." Only once, under 3 s. |
| Knot 1: scale | 13 to 25 s | 30 | One hard number with a Tamil or Indian anchor ("5-la oru condom", "100 varusham"). |
| Knot 2: why | 25 to 40 s | 35 | The mechanism, with the viewer's objection voiced ("Appo customers vera supplier kitta poga maattaangala? Vaaippe illa. Yen?"). |
| Payoff | 40 to 48 s | 15 | The named idea: "Idhukku per dhaan [moat]." Plus one source name if it is a concept (Buffett). |
| CTA | 48 to 52 s | 15 | A comment question tied to the idea ("Indha maadhiri moat irukkura oru Indian company-a comment-la sollunga") or a share line roasting a friend type. |

**Writing instructions:**
1. Line 1 must be a question the viewer silently answers. Write 3 versions and keep the one where a smart viewer would guess wrong.
2. The wrong guesses must be the obvious ones (petrol, alcohol, NVIDIA). One word each. Never explain a wrong guess.
3. The reveal word goes last in its line. Do not add a reason in the same line.
4. Exactly one number per knot; read it in the unit people feel ("5-la oru", "verum 9%", "51% profit").
5. Knot 2 always contains the viewer's objection as a question, answered in one line with "Yen? Yenna...".
6. The named idea is said once, with "Idhukku per dhaan", and never explained twice.
7. Swetha's lines are short (2 to 6 words): a guess, a gasp, an objection. She never lectures.
8. Count words: 100 to 130 (run `scripts/check_script.py`). Cut adjectives first, then the follow ask.

**Skeleton:**
```
Prabha: Swetha, [condition]-e vandhaalum, [one product] mattum [behaviour].
Swetha: [Guess 1]?
Prabha: Illa. [Guess 2]? Illa.
Prabha: [Answer]? Yes!
Prabha: [Scale number in a felt unit]. [Who makes it / owns it].
Prabha: [Event] naala [what changed]. Appo [viewer objection]?
Prabha: Vaaippe illa. Yen? Yenna [mechanism in one line].
Prabha: Idhukku per dhaan [named idea].
Prabha: [Comment question tied to the idea].
```
**Better than the channel (I):** NukeIt's TOTO script needed 4 posts to hit; the version that won used the clean question "Indha 3 company-la endha company...". Always test the line-1 question before shooting; never repost the same script (repost median about 3.5K).

### R2. Named-idea reveal (behaviour, then its name)
**Evidence (E):** 4 unique scripts, median 14,150: Men's Underwear Index (DY9aIR1PYSW) 1.1M, crowding-out fines (DZ4td-1PO7C) 16.5K, deadweight loss of gifts (DZe-59uP5zj) 11.8K, halo effect (Dd_tUOOllSX) 8.2K. The hit used an embarrassing object; the misses used abstract ones (dress, gifts).
**What it is:** an everyday, slightly embarrassing behaviour, a quick "kanjathanamaa? Illa," then the economics or psychology name, then a twist on status.
**Use when:** the behaviour is something every viewer has done or seen (cheap innerwear, late pickups, splurging on phones). **Not when:** the behaviour needs a study to believe (the halo dress reel underperformed).

| Beat | Time | What to write |
|---|---|---|
| Behaviour contrast | 0 to 5 s | "Pasanga 5000 koduthu shoe vaanguvaanga, aana 400 koduthu oru jatti vaanga maattaanga." Two prices, same person. |
| Wrong reason killed | 5 to 7 s | Swetha: "Kanjathanamaa?" Prabha: "Illa," |
| The name | 7 to 10 s | "idhukku per dhaan [Name]. Idhoda logic rombave simple." |
| Mechanism | 10 to 20 s | One cause-and-effect line ("crisis vandhaa first cut panradhu underwear dhaan. Yen? Ulla podradhu, so veliya theriyaadhu.") |
| Local proof | 20 to 30 s | "Indiya-laye idhellaam nadakkudhaa? Yes!" One local behaviour or number. |
| Second name (twist) | 30 to 37 s | A second concept that flips status ("Conspicuous Consumption"). |
| Share line | 37 to 47 s | Roast a friend type tied to the object ("ore underwear use panra andha friend-ukku share pannunga"). |

**Writing instructions:** name the concept within 10 s; give its logic in one line; prove it with one Indian behaviour, not a foreign study; end on a share line that names the object again (the callback is the joke). Check the concept's real origin (the Underwear Index is a folk indicator; label it "solluvaanga").

### R3. Chant interrogation (repetition, then the shock)
**Evidence (E):** 1 unique script, 167,000 (bank 3%, DeUQF_4inOe; 5 posts of the same script ranged 3.3K to 167K, so the hook text, not the idea, decided reach).
**What it is:** the same short question asked 6 to 8 times with rising amounts ("Un bank account-la evvalavu irukku? 1000. ... Kidaiyaadhu."), then the shock number ("verum 3% dhaan"), then the long-form link.
**Use when:** the shock is one number about the viewer's own money, and a long-form explains it. **Not when:** there is no single shock number.
**Writing instructions:** 6 to 8 repetitions in the first 25 s; answers get bigger, then absurdly small; the denial word stays the same ("Kidaiyaadhu"); the reveal is one sentence with one number; close with a keyword gate ("NUKE-nu comment pannunga") only if a long-form exists. Fact rule: CRR and SLR must be correct in the line (3% is CRR only; deposits are also held as SLR 18%).

### R4. Loophole or rule explainer (what the rule secretly does to your money)
**Evidence (E):** 4 unique scripts, median 59,000: rich people buying ugly paintings (DZxALKivVOH) 198K, income tax notices (DZpPUplv8jG) 70.4K, petrol ₹88 vs ₹108 (DaNa1Dtvv5P) 47.6K, bank locker 100x rent (DZuYXJ7vitn) 28.7K.
**What it is:** a rule nobody reads, told as a money consequence for the viewer, with one worked example.
**Use when:** a rule (tax, RBI, VAT) has a number that surprises. **Not when:** the rule is under dispute or not notified.

| Beat | Time | What to write |
|---|---|---|
| Strange behaviour or price | 0 to 5 s | "Indha maadhiri kevalama irukkura paintings-a yen panakkaaranga vaangraanga?" |
| The rule named | 5 to 12 s | One line: what the rule is, who made it. |
| Worked example | 12 to 35 s | ₹ in, ₹ out, step by step ("1 crore-ku vaanguvaanga... 50 crore-nu report... taxable income-la 50 crores minus"). |
| India check | 35 to 42 s | Does this work in India? Cite the section (80G) or the RBI rule. |
| Action or CTA | 42 to 50 s | What the viewer should do, or a comment ask. |

**Writing instructions:** every rule gets its source and date said on screen (Section 80G; RBI locker rule 100x rent); show the maths in rupees, never percentages alone; split a price into its parts (petrol: base 69, excise 12, dealer 4 to 5, state VAT 23) and name the part that changes; end on what the viewer can check. **Better than the channel:** never send the "why" to the description (DZPJ_mOOOXf did, and it is a known fail); say it.

### R5. Self-check stake (the viewer measures themselves)
**Evidence (E):** 1 script, 131,000 (height vs parents, Da5EEuBvBtG), sent to parents.
**What it is:** line 1 lets every viewer check themselves ("Namma parents-a vida namma height adhigama irundhaale..."), then the science, then a national survey number, then a share to family.
**Writing instructions:** the test must be doable in 2 seconds (height, salary, phone bill); one mechanism line (the first 1,000 days decide); one Indian survey number with its name (NFHS); the payoff turns the result into a feeling ("avanga avangala paathukittadha vida ungala adhigama paathukittaanga"); the share target is family. Health topics: say what the survey measured, no cure claims.

### R6. Paradox comparison (same thing, two prices)
**Evidence (E):** 2 scripts, median 57,550: Big Mac Switzerland ₹680 vs Chennai ₹220 (DYl8WgHOHRw) 59.8K, same garbage job ₹5,000 vs ₹3,00,000 (DZHuSxTPltv) 55.3K.
**What it is:** two numbers for the same thing in line 1, a flip of the obvious reading ("Idhu namakku nalladhu-nu ninaicheengana, sathiyamaa kidaiyaadhu"), a named tool or theory, one current data point, and the India meaning.
**Writing instructions:** the two numbers must share a unit and a date; the flip comes in the next line; name the tool and its year (Big Mac Index, 1986); give one current value with its source (Jan 2026 data); end with a cliff to the next video only if it exists. Check: same period, same product, same unit.

### R7. Mini case story (one founder, one turn)
**Evidence (E):** 6 scripts, median 10,419: Campa (DYhjGe7PaBm) 38.2K, Victoria's Secret founder (DYzJSEWvqQ0) 35.1K, Tesla and Domino's clicks (DYYvTWVPkwW) 14.7K, bubble wrap (DemAi4bDzss) 6.1K, Uber (DZ7QfX9vBY-) 5.5K, Dubai DIFC (DeeRXQPCUxJ) 4.4K.
**What it is:** a whole story in 50 to 80 s: the end first, then the turning decision, then the lesson in one line.
**Use when:** the story has one decision that changed everything and a number that shows it. **Not when:** there is no Indian stake (foreign stories with no Indian angle are a known fail).
**Writing instructions:**
1. Open on the ending or the irony ("billion dollar revenue-nu therinjadhum..."), not on the birth year.
2. One date per beat: start year, turn year, result year.
3. The turning decision is told as a choice ("Roy-um okay-nu solliduraaru. Andha OK dhaan avaroda life-oda biggest regret.").
4. One number shows the size of the turn (5 lakh dollars to billion-dollar empire).
5. The lesson is one line in plain words, then a comment question.
6. Sensitive endings (suicide) need care: no method, a respectful line, and a helpline in the description.
**Better than the channel:** tie every foreign story to an Indian brand or rule (Campa did this and beat the foreign stories 3 to 7x).

### R8. Country hack story (a clever policy elsewhere)
**Evidence (E):** 2 unique scripts, median 21,650: Australia plain packets (DaVA8E9ydYK) 33K, Brazil Transparency Card (DYep0WkPnhc) 10.3K.
**Writing instructions:** line 1 is a visual contrast ("India, Australia-la cigarette packet ippadi irukkumbodhu, yen USA-la mattum ippadi?"); the hack is one tool or one colour (Pantone 448C); give the measured result with its source and say what it does not prove (correlation); end with "Indha tool India-ku thevaiyaa?" Check the claimed result carefully: policy results are often over-attributed.

### R9. News peg explainer (this week's news, the money inside)
**Evidence (E):** 7 unique scripts, median 18,900: plastic notes (DY_8zG-Pb4u) 84.4K, JioPC ₹11 a day (DebtMpLgU0f) 63.9K, gold (DYW41RstScr) 21.1K, head-camera robot jobs (DZzikiOvR1t) 18.9K.
**What it is:** a dated announcement, the ₹ consequence for the viewer, one surprising cost or number, and a comment ask.
**Writing instructions:** the news goes in line 1 with who announced it; the money for the viewer is in line 2 (₹ per day, per bill); one cost number with its source (RBI destroyed 23.8 billion notes; ₹6,372 crore print bill is the whole bill, not only torn notes); one history line if it was tried before ("2012-laye trial"); end on a question that makes people check their wallet ("indha 100 rooba note-la ethana 100 irukku?"). Status words: plans stay "plans"; announced is not started.

### R10. Countdown list (find yourself in the ranking)
**Evidence (E):** 3 scripts, median 7,759, but one hit: burnout jobs (DZjVXu_v6ui) 118K. The misses (loans, city costs) had no personal identity in the list.
**Writing instructions:** use a list where the viewer's own job, city or habit is likely to appear; say "comment-la sollunga unga job irukkaa" before the list; count down 10 to 1 with one number per item at most; put a personal line in the middle ("Naan oru 4.5 varusham paatha velai idhu"); the number 1 is the most common job (IT), so most viewers see themselves; name the source of the ranking (McKinsey report) and check it is a real ranking.

### R11. Debate question (both sides, you decide)
**Evidence (E):** 4 scripts, median 11,221: freebies (DYMBgnvPbiZ) 24.8K, maternity leave (DbS1Gx-Pg_u) 12.9K. Good for comments, weak for reach.
**Writing instructions:** line 1 states both sides as two offers ("Indha aatchi vandhaa 2000, indha aatchi vandhaa 2500"); one named study for side A (Abhijit Banerjee), one institution's caution for side B (RBI); a Tamil Nadu example (free bus, women's workforce); end with "naattukku [X] thevaiyaa illaiyaa?" Never take a side; never use a party's slogan.

### R12. Long-form teaser cut (AVOID as is)
**Evidence (E):** 7 scripts, median 13,500; every teaser that ended before its payoff stayed low.
**Fix:** if a long-form must be promoted, cut a complete reel from it (its own hook, two knots and a payoff), then add "full video link-ku [keyword] comment pannunga". Never end a reel on an unanswered question.

### R13. Science or future claim (handle with care)
**Evidence (E):** 2 unique scripts, median 15,300: age reversal (DeJoZy-kRAj) 19.9K.
**Writing instructions:** the claim and its limit come together ("prove panniyirukkaanga" was an overclaim for a cell-lab result); say "cells-la", "mice-la", "humans mela test pannala"; name the lab and the year; end with a light share line, not a promise.

**Retired shapes (E):** pure skits with no ₹ question (median under 15K, several under 6K) and business-model walks with no guess (UPI app revenue 10.7K) underperform; fold them into R1 or R4.

---

## Part B. Long-form patterns (5 to 7 minutes, about 152 words a minute, 760 to 1,060 words)

Speaking speed re-measured in master round 4 on spoken words only (timestamp marks removed) from all 12 spoken long-form videos: median 152 words a minute, median 949 words a video. Reels: median 107 words, 140 words a minute. Drafts are counted the same way by `scripts/check_script.py`.

All long-forms open with the house opening: a silent question, the obvious guess flipped inside 20 s, a Tamil-unit scale, a snap line, 2 to 3 questions, "Let's Nuke It!" (see `beat_maps.md`). The pattern decides what happens after it.

### L1. System X-ray with a held-back reveal (non-linear)
**Evidence (E):** IPL Is NOT Cricket (twjVzCNhnME) 324,218 views, the channel's best video. Structure measured: paradox open (a team that lost 17 years sold for ₹16,660 crore) 0:00, scale vs the whole film industry 0:15, "Let's Nuke It" after the question, revenue pie 1:05 to 2:09, myth-bust on owners 2:09, Team A (CSK) vs "Team B, naan last-aa solgiren" 2:41, the reveal (RCB) 4:51 (80%), the "who pays: neengalum naanum" payoff 5:22, thesis "IPL is not cricket, it is a corporate structure".
**What it is:** decode a system the viewer loves as a business, with one identity held back until about 80%.
**Use when:** a popular system (league, festival, industry) has a money machine behind it and two comparable players. **Not when:** you cannot find a second player to compare.

| Beat | % | Words | What to write |
|---|---|---|---|
| Paradox open | 0 to 10 | 90 | A loser sold for a record, or a tiny thing worth more than a famous thing. Tamil-cinema scale. |
| Promise + "Let's Nuke It!" | 10 | 25 | "IPL pinnaadi ennellaam nadakkiradhu-nu paarppom." |
| Money pie | 10 to 30 | 170 | Revenue split in 4 to 6 slices, biggest first, each with one example brand. |
| Myth-bust | 30 to 38 | 70 | "Niraiya per ninaichuttirukkeenga... aanaal avar verum 55% thaan own panraaru." |
| Team A vs held-back Team B | 38 to 75 | 300 | Same 3 money sources for both; Team B named only by numbers. |
| The reveal | 75 to 82 | 70 | "Indha team vera yaarume illa." The surprise plus the record. |
| Who really pays | 82 to 92 | 90 | Follow the money to brands, then to "neengalum naanum". |
| Thesis + CTA | 92 to 100 | 60 | "[System] is not [surface]. It is [real thing]." Comment poll. |

**Writing instructions:**
1. Choose the held-back player so that the reveal is a twist (the loser who sold for the most).
2. Use the same 3 measures for both players (central money, jersey sponsors, tickets and merchandise), so the comparison is fair.
3. Give the held-back player at least 3 clues the viewer can guess from (17 years without a trophy, first title in 2025).
4. Every slice of the pie has a number and one brand the viewer knows.
5. The "who pays" beat must land on the viewer's own spending, not on the government.
6. The economic impact number must have a study behind it (₹50,000 crore had none: a known error; use the KPMG BCCI figure or drop it).
**Better than the channel:** say "approx" and the source for team revenues; check every superlative ("biggest deal in sports history") against a dated list.

### L2. Cast as characters (whole system as a film cast)
**Evidence (E):** This One Family Controls Pepsi (Va2KQnDwaHc) 197,539 (Leo cast: Varun Beverages = Leo Das, Devyani = Elsa, Ravi Kant Jaipuria = Antony Das, PepsiCo and Yum = the parents); The Truth About Banks (AWpD714clhI) 12,843 (3 characters: Depositor, Bank, RBI as umpire, then "Priya" the student). The film cast beat the generic cast 15x.
**What it is:** map every player in a system onto characters from one film or one family the viewer knows; explain each player through their role in the film.
**Use when:** 3 to 5 linked companies or institutions are hard to tell apart. **Not when:** the film mapping would mock real people or a tragedy.

| Beat | % | What to write |
|---|---|---|
| Scale open | 0 to 10 | "Intha oru family thaan neenga day-to-day consume pannra [brands]..." plus a Kollywood-revenue comparison. |
| Promise of the film | 10 to 15 | "Leo movie reference-a vechu solren." Subscribe ask goes here, once. |
| Primer | 15 to 25 | Who the parent is (PepsiCo), why franchises exist (rules, tax). |
| Character 1 | 25 to 45 | "Idhara namma Leo Das-a vechikkalam." Role, plants, outlets, one hit product (Sting ₹20). |
| Character 2 | 45 to 60 | "Annanuku oru sister irupangala..." Role, outlet share, rival. |
| Hidden father | 60 to 75 | The person behind both, revealed as the film's father. |
| Origin flashback | 75 to 88 | "Adhuku namma 1940s ku ponum." How the family got the network. |
| Value + lesson | 88 to 100 | Net worth with its source, a lesson the viewer can use. |

**Writing instructions:** pick a film released in the last 3 years with a clear family structure; give each character one line of film memory and one hard number; reveal the father last; keep the mapping consistent (never switch films); label net worth as an estimate. **Better than the channel:** the Pepsi video called personal net worth "valuation": write "family worth (Forbes estimate)".

### L3. Hierarchy ladder (bottom rung to top, then flip the power)
**Evidence (E):** Who Really Runs India? (KS7AELgcSwA) 105,913. Measured: hypothetical job offer open 0:00 (you appoint someone with perks and can't fire them), vox pop 0:30 to 1:31, promise and the cine-actor promise 1:31, "Let's nuke it" 2:02, voting types 2:02, rungs councillor 3:06, mayor 3:37, MLA 4:41, MP 5:15, CM 5:45, Governor 6:45, PM 7:18, President 7:50, twist (villagers get 4 votes; Dharmapuri 81% vs Chennai 53%) 8:23 to 9:25, payoff "power is with you" 9:57.
**What it is:** climb a ladder rung by rung with the same 4 facts per rung, then a twist that hands power back to the viewer.
**Use when:** a hierarchy or ranking the viewer is inside (government, salaries, company grades). 
**Writing instructions:**
1. Open with the job-offer hypothetical: describe the perks of the top role as if the viewer is hiring.
2. Add a vox pop or field check in the first 60 s (people don't know whom to call).
3. Use the same 4 slots on every rung: eligibility, salary, perks, powers. Keep the order.
4. Use one Chennai example place for the lower rungs (a ward in Perambur).
5. Put the twist after the top rung: a fact that reverses who is powerful (village voters, turnout).
6. End on the viewer's power, in one line.
**Better than the channel:** every salary and perk needs its notification and date (the MP allowance changed in March 2025).

### L4. Rewind with numbered triggers (non-linear: start at the record, rewind, then list)
**Evidence (E):** The Genius Business Strategy Behind GTA 6 (3WdBlJcdeSo) 47,512. Measured: star-collection comparison open 0:00, "Let's nuke it" 0:32, "2013-ku rewind panni pogalaam" 0:32, the add-on business 1:02, numbered "4 Psychological Triggers" 2:38 to 3:39, nostalgia story (net centre, pirated CDs) 3:39 to 4:10, Nestle Japan case 4:10 to 5:11, stock lesson 5:11, 3 trump cards 5:42 to 6:43, close 7:15.
**What it is:** open at today's record, rewind to the decision years ago, then explain the result with 3 or 4 numbered triggers and one nostalgic story.
**Writing instructions:** the record must be checked (pre-order figures were never published: a known error; use "reports say" or drop); the rewind line uses the year; triggers are numbered and each has one Indian example (medium vs large popcorn); place the nostalgia story after the triggers to re-hook; never end on a stock tip (the "buy TTWO" ending broke our no-buy-call rule).

### L5. Problem, analogy story, case, steps (how-to with a teacher story)
**Evidence (E):** Don't Buy Land Until You Know This One Thing (wcAjXgILKyU) 20,980. Measured: dream (own house) with vox pop 0:00, the problem (fake DTCP lands, Neeya Naana loss clips) 0:33, "dark strategy" tease 0:33, "kutti story" exam analogy (copy the topper) 1:04, McDonald's is a real estate company 2:08, research method 3:45, impact data 4:18, steps 1 to 4 4:52, disclaimer 5:54, warning 6:26.
**Writing instructions:** start from the viewer's dream and the pain of failing it (a real clip or vox pop); tease one "secret strategy" with a famous brand; tell the analogy story before the case (the exam topper); give the case with numbers; then numbered steps the viewer can do this week; end with a caution and a "consult a professional" line. **Better than the channel:** check the case's numbers (McDonald's franchised share is about 95%, not 85%; outlets 45,356 in the FY2025 10-K).

### L6. Product origin with an obstacle (whole story, chronological after a paradox open)
**Evidence (E):** This Chocolate Was BANNED in the US (13BPK6LvtBs) 14,826. Measured: paradox open (banned in the US, ₹150 crore in India) 0:00, "1974-ku time travel" 1:08, the insight (parents' pain point) 1:38, the US 1938 law 2:11, smuggling story (60,000 eggs seized in 2011) 3:13, the redesign 3:45, collectibles across Indian brands (Gems panda, Chandramukhi stickers) 4:18, FOMO 4:50, editions 5:25.
**Writing instructions:** paradox in line 1; time-travel line with the year; the founder's insight as a pain point of parents or users; the obstacle as a law or rival with its year; the fix as a design change; then widen to Indian brands that used the same trick (nostalgia objects); end on the named psychology (FOMO). **Better than the channel:** check the law claim (the 1938 FD&C Act applies to embedded non-nutritive objects; the rule did not change in 2017, Kinder Joy's split design is what complied).

### L7. News peg with numbered reasons (chapter-wise explainer)
**Evidence (E):** India's Secret Gold Move (0zqJ-rUnI4A) 14,033. Measured: the PM's request 0:00, the twist (RBI moved 168 t home) 0:30, "Let's nuke it" 1:03, Reason 1 tariffs 1:33, Reason 2 war and oil 2:38, Reason 3 investors leave 3:08, forex as the country's bank account (analogy) 3:38, 3 uses numbered 4:11, rupee impact (iPhone, petrol, Dubai trip) 5:15 to 6:22, why gold 6:22, RBI vs people mechanism 7:26, the real reason (Russia 2022) 8:33, both good 9:04.
**Writing instructions:** dated quote in line 1; the twist in line 3 ("aanaa inga neraya perukku theriyaadha oru vishayam"); 3 numbered reasons, each with one number and one source; one household analogy for the hard concept (country's savings account); the impact on the viewer's wallet with 3 examples (phone, fuel, trip); the hidden reason last. **Better than the channel:** mechanisms come from the institution's text (RBI does not buy gold "through currency swaps"; this was an error); check percentages ("34% of world crude" through Hormuz is wrong; about 20% of world oil use).

### L8. Concept plus examples plus skit (the named idea, many proofs)
**Evidence (E):** Shrinkflation (EsR0MeKh0mU) 10,438. Measured: price question (Boomer still ₹1) 0:00, the concept named 0:00 to 0:31, inflation defined with milk ₹36 to ₹58 0:31, examples (Dove 100 g to 90 g, Toblerone, American Airlines olive, Boomer weight, Dairy Milk size) 1:04 to 2:05, skimpflation via a skit with Swetha 2:05 to 3:12, adulteration difference 3:12, services (OTT logins) 3:46, why companies do it 4:19, comment ask.
**Writing instructions:** the price question uses a childhood product; name the concept in the first 15 s; 4 to 5 proofs from products the viewer buys, each with before and after numbers; a skit break in the middle to voice the viewer's doubt; a legal line (what is legal vs adulteration); end with "neenga endha product-la notice pannirukeenga?". **Better than the channel:** every before/after number needs a dated source or the pack photo.

### L9. Can-X math audit (a forecast tested with numbers)
**Evidence (E):** Can Jana Nayagan REALLY Cross ₹1,000 Crore? (0mmOUEluVG4) 8,354. Measured: the question 0:03, budget 0:03, 5 revenue rights 0:33 to 1:34, the leak problem 1:03, ticket split walk (₹160: GST ₹24, net ₹136, producer ₹55 to ₹70) 2:05 to 2:38, two distributor deals 2:38 to 3:38, sliding scale 3:38, field trip (Bangalore ₹800 ticket) 4:09, 2.0 comparison 4:39, final maths (₹35 crore a day for 28 days) 5:39, the advantage (last film, repeat viewers) 5:39 to 6:14.
**Writing instructions:** state the target and the cost; list every revenue stream with a number; walk one ticket rupee by rupee; add one field check; compare with one past case; finish with the required run-rate (per day) and the one factor that could beat it; never declare the answer; say "release-kku appuram dhaan theriyum". Fact rule: every ticket price must be the state's actual rule (Tamil Nadu cap) with its date.

### L10. Both-sides civic or study-led story (debate or experiment)
**Evidence (E):** NEET (7wi1If5Xz1g) 6,088; rich and poor kids study together (dll7jEI4cBA) 4,024. Both underperformed for reach. The study story (a 2007 Delhi notification, a Harvard study, 3 games) is the stronger shape; the debate shape scored lowest.
**Writing instructions:** open on a dated scene with a fear ("2007, Delhi... parents-ku oru notification"); name the study and the researcher; give the 3 tests as a numbered set; end with the viewer's action (the official portal link); if it is a debate, give each side its strongest data and its institution, and close with the viewer's verdict question. **Better than the channel:** for reach, pair the civic topic with a money hook in line 1 (fees saved, seats lost), as the playbook's top long-forms do.

---

## Part C. How to make any pattern better than the channel (checked on every draft)
1. **Variety rule:** the last 3 scripts must use 3 different patterns. Log the pattern in the script header.
2. **Every pattern still needs the neck:** a silent question in line 1, the guess killed by about 8 s (reels) or 20 s (long-form), knots closed in 1 to 2 lines.
3. **Stories inside patterns:** chapter-wise patterns (L3, L4, L7) need one real dated story in the middle third to re-hook; story patterns (L6, R7) need one hard number per beat to stay "Nuke".
4. **The reveal is earned:** held-back identities need 3 fair clues; twists must be checked facts, not framing.
5. **Accuracy beats the channel:** apply `checklist.md` section C and the claim log to every pattern; the channel's own slips are listed under each pattern's "Better than the channel".

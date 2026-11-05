# Epaphra script patterns: all 13 structures, with writing instructions

Built in master round 1 (5 Nov 2026) from a fresh re-read of all 41 case-study transcripts (structure skeletons of every video: opening, every signpost line with its timestamp, closing). Every video has one pattern label (`docs/skill_build_log/master_v2/pattern_labels.json`). Views are as of 23 Oct 2026. E = evidence, I = our reading. Timestamps are from the transcripts. Write in our own identity (default: NukeIt, host Prabha, launch line "Let's Nuke It!"), never with Epaphra's branded lines.

**Use in P1 (outline).** Choose the pattern before writing. Rotate: no two scripts in a row with the same pattern.

---

## 0. The pattern picker

| The topic is... | Best pattern | Median views (n) |
|---|---|---|
| A painful social habit or crime (colourism, violence) with many causes | P1 Whodunit / lineup of culprits | 429,791 (2) |
| A money or life choice the narrator lived through | P2 Memoir with numbered lessons | 242,135 (2) |
| A daily feeling or habit with a science answer (tiredness, loneliness) | P3 Problem, mechanism, fixes | 176,021 (4) |
| A ritual or spend that looks irrational (weddings) | P4 Riddle, then a layer stack | 367,188 (1) |
| A buying decision people argue about (gold, voting) | P5 Question, experiment, double reversal, rating | 314,598 (2) |
| A world of people the viewer can't enter (chess families, operation theatre, a company) | P6 Documentary with witnesses | 263,819 (5) |
| A public money system (UPI, state debt, budget, fuel policy, water) | P7 Civic money trail / household audit | 163,754 (12) |
| A concept that grows in stages (money, fandom, skill) | P8 Stage ladder with a framing story | 151,829 (3) |
| A product with hidden maths (credit card, CTC) | P9 Toy-model decode | 186,315 (2) |
| A founder or company empire | P10 Founder story | 45,490 (2) |
| Tools or skills to learn | P11 Listicle with demos | 220,999 (2) |
| A viral clip or a book | P12 Reaction with lessons | 65,505 (2) |
| A definition ("what is IT") | P13 Primer (avoid unless fused with P3) | 51,785 (2) |

**Length (measured, master round 4, spoken words only):** Epaphra speaks 163 words a minute; the median video is 2,649 words (about 16 minutes). The beat tables below give words for the stated runtime; scale them to the brief's target and let `scripts/check_script.py` gate the draft.

**Shapes:** P1 and P5 hold the answer late (mystery); P3 and P9 answer early (self-help); P2 and P10 are whole stories; P4 and P8 are chapter-wise (layers, stages); P6 is non-linear documentary (scenes cut between people); P7 is a money trail.

**Two rules every pattern shares (E):** a personal stake in the first 10 s (all 10 top videos), and the first number by about 9 s in hits (29 s in misses).

---

### P1. Whodunit / lineup of culprits (mystery, answer at the end)
**Evidence (E):** The Curse of Dark Skin (YGVdJ1ILQ30) 486,051, the channel's best; Why Do Men Rape? (d0VGwJeFVwA) 373,532.
**Measured beats:** Rape (14:44): composite character born in a named village on a named date 0:05, the crisis 0:39, "investigation" framing 1:15, primary suspect revealed 4:35 (31%: the teacher who skips the sex-education chapter), secondary suspect 6:13 (42%: the trusted uncle), the courts 8:27 (57%), alcohol 10:02 (68%), the last suspect everyone named first 11:17 (77%: the attacker and patriarchy), a real offender's interview 11:38, "Megha is a representation of many stories" 12:44 (86%), the alternate hopeful ending 13:53 (94%). Dark skin (19:08): the household sentence 0:00, a personal school memory 0:20, launch 1:17 (7%), a child is born (the life path) 1:18, cinema heroines 7:51 (41%), biology (melanin) 11:20 (59%), history: where the colour hierarchy began 11:58 to 15:13 (63 to 79%), "end of the day naanum oru human" 16:30 (86%).
**What it is:** a crisis, then suspects revealed one per chapter in one of two orders (below), and a verdict that "everyone" is involved, ending on what changes if each suspect changes.
**Use when:** a harm with many causes that people usually blame on one. **Not when:** the topic is light or the "suspects" would be real private people.

| Beat | % | Words (17 min) | What to write |
|---|---|---|---|
| Cold open: a person and a crisis | 0 to 5 | 120 | A composite character (say "composite" on screen) with a village, a date, a dream; or the household taunt. |
| The question and the method | 5 to 9 | 90 | "Yaaru kaaranam?" Promise the investigation. Launch line. |
| Suspect 1 (least obvious) | 10 to 35 | 600 | A system actor the viewer never blamed (a teacher skipping a chapter). One real dataset. |
| Suspect 2 | 35 to 50 | 400 | Closer to home (family, a trusted person). One real case with date. |
| Suspect 3 to 4 | 50 to 72 | 550 | Institutions (courts' delay with a number) and triggers (alcohol: "thappu, aana kaaranam illa"). |
| The obvious suspect, last | 72 to 85 | 350 | The one everyone named first, now understood through the others. A real quote from the record. |
| The representation line | 85 to 88 | 60 | "Indha character pala kadhaigaloda representation." |
| The alternate ending | 88 to 97 | 230 | Replay the opening life with every suspect fixed. |
| Close | 97 to 100 | 60 | Care line, helpline on screen, our sign-off. |

**Two suspect orders (master round 4; both are in the channel):**
- **Order A, re-understand the obvious (Rape, d0VGwJeFVwA):** least expected first, the obvious suspect last, now seen through the others. Use when the obvious suspect really is guilty but the viewer blames it for the wrong reason, and the lesson is that the whole system made it.
- **Order B, clear the obvious, reveal the hidden (Dark skin, YGVdJ1ILQ30: cinema and the household first, history and its hierarchy last):** start with the suspects the viewer already blames, shrink or clear each with evidence, and end on the hidden cause nobody suspected. Use when the popular blame is mostly wrong and the real cause is structural or invisible (a rule, a calendar, a history). Our test (`channels/nukeit/scripts/longform/Who_Made_Your_EB_Bill_P1_DRAFT.md`) used B: AC, assessor, the free units, the budget, then the calendar.
- Choose the order in P1 and say it in the script header. Never mix them: in A the last suspect is the famous one; in B it is the unknown one.

**Two devices that made the round 4 test work (I, tested):**
- **Detective arithmetic:** each suspect's evidence explains a part of the total, and the remainder points to the next suspect ("AC explains ₹1,570 at most. The bill is ₹2,107. ₹537 is still unexplained."). The viewer keeps watching to close the gap; the verdict reconciles to the rupee.
- **A jury voice:** in NukeIt identity, Swetha guesses the culprit at each suspect and Prabha answers with evidence. This puts NukeIt's own guess-and-kill engine (killed guesses: 143K vs 16.5K median, reels) inside Epaphra's long mystery. The jury never wins a guess until the verdict.

**Writing instructions:**
1. Order the suspects by the order chosen above (A or B). The surprise is the last suspect.
2. Each suspect gets: the suspicion line, a scene, one Indian dataset (NCRB, NFHS, the utility's own numbers) with its year, its share of the total (detective arithmetic), and a close line that hands off to the next suspect.
3. Separate facts from allegations; never name a living private person.
4. The final chapter replays the opening character's life with each fix (a good teacher, a safe office, a fast court).
5. Care rules: no graphic detail, no blame on the victim, a helpline on screen.
**Better than the channel (I):** say "composite character" on screen at first appearance; name every dataset and its year on air (the channel did not); check courtroom-delay numbers against the NJDG.

### P2. Memoir with numbered lessons (confession, then an acronym)
**Evidence (E):** Don't Invest Your Money in Your 20s (LC7v1onTPtI) 394,856; Marks Don't Matter (1PtRiRbdQ2s) 89,415.
**Measured beats (LC7v1onTPtI, 19:06):** the misdirected confession "toxic relationship... with money" 0:00 to 0:06, a childhood scene (₹25 milkshake, ₹5 a day from amma) 0:11 to 0:41, the turn "ippo enakku 25 vayasu" 1:44, the first earning 3:13, the book that changed him 3:52, the acronym lesson starting with S (Scale) 8:33, a second scene (shawarma shop talk, first internship) 12:03, comparison ceiling 14:08, the experiment 17:00, close 18:40.
**What it is:** the narrator's own money or life story in 3 acts, each act yielding one lesson; the lessons spell an acronym; the opening object returns at the end.
**Use when:** our host has a true story that fits. **Not when:** the story would be invented: never fake a memoir.
**Writing instructions:**
1. Open with a misdirection that reveals in 4 s ("Naan romba varushamaa oru toxic relationship-la irukken. Yaar kooda? Kaasu.").
2. One childhood scene with a price and a family member (₹25 milkshake, ₹5 a day).
3. Three acts: the wound, the discovery (a book, a mentor, a failure), the system you now use.
4. Name the lessons as an acronym or numbers; each lesson has a story and one rule.
5. Callback: the opening object (the milkshake) returns in the last minute.
6. Close with permission ("do it if it fulfils you, just know why").
**Better than the channel:** credit the book or person the lessons came from on air; give any returns with dates and as "not investment advice".

### P3. Problem, mechanism, fixes (answer early)
**Evidence (E):** Tiredness Is a Lie (Q9Jw_QdRd5I) 391,297 in 8:22; No Real Friends (81FB1ni4CQ4) 205,481; Trapped (rJg3Q6UJylg) 120,613; Social media clones (rQ-E9ero8ZU) 146,561.
**Measured beats (Tiredness, 8:22):** a scale fact (8 billion people, 24 hours) 0:00, the contradiction (a book tires us, 2 hours of scrolling does not) 0:23 to 0:37, "not motivation, science" 0:39, launch 0:48, the sponsor with a loop 1:27, the core answer by about 14%, mechanism 1, mechanism 2 with an "aanaa" re-hook, a bridge question, fixes 1 to 4 (from 4:51, 58%), a close aphorism 8:11. No Real Friends (13:38): two tribes 0:00, "I was both" 0:39, a 3-part framework 1:12 (9%), root cause 1 1:43, root cause 2 3:35, a named experiment (Rat Park, Bruce Alexander, 1970s) 6:53 (50%), fixes from 7:48 (57%): a "third place", asking for suggestions, reaching out.
**Writing instructions:**
1. The contradiction must be from the viewer's day (scrolling vs reading).
2. Give the answer by 15%: this is a self-help topic, so the viewer stays for the why and the fixes.
3. Every mechanism names its study (authors, year, design) and its limits ("oru study").
4. 3 to 4 fixes, each with an example from Tamil life (a tea shop as the third place).
5. End on a one-line aphorism and one action today.
**Better than the channel:** the channel often told science as settled with no names (tiredness as an emotion, Rat Park simplified); name the study, say its dissent.

### P4. Riddle, then a layer stack (chapter-wise layers)
**Evidence (E):** Don't Get Married (r-9U-U9Wu34) 367,188.
**Measured beats (17:56):** the riddle (a ₹4.5 lakh earner who negotiates every rupee spent ₹12 to 15 lakh on something that lasts 3 days) 0:00 to 0:40, reveal (the wedding) about 1:20, sponsor 5:16, history 1,600 to 2,000 years ago 6:49 (38%), the economic layer after 1991 8:39 (48%), the layers named: religion, then legal, then economy 8:47, cinema adds fire 9:08 (51%), psychology 11:04 (62%), a 2018 to 2019 study 12:08, social layer 15:46 (88%), "the decision must be ours" 16:16 to 16:39 (91%).
**What it is:** a riddle about someone the narrator knows, then the custom explained layer by layer in historical order, each layer with a recap, ending with "you decide".
**Writing instructions:** the riddle gives the price and the miser's habits but not the object; reveal by 2 minutes; each layer opens with "Adhukku munnaadi [layer] irundhuchu; appuram [next layer] add aachu"; recap all layers at the start of each new one (1 line); end with a permission line, not a verdict. **Better than the channel:** date each layer with a source (law year, study year); give the spending number's source (a survey, with sample).

### P5. Question, field experiment, double reversal, rating tool
**Evidence (E):** Should You Buy Gold in 2026? (PRMgf_IE6VU) 340,022; How to Choose a Leader (iYBzPI0sHx4) 289,174.
**Measured beats (Gold, 17:13):** a leader's clip 0:00, the 1962 law 0:11, the shock (34,600 tonnes, more than the top 10 countries' reserves) 0:44 (4%), the field calls to a jeweller 0:52 (5%), the promise of a rating 1:47 (10%), the loop planted ("a Nagercoil man's 1991 decision") 2:03 (12%), a toy model (Abhishek's one lakh) 3:21 (19%), chapter 1: where the value came from 3:49 (22%), chapter 2: the obsession 6:21 (37%), the return maths 9:15 to 10:12 (54 to 59%), the reversal (is jewellery a good investment?) 12:06 (70%), the rating tool 13:29 (78%), the loop paid ("Back to May 1991") 15:03 (87%), action and permission 16:32 (96%). Leader (10:47): a school election experiment 0:55 to 1:05, "inga dhaan aarambikkudhu" 2:39 (25%), the confession "naanum solliyirukken" 9:29 (88%), a voter checklist 10:20.
**What it is:** a decision question, a test only we can run (calls, a mini election), chapters that climb, a "best, then trap, then insurance" double reversal, a rating table, and a loop from the opening paid near the end with a local hero.
**Writing instructions:**
1. The shock number in a local frame by 45 s (more than the top 10 countries).
2. The field test in the first 90 s, with real numbers (ring bought ₹33,000 to ₹35,000, sold ₹23,000 to ₹25,000).
3. Plant one loop with a teaser noun ("Nagercoil kaarar") and do not mention it again until 85 to 90%.
4. The double reversal: first make the case for (it is the best), then the trap (making charges, GST), then the real use (insurance).
5. The tool: a rating table the viewer can screenshot (form, cost, liquidity, purity).
6. End with permission and "not investment advice".
**Better than the channel:** returns need start and end dates (end-point bias); say real returns after inflation, with the CPI source.

### P6. Documentary with witnesses (non-linear scenes)
**Evidence (E):** Chess Superpower (4Ix09pTY6BY) 315,785; Heart Attacks (Kv_0a7_6HWA) 263,819; Zoho (4-MRx14-sgw) 268,057; Chip race (Urhz5VfgaaA) 136,438; Bonds (sWBezjmUttc) 230,037.
**Measured beats (Chess, 15:58):** a universal effect story (Roger Bannister, 1954) 0:00 to 0:28, the local pride stat (94 Grandmasters, 35+ from Tamil Nadu) 0:30 to 0:50, guests from 4 generations 1:02, history (Manuel Aaron's academy) 2:11, the mechanism (Elo, norms, 2,500 and 2,600) 3:28 to 4:59, family sacrifice 6:55, the 6-hour match in a player's head 8:52, Anand 1988 10:25, Chennai Olympiad 2022 14:06, a life metaphor close (king and pawn in the same box).
**What it is:** the camera goes where the viewer can't; experts and families carry the detail; the narrator links scenes with one question.
**Writing instructions:** open with a world story that names an effect, then "the same is happening in Tamil Nadu"; cut between 3 to 4 witnesses of different seniority; one mechanism chapter explained simply (rating, procedure); one emotional peak with real people at 60 to 80%; close with a metaphor from the topic. Disclose any partner (hospital, company) on air. **Better than the channel:** fact-check what experts say (a surgeon's causes of named deaths went unchecked); make the title match the body (Heart Attacks was mostly about colorectal cancer).

### P7. Civic money trail / household audit (the largest group)
**Evidence (E):** 12 videos, median 163,754: How the Government Keeps You Poor (kfw_aRvB0JE) 306,153, ₹300 Per UPI Transaction (10KXePpMslU) 276,883, Did DMK Make Us Poor? (VzFl-mFN9fs) 271,766, North vs South 199,260, Civic Sense 149,190, TN Budget 126,398, Petrol Scam 101,824, No Water in Chennai 97,889, Sterlite 86,427.
**Measured beats (UPI, 17:26):** a trailer of the scariest later lines 0:00 to 0:18, scale (2,400 crore transactions a month) 0:18, the cost (₹20,700 crore a year to run) 0:27, the question (who pays?) 0:35, payer 1: government 0:49, payer 2: banks and fintechs 1:35, the 3 layers of history 2:14 to 4:07, PhonePe revenue 8:08, the twist "you are the product" 8:55 (51%), the press release (0.4%) 9:08, a billionaire toy example 12:08, banks 14:35, the 2017 petrol bunk story 15:53, the reframed question 16:31 (95%). DMK debt (19:58): "you have a debt you never signed" 0:00, ₹1.28 lakh per child 0:14, the white paper 0:47, sponsor 4:49 (24%), bonds explained 5:05, "the part everyone misses" 9:08, cause 1: electricity 13:07 (66%), tax-share formula 14:40, demographics 16:42 (84%), "educated, not angry" 19:45.
**What it is:** a public number made personal ("you owe ₹1.28 lakh"), followed through every payer, with history, a twist that the viewer pays, and a calm, unbiased close.
**Writing instructions:**
1. Line 1 makes it the viewer's money ("Indha video paakkureenga, ungalukku kadan irukku theriyuma?").
2. Turn the total into a per-person or per-₹100 number, and say the formula.
3. Name every payer and how much each pays; draw the money map.
4. History in 3 layers with years.
5. The twist at about 50%: the viewer is the payer or the product.
6. Present both governments' numbers from the same document; never take a side.
7. Close: "educated-aa irukkanum, emotional-aa illa", plus a verdict question.
**Better than the channel:** the same number drifted across videos (TN income 4.72 vs 3.44 lakh crore): keep one value per series; quote the white paper as "the government's document" and give the opposition's response.

### P8. Stage ladder with a framing story
**Evidence (E):** 87% of Money Is Fake? (87S_9yiorIo) 191,151; Parasocial (YO9ROEnhsXI) 151,829; Dunning-Kruger (enjynopqx3w) 49,674 (no framing story: lowest).
**Measured beats (87%, 13:24):** a local comic story (a Tirunelveli parotta shop owner and a customer who pays with white paper) 0:00 to 0:38, 5 stages 1:23 (10%), trust in paper 4:31, trust in the system 6:44 (50%), invisible money 8:03 (60%), the callback "parotta kadai kadhaikke vandhom" 9:51 (73%). Parasocial: a confession twist (crying when two "brothers" reconciled; amma: "you are an only son") 0:00 to 0:42, a glass-elevator analogy 2:08, stages 1 to 5 from 2:52 to 6:23 (23 to 51%), the stories we invent 6:56, the warning about Tamil Nadu at stage 4 and 5 at 11:40.
**Writing instructions:** a framing story with a local character in the first 40 s; 4 to 5 stages, each with a scene and a "you might be here if..." check; return to the framing story at 70 to 75% to resolve it with the stages; end on which stage the viewer is in. **Better than the channel:** label our own framework as ours ("my 5-stage model"); research frameworks have their own levels; cite them.

### P9. Toy-model decode (answer early, then the maths)
**Evidence (E):** How Credit Cards Really Work (206djWHGLlQ) 226,599; CTC vs In-Hand (g59y0PV86_0) 146,032.
**Measured beats:** Credit cards (30:35): a skit cold open (the statement, 8 weeks later) 0:07 to 0:59, basics (debit vs credit) 1:05, the friend-lending toy model (₹2,000) 3:47, MDR 5:40, how banks earn 8:14, twists 10:55 and 12:14, incentives 16:29 to 17:30, the brain (insula) 18:20 (60%), strategies 19:59 to 23:51. CTC (10:42): a personal puzzle (62 LPA becomes ₹1.7 lakh a month, 28 LPA friend gets more) 0:00 to 0:36, components 1:19, PF 2:56, deductions 5:01, stock vesting 7:07, "correct, thappu illa" 8:21, 2 frameworks (rent-ratio test 8:33, mobility cost 8:50).
**Writing instructions:** open on a puzzle or a skit about a bill the viewer gets; build the toy model with a friend and round numbers; map each toy step to the real product term (MDR, minimum due); show the twist where the toy breaks; end with 3 to 4 rules or tests the viewer can apply. Recompute every number in the toy (the channel's credit-card sums were correct to the rupee: keep that standard).

### P10. Founder story (chronological, scene first)
**Evidence (E):** Reliance (trw_V6MEDuA) 73,333 in 6 weeks; Liquid Death (mN8ZJef6fhA) 17,648.
**Measured beats (Reliance, 12:19):** a present-day scene (a store with 150 SIMs and 4,600 people) 0:00, why you should care (data ₹269 a GB in 2014) 1:19, launch 2:08, birth 1932 2:28, 1966 3:03, 1985 shareholders 4:35, backward integration 4:45 to 5:15, 2002 death 5:46, 2010 licence purchase 6:18, the free launch, 2019 only 4 players left 8:22, debt 2020 9:16, the AI bet 11:07, a comment question.
**Writing instructions:** open on a present-day scene that shows the empire's power; say why it matters to the viewer's bill; then strict chronology with one decision per era; one named strategy (backward integration) explained with a household picture; end on the current bet and a question. **Better than the channel:** company debt vs group debt: name the entity (Jio vs RIL).

### P11. Listicle with demos (tools or skills)
**Evidence (E):** 8 AI Tools (h_R3FafQrU8) 357,348; 5 AI-proof Skills (V6Sf196hAOU) 84,650.
**Writing instructions:** one concept first (the "delta value" gap between where you are and where you could be); then items in order of usefulness; every item gets a live demo or a real case (OYO, McDonald's Dynamic Yield); a framework to learn any item (break into micro-skills); close with a challenge. Report statistics with the source's own verb (the WEF said "expected to change", not "irrelevant").

### P12. Reaction with lessons (clip or book)
**Evidence (E):** Aravind Swamy interview lessons (dKWVHO8x-Bg) 98,292; Buying things you don't need (oaFX4bIWuQk) 32,718.
**Writing instructions:** play the clip, agree, then add what the clip leaves out ("he is hiding half the information"); lessons from the source book, each credited; one counter-example. Use rarely: it is borrowed content.

### P13. Primer (avoid alone)
**Evidence (E):** IT in 5 mins (6c0vhEi70pQ) 94,254; Money vs Wealth (VI5kWyxfpTc) 9,317, the lowest of 41.
**Rule:** never make a pure definition video. Fuse it into P3 (a problem the definition solves) or P9 (a toy model).

---

## How to beat Epaphra with any pattern
1. Name the source of every number on screen and in the description (Epaphra named a document for 4 to 13% of facts).
2. Keep facts and allegations apart, with the accused's reply (his best habit: keep it).
3. Field proof only we can show (a call, a visit, a test) in the first 90 s, in every pattern except P12.
4. A real dated story every 2 to 3 minutes; label composites.
5. Close with permission and a verdict question; never a political side.

# NukeIt long-form video cards, batch 2

Videos: twjVzCNhnME (IPL), KS7AELgcSwA (Who Really Runs India), wcAjXgILKyU (Land / McDonald's), 13BPK6LvtBs (Kinder Joy), EsR0MeKh0mU (Shrinkflation), Va2KQnDwaHc (Pepsi family).

This is an analysis file. Every card separates **EVIDENCE** (what the transcript or data file says) from **INFERENCE** (our reading of why). Quotes are short Tanglish snippets with [m:ss] timestamps. Lines tagged [unclear] are never quoted. Numbers tagged [?] are uncertain.

## 0. Sources, conventions and benchmarks

### Sources used
| Video | Transcript used | Timestamp quality |
|---|---|---|
| twjVzCNhnME | `channels/nukeit/transcripts/longform_tanglish/twjVzCNhnME.txt` (our Whisper Tanglish), cross-read with `longform_tamil_script_whisper/twjVzCNhnME.txt` | Real speech-recognition times. Gaps at 0:50-1:03 (Whisper hallucinated formal Tamil, all [unclear]) and 4:44-4:51 (no speech: the reveal is visual) |
| KS7AELgcSwA | Text from Gemini `Nuke by me transcripts/gemini-code-1792501923456.txt`; times from raw Whisper `longform_tamil_script_whisper/KS7AELgcSwA.txt` | Gemini SRT stretches the 6:52 video to 10:06 (x1.47), so every time below is the raw Whisper time. Raw Whisper merges 1:02-1:33 into one line, so times inside that block are approximate |
| wcAjXgILKyU | Gemini `gemini-code-1792501277732.txt` | SRT ends 6:50 vs real 6:21: about 8% long. Times marked "~" are SRT times |
| 13BPK6LvtBs | Gemini `gemini-code-1792500908138.txt` | SRT ends 5:43 vs real 5:41: close to real |
| EsR0MeKh0mU | Gemini `gemini-code-1792500754582.txt` | SRT ends 4:44 vs real 4:28: about 6% long |
| Va2KQnDwaHc | Gemini `gemini-code-1792500441604.txt` | SRT ends 5:59 vs real 5:28: about 9% long |

Metadata: `channels/nukeit/data/video_meta.json` (October 2026 snapshot). Shorts: `channels/nukeit/data/shorts.json`. Cross-checked against `channels/nukeit/playbook/longform_channel_decode_notes.md`, `channels/nukeit/playbook/nukeit_scripting_playbook.md` (section 1.7 and Appendix C fact-check table) and `channels/nukeit/research/longform_topic_research_and_factcheck_2026-10-20.md`.

### What the data does NOT have
- **Upload time of day (IST) is not in `video_meta.json`.** It holds only `upload_date`. Weekday is computed from the date. No card can claim an hour.
- **No retention curves, CTR, traffic sources or share counts.** All "why it worked" claims are hypotheses tied to views, likes and comments.
- **Shorts have no dates.** `shorts.json` lists 154 Shorts in what looks like newest-first order (the 2026 Bank, GTA and RTE Shorts sit at the top; the 2025 price-anchor and tea-shop Shorts sit at the bottom). Any "the Short came first" claim below is an INFERENCE from that order.
- **Video age is uncontrolled.** At the October 2026 snapshot the 2026 videos are about 5 to 6 months old; the 2025 videos are 15 to 21 months old.

### Channel benchmarks (EVIDENCE, computed from `video_meta.json`)
- Subscribers: 87,600.
- Median views, all 13 long-forms: **14,033**. Median of the 12 talking videos (no quiz): 14,430.
- Median like% of views (12 talking videos): **4.08%**. Median comment% of views: **0.44%**.
- **Tier rule used in this file:** hit = 3x median or more (42,100+ views); average = 0.75x to 3x (10,500 to 42,100); miss = under 0.75x (under 10,500).

| Rank of 13 | Video | Date (weekday) | Duration | Views | x median | Likes | Like% | Comments | Comment% | Tier |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | IPL Is NOT Cricket | 2026-05-08 (Fri) | 5:57 | 324,218 | 23.1x | 4,047 | 1.25 | 481 | 0.148 | Hit |
| 2 | One Family Controls Pepsi, KFC | 2025-01-25 (Sat) | 5:28 | 197,539 | 14.1x | 4,865 | 2.46 | 541 | 0.274 | Hit |
| 3 | Who Really Runs India? | 2026-04-22 (Wed) | 6:52 | 105,913 | 7.5x | 4,201 | 3.97 | 292 | 0.276 | Hit |
| 5 | Don't Buy Land Until... | 2025-07-12 (Sat) | 6:21 | 20,980 | 1.5x | 1,017 | 4.85 | 94 | 0.448 | Average (upper) |
| 6 | Chocolate BANNED in the US (Kinder) | 2025-07-04 (Fri) | 5:41 | 14,826 | 1.06x | 521 | 3.51 | 94 | 0.634 | Average |
| 9 | They're STEALING Your Food! (Shrinkflation) | 2025-06-27 (Fri) | 4:28 | 10,438 | 0.74x | 501 | 4.80 | 94 | 0.901 | Miss (borderline) |

Note: Land, Kinder and Shrinkflation all show exactly 94 comments in the snapshot. That is what the file says; it may be a coincidence.

### Spoken-text measurements (EVIDENCE, our script over the transcripts; approximate)
| Video | Words | Words per minute | English share of words (approx) | Digit-number tokens | Numbers per minute |
|---|---|---|---|---|---|
| IPL | ~700 | ~118 (lower because of the silent and garbled gaps) | ~50% (inflated: Whisper turned some lines into English or formal Tamil) | 57 | ~9.6 |
| Who Runs India | ~1,030 (includes vox pop voices) | ~150 | ~36% | 34 (plus spoken "moonu", "naalu") | ~4.9 |
| Land | ~990 | ~156 | ~38% | 31 | ~4.9 |
| Kinder | ~920 | ~162 | ~36% | 17 | ~3.0 |
| Shrinkflation | ~750 | ~167 | ~35% | 19 | ~4.3 |
| Pepsi | ~845 | ~155 | ~39% | 23 | ~4.2 |

English share counts brand names, proper nouns and English roots inside mixed words (for example "team-oda") as English. Real Tanglish share is probably 30% to 40% English for every video.

---

## Card 1. twjVzCNhnME: "IPL Is NOT Cricket, It's a ₹50,000 Crore Business Empire"

### 1. Basics
- **EVIDENCE:** Title "IPL Is NOT Cricket 😳 It's a ₹50,000 Crore Business Empire #tamil". Uploaded 2026-05-08, a **Friday**. Time of day: not in data. Duration 357 s (5:57). Views **324,218**; likes 4,047 (**1.25%**); comments 481 (**0.148%**).
- Rank 1 of 13. **23.1x the channel median. Tier: HIT (the channel's biggest long-form by 1.6x).**
- Like% is the **lowest of the 12 talking videos** (GTA is next at 1.40%) and comment% is the **lowest of all 13**.
- Credits (description): hosts Prabhakaran & Swetha; R&D and scripting Prabhakaran, Fakir; editors Venkatesh, Dhinesh.

### 2. Topic and peg
- **Subject:** sports business. How IPL makes money, how teams earn, who really owns them, why a losing team is worth ₹16,660 cr.
- **News-pegged, two pegs at once (EVIDENCE + outside fact from our research file):**
  - The RCB sale. The transcript says "March 2026-la, Aditya Birla 16,660 crores koduthu" [4:32-4:36]. Our research file says the share purchase agreement was signed **24 Mar 2026**. The video went up **45 days later**.
  - The IPL 2026 season itself, which was running. Our research file shows CSK's last league game on 21 May 2026 and the final on 31 May, so the video landed about 3 weeks before the final, at peak season attention.
- **Tag riding (EVIDENCE):** tags include "tn politics" and "tvk vijay", and hashtags include #tnpolitics, on a cricket video. INFERENCE: the team was trying to catch Tamil Nadu election traffic (Vijay was sworn in as CM on 10 May 2026, two days after upload, per the research file).
- **Why this topic for a Tamil audience (INFERENCE):** CSK is the strongest sports emotion in Tamil Nadu, and the video sets CSK (Team A) against RCB (Team B). Cricket is something viewers "grew up with as an emotion" (the script says so at 5:34-5:37). The money angle lets a business channel ride a sports conversation without needing match analysis.

### 3. Angle
- **Thesis flip:** "IPL is not cricket, it is a corporate money machine." Spoken at the end: "So IPL is just not a cricket" [5:45]. The title says it upfront.
- **Promise:** you will understand how a team that lost for 17 years is worth ₹16,660 cr, and where IPL's money comes from.
- **Stakes (what you lose by not watching):** you keep watching IPL as pure emotion while, in the script's words, "you and I" are the ones paying for it: "Neengalum naanume" [5:33]. The stake is being a fan who is unknowingly the customer.

### 4. Hook (first 30-60 s)
- **Opening lines (EVIDENCE):**
  - "Oru business 17 varushamaa thodarndhu thotrukkonde irukkaanga appadinnaa enna aagum" [0:00]
  - "Kandippaa andha business-a izhuthu moodiruvaanga" [0:04] (the obvious answer, said for the viewer)
  - "Aanaa idhuve IPL-la... 16,660 crore koduthu sale pannirukkaanga" [0:06]
  - "Indian sports history-laye idhu thaan biggest deal" [0:13]
  - Scale in cinema terms: IPL revenue "kittathatta 13,000 crore" [0:23] vs all 2025 Indian films, 1,500 releases, box office "13,395 crores" [0:34].
  - The snap: the winning team's prize is only 20 crore [0:39].
- **Hook type:** contradiction (paradox) + shock number + cinema comparison.
- **Topic stated:** IPL is named at **0:06**. The whole premise is clear by 0:13.
- **First pattern interrupt:** the "Aanaa" flip at 0:06, where the obvious answer (shut the business) is reversed.
- **0:50-1:03 cannot be decoded:** Whisper produced formal-Tamil filler, all tagged [unclear]. INFERENCE: probably music or a "let's break it down" bridge. The question stack, if any, is lost.

### 5. Structure (beat map, real times)
| Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:16 | Paradox cold open: 17 years of losing, ₹16,660 cr sale | Hook | 16 s |
| 0:16-0:39 | IPL ₹13,000 cr vs Indian cinema ₹13,395 cr | Scale in a Tamil unit (cinema) | 23 s |
| 0:39-0:50 | Winner gets only ₹20 cr | Snap / open loop: then where is the money? | 11 s |
| 0:50-1:03 | Undecodable (music or bridge) | - | 13 s |
| 1:03-2:02 | Chapter 1: IPL revenue split 75 / 12 / 5 / 4 / 3 / 1% | Countable spine | 59 s |
| 2:02-2:31 | Myth fix: SRK owns only 55% of KKR; Preity Zinta 23% of Punjab Kings | Re-hook (you thought you knew) | 29 s |
| 2:31-3:56 | Team A = CSK: ₹676 cr revenue from 3 sources, ticketing twist | Worked example | 85 s |
| 3:56-4:44 | Team B: similar profit, "periya thiruppam": no trophy in 17 years, still ₹16,660 cr | Withheld reveal + callback to hook | 48 s |
| 4:44-4:51 | No speech: Team B revealed on screen (RCB, per playbook and description) | Reveal | 7 s |
| 4:51-5:12 | Why: Kohli and Dhoni; prize money = 0.08%; "visibility thaan money-e" | Core answer | 21 s |
| 5:12-5:45 | ₹13,000 cr direct vs ₹50,000 cr in society; who pays: brands, then "Neengalum naanume" | Payoff: you are inside the system | 33 s |
| 5:45-5:57 | Thesis line, subscribe, comment question | CTA | 12 s |

- **Core answer lands at 4:51-5:10** (visibility is the money), about 82% into the video. The emotional payoff lands at 5:33.
- **Sub-questions / chapters:** 4 (where IPL's money comes from; who owns the teams; how a team earns: CSK vs Team B; why losing doesn't matter) plus the ecosystem coda.

### 6. Storytelling devices
- **Characters:** Team A (CSK) and Team B (held back: "team B naan last-aa solgiren" [2:34]). Owners as characters: SRK, Juhi Chawla [?], Jay Mehta group, Preity Zinta, Mohit Burman (Dabur family [?]), Aditya Birla. Players as the real asset: "onnu Kohli, innonnu Dhoni" [4:55].
- **No personal anecdote, no historical story.** This is a pure system map.
- **Analogies and metaphors:** the cinema box office as the unit of scale [0:20-0:34]. "Visibility thaan money-e" [5:10] is the core metaphor: a team is a billboard, not a sports club.
- **Contrast pairs:** lose for 17 years vs record price; ₹20 cr prize vs ₹13,000 cr revenue; CSK 5 trophies vs Team B 0, yet only "3%" profit gap [4:16]; ₹13,000 cr direct vs ₹50,000 cr societal impact; game/emotion vs corporate structure [5:40-5:43].
- **Callbacks:** "India-voda sports history-laye biggest deal" [4:40] repeats the 0:13 line, closing the hook loop.
- **Tamil culture:** CSK as Team A (home team first); "chinna vayadhilirundhe cricket-ai oru game-aa paarthu valarndhirukkirom" [5:34].
- **Humour:** light. "Idhil periya joke [?]" [0:39] (word uncertain).

### 7. Research and evidence
- **Types used (EVIDENCE):** revenue figures and splits (league level), team financials (CSK FY2024 revenue ₹676 cr; CSK's net profit sits on an [unclear] line at 3:50, so it is not used here; Team B net profit ₹222 cr, said to be only a "3%" gap from CSK), ownership percentages, sponsor names (Dream11, CEAT, RuPay, DLF, TATA, Etihad, Ashok Leyland, FedEx, Coke, Swiggy, Zomato), deal value (₹16,660 cr), an economic impact estimate (₹50,000 cr).
- **No spoken source at all.** No "report padi", no named study. The description carries a long legal disclaimer instead ("based on publicly available sources, industry reports... reasonable assumptions").
- **How numbers are simplified:** percentages first (75%, 12%, 5%, 4%, 3%, 1%; the 4% title-sponsor share comes from an [unclear] line at 1:46, while its examples "DLF IPL, TATA IPL" at 1:48 are clear), then one rupee figure; "thothaalum sari, jeyichaalum sari" (win or lose) to explain the ₹425 cr guarantee [1:23]; share of CSK revenue "63%" [2:56]; "verum" (only) as a deadpan shrink: "verum 55%" [2:13], "verum 23%" [2:21], "verum 10 crore" [4:58].
- **Count:** about 57 digit-numbers in under 6 minutes, roughly 9.6 per minute, the densest of the batch.
- **Fact-check flags (INFERENCE, not in the script):**
  - Half of ₹9,678 cr split across 10 teams is about ₹484 cr each, not ₹425 cr. The two numbers in the script do not reconcile.
  - CSK's sources do reconcile: 425 + 100 + 150 = 675, close to ₹676 cr.
  - "0.08 percentage" [5:03] works only against total league revenue (₹10 cr of ₹13,000 cr is about 0.077%), not against a team's revenue as the line implies.
  - Our research file says the RCB sale was "agreed", with no closing filing; "vaangirukkaanga" (bought) overstates it.

### 8. Retention mechanics
- **Open loops:** "what happens to a business that loses for 17 years?" [0:00], closed at 4:26-4:44. Team B's identity, opened at 2:34, closed visually at 4:44. "Where is the money if the prize is only ₹20 cr?" [0:39], closed at 4:58-5:10.
- **Re-hooks (EVIDENCE):** the myth fix "KKR-oda owner Shah Rukh Khan-nu niraiya per ninaichuttirukkeenga" [2:09]; the ticketing twist "Indha stadium ticketing-la irukka twist-e" [3:23]; "Aanaal inga iruvarukkume oru periya thiruppam irukku" [4:20]; "And indha team vera yaarume illa" [4:44].
- **Rhetorical questions:** "CSK-udaiya FY2024-udaiya revenue evlo theriyumaa" [2:41]; "yaar kaasu kodukkiraargal endru paartheengal" [5:30].
- **Pacing:** relentless numbers in the middle; the pace slows into emotion at 5:34. INFERENCE: the 13-second dead zone at 0:50-1:03 is a risk point; it survived because the open loops from 0:00-0:50 are strong.
- **Direct address:** low ("neenga" almost absent); the turn to "Neengalum naanume" [5:33] is the one big direct-address moment, which makes it hit harder.

### 9. Persona and voice
- **Signature phrases:** "simple-aaga solgiren" [0:16]; "verum" (6 uses); "thothaalum sari, jeyichaalum sari" (twice, 1:23 and 2:59); "Next" as a chapter marker (1:27, 1:37, 2:02, 2:31). "Let's nuke it" is not audible in this transcript (playbook agrees).
- **Tone:** analyst-teacher, deadpan, slightly provocative at the end.
- **Language mix:** about 35-45% English in reality (finance words stay English: revenue, sponsorship, broadcast rights, net profit, valuation).
- **Sentence length:** short, about 7 words per line, one number per line.
- **Energy:** fast and flat in the middle; rises at the 5:33 turn.

### 10. Monetisation and CTA
- **Sponsor:** none.
- **Subscribe ask (EVIDENCE):** "Idhu maadhiriyaana marketing and business breakdowns-kku... subscribe pannikkollungal" [5:49]. Comes only at the end, after the payoff.
- **Comment ask:** "Indha IPL-il yaar jeippaargal endru comment-il sollungal" [5:54]. A fan question, not a business question. Description repeats it ("Who will win this IPL season?").
- **Ending line:** the comment question. The thesis line comes just before it.
- **INFERENCE:** a fan prediction question is easy to answer but reads as low-effort; the 0.148% comment rate (lowest of the channel) suggests it did not spark much.

### 11. Payoff
- **Repeatable takeaway:** "IPL earns ₹13,000 cr directly but moves ₹50,000 cr, and the money at the end comes from you and me." Or the shorter line: "visibility is the money, not the trophy."
- **Practical advice:** none. This is understanding, not action.
- **Emotional landing:** a mild jolt: the viewer's own childhood emotion for cricket is the product being sold.

### 12. Why it performed as it did
- **EVIDENCE:** 324K views, 23x median, at the lowest like% (1.25%) and comment% (0.148%) on the channel. Views are 3.7x the subscriber count.
- **Hypothesis (INFERENCE):**
  1. The lowest like% with the highest views means the audience was mostly non-subscribers, reached through browse and suggested feeds during IPL season. Cricket fans clicked; they were not business-channel fans, so they liked less.
  2. The title is a thesis flip on a mass object ("IPL Is NOT Cricket") with a huge rupee figure, which works for search and browse at the same time.
  3. A record news number (₹16,660 cr) only 45 days old, posted during the season.
  4. CSK as Team A gives Tamil viewers a home team; RCB as the hidden Team B gives rival fans a reason to stay.
  5. Supporting Shorts were weak (EVIDENCE: "IPL Is Bigger Than Indian Cinema" 33K; "RCB Lost for 17 Years... Still Worth ₹16,660 Crore" 37K), so the long-form did not depend on Shorts. A separate Short, "IPL vs La Liga: Which is Profitable?", got 663K.
- **Single most replicable lesson:** take the thing your audience loves as an emotion, open on a paradox number from the week's news ("lost for 17 years, sold for a record"), and end by showing that the viewer is the one paying.

---

## Card 2. KS7AELgcSwA: "Who Really Runs India? From Councillor to PM Full Breakdown"

### 1. Basics
- **EVIDENCE:** Title "Who Really Runs India? 😳 From Councillor to PM Full Breakdown (Tamil) #tvk". Uploaded 2026-04-22, a **Wednesday**. Time of day: not in data. Duration 412 s (6:52). Views **105,913**; likes 4,201 (**3.97%**); comments 292 (**0.276%**).
- Rank 3 of 13. **7.5x median. Tier: HIT.**
- Like% is close to the channel median (4.08%), unusual for a hit: it reached widely and was still liked.
- Credits: host Prabhakaran & Swetha; R&D Prabhakaran, Bharath, Meena; editor Venkatesh.

### 2. Topic and peg
- **Subject:** civics. The Indian political hierarchy from ward councillor to President: who you elect, who they elect, salaries, perks, powers, and who to complain to.
- **News-pegged:** the 2026 Tamil Nadu Assembly election. EVIDENCE: "#tvk" in the title; tags "election 2026", "tvk vijay"; hashtags #election2026 #tvkvijay #dmk #admk #ntk. Our research file says Vijay was sworn in as CM on **10 May 2026**, **18 days after upload**. The exact polling date is not in our files; the decode notes call 22 April "election week". INFERENCE: posted in the final stretch before voting, when "who am I voting for?" searches peak.
- **Why for Tamil audience (INFERENCE):** a first-time-voter and new-party (TVK) moment; Chennai civic pain (clogged drains, power cuts) is universal; salary-and-perks curiosity about politicians is a mass emotion (resentment plus curiosity) that cuts across parties.

### 3. Angle
- **Thesis flip:** "You think politicians hold the power. It is you, and you don't even know who to ask." Spoken: "ivanga ellaara vida power adhiga maa irukkuradhu unga kitta dhaan" [6:40-6:44].
- **Promise:** "councillor lendhu president varaikkum... eligibility... salary... hidden perks... powers... full ah disclose panna porom" (Gemini text; real time ~1:05-1:20).
- **Stakes:** you keep electing people without knowing their job, so you cannot hold anyone accountable: "Namma basic problem ah solve panna yaara approach pannanumnu kooda namakku therila" (~1:05).

### 4. Hook (first 30-60 s)
- **Opening lines (EVIDENCE, real times):**
  - "Ippo neenga oru person ah velaikku appoint panreenga" [0:01]
  - A perk list: lakhs salary, "varshathukku 34 free flight" [0:05], first-class train, VIP medical, "50,000 units free current" [0:10], a "5 kodi rooba project fund" [0:12].
  - "aana avar per enna, avarukku enna vela" [0:15]
  - You don't even know how to fire him [0:18].
  - "Kekkavey muttaalthanamaa irukku la?" [0:22]
  - "Idhadhaan varsha varsham election la pannittu irukkom" [~0:24]
- **Hook type:** a hypothetical scenario that puts the viewer in the role of the employer (viewer-inside-the-system), plus a reveal that the absurd job offer is what voting is.
- **Topic stated:** the election is named at ~0:24; the hierarchy topic is spelled out at ~1:05.
- **First pattern interrupt:** the cut to street vox pops at ~0:26 ("unga veettu theruvula saakkada thengi irukku naa" [0:26]).
- **Proof beat:** street answers to "who is responsible for your drain / power cut / what does a councillor do?", ending with a respondent saying "Theriyadhu pa adhellam namakku" [~1:00], then the host's "Paatheengala?" [~1:02].
- **Hidden callback (new finding, INFERENCE + EVIDENCE):** the hook's perk list (34 flights, 50,000 units of power, ₹5 cr fund) is word for word the MP's perk list at 4:01-4:08. The "person you hired" in line 1 is the MP. The script never says so aloud; the viewer discovers it at 4:01. The playbook describes the hook as "a job offer with no job title" but does not note this withheld match.

### 5. Structure (beat map, real times from raw Whisper)
| Time | Beat | Job | Length |
|---|---|---|---|
| 0:01-0:26 | Job-offer hypothetical | Hook, viewer inside | 25 s |
| 0:26-1:02 | Vox pops: drain, power cut, councillor's job | Street proof of the knowledge gap | 36 s |
| ~1:02-1:33 | Promise list + "Tamil cine actors" device + boast + "Let's nuke it" | Question stack and brand tag | ~30 s |
| 1:33-1:56 | Direct vs indirect voting: you cast only 3 votes | Frame: the map's rule | 23 s |
| 1:58-2:53 | TN: 28 states, 25 corporations, Chennai 200 wards, councillors, Mayor | Level 1 and 2 | 55 s |
| 2:53-3:19 | Mayor vs MLA, Perambur example; 25 mayors | Confusion fix | 26 s |
| 3:19-3:41 | MLA: eligibility, salary, perks (on screen), duties | Level 3 | 22 s |
| 3:41-4:13 | Re-hook, then MP salary and perks | Level 4, the hook's hidden match | 32 s |
| 4:13-4:42 | CM: ₹2 lakh, "real power adhu illa", police, budget, Relief Fund | Level 5 | 29 s |
| 4:42-5:02 | Teased "other head of the state": Governor | Level 6, mini reveal | 20 s |
| 5:02-5:27 | PM: powers and perks | Level 7 | 25 s |
| 5:29-5:57 | President: "number one citizen", powers, ₹5 lakh, Rashtrapati Bhavan | Level 8 | 28 s |
| 6:00-6:19 | Twist: a villager casts 4 local votes, a Chennai voter 1 | Re-hook | 19 s |
| 6:22-6:36 | Turnout: Dharmapuri 81% vs Chennai Central 53% | Data twist | 14 s |
| 6:36-6:52 | "The most power is with you"; "neenga dhaan" | Payoff, bookend | 16 s |

- **Core answer lands at 6:36-6:47**, the last 16 seconds. The description even promises it: "Watch till the end, the last 60 seconds will change how you see elections forever."
- **Chapters:** 8 offices (councillor, Mayor, MLA, MP, CM, Governor, PM, President) plus the voting-rule frame and two closing twists. A ladder the viewer can count.

### 6. Storytelling devices
- **Hypothetical scene:** hiring an employee [0:01]. Bookended by "ivanga yaarnu decide panradhu neenga dhaan" [~6:47].
- **Characters:** the office-holders as a ladder; the viewer as employer; street respondents as "us".
- **Tamil cinema device (EVIDENCE):** "Tamil cine actors ah example ah vechu solren" (~1:20). No actor is named in the speech, so INFERENCE: the actor mapping is on-screen only (visual layer we cannot see).
- **Places:** Chennai's 200 wards, Perambur, Dharmapuri. Local geography as proof.
- **Analogies:** a city "200 pieces ah odaipaanga, adhula oru piece ku per vandhu ward" (Gemini; real ~2:12): cutting a city like a cake.
- **Humour:** "Idhukudhaan ellaarum MP aaganumnu nenaikkiraanga pola" [4:10]: a dry jab after the perk list. "innum poikkittey irukkum" (the list just keeps going) after Governor and PM perks.
- **Contrast pairs:** CM's ₹2 lakh salary vs "real power"; President's "verum 5 lakh" vs 320-acre office; city voter (1 vote) vs village voter (4 votes); Dharmapuri 81% vs Chennai 53%.
- **Boast line:** "Tamil YouTube history laye indha hierarchy ah indha alavukku decode panna poradhu namma dhaan" (~1:25). A credibility claim, unverifiable.

### 7. Research and evidence
- **Types:** constitutional/structural facts (direct vs indirect elections, appointment of Governor by President), official salary and allowance figures (MP basic ₹1,24,000; constituency allowance ₹87,000 (said "constitution allowance"); office allowance ₹70,000; ₹5 cr annual fund; 34 flights; 50,000 units; CM ₹2 lakh; Governor ₹3.5 lakh; President ₹5 lakh), administrative counts (28 states, 25 corporations, 200 wards), 2024 turnout data (Dharmapuri 81%, Chennai Central 53%), and **vox pops**.
- **Sourcing language:** none spoken. "idhudhaan" (this is it) appears 8 times as the script points at on-screen figures for eligibility and salary that are never read aloud. INFERENCE: councillor, Mayor and MLA salaries were shown as graphics only, which keeps the voice-over fast.
- **How numbers are simplified:** lists said like a job offer; "verum" as a shrink ("maasathukku verum 5 lakh dhaan" [5:51]); one Chennai example stands for all.
- **Count:** about 34 digit-numbers plus spoken counts, ~5 per minute.
- **Fact-check flags (INFERENCE):**
  - "5 lendhu 7 ward oda head vandhu MLA" [3:05]: Chennai's 200 wards across its assembly seats average more than 7 per seat; verify.
  - PM "nuclear bomb kaana access" and "RBI modhakondu, India ve ivangaloda control" [5:12-5:15] are simplifications (RBI is a statutory body); the President is then called Supreme Commander [5:39], which can confuse the viewer.
  - Office allowance figure (₹70,000) should be checked against the current notified rate.

### 8. Retention mechanics
- **Open loops:** "who is this person you hired?" [0:15] (closed implicitly at 4:01-4:10); "who do you complain to?" (closed level by level); the teased Governor "neraya perukku theriyaadha state oda innoru head irukkaanga, avar dhaan" [4:42-4:46].
- **Re-hooks (EVIDENCE):** "Appo indha Mayor, PM, CM, President... yaaru select pannuvaa?" [1:46]; "Appo mayor-kum MLA-kum enna vidhyaasam?" [2:53]; "ivlo neram naan sonnadhellaam onnumey illa" [3:41]; "aana real power adhu illa" [4:24]; "idhula oru periya twist irukku" [6:00]; "Aana election appo enna nadakkudhu theriyuma?" [6:22].
- **Pacing:** each office gets 20-30 seconds: a predictable rhythm (eligibility, salary, perks, power) that viewers can follow and anticipate. The ladder climbs in prestige, so each rung is "bigger" than the last.
- **Direct address:** high. "neenga ... nenaikkireenga?" in the vox pop setup, "unga veettu theruvula", "unga kitta dhaan", "neenga dhaan".
- **Suspense:** the description's "last 60 seconds" promise; the script saves the twist and the payoff for the end.

### 9. Persona and voice
- **Signature phrases:** "Simple ah solren" (3 uses); "Let's nuke it" (~1:25); "Paatheengala?" after proof; "idhudhaan" pointing at graphics; "innum poikkittey irukkum"; "naan already sonna maadhiri".
- **Tone:** civic teacher plus street interviewer; non-partisan (no party is named in speech, only in hashtags).
- **Language mix:** about 30-36% English (office names, salary, perks, eligibility, power stay English).
- **Sentence length:** very short, list-like (about 6 words a line).
- **Energy:** brisk and even; slight indignation on perks.

### 10. Monetisation and CTA
- **Sponsor:** none.
- **Spoken CTA:** **none** in the transcript. No subscribe, no comment, no share ask in the voice-over.
- **Description CTA:** "If this made you think, SHARE it. Subscribe for more breakdowns like this."
- **Ending line:** "ivanga yaarnu decide panradhu neenga dhaan" [~6:47].
- **INFERENCE:** ending on the viewer's power instead of an ask makes the ending feel like a public-service message, which suits sharing in family and WhatsApp groups during an election.

### 11. Payoff
- **Repeatable takeaway:** "We cast only 3 votes; those people pick everyone else. And a villager has 4 local votes to a city person's 1, yet cities vote less." Or: "Drain problem: councillor. Police station and ration shop: MLA."
- **Practical advice:** implicit: know which office handles which problem; go and vote.
- **Emotional landing:** empowerment plus a little shame (cities vote less than Dharmapuri).

### 12. Why it performed as it did
- **EVIDENCE:** 106K views (7.5x median), like% 3.97% (near median), comment% 0.276%.
- **Hypothesis (INFERENCE):**
  1. Election-week utility: a "who do I vote for and what do they do" explainer at the exact moment of need.
  2. The salary-and-perks list is gossip-grade curiosity; the hook converts it into a job-offer joke anyone can follow.
  3. The ladder structure promises completeness ("Full Breakdown"), which suits search.
  4. Non-partisan framing lets every party's supporters share it.
  5. The cut-down Shorts did badly (EVIDENCE: "Councillor vs MLA vs MP vs PM" 6.4K; "You've been lied to about how your vote actually works!" 5.5K; "What If Your MLA Isn't Doing Their Real Job?" 5.1K), while a separate Short "3 Ways a Chief Minister Can Be Removed" got 218K. INFERENCE: the long-form's strength was completeness, which a clip cannot carry.
- **Single most replicable lesson:** open with a hypothetical that makes the viewer the boss ("you are hiring someone with these perks, but you don't know his job"), prove the knowledge gap with 30 seconds of street answers, then climb a ladder one rung every 25 seconds and end on "the power is with you".

---

## Card 3. wcAjXgILKyU: "Don't Buy Land Until You Know This One Thing"

### 1. Basics
- **EVIDENCE:** Title "Don't Buy Land Until You Know This One Thing". Uploaded 2025-07-12, a **Saturday**. Time of day: not in data. Duration 381 s (6:21). Views **20,980**; likes 1,017 (**4.85%**); comments 94 (**0.448%**).
- Rank 5 of 13. **1.5x median. Tier: AVERAGE (upper).**
- Like% is above the channel median (4.85% vs 4.08%): people who watched it liked it.
- Credits: scripting and R&D Prabhakaran K, Thilak, Mavoc; editing Riyas Raheem, Masvood Ahamed, Sumaiya. Tags still carry "swetha srinivasan" and "nuke marketing".

### 2. Topic and peg
- **Subject:** personal finance / real estate, explained through a brand strategy (McDonald's as a real estate company).
- **Evergreen.** No news peg in the script. The description mentions "mcdonalds india expansion 2025" as a keyword only.
- **Why for Tamil audience (INFERENCE):** "Sontha veedu" (owning your own home) is the core middle-class Tamil dream; renters' grievances (landlord demands, religion preference, paying the current bill) are lived experience; land-fraud stories (fake DTCP approvals, "near Chennai" plots 50 km away) are common. The McDonald's twist adds the channel's brand-strategy flavour.

### 3. Angle
- **Thesis flip:** "McDonald's is not a burger business, it is a real estate business, so buy land the way McDonald's does." Spoken: "Aana avanga real business ey food illa, it's real estate" [~2:13].
- **Promise:** "Indha video va neenga full ah paathadhukku appuram real estate mela irukura unga perspective ey totally ah change aagidum" [~1:11].
- **Stakes:** losing lakhs on a bad plot and ending up complaining on TV: the Neeya Naana clips, "Around 25 lakhs" [~0:51], "10 latcha roovaikku loss" [~0:53].

### 4. Hook (first 30-60 s)
- **Opening lines (EVIDENCE, ~SRT times):**
  - "India la 1/3 of the people ku irukura ore dream enna theriyuma?" [~0:00]
  - "Sontha veedu" [~0:05] (vox pop answer)
  - Renters: "Anju veedu maariruppen idhu varaikkum" [~0:15]; "House owner neraya demand veppan" [~0:19]
  - The problem: "enga vaanganumnu theriyadhu, mukkiyama eppo vaanganuney theriyadhu" [~0:36]
  - Loss proof from the Neeya Naana show [~0:47-0:53].
  - The promise: "oru dark strategy ah naan unkitta share panna poren" [~0:56]
  - The brand tease: used by "world's most profitable brand" who is not a real estate expert, "because avanga oru burger kadaiya thaan vechirukaanga" [~1:08].
- **Hook type:** question + vox pop emotion + TV clip proof + a withheld brand tease.
- **Topic stated:** the dream at ~0:05, the land-buying problem at ~0:36. McDonald's is named only at **~1:57**.
- **First pattern interrupt:** the switch from host question to street voices at ~0:05.

### 5. Structure (beat map, ~SRT times; real times are about 7% earlier)
| ~Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:29 | Dream question + renter vox pops | Emotion | 29 s |
| 0:29-0:56 | Why the dream fails: what, where, when; fake DTCP; Neeya Naana loss clips | Stakes | 27 s |
| 0:56-1:16 | "Dark strategy" from a burger shop + perspective promise + "so let's nuke it" | Promise, withheld brand | 20 s |
| 1:19-2:01 | Exam story: copy the first-ranker on your right; topper = McDonald's | Analogy and reveal | 42 s |
| 2:01-2:42 | "One idea" quote; McD is real estate; $30B portfolio; Ray Kroc line | Thesis | 41 s |
| 2:42-3:33 | Mechanism: buy land, rent to franchisees; 39,000+ outlets, 85% franchised; 35-40% revenue from rent; failure rate guess game | Proof of model | 51 s |
| 3:33-4:18 | How McD picks land: road plans, population, infrastructure, income, logistics; "5 years" interview analogy | Method | 45 s |
| 4:18-4:55 | Knight Frank: land 2-10x in 3-5 years in Gujarat, Kolkata, Pune, Coimbatore; Sivaji walk | Evidence + Tamil cinema | 37 s |
| 5:00-5:38 | Normal people did this; 4 steps | Action plan | 38 s |
| 5:38-5:54 | Callback question (75%-er or topper?) + disclaimer tease + subscribe | Re-hook + CTA | 16 s |
| 5:54-6:50 | Disclaimer: don't blindly trust a logo; no infrastructure; social-media hype; on-screen checklist; "50 km" false promise; "pala peroda kanavu" | Payoff and safety | 56 s |

- **Core answer lands at ~4:18-5:38** (the land-value data and the 4 steps).
- **Chapters:** 4-5 (why dreams fail; McD's real business; how McD picks sites; what happened to land near McD; your 4 steps) plus a disclaimer coda.

### 6. Storytelling devices
- **Third-party "kutti story":** "First oru kutti story lendhu start pannalaam" [~1:19]: the exam, the first-ranker on the right, the 75-mark boy on the left. "Kandippa right side student paathu dhaan ezhudhuveenga" [~1:40]. This is the video's master analogy: buy land next to the proven winner.
- **Callback of the analogy:** "75% vaangina paiyana choose pannuveengala illa class topper ah" [~5:38]: the analogy returns as a choice for the viewer, then a disclaimer is teased.
- **Historical character:** Ray Kroc and the line "You're not in the burger business, you are in the real estate business" [~2:17]. (INFERENCE: the line is usually credited to Harry Sonneborn, McDonald's early finance head, speaking with Kroc. Verify before reusing.)
- **Analogies:** "Sherlock Holmes maadhiri" research [~3:51]; "where do you see yourself in 5 years nu nammala interview la kelvi kekkura maadhiri" [~4:13]; "Ambani oda land ah 10 times panna kooda ivangalukku equal ey aagadhu" [~2:27] (unsourced).
- **Tamil cinema:** "Sivaji padathula epdi Rajini nadandhu varappa pinnaadi andha oorey develop aagumo" [~4:40-4:46]: Rajini walking and the town developing behind him, mapped to McD opening and the area developing.
- **TV culture:** Neeya Naana loss clips [~0:47].
- **Motivational quote:** "Vaazhkaila ore oru idea va eduthukonga" [~2:01] (INFERENCE: a Vivekananda paraphrase, not credited).
- **Contrast pairs:** topper vs 75-mark student; burgers vs real estate; normal franchise failure 20-30% vs McD 0.5-1%; logo vs infrastructure.

### 7. Research and evidence
- **Types:** company facts (39,000+ outlets, 85% franchised, 35-40% of revenue from rent, $30B+ real estate portfolio); industry comparison (franchise failure 20-30% vs McD 0.5-1%); a named report: "according to Knight Frank and local trends lendhu edutha real estate data padi" [~4:23]; city list (Gujarat, Kolkata, Pune, Coimbatore); TV clips; vox pops; a statistic about dreams ("1/3 of the people").
- **Sourcing language:** "according to... data padi" [~4:23] is the only explicit source line. The rest is asserted.
- **Simplification:** a guess game for the failure rate: "aana McD dhu sumaara guess pannunga paapom. Oru 15 illa oru 10?" [~3:23-3:26] then "verum 0.5 to 1% thaan" [~3:29].
- **Count:** about 31 digit-numbers, ~5 per minute.
- **Fact-check flags (INFERENCE):** "1/3 of the people" dream statistic has no source; "2 to 10x in 3-5 years" attributed loosely to Knight Frank "and local trends" needs a citation; the McD failure rate is a widely repeated but hard-to-source claim; the description's "₹25 lakh crore strategy" does not match the script's "$30 billion".

### 8. Retention mechanics
- **Open loops:** which brand uses the "dark strategy"? [~0:56] (closed ~1:57); "who would you copy?" [~1:36] (closed ~1:57); the failure-rate guess [~3:23] (closed ~3:29); "mukkiyamaana oru disclaimer irukku" [~5:43] (closed 5:54 onwards, with the subscribe ask parked inside the open loop).
- **Re-hooks:** the guess game [~3:23]; "Ivlo kanakku podra McDonald's oda real-time impact eduthu paatha" [~4:18]; the callback choice [~5:38].
- **Rhetorical questions:** "Ippo neenga yaaroda answer ah paathu ezhudhuveenga? Right side aa illa left side aa?" [~1:36].
- **Direct address:** high ("neenga" 9 times; "unkitta", "unga perspective").
- **Pacing:** emotional and slower in the first minute (vox pops), fast and list-like in the middle, slower and caring in the disclaimer.

### 9. Persona and voice
- **Signature phrases:** "so let's nuke it" [~1:16]; "mukkiyama" (3); "verum" (6); "appodhan indha maadhiriyaana business contents unga table ku varum" [~5:48] (the house subscribe line, also in Pepsi); "trust me" [~1:04].
- **Tone:** big-brother adviser: protective ("thayavu seidhu maattikaadheenga" [~6:33]: please don't get trapped).
- **Language mix:** about 35-38% English.
- **Sentence length:** medium, 10-15 words, more storytelling than the 2026 videos.
- **Energy:** warm, mid-tempo.

### 10. Monetisation and CTA
- **Sponsor:** none. Step 1 mentions Devyani International press announcements as a thing to track (not a sponsor).
- **Subscribe ask:** "subscribe pannalanna subscribe pannikonga, appodhan indha maadhiriyaana business contents unga table ku varum" [~5:48]: parked inside the open "disclaimer" loop so the viewer waits through it.
- **Comment/share ask:** spoken: none. Description: "COMMENT your dream location below & SHARE this with someone who's planning to buy land!"
- **Ending line:** "proper ah research panni analyse panni invest pannunga" [~6:44], just after "adhu pala peroda kanavu" [~6:41].

### 11. Payoff
- **Repeatable takeaway:** "Buy next to the topper: land near where McDonald's opens grows, because McDonald's has already done the research."
- **Practical advice (EVIDENCE):** 4 steps: track expansion announcements; visit the site; check for a future commercial zone nearby; consult a proper real estate consultant [~5:09-5:35]. Plus don'ts: don't trust a logo blindly; avoid places without infrastructure; don't buy on social-media hype; beware "Chennai ku miga arugil" plots 50 km away; an on-screen checklist [~6:21].
- **Emotional landing:** caring: "land ndradhu oru investment oh oru asset oh kedayadhu, adhu pala peroda kanavu" [~6:36-6:41].

### 12. Why it performed as it did
- **EVIDENCE:** 21K views (1.5x median), like% 4.85% (above median), comment% 0.448% (at median). A companion Short "The #1 Land Buying Mistake You're Making Without Realizing It" got 51K.
- **Hypothesis (INFERENCE):**
  1. Liked by those who watched, but reach was limited because the title is generic advice ("This One Thing") with no number, no brand and no paradox. The McDonald's twist, the most clickable idea, is hidden from the title and the first 1:57.
  2. Evergreen with no peg, on a 2025 channel that was smaller and still branded "Nuke Marketing".
  3. It is a one-company trick plus advice, not a system with 5+ players (the decode notes' rule for hits).
- **Single most replicable lesson:** the exam-topper analogy ("copy the first-ranker sitting on your right") turns a complex investing principle into a choice a 10-year-old makes instantly. Reuse it, but put the brand twist in the title and the first 10 seconds.

---

## Card 4. 13BPK6LvtBs: "This Chocolate Was BANNED in the US but Loved in India!" (Kinder Joy)

### 1. Basics
- **EVIDENCE:** Uploaded 2025-07-04, a **Friday**. Time of day: not in data. Duration 341 s (5:41). Views **14,826**; likes 521 (**3.51%**); comments 94 (**0.634%**).
- Rank 6 of 13. **1.06x median. Tier: AVERAGE (at median).**
- Comment% is above median (0.634% vs 0.44%); like% is below (3.51% vs 4.08%).
- Credits: scripting Prabhakaran K, Thilak, Swetha Srinivasan; fact checker Mavoc; "Kinder Joy Credits - Thilagaraj Stores" (a local shop that supplied props).

### 2. Topic and peg
- **Subject:** brand strategy and consumer psychology (product redesign around a law, collectible toys, FOMO, shelf placement).
- **Evergreen.** No news peg.
- **Companion Shorts (EVIDENCE):** "Why Kinder Joy is a Marketing Masterpiece | Explained!" **786K**; "Kinder Joy is BANNED in the USA?! Here's Why!" 56K; "Kinder Joy Was BANNED in the US... But Made ₹150 Cr in India?!" 20K. INFERENCE from the list order: the 786K Short is among the oldest Shorts, so it most likely came before the long-form; the 56K and 20K Shorts sit near the long-form's date and look like cut-downs.
- **Why for Tamil audience (INFERENCE):** childhood nostalgia ("Chinna vayasula" opens the video), the ₹1 vs ₹30 price memory, and Tamil-specific collectibles (Chandramukhi stickers in Sunfeast biscuits).

### 3. Angle
- **Thesis flip:** "The reason the US banned it (a toy inside food) is the same reason it made ₹150 crore in India." Spoken: "Aana ippo adhey reason kaagathan 2024 la India la mattum 150 crores mela revenue" [~0:04].
- **Promise:** how they made us pay 30x, how they beat Cadbury to 37% of kids' confectionery: "pirichu paapom" [~0:22].
- **Stakes:** weak. There is no loss for the viewer, only curiosity.

### 4. Hook (first 30-60 s)
- **Opening lines (EVIDENCE, ~SRT times, close to real):**
  - "Chinna vayasula namma 30 rubaiku vaanguna indha chocolate ah" ... "US la ban pannirukaanga" [~0:00]
  - "Aana ippo adhey reason kaagathan... 150 crores mela revenue" [~0:04]
  - "chinna vayasula 1 rubaiku chocolate vaanga yosicha nammala 30 times adhigama" [~0:10]
  - Cadbury surpassed, 37% share [~0:15].
  - Owner revealed at once: "idhoda owner yaaru nu paatheengana, vera yaarum illa namma Ferrero Rocher thaan" [~0:24].
  - Subscribe ask [~0:29], with "so nuke joy" (playbook reads this as a pun on the tag; treat as uncertain).
- **Hook type:** contradiction (banned there, loved here) + nostalgia + money number.
- **Topic stated:** at 0:00 (the chocolate is on screen; the name "Kinder Joy" is first spoken at ~0:42).
- **First pattern interrupt:** "Aana ippo" at ~0:04.
- **Contrast with the hits (INFERENCE):** the owner reveal is spent at 0:24, so nothing is held back for later, unlike IPL's Team B or Pepsi's Antony Das.

### 5. Structure (beat map, ~SRT times)
| ~Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:24 | Ban vs ₹150 cr; 30x; 37% share | Hook | 24 s |
| 0:24-0:36 | Owner Ferrero + subscribe ask | Early reveal + CTA | 12 s |
| 0:36-0:54 | Shelf trick: rivals in the fridge, Kinder outside at kid height; "Kinder" = kids | First insight | 18 s |
| 0:54-1:11 | "What does a business need? Investment? Labour? Marketing?" then: solve a real problem | Rhetorical reset | 17 s |
| 1:11-2:21 | 1974 Italy: Easter eggs, Michele Ferrero, kids' wants vs parents' pain, collectible toys; "behavioural design"; Europe boom | Origin story | 70 s |
| 2:32-3:26 | "Real problem": US 1938 FD&C Act, ban, gun-vs-Kinder memes, 60,000 eggs seized (2011), $2,500 fine | Conflict | 54 s |
| 3:26-4:12 | Redesign into two halves = Kinder Joy; bypass the law; US legal "2017"; India, Japan, Russia | Resolution | 46 s |
| 4:12-4:34 | Others did it too: Gems panda, Cheetos discs, Chandramukhi stickers | Second case study | 22 s |
| 4:34-4:44 | Comment ask + subscribe + "1 lakh" milestone | Mid CTA | 10 s |
| 4:44-5:18 | FOMO: cartoon/movie toys, Hermione to Harry Potter, lottery ticket | Psychology | 34 s |
| 5:18-5:41 | Limited editions, boys/girls, Deepavali and Raksha Bandhan editions; "their own market" | Close | 23 s |

- **Core answer lands at ~3:26-3:54** (the redesign that bypassed the law), with the psychology layer after it.
- **Chapters:** about 5 (shelf, origin, ban, redesign, collectibles/FOMO).
- **No spoken ending:** the transcript stops on "Kinder Joy mattha chocolate maadhiri illaama avangalukku ney oru thani market ey acquire pannaanga" [~5:37]. No final takeaway line or CTA.

### 6. Storytelling devices
- **Historical story:** "namma 1974 ku time travel pannanum" [~1:11]; Michele Ferrero noticing Italian Easter egg customs.
- **Characters:** Michele Ferrero; kids vs parents (each with a want and a pain); the US government as the antagonist; smugglers ("drugs ah smuggle panra maadhiri" [~3:13]).
- **Humour:** the meme contrast "US la gun vechirukkaradhu legalaam, indha Kinder Surprise vechirukkaradhu illegalaam" [~3:00-3:06].
- **Analogies:** "chocolate ah edho namma lottery ticket vaangura maadhiri" [~5:09]; "it's a behavioural design" [~2:17].
- **Tamil culture:** Chandramukhi stickers in Sunfeast biscuits [~4:24]; Gems panda toy; Deepavali editions.
- **Pop culture:** Harry Potter, Hermione [~4:58-5:04].
- **Contrast pairs:** Europe celebrates vs US bans [~2:52-2:57]; ₹1 chocolate vs ₹30 egg; fridge vs open shelf; gun legal vs egg illegal.

### 7. Research and evidence
- **Types:** law (US 1938 Food, Drug, and Cosmetic Act: "padi" [~2:36]); company history (1974 launch, Michele Ferrero); enforcement data (60,000 eggs seized in 2011; $2,500 fine); market data (₹150 cr revenue in India in 2024; 37% share of children's confectionery); retail observation (fridge placement); props (eggs from a local store).
- **Sourcing language:** "Act padi" is the only one. The ₹150 cr and 37% figures have no spoken source.
- **Count:** about 17 digit-numbers, ~3 per minute: the least number-dense video in the batch. It is a story, not a ledger.
- **Fact-check flags:** the playbook's Appendix C already flags "Kinder Joy launched in 2011" [~3:45]; the real year is 2001. INFERENCE: "2017 la thaan US la idha legal ey aakuraanga" [~3:59] also needs checking (Kinder Joy's US launch is usually dated 2018). "Ferrero Rocher" is a product; the owner is Ferrero.

### 8. Retention mechanics
- **Open loops:** "how did they make us pay 30x?" [~0:10] (answered through the psychology section); the ban (opened 0:00, explained 2:36, resolved 3:54).
- **Re-hooks:** "Aana ingadhaan ivangalukku real problem ey start aagudhu" [~2:32]; "Ingadhaan Ferrero avangaloda brilliant aana idea va implement panraaru" [~3:26]; "Nalla notice panni paatheenganna" [~4:44].
- **Rhetorical questions:** "Oru business success aagaradhukku ennallam theva ninaikkireenga? Investment? Labour? Marketing?" [~0:54-1:01]; "Podhuva kuzhandhaigalukku ennallam pudikkum?" [~1:28].
- **Direct address:** low ("neenga" once); mostly "namma" (we, 14 times): a shared-childhood voice.
- **INFERENCE:** the owner reveal at 0:24 and the ban explained by 2:42 leave the last third without a strong open question, which may explain average retention.

### 9. Persona and voice
- **Signature phrases:** "pirichu paapom"; "vera yaarum illa" (no one else but); "Actually"; "Nalla notice panni paatheenganna"; "so nuke joy" (uncertain pun on the tag).
- **Tone:** nostalgic storyteller; warm, light humour.
- **Language mix:** about 33-36% English.
- **Sentence length:** longer (12-15 words), narrative.
- **Energy:** medium; playful in the meme section.

### 10. Monetisation and CTA
- **Sponsor:** none. "Kinder Joy Credits - Thilagaraj Stores" in the description credits a store, not a sponsor.
- **Early subscribe:** "Indha maadhiri marketing and business related aana contents ku subscribe pannikonga" [~0:29].
- **Mid comment + subscribe:** "neenga indha maadhiri endhendha products laam collect pannirukeenga nu comment la sollunga" [~4:34]; "subscribe pannalanna pannidunga, enaa namma almost 1 lakh people ah reach panna porom" [~4:39]: a milestone ask.
- **Ending line:** no closing CTA; ends on the "own market" line.
- **INFERENCE:** the collectibles comment ask ("which ones did you keep?") is a personal-memory question, which fits the above-median 0.634% comment rate.

### 11. Payoff
- **Repeatable takeaway:** "Kinder split the egg in two halves to get past a 1938 US law, and the toy you collect is what makes you buy again."
- **Practical advice:** none (no business lesson stated aloud, though the 0:54 setup "solve a real-life problem" is the implied lesson).
- **Emotional landing:** nostalgia (Gems panda, Chandramukhi stickers).

### 12. Why it performed as it did
- **EVIDENCE:** 14.8K views, exactly at median; a related Short got 786K.
- **Hypothesis (INFERENCE):**
  1. The story was already told to a large audience by the 786K Short, so the long-form offered little new to the same people.
  2. Single-brand trick with an early reveal; no system and no stakes for the viewer's wallet or life.
  3. The ending has no landing line, which weakens the share impulse.
- **Single most replicable lesson:** the "banned there, loved here, for the same reason" contradiction is a strong hook template; but if a Short already exhausted the story, the long-form needs a new layer (a system, a Tamil brand comparison, or a stake) to earn a second click.

---

## Card 5. EsR0MeKh0mU: "They're STEALING Your Food! REAL TRUTH Explained #shrinkflation"

### 1. Basics
- **EVIDENCE:** Uploaded 2025-06-27, a **Friday**. Time of day: not in data. Duration 268 s (4:28), the shortest of the batch. Views **10,438**; likes 501 (**4.80%**); comments 94 (**0.901%**).
- Rank 9 of 13. **0.74x median. Tier: MISS (borderline; just under the 0.75x line).**
- Comment% **0.901%** is the 2nd highest of all 13 long-forms (only Jana Nayagan's 0.982% is higher). Like% is above median.
- Credits: scripting Prabhakaran K, Thilak, Swetha Srinivasan; fact checker Mavoc; "Featured In Video - Swetha Srinivasan, Riyas Raheem, Masvood Ahamed". A brand-enquiry email is listed in the description.

### 2. Topic and peg
- **Subject:** consumer awareness: shrinkflation, skimpflation, adulteration.
- **Evergreen.** Inflation is mentioned as a constant ("Oru varshathukku 4 to 7 percentage inflation rate" [~0:22]), not as news.
- **Companion Shorts (EVIDENCE):** "Shrinkflation vs ₹1: How Boomers Kept the Price Constant for Decades!" **1.1M**; "This ₹1 Trick Is Fooling All of Us! #shrinkflation" **661K**; "Hidden Inflation EXPLAINED in 30 Seconds!" 36K. INFERENCE from list order: the 1.1M Short is among the oldest Shorts and came before the long-form; the 661K and 36K Shorts sit near the long-form's date.
- **Why for Tamil audience (INFERENCE):** Boomer at ₹1 and the ₹5 Dairy Milk are shared childhood objects; milk-price memory (₹36 to ₹58) is household arithmetic; adulteration (water in milk, syrup in honey) is a daily fear.

### 3. Angle
- **Thesis flip:** "The price didn't go up, so you think the brand is kind. It isn't: the product got smaller." Spoken: "Chae ivangalaam evlo nallavanga la, apdinu nenachingana adhaan illa" [~0:03].
- **Promise:** the title's "REAL TRUTH"; the description's "how to protect yourself".
- **Stakes:** your money and health: smaller packs, worse ingredients, and, in the illegal case, adulterated food ("consumers oda health mey bayangarama affect aagum" [~3:34]).

### 4. Hook (first 30-60 s)
- **Opening lines (EVIDENCE, ~SRT times):**
  - "Epdi 20 varsham aagiyum intha Boomer oda vela mattum 1 ruba laye irukku?" [~0:00]
  - "Chae ivangalaam evlo nallavanga la, apdinu nenachingana adhaan illa" [~0:03]
  - "Namma entha product vaangunaalum first adhoda price ah thaan paapom" [~0:07]
  - "price ah increase pannama size ah kammi panraanga" [~0:11]
  - "idhuku perudhaan shrinkflation" [~0:16]
- **Hook type:** question on a nostalgic object + a decoy (the viewer's kind thought) killed at once ("adhaan illa").
- **Topic stated:** the named idea arrives by ~0:16.
- **First pattern interrupt:** "adhaan illa" at ~0:03.
- **Hook loop:** Boomer's weight is withheld until ~1:50 ("6 to 7 grams irundhuchu, aana ippo 3.4 grams thaan").

### 5. Structure (beat map, ~SRT times; real times are about 6% earlier)
| ~Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:22 | Boomer ₹1 question; decoy killed; shrinkflation named | Hook + label | 22 s |
| 0:22-0:52 | Inflation 4-7%; milk ₹36 to ₹58; why companies can't raise prices | Mechanism | 30 s |
| 0:52-1:14 | HUL Dove 100 g to 90 g; biryani and theatre tickets | Example | 22 s |
| 1:14-1:39 | Toblerone prop: cost cut, then backfire; "hidden inflation" | Failure case | 25 s |
| 1:39-1:50 | American Airlines: one olive = $40,000 a year | Fun fact | 11 s |
| 1:50-1:57 | Boomer 6-7 g to 3.4 g | Hook payoff | 7 s |
| 1:57-2:17 | ₹5 Dairy Milk then vs now; no golden wrapper; doesn't melt; skimpflation named | Second idea | 20 s |
| 2:21-3:12 | Two-voice chat: abroad vs India taste; cocoa butter to vegetable oil + stabilizers; melt test | Proof by prop | 51 s |
| 3:18-3:56 | Objection "Appo idhellaam kalappadam illayaa?"; adulteration defined: honey syrup, water in milk | Third idea | 38 s |
| 3:56-4:14 | Services too: OTT device limits | Extension | 18 s |
| 4:14-4:30 | Why: balance inflation, retain customers; subscribe | Wrap | 16 s |
| 4:35-4:44 | Comment ask: which products did you notice? | CTA | 9 s |

- **Core answer:** by ~0:16 (the label) and at ~1:50 (the Boomer number). The rest stacks two more labels.
- **Chapters:** 3 named ideas (shrinkflation, skimpflation, adulteration) plus a services extension: a "3 tricks" spine.

### 6. Storytelling devices
- **Personal confession:** "enakku rombavey shocking ah irundhadhu paatheenganna, idhudhaan 5 ruba Dairy Milk oda size" [~1:57]; "naan 10 varshathukku munnadi saaptappa" [~2:02].
- **Two-voice skit:** a second speaker asks the questions the viewer would ask: "Nee munnadi saapta Dairy Milk kum ippadi saapra Dairy Milk kum edhaachu vidhyaasam theriyudha?" [~2:21]; "Appo idhellaam kalappadam illayaa?" [~3:18]; "service layum irukkaa?" [~3:56].
- **Props:** Toblerone ("Intha chocolate nyaabagam irukka?" [~1:14]), Dairy Milk sizes, a melt test ("kaalaila vaangnadhu, night aayiduchi" [~2:59]), a label ("inga paaren mention pannirukaanga" [~3:18]).
- **Historical anecdote:** American Airlines' olive in the 80s [~1:39].
- **Contrast pairs:** price vs size; then vs now Dairy Milk; legal (labelled) vs illegal (adulteration); product vs service.
- **No Tamil cinema reference.**

### 7. Research and evidence
- **Types:** macro rate (inflation 4-7%); household price history (milk ₹36 to ₹58 in 10 years); company examples (HUL Dove 100 g to 90 g; Toblerone; American Airlines $40,000; Boomer 6-7 g to 3.4 g); ingredient claims (cocoa butter replaced partly by vegetable oil and stabilizers); a physical test; a legal definition (labelled ingredients are legal).
- **Sourcing language:** none spoken.
- **Count:** about 19 digit-numbers, ~4 per minute.
- **Fact-check flags (INFERENCE):** the Dairy Milk ingredient claim ("vegetable oil layum mix panraanga" [~2:49]) is a brand-specific allegation that needs a label or regulator source; the Dove 100 g to 90 g example needs a dated source.

### 8. Retention mechanics
- **Open loops:** Boomer's secret [~0:00] (closed ~1:50); "does it happen in services?" [~3:56].
- **Re-hooks:** the props ("Intha chocolate nyaabagam irukka?" [~1:14]); the confession [~1:57]; the second voice's questions every 30-40 seconds.
- **Pacing:** the shortest video; three labels in 4.5 minutes.
- **Direct address:** medium; the second speaker carries the "you".

### 9. Persona and voice
- **Signature phrases:** "Actually" (8 uses, a verbal tic here); "idhuku perudhaan [label]" (the naming formula, twice); "adhaan illa".
- **Tone:** consumer-rights friend; conversational two-voice chat.
- **Language mix:** about 33-35% English.
- **Sentence length:** medium (10-14 words).
- **Energy:** casual, prop-driven.

### 10. Monetisation and CTA
- **Sponsor:** none.
- **Subscribe:** "Marakkama subscribe pannidunga" [~4:30], tucked inside the wrap-up line.
- **Comment ask (EVIDENCE):** "Boomer, Lays, Dairy Milk intha maadhiri neenga enthentha product la notice pannirukkeenga nu sollittu comment pannunga, ellaarume therinjikkalaam" [~4:35-4:41]. A personal-list question with a social reason ("so everyone can learn").
- **Ending line:** "ellaarume therinjikkalaam" [~4:41].
- **INFERENCE:** this ask is the strongest comment driver in the batch; the 0.901% comment rate is 2x the channel median.

### 11. Payoff
- **Repeatable takeaway:** three labels: shrinkflation (less quantity), skimpflation (worse quality), adulteration (illegal mixing). "Boomer is still ₹1 because it went from 6-7 g to 3.4 g."
- **Practical advice:** read the label (legal if listed); otherwise thin.
- **Emotional landing:** mild indignation plus "now I'll notice".

### 12. Why it performed as it did
- **EVIDENCE:** 10.4K views (0.74x median) but 0.901% comments; related Shorts got 1.1M and 661K.
- **Hypothesis (INFERENCE):**
  1. The topic was already spent: the 1.1M and 661K Shorts delivered the same Boomer hook to the same audience. The long-form's title ("They're STEALING Your Food!") is clickbait that does not promise anything new.
  2. A list of three labels, not a system; and no news peg.
  3. It works as a comment engine (everyone has a "my product shrank" story), not a reach engine. The playbook's rule fits: "use debates and personal lists for engagement, not growth."
- **Single most replicable lesson:** the named-idea formula ("idhuku perudhaan shrinkflation") plus a personal-list comment ask ("which product did you notice?") reliably doubles comments; but do not expect long-form reach from a story a viral Short already told.

---

## Card 6. Va2KQnDwaHc: "This One Family Controls Pepsi, KFC, Pizza Hut & More!"

### 1. Basics
- **EVIDENCE:** Uploaded 2025-01-25, a **Saturday**. Time of day: not in data. Duration 328 s (5:28). Views **197,539**; likes 4,865 (**2.46%**, the most likes of any long-form); comments 541 (**0.274%**, the most comments of any long-form).
- Rank 2 of 13. **14.1x median. Tier: HIT.** The oldest video in the batch (about 21 months old at the snapshot), so part of its total is long-tail.
- Description opens "This video is not a PROMOTION - Just a business case study!!!" and ends with a disclaimer that figures are approximate.

### 2. Topic and peg
- **Subject:** business empire / hidden owner: RJ Corp (the Jaipuria family), Varun Beverages (PepsiCo bottler) and Devyani International (KFC, Pizza Hut franchisee).
- **Evergreen.** No news peg. The "Ippo vandha Lucky Baskhar movie" line [~4:37] treats Lucky Baskhar as a recent film (INFERENCE from outside knowledge: released about 3 months earlier, in late October 2024).
- **Companion Short:** "This One Family Controls Pepsi, KFC, Pizza Hut & More!" 73K (same title).
- **Why for Tamil audience (INFERENCE):** cool drinks and KFC are daily consumption for young Tamil viewers; Leo (Vijay) is the shared film language; "Kollywood revenue" is the unit of scale a Tamil viewer understands.

### 3. Angle
- **Thesis flip:** "You think these are many global brands. In India, one family runs them all." Spoken: "Intha oru family thaan neenga day-to-day life la consume pannitruka" [~0:00].
- **Promise:** "ivanga yaaru? Ennalam panranga? Epdi India la ivlo periya market ah capture pannanga" [~0:36].
- **Stakes:** no loss; curiosity plus the ego hit of not knowing who owns what you consume every day.

### 4. Hook (first 30-60 s)
- **Opening lines (EVIDENCE, ~SRT times):**
  - "Intha oru family thaan neenga day-to-day life la consume pannitruka" [~0:00]
  - A rapid brand list: Pepsi, 7UP, Mountain Dew, Mirinda, Tropicana, Aquafina, Sting, KFC, Pizza Hut, Lipton Ice Tea [~0:03-0:09]
  - "namma Kollywood oda yearly revenue ve 3,500 kodi lendhu 4,000 kodi thaan" [~0:17]
  - "Ippovadhu therinjikonga enga annano da power pathi" [~0:22] (a fan-style aside; INFERENCE: a nod to Vijay fans' "anna")
  - "intha family panra business oda valuation idhavida 16 madangu adhigam" [~0:26] (the playbook notes the real ratio is about 34x)
  - "naalu la oru product avanga panradha thaan irukum" [~0:31] (1 in 4 carbonated drinks)
  - Device: "Leo movie reference ah vechu solren" [~0:40]
- **Hook type:** viewer-inside-the-system list + cinema-scale shock number + a promised cinema mapping.
- **Topic stated:** at ~0:00 (one family, your daily brands).
- **First pattern interrupt:** the jump from brand list to Kollywood revenue at ~0:17.

### 5. Structure (beat map, ~SRT times; real times are about 9% earlier)
| ~Time | Beat | Job | Length |
|---|---|---|---|
| 0:00-0:31 | "One family" + brand list + Kollywood x16 + 1 in 4 drinks | Hook | 31 s |
| 0:36-0:44 | 3 questions + Leo device | Question stack | 8 s |
| 0:44-0:59 | Subscribe + "PepsiCo video venumna comments la sollunga" | Early CTAs | 15 s |
| 0:59-1:18 | PepsiCo owns the brands but franchises locally (rules, regulation, tax) | Frame | 19 s |
| 1:18-2:11 | "Ippo namma movie kulla polam": Varun Beverages = Leo Das: 90% of bottling, 39 plants, 100 warehouses, 1 million outlets, vs Coca-Cola, Sting ₹20 | Character 1 | 53 s |
| 2:11-3:57 | Sister Elsa = Devyani: QSR, 58% of KFC and 62% of Pizza Hut outlets, Yum!, Costa, Vaango, 1,900 restaurants, IPO, Thailand 274 KFCs | Character 2 | 106 s |
| 3:57-4:23 | "Seri ellam okay, adhu epdi?" Father Antony Das = Ravi Kant Jaipuria, RJ Corp | Withheld reveal | 26 s |
| 4:23-5:13 | Backstory: 1940s bottling, Gold Spot (Lucky Baskhar), Thums Up, Limca; PepsiCo's FDI problem solved by Varun | Origin | 50 s |
| 5:16-5:40 | Creambell; hospitals, real estate, education; $16.7B = ₹1.38 lakh cr | Scale | 24 s |
| 5:45-5:59 | Fake lesson ("saapdanum, adhaaney? No") then: diversify | Payoff | 14 s |

- **Core answer:** the father reveal at ~4:02-4:18 (RJ Corp is the family behind both).
- **Chapters:** 3 characters (Leo, Elsa, Antony) plus origin and lesson.

### 6. Storytelling devices
- **Tamil cinema mapping (the master device, EVIDENCE):**
  - "First Varun Beverages edhupom, idhara namma Leo Das ah vechikkalam" [~1:21]
  - "Varun ku Devyani nu oru sister irukaanga, avanga thaan idhula Elsa" [~2:20]
  - "Epdi namma Leo anna ku vandhutu PepsiCo irundhangalo, andha maadhiri Devyani ku indha Yum! Brands" [~2:51]
  - "Actually adhooku answer namma Antony Das thaan" [~4:02]
  - INFERENCE: this maps a corporate family tree onto a film family every Tamil viewer knows, so the viewer tracks three companies as three characters.
- **Second film reference:** Lucky Baskhar's Gold Spot bottle [~4:37-4:42].
- **Contrast pairs:** Red Bull/Monster vs Sting at ₹20 [~1:59-2:04]; Varun vs Coca-Cola; Devyani vs Jubilant; Kollywood ₹4,000 cr vs ₹1.38 lakh cr.
- **Humour:** the fake lesson: "nalla fast food um cool drinks um saapdanum, adhaaney? No, adha solla varala" [~5:45-5:52].
- **Explainer asides:** "QSR na Quick Service Restaurant, vera onnum illa namma saapdra fast food kadai thaan" [~2:34].

### 7. Research and evidence
- **Types:** company operating data (90% of bottling; 39 plants; 100 warehouses; 1 million outlets; 58% KFC, 62% Pizza Hut; 1,900 restaurants; 274 KFCs in Thailand, 2023), stock market data (2021 listing at 90 per share, oversubscription, current 180), group valuation ($16.7B = ₹1.38 lakh cr), history (1940s, 1991 start), a film benchmark (Kollywood ₹3,500-4,000 cr).
- **Sourcing language:** none; "namma indhiya madhippu padi" [~5:40] is a currency conversion, not a source. The description says figures are "sourced from the website".
- **Count:** about 23 digit-numbers, ~4 per minute.
- **Fact-check flags:** the playbook's Appendix C already lists three errors: Jubilant runs Domino's, Popeyes and Dunkin', not Burger King or McDonald's [~3:30]; Devyani was oversubscribed about 116 times, not "116%" [~3:41]; ₹1.38 lakh cr vs ₹4,000 cr is about 34x, not "16 madangu" [~0:26]. INFERENCE: "Ravi Kant Jaipuria" [~4:11] differs from the description's "Ravi Jaipuria"; verify the name before reuse.

### 8. Retention mechanics
- **Open loops:** "who is this family?" [~0:00] (answered ~4:11, 75% of the way in); the Leo mapping promised at ~0:40 (paid at 1:21, 2:20, 4:02); "epdi indha family ku ivlo periya brands oda network laam kedachithu?" [~4:23].
- **Re-hooks:** "Ippo namma movie kulla polam" [~1:18]; "Seri padathula annannuku oru sister irupangala" [~2:11]; "Seri ellam okay, adhu epdi..." [~3:57]; the fake lesson [~5:45].
- **Direct address:** medium-high ("neenga" + "paatheengana" 5 times).
- **Pacing:** the Devyani section is the longest (about 106 s of SRT time) and the most number-heavy; INFERENCE: the Leo-character frame holds it together.

### 9. Persona and voice
- **Signature phrases:** "simpla ungaluku puriyara madhiri... solren" [~0:40]; "paatheengana" (5); "vandhutu" (a filler, very frequent); "appothaan indha madhiri useful aana business content and tips unga table ku varum" [~0:44] (house subscribe line); "Seri".
- **Tone:** friendly explainer with a fan's wink ("enga annano da power").
- **Language mix:** about 35-39% English.
- **Sentence length:** medium (10-12 words).
- **Energy:** upbeat.

### 10. Monetisation and CTA
- **Sponsor:** none; the description explicitly says "not a PROMOTION".
- **Subscribe:** early, at ~0:44, before the first chapter.
- **Comment ask:** a spin-off request: "PepsiCo pathi oru thani video ve podalam, venumna comments la sollunga" [~0:54]. Series thinking.
- **Ending line:** "Indha maadhiri oru business mattum nambi illama, idhu maadhiri neraya diversified ah business pannanum" [~5:54]. No CTA at the end.

### 11. Payoff
- **Repeatable takeaway:** "Pepsi bottling and KFC/Pizza Hut in India are run by one family, RJ Corp: Varun Beverages is Leo, Devyani is Elsa, Jaipuria is Antony."
- **Practical advice:** diversify, don't depend on one business.
- **Emotional landing:** surprise ("I had no idea") plus a mild entrepreneur lesson.

### 12. Why it performed as it did
- **EVIDENCE:** 198K views (14x median); most likes (4,865) and comments (541) of any long-form; like% 2.46% (below median), so it reached far beyond subscribers.
- **Hypothesis (INFERENCE):**
  1. "Hidden owner behind brands you use every day" is a universal click: every viewer has had a Pepsi or KFC.
  2. The Leo mapping turns a dull corporate structure into a Vijay film family, in a Vijay-dominated audience.
  3. A system with 5+ players (PepsiCo, Yum!, Varun, Devyani, RJ Corp, rivals Coca-Cola and Jubilant), matching the decode notes' rule for hits.
  4. Owner held back until ~75% of the video.
  5. No news peg needed; 21 months of evergreen search ("who owns KFC in India") likely added long-tail views.
- **Single most replicable lesson:** list 8-10 everyday brands in the first 10 seconds, say "one family runs all of them", and explain the corporate family tree as a famous Tamil film family, holding the patriarch back until the last third.

---

## 7. Cross-batch synthesis (6 videos)

### What the three hits share that the three others lack (EVIDENCE + INFERENCE)
| Feature | IPL (324K) | Pepsi (198K) | Who Runs India (106K) | Land (21K) | Kinder (15K) | Shrinkflation (10K) |
|---|---|---|---|---|---|---|
| System with 5+ players | Yes (BCCI, 10 teams, owners, sponsors, viewers) | Yes (PepsiCo, Yum!, Varun, Devyani, RJ Corp) | Yes (8 offices) | No (one company + advice) | No (one brand) | No (3 labels) |
| Mass Tamil emotion object | Cricket, CSK | Cool drinks, KFC, Leo | Your vote, your street | Sontha veedu (yes) | Childhood chocolate | Childhood candy |
| Viewer inside the system in line 1 | No (paradox), but "Neengalum naanume" at end | Yes ("neenga... consume") | Yes ("neenga... appoint panreenga") | Partly (dream question) | Partly ("namma") | Partly ("namma") |
| Something held back to 60%+ | Team B (to 4:44) | Antony Das (to ~4:02) | MP = the hired person (to 4:01); payoff to 6:36 | McD (only to ~1:57) | Owner told at 0:24 | Boomer weight to ~1:50 |
| News peg | Yes (RCB sale +45 days, mid-season) | No | Yes (election week) | No | No | No |
| A viral Short told the same story first (inferred) | No | No | No | No | Yes (786K) | Yes (1.1M) |
| Like% | 1.25 | 2.46 | 3.97 | 4.85 | 3.51 | 4.80 |
| Comment% | 0.148 | 0.274 | 0.276 | 0.448 | 0.634 | 0.901 |

- **Reach vs approval trade-off (EVIDENCE):** the three biggest videos have the three lowest like% in this batch, and comment% rises as views fall. INFERENCE: hits are pulled by non-subscribers through browse and suggested feeds; misses are watched mostly by fans who engage more.
- **Weekday (EVIDENCE):** hits went up on Fri, Sat and Wed; misses on Fri, Fri and Sat. Weekday does not separate them. The 2025 batch shows a weekly Friday/Saturday cadence (27 Jun Fri, 4 Jul Fri, 12 Jul Sat, 26 Jul Sat). Hour is unknown.
- **CTA placement (EVIDENCE):** the hits use three different CTA patterns (IPL: end only; Pepsi: early only; Who Runs India: none spoken). CTA style does not explain reach, which agrees with the playbook.
- **Channel evolution (EVIDENCE):** 2025 descriptions use "Nuke Marketing", #NukeMarketing and Swetha Srinivasan tags, plus a "Fact Checker - Mavoc" credit; 2026 descriptions use "Nuke It", list hosts "Prabhakaran & Swetha", drop the fact-checker credit, and add long legal disclaimers. INFERENCE: a rebrand from a marketing channel to a business/current-affairs channel, and a shift from evergreen brand stories (2025) to news-pegged system maps (2026), as the decode notes say.
- **Spoken sourcing is rare (EVIDENCE):** across six videos only two spoken sources appear ("according to Knight Frank... data padi" in Land; "1938 Food, Drug, and Cosmetic Act padi" in Kinder). Numbers are asserted or shown on screen. INFERENCE: NukeIt's credibility comes from density and local specificity (Perambur, Dharmapuri, CSK's ₹676 cr), not from citations; this is also where most of the fact-check errors hide.

### Agreements and disagreements with the existing decode
- **Agree:** "a system, not a trick"; "mass Tamil emotion object"; "peg timing" for IPL and Who Runs India; "So, let's nuke it" is a tag, not a hit ingredient (absent in IPL and Pepsi, present in Land and Who Runs India).
- **New or sharper:**
  1. Who Runs India's hook perks are exactly the MP's perks; the hook is a withheld reveal, not just a "job offer with no title".
  2. Who Runs India has no spoken CTA at all; the description carries the share ask.
  3. Kinder reveals its owner at 0:24, breaking the "hold one back" rule, and its transcript has no closing line.
  4. IPL's comment ask is a fan prediction question, and it produced the lowest comment% on the channel.
  5. From the Shorts list order, the 1.1M Shrinkflation and 786K Kinder Shorts most likely came before their long-forms (the playbook says "unknown"); this is an inference, not proof.
  6. Supporting cut-down Shorts of the two 2026 hits were weak (5.1K to 37K), while separate angle Shorts did well (IPL vs La Liga 663K; 3 Ways a CM Can Be Removed 218K).
  7. IPL used election tags (#tnpolitics, tvk vijay) two days before the new CM was sworn in.

### Fact-check flags collected from this batch (verify before any reuse)
1. IPL: ₹9,678 cr x 50% / 10 = ~₹484 cr, not the ₹425 cr stated; "0.08%" only works against league revenue; RCB sale "agreed", not closed.
2. Who Runs India: "5 to 7 wards per MLA" in Chennai; PM "nuclear" and "RBI" control claims; MP office allowance figure.
3. Land: "1/3 of Indians" dream stat; Knight Frank "2-10x" attribution; McD 0.5-1% failure rate; the "real estate business" quote is usually credited to Harry Sonneborn; description's ₹25 lakh cr vs script's $30B.
4. Kinder: launch year 2001 (not 2011, per playbook); US legal date; "Ferrero Rocher" vs Ferrero.
5. Shrinkflation: Dairy Milk vegetable oil claim; Dove 100 g to 90 g date.
6. Pepsi: Jubilant brands; "116%" vs 116 times; "16 madangu" vs ~34x (all three already in the playbook); "Ravi Kant" vs "Ravi" Jaipuria.

### Most replicable lessons, ranked
1. **System map on a mass emotion object, during its news week** (IPL, Who Runs India).
2. **Viewer-inside opening + bookend ending** ("you are hiring someone" / "neenga dhaan"; "you consume" / "neengalum naanume").
3. **Cast the system as a famous Tamil film family, and hold the patriarch back** (Pepsi's Leo / Elsa / Antony Das).
4. **One master analogy a child can decide in a second** (Land's exam topper).
5. **Personal-list comment ask** for engagement-goal videos (Shrinkflation 0.901%).
6. **Don't remake a viral Short as a long-form without a new layer** (Kinder, Shrinkflation).

# What the user wants: requirements for the strategy pages and skills

**What this file is:** every rule the user has asked for, corrected, approved or rejected about strategy pages, briefs, research, scripts, openings, titles, tone and formats. It is the requirement sheet for the 7 new deliverables (a mission page, a research skill and a scripting skill for NukeIt and for Epaphra, plus one "strategist brain" skill).

**Written:** 24 Oct 2026, analysis only. Nothing else in the repo was changed.

**Sources read in full (user messages) and for context (Claude's replies):**
- `archive/chats/01_thinkschool_chat_2026-10-01_to_10-08.md` (16 user messages)
- `archive/chats/02_nukeit_chat_2026-10-01_to_10-20.md` (49 user messages; its first 46 repeat inside chat 03)
- `archive/chats/03_nukeit_chat_2026-10-20_to_10-21.md` (134 user messages; about 40 are subagent hand-backs or pasted tool text, not the user speaking)
- `CLAUDE.md` section 3 (and sections 4 and 7 where they hold user rules)
- `docs/claude_memory/*.md` (all 6 files)
- `channels/nukeit/scripts/reels/` (final Reel 1, review notes, Reel 2 draft, all 3 drafts)
- `channels/nukeit/briefs/longform_openings_user_text.md`, plus the text of both current briefs for what the user approved
- `channels/thinkschool/research_engine/` (`Case_Study_Machine.html` and its README)
- Numbers: `docs/STATS.md`, `channels/epaphraa/README.md`, `channels/nukeit/playbook/nukeit_scripting_playbook.md`

**How to read the tags:**
- **[SAID]** the user's own instruction, with a chat line reference (file `03` = chat 03 unless marked `02`).
- **[CUT]** something Claude made that the user removed or rejected.
- **[OK]** something the user approved or kept.
- **[INFERRED]** my reading of the user's behaviour, not their words. Treat it as judgment, not fact.
- User quotes are copied with their own spelling and kept short.

---

## Part A. The request behind this work, decoded

### A1. The 7 deliverables (from the relayed request of 24 Oct 2026)

| # | Deliverable | Channel | Type |
|---|---|---|---|
| 1 | Mission / case-study page: "how they are, what is the strategy, how they do" | NukeIt | HTML |
| 2 | Research skill: how topics are chosen, why, when, how they know it will work | NukeIt | SKILL .md |
| 3 | Scripting skill: the whole script reverse engineered, "very, very perfect" | NukeIt | SKILL .md |
| 4 | Mission page | Epaphra | HTML |
| 5 | Research skill | Epaphra | SKILL .md |
| 6 | Scripting skill | Epaphra | SKILL .md |
| 7 | Strategist brain skill: give it only transcripts, it decodes any channel and then builds deliverables 1-3 for that channel | Any channel | SKILL .md |

**Storage rule [SAID]:** "keep it in GitHub, not in the local chat. Keep it only in GitHub ... Don't keep it in the cloud." and "put it all that in GitHub. Don't keep anything in the chat." The account-level skills (`case-study-research-engine`, `case-study-script-writer`) are the model the user points to ("like how you created for things good", i.e. Think School), but these new ones must live as files in the repo.

**Effort rule [SAID]:** "take time, how many time you want, but for once do it for 5 times and analyze it, redo, and then give me the output." Five full passes, then report "all the output is here".

### A2. What the RESEARCH skill must answer (user's words, current request plus chat 03 line 4846)
1. "how they choose the topic and how they know it will work"
2. "what is the time they are doing" and "what is the date of posting" (posting dates and timing, NOW vs timeless)
3. "in which angle to make the video"
4. "what kind of strategy, what kind of topic they are taking in what time and when they are posting"
5. Epaphra brief (line 4846): "run through the dates and the scripts, scripting psychology, dates and everything, dates and topic selections"

### A3. What the SCRIPTING skill must answer
1. "how the storytelling, and what is the thing that makes the video hit" (current request)
2. "which what are the parts to make the video hit" (current request)
3. "the scripting document should be very, very perfect, so that even if I want to replicate, I should be able to replicate" (current request)
4. From line 2670 (the reel decode brief, the fullest statement of what a script decode means to the user): hook, how it starts, proceeds, ends, CTA, "what is the value they're giving", "reveal the curiosity bit by bit", "how they are removing the knot each and every time", "how attention is building", "understand the neck of scripting" (the crux that makes it work), "the exact words", "each and every line", the format (hook, body, CTA), and "even something which I am not told you".
5. "crack that formula and replicate that properly in our style, in a better style" (line 2670). So the skill must both copy and improve.

### A4. What the STRATEGIST brain skill must do (current request)
- Input: transcripts only. "If I give the transcript, that strategist should be giving, okay, these are the things that worked and these are the things that people are willing to watch."
- Depth: "the top strategist ... 20 to 30 years of experience, maybe 50, 100 years", "every other possible angle or every other possible thinking way".
- Split: "70% will go for the strategy skill is to decode things and understood what they did and how they did and why it won."
- Clarity: "explain it very, very clearly, like even 10 years old can understand."
- Output: "create skills using that HTML file, research skill, and script skill" (it should produce the 3-document set for any channel).

### A5. What the MISSION page must hold (current request plus line 4846)
- "a case study mission ... how they are, what is the strategy, how they do"
- "one HTML with all the breakdown of research and script" per channel
- Epaphra spec (line 4846): "which topic they are choosing, which date they are choosing, and how the scripting, how the angle ... how it is working, how the channel is working"
- "from top to bottom, from in and out, whatever I missed also you analyze"

---

## Part B. The master rule list

### B1. Format rules for pages (HTML)

| # | Rule | Tag | Evidence |
|---|---|---|---|
| F1 | Short, point-wise, not paragraphs | [SAID] | "very not like a paragraph, very short, point wise" (02/03 line 1567) |
| F2 | Easy English a child can follow | [SAID] | "even a 5-year-old kid can understand" (line 1567); "Even 10 years, if he's reading, he should understand" (line 2005); "even 10 years old can understand" (current request) |
| F3 | Short reasoning only, no long intros | [SAID] | "Just don't give this much reason reasoning ... very small, very short" and "I don't need an intro" (line 1567) |
| F4 | Only the important things | [SAID] | "I need only important stuffs to be in the thing" (line 1567) |
| F5 | Easy to read is the whole game | [SAID] | "Make it easy. That's all the game. Make easy to read." (line 1567) |
| F6 | Think about what the reader (founder) will enjoy seeing | [SAID] | "In the HTML, what and all he will see and he will enjoy to see" (line 1567) |
| F7 | Visual maps must be visually clear | [SAID] | the system map "is good actually, but that is not clear in terms of visual, so make that properly" (line 1567) |
| F8 | No emojis or icons in the layout; plain centred text | [CUT] | After Claude added emoji icons to 29 money-map boxes: "No, remove the images and put the text properly. Put the text center and properly. No need of emojis. It looks so AI." (line 2082) |
| F9 | Fix alignment fast, change no content | [SAID] | "retain the content as it is, don't change anything. Only check the alignment and fix it ... do it fast" (line 2056) |
| F10 | No em dashes anywhere | [SAID] | "remove m dashes anywhere in the HTML file" (line 2005); CLAUDE.md extends it to en dashes |
| F11 | Keep the same size when revising | [SAID] | "Don't increase the size" and "if it is possible to make it the same way or in exactly 95% in this, I would be very happy" (line 2005) |
| F12 | A new deliverable type gets a brand-new page | [SAID] | "don't add this in a new old HTML. This is a new HTML page" (line 2627) |
| F13 | Reels brief can be 2-3 pages | [SAID] | "It can be even in 2 pages only ... if it is going to 3 pages, it's fine" (line 2320) |
| F14 | Remove the "how these were picked" section | [CUT] | "at the last, you remove how this were picked" (line 2005) |
| F15 | Page must be explainable by the user to someone else | [SAID] | "it should be easy to explain ... because I have to explain this" (line 1567) |
| F16 | Render at desktop and phone width before publishing | [CLAUDE.md rule, from a layout bug the user caught] | bold "But / So" words broke the video-flow layout; the user sent a screenshot (line 2056) |
| F17 | Script PDF: headings only, no colour highlight | [CUT] | "make it in a PDF, only script highlight headings" then "remove that colour highlight" (lines 3840, 3859) |

### B2. Voice rules

| # | Rule | Tag | Evidence |
|---|---|---|---|
| V1 | Write as "we / our / NukeIt", never "his / he" about the founder | [SAID] | "don't mention his maybe mention R or nukes ... Don't mention his because when he reads it will be become more artificial ... include we ... it will be like I am speaking to him" (line 2005) |
| V2 | No "pick any" line at the top | [CUT] | "in the first line only, you don't say pick any. Don't say that." (line 2005) |
| V3 | Careful lines in "we should..." voice | [SAID] | "Mention like in the careful part we should not keep it about business only, like that include we" (line 2005) |
| V4 | Chat replies very short when the user asks a quick question | [SAID] | "give me very short answer" (line 3883), "Like very quick, give a quick" (line 4740), "Tell me quick" (line 5098) |
| V5 | Do not over-claim certainty; look at both sides | [SAID] | "have you think 100% like already nuke it, or you have made the change like this will work? So think in both direction" (line 1567) |
| V6 | Evidence, not layman guesses | [SAID] | "wherever the research backup is needed, you just backup with data. Don't give layman assumptions." (line 2005) |

**Note for the new skills [INFERRED]:** V1 applies to pitch documents read by the NukeIt founder. The mission pages for NukeIt and Epaphra are study documents for the user. For the NukeIt mission page, "we / our" still fits (the user works with NukeIt). For Epaphra, the page studies another creator, so describe Epaphra in third person ("Epaphra does X") and write the "what we copy" parts as "we". This is a judgment call; see Part H.

### B3. Language and Tanglish rules

| # | Rule | Tag | Evidence |
|---|---|---|---|
| L1 | Use the channel's own words, so "the sense of feel will be good" | [SAID] | "the words should be exactly like how they are using" (line 2005) |
| L2 | Check how Tamil people really talk online | [SAID] | "Go to Tamil community, Tamil Reddit pages, Tamil Tanglish things in the internet, Quora, Reddit, LinkedIn, whatever, Instagram. You understand how people talk" (line 2096) |
| L3 | Words must make sense; meaning must be natural | [CUT] | "Now the words doesn't make any sense, and meanings are not at all good" (line 2096) |
| L4 | Understand Tamil fully; use outside data if needed | [SAID] | "I hope you read the script fully, the transcription fully, and understood the Tamil language" (line 2639) |
| L5 | Tanglish (Roman script) for openings and scripts | [OK] | every opening and script the user wrote is Roman-script Tanglish |
| L6 | No song lyrics, song names only | [CLAUDE.md rule] | kept in every script note |

### B4. Numbers and sources

| # | Rule | Tag | Evidence |
|---|---|---|---|
| N1 | Verified numbers, thorough research | [SAID] | "what are the numbers we can include, verified numbers" and "thorough research and proper things should be there" (line 1567) |
| N2 | "Numbers checked" section is wanted, even on reels pages | [SAID] | "instead of money map and numbers checked, numbers checked also you can have" (line 2320) |
| N3 | Check whether a story is old or current | [SAID] | "the UPI is free ... just check whether it is old or it is correct only" (line 1567). Claude's re-check found it real 2026 news, separate from the June 2025 rumour |
| N4 | Dramatic comparisons must still be facts | [SAID] | "use an anology, like adha vida adhigam or idha vida adhigam... make it dramatic but fact" (line 2136) |
| N5 | Name things precisely | [SAID] | "you're not mentioning the teams properly ... Just mention the league"; "mention when the auction is properly" (line 2096) |
| N6 | Cinema references only when factual | [SAID] | "Wherever you can add cinema value or cinema reference, you can do that here, but it should be proper" (line 2096). Ajith promotes Campa Energy, not Campa Cola, so the page says not to claim TN sales lift |
| N7 | Make the actor of a sentence clear | [SAID] | "(menation who buys poeple or they buy from farmers clearly)" (line 2166) |

### B5. Topic rules (research)

| # | Rule | Tag | Evidence |
|---|---|---|---|
| T1 | Decode the founder's mindset first, then pick topics | [SAID] | "the first step you have to do is analysis, the script analysis, and decode the topic that he chooses, what is the mindset, what is the mentality" (line 695) |
| T2 | Read every word of every transcript | [SAID] | "Don't leave any single word, any single data, any single thing." (line 695) |
| T3 | Mix trend-jacking with marketing case studies | [SAID] | "they are making marketing case studies, and with the lot of data-driven in a packed way ... Whenever the topic is trending, they are making it. For example, NEET" (line 695) |
| T4 | Every pick a different subject | [SAID] | "all five topics should be in different niche ... check the variety of his channel and replicate the same thing" (line 695) |
| T5 | Mix NOW and timeless | [SAID] | "Diwali is coming, the festival sale are coming ... And also make some timeless content also, like how you made that cola thing" (line 1567); "it might be timeless content, it might be the time to go content" (line 2320) |
| T6 | Never repeat a topic the channel made, unless a new angle / hook | [SAID] | "don't put Sun TV again ... If they already made, but don't repeat, but in a different angle, different direction, having the hook as Anirudh and Kavya Maran marriage" (line 2320) |
| T7 | Fresh topic, fresh angle, same style | [SAID] | "It should be fresh, angle should be fresh, topic should be fresh, but style should be in new video, like how they are expecting" (line 2320) |
| T8 | Short form and long form are studied separately | [SAID] | "because short form and long form is different. You do it again and find the content areas" (line 2320) |
| T9 | Understand when and why each video was made | [SAID] | "understand in which time what video they have made and why they have made that video, why the topic" (line 2320) |
| T10 | Find content pillars, then allow instinct with reasons | [SAID] | "get the content pillars ... if you feel this content will work as an instinct, at that time you can bring that ... why it is" (line 2320) |
| T11 | Every pick answers: topic, why I chose it, why now, angle, points, numbers | [SAID] | "the important thing is topic, why I chose this, why now, and how we can take the angle, what are the points ... what are the numbers" (line 1567) |
| T12 | Do not use the founder's own example (omni-bus) | [CUT] | "in the call he told that he told the same this as an example. Okay, so don't use this." (line 1567) |
| T13 | Reels: only topic, angle, story flow (plus why / why now / numbers) | [SAID] | "Only topic and angle, very very simple thing ... Topic, angle, and the story story flow" and "title is not that much important" (line 2320) |
| T14 | Rank by what performs: if only 4 areas, weight the top performers | [SAID] | "If it is different 6 pieces, you make 6. If it is 4, you make the top performing, you make 2." (line 2320) |
| T15 | Think in the founder's way | [SAID] | "think in his way, think in his direction, and give me the topics that he would love" (line 695); "Think in Nuke's way, and think in that founders that content idea strategies way" (line 2320) |
| T16 | Epaphra: only case-study / informative long-forms; no podcasts, Q&A, personal | [SAID] | line 4846. The user then chose only the 41 case studies, not the 16 self-help: "So do only the 41 videos" (line 5167) |

**Performance evidence behind T3 and T11 (from `docs/STATS.md`, pulled Oct 2026):**
- NukeIt long-form hits: "IPL Is NOT Cricket" 324,218 views (4,047 likes, 481 comments); "This One Family Controls Pepsi, KFC..." 197,539 (4,865 likes, 541 comments); "Who Really Runs India?" 105,913 (4,201 likes, 292 comments).
- Trend debates underperformed: NEET 6,088 views; "Rich & Poor Kids" (RTE) 4,024.
- **Inference (Claude, accepted by the user in the brief):** hits map "a whole system with 5+ players" and end on "you pay for it". The user approved the brief that used this; they did not state it themselves.

### B6. Angle rules

| # | Rule | Tag | Evidence |
|---|---|---|---|
| A1 | Layman telling, unusual perspective | [SAID] | "they will talk it in layman terms, but the angle should be very interesting. It will be very in a different perspective" (line 2005) |
| A2 | Check every angle against all 12 scripts for equal uniqueness | [SAID] | "go through all the 12 scripts and check the angles, whether our angle is equally unique, like nukes angle" (line 2005) |
| A3 | "X is not Y, it's Z" flips | [OK] | the user approved the brief after angles were rewritten as flips (Sun TV is not a TV company; CSK sells Dhoni, not cricket) |
| A4 | When two sides exist, the angle is the link between them | [SAID] | "(idhu renduthukum enna connection,, take in that direction)" (line 2138) |

### B7. Title rules

| # | Rule | Tag | Evidence |
|---|---|---|---|
| TI1 | Exactly replicate the channel's own title templates | [SAID] | "title, exactly replicate the title that is followed by nukes ... how they are writing, and how the text of the title of the YouTube video is there" (line 2005) |
| TI2 | Titles are not needed in the reels brief | [SAID] | "title is not that much important" (line 2320) |

Approved templates (CLAUDE.md, built from NukeIt's real titles in STATS): "X Is NOT Y [shocked-face emoji] It's a ₹... Empire #tamil", "This One Family Controls...!", "Don't Buy X Until You Know This One Thing", "Can X REALLY...? [shocked-face emoji] #tamil", "The Truth About X Nobody Explains | In Tamil". The emoji is allowed inside a title only because it copies NukeIt's own titles; never in page layout (F8).

### B8. Opening rules (long-form)

**What the user said:**
- "opening should be exactly like nukes script. So check all the 12 scripts, how their opening is there" and "I just don't mind if you exactly do a same opening like that" (line 2005).
- After Claude's openings: "The openings are not at all good. It's kind of shit ... You don't know the meaning of replicate, just replicate in that manner" (line 2096). Replicate means: "exactly like the idea, what, how many numbers they are speaking, how, like what is the flow, everything" (line 2096).
- Then the user dictated all six openings themselves (lines 2130-2170), then a line-by-line Sun TV version (line 2206), then: "do all the openings like this, and also combine lines, like there should be zigzag lines ... you can have the first two line in the single line itself" (line 2225).

**The rules this gives [SAID unless marked]:**
1. **Copy the channel's opening rhythm:** how many numbers, the order of moves, the flow.
2. **Tease, don't reveal:** "(make this this dont reavel the brand words put correctly)" (line 2135). Campa's owner is hidden as "India-voda biggest company-la onnu".
3. **One dramatic but factual comparison** (N4): ₹24,200 crore in 2 days is "more than BCCI earns in a full IPL season".
4. **Number contrast first, then the twist, for a film peg:** "Like start, like jailer is hit this much, jailer 2 in 5 days ... But the real thing is ... for Sun TV, it is like a kids project" (line 2130).
5. **"Have this exactly":** when the user writes an opening and marks it, it goes in word for word (CSK, line 2130).
6. **End on 2-3 short questions, then "Let's Nuke It!"** [OK] (the user's own Sun TV format replaced "So, let's nuke it.").
7. **Zigzag:** join the first two short sentences into one long line, then a short punch line, alternating long and short (line 2225 plus the user's screenshot).
8. **Never drop the user's words while reformatting** [INFERRED from a mistake]: the zigzag pass silently dropped words such as "varala-nu vechukkonga" (CSK) and "Indha varusham" (Diwali). This is logged in `longform_openings_user_text.md` and is still an open question for the user.

**The user's own opening moves (evidence: the six dictated openings, lines 2130-2206) [INFERRED pattern]:**

| Move | User's example (short) |
|---|---|
| Everyday analogy first | "Oru company-la top performer oru varusham fulla office-ke varala-nu vechukkonga." (CSK) |
| Childhood memory | "Chinna vayasula Arun ice cream saappitta nyaabagam irukkaa?" (Arun / Aavin) |
| Era memory | "80s-la Coke illaadha India-la famous-aana cola, Campa Cola." (Campa) |
| Celebrity list | "Sachin, Kohli, Gill." then the sticker (MRF) |
| Big number, then bigger number | "2023-la Jailer ₹604 crore collect pannuchu. Aana Jailer 2? Verum 5 naal-la ₹478 crore!" (Sun TV) |
| Wallet scene | "Diwali sale-la oru ₹20,000 phone, 10% bank offer, adhoda no-cost EMI." (Diwali) |
| Disbelief turn | "...oru chinna side project-na nambuveengala?" (Sun TV) |
| Myth kill | "...nenachingana, adhaan illa." (Diwali) |
| Humble origin vs giant today | "1946-la ... oru chinna shed-la ... balloon" (MRF); "verum ₹13,000 ... thalluvandi" (Arun) |
| Rule of three | "Moonu countries. Moonu cricket teams. Oru media empire!" (Sun TV) |
| Question stack at the end | "Aana oru TV company-ku cricket teams edhuku?" then "Illa, idhukku pinnadi oru periya business strategy irukka?" |

**Conflict to flag:** the scripting playbook lists a "nambuveengala" dare opener as a fail for reels (`docs/claude_memory/nukeit-scripting-playbook.md`), but the user used "nambuveengala?" in the approved Sun TV long-form opening as a mid-opening turn, not as line 1. The skills should say: avoid it as line 1 of a reel; it is fine as a turn line inside a long-form opening.

### B9. Script rules (reels)

**The format the user settled on [SAID + OK]:** headings "Hook", then "Layer 1: <short name>" to "Layer N: <short name>", then "Payoff". The user's ask "add layers like this is so simple!" (line 2865) introduced layers; their own final version (line 3840) uses exactly Hook / Layer 1-4 / Payoff.

**How the user's taste moved (evidence: `drafts/Reel1_draft_history.md` word counts, spoken words only):**

| Step | User's ask (short) | Result |
|---|---|---|
| 1 | "write 100% matching script for first reel ... proper gaps easy for reasding zigzag patter" (line 2769) | Draft 1: 155 words, about 50 s |
| 2 | "add layers like this is so simple!" (line 2865) | Draft 2: 5 layers, 225 words, about 80-85 s |
| 3 | "make it crips info packed! ... make in their way only ... layers and packed no unessary details" (line 2989) | Draft 3: 141 words, about 45-50 s |
| 4 | User pastes own version: "im not satisfied! can you correct to make it clear" (line 3171) | Draft 4: clarity rewrite of Layer 4 onward |
| 5 | "so concert lam panniklam {take like this , this diection}" (line 3248) | Draft 5: Layer 4 in the user's direction |
| 6 | User pastes a new full version: "anlse and tell me ehat is msiing from nukes style" (line 3360) | Claude lists 10 gaps |
| 7 | "fix all" (line 3420) | All-fixes version, about 190 words, about 60 s: **NOT CHOSEN** |
| 8 | "ok with this without changing any thing make it in a PDF, only script highlight headings." (line 3840) | The user's own version plus only one line from the review (the 21 Nov reception news peg). FINAL |
| 9 | "remove that colour highlight" (line 3859), "prabha not host," (line 3871) | PDF fixed, speaker renamed |

**What the user kept in their final Reel 1 [OK], against Claude's 10-point checklist:**
- Kept: the guess ladder ("Anirudh dhaan!", "Rajini sir?", then "Anirudh oda mamanarku"), the second voice joining the reveal ("Mama!"), "Aana inga dhaan twist-eh.", the CSK ₹1 crore court proof, a family-joke reply ("adhan kaviya vaye kuduthutangaley !!!"), "So concert-lam pannikalaam", the contrast line "Recording Sun kitta irukkalaam. Aana stage-uh? Anirudh-ku sondham!", and a joke-chain payoff ending on Sai Abhyankar.
- Took from the review: only point 2, the news-peg line "November 21, Chennai-la Anirudh, Kaviya Maran reception."
- Did not take (on purpose, per `Reel1_review_notes.md`): follow ask, 100M views number, mason/house analogy, Layer 2 reorder, the named idea "master rights", value takeaway before jokes, share line, screen notes, the "recording" accuracy fix (still an open question to offer, not apply).
- Cut earlier (between drafts): Taylor Swift, Ilaiyaraaja, the "bigger game" layer, the "own label" line.

**What this means for the scripting skill [INFERRED, strong]:**
1. The user values **clarity of each line, humour that comes from the story's own characters (the family twist), and short layered reveals** above checklist completeness.
2. The playbook checklist is **a draft starting point and a review tool**, not a set of required items. The skill must say: suggest missing items in a "what's missing" list only when asked; never re-add what the user cut (CLAUDE.md section 3 says the same).
3. The user likes a **contrast line** that closes a layer ("Recording ... Aana stage-uh? ...").
4. The user likes **the hook's twist to pay off as a joke at the end** (mamanar, then Kaviya, then SRH, then Sai Abhyankar), a callback chain.
5. Length: the user's final is between Draft 3 (141 words) and the all-fixes (about 190). They rejected 225 as too long and asked for "crisp".

**Other script rules [SAID]:**
- **One unknown technical word as a curiosity anchor:** "AI-oda bill! {have any technical word so peoplr stick till end}" (line 3662). Reel 2 changed the reveal to "Inference!" with the meaning held back to Layer 2. Status: Reel 2 is a draft, not yet approved.
- **Speakers:** "prabha not host," (line 3871). Our scripts use Prabha and Swetha. NukeIt's own reels use Swetha and Prasanna (CLAUDE.md).
- **Text layout:** "proper gaps easy for reasding zigzag patter" (line 2769): blank lines between beats, one punchy line per row.
- **"Same like how nuke do"** (line 3543): every new script starts from the decoded memory/playbook.
- **The user has final say** and will rewrite; apply their text, fix only spelling and facts, say exactly what changed (CLAUDE.md section 3, from lines 2166-2206 and 3840).

**Evidence for the playbook items the user did keep (from `nukeit-scripting-playbook.md` and `docs/STATS.md`):**
- Scripts that say a guess out loud and kill it: median 143K views (6 scripts) vs 16.5K (other 47 unique scripts).
- Skits: median 33.5K vs 14.7K.
- Top reels: 1.7M (52 s, 133 words, skit) and 1.1M (47 s, 133 words, skit). Top-10 average length 46 s.
- Caveat stated in the playbook: same-script reposts can swing up to about 5x, so only 10x+ gaps are strong evidence.

### B10. Working style (process)

| # | Rule | Tag | Evidence |
|---|---|---|---|
| W1 | Analyse fully before acting | [SAID] | "Analyze properly, analyze and understand properly first, then start acting." (line 2096) |
| W2 | Iterate many times before showing | [SAID] | "do three to four iterations again and again" (line 695); "go 3 to 4 times again" (line 1567); now "do it for 5 times" (current request) |
| W3 | Use all the effort and credits | [SAID] | "You use all the credits, all the extra thing ... this should be the best work of yourself" (line 2320) |
| W4 | Restate the prompt, ask yourself questions | [SAID] | "think in multiple direction, ask you questions, reframe this prompt properly" (line 2670); "Understand the prompt and then give the answer" (line 2320) |
| W5 | Save decodes to memory for later steps | [SAID] | "put it in your memory, so that it will be helpful for me" (line 2670) |
| W6 | Strong reasoning, no misinterpretation | [SAID] | "That kind of reasoning should be very, very strong. It should not have any misinterpretation." (line 695) |
| W7 | Fallbacks: try once, then stop | [SAID] | "will go with option 3 and have fall back methods try once" (line 77) |
| W8 | Don't redo research when only compiling | [SAID] | "just pile up dont do any research again" (line 384) |
| W9 | Process docs must run on another laptop without failing | [SAID] | "if he give to claude code it should do without failing in his laptop" (line 409) |
| W10 | Treat a new account "like a 5-year-old baby" | [SAID] | "treat another account like a 5-year-old baby" (line 3952) |
| W11 | Everything to GitHub after every change, with chat copies | [SAID] | "Whenever I do the changes, you have to push it to Git, the chat copy and all other things" (line 4809) |
| W12 | One folder per channel | [SAID] | "I need all the strategies in a different folders. Things cool one, nuke one. And also when I give another channels also, that should be in a new new way" (line 4775) |
| W13 | Don't spend money without a yes | [SAID] | "right now I'm not going to spend" (line 5167); the user named "less than $5 for one run" as the ceiling if they ever do |
| W14 | Quality over speed for transcripts | [SAID] | "if it is giving the poor output, then no need. Then we'll go with the current model only" (line 5214) |

### B11. Things the user cut or rejected (do not bring back unasked)

1. "Pick any" line (V2).
2. "His / he" voice about the founder (V1).
3. Long reasoning, intros, big sections (F3, F4).
4. "How these were picked" section (F14).
5. Emoji / icon images in money-map boxes, and brand logos (F8).
6. Colour highlight in the script PDF (F17).
7. "Host" as a speaker label (B9).
8. Diwali omni-bus fares topic (T12).
9. Repeating Sun TV as it was (T6).
10. Claude's first openings ("kind of shit") and literal-sounding Tanglish (L3).
11. Claude's 225-word five-layer reel (too long; "crips").
12. Taylor Swift, Ilaiyaraaja, the "bigger game" layer and "own label" line in Reel 1.
13. Claude's all-fixes Reel 1 (9 of 10 review points).
14. UPI fee topic moved to reserves (Claude's choice; the user did not object).
15. Titles in the reels brief (TI2).
16. Em dashes and en dashes (F10).

### B12. Things the user always wants

1. Every source read in full, every word (T2, L4).
2. Checked numbers with sources, labelled as tracker / estimate / single source where true (N1, N2).
3. Why this, why now, why Tamil people will click, angle, flow (T11).
4. A visual system or money map that reads as a story chain (F7; approved format: 4-6 plain boxes, one number each).
5. A video flow that "connects dots": "this leads to this, that leads to that ... natural connection" (line 2005).
6. Data behind "why Tamil people will click", not assumptions (line 2005).
7. NOW / TIMELESS labels with posting windows (T5).
8. The strategy made obvious: "it should be evident, okay, this is the strategy behind it" (line 2005). The approved brief opens each "Why this topic" with "Strategy: ...".
9. Replication of the channel's exact style (openings, titles, words) (B7, B8, L1).
10. A "Careful" line with risks, in "we should" voice (V3).
11. Multiple passes, both directions, honest confidence (W2, V5).
12. Everything saved in GitHub (A1, W11).

---

## Part C. What "a perfect, replicable scripting document" means to the user

Pulled together from line 2670 (reel decode brief), line 4846 (Epaphra brief), the current request, and what the existing playbook did that the user then praised ("great using the decode you did!", line 2769).

**Must contain [SAID]:**
1. **The hook:** how each video starts, and the exact opening words.
2. **The body:** how the story proceeds, how curiosity is revealed "bit by bit", how each "knot" is opened and removed, how attention builds.
3. **The payoff:** what value lands.
4. **The ending and CTA:** how they close.
5. **The format:** hook, body, CTA, and the narrative inside the body.
6. **The "neck":** the one thing that makes the script work, even if the rest is not fully understood.
7. **Line-level detail:** "each and every line", "the exact words", "why this comes".
8. **Storytelling:** how the story is built, the angle, the structure.
9. **What makes a video hit** vs what does not.
10. **Things the user did not think to ask:** "even something which I am not told you".
11. **Replicable by the user alone:** "even if I want to replicate, I should be able to replicate".
12. **Better than the source:** "replicate that properly in our style, in a better style".

**What the user has already seen and accepted as the model [OK]:** `channels/nukeit/playbook/nukeit_scripting_playbook.md` (v2, about 11,200 words). Its sections: brief restated with 8 questions every decode must answer; core formula and beat map; worked examples with words-per-second; long-form equivalent; approved opening templates; hook library ranked by evidence; curiosity mechanics; narration and language; value and payoff; CTA library; formats; what fails with evidence; enhancement rules; a 24-point pre-shoot checklist; decode appendices; fact-check log; data caveats. A line-by-line decode grid: line, function, knots open, connector, viewer's silent thought, visual.

**What the new scripting skills should add to reach "perfect" [INFERRED]:**
- **A fill-in template** (blank Hook / Layer N / Payoff skeleton with word budgets and the user's zigzag spacing), so the user can write one without Claude.
- **At least one full worked example** per format, annotated line by line with the decode grid, using real transcript lines with [m:ss] timestamps (short quotes only).
- **The user's own taste rules from Part B9** (what they keep and cut), clearly separated from the channel's decoded rules, because they sometimes differ.
- **A "user has final say" rule** and a "what's missing" review mode that suggests but never forces.
- **Evidence beside every rule** (views, likes, comments, date) and an honest strength label (strong if 10x+, direction only if small groups), as the playbook does.
- **A self-check scorecard** the user can run on a draft.
- **Long-form and short-form kept apart** (T8).
- **Tanglish phrase bank** of the channel's real connectors and turn words, so "the sense of feel" is right (L1).

---

## Part D. What "research" means to the user (for the research skills)

**The questions the research skill must answer for any channel [SAID]:**
1. Which topics they pick, and the pillars they fall into.
2. When they post (date, weekday, time where available) and why then (news peg, festival, season, or timeless).
3. How they know a topic will work (the evidence trail: Shorts tested first, sequels to hits, trend timing).
4. Which angle they take on a topic, and why that angle.
5. What they avoid (topics that flopped, e.g. NukeIt debates).
6. The founder's mindset and mentality behind the choices.
7. Then: how WE pick new topics the same way (fresh topic, fresh angle, same style; no repeats; NOW plus timeless; different areas).

**The research method the user approved by accepting its outputs [OK]** (`channels/nukeit/playbook/topic_selection_method.md`): 4 rounds (long list from 3 parallel trend scans; score 1-5 on 8 tests; one pick per area with a NOW plus timeless mix; parallel skeptical fact-checks), and for reels a 23-agent run (4 scans, 4 ideation lenses giving 32 ideas, 3 judges, 11 fact-checkers; every idea came back "fix").

**Data the research skill can lean on per channel:**
- NukeIt: 13 long-form videos with views, likes, comments and dates; 154 Shorts (titles and views, no dates); 68 reels with posting times (`channels/nukeit/data/reel_post_times_ist.tsv`).
- Epaphra: 106 long-form videos classified, 41 case studies transcribed; 41 case studies range from 4:18 to 33:06 in length and from 9,317 to 486,051 views (median 178,318), dates 2024-10 to 2026-10 (`channels/epaphraa/README.md`, `data/longform_all_106_classified.tsv` has date, weekday, views, likes, comments).

---

## Part E. The Case Study Machine page: what it does well, and how to beat it

`channels/thinkschool/research_engine/Case_Study_Machine.html` (41 KB). The user's own Think School page; the task names it as the kind of page they like. **Note:** the user never discussed this page in any of the 3 chats (README: made outside them), so "what they like" here is inferred from the fact that they kept it and point to the Think School skills as the model.

### E1. Its structure (top to bottom)

1. **Hero:** an eyebrow line stating the evidence base ("Learnt from 199 case-study videos · 45 things checked in each"), a big title, a one-line lead ("First the research. Then the script. The main ideas only, in simple words."), and a 5-station pipeline strip: Topic, Research, Research box, Script, Video.
2. **Sticky pill nav:** Big picture / Part 1 Research / Part 2 Script / Cheat sheet.
3. **Big picture:** a "Say it in one line" box; 6 "What we found" stat cards (big number, bold label, one-line meaning: 1 template, 78% open with a number puzzle, 3-4 questions, 87% sponsor after questions, about 5 chapters, about 4 numbers a minute); 4 story-type cards each with share of videos (26%, 19%, 30%, 26%) and About / Feel / Ends with.
4. **Part 1 Research:** coloured part header with goal and "golden rule"; one-line summary; 8 numbered step cards (01-08), each with a prevalence chip ("59% of videos"); inline mini visuals: a "number puzzle" two-box contrast, a bar chart of example types, a source-trust pyramid (3 levels, what each level may be used for), "make big numbers easy to feel" panels (per day, X times, compare), and a "research box" stat grid (45-60 sourced facts, about 75 numbers, 7-10 dated events, 10-15 clips, 2 plus 2 examples, 3 lessons).
5. **Part 2 Script:** coloured header with input, output and word budget (18 min about 3,100 words at about 173 words a minute); one-line summary; a timeline "video map" with minute ticks; 8 step cards: cold open (older vs 2026 style side by side), hook (bar chart of hook types plus an example hook), questions mapped to chapters, sponsor and come-back line, chapter "stairs" (Open, Example, Real, Turn, Close), a tension curve with twists at 30, 50, 70 and 90 percent, the voice (with "Boring" vs "Our way" side by side), ending types bar chart and a fixed sign-off; "What the script writer gives you" stat grid (5 hooks, 3 titles, A then B scripts, 100% numbers traced).
6. **Cheat sheet:** one table comparing the 4 story types on 12 rows.
7. **Footer:** "How we found this" and "Our rules".

### E2. What it does well (match these)

1. **States the evidence base in the first line** and quantifies almost every claim as a share of videos.
2. **Two colour worlds** that never mix: blue for research ("the detective"), marigold for script ("the director"). The colour tells you where you are.
3. **"Say it in one line"** box at the top of every part: the 10-year-old summary first, detail after.
4. **Numbered steps** a person can follow in order.
5. **Pictures that explain a mechanism**, not decoration: the tension curve, the video map with ticks, the stairs, the trust pyramid, the contrast boxes.
6. **Side-by-side "boring vs our way"** and "older vs now" comparisons that teach by contrast.
7. **Honest labels:** "Shares are rounded", "These rupee figures are made-up examples to show the method".
8. **A concrete deliverable spec** at the end of each part (what the research box holds, what the script writer hands over).
9. **A cheat-sheet table** for quick lookup.
10. **Readable type and layout:** Atkinson Hyperlegible body (a high-legibility font), Bricolage Grotesque headings, JetBrains Mono for numbers; max width 1040 px; light and dark themes; a phone layout at 640 px that stacks columns.
11. **Plain words throughout**, matching the user's "easy to read" rule.

### E3. Where the new mission pages must beat it

1. **Tie patterns to performance.** It counts how often a pattern appears, but never says whether that pattern gets more views. The new pages must show views, likes, comments and dates beside each pattern (the playbook already does this for NukeIt: 143K vs 16.5K median for a killed guess).
2. **Add timing.** No posting-date, weekday or news-peg-to-upload-gap analysis. The user asked for "which date they are choosing" (line 4846).
3. **Add "what fails".** It has no flops section. NukeIt has clear flops (NEET 6,088; RTE 4,024 views).
4. **Use the channel's real lines.** It uses a made-up town ("Riverbend"). The new pages should quote short real Tanglish lines with [m:ss] timestamps.
5. **Separate evidence from inference** visibly (a tag or colour), which the user values (V5, V6).
6. **Fit the real video lengths.** It is built for 18 minutes. NukeIt long-forms run 4:28 to 8:22 apart from the 20:53 quiz (`docs/STATS.md`); NukeIt reels average 46 s (top 10); Epaphra case studies run 4:18 to 33:06.
7. **Tanglish voice and the channel's own words** (L1), not Indian English.
8. **No icons.** It uses lucide line icons in every header and card. The user rejected emoji icons as "looks so AI" (F8). Line icons are not emojis, but the safe reading of the rule is no icons; use numbers, colour and type instead. (Judgment call; see Part H.)
9. **No dashes.** It uses en dashes in number and time ranges (for example in the "3-4 questions" card and the "0:00 to 0:30" chips). The new pages must use hyphens.
10. **Self-contained.** It loads fonts and icons from the internet. The new pages should still read well if those fail (system font fallback; no icon dependency).
11. **A worked example** end to end: one real video decoded from topic choice to script lines.
12. **A "how WE use this" section** per channel, since the user's goal is replication.

### E4. Suggested section list for the mission pages [INFERRED, built from Parts A-E]

1. Hero: channel, evidence base (videos read, date of data pull), one-line strategy.
2. Big picture: "Say it in one line" plus 6 stat cards of what we found, each with its number.
3. The numbers: what hit and what flopped (views, likes, comments, dates).
4. Part 1 Research: content pillars; how topics are chosen; timing (dates, weekdays, news peg gaps); how they know it will work; angle patterns; what they avoid.
5. Part 2 Script: video map with timestamps; hook types with real lines; how knots open and close; narration and connector words; payoff types; CTA types; what makes a hit vs a miss.
6. One worked example decoded line by line.
7. Cheat sheet table.
8. How we replicate it: the rules we copy, the rules we improve.
9. Footer: how we found this, what is evidence vs judgment, data caveats.

---

## Part F. Rules from CLAUDE.md section 3 that the skills must carry over

These are already written in `CLAUDE.md` section 3 and `docs/claude_memory/nukeit-deliverable-preferences.md`. Every new skill should include them (or point to them) so a fresh Claude account follows them:
- We-voice, short points, 10-year-old English, short chat replies.
- Every number with a source link and a tracker / estimate / single-source tag; never rumours as fact.
- No em or en dashes, no emojis or icons in layouts.
- Precise names and dates; factual cinema references only.
- New page per deliverable type; same size when revising; render at desktop and phone width.
- When the user rewrites text: apply it, fix only spelling and facts, list changes.
- Never song lyrics; never buy calls; "not investment advice" where money is discussed.
- Big work: read everything, restate if unclear, independent angles, judges, skeptical fact-check, 3-4 rounds (now 5), evidence vs judgment, depth over speed. Small fixes: fast, change nothing else.
- Topics: NOW plus TIMELESS, labelled; each a different area; no repeats without a new angle; check the backlog and DO NOT PITCH list.
- Long-form brief card order: 2 titles, Why this topic ("Strategy:" first), Why now, Why Tamil people will click, The angle, Opening, Money map, Video flow, Numbers, Careful; end with "Also checked (backups)".
- Reels brief: topic, angle, why this, why now, story flow, checked numbers, careful line, NOW/TIMELESS tag, format. No titles, no money map. 2-3 pages.
- Scripts: Hook / Layer N / Payoff; one punchy line per row; zigzag; blank lines between beats; Prabha and Swetha; checklist is a start, the user has final say; approved scripts stay as written; PDFs headings only, no colour.
- Never delete audio, vocals or any media.

---

## Part G. Open conflicts and ambiguities (decide or ask)

1. **Voice on the Epaphra pages.** V1 ("we", never "his") came from pitch briefs read by the NukeIt founder. For a study of another channel, third person for Epaphra plus "we" for our takeaways reads most naturally. [Judgment]
2. **Icons on mission pages.** The Case Study Machine uses line icons; the user banned emoji icons in brief layouts. Safest: no icons. [Judgment]
3. **Checklist vs the user's taste.** The playbook checklist (24 points, 20+ to shoot) conflicts with the user's approved Reel 1 (skips most items). The scripting skills must present both: the channel's decoded rules, and the user's own preferences, with the user winning.
4. **"nambuveengala".** Listed as a reel line-1 fail in the playbook; used by the user inside the approved Sun TV long-form opening. Rule: not as reel line 1; allowed as a turn inside a long-form opening.
5. **Dropped opening words.** Still an open question to the user (`longform_openings_user_text.md`): restore the words the zigzag pass dropped?
6. **Reel 1 accuracy point and "Isai abhyankar".** Offer, don't apply (`Reel1_review_notes.md`).
7. **"Keep it only in GitHub ... Don't keep it in the cloud."** GitHub is itself cloud storage. Reading: keep the skills as repo files, not as claude.ai account skills or chat-only text. Publishing the mission pages as claude.ai artifacts would be "in the cloud" too; the user's past pattern (briefs published as artifacts AND saved in the repo) suggests the repo HTML is the source of truth and an artifact link is optional. [Judgment; confirm]
8. **"Two skills" vs "three documents for each".** The request first says "create two skills", then lists three documents per channel (HTML plus research skill plus scripting skill), then a seventh. Reading: 2 skills plus 1 HTML per channel, plus the strategist skill = 7.
9. **Strategist "creates skills using that HTML file, research skill, and script skill".** Reading: the strategist skill, given a new channel's transcripts, produces that channel's mission HTML, research skill and scripting skill, using the NukeIt and Epaphra outputs as templates.
10. **The strategist for any language.** The user's channels so far are all Tamil/Tanglish, but the strategist is "for any other channel". It should work in any language and keep the Tanglish rules as a channel-specific layer.

---

## Part H. Pre-delivery checklist for the 7 outputs (built from this file)

- [ ] Every transcript for the channel read in full; long and short form analysed separately.
- [ ] Five full passes done; what changed in each pass noted.
- [ ] Every performance claim cites views / likes / comments / date from the data files.
- [ ] Evidence and inference visibly separated.
- [ ] Short Tanglish quotes only (under 15 words), with [m:ss] timestamps; no [unclear] lines quoted; [?] numbers flagged.
- [ ] No song lyrics. No em or en dashes. No emojis or icons in layouts.
- [ ] Easy English, short points, "Say it in one line" summaries.
- [ ] Mission page covers: topics, pillars, timing / dates, how they know it works, angles, script structure, storytelling, what hits, what fails, worked example, cheat sheet, how we replicate.
- [ ] Research skill answers the 7 questions in Part D and carries the topic rules in B5.
- [ ] Scripting skill has the 12 items in Part C, a fill-in template, a worked example, the user's taste rules (B9), and the "user has final say" rule.
- [ ] Strategist skill: transcripts in, decode (about 70% of the effort) plus the 3 deliverables out, explained for a 10-year-old.
- [ ] Pages render at desktop and phone width.
- [ ] Everything saved as files in the GitHub repo, PROJECT_HISTORY entry added, chat copies refreshed, pushed.

# Epaphra forensics, group 3 (Layer 1 forensic read)

- **Channel:** Epaphra (@epaphraa), Tamil (Tanglish) explainers and case studies, 905K subscribers.
- **Videos (10):** ahGWxR7SPY4, 4Ix09pTY6BY, Q9Jw_QdRd5I, iYBzPI0sHx4, d0VGwJeFVwA, 206djWHGLlQ, g59y0PV86_0, 81FB1ni4CQ4, enjynopqx3w, rQ-E9ero8ZU.
- **Read in full:** every line of each Tanglish transcript (`channels/epaphraa/transcripts/longform_tanglish/<id>.txt`), plus each video's `description` and chapters in `data/video_meta.json`, plus the stage 1 cards (batches 01 to 09) and MASTER_DECODE section 7.10 to avoid repeating them.
- **Brief followed:** `docs/skill_build_log/01_forensics_brief.md`.
- **Written:** 4 Nov 2026.

## How to read this file

- **Tags:** E = evidence (a line, a count, a data-file number). I = inference (my reading). "(lead)" = an outside fact from my own knowledge, NOT web-checked in this layer; Layer 2 must verify it.
- **Quotes:** under 10 words, Tanglish kept exactly as in the transcript, with [m:ss]. Lines tagged `[unclear]` are never quoted (paraphrase only, marked "line unclear"). Numbers tagged `[?]` are uncertain.
- **Caption errors:** where a number or name looks misheard, I say "possible caption error", not "channel error".
- **Type labels in the source ledgers** (used for the batch counts): govt statistic, govt report, regulator, law, court/judgment, multilateral, academic paper, academic theory, book, consultancy report, company claim (includes sponsor claims), survey, news, documentary, interview, official statement, social media, own calculation, field visit/vox pop, own experiment, personal experience, own check, none. "(implied)" = no source was said; the label is the kind of source the claim must come from.
- **Tiers:** 1 primary (the body that made the number), 2 reliable secondary, 3 weak or unnamed or self-claim.
- **Short ids used in the summary:** ahGW = ahGWxR7SPY4 (Business in TN), 4Ix0 = 4Ix09pTY6BY (Chess), Q9Jw = Q9Jw_QdRd5I (Tiredness), iYBz = iYBzPI0sHx4 (Leader), d0VG = d0VGwJeFVwA (Rape psychology), 206d = 206djWHGLlQ (Credit cards), g59y = g59y0PV86_0 (CTC), 81FB = 81FB1ni4CQ4 (No real friends), enjy = enjynopqx3w (Dunning-Kruger), rQ-E = rQ-E9ero8ZU (Social media).

## Data quality of the 10 transcripts (E, counted in this read)

| id | lines | `[unclear]` lines | share | `[?]` tags | note |
|---|---|---|---|---|---|
| ahGWxR7SPY4 | 342 | 29 | 8% | 20 | Ambattur interviews and [20:02]-[20:12] garbled |
| 4Ix09pTY6BY | 237 | 42 | 17% | 30 | parents' and players' Tamil interviews garbled ([1:19]-[1:34], [10:55]-[11:47], [15:08]-[15:25]) |
| Q9Jw_QdRd5I | 190 | 2 | 1% | 9 | clean |
| iYBzPI0sHx4 | 198 | 32 | 16% | 17 | school-experiment speeches garbled ([1:28]-[2:20]) |
| d0VGwJeFVwA | 291 | 16 | 5% | 9 | Hindi offender clips garbled ([11:41]-[11:51], [12:10]-[12:27]) |
| 206djWHGLlQ | 528 | 11 | 2% | 44 | clean; many `[?]` on small words |
| g59y0PV86_0 | 225 | 0 | 0% | 16 | clean |
| 81FB1ni4CQ4 | 281 | 9 | 3% | 10 | one loop line at [4:51] |
| enjynopqx3w | 167 | 19 | 11% | 5 | long garbled Tamil stretches [2:17]-[4:06], [9:24]-[9:41] |
| rQ-E9ero8ZU | 184 | 47 | 25% | 18 | opening scene, mirror-neuron chapter and close garbled |

---

### 1. Reality of Doing Business in Tamil Nadu (ahGWxR7SPY4, 2026-05-20, 21:50, 213,831 views)

Likes 6,811, comments 450. Sponsor: DOT School of Design. Description links: dotsod.in (UTM "Epa phra Ad leads"), instagram.com/dotschoolofdesign, and "Harish Linkedin profile: linkedin.com/in/harishvenkatesh" (the branding expert). No other sources in the description.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:00]-[0:08] | PM asked people not to buy gold (clip line unclear; restated at [0:08]) | "Prime Minister ... solraanga" | official statement | NAMED (no date) | PM's speech video, PIB release (pib.gov.in), PMO YouTube; "a few days ago" = early or mid May 2026 (lead) | 1 |
| [0:14] | buying gold makes the country weak | hearsay suffix "irukkuthaamaa" | official statement | VAGUE | same speech; trade deficit data from Ministry of Commerce | 1 |
| [0:17] | gold, oil, electronics are imported | none | govt statistic (implied) | NONE | Export Import Data Bank, tradestat.commerce.gov.in; DGCI&S | 1 |
| [0:36], [3:40] | TN makes 8,000 distinct products, pump to microchips | none | govt report (implied) | NONE | Guidance Tamil Nadu / TN Industries Dept policy note (lead) | 1 |
| [0:59] | the expert built 270+ global brands | the expert, implied | interview | NAMED (description: Harish Venkatesh) | interview; LinkedIn profile from description | 3 (self-claim) |
| [1:04]-[1:10], [13:34] | a week with about 15 students and professors of a design school | sponsor | field visit/vox pop | NAMED (DOT School) | sponsor campus; dotsod.in (from description) | 3 (sponsor) |
| [1:27] | Rajaraja Chozhan's feat 1,000 years ago (line cut at [2:00]) | none | govt report (implied) | NONE | Brihadisvara Temple, UNESCO Great Living Chola Temples (whc.unesco.org/en/list/250) | 1 |
| [2:03]-[2:09] | Keezhadi had an underground water system 2,300 years ago ("300 BC") | none | govt report (implied) | NONE | TN State Dept of Archaeology Keeladi reports (tnarch.gov.in); ASI excavation reports | 1 |
| [2:14]-[2:16] | elsewhere people lived in caves, searched for fire | none | none | NONE | no source exists (rhetorical contrast) | 3 |
| [2:20]-[2:39] | toys, pottery, shells, bangles, pendants found | none | govt report (implied) | NONE | Keeladi excavation reports, Keeladi site museum | 1 |
| [3:16]-[3:21] | Prada, Armani, Dior borrow Indian designs | none | news (implied) | NONE | lead: Prada Kolhapuri sandal row (June 2025) coverage, Reuters, The Hindu | 2 |
| [3:26] | TN GSDP grows 11.19% | none | govt statistic (implied) | NONE | MoSPI state-wise GSDP (mospi.gov.in); TN Dept of Economics and Statistics | 1 |
| [3:34] | TN is the fastest-growing economy in India | none | govt statistic (implied) | NONE | same MoSPI state table; TN govt press release | 1 |
| [3:36] | 39,000 factories in TN | none | govt statistic (implied) | NONE | Annual Survey of Industries, MoSPI (state-wise factories) | 1 |
| [3:46]-[3:50] | Ambattur: 1,000+ established companies | on location | field visit/vox pop | NONE | own visit; Ambattur Industrial Estate association AIEMA / TANSIDCO (lead) | 3 |
| [3:54]-[5:24] | manufacturers say branding is not worth it (mostly unclear) | on-location interviews | field visit/vox pop | NONE | own footage | 3 |
| [6:43]-[6:47] | moringa powder costs ₹300-400 per 100 g on Amazon | own check | own check | NAMED (Amazon) | amazon.in listings | 2 |
| [6:51]-[6:56] | China and US firms buy Karur powder, package and sell it abroad | none | none | NONE | lead: APEDA export data (apeda.gov.in), DGCI&S HS 1211 / 0709 | 3 |
| [7:01]-[7:08] | Dindigul lock, Thanjavur doll, Kanchipuram saree branded only inside India | none | govt report (implied) | NONE | GI Registry, ipindia.gov.in (GI journal) | 1 |
| [7:22] | "US" came for our resources, now takes IP | none | none | NONE | no source; colonial extraction was British (East India Company) | 3 |
| [7:29]-[7:39] | IP = patent, trademark, copyright | none | law (implied) | NONE | Office of the CGPDTM, ipindia.gov.in | 1 |
| [7:47]-[8:24] | NY "Old Madras Textile Company or something like that" sells a Murugan Om shirt at $1,100 [?] (₹90,000) | own observation | personal experience | VAGUE (hedged name) | the brand's own website (lead) | 3 |
| [8:53]-[9:07] | interviewee's Soliga tribal furniture with A3 Global NGO sells abroad, few Indians buy | interviewee | interview | NAMED (NGO) | interviewee; NGO site (lead) | 3 |
| [9:36]-[9:45] | only 2-3 South Indian brands sell snacks pan-India | "a research done by a brand" | company claim | VAGUE | private study, unnamed | 3 |
| [10:29] | Unilever has 50, 60, maybe 100 brands | none | company claim (implied) | NONE | Unilever Annual Report (unilever.com/investors); HUL annual report | 1 |
| [10:48] | "brand equal to relationship in time" | interviewee, implied | interview | NONE | interviewee | 3 |
| [11:07]-[11:11] | Seth Godin: make for everyone, make for no one | "Seth Godin ... solliyiruppaar" | book | NAMED | Seth Godin, This Is Marketing (2018) (lead for wording) | 2 |
| [11:36]-[12:19] | designer's research method: watch use, visit stores, interviews, secondary research | interviewee | interview | NONE | interviewee | 3 |
| [13:43]-[14:07] | DOT: 4 majors; 2 students at India Skills; one selected for WorldSkills Shanghai | sponsor | company claim | NAMED | sponsor; worldskills.org; India Skills results, Skill India / NSDC | 3 |
| [15:00] | "Ambani: product is king, distribution is god" | Ambani | official statement | NAMED (no date, no venue) | no known source (lead: likely misattributed) | 3 |
| [15:42]-[15:52] | Good Day ₹9,000 crore, NutriChoice ₹5,000 crore, Hide & Seek ₹4,000 crore segments | none | company claim (implied) | NONE | Britannia annual report (britannia.co.in); Parle is private; market research (lead) | 3 |
| [18:05] | Coca-Cola bottle recognised from one broken piece | none | company claim (implied) | NONE | Coca-Cola Company history, contour bottle brief of 1915 (coca-colacompany.com) | 1 |
| [19:46] | brand archetypes theory | "solvaanga" | academic theory | VAGUE | Mark and Pearson, The Hero and the Outlaw (2001), from Jung (lead) | 2 |
| [19:53]-[19:58] | Red Bull is an adventure brand | none | none | NONE | Red Bull marketing record (lead) | 2 |
| [20:14] | brand character = one word (asked Harish) | Harish | interview | NAMED | interview | 3 |
| [20:41]-[20:48] | Murugan Idli, Naturals, Saravana Stores own one word | none | none | NONE | own judgment | 3 |

**B. Unsourced load-bearing numbers**
- Hook: 8,000 products [0:36] (repeated [3:40]). No source, no year.
- Spine: 11.19% growth and "fastest growing" [3:26]-[3:34]; 39,000 factories [3:36]. No year, no real vs nominal, no body named.
- Outrage pair: ₹300-400 moringa [6:47]; ₹200 vs $1,100 [?] shirt [8:22]-[8:24].
- Masterclass: ₹9,000 / 5,000 / 4,000 crore biscuit segments [15:44]-[15:52].
- Pride: Keezhadi "2300 years" [2:03].

**C. Research moves**
- News peg as a doorway (PM clip), then agree-then-twist toward Tamil Nadu.
- Expert interview (branding expert with 270+ brands; asked again at [20:14]).
- Sponsor campus as a research site: "almost 15 students and professors-a neril paathu" [13:34].
- Field visit with vox pops (Ambattur, [3:46]).
- Marketplace price check (Amazon moringa, [6:43]) and a foreign brand found online (NY shirt).
- State statistics lifted from news (GSDP, factories, products).
- Heritage from archaeology and temple history (Keezhadi, Chola).
- GI product roll call (Dindigul, Thanjavur, Kanchipuram).
- Book frameworks (Seth Godin, archetypes, positioning, segmentation).
- Hypothetical factory with market sizes (biscuits).
- **Anchor document:** none. The anchor is the interviews.

**D. Research path reconstruction (I)**
1. Peg: watch the PM's gold appeal (news video, PIB).
2. Query "India imports gold oil electronics" (trade news).
3. Query "Tamil Nadu fastest growing state GSDP" (news on MoSPI release).
4. Query "Tamil Nadu number of factories / products manufactured" (ASI, Guidance TN).
5. Heritage: Keezhadi findings (TN Archaeology, news, Wikipedia).
6. Theft examples: "luxury brands copy Indian designs" (fashion news); "Om symbol shirt brand New York" (brand site).
7. Price checks on Amazon; export claim about Karur moringa.
8. Book interviews: branding expert (Harish), sponsor faculty and students, Ambattur manufacturers.
9. Frameworks: Seth Godin, positioning, archetypes, Coca-Cola bottle story (marketing blogs and books).
10. Biscuit market sizes (news or market reports, unclear which).
11. Local brand roll call for the payoff.

**E. Suspect claims**
1. **(TOP)** [2:03]-[2:18] "Keezhadi-la 2300 years ago" plus "people were in caves, searching for fire". Why: around 300 BC other regions had the Mauryan state, Greek cities and Qin China, so the contrast is false; the date may also be outdated (the 2019 TN Archaeology report dated layers to about the 6th century BCE, lead). Type: false comparison + outdated date. Check: query "Keeladi report 2019 carbon dating"; TN State Dept of Archaeology report (tnarch.gov.in).
2. **(TOP)** [3:26]-[3:34] "11.19% grow aaguthu" and "fastest growing economy". Why: no year, no real vs nominal, no body; growth ranks change each year. Type: missing date and definition. Check: MoSPI state-wise GSDP at constant prices, latest year; TN Economic Survey.
3. **(TOP)** [15:00] "Ambani onnu solvaare, product is king, distribution is god". Why: no known Ambani source; the common line is "content is king, distribution is queen" (lead). Type: misattributed quote. Check: exact-quote search; Reliance AGM speech archive (ril.com).
4. [15:42]-[15:52] biscuit "segments" sized ₹9,000 / 5,000 / 4,000 crore. Why: unsourced; brand sales and segment size are mixed; Hide & Seek is Parle's, Good Day and NutriChoice are Britannia's (fine as a hypothetical, but the money needs a source). Type: unsourced estimate + mixed definitions. Check: Britannia annual report FY25; industry reports.
5. [10:29] "Unilever-ku 50 brand-u ... 100 brand-u kooda irukkalaam". Why: Unilever reports about 400 brands (lead). Type: vague, understated number. Check: Unilever Annual Report and Accounts.
6. [7:22] "US-la irunthu munnaadi ... resource ellaam edukka vanthaanga". Why: the extractor was Britain. Type: misattribution (possible slip for "the West").
7. [8:24] "$1,100 [?] ... ₹90,000". Why: `[?]` on the dollar figure; the brand name is hedged ("or something like that"). Type: possible caption error + hedged source. Check: the brand's site.
8. [6:51]-[6:56] foreign firms package Karur moringa. Why: no evidence given. Type: unsourced claim. Check: APEDA moringa export data; exporter lists.
9. [18:05] "he broke the glass and gave one part". Why: the 1915 design brief asked for a bottle recognisable even when broken; told here as an experiment. Type: stretched anecdote. Check: Coca-Cola company history page.
10. [0:08] "inime gold-e vaangakoodaathu" (must not buy). Why: an appeal reported as a rule; the clip itself is unclear. Type: stretched quote. Check: PIB text of the speech.

**F. Story bank**
- **Real incidents and scenes**
  - PM's gold appeal, 0%: hook doorway.
  - Rajaraja Chozhan's temple feat, 7%: pride.
  - Keezhadi water system and artefacts, 9-12%: pride, proof of design skill.
  - Ambattur visit, 17-24%: field proof (manufacturers fear branding).
  - Karur moringa on Amazon, 31%: outrage proof.
  - NY shirt with the Murugan Om symbol, 36-38%: outrage plus humour.
  - Soliga tribal furniture known abroad, not at home, 41%: proof.
  - North Indian snacks on our plates, 44-46%: market gap.
  - DOT students to WorldSkills Shanghai, 62-64%: sponsor proof.
  - Coca-Cola broken bottle, 83%: what branding is.
  - Red Bull, 91%: archetype.
  - Saravana Stores as "our oor Amazon", 95%: local payoff.
- **Analogies**
  - iPhone price = paying for Apple's IP, not glass and silicon [7:39]-[7:47] -> value of IP. Exact.
  - "Oru designer-na oru ninja maathiri" [11:13] -> quiet user research. Loose.
  - One biscuit unit can make Good Day, Hide & Seek [?], NutriChoice from almost the same dough [15:07]-[16:00] -> segmentation decides revenue. Exact as logic (brands are from two firms).
  - Good Day as "a better Parle-G" [15:21] -> positioning tier. Exact.
  - "it is our oor Amazon" [20:48] -> a brand owns one word. Exact.
  - A Tamil symbol looks "foreign" to foreigners; English lettering looks "foreign" to us [8:37]-[8:53] -> perception mirror. Exact.
- **Worked examples**
  - Own biscuit factory picks a segment: ₹9,000 vs 5,000 vs 4,000 crore -> the segment changes the top line.
  - Shoes: work wear, commute, collectables [11:26]-[11:36] -> user segments from field research.
  - Water-resistant vs "use in the sun" product perception [18:40]-[19:13] -> brand = the gap between our feeling and the customer's.
- **Twists and knots**
  - "aana inga oru twist irukku" [0:28] opens "why don't we brand what we make"; closes across [6:30]-[10:11].
  - "Made in Tiruppur ... paathittomaa" [0:51] opens; closes at the payoff "It's time they knew our name" [21:46].
  - Belief flip: branding is gambling [10:19] -> "Appadithaan naanum ninaithen" [10:25] -> "Aanaal athu unmai illa" [10:28].
  - "Aanaal unmaiyil branding-na enna?" [17:29] opens; closes [19:26].
- **Emotion and humour:** "dei ithu engoorla irunthu ₹200-ku kidaikkumda" [8:22] (laugh plus anger); pride at Keezhadi; non-blame close "namma fail aayittom ... ennoda intent illa" [21:08].

**G. Language bank**
- "And he is right" [0:17] (agree before the twist)
- "Sari ppa athaikooda vidungal" [0:22] (let that go)
- "aana inga oru twist irukku" [0:28]
- "internet-la mattum theduratha thaandi" [0:57] (effort credential)
- "So, let's get right into the system." [1:25]
- "Naan innoru thadava kooda solren" [2:08] (repeat for emphasis)
- "So naan enna point solla varen appadinna" [2:45]
- "Aanaalum naam yen perusaa brands pannala" [3:44]
- "but are we doing it globally" [7:10]
- "dei ithu engoorla irunthu ₹200-ku kidaikkumda" [8:22]
- "Sari ivlo pesittom" [10:13] (chapter turn)
- "Appadithaan naanum ninaithen" [10:25] / "Aanaal athu unmai illa" [10:28]
- "Intha oru vishayathai therinthukollungal" [12:30] (teacher cue)
- "it's not a fancy thing it's a bare minimum" [13:28]
- "Now back to the video." [14:10] (sponsor exit)
- "Aanaal unmaiyil branding-na enna?" [17:29]
- "Athai migavum simple-aaga muraiyaaga solgiren" [18:38]
- "it is our oor Amazon" [20:48]
- "athai solrathukku naanum yaarum kidaiyaathu" [21:13] (humility)
- "It's time they knew our name" [21:46]
- Hedges: "or something like that ninaikkuren" [7:47]; "100 brand-u kooda irukkalaam" [10:29]; "-aam" hearsay "weak aagittae irukkuthaamaa" [0:14].

**H. What a copycat would miss:** the opener agrees with the national news first, then turns it into a Tamil pride question inside 20 s; and the sponsor is cast as a research site, so the ad reads as evidence. The outrage price pair (₹200 here vs ₹90,000 there) is a number the viewer feels.

**I. Loophole and fix:** the economic spine (8,000 products, 39,000 factories, 11.19%, biscuit segment sizes) is unsourced, the heritage contrast is inflated, and the second half is generic marketing theory from an interviewee. **Rule:** every pride number carries year, definition and primary body (MoSPI, ASI, TN Archaeology); no "while others lived in caves" contrasts; a quote from a famous person is traced to a dated primary source or dropped.

---

### 2. How India Became a Chess Superpower (ft. Gukesh & Goofygen) (4Ix09pTY6BY, 2026-05-15, 15:58, 315,785 views)

Likes 7,914, comments 213. No sponsor. Description: no sources (says "over 94" GMs). Format: mini documentary with interviews.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:00] | in 1954 scientists said a sub-4-minute miler would die | "periya scientists ellaam ... sonnaanga" | none | VAGUE | no primary source (popular legend) | 3 |
| [0:07] | Bannister, a medical student, ran 3:59 | none | news (implied) | NONE | 6 May 1954, Iffley Road, 3:59.4; World Athletics records | 1 |
| [0:14] | another runner broke it 46 days later | none | news (implied) | NONE | John Landy, Turku, 21 June 1954 (lead) | 1 |
| [0:17] | 2,000+ people have broken it since | none | none | NONE | Track and Field News sub-4 register (lead) | 2 |
| [0:28] | "Bannister Effect" | "endru solvaargal" | academic theory | VAGUE | pop psychology term, no paper | 3 |
| [0:33] | chess began in India; no GM until 1987 [?] | none | book (implied) | NONE | chess history (chaturanga); FIDE title records (Anand GM 1988) | 2 |
| [0:39] | 94 Indian GMs, 35+ from TN, as of filming | none | regulator (implied) | NONE | FIDE ratings database (ratings.fide.com, federation IND, title GM); AICF (aicf.in) | 1 |
| [0:46] | Olympiad gold, a world champion | none | regulator (implied) | NONE | FIDE results: Budapest Olympiad 2024; World Championship Dec 2024 | 1 |
| [0:50] | 2025: 4 of the top 15 are Indian | none | regulator (implied) | NONE | FIDE standard rating list, top 100 | 1 |
| [0:56]-[1:06] | interviewed 4 generations, under-10 champion to world champion | own reporting | interview | NAMED (players in title) | own footage | 1 |
| [1:54] | Sarvagya, 3.5 years, youngest rated player (2025) | none | news (implied) | NONE | FIDE rating profile; news (lead: Sarvagya Singh Kushwaha) | 2 |
| [2:11] | Manuel Aaron opened Tal Chess Academy in Chennai; Anand joined | none | news (implied) | NONE | Tal Chess Club history features (The Hindu) (lead) | 2 |
| [2:20] | Anand, India's first GM at 18 | none | regulator (implied) | NONE | FIDE title record, 1988 | 1 |
| [2:25] | world champion at 30 [?] | none | regulator (implied) | NONE | FIDE World Championship, Dec 2000 | 1 |
| [2:28] | Anand: first sportsperson with Padma Vibhushan, before Sachin | none | govt report (implied) | NONE | Padma Awards list (padmaawards.gov.in), 2007 | 1 |
| [2:33] | nickname "Lightning Kid" | none | news (implied) | NONE | press archives | 2 |
| [2:40]-[2:55] | a young player wanted to meet Anand (partly re-transcribed) | interview | interview | NAMED (implied player) | own footage | 1 |
| [3:12]-[3:19] | FIDE gives titles, like the ICC in cricket | none | regulator | NAMED (FIDE) | fide.com | 1 |
| [3:28] | Arpad Elo, 1960s, Elo rating | none | book (implied) | NAMED (Elo) | FIDE rating regulations; USCF history | 2 |
| [4:36]-[4:45] | IM at 2400, GM at 2500, plus norms | "FIDE-oda handbook" | regulator | NAMED | FIDE Handbook, Title Regulations (handbook.fide.com) | 1 |
| [4:54]-[5:04] | norm conditions: foreign events, titled players, 2600 performance, "any 3" | "FIDE-oda handbook" | regulator | NAMED | same | 1 (said loosely) |
| [5:26]-[5:43] | Harikrishnan took 7 years; 2022 final-round draws vs a 2600 player | interview | interview | NAMED | own footage; FIDE profile | 1 |
| [6:35]-[6:42] | 3-6 lakhs per foreign tournament; doubles with a parent | interview, implied | interview | NONE | own footage | 3 |
| [6:49]-[6:53] | Sarvanika's mother: a board cost ₹230, they thought of making one | interview | interview | NAMED | own footage | 1 |
| [7:25] | IM coach about ₹6,000 an hour (line unclear) | interview | interview | NONE | line unclear, do not use | 3 |
| [7:58]-[8:04] | mother carries induction stove and rice in a suitcase (siblings) | "ellaarum ivargal siblings endru" | news (implied) | VAGUE | press profiles of Praggnanandhaa and Vaishali's mother (lead) | 2 |
| [8:05] | parent ran a tuition centre (5 to 300-350 students, 12 years), quit for the child | interview | interview | NONE | own footage | 1 |
| [9:10]-[10:17] | mother's account of a lost winning game | interview | interview | NONE | own footage | 1 |
| [10:25]-[10:29] | 1988: Anand buys a 20MB laptop | none | book (implied) | NONE | lead: Anand, Mind Master (2019) | 2 |
| [10:40]-[10:44] | within ten years Deep Blue beat Kasparov | none | news (implied) | NONE | IBM history, 1997 | 1 |
| [10:50] | Sethuraman got that access at age 10 | interview, implied | interview | NONE | own footage | 1 |
| [11:52] | ChessBase India videos, Chess.com: a boy in Tirunelveli [?] can play Russians | none | social media | NAMED | chessbase.in, chess.com | 2 |
| [12:05]-[12:17] | Samay Raina livestreamed chess to lakhs | none | social media | NAMED | his YouTube streams (2020); news | 2 |
| [12:19]-[13:43] | Goofygen's chess revolution; kids on a cycle back seat; a parent's story | interview | interview | NAMED (title) | own footage | 1 |
| [14:06] | Chennai hosted the 2022 Chess Olympiad | none | regulator (implied) | NONE | FIDE, 44th Olympiad, Mamallapuram | 1 |
| [14:11] | government making chess compulsory in schools [?] | none | govt report (implied) | NONE | TN School Education Dept orders (lead) | 1 |
| [14:15] | 200+ chess academies in TN (Velammal, Jawahar Vidyalaya) | none | none | NONE | lead: TN State Chess Association | 3 |
| [14:31]-[15:06] | Gukesh on why he keeps pushing after the title | interview | interview | NAMED | own footage | 1 |
| [15:48]-[15:50] | king and pawn go back in the same box | none | none | NONE | old proverb (lead: Italian) | 3 |

**B. Unsourced load-bearing numbers**
- Hook pride number: 94 GMs, 35+ from TN [0:39]. No date beyond "intha video pannumpothu", no source.
- Opening frame: 2,000+ sub-4 milers [0:17].
- 4 of the top 15 in 2025 [0:50].
- Cost: 3-6 lakhs per tournament [6:41] (testimony, fine as testimony).
- System: 200+ academies [14:15].

**C. Research moves**
- Primary interviews across four generations (under-10 champion and her mother, an IM/GM who waited 7 years, Sethuraman, Gukesh, Goofygen).
- Parent testimony on money and sacrifice.
- Regulator document: FIDE handbook (titles, norms).
- Records: FIDE lists, Padma list.
- History timeline: Bannister, Elo, Anand, Deep Blue.
- Platform history: ChessBase India, Chess.com, Samay Raina.
- Creator collaboration (Goofygen) in the title.
- **Anchor document:** FIDE handbook (only document named).

**D. Research path reconstruction (I)**
1. Frame: search "Bannister effect" (pop psychology articles).
2. Record facts: sub-4 mile list (Track and Field News, Wikipedia).
3. Count GMs: FIDE database or news "India's Nth Grandmaster".
4. TN share: news lists of TN Grandmasters.
5. Top-15 check: FIDE rating list.
6. History: Anand, Tal Chess Club, Manuel Aaron (The Hindu features, Wikipedia).
7. Rules: FIDE handbook title regulations.
8. Book interviews: U-10 family, IM/GM players, Gukesh, Goofygen.
9. Ask families for costs (visa, travel, coach rates).
10. Tech turn: Deep Blue, ChessBase, Chess.com, Samay Raina (news).
11. System: Olympiad 2022, school programme, academies (TN govt news).

**E. Suspect claims**
1. **(TOP)** [0:00] "avan uyiroda irukkamaattaan-nu sonnaanga". Why: a popular myth; there is little evidence experts said a sub-4 mile would kill (lead). Type: legend as fact. Check: Bannister's memoir "The Four-Minute Mile"; sports-history myth checks.
2. **(TOP)** [0:39] "94 Grandmasters ... more than 35 ... Tamil Naattilirunthu". Why: a fast-moving count with no date or source; TN share depends on birth state vs current state. Type: missing date and source. Check: FIDE database (IND, GM) on the publish date; AICF GM list.
3. **(TOP)** [5:04] "ethaachu 3 condition neenga achieve pannanum". Why: GM needs 3 GM norms (each a qualifying tournament performance) plus a 2500 rating, not "any 3 conditions from a list". Type: mixed definition. Check: FIDE Title Regulations (handbook.fide.com).
4. [14:11] chess "compulsory" in schools [?]. Why: likely a programme or competition after the 2022 Olympiad, not a compulsory subject; line is re-transcribed. Type: stretch or caption error. Check: TN School Education Dept orders 2022-2026.
5. [0:17] "2000 perukku mela". Why: the register count may be lower or higher on the date (lead). Type: rounded or outdated. Check: Track and Field News sub-4 list.
6. [2:25] world champion at "30 [?]". Why: Anand won the FIDE title in Dec 2000 aged 31 (born Dec 1969, lead). Type: possible caption error.
7. [10:25]-[10:29] "1988 ... 20MB space laptop". Why: a vivid detail with no source; year may be off. Type: unverified detail. Check: Anand, Mind Master; his interviews.
8. [0:33] "chess ... India-la origin-aagi". Why: widely held but debated by historians. Type: debated claim as fact. Check: Murray, A History of Chess; Britannica.

**F. Story bank**
- **Real incidents and scenes**
  - Bannister 1954 and the runner 46 days later, 0-2%: hook, an "effect" as a law.
  - Anand at Tal Chess Club, first GM, Padma Vibhushan, 14-16%: origin.
  - Young player asks mother when they can meet Anand, 17%: emotion.
  - Harikrishnan's 7 years and the 2022 final-round draws, 34-36%: struggle.
  - A ₹230 board the family thought of making themselves, 43%: sacrifice.
  - Mother's suitcase with an induction stove and rice, 50%: sacrifice.
  - Parent closes a 12-year tuition centre, 51-55%: sacrifice.
  - The lost winning game, crying child, fever next day, 57-64%: emotional peak.
  - Anand's 20MB laptop, Deep Blue 1997, 65-68%: tech turn.
  - Samay Raina streams, 76%: culture shift.
  - Goofygen: kids playing on a cycle back seat; a parent "tortured" by his videos, 77-86%: humour, reach.
  - 2022 Olympiad in Chennai, 88%: system.
  - Gukesh on "what's next", 91-95%: payoff.
- **Analogies**
  - Children learn the board like a mother tongue [1:36] -> early pattern learning. Good.
  - FIDE is like the ICC [3:12]-[3:19] -> governing body. Leaky: the ICC does not award player titles.
  - Title rules as a checklist with boxes [4:36]-[5:11] -> norms. Good.
  - "more than 64 squares", king and pawn in the same box [15:45]-[15:50] -> life. Proverb.
- **Worked examples:** a 1500-rated player gains little from a 1500 opponent, must beat 1800-2000 [3:36]; "imagine" an 18-year-old IM waiting 1, 3, 5 years [5:13]-[5:26].
- **Twists and knots**
  - "angathaan kathaiye aarambikkuthu" [0:13] opens; closes at [2:05] (Anand is "many times stronger" than the Bannister effect).
  - "How did this all happen?" [0:54] opens; closes [14:06]-[14:19] (the system).
  - "dark realities that they don't share" [1:08] opens; closes [5:14]-[10:17].
  - Gukesh question [14:31]-[14:41] ("the answer changed everything") opens; closes [15:06].
- **Emotion and humour:** the hallway-crying account is the peak; "back to square one" [9:08]; the parent pestered into chess by his child (humour).

**G. Language bank**
- "and angathaan kathaiye aarambikkuthu" [0:13]
- "ithellaaththukkume kaaranam ore oru aal" [0:22]
- "ithuthaan Bannister Effect endru solvaargal." [0:28]
- "How did this all happen?" [0:54]
- "But I also learned about the dark realities" [1:08]
- "Let's see how it goes." [1:18]
- "In fact, 2025-la Sarvagya appadingra oru paiyan" [1:54]
- "aanaal intha Grandmaster appadiyendraal yaar?" [3:11]
- "ithu simple-aaga sollavendum appadindraal" [3:12]
- "ithu naan clear explain pannuren" [3:36]
- "athai innum simple-aa sollavendum appadinnaa" [4:51]
- "So, imagine neenga 18 vayasula International Master" [5:13]
- "7 years of constant battle." [5:30]
- "unmaiyil intha vishayangalai ellaarum seyya mudiyaathu." [6:47]
- "back to square one." [9:08]
- "intha oru vishayaththai namma ignore-ey panna mudiyaathu" [11:52]
- "atharku enakku kidaiththa answer ellaame maatriththathu." [14:41]
- "ithellaame oru tools thaan" [15:30]
- "more than 64 squares" [15:45]
- "so it's very very close to life" [15:52]

**H. What a copycat would miss:** the numbers are few; the power is filmed family sacrifice in the parents' own words, ordered from cost (₹230 board) to heartbreak (the lost game) before the tech turn. A universal "effect" makes a local story feel like a law.

**I. Loophole and fix:** the hook rests on a legend and the pride number has no date or source; the norm rules are paraphrased loosely. **Rule:** never open on a legend without checking it; every live count ("N Grandmasters") carries "as of <date>, source FIDE/AICF"; regulator rules are paraphrased from the current handbook section.

---

### 3. Tiredness Is a Lie (Here's the Truth) | Tamil (Q9Jw_QdRd5I, 2026-05-01, 8:23, 391,297 views)

Likes 13,832, comments 239. Sponsor: Zoho Workplace (description link only). Description: no sources. MASTER_DECODE section 12 already has a full beat map; this card adds only the new layer.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:00] | 8 billion people | none | multilateral (implied) | NONE | UN DESA World Population Prospects (population.un.org) | 1 |
| [0:53]-[1:25] | tiredness is an emotion that guards energy (runner's end spurt, crush call) | none | academic theory (implied) | NONE | lead: Noakes 2012, "Fatigue is a brain-derived emotion...", Frontiers in Physiology (central governor model) | 1 |
| [1:55]-[1:58] | brain is 2% of body weight, uses 20% of energy | none | academic paper (implied) | NONE | lead: Raichle and Gusnard 2002, PNAS | 1 |
| [2:06]-[3:07] | thinking releases glutamate; build-up makes the brain slow us down | none | academic paper (implied) | NONE | lead: Wiehler et al. 2022, Current Biology (Paris Brain Institute) | 1 |
| [2:43]-[2:47] | a person makes 30,000-35,000 [?] decisions a day | hearsay "edukkuraanaam" | none | VAGUE | no primary source known (viral internet figure) | 3 |
| [2:32]-[2:38] | early humans only hunted, ate, slept; no complex decisions | none | none | NONE | no source (simplification) | 3 |
| [3:30]-[4:05] | imagining a reward releases dopamine | none | academic theory (implied) | NONE | reward-prediction research, Schultz (lead) | 2 |
| [4:39]-[4:45] | top performers wear one T-shirt, plan meals, use calendars | none | none | NONE | interviews of Jobs, Zuckerberg, Obama (lead) | 3 |
| [5:12]-[5:20] | uses Zoho To Do for due dates, links, priority | own use | company claim | NAMED | zoho.com (sponsor) | 3 |
| [5:39]-[5:54] | at Zoho, an urgent email waited on the manager's approval | own experience | personal experience | NAMED | own | 3 |
| [6:33]-[6:41] | many are biphasic sleepers; historically two sleeps in 24 hours | none | book (implied) | NONE | lead: Ekirch, At Day's Close (2005), segmented sleep | 2 |
| [6:44]-[6:47] | Churchill, Rockefeller, Ronaldo openly said they nap | none | news (implied) | NONE | biographies; Ronaldo claims in press (lead) | 3 |
| [7:02]-[7:08] | 20 minutes, even eyes-closed rest, restores energy | none | academic paper (implied) | NONE | lead: NASA 1995 nap study; sleep research reviews | 2 |
| [7:13]-[7:46] | caffeine blocks adenosine receptors; crash when it wears off | none | book (implied) | NONE | lead: Walker, Why We Sleep (2017); Sleep Foundation | 2 |
| [8:11] | "You only live once" ... "you only die once" | "solluvaanga" | none | VAGUE | pop-culture line (lead) | 3 |

**B. Unsourced load-bearing numbers**
- Mechanism 1: 2% vs 20% [1:55]; 30,000-35,000 decisions [2:47] (`[?]`, hearsay suffix).
- Fix 3: 20 minutes [7:02].
- Not one number or study is named in the whole video.

**C. Research moves**
- Pop-science reading (neuro terms: glutamate, dopamine, adenosine).
- Personal work story (ex-Zoho approval email).
- Celebrity habit examples (T-shirts, nappers).
- Sponsor product placed inside a fix (to-do list).
- Physical analogies (laptop, battery, block).
- **Anchor document:** none. No India data, no expert.

**D. Research path reconstruction (I)**
1. Felt contradiction: the gym thought tires us, scrolling does not.
2. Query "why am I always tired" (pop-science videos and articles).
3. "is fatigue an emotion" (Noakes summaries).
4. "brain uses 20 percent of energy" (fact pages).
5. "mental fatigue glutamate study" (2022 news coverage).
6. "how many decisions a day" (blogs).
7. "dopamine anticipation reward" (podcast-style science).
8. "decision fatigue same clothes" and "famous nappers" (listicles).
9. "caffeine adenosine crash" (Sleep Foundation).
10. Fit the sponsor tool into the first fix.

**E. Suspect claims**
1. **(TOP)** [2:43]-[2:47] "30,000-lirundhu 35,000 decisions [?] edukkuraanaam". Why: a viral figure with no primary research (lead). Type: viral unsourced number. Check: trace the figure; no peer-reviewed source (Wansink 2007 counted about 200 food decisions, a different measure).
2. **(TOP)** [2:06]-[3:07] glutamate build-up as settled fact. Why: it rests on one 2022 lab study with small groups (lead). Type: single study as law. Check: Wiehler et al. 2022, Current Biology; any replication.
3. **(TOP)** [0:53] "tiredness oru emotion" as consensus. Why: it is one theory (Noakes' central governor), debated. Type: theory as fact. Check: Noakes 2012 and critiques.
4. [6:33]-[6:41] "biphasic". Why: mixes historical segmented night sleep (two night sleeps) with afternoon naps. Type: mixed definitions. Check: Ekirch 2001, American Historical Review.
5. [6:44]-[6:47] "open-aave solliyirukkaanga". Why: Churchill's naps are documented; the Ronaldo polyphasic story is press lore (lead). Type: rumour as fact.
6. [7:41]-[7:46] "release aana mottha adenosine mothamaa varum". Why: adenosine keeps building; receptors free up when caffeine clears; "all released at once" is a simplification. Type: oversimplified mechanism.
7. [2:32]-[2:38] early humans made no hard decisions. Type: oversimplification.

**F. Story bank**
- **Real incidents:** the Zoho approval email, 68-70% (proof, personal); famous nappers, 80% (permission). No dated real event in the video.
- **Analogies**
  - Laptop with 100 tabs overheats [2:09]-[2:28] -> glutamate build-up. Leaky (implies damage).
  - Battery drained by background tasks [4:57]-[5:04] -> open loops. Good (this is the Zeigarnik effect, never named).
  - Caffeine as a block in front of a receptor [7:31]-[7:34] -> receptor antagonism. Good.
  - Tiredness like fear or love, an emotion with a duty [0:53] -> protective function. Good.
- **Worked examples:** split "send urgent email" into draft, pricing review, team check, approval [6:02]-[6:08]; the 1,500 m runner; the crush call; the ice cream thought.
- **Twists and knots**
  - "Namma brain yen ... villain-aa paakkudhu" [0:34] opens; closes at [1:25] (answer at 14%).
  - "Aanaa ennadhaan tired-aa feel pannaalum" [3:24] (why can I scroll?) opens; closes [3:30] (dopamine).
  - "naan pogappoga solren" [1:48] opens the sponsor loop; closes [5:12].
  - "Appo ... eppadi tired aagaama" [4:23] opens the fixes.
- **Emotion and humour:** crush call, ice cream; "takku takku takku-nu" [2:14]; YOLO twist at the close.

**G. Language bank**
- "Aanaa enakku indha oru vishayam mattum puriyavilla" [0:18]
- "Ungalukkum idhu thoni irukkalaam" [0:19]
- "Namma brain yen oru nalla vishayatha villain-aa paakkudhu" [0:34]
- "with your host, Epaphra. Let's see how it goes." [0:48]
- "Idhellaathukkum badhil ennannaa" [0:53]
- "Adhukku munnaadi indha video-va sponsor panradhu" [1:27]
- "naan pogappoga solren" [1:48]
- "now back to the video" [1:51]
- "Idhu romba simple-aa purinjukkiradhukku" [2:08]
- "ellaame takku takku takku-nu nadakkum" [2:14]
- "Ippo adhe mechanism thaan ingaiyum nadakkudhu" [2:29]
- "Prachanai ennannaa" [2:31]
- "Aanaa idhoda innoru side ennannaa" [3:42]
- "modern lifestyle-oda oru saabam ennannaa" [4:11]
- "Aanaa enakku puriyudhu" [4:47] (empathy before the fix)
- "So, namakku ennadhaan solution?" [4:49]
- "Idhu oru win-win situation." [5:28]
- "so inga correct-aa purinjukka vendiyadhu" [7:36]
- "Let's live our life to the fullest" [8:18]

**H. What a copycat would miss:** the answer to the title arrives at 14%, not at the end; then each "aanaa" opens a smaller daily question and closes it with a physical picture; the sponsor is a step in a fix, not a break.

**I. Loophole and fix:** pop neuroscience with zero named sources and one viral number. **Rule:** for any science explainer, every mechanism line names a paper or review (author, year, journal); one-study findings are said as "one study found"; the decisions-per-day figure is banned.

---

### 4. How to Choose a Leader (Not a Politician) (iYBzPI0sHx4, 2026-04-16, 10:47, 289,174 views)

Likes 13,267, comments 3,200 (the highest comment count in this batch). No sponsor. Description: no sources; mentions "a conversation with an Indian Army Major General". Tags point at the TN 2026 election.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:02] | TN polls on April 23 announced | TV news clip ("Mukkiya seidhi") | news | NAMED (news clip) | ECI press note on the schedule (eci.gov.in); TN CEO (elections.tn.gov.in) | 1 |
| [0:15] | the state decides school and health spending, power at home | none | law (implied) | NONE | Constitution, Seventh Schedule (State List) | 1 |
| [0:55]-[2:34] | school election with teachers as candidates; 30-40 minutes counting | own experiment | own experiment | NAMED (own team) | own footage; school not named; no vote counts shown | 3 |
| [3:09]-[3:51] | PT sir promised games "weekly thrice" | experiment footage | field visit/vox pop | NONE | own footage | 3 |
| [4:01]-[4:12] | good promises give dopamine, so we stop thinking | none | none | NONE | no source (folk neuroscience) | 3 |
| [4:27]-[5:13] | students' reasons: favourite subject, soft teacher, extra marks | vox pop | field visit/vox pop | NONE | own footage | 3 |
| [5:03]-[5:05] | posters, billboards, YouTube ads work by familiarity | "naan ninaichukkiren" | none | NONE | lead: mere-exposure effect, Zajonc 1968 | 3 |
| [5:16]-[5:18] | guilt may make cash-takers vote for the giver | question form | none | NONE | lead: reciprocity and vote-buying studies | 3 |
| [5:49] | searched the internet and books, no clear answer | own research | personal experience | NONE | own | 3 |
| [6:22]-[8:26] | Maj Gen Indrabalan: integrity, clarity of purpose, handling failure, emotional intelligence | named expert | interview | NAMED | own interview footage | 2 |
| [8:58] | voter count keeps falling every election | none | govt statistic (implied) | NONE | ECI statistical reports (eci.gov.in) | 1 |
| [9:02]-[9:08] | villages vote more, cities less | none | govt statistic (implied) | NONE | ECI constituency-wise turnout | 1 |
| [9:11] | only 59.06% voted in Chennai (no year) | none | govt statistic (implied) | NONE | TN CEO / ECI district or constituency turnout (lead: 2021 assembly) | 1 |
| [9:34] | the vote decides roads, internet rules, petrol price, tax, property rules, education, startup policy | none | law (implied) | NONE | Seventh Schedule, Union vs State lists | 1 |
| [9:50]-[10:01] | NOTA or staying home = supporting a candidate you dislike | none | none | NONE | own argument; NOTA rules (ECI), PUCL v Union of India (2013) | 3 |
| [10:09]-[10:20] | ECI website and ECINet app show cases, education, background | named | regulator | NAMED | candidate affidavits (affidavit.eci.gov.in); ECINet app | 1 |

**B. Unsourced load-bearing numbers**
- The only hard number: 59.06% Chennai turnout [9:11], with no election, year or unit.
- The experiment result [2:34] is told with no counts at all.
- "count kammiyaagikitte" [8:58]: a trend with no figures.

**C. Research moves**
- News peg clip (poll date) one week before polling.
- Own field experiment, safe and small (school election, own team).
- Vox pops coded into biases (liking, familiarity, self-interest, guilt).
- Research confession: internet and books failed ([5:49]).
- Expert interview (Army Major General).
- Regulator data (Chennai turnout).
- Civic tool pointer (ECI website, ECINet app).
- **Anchor document:** none; the anchor is the experiment footage.

**D. Research path reconstruction (I)**
1. Peg: ECI schedule announcement (TV news clip).
2. Design a mirror experiment (school election with teachers).
3. Film and sort students' reasons.
4. Desk search "how to choose a good leader" (web, books): no clear answer.
5. Find and interview an expert (Major General).
6. Pull turnout data (TN CEO, ECI, or news).
7. List what governments control (civics, muddled state vs Union).
8. Point to candidate affidavit tools (ECI site, ECINet).

**E. Suspect claims**
1. **(TOP)** [9:11] "59.06% percentage people dhaan". Why: no election, year or unit (district, city seats, assembly or Lok Sabha). Type: missing date and definition. Check: TN CEO district-wise turnout, 2021 assembly; ECI 2024 Lok Sabha, Chennai seats.
2. **(TOP)** [9:34] the vote decides "internet regulations, petrol vilai, tax". Why: these are mostly Union powers (petrol: central excise plus state VAT); this is a state election. Type: mixed jurisdiction. Check: Seventh Schedule Lists I and II; PRS India explainer.
3. **(TOP)** [8:58] "voting-ku vara makkaloda count kammiyaagikitte". Why: the number of voters rises each election; only the share can fall, and TN's share moved a little (lead). Type: count vs percent. Check: ECI TN assembly turnout 2011, 2016, 2021.
4. [0:55]-[2:34] one school, teachers known to the voters, no counts, then "evlo similarities" with real elections. Type: anecdote as evidence. Fix: show counts on screen and call it an illustration.
5. [4:01]-[4:12] "Dopamine-nu onnu kidaikkum" from promises. Type: folk neuroscience. Fix: say "hope and liking" or cite the affect heuristic.
6. [9:50]-[10:01] NOTA "means" support for a bad candidate. Why: the real reason is the rule (NOTA votes do not change the winner, lead); the video states an opinion as meaning. Type: argument missing the rule. Check: ECI NOTA FAQ.

**F. Story bank**
- **Real incidents and scenes**
  - TN poll date news, 0%: peg.
  - School election staged with teachers as candidates, 9-24%: the experiment.
  - PT sir's promise "weekly thrice", 29-36%: bias proof, humour.
  - A student votes for the teacher who gave extra marks, 48%: guilt and reciprocity.
  - Research confession then the Major General, 54-78%: authority.
  - Chennai 59.06%, 85%: sting.
  - ECI app checklist, 94%: action.
- **Analogies**
  - School election = state election [1:14]-[1:21], [2:42]. Good mirror.
  - Gap between words and deeds as big as the Great Wall of China [6:58] -> integrity test. Vivid.
  - Government as plumbing, noticed only when it breaks [9:45]-[9:48] -> why your vote matters. Exact.
- **Worked examples:** none with numbers; the set of students' reasons works as the example.
- **Twists and knots**
  - "Naama ovvoru neramum therndhu eduthukkondu irukkomaa?" [0:51] opens; closes at [2:50] (bias).
  - "inga dhaan aarambikkudhu" [2:39] opens the school-to-state parallel.
  - "Enmela kovappaduvadharkku munnaala idha muzhusaa paarunga" [3:01] holds the angry viewer.
  - Search for a clear answer [5:49] opens; closes with the expert's four tests [8:26].
- **Emotion and humour:** kids' honest reasons; self-confession "Idhellam naanum solliyirukken" [9:29]; civic duty close.

**G. Language bank**
- "Oru interesting-aana experiment panne." [0:55]
- "inga dhaan aarambikkudhu" [2:39]
- "Idha namma orudhalai patcham illa oru saaivu" [2:50]
- "Enmela kovappaduvadharkku munnaala idha muzhusaa paarunga" [3:01]
- "Oru leader-ukku rendu vishayam mukkiyam" [3:03]
- "In fact avaru sonnadhellam nadakkumaa illaiyaa" [3:32]
- "naan ninaichukkiren" [5:05] (hedge)
- "naan mudinja alavukku internet-la thedi paarthen" [5:49]
- "Books-la search panni paarthen" [5:49]
- "evlo simple-aa Tamil-la solla mudiyumo naan try panren" [6:36]
- "Integrity endraal nermai-nu naama sollalaam" [6:45]
- "Next, Clarity of Purpose" [7:12]
- "Sollavum koodaadhu" [8:33] (I won't tell you whom to vote for)
- "Naan inga complain-ellam panna varala" [9:17]
- "Enakkume niraiya vishayangal thondrirukku" [9:18]
- "Idhellam naanum solliyirukken" [9:29]
- "Idhellaame oru plumbing maadhiri" [9:45]
- "Kandippaa indha video-va election munnaadi avangalukku anuppunga" [10:07]

**H. What a copycat would miss:** a low-stakes mirror (kids electing teachers) lets viewers laugh at the biases first, then see themselves; no party is named; the expert's four tests arrive as a usable checklist in the exact week of polling.

**I. Loophole and fix:** one hard number with no year, state vs Union powers blurred, and an experiment with no counts. **Rule:** show the experiment's numbers on screen; tie every civic claim to the right level of government (Seventh Schedule); give turnout as election + year + unit + source.

---

### 5. Why Do Men Rape? The Psychology Behind It | Tamil (4K) (d0VGwJeFVwA, 2026-03-20, 14:44, 373,532 views)

Likes 20,079 (the highest in this batch), comments 863. No sponsor. Description: a story teaser only, no sources. Tags include "quint" and "quint news" (I: a clip or the Haryana documentary may come from The Quint).

**A. Source ledger** (Megha and the 9 suspects are a composite fiction; the ledger covers only the real claims)

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [4:47] | India has the largest adolescent population | none | multilateral (implied) | NONE | UNICEF India; UNFPA State of World Population (unfpa.org) | 1 |
| [4:50] | India is near the top for lack of sex education | none | none | NONE | no such ranking known (lead: UNESCO sexuality education reviews) | 3 |
| [4:57]-[5:01] | skipping the reproduction chapter is a big cause of rape | "sonnaa nambuveengalaa?" | none | NONE | own judgment; NCERT syllabus for the chapter (ncert.nic.in) | 3 |
| [5:04] | UK, Netherlands have standardised sex education | none | law (implied) | NONE | UK RSE statutory guidance 2020 (gov.uk); Dutch curriculum | 1 |
| [5:14] | Nairobi slum: 20-25% of high-school girls raped | none | academic paper (implied) | NONE | lead: No Means No Worldwide / Ujamaa Africa evaluations; Sinclair et al. 2013, Journal of Adolescent Health | 1 |
| [5:22]-[5:24] | many boys think rape is fine if a girl wears a mini skirt | none | survey (implied) | NONE | same programme's baseline surveys (lead) | 2 |
| [5:46] | in Germany and France, not stopping a crime is illegal | none | law (implied) | NONE | German Criminal Code s.323c; French Penal Code art. 223-6 | 1 |
| [5:52]-[6:01] | "Stanford [?]" measured: 74% of boys intervened; pregnancy dropouts fell 46% | "Stanford-lirundhu [?]" | academic paper | NAMED (uncertain) | lead: Stanford Medicine evaluation of the boys' programme (Keller et al. 2017) | 1 |
| [6:42] | India 2022: 31,516 rape cases | none | govt statistic (implied) | NONE | NCRB, Crime in India 2022 (ncrb.gov.in) | 1 |
| [6:50]-[7:00] | UNODC 2013: rapes per 100,000: US 27, UK 36, Sweden 60, India 2.5 | "Office on Drugs and Crime koduttha report padi" | multilateral | NAMED | UNODC data portal (dataunodc.un.org) | 1 |
| [7:13]-[7:17] | only 15% report to the police | none | survey (implied) | NONE | lead: NFHS-5 (2019-21) help-seeking table (rchiips.org/nfhs) | 1 |
| [7:32]-[7:51] | the majority of rapes are for revenge or family honour, not desire | "naan katrukkonden" | none | NONE | no source; lead: Groth 1979 rapist typology | 3 |
| [7:56]-[8:02] | rape used as a weapon in caste and religious fights and war | none | multilateral (implied) | NONE | UN Security Council Resolution 1820 (2008) | 1 |
| [8:22] | of reported cases, only 27-30% end in punishment | none | govt statistic (implied) | NONE | NCRB conviction-rate table | 1 |
| [8:27] | 5-10 years from FIR to verdict | none | none | NONE | lead: NCRB pendency; NJDG (njdg.ecourts.gov.in) | 3 |
| [8:34] | "1,000 guilty may escape, not one innocent" called a loophole | none | law (implied) | NONE | Blackstone's ratio (10 guilty), Indian case law | 2 |
| [8:53]-[9:05] | a religious leader with 400 ashrams, 40 schools; two life terms (2013 girl, 2023 another) | none (unnamed) | court/judgment (implied) | NONE | lead: Asaram Bapu, Jodhpur court 2018; Gandhinagar court Jan 2023 (eCourts) | 1 |
| [9:10] | every religion's leaders face cases | none | none | NONE | no source | 3 |
| [9:47] | Netflix series "Spotlight" shows this | named | documentary | NAMED (wrong format) | Spotlight, 2015 film (Open Road Films) | 2 |
| [10:30] | 50% of convicted rapists had drunk alcohol | none | academic paper (implied) | NONE | lead: Abbey et al. 2001, Alcohol Research and Health (US) | 2 |
| [10:47]-[10:55] | research: no correlation between porn and rape; US rape fell as porn rose | "research padi" | academic paper | VAGUE | lead: Diamond 2009; D'Amato 2006; counter: Wright, Tokunaga and Kraus 2016 meta-analysis | 2 |
| [11:38]-[11:51] | a 2012 Nirbhaya offender's words (Hindi clip, unclear) | "Nirbhaya case-la irundha oru offender" | documentary | VAGUE | lead: BBC Storyville "India's Daughter" (2015) | 2 |
| [11:53]-[12:02] | 9 convicted rapists interviewed: all said she deserved it | none | academic paper (implied) | VAGUE | lead: Madhumita Pandey, Anglia Ruskin University, Tihar interviews | 2 |
| [12:06]-[12:27] | a Haryana documentary (clip unclear) | "Haryana-la ... oru documentary" | documentary | VAGUE | lead: The Quint (from video tags) | 2 |
| [14:04] | POSH enforced in Megha's office | none | law | NAMED | Sexual Harassment of Women at Workplace Act 2013 (indiacode.nic.in) | 1 |

**B. Unsourced load-bearing numbers**
- The payoff argument rests on "15%" reporting [7:13], said twice ([8:18]).
- Kenya: 20-25% [5:14]; 74% and 46% [5:55]-[6:01] (only "Stanford [?]").
- 50% alcohol [10:30]; 5-10 years [8:27].
- Named and checkable: 31,516 (NCRB 2022) and the UNODC rates.

**C. Research moves**
- Composite fiction: one Tamil girl, nine characters, each mapped to one cause.
- National crime statistics (NCRB) and cross-country rates (UNODC).
- Foreign programme evaluation (Kenya, Stanford) as the solution proof.
- Foreign law comparison (Germany, France duty-to-rescue).
- Real criminal case, unnamed (godman convictions).
- Documentary clips with offender voices.
- Academic claims on alcohol and porn.
- Research confession: "niraiya padichappo" [13:07].
- **Anchor document:** NCRB Crime in India 2022 (number used exactly, not named).

**D. Research path reconstruction (I)**
1. Frame: "why do men rape psychology" (articles, documentaries).
2. NCRB Crime in India 2022: cases and conviction rate.
3. UNODC data portal: cross-country rates.
4. Underreporting: NFHS or news analyses.
5. Prevention proof: "school programme reduces sexual assault Kenya" (Stanford, NGO pages).
6. Bystander laws: "countries where not helping is a crime" (explainers).
7. Godman cases: news archive of convictions.
8. Alcohol and porn: academic summaries.
9. Offender voices: India's Daughter, Tihar study, Haryana documentary (Quint).
10. Write the composite story, one cause per character, reveal in reverse order of obviousness.

**E. Suspect claims**
1. **(TOP)** [7:13]-[7:17] "verum 15% people mattum thaan ... Police kittiye report". Why: likely mixes the NFHS-5 figure (about 14% of women who faced violence sought help from anyone, lead) with police reporting, which is far lower (lead). Type: mixed definition. Check: NFHS-5 national report, help-seeking table (rchiips.org/nfhs).
2. **(TOP)** [10:47]-[10:55] porn has no correlation "at all". Why: falling population rates are correlational; meta-analyses find links between porn use and sexual aggression (lead: Wright et al. 2016). Type: cherry-picked research. Check: Journal of Communication 2016 meta-analysis; the video's own hedge "India-la ... study illanaalum" [10:53] is good and should stay.
3. **(TOP)** [7:32]-[7:39] "majority rapes" are for revenge or honour. Why: no source; it also skips the NCRB fact that most offenders are known to the victim (lead), which would support his story. Type: unsourced causal claim. Check: NCRB table "offenders known to victims".
4. [6:50]-[7:00] UNODC rates compared across countries. Why: legal definitions and counting rules differ (Sweden counts each act). He uses it to show underreporting, which is fair, but must say definitions differ. Type: mixed definitions.
5. [5:55] "74% boys". Why: likely "74% of boys who witnessed violence intervened" (a subset), and "Stanford [?]" is uncertain. Type: subset as whole. Check: Stanford Medicine 2017 release; Keller et al.
6. [9:01]-[9:03] "2013-la oru 16 vayasu ponnu and 2023-la innoru ponnu". Why: 2013 is the offence year of the first case (verdict 2018); 2023 is a verdict year for an older offence (lead). Type: offence vs verdict dates mixed. Check: court judgments.
7. [9:47] "Netflix-la Spotlight ... series". Why: Spotlight is a 2015 film (already in the stage 1 error log). Type: wrong format and platform.
8. [10:30] "50% convicted rapists". Why: the common figure is about half of sexual assaults (US studies), not convicted rapists, not India. Type: wrong population.
9. [4:50] "lack of sex education-laiyum namma top-la". Why: no such ranking exists (lead). Type: unsourced ranking.
10. [0:05] "Madurai-yil Keeladi". Why: Keeladi is in Sivaganga district (lead). Type: geography slip (fiction, minor).
11. [8:34] Blackstone's maxim called a "loophole" and set at 1,000. Why: the classic ratio is 10; it is a principle, not a loophole. Type: framing stretch.

**F. Story bank**
- **Real incidents and scenes**
  - Megha's composite life, 0-28%: emotion and puzzle (fiction).
  - Kenya programme, 35-41%: proof that teaching works.
  - NCRB 2022 count, 45%, then the UNODC comparison, 46-48%: twist (a low number is bad news).
  - The godman with 400 ashrams, 60-62%: proof.
  - Spotlight, 66%: outside reference.
  - The Nirbhaya offender's words, 79-80%: proof by voice.
  - The Haryana documentary, 82%: proof by voice.
  - Better future: psychologist, POSH, mandatory sex education in Keeladi, 94-99%: payoff (bookend to the opening village).
- **Analogies and metaphors**
  - Whodunit frame: "Ippo sollunga Who is the rapist?" [4:12] -> causes as suspects. Exact and strong.
  - The ideal girl "amaidhiyaa thendral maadhiri" [6:26] -> honour culture.
  - Honour as a "check box" a girl must tick [6:30].
  - "alcohol does not create intent, it removes restraint" [10:34] -> alcohol as amplifier. Exact.
- **Worked examples:** Kenya before and after (20-25%, 74%, 46%); the funnel 15% report, 27-30% punished [8:18]-[8:22].
- **Twists and knots**
  - "yaaru pannaanga" [1:03] opens; guess ask [4:12]; reveal 1 at [4:35] (teacher and bystander friend); reveal 2 at [6:13] (the uncle); reveal 3 at [8:39] (priest, team lead); reveal 4 at [9:57] (the obvious suspects); closes [12:35] "Ellaarume inga kutravaalidhaan".
  - Ironic support for the uncle [6:39] flips at [6:47] (low cases = silence).
- **Emotion and humour:** the father breaks down [1:01]; "not all men ... congratulations ... bare minimum" [13:17]; the hopeful alternate ending [13:53]-[14:36]. No humour (right for the topic).

**G. Language bank**
- "Ippo sollunga Who is the rapist?" [4:12]
- "idhai kelunga" [4:45] (listen to this)
- "endru sonnaa nambuveengalaa?" [5:01] (dare)
- "Of course, western countries veru naam veru" [5:08]
- "Imagine fundamentally" [6:07]
- "Naan idhil Gurunathanidam thaan support pannugiren" [6:39] (irony)
- "Ennadaa kamminu solrennu ketteengannaa" [6:47]
- "report padi" [6:50]
- "Idhula innoru koduramaana vishayathaiyum naan katrukkonden" [7:30]
- "Naa solradhu edhuvume periya secret-laam illa" [9:45]
- "but adhukku munnaadi idho paarunga" [10:01]
- "But alcohol does not create intent, it removes restraint." [10:34]
- "research padi" [10:47]
- "Naan solvadhu neenga nambalainnaa" [11:36]
- "Indha oru video-kkaaga naa idha patri niraiya padichappo" [13:07]
- "not all men, neenga rapist illa" [13:17]
- "congratulations, adhu vandhu oru bare minimum" [13:17]
- "Appa paarthukkollungal." [14:36]

**H. What a copycat would miss:** the reveal order runs from least to most obvious suspect, and each reveal carries exactly one statistic; the story starts and ends in Keeladi, so the "better future" lands in the same village.

**I. Loophole and fix:** heavy, sensitive claims where half the numbers are unsourced or mis-defined, and research is picked to fit the story. **Rule:** on crime and other sensitive topics, every number gets a named primary source with year and definition; research claims give the consensus and the main dissent; convicted people are described only from court records.

---

### 6. How Credit Cards Really Work (Tamil) (206djWHGLlQ, 2026-03-13, 30:36, 226,599 views)

Likes 7,278, comments 224. No sponsor. **Description sources (from description):** ICICI Bank blog on credit card interest rates (https://www.icici.bank.in/blogs/credit-card/interest-rates); a Google Doc prompt for choosing a card. This is the only video in the batch whose description gives a real reference.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [1:15] | credit is a loan (paraphrase; line unclear) | none | regulator (implied) | NONE | RBI Master Direction on credit and debit cards, 21 Apr 2022 (rbi.org.in) | 1 |
| [1:55]-[2:01] | the bank sets your credit limit from your history | none | company claim (implied) | NONE | bank MITC; RBI Master Direction 2022 | 1 |
| [2:35]-[2:43] | billing cycle is not a calendar month; you can set it | none | regulator (implied) | NONE | RBI Master Direction 2022 as amended in 2024 (one-time billing-cycle change) (lead) | 1 |
| [2:57]-[3:00] | RBI: at least 15 days to pay after the statement | "RBI ... solliyirukkaanga" | regulator | NAMED | RBI Master Direction 2022 (rbi.org.in) | 1 |
| [3:09] | 30-45 days interest-free credit | "solluvaanga" | company claim | VAGUE | issuer card pages (often "up to 50 days", lead) | 2 |
| [5:02] | zero-sum game in game theory | "game theory-la ... solluvaanga" | academic theory | VAGUE | game theory textbooks | 2 |
| [5:40]-[6:14] | MDR paid by merchants (rate cut off in the line) | none | regulator (implied) | NONE | RBI and card network MDR norms (lead) | 2 |
| [6:35]-[6:53] | annual fee waived at 2 or 4 lakh spends; lifetime-free cards | none | company claim (implied) | NONE | issuer fee schedules and MITCs | 1 |
| [7:32]-[7:44] | cash advance fee 2.5-3%, interest from day one | none | company claim (implied) | NONE | issuer MITCs | 1 |
| [7:51] | foreign markup fee | none | company claim (implied) | NONE | issuer MITCs | 1 |
| [8:00] | 18% GST on charges | none | law (implied) | NONE | CBIC GST rates on financial services (cbic.gov.in) | 1 |
| [11:15] | 4% a month = 48% a year | none | company claim (implied) | NONE | issuer MITCs; ICICI rate blog (from description) | 1 |
| [11:15] | bank loans 9-12%, others 7-8% | none | company claim (implied) | NONE | bank rate pages; RBI lending-rate data | 2 |
| [12:27]-[13:25] | interest: ₹657 + ₹263 + ₹55 = ₹975; total due ₹1,475 | own maths | own calculation | n/a | own (re-checked: correct) | n/a |
| [14:49] | MAD is usually 5% of the bill (₹850 on ₹17,000) | none | company claim (implied) | NONE | issuer MITCs | 1 |
| [15:43] | 80-90% of people pay only MAD without knowing | none | none | NONE | lead: TransUnion CIBIL or RBI data on revolving balances | 3 |
| [17:42]-[18:20] | fMRI: tug of war in the brain; insula pain of paying is lower with cards | "Nature Scientific Reports conduct panna oru fMRI study" | academic paper | NAMED (journal only) | lead: Banker et al. 2021, Scientific Reports; Knutson et al. 2007, Neuron (insula) | 1 |
| [19:04]-[19:20] | removing the MAD option lifts full repayment by 70% | "Oru meta analysis-la" | academic paper | VAGUE | lead: Stewart 2009, Psychological Science (a single experiment) | 1 |
| [20:36]-[20:40] | miss ₹1,000 [?], next month 12,000-14,000 interest | none | none | NONE | no base given | 3 |
| [20:50] | autopay fails on balance mismatch or rounding | own experience | personal experience | NONE | own | 3 |
| [21:52]-[21:55] | banks usually waive interest if you ask with a clean record | own experience | personal experience | NONE | own | 3 |
| [22:59]-[23:12] | utilisation goes to CIBIL; stay near 30% | none | company claim (implied) | NONE | TransUnion CIBIL education pages (cibil.com) | 2 |
| [23:42] | move the billing cycle to after salary day | none | regulator (implied) | NONE | RBI Master Direction 2022, 2024 amendment (lead) | 1 |
| [24:42] | flat cashback cards return 1-2% | none | company claim (implied) | NONE | issuer card pages | 2 |
| [25:47]-[26:16] | no-cost EMI on a ₹79,900 phone: 15% interest ₹13,078; you pay ₹82,489 | own maths | own calculation | NONE | own; RBI 2013 note on zero-percent EMI schemes (lead) | n/a |
| [26:22]-[26:37] | read the MITC before applying | none | regulator (implied) | NAMED (MITC) | issuer MITC documents; RBI Master Direction 2022 | 1 |
| [26:46]-[26:52] | paste the three documents into ChatGPT to verify | named tool | own check | NAMED | Google Doc prompt (from description) | 3 |
| [27:02] | Reddit "Credit Cards India" for current card value and tricks | named | social media | NAMED | reddit.com/r/CreditCardsIndia | 3 |
| [29:33]-[29:39] | credit cards carry more fraud protection; debit card risk is on us | none | regulator (implied) | NONE | RBI circular on limiting customer liability, 6 Jul 2017 (lead) | 1 |

**B. Unsourced load-bearing numbers**
- The "trap" proof: "80 to 90 percentage of people" pay only MAD [15:43].
- The interest engine: 48% a year [11:15] (rounded up from typical card rates, lead).
- The behaviour proof: "70%" [19:15]-[19:20], from an unnamed "meta analysis".
- A scare number: 12,000-14,000 interest after missing ₹1,000 [?] [20:38].

**C. Research moves**
- Regulator rule (RBI 15 days, billing cycle).
- Issuer fee schedules and MITCs (fees, cash advance, markup, GST).
- Own worked calculation with a dated timeline (re-checked, correct).
- No-cost EMI maths (re-checked: consistent with a 24-month tenure).
- Academic papers (fMRI, minimum-payment anchoring).
- Community intelligence (r/CreditCardsIndia) and AI verification of MITCs.
- Personal card history (first card with the salary account).
- **Anchor documents:** RBI Master Direction 2022 (named as "RBI"), issuer MITCs, ICICI rate blog (description).

**D. Research path reconstruction (I)**
1. Basics: "how credit card interest is calculated India" (bank blogs; ICICI link in description).
2. Rules: RBI Master Direction on cards (grace days, billing cycle).
3. Fees: compare issuer MITCs (annual, late, cash advance, markup, GST).
4. Build the friend-loan example; compute day-count interest (spreadsheet).
5. MAD: issuer definitions; "minimum payment psychology study" (Stewart 2009).
6. Brain: "credit card fMRI study" (Scientific Reports 2021, MIT news).
7. No-cost EMI: an Apple product on a bank EMI calculator, plus GST and processing fee.
8. CIBIL: utilisation rules (CIBIL site).
9. Community: r/CreditCardsIndia for current card values and stacking tricks.
10. Personal path: own first card and first year.

**E. Suspect claims**
1. **(TOP)** [15:43] "kittathatta 80 to 90 percentage of people". Why: no source; Indian data suggest a minority of cardholders revolve balances (lead). Type: unsourced, likely overstated. Check: TransUnion CIBIL / RBI data on outstanding vs spends; issuer investor decks (revolve rate).
2. **(TOP)** [19:04]-[19:20] "Oru meta analysis-la ... 70% increase". Why: likely a single UK experiment (Stewart 2009), not a meta-analysis; and the 70% shifts meaning in two lines ("chances increase 70%" then "70% people ... veliya poraanga"). Type: mislabelled study + shifted number. Check: Stewart 2009; Keys and Wang 2019, Journal of Financial Economics (field data).
3. **(TOP)** [11:15] "monthly 4%" = 48% as the norm. Why: many Indian cards charge about 3.5-3.75% a month (lead); his own description links ICICI's rate page. Type: rounded up. Check: MITCs of the top five issuers.
4. [17:42]-[18:20] the fMRI story blends two studies (the reward-network study in Scientific Reports and the older insula "pain of paying" study, lead). Type: merged studies.
5. [5:02] "zero sum game". Why: banks also earn from merchants (MDR) when users pay in full, as he says at [5:44]; rewards are funded by interchange. Type: leaky analogy, self-contradiction.
6. [20:36]-[20:40] "12,000-la irundhu 14,000 interest" after missing ₹1,000 [?]. Why: no balance given; on the ₹17,000 example it would be about ₹1,000. Type: unanchored scare number.
7. [29:39] "debit card use pannumbodhu risk-u namma mela". Why: RBI's 2017 limited-liability rules cover unauthorised electronic transactions on both (lead). Type: oversimplification.
8. [25:57]-[26:00] no-cost EMI: ₹13,078 interest at 15% only works for a 24-month tenure (my check), which is not said. Type: hidden assumption. The rest of the maths is right (₹79,900 + 18% GST on ₹13,078 + ₹199 fee with GST = ₹82,489).
9. [3:09] "30 to 45 days". Why: issuers usually say "up to 50 days" (lead). Type: minor understatement.

**F. Story bank**
- **Real incidents and scenes**
  - Opening skit: the statement shock, "Last month thaan naan kaasu kodutheney" [0:51], 0-3%: mystery hook.
  - No-cost EMI on a ₹79,900 Apple product, 84%: myth bust.
  - r/CreditCardsIndia, 88%: community tip.
  - His own first card with the salary account (the [28:25] line is partly unclear), 93-96%: persona and plan.
  - No dated news event (I: an evergreen explainer).
- **Analogies**
  - Friend lends ₹10,000 + 5,000 + 2,000 = ₹17,000 with a 15-day grace [3:28]-[3:57] -> billing cycle and grace. Exact; reused for the interest twist and for MAD.
  - "magic plastic illai" [4:49].
  - Zero-sum game, bank vs user [5:02]-[5:27]. Leaky.
  - "Enna match, enna team-nae theriyaama daily aadittu irukkaanga" [5:32] -> playing without knowing the rules.
  - Tug of war in the brain [17:45] -> buying decision.
  - "it's a bait" [22:36] -> rewards.
- **Worked examples**
  - Dated loan: Mar 1 ₹10,000, Mar 10 ₹5,000, Mar 29 ₹2,000; statement Apr 1; due Apr 20; pays ₹16,500 -> interest on everything, ₹1,475 due.
  - Pay ₹1,00,000, miss ₹100 [13:54].
  - MAD at 5% of ₹17,000 = ₹850 [14:49].
  - 1 lakh limit, keep 30% [22:46]-[23:12].
  - Salary on the 5th, move the cycle to the 10th [23:34]-[23:42].
  - No-cost EMI: ₹79,900 becomes ₹82,489.
- **Twists and knots**
  - Skit: "indha extra cash engirundhu varudhu?" [0:55] opens; closes [13:25]-[13:45].
  - "which we will be covering later" [6:18] opens the merchant side.
  - "inga thaan oru periya twist vaikkuraan" [10:55]: interest on the full amount.
  - "nyaabagam irukkudhaa" [19:01]: callback to MAD.
- **Emotion and humour:** "Nalla velai idhu avan government-ukku pay panraan" [8:02] (GST-on-GST joke); "kaandaayiraadheenga" [12:03]; "I'm not even kidding" [19:59].

**G. Language bank**
- "So, first oru basic vishayathula irundhu aarambikkalaam" [1:05]
- "but only if you pay it back" [1:44]
- "and that is actually true" [3:12]
- "Idhu innum simple-aa purinjukkuradhukku" [3:28]
- "credit card vandhu ippo oru magic plastic illai" [4:49]
- "Enna match, enna team-nae theriyaama" [5:32]
- "which we will be covering later" [6:18]
- "Nalla velai idhu avan government-ukku pay panraan" [8:02]
- "Idhu konjam technical-aa thaan irukka pogudhu" [9:10]
- "which is fair" [10:51]
- "But inga thaan oru periya twist vaikkuraan" [10:55]
- "nyaabagam irukkudhaa" [19:01]
- "I'm not even kidding" [19:59]
- "safety-kku extra oru ₹1 kooda pay pannunga" [21:00]
- "it's a bait" [22:36]
- "nalla kavanichukkonga" [23:25]
- "let's be really practical" [26:44]
- "MITC decides everything" [27:52]
- "Credit card inga villain illa" [28:01]
- "useful-aa irundhaa mattum naan ... share panna varugiren" [30:21]
- "It's one day or day one." [30:27]

**H. What a copycat would miss:** one friend-loan example is reused three times (grace, interest twist, MAD), so the viewer learns the system once and then watches the trap close; the maths is shown with dates and is correct.

**I. Loophole and fix:** the maths is right but the behaviour numbers (80-90%, 70%) are unsourced or mislabelled. **Rule:** every "X% of people" line needs an Indian dataset (CIBIL, RBI, issuer disclosures) or is cut; a study is named with author, year and journal, and a single experiment is never called a meta-analysis.

---

### 7. CTC vs In-Hand Salary: The Brutal Math Explained | Tamil | Epaphra (g59y0PV86_0, 2026-03-03, 10:43, 146,032 views)

Likes 3,971, comments 84. Sponsor: Axis Max Life Insurance (description: term-insurance calculator link, rebrand.ly). Description: no sources. Chapter title says "24 LPA offer"; the script uses 28 LPA (stage 1 log).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:00]-[0:29] | an "akka" at 62 LPA got ₹1,70,000; a friend at 28 LPA got ₹1,74,000 | own story | personal experience | NONE | own (anonymised) | 3 |
| [1:09]-[1:12] | old vs new tax regime; new regime relevant for everyone | none | law (implied) | NONE | Income Tax Act s.115BAC; Finance Act 2023 (incometaxindia.gov.in) | 1 |
| [1:32] | market standard: basic at least 45-50% of CTC | "market standard" | none | VAGUE | lead: Code on Wages 2019, "wages" at least 50% of pay, in force 21 Nov 2025 (labour.gov.in) | 3 |
| [1:41]-[1:49] | PF and gratuity are based on basic | none | law (implied) | NONE | EPF Act 1952; Payment of Gratuity Act 1972 (epfindia.gov.in) | 1 |
| [1:54] | banks check base pay for loan eligibility | none | company claim (implied) | NONE | bank eligibility pages | 2 |
| [2:10]-[2:14] | HRA: 50% of basic in metros, 40% elsewhere | none | law (implied) | NONE | Income Tax Rules 1962, Rule 2A (an exemption cap, not a payout) | 1 |
| [2:40]-[2:43] | new regime: allowances do not matter | none | law (implied) | NONE | s.115BAC | 1 |
| [2:56]-[3:03] | PF is 12% of basic, part to EPS | none | law (implied) | NONE | EPFO (epfindia.gov.in) | 1 |
| [3:16] | gratuity costs 4.81% of basic a month | none | law (implied) | NONE | Gratuity Act formula (15/26 of monthly basic per year) | 1 |
| [3:22] | Gen Z switch every 2-3 years | none | none | NONE | lead: LinkedIn or HR surveys | 3 |
| [3:27] | gratuity needs 5 years | none | law (implied) | NONE | Gratuity Act s.4; Code on Social Security 2020 (fixed-term: 1 year, lead) | 1 |
| [3:38]-[3:53] | group insurance ends the day you leave | none | company claim (implied) | NONE | IRDAI group policy norms | 2 |
| [4:05]-[4:51] | sponsor: ₹902/month for ₹2 crore cover; claim settlement 99.70%; claims in 3 hours [?]; 15% discounts; exit value | sponsor | company claim | NAMED | Axis Max Life product page (from description); IRDAI Annual Report for claim ratios (irdai.gov.in) | 3 |
| [5:02] | tax by slab (TDS); 4% cess on tax | none | law (implied) | NONE | Income Tax Act s.192; Finance Act | 1 |
| [5:27]-[5:31] | 28 LPA: 75% reaches you, ₹75 of every ₹100 | own maths | own calculation | n/a | own | n/a |
| [6:06]-[6:44] | 62 LPA = 22 lakh base, 2 lakh joining, 1.7 lakh relocation, 3.36 lakh variable, 31 lakh shares | the offer letter | own calculation | NONE | the offer letter (not shown) | 3 |
| [7:07]-[7:17] | vesting 33/33/22/12; 10.5 lakh a year | the offer letter | own calculation | NONE | the offer letter | 3 |
| [7:44] | ESOPs made many millionaires | none | news (implied) | NONE | lead: Flipkart 2018 ESOP buyback; Zomato 2021 IPO coverage | 2 |
| [8:03]-[8:06] | people in their 20s stay 22 months in a company on average | none | survey (implied) | NONE | lead: LinkedIn workforce data | 3 |
| [8:54] | firms usually give 50% of stock in years 3 and 4 | none | company claim (implied) | NONE | RSU plans (for example 5/15/40/40 schedules, lead) | 2 |
| [9:38]-[9:49] | at Zoho, a woman on a night cab gets an escort home | own experience | personal experience | NAMED | own | 3 |

**B. Unsourced load-bearing numbers**
- The payoff test: base pay should be 45-55% of CTC [9:22] (from "market standard" [1:32]).
- The core figure: 75% in hand on 28 LPA [5:31].
- Tenure: 22 months [8:05]; 2-3 years [3:22].
- Vesting claim: 50% in years 3-4 [8:54].
- Sponsor: ₹902, 99.70%, 3 hours.

**C. Research moves**
- A real offer letter as the hook (two people, two CTCs).
- Payroll and tax rules (basic, HRA, PF, gratuity, cess, slabs).
- Line-by-line breakdown of an offer letter.
- Per-₹100 maths ("₹75 in your pocket").
- Sponsor product claims inside the insurance chapter.
- Personal workplace story (Zoho).
- Own three-test framework.
- **Anchor document:** the two offer letters (not shown).

**D. Research path reconstruction (I)**
1. Start from a real case (the akka's 62 LPA, the friend's 28 LPA).
2. Read payroll basics: "CTC components India" (HR blogs, ClearTax).
3. Tax: new regime slabs, cess (incometaxindia.gov.in, ClearTax).
4. PF and gratuity rules (EPFO, Gratuity Act explainers).
5. HRA rules (tax explainer, Rule 2A).
6. ESOP and RSU vesting (startup blogs).
7. Tenure statistic (LinkedIn or news).
8. Sponsor brief for insurance numbers.
9. Build the three tests.

**E. Suspect claims**
1. **(TOP)** [8:54] "usually 50% of the stock value" ("third and fourth year-la"). Why: his own example vests 22% + 12% = 34% in those years (stage 1 log). Type: internal contradiction.
2. **(TOP)** [2:10]-[2:14] HRA "metro cities-la ... 50% ... non-metro ... 40%". Why: that is the tax-exemption cap (Rule 2A), not what employers pay; and it does not apply under the new regime he says everyone uses. Type: mixed definition. Check: Income Tax Rules, Rule 2A.
3. **(TOP)** [1:32] "market standard ... 45-50 percentage". Why: misses the law: the Code on Wages makes 50% "wages" a floor for PF and gratuity (in force from 21 Nov 2025, lead). Type: outdated or missed law. Check: Code on Wages 2019 s.2(y); Labour Ministry notification.
4. [7:09] 33% of 31 lakh is about 10.23 lakh, said as 10.5 lakh. Type: rounding mismatch.
5. [0:19]/[0:29] ₹1,70,000 vs ₹1,74,000; the [0:29] line says "indha akka" got 1,74,000. Type: confusing attribution (stage 1 log).
6. [2:52]-[3:06] retirals "encash after 5 to 10 years" then "only when you retire". Why: PF can be withdrawn or moved on leaving a job; the pension part waits till 58 (lead). Type: mixed rules. Check: EPFO withdrawal rules.
7. [3:27] gratuity "5 years". Why: true under the 1972 Act for most staff; fixed-term staff may now qualify after 1 year (lead). Type: possibly outdated.
8. [1:12] new regime "ellarukkum ... relevant". Why: it is the default; the old regime is still an option. Type: overstatement.
9. [4:05]-[4:29] ₹902 for ₹2 crore, 99.70%, 3 hours. Why: no age, term or smoker status; CSR year not given. Type: sponsor claim with hidden assumptions. Check: IRDAI annual report; product brochure.
10. [6:50]-[6:56] joining shares called ESOP. Why: RSUs (granted shares) and ESOPs (options with an exercise price) differ. Type: mixed definition.

**F. Story bank**
- **Real incidents and scenes**
  - The akka's 62 LPA vs the friend's 28 LPA salary credits, 0-5%: hook paradox; closes at [5:39]-[8:01].
  - His old belief that crore packages mean crore cash, 53%: confession.
  - Zoho's night-cab escort, 91%: fairness balance.
  - A father's pride in his son's CTC, 93%: cultural reason firms inflate CTC.
- **Analogies**
  - "namma family-oda safety ippo unga HR kaiyila poyirum" [3:56] -> insurance tied to a job. Exact.
  - "₹100-laiyum ... ₹75 namakku pocket-la" [5:31] -> in-hand share. Exact.
  - The interviewer "throws a massive number" [8:23].
- **Worked examples**
  - 28 LPA breakdown (basic, HRA, PF, gratuity 4.81%, insurance, TDS, cess: ₹1 lakh tax + ₹4,000) -> 75% in hand.
  - 62 LPA breakdown (22 + 2 + 1.7 + 3.36 + 31 lakh) -> under 2 lakh a month in hand.
  - Vesting 33/33/22/12.
- **Twists and knots**
  - "Logically paathaa 62 LPA dhaan jaasthi" [0:32] opens; closes [7:52]-[8:01].
  - "I will explain it clearly" [6:56] opens vesting.
  - "TDS patthi oru thani video venum endraal comment pannunga" [5:02]: a sequel bait.
- **Emotion and humour:** the 2-iPhones-and-a-bike dream [0:12]; the letdown of a "5 lakh lifestyle" on under 2 lakh [7:55]; dad's status.

**G. Language bank**
- "make sure you watch the video till the end" [1:05]
- "ore oru context" [1:07]
- "Mudhalla idha gavanichukonga" [1:57]
- "idhula enna oru catch appadinna" [3:22]
- "So, naan enna solla varren appadinna" [3:41]
- "illa, God forbid" [3:46]
- "namma family-oda safety ippo unga HR kaiyila" [3:56]
- "but this is where it gets interesting" [5:44]
- "of course oru extent varaikkum adhuvume true dhaan" [5:54]
- "But you will have to clearly understand" [6:23]
- "No questions asked" [6:47]
- "I will explain it clearly" [6:56]
- "so idhu correct, idhu thappu appadinnu illa" [8:21]
- "have a word with your HR" [9:30]
- "manipulate panraanga-nu naan solla varala" [9:36]
- "Enna kettinga-na" [10:15]
- "en per avlo easy illa" [10:39]
- "it's one day or day one" [10:40]

**H. What a copycat would miss:** the hook is a paradox with two real people (bigger CTC, smaller credit) and the whole video is the answer to that one puzzle; the per-₹100 frame turns payroll into pocket money.

**I. Loophole and fix:** payroll rules said as "market standard" with outdated or mixed tax and labour rules, and the key vesting line contradicts his own example. **Rule:** check every payroll and tax rule against the current law on the publish date (Code on Wages, Income Tax Act section, EPFO); re-add every worked example before publishing.

---

### 8. You Have No Real Friends? | Tamil | Epaphra (81FB1ni4CQ4, 2026-01-23, 13:39, 205,481 views)

Likes 9,946, comments 655. No sponsor. Description: two lines, no sources.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:12] | Andrew Tate and others sell being alone as power | named | social media | NAMED | public videos and podcasts | 3 |
| [1:47] | attachment theory | "psychology-la ... solraanga" | academic theory | VAGUE | Bowlby (1969), Ainsworth | 1 |
| [3:49]-[3:55] | the most connected and the most lonely generation | none | survey (implied) | NONE | lead: US Surgeon General Advisory 2023; loneliness surveys | 2 |
| [3:57]-[3:59] | "we are all lonely together" (a line he met in Bangalore) | none | book (implied) | NONE | lead: Sherry Turkle, Alone Together (2011) | 2 |
| [5:30]-[5:44] | Greek root of "idiot": one who keeps apart, useless | hearsay "irukkaanaam" | book (implied) | VAGUE | Etymonline; Oxford English Dictionary (idiotes) | 2 |
| [5:50] | "Yaadhum oore yaavarum kelir" | none | book (implied) | NONE | Purananuru 192, Kaniyan Poongundranar | 1 |
| [6:34]-[6:36] | a study: loneliness as bad as 14 cigarettes | "oru study-la ... solraanga" | academic paper | VAGUE | lead: Holt-Lunstad et al. 2010, PLoS Medicine; US Surgeon General 2023 ("up to 15 cigarettes a day") | 1 |
| [6:42]-[6:47] | loneliness keeps stress high, hurts immunity and heart | none | academic paper (implied) | NONE | Cacioppo's research; Surgeon General 2023 | 1 |
| [6:53]-[7:38] | 1970s Bruce Alexander: caged rat dies on morphine; Rat Park rats avoid it | named | academic paper | NAMED | Alexander, Coambs, Hadaway 1978, Psychopharmacology; Alexander et al. 1981 | 1 |
| [8:01]-[8:14] | malls came from the "third place" idea | none | book (implied) | NONE | Ray Oldenburg, The Great Good Place (1989) | 2 |
| [8:28]-[8:42] | plays badminton daily for 3 months | own experience | personal experience | NONE | own | 3 |
| [9:10] | familiarity takes 7-10 days, for some 2-3 months | none | none | NONE | lead: Hall 2018, Journal of Social and Personal Relationships (hours to friendship) | 3 |
| [10:21]-[10:44] | open-loop vs closed-loop answers | none | none | NONE | conversation technique, no source | 3 |
| [10:46]-[11:24] | reciprocity: ask small favours | "usually enna solraanga" | academic theory | VAGUE | lead: Ben Franklin effect, Jecker and Landy 1969 | 2 |
| [12:52]-[12:55] | language exists so one person can talk to another | none | none | NONE | no source | 3 |

**B. Unsourced load-bearing numbers**
- The only health number: "14 cigarette" [6:36] (misquoted, source unnamed).
- The CAR step timing: 7-10 days, 2-3 months [9:10].
- The video is nearly number-free; its weight sits on two studies (cigarettes, Rat Park).

**C. Research moves**
- Cultural observation (Andrew Tate, "sigma male", "introvert" labels).
- Named theory (attachment theory).
- Etymology plus a Tamil classic (idiot, Purananuru).
- Unnamed study (cigarettes) and a classic experiment (Rat Park) told as a mini thriller.
- Named concept (third place, uncredited).
- Personal habit as proof (badminton).
- Own lettered framework (CAR).
- **Anchor document:** none.

**D. Research path reconstruction (I)**
1. Observation: sigma-male and introvert content on Instagram.
2. Query "why are we lonely" (articles, Surgeon General advisory coverage).
3. Attachment theory explainer (psychology sites).
4. Social media and loneliness ("alone together").
5. Health effect: "loneliness cigarettes study" (news headlines).
6. Rat Park (popular talks and animated explainers, lead).
7. Third place (Oldenburg summaries).
8. Etymology of "idiot" plus a Tamil anchor (Purananuru).
9. Build CAR from his own habits.

**E. Suspect claims**
1. **(TOP)** [6:53]-[7:38] Rat Park told as settled, with a caged rat that "sethuruchu" (died). Why: Alexander's caged rats drank more morphine but the famous "drink till death" studies were earlier and different; replications were mixed (lead: Petrie 1996). Type: popularised myth, overstated finding. Check: Alexander 1981 paper; Petrie 1996, Addiction; later reviews.
2. **(TOP)** [6:34]-[6:36] "14 cigarette". Why: the widely cited line is "up to 15 cigarettes a day" (US Surgeon General 2023, from Holt-Lunstad 2010, lead), and it compares mortality risk, not "worse". Type: misremembered number + unnamed source. Check: Surgeon General Advisory 2023 PDF (hhs.gov).
3. **(TOP)** [8:01]-[8:14] "mall ... 3rd place appadingira oru concept-la irundhu vandhadhu". Why: the first enclosed mall (1956) predates Oldenburg's 1989 term (lead). Type: wrong origin, chronology. Check: Oldenburg 1989; mall history.
4. [1:43] attachment theory called "external", then social media called the second "external" cause [3:35]; the chapter calls the first internal. Type: slip.
5. [3:49]-[3:55] "most connected and most lonely" of any generation. Why: no data; trends are debated. Type: unsourced superlative.
6. [5:38] "idiot" meant "useless". Why: idiotes meant a private person or layman; "useless" is a stretch. Type: minor etymology stretch.

**F. Story bank**
- **Real incidents and scenes**
  - Andrew Tate and the sigma-male tribe, 1%: hook (sort the viewer into a tribe).
  - The Bangalore line "we are all lonely together", 29%: personal moment.
  - Shops 5-6 years ago vs ordering food through a gadget (the [4:51] line is unclear, paraphrase only), 32-39%: lifestyle contrast.
  - Rat Park, 50-56%: proof, mini thriller.
  - His badminton mornings, 62-65%: personal proof.
- **Analogies**
  - The "introvert bubble" [0:35] -> self-protection.
  - "invisible-aana cage" [7:45] -> lonely lifestyle; a callback to the rat's cage. Exact and strong.
  - Third place can be a mall or a tea kadai [8:17] -> any regular shared space.
  - Carrying a book as a "hook" [10:01] -> conversation opener.
  - "oru malaiya thookkira maadhiri" [11:01] -> how hard compliments feel to introverts.
- **Worked examples:** "How are you?" closed vs open answer [10:23]-[10:44]; ask a neighbour to help with a package [11:18]-[11:21]; ask for a book suggestion [11:12]-[11:14].
- **Twists and knots**
  - "oru uncomfortable-aana oru vishayatha therinjukitten" [0:42] opens; closes [3:55].
  - Rat Park question: did the cage or the morphine kill it? [7:03] opens; closes [7:31].
  - "eppadi indha maranjirukkira indha koonda" [7:48] opens; closes with CAR.
- **Emotion and humour:** mockery of "naan gethu" and "sigma male" [0:02]-[0:04]; "cringe-aa feel aagum" [12:30]; "let it scream" [12:41].

**G. Language bank**
- "thaniyaa irundhaa dhaan naan gethu" [0:02]
- "indha rendu [?] gang-laiyume irundhirukken" [0:39]
- "oru uncomfortable-aana oru vishayatha therinjukitten" [0:42]
- "So, 1st indha oru vishayatha clear pannidurom" [1:34]
- "aana idhula moonu prachanai varum" [2:40]
- "which is we are all lonely together" [3:59]
- "but aana idhu adhanaala mattum dhaanaa" [4:01]
- "naan illa endru solven" [4:04]
- "idha patthi naan padikkumbodhu oru vishayam kathukitten" [5:28]
- "it was very very very interesting" [7:26]
- "so ungalukku naan enna suggest pannuven appadinna" [8:26]
- "You will be at the happiest." [8:48]
- "But I understand neenga oru introvert-aavo" [10:55]
- "but it's ok" [11:27]
- "not everyone is bad" [11:37]
- "aanaal enna solven appadinna, let it scream" [12:41]
- "idiot-aa illaame irukkalaam" [13:10] (callback)
- "thayavuseidhu andha action edunga" [13:34]
- "it's one day or day one" [13:36]

**H. What a copycat would miss:** the hook sorts viewers into two tribes and he admits he was in both; the "cage" image ties the rat to the viewer's own lifestyle; the CAR steps are tiny (bring a book, ask for help), so a lonely viewer can act today.

**I. Loophole and fix:** the two science pillars (cigarettes, Rat Park) are misquoted or overstated, and both are unnamed or uncaveated. **Rule:** tell a classic experiment with its limits ("later studies found mixed results"); take every health comparison from the named primary (for example the Surgeon General 2023) with its exact figure.

---

### 9. Why Smart People Stay Poor | Dunning Kruger Effect (enjynopqx3w, 2025-10-09, 10:26, 49,674 views)

Likes 2,104, comments 77 (the weakest video in this batch). Sponsor: Groww (description link; "#collab #groww"). Description: no sources. Language: mostly English with Tanglish joins.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:23] | the Dunning-Kruger effect | "which is called the Dunning-Kruger effect" | academic paper | NAMED (concept only) | Kruger and Dunning 1999, Journal of Personality and Social Psychology | 1 |
| [0:30]-[4:28] | 4 stages of mastery: unconscious incompetence to unconscious competence | none | academic theory (implied) | NONE | lead: "four stages of competence", Noel Burch, Gordon Training International (1970s) | 2 |
| [4:28]-[4:43] | stage 1 max confidence; stage 4 low confidence about value | none | none | NONE | own synthesis | 3 |
| [5:21]-[5:51] | he studied investing for long but never invested; a friend did and earned (first line partly unclear) | own experience | personal experience | NONE | own | 3 |
| [5:57]-[6:32] | Groww: research 5,000+ mutual funds, free account, track old funds | sponsor | company claim | NAMED | Groww (from description: app.groww.in link); AMFI scheme count (amfiindia.com) | 3 |
| [6:38]-[6:52] | most people on social media are in stage 1; social media rewards confidence | none | none | NONE | own judgment | 3 |
| [7:02]-[7:28] | his course was ready in 3-4 months; after 2-3 years he is still refining it | own experience | personal experience | NONE | own | 3 |
| [10:20] | mutual fund risk disclaimer | none | regulator (implied) | NONE | SEBI-mandated disclaimer (sebi.gov.in) | 1 |

**B. Unsourced load-bearing numbers**
- None in the hook. "5,000 plus mutual funds" [6:00] is a sponsor line. The title promise ("Stay Poor") has no data at all.

**C. Research moves**
- One named concept, one unnamed training model, merged.
- Personal experience (investing paralysis, the unsold course).
- Sponsor product bridged through a friend's story.
- Own three-reframe framework.
- **Anchor document:** none. No study, number, clip or expert.

**D. Research path reconstruction (I)**
1. Concept pick: "Dunning-Kruger effect explained" (pop psychology graphic).
2. Merge with "4 stages of competence" (blog).
3. Map the stages to the creator journey (own life).
4. Sponsor fit: investing story to Groww.
5. Write the reframes.

**E. Suspect claims**
1. **(TOP)** [0:23]-[4:38] the Dunning-Kruger effect is explained as the four stages of competence. Why: two different ideas (a 1999 self-assessment study vs a 1970s training ladder); stage 1 already flagged it. Type: mixed models. Check: Kruger and Dunning 1999; Gordon Training International history.
2. **(TOP)** title "Why Smart People Stay Poor" and "they might be actually dumber than you" [0:00]. Why: nothing in the video links the effect to wealth. Type: unsupported title claim.
3. **(TOP)** no dissent. Why: later work argues part of the effect is a statistical artefact (lead: Nuhfer et al. 2016-2017; Gignac and Zajenkowski 2020). Type: missing dissent.
4. [6:00] "More than 5000 plus mutual funds". Why: AMFI counts schemes in the low thousands; 5,000+ likely counts plan and option variants (lead). Type: unit inflation (sponsor).
5. [4:38] "stage 4-la low confidence about value". Why: not part of either model; closer to the "curse of knowledge". Type: invented attribute.

**F. Story bank**
- **Real incidents and scenes:** no dated event. The successful creator example, 6-16%; his own investing paralysis and a friend's success, 51-56% (sponsor bridge); his unsold course, 68-71% (humility).
- **Analogies:** a creator "just" talks to the camera [0:45] -> the stage 1 illusion; the ₹1,000 guru course [6:49] -> confident stage 1 sellers.
- **Worked examples:** none with numbers.
- **Twists and knots:** "they actually keep on executing things" [0:14] opens; closes [6:38]. "I'm not just going to tell you" [7:45] opens the solutions.
- **Emotion and humour:** imposter feeling in stage 3 [8:34]; his own hesitation to sell.

**G. Language bank** (mostly English; the Tanglish joins are the brand)
- "Ithukku oru per-um irukku" [0:23]
- "Veliyirunthu paarkkumbothu, ithu migavum easy-yaa theriyum." [0:43]
- "This is where that growth happens" [1:53]
- "but ithula irukka periya problem ennannaa" [1:53]
- "to be honest" [4:38]
- "Now, coming back to the video" [6:35] (sponsor exit)
- "but there is nothing wrong in selling courses" [6:54]
- "real world is not that simple" [7:00]
- "this is actually worse than stage 1" [8:09]
- "your goal should be to be useful" [8:24]
- "you would feel like a fraud" [8:34]
- "you will also have to be strategically confident" [9:48]

**H. What a copycat would miss:** this is what not to copy: an English-heavy concept explainer with no Tamil anchor, no number, no "namma" voice (3 "we" words vs 99 "you" words, E) and a title promise the video never proves. It got 49,674 views, the lowest of the batch.

**I. Loophole and fix:** wrong model, no evidence, no dissent. **Rule:** for a named psychology effect, state the original study (authors, year, what was measured), keep look-alike models separate, and give the main critique in one line.

---

### 10. How Social Media is Changing Who You Are (rQ-E9ero8ZU, 2025-10-04, 13:36, 146,561 views)

Likes 5,011, comments 196. Sponsor: Jaro Education (Dr MGR institute online degrees; description tinyurl link). Description: no sources. 25% of lines `[unclear]`.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [0:00]-[0:39] | at a cafe everyone dresses the same (lines partly unclear) | own observation | personal experience | NONE | own | 3 |
| [0:42]-[0:46] | he recently started reading about it | "padikka aarambithen" | none | VAGUE | unnamed reading | 3 |
| [0:59]-[1:29] | earlier humans copied within a tribe of about 100 (line unclear) | none | academic theory (implied) | NONE | lead: Dunbar's number (about 150) | 3 |
| [1:35] | access to 8 billion people | none | multilateral (implied) | NONE | UN DESA (population); DataReportal for social media users | 1 |
| [2:25]-[2:58] | neuron mirroring makes us copy (chapter; lines unclear) | none | academic theory (implied) | NONE | Rizzolatti et al. 1996, mirror neurons (lead) | 2 |
| [5:20]-[6:24] | Rogers Diffusion of Innovation: innovators 2.5%, early adopters 13.5%, then majority and laggards | "Rogers Diffusion of Innovation Model" | book | NAMED | Everett Rogers, Diffusion of Innovations (1962) | 1 |
| [5:58]-[6:01] | early bitcoin holders' value is insanely high | none | none | NONE | price history (CoinMarketCap) | 2 |
| [7:43]-[7:54] | top performers who stand out get 1.5-2x the merit and bonuses | "a stat from Aon [?]" | consultancy report | NAMED (uncertain) | lead: Aon Salary Increase and Turnover Study, India (aon.com) | 2 |
| [8:01]-[8:07] | a 6 LPA grad could earn 9-12 LPA in year one | own maths | own calculation | NONE | derived from the Aon line | 3 |
| [8:21] | the 5% who stand out | none | none | NONE | no source | 3 |
| [10:08] | skill stacking (separate video) | own video | personal experience | NAMED | own video 1PtRiRbdQ2s | 3 |
| [4:38]-[5:11] | sponsor: institute 30+ years old, NAAC A+, UGC-entitled online degrees | sponsor | company claim | NAMED | UGC DEB list (deb.ugc.ac.in); NAAC (naac.gov.in) | 3 |

**B. Unsourced load-bearing numbers**
- The stake: 1.5-2x [7:54] (named, `[?]`) turned into 9-12 LPA [8:07].
- The promise: "that 5%" [8:21].
- The scale: 8 billion [1:35].

**C. Research moves**
- Personal field observation (cafe).
- Unnamed reading (research confession).
- One named model (Rogers) shown as a graph.
- One consultancy statistic (Aon) translated into rupees.
- Own video cross-link and own framework (24-hour audit, skill stacking, 1:8).
- **Anchor document:** none.

**D. Research path reconstruction (I)**
1. Observation in a cafe.
2. Query "losing individuality social media" (essays, videos).
3. Mirror neurons explainer.
4. Diffusion of Innovations curve (marketing blogs).
5. "differentiate at work pay" (Aon survey coverage in ET or Mint).
6. Translate into Indian fresher salaries.
7. Build the escape route from his own habits.

**E. Suspect claims**
1. **(TOP)** [7:43]-[8:07] Aon's "1.5 to 2 times the merit and bonuses" becomes "6 lakhs ... 9 to 12 lakhs". Why: the Aon multiple is about salary increments for top performers (lead); applying it to the whole salary inflates the stake. Type: wrong base. Check: Aon India Salary Increase Survey (top-performer increment multiple).
2. **(TOP)** [6:26]-[6:46] Rogers applied to say that if you learned something online, you are a laggard copying something dead. Why: the curve describes when people adopt an innovation, not whether a trend is dead; laggards are a share of adopters. Type: misapplied model. Check: Rogers, Diffusion of Innovations (5th ed., 2003).
3. **(TOP)** [2:25]-[2:58] "neuron mirroring" makes us clones. Why: human mirror-neuron claims about imitation are contested (lead: Hickok 2014); the lines are unclear, so check the audio first. Type: contested science as fact.
4. [1:35] "access to over 8 billion people". Why: social media users are about 5 billion (lead). Type: overstated scale.
5. [8:21] "that 5%". Type: invented percentage.
6. [4:38] "Dr MGR [?] research and educational institute". Why: the name is "Dr. M.G.R. Educational and Research Institute" (lead). Type: minor name slip.

**F. Story bank**
- **Real incidents and scenes:** the cafe observation, 0-5% (hook scene); bitcoin early adopters, 44% (proof); his own talent-stack video, 75%.
- **Analogies**
  - "ellaarum oru same role-kku audition povadhu maadhiri" [0:39] -> sameness. Strong.
  - Clones; laggards who join "when it's basically dead" [6:24].
  - Evolutionary vs revolutionary [11:57]-[12:10].
  - Change a podcast's language [12:14]-[12:17] -> evolve a format (I: this is the channel's own model, English formats retold in Tamil).
- **Worked examples:** 6 LPA vs 9-12 LPA; the 24-hour audit (list 5-10 creators [9:08]); coding plus psychology [11:02].
- **Twists and knots:** "idhai patri thaan indha video-vil pesappogiren" [0:55] opens; "enna oru periya periya problem ippo-nnu neenga ketkalaam" [4:00] (objection); "be a part of that 5%" [8:21] opens; closes with three steps.
- **Emotion and humour:** "naanum appadi thaan irundhen" [4:05]; fear of being invisible.

**G. Language bank**
- "ellaarum oru same role-kku audition povadhu maadhiri" [0:39]
- "naan recent-aa oru vishayam padikka aarambithen" [0:42]
- "and that is dangerous" [1:35]
- "enna oru periya periya problem ippo-nnu neenga ketkalaam." [4:00]
- "naanum appadi thaan irundhen" [4:05]
- "let's understand the real cost of being a clone" [5:13]
- "You're always one step behind" [5:17]
- "But it's not easy to be an innovator" [5:46]
- "when it's basically dead" [6:24]
- "this is actually a stat from Aon [?]" [7:43]
- "I'm going to share with you the escape route" [8:26]
- "I don't know if all of this will resonate" [8:31]
- "then you will become irreplaceable" [11:15]
- "don't try to exactly copy" [12:08]
- "try to evolve that into a better thing" [12:10]

**H. What a copycat would miss:** the cafe scene and the "audition" metaphor carry the first minute; the rupee stake comes too late (8:01) and in English, which helps explain the middling result (stage 1 view).

**I. Loophole and fix:** one consultancy number applied to the wrong base, and two models stretched. **Rule:** when you turn a report's multiple into rupees, apply it to the same base the report measured (increment, not salary), and show the sum on screen.

---

## Batch summary (group 3, 10 videos)

### 1. Source-type table (E, counted from the 216 ledger rows above)

| source type | rows | of which implied (no source said) | NAMED | VAGUE | NONE |
|---|---|---|---|---|---|
| none (no real source exists, or rhetoric) | 34 | n/a | 0 | 5 | 29 |
| company claim (incl. sponsor claims, MITCs, brand facts) | 22 | 15 | 5 | 2 | 15 |
| regulator (RBI, FIDE, ECI, SEBI) | 18 | 13 | 6 | 0 | 12 |
| interview (experts, players, parents) | 17 | 0 | 10 | 0 | 7 |
| law (statutes, Constitution, tax rules) | 16 | 15 | 1 | 0 | 15 |
| academic paper | 14 | 7 | 4 | 4 | 6 |
| personal experience | 12 | 0 | 3 | 1 | 8 |
| news | 11 | 10 | 1 | 1 | 9 |
| book | 11 | 9 | 3 | 1 | 7 |
| academic theory | 10 | 5 | 0 | 5 | 5 |
| govt statistic | 9 | 9 | 0 | 0 | 9 |
| govt report | 7 | 7 | 0 | 0 | 7 |
| own calculation | 6 | 0 | 0 | 0 | 4 (+2 n/a) |
| field visit/vox pop | 5 | 0 | 1 | 0 | 4 |
| multilateral (UN, UNODC, UNICEF) | 5 | 4 | 1 | 0 | 4 |
| social media (Reddit, YouTube creators, Andrew Tate) | 4 | 0 | 4 | 0 | 0 |
| survey | 4 | 4 | 0 | 0 | 4 |
| official statement | 3 | 0 | 2 | 1 | 0 |
| documentary | 3 | 0 | 1 | 2 | 0 |
| own check (Amazon price, ChatGPT check) | 2 | 0 | 2 | 0 | 0 |
| own experiment | 1 | 0 | 1 | 0 | 0 |
| court/judgment | 1 | 1 | 0 | 0 | 1 |
| consultancy report (Aon) | 1 | 0 | 1 | 0 | 0 |
| **total** | **216** | | **46 (21%)** | **22 (10%)** | **146 (68%)** |

**What the table says (E, then I):**
- 68% of the claims carry no attribution at all; 10% carry a soft one ("solraanga", "research padi", "oru study-la").
- **67 of the 146 unattributed claims have a tier-1 home** that could have been named on air (NCRB, MoSPI, ASI, FIDE, ECI, RBI, UNICEF, the statutes). The data exists; the channel just does not say where it came from.
- Only **15 rows (7%) name a tier-1 document or dataset**, and several are named loosely: "RBI ... solliyirukkaanga" [206d 2:57], "FIDE-oda handbook" [4Ix0 4:52], "Stanford [?]" [d0VG 5:52], "Nature Scientific Reports" with no author [206d 17:42], "UNODC ... report padi" [d0VG 6:50].
- **Govt statistics and govt reports are never named** (16 of 16 rows NONE): 11.19%, 39,000 factories, 31,516 cases, 27-30% conviction, 59.06% turnout.
- **Interviews are the best-attributed type** (10 of 17 NAMED). I: the channel's real research strength is access (experts, players, parents, sponsor campuses), not documents.
- **Descriptions:** only 1 of 10 descriptions gives a real reference (206d: ICICI interest-rate blog plus a prompt doc). ahGW credits the expert's LinkedIn. The other 8 list sponsors and affiliates only.

**Per video (E):**

| id | ledger rows | NAMED | VAGUE | NONE | tier 1 / 2 / 3 |
|---|---|---|---|---|---|
| ahGWxR7SPY4 | 36 | 9 | 4 | 23 | 14 / 5 / 17 |
| 4Ix09pTY6BY | 39 | 12 | 3 | 24 | 23 / 10 / 6 |
| Q9Jw_QdRd5I | 15 | 2 | 2 | 11 | 4 / 4 / 7 |
| iYBzPI0sHx4 | 16 | 4 | 0 | 12 | 7 / 1 / 8 |
| d0VGwJeFVwA | 25 | 4 | 4 | 17 | 12 / 8 / 5 |
| 206djWHGLlQ | 29 | 5 | 3 | 20 | 15 / 6 / 6 |
| g59y0PV86_0 | 21 | 2 | 1 | 17 | 8 / 4 / 8 |
| 81FB1ni4CQ4 | 15 | 2 | 4 | 9 | 5 / 5 / 5 |
| enjynopqx3w | 8 | 2 | 0 | 6 | 2 / 1 / 5 |
| rQ-E9ero8ZU | 12 | 4 | 1 | 7 | 2 / 3 / 7 |

### 2. Top named sources (named 2+ times, or very important once)

| source | used for | videos | real home |
|---|---|---|---|
| FIDE (titles, handbook, norms) | GM and IM rules, title body | 4Ix0 [3:17], [4:52] | fide.com; handbook.fide.com (Title Regulations); ratings.fide.com |
| CIBIL | utilisation, score damage, future loans | 206d [22:41], [22:59], [28:09] | cibil.com (TransUnion CIBIL) |
| MITC (most important terms and conditions) | "MITC decides everything" | 206d [26:33], [27:52] | each issuer's MITC PDF; RBI Master Direction 2022 |
| RBI | 15 days to pay after the statement | 206d [2:57] | RBI Master Direction, Credit Card and Debit Card, 21 Apr 2022 (rbi.org.in) |
| ECI website and ECINet app | candidate cases, education, background | iYBz [10:09]-[10:20] | eci.gov.in; affidavit.eci.gov.in; ECINet app |
| UNODC | rape rates per 100,000 by country | d0VG [6:50] | dataunodc.un.org |
| "Stanford [?]" | Kenya programme outcomes (74%, 46%) | d0VG [5:52] | lead: Stanford Medicine evaluation (Keller et al. 2017) |
| "Nature Scientific Reports" | fMRI study on card spending | 206d [17:42] | lead: Banker et al. 2021, Scientific Reports |
| Zoho (employer and sponsor) | work stories, sponsor tool, women's cab escort | Q9Jw [5:12], [5:39]; g59y [9:38] | own experience; zoho.com |
| Aon [?] | 1.5-2x merit for standouts | rQ-E [7:43] | lead: Aon Salary Increase and Turnover Study, India |
| Rogers Diffusion of Innovation | adoption curve | rQ-E [5:20] | Rogers, Diffusion of Innovations (1962; 5th ed. 2003) |
| Bruce Alexander (Rat Park) | connection beats addiction | 81FB [6:53] | Alexander et al. 1978, 1981 |
| Dunning-Kruger | confidence vs competence | enjy [0:23] | Kruger and Dunning 1999, JPSP |
| Seth Godin | "for everyone = for no one" | ahGW [11:07] | This Is Marketing (2018) |
| Major General Indrabalan (Indian Army) | four leader tests | iYBz [5:49]-[8:26] | own interview |
| Harish (branding expert, 270+ brands) | brand formula, character | ahGW [0:59], [20:14] | own interview; linkedin.com/in/harishvenkatesh (from description) |
| Gukesh, Goofygen, Sarvanika's family, Harikrishnan | chess testimony | 4Ix0 | own interviews |
| Reddit r/CreditCardsIndia; ChatGPT | community intelligence; MITC check | 206d [27:02], [26:52] | reddit.com/r/CreditCardsIndia; prompt doc (from description) |
| ChessBase India, Chess.com, Samay Raina | online chess boom | 4Ix0 [11:52]-[12:17] | chessbase.in; chess.com; YouTube |
| **Unnamed but used exactly** | NCRB 31,516 (2022), conviction 27-30% | d0VG [6:42], [8:22] | NCRB, Crime in India 2022 (ncrb.gov.in) |
| **Unnamed but used exactly** | TN growth 11.19%, 39,000 factories | ahGW [3:26], [3:36] | MoSPI state GSDP; Annual Survey of Industries |

### 3. Research-move table (E: count of videos using each move)

| research move | videos | ids |
|---|---|---|
| personal experience as proof | 7 | Q9Jw, iYBz, 206d, g59y, 81FB, enjy, rQ-E |
| research confession on air ("padichappo", "internet-la thedi") | 6 | ahGW [0:57], 4Ix0 [0:56], iYBz [5:49], d0VG [13:07], 81FB [5:28], rQ-E [0:42] |
| academic paper or theory (named or implied) | 7 | Q9Jw, iYBz, d0VG, 206d, 81FB, enjy, rQ-E |
| regulator rule or document | 4 | 4Ix0 (FIDE), 206d (RBI, MITC), g59y (tax, EPF), iYBz (ECI) |
| own worked calculation in rupees | 4 | ahGW (₹ conversion), 206d (interest, EMI), g59y (CTC), rQ-E (salary) |
| expert or participant interview | 3 | ahGW, 4Ix0, iYBz |
| govt statistic (always unnamed) | 3 | ahGW, iYBz, d0VG |
| field visit or vox pop | 3 | ahGW (Ambattur, DOT campus), iYBz (school), rQ-E (cafe) |
| history timeline | 2 | ahGW (Chola, Keezhadi), 4Ix0 (Bannister, Anand, Deep Blue) |
| news peg clip | 2 | ahGW (PM), iYBz (poll date) |
| sponsor woven into the research or the fix | 4 | ahGW (campus as source), Q9Jw (to-do fix), enjy (friend's investing), g59y (insurance chapter) |
| cross-country comparison | 1 | d0VG (Kenya, Germany, France, UNODC) |
| composite fiction or skit | 2 | d0VG (Megha), 206d (statement skit) |
| own field experiment | 1 | iYBz |
| marketplace or price check | 1 | ahGW (Amazon) |
| documentary clips (offender voices) | 1 | d0VG |
| community intelligence and AI check | 1 | 206d (Reddit, ChatGPT) |
| Tamil classic or heritage anchor | 2 | 81FB (Purananuru), ahGW (Keezhadi, Chola) |
| civic tool pointer | 1 | iYBz (ECI app) |

**I:** the channel researches by *access* (people, places, sponsors) and by *reading explainers*, not by opening primary documents. It never shows a document on screen in these 10 transcripts.

### 4. Error-pattern table (78 suspect claims across the 10 cards)

| error type | count | videos (with number of hits) |
|---|---|---|
| mixed definitions, units, base, population or subset | 12 | d0VG x4, g59y x3, 4Ix0, Q9Jw, iYBz, enjy, rQ-E |
| unsourced or viral number, ranking or superlative | 9 | ahGW x2, d0VG x2, 206d x2, Q9Jw, 81FB, rQ-E |
| false or inflated comparison, stretched anecdote or quote, unsupported title | 9 | ahGW x4, 4Ix0, d0VG, g59y, enjy, rQ-E |
| internal contradiction, rounding, arithmetic or slip | 7 | g59y x3, 206d x2, 4Ix0, 81FB |
| myth, legend, rumour or contested science told as fact | 6 | 4Ix0 x2, Q9Jw x2, 81FB, rQ-E |
| wrong date, chronology, place or name | 6 | d0VG x2, 81FB x2, ahGW, rQ-E |
| misattributed quote or source, mislabelled or merged studies | 5 | 206d x2, ahGW, d0VG, 81FB |
| outdated or missed law, wrong jurisdiction, missing the rule | 4 | iYBz x2, g59y x2 |
| oversimplified mechanism, folk neuroscience | 4 | Q9Jw x2, iYBz, 206d |
| missing date or definition on a live number | 3 | ahGW, 4Ix0, iYBz |
| single study as law, missing dissent, cherry-picked research | 3 | Q9Jw, d0VG, enjy |
| misapplied or mixed models, leaky analogy | 3 | 206d, enjy, rQ-E |
| anecdote as evidence, unverified detail, invented attribute | 3 | 4Ix0, iYBz, enjy |
| hidden assumption, sponsor claim unverified | 2 | 206d, g59y |
| possible caption error | 2 | ahGW, 4Ix0 |

**The 10 most load-bearing suspects for Layer 2 (TOP picks, ranked by how much of the video rests on them):**
1. d0VG [7:13]: "15%" report to police (likely NFHS-5 help-seeking from anyone, not police).
2. 206d [15:43]: "80 to 90 percentage" pay only MAD (no source).
3. 206d [19:04]: "meta analysis ... 70%" (likely one experiment; meaning shifts).
4. rQ-E [7:43]-[8:07]: Aon increment multiple applied to the whole salary.
5. g59y [2:10]: HRA 50/40% is a tax-exemption cap, not a payout.
6. g59y [1:32]: "market standard 45-50%" basic misses the Code on Wages 50% rule.
7. 81FB [6:53]: Rat Park retold as settled, with a dying rat.
8. Q9Jw [2:47]: 30,000-35,000 decisions a day (viral).
9. ahGW [2:03]-[2:16]: Keezhadi date and "people in caves" contrast.
10. iYBz [9:34]: state election said to decide Union subjects (internet, tax, petrol).

### 5. Best of the batch

**Best 10 analogies**
1. Friend lends ₹10,000 + 5,000 + 2,000, then gives 15 more days (206d [3:28]-[3:57]) -> billing cycle, grace, interest twist, MAD. One analogy carries 30 minutes.
2. You pay Apple for its IP, not for glass and silicon (ahGW [7:39]-[7:47]) -> what IP is worth.
3. Laptop with 100 tabs open overheats (Q9Jw [2:09]-[2:28]) -> mental fatigue.
4. Caffeine is a block parked in front of the receptor (Q9Jw [7:31]-[7:34]) -> why coffee crashes.
5. Government is plumbing: noticed only when it breaks (iYBz [9:45]-[9:48]) -> why your vote matters.
6. "invisible-aana cage" we build around ourselves (81FB [7:45]) -> callback to the rat's cage.
7. Everyone auditioning for the same role (rQ-E [0:39]) -> social-media sameness.
8. One biscuit factory, three brands, three market sizes (ahGW [15:07]-[16:13]) -> segmentation decides revenue.
9. Children learn the board like a mother tongue (4Ix0 [1:36]) -> early pattern learning.
10. "namma family-oda safety ... HR kaiyila" (g59y [3:56]) -> job-linked insurance.
- Honourable mention: "alcohol does not create intent, it removes restraint" (d0VG [10:34]); "it is our oor Amazon" (ahGW [20:48]).

**Best 10 real incidents and scenes**
1. Bannister's 1954 mile and the runner 46 days later (4Ix0 [0:00]-[0:17]).
2. A chess mother's suitcase with an induction stove and rice (4Ix0 [7:58]-[8:04]).
3. A child loses a winning game, cries across the hall, fever next day (4Ix0 [9:10]-[10:17]).
4. A New York shirt with the Murugan Om symbol at $1,100 [?] vs ₹200 at home (ahGW [7:47]-[8:28]).
5. Karur moringa sold abroad, ₹300-400 per 100 g on Amazon (ahGW [6:43]-[6:56]).
6. The school election: PT sir's "weekly thrice" promise (iYBz [3:09]-[3:51]).
7. A godman with 400 ashrams and 40 schools, two life terms (d0VG [8:53]-[9:05]).
8. Kenya's school programme: boys taught to step in (d0VG [5:14]-[6:01]).
9. The Zoho email stuck on the manager's approval (Q9Jw [5:39]-[5:54]).
10. The akka's 62 LPA offer that credited less than a 28 LPA one (g59y [0:00]-[0:29]).
- Honourable mention: Samay Raina's chess streams (4Ix0 [12:05]); Coca-Cola's broken-bottle brief (ahGW [18:05]).

**Best 15 phrases (under 10 words, exact)**
1. "aana inga oru twist irukku" (ahGW [0:28])
2. "And he is right" (ahGW [0:17])
3. "So, let's get right into the system." (ahGW [1:25])
4. "Appadithaan naanum ninaithen" + "Aanaal athu unmai illa" (ahGW [10:25], [10:28])
5. "and angathaan kathaiye aarambikkuthu" (4Ix0 [0:13])
6. "ithu simple-aaga sollavendum appadindraal" (4Ix0 [3:12])
7. "Namma brain yen oru nalla vishayatha villain-aa paakkudhu" (Q9Jw [0:34])
8. "Prachanai ennannaa" (Q9Jw [2:31])
9. "Enmela kovappaduvadharkku munnaala idha muzhusaa paarunga" (iYBz [3:01])
10. "Idhellam naanum solliyirukken" (iYBz [9:29])
11. "Ippo sollunga Who is the rapist?" (d0VG [4:12])
12. "Naan solvadhu neenga nambalainnaa" (d0VG [11:36])
13. "But inga thaan oru periya twist vaikkuraan" (206d [10:55])
14. "Credit card inga villain illa" (206d [28:01])
15. "but this is where it gets interesting" (g59y [5:44])
- Also: "idhula enna oru catch appadinna" (g59y [3:22]); "aanaal enna solven appadinna, let it scream" (81FB [12:41]); "It's one day or day one." (206d [30:27]).

### 6. Batch language bank (the voice kit)

**Marker counts across the 10 transcripts, clean lines only (E, regex count; Tanglish spelling varies, so treat as floors):**

| marker | uses | files | job |
|---|---|---|---|
| "appadinna / apdinna / appadinnaa / appadindraal" | 210 | 10 | the glue: "if", "that means", sets up the next step |
| "so" | 175 | 10 | consequence; starts most new beats |
| "but" | 133 | 10 | English turn |
| "aanaa / aanaal / aana" | 127 | 9 | Tamil turn (opens each knot) |
| "in fact" | 32 | 8 | escalation, adds a stronger proof |
| "solraanga / solvaanga / solluvaanga" | 25 | 8 | soft sourcing ("they say") |
| "ennannaa / ennanna" | 21 | 8 | reveal ("what it is, is...") |
| "for example" | 17 | 8 | example cue |
| "Sari" | 17 | 6 | chapter turn ("okay, now") |
| "let's say" | 13 | 6 | hypothetical |
| "simple-aa / simple-aaga" | 12 | 8 | simplifier cue |
| "bayangaram" | 12 | 6 | intensifier |
| "correct-aa" | 12 | 4 | check-in nod |
| "inga dhaan / angathaan" | 7 | 4 | "this is where" twist marker |

**Address forms and voice (E, word counts on clean lines: "you" words vs "we" words)**
- Q9Jw 11 vs 79; ahGW 15 vs 93; iYBz 10 vs 35; d0VG 11 vs 26; 81FB 57 vs 90; 206d 121 vs 152; g59y 93 vs 50; 4Ix0 25 vs 14 (interview-led); rQ-E 67 vs 24; enjy 99 vs 3.
- I (grade C, n = 10, confounded with era and English share): the two weakest videos (enjy 49,674; rQ-E 146,561) are the English-heavy, "you"-heavy ones; the three strongest narrated videos (Q9Jw, d0VG, iYBz) talk as "namma". Matches MASTER_DECODE 7.9.
- Kin and street forms: "akka" (g59y [0:00]), "andha anna kitta pesanum" (81FB [4:32]), "dei" in a joke (ahGW [8:22]), "Sir / ma'am" from kids (iYBz). No "nanbargale"-style crowd address.

**Turn words and twist announcers**
- "aana inga oru twist irukku" (ahGW [0:28]); "But inga thaan oru periya twist vaikkuraan" (206d [10:55]); "inga dhaan aarambikkudhu" (iYBz [2:39]); "and angathaan kathaiye aarambikkuthu" (4Ix0 [0:13]); "but this is where it gets interesting" (g59y [5:44]); "idhula enna oru catch appadinna" (g59y [3:22]); "Aanaa idhoda innoru side ennannaa" (Q9Jw [3:42]).

**Simplifier and teacher cues**
- "ithu simple-aaga sollavendum appadindraal" (4Ix0 [3:12]); "Idhu romba simple-aa purinjukkiradhukku" (Q9Jw [2:08]); "Idhu innum simple-aa purinjukkuradhukku" (206d [3:28]); "Athai migavum simple-aaga muraiyaaga solgiren" (ahGW [18:38]); "evlo simple-aa Tamil-la solla mudiyumo naan try panren" (iYBz [6:36]); "I will explain it clearly" (g59y [6:56]).
- "Mudhalla idha gavanichukonga" (g59y [1:57]); "Intha oru vishayathai therinthukollungal" (ahGW [12:30]); "so inga correct-aa purinjukka vendiyadhu" (Q9Jw [7:36]); "nalla kavanichukkonga" (206d [23:25]).

**Hedges and soft sourcing**
- Hearsay "-aam": "weak aagittae irukkuthaamaa" (ahGW [0:14]); "decisions [?] edukkuraanaam" (Q9Jw [2:47]); "useless-aa irukkaanaam" (81FB [5:38]).
- "or something like that ninaikkuren" (ahGW [7:47]); "naan ninaichukkiren" (iYBz [5:05]); "I think adhu romba oru nalla vishayam" (d0VG [6:40], ironic); "my belief is" (rQ-E [8:33]); "chances irukku" (g59y [1:49]; 206d [23:06]).
- Soft source verbs: "report padi" (d0VG [6:50]); "research padi" (d0VG [10:47]); "oru study-la" (81FB [6:34]); "Oru meta analysis-la" (206d [19:04]).

**Rhetorical questions**
- "How did this all happen?" (4Ix0 [0:54]); "Aanaal unmaiyil branding-na enna?" (ahGW [17:29]); "So, namakku ennadhaan solution?" (Q9Jw [4:49]); "endru sonnaa nambuveengalaa?" (d0VG [5:01]); "nyaabagam irukkudhaa" (206d [19:01]); "Ennadaa kamminu solrennu ketteengannaa" (d0VG [6:47]); "but aana idhu adhanaala mattum dhaanaa" (81FB [4:01]); "enna oru periya periya problem ippo-nnu neenga ketkalaam" (rQ-E [4:00]).

**Self-inclusion and confession (the trust devices)**
- "Appadithaan naanum ninaithen" (ahGW [10:25]); "naanum appadi thaan irundhen" (rQ-E [4:05]); "Idhellam naanum solliyirukken" (iYBz [9:29]); "indha rendu [?] gang-laiyume irundhirukken" (81FB [0:39]); "Aanaa enakku indha oru vishayam mattum puriyavilla" (Q9Jw [0:18]); "Aanaa enakku puriyudhu" (Q9Jw [4:47]).

**Fairness disclaimers (before or after every critique)**
- "namma fail aayittom ... ennoda intent illa" (ahGW [21:08]); "Naan inga complain-ellam panna varala" (iYBz [9:17]); "Sollavum koodaadhu" (iYBz [8:33]); "manipulate panraanga-nu naan solla varala" (g59y [9:36]); "so idhu correct, idhu thappu appadinnu illa" (g59y [8:21]); "Credit card inga villain illa" (206d [28:01]); "not all men, neenga rapist illa" (d0VG [13:17]); "but there is nothing wrong in selling courses" (enjy [6:54]).

**Proof dares (hand the proof to the viewer)**
- "endru sonnaa nambuveengalaa?" (d0VG [5:01]); "Naan solvadhu neenga nambalainnaa" (d0VG [11:36]); "Naa solradhu edhuvume periya secret-laam illa" (d0VG [9:45]); "idhai kelunga" (d0VG [4:45]).

**Openers and launch lines**
- "So, let's get right into the system." (ahGW [1:25]); "Let's see how it goes." (4Ix0 [1:18]; Q9Jw [0:48]); "with your host, Epaphra" (Q9Jw [0:48]); "So, first oru basic vishayathula irundhu aarambikkalaam" (206d [1:05]); "make sure you watch the video till the end" (g59y [1:05]); "I'm a storyteller, business owner and a podcast host" (81FB [1:19]).

**Sponsor in and out**
- In: "Adhukku munnaadi indha video-va sponsor panradhu" (Q9Jw [1:27]); "By the way intha video-va ungakitta correct-aa poi serkkurathukku" (ahGW [13:31]); "that's when I learned about the platform" (enjy [5:51]); "And this video is powered by Jaro Education." (rQ-E [0:57]).
- Out: "Now back to the video." (ahGW [14:10]); "now back to the video" (Q9Jw [1:51]); "Now, coming back to the video" (enjy [6:35]); "let's understand the real cost of being a clone" (rQ-E [5:13]).

**Closers and CTAs**
- "It's one day or day one." (206d [30:27]; g59y [10:40]; 81FB [13:36]).
- "useful-aa irundhaa mattum naan ... share panna varugiren" (206d [30:21]; g59y [10:31]): scarcity before subscribe.
- "en per avlo easy illa" (g59y [10:39]): the hard-to-search name joke.
- "make sure you subscribe to Explore with Epaphra" (206d [30:27]; g59y [10:35]).
- Share ask tied to an event: "Kandippaa indha video-va election munnaadi avangalukku anuppunga" (iYBz [10:07]).
- Action ask: "thayavuseidhu andha action edunga" (81FB [13:34]).
- Comment harvest: questions compiled into a pinned comment (206d [29:39] line); "comment-la sollunga" (81FB [13:25]); sequel bait "TDS patthi oru thani video venum endraal comment pannunga" (g59y [5:02]).
- Identity close: "It's time they knew our name" (ahGW [21:46]); "Let's live our life to the fullest" (Q9Jw [8:18]); "so it's very very close to life" (4Ix0 [15:52]).

**Code-switch pattern (I, from all 10 reads):** Tamil carries the story, the turn and the feeling; English carries the term, the number and the aphorism ("but only if you pay it back", "alcohol does not create intent", "MITC decides everything"). The English aphorism usually comes right after a Tamil build-up, as the line to remember.

### 7. Five rules for the research skill (each proved by this batch)

1. **Name the primary body and year on air for every hard number.** 146 of 216 claims carry no attribution, and 67 of those had a tier-1 home ready to name (NCRB in d0VG; MoSPI and ASI in ahGW; FIDE count in 4Ix0; ECI turnout in iYBz). Evidence: all 10 ids.
2. **No "X% of people" line without an Indian dataset; trace viral figures to their origin first.** Failed here: 80-90% revolvers (206d), 30,000-35,000 decisions (Q9Jw), 15% reporting (d0VG), "the 5%" (rQ-E), 22-month tenure (g59y), "most lonely generation" (81FB).
3. **Run a definition check on every number: same unit, base, population, jurisdiction and date.** Failed here: HRA cap vs payout (g59y), help-seeking vs police reports (d0VG), increment vs whole salary (rQ-E), voter count vs turnout share and state vs Union powers (iYBz), GM norms vs "any 3 conditions" (4Ix0), UNODC rates across legal definitions (d0VG).
4. **For science, name the study (authors, year, journal, design), say "one study" when it is one, and give the main dissent.** Failed here: glutamate and "fatigue is an emotion" (Q9Jw), Rat Park (81FB), Dunning-Kruger merged with the competence ladder and no artefact critique (enjy), porn research (d0VG), one experiment called a "meta analysis" (206d), mirror neurons (rQ-E), the Bannister "doctors said he'd die" legend (4Ix0).
5. **Check laws, rules and quotes against the current primary text on the publish date, and re-add every worked example.** Failed here: Code on Wages and gratuity updates (g59y), NOTA rule (iYBz), FIDE title rules (4Ix0), the Ambani quote (ahGW), Spotlight as a "Netflix series" (d0VG), the vesting contradiction (g59y). Passed here (the model to copy): the dated interest maths and the no-cost EMI sum in 206d, both correct to the rupee.

### 8. Five rules for the script skill (each proved by this batch)

1. **Open on a felt contradiction from the viewer's own day, answer the title early, then run small "aanaa" knots.** Q9Jw answers at 14% and is the batch's top-viewed video (391,297); g59y opens on the 62 vs 28 LPA paradox; 206d's skit question closes at 44%. Each knot closes with a physical picture (laptop, battery, block).
2. **Build one worked example and reuse it across the whole video, with dates and rupee sums.** 206d reuses one friend loan three times; g59y runs two offer letters end to end; ahGW's one biscuit factory shows three segments.
3. **Put real people on camera for the emotional peak, and order reveals from least to most obvious, one number per reveal.** 4Ix0's parents (₹230 board, suitcase stove, hallway tears); iYBz's kids explaining their votes; d0VG's nine suspects revealed in reverse order of obviousness.
4. **Speak as "namma" about shared problems; keep English for terms and the one aphorism.** E: Q9Jw 79 "we" vs 11 "you", ahGW 93 vs 15, iYBz 35 vs 10; the weakest, enjy, is 3 vs 99 and mostly English (49,674 views). Grade C (direction only).
5. **Say a fairness or self-inclusion line around every critique, and make the sponsor a research site or a fix step.** "Appadithaan naanum ninaithen" (ahGW), "Idhellam naanum solliyirukken" (iYBz), "Credit card inga villain illa" (206d), "not all men" (d0VG); sponsor as campus (ahGW), as the to-do fix (Q9Jw), as the friend's platform (enjy).

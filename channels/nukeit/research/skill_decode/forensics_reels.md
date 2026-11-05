# NukeIt reels: Layer 1 forensics (sources, research path, errors, story bank, language bank)

Layer 1 reader output for the channel-skills build (`docs/skill_build_log/01_forensics_brief.md`). Analysis only.

## How to read this file

- **Scope:** all 68 reels in `channels/nukeit/transcripts/reels_68_tanglish.txt`, read in full, every word. 47 unique scripts plus 21 re-cuts (`channels/nukeit/data/reel_labels.tsv`). Re-cuts get a short card that points to the best version and lists only what changes.
- **What is new here:** the earlier cards (`channels/nukeit/research/strategy_decode/cards/reels_*.md`), the playbook and `research_method.md` section 1 already cover structure, hooks, CTAs and 18 known errors. This file adds the source ledger (with the real home of each fact), unsourced load-bearing numbers, research moves and paths, new suspect claims, and the story and language banks. Known errors are only pointed to ("logged").
- **Dates and times:** from `channels/nukeit/data/reel_post_times_ist.tsv` (IST). Views as of the 20 Oct 2026 pull.
- **Timestamps** `[~m:ss]` are estimates: word position / total words x reel length (about +-2 s). Reels have no real timing.
- **Quote rule:** quotes are under 10 words and come only from sentences with no `[unclear]` tag. Lines that carry an `[unclear]` tag are paraphrased and marked "(paraphrased)". No song lyrics appear in these reels.
- **Tags:** statements about what a reel says are **E** (evidence from the transcript or data files). "(lead)" marks **I**: our best guess at the real source or the right value, from memory, not verified; Layer 2 must check it. "X:" marks one of the 4 quick web checks the brief allows (done 4 Nov 2026, URL given). Everything else in E, F, H and I is our reading (**I**).
- **Ledger columns:** source type uses the brief's list ("regulator" also covers laws and official rules; "founder/official statement" also covers a company's own product page, press release or case study; "none" means no source and no clear document). Attribution: NAMED, VAGUE or NONE. Tier: 1 primary, 2 reliable secondary, 3 weak or unknown.
- **Card order:** by view rank, as in the transcript file.

---

### 1. Karex condom moat (DY4a2CzPWzz, 28 May 2026, 52s, 1.7M views)
Skit (Swetha), P1, trend-framed timeless. 47,800 likes, 469 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | One product's demand does not fall in war or inflation | none | none | NONE | own claim; testable on Karex revenue in 2009 and 2020, Karex annual reports on Bursa Malaysia (lead) | 3 |
| [~0:13] | 1 in 5 condoms in the world is made by Karex, Malaysia | none | company filing | NONE | Karex Berhad annual report and investor page (karex.com.my); CEO interviews with Reuters (lead) | 1 |
| [~0:20] | Durex, Lifestyles and "200 plus products" made in its factory | none | company filing | NONE | Karex annual report, OEM and brand section (lead) | 1 |
| [~0:24] | A recent war and supply-chain problem made Karex raise prices | "Recent-a nadandha global war" | news outlet | VAGUE | Euronews, 22 Apr 2026 (cited in `reels_channel_decode_and_trends.md` A.18); Reuters CEO interview (lead) | 2 |
| [~0:34] | No supplier matches Karex quality, so buyers cannot switch | none | none | NONE | own inference; would need market-share and contract data | 3 |
| [~0:39] | This is a "moat", a Warren Buffett idea | Buffett (name sits in an `[unclear]` line) | founder/official statement | NAMED | Berkshire Hathaway shareholder letters, berkshirehathaway.com/letters | 1 |

**B. Unsourced load-bearing numbers:** "5 condom-la, oru condom" (1 in 5, the reveal number); "200 plus"; the size of the price rise is never given.

**C. Research moves:** read one dated news story on a price warning, took company scale from the same coverage, mapped it to an investor concept, turned a share into a ratio a child can picture.

**D. Research path:** news alert on war and condom prices (Euronews / Reuters) -> company profile (Karex investor page, Wikipedia) -> client brand list -> "why can't buyers switch?" (own reasoning) -> Buffett's moat definition -> "name an Indian company" prompt.

**E. Suspect claims**
1. (TOP) "Moat" is claimed from one price warning. Size is not a moat; Karex has a long record of thin margins and price competition from Thai, Chinese and Indian makers (lead). Error type: concept misapplied. Check: Karex net margin FY2015 to FY2025 (annual reports, Bursa Malaysia) and whether the 2026 rise held.
2. (TOP) The price rise is told as done. The April 2026 news was a warning that prices "could rise" (headline wording in decode A.18). Error type: forecast as fact. Check: Euronews 22 Apr 2026 text and later Karex statements.
3. (TOP) "Vaaippe illa" (no chance buyers leave): competitors exist, for example HLL Lifecare in India, Thai Nippon Rubber, Okamoto (lead). Error type: overclaim. Check: WHO/UNFPA prequalified condom maker list.
4. "200 plus products": brands, products and countries may be mixed. Error type: mixed definitions. Check: Karex annual report brand count.
5. Hook "demand never falls": untested. Check: Karex revenue in 2009 and 2020.

**F. Story bank**
- Incident: the world's biggest condom maker warns of war-time price rises (2026) [~45%]; job: proof that the "moat" is live today.
- Analogy: "moat" (a castle ditch that keeps attackers out -> a company rivals cannot attack). Exact as a concept; applied to weak evidence.
- Knots: which product (opens 0:00, closes 0:06); why buyers do not switch (opens 0:30, closes 0:39 with the label).
- Humour: the taboo third rung. The joke is the word itself; nobody has to say a punchline.

**G. Language bank**
- "Petrol? Illa. Alcohol? Illa. Condom? Yes." [~0:06] (guess-kill ladder)
- "Idha first time kelvi padureengana" [~0:08] (lead-in to the follow ask)
- "Appo customers vera supplier kitta poga maattaangala?" [~0:30] (viewer's objection said aloud)
- "Vaaippe illa. Yen?" [~0:34]
- "Idhukku per dhaan moat-nu solluvaanga." [~0:39] (named idea)
- CTA (paraphrased): name an Indian company with such a moat in the comments [~0:48].

**H. What a copycat would miss:** the two "sensible" guesses (petrol, alcohol) are classic crisis goods, so the taboo answer is both a laugh and a logic surprise.

**I. Loophole and fix:** a moat claimed from one news warning. Rule: prove a moat with 5+ years of margins or share, or call it "pricing power, for now".

---

### 2. Men's Underwear Index (DY9aIR1PYSW, 30 May 2026, 47s, 1.1M views)
Skit (Swetha), P1, timeless. 79,100 likes (7.2%, the account's highest rate), 605 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | Boys pay 5000 for shoes but not 400 for underwear | none | personal experience | NONE | everyday observation; MRPs on brand sites (lead) | 3 |
| [~0:07] | A "Men's Underwear Index" exists | none | none | NONE | credited to Alan Greenspan in US press, e.g. NPR (2008-09) (lead) | 2 |
| [~0:12] | In a crisis men cut underwear first because nobody sees it | none | none | NONE | folk theory; US Census / BLS apparel sales 2008-10 to test it (lead) | 3 |
| [~0:21] | It happens in India too | none | none | NONE | Page Industries (Jockey) quarterly results FY24 (NSE filings); Mint / ET 2023 stories on the innerwear slowdown (lead) | 1 |
| [~0:36] | Spending on visible status goods = Conspicuous Consumption | none | book | NONE | Thorstein Veblen, The Theory of the Leisure Class (1899) | 1 |

**B. Unsourced load-bearing numbers:** "5000" and "400" (illustrative, fine); the India claim ("Yes!") has no number at all.

**C. Research moves:** picked a folk indicator from US media, added a second named idea for the "why", used an everyday price pair; no Indian data shown.

**D. Research path:** search "weird recession indicators" -> Underwear Index article -> India check (innerwear company results, business press) -> Veblen for the status-spending "why" -> street price pair -> roast share line.

**E. Suspect claims**
1. (TOP) A folk indicator told as an established rule; evidence that it predicts recessions is thin and anecdotal (lead). Error type: folk claim as fact. Check: the original Greenspan / NPR source; Census apparel sales 2008-10.
2. (TOP) "Indiya-laye idhellaam nadakkudhaa? Yes!" with no data. Error type: unsourced. Check: Page Industries FY24 annual report (volume growth); Rupa, Lux and Dollar results 2023.
3. Two ideas joined as one: cutting hidden spending in a crisis vs spending on visible status goods all the time. Error type: mixed definitions (mild; the reel uses it as a bridge).

**F. Story bank**
- Worked example: 5,000 shoes vs 400 underwear (visible vs hidden spending).
- Knots: "Yen theriyuma? Kanjathanamaa?" opens 0:06, closes 0:07 with the index name; "then how do they spend on phones?" opens ~0:24, closes 0:36 with Conspicuous Consumption.
- Humour: the stingy guess ("Kanjathanamaa?"), the roast share line. The closing joke sits in an `[unclear]` line and is not quoted.

**G. Language bank**
- "Yen theriyuma? Kanjathanamaa?" [~0:06]
- "Illa, idhukku per dhaan Men's Underwear Index." [~0:07]
- "Idhoda logic rombave simple." [~0:10]
- "Indiya-laye idhellaam nadakkudhaa? Yes!" [~0:21]
- "Adhu dhaan pasanga." [~0:26]
- "Idhukku per dhaan Conspicuous Consumption." [~0:36]
- "ore underwear use panra, illa use-e pannaadha andha friend-ukku" [~0:39]

**H. What a copycat would miss:** two named ideas, and the second explains the first (hidden spending is cut, visible spending stays). The share line is a roast people tag friends with.

**I. Loophole and fix:** an "index" with no origin and no Indian data. Rule: say who coined an index and show one Indian data point.

---

### 3. Rich buy ugly paintings to save tax (DZxALKivVOH, 19 Jun 2026, 46s, 198K views)
Skit (Swetha, roles flipped: she knows), P2, timeless. 4,397 likes, 9 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:04] | The rich buy ugly paintings to escape tax | none | none | NONE | US Senate PSI report on the art market (2020); IRS Art Advisory Panel reports (lead) | 1 |
| [~0:08] | Carry 50 lakh cash and you get caught at the airport | none | none | NONE | Customs baggage and currency rules, cbic.gov.in; FEMA limits (lead) | 1 |
| [~0:19] | Inside a storage zone there is no tax (`[unclear]` line, likely a freeport) | none | none | NONE | coverage of the Geneva and Singapore freeports (lead) | 2 |
| [~0:22] | Buy at 1 crore, a report later values it at 50 crore | none | own calculation | NONE | hypothetical | 3 |
| [~0:33] | Donate it to a museum and deduct the full value | "avangaloda government rules padi" | regulator | VAGUE | IRS Publications 526 and 561; Internal Revenue Code section 170, irs.gov | 1 |
| [~0:41] | Not possible in India under section 80G | "section 80G padi" | regulator | NAMED | Income-tax Act section 80G (cash donations only) and its equivalent in the Income-tax Act 2025, incometax.gov.in (lead) | 1 |
| [~0:44] | The reason is in the description | description pointer | none | VAGUE | off screen | 3 |

**B. Unsourced load-bearing numbers:** 50 lakh, 1 crore -> 50 crore (all hypothetical, not tagged as such beyond "For example").

**C. Research moves:** read a foreign tax rule, built a worked example, checked the Indian law for the same trick, sent the "why" to the description.

**D. Research path:** "why do rich people buy art" explainer -> US charitable deduction rules (IRS) -> freeport coverage -> Indian law check (80G) -> example numbers -> description note.

**E. Suspect claims**
1. (TOP) The US deduction is told as unlimited. Gifts of appreciated property to a public charity are capped (a share of income, with carryover), need a qualified appraisal, and big art gifts are reviewed by the IRS Art Advisory Panel; inflating the "report" is fraud (lead). Error type: rule stretched, limits missing. Check: IRS Publications 526 and 561.
2. (TOP) The airport-cash example is smuggling or money laundering, not tax avoidance. Error type: mixed definitions. Check: FATF report on art and money laundering (2023) vs IRS rules (lead).
3. Law renamed: the Income-tax Act 2025 replaced the 1961 Act from 1 April 2026 (lead), so "section 80G" may now carry a new number. Error type: possibly stale law. Check: the new Act's section table.
4. "Platinum vechuruvaanga" sits in `[unclear]` audio: possible caption error.

**F. Story bank**
- Role flip: Swetha answers "Theriyum" (I know); the learner becomes the explainer.
- Worked example: 1 crore painting, a 50 crore "report", a 50 crore deduction; teaches valuation vs price.
- Knot: "why not in India?" is pushed to the description (a known fail: the "why" sent away).

**G. Language bank**
- "Theriyum." [~0:04]
- "Actually, idha panradhe, tax vari-la irundhu thappikkiradhukkaga thaan." [~0:04]
- "Airport-la maattikkuvaanga." [~0:11]
- "For example, US-la oru painting-a 1 crore-ku vaanguvaanga." [~0:22]
- "Adhu value 50 crore-nu oru report-a ready panniduvaanga." [~0:29]
- "India-la section 80G padi panradhu possible illa" [~0:40]

**H. What a copycat would miss:** the ugly painting on screen plus a money motive says "the rich are not fools, they are tax planners" in one look.

**I. Loophole and fix:** a tax trick with no limits or legality. Rule: every tax trick states if it is legal, its cap, and whether it works in India today.

---

### 4. Bank 3% rapid-fire A (DeUQF_4inOe, 10 Oct 2026, 41s, 167K views)
Rapid-fire, P2, teaser for the 10 Oct banks long-form. 3,961 likes, 101 comments.

- Most of the audio is `[unclear]`. The readable words match #10 (same script, posted a day earlier). The ladder answers differ ("2200" here vs "120" in #10): caption differences, not facts.
- **A, B, C, D, E, I:** same as #10 (full ledger there). Load-bearing numbers: 3% and 97%, no source.
- **G:** "Kidaiyaadhu." [~0:10] (the ladder's kill word); "So full video kaana link venumna NUKE-nu comment pannunga." [~0:35]
- **H:** the repeated question is the hook; the reveal funnels to long-form through the NUKE keyword (101 comments).

---

### 5. Taller than your parents (Da5EEuBvBtG, 17 Jul 2026, 43s, 131K views)
Narrator, P3, data peg. 5,239 likes, 40 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:05] | Genes set only your maximum height | none | academic paper | NONE | NCD-RisC, "A century of trends in adult human height", eLife 2016 (lead) | 1 |
| [~0:12] | The first 1000 days decide whether you reach it | none | multilateral | NONE | UNICEF / WHO "first 1,000 days"; Lancet Maternal and Child Nutrition Series (lead) | 1 |
| [~0:18] | A starved body protects heart, lungs, brain and cuts leg growth | none | academic paper | NONE | "brain-sparing" research; leg length as a marker of early nutrition (Bogin) (lead) | 1 |
| [~0:25] | Men aged 15 to 25 are 1.1 cm shorter, as per NFHS (paraphrased) | "NFHS survey padi" | academic paper | NAMED (misattributed) | Choudhary, Das and Ghodajkar, PLOS ONE, 17 Sep 2021, using NFHS data; NFHS reports at rchiips.org/nfhs | 1 |
| [~0:31] | This reflects people born in 2001 | none | own calculation | NONE | own inference | 3 |
| [~0:35] | Taller than your parents = they cared for you more | none | none | NONE | own judgment | 3 |

**B. Unsourced load-bearing numbers:** "2001"; the 1.1 cm figure is sourced only to "NFHS" (the wrong document).

**C. Research moves:** used one academic paper built on a government survey, added a biology mechanism, ended on an emotional payoff.

**D. Research path:** news story "Indians are getting shorter" (2021) -> the PLOS ONE paper -> NFHS as the dataset -> first-1000-days explainer (UNICEF) -> growth triage biology -> family share line.

**E. Suspect claims**
1. (TOP) Old finding told as new ("Ippo India-ku vandhirukkura", paraphrased). X: the 1.10 cm fall for men aged 15 to 25 is between NFHS-III (2005-06) and NFHS-IV (2015-16), published in PLOS ONE on 17 Sep 2021 (https://pubmed.ncbi.nlm.nih.gov/34534216/ ; https://theprint.in/health/indians-got-shorter-over-last-decade-trends-in-st-women-need-urgent-attention-jnu-study-says/741857 , checked 4 Nov 2026). Error type: outdated data as news. Check: whether NFHS-5 data change the trend.
2. (TOP) Misattribution: NFHS did not report this; a JNU team computed it from NFHS data. Error type: misattributed source.
3. Cohort: men aged 15 to 25 in 2015-16 were born about 1990 to 2001, not "exactly 2001". Error type: wrong date mapping.
4. The payoff makes height a measure of parental care; height also tracks sanitation, income and disease. Error type: correlation as cause (mild).
5. The hook says growing taller shows development, but the number shown is a decline; the reel never says India went backwards for that group.

**F. Story bank**
- Analogy: genes = "a ceiling"; nutrition decides if you touch it. Exact.
- Image: the body's triage (save the brain, sacrifice the legs). Vivid and mostly right.
- Emotion: gratitude to parents, turned into a share to appa and amma.
- Knot: "will you touch the ceiling?" opens 0:08, closes 0:12.

**G. Language bank**
- "unga maximum height mattum mattum thaan decide pannum." [~0:05]
- "Like a ceiling." [~0:08]
- "Neenga porandha first 1000 days-la thaan theriyum." [~0:12]
- "Idha pathi full information-a comment-la pin pannirukken" [~0:32]
- "So indha video-va unga appa amma-ku share pannunga." [~0:40]

**H. What a copycat would miss:** it turns a national survey into a test you can do at home (stand next to your parents), then ends on gratitude, so families share it.

**I. Loophole and fix:** dataset named instead of the study, no years. Rule: name the paper and the survey years; a 2021 finding is not "now".

---

### 6. Cheapest city for a dream car (DZPJ_mOOOXf, 6 Jun 2026, 28s, 122K views)
Skit (Swetha), P2, timeless. 2,193 likes, 7 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:05] | Bangalore 23.08 lakh | none | none | NONE | on-road price pages, CarWale / CarDekho (model not named) (lead) | 3 |
| [~0:07] | Chennai 23.27 lakh | none | none | NONE | same | 3 |
| [~0:09] | Hyderabad 23.08 lakh | none | none | NONE | same | 3 |
| [~0:11] | Mumbai 22.77 lakh | none | none | NONE | same | 3 |
| [~0:15] | Pondy plate is cheapest, "20 point something" | none | none | NONE | Puducherry road-tax schedule; on-road price pages (lead) | 3 |
| [~0:24] | The reason (road tax) is in the description | description pointer | regulator | VAGUE | state Motor Vehicles Taxation Acts (TN, Karnataka, Telangana, Maharashtra, Puducherry) | 1 |

**B. Unsourced load-bearing numbers:** all five prices; the car model, variant and date are never named.

**C. Research moves:** compared one car's on-road price in 5 places, saved the cheapest for last, sent the "why" to the description.

**D. Research path:** pick a popular car -> on-road price page per city -> spot Puducherry as cheapest -> state road-tax tables -> skit with the legal risk as a joke.

**E. Suspect claims**
1. (TOP) The joke ("Number plate-la maattikka maatten") hints at registering in Pondy to dodge Tamil Nadu tax. A car kept in another state beyond 12 months must be re-registered there (Motor Vehicles Act section 47), and TN has fined PY-registered cars (lead). Error type: missing legal caveat. Check: MV Act 1988 s.47; TN transport enforcement news.
2. Model and date unnamed, so nobody can verify any price. Error type: unverifiable.
3. Bangalore and Hyderabad are both 23.08: possible copy error. Check: the same model's price pages.

**F. Story bank**
- Skit ladder of 5 cities with the cheap answer last; "Aiyaiyo! Magane!" turns the legal risk into a laugh.

**G. Language bank**
- "Swetha, ennoda dream car naan vaanga poren." [~0:00]
- "Sari, appo enga thaan cheap-aa? Pondy plate-la thaan." [~0:13]
- "Number plate-la maattikka maatten Aiyaiyo!" [~0:18]
- "description-la mention pannirukken, po poi check pannikko" [~0:25]

**H. What a copycat would miss:** decimal prices make the ladder feel exact, and "dream car" makes every viewer price their own car.

**I. Loophole and fix:** a money "trick" without its legal limit. Rule: name model, variant and date; state the legal limit of any saving.

---

### 7. TOTO toilet maker as AI winner, quiz (DeEbQVWDbiI, 4 Oct 2026, 76s, 119K views)
Quiz, P1, trend. 2,384 likes, 13 comments. Best of 4 cuts (#21, #65, #68).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | Of 3 companies, a toilet maker earned most from AI | none | none | NONE | own framing; NVIDIA 10-K vs TOTO results (lead) | 3 |
| [~0:16] | TOTO has made toilet ceramics for about 100 years | none | company filing | NONE | TOTO corporate history (founded 1917) and integrated report (lead) | 1 |
| [~0:19] | Chips are made on a round wafer that must stay perfectly still | none | none | NONE | chip-equipment explainers (Applied Materials, Lam Research) (lead) | 2 |
| [~0:35] | TOTO makes the electrostatic chuck, a ceramic plate | none | founder/official statement | NONE | TOTO advanced ceramics product page (lead) | 1 |
| [~0:53] | The chuck is 9% of sales but 51% of profit | none | company filing | NONE | TOTO results, segment sales and operating income; MarketWatch / Morningstar, 2 May 2026 (cited in decode A.20) | 1 |
| [~0:57] | So the toilet maker beats tech firms in the AI era | none | none | NONE | own judgment | 3 |

**B. Unsourced load-bearing numbers:** 9% and 51% (the payoff pair), with no year and no definition of "profit"; "100 years".

**C. Research moves:** read a business-press story on TOTO as an AI winner, pulled the segment split, explained the technology with two household analogies.

**D. Research path:** Western business-press story (May 2026) -> TOTO segment results -> "what is an electrostatic chuck" (product page, explainer) -> analogies (CD, magnet) -> quiz against NVIDIA -> toilet-humour share line.

**E. Suspect claims**
1. (TOP) Absolute vs share: the quiz asks who "earned most from AI"; NVIDIA's AI profit is many times TOTO's total profit. 51% is a share of TOTO's own profit (lead). Error type: stretched comparison. Check: NVIDIA FY2026 net income vs TOTO FY2025 operating income (both investor pages).
2. "electrostatic" at [~0:35], then "electromagnetic" at [~0:52] (logged in the playbook). Error type: wrong term.
3. "profit 51%" is undefined (operating profit? which year?). Error type: undefined metric. Check: TOTO segment table.
4. The "magnet" analogy likely seeded the "electromagnetic" slip.

**F. Story bank**
- Analogies: wafer = a CD from our childhood (exact visual); chuck = a magnet holding tight (leaky: it is electric charge, not magnetism).
- Knots: the quiz (opens 0:00, closes 0:03); "toilet + AI, what link?" (opens ~0:16, closes ~0:42); "innoru vishayame irukku" (opens 0:48, closes 0:53 with 9% vs 51%).
- Humour: "Toilet company-aa?" disbelief; the toilet-scrolling friend; "Machaa inga vandhu paaru".

**G. Language bank**
- "NVIDIA-vaa? Illa, oru toilet company." [~0:03]
- "Toilet company-aa?" [~0:06]
- "Inga dhaan TOTO company ulla varaanga." [~0:32]
- "oru magnet maadhiri tight-aa pudichukkum." [~0:42]
- "Aana inga dhaan innoru vishayame irukku." [~0:48]
- "just 9% dhaan. Aana adhilirundhu vara profit 51%." [~0:53]
- "toilet-la okkaandhu reel scroll pannittu irukkaan-la" [~1:06]
- "Machaa inga vandhu paaru" [~1:11]

**H. What a copycat would miss:** three knots, each closed before the next opens; that is how a 76-second reel holds. The share line roasts the exact person watching it in the toilet.

**I. Loophole and fix:** an absolute question answered with a share. Rule: compare like with like; say "share of its own profit" when that is the number.

---

### 8. Top 10 burnout jobs (DZjVXu_v6ui, 14 Jun 2026, 45s, 118K views)
Countdown, P3, timeless. 3,705 likes, 93 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:07] | India is the world's No.1 burnout country | "McKinsey report padi" | consultancy/broker report | NAMED | McKinsey Health Institute global employee survey (2023, 30 countries), mckinsey.com/mhi (lead) | 2 |
| [~0:12] | 59% of employees are in extreme stress | same report implied | consultancy/broker report | VAGUE | same; MHI reports "burnout symptoms", not "extreme stress" (lead) | 2 |
| [~0:16] | Top 10 burnout jobs, journalist (No.10) to IT engineers (No.1) | none (sits under the McKinsey line) | none | NONE | no known primary source; likely a listicle (lead) | 3 |
| [~0:25] | 62% of founders are in severe burnout | none | survey/poll | NONE | unknown founder survey (lead) | 3 |
| [~0:31] | The narrator did CA / Big 4 audit work for 4.5 years (paraphrased) | narrator | personal experience | NAMED | the narrator | 3 |

**B. Unsourced load-bearing numbers:** the whole 10-job ranking (the spine of the reel); 62%.

**C. Research moves:** one consultancy survey for the headline, a list from unknown sources, a personal credential.

**D. Research path:** news "India has highest burnout: McKinsey" -> the MHI report -> search "most stressful jobs India" -> listicles -> order the list, hold IT for No.1 -> add the personal line -> "is your job here?" CTA.

**E. Suspect claims**
1. (TOP) Authority laundering by placement: the McKinsey line opens the reel, then an unsourced 10-job ranking follows; MHI does not rank Indian jobs (lead). Error type: misattribution. Check: MHI 2023 report tables.
2. "extreme stress" vs "burnout symptoms". Error type: mixed definitions. Check: MHI wording for 59%.
3. 62% of founders: unsourced. Check: Indian founder mental-health surveys.
4. The survey year is not said (2023, lead), posted June 2026. Error type: undated.

**F. Story bank**
- Countdown with a self-check ("is your job here?"); No.1 held back for IT, the biggest job group among Tamil viewers.
- Personal credential at No.5 (CA / Big 4).

**G. Language bank**
- "Ippo naan solradhula unga job irukkaa-nu, comment-la sollunga" [~0:04]
- "McKinsey report padi" [~0:07]
- "Kittathatta 59% of the employees, extreme stress-la irukkaanga." [~0:12]
- "Number 1-la, yaar thaan irukkaanga?" [~0:40]
- "IT & Software Engineers irukkaanga." [~0:43]

**H. What a copycat would miss:** identity bait. Every viewer waits for their own job, and IT waits until last; the 93 comments are people naming jobs.

**I. Loophole and fix:** one named report covering an unsourced list. Rule: every rank in a list needs its own source.

---

### 9. Thalapathy and the Hindi market (DbF3fpQPQ6X, 22 Jul 2026, 39s, 112K views)
Long-form clip, P6, trend (posted the day before Jana Nayagan's release, decode A.5). 5,014 likes, 9 comments.

- Only about 25 words are readable.
- **A:** [~0:05] "₹1,000 crore needs the Hindi market" | none | none | NONE | trade trackers (Sacnilk, Koimoi) and producer statements (lead) | tier 3.
- **B:** the ₹1,000 crore threshold. **C/D:** trade reasoning from box-office trackers, one line.
- **E:** a judgment, not a fact. Tamil hits have reached high worldwide totals with modest Hindi runs (lead), so it holds as opinion only. Check: worldwide totals on Sacnilk.
- **G:** "verum state-la mattum work aana podhaadhu" [~0:25]
- **H:** the timing (day before release) did the work, not the script.
- **I:** label trade logic as opinion.

---

### 10. Bank 3% rapid-fire B (DeVzpMBjIRS, 11 Oct 2026, 41s, 110K views)
Rapid-fire, P2, teaser (same script as #4). 1,498 likes, 126 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:22] | Only 3% of your money is in your account | none | central bank | NONE | RBI cash reserve ratio (3% after the 2025 cuts), RBI Monetary Policy Statement June 2025, rbi.org.in (lead) | 1 |
| [~0:27] | The other 97% is lent out or invested | none | central bank | NONE | RBI SLR circulars; credit-deposit ratio in RBI data, dbie.rbi.org.in (lead) | 1 |
| [~0:35] | Your balance is only a digital number | none | none | NONE | concept | 3 |
| [~0:38] | Full video link: comment NUKE | CTA | none | NONE | the 10 Oct 2026 banks long-form | 3 |

**B. Unsourced load-bearing numbers:** 3% and 97%.

**C. Research moves:** took one RBI ratio and turned it into "your account" maths; held the reveal with a 7-step ladder.

**D. Research path:** RBI CRR news -> CRR definition -> simplify to ₹100 -> repeated-question hook -> keyword funnel to long-form.

**E. Suspect claims**
1. (TOP) CRR is a reserve the bank keeps with RBI against all deposits; it is not "what is in your account". Banks also hold SLR bonds and cash, and the credit-deposit ratio is far below 97% (lead). Error type: mixed definitions. Check: RBI CRR circular (2025), SLR rate, RBI credit-deposit data.
2. (TOP) Missing reassurance: deposits are the bank's debt to you, insured up to ₹5 lakh by DICGC; the long-form says it (`research_method.md` 1.1), the reel does not. Error type: missing context that causes fear.
3. "Ippadiye?" ends on fear with no fix.

**F. Story bank**
- Ladder of rupee guesses, the same question 7 times; joke reveal "Account dhaan irukku" (only the account is there, not the money).

**G. Language bank**
- "Un bank account-la evvalavu irukku?" [~0:00] (asked 7 times)
- "Account dhaan irukku." [~0:21]
- "Unga account-la irukkradhu verum oru digital number." [~0:33]
- "Ippadiye?" [~0:37]
- "full video-kaana link venumna, NUKE-nu comment pannunga." [~0:38]

**H. What a copycat would miss:** the repetition is the pattern interrupt, and the comic "account only" answer lands before the fact does.

**I. Loophole and fix:** fear without protection. Rule: a "your money is not there" line must say where it is and how it is protected.

---

### 11. RBI plastic notes (DY_8zG-Pb4u, 31 May 2026, 43s, 84.4K views)
Skit (Swetha), P2, trend. 2,590 likes, 5 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:04] | RBI will switch from paper to plastic notes | "RBI vandhu" | central bank | VAGUE | RBI press releases, rbi.org.in (needs a dated notice) (lead) | 1 |
| [~0:08] | The test starts with ₹10 and ₹20 notes | none | central bank | NONE | same (lead) | 1 |
| [~0:17] | Last year RBI destroyed 23.8 billion soiled notes | "RBI" | central bank | NAMED | RBI Annual Report, Currency Management chapter (soiled notes disposed, in pieces) (lead) | 1 |
| [~0:22] | ₹6,372 crore spent to print them again | none | central bank | NONE | RBI Annual Report, "expenditure on security printing" (lead) | 1 |
| [~0:27] | Plastic lasts 3-4 times longer | none | central bank | NONE | Bank of Canada / Reserve Bank of Australia polymer note studies (lead: about 2.5x) | 1 |
| [~0:30] | A 2012 trial was stopped over fear of heat | none | parliament answer | NONE | Lok Sabha / Rajya Sabha answers on plastic notes for 5 cities (sansad.in, PIB) (lead) | 1 |

**B. Unsourced load-bearing numbers:** 6,372 crore, 3-4x, 2012, the heat reason.

**C. Research moves:** read the central bank's annual report for currency numbers; added the history of an earlier plan.

**D. Research path:** news "RBI plastic notes" -> RBI Annual Report currency chapter (destroyed notes, printing cost) -> polymer durability from other central banks -> Parliament answers on the old field trial -> skit.

**E. Suspect claims**
1. (TOP) A policy change told as fact with no dated RBI notice named. Error type: possible rumour as fact. Check: rbi.org.in press releases, May 2026.
2. (TOP) ₹6,372 crore looks like the whole year's note-printing bill (lead), not the cost of replacing torn notes. Error type: mixed definitions. Check: RBI Annual Report expenditure table.
3. "2012 trial ... stopped for heat": Parliament answers describe a planned field trial in 5 cities around 2014 (lead); the heat reason is not documented as far as we know. Error type: wrong date, possible rumour. Check: sansad.in questions on "plastic currency notes".
4. 3-4x vs about 2.5x in central-bank studies (lead). Error type: stretched number.

**F. Story bank**
- Local image: our summer heat might melt them [~0:33]; humour plus Tamil weather.
- CTA puzzle: count the "100"s on a ₹100 note (only 5 comments: puzzles fail).

**G. Language bank**
- "Swetha, indha notes ellaame plastic-aa maara pogudhu." [~0:00]
- "Edhukku thideernu plastic kekkura?" [~0:12]
- "Actually, paper-a vida plastic 3-4 times durable-aa irukkum" [~0:26]
- "namma ooru-la adikkira veyilukku bayandhu urugidumo-nu" [~0:33]
- "indha 100 rooba note-la ethana 100 rooba irukku-nu" [~0:37]

**H. What a copycat would miss:** the money in your pocket is "about to change"; a wallet-level stake plus a heat joke.

**I. Loophole and fix:** policy news with no notice. Rule: a policy change needs the regulator's dated notice; say "plans" or "trial", not "changing".

---

### 12. 8 income-tax notice triggers (DZpPUplv8jG, 16 Jun 2026, 40s, 70.4K views)
List, P2, seasonal (tax-return month). 2,487 likes, 29 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:11] | Savings account cash deposits over ₹10 lakh a year bring a notice | none | regulator | NONE | Statement of Financial Transactions (SFT) list, Income-tax Rules (Rule 114E under the 1961 Act; check the 2025 Act rules), incometax.gov.in (lead) | 1 |
| [~0:18] | Current account cash over ₹50 lakh is tracked | none | regulator | NONE | same | 1 |
| [~0:27] | FDs over ₹10 lakh a year put you on the radar | none | regulator | NONE | same | 1 |
| [~0:30] | Mutual funds, bonds and shares over ₹10 lakh | none | regulator | NONE | same | 1 |

**B. Unsourced load-bearing numbers:** all 4 thresholds; the promise of "8" (only 4 are spoken; the rest may be on screen).

**C. Research moves:** read the tax department's reporting list and turned each line into a "you will get caught" line.

**D. Research path:** search "income tax notice triggers" -> tax blogs -> CBDT SFT list -> pick 8 -> order -> share line up front.

**E. Suspect claims**
1. (TOP) "notice varum" overstates: crossing an SFT limit means the bank reports it and it shows in your AIS; a notice comes only when it does not match your return (lead). Error type: stretched. Check: CBDT SFT and AIS FAQs.
2. (TOP) Law change: the Income-tax Act 2025 and new rules apply from 1 April 2026 (lead); the reel uses the old rule logic in June 2026. Error type: possibly stale rule. Check: the new rules' SFT schedule.
3. FD limit excludes renewals; mutual fund limit is on purchases (lead). Error type: missing detail.
4. 8 promised, 4 spoken.

**F. Story bank**
- Pop line in English: "we are from income tax department" (a raid-scene joke).
- Share line placed at 0:06, before any content.

**G. Language bank**
- "marakkama indha 8 vishayatha note down pannikonga." [~0:03]
- "Kodi kodiya transaction panra, andha friend-ukku" [~0:06]
- "radar-kulla vandhuruveenga." [~0:29]
- "we are from income tax department. Maattikkittinga." [~0:37]

**H. What a copycat would miss:** the reel is built to be sent to the rich friend: the share line comes before the facts.

**I. Loophole and fix:** "reported" told as "notice". Rule: separate "reported" from "notice", and recheck every limit under the new Act.

---
### 13. JioPC at ₹11 a day, skit (DebtMpLgU0f, 13 Oct 2026, 46s, 63.9K views)
Skit (Swetha), P5, trend. 1,493 likes, 182 comments. Best of 2 cuts (#57).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:01] | A new system for ₹11 a day | none | own calculation | NONE | annual plan price / 365; jio.com JioPC plan page (lead) | 1 |
| [~0:06] | Netflix streams a film stored elsewhere; JioPC streams a whole PC | none | none | NONE | own analogy; jio.com/jiopc | 3 |
| [~0:18] | The system runs in a Jio data centre, reached over your internet | none | founder/official statement | NONE | jio.com/jiopc; Reliance press release or AGM 2025 (lead) | 1 |
| [~0:32] | Basic plan: 8 GB RAM, 500 GB storage, ₹1,000 for 2 months | none | founder/official statement | NONE | jio.com plan page (lead) | 1 |
| [~0:41] | Cheap now, price hike later ("everyone knows") | "ellaarukkum theriyum" | none | VAGUE | Jio's own tariff-hike releases (for example July 2024) (lead) | 2 |

**B. Unsourced load-bearing numbers:** 8 GB, 500 GB, ₹1,000, ₹11 a day.

**C. Research moves:** read a product page, did per-day maths, explained it with Netflix, added a skeptic line.

**D. Research path:** launch news -> jio.com plan page -> per-day maths -> Netflix analogy -> skeptic line -> "Jio" keyword CTA.

**E. Suspect claims**
1. (TOP) Missing conditions: JioPC needs a Jio fibre or AirFiber line, the set-top box, a screen and a keyboard (lead); "Unga system evlo mokkaiyaa irundhaalum" suggests it upgrades your old PC. Error type: stretched. Check: jio.com JioPC FAQ.
2. Specs and prices are undated; GST not mentioned. Check: jio.com on the posting date.
3. ₹11 a day is about ₹4,000 a year vs about ₹6,000 a year on the 2-month plan (earlier card #57): consistent, but the yearly total is never said.

**F. Story bank**
- Analogy: Netflix (film stored far away, watched here) -> cloud PC. Exact enough for a layman.
- Skeptic wink: "mottai adippaanga" (they will shave you later = hike later).
- Skit move: "Thaaraalamaa vaangalen!" (of course I'd buy).

**G. Language bank**
- "Thaaraalamaa vaangalen!" [~0:04]
- "Ippo Netflix eppadi work aagudhu?" [~0:06]
- "Unga system evlo mokkaiyaa irundhaalum" [~0:24]
- "adhukkapram mottai adippaanga-nu ellaarukkum theriyum." [~0:41]
- "Jio-nu comment pannunga." [~0:45]

**H. What a copycat would miss:** the honest "they will hike it later" line buys trust just before asking people to comment "Jio" (182 comments, 0.28%).

**I. Loophole and fix:** per-day price without conditions. Rule: show the yearly total, tax and required hardware.

---

### 14. Big Mac Index (DYl8WgHOHRw, 21 May 2026, 64s, 59.8K views)
Narrator, P1, data peg. 2,432 likes, 5 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | A burger costs ₹680 in Switzerland, ₹220 in Chennai | none | none | NONE | The Economist Big Mac data (github.com/TheEconomist/big-mac-data); McDonald's India menu price (lead) | 1 |
| [~0:08] | Invented in 1986 by an Economist editor | "The Economist" | magazine/long-form | NAMED | economist.com Big Mac index page (lead) | 1 |
| [~0:21] | Same bun, same patty everywhere | none | none | NONE | The Economist methodology note | 1 |
| [~0:35] | Jan 2026: the rupee is about 58% undervalued | "Economist-oda Jan 2026 data padi" | magazine/long-form | NAMED | Big Mac index, Jan 2026 release; GitHub data | 1 |
| [~0:47] | India's labour is not cheap; the rupee is undervalued | none | none | NONE | own judgment | 3 |
| [~0:52] | Switzerland 48% overvalued; Taiwan 59% undervalued | same | magazine/long-form | NAMED | same | 1 |

**B. Unsourced load-bearing numbers:** ₹680 and ₹220 (the hook pair) have no date or menu source.

**C. Research moves:** read one published index, added a local price pair, picked 2 more countries, promised a sequel.

**D. Research path:** Economist Big Mac page (Jan 2026) -> India row -> local price check (Chennai menu) -> Swiss price converted -> 2 extra countries -> "next video" promise.

**E. Suspect claims**
1. (TOP) India has no Big Mac; The Economist uses a chicken burger (the Maharaja Mac) for India (lead), so "same bun, same patty" fails for the one country the reel is about. Error type: method misread. Check: The Economist's methodology note.
2. (TOP) "dhrogam" (betrayal) and "labour is not cheap": the index expects burgers to be cheaper where wages are low, and The Economist also publishes a GDP-adjusted index in which the rupee looks far less undervalued (lead). Error type: concept misread, raw figure cherry-picked. Check: the adjusted column in the GitHub data.
3. Three stacked percentages in 20 seconds, none verified. Check: the Jan 2026 data file.

**F. Story bank**
- Analogy: one identical burger as a ruler for currencies (good, but leaky for India).
- Emotion: "dhrogam" turns a statistic into an injustice.
- Knot: "why is the rupee undervalued?" pushed to the next video, with a follow ask.

**G. Language bank**
- "Switzerland-la oru burger 680, adhe same burger Chennai-la 220." [~0:00]
- "sathiyamaa kidaiyaadhu. Idhu namakku nadakkura dhrogam." [~0:06]
- "Idhoda logic rombave simple." [~0:15]
- "namma Indian currency around 58% undervalued-a irukku." [~0:37]
- "But actually cheap kidaiyaadhu, namma rombave undervalued." [~0:49]

**H. What a copycat would miss:** a Chennai price plus one moral word ("dhrogam") makes a currency index personal.

**I. Loophole and fix:** index used without reading its method. Rule: read the method page first; quote the adjusted figure before making a fairness claim.

---

### 15. Dual-sector model, same garbage job (DZHuSxTPltv, 3 Jun 2026, 72s, 55.3K views)
Narrator, P3, timeless. 2,972 likes (5.4%), 36 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:04] | Same garbage job: ₹5,000 vs ₹3,00,000 salary | none | none | NONE | Indian municipal contract wages (state minimum-wage notices) vs US BLS wage data for refuse collectors, bls.gov (lead) | 1 |
| [~0:14] | 1954: Arthur Lewis's dual-sector model | "Arthur Lewis-nra oru economist" | academic paper | NAMED | Lewis (1954), "Economic Development with Unlimited Supplies of Labour", The Manchester School | 1 |
| [~0:26] | Countries move farm -> factory -> IT; the US and China did | none | academic paper | NONE | structural-change research; Rodrik (2016), "Premature Deindustrialization" (lead) | 1 |
| [~0:29] | India skipped factories, so IT jobs are scarce | none | none | NONE | own argument | 3 |
| [~0:38] | 43% work in farming but give 18% of GDP | none | govt statistic | NONE | PLFS Annual Report (mospi.gov.in); Economic Survey GVA shares (lead) | 1 |
| [~0:44] | 12% in manufacturing give 14% of GDP | none | govt statistic | NONE | same | 1 |
| [~1:01] | USA: machines cheap, people costly; India: the reverse | none | none | NONE | own judgment | 3 |

**B. Unsourced load-bearing numbers:** 43 / 18 / 12 / 14 (undated); ₹5,000 vs ₹3,00,000.

**C. Research moves:** named a theory, added 4 national shares, a cross-country pay pair, closed with a one-line inversion.

**D. Research path:** viral image of foreign sanitation pay -> development-economics explainer (Lewis) -> PLFS and Economic Survey shares -> "premature deindustrialization" idea -> payoff line.

**E. Suspect claims**
1. (TOP) Theory mismatch: Lewis's model is about surplus farm labour keeping wages low in a traditional vs modern economy; the farm -> factory -> IT ladder and the "skipped factories" point come from later structural-change work such as Rodrik's. Error type: misattributed theory. Check: Lewis (1954); Rodrik (2016).
2. (TOP) ₹5,000 vs ₹3,00,000 compares two countries without price levels (PPP). Error type: wrong comparison unit. Check: BLS wage plus the World Bank PPP factor.
3. Shares undated; the latest PLFS farm share may be higher than 43% (lead). Check: PLFS.
4. "IT jobs are scarce because we skipped factories": a causal stretch. Error type: correlation as cause.

**F. Story bank**
- Opening picture: two men, the same rubbish, very different pay (contrast pair).
- Analogy: 10 people chasing one job -> its pay falls (supply and demand; exact).
- Payoff inversion: machines cheap, people costly (and the reverse for India).

**G. Language bank**
- "idhu namma country's hidden economic failure." [~0:07]
- "factory step-a skip pannittu, directly IT" [~0:29]
- "machines-lam romba cheap, people oda time romba costly." [~1:02]
- "people-lam romba cheap, aana machines-lam romba adhigam." [~1:07]
- "Idha pathi neenga enna ninaikkireenganu comment-la sollunga." [~1:09]

**H. What a copycat would miss:** the closing mirror line is what people repeat; the middle numbers matter less.

**I. Loophole and fix:** theory named for an idea it does not contain. Rule: quote what a theory actually says; convert foreign pay with PPP.

---

### 16. Petrol ₹88 vs ₹108, state VAT (DaNa1Dtvv5P, 30 Jun 2026, 62s, 47.6K views)
Narrator, P2, timeless. 2,208 likes, 5 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:01] | One place in India ₹88; Tamil Nadu ₹108 | none | govt statistic | NONE | PPAC retail selling prices in state capitals (ppac.gov.in); IOCL price pages | 1 |
| [~0:18] | Base price (crude + refining) about ₹69, same everywhere | none | company filing | NONE | IOCL "price build-up of petrol", iocl.com (lead) | 1 |
| [~0:21] | Central excise about ₹12 | none | govt statistic | NONE | PPAC "taxes on petroleum products"; CBIC excise notifications | 1 |
| [~0:27] | Dealer commission ₹4-5 | none | company filing | NONE | IOCL price build-up | 1 |
| [~0:41] | TN VAT 13% plus ₹12 fixed, about ₹23 | none | govt statistic | NONE | PPAC state VAT table; TN Commercial Taxes notification | 1 |
| [~0:54] | Under GST the price would drop sharply; states lose income | none | none | NONE | GST Council minutes, gstcouncil.gov.in (lead) | 1 |
| [~1:00] | Alcohol and petrol kept out of GST | none | regulator | NONE | Constitution Art. 366(12A) (alcohol); CGST Act s.9(2) (petroleum deferred) (lead) | 1 |

**B. Unsourced load-bearing numbers:** the ₹88 place is never named; ₹69, ₹12, ₹23.

**C. Research moves:** rebuilt a price from its 4 parts, compared states, added the GST angle.

**D. Research path:** price-gap news (TN vs another state) -> IOCL price build-up -> PPAC tax tables -> TN VAT formula -> GST explainer.

**E. Suspect claims**
1. (TOP) X: Chennai petrol was about ₹107.77 a litre in June 2026 after hikes from 15 May (https://www.dtnext.in/news/chennai/check-out-petrol-and-diesel-prices-in-chennai-on-june-5-2026 , checked 4 Nov 2026), so the ₹108 hook is right. But the parts were not taken from one dated build-up: excise "₹12" is too low (the playbook logs about ₹20-22 before the war), and 69 + 12 + 4.5 + 23 reaches 108 only because a high base hides a low excise (I). Error type: compensating number errors. Check: IOCL build-up and PPAC tax table for June 2026 (excise may have changed during the 2026 oil shock).
2. (TOP) The punchline "It's more than central tax" rests on the ₹12 figure; with excise near ₹20-22, the state's ₹23 is about equal. Error type: wrong number drives the claim. Check: same sources.
3. The ₹88 place is unnamed, so it cannot be checked.
4. Alcohol and petrol are out of GST for different reasons (alcohol by the Constitution, petrol deferred inside GST law) (lead). Error type: mixed definitions.

**F. Story bank**
- Structure: a 4-part recipe, with "Ippo kadhaiya maathapora 4th part" making the state tax the twist.
- 14+ numbers: too many for a reel (5 comments; the playbook's warning case).

**G. Language bank**
- "Idhu yennu simple-a solren" [~0:07]
- "Actually, petrol price-a 4 parts-a pirikkalaam." [~0:11]
- "Ippo kadhaiya maathapora 4th part-ku varuvom" [~0:32]
- "It's more than central tax." [~0:47]
- "Oruvela petrol GST-kulla vandha, price drastic-aa kammiyaagum." [~0:53]

**H. What a copycat would miss:** "the 4th part changes the story" gives a ledger a plot twist.

**I. Loophole and fix:** parts from different dates. Rule: take every part of a price from one official sheet of the same date and check that the parts add up.

---

### 17. Campa and Ram Charan (DYhjGe7PaBm, 19 May 2026, 59s, 38.2K views)
Skit (Swetha), P5, trend. 1,840 likes, 4 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:05] | Ram Charan is Campa's brand ambassador | none | founder/official statement | NONE | Reliance Consumer Products release (ril.com news); ET BrandEquity (lead) | 1 |
| [~0:10] | Campa led India in the 1980s, fell after Coke and Pepsi came in the 90s | none | magazine/long-form | NONE | business histories in Forbes India / ET long reads (lead) | 2 |
| [~0:21] | Ambani bought Campa in 2022 for ₹22 crore | none | news outlet | NONE | ET report on the Reliance and Pure Drinks deal, 2022 (lead) | 2 |
| [~0:33] | 18,000+ Reliance stores, JioMart, lakhs of kirana shops (paraphrased) | none | company filing | NONE | RIL Annual Report FY25 (Reliance Retail store count), ril.com | 1 |
| [~0:43] | 50% cheaper than global brands, ₹10 | none | none | NONE | shelf prices; launch pricing reports (lead) | 2 |
| [~0:50] | Captured Tier 2 and Tier 3 cities | none | none | NONE | market-share trackers via ET (lead) | 2 |

**B. Unsourced load-bearing numbers:** ₹22 crore, 18,000, 50%; "market share capture" has no share number.

**C. Research moves:** built a brand timeline from news archives, added distribution scale from the annual report, compared shelf prices.

**D. Research path:** ambassador news -> Campa history (archive articles) -> 2022 deal report -> RIL annual report for store count -> shelf price comparison -> share claim.

**E. Suspect claims**
1. (TOP) "market share capture senjittaanga" with no share, date or tracker. Error type: unsourced overclaim. Check: Reliance Consumer Products revenue in RIL reports; tracker shares in ET.
2. "50% cheaper": which pack against which? Rivals also sell ₹10 packs (lead). Error type: cherry-picked comparison. Check: 200 ml price lists on one date.
3. Ambassador date and product line (Campa Cola or Campa Energy) not said. Check: the company release.

**F. Story bank**
- Fandom guess: "Thalaivana?" (is it Rajini?) and then a Telugu star; a Tamil joke on a Telugu fact.
- Arc: rise (80s) -> fall (90s) -> "verum 22 crores" rescue -> comeback through distribution.

**G. Language bank**
- "Campa-voda brand ambassador yaaru theriyumaa? Thalaivana?" [~0:01]
- "2022-la verum 22 crores kuduthu namma Ambani vaangirukkaaru." [~0:21]
- "Global brands-a vida 50% price kammiya vechu, 10 rupees" [~0:43]

**H. What a copycat would miss:** "verum 22 crores" (only 22 crore) makes the deal sound like a steal, which sets up the comeback.

**I. Loophole and fix:** "captured the market" with no number. Rule: give a share, a date and a named tracker.

---

### 18. Victoria's Secret founder (DYzJSEWvqQ0, 26 May 2026, 83s, 35.1K views)
Story, P5, timeless. 1,239 likes, 10 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:09] | 1970s: Roy Raymond felt awkward buying lingerie for his wife | none | news outlet | NONE | New York Times obituary, 1993; his earlier interviews (lead) | 2 |
| [~0:26] | 1977: 80,000 (unit lost to `[unclear]`), first shop | none | news outlet | NONE | same; long retellings (Business Insider) (lead) | 2 |
| [~0:30] | First-year sales $500,000 | none | news outlet | NONE | same | 2 |
| [~0:37] | Leslie Wexner bought it for $1 million | none | news outlet | NONE | same; The Limited records (1982) (lead) | 2 |
| [~0:54] | A billion-dollar empire within 10 years | none | company filing | NONE | The Limited / L Brands annual reports (lead) | 1 |
| [~1:05] | His second business failed, divorce, then suicide | none | news outlet | NONE | NYT obituary, 1993 (lead) | 2 |

**B. Unsourced load-bearing numbers:** $500,000, $1 million, "billion dollar" (no year).

**C. Research moves:** retold a famous founder story from one or two long retellings; built a timeline.

**D. Research path:** "Victoria's Secret founder story" search -> long article or YouTube retelling -> NYT 1993 obituary -> numbers -> dark hook.

**E. Suspect claims**
1. (TOP) Causal hook: the opening implies he died because the company made a billion. He died in 1993 after a later business failure and a divorce, about 11 years after the sale (lead). Error type: correlation as cause, dramatised. Check: NYT obituary 1993.
2. "80,000": unit lost in audio (dollars, from savings and a family loan, lead). Check.
3. Sensitive: a suicide used as the hook, with no care line. Our rule: add a care line or do not lead with the death.

**F. Story bank**
- Incidents: the awkward store visit (origin, ~10%); the "OK" to a $1 million offer (turn, ~45%); watching the brand grow on TV and in magazines (pain, ~72%); his death (end).
- Named idea: "operational expertise" (what he lacked and the buyer had).
- Emotion: regret and tragedy, the strongest emotional beat in the reel set.

**G. Language bank**
- "Andha OK dhaan avaroda life-oda biggest regret." [~0:42]
- "adhu dhaan operational expertise." [~0:49]
- "Just 10 years-la, Victoria's Secret brand-a, billion dollar empire-aa" [~0:54]
- "TV, magazine, newspaper-nu maathi maathi paathu, feel panraaru" [~1:00]
- "Indha story-a pathi neenga enna ninaikkireenga-nu comment-la sollunga." [~1:16]

**H. What a copycat would miss:** one word, "OK", becomes the turning point of a life; a copycat lists facts instead of finding that moment.

**I. Loophole and fix:** one cause pinned on a death. Rule: never imply one cause for a suicide; add a care line.

---

### 19. Cigarette pack colour, Pantone 448C (DaVA8E9ydYK, 3 Jul 2026, 46s, 33K views)
Narrator, P1, timeless. 1,623 likes, 7 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | India and Australia packs look one way, the US another | none | none | NONE | WHO plain-packaging country list; India's packaging rules (large pictorial warning), mohfw.gov.in (lead) | 1 |
| [~0:09] | Cigarettes were sold as premium status; children copied | none | multilateral | NONE | WHO Report on the Global Tobacco Epidemic (lead) | 1 |
| [~0:14] | 2012: Australia saw that the pack design sells the product | none | regulator | NONE | Tobacco Plain Packaging Act 2011, in force 1 Dec 2012, legislation.gov.au | 1 |
| [~0:24] | Research with 1000s of people picked Pantone 448C; it felt like death | "top research" | survey/poll | VAGUE | market research for the Australian health department, 2011 (GfK Bluemoon) (lead) | 1 |
| [~0:39] | Youth smoking fell 55% | none | govt statistic | NONE | Australian Post-Implementation Review of plain packaging, Feb 2016, oia.pmc.gov.au | 1 |
| [~0:40] | The UK and France copied it | none | regulator | NONE | UK standardised packaging regulations (2015); French law (2016) (lead) | 1 |

**B. Unsourced load-bearing numbers:** 55% (the result), "1000s of people".

**C. Research moves:** read the story of one policy, used a research finding, ended on a marketing lesson.

**D. Research path:** "why cigarette packs are ugly" explainer -> Australia's 2012 law -> the colour research -> results (post-implementation review or a news summary) -> other countries -> brand lesson.

**E. Suspect claims**
1. (TOP) X: Australia's review (Feb 2016) estimated the packaging changes cut overall smoking prevalence by 0.55 percentage points over 34 months, about a quarter of a 2.2-point fall (https://oia.pmc.gov.au/sites/default/files/posts/2016/02/Tobacco-Plain-Packaging-PIR.pdf , checked 4 Nov 2026). "55% reduce" fits a misreading of 0.55 points as 55%, and it was all ages, not "younger generation". Error type: wrong unit (points vs percent), wrong group. Check: the review's prevalence section.
2. (TOP) India does not use plain packs; it uses large graphic warnings with brand colours (lead). Grouping India with Australia is wrong. Error type: wrong fact. Check: WHO plain-packaging list.
3. "1000s of people" (lead: about 1,000 smokers). Check: the research report.

**F. Story bank**
- Incident: Australia's 2012 law and the "ugliest colour" choice.
- Payoff: a colour can build a brand or kill it.

**G. Language bank**
- "yen USA-la mattum ippadi irukku-nu theriyuma?" [~0:02]
- "thoda kooda pidikkala, and death feel varudhu-nu" [~0:32]
- "Result, indha ore oru color-aala" [~0:35]
- "Oru color-a vachu oru brand-a uruvaakkavum mudiyum, azhikkavum mudiyum." [~0:43]

**H. What a copycat would miss:** an odd, exact code ("Pantone 448C") is the fact people repeat; the payoff turns health policy into a marketing lesson.

**I. Loophole and fix:** points read as percent. Rule: on every "fell by X%" claim, check percent vs percentage points and which group.

---

### 20. Bank locker is not safe (DZuYXJ7vitn, 18 Jun 2026, 58s, 28.7K views)
Skit (Prasanna), P2, timeless. 1,024 likes, 15 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:07] | ₹20 lakh of jewellery, ₹5,000 yearly rent | none | own calculation | NONE | hypothetical | 3 |
| [~0:23] | The bank pays at most 100 x the yearly rent | "RBI rules padi" | central bank | NAMED | RBI circular on safe deposit lockers, 18 Aug 2021, in force 1 Jan 2022, rbi.org.in (lead) | 1 |
| [~0:28] | 5,000 x 100 = 5 lakh; you lose 15 lakh | none | own calculation | NONE | own maths (correct) | 3 |
| [~0:34] | This really happened | "unmaiyaave nadandha oru story" | none | VAGUE | unnamed; news archives on locker thefts (lead) | 3 |
| [~0:36] | Earthquake or flood: zero liability, "Act of God" (paraphrased) | none | central bank | NONE | same RBI circular | 1 |

**B. Unsourced load-bearing numbers:** none for the rule (it is sourced); the "true story" is unnamed.

**C. Research moves:** read the RBI locker circular, built a family worked example, claimed a true case.

**D. Research path:** locker theft news -> RBI 2021 circular -> compensation formula -> worked example -> Act of God clause -> twist.

**E. Suspect claims**
1. (TOP) "True story" with no bank, city or date. Error type: unverifiable anecdote. Check: news search "locker theft compensation 100 times rent".
2. "Act of God = not a rupee" leaves out that the bank is still liable if its own negligence caused the loss (lead). Error type: missing condition. Check: the circular's natural-calamity clause.
3. The fix (insure the contents yourself) seems to sit in the `[unclear]` twist line; not audible.

**F. Story bank**
- Worked example: family gold worth ₹20 lakh -> the bank pays ₹5 lakh -> ₹15 lakh lost. Turns a rule into a loss.
- Trust device: "Neenga nambalanaalum" (even if you don't believe me).

**G. Language bank**
- "Renduleyume safe illa." [~0:04]
- "Neenga nambalanaalum adhu dhaan solren." [~0:05]
- "RBI rules padi, neenga kudutha rent-oda 100 times mattum" [~0:23]
- "Appo balance 15,00,000 ungalukku loss dhaan." [~0:32]
- "Idhu unmaiyaave nadandha oru story." [~0:34]

**H. What a copycat would miss:** Tamil families keep wedding gold in lockers; one exact rupee loss hits every home.

**I. Loophole and fix:** an unnamed true story and no fix. Rule: name the case or call it an example; always give the fix.

---

### 21. TOTO, "Dei" cut (DeCToafEg63, 3 Oct 2026, 76s, 28.4K views)
Re-cut of #7 (posted a day earlier).

- **A to E:** same ledger, path and errors as #7. The "electrostatic" then "electromagnetic" slip is here too (TOP: absolute vs share).
- **Change:** "Dei" opener instead of the plain quiz; the ending CTA is `[unclear]`. 28.4K vs 119K; repost noise can be up to 5x (playbook), so the effect of "Dei" alone is unproven.
- **G:** "Dei, indha 3 company-la" [~0:00]; "adhu namma chinna vayasula use panna CD maadhiriye irukkum." [~0:29] (clean version of the CD line); "payangaramaa business make pannittu irukkaanga." [~1:13]

---

### 22. Freebies, good or bad (DYMBgnvPbiZ, 11 May 2026, 58s, 24.8K views)
Narrator, P4, trend (just after the 2026 TN election). 647 likes, 13 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | One party gives ₹2,000, another ₹2,500 | none | none | NONE | 2026 TN party manifestos (lead) | 1 |
| [~0:11] | Freebies make people productive, not lazy | "Abhijit Banerjee-nu oru economist panna study padi" | academic paper | NAMED | Banerjee, Hanna, Kreindler and Olken (2017), "Debunking the Stereotype of the Lazy Welfare Recipient", World Bank Research Observer (lead) | 1 |
| [~0:21] | People invest in children's education and small businesses | same study implied | academic paper | VAGUE | cash-transfer studies, e.g. Haushofer and Shapiro (2016) (lead) | 1 |
| [~0:29] | TN's free bus raised women's workforce participation; multiplier effect | none | none | NONE | TN State Planning Commission study of the free-bus scheme (lead); PLFS female participation for TN | 1 |
| [~0:38] | RBI warns that big freebies push states into debt | "RBI oru periya caution" | central bank | NAMED | RBI "State Finances: A Study of Budgets" (annual); RBI Bulletin June 2022 risk article (lead) | 1 |
| [~0:43] | States must borrow a lot from RBI (paraphrased) | none | central bank | NONE | RBI State Development Loan auction data, rbi.org.in | 1 |

**B. Unsourced load-bearing numbers:** none of the effects are given a number.

**C. Research moves:** paired one academic study with one central-bank warning; used a local scheme as the example.

**D. Research path:** election promises news -> "are freebies good?" explainer -> Banerjee study -> TN free-bus coverage -> RBI state-finance report -> opinion CTA.

**E. Suspect claims**
1. (TOP) The Banerjee study is about cash transfers in 7 countries and found no fall in work; it does not show that freebies in general (goods, appliances) make people "productive" (lead). Error type: stretched study. Check: the paper's abstract.
2. (TOP) Free bus -> more women working: a causal claim with no study named; known evaluations mostly report savings and more trips (lead). Error type: correlation as cause. Check: the TN Planning Commission report; PLFS TN female participation 2021-2025.
3. "RBI kitta kadan" (`[unclear]` in line): states borrow from the market through RBI-run auctions, not from RBI, except short Ways and Means Advances (lead). Error type: wrong mechanism, or a caption gap. Check: RBI SDL data.

**F. Story bank**
- Balance: a Nobel economist on one side, the central bank on the other, in 58 seconds; TN as the "best example" (local pride).
- Twist marker: "Aana idhula oru periya twist irukku".

**G. Language bank**
- "Indha aatchi vandhaa 2000 rooba tharaanga." [~0:00]
- "So, video-va end varaikkum paarunga." [~0:09]
- "Abhijit Banerjee-nu oru economist panna study padi" [~0:11]
- "makkala somberi aakkuradha vida, productive aakkudhu." [~0:15]
- "Idhukku best example dhaan Tamil Nadu" [~0:25]
- "Aana idhula oru periya twist irukku" [~0:35]
- "naattukku freebies thevaiyaa illaiyaa-nu comment-la sollunga." [~0:56]

**H. What a copycat would miss:** a named authority on each side keeps it non-partisan in election week.

**I. Loophole and fix:** a cash-transfer study used for all freebies. Rule: match the study's subject to the claim; separate "saves money" from "creates jobs".

---

### 23. Jana Nayagan ₹1,000 crore, teaser (DbDr7JGvYYH, 21 Jul 2026, 21s, 23.2K views)
Teaser, P6, trend. 450 likes, 53 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:04] | Without ₹1,000 crore the film cannot make a profit | none | none | NONE | trade reports on budget and star fee; producer statements (lead) | 3 |
| [~0:10] | ₹800 crore minimum to break even (paraphrased) | none | none | NONE | same | 3 |

**B. Unsourced load-bearing numbers:** ₹1,000 crore and ₹800 crore.

**C/D. Research moves and path:** trade-report budget figures -> own break-even sum -> long-form; one line.

**E. Suspect claims**
1. (TOP) Internal clash: "₹1,000 crore or no profit" vs "₹800 crore break-even", and gross box office vs the producer's share is never said (a producer receives only part of the gross). Error type: mixed definitions, inconsistency. Check: producer statements; the long-form's own budget lines ("roughly 550 crore", `research_method.md` 1.2).

**F. Story bank:** fan phrase "One last dance"; the "CM" keyword doubles as a politics wink.

**G. Language bank**
- "Jana Nayagan padam 1000 crore adikkumaa, adikkaadhaa?" [~0:01]
- "So, idhu dhaan Thalapathy-oda One last dance." [~0:16]
- "CM-nu comment pannunga." [~0:20]

**H. What a copycat would miss:** the keyword "CM" is a fan in-joke, so fans comment it happily (53 comments in 21 seconds).

**I. Loophole and fix:** gross vs share unstated. Rule: say gross, net or producer share every time.

---

### 24. Money game, choose 2 (DZXPqCjvYI7, 9 Jun 2026, 40s, 23.1K views)
Street game, P2. 470 likes, 37 comments.

- **A to E:** no facts; game options and scores only. Not a research model.
- **F:** timed choice game; temple joke for "pay your taxes".
- **G:** "20 seconds dhaan time" [~0:00]; "Aiyo kozhappamaa irukku." [~0:18]; "Vaa kovilukku povom" [~0:26]
- **H:** a timed choice drives comments (37), not learning.

---

### 25. Prasanna 1 crore savings (DZr3YMDBl-G, 17 Jun 2026, 58s, 21.4K views)
Skit (Prasanna), P2. 580 likes, 34 comments.

- **A to E:** no facts; banter about savings and debt; the reveal is `[unclear]`.
- **G:** "Apashagunama pesakoodadhu Prasanna, positive-aa pesunga video-la." [~0:28] (superstition humour); "Seri, ippo oru unmaiya reveal pannalaamaa?" [~0:49]
- **H:** colleague banter only; not a script model.

---

### 26. Modi gold appeal and RBI 77% (DYW41RstScr, 15 May 2026, 49s, 21.1K views)
Teaser, P3, trend. 713 likes, 10 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:04] | Oil is the top import, gold next | none | govt statistic | NONE | Commerce Ministry export-import data bank, tradestat.commerce.gov.in | 1 |
| [~0:12] | Last financial year: 800 to 900 tonnes imported | none | industry body | NONE | World Gold Council India data, gold.org | 1 |
| [~0:17] | 50% goes to weddings | none | industry body | NONE | WGC India market reports (weddings as a share of jewellery demand) (lead) | 2 |
| [~0:21] | Gold imports worth $72 billion | none | govt statistic | NONE | tradestat.commerce.gov.in | 1 |
| [~0:24] | Postpone 30% and save $22 billion (paraphrased) | none | own calculation | NONE | own maths | 3 |
| [~0:38] | RBI holds 880 tonnes; 77% is in India | none | central bank | NONE | RBI half-yearly report on management of foreign exchange reserves, rbi.org.in | 1 |

**B. Unsourced load-bearing numbers:** every number (800-900 t, $72 bn, 50%, 30%, 880 t, 77%).

**C. Research moves:** trade data, an industry body and a central-bank report, plus own percentage maths.

**D. Research path:** Modi appeal news -> import data (Commerce Ministry) -> WGC wedding share -> own maths -> RBI reserves report -> teaser cut.

**E. Suspect claims**
1. (TOP) Base switch: the reel says 50% is for weddings, then applies the 30% cut to the whole $72 bn (30% of 72 = 21.6, said as 22). If only wedding gold is postponed, the saving is about half. Error type: wrong base. Check: redo with one base.
2. (TOP) Tonnes and value do not fit: 800-900 t worth $72 bn implies a price well below 2025-26 gold prices (lead). Error type: numbers from different years. Check: FY2025-26 tonnes and value (Commerce data, WGC).
3. "second largest import oil, adhukku aduthu" reads as garbled phrasing (oil first, gold second). The playbook logs it as an error; treat it as a possible phrasing slip. Check: Commerce data ranking.
4. 77% held in India vs RBI's last published share (lead: about two-thirds in 2025). Check: the latest RBI report.
5. The "2 reasons" are never given (teaser cut).

**F. Story bank:** a number dump; the knot (why does RBI buy gold when people are told not to?) is left open.

**G. Language bank**
- "Modi yen gold-a target panni sonnaarnaa" [~0:00]
- "adhula 50% wedding-ku mattume pogudhu" [~0:17]
- "adhukku oru 2 reason irukku." [~0:46]

**H. What a copycat would miss:** the contradiction (people told not to buy, RBI buying) is strong but buried under 10 numbers.

**I. Loophole and fix:** base changes mid-calculation. Rule: keep one base through every calculation; tonnes and dollars from the same year.

---

### 27. AI reverses age (DeJoZy-kRAj, 6 Oct 2026, 42s, 19.9K views)
Narrator, P7, trend. 858 likes, 6 comments. Best of 4 cuts (#60, #64, #66).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:05] | 2006: a Japanese scientist turned on 4 genes and cells became young | none | academic paper | NONE | Takahashi and Yamanaka (2006), Cell (lead) | 1 |
| [~0:12] | He won the Nobel Prize | none | none | NONE | nobelprize.org, Medicine 2012 (lead) | 1 |
| [~0:18] | Pushed too far, the cells can turn cancerous | none | academic paper | NONE | reprogramming safety research (lead) | 1 |
| [~0:21] | Retro Biosciences, backed by Sam Altman | none | news outlet | NONE | MIT Technology Review, Jan 2025 (lead) | 2 |
| [~0:27] | With AI models the cells came out 50 times better | none | founder/official statement | NONE | OpenAI and Retro posts (2025) on a protein model: about 50x higher reprogramming-marker expression in lab tests (lead) | 1 |
| [~0:29] | Within a week old cells became new | none | founder/official statement | NONE | same (lead) | 1 |
| [~0:36] | Not yet tested on humans (paraphrased) | none | none | NONE | same | 1 |

**B. Unsourced load-bearing numbers:** 50x and "one week".

**C. Research moves:** science history (a Nobel discovery) plus one tech-press story, with an honest limit.

**D. Research path:** tech-press story (Jan 2025) -> Yamanaka factors background -> Retro and OpenAI claims -> limits -> 90s-kids share line.

**E. Suspect claims**
1. (TOP) Hook "prove panniyirukkaanga" (they proved age reversal) vs a lab result on cells; the body itself admits no human tests (overclaim logged for #60). New: "50 times better cells" is a marker-expression number, not "50x younger cells" (lead). Error type: overclaim, metric swap. Check: the OpenAI / Retro 2025 post.
2. Old news: Jan 2025 story posted Oct 2026 (decode A.8). Error type: stale peg.
3. The scientist (Shinya Yamanaka, lead) is never named: a lost authority.

**F. Story bank**
- Ladder: Nobel discovery -> cancer risk -> AI fix -> honest "not yet".
- The viewer's own question asked aloud: will an 80-year-old become 20?
- Share: "90's kids" who feel old.

**G. Language bank**
- "Age reverse panna mudiyum-nu prove panniyirukkaanga." [~0:03]
- "Inga dhaan Sam Altman invest panna Retro Biosciences" [~0:20]
- "Appo 80 vayasu aal ellaam 20 vayasaa maariduvaangala?" [~0:32]
- "Endha 90's kids ellaam vayasaayiduchu-nu feel panraangalo" [~0:38]
- Honest limit (clean in #64): "Adhellaam illa, innum idha humans mela test-e pannala." [~0:40 in #64]

**H. What a copycat would miss:** the honest "Adhellaam illa" inside a hype reel keeps trust.

**I. Loophole and fix:** hook claims more than the body. Rule: the hook may not claim more than the payoff admits; quote the metric exactly.

---

### 28. Head-camera chores job, Chennai and Karur (DZzikiOvR1t, 20 Jun 2026, 36s, 18.9K views)
Narrator, P7, trend (9 days after the wire story). 460 likes, 9 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:03] | Wear a head camera doing housework: ₹250 an hour | none | wire | NONE | AFP story, 11 Jun 2026, on Indian workers training AI robots (reprint on thestar.com.my, cited in decode A.8) | 2 |
| [~0:06] | Many people in Chennai and Karur do this | none | wire | NONE | same | 2 |
| [~0:10] | It is work for AI companies | none | wire | NONE | same | 2 |
| [~0:13] | 1 billion humanoid robots by 2050 (estimate) | "estimate panniirukkaanga" | consultancy/broker report | VAGUE | Morgan Stanley humanoid robot research (2025), reported by CNBC / Fortune (lead) | 2 |
| [~0:34] | Teaching robots will replace our jobs | none | none | NONE | own judgment | 3 |

**B. Unsourced load-bearing numbers:** ₹250 an hour; 1 billion.

**C. Research moves:** localised a wire story within 9 days; added one forecast.

**D. Research path:** AFP story -> local towns named -> robot forecast (broker research via news) -> idiom payoff.

**E. Suspect claims**
1. Pay rate and towns rest on one wire story. Error risk: single source. Check: the AFP text for "₹250" and "Karur".
2. The 2050 forecaster is not named. Error type: vague attribution. Check: the Morgan Stanley report.
3. "Robots will replace our jobs" is a prediction told as fact.

**F. Story bank**
- Idiom: "thalaiyila manna vaari pottukkura" (throwing mud on our own head) for training your own replacement. Exact and local; it matches the head camera.
- Incident: real workers in Tamil towns.

**G. Language bank**
- "Thalaiyila camera-va kattittu veettu velai senjaale" [~0:00]
- "Actually, AI companies-oda velai dhaan idhu." [~0:10]
- "2050-la 1 billion humanoid robots operation-la irukkum-nu" [~0:13]
- "namma thalaiyila manna vaari pottukkura maadhiri." [~0:27]

**H. What a copycat would miss:** a Tamil idiom about the head for a job done with a camera on the head; the wordplay carries the whole argument.

**I. Loophole and fix:** unnamed forecaster. Rule: name the forecaster for every future number.

---

### 29. GTA 6 ₹10,000 crore (Ddtk11cyLoe, 25 Sep 2026, 49s, 18.4K views)
Teaser, P6, trend. 638 likes, 37 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | More than a year's collection of 7 stars' films | none | none | NONE | box-office trackers (Sacnilk, Ormax) (lead) | 3 |
| [~0:16] | ₹10,000 crore, 3 days before launch | none | none | NONE | no official pre-order figure; Take-Two earnings would be primary (lead) | 3 |
| [~0:26] | 9 in 10 bought the ₹9,500 edition (paraphrased) | none | none | NONE | unknown | 3 |
| [~0:43] | 13 years of waiting | none | own calculation | NONE | GTA V (2013) to GTA VI (2026) | 1 |

**B. Unsourced load-bearing numbers:** ₹10,000 crore, ₹9,500, "9 in 10".

**C. Research moves:** a Tamil-scale benchmark (stars' films) against a rumoured pre-order figure.

**D. Research path:** gaming news and social posts on pre-orders -> convert to crore -> compare with star films -> roast line -> long-form.

**E. Suspect claims**
1. (TOP) Rumour as fact: Take-Two does not publish pre-order revenue, and the reel was posted on 25 Sep 2026 while the launch is 19 Nov 2026 (decode A.20), so "3 days before launch" cannot be a measured number. Error type: rumour as fact, wrong date. Check: Take-Two investor releases.
2. Number drift: 10,000 crore, then `[unclear]`, then 9,500 (logged).
3. The combined star collection is unsourced.

**F. Story bank:** Tamil-scale benchmark (7 stars vs 1 game); a roast for doubters.

**G. Language bank**
- "indha game launch aagradhukku just 3 days munnaadiye" [~0:11]
- "avana vida oru periya muttaal yaarume kidaiyaadhu." [~0:34]

**H. What a copycat would miss:** naming 7 stars brings in every fan base; the insult line dares the doubter to comment.

**I. Loophole and fix:** pre-launch sales from rumour. Rule: pre-launch sales are rumours until the publisher reports them.

---

### 30. Vijay's fines and crowding out (DZ4td-1PO7C, 22 Jun 2026, 49s, 16.5K views)
Skit (Swetha), P1, trend. 559 likes, 3 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | Vijay anna is imposing many fines (peg) | "Vijay anna" | none | VAGUE | TN government orders on fines, 2026 (lead) | 1 |
| [~0:08] | 3 economists studied a day-care centre | "3 economists" | academic paper | VAGUE | Gneezy and Rustichini (2000), "A Fine Is a Price", Journal of Legal Studies | 1 |
| [~0:29] | After the fine, late parents doubled | same | academic paper | VAGUE | same | 1 |
| [~0:32] | This is called the crowding out effect | none | academic paper | NONE | Frey's motivation-crowding theory (lead) | 1 |

**B. Unsourced load-bearing numbers:** "double" (sourced only as "3 economists").

**C. Research moves:** paired a political peg with a famous behavioural-economics study.

**D. Research path:** fines news (new TN government) -> "do fines work?" search -> the day-care study -> concept label -> share line.

**E. Suspect claims**
1. Two authors, not 3 (logged).
2. (TOP) Overgeneralised: the study was 10 Israeli day-care centres with a small fine; it shows a small fine can become a "price". It does not show that big fines (like traffic fines) raise offences. Error type: stretched study. Check: the paper's setup.
3. Label leak: in economics "crowding out" usually means government borrowing pushing out private investment; the day-care idea is "motivation crowding out". Error type: mislabelled concept.

**F. Story bank**
- Incident: the day-care experiment (proof).
- Share: to the "rules strict" friend.

**G. Language bank**
- "Kandippaa, increase dhaan." [~0:05]
- "late-aa varra parents-oda count double aayiduchu." [~0:28]
- "Idhukku per dhaan crowding out effect." [~0:30]
- "kaasu koduthu escape aagalaam-nu" [~0:39]
- "rules strict pannittu irukkura andha friend-ku" [~0:45]

**H. What a copycat would miss:** a new CM's rule meets a famous counter-intuitive study; politics without taking a side.

**I. Loophole and fix:** a small study made universal. Rule: give the study's setting and size, and say when the result holds.

---
### 31. Education spend ranking (DZNEUwDPfsF, 5 Jun 2026, 34s, 15.7K views)
Quiz, P3, timeless. 613 likes, 4 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:14] | China is No.2, about $906 billion a year | none | govt statistic | NONE | China Ministry of Education statistical bulletin on education funding (lead) | 1 |
| [~0:21] | USA is No.1, about $1.1 trillion | none | govt statistic | NONE | NCES Digest of Education Statistics, nces.ed.gov (lead) | 1 |
| [~0:29] | India spends about 4% of GDP | "solraanga" | govt statistic | VAGUE | Economic Survey (education spend as % of GDP); World Bank WDI | 1 |

**B. Unsourced load-bearing numbers:** $906 bn, $1.1 tn.

**C/D. Research moves and path:** country totals from two national sources plus India's share of GDP; quiz ladder. Search "which country spends most on education" -> national figures -> India figure.

**E. Suspect claims**
1. (TOP) Mixed units: the USA and China in dollars, India in % of GDP, so the "ranking" cannot be compared; India's promised rank ("last-aa solren") is never given. Error type: apples vs oranges; open loop never closed. Check: World Bank WDI for all three on one measure.
2. Which US measure (public only, all levels)? Check: NCES.

**F. Story bank:** quiz ladder with "India-vaa? Illa".

**G. Language bank**
- "India-vaa? Illa, India endha stage-la irukku-nu last-aa solren." [~0:04]
- "Appo China-vaa? Yes," [~0:08]
- "Appo, USA? Correct," [~0:16]
- "approx-aa 4% irukku-nu solraanga." [~0:29]

**H. What a copycat would miss:** the quiz rhythm works, but the payoff never arrives; a lesson in what not to do.

**I. Loophole and fix:** two units in one ranking. Rule: one measure for all countries; close every loop you open.

---

### 32. Tesla learned from Domino's (DYYvTWVPkwW, 16 May 2026, 70s, 14.7K views)
Story, P5, timeless. 706 likes, 3 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | Tesla revenue: $4 bn (2015) to $21 bn in 3 years | none | company filing | NONE | Tesla 10-K filings 2015 and 2018, SEC EDGAR | 1 |
| [~0:16] | President Jon McNeill found buying a car took 64 clicks | "Jon McNeill" | interview/podcast | NAMED | McNeill's own talks and posts (lead) | 2 |
| [~0:32] | The Domino's app sells a pizza in 10 clicks | same | interview/podcast | NAMED | same | 2 |
| [~0:40] | A 12-page document cut to 1 paragraph; 3 options | same | interview/podcast | NAMED | same | 2 |
| [~1:04] | This is "frictionless sales" | none | none | NONE | business term | 3 |
| [~1:09] | Revenue rose 10x | none | own calculation | NONE | own maths (wrong) | 3 |

**B. Unsourced load-bearing numbers:** $4 bn, $21 bn, 10x.

**C. Research moves:** an executive's anecdote plus revenue from filings; a named business concept.

**D. Research path:** viral post or podcast clip of McNeill's story -> Tesla revenue from filings -> click counts -> concept label.

**E. Suspect claims**
1. (TOP) Cause stretched: Tesla's 2015 to 2018 growth came mainly from new cars (Model X, Model 3) (lead); one sales-process change gets the credit. Error type: correlation as cause. Check: Tesla 10-K deliveries 2015-2018.
2. 10x vs about 5x (logged).
3. "first company" to make car buying easy: overclaim.

**F. Story bank**
- Incident: an executive opens the Domino's app and counts the clicks (the "aha" scene).
- Analogy: buying a car like ordering a pizza (exact).
- Named idea: frictionless sales.

**G. Language bank**
- "Domino's-oda indha strategy dhaan kaaranam." [~0:05]
- "64 times click panna vendiyadhaa irundhuchu." [~0:24]
- "verum 10 click-la oru pizza vaanga mudiyum-nu" [~0:32]
- "base, mid, top tier-nu full-aa maathittaanga." [~0:50]
- "Idha dhaan business-la frictionless sales-nu solvaanga." [~1:03]

**H. What a copycat would miss:** two click counts (64 vs 10) make "friction" visible to anyone with a phone.

**I. Loophole and fix:** one anecdote carries a revenue jump. Rule: an anecdote cannot carry a revenue multiple; recompute every multiple.

---

### 33. RTE: Delhi 2007 (Dbfzqv7vPKb, 1 Aug 2026, 29s, 13.5K views)
Teaser for the RTE long-form, P4. 333 likes, 22 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | 2007: parents at top Delhi private schools told poor children will join free | none | academic paper | NONE | Gautam Rao (2019), "Familiarity Does Not Breed Contempt", American Economic Review; Delhi EWS quota orders (lead) | 1 |
| [~0:24] | Rich parents feared and went to court | none | court/judgment | NONE | Delhi High Court / Supreme Court records (lead) | 1 |

**B, C, D:** no numbers but 2007; the study is held for the long-form.

**E. Suspect claims:** the 2007 rule applied to private schools on subsidised public land (a land-lease condition) (lead), not to all top schools. Error type: missing condition. Check: Rao (2019) policy section. The teaser stops before any result.

**G. Language bank:** "inime unga pasanga padikka pora" [~0:07]; "court varaikkume ponaanga." [~0:24]

**H/I:** the rich parents' fear is the hook. Rule: a teaser must still pay one fact.

---

### 34. Maternity leave and job loss (DbS1Gx-Pg_u, 27 Jul 2026, 47s, 12.9K views)
Narrator, P4. 250 likes, 7 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:03] | Only India gives 6 months of paid leave | none | none | NONE | ILO maternity leave tables ("Care at Work", 2022) (lead) | 1 |
| [~0:11] | 2017: leave raised from 12 weeks to 6 months | none | regulator | NONE | Maternity Benefit (Amendment) Act 2017, indiacode.nic.in | 1 |
| [~0:28] | 11 to 18 lakh women lost jobs | "Oru team panna study" | consultancy/broker report | VAGUE | TeamLease Services estimate (2018), a projection (playbook Appendix C) | 2 |
| [~0:35] | Startups saw it as a big cost | same | consultancy/broker report | VAGUE | same | 2 |

**E. Suspect claims:** "world-laye" and a projection told as an outcome are logged (both TOP). New: the "team" is a staffing company, which has its own interest in hiring trends; name it.

**G. Language bank:** "Oru team panna study-la" [~0:23]; "18 latcham women-ku direct-aa velai poyirukku." [~0:30]; "government pay pannumaa illa companies pay pannumaa-nu" [~0:41]

**H/I:** "who should pay?" is a real policy question (comments, not shares). Rule: say "projected" for forecasts; name the source and its interest.

---

### 35. Gifts are a deadweight loss (DZe-59uP5zj, 12 Jun 2026, 41s, 11.8K views)
Narrator, P1. 483 likes, 7 comments. Body mostly `[unclear]`.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:13] | Economists say receivers do not value gifts | "economist solraanga" | academic paper | VAGUE | Waldfogel (1993), "The Deadweight Loss of Christmas", American Economic Review | 1 |
| [~0:22] | 1993, "Joel", "The Deadweight Loss of Gifting" | "Joel-nu oru economist" | academic paper | NAMED | same (title misquoted, logged) | 1 |

**E. Suspect claims:** (TOP) the hook "stop giving gifts" rests on one small student survey (lead); later work found gifts can be valued above price (lead: Solnick and Hemenway, 1996). Error type: one-sided, cherry-picked. Check: both papers. Title wrong (logged).

**G. Language bank:** "adha mudhalla stop pannunga." [~0:04]; "naan sollala, economist solraanga." [~0:13]; "Joel-nu oru economist" [~0:23]

**H/I:** a "don't do it" hook on a happy habit is strong; the body is lost to audio. Rule: show the other study when one paper drives a "stop doing X" hook.

---

### 36. Modi's gold appeal (DYUbq5-PSCi, 14 May 2026, 52s, 11.3K views)
Teaser for the gold long-form, P3, trend. 321 likes, 40 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | 10 May: the PM asked people to hold back on gold for a year | English news clip | news outlet | NAMED (clip) | PM's speech text (pmindia.gov.in, PIB); decode A.18 verified the date | 1 |
| [~0:17] | Next day Titan and Kalyan fell up to 10%; thousands of crores of value lost | none | none | NONE | NSE / BSE price history for 11 May 2026 | 1 |
| [~0:36] | RBI quietly brought 168 tonnes home from vaults abroad | none | central bank | NONE | RBI report on management of foreign exchange reserves (lead) | 1 |
| [~0:41] | RBI holds 880 tonnes; 77% (680 t) in India | none | central bank | NONE | same | 1 |

**B. Unsourced load-bearing numbers:** 10%, 168 t, 77%, 680 t.

**C/D. Research moves and path:** news clip -> stock data -> RBI reserves report; "people vs RBI" contradiction built from two documents.

**E. Suspect claims**
1. (TOP) Timing framing: "at the same time RBI made a silent move" suggests a coordinated secret step; RBI's repatriation happened in stages over 2023-2025 and is published in its own reports (lead). Error type: correlation framed as a plan. Check: dates in RBI reports.
2. The 77% share: check the latest RBI report (lead: about two-thirds in 2025).
3. Size of the stock fall: check NSE closes.

**F. Story bank:** news-clip open; consequence (stock crash); contradiction knot; teaser cut.

**G. Language bank**
- "Indian people kitta oru periya request vekkuraar." [~0:03]
- "Next oru one year-ku gold-ae vaangaadheenga-nu sollirukkaaru." [~0:12]
- "ore naal-la thousands of crores market cap kaaliyaagudhu." [~0:22]
- "Aana inga niraya perukku theriyaadha oru vishayam ennanna" [~0:25]
- "RBI silent-aa oru periya move panniirukkaanga." [~0:32]
- "But RBI edhukku India-kulla gold kondu vandhaanga?" [~0:49]

**H. What a copycat would miss:** "people told no, RBI says yes" is a clean contradiction knot.

**I. Loophole and fix:** a secret plan implied by timing. Rule: do not imply a coordinated move without dates.

---

### 37. Suntory belly-fat water (DYt6GjXPVAu, 24 May 2026, 65s, 10.7K views)
Narrator, P5. 413 likes, 6 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:01] | Many of us joined a gym after Vaaranam Aayiram and quit within a month | none | personal experience | NONE | the 2008 film; common experience | 3 |
| [~0:13] | A Japanese company made ₹2,000+ crore from this | none | none | NONE | Suntory Beverage and Food results (lead) | 3 |
| [~0:16] | Oct 2025: Suntory launched a belly-fat water brand (paraphrased) | none | founder/official statement | NONE | Suntory press release, suntory.com (lead) | 1 |
| [~0:25] | It "scientifically" reduces visceral fat (paraphrased) | "solraanga" | founder/official statement | VAGUE | Japan's Consumer Affairs Agency "Foods with Function Claims" database (company-filed evidence) (lead) | 1 |
| [~0:41] | Zomato, Swiggy, Blinkit, Netflix, Urban Company sell laziness | none | none | NONE | own judgment | 3 |
| [~0:54] | India has about 135 million obese people | none | academic paper | NONE | ICMR-INDIAB study, Lancet Diabetes and Endocrinology 2023 (lead) | 1 |

**B. Unsourced load-bearing numbers:** ₹2,000 crore; 135 million.

**C/D. Research moves and path:** product launch news -> company claim -> India market size statistic -> laziness-economy lens. Japanese product news -> Suntory release -> obesity number from an older review -> comment CTA.

**E. Suspect claims**
1. (TOP) Stale statistic: 135 million is an old estimate; ICMR-INDIAB (2023) reports much higher counts for general and abdominal obesity (lead). Error type: outdated data. Check: the ICMR-INDIAB paper.
2. (TOP) A health claim told as science: Japanese "function claim" foods are notified by the company with its own evidence, not approved by the government (lead). Error type: company claim as fact. Check: the CAA database entry.
3. ₹2,000 crore from a product launched months earlier: unsourced and doubtful timing. Check: Suntory results.

**F. Story bank**
- Cinema reference: Suriya's six-pack in Vaaranam Aayiram (2008, factual) -> the universal gym-quit habit.
- Analogy list: the laziness economy (Zomato, Netflix, Urban Company).

**G. Language bank**
- "Suriya maadhiri six-packs vekkanum-nu sollittu gym-ku poyiruppom." [~0:03]
- "water-ngra saadhaarana vishayathukkulla oru function add panni" [~0:30]
- "nammoda laziness-a vechu dhaan periya business panraanga." [~0:38]
- "Netflix irukkuradhunaala, theatre poga vendaam." [~0:47]

**H. What a copycat would miss:** a shared confession (quitting the gym) opens a business lesson about selling laziness.

**I. Loophole and fix:** company health claim as science, old statistic. Rule: say who approved a health claim; use the latest national survey.

---

### 38. UPI is free, so who earns? (DeOx-XajavS, 8 Oct 2026, 55s, 10.7K views)
Narrator, P2. 326 likes, 6 comments. Best of 3 cuts (#62, #63).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:05] | Users pay nothing for UPI | none | regulator | NONE | zero MDR on UPI and RuPay from 1 Jan 2020 (Income-tax Act s.269SU, Rule 119AA); NPCI circulars, npci.org.in (lead) | 1 |
| [~0:15] | UPI is a mall entrance; they earn on every rupee you spend | none | none | NONE | own analogy | 3 |
| [~0:32] | Shops pay ₹100-125 a month for the soundbox | none | founder/official statement | NONE | Paytm / PhonePe merchant pages; One97 Communications results ("device subscription") (lead) | 1 |
| [~0:38] | Loan and mutual fund offers earn commissions from banks | none | company filing | NONE | One97 (Paytm) annual report, financial services revenue (lead) | 1 |
| [~0:45] | Recharges, bills, FASTag earn commission | none | company filing | NONE | same; BBPS rules (lead) | 1 |
| [~0:49] | Now apps charge a platform fee | none | news outlet | NONE | news on UPI app platform fees (lead) | 2 |

**B. Unsourced load-bearing numbers:** ₹100-125; "2 lakh" loan offers.

**C. Research moves:** listed a business model's revenue lines; one analogy; no source named.

**D. Research path:** "how does PhonePe make money" -> explainer articles -> Paytm results (devices, loans) -> soundbox rental page -> analogy -> 3-item list -> comment prompt.

**E. Suspect claims**
1. (TOP) Wrong mechanism: UPI payments to merchants carry zero MDR by law (lead), so apps do not earn a commission on "every rupee" spent. The analogy says the opposite of the rule. Error type: factual error inside the analogy. Check: the CBDT notification (Dec 2019) and NPCI circulars.
2. (TOP) The real payer is missing: the government pays banks an incentive for low-value UPI payments (lead: a Cabinet-approved scheme for FY2024-25). That is the biggest "who pays" fact. Error type: omission. Check: PIB Cabinet release, March 2025.
3. "UPI-kku commission pogum": the money goes to the app or biller, not to UPI / NPCI. Error type: wrong recipient.

**F. Story bank**
- Analogy: a mall entrance (free entry, shops pay inside). Leaky: true for soundboxes and loans, false for payments.
- Sound memory: the soundbox voice "Perappatta Paytm thogai", known to every Tamil shopper.

**G. Language bank**
- "aana adhukku oru rupaa kooda katturadhu illa." [~0:05]
- "Appuram eppadi indha company-laam kodi kodiyaa sambaadhikkiraanga?" [~0:07]
- "UPI-a namma mall entrance maadhiri vechukkalaam." [~0:14]
- "andha dabba free-ye kidaiyaadhu." [~0:29]
- "Neenga endha UPI app-a adhigamaa use panreenga-nu" [~0:52]

**H. What a copycat would miss:** the soundbox's voice line is a shared sound memory; the zero-MDR fact would have been a stronger twist.

**I. Loophole and fix:** an analogy that breaks the rule it explains. Rule: test every analogy against the actual regulation before use.

---

### 39. Brazil transparency card (DYep0WkPnhc, 18 May 2026, 68s, 10.3K views)
Skit (Swetha), P4. 514 likes, 14 comments. Best of 2 cuts (#48).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:14] | Brazilian politicians get an official food and travel budget | none | govt statistic | NONE | Chamber of Deputies expense quota open data, dadosabertos.camara.leg.br (lead) | 1 |
| [~0:18] | Corruption costs Brazil $40 bn+ a year | none | industry body | NONE | FIESP study (2010) estimate (lead) | 2 |
| [~0:22] | Ad agency AKQA and a news portal built the "Transparency Card" | "AKQA" | founder/official statement | NAMED | AKQA case study; Cannes Lions archive (lead) | 3 |
| [~0:35] | Add to Apple / Google Wallet; alert within 5 seconds | none | founder/official statement | NONE | same | 3 |
| [~0:50] | 4,30,000 phones still have it | none | founder/official statement | NONE | same | 3 |
| [~0:53] | Journalists use the data to expose politicians | none | founder/official statement | NONE | same; Brazilian press (lead) | 3 |

**B. Unsourced load-bearing numbers:** $40 bn, 5 seconds, 4,30,000.

**C/D. Research moves and path:** an advertising-award case study, retold. Ad-award site or LinkedIn post -> case-study video -> numbers from the agency -> "should India have this?" CTA.

**E. Suspect claims**
1. (TOP) Self-reported agency numbers (users, 5-second alerts, exposes) told as independent results. Error type: single source with an interest. Check: Cannes entry plus Brazilian news coverage.
2. "within 5 seconds" of a politician spending: expense data is filed and published after the spend, so real time is unlikely. Error type: stretched. Check: how the expense data is published.
3. $40 bn is an old modelled estimate (lead). Check: FIESP.

**F. Story bank:** a phone alert each time a politician spends your money (puts the viewer's phone in the story); Swetha's "niraya messages" joke; "share it so India gets one too".

**G. Language bank**
- "Avlo dhaan, niraya messages." [~0:05]
- "Yes, idha Brazil-la pannirukkaanga." [~0:07]
- "Adhoda name dhaan Transparency Card." [~0:27]
- "Idhula vera level matter ennannaa" [~0:28]
- "idha niraya share pannaa, India-lum varradhukkaana vaaippu irukku." [~1:01]

**H. What a copycat would miss:** the phone-alert image makes a foreign story about you.

**I. Loophole and fix:** marketing case study as evidence. Rule: verify award case-study numbers somewhere independent.

---

### 40. RTE 25% seats (DbhkqhMvWL3, 2 Aug 2026, 28s, 10.1K views)
Teaser, P4. 166 likes, 0 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:11] | Private unaided schools must give 25% of entry seats free | "Right to Education Act padi" | regulator | NAMED | RTE Act 2009 s.12(1)(c), indiacode.nic.in | 1 |
| [~0:22] | The government pays the fee from our taxes | none | regulator | NONE | RTE Act s.12(2): reimbursement capped at per-child state spending (lead) | 1 |

**E. Suspect claims:** minority unaided schools are exempt (Supreme Court, 2014, lead), so "ella private unaided schools" misses an exception. Error type: missing exception. The reimbursement is capped, not the full fee (lead). Error type: stretched. Teaser stops at "3 rules".

**G. Language bank:** "Oru business grow aaganum-na, adhukku efficiency rombave mukkiyam." [~0:00]; "Government's Right to Education Act padi" [~0:10]; "namma pay panna tax money moolamaa" [~0:21]

**H/I:** opens on business efficiency to sell a policy topic. Rule: state the exemptions in any "all X must" law claim.

---

### 41. NEET: TN vs the North (DbHoO5spUSi, 23 Jul 2026, 29s, 9.5K views)
Teaser, P4. 276 likes, 10 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:00] | TN protests against NEET; the North protests for a fair NEET | none | news outlet | NONE | news coverage of NEET-UG protests (lead) | 2 |
| [~0:10] | English news clip on gaps in the education system | news clip | news outlet | VAGUE | unnamed outlet | 2 |
| [~0:22] | Doctors we know gave 2 answers | "doctors-kitta visaarikkumbodhu" | field visit/vox pop | VAGUE | the team's own calls with doctors | 3 |

**E. Suspect claims:** "the North wants NEET" generalises protests about paper leaks. Error type: overgeneralisation. Check: news on the 2024-26 NEET protests. Experts unnamed.

**G. Language bank:** "NEET yen vandhuchu-nu therinjikkalaam." [~0:18]; "Naanga engalukku therinja doctors-kitta visaarikkumbodhu" [~0:20]

**H/I:** the TN vs North contrast pair is the hook. Rule: name at least one expert and their role.

---

### 42. Carryman startup (DZFNvtEPLWp, 2 Jun 2026, 40s, 9.1K views)
Skit ("Dei"), P5, trend. 319 likes, 14 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:06] | Delhi startup Carryman supplies a trained helper | none | founder/official statement | NONE | Carryman website / Instagram; startup news (lead) | 3 |
| [~0:19] | ₹149 an hour | none | founder/official statement | NONE | same | 3 |
| [~0:24] | Only 2, 3 or 4 hour slots | none | founder/official statement | NONE | same | 3 |
| [~0:30] | One helper carries at most 12 kg | none | founder/official statement | NONE | same | 3 |

**E. Suspect claims:** single-source company claims; the price may be a launch offer; check the site and date. The "wives replace husbands" opener risks a gender jab.

**G. Language bank:** "niraya wives avangaloda husbands-a replace panna poraanga." [~0:01]; "Enna da solra?" [~0:04]; "Ippo per hour-ku 149 rupees charge pannittu irukkaanga." [~0:18]; "Aana idhula oru sila conditions-um irukku." [~0:21]

**H/I:** listing the limits (slots, 12 kg) keeps a startup story honest. Rule: date every startup price.

---

### 43. E85 petrol (DaiBfG8vyIw, 8 Jul 2026, 41s, 8.8K views)
Narrator, P3, trend (late peg, about 33 days after launch, decode A.19). 237 likes, 4 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:07] | Last year's bill was 11.5 thousand crore | none | govt statistic | NONE | PPAC import data, ppac.gov.in (crude import bill is in lakh crore) | 1 |
| [~0:10] | E85 launched to cut it | none | news outlet | NONE | Autocar Pro on India's first E85 pump (decode A.19); MoPNG / PIB release (lead) | 2 |
| [~0:13] | 2014: 1.5% ethanol; now 85% | none | govt statistic | NONE | MoPNG / PIB ethanol blending data (lead) | 1 |
| [~0:19] | Ethanol comes from sugarcane and corn | none | budget/scheme document | NONE | National Policy on Biofuels 2018 (amended 2022) | 1 |
| [~0:33] | Normal vehicles face maintenance problems on E85 (paraphrased) | none | none | NONE | SIAM / ARAI notes on flex-fuel vehicles (lead) | 1 |

**E. Suspect claims:** logged: about 100x unit error (crore vs lakh crore), and the national blend rate (E20) mixed with the E85 fuel grade. New: the "bill" is never named (crude? all petroleum?).

**G. Language bank:** "Last year-oda bill mattum 11.5 aayiram kodi." [~0:05]; "E85-nu oru pudhu petrol-a launch pannirukkaanga." [~0:10]; "2014-la ethanol 1.5% dhaan irundhirukku." [~0:13]

**H/I:** unclear audio plus a late peg. Rule: crore vs lakh crore check; name what a bill is for.

---

### 44. NEET: 2 reasons (DbM9C8gvwH2, 25 Jul 2026, 39s, 8.2K views)
Teaser, P4. 177 likes, 7 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:05] | Before 2016 there were 40+ entrance exams | none | court/judgment | NONE | Supreme Court orders on NEET (2016); MCI notices (lead) | 1 |
| [~0:12] | Capitation: a seat sold for ₹2 to 5 lakh in black money | none | parliament answer | NONE | Parliamentary Standing Committee on Health, 92nd report (2016) on MCI (lead) | 1 |
| [~0:24] | The US has no entrance exam | none | none | NONE | AAMC MCAT page (logged wrong) | 1 |
| [~0:27] | The UK asks no science questions | none | none | NONE | UCAT, ucat.ac.uk (aptitude test, no science) (lead) | 1 |
| [~0:31] | India asks tough physics | none | regulator | NONE | NTA NEET-UG syllabus, nta.ac.in | 1 |
| [~0:34] | After NEET, Tamil-medium and government-school entries to MBBS fell | none | govt statistic | NONE | Justice A.K. Rajan Committee report (2021), TN government (lead) | 1 |

**E. Suspect claims:** logged: the MCAT exists. New: (TOP) "₹2 to 5 lakh" capitation looks far too low for MBBS seats (lead: reports ran to tens of lakhs); possible caption error or understatement. Check: the Standing Committee's 92nd report. The UK line is right (lead); keep it. The Rajan Committee data is used but not named (lost authority). TN's 7.5% government-school quota (2020) is missing.

**G. Language bank:** "2016-ku munnaadi varaikkum 40 plus types of examination nadandhuchu." [~0:04]; "Adhu ennannaa, donation dhaan." [~0:15]; "US-la paatheengannaa, entrance exam-ne onnu kidaiyaadhu." [~0:24]

**H/I:** a three-country ladder makes India's exam look harsh. Rule: name the committee report you quote.

---

### 45. Your dress makes you smart, halo effect (Dd_tUOOllSX, 2 Oct 2026, 52s, 8.2K views)
Narrator, P1. 331 likes, 12 comments. Best of 3 cuts (#61, #67).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:03] | Scientists say your dress makes you smart | "scientists solraanga" | academic paper | VAGUE | Oh, Shafir and Todorov, "Economic status cues from clothes affect perceived competence from faces", Nature Human Behaviour (2020) (lead) | 1 |
| [~0:09] | 2020 experiment: same person, rich vs poor clothes, rated more intelligent and successful | none | academic paper | NONE | same | 1 |
| [~0:42] | This is the halo effect | none | academic paper | NONE | Thorndike (1920), "A constant error in psychological ratings" | 1 |

**E. Suspect claims:** logged: "makes you smart" vs "seen as smart". New: the study rated "competence" from faces with clothing cues, not intelligence or success, and the judgments formed within a fraction of a second (lead). Error type: metric swap. The v1 hook (#67, "you can fool everyone with a dress") matched the study better.

**G. Language bank:** "Neenga podra dress ungala arivaali aakkum theriyuma?" [~0:00]; "Naanga sollala, scientists solraanga." [~0:03]; "Idhukku per dhaan marketing-la halo effect-nu solluvaanga." [~0:40]; "people always judge a book by its cover." [~0:46]; "Indha maadhiri ungala yaaravadhu judge pannirundhaa, comment-la sollunga." [~0:49]

**H/I:** a self-improvement promise dressed as science. Rule: the hook uses the study's own word ("competence", "seen as").

---

### 46. 95% of you took a loan (DZhcBdzPcaV, 13 Jun 2026, 27s, 7.8K views)
Countdown, P2. 205 likes, 4 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:01] | 95% of viewers took one of these loans | none | own calculation | NONE | sum of the 5 shares below | 3 |
| [~0:04] | Gold loan about 4% | none | central bank | NONE | RBI "Sectoral Deployment of Bank Credit" (personal loans), rbi.org.in / dbie.rbi.org.in | 1 |
| [~0:09] | Credit card about 5% | none | central bank | NONE | same | 1 |
| [~0:13] | Vehicle loan about 11% | none | central bank | NONE | same | 1 |
| [~0:17] | Personal loan about 27% | none | central bank | NONE | same ("other personal loans") | 1 |
| [~0:21] | Home loan: 48% of the people | none | central bank | NONE | same | 1 |

**B. Unsourced load-bearing numbers:** all six.

**C/D. Research moves and path:** took a central-bank loan table and read it as a survey of people. RBI monthly credit release (or a news summary) -> personal-loan mix -> countdown -> share line.

**E. Suspect claims**
1. (TOP) Share of rupees told as share of people. X: RBI's October 2025 sectoral data puts housing at Rs 31.87 lakh crore, vehicles Rs 6.77 lakh crore, cards Rs 3.03 lakh crore and gold Rs 3.38 lakh crore of about Rs 64.6 lakh crore of personal loans, roughly 49 / 10 / 5 / 5% with "other personal loans" about 25% (search-tool arithmetic; https://website.rbi.org.in/web/rbi/-/press-releases/sectoral-deployment-of-bank-credit-october-2025 ; https://www.business-standard.com/markets/capital-market-news/non-food-bank-credit-rises-11-40-on-year-personal-loans-segment-clocks-surge-of-nearly-13-125123100738_1.html , checked 4 Nov 2026). The reel's 48 / 27 / 11 / 5 / 4 fits this rupee mix (likely an earlier month), but it says "% of the people". Error type: mixed definitions. Check: the RBI table for the month used.
2. 95% is just the sum of the shares (logged).

**G. Language bank:** "Indha video paakkura 95% of the people kandippaa" [~0:00]; "Number 1-la 48% of the people home loan-kaaga edukkuraanga." [~0:20]; "andha nanbanukku indha reel-a share pannunga." [~0:25]

**H/I:** the "95% of you" line pulls everyone in, but it is false. Rule: say what a percentage is a share of (people, loans or rupees).

---

### 47. Bank 3%, "Dei" skit A (DeZFEHuDRT-, 12 Oct 2026, 34s, 7.3K views)
Skit ("Dei"), P2, teaser for the banks long-form. 248 likes, 53 comments (0.72%, a top comment rate).

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:07] | Of ₹100 in your account, only ₹3 is there | none | central bank | NONE | RBI CRR (3%) (lead) | 1 |
| [~0:15] | ₹97 is given out as loans or for business development | none | central bank | NONE | RBI SLR circular; credit-deposit ratio, dbie.rbi.org.in (lead) | 1 |
| [~0:27] | Full long-form is on the channel; comment NUKE | CTA | none | NONE | the banks long-form (10 Oct 2026) | 3 |

**E. Suspect claims:** (TOP) "97% given as loans" is wrong: banks keep a big slice in government bonds (SLR) and the credit-deposit ratio is far below 97% (lead). #10 says "loan or invested", which is closer. Error type: mixed definitions. Check: RBI data.

**G. Language bank:** "Dei, unnoda bank account-la evvalavu kaasu irukku?" [~0:00]; "Appadinnu yaar sonnaa?" [~0:04]; "Ennadi solra?" [~0:13]; "loan-aavo vera vera business development-kko koduthuduvaanga." [~0:17]

**H/I:** the same fact as #10 as a "Dei" skit: 7.3K vs 110K, in line with the playbook's note that "Dei" openers never broke out. Rule: use one correct wording across every cut of a script.

---

### 48. Brazil card, repost (DaAcEe0P6W8, 25 Jun 2026, 64s, 7.2K views)
Re-cut of #39 (narrator, no Swetha).

- **A to E:** same ledger and errors as #39 (TOP: self-reported agency metrics).
- **Change:** the result line is clearer and more honest: "Corruption full-aa-laam ozhiyala" [~0:46] (corruption is not fully gone). Keep this honest version in any reuse.

---

### 49. Metro daily cost (DZUn9jyPBlY, 8 Jun 2026, 55s, 7.1K views)
Countdown, P2. 255 likes, 4 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:15] | Kolkata ₹900 a day, ₹27,000 a month | none | none | NONE | cost-of-living sites (Numbeo) or a blog (lead) | 3 |
| [~0:20] | No.6: ₹1,150 a day, ₹34,000 a month | none | none | NONE | same | 3 |
| [~0:25] | No.5: ₹32,000 a month | none | none | NONE | same | 3 |
| [~0:28] | Delhi ₹40,000 a month | none | none | NONE | same | 3 |
| [~0:32] | Bangalore ₹1,400 a day, ₹42,000 a month | none | none | NONE | same | 3 |
| [~0:36] | Chennai ₹1,000 a day, ₹30,000 a month (paraphrased) | none | none | NONE | same | 3 |
| [~0:44] | Mumbai ₹2,000 a day, ₹60,000 a month | none | none | NONE | same | 3 |

**E. Suspect claims:** the ranking is broken (logged). New: no year and no basis (one person? shared room? which rent?), so nothing can be checked. Error type: undefined measure.

**G. Language bank:** "per day-ku minimum 2000 rupees aagudhu" [~0:45]; "adhigamaa travel panra unga friend-ku share pannidunga." [~0:51]

**H/I:** a city list with no basket. Rule: define who, what rent and which year before ranking cities.

---

### 50. Bank "dopamine" long-form cold open (DeUG3Sdgoej, 10 Oct 2026, 49s, 6.5K views)
Long-form clip, P2. 249 likes, 10 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:18] | Money credited to you moves to another account the next second | none | none | NONE | concept (fractional-reserve banking) | 3 |
| [~0:27] | If everyone asks for their money back, no bank can pay | none | central bank | NONE | concept; deposit insurance by DICGC (dicgc.org.in) is the missing context | 1 |

**E. Suspect claims:** "adutha second-la" (the next second) overstates how lending works. Error type: stretched. The clip has no DICGC line.

**G. Language bank:** "ovvoru vishayam dopamine tharum." [~0:01]; "Super illa?" [~0:15]; "Vera oruthar account-aa?" [~0:22]; "Endha bank-aalayum thiruppi thara mudiyaadhu." [~0:29]; "Appo bank ellaam fraud panraangala?" [~0:31]; "So, let's Nuke It!" [~0:47]

**H/I:** the "credit SMS gives dopamine" opener is a universal feeling, then fear. Rule: never end a money-fear clip without the protection fact.

---
### 51. Why newspapers are big: a tax (DZZywOlPv89, 10 Jun 2026, 49s, 6.4K views)
Narrator, P1. 222 likes, 1 comment. The file is cut after about 41 words.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:25] | 300 years ago Britain put a new tax on newspapers | none | regulator | NONE | Stamp Act 1712 (tax charged by sheet), UK Parliament history pages (lead) | 1 |

**E. Suspect claims:** 2 reasons are promised, about 1 is heard before the cut. The tax was charged per sheet, which is why papers grew large (lead); that key "why" is never heard.

**G. Language bank:** "Indha newspaper ivlo perusaa irukkradhukkaana reason" [~0:00]; "Actually, adhukku 2 reason irukku." [~0:12]

**H/I:** a strong everyday object with a hidden tax, wasted by a cut file. Rule: never post a cut file; check the full audio before posting.

---

### 52. Bubble wrap began as wallpaper (DemAi4bDzss, 17 Oct 2026, 48s, 6.1K views)
Story, P5. 208 likes, 11 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:05] | 1957: 2 engineers made bubble wrap as 3D wallpaper | none | founder/official statement | NONE | Sealed Air company history (sealedair.com); Smithsonian Magazine (lead: Alfred Fielding and Marc Chavannes) | 1 |
| [~0:18] | It failed for years | none | founder/official statement | NONE | same | 1 |
| [~0:22] | 1959: IBM's computers arrived damaged; the engineers pitched it | none | founder/official statement | NONE | same (lead) | 2 |
| [~0:37] | Now one of the most used packing materials | none | none | NONE | judgment | 3 |

**E. Suspect claims:** the common account also includes a failed greenhouse-insulation attempt and dates the IBM use to about 1960 (lead); a small simplification. Inventors not named.

**F. Story bank:** real incident (failed wallpaper -> IBM pitch); payoff "find the purpose after you start".

**G. Language bank:** "aana idha kandupidichadhukkaana reason-e vera." [~0:03]; "Indha maadhiri vilaiyaadradhukku illa, 3D wallpaper-kaaga." [~0:08]; "Idhe dhaan namma business-ku and life-ku." [~0:39]; "start panna apram adhukkaana purpose-a kandupidikkalaam." [~0:46]

**H/I:** ends on a life lesson, not a money number, which this audience rewards less. Rule: name the inventors and the source of the story.

---

### 53. Dubbed movie clip (DZKRp3UPhUV, 4 Jun 2026, 49s, 6.0K views)
Movie clip, pillar X. 145 likes, 2 comments.

- No facts and no channel voice: dubbed film dialogue, mostly `[unclear]`. Not a research or script model. Nothing quoted.

---

### 54. Uber started illegally (DZ7QfX9vBY-, 23 Jun 2026, 46s, 5.5K views)
Story, P5. 189 likes, 3 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:03] | Started illegally, now worth $100 bn | none | none | NONE | Uber market value (NYSE: UBER), exchange data (lead) | 1 |
| [~0:12] | Abroad, a taxi needs a "medallion" licence, like our auto permit (paraphrased) | none | regulator | NONE | NYC Taxi and Limousine Commission (lead) | 1 |
| [~0:16] | 2009: Uber launched and ignored the rules | none | book | NONE | Mike Isaac, "Super Pumped" (2019); Bradley Tusk, "The Fixer" (2018) (lead) | 2 |
| [~0:23] | This is "principled confrontation" in tech | none | none | NONE | one of Uber's own internal cultural values under Travis Kalanick (lead) | 2 |
| [~0:30] | Launch without permission, sign up millions, leave governments 2 options | none | book | NONE | same books | 2 |

**E. Suspect claims**
1. (TOP) Mislabel: "principled confrontation" was one of Uber's own company values (lead), told here as a general tech term; the general idea is often called regulatory entrepreneurship (lead). Error type: misattributed concept. Check: 2017 coverage of Uber's 14 values.
2. Founded 2009, service launched 2010 (lead). Error type: wrong date (minor).
3. "$100 bn" undated; Uber's value has moved a lot (lead). Check: exchange data on the posting date.

**F. Story bank:** the auto-permit comparison makes a medallion instant for Tamil viewers (local, exact).

**G. Language bank:** "Illegal-aa start aana oru business" [~0:00]; "Idhukku peru dhaan tech-la principled confrontation." [~0:21]; "Ippo indha government-ku rende option dhaan irukku" [~0:33]

**H/I:** the "two options for the government" line is the real insight, but the story has no Indian stake. Rule: say whose term a named idea is.

---

### 55. GTA 5 and the 13-year wait (Dd6Vdt-PKNP, 30 Sep 2026, 32s, 4.8K views)
Teaser, P6, trend. 171 likes, 10 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:02] | Day one: $815 million | none | founder/official statement | NONE | Take-Two press release, Sept 2013 (lead) | 1 |
| [~0:05] | Avengers and Avatar take months to collect this | none | none | NONE | Box Office Mojo (lead) | 2 |
| [~0:15] | 3 days: "1 million" dollars (should be billion) | none | founder/official statement | NONE | Take-Two / Guinness record (lead) | 1 |
| [~0:20] | 225 million copies sold so far | none | company filing | NONE | Take-Two quarterly results, take2games.com/ir | 1 |
| [~0:30] | 13 years until the next part | none | own calculation | NONE | 2013 to 2026 | 1 |

**E. Suspect claims:** logged: million vs billion. New: (TOP) "Avengers, Avatar ... pala maasam" (many months): Avengers: Endgame passed $1 billion in about 5 days (lead), so the gap is days, not months. Error type: stretched comparison. Check: Box Office Mojo. 225 million: check the latest Take-Two figure.

**G. Language bank:** "GTA 5 release aagi, 1st day-ve 815 million dollars" [~0:00]; "Aana inga dhaan oru mukkiyamaana kelvi varudhu" [~0:22]; "ivanga 13 varusham wait pannanum?" [~0:30]

**H/I:** the "why wait 13 years?" knot is good, but the teaser stops there. Rule: check the benchmark you claim to beat, not only your own number.

---

### 56. Dubai DIFC (DeeRXQPCUxJ, 14 Oct 2026, 78s, 4.4K views)
Narrator, P5. 168 likes, 0 comments.

**A. Source ledger**

| at | claim (short) | source as said on air | source type | attribution | real home of this source | tier |
|---|---|---|---|---|---|---|
| [~0:09] | 2004: Dubai set up an area with its own legal and regulatory framework | none | regulator | NONE | DIFC founding law (2004), difc.ae (lead) | 1 |
| [~0:23] | Its courts use a UK-based legal system | none | court/judgment | NONE | DIFC Courts (English common law model), difccourts.ae | 1 |
| [~0:31] | Disputes are handled in English | none | court/judgment | NONE | same | 1 |
| [~1:00] | 50 big investment firms (start of 2024) -> 100+ (end of 2025) | none | founder/official statement | NONE | DIFC press releases / annual report (lead: possibly hedge-fund counts) | 1 |

**E. Suspect claims:** (TOP) the 50 -> 100+ count has no category and comes from the promoter itself (DIFC). Error type: undefined metric, self-reported. Check: DIFC 2025 press releases. "UK based legal system": DIFC has its own laws on the English common-law model (lead); fine as layman wording.

**F. Story bank:** named idea: the legal system turned into a "global product"; proof turn "verum theory mattum illa".

**G. Language bank:** "adhu edhu-nu theriyuma?" [~0:08]; "Adhu dhaan DIFC." [~0:18]; "Low tax or zero tax environment mattum irundhaa" [~0:39]; "Aana idhu verum theory mattum illa" [~0:57]; "legal system-a oru global product-aave maathittaanga." [~1:16]

**H/I:** a strong idea (law as a product) with no Indian stake; the foreign-story pattern (decode A.21). Rule: define the unit when a promoter reports growth.

---

### 57. JioPC, narrator cut (DeYkUoim9g5, 12 Oct 2026, 44s, 3.6K views)
Re-cut of #13 (narrator, a day earlier).

- **A to E:** same ledger and errors as #13 (TOP: missing hardware conditions).
- **Change:** a buyer-advice hook, "Pudhu system or laptop vaanga poreengannaa" [~0:00], and future tense "because Jio adha 11 rupees-kku kudukka poraan." [~0:04] (#13 says it is already done). Informal "kudukkuraan" (he gives) for Jio. 3.6K vs 63.9K (18x, decode A.15).

---

### 58. Bank 3%, cut variant (DeUWRCCjAoZ, 10 Oct 2026, 52s, 3.5K views)
Re-cut of #10. The ladder is lost to `[unclear]` audio; only the reveal is readable.

- **A to E:** same as #10 (TOP: CRR told as "your account"; DICGC missing).
- **G:** "Unga account-la irukkuradhu verum oru digital number. Eppadi?" [~0:32]

---

### 59. Bank 3%, "Dei" skit B (DeWLr7dgO2G, 11 Oct 2026, 34s, 3.3K views)
Re-cut of #47.

- **A to E:** same as #47 (TOP: "97% given as loans").
- **G:** "Appadinnu yaar sonnaan?" [~0:04] (the male form "sonnaan" vs "sonnaa" in #47).

---

### 60. AI age, early subscribe ask (DeHbmc1E1fO, 5 Oct 2026, 47s, 3.1K views)
Re-cut of #27.

- **A to E:** same as #27 (TOP: "proved" vs lab marker result; logged overclaim).
- **Change:** the subscribe ask comes before any content: "business, marketing and AI related secrets-kku" [~0:07]. Moving it out of the opening lifted the script to 19.9K in #27 (decode A.15).

---

### 61. Dress, version 2 (Dd_gc0-kxG3, 2 Oct 2026, 52s, 2.7K views)
Re-cut of #45.

- **A to E:** same as #45.
- **Change:** this cut has the clearest mechanism lines: "Aana indha rendu photo-laiyume irukkuradhu ore aalu dhaan." [~0:20] and "namma brain oru kutti shortcut use pannudhu." [~0:24]. The "kutti shortcut" line is the best layman definition of a cognitive bias in the set.

---

### 62. UPI, version 1 (DeLZ9hPk2QY, 7 Oct 2026, 55s, 1.9K views)
Re-cut of #38.

- **A to E:** same as #38 (TOP: commission on every rupee vs zero MDR; government incentive missing).
- **G:** "Idhu oru business model-nu naan ungalukku full-aa explain panren" [~0:09]

---

### 63. UPI, soundbox hook (DeL948_ji8Y, 7 Oct 2026, 51s, 1.7K views)
Re-cut of #38.

- **A to D:** same as #38.
- **E (new):** (TOP) the hook "Niraya kadaila paakkura indha dabba naala dhaan" [~0:00] says the soundbox is why UPI is free. Zero MDR and the government's incentive are what keep it free for users; the soundbox is just one revenue line (lead). Error type: wrong cause.

---

### 64. AI age, Swetha "10 years" (DeHFfbFElqE, 5 Oct 2026, 47s, 1.7K views)
Re-cut of #27 (skit).

- **A to D:** same as #27.
- **E (new):** (TOP) the hook "Swetha, adutha 10 varusham mattum namma uyiroda irundhaa" [~0:00] (survive 10 more years and AI will reset your age) invents a timeline no source gives. Error type: overclaim.
- **G:** the honest limit is clean here: "Adhellaam illa, innum idha humans mela test-e pannala." [~0:40]

---

### 65. TOTO, "nambuveengalaa" (DeD_xyTgTop, 4 Oct 2026, 73s, 1.7K views)
Re-cut of #7.

- **A to E:** same as #7. The hook "oru toilet company kitta irukku-nu sonnaa nambuveengalaa?" [~0:04] claims "AI's future is in a toilet company", an even bigger overclaim than #7. The "nambuveengalaa" dare opener is a logged fail (playbook).

---

### 66. AI age, Swetha "pannuviyaa" (DeGZlzZDPaG, 5 Oct 2026, 47s, 1.5K views)
Re-cut of #27 (skit).

- **A to E:** same as #27.
- **G:** "pannuviyaa, maattiyaa?" [~0:03]; "Thaaralamaa pannuvene!" [~0:03] (the same skit move as #13 JioPC, which worked there at 63.9K but not here).

---

### 67. Dress, version 1 (Dd_X2zziUgX, 2 Oct 2026, 50s, 1.5K views)
Re-cut of #45.

- **A to E:** same as #45.
- **Change:** the hook "Oru dress-a vechu ellaaraiyum yemaatha mudiyum theriyuma?" [~0:00] (a dress can fool everyone) is the most accurate of the three hooks: it is about other people's judgment, which is what the study tested. It got the fewest views; posting order and repost noise mean this proves nothing about accuracy and views.

---

### 68. TOTO, answer first (DeDupqKk_5L, 4 Oct 2026, 74s, 1.3K views)
Re-cut of #7.

- **A to E:** same as #7; "electrostatic" then "electromagnetic" again.
- **Change:** the answer is in line 1: "Neenga ninaikkura endha tech company-um kidaiyaadhu, oru toilet company." [~0:03]. 1.3K vs 119K for the quiz version (decode A.15): the clearest hook test in the data.

---
## Batch summary (all 68 reels)

Counts below come from the ledger tables in this file: 236 rows across 49 cards (plus 1 inline row in card 9). Re-cut cards and the 3 no-fact reels (#24, #25, #53) point to other cards and add no rows. By our reading there are 52 distinct scripts (the labels file groups them into 47 clusters, because it joins pairs like #26 and #36).

### 1. Source-type table

| source type | rows | NAMED | VAGUE | NONE | typical real home |
|---|---|---|---|---|---|
| none (no source, no clear document) | 67 | 0 | 4 | 63 | own claims, prices, rankings |
| founder/official statement (incl. product pages, press releases, case studies) | 24 | 2 | 1 | 21 | jio.com, TOTO, Suntory, Sealed Air, AKQA, DIFC, Carryman |
| central bank | 22 | 3 | 1 | 18 | RBI circulars, Annual Report, reserves report, sectoral credit, State Finances |
| academic paper | 19 | 4 | 5 | 10 | PLOS ONE, AER, JLS, Nature Human Behaviour, Cell, WBRO, Manchester School |
| regulator (incl. laws and rules) | 18 | 2 | 2 | 14 | Income-tax Act and SFT rules, RTE Act, MV Act, Maternity Benefit Act, plain-pack law |
| govt statistic | 15 | 0 | 1 | 14 | PLFS, Economic Survey, PPAC, Commerce Ministry trade data |
| news outlet | 13 | 1 | 2 | 10 | Euronews, ET, NYT obituary, news clips |
| company filing | 12 | 0 | 0 | 12 | Karex, TOTO, Tesla 10-K, RIL, One97, Take-Two |
| own calculation | 10 | 0 | 0 | 10 | per-day, x100, % of total |
| consultancy/broker report | 5 | 1 | 4 | 0 | McKinsey Health Institute, TeamLease, Morgan Stanley |
| magazine/long-form | 4 | 3 | 0 | 1 | The Economist (Big Mac), business histories |
| court/judgment | 4 | 0 | 0 | 4 | DIFC Courts, Supreme Court NEET orders |
| book | 3 | 0 | 0 | 3 | Veblen; Super Pumped; The Fixer |
| industry body | 3 | 0 | 0 | 3 | World Gold Council, FIESP |
| wire | 3 | 0 | 0 | 3 | AFP (head-camera workers) |
| interview/podcast | 3 | 3 | 0 | 0 | Jon McNeill's talks |
| personal experience | 3 | 1 | 0 | 2 | narrator's CA / Big 4 years; gym habit |
| parliament answer | 2 | 0 | 0 | 2 | plastic-note trials; MCI report |
| multilateral | 2 | 0 | 0 | 2 | UNICEF / WHO |
| survey/poll | 2 | 0 | 1 | 1 | plain-pack colour research; founder survey |
| field visit/vox pop | 1 | 0 | 1 | 0 | "doctors we know" (NEET) |
| budget/scheme document | 1 | 0 | 0 | 1 | National Policy on Biofuels |
| **Total** | **236** | **20 (8%)** | **22 (9%)** | **194 (82%)** | |

- **Tiers of the real home:** 139 rows tier 1, 37 tier 2, 60 tier 3.
- **The big gap (E):** 113 rows have a tier-1 home but are spoken with no source at all. NukeIt mostly researches from good documents (RBI, tax rules, company results, journals), but the viewer almost never hears which one. The only regular trust word is "[source] padi", used in 7 of 52 scripts.

### 2. Top named sources (and the big unnamed ones)

**Named on air**

| source as named | reels | used for | real home |
|---|---|---|---|
| RBI ("RBI rules padi", "RBI vandhu", "RBI oru periya caution") | #11, #20, #22 | currency data, locker rule, state-debt warning | rbi.org.in: Annual Report, locker circular (18 Aug 2021), "State Finances: A Study of Budgets" |
| The Economist ("Economist-oda Jan 2026 data padi") | #14 | Big Mac index | economist.com; github.com/TheEconomist/big-mac-data |
| McKinsey ("McKinsey report padi") | #8 | India's burnout rank | McKinsey Health Institute survey (2023, lead) |
| NFHS ("NFHS survey padi") | #5 | height fall | really a PLOS ONE paper (17 Sep 2021) using NFHS-III and IV |
| Arthur Lewis | #15 | dual-sector theory | The Manchester School (1954) |
| Abhijit Banerjee | #22 | freebies study | World Bank Research Observer (2017, lead) |
| Section 80G; Right to Education Act | #3, #40 | legal rules | incometax.gov.in; indiacode.nic.in |
| Warren Buffett | #1 | "moat" | Berkshire Hathaway letters |
| Jon McNeill | #32 | Tesla click story | his own talks and posts (lead) |
| AKQA | #39, #48 | Brazil card | agency case study, Cannes Lions (lead) |
| "Joel" (Waldfogel); "3 economists" (Gneezy and Rustichini) | #35, #30 | gift and fine studies | AER 1993; Journal of Legal Studies 2000 |
| "scientists solraanga", "economist solraanga" | #45, #61, #67, #35 | authority hand-off with no name | Nature Human Behaviour 2020 (lead); AER 1993 |
| English news clip | #36, #41 | the peg | PM speech text; unnamed outlet |
| "doctors we know" | #41 | expert check | own calls |

**Unnamed but recurring (the real research base)**
- **RBI, unnamed:** CRR (#4, #10, #47, #58, #59), SLR and credit-deposit data, the sectoral credit table (#46), reserves report (#26, #36), Annual Report (#11). RBI is the channel's single biggest source, named in only 3 scripts.
- **Tax and law texts:** CBDT SFT list (#12), US IRS rules (#3), MV Act and state road tax (#6), RTE Act (#33, #40), Maternity Benefit Act (#34), plain-pack law (#19).
- **Oil and trade data:** IOCL price build-up and PPAC tax tables (#16, #43); Commerce Ministry trade data and WGC (#26).
- **Company documents:** Karex (#1), TOTO (#7 group), Jio (#13, #57), RIL (#17), Tesla 10-K (#32), One97 / Paytm (#38 group), Take-Two (#29, #55), DIFC (#56).
- **Journals:** PLOS ONE (#5), AER (#33, #35), Journal of Legal Studies (#30), Nature Human Behaviour (#45), Cell and the Nobel record (#27), Manchester School (#15).
- **News pegs:** Euronews / Reuters (#1), MarketWatch (#7), AFP (#28), Autocar Pro (#43), MIT Technology Review (#27, lead).

### 3. Research-move table (52 distinct scripts; a script can show several moves)

| research move | count | reel ids |
|---|---|---|
| One dated news story or wire as the peg | 12 | #1, #7, #11, #17, #22, #26, #27, #28, #29, #36, #41, #43 |
| A regulator rule or law turned into a "you" consequence | 9 | #3, #6, #10, #12, #16, #20, #34, #40, #47 |
| Company results, product page or press release | 10 | #1, #7, #13, #17, #37, #38, #42, #52, #55, #56 |
| A named study or theory brought to India | 10 | #2, #5, #14, #15, #22, #27, #30, #33, #35, #45 |
| Government or central-bank statistics report | 9 | #11, #15, #16, #26, #31, #36, #43, #44, #46 |
| Compare peers (cities, states, countries, firms) | 8 | #6, #7, #14, #15, #16, #31, #44, #49 |
| Own worked arithmetic (per day, x100, % of total) | 6 | #3, #13, #20, #26, #32, #49 |
| Timeline built from archives (founder or brand story) | 6 | #17, #18, #32, #52, #54, #55 |
| Tamil-scale or cinema anchor | 4 | #9, #17, #29, #37 |
| Consultancy or broker report | 3 | #8, #28, #34 |
| Split of a whole (price build-up, revenue lines, loan mix) | 3 | #16, #38, #46 |
| Proof sent off screen ("description-la", pinned comment) | 3 | #3, #5, #6 |
| Personal experience or credential | 3 | #2, #8, #37 |
| Published index or dataset read directly | 2 | #14, #46 |
| Field check or experts asked | 1 | #41 |
| Ad-award case study | 1 | #39 |

Typical depth (I): one anchor document per reel, translated into one everyday picture. Very few reels cross-check a second source.

### 4. Error-pattern table (suspect claims, by type)

| error type | count | reel ids (TOP ones in bold) |
|---|---|---|
| Mixed definitions or metric swap | 11 | #2, **#3**, #8, **#10** (and #4, #58), **#11**, #16, **#23**, **#27**, #45, **#46**, **#47** (and #59) |
| Missing condition or caveat (legal limit, exemption, protection) | 8 | **#3**, **#6**, **#10**, **#12**, **#13**, #20, #33, #40 |
| Correlation as cause | 7 | #5, #15, **#18**, **#22**, **#32**, **#36**, **#63** |
| Stale data or old law told as current | 7 | #3, **#5**, #8, **#12**, #27, **#37**, #39 |
| Wrong fact | 6 | **#19** (India plain packs), #22 (borrow from RBI), **#38** (commission on every rupee), #44 (MCAT, logged), #54 (launch year), #34 ("world-laye", logged) |
| Arithmetic or internal inconsistency | 6 | **#16**, **#23**, **#26**, #32 (10x, logged), #46 (95%, logged), #49 (ranking, logged) |
| Wrong unit or scale | 5 | **#19** (points vs percent), #43 (crore vs lakh crore, logged), #55 (million vs billion, logged), **#15** (no PPP), **#31** ($ vs % of GDP) |
| Misattributed source or concept | 5 | **#5** (NFHS vs paper), **#8** (McKinsey over an unsourced list), **#15** (Lewis), #30 (crowding-out label), **#54** (Uber's own value) |
| Rumour, forecast or unverified claim as fact | 5 | **#1**, **#2**, **#11**, **#20**, **#29** |
| Self-reported or single source with an interest | 5 | **#39** (and #48), #42, **#56**, #28, #34 |
| Stretched or overgeneralised study | 4 | **#22**, **#30**, **#35**, #45 |
| Overclaim in the hook beyond the body | 4 | **#1**, **#27** (and #60, **#64**), #45, #7 (via **#65**) |
| Absolute vs relative, or a stretched benchmark | 3 | **#7** (and #21, #65, #68), **#55**, **#17** |

Three quick web checks confirmed new errors (#5 old data, #19 points vs percent, #46 rupee mix told as people). One check **cleared** a suspect: TN petrol at ₹108 was right in June 2026 (#16). Lesson: verify before calling something an error.

### 5. Story and language bank (best of the batch)

**Best 10 analogies**
1. Silicon wafer = the CD from our childhood (#7, #21, #68): exact visual.
2. Genes = a ceiling; nutrition decides if you touch it (#5): exact.
3. JioPC = Netflix for a whole computer (#13, #57): exact enough.
4. Training robots with a head camera = "thalaiyila manna vaari" (#28): idiom wordplay, exact.
5. Taxi medallion = our auto permit (#54, paraphrased): local and exact.
6. Buying a car should be like ordering a pizza, 64 clicks vs 10 (#32): exact.
7. 10 people chasing one job, so its pay falls (#15): exact supply and demand.
8. "Moat" for a business rivals cannot attack (#1): exact concept, weak evidence.
9. One identical burger as a ruler for currencies (#14): good, but leaky for India (no Big Mac).
10. UPI = a mall entrance, free to enter, shops pay inside (#38): vivid but leaky (zero MDR on payments).
Also: "kutti shortcut" for a cognitive bias (#61); "judge a book by its cover" (#45); the electrostatic chuck as a "magnet" (#7, leaky and the likely cause of the "electromagnetic" slip).

**Best 10 real incidents**
1. The world's biggest condom maker warns of war-time price rises, 2026 (#1).
2. A 100-year-old toilet maker whose chip-tool unit earns half its profit (#7).
3. Australia's 2012 plain packs and the "ugliest colour", Pantone 448C (#19).
4. The Israeli day-care fine that doubled late pick-ups (#30).
5. Roy Raymond's "OK" to a $1 million offer, and his end (#18).
6. A Tesla executive counting 64 clicks vs Domino's 10 (#32).
7. Delhi 2007: rich parents go to court over free seats for poor children (#33).
8. Workers in Chennai and Karur wearing head cameras to train robots (#28).
9. Modi's 10 May 2026 gold appeal and the next-day jeweller-stock fall (#36).
10. Bubble wrap failing as wallpaper, then saving IBM's shipments (#52).
Also: a 2006 Nobel discovery and its cancer risk (#27); Uber ignoring medallion rules (#54); Brazil's politician-spending alert card (#39).

**Best 15 phrases (exact Tanglish)**
1. "Petrol? Illa. Alcohol? Illa. Condom? Yes." [~0:06] #1 (guess-kill ladder)
2. "NVIDIA-vaa? Illa, oru toilet company." [~0:03] #7 (guess-kill)
3. "Yen theriyuma? Kanjathanamaa?" [~0:06] #2 (why + absurd guess)
4. "Appo customers vera supplier kitta poga maattaangala?" [~0:30] #1 (objection said aloud)
5. "Vaaippe illa. Yen?" [~0:34] #1 (kill + self Q&A)
6. "Idhukku per dhaan moat-nu solluvaanga." [~0:39] #1 (named idea)
7. "Aana inga dhaan innoru vishayame irukku." [~0:48] #7 (second-knot turn)
8. "Ippo kadhaiya maathapora 4th part-ku varuvom" [~0:32] #16 (story turn inside a ledger)
9. "Neenga nambalanaalum adhu dhaan solren." [~0:05] #20 (pre-empts disbelief)
10. "adhukkapram mottai adippaanga-nu ellaarukkum theriyum." [~0:41] #13 (skeptic wink)
11. "Thaaraalamaa vaangalen!" [~0:04] #13 (Swetha's eager yes)
12. "Andha OK dhaan avaroda life-oda biggest regret." [~0:42] #18 (story turn)
13. "namma thalaiyila manna vaari pottukkura maadhiri." [~0:27] #28 (idiom payoff)
14. "Adhellaam illa, innum idha humans mela test-e pannala." [~0:40] #64 (honest limit)
15. "toilet-la okkaandhu reel scroll pannittu irukkaan-la" [~1:06] #7 (share roast)
Also strong: "Kodi kodiya transaction panra, andha friend-ukku" #12; "So indha video-va unga appa amma-ku share pannunga." #5; "Corruption full-aa-laam ozhiyala" #48; "machines-lam romba cheap, people oda time romba costly." #15.

**Connector frequency (E, counted across 52 distinct scripts; all 68 in brackets)**

| word | scripts | job |
|---|---|---|
| Aana | 38 (49) | the main turn word |
| So, | 19 (29) | payoff or consequence |
| comment-la sollunga | 15 (20) | comment CTA |
| subscribe / follow ask | 14 (25) | channel ask |
| "Illa," / "Illa." as a guess-kill | 13 (20) | kill the guess |
| Appo | 10 (15) | consequence or the viewer's question |
| Verum | 9 (13) | deadpan shrink ("verum 22 crores") |
| theriyuma? | 9 (15) | curiosity question |
| Actually | 8 (10) | the flip |
| share pannunga | 8 (12) | share CTA |
| Kidaiyaadhu | 7 (12) | flat denial |
| Adhukku munnaadi | 7 (15) | delay device before the ask |
| [source] padi | 7 (7) | the only trust word for sources |
| Kittathatta / approx | 7 (10) | hedge on numbers |
| Idhukku per dhaan | 5 (7) | named idea |
| Sari / Seri | 5 (5) | ladder rhythm |
| Inga dhaan | 3 (9) | the hero enters |

### 6. Rules this batch proves

**5 rules for the research skill**
1. **Unit and base gate.** Every percentage says "of what", every comparison uses one unit, and every calculation keeps one base. Check percent vs percentage points, crore vs lakh crore, million vs billion, PPP for foreign pay. Evidence: #19, #43, #55, #15, #31, #26, #46.
2. **Name the document behind every "padi".** A dataset is not a study (#5), one report cannot cover an unsourced list (#8), and every source needs a year (#5, #8, #37, #27). NukeIt leaves 82% of its facts unattributed even when a tier-1 home exists; we name the document in our notes every time and on air for the key number.
3. **Test analogies and labels against the rule they explain.** UPI's "commission on every rupee" breaks zero-MDR law (#38, #63); "crowding out" (#30), "principled confrontation" (#54), Lewis (#15) and the Big Mac for India (#14) are all mislabelled. Run each analogy past the primary rule before the script uses it.
4. **Rumour and self-report gate.** A policy change needs the regulator's dated notice (#11); pre-launch sales need the publisher (#29); award case studies and promoter counts need an independent check (#39, #56, #42); a "true story" needs who, where and when (#20); a forecast stays a forecast (#1, #34, #28).
5. **Rebuild numbers and add the safety fact.** Recompute every build-up, sum and multiple from one dated official sheet (#16, #23, #26, #32, #46, #49), and always carry the protective caveat: DICGC (#10, #47, #50), legal limits (#3, #6, #12), exemptions (#40), conditions of use (#13). Verify before calling an error: the ₹108 petrol hook was right (#16, X).

**5 rules for the script skill**
1. **Kill the guess inside 8 seconds** with sensible guesses first and a taboo or absurd answer last (#1, #7, #2, #31); never answer in line 1 (#68: 1.3K vs 119K for the quiz cut).
2. **One named idea, landed with "Idhukku per dhaan"** after the mechanism (#1, #2, #30, #32, #45). Use a second label only if it explains the first (#2).
3. **A local anchor in every reel:** a Chennai or TN price (#14, #16), a Tamil town (#28), a Tamil idiom (#28), our heat (#11), a factual cinema reference (#37, #17), or the family (#5, #20).
4. **Honest turn lines buy trust, and the hook never claims more than the payoff.** Keep lines like "mottai adippaanga" (#13), "Adhellaam illa" (#64) and "Corruption full-aa-laam ozhiyala" (#48); fix hooks that overreach (#27, #45, #63, #64, #65). For death or tragedy, add a care line (#18).
5. **End with a share line that roasts a named friend tied to the hook object**, or place it at 0:06 for list reels (#2, #7, #12, #30, #46, #5). Pay off inside the reel: cliffhanger teasers and "description-la" pointers waste the knot (#26, #33, #40, #3, #6).

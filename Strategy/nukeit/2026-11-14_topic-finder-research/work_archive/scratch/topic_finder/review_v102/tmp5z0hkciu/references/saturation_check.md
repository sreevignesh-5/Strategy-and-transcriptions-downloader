# Saturation check (Step 4): is the topic already overdone on Tamil YouTube?

A crowded topic is not dead if our question is different. Entering late with the same answer as the leader is the worst place to be. This step counts recent Tamil long videos on the topic and asks whether our angle is still fresh.

Source: research report 02, section 3 (14 Nov 2026), and `model/weights.json` block `saturation`. Labels: **EVIDENCE** = counted from YouTube. **JUDGMENT** = our rule (the thresholds are first guesses; calibrate them on known hits and misses).

## 1. The 5 verdicts (checked in this order by `tf_model.saturation_verdict`)

| Verdict | Rule on the numbers | What it means for us |
|---|---|---|
| OPEN GAP | 3 or fewer on-topic Tamil long videos in the relevance search **and** 3 or fewer in the "this year" search | Go. The strongest case (check English or Hindi proof of demand) |
| SATURATED | this year: 8 or more Tamil videos with a median under 20,000 views | Only a new question, packaged very differently. Usually skip |
| HOT | this year: 2 or more Tamil videos with 1 lakh+ views | Go fast with a clearly different angle, or skip |
| DEAD | not an open gap; 2 or fewer Tamil videos this year; the older ones have a median under 10,000 and a best under 50,000 | No demand. Skip. (JUDGMENT: a first guess added in the step-2 build) |
| CROWDED | anything else: proven demand, older supply | Go only with a new question or a bigger system |
| NOT CHECKED | the search was blocked, capped or not run | Step 4 is weak; say "saturation not checked" |

JUDGMENT (review round 2, 15 Nov 2026): OPEN GAP now needs both searches. Before, it looked at the relevance search alone, so a topic with 2 Tamil videos over 1 lakh this year (Tata, 14 Nov run) was shown as an "open gap". Now such a topic falls through to SATURATED, HOT or CROWDED.

**How Step 4 scores it:** OPEN GAP passes. CROWDED or HOT pass only with `angle_fresh: true`. SATURATED or DEAD pass only with `angle_clearly_new: true`. Otherwise Step 4 is weak. NOT CHECKED is weak. If the numbers in `candidates.json` give a different verdict from the one written, `score_topics.py` refuses the file: copy the verdict from `youtube_supply.py`.

## 2. Is our angle fresh? (Claude's call, written in `angle_fresh` and `angle_clearly_new`)

- `youtube_supply.py` prints `angle_overlap_max`: the share of our angle's words found in the closest of the top 20 titles. Over 0.6 means "the same answer" (EVIDENCE rule from report 02). JUDGMENT: word overlap is a hint, not proof; read the top titles yourself.
- Fresh (`angle_fresh`): a different question (who profits, against how to use), a bigger system than the one-trick versions, or a fresh peg that makes old videos feel outdated.
- Clearly new (`angle_clearly_new`): a question none of the top 20 asks at all. Use it only when you can name that question in one line.
- Low-quality supply counts as weak supply: tiny or faceless channels with very low views for their age (report 02 found 4, 309 and 1,456 views among the top 5 for Aavin).

## 3. Running it in each mode

**Claude Code:** `python3 scripts/youtube_supply.py "<topic> tamil" --angle "<our angle words>" --entity "<English words>,<Tamil-script words>" --id T1` (or `--file queries.json` with `[{"id", "query", "angle", "entity"}]`). It runs 2 searches per topic (top 40 by relevance, top 40 from this year), keeps long videos of 3 minutes or more that are on topic and Tamil, and prints the counts and the verdict.
- **Entity words in both scripts.** "On topic" means the title holds an entity word. Latin words alone miss Tamil-script titles, so always add the Tamil spelling (`tata,டாடா`; `tea,டீ`). Without one, the script prints a note.
- **English channels shown in Tamil are not Tamil supply.** YouTube shows some English or Hindi channels' titles auto-translated into Tamil script (on 14 Nov 2026: Think School, Business Casual, Simplilearn, Mint, NDTV Profit, Business Today, CNBC-TV18). `ENGLISH_CHANNELS` in the script leaves them out and the script names them; add new ones when you see them (JUDGMENT list). The script also asks YouTube for original-language titles (`lang=en`).
- **The top Tamil list** uses the same filters (on topic, Tamil, not an English channel), so film songs and off-topic hits do not show up. Rules: the YouTube Data API when `YT_API_KEY` is set (the key goes in a header and is never printed), else `python -m yt_dlp` flat search, 6 seconds or more apart, at most 12 YouTube requests a day across runs, a 24-hour cache, and a full stop at the first HTTP 429 or bot check. After a stop, write `verdict: "NOT CHECKED"`, `method: "not_checked"` for the rest.

Copy into `candidates.json` saturation: `verdict`, `method` (`youtube_supply` or `data_api`), `numbers.relevance` and `numbers.this_year` (each with `n_tamil`, `median_views_tamil`, `max_views_tamil`, `n_tamil_100k`), `angle_overlap_max`, then your own `angle_fresh`, `angle_clearly_new`, a one-line `why` with a source id, and `source_ids`.

**Claude chat (no network from the sandbox):** never call YouTube from the sandbox. Use web search for "<topic> tamil" on YouTube and count what you can see (titles, channels, rough views, year). Write `method: "web_search_rough"`, give no `numbers` block, and choose the verdict by the rules above as best you can. **If web search shows fewer than 5 YouTube results for the topic, write `verdict: "NOT CHECKED"` (Step 4 weak), never OPEN GAP:** search engines show few YouTube pages, so "I saw none" is not "there are none" (in testing, Chat saw none for theatres while Code found a 10.5 lakh Tamil video). The Details box labels it "JUDGMENT (rough: web search only)" and the card face says "Rough: web search only".

## 4. Test runs (EVIDENCE, report 02, 14 Nov 2026)

| Query | Relevance: Tamil videos, median, 1 lakh+ | This year: Tamil videos, median, best | Verdict |
|---|---|---|---|
| credit card tamil | 30, 32,408, 8 | 29, 4,861, 239,594 | SATURATED for generic angles (yet the 2 system-angle videos led: Epaphra 239,594, NukeIt 66,813) |
| aavin business model tamil | 27, 9,723, 1 | 17, 27,266, 767,108 | CROWDED |
| IPL business model tamil | 25, 666, 2 | 12, 24,840, 324,509 (NukeIt) | CROWDED (we own it) |
| gold jewellery wastage tamil (skill smoke test, 14 Nov 2026) | 22, 14,526, 3 | 23, 30,038, 2,440,693 (3 over 1 lakh) | HOT |

The credit card row is the lesson: SATURATED for "should you use a credit card", yet a different question ("how they really work, who profits") led the field.

# Measurement kit: what to count, and how

Read this in Step 2 (baseline) and Step 3 (cards). Counts turn "it felt fast" into "a turn every 16 s". The script `scripts/measure.py` (standard library only, Python 3.8 or newer) runs most of them. Copy it to `channels/<ch>/research/analysis_scripts/` for the channel so any number can be re-run.

## Contents
1. The script: commands and what it prints
2. Counts to run on every transcript
3. Timing markers to read by hand
4. Phrase banks: seeds and how to discover a new language's bank
5. Beat words: word budgets from timestamps
6. Small snippets (when you need a count the script does not do)
7. Reels, Shorts and transcripts without timestamps
8. Where outputs go

---

## 1. The script: commands and what it prints

Run from the repo root. `S=.claude/skills/channel-strategy-brain/scripts/measure.py`.

| Command | Does | Example |
|---|---|---|
| `python3 $S baseline META --ids FILE --snapshot YYYY-MM-DD --tz +05:30 --out base.tsv` | Median, Q1 and Q3 (tier cut-offs), mean (for contrast only), top-2 share, like and comment medians, length, provisional list, era medians, cadence, weekday and hour medians, neighbour outlier ratios; per-video TSV with x median, era multiple, neighbour ratio, tier | META is yt-dlp JSON (list, or dict of id to record) or a TSV with a header (`id`, `upload_date`, `views` or `view_count`, `likes`, `comments`, `duration`, `timestamp`) |
| `python3 $S transcripts DIR --lang tanglish --meta META --out counts.tsv` | Per file: lines, unclear %, `[?]` marks, clean words, duration, words a minute, numbers and numbers a minute, first number, question marks and words, turn phrases, re-hook interval, longest stretch with no knot, you, we, you/we ratio, first person, sourcing words, CTA words, sponsor words, words in the first 60 s. Flags files over 15% unclear | `--lang` is one of `tanglish`, `english`, `telugu`, `hindi`; `--phrases my_bank.json` overrides any list |
| `python3 $S corr base.tsv counts.tsv --year 2026` | Spearman rho of every count vs views, optionally inside one year | Prints the "direction only" warning for small n |
| `python3 $S reposts DIR --threshold 0.5` | Near-duplicate transcripts (word 5-gram Jaccard) | Collapse each group before counting |
| `python3 $S starts DIR --top 40 --ids-hits H --ids-misses M` | The most common first words of lines, and which starts hits use more than misses | Finds the connector bank in a new language |
| `python3 $S sweep PATH ...` | House-rule sweep: em and en dashes and emojis, by file and line | Run on every deliverable at S12; critics run it too |

**File names:** name every transcript `<video id>.txt` (or `.md`) so `corr` can join counts to the metadata. Lines may be `[m:ss] text`, `[h:mm:ss] text` or plain text. yt-dlp's `NA` values are skipped.

**Tested on 4 Nov 2026** against the Epaphra decode (41 case studies): median 178,318, Q1 96,072 and Q3 283,029, like rate 3.53%, comment rate 0.155%, era medians (2024 63,486; 2025 133,587; 2026 209,656), Fri 17 and Tue 11 uploads, 24 of 41 in the 15:00 IST hour: all match `channels/epaphraa/research/strategy_decode/MASTER_DECODE.md` section 2. Numbers a minute 2.4 (decode 2.4). Inside 2026: words in the first 60 s vs views rho +0.41 (decode +0.39), you/we ratio +0.43 (decode +0.40), numbers a minute -0.17 (decode -0.23). Small gaps come from counting rules (spoken number words, which lines count as clean). Always report which tool made a number.

**Quartiles** use Python's `statistics.quantiles` default ("exclusive" method), which matches the repo's decodes.

## 2. Counts to run on every transcript

Remove `[unclear]` lines and note-only lines (`[music]`, `[merged into previous line]`) first. The script does this.

| Signal | How | Why |
|---|---|---|
| Words, words a minute | split clean lines on spaces | Pace. Code-mixed words count as one |
| Numbers a minute | digits (with ₹, $, %) plus number words (lakh, crore, million) not right after a digit | Density. "16,660 crore" is one number |
| First number | time of the first line with a number | Hook speed |
| Question density | `?` plus question words per minute | Open knots |
| Turn phrases, re-hook interval | turn-word hits; median gap between them | Pacing |
| Longest stretch with no knot | max gap between lines with a `?` or a turn word | Sag detector |
| Direct address | you-words vs we-words | Preacher vs companion |
| First person | I, my, naan, nenu | Confession density |
| Sourcing words | report, data, study, according, padi, prakaram | Credibility style |
| CTA words | comment, share, subscribe, follow, link, description | CTA type and position |
| Sponsor bridge | sponsor, back to the video, use code, #ad | Ad position |
| Cultural anchors | a hand list per region: actors, films, cricketers, places, festivals, foods, proverbs | Anchor density (count by hand or add a `--phrases` list) |
| Words in the first 60 s | sum of words in lines before 60 s | First-minute fullness |
| Unclear share | `[unclear]` lines / all lines | Tells you what you may not claim |

## 3. Timing markers to read by hand (one row per video, in the card)

`t_topic`, `t_stake`, `t_first_number`, `t_killed_guess`, `t_promise`, `t_sponsor_in`, `t_sponsor_out`, `t_core_answer`, `t_longest_loop_open`, `t_longest_loop_close`, `t_first_cta`, `t_end`.
- Payoff position = `t_core_answer / t_end`.
- Sponsor share = (`t_sponsor_out` minus `t_sponsor_in`) / `t_end`.
- Collect them in one TSV (`channels/<ch>/research/strategy_decode/timing_markers.tsv`) so medians per tier can be computed.

## 4. Phrase banks: seeds and how to discover a new language's bank

The script ships **seed** lists for four languages. They are a start, not truth. A connector you never checked is a guess.

| Job | Tanglish seed | Telugu (Roman) seed | Hindi (Roman) seed | English |
|---|---|---|---|---|
| Turn | aana, aanaa, aanaal, actually, inga dhaan, idhula twist | kaani, ayithe, asalu, ikkade, ante | lekin, par, magar, asal mein | but, however, actually, here's the thing |
| Question | yen, eppadi, enna, evlo | enduku, ela, emiti, entha | kyun, kaise, kya, kitna | why, how, what |
| You | neenga, unga, ungalukku | meeru, meeku, nuvvu | aap, aapka, tum | you, your |
| We | namma, naama, nammal | manam, mana, memu (memu excludes the listener) | hum, hamara, apna | we, our, us |
| I | naan, naanum, enakku | nenu, naa, naaku | main, mera, mujhe | I, my |
| Source | padi, solraanga, report | prakaram, chebutundi, report | mutabik, anusar, report | according to, report |

**How to build the real bank for a new language or channel (30 to 45 minutes):**
1. Run `measure.py starts DIR --top 60` on all transcripts. Turn words and connectors cluster at the start of lines.
2. Run it again with `--ids-hits` and `--ids-misses` (one id per line, from the baseline tiers) to see which starts hits use more.
3. For each candidate, read 3 real lines in context and write what it does (turn, flip, self question, promise of simplicity, hypothetical, deadpan shrink, named idea, research confession, sponsor bridge). Keep only those whose job you can show.
4. If the language is not one you read well, say so in the decode and mark the bank "needs a native check". Check meanings against how people really write online (Reddit, Instagram and YouTube comments in that language), never by literal translation.
5. **Native-script transcripts** (Telugu, Tamil, Hindi script): the seed lists are Roman, so phrase counts come back near zero. Build the bank in the transcript's own script with `starts` (it splits on spaces, so vowel signs stay inside words), or convert the transcripts to Roman script first (a channel version of `tools/tanglish_whisper/TANGLISH_INSTRUCTIONS.md`). Words, numbers and timings work in any script.
6. Save the bank as `channels/<ch>/research/strategy_decode/phrase_bank.json` (keys: turn, question, you, we, me, source, cta, sponsor) and re-run `measure.py transcripts --phrases` with it. Report counts per phrase across hits AND misses (a phrase only misses use is not a hit ingredient).

## 5. Beat words: word budgets from timestamps

Script skills need word budgets per beat measured from real videos, not guessed. Mark beat start times on each card (section 5 of the video card), then:

```python
import re
TS = re.compile(r"^\s*\[(\d{1,2}):(\d{2})(?::(\d{2}))?\]\s*(.*)$")
def beat_words(path, beats):
    """beats = [("hook", 0), ("promise", 42), ("sponsor", 95), ...] start seconds in order."""
    rows = []
    for line in open(path, encoding="utf-8"):
        m = TS.match(line)
        if not m or "[unclear]" in line:
            continue
        a, b, c, t = m.groups()
        s = int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
        rows.append((s, len(t.split())))
    out = []
    for i, (name, start) in enumerate(beats):
        end = beats[i + 1][1] if i + 1 < len(beats) else 10**9
        out.append((name, start, sum(w for s, w in rows if start <= s < end)))
    return out
```

Then take the median words and seconds per beat across the hits of one format. That median is the word budget. Report the range (min to max) next to it.

## 6. Small snippets

**Load yt-dlp metadata (list or dict):**
```python
import json
d = json.load(open("channels/<ch>/data/video_meta.json", encoding="utf-8"))
rows = list(d.values()) if isinstance(d, dict) else d
```

**Upload hour in local time:**
```python
import datetime as dt
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
hour = dt.datetime.fromtimestamp(r["timestamp"], IST).hour  # needs the "timestamp" field
```

**Inside-era contrast (hits with a feature vs without, in one year):**
```python
import statistics as st
def contrast(rows, has, year):
    a = [r["views"] for r in rows if r["upload_date"].startswith(year) and has(r)]
    b = [r["views"] for r in rows if r["upload_date"].startswith(year) and not has(r)]
    return len(a), st.median(a) if a else None, len(b), st.median(b) if b else None
```
Report "n vs n, median vs median, ratio", then compare the ratio with the noise floor.

**Split a combined transcript file** (one file holding many videos, with a heading per video, such as `## 001. Title`). Save one file per video id, named `<id>.txt`:
```python
import re, pathlib
text = open("channels/<ch>/transcripts/combined.md", encoding="utf-8").read()
out = pathlib.Path("channels/<ch>/transcripts/split"); out.mkdir(exist_ok=True)
for n, part in enumerate(re.split(r"\n(?=## )", text)[1:], 1):
    vid = re.search(r"(?:watch\?v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{11})", part)  # the id from a URL line
    name = vid.group(1) if vid else f"{n:03d}"
    path = out / f"{name}.txt"
    if path.exists():
        path = out / f"{name}_{n:03d}.txt"  # never overwrite
    path.write_text(part, encoding="utf-8")
```
Then check: the number of files must equal the number of headings.

**Recalculate a creator's split** (does it add to 100?): list the parts with their times, sum them, and write the gap as craft (rounding) or risk (missing items).

## 7. Reels, Shorts and transcripts without timestamps

- **Reels and Shorts** often have no line timestamps. Use the duration from metadata: words per second = words / seconds. Position = % of words. Top NukeIt reels: about 116 words in 46 s (2.5 words a second).
- **Captions with no timestamps** (Think School style): the script splits long paragraphs into sentences and reports positions as % of words (`position_unit` column says which).
- **Reposts:** run `reposts` before any reel statistic; count each group once.

## 8. Where outputs go

- Scripts: `channels/<ch>/research/analysis_scripts/` (copy `measure.py` there).
- Baseline and counts: `channels/<ch>/research/strategy_decode/baseline.md`, `per_video.tsv`, `counts.tsv`, `timing_markers.tsv`, `phrase_bank.json`.
- Never write into `transcripts/` or `data/` raw files. New metadata pulls get a new dated file.

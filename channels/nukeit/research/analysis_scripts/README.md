# Analysis scripts

Small Python scripts written during chats 2 and 3 (20 Oct 2026). Some produced numbers that the playbook, the research files and the briefs quote. Others were one-off helpers for reading PDFs.

## How to run

- Open a terminal **in the repo root** (the folder that has `CLAUDE.md`).
- Run each script with `python -I`, as shown below. On Windows, add `-X utf8` if Tamil or ₹ characters print badly.
- Libraries needed:
  - `numpy` for `chit.py`.
  - `pypdf` for `pdfmeta.py`, `pdftext.py`, `pdftext2.py`.
  - `PyMuPDF` (imported as `fitz`) for `pdfimg.py`, `pdftext_fitz.py`, `pdfx_extract.py`.
  - All other scripts use only the Python standard library.
- Install the libraries with `pip install numpy pypdf PyMuPDF` if they are missing.

## Scripts that back numbers in the docs

| Script | Run (from the repo root) | Output | Supports |
|---|---|---|---|
| `reels_stats.py` | `python -I channels/nukeit/research/analysis_scripts/reels_stats.py` (no input; data is inside) | Pillar, format, peg, teaser and length stats; comment and like rates; "unique scripts: 47"; "best-version median 21100" | The reels research: pillar figures such as "P2 floor, best-version median 38K" in `../reels_topic_research_and_factcheck.json`, and the 47-script decode in `../reels_channel_decode_and_trends.md` |
| `verify.py` | `python -I channels/nukeit/research/analysis_scripts/verify.py channels/nukeit/data/reel_stats.json` | "collapsed n 53", then medians for follow ask, skit, share, comment, length, words per second and unclear marks | `../../playbook/nukeit_scripting_playbook.md` (v2), e.g. the top-10 average of 2.5 words per second and the unclear-audio medians (15.2K / 23.8K / 18.4K) |
| `cpv.py` | `python -I channels/nukeit/research/analysis_scripts/cpv.py channels/nukeit/transcripts/reels_68_tanglish.txt` | Comments per view, top 15; which reels use each hook or CTA phrase; group medians | Playbook "Rule 2: where the payoff lives affects comments" and Appendix D ("Hook groupings ... were hand-coded") |
| `dates.py` | `python -I channels/nukeit/research/analysis_scripts/dates.py channels/nukeit/transcripts/reels_68_tanglish.txt` | Every reel's posting date and time in IST, in posting order. Saved as `dates_out.txt` (table copy: `channels/nukeit/data/reel_post_times_ist.tsv`) | The timing findings in `../reels_channel_decode_and_trends.md` (May breakout, the 54-day gap, the 16:00-18:00 IST slot) |
| `fmt.py` | `python -I channels/nukeit/research/analysis_scripts/fmt.py channels/nukeit/transcripts/reels_68_tanglish.txt` | Median views for skit vs solo, share CTA, comment CTA and length buckets | The igTrends line "11 two-person Swetha skits median 63.9K vs 10.7K for 57 solo reels" |
| `oecsum.py` | `python -I channels/nukeit/research/analysis_scripts/oecsum.py <file.json> "Importer Country"` | Yearly trade totals with the top 8 partners and their share | Tirupati hair (Reel 4): India 84% of raw hair exports, 98% to Myanmar, China 65.5% of wigs. Input files are in `../source_documents/tirupati_hair_trade_oec_dgft/` |
| `chit.py` | `python -I channels/nukeit/research/analysis_scripts/chit.py` | Yearly cost or return for the month-1 and month-20 winners of an example chit | Reel idea tam-04 (chit fund): about 32.1% a year for the early bidder, about 11.4% a year for the last member. **The "winner month 10" line is invalid; ignore it** (see the comment inside the script) |
| `longform_transcript_stats.py` | `python -I channels/nukeit/research/analysis_scripts/longform_transcript_stats.py` | Words, words per second, connector words, numbers per minute and question marks for 4 long-form videos | One-off pace check for the long-form decode (chat 2). Paths were fixed on 21 Oct 2026 to point to `channels/nukeit/transcripts/longform_tanglish/` |

`dates_out.txt` is the saved output of `dates.py`: the reels' posting times. The same data, as a table, is in `../../data/reel_post_times_ist.tsv`. (The playbook's Appendix D says posting times are "not available"; they are here.)

## Important: hand-coded labels

- `reels_stats.py`, dict `R`: for each of the 68 reels (by rank) it holds views, likes, comments, length, **pillar (P1-P7)**, **format**, **peg**, repost flag, teaser flag and a short label (for example `'Karex condom moat'`). The same table is exported as `../../data/reel_labels.tsv`. If you change one, change the other.
- `cpv.py`: the rank sets `withheld`, `gate` and `offsite` (which reels hold back the payoff, gate it behind a keyword, or send it to the description or the next video). These exist only in this script.
- Do not edit these lists unless you re-check the transcripts.

## Two dedupe rules: 47 vs 53 unique scripts

- `reels_stats.py` merges **11 clusters** of the same script and keeps the best version of each: **47 unique scripts**. The reels research and the reels brief use this.
- `verify.py` merges only **8 groups** of near-identical reposts (it leaves GTA, Gold, NEET and RTE apart and splits the bank reels in two): **53 unique scripts**. The playbook uses this.
- Both are correct for their purpose. When you quote a median, say which count it is based on.

## One-off helpers (no doc number depends on them)

| Script | What it does |
|---|---|
| `condense.py` | Removes `[cite: N]` markers and turns the Gemini SRT transcripts into one `[m:ss] text` line per caption, for easier reading |
| `pdfimg.py` | Saves each PDF page as a PNG (made the DGFT notification image) |
| `pdfmeta.py` | Prints a PDF's metadata, such as its creation date (used to date the TNAU notes) |
| `pdftext.py`, `pdftext2.py` | Extract PDF text with pypdf (made the TNAU `.txt` files) |
| `pdftext_fitz.py`, `pdfx_extract.py` | Extract PDF text with PyMuPDF; `pdfx_extract.py` adds `=== PAGE n ===` markers (made the PVR Inox `.txt` files) |

## Where these came from

- `reels_stats.py` was `scratchpad\scripts\stats.py` on the old laptop.
- `longform_transcript_stats.py` was `scratchpad\stats.py`.
- `oecsum.py` and `pdfimg.py` were in `scratchpad\tools\`.
- The rest were in the chat-3 scratchpad root or `scratchpad\scripts\`.
- Only header comments and the file paths in `longform_transcript_stats.py` were changed when they were copied here (21 Oct 2026). The code itself is unchanged.

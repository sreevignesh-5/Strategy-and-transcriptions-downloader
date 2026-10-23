# NukeIt research folder

This folder holds the research and fact-checks behind the NukeIt topic briefs, for **both reels and long-form**.

- All facts were checked on **20 Oct 2026** unless a file says otherwise.
- Fast-moving items (dates, prices, box office, deadlines) must be checked again before recording.
- Always read the **DO NOT SAY / failed claims** lists before writing a script.

## 1. Which file to open

| You want to... | Open this |
|---|---|
| Write a long-form script from the topic brief | `longform_topic_research_and_factcheck_2026-10-20.md` (read the DO NOT SAY table first) |
| Pick new long-form topics | `../playbook/topic_selection_method.md`, then `longform_topic_backlog.md` |
| Write a reel script | `reels_topic_research_and_factcheck.json` (find the reel's id in `verified`), plus `reels_channel_decode_and_trends.md` |
| Plan Reels 7 and later | `longform_topic_backlog.md` (section "Reels reserve topics") |
| See the original document behind a number | `source_documents/<topic>/` (each folder has its own README) |
| Re-run a statistic | `analysis_scripts/` (see its README) |

## 2. Files in this folder

| File | What it is |
|---|---|
| `reels_topic_research_and_factcheck.json` | Reels research workflow output (chat 3, 20 Oct 2026): 32 ideas, the judges' rankings (`synth`), 11 fact-checked ideas (`verified`) and the Kaviya-Anirudh wedding check (`kaviya`). |
| `reels_workflow_full_result_2026-10-20.json` | The FULL result of the same workflow (23 agents). It adds 3 sections the file above does not have: `reelAnalysis` (decode of all 68 reels), `igTrends` (Instagram ranking rules and a peer-account scrape) and `nowTrends` (dated Oct-Nov 2026 news hooks). |
| `reels_channel_decode_and_trends.md` | Readable version of `reelAnalysis`, `igTrends` and `nowTrends`, with source links. |
| `longform_topic_research_and_factcheck_2026-10-20.md` | The 9 research and fact-check reports behind the long-form topic brief (chat 2), with a DO NOT SAY table at the top. |
| `longform_topic_backlog.md` | Every topic that was researched: picked, backup, reserve, dropped (with the reason) and DO NOT PITCH. Also the reels reserve topics. |
| `source_documents/` | Primary documents (PDFs, text extracts, trade data) behind specific claims. |
| `analysis_scripts/` | The Python scripts that produced the reel statistics and some research figures. |

Related files elsewhere:
- `../playbook/topic_selection_method.md`: how topics are chosen (rounds, scoring tests, mix rules).
- `../playbook/playbook_workflow_result_with_v1_critique.json`: the playbook workflow output, including the critique of the first playbook draft.
- `../data/instagram_reels_grid_2026-10-20.tsv`: the Instagram reels grid snapshot from 20 Oct 2026.
- `../data/reel_labels.tsv` and `../data/reel_post_times_ist.tsv`: table copies of the hand-coded reel labels and posting times made by `analysis_scripts/`.
- `../briefs/archive/nukeit_topic_brief_v1_2026-10-20.html`: the first long-form brief, which has the 8-test scoring table.

## 3. Reel idea ids and their status (21 Oct 2026)

Ids come from the workflow's 4 idea lenses: `pil` = pillar replicator, `tre` = trend-jacker, `mon` = money utility, `tam` = Tamil culture.

| Id | Topic | Status |
|---|---|---|
| pil-2 | Who owns Anirudh's songs (Hukum) | Reel 1, script approved: `../scripts/reels/Reel1_Anirudh_Hukum_Script.md` |
| tre-05 | Zoho gave no hike this year | Reel 2, script written: `../scripts/reels/Reel2_Zoho_Inference_Script.md` |
| tam-03 | The "wastage" line on your jewellery bill | Reel 3 in the reels brief, script not written yet |
| pil-3 | Where your Tirupati hair goes | Reel 4 in the reels brief, script not written yet |
| pil-5 | Pink tax: real or myth? | Reel 5 in the reels brief, script not written yet |
| pil-6 | One wedding = 2x a child's education | Reel 6 in the reels brief, script not written yet |
| tre-04, tam-01, tre-08, pil-1 | RBI hike and EMI tenure, Purattasi chicken prices, tomato price swings, Jailer 2 popcorn | RESERVE: fact-checked, need fresh dates (see `longform_topic_backlog.md`) |
| tre-02 | Deepavali omni-bus fares | DO NOT USE: the user dropped omni-bus |

## 4. Two different "unique script" counts: 47 and 53

NukeIt has 68 reels, but many are re-cuts of the same script. Two files count them differently. Both are right for their own purpose.

- **47 unique scripts** (reels research, `reels_workflow_full_result_2026-10-20.json`, `reels_channel_decode_and_trends.md`, the reels brief):
  - Made by `analysis_scripts/reels_stats.py`.
  - It merges 11 clusters of the same script (TOTO, AI age, Dress, UPI, Bank, JioPC, Brazil, GTA, Gold, NEET, RTE) and keeps the best version of each.
- **53 unique scripts** (`../playbook/nukeit_scripting_playbook.md`):
  - Made by `analysis_scripts/verify.py`.
  - It merges only 8 groups of near-identical reposts. It does not merge GTA, Gold, NEET or RTE, and it splits the bank reels into two groups.
- **Rule:** when you quote a median, say which count it uses. Do not mix a 47-based number with a 53-based one.

## 5. Old laptop paths mentioned inside the JSON notes

The JSON notes point to working files on the old laptop. They are now in the repo here:

| Old path (in the notes) | Now in the repo |
|---|---|
| `scratchpad\bse\0c38ab27-...` | `source_documents/cinema_pvr_inox/PVRINOX_Q1FY27_investor_presentation_2026-07-23.*` |
| `scratchpad\bse\4f36160a-...` | `source_documents/cinema_pvr_inox/PVRINOX_Q1FY26_investor_presentation_2025-08-06.*` |
| `scratchpad\bse\ad799f1a-...` | `source_documents/cinema_pvr_inox/PVRINOX_Q1FY27_earnings_call_transcript_2026-07-24.*` |
| `scratchpad\pinktax_data\nyc.*`, `gao.*`, `cv.*` | `source_documents/pink_tax/` |
| `scratchpad\oec\*.json`, `scratchpad\dgft\notif59_p1.png` | `source_documents/tirupati_hair_trade_oec_dgft/` |
| `scratchpad\dl_tnau\*` | `source_documents/vegetable_prices_tnau/` |
| `scratchpad\tariff.txt` | `source_documents/tn_electricity_tariff/tnerc_tariff_order_2025.txt` |
| `scratchpad\reels.txt` | `../transcripts/reels_68_tanglish.txt` (same file) |
| `Desktop\Transcription download\analysis\shorts.json` | `../data/shorts.json` (same file) |
| `scratchpad\scripts\stats.py`, `scratchpad\stats.py`, `scratchpad\tools\*.py` | `analysis_scripts/` (see its README for the new names) |
| Chat 2: `scratchpad\pdf\dfs_faq.txt`, `paytm.pdf` | `source_documents/longform_upi_mdr/` |

## 6. What was never saved

- The Apify datasets (apify/instagram-reel-scraper, 20 Oct 2026) behind the peer-account numbers were not saved. `reels_workflow_full_result_2026-10-20.json` is the only record.
- `scratchpad\bse\nb.html` and `nb.txt` were an "Access Denied" page for a NewsBytes link, so they were left out.

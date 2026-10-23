# Cinema: PVR Inox source documents

**Supports:** reel idea **pil-1**, "Why theatre popcorn costs ₹300" (Jailer 2 popcorn).

**Status: RESERVE.** pil-1 was fact-checked but is not in the final 6 of the reels brief (pink tax and the others were picked). The final judge note says: "Backup for the business-model slot. Peg it to Deepavali releases, not Jailer."

The fact-check is in `../../reels_topic_research_and_factcheck.json`, entry `verified` with id `pil-1`.

## Warnings (from the fact-check)

- **Do not use Arihant F&B cost rows.** The Arihant Q2 FY26 note has F&B cost rows that don't match the company's figures.
- **Do not say "PVR paid about 39% of ticket sales to producers".** That comes from Sharekhan's movie exhibition cost divided by ticket sales. The company's own film hire cost is 46.1% (Q1 FY26) and 43.9% (Q1 FY27). Use "about 44-46%".
- **Do not say "₹300 popcorn costs ₹75".** No popcorn-specific cost was found. The only real figure is average F&B raw-material cost (COGS): 21.2% of F&B sales in Q1 FY27.
- **"76-79% margin" is gross margin, not profit.** Rent (₹340.6 cr a quarter), staff and power still come out of it.
- **The ₹190 ticket cap for Jana Nayagan could not be checked.** The NewsBytes page returned "Access Denied", so it was not saved. Drop that claim.

## Files

| File | What it is | Source | Supports |
|---|---|---|---|
| `PVRINOX_Q1FY27_investor_presentation_2026-07-23.pdf` + `.txt` | PVR Inox Q1 FY27 investor presentation, filed 23 Jul 2026 | https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=0c38ab27-2bbe-426d-8cc4-a821561c5856.pdf | Q1 FY27 tickets ₹837.2 cr, F&B ₹557.8 cr, F&B COGS 21.2% (23.4% a year earlier), rent ₹340.6 cr; per moviegoer about ₹128 from the ticket vs about ₹120 from food |
| `PVRINOX_Q1FY26_investor_presentation_2025-08-06.pdf` + `.txt` | PVR Inox Q1 FY26 investor presentation, filed 6 Aug 2025 | https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=4f36160a-17bb-4296-9082-8f2de119f390.pdf | Q1 FY26 tickets ₹728.1 cr, F&B ₹491.9 cr (as first reported) |
| `PVRINOX_Q1FY27_earnings_call_transcript_2026-07-24.pdf` + `.txt` | Transcript of the Q1 FY27 earnings call held 24 Jul 2026 (filed with the exchanges on 30 Jul 2026 under Regulation 30) | https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=ad799f1a-bb17-485a-851b-476e562722cf.pdf | Film hire cost 43.9% (Q1 FY27) and 46.1% (Q1 FY26); film hire is higher in weeks 1-2 than weeks 3-4; spend-per-head growth split about 70% value, 30% volume |
| `sharekhan_PVRINOX_Q1FY26_update_2025-08-11.pdf` + `.txt` + `_layout.txt` | Sharekhan broker note on Q1 FY26, 11 Aug 2025 | https://www.sharekhan.com/MediaGalary/docs/PVR-Aug11_2025-202508121515238974120.pdf | Q1 FY26 F&B consumption cost ₹119.6 cr (matches the company deck) |
| `arihant_PVRINOX_Q2FY26_result_update_2025-10-20.pdf` + `.txt` + `_layout.txt` | Arihant Capital result update on Q2 FY26, 20 Oct 2025 | https://arihantresearch.arihantcapital.com/Insti/PVR_Inox_Ltd_Q2FY26_Result_Update.pdf | Nothing on screen. **Do not use its F&B cost rows.** |

## About the text files

- `.txt` files with `=== PAGE n ===` markers were made with `../../analysis_scripts/pdfx_extract.py` (PyMuPDF).
- `_layout.txt` files hold the same note, extracted with `pdftotext -layout`. They are not shorter; they only keep the page layout.
- The two broker PDFs were recovered on 21 Oct 2026 from the chat-3 session's saved web fetches.

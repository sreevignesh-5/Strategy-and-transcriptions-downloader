# Master build v2, round 3 (5 Nov 2026): research by pattern, and the HTML research brief

## Transcript layer
- The source ledgers of every video (about 5,600 rows across the three channels, from the Layer 1 forensics) were regrouped by each video's round-1 pattern label: what kinds of sources each pattern rests on, and how often their real home is Tier 1.
- Findings (E): Think School teardowns (T8) 56% Tier 1 home, exposés (T13) 53%, chronicles (T1) 30%; Epaphra's civic money trail (P7) 48%, stage ladder (P8) 5%, primer 0%; NukeIt's top long-forms rested on the weakest sourcing (IPL 8%, hierarchy 4%), and its errors sit in those same patterns.

## Built
- `references/pattern_research_needs.md` in each research skill: for every script pattern, what the research must deliver, what the channel used (measured), and our higher bar.
- `scripts/make_brief.py` (same in all three research skills): brief.json + claims.jsonl to a self-contained `brief.html` (light and dark, phone-friendly, no dashes, claim ids linked to the numbers table with status colours) and `brief.pdf` (Python or Node Playwright; otherwise print from a browser). It warns when the brief cites an id missing from the claim log.
- `references/brief_schema.md` in each research skill: the fields, with the touch-point table (one row per beat of the recommended pattern) as the script outline, and stories with telling notes.
- Research SKILL.md: L0 picks the script pattern and copies its checklist; L3 writes stories in the brief format with telling notes; L7 writes brief.json, runs the script, and renders the page at two widths; gates added.
- Script SKILL.md: the brief is now the best input; its touch-point table is the outline, its DO NOT SAY list is binding.
- Example: `nukeit-research/references/example_brief_csk.json` (from the CSK test dossier; replaced in round 5 by the full worked example in `references/examples/`).

## Check
- Built the CSK brief: `channels/nukeit/research/dossiers/2026-11-05_csk-without-dhoni/brief.html` and `brief.pdf` (206 KB).
- Looked at it at 1280 px and 390 px: no sideways scroll; story cards, touch-point table and numbers table read correctly.
- First PDF attempt failed (Python Playwright not installed); added a Node Playwright fallback; second run wrote the PDF.

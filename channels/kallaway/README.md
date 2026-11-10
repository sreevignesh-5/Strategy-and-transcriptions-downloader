# Kallaway Marketing (@kallawaymarketing)

- **Links:** YouTube: https://www.youtube.com/@kallawaymarketing/videos (103 long-form videos listed on 10 Nov 2026)
- **Language / style:** the channel is in English; our script skill writes in **Tanglish** (user request, 10 Nov 2026)
- **Goal:** every long-form transcript in GitHub; decode how the channel researches, teaches and tells stories (frameworks, analogies, shapes and visuals, story structure); build `kallaway-research` and `kallaway-script` (Tanglish) following `docs/NEW_CHANNEL_PIPELINE.md`
- **Started:** 10 Nov 2026

## Folders (same layout for every channel)

| Folder | Put here |
|---|---|
| `briefs/` | Topic briefs (one HTML page per deliverable type) |
| `playbook/` | How this channel writes: hooks, structure, CTA, checklist |
| `scripts/` | Finished scripts (`reels/`, `longform/`), drafts in `drafts/` |
| `transcripts/` | The channel's own video/reel transcripts |
| `data/` | Views, likes, comments, dates (JSON/TSV) |
| `research/` | Fact-check logs, topic backlog, `source_documents/` |
| `source_files/` | Files the user gave us (PDFs, HTML) |

## Status
- **10 Nov 2026: all 103 transcripts are in** (`transcripts/longform/`): 2 from yt-dlp with timings, 101 through Apify on GitHub's servers (user approved; cost about $0.00002), as plain sentences without timings. 559,643 words, median 5,045 a video, 226 spoken words a minute; no file is cut short. Views are YouTube's rounded counts and dates are approximate (from the channel tab), in `data/video_list.tsv` and `data/video_meta.json`.
- 10 Nov 2026: 103 videos listed (`data/video_list.tsv`). Captions from this cloud session hit YouTube's HTTP 429 after 3 videos, so the download stopped (house rule). The rest download on GitHub's servers through `.github/workflows/yt-captions.yml` (request file `tools/youtube_captions/requests/kallaway.env`). Transcripts land in `transcripts/longform/<date>_<id>.txt`, stats in `data/video_meta.json`.
- 10 Nov 2026, later: the GitHub Actions run listed the channel but YouTube's bot check blocked the captions at video 1. One slow retry from the cloud session is scheduled (60 minutes' wait, one video every 20 seconds, stops at once on a block). If that fails too, the remaining options are: run `python tools/youtube_captions/channel_captions.py "https://www.youtube.com/@kallawaymarketing/videos" channels/kallaway --sleep 8` on the user's own PC (home internet is rarely blocked), or Apify (paid, a few cents to about $0.50 for 101 videos, only after the user's yes).
- **10 Nov 2026: decode done.** All 103 transcripts read in full, one card per video (`research/skill_decode/cards.md`); baseline, patterns, pillars and contrasts with a noise floor (`research/strategy_decode/`, start with `MASTER_DECODE.md`); 27 of Kallaway's claims checked at original sources (`research/strategy_decode/verification_and_errors.md`). Mission page: `playbook/kallaway_mission_page.html`.
- **10 Nov 2026: skills built.** `.claude/skills/kallaway-research` (Topic Finder + Deep Research under the hard rules: 60 to 120 worked minutes, 3 to 5 checks a claim, unclear claims eliminated) and `.claude/skills/kallaway-script` (Tanglish reels and long-form; 10 long-form and 8 reel patterns; our reel speed 186 words a minute, about 180 words a reel).
- **10 Nov 2026: end-to-end test passed.** Research on "sends vs likes" (`research/dossiers/2026-11-10_instagram-sends-signal/`, 32 claims: 24 verified, 8 eliminated; 60 worked minutes; "Readiness: OK"), then two Tanglish reels in two patterns (`scripts/reels/Sends_vs_Likes_KR1_reel_TEST.md`, `..._KR7_reel_TEST.md`), both clean on `check_script.py`. Test log and the skill fixes it caused: `docs/skill_build_log/kallaway/test_runs.md`.

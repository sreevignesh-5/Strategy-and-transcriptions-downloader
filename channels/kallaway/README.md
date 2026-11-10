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

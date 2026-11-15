#!/usr/bin/env bash
# NukeIt audience listening run (about 25 to 35 minutes of machine time, 30 to 45 minutes of reading).
# Run from Git Bash. Each step saves its raw data before the next starts, so a dropped connection loses nothing:
# re-run the same command and finished files are skipped.
set -u
cd "$(dirname "$0")"
RUN="runs/$(date +%Y-%m-%d)"
mkdir -p "$RUN"
export YT_DIR="$RUN/yt"   # comments for this run only; re-running the same day resumes instead of re-downloading

# 1. Choose videos: NukeIt's top 8 long + top 6 Shorts + newest 3 Shorts, and the top 3 recent money/business videos
#    from 8 Tamil channels. --fresh pulls channel lists with yt-dlp (one request per channel, 6 s apart).
python -X utf8 build_video_list.py --fresh --days 120 --per-channel 3 --out "$RUN/video_list.tsv"

# 2. Comments: top 150 top-level comments per video, one info.json per video, 4 to 6 s between videos,
#    stops on a YouTube bot check, waits 45 to 60 s and retries on network errors.
python -X utf8 fetch_comments.py "$RUN/video_list.tsv" "$YT_DIR"

# 3. Feeds: Reddit top (month and year) for r/Chennai, r/TamilNadu, r/india, r/IndiaInvestments, r/personalfinanceindia,
#    r/coimbatore, r/IndianConsumer; Google News Tamil top + Tamil business + Tamil gold + English TN business searches.
#    6 to 9 s between requests; on HTTP 429 waits 60 s. Delete feeds_raw/*.xml first to force a refresh.
rm -f feeds_raw/*.xml
python -X utf8 fetch_feeds.py

# 4. Counts: language, intents, signals, themes, request list, per-channel reading digests.
python -X utf8 analyse_comments.py
python -X utf8 signals.py
python -X utf8 themes.py
python -X utf8 requests_extract.py

# 5. Human step (do not skip): read digest_*.txt and requests_raw.txt, code the top 5 comments per video
#    (edit the codes list in code_top5.py), then: python -X utf8 code_top5.py
cp comments_all.tsv lang_summary.tsv intent_summary.tsv signals_summary.tsv themes_count.tsv requests_raw.txt "$RUN/" 2>/dev/null
echo "Done. Outputs copied to $RUN"

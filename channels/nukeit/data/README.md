# NukeIt data files

These are snapshots from October 2026. Views keep changing, so re-pull fresh numbers before quoting them in a pitch. The key numbers are summarised in [`docs/STATS.md`](../../docs/STATS.md).

## The files

| File | What it is | Rows |
|---|---|---|
| `longform_video_list.tsv` | Long-form videos: video id, length in seconds, title. No header row. Input list for the Tanglish pipeline | 13 |
| `video_meta.json` | Long-form videos with YouTube metadata: id, title, upload_date, duration, view_count, like_count, comment_count, tags, description, channel_follower_count | 13 |
| `shorts.json` | YouTube Shorts: id, title, views | 154 |
| `streams.json` | Live streams: id, title, views | 1 |
| `reel_stats.json` | Instagram reels: measured from the transcripts (see below) | 68 |
| `reel_labels.tsv` | Instagram reels: hand-coded pillar, format and timing (see below) | 68 |
| `reel_post_times_ist.tsv` | Instagram reels: posting date and time in IST (see below) | 68 |
| `instagram_reels_grid_2026-10-20.tsv` | The reels shown on the @nuke.it._ Reels tab on 20 Oct 2026, in grid order (see below) | 54 |

All 3 reel files use the same `rank` (1 = most viewed of the 68) and the same `code`. A reel's link is `https://www.instagram.com/reel/<code>/`.

## reel_stats.json

Made on 20 Oct 2026 from the 68-reel transcript text (`channels/nukeit/transcripts/reels_68_tanglish.txt`).

- `rank`, `code`, `sec` (length in seconds), `views`.
- `words`: word count of the transcript, without its "Hook (first lines)" line; `wps`: words per second.
- `unclear`: how many "[unclear]" marks the transcript has.
- `skit`: true if Swetha, Prasanna, Dei or Dave is named near the start.
- `share`, `comment`, `follow`: true if the transcript contains "share", "comment", or "follow"/"subscribe".

## reel_labels.tsv

The hand-coded table behind the content pillars and the playbook evidence. It is exported from the `R` table in `channels/nukeit/research/analysis_scripts/reels_stats.py`. Its views and lengths match `reel_stats.json`.

| Column | Meaning |
|---|---|
| `rank`, `code` | As above |
| `views`, `likes`, `comments`, `sec` | The numbers typed into the table (20 Oct 2026) |
| `pillar`, `pillar_name` | P1 to P7, or X for other. The pillar table is in `docs/STATS.md` |
| `format` | skit, narrator, quiz, rapidfire, countdown, lfclip, teaser, list, story, streetgame or movieclip |
| `peg` | Timing: timeless, trend-framed-timeless, trend, data-peg, LF-peg, seasonal, unclear or none. Meanings are in `docs/STATS.md` |
| `repost_flag` | 1 = marked by hand as a repost version (22 reels, all inside a repost group). Some group members are 0, so use `cluster` and `best_version` to remove reposts |
| `cluster` | Repost group (11 groups: TOTO, AIage, Dress, UPI, Bank, JioPC, Brazil, GTA, Gold, NEET, RTE). Empty = not in a group |
| `best_version` | yes = the most-viewed version of its group, or not in a group. 47 rows are "yes" (the 47 unique scripts) |
| `teaser` | 1 = a teaser or clip for a NukeIt long-form video (16 reels) |
| `label` | A short description of the reel |

The playbook counts reposts with a narrower set of 8 groups (53 unique scripts, in `verify.py`). See `docs/STATS.md`.

## reel_post_times_ist.tsv

Made from `channels/nukeit/research/analysis_scripts/dates_out.txt` (code: `dates.py`). The time is decoded from each reel's shortcode, which holds the upload time. Rows are in date order, from 11 May 2026 to 17 Oct 2026.

| Column | Meaning |
|---|---|
| `date_ist`, `weekday`, `time_ist` | Posting date, day and time (24-hour clock, IST) |
| `rank`, `code`, `sec`, `views` | As above |
| `like_pct` | Likes as a % of views |
| `comments` | Comment count |

Not analysed yet (for example, the best day or hour to post).

## instagram_reels_grid_2026-10-20.tsv

Made from a saved copy of the @nuke.it._ Reels tab (20 Oct 2026). That saved page is never pushed, because it holds the logged-in viewer's session data.

| Column | Meaning |
|---|---|
| `grid_pos` | Position on the Reels tab (1 = top left) |
| `code` | Reel shortcode |
| `pinned` | yes = pinned (3 reels) |
| `likes`, `comments`, `views_shown` | As shown on the page, for example "1.7m" or "6,138" |

14 of the 68 analysed reels are not on the tab (ranks 4, 21 and 57 to 68).

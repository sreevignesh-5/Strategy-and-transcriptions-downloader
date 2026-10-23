#!/usr/bin/env python3
"""Optional: pull fresh YouTube numbers (views, likes, comments) for the NukeIt long-form videos.

Run from the repo root with the main environment (Windows shown; Mac/Linux use .venv/bin/python):
  PYTHONIOENCODING=utf-8 .venv/Scripts/python tools/refresh_youtube_stats.py

It reads the video ids from channels/nukeit/data/longform_video_list.tsv (id <TAB> seconds <TAB> title),
asks YouTube for each video's details with yt-dlp (nothing is downloaded), waits 3 to 7 seconds
between videos, and stops at once if YouTube starts blocking (HTTP 429).

It writes a NEW file, channels/nukeit/data/video_meta_<today>.json, with the same fields as the Oct 2026
snapshot (channels/nukeit/data/video_meta.json), which it never overwrites. Afterwards, ask Claude to
update docs/STATS.md from the new file.

Options:
  --list FILE   the id list to read (default: channels/nukeit/data/longform_video_list.tsv)
  --out FILE    where to write (default: channels/nukeit/data/video_meta_<today>.json)
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

FIELDS = ["id", "title", "upload_date", "duration", "view_count", "like_count", "comment_count",
          "tags", "description", "channel_follower_count"]
ROOT = Path(__file__).resolve().parent.parent


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--list", type=Path, default=ROOT / "nukeit" / "data" / "longform_video_list.tsv")
    p.add_argument("--out", type=Path,
                   default=ROOT / "nukeit" / "data" / f"video_meta_{time.strftime('%Y-%m-%d')}.json")
    a = p.parse_args()

    snapshot = ROOT / "nukeit" / "data" / "video_meta.json"
    if a.out.resolve() == snapshot.resolve():
        sys.exit("Refusing to overwrite the Oct 2026 snapshot (video_meta.json). Choose another --out name.")
    if not a.list.is_file():
        sys.exit(f"Video list not found: {a.list}")
    ids = [l.split("\t")[0].strip() for l in a.list.read_text(encoding="utf-8").splitlines() if l.strip()]
    ids = [i for i in ids if len(i) == 11]
    if not ids:
        sys.exit("No video ids found in the list.")
    try:
        import yt_dlp
    except ImportError:
        sys.exit("yt-dlp is missing. Run the setup in tools/README.md first.")

    out, failed = [], []
    opts = {"quiet": True, "no_warnings": True, "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        for n, vid in enumerate(ids, 1):
            try:
                d = ydl.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
                out.append({k: d.get(k) for k in FIELDS})
                print(f"{n}/{len(ids)} {d.get('upload_date')} views={d.get('view_count')} "
                      f"likes={d.get('like_count')} comments={d.get('comment_count')} "
                      f"{(d.get('title') or '')[:60]}", flush=True)
            except Exception as e:
                msg = str(e).splitlines()[0][:150] if str(e) else type(e).__name__
                print(f"{n}/{len(ids)} {vid} FAILED: {msg}", flush=True)
                failed.append(vid)
                if "429" in msg or "Too Many Requests" in msg:
                    print("YouTube is blocking this connection (HTTP 429). Stopping now; try again in a few hours.")
                    break
            if n < len(ids):
                time.sleep(random.uniform(3, 7))

    if out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nSaved {len(out)} of {len(ids)} videos to {a.out}")
        if out[0].get("channel_follower_count"):
            print(f"Channel subscribers now: {out[0]['channel_follower_count']}")
    if failed:
        print(f"{len(failed)} failed: {', '.join(failed)}")
    return 0 if out else 1


if __name__ == "__main__":
    sys.exit(main())

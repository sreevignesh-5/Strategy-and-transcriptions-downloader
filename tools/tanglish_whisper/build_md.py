"""Step 5: assemble the Markdown deliverables.

  .venv/Scripts/python tools/tanglish_whisper/build_md.py <videos.tsv> <raw_dir> <tanglish_dir> <out_dir> "<Channel name>"

Writes:
  <out_dir>/<Channel>_Tanglish_Transcripts.md     Roman-script Tanglish, index + every video
  <out_dir>/<Channel>_TamilScript_Transcripts.md  raw Whisper output (Tamil script), for cross-checking
  <out_dir>/videos/NNN - <title>.md               one Tanglish file per video
"""
import json
import re
import sys
import time
from pathlib import Path


def safe(s, n=90):
    return re.sub(r'[\\/:*?"<>|\r\n\t]+', " ", s).strip()[:n].rstrip(". ")


def mmss(sec):
    sec = int(float(sec))
    return f"{sec // 60}:{sec % 60:02d}"


def main(tsv, raw_dir, tang_dir, out, channel):
    rows = [l.split("\t", 2) for l in Path(tsv).read_text(encoding="utf-8").splitlines() if l.strip()]
    (out / "videos").mkdir(parents=True, exist_ok=True)
    name = channel.replace(" ", "_")
    tang_blocks, raw_blocks, index = [], [], []
    for i, (vid, dur, title) in enumerate(rows, 1):
        meta = json.loads((raw_dir / f"{vid}.json").read_text(encoding="utf-8")) if (raw_dir / f"{vid}.json").exists() else {}
        tfile, rfile = tang_dir / f"{vid}.txt", raw_dir / f"{vid}.txt"
        head = (f"## {i:02d}. {title}\n\n"
                f"- **URL:** https://www.youtube.com/watch?v={vid}\n"
                f"- **Duration:** {mmss(dur)}\n")
        unclear = 0
        if tfile.exists():
            body = tfile.read_text(encoding="utf-8").strip()
            unclear = body.count("[unclear]")
            block = head + f"- **Transcript:** Tanglish (Roman script); `[unclear]` = hard to hear, `[?]` = best guess\n\n{body}\n"
            tang_blocks.append(block)
            (out / "videos" / f"{i:02d} - {safe(title)}.md").write_text(block, encoding="utf-8")
        if rfile.exists():
            raw_blocks.append(head + f"- **Whisper large-v3:** language {meta.get('language', '?')}, "
                              f"{meta.get('repaired_segments', 0)} repaired segment(s)\n\n{rfile.read_text(encoding='utf-8').strip()}\n")
        status = "yes" if tfile.exists() else ("raw only" if rfile.exists() else "**missing**")
        index.append(f"| {i:02d} | [{title.replace('|', '/')}](https://www.youtube.com/watch?v={vid}) | {mmss(dur)} | {status} | {unclear} |")

    intro = (f"*Long-form videos from the {channel} YouTube channel, transcribed {time.strftime('%Y-%m-%d')}. "
             "Pipeline: yt-dlp audio → Demucs voice isolation (removes background music) → Whisper large-v3 (Tamil, GPU) "
             "with automatic repair of repetition loops → conversion to Roman-script Tanglish with English words in English spelling. "
             "Timestamps are [minutes:seconds] into the video.*\n\n"
             "| # | Video | Length | Tanglish | [unclear] lines |\n|---|---|---|---|---|\n" + "\n".join(index) + "\n\n---\n\n")
    (out / f"{name}_Tanglish_Transcripts.md").write_text(
        f"# {channel}: Tanglish transcripts\n\n" + intro + "\n---\n\n".join(tang_blocks), encoding="utf-8")
    (out / f"{name}_TamilScript_Transcripts.md").write_text(
        f"# {channel}: raw Whisper transcripts (Tamil script, for cross-checking)\n\n" + intro + "\n---\n\n".join(raw_blocks),
        encoding="utf-8")
    for f in sorted(out.glob("*.md")):
        print(f.name, f"{len(f.read_text(encoding='utf-8').split()):,} words")
    print(f"{len(tang_blocks)}/{len(rows)} videos with Tanglish transcripts")


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5])

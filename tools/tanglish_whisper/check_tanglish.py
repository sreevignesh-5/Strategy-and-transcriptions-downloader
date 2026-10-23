"""Step 4 check: compare each Tanglish file with its raw Whisper file before saving.

Run from the repo root:
  .venv/Scripts/python tools/tanglish_whisper/check_tanglish.py channels/nukeit/transcripts/longform_tamil_script_whisper channels/nukeit/transcripts/longform_tanglish [id ...]

With no ids it checks every <id>.txt that exists in both folders. For each file it checks:
  (a) the same number of lines as the raw file;
  (b) every line starts with the same [m:ss] timestamp as the raw line;
  (c) no Tamil-script characters (U+0B80 to U+0BFF) are left;
  (d) it reports the number of [unclear] and [?] lines, song-lyric placeholders, and raw lines
      that were already full English sentences (Whisper may have translated those; check by ear).
Exit code 0 means every file passed (a) to (c).
"""
import re
import sys
from pathlib import Path

TS = re.compile(r"^\[(\d+:\d{2}(?::\d{2})?)\]")
TAMIL = re.compile(r"[஀-௿]")
LYRICS = "[song lyrics - not transcribed]"


def lines_of(path):
    return [l for l in path.read_text(encoding="utf-8-sig").splitlines() if l.strip()]


def check(raw_path, tang_path):
    raw, tang = lines_of(raw_path), lines_of(tang_path)
    problems = []
    if len(raw) != len(tang):
        problems.append(f"line count {len(tang)} but raw has {len(raw)}")
    for n, (r, t) in enumerate(zip(raw, tang), 1):
        rt, tt = TS.match(r), TS.match(t)
        if not tt or (rt and rt.group(1) != tt.group(1)):
            problems.append(f"line {n}: timestamp {tt.group(1) if tt else 'missing'} "
                            f"but raw has {rt.group(1) if rt else 'none'}")
            if len(problems) > 12:
                problems.append("(more timestamp problems not shown)")
                break
    tamil_left = [n for n, t in enumerate(tang, 1) if TAMIL.search(t)]
    if tamil_left:
        problems.append(f"Tamil script left on lines {tamil_left[:15]}")
    english_raw = [TS.match(r).group(1) for r in raw
                   if TS.match(r) and not TAMIL.search(r) and len(r.split()) >= 7]
    info = (f"[unclear] lines: {sum('[unclear]' in t for t in tang)}, "
            f"[?] lines: {sum('[?]' in t for t in tang)}, "
            f"lyric placeholders: {sum(LYRICS in t for t in tang)}, "
            f"raw lines already in English (check if translated): {english_raw[:10]}"
            + (" ..." if len(english_raw) > 10 else ""))
    return problems, info


def main(raw_dir, tang_dir, ids):
    if not ids:
        ids = sorted(p.stem for p in tang_dir.glob("*.txt") if (raw_dir / p.name).is_file())
    if not ids:
        print("No matching <id>.txt files found in both folders.")
        return 1
    failed = 0
    for vid in ids:
        raw_path, tang_path = raw_dir / f"{vid}.txt", tang_dir / f"{vid}.txt"
        if not raw_path.is_file() or not tang_path.is_file():
            print(f"{vid}: MISSING file ({'raw' if not raw_path.is_file() else 'tanglish'})")
            failed += 1
            continue
        problems, info = check(raw_path, tang_path)
        print(f"{vid}: {'PASS' if not problems else 'FAIL'}  {info}")
        for pr in problems:
            print(f"    - {pr}")
        failed += bool(problems)
    print(f"\n{len(ids) - failed} of {len(ids)} files passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]))

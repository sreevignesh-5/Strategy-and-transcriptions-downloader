"""Print the reference files a Job A run needs, in a few big parts, so Claude chat reads them in a few commands.

Why (claude.ai test, 15 Nov 2026): a full run read each reference file in its own command, then polished the page
at phone width, and reached claude.ai's limit on tool calls in one reply before it could attach the prediction log.
This script packs the files into parts of at most 26,000 printed characters (each part is one command's output; a single
reference file of about 23,000 characters read in one command without trouble in that run).

Usage:
  python brief.py               part 1, and how many parts there are
  python brief.py --part N      part N
  python brief.py --list        what is in each part (no content)

Part order: first what A2 to A9 need (channel card, peg calendar, DO NOT PITCH, audience themes, past videos with the
Shorts list shortened, Chat search recipes, how to check timing and saturation in Chat), then what A10 needs to write
candidates.json (schema, scoring rubric without its worked example, plain words).
Python 3.11, standard library only.
"""
import argparse
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402

LIMIT = 26000
ROOM = 400  # the part header and footer lines; the printed part stays within LIMIT
# (file in references/, the "## " sections to keep by their leading words (None = the whole file), shorten Shorts table)
PLAN = [
    ("channel_card.md", None, False),
    ("peg_calendar.md", None, False),
    ("do_not_pitch.md", None, False),
    ("audience_themes.md", ("1.", "2.", "3.", "5.", "7."), False),
    ("past_videos_snapshot.md", None, True),
    ("signal_recipes.md", ("2.", "3."), False),
    ("timing_rules.md", ("2.", "7.", "8."), False),
    ("saturation_check.md", ("1.", "2.", "3."), False),
    ("candidates_schema.md", None, False),
    ("scoring_rubric.md", ("1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9."), False),
    ("plain_words.md", None, False),
]


def sections(text):
    """[(heading line or '', block)] split at '## ' headings; the first block is the title and intro."""
    parts = re.split(r"(?m)^(?=## )", text)
    return [(p.splitlines()[0] if p.startswith("## ") else "", p) for p in parts]


def keep(text, wanted):
    """The intro plus the '## ' sections whose heading starts with one of the wanted numbers."""
    if not wanted:
        return text
    nums = {w.rstrip(".") for w in wanted}
    out = []
    for head, block in sections(text):
        m = re.match(r"## (\d+)\.", head)
        if not head or (m and m.group(1) in nums):
            out.append(block)
    return "".join(out)


def short_shorts(text):
    """Shorten the Shorts table to Date | Title | Views | Theme (the repeat check needs no ids or promo column)."""
    lines, out, in_shorts = text.splitlines(), [], False
    for ln in lines:
        if ln.startswith("## "):
            in_shorts = ln.startswith("## Shorts")
        if in_shorts and ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) >= 5:
                if set(cells[0]) <= set("-: "):
                    ln = "|---|---|---|---|"
                else:
                    ln = "| " + " | ".join([cells[0], cells[1], cells[2], cells[4]]) + " |"
        out.append(ln)
    return "\n".join(out) + "\n"


def items(skill):
    """[(name, text)] in plan order; files that are missing are named, never silently dropped."""
    out = []
    for name, wanted, shorts in PLAN:
        p = skill / "references" / name
        if not p.is_file():
            out.append((name, f"(missing: references/{name})\n"))
            continue
        t = keep(p.read_text(encoding="utf-8"), wanted)
        if shorts:
            t = short_shorts(t)
        label = name + ("" if not wanted else " (sections " + ", ".join(w.rstrip(".") for w in wanted) + ")")
        out.append((label, t))
    return out


def _lines_split(block, limit):
    """A block longer than limit, cut at line breaks (a single section that grew too long)."""
    out, cur = [], ""
    for ln in block.splitlines(keepends=True):
        if cur and len(cur) + len(ln) > limit:
            out.append(cur)
            cur = ""
        cur += ln
    if cur:
        out.append(cur)
    return out


def pack(its, limit=LIMIT - ROOM):
    """Greedy parts of at most `limit` characters, headings included; a file longer than the limit is split at its
    '## ' sections, and a section longer than the limit at its line breaks."""
    pieces = []
    head_room = 120  # the '===== references/<file> =====' line added to each piece
    for label, t in its:
        if len(t) <= limit - head_room:
            pieces.append((label, t))
            continue
        cur = ""
        k = 1
        blocks = [b for _, s in sections(t) for b in (_lines_split(s, limit - head_room) if len(s) > limit - head_room else [s])]
        for block in blocks:
            if cur and len(cur) + len(block) > limit - head_room:
                pieces.append((f"{label} [piece {k}]", cur))
                cur, k = "", k + 1
            cur += block
        if cur:
            pieces.append((f"{label} [piece {k}]" if k > 1 else label, cur))
    parts, cur, labels = [], "", []
    for label, t in pieces:
        block = f"\n===== references/{label} =====\n{t}"
        if cur and len(cur) + len(block) > limit:
            parts.append((labels, cur))
            cur, labels = "", []
        cur += block
        labels.append(label)
    if cur:
        parts.append((labels, cur))
    return parts


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--part", type=int, default=1)
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args(argv)
    skill = tc.skill_dir()
    parts = pack(items(skill))
    n = len(parts)
    me = Path(__file__).resolve()
    if a.list:
        for i, (labels, text) in enumerate(parts, 1):
            print(f"part {i} of {n} ({len(text):,} characters): " + "; ".join(labels))
        return 0
    if not 1 <= a.part <= n:
        print(f"ERROR: there are {n} parts; give --part 1 to {n}")
        return 2
    labels, text = parts[a.part - 1]
    print(f"===== nukeit-topic-finder brief, part {a.part} of {n}: " + "; ".join(labels) + " =====")
    print(text.rstrip())
    print()
    if a.part < n:
        print(f"===== end of part {a.part} of {n}. Next: python3 {me} --part {a.part + 1} =====")
    else:
        print(f"===== end of the brief ({n} parts). Next: search the web (SKILL.md A3), then write candidates.json =====")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Make a PDF of a NukeIt reel script, in the same style as the approved Reel 1 PDF.

Run from the repo root with the main environment:
  .venv/Scripts/python tools/make_script_pdf.py <script.md or .txt> <out.pdf> --title "Reel 1: Who owns Hukum?"
  (Mac/Linux: .venv/bin/python)

Options:
  --title "..."          big title at the top (default: the file's "# " heading)
  --subtitle "..."       small grey line under the title (default: "NukeIt · Prabha & Swetha skit")
  --host-name NAME       the speaker "Host" is printed as this name (default: Prabha)
  --keep-screen-notes    also print *[Screen: ...]* notes (left out by default)
  --font F --font-bold B use these .ttf files instead of searching for a font

What it reads from the script file:
  - "# Title" and "**Status:** ..." lines are skipped. "---" lines are skipped.
  - It stops at the first "## " section (fact notes, playbook notes, sources).
  - "Hook", "Layer N: ...", "Payoff" and "CTA" lines become bold headings (no colour).
  - "Name: text" or "**Name:** text" lines get the speaker name in bold.

Look (taken from the code that made the Reel 1 PDF on 20 Oct 2026):
  A4, 20 mm side margins, 18 mm top and bottom margins, title 18 pt bold, subtitle 10 pt
  grey #5b6367, headings 14 pt bold, body 12.5 pt on 19 pt lines in #15181a.
Fonts: Segoe UI (Windows), then Arial Unicode or Arial (Mac), then DejaVu Sans (Linux).
Only a font that has the rupee sign is used. If none is found, the rupee sign is written as "Rs."
and a warning is printed.
"""
import argparse
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape
# Windows consoles and pipes may not be UTF-8: never crash on the rupee sign or Tamil text.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

RUPEE = "\u20b9"
INK = "#15181a"
SUB_GREY = "#5b6367"
DEFAULT_SUBTITLE = "NukeIt \u00b7 Prabha & Swetha skit"

# (regular, bold) pairs, tried in order. Bold may be the same file when no bold file exists.
FONT_CANDIDATES = [
    ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/segoeuib.ttf"),
    ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("/Library/Fonts/Arial Unicode.ttf", "/Library/Fonts/Arial Bold.ttf"),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ("/usr/share/fonts/dejavu/DejaVuSans.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"),
    ("/usr/share/fonts/TTF/DejaVuSans.ttf", "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"),
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
]

HEADING_RE = re.compile(r"^(Hook|Payoff|CTA)\b.*$|^Layer\s+\d+\b.*$", re.I)
SCREEN_RE = re.compile(r"^\*?\[\s*Screen\s*:.*\]\*?$", re.I)
SPEAKER_MD_RE = re.compile(r"^\*\*\s*([A-Za-z][A-Za-z .'-]{0,29}?)\s*:\s*\*\*\s*(.*)$")
SPEAKER_MD2_RE = re.compile(r"^\*\*\s*([A-Za-z][A-Za-z .'-]{0,29}?)\s*\*\*\s*:\s*(.*)$")
SPEAKER_RE = re.compile(r"^([A-Za-z][A-Za-z.'-]{0,29}(?: [A-Za-z][A-Za-z.'-]{0,29})?)\s*:\s+(.*)$")


def has_rupee(path):
    from reportlab.pdfbase.ttfonts import TTFont
    try:
        font = TTFont("probe", path)
        return ord(RUPEE) in font.face.charToGlyph
    except Exception:
        return False


def pick_fonts(user_regular=None, user_bold=None):
    """Register a regular and a bold font. Returns (regular_name, bold_name, rupee_ok)."""
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    candidates = []
    if user_regular:
        candidates.append((user_regular, user_bold or user_regular))
    candidates += FONT_CANDIDATES
    for regular, bold in candidates:
        if not Path(regular).is_file() or not has_rupee(regular):
            continue
        if not Path(bold).is_file() or not has_rupee(bold):
            bold = regular
        pdfmetrics.registerFont(TTFont("ScriptRegular", regular))
        pdfmetrics.registerFont(TTFont("ScriptBold", bold))
        print(f"font: {regular} (bold: {bold})")
        return "ScriptRegular", "ScriptBold", True
    print("WARNING: no font with the rupee sign was found; using Helvetica and writing 'Rs.' instead.",
          file=sys.stderr)
    return "Helvetica", "Helvetica-Bold", False


def strip_md(text):
    """Remove simple Markdown: links, bold/italic stars, inline code ticks."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", text)
    return text.strip()


def inline(text, bold_font):
    """Escape text for reportlab and turn **bold** into the bold font."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    parts = re.split(r"\*\*(.+?)\*\*", text)
    out = []
    for i, part in enumerate(parts):
        part = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", part).replace("`", "")
        part = escape(part)
        out.append(f"<font name='{bold_font}'>{part}</font>" if i % 2 else part)
    return "".join(out).strip()


def parse_script(lines, host_name, keep_screen_notes):
    """Yield (kind, a, b): ("heading", text, None), ("speaker", name, rest), ("note", text, None),
    ("body", raw_text, None)."""
    for raw in lines:
        line = raw.strip()
        if not line or re.fullmatch(r"-{3,}|\*{3,}|_{3,}", line):
            continue
        if line.startswith("## "):
            title = strip_md(line[3:])
            if HEADING_RE.match(title):
                yield "heading", title, None
                continue
            break  # fact notes / playbook notes / sources start here
        if line.startswith("# "):
            continue
        if re.match(r"^\*\*\s*Status\s*:", line, re.I) or re.match(r"^Status\s*:", line, re.I):
            continue
        if SCREEN_RE.match(line):
            if keep_screen_notes:
                yield "note", strip_md(line), None
            continue
        plain = strip_md(line.lstrip("#").strip())
        if HEADING_RE.match(plain) and len(plain) <= 80:
            yield "heading", plain, None
            continue
        m = SPEAKER_MD_RE.match(line) or SPEAKER_MD2_RE.match(line)
        if m:
            name, rest = m.group(1).strip(), m.group(2)
        else:
            m = SPEAKER_RE.match(plain)
            name, rest = (m.group(1).strip(), m.group(2)) if m else (None, None)
            if m:
                # keep any **bold** inside the spoken text
                rest = line.split(":", 1)[1].strip() if ":" in line else rest
        if name:
            if name.lower() == "host":
                name = host_name
            yield "speaker", name, rest
        else:
            yield "body", line.lstrip("#").strip(), None


def build(src, out, title, subtitle, host_name, keep_screen_notes, font, font_bold):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import Paragraph, SimpleDocTemplate

    text = src.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    if not title:
        h1 = next((l[2:].strip() for l in lines if l.startswith("# ")), "")
        title = strip_md(h1) or src.stem.replace("_", " ")

    regular, bold, rupee_ok = pick_fonts(font, font_bold)

    def fix(s):
        return s if rupee_ok else s.replace(RUPEE, "Rs.")

    ink = colors.HexColor(INK)
    body = ParagraphStyle("b", fontName=regular, fontSize=12.5, leading=19, spaceAfter=7, textColor=ink)
    head = ParagraphStyle("h", fontName=bold, fontSize=14, leading=19, spaceBefore=12, spaceAfter=6, textColor=ink)
    note = ParagraphStyle("n", parent=body, textColor=colors.HexColor(SUB_GREY))
    title_st = ParagraphStyle("t", fontName=bold, fontSize=18, leading=24, spaceAfter=4, textColor=ink)
    sub_st = ParagraphStyle("s", fontName=regular, fontSize=10, leading=14, spaceAfter=8,
                            textColor=colors.HexColor(SUB_GREY))

    out.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                            topMargin=18 * mm, bottomMargin=18 * mm, title=fix(title), author="NukeIt")
    flow = [Paragraph(escape(fix(title)), title_st)]
    if subtitle:
        flow.append(Paragraph(escape(fix(subtitle)), sub_st))
    counts = {"heading": 0, "speaker": 0, "body": 0, "note": 0}
    for kind, a, b in parse_script(lines, host_name, keep_screen_notes):
        counts[kind] += 1
        if kind == "heading":
            flow.append(Paragraph(escape(fix(a)), head))
        elif kind == "speaker":
            flow.append(Paragraph(f"<font name='{bold}'>{escape(fix(a))}:</font> {inline(fix(b), bold)}", body))
        elif kind == "note":
            flow.append(Paragraph(escape(fix(a)), note))
        else:
            flow.append(Paragraph(inline(fix(a), bold), body))
    if counts["heading"] + counts["speaker"] + counts["body"] == 0:
        sys.exit("No script lines found. Is this the right file?")
    doc.build(flow)
    print(f"saved {out}: {doc.page} page(s), {counts['heading']} headings, "
          f"{counts['speaker']} speaker lines, {counts['body']} other lines")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("script", type=Path, help="the script file (.md or .txt)")
    p.add_argument("out", type=Path, help="the PDF to write")
    p.add_argument("--title", default="", help="title at the top (default: the file's '# ' heading)")
    p.add_argument("--subtitle", default=DEFAULT_SUBTITLE, help="grey line under the title")
    p.add_argument("--host-name", default="Prabha", help="name printed for the speaker 'Host'")
    p.add_argument("--keep-screen-notes", action="store_true", help="also print *[Screen: ...]* notes")
    p.add_argument("--font", help="a .ttf file to use for normal text")
    p.add_argument("--font-bold", help="a .ttf file to use for bold text")
    a = p.parse_args()

    if not a.script.is_file():
        sys.exit(f"Script file not found: {a.script}")
    if a.out.suffix.lower() != ".pdf":
        sys.exit("The output file name must end with .pdf")
    if a.out.resolve() == a.script.resolve():
        sys.exit("The output must be a different file from the script.")
    try:
        import reportlab  # noqa: F401
    except ImportError:
        sys.exit("reportlab is missing. Run the setup in tools/README.md, or: python -m pip install reportlab")
    build(a.script, a.out, a.title, a.subtitle, a.host_name, a.keep_screen_notes, a.font, a.font_bold)
    return 0


if __name__ == "__main__":
    sys.exit(main())

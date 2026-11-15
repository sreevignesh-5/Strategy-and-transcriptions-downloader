"""Build the simple topic sheet for Prabha (HTML, then PDF with headless Chrome).
usage: python -X utf8 make_prabha_pdf.py <picks.json> <out.html> <out.pdf>
"""
import html
import json
import subprocess
import sys
from pathlib import Path

data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out_html, out_pdf = Path(sys.argv[2]), Path(sys.argv[3])
e = html.escape


def lis(items):
    return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"


rows = []
for p in data["picks"]:
    tags = " ".join(f'<span class="tag {t.lower().split()[0]}">{e(t)}</span>' for t in p["tags"])
    rows.append(f"""
<tr>
  <td class="pillar">{e(p['pillar'])}</td>
  <td class="topic"><div class="tags">{tags}</div><b>{e(p['title'])}</b><div class="when">{e(p['when'])}</div></td>
  <td>{lis(p['scope'])}</td>
  <td>{lis(p['why'])}</td>
  <td class="hook">{e(p['hook'])}<div class="gets"><b>Viewers get:</b> {e(p['gets'])}</div></td>
</tr>""")

notes = "".join(f"<li>{e(n)}</li>" for n in data.get("notes", []))
dropped = "".join(f"<li><b>{e(d[0])}</b>: {e(d[1])}</li>" for d in data.get("dropped", []))
checks = "".join(f"<li><b>{e(c[0])}</b>: {e(c[1])}</li>" for c in data.get("checks", []))
sources = "".join(f"<li>{e(s)}</li>" for s in data["sources"])

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{e(data['title'])}</title>
<style>
@page {{ size: A4 landscape; margin: 11mm 11mm 12mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: "Segoe UI", Roboto, Arial, sans-serif; color: #17191b; font-size: 10.4pt; line-height: 1.32; margin: 0; }}
h1 {{ font-size: 17pt; margin: 0 0 2px; }}
.sub {{ color: #4a5257; margin: 0 0 8px; }}
.note {{ background: #f4f5f2; border-left: 4px solid #b55e08; padding: 6px 10px; margin: 0 0 9px; }}
.note ul {{ margin: 2px 0 0 16px; padding: 0; }}
table {{ width: 100%; border-collapse: collapse; }}
th {{ text-align: left; font-size: 8.6pt; text-transform: uppercase; letter-spacing: .04em; color: #5b6367;
     border-bottom: 2px solid #17191b; padding: 4px 6px; }}
td {{ vertical-align: top; border-bottom: 1px solid #d7dbd5; padding: 6px 6px; }}
tr {{ page-break-inside: avoid; }}
td ul {{ margin: 0; padding-left: 14px; }}
td li {{ margin: 1px 0; }}
.pillar {{ width: 11%; font-weight: 700; color: #b55e08; }}
.topic {{ width: 25%; }}
.hook {{ width: 21%; font-style: italic; }}
.hook .gets {{ font-style: normal; margin-top: 4px; color: #2f3437; }}
.when {{ color: #5b6367; font-size: 9pt; margin-top: 3px; }}
.tags {{ margin-bottom: 3px; }}
.tag {{ display: inline-block; font-size: 7.6pt; font-weight: 700; padding: 1px 6px; border-radius: 8px; margin-right: 3px;
       background: #eceeea; color: #4a5257; }}
.tag.go {{ background: #dcefe3; color: #2f7a4f; }}
.tag.maybe {{ background: #fbecd3; color: #b55e08; }}
.tag.trending {{ background: #f8e1dd; color: #b23a2a; }}
.tag.timeless {{ background: #dcebf2; color: #2c6e8f; }}
h2 {{ font-size: 11.5pt; margin: 12px 0 4px; }}
.small {{ font-size: 9pt; }}
.small ul {{ margin: 2px 0 0 16px; padding: 0; }}
.sources {{ font-size: 7.8pt; color: #4a5257; word-break: break-word; }}
.sources ol {{ margin: 2px 0 0 16px; padding: 0; }}
</style></head><body>
<h1>{e(data['title'])}</h1>
{f'<p class="sub">{e(data["subtitle"])}</p>' if data.get('subtitle') else ''}
{f'<div class="note"><b>In short</b><ul>{notes}</ul></div>' if notes else ''}
<table>
<tr><th>Pillar</th><th>Topic</th><th>Scope (story and why people care)</th><th>Why it will hit</th><th>Hook (the question viewers ask)</th></tr>
{''.join(rows)}
</table>
{f'<div class="small"><h2>Check before scripting</h2><ul>{checks}</ul></div>' if checks else ''}
{f'<div class="small"><h2>Not picked, and why</h2><ul>{dropped}</ul></div>' if dropped else ''}
<div class="sources"><h2>Sources</h2><ol>{sources}</ol></div>
</body></html>"""
for ch in ("\u2013", "\u2014"):
    assert ch not in page, "dash found"
out_html.write_text(page, encoding="utf-8")
chrome = r"C:/Program Files/Google/Chrome/Application/chrome.exe"
prof = out_pdf.parent / "_pdf_profile"
r = subprocess.run([chrome, "--headless=new", "--disable-gpu", f"--user-data-dir={prof}", "--no-pdf-header-footer",
                    f"--print-to-pdf={out_pdf}", out_html.resolve().as_uri()], capture_output=True, text=True, timeout=120)
print("pdf:", out_pdf, out_pdf.exists(), out_pdf.stat().st_size if out_pdf.exists() else 0)

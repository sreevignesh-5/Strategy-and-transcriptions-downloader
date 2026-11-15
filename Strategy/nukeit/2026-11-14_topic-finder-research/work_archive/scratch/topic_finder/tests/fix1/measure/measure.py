import json, subprocess, sys
from pathlib import Path
F1 = Path(sys.argv[1]); page = Path(sys.argv[2])
s = page.read_text(encoding="utf-8")
js = """<script>window.addEventListener('load',function(){var s=document.querySelector('section.sources');var top=s?s.getBoundingClientRect().top+window.scrollY:-1;
var parts=[];document.querySelectorAll('main > *').forEach(function(e){var r=e.getBoundingClientRect();parts.push([e.tagName+'.'+(e.className||''),Math.round(r.height)]);});
var rows=[];document.querySelectorAll('article.card .ln').forEach(function(e){rows.push([e.firstChild.textContent,Math.round(e.getBoundingClientRect().height)]);});
parent.postMessage(JSON.stringify({w:innerWidth,srcTop:Math.round(top),screens:Math.round(top/844*100)/100,scrollW:document.documentElement.scrollWidth,parts:parts,rows:rows}),'*');});</script>"""
(F1 / "measure" / "page_m.html").write_text(s.replace("</body>", js + "</body>"), encoding="utf-8")
(F1 / "measure" / "frame.html").write_text("""<!doctype html><html><head><meta charset=utf-8></head><body style=margin:0><div id=out>pending</div><iframe src=page_m.html style="border:0;width:390px;height:844px"></iframe><script>window.addEventListener('message',function(e){document.getElementById('out').textContent=e.data;});</script></body></html>""", encoding="utf-8")
out = subprocess.run([r"C:/Program Files/Google/Chrome/Application/chrome.exe", "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                      f"--user-data-dir={F1 / 'measure' / 'prof'}", "--virtual-time-budget=5000", "--window-size=1000,900", "--dump-dom",
                      (F1 / "measure" / "frame.html").resolve().as_uri()], capture_output=True, text=True, encoding="utf-8", timeout=60).stdout
import re, html
m = re.search(r'<div id="out">([^<]*)', out)
d = json.loads(html.unescape(m.group(1)))
print("screens before sources:", d["screens"], "srcTop", d["srcTop"], "scrollW", d["scrollW"])
for p in d["parts"]:
    print("  ", p)
for r in d["rows"]:
    print("     ", r)

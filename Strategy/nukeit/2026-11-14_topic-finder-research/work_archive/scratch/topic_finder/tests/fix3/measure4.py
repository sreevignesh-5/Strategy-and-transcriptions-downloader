"""Independent page-length check: headless Chrome, iframe of the exact phone size, scrollbars hidden.
usage: python measure2.py <work dir> <page.html> W H [W H ...]"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

work = Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
page = Path(sys.argv[2])
sizes = [(int(sys.argv[i]), int(sys.argv[i + 1])) for i in range(3, len(sys.argv), 2)]
src = page.read_text(encoding="utf-8")
probe = ("<style>html{scrollbar-width:none}::-webkit-scrollbar{display:none}</style><script>"
         "window.addEventListener('load',function(){var s=document.querySelector('section.sources');"
         "var also=[...document.querySelectorAll('h2')].find(function(h){return h.textContent.trim().indexOf('Also checked')===0});"
         "var cards=document.querySelectorAll('.card');var lastCard=cards.length?cards[cards.length-1]:null;"
         "var r={w:document.documentElement.clientWidth,src:Math.round(s.getBoundingClientRect().top+scrollY),"
         "also:also?Math.round(also.getBoundingClientRect().top+scrollY):-1,"
         "cardsEnd:lastCard?Math.round(lastCard.getBoundingClientRect().bottom+scrollY):-1,"
         "total:document.documentElement.scrollHeight,sw:document.documentElement.scrollWidth,ncards:cards.length,"
         "rows:[...document.querySelectorAll('.card')].map(function(c){return [...c.children].map(function(e){return (e.querySelector('b')?e.querySelector('b').textContent.slice(0,12):e.tagName)+':'+Math.round(e.getBoundingClientRect().height)}).join('|')}),"
         "lis:[...document.querySelectorAll('section.box li, section.box summary')].map(function(e){return e.textContent.slice(0,25)+':'+Math.round(e.getBoundingClientRect().height)}).join(' | '),"
         "top:[...document.querySelectorAll('main > *, body > *')].slice(0,6).map(function(e){return e.tagName+'.'+e.className+':'+Math.round(e.getBoundingClientRect().height)}).join('|')};"
         "parent.postMessage(JSON.stringify(r),'*');});</script>")
(work / "p.html").write_text(src.replace("</body>", probe + "</body>"), encoding="utf-8")
chrome = r"C:/Program Files/Google/Chrome/Application/chrome.exe"
for w, h in sizes:
    frame = work / f"f_{w}x{h}.html"
    frame.write_text(f"<!doctype html><meta charset=utf-8><body style=margin:0><pre id=o>wait</pre>"
                     f"<iframe src=p.html style='border:0;width:{w}px;height:{h}px'></iframe><script>"
                     "addEventListener('message',function(e){document.getElementById('o').textContent=e.data})</script>",
                     encoding="utf-8")
    out = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                          f"--user-data-dir={work / 'prof'}", "--virtual-time-budget=6000", "--window-size=1200,1000",
                          "--dump-dom", frame.resolve().as_uri()], capture_output=True, text=True, encoding="utf-8",
                         timeout=120).stdout
    m = re.search(r'<pre id="o">([^<]*)', out)
    d = json.loads(html.unescape(m.group(1)))
    print(f"{w}x{h}: content width {d['w']}, cards {d['ncards']}, screens to end of cards {d['cardsEnd']/h:.2f}, "
          f"to 'Also checked' {d['also']/h:.2f}, to Sources {d['src']/h:.2f}, total {d['total']/h:.2f}, scrollW {d['sw']}")
    print('  top', d['top'])
    print('  lis', d['lis'])
    for r in d['rows']: print('  ', r)

import json, subprocess, sys, re, html
from pathlib import Path
M = Path(sys.argv[1]); page = Path(sys.argv[2]); wd=int(sys.argv[3]); ht=int(sys.argv[4])
s = page.read_text(encoding="utf-8")
js = """<style>html{scrollbar-width:none}::-webkit-scrollbar{display:none}</style><script>window.addEventListener('load',function(){var s=document.querySelector('section.sources')||document.querySelector('ol');var top=s?s.getBoundingClientRect().top+window.scrollY:-1;
parent.postMessage(JSON.stringify({w:innerWidth,srcTop:Math.round(top),total:document.documentElement.scrollHeight,scrollW:document.documentElement.scrollWidth,dark:matchMedia('(prefers-color-scheme: dark)').matches}),'*');});</script>"""
(M / "page_m.html").write_text(s.replace("</body>", js + "</body>"), encoding="utf-8")
(M / "frame.html").write_text(f"""<!doctype html><html><head><meta charset=utf-8></head><body style=margin:0><div id=out>pending</div><iframe src=page_m.html style="border:0;width:{wd}px;height:{ht}px"></iframe><script>window.addEventListener('message',function(e){{document.getElementById('out').textContent=e.data;}});</script></body></html>""", encoding="utf-8")
out = subprocess.run([r"C:/Program Files/Google/Chrome/Application/chrome.exe", "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                      f"--user-data-dir={M / 'prof'}", "--virtual-time-budget=5000", "--window-size=1000,900", "--dump-dom",
                      (M / "frame.html").resolve().as_uri()], capture_output=True, text=True, encoding="utf-8", timeout=90).stdout
m = re.search(r'<div id="out">([^<]*)', out)
d = json.loads(html.unescape(m.group(1)))
print(f"innerW {d['w']} | {wd}x{ht}: screens before sources {d['srcTop']/ht:.2f} (srcTop {d['srcTop']}), total {d['total']/ht:.2f} screens, scrollW {d['scrollW']}")

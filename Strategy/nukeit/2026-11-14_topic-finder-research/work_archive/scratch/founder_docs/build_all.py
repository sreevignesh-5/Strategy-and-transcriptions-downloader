"""Build the three founder pages: full HTML (for the Content folder and the repo) and artifact HTML.
usage: python -I build_all.py <content_dir>"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
here = Path(__file__).resolve().parent
content = Path(sys.argv[1])
css = (here / "style.css").read_text(encoding="utf-8")
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700"
         "&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500;600;700&family=Noto+Sans+Tamil:wght@600&display=swap")
pages = {"1_strategy.body.html": "NukeIt_6_Month_Strategy.html",
         "2_sree.body.html": "NukeIt_Sree_Action_Points.html",
         "3_team.body.html": "NukeIt_Team_Action_Points.html"}
for src, name in pages.items():
    t = (here / src).read_text(encoding="utf-8")
    title = re.match(r"<!-- title: (.+?) -->\n", t).group(1)
    body = t.split("\n", 1)[1]
    full = (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            f'<link rel="stylesheet" href="{FONTS}">\n<style>\n{css}</style>\n</head>\n<body>\n<div class="wrap">\n{body}</div>\n</body>\n</html>\n')
    art = (f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
           f'<link rel="stylesheet" href="{FONTS}">\n<style>\n{css}</style>\n<div class="wrap">\n{body}</div>\n')
    (content / name).write_text(full, encoding="utf-8", newline="\n")
    (here / "artifact" / name).write_text(art, encoding="utf-8", newline="\n")
    text = re.sub(r"<[^>]+>", " ", body)
    opens = len(re.findall(r"<li\b", body)); closes = body.count("</li>")
    secs = len(re.findall(r"<section\b", body)); sec_c = body.count("</section>")
    print(f"{name}: {len(text.split())} words | en/em dashes {len(re.findall('[–—−]', full))} | emoji "
          f"{len(re.findall('[\U0001F300-\U0001FAFF☀-➿]', full))} | li {opens}/{closes} | sections {secs}/{sec_c}")

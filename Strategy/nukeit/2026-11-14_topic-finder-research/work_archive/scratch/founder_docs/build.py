"""Build the three founder pages from style.css + body fragments. usage: python -I build.py <out_dir> [<out_dir2> ...]
Prints a short check: en/em dashes, emoji, external links, word counts."""
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
css = (here / "style.css").read_text(encoding="utf-8")
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700"
         "&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500;600;700&family=Noto+Sans+Tamil:wght@600&display=swap")
pages = {
    "1_strategy.body.html": "NukeIt_6_Month_Strategy.html",
    "2_sree.body.html": "NukeIt_Sree_Action_Points.html",
    "3_team.body.html": "NukeIt_Team_Action_Points.html",
}
for src, out in pages.items():
    body = (here / src).read_text(encoding="utf-8")
    title = re.match(r"<!-- title: (.+?) -->\n", body).group(1)
    body = body.split("\n", 1)[1]
    html = (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            f'<link rel="stylesheet" href="{FONTS}">\n<style>\n{css}</style>\n</head>\n<body>\n<div class="wrap">\n'
            f'{body}</div>\n</body>\n</html>\n')
    for d in sys.argv[1:]:
        Path(d).mkdir(parents=True, exist_ok=True)
        (Path(d) / out).write_text(html, encoding="utf-8", newline="\n")
    text = re.sub(r"<[^>]+>", " ", body)
    dashes = len(re.findall("[–—−]", html))
    emoji = len(re.findall("[\U0001F300-\U0001FAFF☀-➿]", html))
    links = sorted(set(re.findall(r'href="(https?://[^"]+)"', body)))
    print(f"{out}: {len(text.split())} words, en/em dashes {dashes}, emoji {emoji}, {len(links)} links")
    for link in links:
        print("   ", link.replace("&amp;", "&"))

import sys, re, html
from html.parser import HTMLParser
src = open(sys.argv[1], encoding='utf-8').read()
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s, t, a):
        if t in ('style','script'): s.skip+=1
        if t in ('p','div','li','h1','h2','h3','summary','tr','br','section','details'): s.out.append('\n')
        if t=='details': s.out.append('[DETAILS] ')
    def handle_endtag(s, t):
        if t in ('style','script'): s.skip-=1
    def handle_data(s, d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(src)
txt=''.join(p.out)
txt=re.sub(r'\n\s*\n+', '\n', txt)
print(txt)

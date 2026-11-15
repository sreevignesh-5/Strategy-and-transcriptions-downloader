import sys, os, feedparser, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
def clean(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    return re.sub(r'\s+', ' ', s).strip()
for name in sys.argv[1:]:
    d = feedparser.parse(open(os.path.join(HERE, 'feeds_raw', name + '.xml'), 'rb').read())
    print('=====', name, len(d.entries))
    for i, e in enumerate(d.entries, 1):
        summ = clean(e.get('summary'))
        summ = re.sub(r'submitted by .*$', '', summ)[:160]
        print(f"{i:>3} {e.get('published', e.get('updated', ''))[:10]} | {clean(e.get('title'))} || {summ}")

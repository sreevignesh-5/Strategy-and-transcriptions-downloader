"""Measure real reel timings from the timestamped Tanglish transcripts in the older sister repo
Trancription-downloader, same GitHub account (channels/nuke.it._/tanglish_all/*.txt, views in all_reels.csv).
usage: python reel_timing.py <path to Trancription-downloader/channels/nuke.it._>
Markers are found by simple text patterns, so treat them as approximate (see the notes file)."""
import re, os, glob, csv, sys, statistics as st
base = sys.argv[1]
views = {r['shortcode']: int(r['views']) for r in csv.DictReader(open(os.path.join(base, 'all_reels.csv')))}
rows = []
for f in glob.glob(os.path.join(base, 'tanglish_all', '*.txt')):
    sc = os.path.basename(f)[:-4]; t = open(f, encoding='utf-8').read()
    m = re.search(r'Duration: (\d+)s', t); dur = int(m.group(1)) if m else None
    segs = [(int(a) * 60 + float(b), x.strip()) for a, b, x in re.findall(r'\[(\d+):([\d.]+) - [\d:.]+\] (.*)', t.split('Timestamped:')[-1])]
    def first(p):
        return next((s for s, x in segs if re.search(p, x, re.I)), None)
    rows.append(dict(sc=sc, views=views.get(sc), dur=dur, kill=first(r'\billa\b[.,?!]|\bno[.,!]|kidaiyaadhu'),
                     num=first(r'\d'), cta=first(r'share|comment|follow|subscribe'),
                     words=sum(len(x.split()) for s, x in segs)))
rows = [r for r in rows if r['views']]
def med(g, k):
    v = [r[k] for r in g if r[k] is not None]
    return (round(st.median(v), 1), len(v)) if v else None
for name, g in [('50K+', [r for r in rows if r['views'] >= 50000]), ('under 50K', [r for r in rows if r['views'] < 50000])]:
    print(name, len(g), {k: med(g, k) for k in ('dur', 'kill', 'num', 'cta', 'words')},
          'number in first 3 s:', sum(1 for r in g if r['num'] is not None and r['num'] <= 3), 'of', len(g))

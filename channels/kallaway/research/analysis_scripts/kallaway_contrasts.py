#!/usr/bin/env python3
"""Kallaway decode numbers: baseline, eras by upload order, length, speed, and medians by structure, pillar and flag.

usage (repo root): python3 channels/kallaway/research/analysis_scripts/kallaway_contrasts.py > channels/kallaway/research/strategy_decode/contrasts.md
Inputs: data/video_list.tsv (upload order), data/video_meta.json (views, seconds), strategy_decode/labels.json,
transcripts/longform/*.txt (spoken words). Views are YouTube's rounded counts; dates are approximate, so eras use upload order.
"""
import csv, json, os, re, statistics as st

B = 'channels/kallaway'
rows = list(csv.DictReader(open(f'{B}/data/video_list.tsv', encoding='utf-8'), delimiter='\t'))
meta = json.load(open(f'{B}/data/video_meta.json', encoding='utf-8'))
lab = {v[0]: v for v in json.load(open(f'{B}/research/strategy_decode/labels.json', encoding='utf-8'))['videos']}
tdir = f'{B}/transcripts/longform'
words = {}
for f in os.listdir(tdir):
    vid = f[11:-4]
    txt = open(os.path.join(tdir, f), encoding='utf-8').read()
    txt = re.sub(r'^#.*$', '', txt, flags=re.M)
    txt = re.sub(r'\[\d+:\d{2}(?::\d{2})?\]|\[p\d+% ~\d+:\d{2}\]|\[(?:Music|Applause|unclear|\?)\]', ' ', txt)
    words[vid] = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'%$.,]*", txt))

V = []
for i, r in enumerate(rows, 1):
    m = meta[r['id']]
    vid = r['id']
    try:
        views = int(float(m.get('views')))
    except (TypeError, ValueError):
        views = None
    m['duration'] = float(m['duration'])
    s, pil, flags = lab[vid][1], lab[vid][2], lab[vid][3]
    w = words.get(vid, 0)
    V.append(dict(pos=i, id=vid, title=r['title'], views=views, sec=m['duration'], words=w,
                  wpm=w / (m['duration'] / 60), s=s, pil=pil, flags=flags))

tiered = [v for v in V if v['views'] and 'prov' not in v['flags']]
allv = sorted(v['views'] for v in tiered)
med = st.median(allv)
q1, _, q3 = st.quantiles(allv, n=4)
def tier(x):
    return 'TOP' if x >= q3 else ('BOTTOM' if x <= q1 else 'MID')
def k(x):
    return f'{x/1000:,.0f}K' if x < 1e6 else f'{x/1e6:.1f}M'
def group(title, keyf, order=None):
    g = {}
    for v in tiered:
        for key in keyf(v):
            g.setdefault(key, []).append(v)
    print(f'\n## {title}\n')
    print('| Group | n | Median views | x channel median | Top quartile | Bottom quartile | Best example |')
    print('|---|---|---|---|---|---|---|')
    keys = order or sorted(g, key=lambda x: -st.median([v['views'] for v in g[x]]))
    for key in keys:
        if key not in g: continue
        vs = g[key]; m = st.median([v['views'] for v in vs])
        top = sum(tier(v['views']) == 'TOP' for v in vs); bot = sum(tier(v['views']) == 'BOTTOM' for v in vs)
        best = max(vs, key=lambda v: v['views'])
        print(f"| {key} | {len(vs)} | {k(m)} | {m/med:.2f} | {top} | {bot} | {best['id']} ({k(best['views'])}) |")

print('# Kallaway contrasts (computed, E)\n')
print(f'Snapshot 10 Nov 2026. Videos: {len(V)}; with views and older than 30 days: {len(tiered)} (excluded: '
      f"{', '.join(v['id'] for v in V if not v['views'] or 'prov' in v['flags'])}).")
print(f'\n| Metric | Value |\n|---|---|\n| Median views | {k(med)} |\n| Q1 / Q3 (tier cut-offs) | {k(q1)} / {k(q3)} |'
      f"\n| Top 2 share of all views | {sum(sorted(allv)[-2:])/sum(allv):.1%} |"
      f"\n| Median length | {st.median(v['sec'] for v in V)/60:.1f} min |"
      f"\n| Median spoken words | {st.median(v['words'] for v in V):,.0f} |"
      f"\n| Median words a minute | {st.median(v['wpm'] for v in V):.0f} |")
# noise floor: neighbour ratio spread
print('\n## Eras by upload order (dates are approximate)\n')
print('| Era | Positions | n | Median views | Top quartile | Bottom quartile |\n|---|---|---|---|---|---|')
for name, a, b in [('Newest (0 to 11 months at fetch)', 1, 46), ('Middle (about 1 year)', 47, 99), ('Oldest (about 2 years)', 100, 103)]:
    vs = [v for v in tiered if a <= v['pos'] <= b]
    print(f"| {name} | {a} to {b} | {len(vs)} | {k(st.median([v['views'] for v in vs]))} | "
          f"{sum(tier(v['views'])=='TOP' for v in vs)} | {sum(tier(v['views'])=='BOTTOM' for v in vs)} |")
group('By structure family', lambda v: [v['s']])
group('By topic pillar (what people are willing to watch)', lambda v: [v['pil']])
group('By flag', lambda v: v['flags'] or ['none'])
def lenb(v):
    m = v['sec'] / 60
    return ['under 15 min' if m < 15 else ('15 to 22 min' if m < 22 else '22 min or more')]
group('By length', lenb, ['under 15 min', '15 to 22 min', '22 min or more'])
def wb(v):
    return ['under 3,500 words' if v['words'] < 3500 else ('3,500 to 5,500' if v['words'] < 5500 else '5,500 or more')]
group('By spoken words', wb, ['under 3,500 words', '3,500 to 5,500', '5,500 or more'])
def num(v):
    return ['number in title' if re.search(r'\d', v['title']) else 'no number in title']
group('Number in the title', num)
def pil_era(v):
    return [v['pil'] + (' / newest' if v['pos'] <= 46 else ' / older')]
group('Pillar inside each era (age check)', pil_era)
print('\n## Every video (upload order)\n')
print('| # | id | Views | Tier | Min | Words | wpm | Structure | Pillar | Flags | Title |\n|---|---|---|---|---|---|---|---|---|---|---|')
for v in V:
    t = tier(v['views']) if v in tiered else ('PROV' if 'prov' in v['flags'] else 'NA')
    vw = k(v['views']) if v['views'] else 'NA'
    print(f"| {v['pos']} | {v['id']} | {vw} | {t} | {v['sec']/60:.1f} | {v['words']:,} | {v['wpm']:.0f} | {v['s']} | {v['pil']} | {' '.join(v['flags'])} | {v['title'][:70]} |")

# Noise floor: how far a random group's median drifts from the channel median by luck alone
import random
random.seed(7)
print('\n## Noise floor (random groups, 5,000 draws each)\n')
print('| Group size | 10th percentile | 90th percentile | Read |\n|---|---|---|---|')
for n in (5, 8, 12, 17):
    ms = sorted(st.median(random.sample(allv, n)) / med for _ in range(5000))
    print(f'| {n} | {ms[500]:.2f}x | {ms[4500]:.2f}x | a group of {n} needs a median above {ms[4500]:.2f}x or below {ms[500]:.2f}x before it means anything |')

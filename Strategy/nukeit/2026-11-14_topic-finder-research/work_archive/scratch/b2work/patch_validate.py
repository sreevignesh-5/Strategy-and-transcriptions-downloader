import csv
BASE = r'<work folder>/model'
OUT = BASE + '/labels/labels_batch_2.csv'
BATCH = BASE + '/blind/batch_2.csv'
rows = list(csv.reader(open(OUT, encoding='utf-8')))
hdr, body = rows[0], rows[1:]
# consistency: money-focused book summaries -> P3 / money_systems
for r in body:
    if r[0] in ('T0499', 'T0987', 'T0508'):
        r[13] = 'P3'; r[15] = 'money_systems'
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    f.write(','.join(hdr) + chr(10))
    for r in body:
        f.write(','.join(r[:23]) + ',"' + r[23] + '"' + chr(10))
# validate
rows = list(csv.reader(open(OUT, encoding='utf-8')))
hdr, body = rows[0], rows[1:]
ids = [r['item_id'] for r in csv.DictReader(open(BATCH, encoding='utf-8'))]
got = [r[0] for r in body]
VE = set('fmcg_food_retail rise_fall autos local_business_earnings tech_startups x_vs_y money_systems politics_policy history_geopolitics cinema_celebrity sports crime_scam other'.split())
errs = []
for r in body:
    if len(r) != 24 or any(c.strip() == '' for c in r): errs.append((r[0], 'len/empty'))
    if any(v not in '0123' or len(v)!=1 for v in r[1:13]): errs.append((r[0], 'D'))
    if r[13] not in ('P1','P2','P3','P4','none') or r[14] not in ('R1','R2','R3','none') or r[15] not in VE: errs.append((r[0],'tag'))
    if any(v not in ('0','1') for v in r[16:23]): errs.append((r[0],'flag'))
print('rows', len(body), 'batch', len(ids), 'unique', len(set(got)))
print('missing', set(ids)-set(got), 'extra', set(got)-set(ids), 'dups', len(got)-len(set(got)))
print('errors', errs)
from collections import Counter
for j,n in enumerate(hdr[1:13],1):
    print(n, dict(sorted(Counter(r[j] for r in body).items())))
print('pillar', Counter(r[13] for r in body)); print('route', Counter(r[14] for r in body)); print('vein', Counter(r[15] for r in body))
print('unclear ids', [r[0] for r in body if r[22]=='1'])

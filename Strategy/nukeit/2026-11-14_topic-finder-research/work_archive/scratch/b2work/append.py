import csv, sys, os, io
BASE = r'<work folder>/model'
OUT = BASE + '/labels/labels_batch_2.csv'
BATCH = BASE + '/blind/batch_2.csv'
HEADER = 'item_id,D1,D2,D3,D4,D5,D6,D7,D8,D9,D10,D11,D12,pillar,route,vein,tips_or_warning_list,forecast,policy_or_politics_debate,news_peg,pity_or_sadness,fits_in_60_seconds,unclear,note'.split(',')
VEINS = set('fmcg_food_retail rise_fall autos local_business_earnings tech_startups x_vs_y money_systems politics_policy history_geopolitics cinema_celebrity sports crime_scam other'.split())
ids = [r['item_id'] for r in csv.DictReader(open(BATCH, encoding='utf-8'))]
idset = set(ids)
def check(row):
    errs = []
    if len(row) != 24: return ['len %d' % len(row)]
    if row[0] not in idset: errs.append('bad id')
    for v in row[1:13]:
        if v not in '0123' or len(v) != 1: errs.append('D bad ' + v)
    if row[13] not in ('P1','P2','P3','P4','none'): errs.append('pillar')
    if row[14] not in ('R1','R2','R3','none'): errs.append('route')
    if row[15] not in VEINS: errs.append('vein ' + row[15])
    for v in row[16:23]:
        if v not in ('0','1'): errs.append('flag ' + v)
    if not row[23].strip() or '"' in row[23]: errs.append('note')
    return errs
done = set()
if os.path.exists(OUT):
    for r in csv.reader(open(OUT, encoding='utf-8')):
        if r and r[0] != 'item_id': done.add(r[0])
new = []
bad = False
for r in csv.reader(open(sys.argv[1], encoding='utf-8')):
    if not r: continue
    e = check(r)
    if e:
        print('ERR', r[0], e); bad = True
    elif r[0] in done:
        print('skip existing', r[0])
    else:
        new.append(r); done.add(r[0])
if bad:
    print('aborting, nothing written'); sys.exit(1)
write_header = not os.path.exists(OUT)
with open(OUT, 'a', encoding='utf-8', newline='') as f:
    if write_header: f.write(','.join(HEADER) + chr(10))
    for r in new:
        f.write(','.join(r[:23]) + ',"' + r[23].strip() + '"' + chr(10))
print('appended', len(new), 'total done', len(done), 'of', len(ids))

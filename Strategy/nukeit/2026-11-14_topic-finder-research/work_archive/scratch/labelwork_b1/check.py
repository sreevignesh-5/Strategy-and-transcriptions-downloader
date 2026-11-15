import csv, collections, sys
sys.path.insert(0, '.')
from append import validate, OUT, BATCH, HEADER
b = [r['item_id'] for r in csv.DictReader(open(BATCH, encoding='utf-8', newline=''))]
rows = list(csv.reader(open(OUT, encoding='utf-8', newline='')))
assert rows[0] == HEADER, rows[0]
ids = [r[0] for r in rows[1:]]
print('rows', len(ids), 'batch', len(b), 'unique', len(set(ids)))
print('missing', set(b) - set(ids), 'extra', set(ids) - set(b))
bad = [(r[0], validate(r)) for r in rows[1:] if validate(r)]
print('invalid', bad)
print('empty cells', sum(1 for r in rows[1:] for c in r if c.strip() == ''))
for i in range(1, 13):
    print(f'D{i}', dict(sorted(collections.Counter(r[i] for r in rows[1:]).items())))
for j, name in [(13,'pillar'),(14,'route'),(15,'vein')]:
    print(name, dict(collections.Counter(r[j] for r in rows[1:]).most_common()))
for j in range(16, 23):
    print(HEADER[j], sum(int(r[j]) for r in rows[1:]))
print('unclear ids', [r[0] for r in rows[1:] if r[22] == '1'])

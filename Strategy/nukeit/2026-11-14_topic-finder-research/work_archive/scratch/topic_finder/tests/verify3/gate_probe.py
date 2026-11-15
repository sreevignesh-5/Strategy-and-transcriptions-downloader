import json, sys, copy, datetime
sys.path.insert(0, sys.argv[1])
import tf_model as tm
cases = {
 'bare domain': {'id': 'X', 'url': 'https://irdai.gov.in', 'title': 'IRDAI'},
 'bare domain slash': {'id': 'X', 'url': 'https://www.mca.gov.in/', 'title': 'MCA filings'},
 'query only': {'id': 'X', 'url': 'https://x.gov.in/?doc=5', 'title': 'doc'},
 'path': {'id': 'X', 'url': 'https://iib.gov.in/dr', 'title': 'paper'},
 'read false': {'id': 'X', 'url': 'https://a.in/b', 'title': 'x', 'read': False},
 'title to read': {'id': 'X', 'url': 'https://a.in/b', 'title': 'Filing, to read during research'},
 'title Not Found caps': {'id': 'X', 'url': 'https://a.in/b', 'title': 'Paper NOT FOUND yet'},
 'file + bare url': {'id': 'X', 'url': 'https://a.in', 'title': 'x', 'file': 'data/x.csv'},
 'no url (file only)': {'id': 'X', 'title': 'x', 'file': 'data/x.csv'},
 'missing': None,
}
for k, v in cases.items():
    print(f'{k:22s} unread={tm.source_unread(v)}')
# end-to-end with today's candidates
R = sys.argv[2]
doc = json.load(open(R + '/channels/nukeit/research/topic_finder/2026-11-14/candidates.json', encoding='utf-8'))
W = json.load(open(sys.argv[1] + '/../model/weights.json', encoding='utf-8'))
def verdicts(d):
    out = tm.run(d, W)
    return {t['id']: (t['verdict'], t.get('decided_at_step')) for t in out['topics']}
base = verdicts(doc)
print('base', base)
# T3 primary back to bare homepage -> should be MAYBE
d2 = copy.deepcopy(doc)
for s in d2['sources']:
    if s['id'] == 'S23':
        s['url'] = 'https://irdai.gov.in'
print('T3 bare primary', verdicts(d2)['T3'])
# T2 has 2 primaries; make one unread -> stays GO
d3 = copy.deepcopy(doc)
for s in d3['sources']:
    if s['id'] == 'S17':
        s['read'] = False
print('T2 one of two unread', verdicts(d3)['T2'])
for s in d3['sources']:
    if s['id'] == 'S21':
        s['title'] += ' (to read during research)'
print('T2 both unread', verdicts(d3)['T2'])
# missing primary id from sources -> validation should catch it
d4 = copy.deepcopy(doc)
for c in d4['candidates']:
    if c['id'] == 'T1':
        c['data']['primary_source_ids'] = ['S999']
errs = tm.validate(d4) if hasattr(tm, 'validate') else None
print('validate missing id:', [e for e in (errs or []) if 'S999' in e][:2] if isinstance(errs, list) else type(errs))

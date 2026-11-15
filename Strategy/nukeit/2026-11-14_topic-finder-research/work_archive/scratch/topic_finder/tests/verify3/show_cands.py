import json, sys
sys.path.insert(0, sys.argv[3])
import tf_model as tm
c = json.load(open(sys.argv[1], encoding='utf-8'))
s = json.load(open(sys.argv[2], encoding='utf-8'))
src = {x['id']: x for x in c['sources']}
tv = {t['id']: t for t in s['topics']}
for cand in c['candidates']:
    t = tv[cand['id']]
    print('==', cand['id'], t['verdict'], 'P', round(t.get('p_score', 0)), '|', cand['title'])
    print('   decided', t.get('decided_at_step'), t.get('verdict_reason') or t.get('reason'))
    for i in cand['data']['primary_source_ids']:
        x = src.get(i, {})
        print('   primary', i, 'unread' if tm.source_unread(x) else 'READ', x.get('read'), x.get('url'), '|', x.get('title'), '|', x.get('date'))
    print('   careful:', cand.get('careful'))
print('page', s['page'])
print('summary', s['summary'])

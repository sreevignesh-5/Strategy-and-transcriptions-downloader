# verify.py: the playbook (v2) checks on channels/nukeit/data/reel_stats.json: medians for follow ask, skit, share,
# comment, length, words per second and unclear marks, raw and with repost groups collapsed (53 unique scripts).
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/verify.py channels/nukeit/data/reel_stats.json
import json,statistics as st,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
by={r['rank']:r for r in d}
groups=[[7,21,65,68],[27,60,64,66],[38,62,63],[45,61,67],[39,48],[4,10,58],[47,59],[13,57]]
drop=set()
for g in groups:
    best=max(g,key=lambda k:by[k]['views'])
    drop|=set(g)-{best}
col=[r for r in d if r['rank'] not in drop]
print("collapsed n",len(col))
def med(rs): 
    v=[r['views'] for r in rs]; return (len(v), round(st.median(v)/1000,1) if v else None)
for name,rs in [("raw",d),("col",col)]:
    print(name,"follow",med([r for r in rs if r['follow']]),"nofollow",med([r for r in rs if not r['follow']]))
    print(name,"skit",med([r for r in rs if r['skit']]),"noskit",med([r for r in rs if not r['skit']]))
    print(name,"share",med([r for r in rs if r['share']]),"noshare",med([r for r in rs if not r['share']]))
    print(name,"comment",med([r for r in rs if r['comment']]),"nocomment",med([r for r in rs if not r['comment']]))
    for lo,hi in [(0,35),(35,45),(45,55),(55,60),(60,200)]:
        print(name,"len",lo,hi,med([r for r in rs if lo<=r['sec']<hi]))
    for lo,hi in [(0,2.5),(2.5,2.9),(2.9,3.3),(3.3,9)]:
        print(name,"wps",lo,hi,med([r for r in rs if lo<=r['wps']<hi]))
    for lo,hi in [(0,3),(3,6),(6,99)]:
        print(name,"unclear",lo,hi,med([r for r in rs if lo<=r['unclear']<hi]))
top=[r for r in d if r['rank']<=10]
print("top10 avg sec",st.mean(r['sec'] for r in top),"words",st.mean(r['words'] for r in top),"wps",round(st.mean(r['wps'] for r in top),2))
t8=[r for r in top if r['rank'] not in (4,9)]
print("top10 excl 4,9 words",st.mean(r['words'] for r in t8),"wps",round(st.mean(r['wps'] for r in t8),2))
rest=[r for r in d if r['rank']>10]
print("rest avg sec",round(st.mean(r['sec'] for r in rest),1),"words",round(st.mean(r['words'] for r in rest),1),"wps",round(st.mean(r['wps'] for r in rest),2))
print("over60 col",[(r['rank'],r['sec'],r['views']) for r in col if r['sec']>60])
print("follow ranks",[r['rank'] for r in d if r['follow']])
print("skit ranks",[r['rank'] for r in d if r['skit']])
print("unclear by rank",[(r['rank'],r['unclear']) for r in d])
for r in d:
    pass
# comments per view
import re

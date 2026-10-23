# cpv.py: comments per view, plus a search for hook and CTA phrases, across the 68 reels.
# The rank sets 'withheld', 'gate' and 'offsite' below are HAND-CODED labels that exist only here.
# They back the playbook's comments-per-view lines (Rule 2) and its Appendix D note on hand-coded hook groups.
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/cpv.py channels/nukeit/transcripts/reels_68_tanglish.txt
import re,sys
sys.stdout.reconfigure(encoding='utf-8')
t=open(sys.argv[1],encoding='utf-8').read()
lines=t.splitlines()
start=[i for i,l in enumerate(lines) if re.match(r"^\d{1,2}\. D[\w-]{9,11}$",l.strip())]
recs=[]
for k,i in enumerate(start):
    end=start[k+1] if k+1<len(start) else len(lines)
    rank=int(lines[i].split('.')[0]); meta=lines[i+1]
    m=re.search(r"([\d.,]+K?M?) views · ([\d,]+) likes · ([\d,]+) comments",meta)
    v=m.group(1); 
    views=float(v[:-1])*1000 if v.endswith('K') else float(v[:-1])*1e6 if v.endswith('M') else float(v.replace(',',''))
    com=int(m.group(3).replace(',',''))
    body=" ".join(lines[i+2:end])
    body=body.split("Hook (first lines):",1)[-1]
    recs.append((rank,views,com,body))
print("comments per view top 15")
for r in sorted(recs,key=lambda x:-x[2]/x[1])[:15]: print(r[0],int(r[1]),r[2],f"{100*r[2]/r[1]:.3f}%")
print("rank1,2:",[(r[0],f"{100*r[2]/r[1]:.3f}%") for r in recs if r[0] in (1,2,5,8,15)])
def has(p): return [r[0] for r in recs if re.search(p,r[3],re.I)]
print("? Illa:",has(r"\?\s*Illa"))
print("Yen? Yenna:",has(r"Yen\?\s*Yenna"))
print("verum:",has(r"\bverum\b"), len(has(r"\bverum\b")))
print("nambuveengala:",has(r"nambuveenga"))
print("Dei open:",[r[0] for r in recs if r[3].strip().lower().startswith('dei')])
print("Swetha open:",[r[0] for r in recs if r[3].strip().lower().startswith('swetha')])
print("Prasanna:",has(r"Prasanna"))
print("Idhukku per dhaan:",has(r"Idhukku per(u)? ?dhaan|Idhukku peru dhaan|Idhukku perudhaan|Idha dhaan business-la"))
print("Inga dhaan:",has(r"Inga ?dhaan"))
print("Actually:",has(r"\bActually\b"))
print("theriyuma:",has(r"theriyu?maa?\?"))
print("munnaadi subscribe/follow:",has(r"munnaadi.{0,120}(subscribe|follow)"))
print("description:",has(r"description"))
print("comment-la sollunga:",has(r"comment-la sollunga"))
print("share:",has(r"share pann"))
print("friend:",has(r"friend|nanban"))
import statistics as st
cv={r[0]:100*r[2]/r[1] for r in recs}
lk={}
for i,l in enumerate(lines):
    m=re.search(r"([\d.,]+K?M?) views · ([\d,]+) likes",l)
uniq=[1,2,3,4,5,6,7,8,9]+list(range(11,21))+list(range(22,48))+list(range(49,57))
withheld={23,26,29,33,36,40,41,50,55,4,3,6,14}
gate={4,13,23,47}
offsite={3,6,14}
def mm(s): return round(st.median([cv[k] for k in s]),3)
print("c/v withheld",mm(withheld),"rest",mm(set(uniq)-withheld))
print("c/v gate",mm(gate),"offsite(desc/next video)",mm(offsite),"open-question end",mm({36,55,29,26}))
print("c/v share-roast",mm({2,7,30,46,49,12}),"homework/opinion",mm({1,15,18,31,43,22,34,37,42,39,45}))

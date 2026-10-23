# fmt.py: format check across the 68 reels: skit (mentions Swetha) vs solo, share and comment CTAs,
# and length buckets, each with median views.
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/fmt.py channels/nukeit/transcripts/reels_68_tanglish.txt
import re,sys,statistics
t=open(sys.argv[1],encoding='utf-8').read()
parts=re.split(r'\n(?=\d+\. D[A-Za-z0-9_-]+\n)',t)
rows=[]
def num(s):
    s=s.replace(',','')
    m=1
    if s.endswith('M'): m=1e6; s=s[:-1]
    elif s.endswith('K'): m=1e3; s=s[:-1]
    return float(s)*m
for p in parts:
    m=re.match(r'(\d+)\. (D[\w-]+)\n.*?·\s+(\d+)s\s+·\s+([\d.,KM]+) views · ([\d,]+) likes · ([\d,]+) comments',p,re.S)
    if not m: continue
    body=p.lower()
    skit = 'swetha' in body
    share = bool(re.search(r'share pann|send pann|forward',body))
    cmt = bool(re.search(r'comment pann|comment-la',body))
    rows.append((int(m.group(1)),m.group(2),int(m.group(3)),num(m.group(4)),int(m.group(5).replace(',','')),int(m.group(6).replace(',','')),skit,share,cmt))
print(len(rows))
for name,f in [('skit',lambda r:r[6]),('solo',lambda r:not r[6]),('shareCTA',lambda r:r[7]),('noShareCTA',lambda r:not r[7]),('commentCTA',lambda r:r[8])]:
    s=[r for r in rows if f(r)]
    if s: print(name,len(s),'median views',statistics.median([r[3] for r in s]),'mean',int(statistics.mean([r[3] for r in s])),'median len',statistics.median([r[2] for r in s]))
for lo,hi in [(0,30),(30,45),(45,60),(60,90),(90,999)]:
    s=[r for r in rows if lo<=r[2]<hi]
    if s: print(lo,hi,len(s),'median views',statistics.median([r[3] for r in s]))
for r in rows[:15]: print(r)

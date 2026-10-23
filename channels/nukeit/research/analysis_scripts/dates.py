# dates.py: decodes each Instagram reel shortcode into its posting time in IST and lists the reels in posting order.
# Its saved output is dates_out.txt in this folder (table copy: channels/nukeit/data/reel_post_times_ist.tsv).
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/dates.py channels/nukeit/transcripts/reels_68_tanglish.txt
import re, sys, datetime
p = sys.argv[1]
txt = open(p, encoding='utf-8').read()
alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
rows = re.findall(r'^(\d+)\. (\S+)\nhttps://www.instagram.com/reel/\S+/\s+·\s+(\d+)s\s+·\s+([\d.,KM]+) views · ([\d,]+) likes · ([\d,]+) comments', txt, re.M)
def v(s):
    s=s.replace(',','')
    if s.endswith('M'): return float(s[:-1])*1e6
    if s.endswith('K'): return float(s[:-1])*1e3
    return float(s)
out=[]
for r,code,ln,views,likes,com in rows:
    n=0
    for c in code: n = n*64 + alpha.index(c)
    ts = (n >> 23) + 1314220021721
    d = datetime.datetime.utcfromtimestamp(ts/1000) + datetime.timedelta(hours=5,minutes=30)
    out.append((d,int(r),code,int(ln),v(views),int(likes.replace(',','')),int(com.replace(',',''))))
out.sort()
for d,r,code,ln,vw,lk,cm in out:
    print(d.strftime('%Y-%m-%d %a %H:%M'), f"#{r:<3}", code, f"{ln}s", f"{int(vw):>9}", f"lk%={lk/vw*100:.1f}", f"cm={cm}")
print(len(out))

import csv, sys, os, io
OUT = r"<work folder>/model/labels/labels_batch_3.csv"
HDR = "item_id,D1,D2,D3,D4,D5,D6,D7,D8,D9,D10,D11,D12,pillar,route,vein,tips_or_warning_list,forecast,policy_or_politics_debate,news_peg,pity_or_sadness,fits_in_60_seconds,unclear,note".split(",")
PIL={"P1","P2","P3","P4","none"}; ROU={"R1","R2","R3","none"}
VEIN={"fmcg_food_retail","rise_fall","autos","local_business_earnings","tech_startups","x_vs_y","money_systems","politics_policy","history_geopolitics","cinema_celebrity","sports","crime_scam","other"}
def check(r):
    if len(r)!=24: return "len %d"%len(r)
    for v in r[1:13]:
        if v not in "0123" or len(v)!=1: return "D bad "+v
    if r[13] not in PIL: return "pillar "+r[13]
    if r[14] not in ROU: return "route "+r[14]
    if r[15] not in VEIN: return "vein "+r[15]
    for v in r[16:23]:
        if v not in ("0","1"): return "flag "+v
    if not r[23].strip() or '"' in r[23]: return "note"
    return None
done=set()
if os.path.exists(OUT):
    with open(OUT,encoding="utf-8") as f:
        for r in csv.reader(f):
            if r and r[0]!="item_id": done.add(r[0])
rows=[]
with open(sys.argv[1],encoding="utf-8") as f:
    for line in f:
        line=line.strip()
        if not line: continue
        r=next(csv.reader([line]))
        e=check(r)
        if e: print("ERR",r[0],e); sys.exit(1)
        if r[0] in done: print("skip",r[0]); continue
        rows.append(r); done.add(r[0])
new=not os.path.exists(OUT)
with open(OUT,"a",encoding="utf-8",newline="") as f:
    w=csv.writer(f,quoting=csv.QUOTE_MINIMAL)
    if new: w.writerow(HDR)
    for r in rows:
        f.write(",".join(r[:23])+',"'+r[23]+'"\r\n')
print("appended",len(rows),"total",len(done))

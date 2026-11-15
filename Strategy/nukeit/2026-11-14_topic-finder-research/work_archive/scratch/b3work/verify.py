import csv, collections
B=r"<work folder>/model/blind/batch_3.csv"
L=r"<work folder>/model/labels/labels_batch_3.csv"
bids=[r["item_id"] for r in csv.DictReader(open(B,encoding="utf-8"))]
rows=list(csv.DictReader(open(L,encoding="utf-8")))
ids=[r["item_id"] for r in rows]
print("batch",len(bids),"labels",len(rows),"unique",len(set(ids)))
print("missing",set(bids)-set(ids),"extra",set(ids)-set(bids))
print("dups",[k for k,v in collections.Counter(ids).items() if v>1])
bad=0
for r in rows:
    for k,v in r.items():
        if v is None or v.strip()=="": bad+=1; print("empty",r["item_id"],k)
    for d in range(1,13):
        if r["D%d"%d] not in "0123": bad+=1; print("range",r["item_id"])
print("bad",bad)
for d in range(1,13):
    c=collections.Counter(r["D%d"%d] for r in rows); print("D%d"%d,dict(sorted(c.items())))
print("unclear",[r["item_id"] for r in rows if r["unclear"]=="1"])
print(open(L,encoding="utf-8").readline().strip())

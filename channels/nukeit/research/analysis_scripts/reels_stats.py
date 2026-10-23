# reels_stats.py: the hand-coded label table for all 68 reels and the pillar, format and peg statistics.
# Dict R holds, per reel rank: views, likes, comments, length, pillar P1-P7, format, peg, repost, teaser, short label.
# The same labels are exported as channels/nukeit/data/reel_labels.tsv (change both together).
# Re-cut clusters are collapsed to their best version, which gives
# 47 unique scripts (used by the reels research). The playbook uses verify.py's grouping instead, which gives 53.
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/reels_stats.py   (no input file; the data is inside)
import statistics as st
# rank: (views, likes, comments, len, pillar, format, peg, repost, teaser, short label)
R = {
1:(1700000,47800,469,52,'P1','skit','trend-framed-timeless',0,0,'Karex condom moat'),
2:(1100000,79100,605,47,'P1','skit','timeless',0,0,'Mens Underwear Index'),
3:(198000,4397,9,46,'P2','skit','timeless',0,0,'Rich buy ugly paintings = tax'),
4:(167000,3961,101,41,'P2','rapidfire','LF-peg',0,1,'Bank 3% rapid-fire A'),
5:(131000,5239,40,43,'P3','narrator','data-peg',0,0,'Taller than parents NFHS'),
6:(122000,2193,7,28,'P2','skit','timeless',0,0,'Cheapest city dream car Pondy'),
7:(119000,2384,13,76,'P1','quiz','trend',0,0,'TOTO toilet AI winner (quiz)'),
8:(118000,3705,93,45,'P3','countdown','timeless',0,0,'Top10 burnout jobs'),
9:(112000,5014,9,39,'P6','lfclip','trend',0,1,'Thalapathy Hindi market'),
10:(110000,1498,126,41,'P2','rapidfire','LF-peg',1,1,'Bank 3% rapid-fire B'),
11:(84400,2590,5,43,'P2','skit','trend',0,0,'RBI plastic notes'),
12:(70400,2487,29,40,'P2','list','seasonal',0,0,'8 IT notice triggers'),
13:(63900,1493,182,46,'P5','skit','trend',1,0,'JioPC Rs11/day (skit)'),
14:(59800,2432,5,64,'P1','narrator','data-peg',0,0,'Big Mac Index'),
15:(55300,2972,36,72,'P3','narrator','timeless',0,0,'Dual-sector garbage salary'),
16:(47600,2208,5,62,'P2','narrator','timeless',0,0,'Petrol 88 vs 108 VAT'),
17:(38200,1840,4,59,'P5','skit','trend',0,0,'Campa Ram Charan'),
18:(35100,1239,10,83,'P5','story','timeless',0,0,'Victorias Secret founder'),
19:(33000,1623,7,46,'P1','narrator','timeless',0,0,'Cigarette Pantone 448C'),
20:(28700,1024,15,58,'P2','skit','timeless',0,0,'Bank locker not safe'),
21:(28400,1175,9,76,'P1','quiz','trend',1,0,'TOTO Dei variant'),
22:(24800,647,13,58,'P4','narrator','trend',0,0,'Freebies good or bad'),
23:(23200,450,53,21,'P6','teaser','trend',0,1,'Jana Nayagan 1000cr CM'),
24:(23100,470,37,40,'P2','streetgame','timeless',0,0,'Money game choose 2'),
25:(21400,580,34,58,'P2','skit','unclear',0,0,'Prasanna 1 crore savings'),
26:(21100,713,10,49,'P3','teaser','trend',0,1,'Modi gold / RBI 77%'),
27:(19900,858,6,42,'P7','narrator','trend',1,0,'AI age reverse (best)'),
28:(18900,460,9,36,'P7','narrator','trend',0,0,'Head-camera AI job Karur'),
29:(18400,638,37,49,'P6','teaser','trend',0,1,'GTA6 10000cr'),
30:(16500,559,3,49,'P1','skit','trend',0,0,'Vijay fines crowding out'),
31:(15700,613,4,34,'P3','quiz','timeless',0,0,'Education spend ranking'),
32:(14700,706,3,70,'P5','story','timeless',0,0,'Tesla x Dominos'),
33:(13500,333,22,29,'P4','teaser','trend',0,1,'RTE Delhi 2007 cliff'),
34:(12900,250,7,47,'P4','narrator','timeless',0,0,'Maternity leave job loss'),
35:(11800,483,7,41,'P1','narrator','timeless',0,0,'Gift deadweight loss'),
36:(11300,321,40,52,'P3','teaser','trend',0,1,'Modi gold appeal'),
37:(10700,413,6,65,'P5','narrator','timeless',0,0,'Suntory belly-fat water'),
38:(10700,326,6,55,'P2','narrator','timeless',1,0,'UPI free biz model (best)'),
39:(10300,514,14,68,'P4','skit','timeless',0,0,'Brazil transparency card'),
40:(10100,166,0,28,'P4','teaser','trend',0,1,'RTE 25% seats'),
41:(9543,276,10,29,'P4','teaser','trend',0,1,'NEET TN vs North'),
42:(9077,319,14,40,'P5','skit','trend',0,0,'Carryman startup'),
43:(8820,237,4,41,'P3','narrator','trend',0,0,'E85 petrol (unclear)'),
44:(8211,177,7,39,'P4','teaser','trend',0,1,'NEET 2 reasons'),
45:(8200,331,12,52,'P1','narrator','timeless',1,0,'Dress halo (best)'),
46:(7759,205,4,27,'P2','countdown','timeless',0,0,'95% took a loan'),
47:(7323,248,53,34,'P2','skit','LF-peg',1,1,'Bank Dei skit A'),
48:(7247,212,7,64,'P4','narrator','timeless',1,0,'Brazil card repost'),
49:(7091,255,4,55,'P2','countdown','timeless',0,0,'Metro daily cost'),
50:(6475,249,10,49,'P2','lfclip','LF-peg',1,1,'Bank dopamine LF intro'),
51:(6372,222,1,49,'P1','narrator','timeless',0,0,'Newspaper size tax (cut)'),
52:(6138,208,11,48,'P5','story','timeless',0,0,'Bubble wrap wallpaper'),
53:(6045,145,2,49,'X','movieclip','none',0,0,'Dubbed movie clip'),
54:(5547,189,3,46,'P5','story','timeless',0,0,'Uber illegal start'),
55:(4810,171,10,32,'P6','teaser','trend',1,1,'GTA5 13 years'),
56:(4444,168,0,78,'P5','narrator','timeless',0,0,'Dubai DIFC'),
57:(3554,95,12,44,'P5','narrator','trend',1,0,'JioPC narrator variant'),
58:(3492,58,6,52,'P2','narrator','LF-peg',1,1,'Bank 3% cut variant'),
59:(3269,64,7,34,'P2','skit','LF-peg',1,1,'Bank Dei skit B'),
60:(3089,74,1,47,'P7','narrator','trend',1,0,'AI age +early CTA'),
61:(2731,68,0,52,'P1','narrator','timeless',1,0,'Dress v2'),
62:(1946,60,3,55,'P2','narrator','timeless',1,0,'UPI v1 morning'),
63:(1693,46,2,51,'P2','narrator','timeless',1,0,'UPI soundbox hook'),
64:(1675,54,0,47,'P7','skit','trend',1,0,'AI age Swetha 10yrs'),
65:(1655,48,0,73,'P1','narrator','trend',1,0,'TOTO nambuveengalaa'),
66:(1484,42,0,47,'P7','skit','trend',1,0,'AI age Swetha pannuviyaa'),
67:(1465,51,0,50,'P1','narrator','timeless',1,0,'Dress v1'),
68:(1298,32,1,74,'P1','narrator','trend',1,0,'TOTO answer-first'),
}
# repost flag = belongs to a multi-version cluster (any version); 'first' set = one best version per script
clusters = {'TOTO':[7,21,65,68],'AIage':[27,60,64,66],'Dress':[45,61,67],'UPI':[38,62,63],'Bank':[4,10,47,50,58,59],'JioPC':[13,57],'Brazil':[39,48],'GTA':[29,55],'Gold':[26,36],'NEET':[41,44],'RTE':[33,40]}
names={'P1':'Hidden economics of everyday/taboo objects','P2':'Your money & the system','P3':'India economy/society data contrast','P4':'Policy & civic debate','P5':'Brand/business strategy & founder stories','P6':'Cinema & gaming economics','P7':'AI & future','X':'Other'}
def summ(d,keyf,label):
    print('\n==',label)
    g={}
    for k,v in d.items(): g.setdefault(keyf(v),[]).append((k,v))
    for key,items in sorted(g.items(), key=lambda x:-sum(i[1][0] for i in x[1])):
        vs=[i[1][0] for i in items]
        lk=sum(i[1][1] for i in items)/sum(vs)*100
        print(f"{key:22} n={len(vs):2} total={sum(vs):>9,} avg={int(st.mean(vs)):>8,} median={int(st.median(vs)):>7,} like%={lk:.1f} ranks={[i[0] for i in items]}")
for k in names: print(k, names[k])
summ(R, lambda v:v[4], 'PILLAR (all 68)')
# best version only per cluster
drop=set()
for c,ks in clusters.items():
    best=max(ks,key=lambda k:R[k][0])
    drop |= set(ks)-{best}
best={k:v for k,v in R.items() if k not in drop}
print('\nunique scripts:',len(best))
summ(best, lambda v:v[4], 'PILLAR (best version per script)')
summ(best, lambda v:v[5], 'FORMAT (best version per script)')
summ(best, lambda v:v[6], 'PEG (best version per script)')
summ(R, lambda v:'teaser' if v[8] else 'standalone', 'TEASER vs STANDALONE (all)')
summ({k:R[k] for k in drop}, lambda v:'non-best variants', 'NON-BEST VARIANTS')
summ(best, lambda v:'<35s' if v[3]<35 else ('35-52s' if v[3]<=52 else ('53-69s' if v[3]<70 else '70s+')), 'LENGTH (best version)')
print('\n== comment rate top')
for k,v in sorted(R.items(), key=lambda x:-x[1][2]/x[1][0])[:14]:
    print(k, v[9], v[2], f"{v[2]/v[0]*100:.2f}%")
print('\n== like rate top')
for k,v in sorted(R.items(), key=lambda x:-x[1][1]/x[1][0])[:12]:
    print(k, v[9], f"{v[1]/v[0]*100:.1f}%", v[0])
tot=sum(v[0] for v in R.values()); print('\nTOTAL',tot, 'top2 share', round((R[1][0]+R[2][0])/tot,3))
print('median all', st.median([v[0] for v in R.values()]))
for c,ks in clusters.items():
    print(c, [(k,R[k][0]) for k in ks], 'sum', sum(R[k][0] for k in ks))

print('\nbest-version median', st.median([v[0] for v in best.values()]), 'n', len(best))
sk=sum(v[0] for v in R.values() if v[5]=='skit'); print('skit share of all views', round(sk/tot,3))
sk2=sum(v[0] for k,v in R.items() if v[5]=='skit' and k not in (1,2)); print('skit total excl top2', sk2)
stand=[v[0] for k,v in best.items() if not v[8]]; tz=[v[0] for k,v in best.items() if v[8]]
print('best standalone median', st.median(stand), 'best teaser median', st.median(tz), len(stand), len(tz))

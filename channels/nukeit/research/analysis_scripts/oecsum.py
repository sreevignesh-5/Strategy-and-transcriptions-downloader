# oecsum.py: totals an OEC/BACI trade JSON file by year and shows the top 8 partners with their share.
# Produced the Tirupati hair trade shares (files in channels/nukeit/research/source_documents/tirupati_hair_trade_oec_dgft/).
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/oecsum.py <file.json> "Importer Country"   (or "Exporter Country")
import json, sys, collections
d = json.load(open(sys.argv[1]))['data']
key = sys.argv[2]  # column to group by
tot = collections.defaultdict(float); grp = collections.defaultdict(lambda: collections.defaultdict(float))
for r in d:
    tot[r['Year']] += r['Trade Value']; grp[r['Year']][r[key]] += r['Trade Value']
for y in sorted(tot):
    print(y, "TOTAL $%.1fM" % (tot[y]/1e6))
    for k, v in sorted(grp[y].items(), key=lambda x: -x[1])[:8]:
        print("   ", k, "$%.2fM" % (v/1e6), "%.1f%%" % (100*v/tot[y]))

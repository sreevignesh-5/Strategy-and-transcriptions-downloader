"""Pick videos for comment listening from the raw channel lists.
Prints top videos per channel by views, with timestamp (recent = last ~12 months)."""
import json, os, sys, datetime as dt

RAW = os.path.join(os.path.dirname(__file__), '..', '..', 'inputs', 'tamil_raw_channels')
CH = sys.argv[1:] or ['NukeIt_Official_videos', 'NukeIt_Official_shorts', 'epaphraa_videos', 'MoneyPechu_videos',
                       'madangowri_videos', 'a2dchannel_videos', 'bosswallahtamil_videos', 'biznezstoriesoffl_videos',
                       'paisaastories_videos', 'Mr.tamilancasestudy_videos']
NOW = dt.datetime(2026, 11, 14).timestamp()
for ch in CH:
    p = os.path.join(RAW, ch + '.json')
    d = json.load(open(p, encoding='utf8'))
    ents = d.get('entries', [])
    print('=' * 10, ch, len(ents), 'pulled', d.get('pulled_at'))
    rows = []
    for e in ents:
        ts = e.get('timestamp')
        age = (NOW - ts) / 86400 if ts else None
        rows.append((e.get('view_count') or 0, e['id'], age, e.get('title')))
    rows.sort(reverse=True)
    recent = [r for r in rows if r[2] is not None and r[2] <= 400]
    print('-- top all-time')
    for r in rows[:10]:
        print(f"{r[0]:>10} {r[1]} age={r[2] and round(r[2])} {r[3]}")
    print('-- top recent (<=400 days)')
    for r in recent[:12]:
        print(f"{r[0]:>10} {r[1]} age={round(r[2])} {r[3]}")

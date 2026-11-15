"""Step 1 of the listening run: choose which videos to read comments from.
Picks, per channel, the most-viewed long videos from the last --days days (money/business titles only for mixed channels),
plus NukeIt's biggest long videos and Shorts. Writes video_list.tsv (group, video_id, note) for fetch_comments.py.

Usage:
  python -X utf8 build_video_list.py --fresh            # pull fresh channel lists with yt-dlp (gentle, 6 s between channels)
  python -X utf8 build_video_list.py                    # reuse lists already in channel_lists/ (or inputs/tamil_raw_channels)
Options: --days 120 --per-channel 3 --nukeit-long 8 --nukeit-shorts 6 --out video_list.tsv
"""
import os, sys, json, time, argparse, subprocess, re, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = os.path.join(HERE, 'channel_lists')
FALLBACK = os.path.join(HERE, '..', '..', 'inputs', 'tamil_raw_channels')
# group name -> (handle, needs money/business title filter?)
CHANNELS = {
    'epaphra': ('epaphraa', True), 'moneypechu': ('MoneyPechu', False), 'madangowri': ('madangowri', True),
    'a2d': ('a2dchannel', True), 'bosswallah': ('bosswallahtamil', False), 'biznez': ('biznezstoriesoffl', False),
    'paisa': ('paisaastories', False), 'mrtamilan': ('Mr.tamilancasestudy', False),
}
MONEY = re.compile(r'business|money|gold|bank|price|company|brand|crore|lakh|rupee|₹|salary|market|economy|scam|profit|product|'
                   r'meesho|amazon|flipkart|invest|middle class|\b(tax|loan|rich|emi|upi|sale|offer|fd|sip)\b|பணம்|தங்க|விலை|லாபம்|கடன்', re.I)

def pull(handle, tab):
    os.makedirs(LISTS, exist_ok=True)
    out = os.path.join(LISTS, f'{handle}_{tab}.json')
    cmd = [sys.executable, '-m', 'yt_dlp', '--flat-playlist', '-J', '--playlist-end', '120',
           f'https://www.youtube.com/@{handle}/{tab}']
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf8', errors='replace')
        if p.returncode == 0 and p.stdout.strip().startswith('{'):
            open(out, 'w', encoding='utf8').write(p.stdout)
            return out
        low = (p.stderr or '').lower()
        if 'not a bot' in low or '429' in low:
            print('BLOCKED by YouTube, stop and retry later'); sys.exit(2)
        print(f'retry {handle} {tab}: {(p.stderr or "")[-200:]}'); time.sleep(45)
    return None

def load(handle, tab):
    for folder in (LISTS, FALLBACK):
        p = os.path.join(folder, f'{handle}_{tab}.json')
        if os.path.exists(p):
            return json.load(open(p, encoding='utf8')).get('entries', [])
    return []

ap = argparse.ArgumentParser()
ap.add_argument('--fresh', action='store_true'); ap.add_argument('--days', type=int, default=120)
ap.add_argument('--per-channel', type=int, default=3); ap.add_argument('--nukeit-long', type=int, default=8)
ap.add_argument('--nukeit-shorts', type=int, default=6); ap.add_argument('--out', default=os.path.join(HERE, 'video_list.tsv'))
ap.add_argument('--recent-n', type=int, default=40)
a = ap.parse_args()
if a.fresh:
    for h in ['NukeIt_Official'] + [v[0] for v in CHANNELS.values()]:
        pull(h, 'videos'); time.sleep(6)
    pull('NukeIt_Official', 'shorts')
now = dt.datetime.now().timestamp()
rows = []
nl = sorted(load('NukeIt_Official', 'videos'), key=lambda e: -(e.get('view_count') or 0))[:a.nukeit_long]
rows += [('nukeit_long', e['id'], (e.get('title') or '')[:60]) for e in nl]
ns = sorted(load('NukeIt_Official', 'shorts'), key=lambda e: -(e.get('view_count') or 0))[:a.nukeit_shorts]
rows += [('nukeit_shorts', e['id'], (e.get('title') or '')[:60]) for e in ns]
# newest 3 NukeIt Shorts too, so the run also hears today's audience, not only old hits
rows += [('nukeit_shorts', e['id'], 'newest: ' + (e.get('title') or '')[:52]) for e in load('NukeIt_Official', 'shorts')[:3]]
for grp, (h, filt) in CHANNELS.items():
    allv = load(h, 'videos')
    if any(e.get('timestamp') for e in allv):
        ents = [e for e in allv if e.get('timestamp') and (now - e['timestamp']) / 86400 <= a.days]
    else:
        # fresh --flat-playlist pulls carry no upload dates; the /videos tab is newest first,
        # so treat the newest N uploads as "recent" (about 4 months for a channel posting 2 to 3 a week)
        ents = allv[:a.recent_n]
    if filt:
        ents = [e for e in ents if MONEY.search(e.get('title') or '')]
    ents.sort(key=lambda e: -(e.get('view_count') or 0))
    rows += [(grp, e['id'], f"{e.get('view_count')} {(e.get('title') or '')[:55]}") for e in ents[:a.per_channel]]
seen, out = set(), []
for r in rows:
    if r[1] not in seen:
        seen.add(r[1]); out.append(r)
with open(a.out, 'w', encoding='utf8') as f:
    f.write('# group\tvideo_id\tnote\n')
    for r in out:
        f.write('\t'.join(r).replace('\n', ' ') + '\n')
print(f'wrote {len(out)} videos to {a.out}')

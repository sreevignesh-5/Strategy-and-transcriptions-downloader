"""Fetch top YouTube comments for a fixed list of videos, one folder per channel, one file per video.
Gentle: 5 s pause between videos, 1 s between API pages, retries on network errors, stops on bot check.
Usage: python fetch_comments.py [video_list.tsv]
video_list.tsv columns: channel<TAB>video_id<TAB>note
"""
import os, sys, subprocess, time, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'video_list.tsv')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('YT_DIR', os.path.join(HERE, 'yt'))
LOG = os.path.join(HERE, 'fetch_log.txt')

def log(msg):
    line = time.strftime('%H:%M:%S ') + msg
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf8') as f:
        f.write(line + '\n')

rows = []
for ln in open(LIST, encoding='utf8'):
    ln = ln.rstrip('\n')
    if not ln or ln.startswith('#'):
        continue
    parts = ln.split('\t')
    rows.append((parts[0], parts[1]))

for ch, vid in rows:
    folder = os.path.join(OUT, ch)
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, vid + '.info.json')
    if os.path.exists(target):
        log(f'skip {ch} {vid} (exists)')
        continue
    cmd = [sys.executable, '-m', 'yt_dlp', '--skip-download', '--write-comments', '--write-info-json',
           '--no-write-playlist-metafiles', '--sleep-requests', '1',
           '--extractor-args', 'youtube:max_comments=150,all,0,0;comment_sort=top',
           '-o', os.path.join(folder, '%(id)s'), 'https://www.youtube.com/watch?v=' + vid]
    ok = False
    for attempt in range(4):
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf8', errors='replace')
        err = (p.stderr or '')[-1500:]
        if p.returncode == 0 and os.path.exists(target):
            try:
                d = json.load(open(target, encoding='utf8'))
                n = len(d.get('comments') or [])
            except Exception:
                n = -1
            log(f'ok {ch} {vid} comments={n}')
            ok = True
            break
        low = err.lower()
        if 'not a bot' in low or 'http error 429' in low or 'too many requests' in low:
            log(f'BLOCKED {ch} {vid}: {err[-300:]}')
            sys.exit(2)
        if any(k in low for k in ['getaddrinfo', 'name resolution', 'timed out', 'connection', 'network', 'enotfound', 'urlopen error']):
            wait = 45 + random.randint(0, 15)
            log(f'network error {ch} {vid} attempt {attempt+1}, wait {wait}s: {err[-200:]}')
            time.sleep(wait)
            continue
        log(f'fail {ch} {vid}: {err[-300:]}')
        break
    if not ok:
        log(f'gave up {ch} {vid}')
    time.sleep(4 + random.random() * 2)
log('done')

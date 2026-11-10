#!/usr/bin/env python3
"""Download the captions and stats of every long-form video on a YouTube channel into a channel folder.

Works on a PC or in GitHub Actions (.github/workflows/yt-captions.yml). Uses yt-dlp only: no cookies, no proxies.
Resumable: videos that already have a transcript file are skipped. On HTTP 429 or a bot check it stops at once
and keeps what it has (the user's rule: stop on a block; never loop retries).

usage:
  python tools/youtube_captions/channel_captions.py "https://www.youtube.com/@kallawaymarketing/videos" channels/kallaway --list-only
  python tools/youtube_captions/channel_captions.py "https://www.youtube.com/@kallawaymarketing/videos" channels/kallaway --sleep 8
  APIFY_TOKEN=... python tools/youtube_captions/channel_captions.py <url> channels/kallaway --apify --max-usd 0.5
      (paid, only after the user's yes: the Apify actor johnvc~YoutubeTranscripts fetches the captions from Apify's
       servers when YouTube blocks yours; --max-usd caps the spend per run)

Writes:
  <folder>/data/video_list.tsv        id, seconds, title (the whole /videos tab, newest first)
  <folder>/data/video_meta.json       per video: title, upload date, duration, views, likes, comments, caption kind
  <folder>/transcripts/longform/<YYYY-MM-DD>_<id>.txt   "[m:ss] text" lines (manual captions first, else the auto ones)
"""
import argparse, json, os, re, subprocess, sys, tempfile, time, urllib.parse, urllib.request

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

BLOCK = re.compile(r'HTTP Error 429|Too Many Requests|Sign in to confirm|not a bot|RequestBlocked', re.I)


def ytdlp(*args, timeout=600):
    cmd = [sys.executable, '-m', 'yt_dlp', '--encoding', 'utf-8', *args]
    return subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)


def stamp(ms):
    s = int(ms // 1000)
    h, m, s = s // 3600, (s % 3600) // 60, s % 60
    return f'[{h}:{m:02d}:{s:02d}]' if h else f'[{m}:{s:02d}]'


def json3_to_lines(path):
    """YouTube json3 captions to '[m:ss] text' lines, one per caption event (rolling auto captions de-duplicated)."""
    data = json.load(open(path, encoding='utf-8'))
    lines = []
    for ev in data.get('events', []):
        segs = ev.get('segs')
        if not segs:
            continue
        text = ''.join(s.get('utf8', '') for s in segs).replace('\n', ' ').strip()
        text = re.sub(r'\s+', ' ', text)
        if not text or text == '[Music]':
            continue
        if ev.get('aAppend') and lines:          # auto captions append to the previous line
            lines[-1][1] = (lines[-1][1] + ' ' + text).strip()
            continue
        lines.append([ev.get('tStartMs', 0), text])
    out, last = [], ''
    for ms, text in lines:
        if text == last:
            continue
        out.append(f'{stamp(ms)} {text}')
        last = text
    return out


APIFY_ACTOR = 'johnvc~YoutubeTranscripts'


def apify_call(method, path, token, body=None, params=None, timeout=60):
    q = dict(params or {})
    url = f'https://api.apify.com/v2/{path}?{urllib.parse.urlencode(q)}'
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {token}'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode('utf-8'))


TS = re.compile(r'\[?\(?((?:\d{1,2}:)?\d{1,2}:\d{2})(?:\.\d+)?\)?\]?')


def apify_lines(it):
    """Turn one Apify item into '[m:ss] text' lines when it carries timings, else plain sentences."""
    t = it.get('text')
    if isinstance(t, list):
        out = []
        for seg in t:
            if not isinstance(seg, dict):
                continue
            start = next((seg[k] for k in ('start', 'offset', 'startTime', 'start_time', 'tStartMs') if k in seg), None)
            txt = next((seg[k] for k in ('text', 'snippet', 'utf8') if k in seg), '')
            try:
                sec = float(start)
                sec = sec / 1000 if sec > 36000 else sec
            except (TypeError, ValueError):
                sec = None
            txt = re.sub(r'\s+', ' ', str(txt)).strip()
            if txt:
                out.append((stamp(sec * 1000) + ' ' + txt) if sec is not None else txt)
        if out:
            return out, True
    if isinstance(t, str) and len(TS.findall(t)) > 5:
        parts = TS.split(t)
        out = []
        for i in range(1, len(parts) - 1, 2):
            hms = [int(x) for x in parts[i].split(':')]
            sec = hms[0] * 3600 + hms[1] * 60 + hms[2] if len(hms) == 3 else hms[0] * 60 + hms[1]
            txt = re.sub(r'\s+', ' ', parts[i + 1]).strip()
            if txt:
                out.append(stamp(sec * 1000) + ' ' + txt)
        if out:
            return out, True
    plain = re.sub(r'\s+', ' ', it.get('non_timestamped') or (t if isinstance(t, str) else '') or '').strip()
    return ([s for s in re.split(r'(?<=[.!?])\s+', plain) if s] if plain else []), False


def fetch_apify(todo, tr_dir, meta, listing, max_usd):
    token = os.environ.get('APIFY_TOKEN', '').strip()
    if not token:
        sys.exit('APIFY_TOKEN is not set. Add it as a GitHub repository secret (or a session variable); never paste it in chat.')
    got = 0
    for start in range(0, len(todo), 100):
        batch = todo[start:start + 100]
        body = {'youtube_url': [f'https://www.youtube.com/watch?v={v}' for v, _, _ in batch], 'languages': ['en']}
        run = apify_call('POST', f'acts/{APIFY_ACTOR}/runs', token, body, {'maxTotalChargeUsd': max_usd})['data']
        print(f'Apify run {run["id"]} started for {len(batch)} videos (cap ${max_usd}).', flush=True)
        while run['status'] in ('READY', 'RUNNING'):
            time.sleep(10)
            run = apify_call('GET', f'actor-runs/{run["id"]}', token)['data']
        print(f'Apify run ended: {run["status"]}; usage ${run.get("usageTotalUsd", "?")}.', flush=True)
        items = apify_call('GET', f'datasets/{run["defaultDatasetId"]}/items', token, params={'clean': 'true', 'format': 'json'}, timeout=300)
        titles = {v: t for v, _, t in batch}
        for it in items:
            vid = it.get('video_id') or (re.search(r'v=([\w-]{11})', str(it.get('youtube_url') or it.get('url') or '')) or [None, None])[1]
            if not vid or vid not in titles:
                continue
            lines, timed = apify_lines(it)
            L = listing.get(vid, {})
            d = L.get('date_approx') or ''
            date = f'{d[:4]}-{d[4:6]}-{d[6:]}' if len(d) == 8 else 'undated'
            meta[vid] = {'title': titles[vid], 'date': date, 'date_is_approximate': True, 'duration': L.get('duration'),
                         'views': L.get('views_approx'), 'views_are_rounded': True, 'likes': None, 'comments': None,
                         'captions': ('apify, timed' if timed else 'apify, no timings') if lines else 'none',
                         'apify_error': it.get('error_message') or ''}
            if lines:
                with open(os.path.join(tr_dir, f'{date}_{vid}.txt'), 'w', encoding='utf-8') as f:
                    f.write(f'# {titles[vid]}\n# https://www.youtube.com/watch?v={vid} | {date} (approximate) | {L.get("duration")} s | '
                            f'about {L.get("views_approx")} views | captions: apify{"" if timed else " (no timings)"}\n\n' + '\n'.join(lines) + '\n')
                got += 1
        print(f'Apify returned {got} transcripts so far.', flush=True)
    return got


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('url')
    p.add_argument('folder')
    p.add_argument('--list-only', action='store_true')
    p.add_argument('--sleep', type=float, default=8, help='seconds between videos (default 8)')
    p.add_argument('--limit', type=int, default=0)
    p.add_argument('--apify', action='store_true', help='fetch through Apify (needs APIFY_TOKEN; paid, ask first)')
    p.add_argument('--max-usd', type=float, default=0.5, help='Apify spending cap per run (USD)')
    a = p.parse_args()
    data_dir = os.path.join(a.folder, 'data')
    tr_dir = os.path.join(a.folder, 'transcripts', 'longform')
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(tr_dir, exist_ok=True)

    r = ytdlp('--flat-playlist', '--extractor-args', 'youtubetab:approximate_date',
              '--print', '%(id)s\t%(duration)s\t%(view_count)s\t%(upload_date)s\t%(title)s', a.url)
    full = [l.split('\t', 4) for l in r.stdout.splitlines() if l.count('\t') >= 4]
    rows = [(x[0], x[1], x[4]) for x in full]
    listing = {x[0]: {'duration': x[1], 'views_approx': x[2], 'date_approx': x[3]} for x in full}
    if not rows:
        print(r.stderr[-800:])
        sys.exit('Could not list the channel.')
    with open(os.path.join(data_dir, 'video_list.tsv'), 'w', encoding='utf-8') as f:
        f.write('id\tseconds\tviews_approx\tdate_approx\ttitle\n')
        for vid, dur, title in rows:
            L = listing[vid]
            f.write(f'{vid}\t{dur}\t{L["views_approx"]}\t{L["date_approx"]}\t{title}\n')
    print(f'{len(rows)} videos listed.')
    if a.list_only:
        for vid, dur, title in rows:
            print(vid, dur, title)
        return

    meta_path = os.path.join(data_dir, 'video_meta.json')
    meta = json.load(open(meta_path, encoding='utf-8')) if os.path.exists(meta_path) else {}
    done = {f.split('_', 1)[1].rsplit('.', 1)[0] for f in os.listdir(tr_dir) if f.endswith('.txt') and '_' in f}
    todo = [r for r in rows if r[0] not in done]
    if a.limit:
        todo = todo[:a.limit]
    print(f'{len(done)} already saved; fetching {len(todo)}.')
    if a.apify:
        got = fetch_apify(todo, tr_dir, meta, listing, a.max_usd)
        json.dump(meta, open(meta_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'Saved {got} new transcripts through Apify. Total now {len(done) + got} of {len(rows)}.')
        return
    got = 0
    for i, (vid, dur, title) in enumerate(todo):
        with tempfile.TemporaryDirectory() as tmp:
            r = ytdlp('--skip-download', '--write-subs', '--write-auto-subs', '--sub-langs', 'en,en-orig,en-US,en-GB',
                      '--sub-format', 'json3', '--write-info-json', '--no-write-playlist-metafiles',
                      '-o', os.path.join(tmp, '%(id)s.%(ext)s'), f'https://www.youtube.com/watch?v={vid}')
            if BLOCK.search(r.stderr or ''):
                print(f'BLOCKED by YouTube at video {i + 1} of {len(todo)} ({vid}). Stopping, keeping what was saved.')
                break
            info_p = os.path.join(tmp, f'{vid}.info.json')
            if not os.path.exists(info_p):
                print(f'{vid}: no info ({(r.stderr or "")[-200:].strip()})')
                continue
            info = json.load(open(info_p, encoding='utf-8'))
            manual = set((info.get('subtitles') or {}).keys())
            subs = {f.split('.')[-2]: os.path.join(tmp, f) for f in os.listdir(tmp) if f.endswith('.json3')}
            pick = next((subs[k] for k in ('en', 'en-US', 'en-GB') if k in subs and k in manual), None)
            kind = 'manual' if pick else 'auto'
            pick = pick or subs.get('en-orig') or subs.get('en') or next(iter(subs.values()), None)
            date = info.get('upload_date') or ''
            date = f'{date[:4]}-{date[4:6]}-{date[6:]}' if len(date) == 8 else 'undated'
            meta[vid] = {'title': info.get('title'), 'date': date, 'duration': info.get('duration'),
                         'views': info.get('view_count'), 'likes': info.get('like_count'), 'comments': info.get('comment_count'),
                         'captions': kind if pick else 'none', 'description': (info.get('description') or '')[:2000]}
            if pick:
                lines = json3_to_lines(pick)
                with open(os.path.join(tr_dir, f'{date}_{vid}.txt'), 'w', encoding='utf-8') as f:
                    f.write(f'# {info.get("title")}\n# https://www.youtube.com/watch?v={vid} | {date} | {info.get("duration")} s | '
                            f'{info.get("view_count")} views | captions: {kind}\n\n' + '\n'.join(lines) + '\n')
                got += 1
                print(f'{i + 1}/{len(todo)} {vid} saved ({kind}, {len(lines)} lines)')
            else:
                print(f'{i + 1}/{len(todo)} {vid}: no English captions')
            json.dump(meta, open(meta_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(a.sleep)
    print(f'Saved {got} new transcripts. Total now {len(done) + got} of {len(rows)}.')


if __name__ == '__main__':
    main()

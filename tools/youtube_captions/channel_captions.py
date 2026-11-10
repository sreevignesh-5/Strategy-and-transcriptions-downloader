#!/usr/bin/env python3
"""Download the captions and stats of every long-form video on a YouTube channel into a channel folder.

Works on a PC or in GitHub Actions (.github/workflows/yt-captions.yml). Uses yt-dlp only: no cookies, no proxies.
Resumable: videos that already have a transcript file are skipped. On HTTP 429 or a bot check it stops at once
and keeps what it has (the user's rule: stop on a block; never loop retries).

usage:
  python tools/youtube_captions/channel_captions.py "https://www.youtube.com/@kallawaymarketing/videos" channels/kallaway --list-only
  python tools/youtube_captions/channel_captions.py "https://www.youtube.com/@kallawaymarketing/videos" channels/kallaway --sleep 8

Writes:
  <folder>/data/video_list.tsv        id, seconds, title (the whole /videos tab, newest first)
  <folder>/data/video_meta.json       per video: title, upload date, duration, views, likes, comments, caption kind
  <folder>/transcripts/longform/<YYYY-MM-DD>_<id>.txt   "[m:ss] text" lines (manual captions first, else the auto ones)
"""
import argparse, json, os, re, subprocess, sys, tempfile, time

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


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('url')
    p.add_argument('folder')
    p.add_argument('--list-only', action='store_true')
    p.add_argument('--sleep', type=float, default=8, help='seconds between videos (default 8)')
    p.add_argument('--limit', type=int, default=0)
    a = p.parse_args()
    data_dir = os.path.join(a.folder, 'data')
    tr_dir = os.path.join(a.folder, 'transcripts', 'longform')
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(tr_dir, exist_ok=True)

    r = ytdlp('--flat-playlist', '--print', '%(id)s\t%(duration)s\t%(title)s', a.url)
    rows = [l.split('\t', 2) for l in r.stdout.splitlines() if l.count('\t') >= 2]
    if not rows:
        print(r.stderr[-800:])
        sys.exit('Could not list the channel.')
    with open(os.path.join(data_dir, 'video_list.tsv'), 'w', encoding='utf-8') as f:
        f.write('id\tseconds\ttitle\n')
        for vid, dur, title in rows:
            f.write(f'{vid}\t{dur}\t{title}\n')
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

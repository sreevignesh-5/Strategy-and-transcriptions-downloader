"""Corpus loader for the master v2 skill build (5 Nov 2026).

usage (from the repo root): python3 docs/skill_build_log/master_v2/corpus.py
Writes docs/skill_build_log/master_v2/corpus_index.json and prints a transcript check.
Every later round imports load() from here, so all rounds read the same texts.
"""
import json, re, os, glob, csv, statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SIS = '/home/user/Trancription-downloader/channels/nuke.it._'

def _clean_srt(t):
    t = re.sub(r'\[cite[^\]]*\]', '', t)
    lines = []
    for ln in t.splitlines():
        if re.match(r'^\d+$', ln.strip()):
            continue
        m = re.match(r'^(\d\d):(\d\d):(\d\d)[,.]\d+\s*-->', ln.strip())
        if m:
            h, mi, s = map(int, m.groups()); lines.append(f'[{h*60+mi}:{s:02d}]'); continue
        lines.append(ln)
    out = ' '.join(x.strip() for x in lines if x.strip())
    return re.sub(r'\s+(?=\[\d+:\d\d\])', '\n', out)

def load():
    vids = []
    # NukeIt long-form
    meta = {m['id']: m for m in json.load(open(f'{ROOT}/channels/nukeit/data/video_meta.json'))}
    gem = {'0zqJ-rUnI4A': '1792502090773', 'KS7AELgcSwA': '1792501923456', 'wcAjXgILKyU': '1792501277732',
           '13BPK6LvtBs': '1792500908138', 'EsR0MeKh0mU': '1792500754582', 'Va2KQnDwaHc': '1792500441604'}
    for vid, m in meta.items():
        p = None
        if vid in gem:
            p = f'{ROOT}/channels/nukeit/transcripts/longform_tanglish/Nuke by me transcripts/gemini-code-{gem[vid]}.txt'
        elif os.path.exists(f'{ROOT}/channels/nukeit/transcripts/longform_tanglish/{vid}.txt'):
            p = f'{ROOT}/channels/nukeit/transcripts/longform_tanglish/{vid}.txt'
        text = ''
        if p:
            text = open(p, encoding='utf-8').read()
            if 'gemini' in p:
                text = _clean_srt(text)
        vids.append(dict(ch='nukeit', fmt='longform', id=vid, title=m['title'], views=m.get('view_count'),
                         dur=m.get('duration'), date=m.get('upload_date'), path=p, text=text))
    # NukeIt reels (sister repo, plain text per reel; views from all_reels.csv)
    rv = {r['shortcode']: r for r in csv.DictReader(open(f'{SIS}/all_reels.csv'))}
    for p in sorted(glob.glob(f'{SIS}/tanglish_all/*.txt')):
        sc = os.path.basename(p)[:-4]
        raw = open(p, encoding='utf-8').read()
        dur = re.search(r'Duration:\s*(\d+)', raw)
        parts = raw.split('-' * 60)
        # layout: header / plain paragraphs / "Timestamped:" lines. Keep the timestamped lines (one copy, with timing).
        ts = raw.split('Timestamped:', 1)[1].strip() if 'Timestamped:' in raw else ''
        body = '\n'.join(re.sub(r'^\[(\d\d):(\d\d)\.\d\d - [^\]]*\]', lambda m: f'[{int(m.group(1))}:{m.group(2)}]', ln)
                         for ln in ts.splitlines()) if ts else (parts[1].strip() if len(parts) > 1 else raw)
        r = rv.get(sc, {})
        vids.append(dict(ch='nukeit', fmt='reel', id=sc, title='', views=int(r['views']) if r.get('views') else None,
                         dur=int(dur.group(1)) if dur else None, date='', path=p, text=body))
    # Epaphra 41 case studies
    em = json.load(open(f'{ROOT}/channels/epaphraa/data/video_meta.json'))
    for p in sorted(glob.glob(f'{ROOT}/channels/epaphraa/transcripts/longform_tanglish/*.txt')):
        vid = os.path.basename(p)[:-4]
        m = em.get(vid, {})
        vids.append(dict(ch='epaphra', fmt='longform', id=vid, title=m.get('title', ''), views=m.get('view_count'),
                         dur=m.get('duration'), date=m.get('upload_date', ''), path=p, text=open(p, encoding='utf-8').read()))
    # Think School 199
    t = open(f'{ROOT}/channels/thinkschool/ThinkSchool_Transcripts_199.md', encoding='utf-8').read()
    for blk in re.split(r'\n## (?=\d{3}\. )', t)[1:]:
        head = blk.split('\n', 1)[0]
        num, title = head.split('. ', 1)
        dur = re.search(r'\*\*Duration:\*\*\s*([\d:]+)', blk)
        url = re.search(r'watch\?v=([\w-]+)', blk)
        body = blk.split('**Transcript:**', 1)[-1].split('\n---', 1)[0].strip()
        d = dur.group(1).split(':') if dur else None
        secs = (int(d[0]) * 60 + int(d[1])) if d and len(d) == 2 else ((int(d[0]) * 3600 + int(d[1]) * 60 + int(d[2])) if d else None)
        vids.append(dict(ch='thinkschool', fmt='longform', id=num, yt=url.group(1) if url else '', title=title.strip(),
                         views=None, dur=secs, date='', path='channels/thinkschool/ThinkSchool_Transcripts_199.md', text=body))
    for v in vids:
        # Spoken words only: timestamp tokens ([0:04], [1:02:10]) and [?] / [unclear] marks are not speech.
        # (Master round 4 fix: counting them inflated SRT-based corpora by about 10%.)
        spoken = re.sub(r'\[\d{1,2}:\d{2}(?::\d{2})?\]|\[\?\]|\[unclear\]', ' ', v['text'])
        v['words'] = len([w for w in spoken.split() if re.search(r'\w', w)])
        v['unclear'] = len(re.findall(r'\[unclear\]|\[\?\]', v['text']))
    return vids

if __name__ == '__main__':
    V = load()
    idx = [{k: v[k] for k in ('ch', 'fmt', 'id', 'title', 'views', 'dur', 'date', 'words', 'unclear')} for v in V]
    json.dump(idx, open(f'{ROOT}/docs/skill_build_log/master_v2/corpus_index.json', 'w'), ensure_ascii=False, indent=0)
    for ch in ('nukeit', 'epaphra', 'thinkschool'):
        for fmt in ('longform', 'reel'):
            g = [v for v in V if v['ch'] == ch and v['fmt'] == fmt]
            if not g: continue
            withtext = [v for v in g if v['words'] > 0]
            w = [v['words'] for v in withtext]
            print(f"{ch} {fmt}: {len(g)} videos, {len(withtext)} with text, words total {sum(w):,}, median {int(st.median(w)) if w else 0}, "
                  f"unclear marks {sum(v['unclear'] for v in g)}, views known {sum(1 for v in g if v['views'])}")
            for v in g:
                if v['words'] == 0: print('   NO TEXT:', v['id'], v['title'][:60])
                elif v['dur'] and v['words'] / max(v['dur'], 1) * 60 < 70: print(f"   LOW DENSITY {v['id']} {v['words']}w / {v['dur']}s  {v['title'][:50]}")

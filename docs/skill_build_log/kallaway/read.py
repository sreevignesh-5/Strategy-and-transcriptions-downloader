#!/usr/bin/env python3
"""Reading text for one transcript: paragraphs of about 120 words, each marked with its position.

Timed files keep their [m:ss]; untimed (Apify) files get [p NN% ~m:ss], the minute estimated from the word
position at the video's own words-a-minute (total words / duration).
usage: python3 read.py <transcript.txt>
"""
import json, os, re, sys
path = sys.argv[1]
raw = open(path, encoding='utf-8').read()
head, body = raw.split('\n\n', 1) if '\n\n' in raw else ('', raw)
timed = bool(re.search(r'^\[\d+:\d{2}', body, re.M))
if timed:
    sys.path.insert(0, os.path.dirname(__file__))
    from compact import compact
    print(head); print(compact(path, 30)); sys.exit()
dur = re.search(r'\| (\d+) s \|', head)
dur = int(dur.group(1)) if dur else 0
lines = [l.strip() for l in body.split('\n') if l.strip()]
total = sum(len(l.split()) for l in lines)
print(head + f'\n# words {total}, {total / (dur / 60):.0f} a minute' if dur else head)
buf, n, start = [], 0, 0
for l in lines:
    buf.append(l); n += len(l.split())
    if n - start >= 120:
        pct = start / total * 100
        t = start / total * dur
        print(f'[p{pct:02.0f}% ~{int(t // 60)}:{int(t % 60):02d}] ' + ' '.join(buf))
        buf, start = [], n
if buf:
    pct = start / total * 100; t = start / total * dur
    print(f'[p{pct:02.0f}% ~{int(t // 60)}:{int(t % 60):02d}] ' + ' '.join(buf))

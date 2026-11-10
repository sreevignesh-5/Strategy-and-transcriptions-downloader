#!/usr/bin/env python3
"""Merge '[m:ss] text' caption lines into paragraphs with one stamp about every 30 seconds (same words, fewer tokens).

usage: python3 compact.py <transcript.txt> [--every 30]   -> prints the compact text
       python3 compact.py --stats <folder>                -> words (spoken only), minutes, words a minute per file
"""
import os, re, sys
STAMP = re.compile(r'^\[(\d+):(\d{2})(?::(\d{2}))?\]\s*(.*)$')


def parse(path):
    out = []
    for line in open(path, encoding='utf-8'):
        m = STAMP.match(line.strip())
        if m:
            a, b, c, text = m.groups()
            sec = int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
            out.append((sec, text))
    return out


def fmt(sec):
    return f'[{sec // 60}:{sec % 60:02d}]'


def compact(path, every=30):
    rows = parse(path)
    paras, cur, start = [], [], None
    for sec, text in rows:
        if start is None:
            start = sec
        cur.append(text)
        if sec - start >= every and text.rstrip().endswith(('.', '?', '!')):
            paras.append(f'{fmt(start)} ' + ' '.join(cur)); cur, start = [], None
    if cur:
        paras.append(f'{fmt(start)} ' + ' '.join(cur))
    return '\n'.join(paras)


if __name__ == '__main__':
    if sys.argv[1] == '--stats':
        folder = sys.argv[2]
        for f in sorted(os.listdir(folder)):
            rows = parse(os.path.join(folder, f))
            words = sum(len(re.findall(r"[A-Za-z0-9'%$]+", t)) for _, t in rows)
            mins = (rows[-1][0] / 60) if rows else 0
            print(f'{f}\t{words}\t{mins:.1f}\t{words / mins:.0f}' if mins else f'{f}\t{words}\t0\t0')
    else:
        every = int(sys.argv[sys.argv.index('--every') + 1]) if '--every' in sys.argv else 30
        print(compact(sys.argv[1], every))

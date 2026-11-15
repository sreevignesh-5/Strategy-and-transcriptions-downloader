import re, sys, glob, os
EMO = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B55\U0001F000-\U0001F2FF]')
files = sys.argv[1:]
for f in files:
    paths = glob.glob(os.path.join(f, '**', '*'), recursive=True) if os.path.isdir(f) else [f]
    for p in paths:
        if os.path.isdir(p) or not p.endswith(('.md', '.html', '.py', '.json')): continue
        if 'weights.json' in p: continue
        s = open(p, encoding='utf-8').read()
        d = [(i+1, l.strip()[:90]) for i, l in enumerate(s.splitlines()) if '\u2014' in l or '\u2013' in l]
        e = [(i+1, l.strip()[:90]) for i, l in enumerate(s.splitlines()) if EMO.search(l)]
        sure = [(i+1, l.strip()[:110]) for i, l in enumerate(s.splitlines()) if re.search(r'\b(sure|guaranteed|will definitely|definitely)\b', l, re.I)]
        if d or e or sure:
            print('==', os.path.relpath(p, f if os.path.isdir(f) else os.path.dirname(f)), 'dashes', len(d), 'emoji', len(e), 'sure-words', len(sure))
            for x in (d[:3] + e[:3] + sure[:6]): print('   ', x)

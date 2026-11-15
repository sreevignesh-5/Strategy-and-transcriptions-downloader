import zipfile, io, os, sys
R = sys.argv[1]
os.chdir(R)
z = zipfile.ZipFile('deliverables/channel_skills_master_2026-11-05.zip')
names = z.namelist()
tf = [n for n in names if 'topic' in n.lower()]
print(len(names)); print('\n'.join(tf[:80]))
SK = '.claude/skills/nukeit-topic-finder'
for n in tf:
    if n.endswith('.zip'):
        inner = zipfile.ZipFile(io.BytesIO(z.read(n)))
        il = inner.namelist()
        print('INNER', n, len(il)); print('\n'.join(il))
        diff = 0
        for m in il:
            if m.endswith('/'): continue
            rel = m.split('/', 1)[1]
            p = os.path.join(SK, rel)
            if not os.path.exists(p): print('MISSING ON DISK', rel); diff += 1; continue
            if open(p, 'rb').read() != inner.read(m): print('DIFFERS', rel); diff += 1
        disk = []
        for root, ds, fs in os.walk(SK):
            if '__pycache__' in root: continue
            for f in fs: disk.append(os.path.relpath(os.path.join(root, f), SK).replace(os.sep, '/'))
        innerrel = set(m.split('/', 1)[1] for m in il if not m.endswith('/'))
        print('not in zip:', [d for d in disk if d not in innerrel])
        print('diffs', diff)

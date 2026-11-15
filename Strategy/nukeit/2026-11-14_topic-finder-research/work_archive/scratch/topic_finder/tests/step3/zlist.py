import zipfile, io, sys
z = zipfile.ZipFile(sys.argv[1])
names = z.namelist()
BS = chr(92)
print('total entries', len(names), 'backslashes', sum(BS in n for n in names), 'pycache', sum('__pycache__' in n for n in names))
tops = {}
for n in names:
    parts = n.split('/')
    k = '/'.join(parts[:3]) if parts[1] == 'skills' else '/'.join(parts[:2])
    tops[k] = tops.get(k, 0) + 1
for k in sorted(tops):
    print(f'  {tops[k]:4}  {k}')
print('--- skills/nukeit-topic-finder files:')
for n in names:
    if '/skills/nukeit-topic-finder/' in n:
        print('  ', n.split('/skills/')[1], z.getinfo(n).file_size)
inner = zipfile.ZipFile(io.BytesIO(z.read([n for n in names if n.endswith('claude_ai_upload/nukeit-topic-finder.zip')][0])))
nn = inner.namelist()
print('--- claude_ai_upload/nukeit-topic-finder.zip:', len(nn), 'entries; top folders', sorted({x.split('/')[0] for x in nn}),
      'SKILL.md count', sum(x.endswith('/SKILL.md') for x in nn), 'backslashes', sum(BS in x for x in nn),
      'uncompressed MB', round(sum(i.file_size for i in inner.infolist()) / 1e6, 2))

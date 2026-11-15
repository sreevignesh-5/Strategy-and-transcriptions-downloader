import zipfile, sys, io, os
outer, skill_dir, dest = sys.argv[1], sys.argv[2], sys.argv[3]
z = zipfile.ZipFile(outer)
inner_name = [n for n in z.namelist() if n.endswith('claude_ai_upload/nukeit-topic-finder.zip')][0]
iz = zipfile.ZipFile(io.BytesIO(z.read(inner_name)))
names = [n for n in iz.namelist() if not n.endswith('/')]
tops = {n.split('/')[0] for n in iz.namelist()}
print('inner files', len(names), 'tops', tops)
disk = []
for root, ds, fs in os.walk(skill_dir):
    ds[:] = [d for d in ds if d != '__pycache__']
    for f in fs:
        disk.append(os.path.relpath(os.path.join(root, f), skill_dir).replace(os.sep, '/'))
inz = {n.split('/', 1)[1] for n in names}
print('disk files', len(disk), 'missing from zip', sorted(set(disk) - inz), 'extra in zip', sorted(inz - set(disk)))
diff = [n for n in names if os.path.isfile(os.path.join(skill_dir, n.split('/', 1)[1]))
        and iz.read(n) != open(os.path.join(skill_dir, n.split('/', 1)[1]), 'rb').read()]
print('differ from disk', diff)
print('pycache', [n for n in names if '__pycache__' in n or n.endswith('.pyc')])
outer_skill = [n for n in z.namelist() if '/skills/nukeit-topic-finder/' in n and not n.endswith('/')]
od = [n for n in outer_skill
      if z.read(n) != open(os.path.join(skill_dir, n.split('/skills/nukeit-topic-finder/', 1)[1]), 'rb').read()]
print('outer skills copy', len(outer_skill), 'differ', od)
for n in iz.namelist():
    p = os.path.normpath(os.path.join(dest, n))
    assert p.startswith(os.path.normpath(dest)), n
iz.extractall(dest)
print('extracted to', dest)

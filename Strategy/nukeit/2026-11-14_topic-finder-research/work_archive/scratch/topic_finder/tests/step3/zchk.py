import zipfile, io, sys
BS = chr(92)
z = zipfile.ZipFile(sys.argv[1])
names = z.namelist()
print(len(names), 'backslash names:', sum(BS in n for n in names))
for n in names:
    if n.endswith('.zip'):
        inner = zipfile.ZipFile(io.BytesIO(z.read(n)))
        nn = inner.namelist()
        print(n, len(nn), 'backslash:', sum(BS in x for x in nn), nn[:2])

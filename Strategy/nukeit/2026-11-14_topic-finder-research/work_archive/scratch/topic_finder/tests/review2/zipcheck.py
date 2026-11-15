import zipfile,io,sys,os
R=sys.argv[1]
z=zipfile.ZipFile(os.path.join(R,'deliverables/channel_skills_master_2026-11-05.zip'))
names=z.namelist()
print('outer files',len(names))
tf=[n for n in names if 'topic-finder' in n or 'topic_finder' in n]
print('topic-finder entries in outer:',len(tf))
inner=[n for n in names if n.endswith('nukeit-topic-finder.zip')]
print('inner', inner)
sk=os.path.join(R,'.claude','skills')
for i in inner:
    zi=zipfile.ZipFile(io.BytesIO(z.read(i)))
    nl=zi.namelist(); print(' inner count',len(nl))
    print(' top folders',set(n.split('/')[0] for n in nl))
    print(' SKILL.md at', [n for n in nl if n.endswith('SKILL.md')])
    diff=0; missing=[]
    for n in nl:
        if n.endswith('/'): continue
        p=os.path.join(sk,*n.split('/'))
        if not os.path.exists(p): missing.append(n); continue
        if open(p,'rb').read()!=zi.read(n): diff+=1; print('  DIFF',n)
    print(' missing on disk',missing,' diffs',diff)
    disk=[]
    for dp,dn,fn in os.walk(os.path.join(sk,'nukeit-topic-finder')):
        for f in fn:
            disk.append(os.path.relpath(os.path.join(dp,f),sk).replace(os.sep,'/'))
    print(' on disk not in zip', sorted(set(disk)-set(nl)))
    print(' size bytes', len(z.read(i)))
print([n for n in names if 'claude_ai_upload' in n])

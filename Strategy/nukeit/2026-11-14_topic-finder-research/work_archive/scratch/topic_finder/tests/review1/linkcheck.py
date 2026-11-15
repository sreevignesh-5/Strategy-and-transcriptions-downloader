import re, os, sys, glob
R, SK = sys.argv[1], sys.argv[2]
bad = []
for f in glob.glob(os.path.join(SK, '**', '*.md'), recursive=True) + glob.glob(os.path.join(R, 'Strategy', 'nukeit', '2026-11-14_topic-finder-research', '**', '*.md'), recursive=True) + [os.path.join(R, 'Strategy', 'README.md'), os.path.join(R, 'docs', 'MASTER_GUIDE.md'), os.path.join(R,'CLAUDE.md'), os.path.join(R,'deliverables','channel_skills_master_README.md')]:
    src = open(f, encoding='utf-8').read()
    for m in re.finditer(r'\]\(([^)\s]+)\)', src):
        link = m.group(1).split('#')[0]
        if not link or link.startswith(('http', 'mailto')): continue
        p = os.path.normpath(os.path.join(os.path.dirname(f), link))
        if not os.path.exists(p): bad.append((os.path.relpath(f, R), link))
# backtick repo paths in skill md
for f in glob.glob(os.path.join(SK, '**', '*.md'), recursive=True):
    src = open(f, encoding='utf-8').read()
    for m in re.finditer(r'`((?:channels|docs|Strategy|Operations|Automations|tools)/[^`<>*]+?)`', src):
        p = os.path.join(R, m.group(1))
        if not os.path.exists(p): bad.append(('BT ' + os.path.relpath(f, R), m.group(1)))
print(len(bad)); [print(b) for b in bad]

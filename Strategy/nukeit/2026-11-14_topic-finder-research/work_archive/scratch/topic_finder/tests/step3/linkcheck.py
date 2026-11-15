import os, re, sys, glob
R = sys.argv[1]
SK = os.path.join(R, '.claude', 'skills', 'nukeit-topic-finder')
D = os.path.join(R, 'Strategy', 'nukeit', '2026-11-14_topic-finder-research')
files = [os.path.join(SK, 'SKILL.md')] + sorted(glob.glob(os.path.join(SK, 'references', '*.md'))) + [os.path.join(SK, 'model', 'history', 'README.md')]
files += [os.path.join(D, 'README.md'), os.path.join(R, 'Strategy', 'README.md'), os.path.join(R, 'deliverables', 'channel_skills_master_README.md'),
          os.path.join(R, 'CLAUDE.md'), os.path.join(R, 'docs', 'MASTER_GUIDE.md'), os.path.join(R, 'Automations', 'BACKLOG.md'),
          os.path.join(R, '.claude', 'skills', 'nukeit-research', 'SKILL.md'), os.path.join(D, 'research', '05_packaging.md')]
LINK = re.compile(r'\[[^\]]*\]\(([^)\s]+)\)')
bad = n = 0
for f in files:
    txt = open(f, encoding='utf-8').read()
    txt_nocode = re.sub(r'```.*?```', '', txt, flags=re.S)
    for tgt in LINK.findall(txt_nocode):
        if re.match(r'^(https?:|mailto:|#)', tgt):
            continue
        n += 1
        p = os.path.normpath(os.path.join(os.path.dirname(f), tgt.split('#')[0]))
        if not os.path.exists(p):
            bad += 1
            print('BROKEN', os.path.relpath(f, R), '->', tgt)
# backticked skill-relative paths in the skill's own files
spans = 0
for f in [os.path.join(SK, 'SKILL.md')] + sorted(glob.glob(os.path.join(SK, 'references', '*.md'))):
    txt = open(f, encoding='utf-8').read()
    for s in re.findall(r'`((?:scripts|references|assets|model|evals)/[A-Za-z0-9_./-]+)`', txt):
        if '<' in s or '*' in s:
            continue
        spans += 1
        if not os.path.exists(os.path.join(SK, s.rstrip('/'))):
            bad += 1
            print('MISSING skill path', os.path.relpath(f, R), '->', s)
# repo paths named in the skill and the dossier README
for f in [os.path.join(SK, 'SKILL.md'), os.path.join(D, 'README.md')] + sorted(glob.glob(os.path.join(SK, 'references', '*.md'))):
    txt = open(f, encoding='utf-8').read()
    for s in re.findall(r'`((?:channels|docs|Strategy|Automations|tools)/[A-Za-z0-9_./-]+)`', txt):
        if '<' in s or '*' in s or 'topic_finder/' in s and not s.endswith('topic_finder/'):
            continue
        spans += 1
        if not os.path.exists(os.path.join(R, s.rstrip('/'))):
            print('note: repo path not present yet', os.path.relpath(f, R), '->', s)
print(f'checked {n} relative markdown links and {spans} backticked paths in {len(files)} files; broken or missing: {bad}')
sys.exit(1 if bad else 0)

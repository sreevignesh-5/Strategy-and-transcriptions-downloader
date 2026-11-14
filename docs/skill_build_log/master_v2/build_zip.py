#!/usr/bin/env python3
"""Build the one-download zip of all channel skills (master round 5).

usage: python3 docs/skill_build_log/master_v2/build_zip.py [--strict]
Writes deliverables/<zip_name>.zip (name fixed in channels/skills_registry.json). Run build_snapshots.py first.
Before writing, it runs validate_skills.py on every skill and prints every problem; --strict stops the build on an error.
"""
import os, io, json, sys, zipfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
S = os.path.join(ROOT, '.claude', 'skills')
REG = json.load(open(os.path.join(ROOT, 'channels', 'skills_registry.json'), encoding='utf-8'))
# Registry-driven (9 Nov 2026): the brain, then every registered channel's research, script and extra skills
# (extra_skills added 14 Nov 2026 for nukeit-topic-finder).
SKILLS = [REG['brain']] + [x for ch in REG['channels'] for x in (ch['research'], ch['script'], *ch.get('extra_skills', []))]
TOP = REG['zip_name']          # fixed name: the user wants the same zip name every time
SKIP = ('__pycache__', '.DS_Store')


def files_under(folder):
    for dp, dns, fns in os.walk(folder):
        dns[:] = sorted(d for d in dns if d not in SKIP)
        for f in sorted(fns):
            if f not in SKIP and not f.endswith('.pyc'):
                yield os.path.join(dp, f)


def add(z, src, arc):
    info = zipfile.ZipInfo(arc, date_time=(2026, 11, 5, 0, 0, 0))   # fixed time: the same input gives the same zip
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, open(src, 'rb').read())


def skill_zip(name):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for f in files_under(os.path.join(S, name)):
            add(z, f, os.path.join(name, os.path.relpath(f, os.path.join(S, name))))
    return buf.getvalue()


# Check every skill before zipping (14 Nov 2026): claude.ai upload rules, Python 3.11 syntax, standard library only.
# It warns by default, so today's skills still build; --strict stops on any error.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_skills  # noqa: E402
n_err = validate_skills.report(S, SKILLS)
if n_err and '--strict' in sys.argv:
    raise SystemExit(f'validate_skills: {n_err} error(s); not writing the zip (--strict)')

out_dir = os.path.join(ROOT, 'deliverables')
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, f'{TOP}.zip')
extras = {}
for ch in REG['channels']:
    if ch.get('mission_page') and os.path.exists(os.path.join(ROOT, ch['mission_page'])):
        extras[f'mission_pages/{os.path.basename(ch["mission_page"])}'] = ch['mission_page']
    d = ch.get('example_dossier')
    for f in ('brief.html', 'brief.pdf'):
        if d and os.path.exists(os.path.join(ROOT, d, f)):
            extras[f'sample_outputs/briefs/{ch.get("example_tag", ch["slug"])}_{f}'] = os.path.join(d, f)
    for sc in ch.get('example_scripts', []):
        extras[f'sample_outputs/scripts/{os.path.basename(sc)}'] = sc
for doc in ('docs/NEW_CHANNEL_PIPELINE.md',):
    if os.path.exists(os.path.join(ROOT, doc)):
        extras[os.path.basename(doc)] = doc

with zipfile.ZipFile(out, 'w') as z:
    add(z, os.path.join(ROOT, 'deliverables', 'channel_skills_master_README.md'), f'{TOP}/README.md')
    n = 1
    for name in SKILLS:
        for f in files_under(os.path.join(S, name)):
            add(z, f, f'{TOP}/skills/{name}/' + os.path.relpath(f, os.path.join(S, name)).replace(os.sep, '/'))
            n += 1
        info = zipfile.ZipInfo(f'{TOP}/claude_ai_upload/{name}.zip', date_time=(2026, 11, 5, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED
        z.writestr(info, skill_zip(name))
        n += 1
    for arc, src in extras.items():
        add(z, os.path.join(ROOT, src), f'{TOP}/{arc}')
        n += 1
print(f'wrote {os.path.relpath(out, ROOT)}: {n} files, {os.path.getsize(out) / 1e6:.1f} MB')

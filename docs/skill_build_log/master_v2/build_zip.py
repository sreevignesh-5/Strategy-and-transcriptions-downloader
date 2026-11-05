#!/usr/bin/env python3
"""Build the one-download zip of all channel skills (master round 5).

usage: python3 docs/skill_build_log/master_v2/build_zip.py
Writes deliverables/channel_skills_master_<date>.zip. Run build_snapshots.py first.
"""
import os, io, zipfile, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
S = os.path.join(ROOT, '.claude', 'skills')
SKILLS = ['channel-strategy-brain', 'nukeit-research', 'nukeit-script', 'epaphra-research', 'epaphra-script', 'thinkschool-research', 'thinkschool-script']
today = datetime.date.today().isoformat()
TOP = f'channel_skills_master_{today}'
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


out_dir = os.path.join(ROOT, 'deliverables')
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, f'{TOP}.zip')
extras = {
    'mission_pages/nukeit_mission_page.html': 'channels/nukeit/playbook/nukeit_mission_page.html',
    'mission_pages/epaphra_mission_page.html': 'channels/epaphraa/playbook/epaphra_mission_page.html',
}
for d, tag in (('channels/nukeit/research/dossiers/2026-11-05_csk-without-dhoni', 'nukeit_csk'),
               ('channels/epaphraa/research/dossiers/2026-11-05_tn-free-200-units', 'epaphra_style_eb_bill'),
               ('channels/thinkschool/research/dossiers/2026-11-05_pvr-inox-popcorn', 'thinkschool_style_pvr_inox')):
    for f in ('brief.html', 'brief.pdf'):
        extras[f'sample_outputs/briefs/{tag}_{f}'] = os.path.join(d, f)
for sc in ('channels/nukeit/scripts/longform/CSK_Without_Dhoni_Script_DRAFT.md',
           'channels/nukeit/scripts/reels/drafts/Reel_CSK_Dhoni_TEST_DRAFT.md',
           'channels/nukeit/scripts/longform/Who_Made_Your_EB_Bill_P1_DRAFT.md',
           'channels/nukeit/scripts/longform/The_500_Unit_Wall_Script_DRAFT.md',
           'channels/thinkschool/scripts/longform/PVR_INOX_Comeback_T1_DRAFT.md',
           'channels/thinkschool/scripts/longform/PVR_INOX_Popcorn_Script_DRAFT.md'):
    extras[f'sample_outputs/scripts/{os.path.basename(sc)}'] = sc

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

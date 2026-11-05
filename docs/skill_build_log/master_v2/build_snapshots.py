#!/usr/bin/env python3
"""Copy the living repo files a skill needs into the skill itself, so it works without the repo (master round 5).

Re-run after the live files change:  python3 docs/skill_build_log/master_v2/build_snapshots.py
When the repo is open, the skills read the live files; the snapshots are the fallback.
"""
import os, shutil, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
S = os.path.join(ROOT, '.claude', 'skills')
today = datetime.date.today().isoformat()


def read(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read()


def section(text, start_heading, stop_prefix='## '):
    lines = text.split('\n')
    i = next(k for k, l in enumerate(lines) if l.strip() == start_heading)
    j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith(stop_prefix)), len(lines))
    return '\n'.join(lines[i:j]).strip()


def demote(text):
    return '\n'.join(('#' + l) if l.startswith('#') else l for l in text.split('\n'))


# 1. NukeIt research: stats, topic backlog (DO NOT PITCH) and the long-form DO NOT SAY list
fact = read('channels/nukeit/research/longform_topic_research_and_factcheck_2026-10-20.md')
out = [f'# NukeIt channel memory snapshot ({today})',
       '',
       'A copy of the living repo files this skill reads before any topic or research work, so the skill works without the repo. '
       'When the repo is open, the live files win: `docs/STATS.md`, `channels/nukeit/research/longform_topic_backlog.md`, '
       '`channels/nukeit/research/longform_topic_research_and_factcheck_2026-10-20.md`. Every past video (titles, dates, views) is in `per_video_research.md`.',
       '', '## Part 1. Channel stats (docs/STATS.md)', '', demote(demote(read('docs/STATS.md'))),
       '', '## Part 2. Topic backlog: picked, backups, reserves, dropped, DO NOT PITCH', '', demote(demote(read('channels/nukeit/research/longform_topic_backlog.md'))),
       '', '## Part 3. DO NOT SAY (from the long-form fact log, 20 Oct 2026)', '', demote(section(fact, '## DO NOT SAY (failed, unverified or shaky claims)'))]
open(os.path.join(S, 'nukeit-research', 'references', 'channel_memory_snapshot.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')

# 2. Think School research: the house fact sheet (one value per recurring series)
hfs = read('channels/thinkschool/research/house_fact_sheet.md')
open(os.path.join(S, 'thinkschool-research', 'references', 'house_fact_sheet_snapshot.md'), 'w', encoding='utf-8').write(
    f'<!-- Snapshot {today} of channels/thinkschool/research/house_fact_sheet.md. When the repo is open, use and update the live file. -->\n' + hfs)

# 3. NukeIt script: the script PDF maker
shutil.copy(os.path.join(ROOT, 'tools', 'make_script_pdf.py'), os.path.join(S, 'nukeit-script', 'scripts', 'make_script_pdf.py'))
print('snapshots written', today)

# 4. Worked examples: the round 4 test dossiers, briefs and passing scripts, inside the skills
EX = {
    'nukeit': ('channels/nukeit/research/dossiers/2026-11-05_csk-without-dhoni',
               ['channels/nukeit/scripts/longform/CSK_Without_Dhoni_Script_DRAFT.md',
                'channels/nukeit/scripts/reels/drafts/Reel_CSK_Dhoni_TEST_DRAFT.md']),
    'epaphra': ('channels/epaphraa/research/dossiers/2026-11-05_tn-free-200-units',
                ['channels/nukeit/scripts/longform/Who_Made_Your_EB_Bill_P1_DRAFT.md',
                 'channels/nukeit/scripts/longform/The_500_Unit_Wall_Script_DRAFT.md']),
    'thinkschool': ('channels/thinkschool/research/dossiers/2026-11-05_pvr-inox-popcorn',
                    ['channels/thinkschool/scripts/longform/PVR_INOX_Comeback_T1_DRAFT.md',
                     'channels/thinkschool/scripts/longform/PVR_INOX_Popcorn_Script_DRAFT.md']),
}
for ch, (dossier, scripts) in EX.items():
    name = os.path.basename(dossier)
    for kind, files in (('research', ['dossier.md', 'claims.jsonl', 'brief.json', 'brief.html']),
                        ('script', ['claims.jsonl', 'brief.json', 'brief.html'])):
        dst = os.path.join(S, f'{ch}-{kind}', 'references', 'examples', name)
        os.makedirs(dst, exist_ok=True)
        for f in files:
            shutil.copy(os.path.join(ROOT, dossier, f), os.path.join(dst, f))
        if kind == 'script':
            for sc in scripts:
                shutil.copy(os.path.join(ROOT, sc), os.path.join(S, f'{ch}-{kind}', 'references', 'examples', os.path.basename(sc)))
print('examples copied')

# 5. The brain inside every channel skill (user request, 5 Nov 2026): references/brain/
BRAIN = os.path.join(S, 'channel-strategy-brain')
for sk in ('nukeit-research', 'nukeit-script', 'epaphra-research', 'epaphra-script', 'thinkschool-research', 'thinkschool-script'):
    dst = os.path.join(S, sk, 'references', 'brain')
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(os.path.join(BRAIN, 'references'), os.path.join(dst, 'references'))
    shutil.copytree(os.path.join(BRAIN, 'scripts'), os.path.join(dst, 'scripts'), ignore=shutil.ignore_patterns('__pycache__'))
    brain = open(os.path.join(BRAIN, 'SKILL.md'), encoding='utf-8').read()
    body = brain.split('---', 2)[2] if brain.startswith('---') else brain   # drop the frontmatter: this copy is not a separate skill
    note = (f'<!-- Copy of .claude/skills/channel-strategy-brain/SKILL.md ({today}), bundled so this skill carries the brain. '
            'Paths like references/... and scripts/... are relative to this brain folder. The live brain skill wins when present. -->\n')
    open(os.path.join(dst, 'BRAIN.md'), 'w', encoding='utf-8').write(note + body.lstrip('\n'))
print('brain copied into 6 skills')

# 6. Each research skill carries its script skill's pattern and story files (L0 picks the pattern; L3 writes telling notes)
for ch in ('nukeit', 'epaphra', 'thinkschool'):
    dst = os.path.join(S, f'{ch}-research', 'references', 'from_script_skill')
    os.makedirs(dst, exist_ok=True)
    for f in ('script_patterns.md', 'storytelling_craft.md'):
        shutil.copy(os.path.join(S, f'{ch}-script', 'references', f), os.path.join(dst, f))
print('script pattern files copied into research skills')

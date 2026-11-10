#!/usr/bin/env python3
"""Fill every channel skill with what it needs to work on its own (master round 5; registry-driven since 9 Nov 2026).

Reads channels/skills_registry.json, so a new channel needs only its registry entry (tools/new_channel_skills.py adds it).
For every registered channel it:
  0. syncs the channel-neutral tools from tools/skill_kit/ (research_guard.py, make_brief.py, brief_schema.md, check_script.py);
  1. runs the channel's snapshot recipes and file copies (living repo files the skill reads, so it works without the repo);
  2. copies the worked example (dossier, claim log, brief, passing scripts) into references/examples/;
  3. copies the brain into references/brain/ of both skills;
  4. copies the script skill's script_patterns.md and storytelling_craft.md into the research skill.
Re-run after any skill or tool change, then run build_zip.py.
"""
import os, shutil, json, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
S = os.path.join(ROOT, '.claude', 'skills')
KIT = os.path.join(ROOT, 'tools', 'skill_kit')
REG = json.load(open(os.path.join(ROOT, 'channels', 'skills_registry.json'), encoding='utf-8'))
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


def recipe_nukeit_memory():
    """NukeIt research: stats, topic backlog (DO NOT PITCH) and the long-form DO NOT SAY list in one file."""
    fact = read('channels/nukeit/research/longform_topic_research_and_factcheck_2026-10-20.md')
    out = [f'# NukeIt channel memory snapshot ({today})', '',
           'A copy of the living repo files this skill reads before any topic or research work, so the skill works without the repo. '
           'When the repo is open, the live files win: `docs/STATS.md`, `channels/nukeit/research/longform_topic_backlog.md`, '
           '`channels/nukeit/research/longform_topic_research_and_factcheck_2026-10-20.md`. Every past video (titles, dates, views) is in `per_video_research.md`.',
           '', '## Part 1. Channel stats (docs/STATS.md)', '', demote(demote(read('docs/STATS.md'))),
           '', '## Part 2. Topic backlog: picked, backups, reserves, dropped, DO NOT PITCH', '', demote(demote(read('channels/nukeit/research/longform_topic_backlog.md'))),
           '', '## Part 3. DO NOT SAY (from the long-form fact log, 20 Oct 2026)', '', demote(section(fact, '## DO NOT SAY (failed, unverified or shaky claims)'))]
    open(os.path.join(S, 'nukeit-research', 'references', 'channel_memory_snapshot.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')


RECIPES = {'nukeit_memory': recipe_nukeit_memory}

for ch in REG['channels']:
    r, sc = ch['research'], ch['script']
    for sk in (r, sc):
        if not os.path.isdir(os.path.join(S, sk)):
            raise SystemExit(f'Registered skill folder missing: .claude/skills/{sk} (run tools/new_channel_skills.py first)')
    # 0. channel-neutral tools
    for f in REG['kit']['research']:
        os.makedirs(os.path.join(S, r, 'scripts'), exist_ok=True)
        shutil.copy(os.path.join(KIT, f), os.path.join(S, r, 'scripts', f))
    for f in REG['kit']['research_refs']:
        shutil.copy(os.path.join(KIT, f), os.path.join(S, r, 'references', f))
    for f in REG['kit']['script']:
        os.makedirs(os.path.join(S, sc, 'scripts'), exist_ok=True)
        shutil.copy(os.path.join(KIT, f), os.path.join(S, sc, 'scripts', f))
    # 1. snapshots and copies
    for name in ch.get('snapshot_recipes', []):
        RECIPES[name]()
    for cf in ch.get('copy_files', []):
        src, dst = os.path.join(ROOT, cf['from']), os.path.join(S, cf['to'])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if dst.endswith('.md'):
            open(dst, 'w', encoding='utf-8').write(f'<!-- Snapshot {today} of {cf["from"]}. When the repo is open, use and update the live file. -->\n' + read(cf['from']))
        else:
            shutil.copy(src, dst)
    # 2. worked examples
    d = ch.get('example_dossier')
    if d and os.path.isdir(os.path.join(ROOT, d)):
        name = os.path.basename(d)
        # research_log.json travels with the example (kallaway test run, 10 Nov 2026): without it, make_brief.py on a
        # bundled hard-rule example prints a false 'No research clock' GAP and the example cannot show the clock.
        for kind, files in ((r, ['dossier.md', 'claims.jsonl', 'research_log.json', 'brief.json', 'brief.html']), (sc, ['claims.jsonl', 'research_log.json', 'brief.json', 'brief.html'])):
            dst = os.path.join(S, kind, 'references', 'examples', name)
            os.makedirs(dst, exist_ok=True)
            for f in files:
                if os.path.exists(os.path.join(ROOT, d, f)):
                    shutil.copy(os.path.join(ROOT, d, f), os.path.join(dst, f))
        for scp in ch.get('example_scripts', []):
            shutil.copy(os.path.join(ROOT, scp), os.path.join(S, sc, 'references', 'examples', os.path.basename(scp)))
    # 3. the brain inside both skills
    brain_dir = os.path.join(S, REG['brain'])
    brain = open(os.path.join(brain_dir, 'SKILL.md'), encoding='utf-8').read()
    body = brain.split('---', 2)[2] if brain.startswith('---') else brain
    for sk in (r, sc):
        dst = os.path.join(S, sk, 'references', 'brain')
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(os.path.join(brain_dir, 'references'), os.path.join(dst, 'references'))
        shutil.copytree(os.path.join(brain_dir, 'scripts'), os.path.join(dst, 'scripts'), ignore=shutil.ignore_patterns('__pycache__'))
        note = (f'<!-- Copy of .claude/skills/{REG["brain"]}/SKILL.md ({today}), bundled so this skill carries the brain. '
                'Paths like references/... and scripts/... are relative to this brain folder. The live brain skill wins when present. -->\n')
        open(os.path.join(dst, 'BRAIN.md'), 'w', encoding='utf-8').write(note + body.lstrip('\n'))
    # 4. pattern and story files for the research skill
    dst = os.path.join(S, r, 'references', 'from_script_skill')
    os.makedirs(dst, exist_ok=True)
    for f in ('script_patterns.md', 'storytelling_craft.md'):
        src = os.path.join(S, sc, 'references', f)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(dst, f))
    print(f'{ch["slug"]}: tools synced, snapshots, examples, brain and pattern files done')
print('build_snapshots done', today)

#!/usr/bin/env python3
"""Fill every channel skill with what it needs to work on its own (master round 5; registry-driven since 9 Nov 2026).

Reads channels/skills_registry.json, so a new channel needs only its registry entry (tools/new_channel_skills.py adds it).
For every registered channel it:
  0. syncs the channel-neutral tools from tools/skill_kit/ (research_guard.py, make_brief.py, brief_schema.md, check_script.py);
  1. runs the channel's snapshot recipes and file copies (living repo files the skill reads, so it works without the repo);
  2. copies the worked example (dossier, claim log, brief, passing scripts) into references/examples/;
  3. copies the brain into references/brain/ of both skills;
  4. copies the script skill's script_patterns.md and storytelling_craft.md into the research skill.
A channel's optional "extra_skills" (14 Nov 2026: nukeit-topic-finder) must exist; they get snapshot recipes only.
Re-run after any skill or tool change, then run build_zip.py.
"""
import os, shutil, json, datetime, csv, glob, re, statistics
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


def _newest(pattern):
    """Newest file for a glob under the repo, by the last date in its path (owner-proof: no typed folder paths)."""
    def key(p):
        dates = re.findall(r'\d{4}-\d{2}-\d{2}', p.replace(os.sep, '/'))
        return (dates[-1] if dates else '', p)
    hits = sorted(glob.glob(os.path.join(ROOT, pattern)), key=key)
    return hits[-1] if hits else None


def _cell(s):
    """Table-safe text: no pipes, no line breaks, no emojis, icons or invisible characters (house style)."""
    s = re.sub('[\U0001F000-\U0001FAFF☀-➿⬀-⯿️​-‏⁠﻿]', '', str(s or ''))
    s = re.sub(r'(\d)\s*[–—]\s*(\d)', r'\1 to \2', s)        # no em or en dashes (house style)
    s = re.sub(r'\s*[–—]\s*', ', ', s)
    return re.sub(r'\s+', ' ', s.replace('|', '/')).strip()


def recipe_nukeit_topic_memory():
    """nukeit-topic-finder: past_videos_snapshot.md (every long video and Short) and do_not_pitch.md (backlog sections 1 and 2,
    plus the DO NOT PITCH table of the newest topic-finder research report 01 when it exists). Sources are found by glob, so a
    newer dated strategy folder is picked up by itself."""
    refs = os.path.join(S, 'nukeit-topic-finder', 'references')
    os.makedirs(refs, exist_ok=True)
    lfx = _newest('Strategy/nukeit/*/data/nukeit_diagnosis/longform_exact_*.csv')
    sht = _newest('Strategy/nukeit/*/data/nukeit_diagnosis/shorts_timeline_*.csv')
    if not lfx or not sht:
        raise SystemExit('nukeit_topic_memory: no longform_exact_*.csv or shorts_timeline_*.csv under Strategy/nukeit/*/data/nukeit_diagnosis/')

    def rel(p):
        return os.path.relpath(p, ROOT).replace(os.sep, '/')
    longs = list(csv.DictReader(open(lfx, encoding='utf-8')))
    shorts = list(csv.DictReader(open(sht, encoding='utf-8')))
    decode = _newest('Strategy/nukeit/*/data/nukeit_longform_decode_*.csv')
    lroute = {r['id']: r for r in csv.DictReader(open(decode, encoding='utf-8'))} if decode else {}
    codes = _newest('Strategy/nukeit/*/data/nukeit_shorts_codes_*.tsv')
    stheme = {r['id']: r for r in csv.DictReader(open(codes, encoding='utf-8'), delimiter='\t')} if codes else {}
    sj_path = os.path.join(ROOT, 'channels', 'nukeit', 'data', 'shorts.json')
    have = {r['id'] for r in shorts}
    extra = [x for x in (json.load(open(sj_path, encoding='utf-8')) if os.path.exists(sj_path) else []) if x.get('id') not in have]
    views = [int(r['views']) for r in longs if r.get('views')]
    med = statistics.median(views) if views else None
    out = [f'# NukeIt past videos snapshot ({today})', '',
           '<!-- GENERATED by docs/skill_build_log/master_v2/build_snapshots.py (recipe nukeit_topic_memory). Do not edit by hand; rebuild instead. -->', '',
           'Every NukeIt long video and Short, for the repeat check (Step 1, `fit.repeat_of`), sequels and our usual views. '
           'When the repo is open, the live files win.', '',
           f'- Long videos: `{rel(lfx)}`' + (f'; route from `{rel(decode)}`' if decode else ''),
           f'- Shorts: `{rel(sht)}`' + (f'; themes from `{rel(codes)}` (hand-coded by research agent 1)' if codes else '')
           + ('; plus `channels/nukeit/data/shorts.json` for Shorts missing from the timeline' if extra else ''),
           '- Views are as counted on the date in each file name. "~" marks an estimated date or rounded views. Emojis are left out of titles.', '',
           f'## Long videos ({len(longs)}), newest first' + (f'; our median {med:,.0f} views' if med else ''), '',
           '| Date | Title | Views | x median | Topic type | Route | id |', '|---|---|---|---|---|---|---|']
    for r in sorted(longs, key=lambda r: r['upload_date'], reverse=True):
        x = f"{int(r['views']) / med:.1f}" if med else ''
        out.append(f"| {r['upload_date']} | {_cell(r['title_today'])} | {int(r['views']):,} | {x} | {_cell(r.get('topic_type'))} | "
                   f"{_cell(lroute.get(r['id'], {}).get('route'))} | {r['id']} |")
    out += ['', f'## Shorts ({len(shorts) + len(extra)}), newest first', '',
            '| Date | Title | Views | Promo of | Theme | id |', '|---|---|---|---|---|---|']
    for r in sorted(shorts, key=lambda r: r['date'], reverse=True):
        dt = r['date'] if r.get('date_is_exact') == 'yes' else f"~{r['date']}"
        v = f"{int(float(r['views'])):,}" + ('' if r.get('views_exact') == 'yes' else ' ~')
        out.append(f"| {dt} | {_cell(r['title'])} | {v} | {_cell(r.get('promo_of_longform'))} | "
                   f"{_cell(stheme.get(r['id'], {}).get('theme'))} | {r['id']} |")
    for x in extra:
        out.append(f"| unknown | {_cell(x.get('title'))} | {int(x.get('views') or 0):,} ~ |  |  | {x.get('id')} |")
    open(os.path.join(refs, 'past_videos_snapshot.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')

    backlog = read('channels/nukeit/research/longform_topic_backlog.md')
    dnp = [f'# NukeIt DO NOT PITCH and topic backlog snapshot ({today})', '',
           '<!-- GENERATED by docs/skill_build_log/master_v2/build_snapshots.py (recipe nukeit_topic_memory). Do not edit by hand; rebuild instead. -->', '',
           'Topics already picked, kept as backups or reserves, dropped, or never to pitch. Check every idea against this list at Step 1. '
           'When the repo is open, the live file wins: `channels/nukeit/research/longform_topic_backlog.md`.', '',
           '## Part 1. Long-form picked (backlog section 1)', '',
           demote(demote(section(backlog, '## 1. Long-form: picked (final brief)'))), '',
           '## Part 2. Backups, reserves, dropped and DO NOT PITCH (backlog section 2)', '',
           demote(demote(section(backlog, '## 2. Long-form: backups, reserves, dropped and do-not-pitch')))]
    r01 = _newest('Strategy/nukeit/*_topic-finder-research/research/01_our_videos.md')
    if r01:
        part = section(open(r01, encoding='utf-8').read(), '## 5. DO NOT PITCH (with reasons)')
        part = '\n'.join(l for l in part.split('\n') if l.strip() != '---').strip()
        dnp += ['', f'## Part 3. DO NOT PITCH from our own videos (`{rel(r01)}`, section 5)', '', demote(demote(part))]
    open(os.path.join(refs, 'do_not_pitch.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(dnp).rstrip('\n') + '\n')


RECIPES = {'nukeit_memory': recipe_nukeit_memory, 'nukeit_topic_memory': recipe_nukeit_topic_memory}

for ch in REG['channels']:
    r, sc = ch['research'], ch['script']
    for sk in (r, sc):
        if not os.path.isdir(os.path.join(S, sk)):
            raise SystemExit(f'Registered skill folder missing: .claude/skills/{sk} (run tools/new_channel_skills.py first)')
    # extra skills of a channel (14 Nov 2026: nukeit-topic-finder). They get snapshot recipes only; steps 0, 2, 3 and 4 stay
    # research and script only.
    for sk in ch.get('extra_skills', []):
        if not os.path.isdir(os.path.join(S, sk)):
            raise SystemExit(f'Registered skill folder missing: .claude/skills/{sk}')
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

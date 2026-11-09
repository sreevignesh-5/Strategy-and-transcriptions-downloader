#!/usr/bin/env python3
"""Start the skills for a new channel (step 6 of docs/NEW_CHANNEL_PIPELINE.md).

usage:
  python3 tools/new_channel_skills.py <slug> --name "Channel Name" --folder channels/<folder>
          --wpm-longform 160 [--wpm-reel 140 --reel-words 100 130 --reel-median 110] [--accent "#7c3aed"]
          [--longform-median-words 1500]

It creates, without touching any existing channel:
  - channels/<folder>/ from channels/_template/ (if missing);
  - .claude/skills/<slug>-research/ and .claude/skills/<slug>-script/ with SKILL.md started from the brain's skeletons,
    the channel-neutral tools from tools/skill_kit/, and references/channel_profile.json with the measured numbers;
  - an entry in channels/skills_registry.json, so build_snapshots.py and build_zip.py include the channel.
The decode content (patterns, story craft, source atlas, error catalogue, hooks, phrases...) is then written by the
channel-strategy-brain process. The SKILL.md files say "UNDER CONSTRUCTION" until the brain's gates pass.
The measured numbers come from the brain's baseline: spoken words only (timestamp marks removed).
"""
import argparse, json, os, re, shutil, sys

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
S = os.path.join(ROOT, '.claude', 'skills')
KIT = os.path.join(ROOT, 'tools', 'skill_kit')
TPL = os.path.join(S, 'channel-strategy-brain', 'references', 'templates')
REGP = os.path.join(ROOT, 'channels', 'skills_registry.json')


def skeleton(kind, slug, name):
    body = open(os.path.join(TPL, f'{kind}_SKILL_skeleton.md'), encoding='utf-8').read()
    body = body.split('---', 2)[2] if body.startswith('---') else body
    desc = (f'UNDER CONSTRUCTION: {"research" if kind == "research" else "script"} skill for {name}, being built by the '
            f'channel-strategy-brain decode. Do not use until its SKILL.md says it is finished.')
    head = f'---\nname: {slug}-{kind}\ndescription: {desc}\n---\n\n'
    return head + f'> **UNDER CONSTRUCTION.** Fill every <...> from the decode (docs/NEW_CHANNEL_PIPELINE.md), then replace the description.\n\n' + body.lstrip('\n')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('slug', help='short lowercase id, letters and digits only, e.g. financeboosan')
    p.add_argument('--name', required=True)
    p.add_argument('--folder', required=True, help='channels/<folder>')
    p.add_argument('--wpm-longform', type=int, required=True, help='measured spoken words a minute (long-form)')
    p.add_argument('--wpm-reel', type=int, default=None)
    p.add_argument('--reel-words', type=int, nargs=2, default=None)
    p.add_argument('--reel-median', type=int, default=None)
    p.add_argument('--longform-median-words', type=int, default=None)
    p.add_argument('--accent', default='#334155')
    a = p.parse_args()
    if not re.fullmatch(r'[a-z][a-z0-9]{1,30}', a.slug):
        sys.exit('slug: lowercase letters and digits only, starting with a letter (e.g. financeboosan)')
    reg = json.load(open(REGP, encoding='utf-8'))
    if any(c['slug'] == a.slug for c in reg['channels']):
        sys.exit(f'{a.slug} is already registered in channels/skills_registry.json')
    folder = os.path.join(ROOT, a.folder)
    if not os.path.isdir(folder):
        shutil.copytree(os.path.join(ROOT, 'channels', '_template'), folder)
        print(f'created {a.folder}/ from channels/_template/')
    for kind in ('research', 'script'):
        d = os.path.join(S, f'{a.slug}-{kind}')
        if os.path.exists(d):
            sys.exit(f'{d} already exists: stop, nothing overwritten')
        os.makedirs(os.path.join(d, 'references'))
        os.makedirs(os.path.join(d, 'scripts'))
        open(os.path.join(d, 'SKILL.md'), 'w', encoding='utf-8').write(skeleton(kind, a.slug, a.name))
    for f in ('research_guard.py', 'make_brief.py'):
        shutil.copy(os.path.join(KIT, f), os.path.join(S, f'{a.slug}-research', 'scripts', f))
    shutil.copy(os.path.join(KIT, 'brief_schema.md'), os.path.join(S, f'{a.slug}-research', 'references', 'brief_schema.md'))
    shutil.copy(os.path.join(KIT, 'check_script.py'), os.path.join(S, f'{a.slug}-script', 'scripts', 'check_script.py'))
    prof = {'channel': a.slug, 'name': a.name, 'wpm_longform': a.wpm_longform, 'accent': a.accent,
            'note': 'Measured on spoken words only (timestamp marks removed) in the brain baseline.'}
    if a.wpm_reel:
        prof['wpm_reel'] = a.wpm_reel
    if a.reel_words:
        prof['reel_words'] = a.reel_words
    if a.reel_median:
        prof['reel_median_words'] = a.reel_median
    if a.longform_median_words:
        prof['longform_median_words'] = a.longform_median_words
    json.dump(prof, open(os.path.join(S, f'{a.slug}-script', 'references', 'channel_profile.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    reg['channels'].append({'slug': a.slug, 'name': a.name, 'folder': a.folder, 'research': f'{a.slug}-research', 'script': f'{a.slug}-script',
                            'mission_page': f'{a.folder}/playbook/{a.slug}_mission_page.html', 'example_dossier': None, 'example_tag': a.slug,
                            'example_scripts': [], 'snapshot_recipes': [], 'copy_files': []})
    json.dump(reg, open(REGP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'Created .claude/skills/{a.slug}-research/ and {a.slug}-script/ and registered {a.slug}.')
    print('Next: the brain decode fills the skills (docs/NEW_CHANNEL_PIPELINE.md steps 7 to 10), then set example_dossier and '
          'example_scripts in channels/skills_registry.json and run build_snapshots.py and build_zip.py.')


if __name__ == '__main__':
    main()

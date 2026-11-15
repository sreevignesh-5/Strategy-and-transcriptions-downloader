"""Prototype of the skill validator the build should run before zipping (read-only on the skill folders).

Checks, from the official rules (Agent Skills spec, anthropics/skills quick_validate.py, Claude Code docs):
  - frontmatter keys: only name, description, license, compatibility, metadata, allowed-tools (claude.ai upload rejects others)
  - name: a-z 0-9 hyphen, no leading/trailing/double hyphen, <= 64, equals the folder name, no 'anthropic'/'claude'
  - description: 1 to 1,024 characters, no '<' or '>'; WARN over 200 (Help Center article says 200)
  - compatibility <= 500
  - SKILL.md body < 500 lines (WARN)
  - every .py under the skill parses as Python 3.11 (the API sandbox runs 3.11) and imports only the standard library
    (or a name in --allow), so it runs in a no-network sandbox
  - no backslash paths in SKILL.md
usage: python validate_skill_prototype.py <skills dir> [--allow numpy,pandas]
"""
import ast
import os
import re
import sys

ALLOWED_KEYS = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
STDLIB = set(sys.stdlib_module_names)


def frontmatter(text):
    if not text.startswith('---'):
        return None, text
    end = text.find('\n---', 3)
    if end < 0:
        return None, text
    return text[3:end].strip('\n'), text[end + 4:]


def parse_simple_yaml(fm):
    """Top-level keys only; values may be plain, quoted, or folded (>, |) blocks."""
    keys, cur, buf, out = [], None, [], {}
    for line in fm.split('\n'):
        m = re.match(r'^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$', line)
        if m and not line.startswith(' '):
            if cur:
                out[cur] = ' '.join(buf).strip()
            cur, buf = m.group(1), [m.group(2)]
            keys.append(cur)
        elif cur:
            buf.append(line.strip())
    if cur:
        out[cur] = ' '.join(buf).strip()
    for k, v in out.items():
        if v[:1] in ('>', '|'):
            v = v[1:].lstrip('-+ ').strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
            v = v[1:-1]
        out[k] = v
    return keys, out


def check_skill(path, allow):
    errs, warns = [], []
    folder = os.path.basename(path.rstrip('/\\'))
    text = open(os.path.join(path, 'SKILL.md'), encoding='utf-8').read()
    fm, body = frontmatter(text)
    if fm is None:
        return [f'{folder}: no frontmatter'], []
    keys, vals = parse_simple_yaml(fm)
    bad = [k for k in keys if k not in ALLOWED_KEYS]
    if bad:
        errs.append(f'unexpected frontmatter keys {bad} (claude.ai upload fails)')
    name, desc = vals.get('name', ''), vals.get('description', '')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) or len(name) > 64:
        errs.append(f'bad name {name!r}')
    if name != folder:
        errs.append(f'name {name!r} != folder {folder!r}')
    if 'anthropic' in name or 'claude' in name:
        errs.append('reserved word in name')
    if not desc or len(desc) > 1024:
        errs.append(f'description length {len(desc)} (must be 1 to 1,024)')
    elif len(desc) > 200:
        warns.append(f'description {len(desc)} chars (> 200 in one Help Center article; key triggers should sit in the first 200)')
    if '<' in desc or '>' in desc:
        errs.append('description contains < or >')
    if len(vals.get('compatibility', '')) > 500:
        errs.append('compatibility over 500 chars')
    nlines = len(body.strip('\n').split('\n'))
    if nlines >= 500:
        warns.append(f'SKILL.md body {nlines} lines (keep under 500)')
    if re.search(r'(scripts|references|assets)\\', body):
        errs.append('backslash path in SKILL.md')
    for dp, _, fns in os.walk(path):
        for f in fns:
            if not f.endswith('.py'):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, path).replace(os.sep, '/')
            src = open(p, encoding='utf-8').read()
            try:
                tree = ast.parse(src, feature_version=(3, 11))
            except SyntaxError as e:
                errs.append(f'{rel}: not Python 3.11 syntax ({e.msg}, line {e.lineno})')
                continue
            local = {os.path.splitext(x)[0] for x in os.listdir(dp)}
            mods = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    mods |= {a.name.split('.')[0] for a in node.names}
                elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                    mods.add(node.module.split('.')[0])
            third = sorted(m for m in mods if m not in STDLIB and m not in local and m not in allow)
            if third:
                warns.append(f'{rel}: third-party imports {third} (guard with try/except or keep out of the offline path)')
    return errs, warns


def main():
    root = sys.argv[1]
    allow = set()
    if '--allow' in sys.argv:
        allow = set(sys.argv[sys.argv.index('--allow') + 1].split(','))
    total_err = 0
    for d in sorted(os.listdir(root)):
        p = os.path.join(root, d)
        if not os.path.isfile(os.path.join(p, 'SKILL.md')):
            continue
        errs, warns = check_skill(p, allow)
        total_err += len(errs)
        print(f'{d}: {"OK" if not errs else "FAIL"}')
        for e in errs:
            print('   ERROR', e)
        for w in warns:
            print('   warn ', w)
    sys.exit(1 if total_err else 0)


if __name__ == '__main__':
    main()

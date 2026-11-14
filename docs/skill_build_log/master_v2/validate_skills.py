#!/usr/bin/env python3
"""Check every skill folder against the upload rules before build_zip.py zips it (added 14 Nov 2026).

Rules (Agent Skills spec, anthropics/skills quick_validate.py, Claude Code and claude.ai docs; see
Strategy/nukeit/2026-11-14_topic-finder-research/research/05_packaging.md section 1):
  errors (a claude.ai upload would fail, or a script cannot run in the Python 3.11 sandbox)
    - SKILL.md has frontmatter, and only these keys: name, description, license, compatibility, metadata, allowed-tools
    - name: a to z, 0 to 9 and single hyphens, 64 characters or less, equal to the folder name, no "anthropic" or "claude"
    - description: 1 to 1,024 characters, no < or >
    - compatibility: 500 characters or less
    - no backslash paths (scripts\\, references\\, assets\\) in SKILL.md
    - every .py parses as Python 3.11 (ast feature_version) and has no f-string that only Python 3.12+ reads
  warnings
    - description over 200 characters (one Help Center article says 200; key words belong in the first 200)
    - SKILL.md body of 500 lines or more
    - a third-party import that is not inside a try block (it would crash in a sandbox without that package)
    - a skill folder over 30 MB (the API upload limit)

usage: python3 docs/skill_build_log/master_v2/validate_skills.py [--strict] [--skills-dir DIR] [skill ...]
With no skill names it checks every folder with a SKILL.md. Exit code 1 only with --strict and at least one error.
Standard library only (PyYAML is used for one extra check when it is installed).
"""
import ast
import io
import os
import re
import sys
import tokenize

ALLOWED_KEYS = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
STDLIB = set(getattr(sys, 'stdlib_module_names', ()))
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))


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
        if m and not line.startswith((' ', '\t')):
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


def py312_fstrings(src):
    """f-strings that only Python 3.12+ parses (PEP 701). Needs Python 3.12+ to run; returns None on older Pythons."""
    if not hasattr(tokenize, 'FSTRING_START'):
        return None
    bad, stack = [], []
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.FSTRING_START:
            stack.append([tok.string.lstrip('rRfFbB'), 0])
        elif tok.type == tokenize.FSTRING_END and stack:
            stack.pop()
        elif stack:
            q, depth = stack[-1]
            if tok.type == tokenize.OP and tok.string == '{':
                stack[-1][1] += 1
            elif tok.type == tokenize.OP and tok.string == '}':
                stack[-1][1] -= 1
            elif depth > 0 and tok.type == tokenize.STRING:
                if tok.string.lstrip('rRbBuU').startswith(q[0]):
                    bad.append((tok.start[0], 'inner string reuses the outer quote'))
                if '\\' in tok.string:
                    bad.append((tok.start[0], 'backslash inside a replacement field'))
    return bad


def unguarded_imports(tree):
    """Top names imported outside any try block (relative imports skipped)."""
    out = set()

    def walk(node, guarded):
        for child in ast.iter_child_nodes(node):
            g = guarded or isinstance(child, ast.Try) or (hasattr(ast, 'TryStar') and isinstance(child, ast.TryStar))
            if isinstance(child, ast.Import) and not guarded:
                out.update(a.name.split('.')[0] for a in child.names)
            elif isinstance(child, ast.ImportFrom) and not guarded and child.module and child.level == 0:
                out.add(child.module.split('.')[0])
            walk(child, g)
    walk(tree, False)
    return out


def check_skill(path):
    errs, warns = [], []
    folder = os.path.basename(os.path.normpath(path))
    sk = os.path.join(path, 'SKILL.md')
    if not os.path.isfile(sk):
        return [f'no SKILL.md in {folder}'], []
    text = open(sk, encoding='utf-8').read()
    fm, body = frontmatter(text)
    if fm is None:
        return ['SKILL.md has no frontmatter (--- ... ---)'], []
    keys, vals = parse_simple_yaml(fm)
    bad = [k for k in keys if k not in ALLOWED_KEYS]
    if bad:
        errs.append(f'frontmatter keys {bad} are not allowed (claude.ai upload accepts only {sorted(ALLOWED_KEYS)})')
    name, desc = vals.get('name', ''), vals.get('description', '')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) or len(name) > 64:
        errs.append(f'name {name!r}: use a to z, 0 to 9 and single hyphens, 64 characters or less')
    if name != folder:
        errs.append(f'name {name!r} is not the folder name {folder!r}')
    if 'anthropic' in name or 'claude' in name:
        errs.append('name holds a reserved word (anthropic or claude)')
    if not desc or len(desc) > 1024:
        errs.append(f'description is {len(desc)} characters (must be 1 to 1,024)')
    elif len(desc) > 200:
        warns.append(f'description is {len(desc)} characters (over 200: keep the key trigger words in the first 200)')
    if '<' in desc or '>' in desc:
        errs.append('description holds < or >')
    if len(vals.get('compatibility', '')) > 500:
        errs.append(f'compatibility is {len(vals["compatibility"])} characters (500 or less)')
    try:
        import yaml  # optional: a real YAML parse catches what the simple parser cannot
        y = yaml.safe_load(fm)
        if not isinstance(y, dict) or y.get('name') != name:
            errs.append('frontmatter does not parse as YAML the same way (check quotes and colons)')
        elif isinstance(y.get('description'), str) and y['description'] != desc:
            warns.append('YAML reads the description differently from the simple parser (check quotes)')
    except ImportError:
        pass
    except Exception as e:
        errs.append(f'frontmatter is not valid YAML ({e.__class__.__name__})')
    nlines = len(body.strip('\n').split('\n'))
    if nlines >= 500:
        warns.append(f'SKILL.md body has {nlines} lines (keep it under 500)')
    if re.search(r'(scripts|references|assets)\\', body):
        errs.append('SKILL.md has a backslash path; use forward slashes')
    size = 0
    for dp, dns, fns in os.walk(path):
        dns[:] = [d for d in dns if d != '__pycache__']
        local = {os.path.splitext(x)[0] for x in fns + dns}
        for f in fns:
            p = os.path.join(dp, f)
            size += os.path.getsize(p)
            if not f.endswith('.py'):
                continue
            rel = os.path.relpath(p, path).replace(os.sep, '/')
            src = open(p, encoding='utf-8').read()
            try:
                tree = ast.parse(src, feature_version=(3, 11))
            except SyntaxError as e:
                errs.append(f'{rel}: not Python 3.11 syntax ({e.msg}, line {e.lineno})')
                continue
            fs = py312_fstrings(src)
            for line, why in fs or []:
                errs.append(f'{rel}:{line}: {why} (Python 3.12+ only)')
            third = sorted(m for m in unguarded_imports(tree) if STDLIB and m not in STDLIB and m not in local)
            if third:
                warns.append(f'{rel}: third-party imports outside a try block {third}')
    if size > 30 * 1024 * 1024:
        warns.append(f'skill folder is {size / 1e6:.1f} MB (the API upload limit is 30 MB)')
    if py312_fstrings('') is None:
        warns.append('this Python is older than 3.12, so the 3.12-only f-string check was skipped')
    return errs, warns


def report(skills_dir, names=None):
    """Print every problem; return the number of errors."""
    if not names:
        names = sorted(d for d in os.listdir(skills_dir) if os.path.isfile(os.path.join(skills_dir, d, 'SKILL.md')))
    total = 0
    for n in names:
        errs, warns = check_skill(os.path.join(skills_dir, n))
        total += len(errs)
        print(f'validate {n}: {"OK" if not errs else "FAIL"}' + (f' ({len(warns)} warning(s))' if warns else ''))
        for e in errs:
            print('   ERROR ' + e)
        for w in warns:
            print('   warn  ' + w)
    print(f'validate_skills: {len(names)} skill(s), {total} error(s)')
    return total


def main(argv):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    skills_dir = os.path.join(ROOT, '.claude', 'skills')
    if '--skills-dir' in argv:
        skills_dir = argv[argv.index('--skills-dir') + 1]
    names = [a for i, a in enumerate(argv) if not a.startswith('--') and (i == 0 or argv[i - 1] != '--skills-dir')]
    n = report(skills_dir, names or None)
    return 1 if (n and '--strict' in argv) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

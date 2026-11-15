import zipfile, re, sys
from pathlib import Path
z = zipfile.ZipFile(sys.argv[1]); S = Path(sys.argv[2])
names = [n for n in z.namelist() if not n.endswith('/')]
print('files', len(names), 'entries', len(z.namelist()))
print('tops', {n.split('/')[0] for n in z.namelist()})
print('brief in', any(n.endswith('scripts/brief.py') for n in names))
sk = z.read([n for n in names if n.endswith('/SKILL.md') and n.count('/')==1][0]).decode()
print('version', re.search(r'version: "([^"]+)"', sk).group(1))
emo = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]')
bad = []
for n in names:
    b = z.read(n); low = b.lower()
    for w in (b'sreev', b'appdata'):
        if w in low: bad.append((n, w))
    em = re.findall(rb'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z.]{2,}', b)
    if em: bad.append((n, 'email?', em[:3]))
    if n.endswith('.md'):
        t = b.decode('utf-8')
        if '\u2013' in t or '\u2014' in t: bad.append((n, 'dash'))
        if emo.search(t): bad.append((n, 'emoji', emo.findall(t)[:3]))
    rel = n.split('/', 1)[1]; p = S / rel
    if not p.is_file(): bad.append((n, 'not in repo'))
    elif p.read_bytes().replace(b'\r\n', b'\n') != b.replace(b'\r\n', b'\n'): bad.append((n, 'differs from repo'))
print('problems', bad)
repo_files = {p.relative_to(S).as_posix() for p in S.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
print('in repo not zip', sorted(repo_files - {n.split('/', 1)[1] for n in names}))

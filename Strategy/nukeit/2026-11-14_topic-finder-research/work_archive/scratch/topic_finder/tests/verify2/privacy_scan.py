"""Privacy and hygiene scan of the repo's new or changed files. usage: python privacy_scan.py <repo> <list file> <owner>"""
import io
import os
import re
import sys
import zipfile

repo, listfile, owner = sys.argv[1], sys.argv[2], sys.argv[3]
files = [l.strip().strip('"') for l in open(listfile, encoding='utf-8') if l.strip()]
user = os.path.basename(os.path.expanduser('~'))
pats = {
    'user_folder': re.compile(re.escape(user), re.I),
    'short_user': re.compile(r'<user>', re.I),
    'c_users': re.compile(r'[A-Za-z]:[\\/]+Users[\\/]', re.I),
    'appdata': re.compile(r'AppData', re.I),
    'home_unix': re.compile(r'/home/[a-z]|/Users/[a-z]'),
    'email': re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'),
    'owner': re.compile(re.escape(owner), re.I) if owner else None,
    'gh_token': re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}'),
    'apify_token': re.compile(r'apify_api_[A-Za-z0-9]{10,}'),
    'google_key': re.compile(r'AIza[0-9A-Za-z_-]{30,}'),
    'openai_like': re.compile(r'sk-[A-Za-z0-9_-]{20,}'),
    'bearer': re.compile(r'Bearer\s+[A-Za-z0-9._-]{20,}'),
    'key_assign': re.compile(r'(api[_-]?key|token|secret)\s*[:=]\s*["\'][A-Za-z0-9._-]{16,}["\']', re.I),
}
hits = {}
emails = {}


def scan(name, data):
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        text = data.decode('latin-1')
    for k, p in pats.items():
        if p is None:
            continue
        for m in p.finditer(text):
            if k == 'email':
                emails.setdefault(m.group(0).lower(), set()).add(name)
                continue
            ln = text[:m.start()].count('\n') + 1
            hits.setdefault(k, []).append(f'{name}:{ln}: ...{text[max(0, m.start()-40):m.end()+40]!r}')


big = []
for f in files:
    p = os.path.join(repo, f)
    if not os.path.isfile(p):
        continue
    sz = os.path.getsize(p)
    if sz > 50 * 1024 * 1024:
        big.append((f, sz))
    if f.endswith('.zip'):
        z = zipfile.ZipFile(p)
        for n in z.namelist():
            if n.endswith('/'):
                continue
            d = z.read(n)
            if n.endswith('.zip'):
                iz = zipfile.ZipFile(io.BytesIO(d))
                for m in iz.namelist():
                    if not m.endswith('/'):
                        scan(f'{f}!{n}!{m}', iz.read(m))
            else:
                scan(f'{f}!{n}', d)
        continue
    scan(f, open(p, 'rb').read())
print('files scanned', len(files), 'over 50 MB', big)
for k, v in hits.items():
    print(f'== {k}: {len(v)} hits')
    seen = set()
    for h in v:
        fn = h.split(':')[0]
        if fn in seen:
            continue
        seen.add(fn)
        print('  ', h[:260])
print('== emails (distinct):')
for e, fs in sorted(emails.items()):
    print('  ', e, len(fs), sorted(fs)[:3])

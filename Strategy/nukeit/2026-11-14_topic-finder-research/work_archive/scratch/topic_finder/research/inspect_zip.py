"""Inspect the per-skill claude.ai upload zips inside the repo's master zip (read-only)."""
import io
import sys
import zipfile

master = sys.argv[1]
z = zipfile.ZipFile(master)
names = z.namelist()
ups = [n for n in names if '/claude_ai_upload/' in n]
print(len(names), 'entries in master zip')
for u in ups:
    b = z.read(u)
    iz = zipfile.ZipFile(io.BytesIO(b))
    nl = iz.namelist()
    top = sorted({n.split('/')[0] for n in nl})
    back = any(chr(92) in n for n in nl)
    unz = sum(i.file_size for i in iz.infolist())
    skill_md = [n for n in nl if n.endswith('/SKILL.md')]
    print(f"{u.split('/')[-1]}: {len(b)/1e3:.0f} KB zipped, {unz/1e6:.2f} MB unzipped, {len(nl)} files, top={top}, backslash={back}, SKILL.md files={skill_md}")

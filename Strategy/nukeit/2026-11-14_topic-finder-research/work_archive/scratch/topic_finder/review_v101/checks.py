import sys, re, json, zipfile, hashlib
sys.dont_write_bytecode = True
R = "<repo>"
S = R + "/.claude/skills/nukeit-topic-finder"
Z = "<work folder>/upload_v101/nukeit-topic-finder.zip"
EMO = re.compile("[\u2013\u2014\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]")
for f in ["SKILL.md","references/plain_words.md","references/model_card.md","references/signal_recipes.md","scripts/score_topics.py","scripts/make_page.py","scripts/calibrate_scorer.py","scripts/selftest.py"]:
    t = open(f"{S}/{f}", encoding="utf-8").read()
    hits = [(i+1, l.strip()[:80]) for i,l in enumerate(t.splitlines()) if EMO.search(l)]
    print(f, "dash/emoji lines:", len(hits), hits[:3])
md = open(S+"/SKILL.md", encoding="utf-8").read()
fm = md.split("---")[1]
desc = re.search(r"^description: (.*)$", fm, re.M).group(1)
print("desc chars", len(desc), "name", re.search(r"^name: (.*)$", fm, re.M).group(1))
print("body lines", len(md.split("---",2)[2].splitlines()), "words", len(md.split()))
for k in ["<",">"]: print("angle in desc", k, k in desc)
# zip
z = zipfile.ZipFile(Z)
names = z.namelist()
print("zip files", len([n for n in names if not n.endswith('/')]), "entries", len(names))
print("tops", {n.split('/')[0] for n in names})
for need in ["nukeit-topic-finder/SKILL.md","nukeit-topic-finder/model/scorer_offsets.json"]:
    print(need, need in names)
print("pycache", [n for n in names if "__pycache__" in n or n.endswith(".pyc")])
bad = []
for n in names:
    if n.endswith('/'): continue
    b = z.read(n)
    try: s = b.decode("utf-8")
    except: s = b.decode("latin-1")
    for pat in [r"sreev", r"AppData", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", r"C:.Users"]:
        for m in re.finditer(pat, s, re.I):
            bad.append((n, m.group(0)))
print("private hits", bad[:20], len(bad))
# zip vs working tree
import os
diff = []
for n in names:
    if n.endswith('/'): continue
    p = S + "/" + n.split('/',1)[1]
    if not os.path.isfile(p): diff.append(("missing in tree", n)); continue
    a = z.read(n); b = open(p,'rb').read()
    if a != b and a.replace(b"\r\n", b"\n") != b.replace(b"\r\n", b"\n"): diff.append(("differs", n))
tree = []
for root, ds, fs in os.walk(S):
    for f in fs:
        rel = os.path.relpath(os.path.join(root,f), S).replace("\\","/")
        if "nukeit-topic-finder/"+rel not in names: tree.append(rel)
print("zip vs tree diffs", diff, "tree-only", tree)
zs = z.read("nukeit-topic-finder/SKILL.md").decode()
print("zip SKILL version", re.search(r'version: "([^"]+)"', zs).group(1))
# offsets equality
a = json.load(open(S+"/model/scorer_offsets.json", encoding="utf-8"))
b = json.load(open(R+"/channels/nukeit/research/topic_finder/scorer_offsets.json", encoding="utf-8"))
print("offsets equal (full json)", a == b, "offsets field equal", a.get("offsets")==b.get("offsets"))
print("bytes equal", open(S+"/model/scorer_offsets.json",'rb').read()==open(R+"/channels/nukeit/research/topic_finder/scorer_offsets.json",'rb').read())
print("zip offsets equal", json.loads(z.read("nukeit-topic-finder/model/scorer_offsets.json"))==b)
print({k:(v if k!='offsets' else '...') for k,v in a.items()})

import zipfile, re, json, sys
Z = "<work folder>/upload_v101/nukeit-topic-finder.zip"
z = zipfile.ZipFile(Z)
EMO = re.compile("[\u2013\u2014\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u2B00-\u2BFF\U0001F900-\U0001F9FF]")
for n in z.namelist():
    if n.endswith(".md"):
        s = z.read(n).decode("utf-8")
        h = [(i+1, l[:60]) for i, l in enumerate(s.splitlines()) if EMO.search(l)]
        print(("BAD " if h else "ok  "), n, h[:2])
ev = json.loads(z.read("nukeit-topic-finder/evals/evals.json"))
print("evals", len(ev["evals"]), [e["id"] for e in ev["evals"]][-3:])
s = z.read("nukeit-topic-finder/SKILL.md").decode()
print(re.search(r"^---\n(.*?)\n---", s, re.S).group(1)[:200])
print(sorted(n for n in z.namelist()))

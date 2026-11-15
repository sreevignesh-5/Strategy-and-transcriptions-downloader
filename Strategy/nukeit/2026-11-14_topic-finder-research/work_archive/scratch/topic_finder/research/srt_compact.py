import re, sys, pathlib
# Compact SRT files into "[mm:ss] text" lines, strip [cite: N] markers
for p in sys.argv[1:]:
    t = pathlib.Path(p).read_text(encoding="utf-8", errors="replace")
    blocks = re.split(r"\n\s*\n", t.strip())
    out = []
    for b in blocks:
        lines = b.strip().splitlines()
        if len(lines) < 2:
            continue
        ts = None
        txt = []
        for ln in lines:
            m = re.match(r"(\d\d):(\d\d):(\d\d),\d+\s*-->", ln)
            if m:
                ts = f"{int(m.group(1))*60+int(m.group(2))}:{m.group(3)}"
                continue
            if re.fullmatch(r"\d+", ln.strip()):
                continue
            txt.append(ln.strip())
        s = " ".join(txt)
        s = re.sub(r"\[cite:\s*[\d, ]+\]", "", s)
        out.append(f"[{ts}] {s}")
    print("=====", pathlib.Path(p).name)
    print("\n".join(out))

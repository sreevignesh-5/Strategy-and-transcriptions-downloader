import sys, ast, shutil, tempfile
from pathlib import Path
S = Path(sys.argv[1]); sys.path.insert(0, str(S/"scripts"))
import brief
src = (S/"scripts"/"brief.py").read_text(encoding="utf-8")
ast.parse(src, feature_version=(3,11)); print("ast 3.11 ok")
print("imports:", sorted({(n.names[0].name if isinstance(n, ast.Import) else n.module) for n in ast.walk(ast.parse(src)) if isinstance(n,(ast.Import,ast.ImportFrom))}))
tmp = Path(tempfile.mkdtemp(dir=sys.argv[2]))
shutil.copytree(S/"references", tmp/"references")
# 1 missing file
(tmp/"references"/"plain_words.md").unlink()
its = brief.items(tmp); print("missing ->", [t for n,t in its if t.startswith("(missing")])
# 2 file longer than limit, sections each under limit
big = "# Big\n\nintro\n" + "".join(f"## {i}. S\n" + ("x"*79+"\n")*100 for i in range(1,8))  # ~8000 per section, 56k
(tmp/"references"/"channel_card.md").write_text(big, encoding="utf-8")
parts = brief.pack(brief.items(tmp)); print("big file parts sizes:", [len(t) for _,t in parts], "max", max(len(t) for _,t in parts))
# 3 one section over the limit
huge = "# Huge\n\n## 1. One\n" + ("y"*99+"\n")*300  # 30k
(tmp/"references"/"peg_calendar.md").write_text(huge, encoding="utf-8")
parts = brief.pack(brief.items(tmp)); print("one huge section parts:", [len(t) for _,t in parts], "over:", [len(t) for _,t in parts if len(t)>brief.LIMIT])
# 4 piece exactly near limit: block header pushes over
pieces = [("a.md", "z"*24990)]
print("near-limit piece part size:", [len(t) for _,t in brief.pack(pieces)])
# 5 real printed sizes incl header/footer
import io, contextlib
for i in range(1,6):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): brief.main(["--part", str(i)])
    print("printed part", i, len(b.getvalue()))
b = io.StringIO()
with contextlib.redirect_stdout(b): rc = brief.main(["--part","-1"])
print("part -1 rc", rc, b.getvalue().strip())

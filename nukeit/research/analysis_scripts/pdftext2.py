import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
with open(sys.argv[2], "w", encoding="utf-8") as f:
    for i,p in enumerate(r.pages):
        f.write("=== page %d\n" % (i+1))
        f.write((p.extract_text() or "") + "\n")

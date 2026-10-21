import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
for i,p in enumerate(r.pages):
    print("=== page", i+1)
    print(p.extract_text())

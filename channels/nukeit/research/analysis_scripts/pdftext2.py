# pdftext2.py: one-off helper. Writes the text of every PDF page to a UTF-8 file (needs pypdf).
# Made the TNAU .txt files. Run: python -I channels/nukeit/research/analysis_scripts/pdftext2.py <file.pdf> <out.txt>
import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
with open(sys.argv[2], "w", encoding="utf-8") as f:
    for i,p in enumerate(r.pages):
        f.write("=== page %d\n" % (i+1))
        f.write((p.extract_text() or "") + "\n")

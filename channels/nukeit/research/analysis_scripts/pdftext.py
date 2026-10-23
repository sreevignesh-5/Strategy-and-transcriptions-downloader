# pdftext.py: one-off helper. Prints the text of every PDF page (needs pypdf).
# Run: python -I channels/nukeit/research/analysis_scripts/pdftext.py <file.pdf>
import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
for i,p in enumerate(r.pages):
    print("=== page", i+1)
    print(p.extract_text())

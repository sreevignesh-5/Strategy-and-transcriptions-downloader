# pdfmeta.py: one-off helper. Prints a PDF's metadata, such as its creation date (needs pypdf).
# Run: python -I channels/nukeit/research/analysis_scripts/pdfmeta.py <file.pdf>
import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
print(r.metadata)

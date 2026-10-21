import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
print(r.metadata)

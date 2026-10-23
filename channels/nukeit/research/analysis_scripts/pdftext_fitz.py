# pdftext_fitz.py: one-off helper. Prints PDF text page by page (needs PyMuPDF).
# Run: python -I channels/nukeit/research/analysis_scripts/pdftext_fitz.py <file.pdf>
import sys, fitz
doc = fitz.open(sys.argv[1])
print("PAGES", doc.page_count)
for i, p in enumerate(doc):
    t = p.get_text()
    print(f"--- page {i+1} ---")
    print(t)

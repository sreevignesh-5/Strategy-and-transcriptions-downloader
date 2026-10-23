# pdfx_extract.py: one-off helper. Writes PDF text to a file with '=== PAGE n ===' markers (needs PyMuPDF).
# Made the page-marked .txt files in source_documents/cinema_pvr_inox/.
# Run: python -I channels/nukeit/research/analysis_scripts/pdfx_extract.py <file.pdf> <out.txt>
import sys, fitz
doc = fitz.open(sys.argv[1])
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    for i, p in enumerate(doc):
        f.write(f"=== PAGE {i+1} ===\n")
        f.write(p.get_text())

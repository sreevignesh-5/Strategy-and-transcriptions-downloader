import sys, fitz
doc = fitz.open(sys.argv[1])
print("PAGES", doc.page_count)
for i, p in enumerate(doc):
    t = p.get_text()
    print(f"--- page {i+1} ---")
    print(t)

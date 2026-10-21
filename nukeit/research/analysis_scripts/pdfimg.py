import sys, fitz
doc = fitz.open(sys.argv[1], filetype="pdf")
print("PAGES", doc.page_count)
for i, p in enumerate(doc):
    pix = p.get_pixmap(dpi=110)
    out = f"{sys.argv[2]}_p{i+1}.png"
    pix.save(out)
    print(out)

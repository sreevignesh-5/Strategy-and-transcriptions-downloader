import io
p = r'C:\Users\SREEV_~1\AppData\Local\Temp\claude\C--Sree-New-folder-Code-New-folder\aa4d0edc-e2b1-4609-8e55-32f9036a307b\scratchpad\notes\batch_141-160.md'
s = io.open(p, encoding='utf-8').read()
R = [
("a current-event peg plus a nobody's covering the real angle contrarian gap", "a current-event peg plus a contrarian gap (other outlets miss the real angle)"),
("Lots of rhetorical you tell me guys questions. In simple words comes before every definition", "Lots of direct rhetorical questions to the viewer. A plain-language signpost comes before every definition"),
("Hook type: a current event plus I'll decode a dense document for you.", "Hook type: a current event plus a promise to decode a dense document."),
("A chart-reading tutorial (learn to read one graph, read all 10)", "A chart-reading tutorial (learn to read one graph and you can read all 10)"),
]
for a, b in R:
    if a not in s:
        print("MISSING", a[:50])
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)

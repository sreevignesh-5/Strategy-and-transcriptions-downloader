import io
p = r'C:\Users\SREEV_~1\AppData\Local\Temp\claude\C--Sree-New-folder-Code-New-folder\aa4d0edc-e2b1-4609-8e55-32f9036a307b\scratchpad\notes\batch_141-160.md'
s = io.open(p, encoding='utf-8').read()
for w in ["nobody's covering the real angle", "you decide", "you tell me guys", "In simple words",
          "forbearance", "I'll decode a dense document for you", "black paper", "Raju's",
          "learn to read one graph, read all 10", "illustrative", "wait and watch",
          "creates conflict and escapes", "though I disagree with the Modi government a lot…",
          "tell me in the comments", "we couldn't find 2023 data", "incongruent", "kamikaze",
          "cold start", "Godfather of the market"]:
    s = s.replace('"' + w + '"', w)
io.open(p, 'w', encoding='utf-8').write(s)

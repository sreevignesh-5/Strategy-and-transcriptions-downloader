import re, pathlib
B = pathlib.Path("<repo>/channels/nukeit/transcripts/longform_tanglish")
G = B / "Nuke by me transcripts"
files = {
    "IPL": (B / "twjVzCNhnME.txt", 357, 324475),
    "Pepsi family": (G / "gemini-code-1792500441604.txt", 328, 197818),
    "Who Runs India": (G / "gemini-code-1792501923456.txt", 412, 106863),
    "GTA 6": (B / "3WdBlJcdeSo.txt", 448, 58694),
    "Land": (G / "gemini-code-1792501277732.txt", 381, 21147),
    "Kinder Joy": (G / "gemini-code-1792500908138.txt", 341, 14906),
    "Banks": (B / "AWpD714clhI.txt", 488, 14326),
    "Gold": (G / "gemini-code-1792502090773.txt", 430, 14243),
    "Shrinkflation": (G / "gemini-code-1792500754582.txt", 268, 10520),
    "Jana Nayagan": (B / "0mmOUEluVG4.txt", 422, 8550),
    "NEET": (B / "7wi1If5Xz1g.txt", 286, 6244),
    "RTE": (B / "dll7jEI4cBA.txt", 351, 4384),
}
turn_pat = re.compile(r"\b(aana|aanaa|aanaal|but|twist|thiruppam|actually|ingadhaan|ingudhaan|inga thaan|inga dhaan|ingedhaan|seri|sari|next)\b", re.I)
viewer_pat = re.compile(r"\b(neenga|neengal|ungal|unga|ungaludaiya|namma|naama|nammudaiya|nambaloda|ungalukku|nammala|nammakitta)\b", re.I)
num_pat = re.compile(r"(₹?\d[\d,\.]*\s*(?:%|percentage|crore|crores|kodi|lakh|lakhs|latcha|billion|million|tonnes|tons|dollars|rupees|rooba)?)")
for k, (p, sec, views) in files.items():
    t = p.read_text(encoding="utf-8", errors="replace")
    if "-->" in t:  # srt
        lines = [l for l in t.splitlines() if l.strip() and not re.fullmatch(r"\d+", l.strip()) and "-->" not in l]
        text = " ".join(re.sub(r"\[cite:[^\]]*\]", "", l) for l in lines)
    else:
        text = " ".join(re.sub(r"^\[\d+:\d+\]\s*", "", l) for l in t.splitlines())
    text_clean = re.sub(r"\[(unclear|\?)\]", "", text)
    words = len(text_clean.split())
    nums = [m.group(0) for m in num_pat.finditer(text_clean) if re.search(r"\d", m.group(0))]
    turns = len(turn_pat.findall(text_clean))
    viewer = len(viewer_pat.findall(text_clean))
    print(f"{k:15s} views {views:>7} | {sec/60:4.1f} min | words {words:4d} | number tokens {len(nums):3d} ({len(nums)/(sec/60):4.1f}/min) | turn words {turns:3d} | viewer words {viewer:3d}")

import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/make_page.py"
patch(F, """STATUS_CLASS = {"pass": "ok", "weak": "weak", "fail": "bad", "skip": ""}""",
"""STATUS_CLASS = {"pass": "ok", "weak": "weak", "fail": "bad", "skip": ""}
# Words a 10-year-old would not know, with the plain swap (references/plain_words.md section 3). make_page.py warns when
# one sits on a card face (outside Details and Sources); Claude then rewrites that line in candidates.json.
JARGON = {"MCA": "company filings", "TIDCO": "the Tamil Nadu government's company", "TN": "Tamil Nadu",
          "TN's": "Tamil Nadu's", "NBFC": "loan company", "NBFCs": "loan companies", "AUC": "(keep it in Details)",
          "SPH": "snack spend per viewer", "ATP": "average ticket", "YoY": "on a year", "CAGR": "growth a year",
          "EBITDA": "profit before some costs", "filed numbers": "numbers from company reports",
          "floor": "(keep it in Details)", "baseline": "normal level"}""", "JARGON")
patch(F, """def style_problems(page):""", """def jargon_problems(page):
    \"\"\"Jargon on the card faces (Details boxes and the Sources list are allowed to be technical).\"\"\"
    face = re.sub(r"<details.*?</details>", " ", page, flags=re.S)
    face = re.sub(r'<section class="box sources">.*?</section>', " ", face, flags=re.S)
    face = html.unescape(re.sub(r"<[^>]+>", " ", face))
    out = []
    for w, swap in JARGON.items():
        if re.search(r"(?<![\w'])" + re.escape(w) + r"(?![\w'])", face):
            out.append(f"'{w}' on a card face (say: {swap})")
    return out


def style_problems(page):""", "jargon fn")
# Shorts line when Job A asked for Shorts and none passed
patch(F, """    if shorts:
        out.append('<section class="box"><h2>Shorts</h2><ol>' + "".join(short_line(by[t], i, C) for i, t in enumerate(shorts, 1))
                   + "</ol></section>")""", """    if shorts:
        out.append('<section class="box"><h2>Shorts</h2><ol>' + "".join(short_line(by[t], i, C) for i, t in enumerate(shorts, 1))
                   + "</ol></section>")
    elif (cards and scored.get("job") == "A" and scored.get("formats", "both") != "long"):
        out.append(f'<p class="meta">{clean(shorts_none_line(scored))}</p>')""", "shorts none")
patch(F, """def short_title(title):""", """def shorts_none_line(scored):
    \"\"\"Job A asked for Shorts too (the default) and none passed: say so in one line (review round 2).\"\"\"
    n, dropped = scored.get("shorts_checked", 0), scored.get("shorts_dropped", 0)
    if not n:
        return "Shorts: none today (no Short idea was checked in this run)."
    return f"Shorts: none today (the {_plural(n, 'Short idea')} we checked did not pass; see Also checked)."


def short_title(title):""", "shorts_none_line")
patch(F, """    probs = style_problems(page)
    if probs:
        print("ERROR: the page breaks the house style: " + "; ".join(probs))
        return 1""", """    probs = style_problems(page)
    if probs:
        print("ERROR: the page breaks the house style: " + "; ".join(probs))
        return 1
    for j in jargon_problems(page):
        print("WARN plain words: " + j + ". Rewrite that line in candidates.json and run score_topics.py again.")""",
      "jargon warn")

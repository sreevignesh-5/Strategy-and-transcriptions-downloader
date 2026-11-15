"""Deal-stage check v3 (after the 1.0.1 confirmation): value.stage is required on every idea; strict word checks on
ideas marked as a deal; only a printed check line (never a block) when an idea marked 'not a deal' looks like one."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
start = t.index("# Deal stage (claude.ai test, 15 Nov 2026")
end = t.index('LOG_COLUMNS = (["run_date"')
new = r'''# Deal stage (claude.ai test, 15 Nov 2026: "Now Owns Most of A2B" for a deal that was only agreed). Two reviews showed
# a word list cannot tell a deal idea from a normal one ("How Reels Took Over Tamil Cinema" was blocked, while an A2B
# idea whose peg said "to buy" got through). So every idea states value.stage, and the words are checked against it:
# - "not a deal": never blocked; a "check:" line is printed when the idea's words look like a deal;
# - a deal stage short of closed: finished-deal words are refused (all our lines, Careful too; the plain verbs only in
#   the headline lines); "talks" also refuses "is buying" and "will buy"; "proposed" refuses "new rule" and "now must";
# - "closed": Careful must cite a source id that exists ("The deal closed on <date> [S3]").
STAGES = ("not a deal", "talks", "announced", "agreed", "approved", "closed", "proposed", "in force")
DEAL_STAGES = ("talks", "announced", "agreed", "approved")
DONE_STRONG = re.compile(r"\bnow\s+(?:owns?|owned\s+by|controls?|holds?|runs?|belongs?\s+to|has\s+control|under)\b|"
                         r"\b(?:took|takes|taken)[\s-]*over\b|\b(?:has|have|had)\s+taken\s+(?:control|charge)\b|"
                         r"\btook\s+control\b|\bnew\s+owners?\b|\bcomplete[sd]?\s+(?:the\s+|its\s+|a\s+)?(?:\S+\s+)?"
                         r"(?:deal|buy|purchase|acquisition|takeover|sale)\b|\bsnaps?\s+up\b|"
                         r"\bvaang(?:it|iy|id|in)\w*|\bpudhu\s+owner\w*|\bippo\b[^.]{0,40}\bkaila\b", re.I)
# Plain verbs, checked only in the headline lines (a why line may say "families bought A2B sweets for 50 years").
DONE_BROAD = re.compile(r"\b(?:bought|acquired|acquires|buys|purchased|sold\s+to|owns|owned\s+by|controls)\b|"
                        r"\bholds\s+(?:most|a\s+majority|the\s+majority|majority|\d+(?:\.\d+)?\s*%)", re.I)
TALKS_WORDS = re.compile(r"\bis\s+buying\b|\bwill\s+(?:buy|acquire|sell|merge|raise|own)\b|\bagreed\s+to\b", re.I)
RULE_WORDS = re.compile(r"\bnew\s+(?:rule|law)\b|\bnow\s+must\b|\bmust\s+now\b", re.I)
# Words that suggest a deal, for the "check:" line on an idea marked "not a deal" (printed, never a block).
DEAL_HINT = re.compile(r"\b(?:to|agrees?\s+to|agreed\s+to|will)\s+(?:buy|acquire|take\s+over|take\s+control|sell|merge)\b|"
                       r"\bbuys\b|\bacquir\w+|\bpurchase[sd]?\b|\bsells?\s+(?:to|its|a|the|majority)\b|"
                       r"\bnew\s+owners?\b|\btakes?\s+over\b|\btake-?overs?\b|\bpicks?\s+up\s+\d+|\bmerg\w+|"
                       r"\bbuy-?outs?\b|\b(?:majority|controlling)\s+(?:stake|share|holding)\b|\bstakes?\s+(?:in|of)\b|"
                       r"\bdeal\s+(?:to|for|with)\b|\bsigns?\s+(?:a\s+)?deal\b|\bnot\s+(?:yet\s+)?closed\b", re.I)
CITE = re.compile(r"\[(S\d+)\]")


def _dct(x):
    return x if isinstance(x, dict) else {}


def _lines(pairs):
    out = []
    for where, x in pairs:
        if isinstance(x, list):
            out += [(f"{where}[{i}]", s) for i, s in enumerate(x) if isinstance(s, str) and s]
        elif isinstance(x, str) and x:
            out.append((where, x))
    return out


def stage_texts(c):
    """(headline lines, all of our own lines with Careful, lines that may show a deal) for one candidate. Evidence
    quotes are data, so they are not checked."""
    v, sc, fit, tim = _dct(c.get("value")), _dct(c.get("scope")), _dct(c.get("fit")), _dct(c.get("timing"))
    head = _lines([("title", c.get("title")), ("angle", c.get("angle")), ("value.curiosity_point", v.get("curiosity_point")),
                   ("value.why_it_works", v.get("why_it_works"))])
    rest = _lines([("value.viewer_gets", v.get("viewer_gets")), ("value.who_profits", v.get("who_profits")),
                   ("value.careful", v.get("careful")), ("scope.script_scope", sc.get("script_scope")),
                   ("fit.why", fit.get("why")), ("timing.daily_trigger", tim.get("daily_trigger")),
                   ("saturation.why", _dct(c.get("saturation")).get("why")),
                   ("demand.why", _dct(c.get("demand")).get("why"))]
                  + [(f"drivers.{d}.why", _dct(x).get("why")) for d, x in _dct(c.get("drivers")).items()]
                  + [(f"fit.five_questions.{q}.why", _dct(x).get("why"))
                     for q, x in _dct(fit.get("five_questions")).items()])
    hints = head + _lines([("timing.peg", tim.get("peg")), ("value.careful", v.get("careful")),
                           ("value.who_profits", v.get("who_profits")), ("fit.why", fit.get("why"))])
    return head, head + rest, hints


def _source_ids(doc):
    srcs = doc.get("sources") if isinstance(doc, dict) else None
    return {s.get("id") for s in srcs if isinstance(s, dict)} if isinstance(srcs, list) else set()


def stage_problems(doc):
    """value.stage on every idea, and our words match it (see the comment above STAGES)."""
    out = []
    cands = doc.get("candidates") if isinstance(doc, dict) else None
    ids = _source_ids(doc)
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        if not isinstance(c, dict):
            continue
        cid = c.get("id") if isinstance(c.get("id"), str) and c.get("id") else f"candidates[{i}]"
        v = _dct(c.get("value"))
        stage = v.get("stage")
        if stage not in STAGES:
            out.append(f"{cid}.value.stage " + ("is missing" if stage is None else f"is {stage!r}") + ": set it to "
                       "'not a deal' for most ideas; for an idea about buying, selling or merging a company or a stake, "
                       "to the stage the newest dated source gives ('talks', 'announced', 'agreed', 'approved', "
                       "'closed'); for a rule, 'proposed' or 'in force' (plain_words.md section 2b)")
            continue
        if stage in ("not a deal", "in force"):
            continue
        careful = v.get("careful") if isinstance(v.get("careful"), str) else ""
        if stage == "closed":
            if not any(x in ids for x in CITE.findall(careful)):
                out.append(f"{cid}.value.careful must cite a source from the sources list that says the deal closed "
                           "('The deal closed on <date> [S#]')")
            continue
        head, mine, _ = stage_texts(c)
        checks = []
        if stage in DEAL_STAGES:
            checks += [(DONE_STRONG, mine), (DONE_BROAD, head)]
        if stage == "talks":
            checks.append((TALKS_WORDS, mine))
        if stage == "proposed":
            checks.append((RULE_WORDS, mine))
        seen = set()
        for rx, lines in checks:
            for where, s in lines:
                m = rx.search(s)
                if m and (where, m.group(0).lower()) not in seen:
                    seen.add((where, m.group(0).lower()))
                    out.append(f"{cid}.{where}: says '{m.group(0)}', but value.stage is '{stage}'. Write it for that "
                               "stage: talks 'is in talks to buy'; agreed or approved 'is buying', 'agreed to buy', "
                               "'is taking control of'; a proposed rule 'plans a rule' (plain_words.md section 2b).")
    npg = _dct(doc.get("next_peg")) if isinstance(doc, dict) else {}
    name = npg.get("name") if isinstance(npg.get("name"), str) else ""
    m = DONE_STRONG.search(name)
    if m and DEAL_HINT.search(name):
        out.append(f"next_peg.name: says '{m.group(0)}' about a deal; say the stage the source gives (plain_words.md "
                   "section 2b)")
    return out


def stage_checks(doc):
    """Printed 'check:' lines, never a block: an idea marked 'not a deal' whose words look like a deal."""
    out = []
    cands = doc.get("candidates") if isinstance(doc, dict) else None
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        if not isinstance(c, dict) or _dct(c.get("value")).get("stage") != "not a deal":
            continue
        cid = c.get("id") if isinstance(c.get("id"), str) and c.get("id") else f"candidates[{i}]"
        _, _, hints = stage_texts(c)
        hit = next(((w, m.group(0)) for w, s in hints for m in [DEAL_HINT.search(s)] if m), None)
        if hit:
            out.append(f"check: {cid} is marked 'not a deal', but {hit[0]} says '{hit[1]}'. If the idea is about buying, "
                       "selling or merging a company or a stake, set value.stage to the source's stage and score again.")
    return out


'''
t = t[:start] + new + t[end:]
old_m = '''    errs = tm.validate_candidates(doc) + text_problems(doc) + stage_problems(doc)'''
assert t.count(old_m) == 1
t = t.replace(old_m, '''    errs = tm.validate_candidates(doc) + text_problems(doc) + stage_problems(doc) + cite_problems(doc)''')
old_print = '''    offsets = None
    if a.scorer_offsets:'''
assert t.count(old_print) == 1
t = t.replace(old_print, '''    for line in stage_checks(doc):
        print(line)
    offsets = None
    if a.scorer_offsets:''')
old_off = '''def offsets_cell(offsets):'''
assert t.count(old_off) == 1
t = t.replace(old_off, '''def cite_problems(doc):
    """Every inline [S#] in an idea names a source in the sources list (an unknown id vanished from the page without a
    word; review of 1.0.1, 15 Nov 2026)."""
    out = []
    ids = _source_ids(doc)
    cands = doc.get("candidates") if isinstance(doc, dict) else None

    def walk(x, where):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, f"{where}.{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, f"{where}[{i}]")
        elif isinstance(x, str):
            bad = sorted({s for s in CITE.findall(x) if s not in ids})
            if bad:
                out.append(f"{where}: cites {', '.join(bad)}, which is not in the sources list")
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        cid = c.get("id") if isinstance(c, dict) and isinstance(c.get("id"), str) and c.get("id") else f"candidates[{i}]"
        walk(c, cid)
    return out


def offsets_cell(offsets):''')
p.write_text(t, encoding="utf-8", newline="\n")
print("patched", p)

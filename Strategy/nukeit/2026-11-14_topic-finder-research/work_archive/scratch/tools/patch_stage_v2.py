"""Rewrite the deal-stage check in score_topics.py (v2, after the 1.0.1 review)."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
start = t.index("# Finished-deal words (claude.ai test")
end = t.index('LOG_COLUMNS = (["run_date"')
new = r'''# Deal stage (claude.ai test, 15 Nov 2026: "Now Owns Most of A2B" for a deal that was only agreed). The review of the
# first fix showed a check on every title blocks normal titles ("How Reels Took Over Tamil Cinema"), so the check runs
# only on a deal idea: one whose own words name a deal, or that sets value.stage. On a deal idea, finished-deal words
# need value.stage "closed" and a Careful line that cites the source.
STAGES = ("not a deal", "talks", "announced", "agreed", "approved", "closed", "proposed", "in force")
DEAL_WORDS = re.compile(r"\b(?:stake|deal|acquisitions?|acquir\w*|merg(?:er|ers|es|ed|ing)|buy-?out|take-?over|"
                        r"(?:majority|controlling)\s+(?:stake|share|holding)|"
                        r"(?:sells?|sold|selling)\s+(?:a\s+|its\s+|the\s+)?(?:majority|stake|control|company|brand)|"
                        r"agreed\s+to\s+(?:buy|pay|sell))\b", re.I)
# Finished-deal words, checked in every line of ours on a deal idea.
DONE_STRONG = re.compile(r"\bnow\s+(?:owns?|owned\s+by|controls?|holds?|runs?|belongs?\s+to|has\s+control)\b|"
                         r"\b(?:took|takes|taken)[\s-]*over\b|\b(?:has|have|had)\s+taken\s+(?:control|charge)\b|"
                         r"\bnew\s+owners?\b|\bcomplete[sd]?\s+(?:the\s+|its\s+|a\s+)?(?:\S+\s+)?"
                         r"(?:deal|buy|purchase|acquisition|takeover|sale)\b|"
                         r"\bvaang(?:it|iy|id|in)\w*|\bpudhu\s+owner\w*|\bippo\b[^.]{0,40}\bkaila\b", re.I)
# Plain past-tense deal words, checked only in the headline lines (a why line may say "families bought A2B sweets").
DONE_BROAD = re.compile(r"\b(?:bought|acquired|acquires|sold\s+to)\b", re.I)
CITE = re.compile(r"\[S\d+\]")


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
    """(headline lines, all of our own lines, lines that tell whether it is a deal) for one candidate. Evidence quotes
    are data and Careful is where the stage is stated, so neither is checked for finished-deal words."""
    v, sc, fit, tim = _dct(c.get("value")), _dct(c.get("scope")), _dct(c.get("fit")), _dct(c.get("timing"))
    head = _lines([("title", c.get("title")), ("angle", c.get("angle")), ("value.curiosity_point", v.get("curiosity_point")),
                   ("value.why_it_works", v.get("why_it_works"))])
    rest = _lines([("value.viewer_gets", v.get("viewer_gets")), ("value.who_profits", v.get("who_profits")),
                   ("scope.script_scope", sc.get("script_scope")), ("fit.why", fit.get("why")),
                   ("timing.daily_trigger", tim.get("daily_trigger")),
                   ("saturation.why", _dct(c.get("saturation")).get("why")),
                   ("demand.why", _dct(c.get("demand")).get("why"))]
                  + [(f"drivers.{d}.why", _dct(x).get("why")) for d, x in _dct(c.get("drivers")).items()]
                  + [(f"fit.five_questions.{q}.why", _dct(x).get("why"))
                     for q, x in _dct(fit.get("five_questions")).items()])
    context = head + _lines([("timing.peg", tim.get("peg")), ("value.who_profits", v.get("who_profits")),
                             ("fit.why", fit.get("why"))])
    return head, head + rest, context


def stage_problems(doc):
    """On a deal idea, our lines match value.stage: finished-deal words ("now owns", "took over", "acquires") only
    with value.stage "closed" and a Careful line that cites the source. Ideas that name no deal are not checked."""
    out = []
    cands = doc.get("candidates") if isinstance(doc, dict) else None
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        if not isinstance(c, dict):
            continue
        cid = c.get("id") if isinstance(c.get("id"), str) and c.get("id") else f"candidates[{i}]"
        v = _dct(c.get("value"))
        stage = v.get("stage")
        if stage is not None and stage not in STAGES:
            out.append(f"{cid}.value.stage must be one of: " + ", ".join(f"'{s}'" for s in STAGES))
            continue
        if stage == "not a deal":
            continue
        head, mine, context = stage_texts(c)
        deal = next((m for _, s in context for m in [DEAL_WORDS.search(s)] if m), None)
        if stage is None and deal is None:
            continue
        careful = v.get("careful") if isinstance(v.get("careful"), str) else ""
        if stage == "closed":
            if not CITE.search(careful):
                out.append(f"{cid}.value.careful must cite the source that says the deal closed "
                           "('The deal closed on <date> [S#]')")
            continue
        hits = [(w, m.group(0)) for w, s in mine for m in [DONE_STRONG.search(s)] if m]
        hits += [(w, m.group(0)) for w, s in head for m in [DONE_BROAD.search(s)] if m]
        seen = set()
        for where, word in hits:
            if (where, word.lower()) in seen:
                continue
            seen.add((where, word.lower()))
            if stage is None:
                out.append(f"{cid}.{where}: says '{word}', a finished deal, on an idea about a deal (it names "
                           f"'{deal.group(0)}'). Set value.stage to the stage the newest dated source gives (talks, "
                           "announced, agreed, approved, closed; 'not a deal' if those words are about something else), "
                           "then write the line for that stage: an agreed deal 'is buying', 'agreed to buy', 'is taking "
                           f"control of'. '{word}' needs value.stage 'closed' and Careful citing the source "
                           "('The deal closed on <date> [S#]').")
            else:
                out.append(f"{cid}.{where}: says '{word}', but value.stage is '{stage}'. Write it for that stage: "
                           "'is buying', 'agreed to buy', 'is taking control of' (plain_words.md section 2b).")
    npg = _dct(doc.get("next_peg")) if isinstance(doc, dict) else {}
    name = npg.get("name") if isinstance(npg.get("name"), str) else ""
    m = DONE_STRONG.search(name)
    if m and DEAL_WORDS.search(name):
        out.append(f"next_peg.name: says '{m.group(0)}' about a deal; say the stage the source gives (plain_words.md "
                   "section 2b)")
    return out


'''
t = t[:start] + new + t[end:]
old_tp = '''    for i, c in enumerate(doc.get("candidates") or []):
        walk(c, c.get("id", f"candidates[{i}]") if isinstance(c, dict) else f"candidates[{i}]")
    return out'''
assert t.count(old_tp) == 1
t = t.replace(old_tp, '''    cands = doc.get("candidates") if isinstance(doc, dict) else None
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        cid = c.get("id") if isinstance(c, dict) and isinstance(c.get("id"), str) and c.get("id") else f"candidates[{i}]"
        walk(c, cid)
    return out''')
old_m = '''    errs = tm.validate_candidates(doc) + text_problems(doc) + stage_problems(doc)'''
assert t.count(old_m) == 1
t = t.replace(old_m, '''    if not isinstance(doc, dict):
        print(f"ERROR: {cpath} must hold one JSON object with run_date, sources and candidates "
              "(references/candidates_schema.md)")
        return 2
    errs = tm.validate_candidates(doc) + text_problems(doc) + stage_problems(doc)''')
p.write_text(t, encoding="utf-8", newline="\n")
print("rewritten", p)

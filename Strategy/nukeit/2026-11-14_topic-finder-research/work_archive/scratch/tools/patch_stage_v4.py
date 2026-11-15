"""Deal-stage check v4: required value.stage; three tiers on deal stages (hard phrases, title-only verbs with an
in-progress exemption, printed check lines); fixed and quieter DEAL_HINT."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
start = t.index("# Deal stage (claude.ai test, 15 Nov 2026")
end = t.index('LOG_COLUMNS = (["run_date"')
new = r'''# Deal stage (claude.ai test, 15 Nov 2026: "Now Owns Most of A2B" for a deal that was only agreed). Three reviews
# showed a word list alone cannot tell a deal idea from a normal one, nor an honest line from an overclaim. So:
# - every idea states value.stage; a missing or unknown stage is refused;
# - "not a deal" and "in force" are never blocked ("not a deal" prints a check: line when it reads like a company deal);
# - on talks, announced, agreed or approved, three tiers:
#   1. hard phrases that are almost never honest before a deal closes ("now owns", "takes control", "new owner",
#      "sold for", "acquired"), in our lines, unless the same line says the deal is still pending;
#   2. plain verbs ("owns", "buys", "controls", "bought") in the title only, unless the title says it is in progress
#      ("is selling", "will", "agreed to");
#   3. the same plain verbs anywhere else print a check: line, never a block;
#   talks also refuses "is buying" or "will buy"; proposed refuses "new rule" or "now must";
# - closed: Careful must cite a source id from the sources list.
STAGES = ("not a deal", "talks", "announced", "agreed", "approved", "closed", "proposed", "in force")
DEAL_STAGES = ("talks", "announced", "agreed", "approved")
HARD_NOW = re.compile(r"\bnow\s+(?:owns?|owned\s+by|controls?|belongs?\s+to|has\s+control)\b", re.I)
HARD = re.compile(r"\b(?:took|takes|taken)[\s-]*over\b|\b(?:has|have|had)\s+taken\s+(?:control|charge)\b|"
                  r"\b(?:took|takes|gains?|gained|wins?|won)\s+control\b|\bseal(?:s|ed)?\s+(?:the\s+)?(?:\S+\s+)?takeover\b|"
                  r"\bnew\s+(?:\w+\s+)?owners?\b|\bchanges?\s+hands\b|\bafter\s+(?:the\s+)?(?:\S+\s+)?takeover\b|"
                  r"\b(?:completes?|completed|closes|closed|seals?|sealed)\s+(?:the\s+|its\s+|a\s+)?(?:\S+\s+){0,3}?"
                  r"(?:deal|buy|purchase|acquisition|takeover|sale)\b|"
                  r"\bvaang(?:it|iy|id|in)\w*|\bpudhu\s+owner\w*|\bippo\b[^.]{0,40}(?:\bkaila\b|-oda\b)|"
                  r"\bvithu(?:t|tt)\w*|-ku\s+poi(?:duch|tuch|ruch)\w*", re.I)
HEAD_VERBS = re.compile(r"\bacquir(?:es|ed)\b|\bsnap(?:s|ped)?\s+up\b|\bscoop(?:s|ed)?\s+up\b|\b(?:grabs|grabbed|bags|bagged|"
                        r"swallows|swallowed)\b", re.I)
HEAD_SOLD = re.compile(r"\bsold\s+(?:to|for|out|their|its)\b", re.I)
NAME_OWNED = re.compile(r"\b[Ii]s\s+(?:[Nn]ow\s+)?[A-Z][\w.&-]*['\u2019]s\b(?!\s+(?![Nn]ow\b)\w)")
TITLE_VERBS = re.compile(r"\b(?:owns|owned\s+by|controls|buys|bought|purchased|paid|belongs\s+to|takeover|"
                         r"biggest\s+shareholder|cash(?:es|ed)?\s+out|now\s+(?:holds|under)|sold\s+to|exit(?:s|ed)?\s+with|new\s+boss)\b|"
                         r"\bholds\s+(?:most|a\s+majority|the\s+majority|majority|\d+(?:\.\d+)?\s*%)|"
                         r"\b(?:has|gets|got)\s+\d+(?:\.\d+)?\s*%", re.I)
TITLE_NAMED = re.compile(r"\b[Uu]nder\s+[A-Z][\w.&-]*|\b(?:[Gg]ot|[Gg]ets|[Ww]ins|[Pp]icks\s+[Uu]p)\s+[A-Z][\w.&-]*")
PENDING = re.compile(r"\b(?:after|once|when|until|before)\s+(?:the\s+|this\s+|it\s+)?(?:deal\s+)?(?:closes|is\s+completed|"
                     r"completes|goes\s+through)\b|\bis\s+(?:selling|buying|taking)\b|\bagree(?:s|d)?\s+to\b|"
                     r"\bwill\s+(?:own|control|take|buy)\b|\bwho\s+will\b|\bnot\s+(?:yet\s+)?(?:closed|completed)\b", re.I)
IN_PROGRESS = re.compile(PENDING.pattern + r"|\b(?:will|could|may|might|plans?\s+to|wants?\s+to|to\s+buy|to\s+sell|"
                         r"in\s+talks|why\s+pay)\b", re.I)
TALKS_WORDS = re.compile(r"\bis\s+buying\b|\bwill\s+(?:buy|acquire|sell|merge|raise|own)\b|\bagreed\s+to\b", re.I)
RULE_WORDS = re.compile(r"\bnew\s+(?:rule|law)\b|\bnow\s+must\b|\bmust\s+now\b", re.I)
NOT_BEFORE = re.compile(r"\b(?:not|nothing|no|never|yet)\b[^.;]{0,12}$", re.I)
DRAFT_BEFORE = re.compile(r"\b(?:proposed|draft|planned|possible)\s*$", re.I)
# Words that suggest a company deal, for the check: line on an idea marked "not a deal" (printed, never a block).
# Everyday buying words ("to sell insurance", "who buys gold", "customer acquisition cost") are left out on purpose.
DEAL_HINT = re.compile(r"\bagree(?:s|d)?\s+to\s+(?:buy|acquire|sell|merge|take\s+over)\b|"
                       r"\bto\s+(?:acquire|take\s+over|take\s+control)\b|"
                       r"\bacqui(?:res|red|ring|sitions?)\b(?!\s+(?:cost|costs|new\s+users|users|new\s+customers|customers))|"
                       r"\b(?:sells?|sold|buys?|bought|picks?\s+up|takes?)\s+(?:a\s+|its\s+|the\s+)?(?:majority\b|"
                       r"controlling\b|stake\b|\d+(?:\.\d+)?\s*%)|"
                       r"\b(?:sells?|sold)\s+(?:its\s+|the\s+|a\s+)?(?:\w+\s+)?(?:business|unit|brand|company)\s+to\b|"
                       r"\bnew\s+owners?\b|\btake-?overs?\b|\bmerg(?:er|ers|es|ed|ing)\b|\bbuy-?outs?\b|"
                       r"\b(?:majority|controlling)\s+stake\b|\bin\s+talks\s+to\s+(?:buy|acquire|sell)\b|"
                       r"\b(?:buy|sell)(?:s|ing)?\s+(?:most|a\s+majority|majority|\d+(?:\.\d+)?\s*%|a\s+stake)\s+(?:of|in)\b|"
                       r"\bdeal\s+to\s+(?:buy|acquire|sell)\b|\bsigns?\s+(?:a\s+)?(?:\w+\s+)?deal\b|"
                       r"\bnot\s+(?:yet\s+)?closed\b", re.I)
# Company names after a buying verb, read only in the peg and Careful (news wording, not Title Case).
DEAL_HINT_NAMED = re.compile(r"\b(?:to\s+buy|buys|bought|to\s+acquire|sells|sold)\s+[A-Z][\w.&'-]*")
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
    """Our own lines of one candidate, grouped: (title, card-face headline lines, every other line of ours, Careful,
    lines that may show a deal). Evidence quotes are data, so they are not checked."""
    v, sc, fit, tim = _dct(c.get("value")), _dct(c.get("scope")), _dct(c.get("fit")), _dct(c.get("timing"))
    title = _lines([("title", c.get("title"))])
    head = _lines([("angle", c.get("angle")), ("value.curiosity_point", v.get("curiosity_point")),
                   ("value.viewer_gets", v.get("viewer_gets")), ("scope.script_scope", sc.get("script_scope"))])
    rest = _lines([("value.why_it_works", v.get("why_it_works")), ("value.who_profits", v.get("who_profits")),
                   ("fit.why", fit.get("why")), ("timing.daily_trigger", tim.get("daily_trigger")),
                   ("saturation.why", _dct(c.get("saturation")).get("why")),
                   ("demand.why", _dct(c.get("demand")).get("why"))]
                  + [(f"drivers.{d}.why", _dct(x).get("why")) for d, x in _dct(c.get("drivers")).items()]
                  + [(f"fit.five_questions.{q}.why", _dct(x).get("why"))
                     for q, x in _dct(fit.get("five_questions")).items()])
    careful = _lines([("value.careful", v.get("careful"))])
    hints = title + head + rest + careful + _lines([("timing.peg", tim.get("peg"))])
    return title, head, rest, careful, hints


def _source_ids(doc):
    srcs = doc.get("sources") if isinstance(doc, dict) else None
    return {s.get("id") for s in srcs if isinstance(s, dict)} if isinstance(srcs, list) else set()


def _cid(c, i):
    return c.get("id") if isinstance(c.get("id"), str) and c.get("id") else f"candidates[{i}]"


def _first(rx, s, guard=None):
    """The first match of rx in s whose 15 characters before it do not match guard."""
    for m in rx.finditer(s):
        if guard is None or not guard.search(s[max(0, m.start() - 15):m.start()]):
            return m
    return None


def stage_review(c):
    """(blocking problems, check lines) for one candidate dict, by its value.stage (see the comment above STAGES)."""
    probs, checks = [], []
    v = _dct(c.get("value"))
    stage = v.get("stage")
    title, head, rest, careful, hints = stage_texts(c)
    say = ("Write it for that stage: talks 'is in talks to buy'; agreed or approved 'is buying', 'agreed to buy', "
           "'is taking control of'; a proposed rule 'plans a rule' (plain_words.md section 2b).")

    def block(where, word):
        probs.append(f"{where}: says '{word}', but value.stage is '{stage}'. {say}")

    if stage in DEAL_STAGES:
        for where, s in title + head + rest:
            if PENDING.search(s):
                continue
            m = HARD_NOW.search(s) or HARD.search(s)
            if m:
                block(where, m.group(0))
        for where, s in careful:
            m = HARD_NOW.search(s)
            if m and not PENDING.search(s):
                block(where, m.group(0))
        for where, s in title + head:
            m = HEAD_VERBS.search(s) or NAME_OWNED.search(s)
            if m and not PENDING.search(s):
                block(where, m.group(0))
        for where, s in title + head[:2]:
            m = HEAD_SOLD.search(s)
            if m and not PENDING.search(s):
                block(where, m.group(0))
        for where, s in title + head:
            m = TITLE_VERBS.search(s) or (TITLE_NAMED.search(s) if where == "title" else None)
            if m and not IN_PROGRESS.search(s):
                block(where, m.group(0))
            elif m:
                checks.append(f"{where} says '{m.group(0)}' on a deal that is '{stage}': fine if it is about today's "
                              "owner or about buyers; not fine if it says the deal is done")
        for where, s in rest:
            m = TITLE_VERBS.search(s)
            if m:
                checks.append(f"{where} says '{m.group(0)}' on a deal that is '{stage}': fine if it is about today's "
                              "owner or about buyers; not fine if it says the deal is done")
    if stage == "talks":
        for where, s in title + head + rest + careful:
            m = _first(TALKS_WORDS, s, NOT_BEFORE)
            if m:
                block(where, m.group(0))
    if stage == "proposed":
        for where, s in title + head + rest + careful:
            m = _first(RULE_WORDS, s, DRAFT_BEFORE)
            if m:
                block(where, m.group(0))
    if stage == "not a deal":
        hit = next(((w, m.group(0)) for w, s in hints for m in [DEAL_HINT.search(s)] if m), None)
        if hit is None:
            hit = next(((w, m.group(0)) for w, s in hints if w in ("timing.peg", "value.careful")
                        for m in [DEAL_HINT_NAMED.search(s)] if m), None)
        if hit:
            checks.append(f"it is marked 'not a deal', but {hit[0]} says '{hit[1]}'. If the idea is about buying, "
                          "selling or merging a company or a stake, set value.stage to the source's stage and score again")
    seen, out = set(), []
    for x in probs:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out, list(dict.fromkeys(checks))


def stage_problems(doc):
    """Blocking problems: a missing or unknown value.stage, words that say more than the stage, and a 'closed' with
    no listed source in Careful."""
    out = []
    cands = doc.get("candidates") if isinstance(doc, dict) else None
    ids = _source_ids(doc)
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        if not isinstance(c, dict):
            continue
        cid = _cid(c, i)
        v = _dct(c.get("value"))
        stage = v.get("stage")
        if stage not in STAGES:
            out.append(f"{cid}.value.stage " + ("is missing" if stage is None else f"is {stage!r}") + ": set it to "
                       "'not a deal' for most ideas; for an idea about buying, selling or merging a company or a stake, "
                       "to the stage the newest dated source gives ('talks', 'announced', 'agreed', 'approved', "
                       "'closed'); for a rule, 'proposed' or 'in force' (plain_words.md section 2b)")
            continue
        if stage == "closed":
            careful = v.get("careful") if isinstance(v.get("careful"), str) else ""
            if not any(x in ids for x in CITE.findall(careful)):
                out.append(f"{cid}.value.careful must cite a source from the sources list that says the deal closed "
                           "('The deal closed on <date> [S#]')")
            continue
        out += [f"{cid}.{x}" for x in stage_review(c)[0]]
    npg = _dct(doc.get("next_peg")) if isinstance(doc, dict) else {}
    name = npg.get("name") if isinstance(npg.get("name"), str) else ""
    m = (HARD_NOW.search(name) or HARD.search(name)) if not PENDING.search(name) else None
    if m:
        out.append(f"next_peg.name: says '{m.group(0)}'; a dated peg names the event, not a finished deal "
                   "(plain_words.md section 2b)")
    return out


def stage_checks(doc):
    """Printed 'check:' lines, never a block (see the comment above STAGES)."""
    out = []
    cands = doc.get("candidates") if isinstance(doc, dict) else None
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        if isinstance(c, dict) and _dct(c.get("value")).get("stage") in STAGES:
            out += [f"check: {_cid(c, i)} {x}." for x in stage_review(c)[1]]
    return out


'''
t = t[:start] + new + t[end:]
p.write_text(t, encoding="utf-8", newline="\n")
print("patched", p)

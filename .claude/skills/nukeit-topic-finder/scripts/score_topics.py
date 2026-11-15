"""Score candidates.json: check every field, run the 7 ranking steps, write scored.json, add to the prediction log.

Usage:
  python score_topics.py [candidates.json] [--weights FILE] [--out-dir DIR] [--scored FILE] [--no-log]
                         [--usual-long N] [--usual-short N] [--run-date YYYY-MM-DD] [--scorer-offsets FILE] [--page]

  candidates.json   default: <run folder>/candidates.json for --run-date (else TF_RUN_DATE, else today); if that is
                    missing and no date was given, the newest run folder of the last 2 days (a run past midnight)
  --scorer-offsets  scorer_offsets.json from calibrate_scorer.py: subtracted from Claude's driver scores before P
                    and the views model (puts P on the blind labellers' scale)
  --out-dir DIR     put scored.json, the log and the cache under DIR instead of the repo or chat outputs folder
  --scored FILE     where to write scored.json (default: <run folder>/scored.json)
  --no-log          do not touch prediction_log.csv (tests)
  --weights FILE    use another weights file (for example weights_<date>.json from a Chat retrain)
  --page            also build the page (make_page.py) in the same command, then print the files to present
                    together (fewer tool calls in Claude chat; claude.ai test, 15 Nov 2026)

Exit codes: 0 scored; 2 candidates.json has errors (all of them are printed, fix and run again); 1 other failure.
Python 3.11, standard library only.
"""
import argparse
import csv
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import tf_model as tm  # noqa: E402

# Never claim certainty (house rule). "make sure" and "be sure" are allowed.
BANNED = re.compile(r"\bguarantee(?:d|s)?\b|\bwill definitely\b|\bdefinitely\b|\bsurely\b|\bfor sure\b|\b100 ?% sure\b|"
                    r"\bsure[- ]?(?:shot|hit|win)\b|(?<!make )(?<!be )(?<!not )\bsure\b", re.I)

# Deal stage (claude.ai test, 15 Nov 2026: "Now Owns Most of A2B" for a deal that was only agreed). Three reviews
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


LOG_COLUMNS = (["run_date", "topic_id", "title", "format_asked", "format", "pillar", "route", "model_route", "vein", "kind",
                "peg", "publish_by", "trend_wiki", "trend_peak_views"]
               + tm.DRIVERS + tm.FLAGS
               + ["G1_fit", "G2_safety", "G3_data", "G4_format", "timing_decision", "p_still_publish", "timing_horizon_days",
                  "saturation", "demand_level", "value_ok", "sit_total", "verdict", "decided_at", "reason",
                  "p_score", "p_format", "p_centred", "p_top_fifth", "s2_pred_lr", "s2_centred_lr", "s2_leans_low",
                  "p_2x", "confidence", "usual_views", "views_low", "views_mid", "views_high", "model_version",
                  "picked", "video_id", "publish_date", "trend_share_d7", "trend_share_d14", "views_d7", "views_d14",
                  "followup_note", "p_score_raw", "scorer_offsets"])


def text_problems(doc):
    """House-style checks on Claude's words: no certainty claims."""
    out = []

    def walk(x, where):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, f"{where}.{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, f"{where}[{i}]")
        elif isinstance(x, str):
            m = BANNED.search(x)
            if m:
                out.append(f"{where}: says '{m.group(0)}'; never claim certainty (use 'likely', 'about N in 10')")
    cands = doc.get("candidates") if isinstance(doc, dict) else None
    for i, c in enumerate(cands if isinstance(cands, list) else []):
        cid = c.get("id") if isinstance(c, dict) and isinstance(c.get("id"), str) and c.get("id") else f"candidates[{i}]"
        walk(c, cid)
    return out


def cite_problems(doc):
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


def offsets_cell(offsets):
    """The scorer offsets as compact JSON for the log (retrain.py applies the same offsets to each row)."""
    return json.dumps({d: offsets[d] for d in tm.DRIVERS if d in offsets}, separators=(",", ":")) if offsets else ""


def short_path(p, paths):
    """A path for scored.json that names no local user folder: relative to the repo or the output folder, else the
    file name only (review round 2: no absolute local paths in the repo)."""
    p = Path(p).resolve()
    for root in (paths.repo, paths.base.parent if paths.kind != "repo" else None):
        if root is None:
            continue
        try:
            return p.relative_to(Path(root).resolve()).as_posix()
        except ValueError:
            pass
    return p.name


def log_rows(scored):
    rows = []
    for t in scored["topics"]:
        st = {s["step"]: s for s in t["steps"]}
        g = st[2]["gates"]
        tim = t["timing"] or {}
        m = t["model"]
        lg = t["long_model_log"]
        r = {"run_date": scored["run_date"], "topic_id": t["id"], "title": t["title"], "format_asked": t["format_asked"],
             "format": t["format"], "pillar": t["pillar"], "route": t["route"], "model_route": t["model_route"],
             "vein": t["vein"], "kind": t["kind"], "peg": t.get("peg") or "", "publish_by": t.get("publish_by") or "",
             "trend_wiki": (t.get("timing_inputs") or {}).get("wiki_article") or "",
             "trend_peak_views": (t.get("timing_inputs") or {}).get("wiki_peak_views") or "",
             "G1_fit": g["G1_fit"], "G2_safety": g["G2_safety"], "G3_data": g["G3_data"], "G4_format": g["G4_format"],
             "timing_decision": tim.get("decision", ""), "p_still_publish": _num(tim.get("p_publish")),
             "timing_horizon_days": tim.get("horizon_days", ""), "saturation": t["saturation_verdict"],
             "demand_level": t["demand_level"], "value_ok": st[6]["status"] == "pass", "sit_total": st[6]["sit_total"],
             "verdict": t["verdict"], "decided_at": t["decided_at"] or "", "reason": t["reason"][:300],
             "p_score": _num(t["p_score"]), "p_format": t["p_format"], "p_centred": _num(lg["p_centred"]),
             "p_top_fifth": lg["p_top_fifth"], "s2_pred_lr": _num(lg["s2_pred_lr"]), "s2_centred_lr": _num(lg["s2_centred_lr"]),
             "s2_leans_low": lg["s2_leans_low"], "p_2x": _num(m["p_2x"]), "confidence": m["confidence"],
             "usual_views": _num(m["usual_views"]), "views_low": _num(m["views_range"][0]), "views_mid": _num(m["views_mid"]),
             "views_high": _num(m["views_range"][1]), "model_version": scored["model_version"],
             "picked": "", "video_id": "", "publish_date": "", "trend_share_d7": "", "trend_share_d14": "",
             "views_d7": "", "views_d14": "", "followup_note": "",
             "p_score_raw": _num(t.get("p_score_raw", t["p_score"])),
             "scorer_offsets": offsets_cell(scored.get("scorer_offsets")) if t.get("scorer_offsets_used") else ""}
        for d in tm.DRIVERS:
            r[d] = t["rubric"][d]
        for f in tm.FLAGS:
            r[f] = t["rubric"][f]
        rows.append(r)
    return rows


def _num(v):
    if v is None:
        return ""
    return round(float(v), 6)


def append_log(path, new_rows):
    """Add rows; a rerun on the same day replaces that day's rows for the same topic ids (no double counting).
    Rows already marked picked are never replaced."""
    path = Path(path)
    old = []
    if path.is_file():
        with open(path, encoding="utf-8", newline="") as f:
            old = list(csv.DictReader(f))
    keys = {(r["run_date"], r["topic_id"]) for r in new_rows}
    kept, skipped = [], 0
    for r in old:
        if (r.get("run_date"), r.get("topic_id")) in keys:
            if (r.get("picked") or "").strip():
                skipped += 1
                kept.append(r)
            continue
        kept.append(r)
    picked_keys = {(r["run_date"], r["topic_id"]) for r in kept if (r.get("picked") or "").strip()}
    rows = kept + [r for r in new_rows if (r["run_date"], r["topic_id"]) not in picked_keys]
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LOG_COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in LOG_COLUMNS})
    os.replace(tmp, path)
    return len(rows), skipped


def load_offsets(path):
    """scorer_offsets.json from calibrate_scorer.py ({"offsets": {"D1": 0.1, ...}} or a plain dict). Returns
    (offsets or None, list of problems)."""
    try:
        d = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, [f"no scorer offsets file at {path}"]
    except json.JSONDecodeError as e:
        return None, [f"{path} is not valid JSON: {e}"]
    off = d.get("offsets", d) if isinstance(d, dict) else None
    if not isinstance(off, dict) or not off:
        return None, [f"{path} must hold offsets like {{\"offsets\": {{\"D1\": 0.1}}}}"]
    probs = tm.check_call("long", None, off)
    return (None, probs) if probs else (off, [])


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("candidates", nargs="?")
    ap.add_argument("--weights")
    ap.add_argument("--out-dir")
    ap.add_argument("--scored")
    ap.add_argument("--no-log", action="store_true")
    ap.add_argument("--usual-long", type=float)
    ap.add_argument("--usual-short", type=float)
    ap.add_argument("--scorer-offsets")
    ap.add_argument("--page", action="store_true")
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)
    if a.candidates:
        cpath = Path(a.candidates)
    else:
        p0 = tc.Paths(date=a.run_date, out_dir=a.out_dir)
        cpath = p0.run_dir / "candidates.json"
        if not cpath.is_file() and not a.run_date and not os.environ.get("TF_RUN_DATE"):
            alt = tc.newest_run_file(p0, "candidates.json")
            if alt is not None:
                print(f"note: no candidates.json for {p0.date}; using {alt} (a run that crossed midnight). "
                      "Give --run-date or set TF_RUN_DATE to choose the run folder.")
                cpath = alt
    try:
        doc = json.loads(cpath.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: no candidates file at {cpath}")
        return 1
    except json.JSONDecodeError as e:
        print(f"ERROR: {cpath} is not valid JSON: {e}")
        return 2
    if not isinstance(doc, dict):
        print(f"ERROR: {cpath} must hold one JSON object with run_date, sources and candidates "
              "(references/candidates_schema.md)")
        return 2
    errs = tm.validate_candidates(doc) + text_problems(doc) + stage_problems(doc) + cite_problems(doc)
    if errs:
        print(f"candidates.json has {len(errs)} problem(s). Fix all of them and run again:")
        for i, e in enumerate(errs, 1):
            print(f"  {i}. {e}")
        return 2
    for line in stage_checks(doc):
        print(line)
    offsets = None
    if a.scorer_offsets:
        offsets, oprobs = load_offsets(a.scorer_offsets)
        if oprobs:
            print("ERROR: " + "; ".join(oprobs))
            return 2
    else:
        print("note: no --scorer-offsets, so P is on Claude's own scale and the Step 7 bands (55, 40) are rough "
              "(model_card.md section 3). This skill ships model/scorer_offsets.json for Claude Opus 5.5: if that is "
              "your model, run again with --scorer-offsets " + str(tc.skill_dir() / "model" / "scorer_offsets.json"))
    weights = tm.load_weights(a.weights)
    ok, worst, notes = tm.self_check(weights)
    if not ok:
        print("ERROR: the weights file failed its self-check; do not trust these scores:")
        for n in notes:
            print("  " + n)
        return 1
    sat_errs = []
    for c in doc["candidates"]:
        n = c["saturation"].get("numbers")
        if isinstance(n, dict) and "relevance" in n and "this_year" in n:
            v = tm.saturation_verdict(n["relevance"], n["this_year"], weights)
            if v != c["saturation"]["verdict"]:
                sat_errs.append(f"{c['id']}.saturation.verdict is {c['saturation']['verdict']} but its numbers give {v} "
                                "(02 rules); copy the verdict from youtube_supply.py")
    if sat_errs:
        print(f"candidates.json has {len(sat_errs)} problem(s). Fix all of them and run again:")
        for i, e in enumerate(sat_errs, 1):
            print(f"  {i}. {e}")
        return 2
    scored = tm.run(doc, weights, usual_long=a.usual_long, usual_short=a.usual_short, scorer_offsets=offsets)
    paths = tc.Paths(date=doc["run_date"], out_dir=a.out_dir)
    scored["candidates_file"] = short_path(cpath, paths)
    out = Path(a.scored) if a.scored else paths.run_dir / "scored.json"
    tc.write_json(out, scored)
    print(f"wrote {out}")
    if not a.no_log:
        n, kept = append_log(paths.log_csv, log_rows(scored))
        print(f"prediction log: {paths.log_csv} ({n} rows" + (f"; {kept} picked rows kept as they were" if kept else "") + ")")
    print(f"model {scored['model_version']}; {len(scored['topics'])} checked; page: {len(scored['page']['cards'])} long, "
          f"{len(scored['page']['shorts'])} Shorts, {len(scored['page']['also_checked'])} also checked")
    for t in scored["topics"]:
        m = t["model"]
        where = f" at {t['decided_at']}" if t["decided_at"] else ""
        print(f"  {t['id']:4} {t['verdict']:5}{where}: {t['title'][:60]} | {t['format']} | P {t['p_score']:.0f} | "
              f"demand {t['demand_level']} | views {tm.views_words(m['views_range'][0])} to {tm.views_words(m['views_range'][1])}")
        if t["verdict"] != "GO":
            print(f"        why: {t['reason'][:200]}")
    if not scored["page"]["cards"] and not scored["page"]["shorts"]:
        np_ = scored["next_peg"]
        print(f"No topic for today. Next dated peg: {np_['name']} on {np_['date']}")
    for t in scored["topics"]:
        for w in t["model"].get("warnings", []):
            print(f"  warning {t['id']}: {w}")
    if a.page:
        import make_page
        rc = make_page.main([str(out)] + (["--out-dir", a.out_dir] if a.out_dir else []))
        if rc:
            return rc
        if make_page.jargon_problems(Path(paths.page).read_text(encoding="utf-8")):
            print("fix the WARN plain words lines above in candidates.json, then run this command again (do not "
                  "present the page yet)")
            return 0
        files = [paths.page, paths.log_csv, cpath, out] if not a.no_log else [paths.page, cpath, out]
        print("present these together, in one step: " + ", ".join(str(f) for f in files))
    return 0


if __name__ == "__main__":
    sys.exit(main())

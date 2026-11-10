#!/usr/bin/env python3
"""Check a script draft before it goes to the user (master round 4, 5 Nov 2026).

The same file ships in nukeit-script, epaphra-script and thinkschool-script.

usage:
  python3 check_script.py <script.md>
  python3 check_script.py <script.md> --brief <dossier folder>   # also checks against brief.json and claims.jsonl
  python3 check_script.py <script.md> --brief <folder> --stamp   # rewrite the [mm:ss] headings from where the words really fall
  python3 check_script.py <script.md> --brief <folder> --pattern P7   # use that pattern's own length from brief.json
  python3 check_script.py <script.md> --wpm 150                  # speaking speed (default: the channel's measured median:
                                                                 # NukeIt reels 140, NukeIt long-form 152, Epaphra 163, Think School 173)

What it checks (all found as real errors in the round 4 test drafts):
  1. Length: words per beat and in total, minutes at the speaking speed, against the brief's word budget
     and target ("about N words"). Drafts written without a budget came out at 55 to 65% of target.
  2. Timestamps: each [mm:ss] heading against where the words before it really put it.
  3. Claim ids: every (C#/E#/T#) cited exists. Under the hard research rules (5 Nov 2026; any brief not marked
     legacy) every cited claim must be VERIFIED with 3 to 5 independent checks and no open conflict: ELIMINATED,
     PARTLY or under-checked claims are errors. Legacy briefs: FAILED or UNVERIFIED are errors and each PARTLY one
     must sit in a paragraph with a hedge (says, said, reported, our maths, about, widely, estimate, according to).
  4. DO NOT SAY: no sentence repeats a DO NOT SAY claim from the brief.
  5. Risk words: superlatives and absolutes (biggest, largest, record, only, never, everyone...) in a paragraph
     with no claim id are listed for a manual check (round 4 found "India's biggest" and "best quarter").
  6. House rules: no em or en dashes.
  7. The close: the last beat should carry one real comment ask (a WARN, not an error).
Exit code 1 when there is an error, so it can gate a pipeline.
"""
import json, os, re, sys
# Windows consoles and pipes may not be UTF-8: never crash on the rupee sign or Tamil text.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

ID = r'\b([CET]\d{1,3})\b'
HEDGES = ('says', 'said', 'say ', 'reported', 'reports', 'our maths', 'our math', 'by our', 'about', 'around', 'kittathatta',
          'widely', 'estimate', 'according to', 'claims', 'told', 'company says', 'solludhu', 'sonnadhu', 'sonnaanga', 'nu solraanga',
          'roughly', 'nearly', 'almost', 'approx', 'we think', 'our reading', 'reportedly', 'mid-',
          'report', 'padi', 'namma kanakku', 'nu solraanga', 'nu sonnaanga', 'appadi oru kanakku', 'range')
NEG = re.compile(r"\b(not|no|never|isn't|wasn't|didn't|doesn't|illa|alla|illai|nahi)\b", re.I)
RISK = re.compile(r"\b(biggest|largest|smallest|record|highest|lowest|cheapest|costliest|best|worst|first[- ]ever|only|never|always|"
                  r"everyone|everybody|nobody|no one|all of india|whole country|world's|india's (?:first|biggest|largest|only))\b", re.I)
RISK_OK = re.compile(r"most importantly|only part|only \d|only 2\d%|not only|the only question|only because|only then|only one question", re.I)
HEAD = re.compile(r'^\s*(\*\*.+?\*\*|#{1,4} .+)\s*$')
STAMP = re.compile(r'\[(\d{1,2}):(\d{2})\]')


def body_of(text):
    lines = text.split('\n')
    seps = [i for i, l in enumerate(lines) if l.strip() == '---']
    if len(seps) >= 2:
        return '\n'.join(lines[seps[0] + 1:seps[-1]])
    if len(seps) == 1:
        before, after = '\n'.join(lines[:seps[0]]), '\n'.join(lines[seps[0] + 1:])
        heads = lambda t: sum(1 for l in t.split('\n') if HEAD.match(l))
        if heads(before) > heads(after):
            bl = before.split('\n')
            first = next((i for i, l in enumerate(bl) if re.match(r'^\s*\*\*[^*]+\*\*\s*$', l)), 0)
            return '\n'.join(bl[first:])
        return after
    return text


def spoken_words(chunk):
    t = re.sub(r'\((?:[CET]\d{1,3}[^)]*)\)', ' ', chunk)          # claim id brackets
    t = re.sub(r'\[[^\]]*\]', ' ', t)                              # production notes and slots
    t = re.sub(r'^\s*(Prabha|Swetha|Prasanna|Host|VO|Narrator)\s*:', ' ', t, flags=re.M)
    t = re.sub(r'[*_#>|`]', ' ', t)
    return len([w for w in t.split() if re.search(r'\w', w)])


def slot_seconds(chunk):
    sec = 0.0
    for slot in re.findall(r'\[(?:FIELD|EXPERT|CLIP|VOX|INTERVIEW)[^\]]*\]', chunk, re.I):
        mm = re.search(r'(\d+(?:\.\d+)?)\s*(s|sec|secs|seconds|min|mins|minutes)\b', slot)
        if mm:
            sec += float(mm.group(1)) * (60 if mm.group(2).startswith('m') else 1)
    return sec


def beats(body):
    out, cur = [], {'name': '(before first heading)', 'text': []}
    for line in body.split('\n'):
        if HEAD.match(line) and not line.strip().startswith('**Fact') and len(line.strip()) < 120:
            out.append(cur)
            cur = {'name': line.strip().strip('*# ').strip(), 'text': []}
        else:
            cur['text'].append(line)
    out.append(cur)
    res = []
    for b in out:
        txt = '\n'.join(b['text'])
        w = spoken_words(txt)
        if w or b['name'] != '(before first heading)':
            res.append({'name': b['name'], 'text': txt, 'words': w, 'secs': slot_seconds(txt)})
    return res


def hard_state(c):
    """The hard research rules (5 Nov 2026), same logic as research_guard.claim_state: VERIFIED, 3 independent agreeing
    checks (5 if load-bearing, with an opened Tier 1 original), conflicts resolved. Anything else may not be cited."""
    st = str(c.get('status', '')).split()[0].upper() if c.get('status') else ''
    if st == 'ELIMINATED':
        return False, 'ELIMINATED (wrong or not clear): remove it'
    if st != 'VERIFIED':
        return False, f'status {st or "missing"}: only VERIFIED claims may be used'
    n = len({str(k.get('origin', '')).strip().lower() for k in c.get('checks', []) if k.get('agrees') is True and k.get('origin')})
    need = 5 if c.get('load_bearing') else 3
    if n < need and not (c.get('sources_exhausted') and n >= 3):
        return False, f'only {n} independent checks (needs {need})'
    if any(k.get('agrees') is False for k in c.get('checks', [])) and not c.get('resolution'):
        return False, 'a check disagrees and it is not resolved'
    return True, ''


def load_brief(folder):
    b, claims = {}, {}
    if folder:
        p = os.path.join(folder, 'brief.json')
        if os.path.exists(p):
            b = json.load(open(p, encoding='utf-8'))
        q = os.path.join(folder, 'claims.jsonl')
        if os.path.exists(q):
            for line in open(q, encoding='utf-8'):
                line = line.strip()
                if line:
                    c = json.loads(line)
                    claims[c.get('id')] = c
    return b, claims


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 1)
    path = sys.argv[1]
    folder = sys.argv[sys.argv.index('--brief') + 1] if '--brief' in sys.argv else None
    text = open(path, encoding='utf-8').read()
    body = body_of(text)
    reel = 'reel' in os.path.basename(path).lower() or '/reels/' in path.replace('\\', '/').lower()
    tanglish = bool(re.search(r'\b(illa|aana|dhaan|pannu|enna|inga)\b', body, re.I))
    b, claims = load_brief(folder)
    # Measured median speaking speeds (spoken words per minute of video, timestamp marks removed, master round 4):
    # NukeIt reels 140, NukeIt long-form 152, Epaphra 163, Think School 173.
    # Any channel: the script skill's own references/channel_profile.json holds its measured numbers
    # (the brain writes one for every new channel). A brief may carry "wpm" too. --wpm wins over both.
    ch = str(b.get('channel', '')).lower() or next((c for c in ('thinkschool', 'epaphra', 'nukeit') if c in path.lower()), '')
    prof = {}
    pp = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'channel_profile.json')
    if os.path.exists(pp):
        prof = json.load(open(pp, encoding='utf-8'))
    known = {'thinkschool': 173, 'epaphra': 163, 'nukeit': 152}
    lf = b.get('wpm') or (prof.get('wpm_longform') if (not ch or prof.get('channel') == ch) else None) or known.get(ch) or (152 if tanglish else 173)
    default = (prof.get('wpm_reel') or 140) if reel else lf
    reel_lo, reel_hi = prof.get('reel_words', [100, 130])
    reel_median = prof.get('reel_median_words', 107)
    wpm = float(sys.argv[sys.argv.index('--wpm') + 1]) if '--wpm' in sys.argv else default
    errs, warns, notes = [], [], []

    # 1 and 2: length and timestamps
    bs = beats(body)
    total = sum(x['words'] for x in bs)
    # Planned field, clip or expert segments with a stated length ("[FIELD 2, about 60 s: ...]") add runtime
    # but no narration; they count toward the length target as word-equivalents at the speaking speed.
    field_s = slot_seconds(body)
    print(f'{os.path.basename(path)}: {total} spoken words, {total / wpm:.1f} min at {wpm:.0f} wpm' + (' (reel: %.0f s)' % (total / wpm * 60) if reel else '')
          + (f'; plus {field_s / 60:.1f} min of planned field segments = {total / wpm + field_s / 60:.1f} min' if field_s else ''))
    total_eq = total + field_s / 60 * wpm
    pats = b.get('patterns', []) or []
    pat_arg = sys.argv[sys.argv.index('--pattern') + 1] if '--pattern' in sys.argv else None
    other_pattern = bool(pat_arg and pats and str(pats[0].get('id')) != pat_arg)
    # Reels get per-beat budgets too when the brief itself is a reel brief (kallaway test run, 10 Nov 2026:
    # a 96-word beat against a 70-word budget passed unseen). A long-form brief's budgets never apply to a reel.
    reel_brief = str(b.get('format', '')).lower().startswith('reel')
    budget = [] if (other_pattern or (reel and not reel_brief)) else [t.get('words') for t in b.get('touch_points', []) or []]
    named = [x for x in bs if x['name'] != '(before first heading)']
    run = 0.0   # minutes elapsed, narration plus timed field segments
    print(f'{"beat":48} {"words":>6} {"budget":>7} {"at":>6} {"stamp":>6}')
    for i, x in enumerate(named):
        at = run
        m = STAMP.search(x['name'])
        stamp = f'{m.group(1)}:{m.group(2)}' if m else ''
        bud = budget[i] if i < len(budget) and isinstance(budget[i], int) else None
        print(f'{x["name"][:48]:48} {x["words"]:>6} {bud if bud else "":>7} {int(at)}:{int(at % 1 * 60):02d} {stamp:>6}')
        if bud and (x['words'] < 0.7 * bud or x['words'] > 1.4 * bud):
            warns.append(f'Beat "{x["name"][:40]}" has {x["words"]} words against a budget of {bud}.')
        if m:
            st = int(m.group(1)) + int(m.group(2)) / 60
            if abs(st - at) > max(0.5, 0.15 * max(at, 1)):
                warns.append(f'Timestamp {stamp} on "{x["name"][:40]}" but the words put it at {int(at)}:{int(at % 1 * 60):02d}.')
        run += x['words'] / wpm + x['secs'] / 60
    if other_pattern:
        notes.append(f'The brief\'s touch points and budgets are for {pats[0].get("id")}; {pat_arg} is checked on total length only.')
    if budget and len(budget) != len(named):
        notes.append(f'The brief has {len(budget)} touch points and the script has {len(named)} beats: budgets matched by order.')
    # Per-pattern length: brief.json patterns[i].length wins when the script names its pattern
    # (--pattern P7, or "pattern P7" in the script's header).
    pat = sys.argv[sys.argv.index('--pattern') + 1] if '--pattern' in sys.argv else None
    if not pat:
        mp = re.search(r'pattern ([A-Z]\d{1,2})\b', text[:800])
        pat = mp.group(1) if mp else None
    length_text = str(b.get('length', ''))
    for pe in b.get('patterns', []) or []:
        if pat and str(pe.get('id')) == pat and pe.get('length'):
            length_text = str(pe['length'])
            notes.append(f'Length target taken from pattern {pat}: {length_text}')
    m = None if reel else re.search(r'about ([\d,]+) words', length_text)
    if reel and not (reel_lo - 10) <= total <= (reel_hi + 5):
        warns.append(f'Reel length {total} words: this channel\'s reels run a median of {reel_median} spoken words; aim for {reel_lo} to {reel_hi}.')
    if m:
        target = int(m.group(1).replace(',', ''))
        if total_eq < 0.85 * target or total_eq > 1.2 * target:
            errs.append(f'Length {total} words' + (f' (+ field time = {total_eq:.0f} word-equivalents)' if field_s else '')
                        + f' against the brief target of about {target} ({total_eq / target:.0%}).')
    m2 = re.search(r'[Tt]arget about ([\d,]+) words', text)
    if m2 and not m and not reel:
        target = int(m2.group(1).replace(',', ''))
        if total < 0.85 * target:
            errs.append(f'Length {total} words against the stated target of about {target} ({total / target:.0%}).')

    # 3: claim ids
    paras = [p for p in re.split(r'\n\s*\n', body) if p.strip()]
    cited = set()
    hard = bool(b) and not str(b.get('rules', '')).lower().startswith('legacy')
    if b and not hard:
        notes.append('Legacy brief (made before the hard research rules): PARTLY claims are allowed with a hedge.')
    for p in paras:
        ids_here = set(re.findall(ID, p))
        cited |= ids_here
        if claims:
            for i in ids_here:
                c = claims.get(i)
                if not c:
                    errs.append(f'{i} is cited but not in claims.jsonl.')
                    continue
                st = str(c.get('status', '')).split()[0] if c.get('status') else ''
                if hard:
                    ok, why = hard_state(c)
                    if not ok:
                        errs.append(f'{i}: {why} (hard rule): "{p.strip()[:70]}..."')
                    continue
                if st in ('FAILED', 'UNVERIFIED'):
                    errs.append(f'{i} is {st} but cited: "{p.strip()[:80]}..."')
                elif st == 'PARTLY' and not any(h in p.lower() for h in HEDGES):
                    warns.append(f'{i} is PARTLY but its paragraph has no hedge (says, reported, our maths, about...): "{p.strip()[:80]}..."')
    if claims:
        notes.append(f'{len(cited)} claim ids cited; ledger has {len(claims)}.')

    # 4: DO NOT SAY
    sentences = re.split(r'(?<=[.!?])\s+', re.sub(r'\s+', ' ', body.lower()))
    for d in b.get('do_not_say', []) or []:
        claim = str(d.get('claim', '')).lower().strip(' "\'')
        words = [w for w in re.findall(r"[\w₹%.,]+", claim) if len(w) > 3]
        for s in sentences:
            hit = (claim and claim in s) or (len(words) >= 3 and sum(w in s for w in words) / len(words) >= 0.8)
            if hit and NEG.search(s):
                notes.append(f'DO NOT SAY "{d.get("claim")}" appears in a negated sentence (a correction, fine): "{s[:80]}"')
                break
            if claim and claim in s:
                errs.append(f'DO NOT SAY repeated: "{d.get("claim")}"')
                break
            if hit:
                warns.append(f'Close to DO NOT SAY "{d.get("claim")}": "{s[:90]}"')
                break

    # 5: risk words without a claim id in the paragraph
    for p in paras:
        if HEAD.match(p.strip()):
            continue
        for s in re.split(r'(?<=[.!?])\s+', re.sub(r'\[[^\]]*\]', ' ', p)):   # production notes are not spoken
            if RISK.search(s) and not RISK_OK.search(s) and not re.search(ID, p):
                warns.append(f'Check this absolute or superlative (no claim id in its paragraph): "{s.strip()[:90]}"')

    # 5b: the close (scorecard item 16; kallaway test run, 10 Nov 2026: both drafts first shipped without a comment ask)
    if len(named) >= 3 and not re.search(r'comment', named[-1]['text'], re.I):
        warns.append(f'The close ("{named[-1]["name"][:40]}") has no comment ask: add one real, answerable ask (scorecard item 16).')

    # 6: dashes
    nd = text.count('\u2014') + text.count('\u2013')
    if nd:
        errs.append(f'{nd} em or en dashes (house rule: none).')

    if '--stamp' in sys.argv:
        run, new = 0.0, text
        for x in named:
            m = STAMP.search(x['name'])
            if m:
                at = run
                fixed = x['name'].replace(m.group(0), f'[{int(at):02d}:{int(at % 1 * 60):02d}]')
                new = new.replace(x['name'], fixed, 1)
            run += x['words'] / wpm + x['secs'] / 60
        if new != text:
            open(path, 'w', encoding='utf-8').write(new)
            print('Timestamps rewritten from the word positions (--stamp).')
            warns = [w for w in warns if not w.startswith('Timestamp ')]

    for n in notes:
        print('NOTE:', n)
    for w in warns:
        print('WARN:', w)
    for e in errs:
        print('ERROR:', e)
    print('Result:', 'FIX THE ERRORS' if errs else ('review the warnings' if warns else 'clean'))
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Turn a research brief (brief.json + claims.jsonl) into one self-contained HTML page (and optionally a PDF).

The same script ships in nukeit-research, epaphra-research and thinkschool-research.
The HTML is what the script skills read: it holds the recommended pattern, the beat-by-beat
touch points, every story with telling notes, the analogies, the numbers with status and source,
the other side, DO NOT SAY, field requests and sources.

usage:
  python3 make_brief.py <folder>            # reads <folder>/brief.json and <folder>/claims.jsonl, writes <folder>/brief.html
  python3 make_brief.py <folder> --pdf      # also writes brief.pdf (needs Playwright with Chromium; otherwise open the HTML and print to PDF)

The schema is in references/brief_schema.md. Missing sections are skipped, never invented.
It also runs a readiness check (printed and shown at the top of the page). Hard research rules (5 Nov 2026):
the research clock (research_log.json from research_guard.py) ran its full minimum of 60 to 120 minutes, and every
claim the outline cites is VERIFIED by 3 to 5 independent checks (5 for load-bearing numbers) with conflicts resolved;
ELIMINATED or unclear claims block the brief. Then: the recommended pattern is set,
the pattern's own sections exist (for example a timeline for a chronicle), every beat has a claim or story,
each lesson has its own proof, no FAILED or UNVERIFIED claim is cited, PARTLY claims are listed for labelling,
and the beat word budgets add up to the target length. Fix every GAP before scripting.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from research_guard import claim_state, independent_agreeing, elapsed_min, active_minutes, work_share   # the hard research rules (5 Nov 2026)
# Windows consoles and pipes may not be UTF-8: never crash on the rupee sign or Tamil text.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

ACCENT = {'nukeit': '#c2410c', 'epaphra': '#0f766e', 'thinkschool': '#1d4ed8', 'kallaway': '#7c3aed'}
STATUS_CLASS = {'VERIFIED': 'ok', 'PARTLY': 'warn', 'UNVERIFIED': 'bad', 'FAILED': 'bad', 'ELIMINATED': 'bad'}


def clean(x):
    """Escape and remove em or en dashes (house rule)."""
    s = '' if x is None else str(x)
    s = s.replace('\u2014', ', ').replace('\u2013', ' to ')
    return html.escape(s)


def ids(xs):
    return ' '.join(f'<span class="id">{clean(i)}</span>' for i in (xs or []))


def load_claims(folder):
    p = os.path.join(folder, 'claims.jsonl')
    out = []
    if os.path.exists(p):
        for ln in open(p, encoding='utf-8'):
            ln = ln.strip()
            if ln:
                out.append(json.loads(ln))
    return out


def section(title, body, sid):
    return f'<section id="{sid}"><h2>{clean(title)}</h2>{body}</section>' if body else ''


def table(head, rows):
    if not rows:
        return ''
    th = ''.join(f'<th>{clean(h)}</th>' for h in head)
    # data-label lets phones show each row as a stacked card (CSS below) instead of squeezed columns
    tr = ''.join('<tr>' + ''.join(f'<td data-label="{clean(head[i]) if i < len(head) else ""}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>' if items else ''


# Pattern readiness: what each pattern needs in brief.json besides touch points and stories (master round 4).
# Codes: NukeIt R1 to R13 (reels) and L1 to L10 (long-form); Epaphra P1 to P13; Think School T1 to T13;
# Kallaway (Tanglish) K1 to K10 (long-form) and KR1 to KR8 (reels).
REQUIRED = {
    'T1': ['timeline'], 'T2': ['mechanism'], 'T4': ['mechanism'], 'T6': ['timeline'], 'T9': ['timeline'], 'T12': ['timeline'],
    'P5': ['toy_model'], 'P6': ['timeline'], 'P7': ['money_map', 'toy_model'], 'P9': ['toy_model'], 'P10': ['timeline'],
    'L1': ['money_map'], 'L2': ['money_map'], 'L4': ['timeline'], 'L6': ['timeline'], 'L9': ['toy_model'],
    'K1': ['mechanism'], 'K2': ['mechanism'], 'K5': ['timeline'], 'K10': ['timeline'], 'KR1': ['mechanism'], 'KR6': ['timeline'],
}
NO_EVIDENCE_OK = ('question', 'sponsor', 'sign-off', 'signoff', 'cta', 'subscribe', 'follow ask', 'share line')


def is_legacy(b):
    return str(b.get('rules', '')).lower().startswith('legacy')


def load_log(folder):
    p = os.path.join(folder, 'research_log.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None


def readiness(b, claims, log=None):
    """Return (errors, warnings, partly_ids): gaps the script writer would otherwise fill from memory."""
    errs, warns = [], []
    legacy = is_legacy(b)
    if legacy:
        warns.append('LEGACY example: made before the hard research rules of 5 Nov 2026 (no 60 to 120 minute clock, '
                     'no 3 to 5 checks per claim, PARTLY claims allowed). Learn its shape; do not copy its checking.')
    elif log is None:
        errs.append('No research clock (research_log.json). Hard rule: Deep Research starts with '
                    '"research_guard.py start <folder> --format ... --minutes ... --category ..." and runs 60 to 120 minutes.')
    else:
        if not log.get('finished_at'):
            errs.append('The research clock is not finished: run "research_guard.py finish <folder>" (it refuses before the minimum).')
        else:
            el = active_minutes(log, claims)
            if el < log.get('min_minutes', 60):
                errs.append(f'Research has {el:.0f} worked minutes (idle gaps do not count); the hard minimum for this type is {log.get("min_minutes")}.')
            work, other = work_share(log, claims)
            if work < other:
                errs.append(f'Only {work} checking actions against {other} notes and layers: at least half of the logged work must be real checks.')
    status = {c.get('id'): str(c.get('status', '')).split()[0] if c.get('status') else '' for c in claims}
    pats = b.get('patterns') or []
    code = str(pats[0].get('id', '')).strip() if pats else ''
    if not code:
        errs.append('No recommended pattern: choose it in L0, before research (the pattern decides what to research).')
    for key in REQUIRED.get(code, []):
        if not b.get(key):
            errs.append(f'Pattern {code} needs "{key}" in brief.json; it is missing.')
    longform = 'reel' not in str(b.get('format', '')).lower()
    for key in (['touch_points', 'stories', 'other_side', 'do_not_say'] if longform else ['touch_points', 'do_not_say']):
        if not b.get(key):
            errs.append(f'"{key}" is empty.')
    for t in b.get('touch_points', []) or []:
        beat = str(t.get('beat', ''))
        n = len(t.get('claims') or []) + len(t.get('stories') or [])
        if n == 0 and not any(w in beat.lower() for w in NO_EVIDENCE_OK):
            warns.append(f'Beat "{beat}" has no claim or story: the writer will fill it from memory. Research it or cut it.')
        if 'lesson' in beat.lower() and n < 2:
            warns.append(f'Beat "{beat}": each lesson needs its own second story or proof (at least 2 ids).')
    cited = set(re.findall(r'"(C\d+|E\d+|T\d+)"', json.dumps({k: b.get(k) for k in ('touch_points', 'stories', 'hooks', 'toy_model', 'money_map', 'timeline')})))
    byid = {c.get('id'): c for c in claims}
    for i in sorted(cited, key=lambda x: (x[0], int(x[1:]))):
        st = status.get(i)
        if not legacy:
            if i not in byid:
                continue   # reported separately as a missing id
            ok, why = claim_state(byid[i])
            if not ok:
                errs.append(f'{i} is cited but ' + ('ELIMINATED: remove it from the outline.' if why == 'eliminated' else f'not clear ({why}). Check further, or eliminate it and rewrite the beat.'))
        elif st == 'FAILED':
            errs.append(f'{i} is FAILED but cited in the outline: remove it.')
        elif st == 'UNVERIFIED':
            warns.append(f'{i} is UNVERIFIED: it cannot go on air as a fact.')
    # The brief's own topic, titles and hooks must not say a DO NOT SAY claim (kallaway test run, 10 Nov 2026:
    # the topic line said "sends beat likes" while the DO NOT SAY list forbade it).
    def _words(t):
        return [w for w in re.findall(r"[a-z0-9%]+", str(t).lower()) if len(w) > 3]
    heads = [('topic', b.get('topic', ''))] + [('title', t) for t in (b.get('titles') or [])] + \
            [('hook', h.get('text', '') if isinstance(h, dict) else h) for h in (b.get('hooks') or [])]
    for d in b.get('do_not_say', []) or []:
        dw = _words(d.get('claim', '') if isinstance(d, dict) else d)
        if len(dw) < 2:
            continue
        for kind, txt in heads:
            tw = set(_words(txt))
            if tw and sum(w in tw for w in dw) / len(dw) >= 0.8:
                errs.append(f'The {kind} "{str(txt)[:60]}" repeats a DO NOT SAY claim: "{(d.get("claim") if isinstance(d, dict) else d)[:60]}". Reword it.')
    partly = [] if not legacy else sorted([i for i in cited if status.get(i) == 'PARTLY'], key=lambda x: (x[0], int(x[1:])))
    budget = [t.get('words') for t in b.get('touch_points', []) or [] if isinstance(t.get('words'), int)]
    m = re.search(r'about ([\d,]+) words', str(b.get('length', '')))
    if budget and m:
        target, total = int(m.group(1).replace(',', '')), sum(budget)
        if abs(total - target) > 0.15 * target:
            warns.append(f'Beat word budgets add to {total}, but the length says about {target} words.')
    elif longform and m and not budget:
        warns.append('No word budget per beat ("words" in each touch point): drafts come out short without one.')
    return errs, warns, partly


def render(b, claims, log=None):
    ch = b.get('channel', 'nukeit')
    acc = b.get('accent') or ACCENT.get(ch, '#334155')   # a new channel sets "accent" in brief.json
    parts = []
    # Snapshot
    snap = [('Format', b.get('format')), ('Length', b.get('length')), ('Label', b.get('label')), ('Posting window', b.get('window')),
            ('Peg', b.get('peg')), ('The flip', b.get('flip')), ('Silent question for line 1', b.get('silent_question')),
            ('Viewer decision', b.get('viewer_decision'))]
    if log:
        el = active_minutes(log, claims)
        snap.append(('Research clock (hard rule)', f'{log.get("format")}, {log.get("category")}: {el:.0f} worked minutes (wall clock {elapsed_min(log):.0f}) '
                     f'(minimum {log.get("min_minutes")}, cap {log.get("max_minutes")}); started {log.get("started_at")}, '
                     f'finished {log.get("finished_at") or "not yet"}'))
    elif is_legacy(b):
        snap.append(('Research rules', 'Legacy example, made before the hard rules of 5 Nov 2026'))
    rows = ''.join(f'<div class="kv"><div class="k">{clean(k)}</div><div class="v">{clean(v)}</div></div>' for k, v in snap if v)
    parts.append(section('Snapshot', f'<div class="kvs">{rows}</div>', 'snapshot'))
    errs, warns, partly = readiness(b, claims, log)
    items = [f'<li class="bad">{clean(e)}</li>' for e in errs] + [f'<li class="warn">{clean(w)}</li>' for w in warns]
    if partly:
        items.append(f'<li class="warn">Say these only with their label (PARTLY): {", ".join(partly)}</li>')
    body = f'<ul>{"".join(items)}</ul>' if items else '<p class="ok">Ready: every beat has evidence, the pattern\'s sections are present, and no failed claim is cited.</p>'
    parts.append(section('Readiness check (before scripting)', body, 'ready'))
    # Patterns
    pats = b.get('patterns', [])
    if pats:
        cards = ''.join(f'<div class="card"><div class="tag">{"Recommended" if i == 0 else "Alternative"}</div>'
                        f'<h3>{clean(p.get("id", ""))} {clean(p.get("name", ""))}</h3><p>{clean(p.get("why", ""))}</p></div>' for i, p in enumerate(pats))
        parts.append(section('Script pattern', f'<div class="grid">{cards}</div><p class="note">Pattern definitions: the script skill\'s references/script_patterns.md.</p>', 'pattern'))
    # Titles and hooks
    if b.get('titles'):
        parts.append(section('Title options', ul([clean(t) for t in b['titles']]), 'titles'))
    if b.get('hooks'):
        parts.append(section('Hook options', table(['Type', 'Line', 'Claims'], [[clean(h.get('type')), clean(h.get('text')), ids(h.get('claims'))] for h in b['hooks']]), 'hooks'))
    if b.get('questions'):
        parts.append(section('Question stack (the knots)', '<ol>' + ''.join(f'<li>{clean(q)}</li>' for q in b['questions']) + '</ol>', 'questions'))
    # Touch points: the outline the script skill follows
    tp = b.get('touch_points', [])
    if tp:
        has_w = any(t.get('words') for t in tp)
        head = ['Beat', 'Where'] + (['Words'] if has_w else []) + ['What to use', 'Claims', 'Stories']
        rows_tp = [[f'<b>{clean(t.get("beat"))}</b>', clean(t.get('at'))] + ([clean(t.get('words', ''))] if has_w else [])
                   + [clean(t.get('use')), ids(t.get('claims')), ids(t.get('stories'))] for t in tp]
        if has_w:
            tot = sum(t.get('words') for t in tp if isinstance(t.get('words'), int))
            rows_tp.append(['<b>Total</b>', '', f'<b>{tot}</b>', '', '', ''])
        parts.append(section('Touch points, beat by beat (the script outline)', table(head, rows_tp), 'touchpoints'))
    # Stories
    st = b.get('stories', [])
    if st:
        cards = []
        for s in st:
            meta = ' | '.join(clean(x) for x in (s.get('type'), s.get('date'), s.get('place'), s.get('job'), s.get('position')) if x)
            cards.append(f'<div class="card story"><div class="tag">{clean(s.get("id"))}</div><h3>{clean(s.get("title"))}</h3>'
                         f'<p class="meta">{meta}</p><p><b>What happened:</b> {clean(s.get("what"))}</p>'
                         + (f'<p><b>Who:</b> {clean(s.get("who"))}</p>' if s.get('who') else '')
                         + (f'<p><b>Numbers:</b> {clean(s.get("numbers"))}</p>' if s.get('numbers') else '')
                         + f'<p class="tell"><b>How to tell it:</b> {clean(s.get("telling"))}</p>'
                         f'<p class="src">Source: {clean(s.get("source"))} {ids(s.get("claims"))}</p></div>')
        parts.append(section('Story bank (real, dated; composites labelled)', f'<div class="grid">{"".join(cards)}</div>', 'stories'))
    # Analogies, toy model, mechanism, money map, timeline
    if b.get('analogies'):
        parts.append(section('Analogy kit', table(['Concept', 'Analogy', 'Where it leaks'], [[clean(a.get('concept')), clean(a.get('analogy')), clean(a.get('leak'))] for a in b['analogies']]), 'analogies'))
    tm = b.get('toy_model')
    if tm:
        body = f'<p><b>{clean(tm.get("name"))}</b></p>' + '<ol>' + ''.join(f'<li>{clean(x)}</li>' for x in tm.get('steps', [])) + '</ol>'
        if tm.get('reconciles_with'):
            body += f'<p class="note">Reconciles with: {clean(tm["reconciles_with"])}</p>'
        parts.append(section('Toy model / worked example', body, 'toy'))
    if b.get('mechanism'):
        parts.append(section('Mechanism, step by step', '<ol>' + ''.join(f'<li>{clean(x)}</li>' for x in b['mechanism']) + '</ol>', 'mechanism'))
    if b.get('money_map'):
        parts.append(section('Money map (who pays whom)', table(['From', 'To', 'Amount', 'Claim'], [[clean(m.get('from')), clean(m.get('to')), clean(m.get('amount')), ids([m.get('claim')] if m.get('claim') else [])] for m in b['money_map']]), 'moneymap'))
    if b.get('timeline'):
        parts.append(section('Timeline', table(['Date', 'Event', 'Claim'], [[clean(t.get('date')), clean(t.get('event')), ids([t.get('claim')] if t.get('claim') else [])] for t in b['timeline']]), 'timeline'))
    # Numbers
    legacy = is_legacy(b)
    live = [c for c in claims if not str(c.get('status', '')).upper().startswith('ELIMINATED')]
    gone = [c for c in claims if str(c.get('status', '')).upper().startswith('ELIMINATED')]
    if live:
        rows = []
        for c in live:
            stt = str(c.get('status', '')).split()[0] if c.get('status') else ''
            cls = STATUS_CLASS.get(stt, 'warn')
            src = clean(c.get('source', ''))
            url = c.get('url', '')
            if url and url.startswith('http'):
                src = f'<a href="{html.escape(url)}">{src}</a>'
            need = 5 if c.get('load_bearing') else 3
            chk = '' if legacy else f'{independent_agreeing(c)} of {need}' + (' (load-bearing)' if c.get('load_bearing') else '')
            rows.append([f'<span class="id">{clean(c.get("id"))}</span>', clean(c.get('claim')), clean(c.get('number', c.get('value', ''))),
                         f'<span class="st {cls}">{clean(c.get("status"))}</span>'] + ([] if legacy else [clean(chk)])
                        + [src, clean(c.get('published', '')), clean(c.get('note', c.get('notes', ''))) ])
        head = ['Id', 'Claim', 'Number', 'Status'] + ([] if legacy else ['Checks']) + ['Source', 'Date', 'Note']
        title = (f'Numbers ({len(live)} claims; only VERIFIED, or PARTLY with its label, went on air under the old rules)' if legacy
                 else f'Numbers ({len(live)} claims; each VERIFIED by 3 to 5 independent checks, 5 for load-bearing numbers)')
        parts.append(section(title, table(head, rows), 'numbers'))
    if gone:
        parts.append(section(f'Eliminated ({len(gone)}: wrong or not clear after checking; never used)',
                             table(['Id', 'Claim', 'Why eliminated'], [[f'<span class="id">{clean(c.get("id"))}</span>', clean(c.get('claim')),
                                                                         clean(c.get('eliminated_reason', ''))] for c in gone]), 'eliminated'))
    # Other side, DNS, field, recheck, gaps, sources
    if b.get('other_side'):
        parts.append(section('The other side', ul([clean(x) for x in b['other_side']]), 'otherside'))
    if b.get('do_not_say'):
        parts.append(section('DO NOT SAY', table(['Claim', 'Why'], [[clean(d.get('claim')), clean(d.get('why'))] for d in b['do_not_say']]), 'dns'))
    if b.get('field_requests'):
        parts.append(section('Field requests (planned)', ul([clean(x) for x in b['field_requests']]), 'field'))
    if b.get('recheck'):
        parts.append(section('Re-check before recording', ul([clean(x) for x in b['recheck']]), 'recheck'))
    if b.get('gaps'):
        parts.append(section('Gaps (admitted)', ul([clean(x) for x in b['gaps']]), 'gaps'))
    if b.get('sources'):
        items = []
        for s in b['sources']:
            n, u = clean(s.get('name')), s.get('url', '')
            items.append(f'<a href="{html.escape(u)}">{n}</a>' if u.startswith('http') else n)
        parts.append(section('Sources', ul(items), 'sources'))
    if b.get('handoff'):
        parts.append(section('Hand-off to the script skill', f'<p class="handoff">{clean(b["handoff"])}</p>', 'handoff'))

    nav = ''.join(f'<a href="#{sid}">{lbl}</a>' for sid, lbl in (('snapshot', 'Snapshot'), ('ready', 'Readiness'), ('pattern', 'Pattern'), ('touchpoints', 'Touch points'), ('stories', 'Stories'),
                                                                   ('numbers', 'Numbers'), ('dns', 'Do not say'), ('sources', 'Sources')))
    title = clean(b.get('topic', 'Research brief'))
    sub = clean(f"{b.get('channel_name', ch)} research brief, checked on {b.get('checked_on', '')}")
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>
:root{{--bg:#fafaf9;--fg:#1c1917;--mut:#57534e;--line:#e7e5e4;--card:#fff;--acc:{acc};--ok:#15803d;--warn:#b45309;--bad:#b91c1c}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0c0a09;--fg:#f5f5f4;--mut:#a8a29e;--line:#292524;--card:#1c1917}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
header{{padding:28px 16px 18px;border-bottom:4px solid var(--acc);max-width:1100px;margin:0 auto}}h1{{margin:0 0 6px;font-size:1.7rem}}
.sub{{color:var(--mut)}}nav{{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);padding:8px 16px;display:flex;gap:14px;flex-wrap:wrap;z-index:5}}
nav a{{color:var(--acc);text-decoration:none;font-weight:600;font-size:.9rem}}main{{max-width:1100px;margin:0 auto;padding:0 16px 60px}}
section{{margin:28px 0}}h2{{font-size:1.2rem;border-left:4px solid var(--acc);padding-left:10px}}h3{{margin:4px 0 6px;font-size:1.05rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}}.card{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px}}
.tag{{display:inline-block;font-size:.75rem;font-weight:700;color:var(--acc);text-transform:uppercase;letter-spacing:.04em}}
.meta,.src,.note{{color:var(--mut);font-size:.9rem}}.tell{{background:color-mix(in srgb,var(--acc) 8%,transparent);border-radius:8px;padding:8px}}
.kvs{{display:grid;gap:8px}}.kv{{display:grid;grid-template-columns:220px 1fr;gap:10px;border-bottom:1px solid var(--line);padding:6px 0}}.k{{color:var(--mut);font-weight:600}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:.92rem}}th,td{{border:1px solid var(--line);padding:7px 8px;text-align:left;vertical-align:top}}
th{{background:var(--card)}}td{{overflow-wrap:anywhere}}.id{{display:inline-block;font:600 .78rem ui-monospace,monospace;background:var(--line);border-radius:4px;padding:1px 5px;margin:1px}}
.st{{font-weight:700;font-size:.8rem}}.ok{{color:var(--ok)}}.warn{{color:var(--warn)}}.bad{{color:var(--bad)}}a{{color:var(--acc)}}
.handoff{{font-weight:600}}@media (max-width:640px){{.kv{{grid-template-columns:1fr}}h1{{font-size:1.35rem}}
thead{{display:none}}table,tbody,tr,td{{display:block;width:100%}}tr{{border:1px solid var(--line);border-radius:8px;margin:0 0 10px;padding:4px 0;background:var(--card)}}
td{{border:0;border-bottom:1px solid var(--line);padding:6px 10px}}td:last-child{{border-bottom:0}}td:empty{{display:none}}
td::before{{content:attr(data-label);display:block;font-size:.72rem;font-weight:700;text-transform:uppercase;letter-spacing:.03em;color:var(--mut);margin-bottom:2px}}}}
@media print{{nav{{display:none}}body{{font-size:11pt}}.card{{break-inside:avoid}}}}
</style></head><body><header><h1>{title}</h1><div class="sub">{sub}</div></header><nav>{nav}</nav><main>{"".join(parts)}</main></body></html>'''


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 1)
    folder = sys.argv[1]
    b = json.load(open(os.path.join(folder, 'brief.json'), encoding='utf-8'))
    claims = load_claims(folder)
    out = os.path.join(folder, 'brief.html')
    log = load_log(folder)
    page = render(b, claims, log)
    open(out, 'w', encoding='utf-8').write(page)
    used = set(re.findall(r'"(C\d+|E\d+|T\d+)"', json.dumps(b)))
    known = {c.get('id') for c in claims}
    missing = sorted(used - known)
    print(f'wrote {out}' + (f'; WARNING: brief cites ids not in claims.jsonl: {missing}' if missing else ''))
    errs, warns, partly = readiness(b, claims, log)
    for e in errs:
        print('GAP:', e)
    for w in warns:
        print('WARN:', w)
    if partly:
        print('PARTLY (say with label):', ', '.join(partly))
    if not errs and not warns:
        print('Readiness: OK')
    if '--pdf' in sys.argv:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                br = p.chromium.launch()
                pg = br.new_page()
                pg.goto('file://' + os.path.abspath(out))
                pg.pdf(path=os.path.join(folder, 'brief.pdf'), format='A4', print_background=True, margin={'top': '12mm', 'bottom': '12mm', 'left': '10mm', 'right': '10mm'})
                br.close()
            print('wrote brief.pdf')
        except Exception:
            # Fallback: Node Playwright (npm global), then a plain message
            import subprocess, shutil
            js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
                  "await p.goto('file://'+process.argv[1]);await p.pdf({path:process.argv[2],format:'A4',printBackground:true,"
                  "margin:{top:'12mm',bottom:'12mm',left:'10mm',right:'10mm'}});await b.close();})();")
            env = dict(os.environ)
            try:
                root = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip() if shutil.which('npm') else ''
                env['NODE_PATH'] = root
                r = subprocess.run(['node', '-e', js, os.path.abspath(out), os.path.join(os.path.abspath(folder), 'brief.pdf')], env=env, capture_output=True, text=True, timeout=120)
                if r.returncode == 0:
                    print('wrote brief.pdf (node playwright)')
                else:
                    raise RuntimeError(r.stderr[-200:])
            except Exception as e:
                print(f'PDF skipped ({e.__class__.__name__}); open brief.html in a browser and print to PDF')


if __name__ == '__main__':
    main()

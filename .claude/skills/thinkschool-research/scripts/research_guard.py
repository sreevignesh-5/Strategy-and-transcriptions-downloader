#!/usr/bin/env python3
"""Research guard: the hard rules of every Deep Research run (user rule, 5 Nov 2026).

The same file ships in nukeit-research, epaphra-research and thinkschool-research.

HARD RULE 1, the clock: Deep Research takes 60 to 120 minutes, set by the research type and category below.
  The run may not finish before its minimum. It never waits idle to pass the clock: spare time goes into more
  checks, more sources, the other side and more real stories. At 120 minutes, every claim that is still not
  clear is eliminated.
HARD RULE 2, the checks: every claim is checked 3 to 5 times against independent sources (5 for load-bearing
  numbers: hook, title, payoff, verdict, toy-model inputs). A wrong or conflicting check sends you to more
  sources until the claim is clear; the original (Tier 1) document decides. Still not clear, or wrong:
  the claim is ELIMINATED and never enters the brief or the script.
HARD RULE 3, real work only (user rule, 5 Nov 2026): the clock counts only WORKED minutes. Time between two logged
  actions counts up to 6 minutes; anything longer is idle and does not count. So waiting, sleeping or ending the
  turn never passes the clock. After a HOLD, do the "Do now" list it prints, at once, and log every action
  (check, resolve, eliminate, layer, note). At least half of all logged actions must be real checking work
  (check, resolve, eliminate), not notes.
make_brief.py and check_script.py refuse a brief or script that breaks any rule.

usage:
  python3 research_guard.py start  <folder> --format longform --minutes 10 --category finance
  python3 research_guard.py layer  <folder> L3 "stories done"         # log the end of a layer
  python3 research_guard.py check  <folder> C7 --origin "RBI" --url https://... --tier 1 --value "6.5%" --agrees yes --opened yes
  python3 research_guard.py resolve <folder> C7 "RBI circular (Tier 1) settles it: 6.5% from 8 Feb 2025"
  python3 research_guard.py eliminate <folder> C9 "sources disagree on the base year; not clear after 6 checks"
  python3 research_guard.py note   <folder> "L3: found the 2019 court order for story S2 (url)"   # other real work
  python3 research_guard.py status <folder>                            # time left and every claim's check count
  python3 research_guard.py finish <folder>                            # refuses before the minimum time

Formats: reel | longform.   --minutes: the video's target length (long-form).
Categories (heavy ones add 15 minutes): finance, policy, law, health, science, geopolitics, history, crime,
  filings (heavy); business, brand, marketing, culture, cinema, sports, tech, trend (light).
Independent checks: different publishers or origins. A syndicated copy (PTI, ANI, Reuters, a press release
  reprinted) counts once, under its origin. So do numbers built on the same upstream data (a ranking that
  cites another tracker): log the upstream as --origin. At least one check of a load-bearing claim is the opened original.
"""
import argparse, datetime as dt, json, os, sys
# Windows consoles and pipes may not be UTF-8: never crash on the rupee sign or Tamil text.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

HEAVY = {'finance', 'policy', 'law', 'health', 'science', 'geopolitics', 'history', 'crime', 'filings'}
LIGHT = {'business', 'brand', 'marketing', 'culture', 'cinema', 'sports', 'tech', 'trend'}
MAX_MIN = 120
ACTIVE_CAP = 6          # minutes: the most one gap between two logged actions can count (longer = idle)


def minimum_minutes(fmt, minutes, category):
    """The clock table (hard rule 1)."""
    if fmt == 'reel':
        base = 60
    else:
        m = minutes or 10
        base = 75 if m <= 8 else 90 if m <= 12 else 105 if m <= 16 else 120
    add = 15 if category in HEAVY else 0
    return min(MAX_MIN, base + add)


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(t):
    return t.isoformat().replace('+00:00', 'Z')


def parse(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))


def log_path(folder):
    return os.path.join(folder, 'research_log.json')


def load_log(folder):
    p = log_path(folder)
    if not os.path.exists(p):
        sys.exit(f'No research clock in {folder}. Start it first: research_guard.py start {folder} --format ... --category ...')
    return json.load(open(p, encoding='utf-8'))


def save_log(folder, log):
    json.dump(log, open(log_path(folder), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def load_claims(folder):
    p = os.path.join(folder, 'claims.jsonl')
    rows = []
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def save_claims(folder, rows):
    with open(os.path.join(folder, 'claims.jsonl'), 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')


def independent_agreeing(claim):
    """Distinct origins among agreeing checks (hard rule 2 counts these)."""
    return len({str(c.get('origin', '')).strip().lower() for c in claim.get('checks', []) if c.get('agrees') is True and c.get('origin')})


def claim_state(claim):
    """Return (ok, reason) for one claim under the hard rules."""
    st = str(claim.get('status', '')).split()[0].upper() if claim.get('status') else ''
    if st == 'ELIMINATED':
        return False, 'eliminated'
    if st != 'VERIFIED':
        return False, f'status {st or "missing"}: verify it with more checks or eliminate it'
    need = 5 if claim.get('load_bearing') else 3
    n = independent_agreeing(claim)
    if n < need and not (claim.get('sources_exhausted') and n >= 3):
        return False, f'{n} independent agreeing checks, needs {need}'
    if any(c.get('agrees') is False for c in claim.get('checks', [])) and not claim.get('resolution'):
        return False, 'a check disagrees and no resolution names the deciding source'
    if claim.get('load_bearing') and not any(c.get('opened') and int(c.get('tier', 9) or 9) == 1 for c in claim.get('checks', []) if c.get('agrees') is True):
        if not claim.get('sources_exhausted'):
            return False, 'load-bearing but no opened Tier 1 original among its checks'
    return True, f'{n} checks'


def events(log, claims):
    """Every logged action with its kind: the evidence that real work happened, and when."""
    ev = [('start', parse(log['started_at']))]
    ev += [('layer', parse(x['at'])) for x in log.get('layers', []) if x.get('at')]
    ev += [('note', parse(x['at'])) for x in log.get('notes', []) if x.get('at')]
    for c in claims:
        ev += [('check', parse(k['at'])) for k in c.get('checks', []) if k.get('at')]
        if c.get('resolved_at'):
            ev.append(('resolve', parse(c['resolved_at'])))
        if c.get('eliminated_at'):
            ev.append(('eliminate', parse(c['eliminated_at'])))
    end = parse(log['finished_at']) if log.get('finished_at') else None
    return sorted([e for e in ev if end is None or e[1] <= end], key=lambda e: e[1])


def active_minutes(log, claims):
    """Worked minutes: each gap between consecutive logged actions counts up to ACTIVE_CAP minutes."""
    ev = events(log, claims)
    total = 0.0
    for (_, a), (_, b) in zip(ev, ev[1:]):
        total += min((b - a).total_seconds() / 60, ACTIVE_CAP)
    return total


def work_share(log, claims):
    """(real checking actions, notes and layers): at least half must be real checking work."""
    ev = events(log, claims)
    work = sum(1 for k, _ in ev if k in ('check', 'resolve', 'eliminate'))
    other = sum(1 for k, _ in ev if k in ('note', 'layer'))
    return work, other


def do_now(claims):
    """The work list printed after a HOLD, most important first."""
    todo = []
    for c in claims:
        if str(c.get('status', '')).upper().startswith('ELIMINATED'):
            continue
        cid = c.get('id')
        if any(k.get('agrees') is False for k in c.get('checks', [])) and not c.get('resolution'):
            todo.append((0, f'{cid}: a check disagrees. Search more sources now; open the original document; resolve or eliminate.'))
        n = independent_agreeing(c)
        need = 5 if c.get('load_bearing') else 3
        if n < need:
            todo.append((1, f'{cid}: {n} of {need} independent checks. Find and log {need - n} more independent source(s) now.'))
        if c.get('load_bearing') and not any(k.get('opened') and int(k.get('tier', 9) or 9) == 1 for k in c.get('checks', []) if k.get('agrees') is True):
            todo.append((1, f'{cid}: load-bearing. Open the original (Tier 1) document and log it.'))
        if str(c.get('status', '')).split()[0:1] != ['VERIFIED'] and n >= need:
            todo.append((2, f'{cid}: enough checks. Set status VERIFIED if they agree, or eliminate it.'))
        if not c.get('load_bearing') and need <= n < 5:
            todo.append((3, f'{cid}: {n} checks. Add checks toward 5 to make it stronger.'))
    todo.sort(key=lambda t: t[0])
    lines = [t[1] for t in todo]
    lines += ['Find one more real, dated story for the weakest beat; log its source with "note" and add it as a claim.',
              'Research the other side (the strongest counter-case and the reply); log each source.',
              'Run the error catalogue questions again on the 5 most important claims (a second skeptical pass).']
    return lines


def elapsed_min(log, end=None):
    end = end or (parse(log['finished_at']) if log.get('finished_at') else now())
    return (end - parse(log['started_at'])).total_seconds() / 60


def cmd_start(a):
    os.makedirs(a.folder, exist_ok=True)
    if os.path.exists(log_path(a.folder)) and not a.force:
        sys.exit('The clock already started for this folder (use --force only to restart a wrongly started run).')
    cat = a.category.lower()
    if cat not in HEAVY | LIGHT:
        sys.exit(f'Unknown category "{cat}". Use one of: {", ".join(sorted(HEAVY | LIGHT))}')
    mn = minimum_minutes(a.format, a.minutes, cat)
    log = {'rules': 'hard-v1', 'started_at': iso(now()), 'format': a.format, 'video_minutes': a.minutes,
           'category': cat, 'min_minutes': mn, 'max_minutes': MAX_MIN, 'layers': [], 'finished_at': None}
    save_log(a.folder, log)
    share = {'L0': 7, 'L1': 15, 'L2': 18, 'L3': 15, 'L4': 12, 'L5': 18, 'L6': 7, 'L7': 8}   # % of the minimum, by layer
    print(f'Clock started {log["started_at"]}. Type: {a.format}' + (f', {a.minutes} min video' if a.minutes else '') +
          f', category {cat}. Minimum {mn} minutes, cap {MAX_MIN}.')
    print('Layer budget (minutes): ' + ', '.join(f'{k} {round(mn * v / 100)}' for k, v in share.items()))
    print('Only worked minutes count: a gap over 6 minutes between logged actions is idle and does not count.')
    print('Never wait, sleep or end the turn to pass the clock. Log every action (check, resolve, eliminate, layer, note).')


def cmd_layer(a):
    log = load_log(a.folder)
    log['layers'].append({'layer': a.layer, 'at': iso(now()), 'minute': round(elapsed_min(log, now()), 1), 'note': a.note})
    save_log(a.folder, log)
    print(f'{a.layer} logged at minute {log["layers"][-1]["minute"]} of a {log["min_minutes"]} minute minimum.')


def find(rows, cid):
    for r in rows:
        if r.get('id') == cid:
            return r
    sys.exit(f'{cid} is not in claims.jsonl')


def cmd_check(a):
    load_log(a.folder)
    rows = load_claims(a.folder)
    c = find(rows, a.id)
    c.setdefault('checks', []).append({'origin': a.origin, 'url': a.url, 'tier': a.tier, 'value': a.value,
                                       'agrees': a.agrees == 'yes', 'opened': a.opened == 'yes', 'at': iso(now()), 'note': a.note or ''})
    if a.load_bearing:
        c['load_bearing'] = True
    save_claims(a.folder, rows)
    n = independent_agreeing(c)
    need = 5 if c.get('load_bearing') else 3
    msg = f'{a.id}: {n} of {need} independent agreeing checks.'
    if a.agrees != 'yes':
        msg += ' This check DISAGREES: search more sources; the original document decides (resolve), or eliminate.'
    print(msg)


def cmd_resolve(a):
    rows = load_claims(a.folder)
    c = find(rows, a.id)
    c['resolution'] = a.text
    c['resolved_at'] = iso(now())
    save_claims(a.folder, rows)
    print(f'{a.id}: resolution recorded. It still needs its check count.')


def cmd_note(a):
    log = load_log(a.folder)
    if len(a.text.strip()) < 15:
        sys.exit('A note must say what real work was done (the source, the layer, what was found).')
    log.setdefault('notes', []).append({'at': iso(now()), 'text': a.text.strip()})
    save_log(a.folder, log)
    print('Logged.')


def cmd_eliminate(a):
    rows = load_claims(a.folder)
    c = find(rows, a.id)
    c['status'] = 'ELIMINATED'
    c['eliminated_reason'] = a.reason
    c['eliminated_at'] = iso(now())
    save_claims(a.folder, rows)
    print(f'{a.id}: ELIMINATED ({a.reason}). It must not appear in the brief or the script.')


def report(folder, log):
    rows = load_claims(folder)
    el = active_minutes(log, rows)
    wall = elapsed_min(log)
    work, other = work_share(log, rows)
    print(f'Worked minutes: {el:.0f} (wall clock {wall:.0f}; idle time never counts), minimum {log["min_minutes"]}, cap {log["max_minutes"]}. '
          f'Actions logged: {work} checking, {other} notes and layers.')
    bad = []
    for r in rows:
        ok, why = claim_state(r)
        if not ok and why != 'eliminated':
            bad.append((r.get('id'), why))
    n_el = sum(1 for r in rows if str(r.get('status', '')).upper().startswith('ELIMINATED'))
    print(f'Claims: {len(rows)}; ready {len(rows) - n_el - len(bad)}; eliminated {n_el}; not yet clear {len(bad)}.')
    for cid, why in bad:
        print(f'  {cid}: {why}')
    return el, bad


def print_do_now(folder):
    print('DO NOW (real work, in this order; log every action; never wait, sleep or end the turn):')
    for i, line in enumerate(do_now(load_claims(folder))[:12], 1):
        print(f'  {i}. {line}')


def cmd_status(a):
    log = load_log(a.folder)
    el, bad = report(a.folder, log)
    if el < log['min_minutes']:
        print(f'{log["min_minutes"] - el:.0f} worked minutes still needed.')
        print_do_now(a.folder)
    elif el >= log['max_minutes'] and bad:
        print('Cap reached: eliminate every claim that is not yet clear (research_guard.py eliminate ...).')


def cmd_finish(a):
    log = load_log(a.folder)
    el, bad = report(a.folder, log)
    rows = load_claims(a.folder)
    work, other = work_share(log, rows)
    if el < log['min_minutes']:
        print(f'HOLD: {log["min_minutes"] - el:.0f} worked minutes still needed of the {log["min_minutes"]} minute minimum. '
              'Waiting does not count: only logged work moves the clock.')
        print_do_now(a.folder)
        sys.exit(1)
    if work < other:
        print(f'HOLD: only {work} checking actions against {other} notes and layers. At least half of the logged work must be real checks.')
        print_do_now(a.folder)
        sys.exit(1)
    if bad:
        print('HOLD: some claims are not yet clear. Check them further now, or eliminate them, then finish again.')
        print_do_now(a.folder)
        sys.exit(1)
    log['finished_at'] = iso(now())
    save_log(a.folder, log)
    print(f'Finished at minute {el:.0f}. Now write brief.json and run make_brief.py.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('start'); s.add_argument('folder'); s.add_argument('--format', choices=['reel', 'longform'], required=True)
    s.add_argument('--minutes', type=float, default=None); s.add_argument('--category', required=True); s.add_argument('--force', action='store_true')
    s.set_defaults(f=cmd_start)
    s = sub.add_parser('layer'); s.add_argument('folder'); s.add_argument('layer'); s.add_argument('note', nargs='?', default=''); s.set_defaults(f=cmd_layer)
    s = sub.add_parser('check'); s.add_argument('folder'); s.add_argument('id'); s.add_argument('--origin', required=True); s.add_argument('--url', default='')
    s.add_argument('--tier', type=int, default=2); s.add_argument('--value', default=''); s.add_argument('--agrees', choices=['yes', 'no'], required=True)
    s.add_argument('--opened', choices=['yes', 'no'], default='no'); s.add_argument('--note', default=''); s.add_argument('--load-bearing', action='store_true')
    s.set_defaults(f=cmd_check)
    s = sub.add_parser('resolve'); s.add_argument('folder'); s.add_argument('id'); s.add_argument('text'); s.set_defaults(f=cmd_resolve)
    s = sub.add_parser('eliminate'); s.add_argument('folder'); s.add_argument('id'); s.add_argument('reason'); s.set_defaults(f=cmd_eliminate)
    s = sub.add_parser('note'); s.add_argument('folder'); s.add_argument('text'); s.set_defaults(f=cmd_note)
    s = sub.add_parser('status'); s.add_argument('folder'); s.set_defaults(f=cmd_status)
    s = sub.add_parser('finish'); s.add_argument('folder'); s.set_defaults(f=cmd_finish)
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()

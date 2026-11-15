"""Patch make_page.py for review round 1 (routes line, plain words, P caveat, rough chip, sources, no-topic reason)."""
from pathlib import Path

P = Path(r"<repo>/.claude/skills/nukeit-topic-finder/scripts/make_page.py")
s = P.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)


# 1. chips: rough marker on the card face
rep('''    out.append(f'<span class="chip">{"Long" if t["format"] == "long" else "Short"}</span>')
    return '<div class="chips">' + "".join(out) + "</div>"''',
    '''    out.append(f'<span class="chip">{"Long" if t["format"] == "long" else "Short"}</span>')
    if t.get("rough"):
        out.append('<span class="chip rough">Rough: web search only</span>')
    return '<div class="chips">' + "".join(out) + "</div>"''')

# 2. details: P caveat, no centred score, plain timing, one analyst line
rep('''    parts.append(f'<p><b>Psychology score (P):</b> {t["p_score"]:.0f} of 100, '
                 f'{"long-form" if w_long else "Shorts"} weights. Top fifth for us: {"yes" if lg["p_top_fifth"] else "no"}. '
                 'This score sorts the passing topics, because its top ideas beat chance in testing: on business channels '
                 f'34 in 100 of its top ideas became big hits, against 23 in 100 overall {C.link("M1")}. '
                 '<span class="lab">JUDGMENT (rubric scores by Claude)</span></p>')
    views_note = (f'centred score {m["centred_lr"]:+.3f}; middle {m["multiple"]:.2f}x our usual; '
                  f'{tm.in_10(m["p_2x"])} ideas like this became big hits; ' if t["format"] == "long"
                  else "our usual Shorts odds (no idea score predicted Shorts in testing); ")''',
    '''    off = (" Scorer offsets from the 45 anchor titles were applied (Claude's raw score "
           f'{t.get("p_score_raw", t["p_score"]):.0f}).') if t.get("scorer_offsets_used") else ""
    parts.append(f'<p><b>Psychology score (P):</b> {t["p_score"]:.0f} of 100, '
                 f'{"long-form" if w_long else "Shorts"} weights.{off} P sorts today\\'s ideas. Its test result came from '
                 'blind scores of titles alone, and Claude scored these ideas after reading about them, so treat P as a '
                 f'rough guide {C.link("M1")}. '
                 '<span class="lab">JUDGMENT (rubric scores by Claude)</span></p>')
    views_note = (f'the middle is about {m["multiple"]:.1f}x our usual; '
                  f'{tm.in_10(m["p_2x"])} ideas like this became big hits; ' if t["format"] == "long"
                  else "our usual Shorts odds (no idea score predicted Shorts in testing); ")
    analyst = []''')

rep('''        notes = (" " + "; ".join(tim["notes"]) + ".") if tim["notes"] else ""
        parts.append(f'<p><b>Timing:</b> {clean(tim["decision"])}. {clean(tim["method"])}. {clean(extra)} {clean(notes)} '
                     f'{C.link("M2")} <span class="lab">{clean(tim["label"])}</span></p>')''',
    '''        notes = (" Notes: " + "; ".join(tim["notes"]) + ".") if tim["notes"] else ""
        q = tim.get("p_quarter")
        chance = (f' Still at a tenth of the peak: {tm.in_10(tim["p_publish"])}'
                  + (f'; at a quarter: {tm.in_10(q)}' if q is not None else "") + "." if tim.get("p_publish") is not None else "")
        parts.append(f'<p><b>Timing:</b> {clean(tim["decision"])}. {clean(tim["method"])}.{clean(chance)} {clean(extra)} {clean(notes)} '
                     f'{C.link("M2")} <span class="lab">{clean(tim["label"])}</span></p>')
        if tim.get("analyst"):
            analyst.append("timing " + tim["analyst"])''')

rep('''    parts.append('<div class="tbl"><table><tr><th>Driver</th><th>0 to 3</th><th>Why (JUDGMENT)</th></tr>' + drv + "</table></div>")
    parts.append("</div>")''',
    '''    parts.append('<div class="tbl"><table><tr><th>Driver</th><th>0 to 3</th><th>Why (JUDGMENT)</th></tr>' + drv + "</table></div>")
    if t["format"] == "long" and m.get("centred_lr") is not None:
        analyst.insert(0, f'views model centred score {m["centred_lr"]:+.3f}')
    if analyst:
        parts.append(f'<p class="meta">For the analyst: {clean("; ".join(analyst))}.</p>')
    parts.append("</div>")''')

# 3. card: Why it will work as a list
rep('''    why = " ".join(C.text(x if x.rstrip().endswith((".", "?", "!", "]")) else x.rstrip() + ".") for x in L["why_it_works"])
    rows = [row("Why it will work", why),''',
    '''    why = "<ul>" + "".join(f"<li>{C.text(x)}</li>" for x in L["why_it_works"]) + "</ul>"
    rows = [row("Why it will work", why),''')

# 4. routes line
rep('''def routes_line(scored):
    bits = []
    shown = set(scored["page"]["cards"]) | set(scored["page"]["shorts"])
    for r in ("R1", "R2", "R3"):
        x = scored["routes"][r]
        if x["picks"]:
            bits.append(f'{x["name"]} {x["picks"]}')
        else:
            note = x.get("note") or "nothing passed today"
            bits.append(f'{x["name"]}: nothing today ({note})')
    del shown
    return "Routes: " + "; ".join(bits) + "."''',
    '''def _plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def routes_line(scored):
    """Job A only. Per route: cards shown, plus passing ideas cut by the page limit; 'nothing today' only when no
    idea on that route passed (review round 1: a Tamil Nadu GO cut by the limit is not 'nothing')."""
    if scored.get("job") != "A":
        return ""
    bits = []
    for r in ("R1", "R2", "R3"):
        x = scored["routes"][r]
        hidden = []
        if x.get("hidden_go"):
            hidden.append(f'{x["hidden_go"]} GO')
        if x.get("hidden_maybe"):
            hidden.append(f'{x["hidden_maybe"]} MAYBE')
        below = (" and ".join(hidden) + " below the page limit (see Also checked)") if hidden else ""
        if x["picks"]:
            bits.append(f'{x["name"]} {x["picks"]} shown' + (f", plus {below}" if below else ""))
        elif below:
            bits.append(f'{x["name"]}: {below}')
        else:
            note = x.get("note") or ("every idea dropped; see Also checked" if x.get("candidates") else "no idea found")
            bits.append(f'{x["name"]}: nothing today ({note.rstrip(".")})')
    return "Routes: " + "; ".join(bits) + "."''')

# 5. render: routes only for job A, no-topic reason, source link text, footer
rep('''    out.append(f'<p class="meta">{clean(routes_line(scored))}</p></header>')
    if not cards and not shorts:
        np_ = scored["next_peg"]
        reason = "No topic passed every check today"
        drops = scored["page"]["also_checked"]
        if drops:
            reason += f'; {len(drops)} checked, see below'
''',
    '''    rl = routes_line(scored)
    out.append((f'<p class="meta">{clean(rl)}</p>' if rl else "") + "</header>")
    if not cards and not shorts:
        np_ = scored["next_peg"]
        reason = no_topic_reason(scored)
''')

rep('''        where = s.get("url") or s.get("file") or ""
        link = (f'<a href="{html.escape(where, quote=True)}">{clean(where)}</a>' if where.startswith("http") else clean(where))''',
    '''        where = s.get("url") or s.get("file") or ""
        link = (f'<a href="{html.escape(where, quote=True)}">{clean(link_text(where))}</a>' if where.startswith("http")
                else "File in our repo: " + clean(where))''')

rep('''    out.append('<footer>EVIDENCE means a number from data with a source. JUDGMENT means our reading. '
               'Confidence is High, Medium or Low, never sure. Views are a range, not a promise.</footer>')''',
    '''    out.append('<footer>EVIDENCE means a number from data with a source. JUDGMENT means our reading. '
               '"Still wanted" means interest on publish day is at least a tenth of the trend\\'s peak. '
               'Confidence is High, Medium or Low, never sure. Views are a range, not a promise.</footer>')''')

rep('''def _first_sentence(s, n=220):''',
    '''def link_text(url):
    """Short visible text for a link: the site name (long Google News redirect links read 'Google News link')."""
    host = url.split("/")[2] if "://" in url else url
    host = host[4:] if host.startswith("www.") else host
    if host == "news.google.com":
        return "Google News link"
    return host


def no_topic_reason(scored):
    """One reason for 'No topic for today', from the step where most ideas dropped."""
    drops = [a for a in scored["page"]["also_checked"] if a.get("step") and a["step"] != "Page limit"]
    if not drops:
        return "We found no idea worth checking today" if not scored["topics"] else "No topic passed every check today"
    by = {}
    for a in drops:
        by.setdefault(a["step"], []).append(a)
    step, items = max(by.items(), key=lambda kv: (len(kv[1]), -int(kv[0].split()[1]) if kv[0].split()[1].isdigit() else 0))
    why = _first_sentence(items[0]["reason"], 110).rstrip(".")
    if len(items) == len(drops):
        return f"All {len(drops)} ideas we checked stopped at {step}; for example: {why}"
    return f"Most ideas stopped at {step} ({len(items)} of {len(drops)}); for example: {why}"


def _first_sentence(s, n=220):''')

P.write_text(s, encoding="utf-8")
print("patched make_page.py")

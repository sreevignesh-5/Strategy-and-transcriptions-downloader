"""Turn scored.json into the short topics page (HTML, optional PDF). House style is enforced here, in code:
no em or en dashes (stripped like make_brief.py's clean()), no emojis or icons, sources only at the end.

Usage:
  python make_page.py [scored.json] [--out FILE] [--out-dir DIR] [--pdf] [--run-date YYYY-MM-DD]

  scored.json   default: <run folder>/scored.json for --run-date (else TF_RUN_DATE, else today; if missing and no
                date was given, the newest run folder of the last 2 days)
  --out FILE    default: channels/nukeit/briefs/topic_finder/<date>_topics.html in the repo, else next to the output
  --pdf         also write a PDF: Python Playwright, then Node Playwright, else say "open it and print to PDF"

The page (lead design decision 1): a top line; up to 3 long cards and up to 4 Shorts lines; "Also checked" with the
step each dropped topic stopped at; every source in one numbered list at the end; "No topic for today" when nothing
passes. Python 3.11, standard library only.
"""
import argparse
import html
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
import tf_model as tm  # noqa: E402

EMOJI = re.compile("[\U0001F000-\U0001FAFF\U0001F1E6-\U0001F1FF\u2600-\u27bf\u2b00-\u2bff\ufe0f\u200d\u2190-\u21ff\u25a0-\u25ff]")
DASHES = {"\u2014": ", ", "\u2013": " to ", "\u2012": ", ", "\u2015": ", "}
CITE = re.compile(r"\[(S\d+|M\d+)\]")
DRIVER_NAMES = {"D1": "Curiosity gap", "D2": "Self-relevance", "D3": "Money at stake", "D4": "Hidden system (who profits)",
                "D5": "Mass passion", "D6": "Surprise flip", "D7": "Strong feeling", "D8": "Shareable fact",
                "D9": "Pride", "D10": "People and conflict", "D11": "Practical use", "D12": "Staying power"}
STATUS_CLASS = {"pass": "ok", "weak": "weak", "fail": "bad", "skip": ""}
# Words a 10-year-old would not know, with the plain swap (references/plain_words.md section 3). make_page.py warns when
# one sits on a card face (outside Details and Sources); Claude then rewrites that line in candidates.json.
JARGON = {"MCA": "company filings", "TIDCO": "the Tamil Nadu government's company", "TN": "Tamil Nadu",
          "TN's": "Tamil Nadu's", "NBFC": "loan company", "NBFCs": "loan companies", "AUC": "(keep it in Details)",
          "SPH": "snack spend per viewer", "ATP": "average ticket", "YoY": "on a year", "CAGR": "growth a year",
          "EBITDA": "profit before some costs", "filed numbers": "numbers from company reports",
          "floor": "(keep it in Details)", "baseline": "normal level", "wallet stake": "money link to Tamil viewers",
          "self-relevance": "about our viewers' own life"}
STATUS_WORD = {"pass": "Pass", "weak": "Weak", "fail": "Fail", "skip": "Not needed"}


def strip_style(s):
    """Remove em and en dashes (house rule, like make_brief.py clean()) and emojis or icons."""
    s = "" if s is None else str(s)
    for k, v in DASHES.items():
        s = s.replace(k, v)
    s = EMOJI.sub("", s)
    return re.sub(r"[ \t]{2,}", " ", s).strip()


def clean(x):
    return html.escape(strip_style(x))


class Cites:
    """Numbers sources in order of first use on the page; every source is listed at the end."""

    def __init__(self, sources):
        self.src = {s["id"]: s for s in sources}
        self.order = []

    def n(self, sid):
        if sid not in self.src:
            return None
        if sid not in self.order:
            self.order.append(sid)
        return self.order.index(sid) + 1

    def link(self, sid):
        k = self.n(sid)
        return f'<a href="#src-{k}">[{k}]</a>' if k else ""

    def text(self, s):
        """Escape and clean the text, then turn [S3] or [M1] into numbered links."""
        out = clean(s)
        return CITE.sub(lambda m: self.link(m.group(1)) or "", out)

    def ids(self, ids):
        return " ".join(self.link(i) for i in ids if i in self.src)

    def all_in_order(self):
        for sid in self.src:
            self.n(sid)
        return [self.src[i] for i in self.order]


def when_label(t):
    """NOW, TIMELESS, or (review round 3) TIMELESS with a news hook when the news curve is too small to be a trend."""
    if t["kind"] != "NOW":
        return "TIMELESS"
    by = tm.date_words(t["publish_by"])
    if (t.get("timing") or {}).get("too_small"):
        return f"TIMELESS, news hook (publish by {by})"
    return f"NOW, publish by {by}"


def chips(t):
    v = t["verdict"]
    out = [f'<span class="chip {"go" if v == "GO" else "maybe"}">{v}</span>']
    if t["kind"] == "NOW":
        out.append(f'<span class="chip {"time" if (t.get("timing") or {}).get("too_small") else "now"}">'
                   f'{clean(when_label(t))}</span>')
    else:
        out.append('<span class="chip time">TIMELESS</span>')
    out.append(f'<span class="chip">{clean(t["route_name"])}</span>')
    out.append(f'<span class="chip">{clean(t["pillar_name"])}</span>')
    out.append(f'<span class="chip">{"Long" if t["format"] == "long" else "Short"}</span>')
    if t.get("rough"):
        out.append('<span class="chip rough">Rough: web search only</span>')
    return '<div class="chips">' + "".join(out) + "</div>"


def row(label, inner):
    return f'<div class="ln"><b>{clean(label)}</b>{inner}</div>'


def details(t, C, extra="", inline=False):
    parts = ['<div class="in">', extra]
    parts.append('<div class="tbl"><table><tr><th>Step</th><th>Result</th><th>Why</th><th>Label</th></tr>')
    for s in t["steps"]:
        res = STATUS_WORD.get(s["status"], s["status"])
        if s["step"] == 2:
            g = s["gates"]
            res += f' (G1 {g["G1_fit"]}, G2 {g["G2_safety"]}, G3 {g["G3_data"]}, G4 {g["G4_format"]})'
        if s["step"] == 4 and s.get("verdict"):
            res += f' ({s["verdict"]})'
        if s["step"] == 5:
            res += f' (level {s["level"]})'
        cls = STATUS_CLASS.get(s["status"], "")
        parts.append(f'<tr><td>{clean(tm.STEP_NAMES[s["step"]])}</td><td class="{cls}">{clean(res)}</td>'
                     f'<td>{C.text(s["reason"])}</td><td class="lab">{clean(s["label"])}</td></tr>')
    parts.append("</table></div>")
    m = t["model"]
    lg = t["long_model_log"]
    w_long = t["p_format"] == "long"
    if t.get("scorer_offsets_used"):
        how = (f" Scorer offsets from the 45 anchor titles were applied (Claude's raw score "
               f'{t.get("p_score_raw", t["p_score"]):.0f}). P was tested on blind scores of titles alone; the drivers '
               "should be scored blind too (title and angle first), and the offsets put them on that scale.")
    else:
        how = (" No scorer calibration was used, so P sits on Claude's own scale, while it was tested on blind scores "
               "of titles alone; the 55 and 40 bands are rough.")
    parts.append(f'<p><b>Psychology score (P):</b> {t["p_score"]:.0f} of 100, '
                 f'{"long-form" if w_long else "Shorts"} weights.{how} P sorts today\'s ideas. Its top fifth passed our '
                 'upside rule on business channels, but on the newest videos it ranked ideas no better than a coin, so '
                 f'treat P as a rough guide {C.link("M1")}. '
                 '<span class="lab">JUDGMENT (rubric scores by Claude)</span></p>')
    views_note = (f'the middle is about {m["multiple"]:.1f}x our usual; '
                  f'{tm.in_10(m["p_2x"])} ideas like this became big hits; ' if t["format"] == "long"
                  else "our usual Shorts odds (no idea score predicted Shorts in testing); ")
    analyst = []
    parts.append(f'<p><b>Views model:</b> {clean(views_note)} confidence {clean(m["confidence"])}, because '
                 f'{clean(t["card"]["confidence_why"])} ({clean(m["confidence_reason"])}) {C.link("M1")} '
                 '<span class="lab">EVIDENCE (weak: it barely beats a coin)</span></p>')
    parts.append(f'<p><b>Sources for this idea:</b> {C.ids(t["source_ids"])}</p>')
    if t["timing"]:
        tim = t["timing"]
        extra = ""
        cc = tim.get("cross_checks") or {}
        if "day2_table" in cc:
            d = cc["day2_table"]
            extra += f' Day-2 table: {tm.in_10(d["p14_after_peak"])} still wanted 14 days after the peak (n {d["n"]}).'
        if "points_rule" in cc:
            pr = cc["points_rule"]
            extra += f' Points rule: {pr["points"]} points, {tm.in_10(pr["p14"])} at +14 days (tuned on all the data, so optimistic).'
        notes = (" Notes: " + "; ".join(tim["notes"]) + ".") if tim["notes"] else ""
        q = tim.get("p_quarter")
        chance = (f' Still at a tenth of the peak: {tm.in_10(tim["p_publish"])}'
                  + (f'; at a quarter: {tm.in_10(q)}' if q is not None else "") + "." if tim.get("p_publish") is not None else "")
        parts.append(f'<p><b>Timing:</b> {clean(tim["decision"])}. {clean(tim["method"])}.{clean(chance)} {clean(extra)} {clean(notes)} '
                     f'{C.link("M2")} <span class="lab">{clean(tim["label"])}</span></p>')
        if tim.get("analyst"):
            analyst.append("timing " + tim["analyst"])
    sat = t["saturation"]
    nums = sat.get("numbers") or {}
    snum = ""
    if nums.get("relevance") and nums.get("this_year"):
        r, y = nums["relevance"], nums["this_year"]
        snum = (f' Tamil long videos found: {r["n_tamil"]} (median {tm.views_words(r["median_views_tamil"])} views); '
                f'this year: {y["n_tamil"]} (median {tm.views_words(y["median_views_tamil"])}, '
                f'{y["n_tamil_100k"]} over 1 lakh).')
    inline = set(re.findall(r"\[(S\d+)\]", sat["why"]))
    parts.append(f'<p><b>Saturation:</b> {clean(sat["verdict"])}. {clean(snum)} {C.text(sat["why"])} '
                 f'{C.ids([i for i in sat.get("source_ids", []) if i not in inline])}</p>')
    dem = t["demand"]
    items = "".join(f'<li>{clean(e["kind"].replace("_", " "))}: {C.text(e["text"])} {C.ids(e["source_ids"])}</li>'
                    for e in dem["evidence"])
    o = dem.get("outlier")
    if o:
        items += (f'<li>outlier: {clean(o["title"])} ({clean(o["channel"])}, {clean(tm.date_words(o["date"], True))}) at '
                  f'{o["multiple"]:.1f}x its channel\'s usual {C.ids(o["source_ids"])}</li>')
    parts.append(f'<p><b>Demand proof, level {t["demand_level"]}:</b></p><ul>{items or "<li>none found</li>"}</ul>')
    parts.append(f'<p><b>Who profits:</b> {C.text(t["value"]["who_profits"])}</p>')
    vals = ", ".join(f'{v} {tm.VALUE_NAMES[v]}' for v in sorted(set(t["value"]["values"]), key=lambda x: int(x[1:])))
    parts.append(f'<p><b>Viewer values:</b> {clean(vals)} <span class="lab">JUDGMENT</span></p>')
    drv = "".join(f'<tr><td>{d} {clean(DRIVER_NAMES[d])}</td><td>{t["drivers"][d]["score"]}</td>'
                  f'<td>{C.text(t["drivers"][d]["why"])}</td></tr>' for d in tm.DRIVERS)
    parts.append('<div class="tbl"><table><tr><th>Driver</th><th>0 to 3</th><th>Why (JUDGMENT)</th></tr>' + drv + "</table></div>")
    if t["format"] == "long" and m.get("centred_lr") is not None:
        analyst.insert(0, f'views model centred score {m["centred_lr"]:+.3f}')
    if analyst:
        parts.append(f'<p class="meta">For the analyst: {clean("; ".join(analyst))}.</p>')
    parts.append("</div>")
    cls = ' class="inl"' if inline else ""
    return f"<details{cls}><summary>Show details</summary>" + "".join(parts) + "</details>"


def card(t, i, C):
    L = t["card"]
    why = "<ul>" + "".join(f"<li>{C.text(x)}</li>" for x in L["why_it_works"]) + "</ul>"
    rows = [row("Why it will work", why),
            row("Curiosity point", C.text(L["curiosity"])),
            row("What viewers get", C.text(L["viewer_gets"]))]
    if L.get("still_hot"):
        rows.append(row("Still hot on publish day?", C.text(L["still_hot"])))
    rows.append(row("Enough for a long video?", C.text(L["long_enough"])))
    rows.append(row("Likely views", C.text(L["likely_views"])))
    rows.append(row("Careful", C.text(L["careful"])))
    return (f'<article class="card" id="{clean(t["id"])}">{chips(t)}<h2><span class="n">{i}</span>{clean(t["title"])}</h2>'
            f'{"".join(rows)}{details(t, C)}</article>')


def short_line(t, i, C):
    """One compact Short: title, labels, the curiosity point and likely views; the rest sits in Details."""
    L = t["card"]
    when = when_label(t)
    more = [("What viewers get", L["viewer_gets"])]
    if L.get("still_hot"):
        more.append(("Still hot on publish day?", L["still_hot"]))
    more += [("Why a Short", L["long_enough"]), ("Careful", L["careful"]), ("Likely views", L["likely_views"])]
    extra = "".join(f"<p><b>{clean(k)}:</b> {C.text(v)}</p>" for k, v in more)
    return (f'<li><b>{clean(t["title"])}</b> <span class="meta">({clean(t["verdict"])}, {clean(when)}, '
            f'{clean(t["route_name"])})</span> {C.text(L["curiosity"])} {C.text(L["likely_short"])}'
            f' {details(t, C, extra, inline=True)}</li>')


def top_line(scored):
    s = scored["summary"]
    parts = []
    if s["shown_go"]:
        parts.append(f'{s["shown_go"]} to make')
    if s["shown_maybe"]:
        parts.append(f'{s["shown_maybe"]} maybe')
    mix = []
    hook = s.get("shown_news_hook", 0)   # review round 3: a too-small news curve is told as a timeless story
    tied, timeless = s["shown_now"] - hook, s["shown_timeless"] + hook
    if tied:
        mix.append(f'{tied} tied to news')
    if timeless:
        mix.append(f'{timeless} timeless' + (f' ({hook} with a news hook)' if hook else ''))
    d = tm.date_words(scored["run_date"], True)
    shorts_none = (shorts_none_line(scored) + " ") if (not scored["page"]["shorts"] and scored.get("job") == "A"
                                                        and scored.get("formats", "both") != "long") else ""
    return (", ".join(parts) + ". " + (", ".join(mix) + ". " if mix else "") + shorts_none
            + f'Checked {d}. Model {scored["model_version"]}.')


def _plural(n, word):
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
        below = (" and ".join(hidden) + " not shown") if hidden else ""
        if x["picks"]:
            bits.append(f'{x["name"]}: {x["picks"]} shown' + (f", {below}" if below else ""))
        elif below:
            bits.append(f'{x["name"]}: {below} (see Also checked)')
        else:
            note = x.get("note") or ("every idea dropped; see Also checked" if x.get("candidates") else "no idea found")
            bits.append(f'{x["name"]}: nothing today ({note.rstrip(".")})')
    return "Routes: " + "; ".join(bits) + "."


LISTEN_NAMES = (("youtube_comments", "YouTube comments"), ("reddit", "Reddit"), ("instagram", "Instagram"),
                ("trends_news", "Trends and news"))


def _status_word(text):
    low = str(text).strip().lower()
    if low.startswith(("skipped", "not run", "not checked")):
        return "skipped"
    if any(w in low for w in ("stopped", "429", "blocked", "not read", "not reached", "partly", "failed", " of 4 ")):
        return "partly read"
    return "read"


def listening_line(scored):
    L = scored["listening"]
    return "Listening: " + "; ".join(f"{name} {L[k]}" for k, name in LISTEN_NAMES) + "."


def listening_html(scored):
    """One short status line (read, partly read, skipped) that opens to the full listening notes."""
    L = scored["listening"]
    summ = "Listening: " + "; ".join(f"{name}: {_status_word(L[k])}" for k, name in LISTEN_NAMES) + "."
    full = "".join(f"<li>{clean(name)}: {clean(L[k])}</li>" for k, name in LISTEN_NAMES)
    return f'<details class="listen"><summary>{clean(summ)}</summary><ul>{full}</ul></details>'



def render(scored):
    sources = list(scored["sources"]) + list(scored["model_sources"])
    C = Cites(sources)
    by = {t["id"]: t for t in scored["topics"]}
    d_full = tm.date_words(scored["run_date"], True)
    out = ["<header>"]
    if scored.get("example"):
        out.append('<p class="example">EXAMPLE: test data to check the page. Not a real pick list.</p>')
    out.append(f"<h1>NukeIt topics, {clean(d_full)}</h1>")
    cards, shorts = scored["page"]["cards"], scored["page"]["shorts"]
    if cards or shorts:
        out.append(f'<p class="sub">{clean(top_line(scored))}</p>')
    rl = routes_line(scored)
    out.append((f'<p class="meta">{clean(rl)}</p>' if rl else "") + "</header>")
    if not cards and not shorts:
        np_ = scored["next_peg"]
        reason = no_topic_reason(scored)
        out.append(f'<section class="empty"><h2>No topic for today</h2><p>{clean(reason)}.</p>'
                   f'<p>Next dated peg: {clean(np_["name"])}, {clean(tm.date_words(np_["date"], True))} '
                   f'{C.ids(np_["source_ids"])}</p></section>')
    for i, tid in enumerate(cards, 1):
        out.append(card(by[tid], i, C))
    if shorts:
        out.append('<section class="box"><h2>Shorts</h2><ol>' + "".join(short_line(by[t], i, C) for i, t in enumerate(shorts, 1))
                   + "</ol></section>")

    also = scored["page"]["also_checked"]
    if also:
        out.append(also_html(also, C))
    out.append(listening_html(scored))
    srcs = C.all_in_order()
    items = []
    for k, s in enumerate(srcs, 1):
        link = source_where(s.get("url") or s.get("file") or "")
        pub = f'{clean(s.get("publisher"))}, ' if s.get("publisher") else ""
        items.append(f'<li id="src-{k}">{pub}{clean(s["title"])}, {clean(tm.date_words(s["date"], True))}. {link}</li>')
    out.append('<section class="box sources"><h2>Sources</h2><ol>' + "".join(items) + "</ol></section>")
    out.append('<footer>EVIDENCE means a number from data with a source. JUDGMENT means our reading. '
               '"Still wanted" means interest on publish day is at least a tenth of the trend\'s peak. '
               'Confidence is High, Medium or Low, never sure. Views are a range, not a promise.</footer>')
    return "\n".join(out)


def shorts_none_line(scored):
    """Job A asked for Shorts too (the default) and none passed: say so in one line (review round 2)."""
    n, dropped = scored.get("shorts_checked", 0), scored.get("shorts_dropped", 0)
    if not n:
        return "No Shorts today (none was checked)."
    return f"No Shorts today ({n} checked, none passed)."


def short_title(title):
    """The title without the ' | In Tamil' tag (Also checked stays short)."""
    return re.sub(r"\s*\|\s*In Tamil\s*$", "", str(title).strip(), flags=re.I)


def also_html(also, C):
    """Also checked: one line for passing ideas below the page limit, then each dropped idea with its step and one
    reason."""
    lim = [a for a in also if a.get("step") == "Page limit"]
    drops = [a for a in also if a.get("step") != "Page limit"]
    items = []
    if lim:
        items.append("<li>Below the page limit: " + "; ".join(
            f'<b>{clean(short_title(a["title"]))}</b> ({clean(_short_limit(a))})' for a in lim) + ".</li>")
    for a in drops:
        items.append(f'<li><b>{clean(short_title(a["title"]))}</b> ({clean(a["step"])}): '
                     f'{C.text(_first_sentence(plain_reason(a["reason"]), 150))}</li>')
    return '<section class="box"><h2>Also checked</h2><ul>' + "".join(items) + "</ul></section>"


def plain_reason(reason):
    """The page drops the gate code ('G1 fit: ', 'G2 safety: ') and the driver score ('(scored 1 of 3, needs 2)') from a
    reason, so the line stays short and plain; scored.json keeps both."""
    out = re.sub(r"^G\d [a-z]+: ", "", str(reason))
    return re.sub(r" \(scored \d of 3, needs \d[^)]*\)", "", out)


def _short_limit(a):
    """'MAYBE, weak at Step 4 Saturation' becomes 'MAYBE, Step 4' (page length; the full reason is in scored.json)."""
    s = a.get("short") or a["reason"]
    return re.sub(r"weak at (Step \d+)\b[^,;)]*", r"\1", s)


# A repo file: the first word (up to a space or ";") is a path with a known file ending, or starts with one of our
# folders ("references/channel_card.md; ...", "channels/nukeit/..."). "Tata/Mistry notes" or "50/50 split" are notes.
REPO_FILE = re.compile(r"^(?:[\w.\-]+[/\\])*[\w.\-]+\.(?:md|json|jsonl|csv|tsv|html|py|txt|pdf)$|"
                       r"^\.?(?:claude|channels|strategy|operations|automations|references|assets|model|scripts|docs|"
                       r"data|research|archive|deliverables)[/\\]", re.I)
# Or any word is a file name of ours ("topic_finder research, 04_listening.md"); "Section 2.md" is too short to count.
FILE_NAME = re.compile(r"^(?=[\w\-]*[A-Za-z_])[\w\-]{3,}\.(?:md|json|jsonl|csv|tsv|html|py|txt|pdf)$", re.I)
WEB = re.compile(r"(?:https?://|www\.)", re.I)


def source_where(where):
    """Where a source lives, for the sources list: a link for a web page, "File in our repo:" only for a real path,
    "Note:" for anything else ("chat web search notes", "to read during research"), nothing when empty
    (claude.ai test, 15 Nov 2026: notes were labelled as repo files; review of 1.0.1: slashes in notes, bare www)."""
    where = str(where or "").strip()
    if not where:
        return ""
    if WEB.match(where) and " " not in where:
        url = where if re.match(r"https?://", where, re.I) else "https://" + where
        return f'<a href="{html.escape(url, quote=True)}">{clean(link_text(url))}</a>'
    words = [w.strip("().") for w in re.split(r"[\s;,]+", where) if w.strip("().")]
    repo = bool(words) and (REPO_FILE.search(words[0]) or any(FILE_NAME.match(w) for w in words))
    return ("File in our repo: " if repo else "Note: ") + clean(where)


def link_text(url):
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


def _first_sentence(s, n=220):
    s = strip_style(s)
    return s if len(s) <= n else s[:n - 3].rsplit(" ", 1)[0] + "..."


def page_html(scored):
    tpl_path = tc.skill_dir() / "assets" / "page_template.html"
    tpl = tpl_path.read_text(encoding="utf-8")
    title = f'NukeIt topics {tm.date_words(scored["run_date"], True)}'
    page = tpl.replace("{{TITLE}}", clean(title)).replace("{{CONTENT}}", render(scored))
    return page


def jargon_problems(page):
    """Jargon on the card faces (Details boxes and the Sources list are allowed to be technical)."""
    face = re.sub(r"<details.*?</details>", " ", page, flags=re.S)
    face = re.sub(r'<section class="box sources">.*?</section>', " ", face, flags=re.S)
    face = html.unescape(re.sub(r"<[^>]+>", " ", face))
    out = []
    for w, swap in JARGON.items():
        if re.search(r"(?<![\w'])" + re.escape(w) + r"(?![\w'])", face):
            out.append(f"'{w}' on a card face (say: {swap})")
    return out


def style_problems(page):
    """What the house style forbids on the page (used by selftest.py too)."""
    out = []
    for ch in ("\u2014", "\u2013"):
        if ch in page:
            out.append(f"page holds a dash U+{ord(ch):04X}")
    m = EMOJI.search(page)
    if m:
        out.append(f"page holds an emoji or icon U+{ord(m.group(0)):04X}")
    low = re.sub(r"<[^>]+>", " ", page).lower()
    for w in ("guaranteed", "will definitely", "100% sure", "sure shot"):
        if w in low:
            out.append(f"page says '{w}'")
    return out


def write_pdf(html_path):
    pdf = str(Path(html_path).with_suffix(".pdf"))
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            br = p.chromium.launch()
            pg = br.new_page()
            pg.goto(Path(html_path).resolve().as_uri())
            pg.pdf(path=pdf, format="A4", print_background=True,
                   margin={"top": "12mm", "bottom": "12mm", "left": "10mm", "right": "10mm"})
            br.close()
        return f"wrote {pdf}"
    except Exception:
        pass
    try:
        import shutil
        import subprocess
        node, npm = shutil.which("node"), shutil.which("npm")   # full paths: on Windows npm is npm.cmd
        if not node:
            raise RuntimeError("no node")
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
              "await p.goto(process.argv[1]);await p.pdf({path:process.argv[2],format:'A4',printBackground:true,"
              "margin:{top:'12mm',bottom:'12mm',left:'10mm',right:'10mm'}});await b.close();})();")
        env = dict(os.environ)
        if npm:
            env["NODE_PATH"] = subprocess.run([npm, "root", "-g"], capture_output=True, text=True, timeout=30).stdout.strip()
        r = subprocess.run([node, "-e", js, Path(html_path).resolve().as_uri(), pdf], env=env, capture_output=True,
                           text=True, timeout=120)
        if r.returncode == 0:
            return f"wrote {pdf} (node playwright)"
        raise RuntimeError("node playwright is not installed or failed")
    except Exception as e:
        return f"PDF skipped ({e.__class__.__name__}); open the HTML in a browser and print to PDF"


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scored", nargs="?")
    ap.add_argument("--out")
    ap.add_argument("--out-dir")
    ap.add_argument("--pdf", action="store_true")
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)
    if a.scored:
        spath = Path(a.scored)
    else:
        p0 = tc.Paths(date=a.run_date, out_dir=a.out_dir)
        spath = p0.run_dir / "scored.json"
        if not spath.is_file() and not a.run_date and not os.environ.get("TF_RUN_DATE"):
            alt = tc.newest_run_file(p0, "scored.json")
            if alt is not None:
                print(f"note: no scored.json for {p0.date}; using {alt} (a run that crossed midnight)")
                spath = alt
    try:
        scored = json.loads(spath.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: no scored file at {spath}; run score_topics.py first")
        return 1
    page = page_html(scored)
    probs = style_problems(page)
    if probs:
        print("ERROR: the page breaks the house style: " + "; ".join(probs))
        return 1
    for j in jargon_problems(page):
        print("WARN plain words: " + j + ". Rewrite that line in candidates.json and run score_topics.py again.")
    out = Path(a.out) if a.out else tc.Paths(date=scored["run_date"], out_dir=a.out_dir).page
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out}")
    if a.pdf:
        print(write_pdf(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())

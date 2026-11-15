"""Turn scored.json into the short topics page (HTML, optional PDF). House style is enforced here, in code:
no em or en dashes (stripped like make_brief.py's clean()), no emojis or icons, sources only at the end.

Usage:
  python make_page.py [scored.json] [--out FILE] [--out-dir DIR] [--pdf]

  scored.json   default: the run folder of today's run (tf_common.Paths)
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


def chips(t):
    v = t["verdict"]
    out = [f'<span class="chip {"go" if v == "GO" else "maybe"}">{v}</span>']
    if t["kind"] == "NOW":
        out.append(f'<span class="chip now">NOW, publish by {clean(tm.date_words(t["publish_by"]))}</span>')
    else:
        out.append('<span class="chip time">TIMELESS</span>')
    out.append(f'<span class="chip">{clean(t["route_name"])}</span>')
    out.append(f'<span class="chip">{clean(t["pillar_name"])}</span>')
    out.append(f'<span class="chip">{"Long" if t["format"] == "long" else "Short"}</span>')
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
    parts.append(f'<p><b>Psychology score (P):</b> {t["p_score"]:.0f} of 100, '
                 f'{"long-form" if w_long else "Shorts"} weights. Top fifth for us: {"yes" if lg["p_top_fifth"] else "no"}. '
                 'This score sorts the passing topics, because its top ideas beat chance in testing: on business channels '
                 f'34 in 100 of its top ideas became big hits, against 23 in 100 overall {C.link("M1")}. '
                 '<span class="lab">JUDGMENT (rubric scores by Claude)</span></p>')
    views_note = (f'centred score {m["centred_lr"]:+.3f}; middle {m["multiple"]:.2f}x our usual; '
                  f'{tm.in_10(m["p_2x"])} ideas like this became big hits; ' if t["format"] == "long"
                  else "our usual Shorts odds (no idea score predicted Shorts in testing); ")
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
        notes = (" " + "; ".join(tim["notes"]) + ".") if tim["notes"] else ""
        parts.append(f'<p><b>Timing:</b> {clean(tim["decision"])}. {clean(tim["method"])}. {clean(extra)} {clean(notes)} '
                     f'{C.link("M2")} <span class="lab">{clean(tim["label"])}</span></p>')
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
    parts.append("</div>")
    cls = ' class="inl"' if inline else ""
    return f"<details{cls}><summary>Show details</summary>" + "".join(parts) + "</details>"


def card(t, i, C):
    L = t["card"]
    why = " ".join(C.text(x if x.rstrip().endswith((".", "?", "!", "]")) else x.rstrip() + ".") for x in L["why_it_works"])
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
    when = f'NOW, publish by {tm.date_words(t["publish_by"])}' if t["kind"] == "NOW" else "TIMELESS"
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
    if s["shown_now"]:
        mix.append(f'{s["shown_now"]} tied to news')
    if s["shown_timeless"]:
        mix.append(f'{s["shown_timeless"]} timeless')
    d = tm.date_words(scored["run_date"], True)
    return (", ".join(parts) + ". " + (", ".join(mix) + ". " if mix else "")
            + f'Checked {d}. Model {scored["model_version"]}.')


def routes_line(scored):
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
    return "Routes: " + "; ".join(bits) + "."


def listening_line(scored):
    L = scored["listening"]
    return (f'Listening: YouTube comments {L["youtube_comments"]}; Reddit {L["reddit"]}; '
            f'Instagram {L["instagram"]}; Trends and news {L["trends_news"]}.')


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
    out.append(f'<p class="meta">{clean(routes_line(scored))}</p></header>')
    if not cards and not shorts:
        np_ = scored["next_peg"]
        reason = "No topic passed every check today"
        drops = scored["page"]["also_checked"]
        if drops:
            reason += f'; {len(drops)} checked, see below'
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
        out.append('<section class="box"><h2>Also checked</h2><ul>'
                   + "".join(f'<li><b>{clean(a["title"])}</b>: {clean(a["step"])}. {C.text(_first_sentence(a["reason"], 150))}</li>'
                             for a in also) + "</ul></section>")
    out.append(f'<p class="meta">{clean(listening_line(scored))}</p>')
    srcs = C.all_in_order()
    items = []
    for k, s in enumerate(srcs, 1):
        where = s.get("url") or s.get("file") or ""
        link = (f'<a href="{html.escape(where, quote=True)}">{clean(where)}</a>' if where.startswith("http") else clean(where))
        pub = f'{clean(s.get("publisher"))}, ' if s.get("publisher") else ""
        items.append(f'<li id="src-{k}">{pub}{clean(s["title"])}, {clean(tm.date_words(s["date"], True))}. {link}</li>')
    out.append('<section class="box sources"><h2>Sources</h2><ol>' + "".join(items) + "</ol></section>")
    out.append('<footer>EVIDENCE means a number from data with a source. JUDGMENT means our reading. '
               'Confidence is High, Medium or Low, never sure. Views are a range, not a promise.</footer>')
    return "\n".join(out)


def _first_sentence(s, n=220):
    s = strip_style(s)
    return s if len(s) <= n else s[:n - 3].rsplit(" ", 1)[0] + "..."


def page_html(scored):
    tpl_path = tc.skill_dir() / "assets" / "page_template.html"
    tpl = tpl_path.read_text(encoding="utf-8")
    title = f'NukeIt topics {tm.date_words(scored["run_date"], True)}'
    page = tpl.replace("{{TITLE}}", clean(title)).replace("{{CONTENT}}", render(scored))
    return page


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
    a = ap.parse_args(argv)
    spath = Path(a.scored) if a.scored else tc.Paths(out_dir=a.out_dir).run_dir / "scored.json"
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
    out = Path(a.out) if a.out else tc.Paths(date=scored["run_date"], out_dir=a.out_dir).page
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out}")
    if a.pdf:
        print(write_pdf(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())

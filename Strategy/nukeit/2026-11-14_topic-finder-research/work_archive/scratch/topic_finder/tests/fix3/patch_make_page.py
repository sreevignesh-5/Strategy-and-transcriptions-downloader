import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
P = SK + "/scripts/make_page.py"

patch(P, '''          "floor": "(keep it in Details)", "baseline": "normal level"}''',
         '''          "floor": "(keep it in Details)", "baseline": "normal level", "wallet stake": "money link to Tamil viewers",
          "self-relevance": "about our viewers' own life"}''', "jargon words")
patch(P, '''def chips(t):
    v = t["verdict"]
    out = [f'<span class="chip {"go" if v == "GO" else "maybe"}">{v}</span>']
    if t["kind"] == "NOW":
        out.append(f'<span class="chip now">NOW, publish by {clean(tm.date_words(t["publish_by"]))}</span>')
    else:''',
'''def when_label(t):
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
    else:''', "chips")
patch(P, '''    when = f'NOW, publish by {tm.date_words(t["publish_by"])}' if t["kind"] == "NOW" else "TIMELESS"''',
         '''    when = when_label(t)''', "short when")
patch(P, '''    mix = []
    if s["shown_now"]:
        mix.append(f'{s["shown_now"]} tied to news')
    if s["shown_timeless"]:
        mix.append(f'{s["shown_timeless"]} timeless')''',
'''    mix = []
    hook = s.get("shown_news_hook", 0)   # review round 3: a too-small news curve is told as a timeless story
    tied, timeless = s["shown_now"] - hook, s["shown_timeless"] + hook
    if tied:
        mix.append(f'{tied} tied to news')
    if timeless:
        mix.append(f'{timeless} timeless' + (f' ({hook} with a news hook)' if hook else ''))''', "top line")
patch(P, '''    for a in drops:
        items.append(f'<li><b>{clean(short_title(a["title"]))}</b> ({clean(a["step"])}): '
                     f'{C.text(_first_sentence(a["reason"], 150))}</li>')''',
'''    for a in drops:
        items.append(f'<li><b>{clean(short_title(a["title"]))}</b> ({clean(a["step"])}): '
                     f'{C.text(_first_sentence(plain_reason(a["reason"]), 150))}</li>')''', "also plain")
patch(P, '''def _short_limit(a):''',
'''def plain_reason(reason):
    """The page drops the gate code ('G1 fit: ', 'G2 safety: ') from a reason; scored.json keeps it."""
    return re.sub(r"^G\\d [a-z]+: ", "", str(reason))


def _short_limit(a):''', "plain_reason")
print("make_page done")

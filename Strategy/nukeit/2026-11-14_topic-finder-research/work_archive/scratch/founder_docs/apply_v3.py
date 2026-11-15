"""Apply the user's 14 Nov 2026 edits to the three founder page bodies and align them.
usage: python -I apply_v3.py   (run from anywhere; every change is asserted; keeps v2 backups)"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
here = Path(__file__).resolve().parent


def load(name):
    p = here / name
    t = p.read_text(encoding="utf-8")
    (here / name.replace(".body.html", ".body.v2.html")).write_text(t, encoding="utf-8", newline="\n")
    return p, t


def rep(t, old, new, label):
    assert t.count(old) == 1, f"{label}: expected 1 match, got {t.count(old)}"
    print("  ok:", label)
    return t.replace(old, new)


# ---------- 1. Strategy page: remove the "targets, not promises" line ----------
p1, s = load("1_strategy.body.html")
print("strategy page")
s = rep(s, "    <li>These are our targets, not promises.</li>\n", "", "remove 'targets, not promises'")
p1.write_text(s, encoding="utf-8", newline="\n")

# ---------- 2. Sree's page ----------
p2, a = load("2_sree.body.html")
print("Sree's page")
start = a.index('<section>\n  <div class="sec-top"><h2>This week</h2>')
end = a.index("</section>", start) + len("</section>\n\n")
assert "Share the team list" in a[start:end] and "Every week" not in a[start:end]
a = a[:start] + a[end:]
print("  ok: removed the whole 'This week' section (5 screenshotted items)")
a = rep(a, '<li><div><b>Write 1 long script,</b> 10 to 15 minutes.',
        '<li><div><b>Write 1 to 2 long scripts</b> (5 to 6 a month), 10 to 15 minutes each.', "align: 5 to 6 long scripts a month")
a = rep(a, "<li><div><b>Write the hooks for 4 standalone Shorts.</b></div></li>",
        "<li><div><b>Write the 4 standalone Shorts.</b></div></li>", "user text: Write the 4 standalone Shorts")
a = rep(a, "<b>Write the title and thumbnail idea</b> for the video 3 weeks ahead.",
        "<b>Write the title and thumbnail idea</b> for the video ahead.", "user text: for the video ahead")
a = rep(a, "    <li><div><b>Hand over each script in two columns:</b> voice on the left, visuals on the right. Then review the rough cut.</div></li>\n",
        "", "remove two-column hand-over")
a = rep(a, "<b>Monday review, 30 minutes.</b>", "<b>Friday review, 30 minutes.</b>", "user text: Friday review")
a = rep(a, "<li><div><b>4 long videos out.</b> No missed week.</div></li>",
        "<li><div><b>5 to 6 long videos out.</b> No missed week.</div></li>", "align: month 1 = 5 to 6 videos")
a = rep(a, "<li><div><b>Fix our Shorts hooks,</b> using the Shorts editor's note on where viewers swipe away.<span",
        "<li><div><b>Fix our Shorts hooks.</b><span", "align: the Shorts editor's note was removed")
a = rep(a, "so a bad week never breaks the slot.", "so a bad week never breaks our upload days.", "align: no 'slot'")
a = rep(a, "made for TV viewing. The weekly slot stays the same.", "made for TV viewing. It is one of our 5 to 6 that month.", "align: TV test inside 5 to 6")
p2.write_text(a, encoding="utf-8", newline="\n")

# ---------- 3. Team page ----------
p3, b = load("3_team.body.html")
print("team page")
drops = [
    ("Prabha: weekly slot", '    <li><span class="when">This week</span><div><b>Lock the weekly slot with me.</b> My pick to test: Friday, 6 PM.</div></li>\n'),
    ("Prabha: series name", '    <li><span class="when">This week</span><div><b>Pick the series name.</b> My pick: <span class="ta">யாருக்கு லாபம்?</span> (Who profits?)</div></li>\n'),
    ("Prabha: banner", '    <li><span class="when">This week</span><div><b>Approve the new banner and description:</b> Tamil, our promise, the upload day.</div></li>\n'),
    ("Prabha: second editor", '    <li><span class="when">Months 4 to 6</span><div><b>Hire a second editor or motion designer.</b></div></li>\n'),
    ("Prabha: first sponsor", '    <li><span class="when">Months 4 to 6</span><div><b>Our first sponsor, matched to the topic</b> (banks, fintech, insurance).<span class="why">Only after 12 weeks without a missed upload.</span></div></li>\n'),
    ("Prabha: next 6 months", '    <li><span class="when">Month 6</span><div><b>Decide the next 6 months with me:</b> the second series, and whether we go to 2 long videos a week.</div></li>\n'),
    ("Editor: two-column", '    <li><span class="when">Every week</span><div><b>Edit from my two-column script:</b> voice on the left, visuals on the right.</div></li>\n'),
    ("Editor: clear not fancy", '    <li><span class="when">Every week</span><div><b>Clear, not fancy:</b> chapters, maps, big numbers on screen, clean audio.</div></li>\n'),
    ("Editor: no film clips", '    <li><span class="when">Every week</span><div><b>No film clips or stills.</b> News footage under 10 to 15 seconds, only while we talk about it.</div></li>\n'),
    ("Editor: buffer", '    <li><span class="when">Months 4 to 6</span><div><b>Keep 2 finished videos in hand</b> as a buffer.</div></li>\n'),
    ("Shorts editor: why Shorts dropped", '    <li><span class="when">Month 1</span><div><b>Find why Shorts dropped.</b> Pull "viewed vs swiped away" for our last 30 Shorts and mark where viewers leave.</div></li>\n'),
]
for label, line in drops:
    b = rep(b, line, "", "remove " + label)

b = rep(b, '<li><span class="when">Every week</span><div><b>Say yes or no to the title and thumbnail</b> before I write the script.</div></li>',
        '<li><span class="when">Every week</span><div><b>Say yes or no to the title and thumbnail</b> before I write the script.'
        '<span class="why">Why: the title and thumbnail decide whether people click. If we agree on them first, I write the script to keep exactly that promise. '
        'If the title cannot pull people in, we drop the idea before we spend a week making it. On our channel, statement text on a thumbnail gets about 56K typical views, and question text about 9K.</span></div></li>',
        "explain: yes or no to title and thumbnail")
b = rep(b, '<li><span class="when">Months 2 and 3</span><div><b>Open two doors for us:</b> one shop owner and one factory, for our "real proof" videos.</div></li>',
        '<li><span class="when">Months 2 and 3</span><div><b>Open two doors for us:</b> one shop owner and one factory, for our "real proof" videos.'
        '<span class="why"><b>Shop video, "Where your ₹100 goes":</b> we visit a shop people go to every week, like a supermarket, a petrol bunk or a jewellery shop. '
        'We show a real bill on camera. The owner tells us where each rupee of it goes: cost, rent, staff, tax and profit.</span>'
        '<span class="why"><b>Factory video, "Inside a Tamil Nadu business":</b> we film how one product is made, step by step, and show who earns at each step until it reaches your hand.</span>'
        '<span class="why"><b>What I need from you:</b> the owner\'s yes to be filmed, and a date.</span>'
        '<span class="why">Why: new faceless channels made the shop idea with made-up owners and still got 2.2M views (a jewellery shop) and 1.1M (a petrol bunk). '
        'Gobinath\'s factory video on Mahindra has 1.8M. We do it with real people, which they cannot copy.</span></div></li>',
        "explain: real proof formats")
b = rep(b, "<b>Shoot on the fixed day,</b> so the editor gets 5 days.", "<b>Shoot on our fixed shoot days,</b> so the editor gets 5 days for each video.", "align: 5 to 6 videos a month")
b = rep(b, "<b>Rough cut 5 days before the slot.</b>", "<b>Rough cut 5 days before the upload day.</b>", "align: no 'slot'")
p3.write_text(b, encoding="utf-8", newline="\n")

# ---------- 4. cross-page consistency scan ----------
print("\nconsistency scan (should be empty or only the strategy page):")
pages = {"strategy": s, "sree": a, "team": b}
for word in ["slot", "Monday", "two-column", "1 long video a week", "4 long videos", "3 weeks ahead", "sponsor", "second editor",
             "not promises", "banner", "swipe", "12 to 13", "26 long", "30K or more"]:
    hits = [k for k, v in pages.items() if word.lower() in re.sub(r"<[^>]+>", " ", v).lower()]
    if hits:
        print(f"  '{word}': {hits}")
print("done")

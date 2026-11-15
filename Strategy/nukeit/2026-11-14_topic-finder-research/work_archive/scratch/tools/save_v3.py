"""Save the aligned founder pages (14 Nov 2026, v3) to the repo and align the plan README, history and memory.
usage: python -I save_v3.py <repo> <content_dir>   (every replacement is asserted)"""
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R, CONTENT = Path(sys.argv[1]), Path(sys.argv[2])
S = "Strategy/nukeit/2026-11-11_growth-strategy"
O = "Operations/nukeit/2026-11-14_six-month-action-points"


def edit(rel, old, new):
    p = R / rel
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, f"{rel}: expected 1 match, got {t.count(old)} for {old[:60]!r}"
    p.write_text(t.replace(old, new, 1), encoding="utf-8", newline="\n")
    print("edited", rel)


shutil.copy2(CONTENT / "NukeIt_6_Month_Strategy.html", R / S / "NukeIt_6_Month_Strategy.html")
for n in ("NukeIt_Sree_Action_Points.html", "NukeIt_Team_Action_Points.html"):
    shutil.copy2(CONTENT / n, R / O / n)
print("pages copied")

# plan README: align with the pages
edit(f"{O}/README.md", "- **Day-90 targets** (ours, not promises; from the strategy page):", "- **Day-90 targets** (from the strategy page):")
edit(f"{O}/README.md",
     "| 14 to 21 Nov 2026 | Lock the weekly slot and the series name. Package the next 4 topics. Cap teaser Shorts. Fix the channel page | Sree, Prabha, posting team | Slot and name agreed; 4 packages approved; channel page fixed |",
     "| 14 to 21 Nov 2026 | Fix the Instagram link and set a channel trailer. Tag every video Tamil; new playlists; end screens and links | Prabha, posting team | Channel page fixed |")
edit(f"{O}/README.md",
     "| Every week | 1 long video (10 to 15 minutes) on the slot, 4 standalone Shorts, Monday review | Sree (script), hosts, editors, designer, posting team | Upload on the slot; upload checklist ticked |",
     "| Every week | Long videos at 5 to 6 a month (10 to 15 minutes, at least 1 a week), 4 standalone Shorts, Friday review | Sree (scripts), hosts, editors, designer, posting team | Uploads on our fixed days; upload checklist ticked |")
edit(f"{O}/README.md",
     "| To mid Dec 2026 | 4 long videos. Idea bank. Shorts drop note. Thumbnail photo session | Sree, Shorts editor, hosts | No missed week; one-page Shorts note |",
     "| To mid Dec 2026 | 5 to 6 long videos. Idea bank. Shorts hooks fixed. Thumbnail photo session | Sree, hosts | No missed week |")
edit(f"{O}/README.md",
     "| To mid May 2027 | 2-video buffer. One 20 to 25 minute test a month. Second editor. First sponsor. Month 6 review | Sree, Prabha, long-form editor | The next 6 months are set |",
     "| To mid May 2027 | 2 scripts ahead. One 20 to 25 minute test a month (one of the 5 to 6). Second series chosen. Month 6 review | Sree | The next 6 months are set |")
edit(f"{O}/README.md", "access to shops and factories, hiring, sponsors |", "access to shops and factories |")
edit(f"{O}/README.md", "| Rough cut 5 days before the slot; clear visuals; no film clips |", "| Rough cut 5 days before the upload day |")
edit(f"{O}/README.md", "| 4 standalone Shorts a week; the Shorts drop note |", "| 4 standalone Shorts a week; Instagram Reels |")
edit(f"{O}/README.md", "- **When:** every Monday, 30 minutes (Sree). Day 90 and month 6 with Prabha.",
     "- **When:** every Friday, 30 minutes (Sree). Day 90 and month 6 with Prabha.")
edit(f"{O}/README.md", "| 2026-11-14 | Published the three pages as private links |",
     "| 2026-11-14 | The user's cuts and rewrites applied; all three pages aligned to 5 to 6 long videos a month and a Friday review; this README aligned | The user's call: remove the items they marked, rewrite 3 lines, and explain 2 of Prabha's items. Details in PROJECT_HISTORY item 33 |\n"
     "| 2026-11-14 | Published the three pages as private links |")

# strategy README: note the page change
edit(f"{S}/README.md", "\n## Next\n",
     "- **14 Nov 2026:** removed the line \"These are our targets, not promises.\" from the founder page (the user's call).\n\n## Next\n")

# history
item = """33. **Founder pages: the user's cuts and rewrites, then all three aligned (14 Nov 2026).**
    - User request: remove the marked items, apply 3 rewrites, explain 2 of Prabha's items, and align all three pages so nothing stands alone or contradicts another page.
    - **Strategy page:** removed "These are our targets, not promises."
    - **Sree's page:**
      - removed the whole "This week" section (lock the slot, lock the series name, pick 4 topics, stop teaser Shorts, share the team list) and "hand over each script in two columns";
      - the user's rewrites: "Write the 4 standalone Shorts.", "Write the title and thumbnail idea for the video ahead.", and "Friday review" (was Monday).
    - **Team page:**
      - removed from Prabha: lock the slot, pick the series name, approve the banner, hire a second editor, first sponsor, decide the next 6 months;
      - removed from the editor: two-column script, clear not fancy, no film clips, keep 2 finished videos;
      - removed from the Shorts editor: find why Shorts dropped.
    - **Explanations added on the team page:**
      - why Prabha says yes or no to the title and thumbnail first (the thought process);
      - the two "real proof" formats: a shop video "Where your ₹100 goes" and a factory video "Inside a Tamil Nadu business", what Prabha needs to arrange, and why. Gobinath's Mahindra factory video re-checked at 1.8M.
    - **Aligned so the pages agree:**
      - Sree's weekly script line is now "1 to 2 long scripts (5 to 6 a month)", and month 1 is "5 to 6 long videos out";
      - "Fix our Shorts hooks" no longer points to the removed Shorts editor note;
      - "slot" wording replaced by "upload days" / "upload day";
      - the TV test video is "one of our 5 to 6 that month";
      - hosts shoot on "our fixed shoot days".
    - The plan README is aligned (timeline, roles, Friday review). The same 3 links are updated (strategy v3, Sree v2, team v2).
    - Kept on purpose: the series working name stays in the strategy page; the safety rule (no film clips) stays in the strategy page and in Claude's checks.
"""
edit("docs/PROJECT_HISTORY.md", "\n\n## Decisions to keep", "\n" + item.rstrip("\n") + "\n\n## Decisions to keep")

# memory
edit("docs/claude_memory/nukeit-project-context.md",
     "Open: Prabha's answers on the weekly slot (proposed Friday 6 PM) and the series name (proposed \"Who profits?\" in Tamil).",
     "On 14 Nov 2026 the user removed the weekly-slot and series-name asks from the pages; the strategy page keeps the working series name \"Who profits?\" (in Tamil). Sree's weekly review is on Fridays.")
print("all edits done")

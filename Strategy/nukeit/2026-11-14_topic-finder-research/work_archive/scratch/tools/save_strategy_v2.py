"""Save the revised founder strategy page (14 Nov 2026, v2) to the repo and record the change.
usage: python -I save_strategy_v2.py <repo> <content_dir>   (every replacement is asserted)"""
import shutil
import sys
from pathlib import Path

R, CONTENT = Path(sys.argv[1]), Path(sys.argv[2])


def edit(rel, old, new):
    p = R / rel
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, f"{rel}: expected 1 match, got {t.count(old)} for {old[:50]!r}"
    p.write_text(t.replace(old, new, 1), encoding="utf-8", newline="\n")
    print("edited", rel)


S = "Strategy/nukeit/2026-11-11_growth-strategy"
shutil.copy2(CONTENT / "NukeIt_6_Month_Strategy.html", R / S / "NukeIt_6_Month_Strategy.html")
print("page copied")

edit(f"{S}/README.md", "  - 1 long video a week (10 to 15 minutes) on a fixed slot;",
     "  - 1 long video a week (10 to 15 minutes) on a fixed slot (changed to 5 to 6 a month on 14 Nov 2026, see Changes);")
edit(f"{S}/README.md", "\n## Next\n",
     "\n## Changes\n\n"
     "- **14 Nov 2026, the user's call:**\n"
     "  - long videos are now **5 to 6 a month** (the 11 Nov plan said 1 a week);\n"
     "  - the day-90 target for a typical standalone Short is now **50K or more** (was 30K);\n"
     "  - the founder page `NukeIt_6_Month_Strategy.html` carries the new numbers: 15 to 18 long videos by day 90, and 30 to 36 by month 6;\n"
     "  - the 11 Nov page `NukeIt_Growth_Action_Plan.html` still shows the old numbers.\n"
     "- **14 Nov 2026:** in the founder page, each of the 9 strategy points now lists the exact things we do (numbered steps where order matters), a one-line plain explanation where needed, and the why. The other sections were not changed.\n"
     "\n## Next\n")

O = "Operations/nukeit/2026-11-14_six-month-action-points/README.md"
edit(O, "  - 12 to 13 long videos, no missed week;", "  - 15 to 18 long videos, no missed week (5 to 6 a month);")
edit(O, "  - typical standalone Short 30K views or more;", "  - typical standalone Short 50K views or more;")
edit(O, "| 2026-11-14 | Published the three pages as private links |",
     "| 2026-11-14 | Day-90 targets updated: 15 to 18 long videos (5 to 6 a month) and a typical standalone Short of 50K | The user's call. The two action pages and the timeline above still say 1 long video a week; they change only if the user asks |\n"
     "| 2026-11-14 | Published the three pages as private links |")

edit("CLAUDE.md",
     "  - Write them like a conversation (\"I\" is Sree, \"we\" is the channel), in very simple English, point by point.\n",
     "  - Write them like a conversation (\"I\" is Sree, \"we\" is the channel), in very simple English, point by point.\n"
     "  - In the strategy page, each strategy point lists the exact things we do (numbered steps where order matters), a one-line plain explanation where a 10-year-old would need it, and the why.\n"
     "  - When the user asks to fix one section, change only that section and the numbers that depend on it. Keep the wording.\n")

edit("docs/claude_memory/strategist-role.md",
     "in very simple English. Claude is named as the research assistant.",
     "in very simple English. Claude is named as the research assistant.\n"
     "  - Each strategy point lists the exact things we do (steps where order matters), a one-line plain explanation where needed, and the why. Fix only the section the user names, plus the numbers that depend on it, and keep the wording.")
edit("docs/claude_memory/nukeit-project-context.md",
     "- Data: everything lives in the private GitHub repo",
     "- Cadence and targets (the user's call, 14 Nov 2026): 5 to 6 long videos a month, 10 to 15 minutes each; 4 standalone Shorts a week; day-90 targets of 15 to 18 long videos and a typical standalone Short of 50K or more. This replaces the 11 Nov plan's \"1 long video a week\" and 30K.\n"
     "- Data: everything lives in the private GitHub repo")

item = """32. **Founder strategy page: the 9 strategy points rewritten as clear points and steps (14 Nov 2026, Claude Fable 5.2).**
    - User request: in the 6-month strategy page, fix only the section "Our strategy for the next 6 months":
      - each point must say exactly what we do, with steps where needed (for example "We sell the video before we make it") and a clear explanation a 10-year-old follows;
      - keep the wording;
      - long videos are 5 to 6 a month;
      - a typical standalone Short should be 50K or more;
      - change other numbers only where they depend on this.
    - Made: each of the 9 points now has a title, a one-line plain explanation where needed, a "what we do" list (numbered steps for point 6; yes and no lists for the topic filter; a "never use" list for safety) and the same "why" line.
    - Numbers changed outside that section, only 3: long videos by day 90 are 15 to 18 (was 12 to 13); by month 6 they are 30 to 36 (was about 26); typical standalone Short target is 50K (was 30K).
    - Checked at phone width; no long dashes or emojis. Republished to the same link. The repo copy, the strategy folder README ("Changes"), the plan README targets and the memory notes are updated.
    - Open: the other two pages (Sree's and the team's action points) still say 1 long video a week and 4 in month 1. The user said to leave them; we asked whether to align them.
"""
edit("docs/PROJECT_HISTORY.md", "\n\n## Decisions to keep", "\n" + item.rstrip("\n") + "\n\n## Decisions to keep")
print("all edits done")

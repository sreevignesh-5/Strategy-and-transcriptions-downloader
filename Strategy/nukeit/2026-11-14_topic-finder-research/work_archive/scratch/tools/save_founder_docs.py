"""Put the three founder pages in the repo and update indexes, rules, guide, history and memory.
usage: python -I save_founder_docs.py <repo> <content_dir>   (every replacement is asserted)"""
import shutil
import sys
from pathlib import Path

R, CONTENT = Path(sys.argv[1]), Path(sys.argv[2])
STRAT = R / "Strategy/nukeit/2026-11-11_growth-strategy"
OPS = R / "Operations/nukeit/2026-11-14_six-month-action-points"


def edit(rel, old, new, count=1):
    p = R / rel
    t = p.read_text(encoding="utf-8")
    assert old in t, f"not found in {rel}: {old[:60]}"
    p.write_text(t.replace(old, new, count), encoding="utf-8", newline="\n")
    print("edited", rel)


# 1. pages
shutil.copy2(CONTENT / "NukeIt_6_Month_Strategy.html", STRAT / "NukeIt_6_Month_Strategy.html")
for n in ("NukeIt_Sree_Action_Points.html", "NukeIt_Team_Action_Points.html"):
    shutil.copy2(CONTENT / n, OPS / n)
print("pages copied")

# 2. strategy folder README + index
edit("Strategy/nukeit/2026-11-11_growth-strategy/README.md",
     "what to steal, what to skip, the white space |\n",
     "what to steal, what to skip, the white space |\n"
     "| [`NukeIt_6_Month_Strategy.html`](NukeIt_6_Month_Strategy.html) | The short version for the founder (14 Nov 2026): what NukeIt is, where we are, the 4 pillars, 9 strategies for Nov 2026 to May 2027, and day-90 targets. Strategy only, no action points |\n")
edit("Strategy/nukeit/2026-11-11_growth-strategy/README.md",
     "- Turn the plan's phases into an execution plan in [`../../../Operations/`](../../../Operations/) when the team is ready.",
     "- The execution plan is in [`../../../Operations/nukeit/2026-11-14_six-month-action-points/`](../../../Operations/nukeit/2026-11-14_six-month-action-points/).")
edit("Strategy/README.md",
     "and competitor map (17 Tamil + 10 English channels) | Current |",
     "and competitor map (17 Tamil + 10 English channels). Short founder version added on 14 Nov 2026 (`NukeIt_6_Month_Strategy.html`) | Current |")

# 3. operations index
ops = (R / "Operations/README.md").read_text(encoding="utf-8")
row = [l for l in ops.splitlines() if l.startswith("| 2026-11-11 | general |")]
assert len(row) == 1
edit("Operations/README.md", row[0],
     row[0] + "\n| 2026-11-14 | nukeit | Six-month action points: Sree's actions by time, and delegated actions by person (Prabha, hosts, Claude, editors, designer, posting team) | [`nukeit/2026-11-11_growth-strategy`](../Strategy/nukeit/2026-11-11_growth-strategy/) | Running | [`nukeit/2026-11-14_six-month-action-points/`](nukeit/2026-11-14_six-month-action-points/) |")

# 4. CLAUDE.md
edit("CLAUDE.md", "(HTML), the research reports, data and sources.",
     "(HTML), the research reports, data and sources. The short founder version is `NukeIt_6_Month_Strategy.html` in the same folder.")
edit("CLAUDE.md", "how often each is done, and the share of time).",
     "how often each is done, and the share of time). The NukeIt six-month action points (Sree's actions and the delegated actions, 14 Nov 2026) are in `Operations/nukeit/2026-11-14_six-month-action-points/`.")
edit("CLAUDE.md", "- **Owner-proof repo (11 Nov 2026):**",
     "- **Founder documents (14 Nov 2026):** when the user needs documents for Prabha (NukeIt's founder and channel owner), make separate short pages:\n"
     "  - the strategy only, with the data points and no action points;\n"
     "  - Sree's action points by time;\n"
     "  - the delegated action points by person (name Prabha; name Claude as the research assistant).\n"
     "  - Write them like a conversation (\"I\" is Sree, \"we\" is the channel), in very simple English, point by point.\n"
     "  - Model: `NukeIt_6_Month_Strategy.html` in the strategy folder and `Operations/nukeit/2026-11-14_six-month-action-points/`.\n"
     "- **Owner-proof repo (11 Nov 2026):**")

# 5. MASTER_GUIDE map
edit("docs/MASTER_GUIDE.md",
     "│   └── general/2026-11-11_strategist-role-time-split/  your duties: how often + share of time",
     "│   ├── general/2026-11-11_strategist-role-time-split/  your duties: how often + share of time\n"
     "│   └── nukeit/2026-11-14_six-month-action-points/      your action points + the team's (HTML pages for Prabha)")

# 6. history
item = """30. **Three founder pages for Prabha: strategy, Sree's actions, team actions (14 Nov 2026, Claude Fable 5.2).**
    - User request: three very simple documents to give Prabha (NukeIt's founder and channel owner), reading like a conversation:
      - the 6-month strategy, with the data points and no action points;
      - Sree's action points by time frame;
      - the delegated action points, naming Prabha, Claude as the research assistant, the editors, the thumbnail designer and the rest.
    - Made:
      - `Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_6_Month_Strategy.html`: what NukeIt is, where we are, what our videos teach us, the field, 4 pillars, 9 strategies, day-90 targets, sources;
      - `Operations/nukeit/2026-11-14_six-month-action-points/`: `NukeIt_Sree_Action_Points.html` (this week, every week, month 1, months 2 and 3, months 4 to 6) and `NukeIt_Team_Action_Points.html` (Prabha, hosts, Claude, long-form editor, thumbnail designer, Shorts editor, posting team), with a filled README.
    - Checked:
      - no long dashes or emojis; all 8 source links live;
      - each page viewed at phone and desktop width;
      - the live channel page re-read on 14 Nov 2026: 89.5K subscribers, and the header still links to the Instagram handle `nuke_it__`.
    - Softened two lines that the 11 Nov data did not fully support: "0 of 15 descriptions link" became "almost none", and "weakest videos first" became "no trailer, the 3 biggest hits are not on the home page".
    - One agent only, no subagents. Copies of the three pages are also in the user's `Desktop\\Content` folder.
    - Open:
      - Prabha's answers on the weekly slot and the series name;
      - names for the editor, designer, Shorts editor and posting team in the plan's Roles table.
"""
edit("docs/PROJECT_HISTORY.md", "\n\n## Decisions to keep", "\n" + item.rstrip("\n") + "\n\n## Decisions to keep")

# 7. memory
edit("docs/claude_memory/strategist-role.md",
     "- **Chat style.** When the user asks for a table in chat, give just the simple table.",
     "- **Chat style.** When the user asks for a table in chat, give just the simple table.\n"
     "- **Founder documents (14 Nov 2026).** Prabha (the user also says Prabhakar) is NukeIt's founder and channel owner.\n"
     "  - Documents for Prabha are separate short pages: the strategy only (data points, no action points), Sree's action points by time, and the delegated action points by person.\n"
     "  - They read like a conversation (\"I\" is Sree, \"we\" is the channel), in very simple English. Claude is named as the research assistant.\n"
     "  - First set: `Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_6_Month_Strategy.html` and `Operations/nukeit/2026-11-14_six-month-action-points/`.")
edit("docs/claude_memory/nukeit-project-context.md",
     "- Data: everything lives in the private GitHub repo",
     "- Six-month plan (14 Nov 2026 to mid May 2027): the founder pages are `NukeIt_6_Month_Strategy.html` (in the strategy folder) and `Operations/nukeit/2026-11-14_six-month-action-points/` (Sree's actions and the team's actions). Open: Prabha's answers on the weekly slot (proposed Friday 6 PM) and the series name (proposed \"Who profits?\" in Tamil).\n"
     "- Data: everything lives in the private GitHub repo")
edit("docs/claude_memory/MEMORY.md",
     "trend scan pillar-only or \"No topic for today\"",
     "trend scan pillar-only or \"No topic for today\"; documents for Prabha = 3 short conversational pages (strategy, Sree's actions, team actions)")
print("all edits done")

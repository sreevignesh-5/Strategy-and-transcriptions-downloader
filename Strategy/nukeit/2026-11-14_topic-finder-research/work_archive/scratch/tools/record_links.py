"""Record the three published founder pages in the repo (README, CLAUDE.md, plan README, history, memory).
usage: python -I record_links.py <repo>   (every replacement is asserted)"""
import sys
from pathlib import Path

R = Path(sys.argv[1])
L1 = "https://claude.ai/artifact/1oqyuy9eyTapvXTGTRKh5B"
L2 = "https://claude.ai/artifact/JabmQMN39RhK29UstXYbej"
L3 = "https://claude.ai/artifact/BRuNVNx4ZK2Fe9YEYjJRei"


def edit(rel, old, new):
    p = R / rel
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, f"{rel}: expected 1 match, got {t.count(old)} for {old[:50]!r}"
    p.write_text(t.replace(old, new, 1), encoding="utf-8", newline="\n")
    print("edited", rel)


rules = ("- The links are private. Prabha can open a page only after it is shared from that page's Share menu.\n"
         "- They belong to the Claude account that published them on 14 Nov 2026. Another account cannot update them: it edits the HTML in the repo and publishes new links.\n"
         "- The HTML in the repo is the source of truth.\n")

edit("README.md", "## Live pages (links from the old Claude account)",
     "## Live pages for Prabha (published 14 Nov 2026)\n\n"
     "| Page | Link | Source file |\n|---|---|---|\n"
     f"| 6-month strategy | {L1} | [`NukeIt_6_Month_Strategy.html`](Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_6_Month_Strategy.html) |\n"
     f"| Sree's action points | {L2} | [`NukeIt_Sree_Action_Points.html`](Operations/nukeit/2026-11-14_six-month-action-points/NukeIt_Sree_Action_Points.html) |\n"
     f"| Team action points | {L3} | [`NukeIt_Team_Action_Points.html`](Operations/nukeit/2026-11-14_six-month-action-points/NukeIt_Team_Action_Points.html) |\n\n"
     + rules + "\n## Live pages (links from the old Claude account)")

edit("CLAUDE.md", "Other accounts cannot update them.\n",
     "Other accounts cannot update them.\n"
     "- The three founder pages of 14 Nov 2026 (6-month strategy, Sree's action points, team action points) are listed in README \"Live pages for Prabha\". They belong to the account that published them that day. The same rules apply: the repo HTML is the source of truth, and a change from another account means new links.\n")

edit("Operations/nukeit/2026-11-14_six-month-action-points/README.md", "## Log\n",
     "## Live pages\n\n"
     f"- 6-month strategy: {L1}\n- Sree's action points: {L2}\n- Team action points: {L3}\n"
     + rules + "\n## Log\n")
edit("Operations/nukeit/2026-11-14_six-month-action-points/README.md",
     "| 2026-11-14 | Created the two action-point pages | User request: three simple documents for Prabha (strategy, Sree's actions, delegated actions) |",
     "| 2026-11-14 | Created the two action-point pages | User request: three simple documents for Prabha (strategy, Sree's actions, delegated actions) |\n"
     "| 2026-11-14 | Published the three pages as private links | So Prabha can read them on a phone; the user shares each from its Share menu |")

item = f"""31. **The three founder pages published as private links (14 Nov 2026, Claude Fable 5.2).**
    - After the pages were delivered, the user said "continue" to the open question about publishing them.
    - Published, private by default:
      - 6-month strategy: {L1}
      - Sree's action points: {L2}
      - Team action points: {L3}
    - The published pages have the same text as the HTML files in the repo.
    - Recorded in README "Live pages for Prabha", CLAUDE.md section 5 (Published pages), the plan's README and the memory note `nukeit-project-context.md`.
    - Open: the user shares each page with Prabha from its Share menu. Prabha cannot open the links before that.
"""
edit("docs/PROJECT_HISTORY.md", "\n\n## Decisions to keep", "\n" + item.rstrip("\n") + "\n\n## Decisions to keep")

edit("docs/claude_memory/nukeit-project-context.md",
     "and the series name (proposed \"Who profits?\" in Tamil).",
     "and the series name (proposed \"Who profits?\" in Tamil). "
     f"Private live pages, published 14 Nov 2026 from the Claude account in use that day: strategy {L1}, Sree's action points {L2}, team action points {L3}. "
     "The user shares each with Prabha from the page's Share menu; from another account, publish new links.")
print("all edits done")

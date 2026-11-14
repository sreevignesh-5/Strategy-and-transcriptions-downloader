---
name: strategist-role
description: The user's job as content strategist (Employment Agreement Clause 4), the daily/weekly/monthly time split, and the planned automations (backlog only; build only when asked; trend scans pillar-only)
metadata:
  type: user
---
- **The role.** The user works as a content strategist under an Employment Agreement: Clause 4 lists 25 duties plus 2 general duties.
  - The detailed JD and KPIs will come separately.
  - The user keeps strategy, story, flow and scripting. Other work is delegated or (later) automated.
- **Time split (our estimate, 11 Nov 2026).** File: `Operations/general/2026-11-11_strategist-role-time-split/README.md`.
  - By frequency: Daily 44%, Weekly 37%, Monthly 11%, every 3 months 5%, as needed 3%.
  - Biggest items: long-form scripts 17% (weekly), short-form scripts 13% (daily), then ideas and hooks 6% each.
  - Based on the growth plan's engine of 1 long video and 4 Shorts a week.
- **Automations.** Planned only, in `Automations/BACKLOG.md` (12 items). Don't build any until the user asks (rule of 11 Nov 2026).
  - Free stack: the Claude plan, GitHub Actions, a free YouTube Data API key (not page scraping, which got blocked before), Apify's free credit for Instagram, Looker Studio for the dashboard, and GitHub issues as phone alerts.
- **Trend-scan rule.** Keep only topics that fit our 4 pillars and pass the 5-question topic filter. If none fit, write "No topic for today" and never pad the list. It suggests; the user picks.
- **Chat style.** When the user asks for a table in chat, give just the simple table.
- **Founder documents (14 Nov 2026).** Prabha (the user also says Prabhakar) is NukeIt's founder and channel owner.
  - Documents for Prabha are separate short pages: the strategy only (data points, no action points), Sree's action points by time, and the delegated action points by person.
  - They read like a conversation ("I" is Sree, "we" is the channel), in very simple English. Claude is named as the research assistant.
  - Each strategy point lists the exact things we do (steps where order matters), a one-line plain explanation where needed, and the why. Fix only the section the user names, plus the numbers that depend on it, and keep the wording.
  - First set: `Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_6_Month_Strategy.html` and `Operations/nukeit/2026-11-14_six-month-action-points/`.

**Why:** the user wants their duties planned by frequency and effort. They want routine work automated later, cheaply, without losing the human parts (strategy and scripts).
**How to apply:**
- Check the time split before proposing workload or delegation.
- Add new automation ideas to the backlog, not as builds.
- Any trend or topic scan must use the pillar filter and may return nothing.
- Related: [[repo-folders]], [[nukeit-project-context]].

export const meta = {
  name: 'topic-finder-v102-review',
  description: 'Independent review of the 1.0.2 fewer-tool-calls change before the claude.ai upload',
  phases: [{ title: 'Review' }],
}

const REPO = '<repo>'
const SCRATCH = '<work folder>/review_v102'
const ZIP = '<work folder>/upload_v101/nukeit-topic-finder.zip'

const SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'pass_with_low_issues', 'fail'] },
    estimated_chat_tool_calls: { type: 'string' },
    issues: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['high', 'medium', 'low'] }, issue: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'issue', 'evidence', 'fix'] } },
    checked: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['verdict', 'estimated_chat_tool_calls', 'issues', 'checked', 'summary'],
}

const PROMPT = `Review version 1.0.2 of the skill nukeit-topic-finder (${REPO}/.claude/skills/nukeit-topic-finder/; uncommitted changes: \`git -C "${REPO}" diff HEAD\`, plus the new untracked file scripts/brief.py).

Background: in a real claude.ai run (Claude chat, code execution sandbox with no internet from Python, web search on), a full "find topics" job used about 52 tool calls and hit claude.ai's per-reply tool-call limit before attaching the prediction log. The run's own step list showed: 2 reads of SKILL.md (truncated view), 9 commands to read reference files one by one, 20 web searches and 2 page fetches, then about 14 commands and 3 image views spent rendering the page at phone width, trimming lines and even hand-adding CSS to the page. The 1.0.2 change aims to make a Chat run finish in one reply without cutting the research:
- new scripts/brief.py: prints the reference files a Chat run needs in parts of at most 25,000 characters (5 parts now), with the Shorts table shortened and some sections left out;
- scripts/score_topics.py --page: scores, builds the page (make_page.main) and prints the files to present, in one command;
- SKILL.md section 1 "In Claude chat, save tool calls" (read refs with brief.py; about 15 to 20 searches; one file write; score+page in one command with the bundled offsets; no screenshots, phone render or HTML/CSS edits; present page, log, candidates and scored in one step), plus small notes in A2, A13 and the checklist and the file list;
- version 1.0.2; selftest round 5 (148 checks).

Do all of this:
1. Run selftest.py and report the count. Run brief.py --list and every --part; check sizes, that nothing a Chat Job A needs is missing (compare against what SKILL.md tells Claude to read in A2 to A13 for CHAT_SEARCH), and that left-out sections are truly not needed in Chat (e.g. scoring_rubric section 10, audience_themes sections 4 to 6, timing_rules sections 1 to 6, saturation_check sections 1 and 4, signal_recipes sections 1, 4, 5). If something needed in Chat is left out, that is a medium issue.
2. Check brief.py edge cases: a missing reference file, a file longer than the limit (does the split at '## ' still respect the limit? what if one section is itself over the limit?), --part 0 / too high, the 'Next:' path printed in claude.ai (/mnt/skills/... read-only folder), and Python 3.11 syntax (ast feature_version=(3,11)), standard library only.
3. Check score_topics.py --page: with --out-dir, without it, with --scored, with --no-log (does the 'present' line stay right?), when make_page fails (style error), and that the page equals what make_page.py alone would build.
4. Read SKILL.md as a claude.ai Claude would (it may see only the start and end of the file in its first read). Is the new Chat section seen early enough? Following the text literally, estimate the tool calls of a full Job A run in Chat (give a number range and the breakdown). Is anything in SKILL.md still inviting extra calls (e.g. A13's phone check, A12's 3 checks per GO, re-reading files)? Note any contradiction between the new section and other lines.
5. Open the upload zip ${ZIP} read-only with zipfile: 38 files, one top folder, SKILL.md version 1.0.2, scripts/brief.py inside, nothing private (no 'sreev', no email addresses, no 'AppData'), no U+2013/U+2014 or emojis in any .md.
Rules: READ-ONLY review. Do not edit, create or delete files inside ${REPO}; no git commands that change anything. Scratch files only in ${SCRATCH}. Use python -X utf8 with C:/ paths. No network calls, no downloads. Report only real, evidenced problems. Severity: high = a Chat run would break or give wrong output; medium = the change would not deliver fewer calls, or something a Chat run needs is missing; low = polish.`

async function tryAgent(prompt, opts) {
  for (let i = 1; i <= 4; i++) {
    const r = await agent(prompt, { ...opts, label: `${opts.label} try ${i}` })
    if (r) return r
    log(`${opts.label}: try ${i} returned nothing; retrying`)
  }
  return null
}

phase('Review')
return await tryAgent(PROMPT, { label: 'review: 1.0.2 fewer tool calls', phase: 'Review', schema: SCHEMA, effort: 'high' })

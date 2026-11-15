export const meta = {
  name: 'nukeit-topic-finder-live-code-run',
  description: 'Live Claude Code Job A run of nukeit-topic-finder 1.0.2, then an independent check and an optional fix round, one agent at a time',
  phases: [{ title: 'Run' }, { title: 'Check' }, { title: 'Fix' }, { title: 'Confirm' }],
}

const REPO = '<repo>'
const SK = REPO + '/.claude/skills/nukeit-topic-finder'
const SCRATCH = '<work folder>/live_1115'
const RUN_DIR = REPO + '/channels/nukeit/research/topic_finder/2026-11-15'
const PAGE = REPO + '/channels/nukeit/briefs/topic_finder/2026-11-15_topics.html'

const RULES = `
Hard rules for this task (they come from the user and the repo; follow them exactly):
- Work only inside the repo clone ${REPO} and the scratch folder ${SCRATCH} (create it). Never edit files in ${SK} (the skill itself) and never edit ${REPO}/channels/nukeit/research/topic_finder/2026-11-14/. Never run git commands that change anything (no add, commit, push, checkout, reset, stash).
- Run Python as \`python -X utf8\` with C:/ style paths; set TF_RUN_DATE=2026-11-15 for every script (in bash: TF_RUN_DATE=2026-11-15 python -X utf8 ...).
- Never download files: no curl or wget to save files, never WebFetch a URL that ends in .pdf (cite the HTML page that links a PDF instead, or treat that source as not read). Read web pages with WebSearch and WebFetch only (load them with ToolSearch "select:WebSearch,WebFetch").
- Never start a paid service. Instagram comments need Apify, which is paid: do not run it; write listening.instagram = "skipped: needs Apify, which is paid; the user has not okayed the cost".
- Be polite to websites: keep the scripts' own caps and pauses, stop at the first block or HTTP 429, never loop retries.
- House style for anything a reader sees: no em or en dashes, no emojis, simple Indian English, "we/our" voice, lakh and crore.
- Facts: every number needs a dated source; a deal or rule is written at the stage the newest dated source gives (value.stage).
`

const RUN_SCHEMA = {
  type: 'object',
  properties: {
    status: { type: 'string', enum: ['done', 'done_with_gaps', 'failed'] },
    mode: { type: 'string' },
    page_path: { type: 'string' },
    run_dir: { type: 'string' },
    summary_line: { type: 'string' },
    topics: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, title: { type: 'string' }, verdict: { type: 'string' }, route: { type: 'string' }, format: { type: 'string' }, stage: { type: 'string' }, p_score: { type: 'number' }, saturation: { type: 'string' }, decided_at: { type: 'string' }, why: { type: 'string' } }, required: ['id', 'title', 'verdict', 'why'] } },
    go_checks: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, headline_number: { type: 'string' }, sources_agreeing: { type: 'array', items: { type: 'string' } }, primary_read: { type: 'string' }, result: { type: 'string' } }, required: ['id', 'headline_number', 'result'] } },
    listening: { type: 'object', properties: { youtube_comments: { type: 'string' }, reddit: { type: 'string' }, instagram: { type: 'string' }, trends_news: { type: 'string' } } },
    phone_check: { type: 'string' },
    network_or_tool_problems: { type: 'array', items: { type: 'string' } },
    deviations_from_skill: { type: 'array', items: { type: 'string' } },
    files_written: { type: 'array', items: { type: 'string' } },
    reply_to_user: { type: 'string' },
  },
  required: ['status', 'mode', 'page_path', 'summary_line', 'topics', 'go_checks', 'listening', 'network_or_tool_problems', 'deviations_from_skill', 'files_written', 'reply_to_user'],
}

const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'pass_with_low_issues', 'fail'] },
    issues: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['high', 'medium', 'low'] }, topic_id: { type: 'string' }, issue: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'issue', 'evidence', 'fix'] } },
    checked: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['verdict', 'issues', 'checked', 'summary'],
}

async function tryAgent(prompt, opts) {
  for (let i = 1; i <= 4; i++) {
    const r = await agent(prompt, { ...opts, label: `${opts.label} try ${i}` })
    if (r) return r
    log(`${opts.label}: try ${i} returned nothing; retrying (a rerun continues from the files already saved)`)
  }
  return null
}

phase('Run')
const run = await tryAgent(`You are Claude Code, running the user's skill nukeit-topic-finder (version 1.0.2) for real. The user said: "NukeIt-ku indha week topic kudu" (Job A: find this week's topics, long videos and Shorts, all 3 routes). Today is 15 Nov 2026.

Read ${SK}/SKILL.md in full first and follow it exactly as a Claude Code session in the repo would (it is in the repo, so the repo's live memory files win: section 3 A2). Run every step of the A1 to A14 checklist in order, saving each file before the next step, so a retry continues from what is saved (if ${RUN_DIR} already has files from an earlier try of this same task, continue from them):
- A1 env_check.py (expect CODE_LIVE; if Python has no internet, follow the CODE_OFFLINE row).
- A3 collect_signals.py with sensible Tamil and English --news-query values; A4 collect_comments.py (YouTube comments; Reddit fallback by web search if Reddit is blocked; Instagram skipped as said below); A5 15 to 25 raw ideas across 3 lanes and 3 routes; A6 quick filter; A7 timing with Wikipedia curves via collect_signals.py --skip trends,news,reddit --wiki for each NOW idea; A8 youtube_supply.py for the best 6 (with Tamil-script --entity words); A9 demand proof; A10 candidates.json exactly per references/candidates_schema.md, with value.stage on every idea and the 12 drivers scored blind from title and angle first; A11 score_topics.py with --scorer-offsets ${REPO}/channels/nukeit/research/topic_finder/scorer_offsets.json (you are Claude Opus 5.5) until it exits 0, reading every check: line; A12 three independent checks of each GO pick's headline number (at least one primary source actually read, never a bare homepage); A13 make_page.py, then look at the page at phone width if you can (for example headless Chrome or Edge with --screenshot at 375 px width, or Python playwright if installed; if you cannot, say so); A14 the 5-line reply.
- Files must land where SKILL.md section 6 says: ${RUN_DIR}/ (signals, comments, supply, candidates, scored) and ${PAGE}; the prediction log rows go to ${REPO}/channels/nukeit/research/topic_finder/prediction_log.csv through score_topics.py (that is intended).
${RULES}
At the end, return the schema. In reply_to_user put the exact 5-line reply (plus at most one decision line and the log line) you would give the user. In deviations_from_skill list every place you could not or did not follow SKILL.md, and why. Be honest about gaps; do not pad.`, { label: 'run: Job A in Claude Code', phase: 'Run', schema: RUN_SCHEMA, effort: 'high' })

if (!run) return { run: null, note: 'the run agent returned nothing after 4 tries' }

phase('Check')
const check = await tryAgent(`You are an independent checker. A Claude Code session just ran the skill nukeit-topic-finder 1.0.2 for real (Job A, 15 Nov 2026). Its files: ${RUN_DIR}/ (candidates.json, scored.json, signals.json, comments.json, supply.json if present) and the page ${PAGE}. The skill: ${SK} (SKILL.md, references/). The run agent reported: ${JSON.stringify({ summary_line: run.summary_line, topics: run.topics, go_checks: run.go_checks, deviations: run.deviations_from_skill, problems: run.network_or_tool_problems, phone_check: run.phone_check })}

Check adversarially, by reading the files and the web yourself (do not trust the report):
1. Every GO card: is its headline number (title, curiosity point) right, with the right words around it (what is counted, of which company, which date)? Find the sources yourself; at least one primary must be read. Is the deal or rule stage correct (value.stage and the wording)? Is anything stated as certain that is not?
2. Every MAYBE card and Short: any number or claim that is wrong, out of date, overclaimed or unsourced?
3. Did the run follow SKILL.md: all 3 routes looked at, DO NOT PITCH and past videos respected (no repeat without a new angle), timing measured for NOW ideas, saturation from youtube_supply.py for the best ideas, demand evidence real, Careful lines honest, "No topic for today" not needed or used correctly?
4. The page: house style (no U+2013 or U+2014, no emojis), short (at most 3 long cards and 4 Shorts), all sources at the end, plain words a 10-year-old understands on the card faces, it fits about 3 phone screens before the sources if you can measure it.
5. The prediction log rows for 2026-11-15 exist and match scored.json.
${RULES}
This is a READ-ONLY check: do not edit any repo file. Scratch notes only in ${SCRATCH}. Report only real, evidenced problems. Severity: high = a fact or stage on a GO card is wrong, or the run broke a hard rule; medium = a MAYBE card fact is wrong or a SKILL.md step was skipped without saying so; low = polish.`, { label: 'check: facts, rules, page', phase: 'Check', schema: CHECK_SCHEMA, effort: 'high' })

const serious = (check && check.issues || []).filter(i => i.severity === 'high' || i.severity === 'medium')
if (!check || serious.length === 0) {
  log(check ? `check verdict ${check.verdict}; no high or medium issues, no fix round` : 'check agent returned nothing')
  return { run, check, fix: null, confirm: null }
}

phase('Fix')
const fix = await tryAgent(`You are fixing the live Claude Code run of nukeit-topic-finder 1.0.2 (Job A, 15 Nov 2026). Files: ${RUN_DIR}/candidates.json (edit this), then rerun TF_RUN_DATE=2026-11-15 python -X utf8 ${SK}/scripts/score_topics.py ${RUN_DIR}/candidates.json --scorer-offsets ${REPO}/channels/nukeit/research/topic_finder/scorer_offsets.json and TF_RUN_DATE=2026-11-15 python -X utf8 ${SK}/scripts/make_page.py ${RUN_DIR}/scored.json (never hand-edit scored.json or the page). Read ${SK}/SKILL.md sections 0 and 3 first.
Fix every high and medium issue an independent checker found (verify each one yourself first; if an issue is wrong, say so and leave it): ${JSON.stringify(serious)}
Low issues, fix only if trivial: ${JSON.stringify((check.issues || []).filter(i => i.severity === 'low'))}
If a fix needs a new source, find and read it (A12 rules). If a GO pick cannot be supported, it must become MAYBE or drop, as the scorer decides.
${RULES}
Return a short plain text report: each issue, what you did (fixed / not an issue, with evidence), the new verdicts per topic, and the new 5-line reply.`, { label: 'fix: checker issues', phase: 'Fix', effort: 'high' })

phase('Confirm')
const confirm = await tryAgent(`Confirm the fixes to the live Claude Code run of nukeit-topic-finder 1.0.2 (Job A, 15 Nov 2026). Files: ${RUN_DIR}/ and ${PAGE}. The checker's high and medium issues were: ${JSON.stringify(serious)}. The fixer reported: ${JSON.stringify(fix)}.
For each issue, check the current files and the sources yourself: fixed, not fixed, or not an issue (with evidence). Also check that the fixes broke nothing else: scored.json matches candidates.json (rerun nothing; read only), the page has no U+2013, U+2014 or emojis, all sources sit at the end, every GO card's headline number has a read primary source.
${RULES}
READ-ONLY: do not edit repo files. Scratch only in ${SCRATCH}.`, { label: 'confirm: fixes', phase: 'Confirm', schema: CHECK_SCHEMA, effort: 'high' })

return { run, check, fix, confirm }

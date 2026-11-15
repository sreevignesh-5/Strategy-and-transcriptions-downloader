export const meta = {
  name: 'topic-finder-v101-confirm',
  description: 'Independent confirmation that the redesigned deal-stage check and the other 1.0.1 fixes hold',
  phases: [{ title: 'Confirm' }],
}

const REPO = '<repo>'
const SCRATCH = '<work folder>/review_v101'
const ZIP = '<work folder>/upload_v101/nukeit-topic-finder.zip'

const SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'pass_with_low_issues', 'fail'] },
    earlier_issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: { issue: { type: 'string' }, status: { type: 'string', enum: ['fixed', 'partly fixed', 'not fixed'] }, evidence: { type: 'string' } },
        required: ['issue', 'status', 'evidence'],
      },
    },
    new_issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: { severity: { type: 'string', enum: ['high', 'medium', 'low'] }, issue: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } },
        required: ['severity', 'issue', 'evidence', 'fix'],
      },
    },
    summary: { type: 'string' },
  },
  required: ['verdict', 'earlier_issues', 'new_issues', 'summary'],
}

const PROMPT = `You are confirming fixes to the skill nukeit-topic-finder (a Claude Code + claude.ai skill that finds YouTube topics for the Tamil channel NukeIt) at ${REPO}/.claude/skills/nukeit-topic-finder/, version 1.0.1, before it is uploaded to claude.ai.

Background: a claude.ai test found a title "James Murdoch's Firm Now Owns Most of A2B" for a deal that was only agreed (log: ${REPO}/Strategy/nukeit/2026-11-14_topic-finder-research/build_log/09_claude_ai_test.md). A first fix used a regex on every title, unlocked by 'closed' anywhere in Careful. Two reviewers failed it. Their scratch scripts and notes are in ${SCRATCH} (attack_stage.py, stage_probe.py, checks.py and any others there). Their findings were:
1. MEDIUM false blocks: normal non-deal titles refused (e.g. 'How Reels Took Over Tamil Cinema', 'Why Every Shop Now Runs on UPI', 'Why Indians Have Bought More Gold Than Ever', 'How AI Takes Over Your Job').
2. MEDIUM loose unlock: any 'closed'/'completed' in Careful unlocked it ('hasn't closed yet', 'expected to be completed', 'Shops closed on Sundays').
3. MEDIUM misses: 'Is Now Owned by', 'Acquires', 'Acquired', 'Bought ... for Rs 1,600 Crore', 'Has Taken Control of', 'Now Has Control of', 'Now Belongs to', 'New Owner', 'Completes A2B Buy', 'took-over', 'now  owns' (two spaces), Tanglish 'vaangitaaru', 'ippo Murdoch kaila', 'pudhu owner', 'Sold to', 'Now Holds'.
4. LOW fields not checked: timing.daily_trigger, saturation.why, demand.why, next_peg.name.
5. LOW source_where labels: slash notes and bare www addresses labelled 'File in our repo'.
6. LOW malformed candidates crashed (candidates=5, top-level JSON list).
7. LOW A14 and plain_words section 5 disagreed on reply lines; 8. LOW no eval case for the stage overclaim.

The redesign (uncommitted; see \`git -C "${REPO}" diff HEAD -- .claude/skills/nukeit-topic-finder\`): in scripts/score_topics.py, stage_problems now runs only on a DEAL idea (DEAL_WORDS found in title, angle, timing.peg, curiosity point, why lines, who_profits or fit.why, or value.stage is set). A new optional field value.stage ('not a deal', talks, announced, agreed, approved, closed, proposed, in force). On a deal idea, DONE_STRONG words in any of our lines and DONE_BROAD words (bought, acquired, acquires, sold to) in headline lines are refused unless value.stage is 'closed' and Careful cites [S#]. Docs: SKILL.md rule 14, A10, A14; references/plain_words.md sections 2b and 5; references/candidates_schema.md; evals/evals.json case 11. make_page.py source_where was reworked. selftest.py test_round4 rewritten (139 checks).

Your job: adversarially confirm. Do all of this:
- Run selftest.py (python -X utf8) and report the count.
- For each earlier issue 1 to 8, say fixed / partly fixed / not fixed, with evidence from running code (import score_topics / make_page from the scripts folder; build test candidates by copying assets/candidates_example.json and changing fields). Re-use or adapt the earlier reviewers' scratch scripts.
- Hunt for NEW problems the redesign may cause: (a) deal ideas that slip past because none of the scanned fields names a deal in DEAL_WORDS terms (think how Claude would really write an A2B, Tata, Air India or HDFC merger idea: e.g. peg 'Bodhi Tree to buy A2B', 'A2B gets new owners', 'Rs 1,600 crore A2B buy'); (b) non-deal ideas wrongly treated as deals because of words like 'deal' in shopping ('Black Friday deal'), 'stake' ('what's at stake'), 'sells its brand' etc., and whether a block then happens or only the check runs; (c) whether a Claude in claude.ai reading SKILL.md and plain_words.md would know to set value.stage and what to write; (d) consistency of the word lists between plain_words 2b and the regexes; (e) the real run file ${REPO}/channels/nukeit/research/topic_finder/2026-11-14/candidates.json still scores with exit 0 (TF_RUN_DATE=2026-11-14, --no-log, --scored into your scratch folder); (f) the upload zip ${ZIP} (read only with zipfile): one top folder, 37 files, SKILL.md version 1.0.1, model/scorer_offsets.json present, nothing private (no 'sreev', no email addresses, no 'AppData'), house style (no U+2013/U+2014, no emojis) in every .md.
Rules: READ-ONLY review. Do not edit, create or delete files inside ${REPO}; no git commands that change anything. Scratch files only inside ${SCRATCH}. Python as \`python -X utf8\` with C:/ paths. No network calls, no downloads. Report only real, evidenced problems. Severity: high = wrong output a user would act on, or a crash; medium = a promised rule not delivered or a likely false block of a normal NukeIt title; low = polish.`

async function tryAgent(prompt, opts) {
  for (let i = 1; i <= 4; i++) {
    const r = await agent(prompt, { ...opts, label: `${opts.label} try ${i}` })
    if (r) return r
    log(`${opts.label}: try ${i} returned nothing; retrying`)
  }
  return null
}

phase('Confirm')
return await tryAgent(PROMPT, { label: 'confirm: 1.0.1 redesign', phase: 'Confirm', schema: SCHEMA, effort: 'high' })

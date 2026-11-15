export const meta = {
  name: 'topic-finder-v101-confirm2',
  description: 'Second independent confirmation of the v3 deal-stage design before the claude.ai upload',
  phases: [{ title: 'Confirm' }],
}

const REPO = '<repo>'
const SCRATCH = '<work folder>/review_v101'
const ZIP = '<work folder>/upload_v101/nukeit-topic-finder.zip'
const CASES = '<scratch folder>/tools/stage_cases.py'

const SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'pass_with_low_issues', 'fail'] },
    earlier_issues: { type: 'array', items: { type: 'object', properties: { issue: { type: 'string' }, status: { type: 'string', enum: ['fixed', 'partly fixed', 'not fixed'] }, evidence: { type: 'string' } }, required: ['issue', 'status', 'evidence'] } },
    new_issues: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['high', 'medium', 'low'] }, issue: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'issue', 'evidence', 'fix'] } },
    summary: { type: 'string' },
  },
  required: ['verdict', 'earlier_issues', 'new_issues', 'summary'],
}

const PROMPT = `You are the final check before the skill nukeit-topic-finder 1.0.1 (${REPO}/.claude/skills/nukeit-topic-finder/, uncommitted changes: \`git -C "${REPO}" diff HEAD\`) is uploaded to claude.ai.

History: a claude.ai test produced the title "James Murdoch's Firm Now Owns Most of A2B" for a deal that was only agreed. A first fix (a regex on every title) was failed by 2 reviewers. A second design (check only ideas whose words name a deal) was failed by a confirmation reviewer. Its findings (and earlier ones) are in the scratch folder ${SCRATCH} (scripts confirm_v101.py, realistic_slip.py, consist.py, attack_*.py, checks.py, stage_probe.py). Its open issues were: (A) MEDIUM narrow deal detection let the exact claude.ai title through when Claude forgot value.stage; (B) MEDIUM on value.stage 'agreed', close variants passed: 'Owns Most of', 'Controls', 'Took Control of', 'Purchased', 'Buys', 'Snaps Up', 'Is Now Under', 'Owns A2B Now'; (C) LOW plain_words 2b said the code refuses the whole Never say column, but talks and rule rows were not checked; (D) LOW 'stake'/'deal' words in normal ideas caused exit 2 blocks; (E) LOW the 'closed' unlock accepted an unknown source id like [S99]; (F) LOW Careful and next_peg.name were not fully checked.

The v3 design now in the code (scripts/score_topics.py: STAGES, DONE_STRONG, DONE_BROAD, TALKS_WORDS, RULE_WORDS, DEAL_HINT, stage_texts, stage_problems, stage_checks, cite_problems):
- value.stage is REQUIRED on every idea ('not a deal', talks, announced, agreed, approved, closed, proposed, in force). Missing or unknown is refused (exit 2).
- 'not a deal' and 'in force': never blocked. For 'not a deal', a printed 'check:' line (stage_checks, never a block) when DEAL_HINT finds company-deal language.
- talks/announced/agreed/approved: DONE_STRONG refused in all our lines including Careful; DONE_BROAD (owns, owned by, controls, holds 51%, buys, bought, acquires, acquired, purchased, sold to) refused in headline lines only (title, angle, curiosity point, why lines). talks also refuses TALKS_WORDS; proposed refuses RULE_WORDS.
- closed: Careful must cite an [S#] that exists in the sources list.
- cite_problems: any inline [S#] in an idea must exist in sources.
- Docs: SKILL.md rule 14, A10, A11 (read check: lines), A14; references/plain_words.md 2b (table now has a value.stage column and a precise 'What the code checks'); references/candidates_schema.md (value.stage required); evals/evals.json case 11. assets/candidates_example.json and channels/nukeit/research/topic_finder/2026-11-14/candidates.json gained value.stage (the real run: T1 A2B 'agreed', the rest 'not a deal'); the 14 Nov rescore gives identical verdicts, scores and page.
- The author's regression cases: ${CASES} (run it with the skill folder as its argument).

Do all of this:
- Run selftest.py and ${CASES}; report the counts.
- For A to F, say fixed / partly fixed / not fixed, with evidence from running code.
- Hunt for new problems: (1) a normal NukeIt run where Claude sets stages honestly: can any reasonable, true title or line be blocked? Try at least 15 realistic NukeIt ideas across our pillars (who profits from things Tamils buy, company ownership stories like 'Tata Trusts own 66% of Tata Sons', closed historical deals like 'How Tata bought Air India' with stage closed and a real cite, IPOs, price rises, rules in force), each with a sensible stage. (2) Overclaims that still pass on agreed/approved/talks (think like a Claude writing a catchy Tamil YouTube title). (3) The 'check:' line: is it quiet on everyday buying language and does it fire on obvious company-deal pegs? (4) Docs vs code consistency, and whether a claude.ai Claude reading SKILL.md alone would set value.stage correctly on every idea. (5) The upload zip ${ZIP} (read only): 37 files, one top folder, SKILL.md version 1.0.1, assets/candidates_example.json has value.stage on every candidate, nothing private, no U+2013/U+2014/emojis in .md files.
Rules: READ-ONLY. Do not edit, create or delete files in ${REPO}; no git commands that change anything. Scratch files only in ${SCRATCH}. python -X utf8 with C:/ paths. No network, no downloads. Report only real, evidenced problems. Severity: high = wrong output a user would act on, or a crash; medium = a promised rule not delivered, or a likely block of an honest, normal NukeIt line; low = polish.`

async function tryAgent(prompt, opts) {
  for (let i = 1; i <= 4; i++) {
    const r = await agent(prompt, { ...opts, label: `${opts.label} try ${i}` })
    if (r) return r
    log(`${opts.label}: try ${i} returned nothing; retrying`)
  }
  return null
}

phase('Confirm')
return await tryAgent(PROMPT, { label: 'confirm2: v3 stage design', phase: 'Confirm', schema: SCHEMA, effort: 'high' })

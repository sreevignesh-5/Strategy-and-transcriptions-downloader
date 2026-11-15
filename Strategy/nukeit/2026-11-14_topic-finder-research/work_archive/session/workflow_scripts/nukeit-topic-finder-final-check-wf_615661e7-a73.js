export const meta = {
  name: 'nukeit-topic-finder-final-check',
  description: 'Independently verify the last fix round of the nukeit-topic-finder skill, fix what is left, then confirm, one agent at a time',
  phases: [
    { title: 'Verify', detail: 'independent check of fix round 2 and a fresh completeness pass' },
    { title: 'Fix', detail: 'fix what the check found, clean private paths' },
    { title: 'Confirm', detail: 'final confirmation' },
  ],
}

const W = args.work
const R = args.repo
const D = args.date
const SK = R + '/.claude/skills/nukeit-topic-finder'

async function tryAgent(prompt, opts, tries) {
  for (let i = 1; i <= tries; i++) {
    const r = await agent(prompt, i === 1 ? opts : Object.assign({}, opts, { label: opts.label + ' (try ' + i + ')' }))
    if (r) return r
    log(opts.label + ' failed on try ' + i + (i < tries ? ', retrying' : ', giving up'))
  }
  return null
}

const CONTEXT = `You are one agent in a strict one-at-a-time team finishing the "nukeit-topic-finder" skill for NukeIt, a Tamil (Tanglish) YouTube channel of business and marketing explainers. The live test ran for 14 Nov 2026; today is ${D}.

PATHS
- The user's request, verbatim: ${W}/user_request.txt (the definition of done).
- Skill: ${SK}. Repo clone R = ${R} (private GitHub repo; R/CLAUDE.md has the house rules).
- Today's page: R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html. Run files: R/channels/nukeit/research/topic_finder/2026-11-14/.
- Research dossier: R/Strategy/nukeit/2026-11-14_topic-finder-research/.
- Build history: ${W}/build_reports/ (b1 to b4 reports, review1.json, review2.json, f1_fix.md, f2_fix.md). The model reports: ${W}/model/reports/ (m5_v12.md is the current model).

RULES
- Git: never run a git command that changes anything. git status and git diff are fine. The lead does all git work, history entries, memory notes and chat copies.
- Never start a paid service. Never download files unless the task says so (reading web pages with the web tools is fine). Never type secrets or personal email addresses.
- Skill scripts stay Python 3.11 syntax and standard library only. Run Python with -X utf8 and C:/ style paths.
- House style for user-facing text: simple "we/our" voice, Indian English a 10 year old understands, no em or en dashes, no emojis.
- Save work as you go; a retry must continue from saved files, not redo them.
- Your final answer is a report for the lead, under 1,500 words unless a schema is given.`

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'fix'] },
    fix2_claims: { type: 'array', items: { type: 'object', properties: {
      claim: { type: 'string' }, holds: { type: 'string', enum: ['yes', 'partly', 'no'] }, evidence: { type: 'string' } },
      required: ['claim', 'holds', 'evidence'] } },
    issues: { type: 'array', items: { type: 'object', properties: {
      severity: { type: 'string', enum: ['high', 'medium', 'low'] }, issue: { type: 'string' },
      evidence: { type: 'string' }, fix: { type: 'string' } },
      required: ['severity', 'issue', 'evidence', 'fix'] } },
    summary: { type: 'string' },
  },
  required: ['verdict', 'fix2_claims', 'issues', 'summary'],
}

phase('Verify')
const v1 = await tryAgent(CONTEXT + `

YOUR TASK (step 1 of 3): an independent check. Nobody has verified fix round 2 yet. Do not edit anything; check and report.
1. Read ${W}/build_reports/review2.json and f2_fix.md. For every claim in f2_fix.md, check it yourself against the files and by running the code. Put each claim in fix2_claims with holds yes, partly or no and the evidence.
2. Run: selftest.py; validate_skills.py; the 3.11 syntax checks (ast.parse feature_version (3, 11) plus ${W}/research/fstring311_check.py) on every skill script; score_topics.py and make_page.py on today's saved candidates in a temp copy (the output should match the saved page); the bundled example offline with the network blocked (HTTPS_PROXY and HTTP_PROXY at http://127.0.0.1:9, CLAUDECODE unset) from an extracted copy of the upload zip, outside the repo.
3. A fresh completeness pass against ${W}/user_request.txt: anything the user asked for that the skill still does not do, or does in a way the user would not expect. Judge the page as the user would: very short, simple, a 5 to 10 year old can follow the card faces, all sources at the end.
4. Privacy and repo hygiene across every new or changed file in R (use git status): the Windows user folder name or any C:/Users/ or AppData path, personal email addresses, the GitHub owner name in code, API keys or tokens, files over 50 MB, absolute paths in run files.
5. Facts on today's 3 GO cards: check each headline number and the title claims against their cited sources with the web tools (read pages, do not download files). Flag anything wrong, overstated or without a primary source.
Verdict "pass" only if no high or medium issue is left. Every issue needs evidence and an exact fix.`, { label: 'verify fix round 2', phase: 'Verify', schema: REVIEW_SCHEMA }, 4)
if (!v1) { log('Stopping: the verify step failed 4 times'); return { stopped: 'verify failed' } }
const openV1 = v1.issues.filter(i => i.severity !== 'low').length
log('Verify: ' + v1.verdict + ', ' + openV1 + ' high or medium, ' + (v1.issues.length - openV1) + ' low')

phase('Fix')
const f3 = await tryAgent(CONTEXT + `

CHECK RESULT (step 1):
${JSON.stringify(v1, null, 1)}

ALSO OPEN FROM FIX ROUND 2 (fix these too):
- The research reports and model reports copied into the dossier (R/Strategy/nukeit/2026-11-14_topic-finder-research/) contain absolute scratchpad paths with the Windows user folder name. Replace every such absolute path prefix (anything like C:/Users/<name>/... or <home>/AppData/Local/Temp/claude/.../scratchpad/topic_finder) with a short neutral label such as "<work folder>" or the matching repo-relative path when the file is in the dossier. Do the same in any other new repo file the check flagged. Keep the meaning of every sentence.
- The bank card's numbers had no primary source (the IRDAI consultation paper was not found). Try once more with the web tools to find the IRDAI paper or an IRDAI press release page; if you find it, cite it as the primary source; if not, keep the 3 agreeing secondary sources and make the card's Careful line say plainly that the regulator's paper itself was not found online, so we read it before scripting.
- The "Also checked" line "G1 fit: D2 self-relevance is 1 (needs 2)" is jargon on the page; make the page say it in plain words (for example "not about our viewers' own money or life").

YOUR TASK (step 2 of 3): fix every high and medium issue from the check, the open items above, and the quick low ones. Then rerun selftest.py, validate_skills.py, the 3.11 syntax checks, build_snapshots.py and build_zip.py (from R), rescore today's saved candidates and regenerate today's page if anything feeding it changed, and rebuild the dossier example page if the page code changed. Final answer: each issue with fixed or not fixed (and why), files changed, check results.`, { label: 'final fixes', phase: 'Fix' }, 4)
if (!f3) { log('Stopping: the fix step failed 4 times'); return { stopped: 'fix failed', v1 } }

phase('Confirm')
const v2 = await tryAgent(CONTEXT + `

STEP 1 CHECK RESULT:
${JSON.stringify(v1, null, 1)}

STEP 2 FIX REPORT (verify it; do not trust it):
${f3}

YOUR TASK (step 3 of 3): confirm. Do not edit anything. For every issue in the step 1 check and every open item the fixer lists, check whether it is really fixed, with evidence. Rerun selftest.py, validate_skills.py, the 3.11 syntax checks, the offline run from the extracted upload zip with the network blocked, and a privacy scan of all new and changed repo files (Windows user folder name, C:/Users/ or AppData paths, personal emails, owner name in code, keys, files over 50 MB). Read today's page once more as the user would. Use fix2_claims for the step 2 fixes (claim, holds, evidence). Verdict "pass" only if no high or medium issue is left.`, { label: 'confirm', phase: 'Confirm', schema: REVIEW_SCHEMA }, 4)

const head = t => { const s = typeof t === 'string' ? t : JSON.stringify(t || ''); return { chars: s.length, head: s.slice(0, 400) } }
return { v1, f3: head(f3), v2 }
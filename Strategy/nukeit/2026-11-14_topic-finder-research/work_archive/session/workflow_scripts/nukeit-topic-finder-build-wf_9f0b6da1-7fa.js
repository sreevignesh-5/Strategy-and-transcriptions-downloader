export const meta = {
  name: 'nukeit-topic-finder-build',
  description: 'Finalise the model, build the nukeit-topic-finder skill, live-test it today, then review and fix, one agent at a time',
  phases: [
    { title: 'Model v1.2', detail: 'apply the second audit fixes' },
    { title: 'Build scripts', detail: 'scripts, model file, assets, selftest' },
    { title: 'Build skill docs', detail: 'SKILL.md, references, evals, registry, dossier, zip' },
    { title: 'Live test', detail: 'Code mode run for today, Chat mode simulation, evals' },
    { title: 'Review', detail: 'independent skeptic and completeness review' },
    { title: 'Fix', detail: 'apply review and test fixes' },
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

const CONTEXT = `You are one agent in a strict one-at-a-time team building the "nukeit-topic-finder" skill for NukeIt, a Tamil (Tanglish) YouTube channel of business and marketing explainers. Today is ${D}.

PATHS
- Work folder W = ${W}
  - The user's own request, verbatim: ${W}/user_request.txt. Read it fully first. It is the definition of done.
  - Research reports: ${W}/research/reports/01_our_videos.md, 02_psychology_algorithm.md, 03_trend_timing.md, 04_listening.md, 05_packaging.md. Section 4 of 05 is the build spec.
  - Research data and prototypes: ${W}/research/ (trend_study/, listening/, env_check_prototype.py, saturation_check.py, stdlib_probe.py, fstring311_check.py, validate_skill_prototype.py, fm_final.py, tamil_longform_all.csv).
  - Model: ${W}/model/ (train.py, weights_v1.json, tf_model_proto.py, backtest_results.json, code/, data/, labels/, blind/). Model reports: ${W}/model/reports/ (m3_backtest.md v1.0, m4_after_audit.md v1.1, audit1.json, audit2.json).
- Repo clone R = ${R} (the user's private GitHub repo). Read R/CLAUDE.md for house rules. New skill folder SK = ${SK}

RULES FOR EVERY AGENT
- Read the files your task names fully; skip what your task does not need.
- Save your work to files as you go. If the internet drops, your step is retried. A retry must first check what an earlier attempt already saved and continue from there, not redo it.
- Git: never run a git command that changes anything (no add, commit, push, checkout, reset, stash). git status and git diff are fine. R/CLAUDE.md says to push after every change; in this team the lead does all git work, history entries, memory notes and chat copies at the end, so you must not.
- Never start a paid service (Apify or similar). Never type secrets, API keys or personal email addresses anywhere. TF_CONTACT is a team contact the user sets later; do not invent one.
- Skill scripts: Python 3.11 syntax, standard library only, UTF-8 stdout, a timeout and a cache on every network call, optional modules (yt_dlp, playwright) imported only inside try blocks. Check every script with ast.parse(source, feature_version=(3, 11)) and ${W}/research/fstring311_check.py. This PC has Python 3.14; run Python with -X utf8. Use Windows-style paths (C:/...) inside Python.
- House style for anything the user reads: simple "we/our" voice, Indian English a 10 year old understands, short sentences, no em or en dashes, no emojis, Indian number words (lakh, crore).
- Honesty: label EVIDENCE vs JUDGMENT; never write "sure", "guaranteed" or "will definitely"; every number shown has a source and a date.
- If the harness refuses to let you Write a .md file, write it with Python through Bash instead. Skill and repo .md files are product files and must exist on disk.
- Your final answer is a report for the lead: what you did, every file created or changed (full paths), every check you ran with its result, and what is still open. Keep it under 1,500 words unless your task says otherwise.

LEAD'S DESIGN DECISIONS (these win where 05 differs)
1. The page the user gets. Each topic card shows exactly what the user asked for:
   - Topic name: a working title in NukeIt's own style.
   - Labels: GO or MAYBE; NOW ("publish by <date>") or TIMELESS; route (Tamil Nadu, India to Tamil, or World to Tamil); pillar; Long or Short.
   - Why it will work: up to 3 short points.
   - Curiosity point: the one question that makes a Tamil viewer click.
   - What viewers get: the benefit, feeling or value they take away (what is in it for them).
   - Still hot on publish day? (NOW topics only): one line with a natural frequency, like "about 8 in 10 topics like this were still wanted 2 weeks later".
   - Enough for a long video?: one line on script scope (story, numbers, our angle, enough turns to hold 10 to 15 minutes); if not, it becomes a Short.
   - Likely views: a range plus our usual number, with an honest confidence word.
   - Careful: one line.
   - A closed Details box: how it did at each ranking step, the driver scores, EVIDENCE or JUDGMENT labels.
   - ALL sources go at the END of the page in one numbered list; cards cite them as [1], [2].
   - Footer "Also checked": each dropped topic, the step where it dropped, one reason.
   - At most 3 long cards plus up to 4 Shorts lines, at most 3 phone screens before the sources. "No topic for today" (with one reason and the next dated peg) when nothing passes. Never pad.
2. Multi-step ranking with reasons. Claude writes the judgments into candidates.json; tf_model.py does all arithmetic and refuses missing fields.
   - Step 1 Fit: niche, pillar and auto-reject filter (channel card).
   - Step 2 Gates G1 fit, G2 safety, G3 data, G4 format router (02).
   - Step 3 Timing, NOW topics only: still-hot share on the publish date by the 03 rules, giving GO NEWS, HOOK ONLY or SKIP NEWS ANGLE.
   - Step 4 Saturation: recent Tamil YouTube supply, giving OPEN GAP, CROWDED, HOT, SATURATED or DEAD (02), and whether our angle is still fresh.
   - Step 5 Demand proof, level 0 to 3: does the audience ask for it (04 themes, fresh comments, Reddit, Trends) and did similar Tamil topics beat their channel's usual (outlier proof)?
   - Step 6 Value and scope: what is in it for the viewer, and is there enough for a 10 to 15 minute story (else route to Short).
   - Step 7 Score: psychology score (02 rubric total, 0 to 100) and the model's views range.
   - Verdict: GO needs every gate passed, timing not SKIP NEWS ANGLE (NOW topics), saturation not SATURATED or DEAD unless the angle is clearly new, demand proof 1 or more, value and scope yes, psychology score 55 or more. MAYBE: passes the gates but one other step is weak. Anything else is dropped with its step and reason.
   - Order: GO before MAYBE, then psychology score, then demand proof, then the model's centred value as a tie-break. Put the exact numbers in references/scoring_rubric.md, code them in tf_model.py, and test them in selftest.py.
3. How the ML is used, honestly (v1.1 model report and audit 2):
   - The trend timing model (03) is the strong prediction piece (day-2 share, AUC 0.84 out of time). Use it for every NOW topic.
   - The topic model S2 in weights_v1.json barely beats a coin. It gives the likely-views range and is logged. It never says "likely hit". Its low-ceiling "Medium" path becomes Low with a "leans low" note until NukeIt's own logged results confirm it.
   - The psychology score P (the 02 rubric, the challenger) leads the sort among passing topics. A topic finder acts only on top ideas, and P's top fifth was the only upper tail that passed the within-channel rule (audit 2). This rule is fixed now, before any NukeIt outcome is logged. Both S2 and P go into the prediction log, so our own videos settle it at retrain time.
   - Say all of this in plain words in references/model_card.md.
4. Audience listening (the user asked for YouTube, Tamil YouTube, Instagram Tamil comments and Reddit):
   - references/audience_themes.md: the 25 themes, what viewers punish, and the comment language facts from 04.
   - Code mode: scripts/collect_comments.py pulls fresh YouTube comments with python -m yt_dlp from a capped list of recent videos (NukeIt plus the top Tamil business competitors named in 04), with polite pauses, a stop at the first block or 429, and a cache. Reddit RSS goes through collect_signals.py within its caps (max 4 calls, 10 s apart).
   - Instagram Tamil comments need Apify, which is paid. The skill must state the estimated cost and ask the user before any run (cap 0.50 USD); otherwise it skips and says so on the page.
   - Chat mode: web search recipes for comments and Reddit threads in English, Tamil script and Tanglish.
   - Every Job A run looks for ideas on all 3 routes (Tamil Nadu direct, India to Tamil, World to Tamil) and says on the page if a route had nothing.
5. Retrain follows the "retrain" block that audit 2 asked for, not 05 section 4.6 literally: same target as training (ln of views over the median of the same channel's 20 nearest uploads, excluding the video), the same 38 features, negative terms allowed, ridge pull toward the current coefficients on the standardised scale, a lambda grid, a guard of 12 logged long rows, no term moving more than 30% per retrain, anchors must pass, the old file goes to model/history/, and the centre and quantiles are recomputed. Use Engaged views from Studio when present (the meaning of views changed on 24 Aug 2026).
6. Code mode saves to the paths in 05 section 4.7. Outside the repo, scripts save to an output folder next to where they run (or the chat's outputs folder if one exists). Scripts find the repo by walking up to channels/skills_registry.json (owner-proof: never type an owner or repo name).`

phase('Model v1.2')
const b1 = await tryAgent(CONTEXT + `

YOUR TASK (step 1 of 6): finalise the topic model as v1.2 inside ${W}/model/.
- Read ${W}/model/reports/m4_after_audit.md and ${W}/model/reports/audit2.json fully.
- Apply every fix in audit2.json (3 medium, 7 low) as its "fix" field says, with these lead choices:
  (a) keep S2 as the shipped model and P as the challenger (no rule change);
  (b) the low-ceiling path returns confidence Low with a "leans low" note, not Medium;
  (c) add the "retrain" block exactly as the third medium issue lists;
  (d) record challenger_upper_tail_beat_chance with its numbers, and make predict() also return P's score and P's centred top-fifth flag so they go into the prediction log;
  (e) fix the NukeIt target to exclude the video itself, then rerun code/build_tables.py and train.py and update every count that changes.
- Keep v1.1 backups in code/ (as the v1.0 ones are). Write the result to weights_v1.json with version "v1.2", and update tf_model_proto.py.
- Run --selfcheck and the all-rows match check against train.py. Run the 3.11 syntax checks on tf_model_proto.py.
- Save the full updated model report (same 10 sections as m4_after_audit.md, plus an "Audit 2 fixes" list) to ${W}/model/reports/m5_v12.md.
- Final answer: that full report text (this task may go past 1,500 words).`, { label: 'model v1.2', phase: 'Model v1.2' }, 4)
if (!b1) { log('Stopping: the model v1.2 step failed 4 times'); return { stopped: 'model v1.2 failed' } }

phase('Build scripts')
const b2 = await tryAgent(CONTEXT + `

MODEL v1.2 REPORT FROM STEP 1 (also saved at ${W}/model/reports/m5_v12.md):
${b1}

YOUR TASK (step 2 of 6): build the skill's code in ${SK}. Do not write SKILL.md or references/ (step 3 does that).
- scripts/: env_check.py, collect_signals.py, collect_comments.py, youtube_supply.py, tf_model.py, score_topics.py, make_page.py, log_tool.py, retrain.py, selftest.py.
- model/weights.json (from ${W}/model/weights_v1.json v1.2, with every block the scripts need) and model/history/ (with a .gitkeep or README line).
- assets/: page_template.html, candidates_example.json (2 GO, 1 MAYBE, 2 dropped, covering all 3 routes and one Short), prediction_log_template.csv, sample_table_data.csv (small, made up, marked SAMPLE).
- Follow 05 section 4 (4.1, 4.4, 4.5, 4.6, 4.7, 4.8) with the lead's design decisions above, which win where they differ.
- Start from ${W}/research/env_check_prototype.py, saturation_check.py, stdlib_probe.py, ${W}/model/tf_model_proto.py, and the trend_study code and tables.
- candidates.json must carry, per topic: title, route, pillar, format, NOW or TIMELESS (with peg and dates for NOW), the 12 driver scores each with a one-line reason, gate inputs, timing inputs, saturation result, demand proof level with evidence, viewer value line, curiosity point, script scope line, who profits, careful line, and source ids. The scorer validates all of it and prints clear errors.
- Page: CSS tokens from R/channels/nukeit/briefs/nukeit_topic_brief.html; strip dashes the way clean() in R/.claude/skills/nukeit-research/scripts/make_brief.py does; light and dark; phone width; system fonts; sources at the end; the card fields from design decision 1.
- selftest.py checks: the anchors (05 4.5 as revised in the v1.2 report), a policy topic fails G2, a trend at 10% of peak on day 2 gets SKIP NEWS ANGLE, the verdict and ordering rules, no dashes or emojis on the page, and the bundled example running end to end offline.
- Run: selftest.py; the 3.11 syntax checks on every script; env_check.py; a live smoke test of collect_signals.py (respect the caps) and collect_comments.py with a tiny cap (2 videos); score_topics.py and make_page.py on the example. Put smoke-test output in ${W}/tests/, not in the repo.`, { label: 'build scripts', phase: 'Build scripts' }, 4)
if (!b2) { log('Stopping: the build scripts step failed 4 times'); return { stopped: 'build scripts failed' } }

phase('Build skill docs')
const b3 = await tryAgent(CONTEXT + `

STEP 2 REPORT (scripts built):
${b2}

YOUR TASK (step 3 of 6): write the skill's instructions, register it in the repo, build the upload zip, and make the research dossier.
- SKILL.md: frontmatter per 05 4.2 using only the 6 allowed keys (name, description, license, compatibility, metadata, allowed-tools; leave out allowed-tools). Update the description so it also mentions the 3 routes and audience comments; at most 1,024 characters, key words in the first 200, no angle brackets, no dashes. Body per 05 4.3, under 500 lines, key rules in the first 40 lines, with Job A as a step checklist that matches the scripts from step 2 exactly (same file names, flags and fields). Include the Instagram cost ask, the "No topic for today" rule, and the 3 routes.
- references/: every file in 05 4.1 plus audience_themes.md. channel_card.md comes from the newest strategy pages under R/Strategy/nukeit/ and reports 01 and 02. model_card.md follows design decision 3 and the v1.2 report (${W}/model/reports/m5_v12.md). retrain_guide.md follows design decision 5. past_videos_snapshot.md and do_not_pitch.md are generated by the build_snapshots recipe.
- evals/evals.json: the 5 cases in 05 4.10, plus one case per route and one Instagram case that expects the cost ask.
- Repo registration, 05 4.9 items 2 to 7: skills_registry.json, build_snapshots.py (with recipe_nukeit_topic_memory), build_zip.py, a new docs/skill_build_log/master_v2/validate_skills.py, deliverables/channel_skills_master_README.md, and the nukeit-research pointer (delete nothing there).
- Repo docs, 05 4.9 item 9, only these: the skills line in CLAUDE.md, the docs/MASTER_GUIDE.md tree, Automations/BACKLOG.md #7, channels/nukeit/README.md (if it exists), and the cache folder in .gitignore. Do NOT edit docs/PROJECT_HISTORY.md or docs/claude_memory/ (the lead does those).
- Research dossier: R/Strategy/nukeit/2026-11-14_topic-finder-research/, following R/Strategy/_template/README.md. README.md (what we built, why, the honest model result in plain words, files, how to rerun); research/ with the 5 reports; model/ with m3, m4, m5 reports and both audits; model/kit/ with train.py, code/build_tables.py, code/check_tables.py, tf_model_proto.py, weights_v1.json, backtest_results.json, data/*.csv, labels/*.csv, blind/ (no file over 50 MB, no secrets; skip data/blind_key.csv only if it is over 50 MB). Add a row to the R/Strategy/README.md index.
- Then run build_snapshots.py and build_zip.py from R, run validate_skills.py, list the zip contents, and check every relative link in every file you wrote.`, { label: 'build skill docs', phase: 'Build skill docs' }, 4)
if (!b3) { log('Stopping: the skill docs step failed 4 times'); return { stopped: 'skill docs failed' } }

phase('Live test')
const b4 = await tryAgent(CONTEXT + `

YOUR TASK (step 4 of 6): test the skill as a real user would, today. Do NOT fix the skill files; log every problem instead. You may create run files and today's page.
(A) Code mode, Job A. Act as Claude Code receiving "NukeIt-ku indha week topic kudu". Follow ${SK}/SKILL.md step by step exactly as written (that is the test): env check, live signals, comments, all 3 routes, saturation, candidates.json, scoring, the 3 checks per GO pick with the WebSearch tool, and the page. Save where the skill says (R/channels/nukeit/research/topic_finder/${D}/ and R/channels/nukeit/briefs/topic_finder/${D}_topics.html). This page is the user's real deliverable for today, so do the research properly. "No topic for today" is a valid result.
(B) Chat mode simulation. Copy the skill folder from the built zip (claude_ai_upload) to a temp folder outside the repo. Run with CLAUDECODE unset and Python network blocked (for example HTTPS_PROXY and HTTP_PROXY pointing at http://127.0.0.1:9), as claude.ai with "package managers only" would be. Run Job C "will <one of today's trends> last 2 weeks?" and Job B "score this topic: <one topic>" the way Chat would (web search plus the offline scorer). Confirm CHAT_SEARCH mode, "rough" labels, lowered confidence, and no repeated blocked fetches.
(C) Run the evals in ${SK}/evals/evals.json that can run here: retrain on the sample data, NO_CODE hand scoring for one topic, the policy trap, the Instagram cost ask (say what the skill would ask; do not run Apify).
(D) Check the page: if Python or Node Playwright is installed, screenshot it at 1280 px and 390 px wide into ${W}/tests/ and look at both; otherwise read the HTML carefully. Check it against design decision 1 and the house style.
Final answer: today's topics (one line each: verdict, route, title), then a numbered problem list (severity high, medium or low; what happened; file and line; suggested fix), then what you could not test.`, { label: 'live test', phase: 'Live test' }, 4)
if (!b4) { log('Stopping: the live test failed 4 times'); return { stopped: 'live test failed' } }

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'fix'] },
    asks: { type: 'array', items: { type: 'object', properties: {
      ask: { type: 'string' }, met: { type: 'string', enum: ['yes', 'partly', 'no'] }, where: { type: 'string' } },
      required: ['ask', 'met', 'where'] } },
    issues: { type: 'array', items: { type: 'object', properties: {
      severity: { type: 'string', enum: ['high', 'medium', 'low'] }, issue: { type: 'string' },
      evidence: { type: 'string' }, fix: { type: 'string' } },
      required: ['severity', 'issue', 'evidence', 'fix'] } },
    summary: { type: 'string' },
  },
  required: ['verdict', 'asks', 'issues', 'summary'],
}

const reviews = []
const fixes = []
let lastReport = 'LIVE TEST REPORT (step 4):\n' + b4
for (let round = 1; round <= 2; round++) {
  phase('Review')
  const rv = await tryAgent(CONTEXT + `

${lastReport}

YOUR TASK (review round ${round}): an independent skeptic review. You did not build this; try to find what is wrong.
- Judge the skill (${SK}), today's page (R/channels/nukeit/briefs/topic_finder/${D}_topics.html) and the report above against the user's request (${W}/user_request.txt), point by point. In "asks", list every distinct thing the user asked for, whether it is met (yes, partly, no) and the file that meets it.
- Check especially: claims the evidence does not support (above all the ML and prediction claims, against ${W}/model/reports/m5_v12.md); whether a 10 year old would understand the page; all sources at the end; the 3 routes; audience listening; the still-hot check for NOW topics; saturation; script scope; what viewers get; whether Chat mode really works with no network; whether the claude.ai upload will pass (frontmatter keys, description length, zip shape); Python 3.11 standard library only; rate limits and the paid-service ask; the repo registration and dossier; broken links; house style.
- Run selftest.py and validate_skills.py yourself, and open a sample of the files.
- Verdict "pass" only if there is no high or medium issue left. Every issue needs evidence (file, line, command output) and an exact fix.`, { label: 'review round ' + round, phase: 'Review', schema: REVIEW_SCHEMA }, 4)
  if (!rv) { log('Review round ' + round + ' failed 4 times'); break }
  reviews.push(rv)
  const open = rv.issues.filter(i => i.severity !== 'low').length
  log('Review round ' + round + ': ' + rv.verdict + ', ' + open + ' high or medium, ' + (rv.issues.length - open) + ' low')
  if (rv.verdict === 'pass' && open === 0 && round > 1) break
  if (rv.issues.length === 0) break

  phase('Fix')
  const fx = await tryAgent(CONTEXT + `

${lastReport}

REVIEW ROUND ${round} RESULT:
${JSON.stringify(rv, null, 1)}

YOUR TASK (fix round ${round}): fix every high and medium issue above, every problem in the report above that the review did not reject, and the low ones that are quick.
- Then rerun selftest.py, validate_skills.py, build_snapshots.py and build_zip.py, and the 3.11 syntax checks.
- If anything that feeds today's page changed, rescore the saved candidates and regenerate today's page. Redo research only where an issue says the research itself was wrong.
- Final answer: each issue with fixed, not fixed (and why), files changed, and check results.`, { label: 'fix round ' + round, phase: 'Fix' }, 4)
  if (!fx) { log('Fix round ' + round + ' failed 4 times'); break }
  fixes.push(fx)
  lastReport = 'FIX ROUND ' + round + ' REPORT (what the last fixer says it changed; verify it):\n' + fx
}

const head = t => { const s = typeof t === 'string' ? t : JSON.stringify(t || ''); return { chars: s.length, head: s.slice(0, 500) } }
return { b1: head(b1), b2: head(b2), b3: head(b3), b4: head(b4), reviews, fixes: fixes.map(head) }
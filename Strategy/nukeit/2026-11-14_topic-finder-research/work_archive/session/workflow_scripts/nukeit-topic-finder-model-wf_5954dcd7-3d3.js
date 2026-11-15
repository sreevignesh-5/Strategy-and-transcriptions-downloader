export const meta = {
  name: 'nukeit-topic-finder-model',
  description: 'Build, blind-label, train and audit the NukeIt topic prediction model, one agent at a time',
  phases: [
    { title: 'Dataset', detail: 'training table, target, splits, blind batches and blind rubric' },
    { title: 'Labelling', detail: '3 blind labellers score topic ideas on the 12 drivers' },
    { title: 'Model', detail: 'train, back-test honestly, export a pure-Python model' },
    { title: 'Audit', detail: 'independent check, fixes, re-check' },
  ],
}

const A = args
const W = A.work
const CONTEXT = `
You are one member of a sequential team building the prediction model inside a "topic finder" skill for NukeIt, a Tamil (Tanglish) YouTube channel on business, money and marketing psychology. TODAY: ${A.date}.

What the model must do: given a topic idea (scored by Claude on 12 viewer drivers, 0 to 3 each, plus a few tags), predict how it will do against the channel's usual views (as a multiple, with a range) and the chance it is a big hit (2x or more) or a flop (0.5x or less). It must be honest: report real accuracy on data it has not seen.

Research already done (read what your task needs, in ${W}/research/reports/):
- 01_our_videos.md: NukeIt's own videos decoded (hits, misses, scope test, gaps, value types).
- 02_psychology_algorithm.md: the 12 drivers D1 to D12 with 0 to 3 anchors and prior weights (section 1), gates, value taxonomy, saturation, rules. Key fact: 15 title KEYWORD drivers explained only 0.4% of the within-channel variation in 8,183 Tamil long videos (research/driver_scan_tagged.csv, research/driver_scan.py), so the model must judge the topic IDEA, not count words.
- 03_trend_timing.md: trend persistence rules (separate model, already built; do not redo).
- 04_listening.md: what Tamil viewers ask for.
- 05_packaging.md: the skill build spec. The shipped model must be weights in JSON plus pure Python 3.11 standard library math (no numpy at run time), so it runs in Claude Code and in Claude chat. Section 4.5 and 4.6 describe weights.json and retraining.

Data:
- ${W}/research/tamil_longform_all.csv: 9,218 Tamil long videos from 36 channels (handle, channel, subs, pulled, id, title, title_ta, views, dur seconds, ts upload unix time, some approximate).
- ${W}/research/driver_scan_tagged.csv: 8,183 of them with med, ratio, lr (log of views over a channel median) and 15 regex keyword drivers (the 0.4% baseline).
- ${W}/inputs/longform_exact_2026-11-11.csv and shorts_timeline_2026-11-11.csv: NukeIt's own long videos and 167 Shorts (some Shorts dates estimated, marked).
- ${W}/research/longform_topic_decode.csv: NukeIt long videos decoded by agent 1.

Working rules:
- Windows, Git Bash. Python 3.14 has numpy, pandas, scikit-learn, scipy. Run python with -X utf8. Write scripts to files with the Write tool, then run them (heredocs mangle backslashes).
- Save all code and data under ${W}/model/ (create subfolders as needed). A guard may block markdown report files: your FINAL MESSAGE is the deliverable, in markdown.
- If files from an earlier attempt of YOUR step already exist and are complete and valid, reuse them instead of redoing work (a network cut can restart a step).
- Mark points EVIDENCE (with the number and file) or INFERENCE. Plain simple English, no em dashes or en dashes.
`

phase('Dataset')
const m1 = await agent(CONTEXT + `
YOUR TASK (step 1 of the model team): build the training table, the blind labelling batches and the blind rubric. Output folder: ${W}/model/.

A. Training table (${W}/model/data/train_table.csv), long videos:
- Start from tamil_longform_all.csv. Keep long videos (dur 240 seconds or more), uploaded 30 or more days before the pull date, with known views. Drop channels with fewer than 40 such videos. Note how many rows and channels remain and why rows were dropped.
- Target: lr = ln(views / local channel median), where the local median is the median views of the same channel's 20 nearest videos by upload time, excluding the video itself (this controls for channel growth and age). Also keep the plain channel-median version for comparison. Check that approximate timestamps do not break the ordering badly; say how you handled them.
- Add NukeIt's long videos from longform_exact_2026-11-11.csv with the same target (they have few videos, so use their whole-channel median and say so). Flag channel = NukeIt.
- Columns: id, channel, handle, title, title_ta, views, dur, ts, age_days, lr, lr_chan, is_outlier_2x (lr >= ln 2), is_flop (lr <= ln 0.5), group (business or general: reuse the group column of driver_scan_tagged.csv where ids match; classify the rest the same way), plus the 15 keyword driver columns where available.
- Splits: split_time (per channel, the newest 20% of videos = test), and fold_channel (channel id for leave-channel-out).

B. Shorts table (${W}/model/data/shorts_table.csv): NukeIt's standalone Shorts from shorts_timeline_2026-11-11.csv with lr against the median of the 15 nearest Shorts by date (flag estimated dates; exclude promo or teaser Shorts that only advertise a long video, using the same rule agent 1 used, see 01_our_videos.md section 2b and ${W}/research/shorts_codes.tsv).

C. Labelling sample:
- Sample about 840 long videos from the competitor table, stratified by channel and by lr quintile (equal numbers per quintile, spread across channels; keep sampling weights so step 3 can reweight to the population). Add every NukeIt long video and every NukeIt standalone Short.
- Pick 45 ANCHOR items (spread across quintiles, channels and formats, including 3 NukeIt items) that ALL three labellers will score, so step 3 can measure agreement.
- Shuffle and split into 3 batch files of equal size, each also containing the 45 anchors: ${W}/model/blind/batch_1.csv, batch_2.csv, batch_3.csv. Blind columns ONLY: item_id (an opaque code like T0001, not the YouTube id), format (long or short), title, title_ta. No channel name, no views, no dates, no YouTube ids. Keep the mapping item_id to video id and weights in ${W}/model/data/blind_key.csv (labellers must never open it).

D. Blind rubric (${W}/model/blind/rubric_blind.md): the 12 drivers D1 to D12 with clear 0, 1, 2 and 3 anchors, built from 02_psychology_algorithm.md section 1 but with EVERY view count, outcome, hit or miss story and channel performance number removed (labellers must not learn outcomes). Use neutral made-up examples where an anchor needs one. Add these tags with definitions:
- pillar: P1 business stories and models, P2 marketing and consumer psychology, P3 industry deep dives and money systems, P4 trending, none
- route: R1 directly Tamil Nadu, R2 India story with a Tamil or Indian wallet angle, R3 world story with no Indian stake, none
- vein: fmcg_food_retail, rise_fall, autos, local_business_earnings, tech_startups, x_vs_y, money_systems, politics_policy, history_geopolitics, cinema_celebrity, sports, crime_scam, other
- flags (0 or 1): tips_or_warning_list, forecast, policy_or_politics_debate, news_peg (tied to a dated event), pity_or_sadness, fits_in_60_seconds (the whole answer fits in a Short)
- Instruction: judge the topic IDEA behind the title (what the video is about and what the viewer gets), not the wording or clickbait style. If the title is unclear, score from the most likely topic and mark unclear = 1.
Also write the exact output format for labellers: a CSV with item_id, D1..D12, pillar, route, vein, the 6 flags, unclear, note (5 to 10 words on the core idea).

Final message: the data card (rows, channels, target definition, distributions, outlier and flop rates, how the sample was drawn, file list) and anything step 3 must know. Keep it under 1,500 words.`, { label: 'build dataset', phase: 'Dataset' })

phase('Labelling')
const labelPrompt = (n) => `
You are a careful, BLIND labeller for a research dataset about YouTube topic ideas for Tamil viewers. TODAY: ${A.date}.

Read ONLY these two files, and nothing else on disk or the web:
1. ${W}/model/blind/rubric_blind.md (the scoring guide)
2. ${W}/model/blind/batch_${n}.csv (your items)
Do NOT open any other file in ${W} or anywhere else (no tables, keys, reports or other batches), and do not look anything up online. The research depends on you not knowing how any video performed. If you recognise a video, ignore what you know about its success.

For every row in batch_${n}.csv, score the topic idea exactly as the rubric says: D1 to D12 (0 to 3), pillar, route, vein, the 6 flags, unclear, and a 5 to 10 word note on the core idea. Titles may be in English, Tanglish or Tamil script (title_ta is the Tamil title when present); read both.

How to work:
- Read the whole rubric first. Then work in chunks of about 40 rows. After each chunk, append your rows to ${W}/model/labels/labels_batch_${n}.csv (create the folder and header on the first chunk) using a small Python script you write to a file, so nothing is lost if the connection drops. If that labels file already exists from an earlier attempt, check which item_ids are done and continue from there.
- Be consistent: the same idea gets the same scores wherever it appears. Use the full 0 to 3 range; do not give everything 1 or 2.
- When finished, check the file: one row per item_id in the batch, no missing values, scores in range. Fix any gaps.
Environment: Windows, Git Bash, run python with -X utf8.

Final message: rows labelled, any rows marked unclear, and 5 lines on hard cases or rubric ambiguities you noticed (no outcome guesses).`
const l1 = await agent(labelPrompt(1), { label: 'blind labels batch 1', phase: 'Labelling' })

// Network cuts on the user's side kill agents with ENOTFOUND. Retry each later step up to 4 times
// (each failed try already waits a few minutes inside the API client), and never move on with gaps.
async function tryAgent(prompt, opts, tries) {
  for (let i = 1; i <= tries; i++) {
    const r = await agent(prompt, i === 1 ? opts : Object.assign({}, opts, { label: opts.label + ' (try ' + i + ')' }))
    if (r) return r
    log(opts.label + ' failed on try ' + i + (i < tries ? ', retrying' : ', giving up'))
  }
  return null
}
const RERUN = `
NOTE: this is a rerun after an internet cut stopped the first attempt. Check ${W}/model/labels/ for your labels file and continue from the last saved item_id; do not redo rows that are already saved and valid.`
const l2 = await tryAgent(labelPrompt(2) + RERUN, { label: 'blind labels batch 2', phase: 'Labelling' }, 4)
const l3 = l2 ? await tryAgent(labelPrompt(3) + RERUN, { label: 'blind labels batch 3', phase: 'Labelling' }, 4) : null
if (!l1 || !l2 || !l3) {
  log('Stopping before the model step: a labelling batch is missing')
  return { stopped: 'labelling incomplete', l1: !!l1, l2: !!l2, l3: !!l3 }
}

phase('Model')
const m3 = await tryAgent(CONTEXT + `
NOTE: an earlier attempt of this step was stopped because 2 of the 3 label batches were missing. All 3 are complete now. Start this step fresh.
YOUR TASK (step 3 of the model team): train and honestly back-test the topic prediction model. Inputs: ${W}/model/data/ (train_table.csv, shorts_table.csv, blind_key.csv), ${W}/model/labels/labels_batch_1..3.csv, ${W}/model/blind/rubric_blind.md. Step 1's data card is below.

1. Merge labels to outcomes through blind_key.csv. Check coverage. For the 45 anchors: agreement between the 3 labellers per driver (Spearman or ICC) and on the total score; average the 3 labels for anchors; check for batch effects (one labeller scoring higher overall) and correct them if real.
2. Features: D1 to D12, the 6 flags, pillar, route and vein dummies (merge rare levels), unclear. Also compute the PRIOR score from 02_psychology_algorithm.md section 1.0 (long-form weights; the formula, gates as flags, penalty) WITHOUT fitting anything.
3. Models to compare on the long videos (target lr; also P(2x outlier) and P(flop)):
   - B0 nothing (predict the channel median);
   - B1 the 15 keyword drivers (the 0.4% baseline);
   - P the prior rubric score, unfitted;
   - L learned: ridge (lr) and L2 logistic (outlier, flop) on the features;
   - S shrunk: the learned weights pulled toward the prior (choose the pull by cross-validation);
   - optionally one small tree model (gradient boosting) only as a ceiling check; the shipped model must be linear so it runs in pure Python.
   Use sampling weights to reweight to the population for calibration and rates.
4. Honest testing: leave-channel-out cross-validation (grouped by channel) AND the time split (train on older 80%, test on newest 20%). Report Spearman, R squared out of sample, AUC for outlier and flop, calibration in bins (predicted vs actual rate), and bootstrap 95% intervals. Report the business-channel subset separately. Then the NukeIt check: the blind-labelled NukeIt long videos and Shorts scored by the chosen model (rank correlation; small n, say so). For Shorts, test the Shorts weights from section 1.0 of 02 and a refit only if n allows.
5. Choose the shipped model with a clear reason. Export:
   - ${W}/model/weights_v1.json: version, trained_on, n_rows, features in order, coefficients, intercept, standardisation if any, the prior weights, the blend factor, residual SD (for the view range), calibration tables (score or predicted lr to P(2x), P(flop), and the 10th, 50th and 90th percentile multiples), the channel medians for NukeIt (long-form all-time about 15K, recent about 43K, Shorts recent about 11K; recompute from the inputs), and a provenance note per block.
   - ${W}/model/tf_model_proto.py: Python 3.11 STANDARD LIBRARY ONLY (math, json, csv, statistics). predict(candidate_dict, weights) returns predicted lr, multiple, view range, P(2x), P(flop), the top 3 drivers that pushed the score up and the top 2 that held it down, and a confidence level (High, Medium, Low; never certain) with a rule you state. Add a self-check that reproduces the sklearn predictions on 20 rows to 1e-6.
   - ${W}/model/train.py (the full training and testing script, re-runnable) and ${W}/model/backtest_results.json (every metric).
6. Plain-language summary for the user (a 10-year-old should follow it): how often the model picks the better of two topics, how often its "big hit" calls come true, and what it cannot know (thumbnail, title craft, timing luck, host). No jargon in that part.

Be strict about leakage: nothing that uses views may feed a feature; anchors and NukeIt rows must not leak into training folds they are tested in; pick hyperparameters only inside training folds.

Step 1 data card:
${m1}

Final message: the full back-test report in markdown (methods, every metric with intervals, comparison table, chosen model and why, NukeIt check, honest limits, file list). Keep it under 2,500 words.`, { label: 'train and back-test', phase: 'Model' }, 4)
if (!m3) {
  log('Stopping: the model step failed 4 times')
  return { stopped: 'model step failed', l1: true, l2: true, l3: true }
}

phase('Audit')
const AUDIT_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'fix'] },
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          severity: { type: 'string', enum: ['high', 'medium', 'low'] },
          issue: { type: 'string' },
          evidence: { type: 'string' },
          fix: { type: 'string' },
        },
        required: ['severity', 'issue', 'evidence', 'fix'],
      },
    },
    reproduced: { type: 'string' },
    summary: { type: 'string' },
  },
  required: ['verdict', 'issues', 'reproduced', 'summary'],
}
const auditPrompt = (report, round) => CONTEXT + `
YOUR TASK: independent skeptical audit (round ${round}) of the topic prediction model. Assume it is wrong until you have checked it yourself. Files: ${W}/model/ (data/, blind/, labels/, train.py, weights_v1.json, tf_model_proto.py, backtest_results.json).
Check, by re-running code and reading files:
1. Leakage: could any feature or label carry outcome information? Is rubric_blind.md really free of view counts and outcomes? Do blind batch files contain channel names, ids, dates or views? Are hyperparameters chosen only inside training folds? Do anchors or NukeIt rows leak?
2. Target: is the local-median target computed correctly (excluding the video itself, right neighbours, age handled)? Spot-check 10 rows by hand.
3. Statistics: rerun train.py; do the metrics match backtest_results.json and the report? Are intervals sensible? Is the comparison against the keyword baseline and the unfitted prior fair? Is calibration real or overfit? Small-n claims (NukeIt) worded honestly?
4. Labels: agreement on anchors, batch effects, lazy labelling (too many 1s and 2s), missing rows.
5. Shipping: does tf_model_proto.py run on Python 3.11 standard library only (no numpy, no 3.12-only syntax such as f-strings reusing the outer quote), match the trained model, handle missing fields with clear errors, and never say "certain"? Does weights_v1.json contain everything section 4.5 of 05_packaging.md needs?
6. Plain-language claims: is every sentence for the user supported by a number?
Verdict "fix" if any high or medium issue exists. Give exact fixes.
The model report under audit:
${report}`

let report = m3
let audit = await tryAgent(auditPrompt(report, 1), { label: 'audit round 1', phase: 'Audit', schema: AUDIT_SCHEMA }, 4)
let fixed = null
let audit2 = null
if (audit && audit.verdict === 'fix') {
  fixed = await tryAgent(CONTEXT + `
YOUR TASK: apply the audit fixes to the topic prediction model in ${W}/model/, rerun training and tests, and update weights_v1.json, tf_model_proto.py, train.py and backtest_results.json. Fix every high and medium issue; fix low ones when cheap. If you disagree with an issue, say why with evidence.
Audit findings (JSON):
${JSON.stringify(audit)}
Previous report:
${report}
Final message: the full UPDATED back-test report in markdown (same structure as before, under 2,500 words), then a section "Audit fixes" listing each issue and what you did.`, { label: 'apply audit fixes', phase: 'Audit' }, 4)
  if (fixed) {
    report = fixed
    audit2 = await tryAgent(auditPrompt(report, 2), { label: 'audit round 2', phase: 'Audit', schema: AUDIT_SCHEMA }, 4)
  }
}

const out = { m1, l1, l2, l3, m3, fixed }
const summary = {}
for (const k of Object.keys(out)) {
  const t = typeof out[k] === 'string' ? out[k] : JSON.stringify(out[k] || '')
  summary[k] = { chars: t.length, head: t.slice(0, 500) }
}
summary.audit1 = audit
summary.audit2 = audit2
return summary

export const meta = {
  name: 'topic-finder-v101-review',
  description: 'Two sequential independent reviews of the nukeit-topic-finder 1.0.1 fixes after the claude.ai test',
  phases: [{ title: 'Code review' }, { title: 'Requirements review' }],
}

const REPO = '<repo>'
const SCRATCH = '<work folder>/review_v101'
const ZIP = '<work folder>/upload_v101/nukeit-topic-finder.zip'

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'pass_with_low_issues', 'fail'] },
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
    checked: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['verdict', 'issues', 'checked', 'summary'],
}

const COMMON = `
Context: the skill nukeit-topic-finder (Claude Code + claude.ai skill that finds YouTube topics for the Tamil channel NukeIt) lives at ${REPO}/.claude/skills/nukeit-topic-finder/. It was just tested inside claude.ai. The test log is ${REPO}/Strategy/nukeit/2026-11-14_topic-finder-research/build_log/09_claude_ai_test.md. It lists the problems found. The fixes for version 1.0.1 are UNCOMMITTED changes in the repo: see them with \`git -C "${REPO}" diff HEAD -- .claude/skills/nukeit-topic-finder\` plus the new untracked file .claude/skills/nukeit-topic-finder/model/scorer_offsets.json.
The fixes:
1. Deal-stage rule: SKILL.md rule 14 and A10 bullet, references/plain_words.md section 2b, and a hard check in scripts/score_topics.py (STAGE_DONE, stage_texts, stage_problems): finished-deal words like "now owns", "took over", "has bought" in our own claim fields are refused (exit 2) unless value.careful says the deal closed (and does not say "not closed" / "check it has closed").
2. Scorer offsets for Chat: a copy of the Claude Opus 5.5 offsets ships as model/scorer_offsets.json; SKILL.md A11 says which file to use; score_topics.py's no-offsets note names the bundled file; calibrate_scorer.py docstring step 5; model_card.md note. (Note: per model_card section 3 these offsets move P by about 0 points on a long idea; the gain is consistent labels and log rows.)
3. make_page.py source_where(): "File in our repo:" only for real paths, "Note:" for other notes, nothing when empty.
4. Reply length: SKILL.md A14 and plain_words.md section 5 (one sentence per line, about 80 words; one extra line only for a user decision; then the log line).
5. SKILL.md rule 5: use a news page's "Updated on"/"Published" date; "undated" only when none shows.
6. Version 1.0.1 in SKILL.md metadata, tf_common.SKILL_VERSION, signal_recipes.md user agent. selftest.py has a new test_round4 (now 137 checks).
House rules for anything the skill shows users: no em or en dashes, no emojis, simple Indian English a 10-year-old understands. Scripts must be Python 3.11 syntax, standard library only.
Rules for you: this is a READ-ONLY review. Do not edit, create or delete any file inside ${REPO} and do not run git commands that change anything (no add, commit, checkout, stash, reset). You may write scratch files only inside ${SCRATCH} (create it). Run Python as \`python -X utf8\` with C:/ style paths. Never download files from the internet, never make network calls, and never run paid services. Report only real, evidenced problems; do not pad. Severity: high = wrong output a user would act on or a crash; medium = a rule the fix promised but does not deliver, or a likely false block on a normal title; low = wording or polish.
`

async function tryAgent(prompt, opts) {
  for (let i = 1; i <= 4; i++) {
    const r = await agent(prompt, { ...opts, label: `${opts.label} try ${i}` })
    if (r) return r
    log(`${opts.label}: try ${i} returned nothing; retrying`)
  }
  return null
}

phase('Code review')
const code = await tryAgent(`${COMMON}
YOUR LENS: code correctness and adversarial testing of the changed scripts.
Do all of this:
- Read the diff of scripts/score_topics.py, make_page.py, selftest.py, tf_common.py, calibrate_scorer.py.
- Run the full self-test: python -X utf8 "${REPO}/.claude/skills/nukeit-topic-finder/scripts/selftest.py" and report the count.
- Check Python 3.11 syntax of every script with ast.parse(src, feature_version=(3,11)).
- Attack the stage check with realistic NukeIt titles and lines, importing score_topics from the scripts folder and calling stage_problems on a copy of assets/candidates_example.json with one field changed. Try at least 25 cases, in English and Tanglish, that SHOULD pass (normal titles that are not deal claims, e.g. "Who Really Owns Tata?", "Who Runs Your Ration Shop", "Why Jio Took Over Your Data Habit" style metaphors, "Tamils bought 10 tonnes of gold", closed historical deals with a proper Careful) and that SHOULD be refused (agreed deals written as done, "now controls", "takes over", "has acquired"). Report every false block of a normal title and every miss of an overclaim, with the exact string.
- Check that the real run files still pass: ${REPO}/channels/nukeit/research/topic_finder/2026-11-14/candidates.json through score_topics.py with --no-log and --scored into your scratch folder (set TF_RUN_DATE=2026-11-14).
- Check make_page.source_where on edge cases: urls, Windows paths, "S5 notes", text with a dot like "v1.2 notes", empty, None-ish, HTML special characters (escaping).
- Check stage_problems never crashes on malformed candidates (value as a string, drivers as a list, missing keys).
Return the schema. In "checked" list each thing you ran.`, { label: 'review: code', phase: 'Code review', schema: REVIEW_SCHEMA, effort: 'high' })

phase('Requirements review')
const reqs = await tryAgent(`${COMMON}
YOUR LENS: does 1.0.1 really fix what the claude.ai test found, and is it consistent and uploadable?
Do all of this:
- Read build_log/09_claude_ai_test.md and, for each of its problems 1 to 4, say whether the change fixes it, with evidence.
- Pretend you are Claude in a claude.ai chat with no repo (mode CHAT_SEARCH), reading only SKILL.md and the files it points to. Following the text literally: (a) would you pass --scorer-offsets with the bundled file, and is the path you would use clear? (b) would you write "Now Owns" for an agreed deal, and what tells you not to? (c) how long would your reply be? Quote the lines that decide each.
- Check that SKILL.md rule 14, the A10 bullet, plain_words.md section 2b and the regex in score_topics.py list the same words and agree with each other. Report contradictions.
- House style on every changed .md file and on the new SKILL.md lines: no em or en dashes (U+2013, U+2014), no emojis, short simple sentences.
- SKILL.md limits for claude.ai: frontmatter valid, name and description unchanged, description at most 1,024 characters, body length reasonable. Version 1.0.1 everywhere (SKILL.md, tf_common.py, signal_recipes.md); grep for any leftover "1.0.0" that is not historical.
- Open the new upload zip ${ZIP} with Python zipfile (read only): one top folder nukeit-topic-finder/, SKILL.md inside, model/scorer_offsets.json inside, file count, nothing private (no 'sreev', no email addresses, no 'AppData' paths), no __pycache__.
- Check the bundled model/scorer_offsets.json equals ${REPO}/channels/nukeit/research/topic_finder/scorer_offsets.json.
- Check evals/evals.json: is there a case that would catch the stage overclaim? If not, say so as a low issue with the exact case to add.
Return the schema. In "checked" list each thing you checked.`, { label: 'review: requirements', phase: 'Requirements review', schema: REVIEW_SCHEMA, effort: 'high' })

return { code, reqs }

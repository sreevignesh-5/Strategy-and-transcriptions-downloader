export const meta = {
  name: 'topic-finder-v103-api-review',
  description: 'Independent review of api_listen.py (Reddit API and Instagram Graph API) in nukeit-topic-finder 1.0.3',
  phases: [{ title: 'Review' }],
}

const REPO = '<repo>'
const SCRATCH = '<work folder>/review_v103'

const SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['pass', 'pass_with_low_issues', 'fail'] },
    issues: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['high', 'medium', 'low'] }, issue: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'issue', 'evidence', 'fix'] } },
    checked: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['verdict', 'issues', 'checked', 'summary'],
}

const PROMPT = `Review a small addition to the skill nukeit-topic-finder (version 1.0.3) at ${REPO}/.claude/skills/nukeit-topic-finder/. The user asked: add code that pulls Reddit and Instagram through APIs, with minimal changes and only one new rule. Uncommitted changes: \`git -C "${REPO}" diff HEAD -- .claude/skills/nukeit-topic-finder\` plus the new files scripts/api_listen.py and references/api_setup.md.

What was added:
- scripts/api_listen.py: Reddit through the official API (app-only OAuth, client_credentials grant, then oauth.reddit.com /r/<sub>/top or /search and /r/<sub>/comments/<id>), and comments on our OWN Instagram posts through the Instagram Graph API (/{ig-user-id}?fields=username, /{ig-user-id}/media, /{media-id}/comments; token sent in an Authorization: Bearer header; host graph.facebook.com by default or graph.instagram.com). Keys come only from environment variables. Comments go through collect_comments.real_viewer_filter and analyse. It writes <run folder>/api_listening.json. No keys means 'skipped'.
- SKILL.md: one rule in A4 (the APIs bullet), one line in the file list, and version 1.0.3. references/api_setup.md has the setup steps. selftest.py round 6 tests it offline with fake answers (155 checks). tf_common.py and signal_recipes.md only got the version bump.

Do all of this:
1. Run selftest.py and report the count. Run api_listen.py with no keys set (use --out-dir inside ${SCRATCH}) and confirm 'skipped' and exit 0.
2. Check the API calls against the official docs (read the docs pages with WebSearch and WebFetch; never download files):
   - Reddit OAuth2 app-only flow: the token URL, the grant type, the basic auth, the User-Agent rule, the bearer header (lowercase 'bearer' is OK?), the endpoints and parameters (t, limit, restrict_sr, sort, depth, raw_json), the response shapes, and the rate limits;
   - Instagram Graph API: can a Bearer header carry the token on graph.facebook.com and on graph.instagram.com? Are the field names right (username, caption, timestamp, like_count, comments_count, permalink, media_type, and on comments text, timestamp, like_count, username)? Is the limit param right? Is it true that other accounts' comments are not available?
   Report only real mismatches, with the doc URL.
3. Security and privacy: the keys are never printed, logged, written to api_listening.json, written to the Fetcher cache (look at tf_common.Fetcher: what does it write? the cache key and the URL, not the headers?), or put in a URL. Error messages leak nothing.
4. Robustness: odd JSON shapes, an empty subreddit, deleted comments ('[deleted]' or '[removed]' bodies, which should probably be left out), a 401 or 403 from the token endpoint, a network error, the caps (40 calls, 1 s apart), and stopping at 401, 403 or 429. Python 3.11 syntax, standard library only.
5. Nothing else changed: the other scripts behave as before (only the version string changed in tf_common and signal_recipes), and SKILL.md has only the one new A4 bullet plus the file-list line and the version.
Rules: READ-ONLY review. Do not edit files in ${REPO} and run no git commands that change anything. Scratch files only in ${SCRATCH}. Python as python -X utf8 with C:/ paths. No paid services, no downloads, and no real API calls with keys (there are none). Severity: high = it would crash, leak a key, or break the existing skill; medium = an API call that would fail against the real API, or a promised behaviour missing; low = polish.`

async function tryAgent(prompt, opts) {
  for (let i = 1; i <= 4; i++) {
    const r = await agent(prompt, { ...opts, label: `${opts.label} try ${i}` })
    if (r) return r
    log(`${opts.label}: try ${i} returned nothing; retrying`)
  }
  return null
}

phase('Review')
return await tryAgent(PROMPT, { label: 'review: api_listen.py', phase: 'Review', schema: SCHEMA, effort: 'high' })

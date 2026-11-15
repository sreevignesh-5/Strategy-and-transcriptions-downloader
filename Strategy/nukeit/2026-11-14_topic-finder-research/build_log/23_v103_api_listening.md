# 23 Version 1.0.3: Reddit and Instagram through official APIs (15 Nov 2026)

The user asked: "try to use API in code ... for pulling that Reddit and Instagram thing ... Don't do much changes. Just add only one this rule".

## What changed

- **New `scripts/api_listen.py` (Claude Code only, standard library):**
  - **Reddit** through its official API: an app-only OAuth token, then the week's top posts (or a search) in r/Chennai, r/TamilNadu, r/personalfinanceindia and r/IndianConsumer, with the top comments of each post.
  - **Comments on our own Instagram posts** through the Instagram Graph API.
  - **How it reads:** comments go through the same real-viewer filter as YouTube comments, and deleted, removed and AutoModerator comments are left out. The script writes `api_listening.json` and the `listening` lines.
  - **Politeness:** at most 40 calls per site, 1 second apart, stopping at the first 401, 403 or 429. Instagram also stops after 2 failed comment calls in a row.
- **Keys stay with the user.** They come only from environment variables the user sets, and are never asked for, printed, written to a file or put in a URL (the Instagram token goes in a header). With no keys, both sources say "skipped" and the run goes on as before.
- **SKILL.md: one rule** (the APIs bullet in A4), plus one file-list line and version 1.0.3.
- **New `references/api_setup.md`** with the setup steps.
- **Tests:** `selftest.py` round 6 tests it offline with fake answers. It has 156 checks, all passing. The other scripts are unchanged apart from the version string.

## Review (`24_review_v103_api.json`)

One independent review checked the calls against the official docs (Reddit's OAuth2 wiki, Meta's Instagram Graph API reference). It found no high issues.

- **Medium, in the docs:** since November 2025 Reddit has to approve API access before new keys work (its Responsible Builder Policy). `api_setup.md` now says to ask Reddit first. Until approval, the script stops at the token step with a clear line, and the skill keeps using RSS and then web search.
- **Low, all fixed:**
  - the file is always written, even on an odd answer;
  - deleted, removed and AutoModerator comments are left out;
  - a post read before a block is kept;
  - Instagram comments are capped at the API's own 50;
  - Instagram stops after 2 failed comment calls;
  - `--posts` defaults to 9, so 4 subreddits fit the 40-call cap;
  - there is a note when `REDDIT_USERNAME` is not set.
- **Not changed:** the SKILL.md description still says Instagram comments come "only after the user okays the Apify cost". The user asked for minimal changes, and A4 plus `api_setup.md` explain the free API for our own account.

## Not tested live

No keys exist yet, so the real Reddit and Instagram APIs were not called. Everything else was tested offline with fake answers, and the no-key run was tested for real.

## claude.ai

The claude.ai skill stays at 1.0.2, as the user asked (no Chat changes). `deliverables/nukeit-topic-finder_claude_ai_upload_v1.0.2.zip` is that upload. The master skills zip now carries 1.0.3. The APIs do not work inside the claude.ai sandbox anyway.

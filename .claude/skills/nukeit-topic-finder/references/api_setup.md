# API setup: Reddit and Instagram (for `scripts/api_listen.py`, Claude Code only)

The user makes these keys once and keeps them on their own computer as environment variables. Claude never asks for them, types them or saves them in a file. Without them, `api_listen.py` says "skipped: no API keys set" and the run goes on as before (Reddit RSS, then web search; Instagram through Apify only after a yes).

## Reddit (free for this small use, once Reddit approves the access)

1. **Ask Reddit for API access first.** Since November 2025 Reddit has to approve API access before new keys work (its Responsible Builder Policy). Ask through Reddit's developer support form ("I'm a developer", "register to use the Reddit API") and say it is for a small, read-only research script. Until Reddit approves, `api_listen.py` stops at the token step, and the skill keeps using the RSS feeds and then web search, as before.
2. Signed in to Reddit, open reddit.com/prefs/apps and choose "create another app".
3. Pick the type **script**, give it a name (for example "nukeit topic finder") and any redirect URL (for example http://localhost:8080).
4. Copy the id shown under the app name and the "secret".
5. Set them on the computer that runs Claude Code. For example, in Windows PowerShell:
   `setx REDDIT_CLIENT_ID "<the id>"`, `setx REDDIT_CLIENT_SECRET "<the secret>"` and `setx REDDIT_USERNAME "<your Reddit name>"`. Reddit asks for the username in the user agent.
6. Open a new terminal, so the new variables are read.

The script then reads, through Reddit's official API, the top posts of the week in r/Chennai, r/TamilNadu, r/personalfinanceindia and r/IndianConsumer (or a search with `--query`), plus the top comments of each post. That is at most 40 calls, 1 second apart, far under Reddit's 100 a minute. Deleted, removed and AutoModerator comments are left out.

## Instagram (our own account's comments, free)

The official Instagram API opens the comments on **our own** posts only. Comments on other accounts' posts are not open to it, so competitors' Instagram comments still need Apify, which is paid and needs a yes first (SKILL.md A4).

1. NukeIt's Instagram must be a professional account (Business or Creator).
2. At developers.facebook.com, make an app with the Instagram API product, connect NukeIt's Instagram, and give the app the permission to read comments (for example `instagram_business_basic` and `instagram_business_manage_comments` with Instagram Login, or `instagram_basic` and `instagram_manage_comments` with Facebook Login).
3. Make a long-lived access token and note the Instagram user id.
4. Set them, for example in PowerShell: `setx IG_ACCESS_TOKEN "<token>"` and `setx IG_USER_ID "<id>"`. For an Instagram Login token, also run `setx IG_API_HOST "graph.instagram.com"`. Optionally pin a version with `setx IG_GRAPH_VERSION "v21.0"`.
5. Long-lived tokens expire after about 60 days. When the script says "stopped: Instagram API gave HTTP 401" or "HTTP 400", make a new token.

The script reads our newest posts (12 by default) and up to 50 comments on each (50 is the API's own maximum for one call). Our own replies are left out, and so are links, phone numbers, copies and promotion: the same real-viewer filter as for YouTube comments.

## Run it

`python3 ${CLAUDE_SKILL_DIR}/scripts/api_listen.py` (both sources), or `--reddit` or `--instagram` alone. It writes `api_listening.json` in the run folder and prints the `listening` lines to copy into `candidates.json`. Cite Reddit threads as `reddit` evidence and Instagram comments as `instagram_comments` evidence, each with its URL and date.

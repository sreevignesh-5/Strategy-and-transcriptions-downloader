---
name: nukeit-topic-finder
description: The nukeit-topic-finder skill (built 14 to 15 Nov 2026): what it does, where runs are saved, the honest model result, how retraining works, open gaps
metadata:
  type: project
---
`nukeit-topic-finder` (`.claude/skills/nukeit-topic-finder/`, built 14 to 15 Nov 2026) is the topic picker for NukeIt in Claude Code and Claude chat. `nukeit-research` mode A now points to it; it stays the fallback.

- **What it does:** looks for ideas on 3 routes (Tamil Nadu, India to Tamil, World to Tamil), then ranks each in 7 steps: fit, gates (fit, safety, data, format), timing (still wanted on publish day, default 14 days ahead), saturation on Tamil YouTube, demand proof (comments, Reddit, Trends, outliers), value and script scope, and a psychology score. Ends in a very short page (at most 3 long cards and 4 Shorts) with all sources at the end, or "No topic for today". Never pads.
- **Where things go:** run files and `prediction_log.csv` in `channels/nukeit/research/topic_finder/`; pages in `channels/nukeit/briefs/topic_finder/<date>_topics.html`; research, model kit and the test and review log in `Strategy/nukeit/2026-11-14_topic-finder-research/`. The claude.ai upload is `claude_ai_upload/nukeit-topic-finder.zip` inside `deliverables/channel_skills_master_2026-11-05.zip`.
- **Honest model result (v1.2):** timing is the strong piece (about 84 in 100). The views model barely beats a coin (53 in 100), so it gives only a range and confidence Low, never "likely hit". The psychology score sorts passing topics; the evidence for it is mixed. Every scored topic is logged before publishing.
- **Retrain:** after 12 logged long videos, run `retrain.py` on YouTube Studio exports (Engaged views); the rule for settling the psychology score against the views model was fixed on 14 Nov 2026, before any result came in. Mark made videos with `log_tool.py --pick`.
- **Paid step:** Instagram Tamil comments need Apify; the skill states the cost and asks first (cap 0.50 USD).
- **claude.ai (15 Nov 2026):** uploaded to the user's account (private, not published to the org) and tested. It starts from "NukeIt-ku indha week topic kudu", runs on Python 3.12.3 in the CHAT_SEARCH mode and takes about 10 minutes. In Chat every idea ends as MAYBE because it cannot count Tamil YouTube videos, so the GO call is made in Claude Code. Test log: `build_log/09_claude_ai_test.md` in the dossier.
- **Open (15 Nov 2026):** the test found that titles can overclaim a deal's stage ("Now Owns" for an agreed deal) and that Chat has no scorer calibration. Fixing both means re-uploading the zip. Also open: a real Python 3.11 run and `--pdf`; 6 older skills in the master zip break claude.ai upload rules (the user's call, see `validate_skills.py`).

**Why:** the user wanted a topic finder that predicts what Tamil viewers will still want after our 1 to 2 week production time, explained so simply a child understands it.
**How to apply:** for "what should NukeIt make" requests, use this skill; keep its pages short; never overclaim the model; after the user publishes a picked topic, log it. See [[nukeit-project-context]], [[strategist-role]] and [[nukeit-deliverable-preferences]].

import yaml
fm = '''name: nukeit-topic-finder
description: >-
  Finds YouTube topics for NukeIt (Tamil Tanglish business and marketing explainers) that Tamil viewers will watch,
  predicts if each topic will still be wanted on publish day 1 to 2 weeks later, and explains why in very simple words.
  Scans live trends, news and Tamil YouTube supply in Claude Code, or uses web search plus a built-in offline scorer in Claude chat.
  Ends with a very short HTML page (PDF optional) of ranked GO, MAYBE and SKIP topics, or "No topic for today".
  Also learns from the channel's own YouTube Studio exports.
  Use when the user asks what NukeIt should make next, wants long-form or Shorts topic ideas, asks whether a trend will last,
  wants a topic scored or checked against the channel, or says "NukeIt-ku topic kudu", "indha week enna video podalam",
  "indha trend last aaguma", "Shorts idea venum". For deep research on a picked topic, hand off to nukeit-research.
compatibility: >-
  Claude Code with Python 3.10 or later; live signals need internet. Claude chat needs code execution (Python 3.11 standard
  library only) and web search; with no network it scores offline. No third-party packages, no API keys stored.
metadata:
  version: "1.0.0"
  model_version: "2026-11-14.v1"
  owner: "NukeIt strategy"
'''
d = yaml.safe_load(fm)
print({k: (len(v) if isinstance(v, str) else v) for k, v in d.items()})
print(d['description'][:200])
print('<' in d['description'] or '>' in d['description'])

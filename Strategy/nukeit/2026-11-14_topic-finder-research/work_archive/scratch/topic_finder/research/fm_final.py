import yaml
fm = '''name: nukeit-topic-finder
description: Finds YouTube topics Tamil viewers will watch for NukeIt (Tamil Tanglish business and marketing explainers), predicts if each topic will still be wanted on publish day 1 to 2 weeks later, and explains why in very simple words. Uses live trends, news and Tamil YouTube supply in Claude Code, or web search plus a built-in offline scorer in Claude chat. Ends with a very short HTML page (PDF optional) of ranked GO, MAYBE and SKIP topics, or "No topic for today". Also learns from the channel's own YouTube Studio exports. Use when the user asks what NukeIt should make next, wants long-form or Shorts topic ideas, asks whether a trend will last, wants a topic scored or checked against the channel, or says "NukeIt-ku topic kudu", "indha week enna video podalam", "indha trend last aaguma", "Shorts idea venum". For deep research on a picked topic, hand off to nukeit-research.
compatibility: Claude Code with Python 3.10 or later (live signals need internet). Claude chat needs code execution (Python 3.11, standard library only) and web search; with no network it scores offline. No third-party packages and no API keys inside the skill.
metadata:
  version: "1.0.0"
  model_version: "2026-11-14.v1"
'''
d = yaml.safe_load(fm)
for k, v in d.items():
    print(k, len(v) if isinstance(v, str) else v)
desc = d['description']
print('first200:', desc[:200])
print('dash check:', any(c in fm for c in '\u2013\u2014'), '<> check:', '<' in desc or '>' in desc)

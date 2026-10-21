import re, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notes', 'batch_001-020.md')
s = open(p, encoding='utf-8').read()
R = [
('sets a dated scene ("The year is 1999…")', 'sets a dated scene in 1999'),
('A rhetorical "would you buy this at a 30% discount?".', 'A rhetorical check asking whether you would buy such a car even at a steep discount.'),
('Three lessons ("never sell the soul", "no long-term bad decision for a short-term problem", "efficiency is the enemy of premium").', 'Three lessons: protect the brand\'s soul, never fix a short-term crisis with a bad long-term decision, and "efficiency is the enemy of premium".'),
('with the "no permanent friends, only interests" idea and self-reliance', 'with the idea that geopolitics has no permanent friends, only value and leverage, plus a case for self-reliance'),
('The objection "humans are too smart to go extinct"', 'The objection that humanity is too clever to race itself to extinction'),
('An explicit "let me play devil\'s advocate" section.', 'An explicit devil\'s-advocate section.'),
('ends with questions including "how will it benefit India?"', 'ends with questions including what India gains'),
('The repeated "do you see the magic?".', 'Repeated rhetorical check-ins asking whether the viewer sees the magic.'),
('"Aladdin is like ChatGPT for market predictions"', 'Aladdin pitched as a ChatGPT-style oracle for market risk'),
('A sarcastic voicing of decision-makers ("too practical, baba").', 'A sarcastic voicing of planners rejecting a sensible design as too practical.'),
('The "poorest man at the Mercedes party" comparison.', 'The point that the cheapest Mercedes makes you the poorest guest at the Mercedes party.'),
('plus a disbelief stance ("Tata worse than sarkari babus?")', 'plus a disbelief stance (could Tata really do worse than government officials?)'),
('A hopeful, fan-style close ("rooting for the Tatas")', 'A hopeful, fan-style close'),
('The "I thought this is where the story ends… it was just the beginning" twist device.', 'A twist device where the host says he thought the story ended there, but it was only the start.'),
('"selling time at cheap rates in high volume" repeated', 'the idea of selling engineer-hours cheaply at high volume, repeated'),
('A "painting every house by hand" analogy for Y2K work.', 'An analogy of hand-painting every house in a city for Y2K work.'),
('then "in the last 90 days, that comeback has started" with four moves listed', 'then a claim that the comeback began in the last 90 days, with four moves listed'),
('Codex as "autopilot for the mind"', 'Codex as an autopilot upgrade on Jobs\' bicycle-for-the-mind line'),
('an uplifting "what will you build when intelligence is free?" comment prompt', 'an uplifting comment prompt asking what you would build if intelligence cost nothing'),
('then "the most confusing crash": Google', 'then calls it the most confusing crash ever: Google'),
('and promises "what you should know to not lose money"', 'and promises to show how viewers can avoid losing money'),
('The "stock market shows hope, insurance market shows fear" aphorism.', 'An aphorism contrasting the stock market (hope) with the insurance market (fear).'),
('"Visionaries spot visionaries" as a line.', 'A line about visionaries recognising each other early.'),
('Research credibility (WSJ, FT, CNBC transcripts, JP Morgan).', 'Research credibility (the host lists WSJ, FT, CNBC transcripts and JP Morgan).'),
('The greeting appears in about 15 of 20 (#002, #003, #007, #008, #010, #011, #013, #014, #015, #016, #017, #018, #019, #020, and #009/#001 via "The year is…").', 'The greeting appears in about 15 of 20 (#002, #003, #007, #008, #010, #011, #013, #014, #015, #016, #017, #018, #019, #020); #001 and #009 instead open on a dated scene.'),
('"This is a story that dates back to…" or "The year is…" (#001, #006, #007, #009, #012).', 'A dated-backstory opener (#001, #006, #007, #009, #012).'),
('The video often says the whole story "starts and ends with this map".', 'The video often says the whole story hinges on the map.'),
('The host says "I read the supply chain reports, order books, annual filings" (#010), "in the last one week I read earnings reports…credit rating reports" (#014), "I read WSJ, FT, CNBC transcripts, JP Morgan" (#020). He also admits when he was wrong (#018) and labels "ballpark figures" (#002).', 'The host lists what he read: supply chain reports, OEM order books and annual filings (#010); a week of earnings, investor research and credit-rating reports (#014); WSJ, FT, CNBC transcripts and JP Morgan (#020). He also admits when he was wrong (#018) and flags approximate figures as ballpark (#002).'),
('The script voices the skeptical viewer ("Bro, …", "Ganesh, explain this to me…") and then rebuts', 'The script voices the skeptical viewer in casual slang, sometimes addressing the host by name, and then rebuts'),
('The next section is often triggered by "So the question is…" or "Simple, right? Wrong.".', 'The next section is often triggered by a so-the-question-is pivot or by "Simple, right? Wrong."'),
('Lines like "But you know what?", "And wait, it gets worse", "This is where the story gets darker", "I thought this was where the story ends…" (#011).', 'Typical moves: a but-you-know-what pivot, an it-gets-worse escalation, a the-story-gets-darker turn, or a fake ending (#011).'),
('"if anyone tells you for certain it\'s a bubble they\'re lying" (#020)', 'the claim that anyone certain either way about the bubble is wrong (#020)'),
('or "hope this doesn\'t happen in India")', 'or a hope that it never happens in India)'),
('(a) "This story teaches us three very important lessons", with aphoristic', '(a) An announced set of three important lessons, with aphoristic'),
('An open provocative question plus "let me know in the comments"', 'An open provocative question plus a comment prompt'),
('the same like/subscribe sign-off naming "business and political case studies".', 'the same like/subscribe sign-off that names the channel\'s business and political case studies.'),
('Most videos end on a quotable maxim: "efficiency is the enemy of premium" (#001);', 'Most videos end on a quotable maxim: the efficiency-vs-premium line (#001);'),
]
for a, b in R:
    if a not in s:
        print('MISSING:', a[:80])
    s = s.replace(a, b)
keep = ['"efficiency is the enemy of premium"', '"starts and ends with this map"',
        '"The year is 1959. Hitler is dead and BMW is about to go bankrupt."',
        '"Simple, right? Wrong."', '"a bad system will beat a good person"']
for i, k in enumerate(keep):
    s = s.replace(k, f'@@K{i}@@')
s = re.sub(r'"([^"\n]+)"', r"'\1'", s)
for i, k in enumerate(keep):
    s = s.replace(f'@@K{i}@@', k)
s = s.replace('Note: the transcripts are auto-captions',
              'Quote convention: double quotes mark the only five direct transcript quotes (each under 15 words); single quotes mark my own labels or paraphrases.\nNote: the transcripts are auto-captions', 1)
open(p, 'w', encoding='utf-8').write(s)
qs = re.findall(r'"[^"\n]+"', s)
print(len(qs))
for m in qs:
    print(m)

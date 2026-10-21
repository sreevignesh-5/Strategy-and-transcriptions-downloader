import re, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notes', 'batch_021-040.md')
s = open(p, encoding='utf-8').read()
rep = {
 '"we spent 1 week researching"': 'a one-week research claim',
 'with ratios (60x less coast, 25x more output) and "hold that number"': 'with ratios (60x less coast, 25x more output) and a verbal cue asking the viewer to remember a figure',
 '"free practice / training camp for bacteria" metaphor': 'metaphor of misuse as a training ground for bacteria',
 '"Better product is less recommended" as a paradox': 'the paradox that the stronger drug gets prescribed less',
 '"We are brilliant copycats" self-critique of Indian pharma': 'self-critique of Indian pharma as skilled imitators rather than inventors',
 '"This turns into a Netflix documentary" signposting': 'thriller-style signposting (comparing the scandal to a streaming documentary)',
 'Builds Elon\'s credibility via "people called him crazy until..."': 'Builds Elon\'s credibility by listing past ideas people mocked that later worked',
 'The host admits his first reaction ("great news, less poverty") and reverses it after "a thread of research papers."': 'The host admits his first reaction (fewer people means less poverty) and reverses it after reading research papers.',
 '"look at a country living your future"': 'look at a country already living India\'s future',
 '"Rich old vs poor old" contrast (got old as a rich man vs as a daily-wage worker). Dividend is "not a gift, a loan".': 'Rich-old vs poor-old contrast (other nations aged rich; India may age poor). The dividend reframed as a loan that must be repaid, not a gift.',
 'Says it is "not the story of empire collapse" but of three policy decisions.': 'Clarifies the video is about three policy decisions, not the end of empire.',
 '"My team scanned 400 pages of the S-1" and found': 'The team claims to have scanned the full IPO filing and found',
 '"Penthouse with no staircase vs staircase with 11 floors" metaphor.': 'Metaphor contrasting India\'s top-heavy league (a top floor with no stairs) with England\'s 11-level ladder.',
 'Inverts the "paradise" image': 'Inverts the heaven-on-earth image',
 '"They sold money they didn\'t have, medicine they never invented, chocolate they could never grow" triad.': 'A rhythmic triad: Switzerland profited from money, medicines and chocolate it never originally owned or grew.',
 '"Switzerland in 1850 was us."': 'It frames 1850s Switzerland as a mirror of today\'s India.',
 '"I spent the last 1 week" on the mystery.': 'The host claims a week of research on the mystery.',
 '"A 75-year curse no PM could break."': 'A 75-year curse that no prime minister could break.',
 'A tanker from Qatar ("a country smaller than Bangalore holds the leash")': 'A tanker from Qatar (a nation smaller than one Indian city controlling India\'s supply)',
 'A fake resolution followed by "I wish it was that simple."': 'A fake resolution followed by the host admitting it isn\'t that simple.',
 'The fake-resolution beat ("so problem solved, right?")': 'The fake-resolution beat (declaring the problem solved, then undoing it)',
 'Blames a system "designed in a room in London in 1885."': 'Blames a voting system the British designed in 1885.',
 '"Stay with me, it\'s getting nerdy" retention line. "Read that again" repetition.': 'Retention lines that warn the viewer it is getting technical and ask them to re-read key claims.',
 'Hopes stage 3 happens "in our generation."': 'Hopes stage 3 happens within the current generation.',
 '"think like a nationalist, not a fan"': 'asks viewers to judge as citizens, not fans',
 '"The case study has just begun."': 'Says the real test (governing) has only just started.',
 'Steelmanning producers ("they also have a point")': 'Steelmanning producers (acknowledges their pricing logic is rational)',
 'Lessons generalised to "your career and life."': 'Lessons generalised to the viewer\'s career and life.',
 '"Sounds reasonable, right?" then the twist': 'It first presents the change as reasonable, then the twist',
 'caveat "none of this is guaranteed"': 'caveat that none of these outcomes is guaranteed',
 'repetition of caveats ("I repeat")': 'repeated caveats',
 'first-person researcher voice ("I pulled", "I mapped", "sent jitters down my spine")': 'first-person researcher voice (claims of personally pulling and mapping data, plus emotional reactions to it)',
 'Explicit "here\'s where founders can make money" segment': 'An explicit segment on where founders can make money',
 'then his contradictory TV statement ("no wrongdoing")': 'then his contradictory TV statement denying wrongdoing',
 '"these terms sound complex but are easy" reassurance': 'reassurance that the jargon is easier than it sounds',
 'Hope as "HDFC fan".': 'Closes with hope, speaking as a fan of the bank.',
 '"Problem solved, right? Well..."': '"Problem solved, right?"',
 'The host repeatedly says "I spent the last 1 week" (#021, #029), "my team scanned 400 pages" (#026), "I pulled soil health data" (#039), "I went down a rabbit hole" (#023, #030).': 'The host repeatedly claims effort: a week of research (#021, #029), a team reading a full IPO filing (#026), personally pulling soil and agri data (#039), going down a rabbit hole (#023, #030).',
 'Disclaimers about not being a certified adviser (#021), "none of this is guaranteed, I repeat" (#038), "CIA has never officially confirmed" (#037)': 'Disclaimers about not being a certified adviser (#021), repeated non-guarantee caveats (#038), a note that the bin Laden link is officially unconfirmed (#037)',
 '"Read that again", "do you realize", "here\'s where it gets worse/crazier", "hold that number", "stay with me", "in very, very simple words", and "Now, here\'s what nobody\'s telling you" appear across many videos.': 'Commands to re-read a claim, rhetorical do-you-realise questions, escalation cues (it gets worse/crazier), asks to hold a number in mind, and "stay with me" style warnings recur across many videos. So do a promise to explain "in very, very simple words" and a what-nobody-tells-you reveal line.',
 'a homework action (#023\'s "list your brand\'s three promises")': 'a homework action (#023 asks founders to write down their brand\'s three core promises)',
 'One summarising aphorism (for example #024\'s "deadline, not destiny" idea, or #031\'s 1885-algorithm line)': 'One summarising aphorism (for example #024 framing the dividend as a deadline, or #031 contrasting 2047 ambitions with an 1885 voting rule)',
 'an identical sign-off asking for likes "to make YouTube algorithm happy" and subscriptions for "business and political case studies."': 'an identical sign-off asking for likes "to make YouTube algorithm happy", plus a subscribe request for more business and political case studies.',
 '"oversimplified."': 'oversimplified.',
}
for k, v in rep.items():
    if k not in s:
        print('MISSING:', k[:70])
    s = s.replace(k, v)
keep = {'"Problem solved, right?"', '"to make YouTube algorithm happy"', '"in very, very simple words"', '"stay with me"'}
out = []
for line in s.split('\n'):
    if 'Title formula' in line or re.match(r'\s*- \(\d\)', line) or 'Economic/Political/Geopolitical case study' in line:
        out.append(line)
        continue
    out.append(re.sub(r'"[^"\n]*"', lambda m: m.group(0) if m.group(0) in keep else '*' + m.group(0)[1:-1] + '*', line))
s = '\n'.join(out)
s = s.replace('Direct quotes are kept to a minimum (4 in total, all under 15 words).',
              'Direct transcript quotes are limited to 4 short phrases, all under 15 words and all in the synthesis. Italics mark the analyst\'s own labels and paraphrases, not quotes. Quoted text after "Title formula" is the video title or a template of it, not transcript text.')
open(p, 'w', encoding='utf-8').write(s)
print('ok')

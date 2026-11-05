"""Build the per-video reference banks for the channel skills from the Layer 1 forensics files.

usage: python docs/skill_build_log/build_skill_banks.py      (run from the repo root)

For each channel it writes, from channels/<ch>/research/skill_decode/forensics_*.md:
  .claude/skills/<ch>-research/references/per_video_research.md      sections A (source ledger), C (research moves),
                                                                       D (research path), E (suspect claims), I (loophole and fix)
  .claude/skills/<ch>-research/references/source_frequency.md        source types, attribution and the websites the facts trace to
  .claude/skills/<ch>-script/references/per_video_story_and_words.md sections F (story bank), G (language bank), H (what a copycat misses)
Re-run it whenever a forensics file changes. It never edits the forensics files.
"""
import re, glob, os, collections
# Branded lines quoted in the decode are evidence only; the script skills must never reuse them.
BRAND = {
    'epaphra': ' Lines tagged as a launch line or sign-off (for example "So, let\'s get right into the system", "it\'s one day or day one", "Explore with Epaphra") are Epaphra\'s branded lines: never use them (see `phrase_bank.md` section 12).',
    'thinkschool': ' Think School\'s own name, sign-off and signature openers quoted here are evidence only: never use them in our scripts.',
    'nukeit': ' NukeIt\'s own lines may be reused only for NukeIt; "Let\'s Nuke It!" is our launch line.',
}


def top(counter, n=None):
    """most_common with ties broken alphabetically, so reruns give the same file."""
    items = sorted(counter.items(), key=lambda kv: (-kv[1], str(kv[0])))
    return items if n is None else items[:n]

CH = {'nukeit': 'channels/nukeit', 'epaphra': 'channels/epaphraa', 'thinkschool': 'channels/thinkschool'}
SEC = re.compile(r'^(?:\*\*|#### )([A-I])\.')
DOM = re.compile(r'\b((?:[a-z0-9-]+\.)+(?:gov\.in|nic\.in|org\.in|co\.in|ac\.in|res\.in|gov|org|com|int|edu|in|net|io|co|uk|eu))\b', re.I)



INST = {  # institution or source family -> regex on the "real home" and "source as said" columns
 'RBI (reports, data, circulars)': r'\bRBI\b|Reserve Bank|DBIE', 'NPCI': r'NPCI', 'SEBI': r'SEBI', 'DRHP / RHP / prospectus': r'DRHP|RHP\b|prospectus|S-1\b',
 'Company annual report / filing / IR': r'annual report|investor|10-K|20-F|exchange filing|BSE|NSE\b|results', 'MCA / RoC filings': r'\bMCA\b|RoC|Tofler|Tracxn',
 'Union Budget / Economic Survey': r'Budget|Economic Survey', 'CAG audit': r'\bCAG\b', 'Parliament (Lok/Rajya Sabha, sansad)': r'Lok Sabha|Rajya Sabha|sansad|Parliament',
 'PIB / ministry release': r'\bPIB\b|Ministry|ministry', 'MoSPI (CPI, GDP, PLFS, NSS)': r'MoSPI|PLFS|\bNSS\b|\bCPI\b|NSO', 'NCRB': r'NCRB', 'NFHS / IIPS': r'NFHS|IIPS',
 'Census / SRS': r'Census|\bSRS\b', 'ECI (elections)': r'\bECI\b|Election Commission', 'Acts, Constitution, gazette (indiacode)': r'\bAct\b|Constitution|Article \d|gazette|indiacode',
 'Courts (SC, HC, NCLT)': r'Supreme Court|High Court|NCLT|judgment|court', 'NITI Aayog': r'NITI', 'Finance Commission': r'Finance Commission', 'State budget / state data (TN etc.)': r'state budget|TN Budget|tnbudget|White Paper|state economic survey',
 'PRS Legislative Research': r'\bPRS\b', 'IMF': r'\bIMF\b', 'World Bank': r'World Bank|WDI', 'UN agencies (UN, WHO, UNCTAD, FAO, ILO)': r'\bUN\b|WHO\b|UNCTAD|FAO|ILO\b|UNODC|UNICEF',
 'OECD': r'OECD', 'IEA / EIA / OPEC / energy bodies': r'\bIEA\b|\bEIA\b|OPEC|PPAC|CEA\b', 'USGS / minerals': r'USGS', 'SIPRI / defence data': r'SIPRI',
 'US government (Treasury, Fed, BLS, CBO, Census)': r'Treasury|Federal Reserve|\bFed\b|BLS|CBO|US Census|FRED', 'Academic paper / journal': r'paper|journal|study|NBER|PubMed|Lancet',
 'Book': r'\bbook\b|Psychology of Money|Sapiens', 'Think tank / research org (Brookings, CSIS, CFR, Oxfam, NIPFP...)': r'Brookings|CSIS|CFR|Chatham|Oxfam|NIPFP|ORF|Carnegie|think tank',
 'Consultancy / broker (McKinsey, PwC, Jefferies, Goldman, Redseer...)': r'McKinsey|PwC|Deloitte|EY\b|KPMG|BCG|Bain|Jefferies|Goldman|Morgan Stanley|Redseer|broker|CLSA|Kotak',
 'Industry body (NASSCOM, WGC, SIAM, IBEF...)': r'NASSCOM|World Gold Council|WGC|SIAM|IBEF|FICCI|CII\b|industry body', 'Rating agency (ICRA, CRISIL, CARE, Moody\'s, S&P)': r'ICRA|CRISIL|CARE\b|Moody|S&P|Fitch',
 'Wires and business press (Reuters, Bloomberg, ET, Mint, BS, Hindu)': r'Reuters|Bloomberg|Economic Times|\bET\b|Mint|Business Standard|The Hindu|BusinessLine|Financial Times|\bFT\b|WSJ|Moneycontrol|CNBC',
 'Investigative outlets (The Ken, Frontline, Scroll, Rest of World)': r'The Ken|Frontline|Scroll|Rest of World|Indian Express investig|Hindenburg',
 'Trackers (box office, Statista, Similarweb, Arkham...)': r'Sacnilk|tracker|Statista|Similarweb|Arkham|Box Office', 'Wikipedia': r'Wikipedia',
 'TV news clips': r'clip|TV|NDTV|Aaj Tak|CNN|BBC|Al Jazeera', 'Own calculation': r'own calc|our calc|calculation', 'Personal experience / field': r'personal|own network|field|vox pop|visit',
}


def clean(t):
    t = re.sub(r'(\d)\s*–\s*(\d)', r'\1 to \2', t)
    return t.replace(' — ', ': ').replace('—', ', ').replace('–', '-')


def cards(path):
    """Yield (title, {letter: text}) for each video card in a forensics file."""
    lines = open(path, encoding='utf-8').read().split('\n')
    title, secs, cur = None, {}, None
    for ln in lines:
        if ln.startswith('### ') or ln.startswith('## '):
            if title and secs:
                yield title, secs
            title, secs, cur = (ln[4:].strip() if ln.startswith('### ') else None), {}, None
            continue
        m = SEC.match(ln)
        if m and title:
            cur = m.group(1)
            secs[cur] = [ln]
            continue
        if cur and title:
            secs[cur].append(ln)
    if title and secs:
        yield title, secs


def ledger_rows(text):
    for ln in text.split('\n'):
        if ln.startswith('|') and not re.match(r'^\|\s*-', ln) and not re.match(r'^\|\s*at\s*\|', ln, re.I):
            c = [x.strip() for x in ln.strip('|').split('|')]
            if len(c) >= 6:
                yield c


for ch, base in CH.items():
    files = sorted(glob.glob(f'{base}/research/skill_decode/forensics_*.md'))
    res, scr = [], []
    types, attr, tiers = collections.Counter(), collections.Counter(), collections.Counter()
    dom_n, dom_v = collections.Counter(), collections.defaultdict(set)
    inst_n, inst_v = collections.Counter(), collections.defaultdict(set)
    nvid = 0
    for f in files:
        for title, s in cards(f):
            if 'A' not in s and 'F' not in s:
                continue
            nvid += 1
            src = os.path.basename(f)
            res.append(f'## {title}\n_from {src}_\n')
            for k in 'ACDEI':
                if k in s:
                    res.append('\n'.join(s[k]).strip() + '\n')
            scr.append(f'## {title}\n_from {src}_\n')
            for k in 'FGH':
                if k in s:
                    scr.append('\n'.join(s[k]).strip() + '\n')
            for c in ledger_rows('\n'.join(s.get('A', []))):
                types[c[3].lower()[:40]] += 1
                attr[c[4].split()[0].upper().strip('*') if c[4] else '?'] += 1
                if len(c) >= 7:
                    tiers[c[6][:12]] += 1
                hay = c[2] + ' ' + c[5]
                for name, pat in INST.items():
                    if re.search(pat, hay):
                        inst_n[name] += 1
                        inst_v[name].add(title[:60])
                for d in set(x.lower() for x in DOM.findall(c[5])):
                    dom_n[d] += 1
                    dom_v[d].add(title[:60])
    skill_r = f'.claude/skills/{ch}-research/references'
    skill_s = f'.claude/skills/{ch}-script/references'
    head = (f'# {ch}: per-video research decode ({nvid} videos)\n\n'
            'Generated by `docs/skill_build_log/build_skill_banks.py` from the Layer 1 forensics files (every word of every transcript read, 4 Nov 2026). '
            'For each video: A the source ledger (each fact, the source said on air, its type, attribution, its real home and tier), '
            'C the research moves, D the reconstructed research path, E the suspect claims with the check to run, I the loophole and the fix. '
            '"(lead)" marks a reader\'s best guess at a source home: confirm it before use. Do not read this whole file: search it (grep) for the topic, company, institution or website you need.\n\n')
    open(f'{skill_r}/per_video_research.md', 'w', encoding='utf-8').write(clean(head + '\n'.join(res)))
    head2 = (f'# {ch}: per-video story and language bank ({nvid} videos)\n\n'
             'Generated by `docs/skill_build_log/build_skill_banks.py` from the Layer 1 forensics files. '
             'For each video: F the real incidents, analogies, worked examples, knots and emotion beats; G the exact phrases with timestamps; '
             'H what a copycat would miss. Use it for the kinds of stories, analogies and words to write; never copy whole lines. '
             'Search it (grep) by topic or device; do not read it whole.' + BRAND.get(ch, '') + '\n\n')
    open(f'{skill_s}/per_video_story_and_words.md', 'w', encoding='utf-8').write(clean(head2 + '\n'.join(scr)))
    tot = sum(types.values())
    out = [f'# {ch}: where the facts come from (counted from {tot} source-ledger rows, {nvid} videos)\n',
           'Generated by `docs/skill_build_log/build_skill_banks.py`. Counts are of ledger rows written by the Layer 1 readers (E for the counts; the "real home" of a row is the reader\'s identification, often marked (lead)).\n',
           '## Source types\n', '| type | rows | share |', '|---|---|---|']
    out += [f'| {k} | {v} | {v * 100 // max(tot, 1)}% |' for k, v in top(types, 30)]
    out += ['\n## Attribution on air\n', '| attribution | rows |', '|---|---|'] + [f'| {k} | {v} |' for k, v in top(attr, 8)]
    out += ['\n## Source families the facts trace to (by institution, from the source and real-home columns)\n', '| source family | rows | videos |', '|---|---|---|']
    out += [f'| {k} | {n} | {len(inst_v[k])} |' for k, n in top(inst_n)]
    out += ['\n## Websites the facts trace to (real homes named by the readers)\n', '| website | rows | videos |', '|---|---|---|']
    out += [f'| {d} | {n} | {len(dom_v[d])} |' for d, n in top(dom_n, 80)]
    open(f'{skill_r}/source_frequency.md', 'w', encoding='utf-8').write(clean('\n'.join(out) + '\n'))
    print(ch, 'videos', nvid, 'ledger rows', tot, 'domains', len(dom_n))

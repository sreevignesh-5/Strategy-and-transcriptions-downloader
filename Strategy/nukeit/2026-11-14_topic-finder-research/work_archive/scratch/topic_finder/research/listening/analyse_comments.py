"""Flatten yt-dlp info.json comment files into one TSV and tag each comment.
Tags: language (tamil_script / mixed / tanglish / english / emoji_only), intents (regex, both Tamil script and Latin).
Outputs: comments_all.tsv, intent_summary.tsv, lang_summary.tsv, digest_<group>.txt (top comments per video, for human reading).
Usage: python -X utf8 analyse_comments.py
"""
import os, json, re, glob, csv, collections

HERE = os.path.dirname(os.path.abspath(__file__))
YT = os.environ.get('YT_DIR', os.path.join(HERE, 'yt'))

TAMIL = re.compile(r'[஀-௿]')
LATIN = re.compile(r'[A-Za-z]')
TANGLISH_WORDS = set('''romba rompa enna ena epdi eppadi epadi ithu idhu intha indha anna annaa anne annae bro nalla nala iruku irukku irukkum irukum
panna pannunga pannuga pannunka pannalam pannanum sollunga solunga soluga sollunga podunga poduga podunka podungal thala semma sema nanri nandri ungal unga
enga naan nan neenga neengal ellam ellarum yen yean enaku enakku unaku unakku namma nama nammaloda nammala oru rendu moonu aanalum aana adhu athu appo apo ippo
ipo eppo epo kadai kaasu panam vilai laabam labam lapam nashtam vaangu vaanga vanga vangunga vangu solreenga solringa pesunga pesuringa sonninga sonnenga
sonna paarunga paathen paathu pathu pathen keka kekuren thambi saar mattum illa illai illama irundha iruntha venum vendum vendam kudukkanum kodunga kudunga
mudiyum mudiyala mudiyadhu theriyum theriyuma therila theriyala therinjukitten therinjikiten purinjidhu puriyuthu puriyala purinjiduchu thaan dhan than nu
vera level mass vaazhthukkal vazhthukkal valthukal thalaiva thalaivaa machan machi mapla da di pa ma ji ah la ku kitta kitte mela keezha engala ungala
evlo evvalavu evalavu ethana ethanai ethuku edhuku etharku yaaru yaru yar enga ingha inga anga ange ponga vaanga varum varuthu varudhu poguthu pogudhu
aagum aagathu agathu aaguthu aagudhu aachu achu aayiduchu aiduchu pannitu panniten pannom pannuvom pannuvanga sollitu sollren solren solran solraanga
kekkalam kelvi pathi patthi pathiya pathi pesunga video podunga nalladhu nalathu nalladu kandippa kandipa nichayam unmai unmaiya poi poiyya kevalam
mokka mokkai sappa sappadu saapadu kaasu thangam thanga velai vela sambalam kadan vatti vaddi vari
ungamma podu aa nangalum naangalum poiduvom suthi valachu pesura madhiri panraru panranga panringa panra panrathu veti bandha
neeinga nenga sollu solla sollanum sonnathu sonnadhu pakka paakka paaka paakanum paathutu paththu vachu vechu vaichu
kuduthu kuduthaanga eduthutu edutha vandhu vanthu vanthutu vandhuttu varanum poganum ponom ponga pogudhu
inime inimel innum innaiku inniki naalaiku nethu nethiku romba rombha konjam koncham neraya niraya nalla nalaa
ellame ellaam yaarum yarum edhuvum ethuvum onnum onume onnume vera veralevel thalaivar thalaivare annachi akka
ayya amma appa thatha paati paiyan ponnu payalugada payale payapulla thambi thambhi machaan dei dey'''.split())
TANGLISH_SUFFIX = re.compile(r'^[a-z]{3,}(unga|inga|anga|ngala|ngal|aaru|araru|raru|chu|dhu|kku|ukku|oda|yum|laam|lama|nnu|kitta|aachu|iruku|irukku)$')
ENGLISH_FALSE = set('manga among young thingal'.split())

def lang_of(t):
    ta = len(TAMIL.findall(t))
    la = len(LATIN.findall(t))
    if ta == 0 and la == 0:
        return 'emoji_or_symbols'
    if ta and la:
        share = ta / (ta + la)
        if share >= 0.6:
            return 'tamil_script'
        return 'mixed_script'
    if ta:
        return 'tamil_script'
    toks = re.findall(r"[a-z]+", t.lower())
    hits = sum(1 for w in toks if (w in TANGLISH_WORDS and w not in ('video', 'mass', 'bro', 'sir', 'da', 'pa', 'ma', 'ji', 'ah', 'la', 'ku', 'nu', 'ena', 'than', 'aa', 'amma', 'appa', 'akka')) or (TANGLISH_SUFFIX.match(w) and w not in ENGLISH_FALSE))
    weak = sum(1 for w in toks if w in ('bro', 'da', 'pa', 'ma', 'ji', 'ah', 'la', 'ku', 'nu', 'ena', 'than', 'aa', 'anna', 'amma', 'appa', 'akka'))
    if hits >= 2 or (hits >= 1 and len(toks) <= 6) or (hits >= 1 and weak >= 1):
        return 'tanglish'
    return 'english'

# Intent regexes. Each intent is a list of patterns, case-insensitive.
INTENTS = {
    'question': [r'\?', r'^\s*(why|how|what|which|when|who|is it|can you|does|do they|epdi|eppadi|yen|ethuku|edhuku|evlo|evvalavu|yaaru)\b',
                 r'ஏன்', r'எப்படி', r'எதுக்கு', r'எதற்கு', r'எவ்வளவு', r'யார்', r'என்ன ஆச்சு', r'எத்தனை'],
    'request_video': [r'\b(make|do|upload|post|need|want|expecting|waiting for)\b.{0,25}\b(video|vdo|part|episode|series)\b',
                      r'\bpart ?(2|ii|two)\b', r'\bnext (video|part|episode|topic)\b', r'\bvideo (podunga|poduga|podungal|podu|venum|pannunga|pannuga|poda)\b',
                      r'\b(please|pls|plz|kindly)\b.{0,40}\b(explain|video|cover|talk|make)\b', r'\b(explain|cover|talk about|discuss)\b.{0,30}\b(also|next|pls|please|plz)\b',
                      r'(போடுங்க|போடவும்|பண்ணுங்க|சொல்லுங்க|விளக்கவும்|விளக்குங்கள்|பதிவிடவும்|வீடியோ வேண்டும்|போடுங்கள்)', r'\babout\b.{0,30}\b(video|explain)\b',
                      r'\bsuggest(ion)?\b', r'\btopic\b'],
    'disagree_correction': [r'\b(wrong|incorrect|not true|false|misinformation|misleading|fake news|half knowledge|correction|mistake|not correct|disagree|biased|propaganda)\b',
                            r'\b(thappu|thappa|thavaru|poi|poiyya|uruttu|urutu)\b', r'(தவறு|தப்பு|பொய்|உருட்டு|தவறான)', r'\bactually\b'],
    'complaint_format': [r'\b(too long|lengthy|drag|dragging|boring|bore|clickbait|click bait|ai voice|robot|bgm|background music|music is|too fast|too slow|speed|lag|mokka|mokkai|irritating|annoying|ads?\b.{0,10}too|repeat)',
                         r'(போர்|மொக்க|இழுவை|நீளம்)'],
    'praise_general': [r'\b(super|semma|sema|great|excellent|awesome|amazing|nice|good|best|wonderful|fantastic|brilliant|outstanding|vera level|mass|thanks|thank you|nandri|nanri|love)\b',
                       r'(நன்றி|அருமை|சூப்பர்|சிறப்பு|அற்புதம்|மிக்க நன்றி|வாழ்த்துக்கள்|வாழ்த்துகள்)'],
    'praise_specific_value': [r'\b(informative|useful|eye ?opener|clear|clearly|simple|easy to understand|understood|learnt|learned|knowledge|detail|detailed|deep|research|explained|explanation|insight|never knew|didn.?t know|did not know|now i know|new info|purinjidhu|puriyuthu|therinjukitten)\b',
                              r'(பயனுள்ள|தெளிவாக|தெளிவான|புரிந்தது|புரிஞ்சுது|தெரிந்து கொண்டேன்|தெரிஞ்சுக்கிட்டேன்|விளக்கம்|தகவல்|புதிய தகவல்|அறிந்து)'],
    'money_worry': [r'\b(emi|loan|debt|salary|middle ?class|savings?|saving|price hike|inflation|tax|gst|afford|poor|expensive|costly|interest|vatti|vaddi|kadan|sambalam|rent|fees|bill|charges?|penalty|cibil|credit score)\b',
                    r'(கடன்|சம்பளம்|விலை ஏற்றம்|விலைவாசி|வட்டி|வரி|ஏழை|நடுத்தர|சேமிப்பு|செலவு|கட்டணம்|மிடில் கிளாஸ்)'],
    'personal_story': [r"\b(i am a|i'm a|i work|i worked|i was|my father|my dad|my mom|my mother|my family|my friend|in my|i have been|i bought|i used|i lost|i paid|my experience|i also|myself)\b",
                       r'\b(en appa|enga appa|en amma|enga amma|naan oru|nanum|naanum|enaku nadandhuchu|en anubavam)\b', r'(நான் ஒரு|எங்க அப்பா|என் அப்பா|எனக்கு நடந்தது|என் அனுபவம்|நானும்|நான் வேலை)'],
    'trust_distrust_brand': [r'\b(scam|cheat|cheating|fraud|looting|loot|exploit|fooling|fool|trap|manipulat|brainwash|marketing trick|psychology)\b', r'(ஏமாற்று|மோசடி|கொள்ளை|ஏமாத்து|திருட்டு)'],
    'pride_tamil_india': [r'\b(tamil|tamilnadu|tamil nadu|tamizh|thamizh|chennai|madurai|coimbatore|kovai|trichy|salem|tirupur|india|indian|proud)\b', r'(தமிழ்|தமிழ்நாடு|தமிழன்|இந்தியா|பெருமை)'],
}
INTENT_RE = {k: [re.compile(p, re.I) for p in v] for k, v in INTENTS.items()}

def tag(t):
    return [k for k, pats in INTENT_RE.items() if any(p.search(t) for p in pats)]

rows = []
meta = {}
for path in sorted(glob.glob(os.path.join(YT, '*', '*.info.json'))):
    grp = os.path.basename(os.path.dirname(path))
    d = json.load(open(path, encoding='utf8'))
    vid = d['id']
    meta[vid] = dict(group=grp, title=d.get('title'), views=d.get('view_count'), likes=d.get('like_count'),
                     comment_count=d.get('comment_count'), upload_date=d.get('upload_date'), channel=d.get('channel'),
                     duration=d.get('duration'))
    for c in d.get('comments') or []:
        if c.get('parent', 'root') != 'root':
            continue
        t = (c.get('text') or '').replace('\t', ' ').replace('\r', ' ').replace('\n', ' / ')
        rows.append(dict(group=grp, video_id=vid, video_title=d.get('title'), video_views=d.get('view_count'),
                         comment_id=c.get('id'), likes=c.get('like_count') or 0, is_uploader=bool(c.get('author_is_uploader')),
                         pinned=bool(c.get('is_pinned')), hearted=bool(c.get('is_favorited')), ts=c.get('timestamp'),
                         lang=lang_of(t), intents='|'.join(tag(t)), nchar=len(t), text=t))

with open(os.path.join(HERE, 'comments_all.tsv'), 'w', encoding='utf8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter='\t')
    w.writeheader()
    w.writerows(rows)
json.dump(meta, open(os.path.join(HERE, 'video_meta.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)

# Summaries by group (exclude uploader's own comments)
viewer = [r for r in rows if not r['is_uploader']]
groups = sorted(set(r['group'] for r in viewer))
LANGS = ['tamil_script', 'mixed_script', 'tanglish', 'english', 'emoji_or_symbols']
with open(os.path.join(HERE, 'lang_summary.tsv'), 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['group', 'n'] + [l + '_pct' for l in LANGS] + [l + '_likeshare_pct' for l in LANGS])
    for g in groups + ['ALL']:
        rs = [r for r in viewer if g == 'ALL' or r['group'] == g]
        n = len(rs)
        tl = sum(r['likes'] for r in rs) or 1
        w.writerow([g, n] + [round(100 * sum(1 for r in rs if r['lang'] == l) / n, 1) for l in LANGS]
                   + [round(100 * sum(r['likes'] for r in rs if r['lang'] == l) / tl, 1) for l in LANGS])
with open(os.path.join(HERE, 'intent_summary.tsv'), 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    keys = list(INTENTS.keys())
    w.writerow(['group', 'n'] + [k + '_pct' for k in keys] + [k + '_likeshare_pct' for k in keys] + [k + '_mean_likes' for k in keys] + ['all_mean_likes'])
    import statistics as st
    for g in groups + ['ALL']:
        rs = [r for r in viewer if g == 'ALL' or r['group'] == g]
        n = len(rs)
        def mean(sub):
            return round(st.mean([r['likes'] for r in sub]), 1) if sub else ''
        tl = sum(r['likes'] for r in rs) or 1
        w.writerow([g, n] + [round(100 * sum(1 for r in rs if k in r['intents'].split('|')) / n, 1) for k in keys]
                   + [round(100 * sum(r['likes'] for r in rs if k in r['intents'].split('|')) / tl, 1) for k in keys]
                   + [mean([r for r in rs if k in r['intents'].split('|')]) for k in keys] + [mean(rs)])

# Digest per group: per video, top 25 comments by likes + all comments tagged request/question/disagree
for g in groups:
    with open(os.path.join(HERE, f'digest_{g}.txt'), 'w', encoding='utf8') as f:
        for vid, m in meta.items():
            if m['group'] != g:
                continue
            rs = sorted([r for r in rows if r['video_id'] == vid], key=lambda r: -r['likes'])
            f.write(f"\n##### {vid} | {m['title']} | views={m['views']} likes={m['likes']} comments={m['comment_count']} fetched={len(rs)} up={m['upload_date']}\n")
            shown = set()
            for r in rs[:25]:
                shown.add(r['comment_id'])
                f.write(f"[{r['likes']}] {'(OWNER) ' if r['is_uploader'] else ''}{r['lang'][:3]} {r['intents']} :: {r['text'][:400]}\n")
            extra = [r for r in rs if r['comment_id'] not in shown and any(k in r['intents'] for k in ('request_video', 'question', 'disagree', 'complaint', 'money_worry', 'personal_story'))]
            if extra:
                f.write('  -- more (requests/questions/disagree/complaints/money/stories):\n')
                for r in extra:
                    f.write(f"  [{r['likes']}] {r['lang'][:3]} {r['intents']} :: {r['text'][:300]}\n")
print('comments', len(rows), 'viewer', len(viewer), 'videos', len(meta))

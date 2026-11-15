"""Count specific audience signals per group (viewer comments only). Prints a table: % of comments and % of likes.
Usage: python -X utf8 signals.py"""
import os, re, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(HERE, 'comments_all.tsv'), sep='\t')
d = d[~d.is_uploader].copy()
d['text'] = d.text.fillna('')
SIG = {
    'production_editing': r'edit|production|animation|visual|transition|thumbnail|quality|camera|presentation|cinematograph|making',
    'presenter_person': r'\b(akka|akkaa|sister|sis|swetha|dora|ka\b|anna|annaa|bro\b|brother|madam|mam|sir)\b|அக்கா|அண்ணா|சகோ',
    'aevy_thinkschool_compare': r'aevy|think ?school|dhruv|tamil version|north',
    'ai_voice_question': r'\bai\b|voice|ai voice|எந்த ai|ai tool',
    'political_names': r'vijay|seeman|\bntk\b|\bdmk\b|\btvk\b|stalin|modi|\bbjp\b|admk|annamalai|udhay|சீமான்|விஜய்|ஸ்டாலின்|மோடி',
    'long_video_request': r'long video|full video|longer|lengthy ah|detail(ed)? video|10 to 20|more long|long vedio|long vdo',
    'too_fast_or_confusing': r'too fast|fast ah|puriyala|puriyila|purila|onnum puriy|ஒன்னும் புரி|புரியல|confus|text.{0,15}(fast|read)',
    'bgm_sound_complaint': r'\bbgm\b|background (music|sound)|music|sound|audio',
    'promotion_suspicion': r'promot|sponsor|\bad\b\?|paid|advertis|is it an ac ad|ad ah|indirectly',
    'wrong_info_claim': r'wrong|misinformation|false|fake|not true|incorrect|correction|thappu|thappa|uruttu|urutu|தவறு|தப்பு|பொய்|உருட்டு|half knowledge|r&d|research',
    'nostalgia_childhood': r'90s|80s|70s|childhood|chinna vayas|old days|those days|oru kaalathula|munnadi|அந்த காலத்தில்|சின்ன வயசு|ஞாபகம்|நினைவு|kid\b|kids\b|school days',
    'price_rupee_mention': r'₹|\brs\.?\s?\d|\d+\s?rs\b|rupee|ரூபாய்|ரூ\.|\d+\s?₹',
    'own_brand_or_product_named': r'lays|maggi|dairy milk|parle|boost|horlicks|kinder|milk bikis|good day|munch|clinic plus|stayfree|whisper|arun|amul|nirma|hero|honda|splendor|tasmac|itc|reliance|tata|royal enfield|croma|jio|airtel|meesho|amazon|flipkart|dmart|d mart|zomato|swiggy|sbi|hdfc|grt|lalitha|saravana',
    'tamil_identity': r'tamil|tamizh|thamizh|தமிழ்|தமிழன்|தமிழர்|chennai|madurai|kovai|coimbatore|trichy|salem|tirupur|namma ooru',
    'local_vs_big_company': r'local|உள்ளூர்|small shop|siru|சிறு|kadai|கடை|support arun|ambani|adani|corporate|கார்ப்பரேட்',
    'middle_class_poor': r'middle ?class|lower middle|poor|ezhai|ஏழை|நடுத்தர|சாமானிய|common (man|people)|common people',
    'tax_anger': r'\btax\b|gst|வரி|income tax|tds',
    'gold_jewellery': r'gold|தங்க|பவுன்|சவரன்|jewel|நகை|setharam|சேதாரம்|wastage|\bva\b|hallmark',
}
rows = []
for g, s in list(d.groupby('group')) + [('NUKEIT_ALL', d[d.group.str.startswith('nukeit')]), ('COMPETITORS', d[~d.group.str.startswith('nukeit')])]:
    n, tl = len(s), s.likes.sum() or 1
    r = {'group': g, 'n': n}
    for k, p in SIG.items():
        m = s.text.str.contains(p, case=False, regex=True)
        r[k] = f"{100*m.mean():.1f}/{100*s.likes[m].sum()/tl:.1f}"
    rows.append(r)
t = pd.DataFrame(rows).set_index('group').T
t.to_csv(os.path.join(HERE, 'signals_summary.tsv'), sep='\t')
pd.set_option('display.width', 250)
print('cell = % of comments / % of likes')
print(t.to_string())

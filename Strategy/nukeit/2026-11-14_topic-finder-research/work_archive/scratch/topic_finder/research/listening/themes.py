"""Count 'want explained' themes across YouTube comments, Reddit posts and Google News items.
Each theme is a regex over Tamil script + Tanglish + English. Counts: comments, likes on those comments,
channels where the theme appears, Reddit posts, news items. Output: themes_count.tsv (sorted by a simple score).
Usage: python -X utf8 themes.py
Score = log1p(comments) + log1p(likes)/2 + channels/2 + log1p(reddit) + log1p(news)/2  (simple, transparent; tune later)."""
import os, re, math, html, glob, pandas as pd, feedparser
HERE = os.path.dirname(os.path.abspath(__file__))
THEMES = {
    'gold_jewellery_pricing': r'gold|தங்க|பவுன்|சவரன்|jewel|நகை|setharam|சேதாரம்|wastage|\bva\b|hallmark|making charge|செய்கூலி',
    'price_rise_cost_of_living': r'price rise|price hike|vilaivasi|விலைவாசி|விலை ஏற|cost of living|inflation|expensive|costly|rice.{0,20}(price|rs|₹)|அரிசி விலை|cylinder|milk.{0,15}(price|rs)',
    'shrinkflation_pack_size': r'shrinkflation|quantity|size (reduc|decreas|small)|only (have )?air|airrr|grams? (less|kami)|5 ?g|count irukum|kamipanitanga|chinnadha|half size',
    'shop_business_earnings': r'(shop|kadai|கடை|business|showroom|bunk|theatre|theater|hotel|mill|farm|stall|agency|centre|center|clinic|parlour|turf).{0,40}(profit|earn|labam|லாபம்|sambar|evlo|எவ்வளவு|video|pathi|sollu)',
    'local_brand_vs_giant': r'arun|aachi|sakthi|aavin|local (brand|product)|உள்ளூர்|support .{0,10}(local|tamil)|ambani|reliance|adani|corporate|கார்ப்பரேட்|a2b|adyar ananda|saravana',
    'predatory_pricing_free_then_pay': r'free.{0,30}(then|later|aprom|apram|pinbu|பின்பு)|recharge|jio|airtel|tariff|price (increase|hike)d?.{0,20}(customer|left)|monopoly',
    'banks_deposits_misselling': r'\bbank|வங்கி|deposit|டெபாசிட்|\bfd\b|fixed deposit|insurance|ulip|\blic\b|kyc|bank manager|mis-?sell',
    'credit_card_emi_loans': r'credit card|min(imum)? due|\bemi\b|no.?cost emi|loan|கடன்|cibil|interest|வட்டி|\bapr\b|recovery agent',
    'tax_middle_class_vs_rich': r'\btax\b|வரி|gst|tds|income tax|80g|tax (save|saving|evasion|free)|bcci.{0,30}tax',
    'auto_cab_fares': r'\bauto\b|ஆட்டோ|\bcab\b|rapido|uber|\bola\b|red taxi|meter|fare|கட்டணம்',
    'brand_ownership_map': r'parent company|who owns|owned by|under la iruku|families own|blackrock|vanguard|pepsico|unilever|\bhul\b|\bitc\b|nestle',
    'ads_decoded': r'\bads?\b|advertis|விளம்பர|commercial|thai ad',
    'nostalgia_what_happened': r'90s|80s|70s|childhood|chinna vayas|சின்ன வயசு|ஞாபகம்|நினைவு|what happened to|என்ன ஆச்சு|nirma|arasan|onida|bpl|solidare|nokia|munch|boomer|hero honda',
    'online_vs_local_shops': r'online|quick commerce|dark store|blinkit|zepto|instamart|swiggy|zomato|meesho|amazon|flipkart|d-?mart|small shop|சிறு கடை|சிறு வணிக',
    'supermarket_retail_psychology': r'supermarket|hypermarket|rack|shelf|mall|d-?mart|saravana stores|retail|billing counter|discount',
    'vehicle_dealer_showroom': r'showroom|dealer|on.?road|handling charge|bike|car (price|showroom)|splendor|royal enfield|activa|ex.?showroom',
    'ipl_cricket_money': r'\bipl\b|cricket|bcci|csk|rcb|srh|ticket|betting|bet\b|dream11|auction',
    'tasmac_liquor': r'tasmac|liquor|sarakku|சரக்கு|மது|டாஸ்மாக்|beer|whisky',
    'investing_basics_sip_fd': r'\bsip\b|demat|mutual fund|stock|share market|பங்கு|bond|nifty|invest|முதலீடு|portfolio',
    'insurance_commission': r'insurance|ulip|\blic\b|term plan|policy|commission|premium',
    'telecom_recharge': r'recharge|ரீசார்ஜ்|jio|airtel|\bvi\b|vodafone|tariff|talktime|data pack',
    'product_safety_quality': r'whisper|stayfree|pad\b|gelatin|adulter|கலப்பட|chemical|harmful|irritation|rash|cancer|fake product|uruttu product|quality',
    'side_income_gig': r'online job|part.?time|dropship|delivery (partner|boy|job)|gig|side income|earn online|freelanc|swiggy delivery|zomato delivery',
    'civic_system_money': r'councillor|councilor|mayor|\bmla\b|\bmp\b|panchayat|collector|thasildar|tahsildar|govt job|government job|அரசு பணி|salary.{0,15}(mla|mp|mayor)',
    'rich_celebrity_money': r'rich people|billionaire|wedding (cost|expense)|celebrity|actor.{0,20}(tax|donat|money)|kavya maran|anirudh|painting|ambani wedding|sun tv|kalaignar|kalanithi',
}
TRE = {k: re.compile(v, re.I) for k, v in THEMES.items()}

def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

c = pd.read_csv(os.path.join(HERE, 'comments_all.tsv'), sep='\t')
c = c[~c.is_uploader].copy(); c['text'] = c.text.fillna('')
reddit, news = [], []
for p in glob.glob(os.path.join(HERE, 'feeds_raw', '*.xml')):
    name = os.path.basename(p)[:-4]
    for e in feedparser.parse(open(p, 'rb').read()).entries:
        t = clean(e.get('title')) + ' ' + re.sub(r'submitted by .*$', '', clean(e.get('summary')))[:500]
        (reddit if name.startswith('reddit') else news).append((name, t))
# de-duplicate posts that appear in both month and year feeds
reddit = list({t: (n, t) for n, t in reddit}.values())
news = list({t: (n, t) for n, t in news}.values())
rows = []
for k, r in TRE.items():
    m = c.text.str.contains(r)
    rows.append(dict(theme=k, yt_comments=int(m.sum()), yt_likes=int(c.likes[m].sum()), yt_channels=c.group[m].nunique(),
                     top_comment_likes=int(c.likes[m].max()) if m.any() else 0,
                     reddit_posts=sum(1 for _, t in reddit if r.search(t)), news_items=sum(1 for _, t in news if r.search(t))))
t = pd.DataFrame(rows)
t['score'] = (t.yt_comments.map(math.log1p) + t.yt_likes.map(math.log1p) / 2 + t.yt_channels / 2
              + t.reddit_posts.map(math.log1p) + t.news_items.map(math.log1p) / 2).round(2)
t = t.sort_values('score', ascending=False)
t.to_csv(os.path.join(HERE, 'themes_count.tsv'), sep='\t', index=False)
print('reddit posts', len(reddit), 'news items', len(news), 'comments', len(c))
print(t.to_string(index=False))

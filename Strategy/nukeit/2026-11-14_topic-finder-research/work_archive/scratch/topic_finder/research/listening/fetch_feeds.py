"""Fetch Reddit top RSS feeds and Google News RSS feeds. Saves the raw XML, one file per feed, then a TSV of items.
Gentle: 6-9 s between requests; on 429 wait 60 s and retry once; network errors retry 3 times with 45 s wait."""
import os, sys, time, random, requests, feedparser, csv, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'feeds_raw')
os.makedirs(RAW, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-rss-reader/1.0'}

FEEDS = {
    # Reddit top posts
    'reddit_chennai_month': 'https://www.reddit.com/r/Chennai/top/.rss?t=month&limit=100',
    'reddit_chennai_year': 'https://www.reddit.com/r/Chennai/top/.rss?t=year&limit=100',
    'reddit_tamilnadu_month': 'https://www.reddit.com/r/TamilNadu/top/.rss?t=month&limit=100',
    'reddit_tamilnadu_year': 'https://www.reddit.com/r/TamilNadu/top/.rss?t=year&limit=100',
    'reddit_india_month': 'https://www.reddit.com/r/india/top/.rss?t=month&limit=100',
    'reddit_india_year': 'https://www.reddit.com/r/india/top/.rss?t=year&limit=100',
    'reddit_indiainvestments_month': 'https://www.reddit.com/r/IndiaInvestments/top/.rss?t=month&limit=100',
    'reddit_indiainvestments_year': 'https://www.reddit.com/r/IndiaInvestments/top/.rss?t=year&limit=100',
    'reddit_personalfinanceindia_month': 'https://www.reddit.com/r/personalfinanceindia/top/.rss?t=month&limit=100',
    'reddit_personalfinanceindia_year': 'https://www.reddit.com/r/personalfinanceindia/top/.rss?t=year&limit=100',
    'reddit_coimbatore_year': 'https://www.reddit.com/r/coimbatore/top/.rss?t=year&limit=100',
    'reddit_indianconsumer_year': 'https://www.reddit.com/r/IndianConsumer/top/.rss?t=year&limit=100',
    # Google News
    'gnews_ta_top': 'https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta',
    'gnews_ta_business': 'https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=ta&gl=IN&ceid=IN:ta',
    'gnews_en_tn_business': 'https://news.google.com/rss/search?q=%22Tamil+Nadu%22+business+when:14d&hl=en-IN&gl=IN&ceid=IN:en',
    'gnews_en_chennai_price': 'https://news.google.com/rss/search?q=Chennai+price+OR+rate+OR+fare+when:14d&hl=en-IN&gl=IN&ceid=IN:en',
    'gnews_ta_gold': 'https://news.google.com/rss/search?q=%E0%AE%A4%E0%AE%99%E0%AF%8D%E0%AE%95%E0%AE%AE%E0%AF%8D+%E0%AE%B5%E0%AE%BF%E0%AE%B2%E0%AF%88+when:7d&hl=ta&gl=IN&ceid=IN:ta',
    'gnews_en_india_business': 'https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-IN&gl=IN&ceid=IN:en',
}

only = sys.argv[1:]
def log(m):
    print(time.strftime('%H:%M:%S ') + m, flush=True)

for name, url in FEEDS.items():
    if only and name not in only:
        continue
    path = os.path.join(RAW, name + '.xml')
    if os.path.exists(path) and os.path.getsize(path) > 2000:
        log('skip ' + name)
        continue
    for attempt in range(4):
        try:
            r = requests.get(url, headers=UA, timeout=30)
        except Exception as e:
            log(f'net error {name} {e}; wait 45s')
            time.sleep(45)
            continue
        if r.status_code == 429:
            log(f'429 {name}; wait 60s')
            time.sleep(60)
            continue
        if r.status_code != 200:
            log(f'HTTP {r.status_code} {name}')
            break
        open(path, 'wb').write(r.content)
        n = len(feedparser.parse(r.content).entries)
        log(f'ok {name} items={n} bytes={len(r.content)}')
        break
    time.sleep(6 + random.random() * 3)

# Flatten to TSV
def clean(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    return re.sub(r'\s+', ' ', s).strip()

with open(os.path.join(HERE, 'feeds_items.tsv'), 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['feed', 'rank', 'published', 'title', 'link', 'summary'])
    for name in FEEDS:
        path = os.path.join(RAW, name + '.xml')
        if not os.path.exists(path):
            continue
        d = feedparser.parse(open(path, 'rb').read())
        for i, e in enumerate(d.entries, 1):
            w.writerow([name, i, e.get('published', e.get('updated', '')), clean(e.get('title')), e.get('link'),
                        clean(e.get('summary'))[:400]])
log('tsv written')

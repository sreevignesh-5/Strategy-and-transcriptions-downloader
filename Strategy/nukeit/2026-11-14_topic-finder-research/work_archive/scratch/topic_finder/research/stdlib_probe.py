"""Probe: can the free signals be read with the Python standard library only (no requests, no feedparser)?

This is the same check the skill's env_check.py would run. Gentle: 3 requests, 4 seconds apart.
"""
import json
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

UA = 'nukeit-topic-finder/0.1 (research prototype; contact via repo owner)'
TIMEOUT = 8  # seconds: a sandbox with no network fails fast instead of hanging


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.status, r.read()


out = {}
# 1. Google Trends daily RSS, Tamil Nadu
try:
    st, body = get('https://trends.google.com/trending/rss?geo=IN-TN')
    root = ET.fromstring(body)
    ns = {'ht': 'https://trends.google.com/trending/rss'}
    items = root.findall('./channel/item')
    first = [(i.findtext('title'), i.findtext('ht:approx_traffic', namespaces=ns)) for i in items[:3]]
    out['trends_in_tn'] = {'status': st, 'items': len(items), 'first3': first}
except Exception as e:
    out['trends_in_tn'] = {'error': f'{e.__class__.__name__}: {e}'}
time.sleep(4)
# 2. Wikimedia pageviews (one article, last 10 days of Oct 2026)
try:
    url = ('https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/'
           'Indian_Premier_League/daily/20261025/20261103')
    st, body = get(url)
    js = json.loads(body)
    out['wikimedia'] = {'status': st, 'days': len(js.get('items', [])), 'views': [i['views'] for i in js.get('items', [])]}
except Exception as e:
    out['wikimedia'] = {'error': f'{e.__class__.__name__}: {e}'}
time.sleep(4)
# 3. Google News RSS search, Tamil edition, last 7 days
try:
    st, body = get('https://news.google.com/rss/search?q=%E0%AE%A4%E0%AE%99%E0%AF%8D%E0%AE%95%E0%AE%AE%E0%AF%8D+when:7d&hl=ta&gl=IN&ceid=IN:ta')
    root = ET.fromstring(body)
    items = root.findall('./channel/item')
    out['gnews_ta'] = {'status': st, 'items': len(items), 'first_pub': items[0].findtext('pubDate') if items else None}
except Exception as e:
    out['gnews_ta'] = {'error': f'{e.__class__.__name__}: {e}'}
print(sys.version.split()[0])
print(json.dumps(out, ensure_ascii=False, indent=1))

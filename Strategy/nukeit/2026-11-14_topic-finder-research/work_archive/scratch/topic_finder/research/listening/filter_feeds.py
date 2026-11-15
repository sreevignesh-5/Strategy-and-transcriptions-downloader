"""Keep only money / business / consumer items from Reddit feeds and classify them into buckets.
Usage: python -X utf8 filter_feeds.py feedname [feedname ...]   (prints kept items + bucket counts)"""
import sys, os, re, html, feedparser, collections
HERE = os.path.dirname(os.path.abspath(__file__))
def clean(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    return re.sub(r'\s+', ' ', s).strip()
BUCKETS = {
    'price_cost_of_living': r'\b(price|prices|costly|expensive|rent|rents|fare|fares|hike|inflation|cost of living|afford|bill|tariff|cheap|overpriced|gst|tax|toll|fee|fees)\b',
    'scam_fraud_trick': r'\b(scam|scams|scammer|fraud|cheat|cheated|cheating|trick|tricks|fake|loot|looting|rip ?off|ripped|overcharg|extort|bribe|refund|mislead)\b',
    'jobs_salary_career': r'\b(salary|salaries|job|jobs|layoff|layoffs|hike|appraisal|ctc|hr|offer letter|resign|it company|tcs|infosys|wipro|cognizant|hcl|startup|work from|office|notice period|fresher|career)\b',
    'banks_cards_upi_loans': r'\b(bank|banks|credit card|debit card|upi|gpay|phonepe|paytm|loan|loans|emi|cibil|interest|fd|fixed deposit|insurance|rbi|atm|kyc|nbfc|recovery agent|minimum due)\b',
    'gold_property_invest': r'\b(gold|silver|property|land|flat|apartment|real estate|plot|sip|mutual fund|stock|stocks|shares|nifty|sensex|invest|investing|investment|portfolio|ppf|nps|crypto)\b',
    'food_retail_brands': r'\b(swiggy|zomato|blinkit|zepto|instamart|bigbasket|dmart|d-mart|amazon|flipkart|meesho|restaurant|hotel|biryani|food|tea|coffee|milk|aavin|brand|brands|shop|shops|mall|supermarket|quick commerce|delivery)\b',
    'transport_auto': r'\b(metro|bus|buses|train|trains|railway|irctc|tatkal|auto|autos|cab|cabs|uber|ola|rapido|airport|flight|flights|petrol|diesel|ev|car|cars|bike|bikes|traffic)\b',
    'housing_utilities': r'\b(eb|electricity|power cut|water|metrowater|tneb|tangedco|rent|landlord|tenant|house owner|housing|broker|deposit)\b',
    'local_business_tn': r'\b(tirupur|coimbatore|kovai|madurai|salem|trichy|erode|sivakasi|hosur|chennai|tamil ?nadu|tn)\b.{0,60}\b(business|company|factory|industry|shop|startup|brand|market|export|plant|investment|jobs)\b',
    'consumer_rights': r'\b(consumer court|consumer forum|complaint|customer care|warranty|service center|service centre|refund|return policy)\b',
}
BRE = {k: re.compile(v, re.I) for k, v in BUCKETS.items()}
tot = collections.Counter()
for name in sys.argv[1:]:
    p = os.path.join(HERE, 'feeds_raw', name + '.xml')
    if not os.path.exists(p):
        print('missing', name); continue
    d = feedparser.parse(open(p, 'rb').read())
    c = collections.Counter()
    print('=====', name, len(d.entries))
    for i, e in enumerate(d.entries, 1):
        title = clean(e.get('title'))
        summ = re.sub(r'submitted by .*$', '', clean(e.get('summary')))
        txt = title + ' ' + summ[:600]
        hits = [k for k, r in BRE.items() if r.search(txt)]
        if hits:
            c.update(hits)
            print(f"{i:>3} {e.get('published','')[:10]} [{','.join(h.split('_')[0] for h in hits)}] {title[:150]} || {summ[:170]}")
    print('-- buckets', dict(c.most_common()))
    tot.update(c)
print('TOTAL', dict(tot.most_common()))

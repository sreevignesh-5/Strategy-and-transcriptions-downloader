import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
P = SK + "/scripts/selftest.py"

patch(P, '''          "right about" not in m2 and "lasting trend above a fading one" in m2, m2)
''', '''          "right about" not in m2 and "lasting trend above a fading one" in m2, m2)
    import collect_comments as cc
    sample = [{"text": "Super explanation anna, please make a video on gold", "likes": 40, "by_owner": False},
              {"text": "Thanks for watching!", "likes": 5, "by_owner": True},
              {"text": "Join my Telegram group for 100% profit tips", "likes": 0, "by_owner": False},
              {"text": "Call 98765 43210 for loans", "likes": 0, "by_owner": False},
              {"text": "Visit https://example.com/x", "likes": 0, "by_owner": False},
              {"text": "Super explanation anna,  please make a video on gold", "likes": 1, "by_owner": False},
              {"text": "A2B sold for \\u20b91,600 crore? 10000000 rupees is huge", "likes": 3, "by_owner": False}]
    kept, dropped = cc.real_viewer_filter(sample)
    check("comments (round 3): only real viewers count: the uploader, exact copies, links, phone numbers and promotion "
          "are left out; a comment with rupee numbers stays", len(kept) == 2 and dropped == {"uploader": 1, "empty": 0,
          "duplicate": 1, "link_or_promo": 3}, f"{[c['text'][:20] for c in kept]} {dropped}")
''', "comments check")
patch(P, '''              label for too-small curves, plain gate reasons on the page, the timing source's wording''',
         '''              label for too-small curves, plain gate reasons on the page, the timing source's wording, and the
              real-viewer comment filter (no uploader, copies, links, phone numbers or promotion)''', "doc")
print("selftest2 done")

import sys
K = "<repo>/.claude/skills/nukeit-topic-finder"
sys.path.insert(0, K + "/scripts")
import make_page as mp
cases = ["https://www.dtnext.in/news/x?a=1&b=<2>", "http://example.com", "https://news.google.com/rss/articles/CBMiabc",
 "httpfoo notes", "HTTPS://Example.com/x", "  https://x.com/a  ", "C:\\Users\\me\\notes.txt", "C:/Users/me/notes",
 "channels/nukeit/research/topic_finder/2026-11-14/candidates.json", "references/channel_card.md; references/do_not_pitch.md",
 "S5 notes", "v1.2 notes", "notes.md", "Reel 3 script.txt (our pipeline)", "joint statement, not yet located",
 "to read during research", "chat web search notes, 15 Nov 2026", "", "   ", None, 0, "<script>alert(1)</script>",
 "a & b < c > d \"q\" 'x'", "Tata/Mistry dispute notes", "50/50 split notes", "price per kg / litre notes",
 "Section 2.md of the rulebook", "data.gov.in notes", "www.dtnext.in/news/x", "ftp://x.com/a", "file:///C:/a.md",
 "javascript:alert(1)", "https://x.com/\"onmouseover=\"alert(1)", "Q3 FY25 results.pdf (BSE)"]
for c in cases:
    try:
        print(repr(c), "->", repr(mp.source_where(c)))
    except Exception as e:
        print(repr(c), "-> CRASH", type(e).__name__, e)

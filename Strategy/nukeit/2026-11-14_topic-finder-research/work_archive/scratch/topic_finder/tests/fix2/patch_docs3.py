import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK, R
F = SK + "/SKILL.md"
patch(F, '''- Chat: use the 25 themes in [audience_themes.md](references/audience_themes.md) and Reddit threads found by web search; say that fresh YouTube comments were not read.''',
'''- World to Tamil (R3) ideas, optional: read 1 or 2 English explainer videos of the same story, kept apart from the Tamil read: `python3 ${CLAUDE_SKILL_DIR}/scripts/collect_comments.py --video-ids ID1,ID2 --max-videos 2 --out-name comments_world.json`.
- Chat: use the 25 themes in [audience_themes.md](references/audience_themes.md) and Reddit threads found by web search; say that fresh YouTube comments were not read.
- Share counts are not public (only YouTube Studio has them); we use views, likes and comment requests, and our own shares come from the Studio export at retrain.''', "A4")
patch(F, '''**A5. Raw ideas (15 to 25).** Three lanes: (a) this week's news and trends with money inside; (b) scheduled pegs 2 to 6 weeks out ([peg_calendar.md](references/peg_calendar.md)); (c) timeless veins and sequels to proven hits (Shorts that hit with no long video yet, the 25 audience themes). Cross every lane with all 3 routes. Count ideas per route for `routes_checked` (R1, R2, R3: `ideas`, and a `note` saying why if a route had none).''',
'''**A5. Raw ideas (15 to 25).** Three lanes: (a) this week's news and trends with money inside; (b) scheduled pegs 2 to 6 weeks out ([peg_calendar.md](references/peg_calendar.md)); (c) timeless veins and sequels to proven hits (Shorts that hit with no long video yet, the 25 audience themes). Cross every lane with all 3 routes. Count ideas per route for `routes_checked` (R1, R2, R3: `ideas`, and a `note` saying why if a route had none). Unless the user asked for long videos only, include at least 3 Short or P2 (marketing psychology, our main Shorts lane) ideas, and carry the best of them into `candidates.json` as `format: "short"`. Write what the user asked for in `formats` (`both`, the default, `long` or `short`); with `both` and no Short on the page, the top line says "No Shorts today" and why.''', "A5")
patch(F, '''- Chat: count dated news items per day; `measured: false`; say "rough". A curve from news counts can only give HOOK ONLY (never GO NEWS or SKIP NEWS ANGLE); the code holds it there.''',
'''- Always copy `peak_over_baseline` and `wiki_peak_views`. A curve under the size floor (Wikipedia peak under 5,000 a day) or under 3x its normal level is too small to read with our tables: the code says so, quotes no table chance and treats the topic as timeless with the news as the hook.
- If the curve's peak date is 3 or more days before `peg_date`, the curve does not show this news yet. The code holds the call at HOOK ONLY; measure it again 2 days later (Job E), or set `measured: false` if you cannot.
- Chat: count dated news items per day; `measured: false`; say "rough". A curve from news counts can only give HOOK ONLY (never GO NEWS or SKIP NEWS ANGLE); the code holds it there.''', "A7")
patch(F, '''If a scorer calibration exists for this Claude model (`scorer_offsets.json`, made once with `calibrate_scorer.py`, see [model_card.md](references/model_card.md) section 3), add `--scorer-offsets <file>`.''',
'''Scorer offsets: if `channels/nukeit/research/topic_finder/scorer_offsets.json` (or one in your output folder) names your Claude model in its `scorer` field, add `--scorer-offsets <that file>` (made with `calibrate_scorer.py`; 15 Nov 2026: Claude Opus 5.5). For another model, run the calibration first if you can; without offsets the code prints a note and the Step 7 bands are marked rough ([model_card.md](references/model_card.md) section 3).''', "A11")
patch(F, '''Look at the page at desktop width and at phone width (375 px). It must fit in 3 phone screens before the sources. If you cannot preview it, say so.''',
'''Look at the page at desktop width and on our test phone: 375 x 812, content 375 px wide with no scrollbar (phones hide it). It must fit in 3 of those screens before the sources (the 14 Nov sample page: 3.00; on a 360 x 800 Android it runs about 3.1). If `make_page.py` prints a `WARN plain words` line, rewrite that line in `candidates.json` and score again. If you cannot preview it, say so.''', "A13")
patch(F, '''- Top: "NukeIt topics, <date>", one line ("2 to make, 1 maybe. 1 tied to news, 2 timeless. Checked <date>. Model v1.2.") and, for Job A, a routes line: per route, the cards shown and any GO or MAYBE below the page limit; "nothing today" only when no idea on that route passed.''',
'''- Top: "NukeIt topics, <date>", one line ("2 to make, 1 maybe. 1 tied to news, 2 timeless. Checked <date>. Model v1.2.", plus "No Shorts today (...)" when Job A asked for Shorts and none passed) and, for Job A, a routes line: per route, the cards shown and any GO or MAYBE not shown; "nothing today" only when no idea on that route passed.''', "page top")
patch(F, '''- `scripts/selftest.py`: 106 offline checks (run after any change).''', '''- `scripts/selftest.py`: 119 offline checks (run after any change).''', "selftest count")

# ---------------- signal_recipes.md, audience_themes.md, candidates_schema.md, retrain_guide.md
REF = SK + "/references/"
import re
def append_section(path, marker, text):
    s = open(path, encoding="utf-8", newline="").read()
    if marker in s:
        print(f"  skip (already applied): {marker}")
        return
    crlf = "\r\n" in s
    add = text.replace("\n", "\r\n") if crlf else text
    s = s.rstrip("\r\n") + ("\r\n\r\n" if crlf else "\n\n") + add + ("\r\n" if crlf else "\n")
    open(path, "w", encoding="utf-8", newline="").write(s)
    print(f"  ok: appended {marker}")

append_section(REF + "signal_recipes.md", "## International comments for World to Tamil ideas",
'''## International comments for World to Tamil ideas (review round 2, 15 Nov 2026)

For an R3 idea (a world story with an Indian or Tamil wallet stake), the Tamil channels may not have covered it yet. Read 1 or 2 English explainer videos of the same story to learn what viewers ask and doubt:

- Claude Code: `python3 ${CLAUDE_SKILL_DIR}/scripts/collect_comments.py --video-ids ID1,ID2 --max-videos 2 --out-name comments_world.json`. Same polite pauses, cache and stop at the first block; it writes `comments_world.json`, so the Tamil `comments.json` stays.
- Chat: web search `"<story> explained" site:youtube.com` and `"<story>" site:reddit.com`, then read the top comments shown in the results.
- Record what you used as `fresh_comments` evidence with the video URL and date. JUDGMENT: English comments tell us what confuses people, not what Tamil viewers will click; never count them as Tamil demand on their own.''')

append_section(REF + "audience_themes.md", "## Share counts",
'''## Share counts (review round 2, 15 Nov 2026)

Public share counts do not exist: YouTube shows views, likes and comments, and only YouTube Studio shows shares for our own videos. So the skill reads views (supply and outlier checks), likes (on comments and themes) and comment requests. Our own shares come from the Studio export at retrain time (`retrain.py`), not from public pages.''')

F = REF + "candidates_schema.md"
s = open(F, encoding="utf-8").read()
print("schema has formats:", "`formats`" in s)

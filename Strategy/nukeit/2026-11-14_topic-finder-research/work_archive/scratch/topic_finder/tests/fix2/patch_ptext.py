import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/selftest.py"
patch(F, '''"Tamil Nadu: 1 GO not shown" in l2''', '''"Tamil Nadu: 1 shown, 1 GO not shown" in l2''', "l2 check")
patch(F, '''    check("page: a route whose only GO was cut reads 'below the page limit', not 'nothing today'; no swap when routes mix",''',
      '''    check("page: a route whose only GO was cut reads 'not shown', not 'nothing today'; no swap when routes mix",''', "l2 name")
patch(F, '''    check("page: P is a rough guide, with no 'Top fifth for us' claim (scores were not blind)",
          "Top fifth for us" not in page and "rough guide" in page and "blind scores of titles alone" in page)''',
'''    check("page: P is a rough guide, with no 'Top fifth for us' claim, and the Details box says how P was tested",
          "Top fifth for us" not in page and "rough guide" in page and "blind scores of titles alone" in page
          and "no better than a coin" in page)''', "P page check")

F = SK + "/scripts/make_page.py"
patch(F, '''    off = (" Scorer offsets from the 45 anchor titles were applied (Claude's raw score "
           f'{t.get("p_score_raw", t["p_score"]):.0f}).') if t.get("scorer_offsets_used") else ""
    parts.append(f'<p><b>Psychology score (P):</b> {t["p_score"]:.0f} of 100, '
                 f'{"long-form" if w_long else "Shorts"} weights.{off} P sorts today\\'s ideas. Its test result came from '
                 'blind scores of titles alone, and Claude scored these ideas after reading about them, so treat P as a '
                 f'rough guide {C.link("M1")}. '
                 '<span class="lab">JUDGMENT (rubric scores by Claude)</span></p>')''',
'''    if t.get("scorer_offsets_used"):
        how = (f" Scorer offsets from the 45 anchor titles were applied (Claude's raw score "
               f'{t.get("p_score_raw", t["p_score"]):.0f}). P was tested on blind scores of titles alone; the drivers '
               "should be scored blind too (title and angle first), and the offsets put them on that scale.")
    else:
        how = (" No scorer calibration was used, so P sits on Claude's own scale, while it was tested on blind scores "
               "of titles alone; the 55 and 40 bands are rough.")
    parts.append(f'<p><b>Psychology score (P):</b> {t["p_score"]:.0f} of 100, '
                 f'{"long-form" if w_long else "Shorts"} weights.{how} P sorts today\\'s ideas. Its top fifth passed our '
                 'upside rule on business channels, but on the newest videos it ranked ideas no better than a coin, so '
                 f'treat P as a rough guide {C.link("M1")}. '
                 '<span class="lab">JUDGMENT (rubric scores by Claude)</span></p>')''', "P details text")

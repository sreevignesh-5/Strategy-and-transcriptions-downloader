import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
P = SK + "/scripts/make_page.py"
patch(P, '''def plain_reason(reason):
    """The page drops the gate code ('G1 fit: ', 'G2 safety: ') from a reason; scored.json keeps it."""
    return re.sub(r"^G\d [a-z]+: ", "", str(reason))''',
'''def plain_reason(reason):
    """The page drops the gate code ('G1 fit: ', 'G2 safety: ') and the driver score ('(scored 1 of 3, needs 2)') from a
    reason, so the line stays short and plain; scored.json keeps both."""
    out = re.sub(r"^G\d [a-z]+: ", "", str(reason))
    return re.sub(r" \(scored \d of 3, needs \d[^)]*\)", "", out)''', "plain_reason2")
print("plain2 done")

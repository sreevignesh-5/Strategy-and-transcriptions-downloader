"""Narrow DEAL_HINT to company-deal language (consumer buying words made noise on the 14 Nov run)."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
start = t.index("# Words that suggest a deal, for the")
end = t.index('CITE = re.compile(r"\\[(S\\d+)\\]")')
new = r'''# Words that suggest a company deal, for the "check:" line on an idea marked "not a deal" (printed, never a block).
# Consumer words ("to sell insurance", "a bike purchase", "who buys gold") are left out on purpose: NukeIt is about
# what people buy, so they would make noise on most ideas.
DEAL_HINT = re.compile(r"\bagree(?:s|d)?\s+to\s+(?:buy|acquire|sell|merge|take\s+over)\b|"
                       r"\bto\s+(?:acquire|take\s+over|take\s+control)\b|\bacqui(?:res|red|ring|sition|sitions)\b|"
                       r"\b(?:sells?|sold|buys?|bought|picks?\s+up)\s+(?:a\s+|its\s+|the\s+)?(?:majority|controlling|"
                       r"stake|\d+(?:\.\d+)?\s*%|business|unit|brand|company)\b|\bnew\s+owners?\b|\btake-?overs?\b|"
                       r"\bmerg(?:er|ers|es|ed|ing)\b|\bbuy-?outs?\b|\b(?:majority|controlling)\s+stake\b|"
                       r"\b(?:buy|sell)(?:s|ing)?\s+(?:most|a\s+majority|majority|\d+(?:\.\d+)?\s*%|a\s+stake)\s+(?:of|in)\b|\bdeal\s+to\s+(?:buy|acquire|sell)\b|\bsigns?\s+(?:a\s+)?deal\b|\bnot\s+(?:yet\s+)?closed\b", re.I)
'''
t = t[:start] + new + t[end:]
p.write_text(t, encoding="utf-8", newline="\n")
print("patched", p)

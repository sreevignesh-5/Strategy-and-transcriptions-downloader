"""Rewrite plain_words.md section 2b for the v4 three-tier check."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
start = t.index("| Stage the source gives | Say | Never say |")
end = t.index("## 3. Card lines")
new = '''| `value.stage` | Stage the source gives | Say | Never say |
|---|---|---|---|
| `talks` | Talks, a report, "may", "plans to" | "is in talks to buy", "plans to raise"; Careful: "Only talks so far, nothing signed [S3]" | everything in the agreed row, plus "is buying", "will buy", "will own", "agreed to" |
| `announced`, `agreed` | Announced or agreed (signed, not closed) | "is buying", "agreed to buy", "is taking control of", "agreed to pay ₹1,600 crore", "who will own A2B?", "the family that owns A2B is selling" | "now owns", "now controls", "now belongs to", "took over", "takes control", "new owner", "changes hands", "completes the deal", "after Murdoch's takeover", "acquires", "acquired", "snaps up", "grabs", "sold for", "sold to", "is now Murdoch's"; in the title and card lines also "owns", "controls", "buys", "bought", "paid", "holds 51%", "has 51%", "under Murdoch", "got A2B", "cashes out"; Tanglish "vaangitaaru", "ippo X kaila", "pudhu owner", "vithuttaanga", "Murdoch-ku poiduchu" |
| `approved` | A regulator said yes, not closed | "got approval to buy" | the same as for agreed |
| `closed` | Closed or completed (a dated source says so) | "now owns", "took over", "bought" | (fine; Careful cites the source) |
| `proposed` | A rule proposed | "plans a rule", "a draft rule", "a proposed new rule" | "new rule" (unless "proposed" or "draft" comes first), "new law", "now must", "must now" |
| `in force` | A rule in force (a dated notice) | "from 1 Nov, shops must" | (fine) |
| `not a deal` | Most ideas | (anything true) | (no stage words are checked) |

- **Set `value.stage` on every idea** in `candidates.json`. Most ideas are `not a deal`: "How Reels Took Over Tamil Cinema" or "Who Really Owns Tata?" use those words about something that is not a fresh deal.
- Put the stage in Careful with its source: "The deal is agreed, not closed; we check it has closed before we publish [S3]". For a closed deal: "The deal closed on 2 Dec 2026 [S3]".
- Indian headlines often say "sells" or "acquires" on the day a deal is only signed. Read the article body for "agreed", "will", "subject to approval" or "completed".
- **What the code checks** (`score_topics.py`):
  - A missing or unknown `value.stage` is refused.
  - On `talks`, `announced`, `agreed` or `approved` there are three tiers. (1) Phrases that are almost never honest before a deal closes ("now owns", "takes control", "new owner", "after Murdoch's takeover", the Tanglish ones) are refused in all of our lines, and "now owns" in Careful too. (2) "acquires", "snaps up", "grabs", "is now Murdoch's" and "sold for" or "sold to" are refused in the title and the card lines (angle, curiosity point, what viewers get, script scope). (3) The plain verbs ("owns", "controls", "buys", "bought", "paid", "holds 51%") are refused in the title and card lines unless the same line says the deal is still going ("is selling", "agreed to", "will", "who will", "after the deal closes"); elsewhere, and on those exempt lines, they only print a `check:` line. A line that says the deal is still pending ("after the deal closes", "not closed yet") is never refused.
  - On `talks`, "is buying", "will buy" and "agreed to" are refused too, but not after "not" or "nothing" ("nothing is agreed to yet" is fine). On `proposed`, "new rule" and "now must" are refused, but not after "proposed" or "draft".
  - On `closed`, Careful must cite a source id from the sources list. Any inline `[S#]` must be in the sources list.
  - On `not a deal` nothing is blocked, but the code prints a `check:` line when the idea's words look like a company deal ("agreed to buy", "to acquire", "acquires", "majority stake", "buys 51% of", "merger", "new owners", or a peg like "Zomato buys Blinkit"); then set the real stage and score again. Everyday buying words ("to sell insurance", "who buys gold", "customer acquisition cost", "sell the brand") do not trigger it.

'''
t = t[:start] + new + t[end:]
p.write_text(t, encoding="utf-8", newline="\n")
print("patched", p)

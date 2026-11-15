"""Apply the fact checker's fixes (15 Nov 2026) to the 3-week run's candidates.json."""
import json
import shutil
import sys
from pathlib import Path

p = Path(sys.argv[1])
shutil.copy(p, Path(sys.argv[2]))  # keep the before copy in scratch
d = json.loads(p.read_text(encoding="utf-8"))
c = {x["id"]: x for x in d["candidates"]}
d["sources"].append({"id": "S36", "title": "Egg prices at all-time high in Namakkal: NECC sets ₹6.40 an egg on 22 Dec 2025",
                     "publisher": "DT Next", "date": "2025-12-23", "read": True,
                     "url": "https://www.dtnext.in/news/tamilnadu/egg-prices-at-all-time-high-in-namakkal"})

t1 = c["T1"]
t1["title"] = "KKR Bid ₹25.2 Crore for a Foreign Player. Why Does He Get Only ₹18 Crore? | In Tamil"
t1["angle"] = ("BCCI has told the teams the auction is on 16 Dec in Goa. In the 2025 auction KKR bid ₹25.20 crore for "
               "Cameron Green; as an overseas player he gets ₹18 crore and ₹7.20 crore goes to BCCI player welfare.")
t1["value"]["why_it_works"][2] = "BCCI told the teams: auction on 16 Dec in Goa, after we publish [S11]"
t1["value"]["careful"] = "The ₹18 crore cap is for overseas players at mini auctions [S13]; recheck the date on 17 Nov."
t1["value"]["curiosity_point"] = "KKR bid ₹25.20 crore for Green. He gets ₹18 crore. Where did ₹7.20 crore go?"

t2 = c["T2"]
t2["drivers"]["D2"]["why"] = "Most families with a bank floating-rate loan or an FD meet it"
t2["value"]["careful"] = "Only bank loans tied to an outside rate like repo must reset in 3 months [S18]. We never guess RBI."
t2["value"]["viewer_gets"] = "They check when their bank loan resets and ask why the FD rate for new deposits has not moved"

t3 = c["T3"]
t3["angle"] = ("Charity trusts own about 66% of Tata Sons, the holding company over the Tata brands; the SP group about "
               "18.4%. RBI wants Tata Sons listed; the trusts oppose. Who really controls the Tata name?")
t3["value"]["curiosity_point"] = "Everyone calls it the Tata family company. So why do charity trusts own two thirds?"
t3["value"]["viewer_gets"] = "They learn who controls Tata, and that the listed Tata brands have many other owners too"
t3["value"]["careful"] = "No listing date; the board voted on 17 Sep to take steps to list [S24]; trusts oppose. No side."
t3["scope"]["script_scope"] = "Tata Sons' owners; 10+ company numbers; flip: charity controls the holding company; 5 chapters."

t6 = c["T6"]
t6["title"] = "Namakkal Sets Your Egg Price Every Morning. Why Is It Only a 'Suggestion'? | In Tamil"
t6["value"]["why_it_works"] = ["The egg committee calls its daily price only a suggestion [S30]",
                               "Namakkal's farm egg price hit ₹6.40 on 22 Dec 2025 [S36]",
                               "Feed maize went from ₹22 to about ₹30 a kg by Aug 2026 [S32]"]
t6["value"]["viewer_gets"] = "They learn who sets the farm egg price each day and what moves it"
t6["value"]["careful"] = "Farm price, not shop price; prices move daily, so we quote the sheet on script day [S30]."
for k, v in (("why_it_works", None),):
    pass
for x in (t1, t2, t3, t6):
    for line in [x["title"], x["value"]["curiosity_point"], x["value"]["viewer_gets"], x["value"]["careful"]]:
        assert len(line) <= 110, (x["id"], len(line), line)
    for w in x["value"]["why_it_works"]:
        assert len(w) <= 90, (x["id"], len(w), w)
p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("fixed T1, T2, T3, T6; added S36")

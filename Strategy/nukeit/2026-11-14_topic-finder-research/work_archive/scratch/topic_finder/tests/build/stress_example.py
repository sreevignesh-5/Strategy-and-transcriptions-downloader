"""Test only: the fullest page the rules allow (3 long cards, 4 Shorts, 3 dropped) to measure phone length."""
import copy
import json
import sys
sys.path.insert(0, "<work folder>/tests/build")
import build_example as B  # noqa: E402

doc = copy.deepcopy(B.doc)
T1, T2, T3, T4, T5 = doc["candidates"]
T6 = copy.deepcopy(T1)
T6["id"], T6["title"] = "T6", "Who Earns From Your Auto Ride? The Fare Nobody Explains | In Tamil"
T6["route"] = "R1"
shorts = []
for i in range(4):
    s = copy.deepcopy(T3)
    s["id"] = f"S{i+1}x"
    s["title"] = ["Why Every Sale Price Ends in 99", "The Biscuit That Lost 4 Pieces", "Why Your Pizza Box Is Square",
                  "The ₹10 Shampoo Trick"][i]
    s["saturation"]["angle_fresh"] = True
    shorts.append(s)
doc["candidates"] = [T1, T2, T6] + shorts + [T4, T5, copy.deepcopy(T4)]
doc["candidates"][-1]["id"] = "T9"
doc["candidates"][-1]["title"] = "Will Gold Hit ₹15,000 by Pongal? | In Tamil"
doc["candidates"][-1]["flags"]["forecast"] = 1
doc["candidates"][-1]["safety"]["stock_tips"] = False
out = sys.argv[1]
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, len(doc["candidates"]))

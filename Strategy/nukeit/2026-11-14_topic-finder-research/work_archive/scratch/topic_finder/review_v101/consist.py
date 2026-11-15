import sys, re
sys.dont_write_bytecode = True
K = "<repo>/.claude/skills/nukeit-topic-finder"
sys.path.insert(0, K + "/scripts")
import score_topics as st
pw = open(K + "/references/plain_words.md", encoding="utf-8").read()
sec = pw.split("## 2b.")[1].split("## 3.")[0]
for line in sec.splitlines():
    if line.startswith("|") and not line.startswith("|---") and "Never say" not in line:
        cells = [c.strip() for c in line.strip("|").split("|")]
        stage, say, never = cells
        phr = re.findall(r'"([^"]+)"', never)
        res = []
        for p in phr:
            t = "Bodhi Tree " + p.replace("X", "Murdoch") + " A2B"
            hit = st.DONE_STRONG.search(t) or st.DONE_BROAD.search(t)
            res.append(f"{p}:{'caught' if hit else 'NOT CAUGHT'}")
        print(stage, "->", "; ".join(res) if res else never)
print("DEAL_WORDS doc list:")
for w in ["stake", "deal", "acquisition", "merger", "buyout", "takeover", "majority stake", "sells its brand", "agreed to buy", "sale", "takeovers", "deals", "stakes", "buy-out", "take over"]:
    print(" ", w, bool(st.DEAL_WORDS.search("x " + w + " y")))

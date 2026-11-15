import copy, json, sys, subprocess, os
sys.dont_write_bytecode = True
K = "<repo>/.claude/skills/nukeit-topic-finder"
RV = "<work folder>/review_v101"
sys.path.insert(0, K + "/scripts")
import score_topics as st
d = json.load(open(K + "/assets/candidates_example.json", encoding="utf-8"))
c = d["candidates"][0]
c["title"] = "James Murdoch's Firm Now Owns Most of A2B | In Tamil"
c["angle"] = "Why Rupert Murdoch's son wants a Chennai sweet shop chain, and what changes in your sweet box."
c["timing"]["peg"] = "Bodhi Tree to buy most of A2B for $180 million (12 Nov 2026)"
c["value"]["curiosity_point"] = "₹1,600 crore for sweets: what does a media family see in A2B?"
c["value"]["why_it_works"] = ["A2B sits in every Chennai family's festival memory [S1]"]
c["value"]["who_profits"] = "The founding family cashes out; Bodhi Tree bets the brand grows and lists later"
c["fit"]["why"] = "A Tamil brand everyone knows, bought by a global name"
c["drivers"]["D8"]["why"] = "One line to forward: Murdoch now controls A2B"
c["value"]["careful"] = "Agreed on 12 Nov, not closed yet; we check before we publish [S3]"
print("stage_problems:", st.stage_problems(d))
p = RV + "/slip_candidates.json"
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
env = dict(os.environ, TF_RUN_DATE="2026-11-14")
r = subprocess.run([sys.executable, "-X", "utf8", "-B", K + "/scripts/score_topics.py", p, "--no-log", "--scored", RV + "/slip_scored.json"], capture_output=True, text=True, env=env, encoding="utf-8")
print("exit", r.returncode); print(r.stdout[-600:])

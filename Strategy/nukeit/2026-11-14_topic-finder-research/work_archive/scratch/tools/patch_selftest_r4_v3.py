"""Replace test_round4's stage checks in selftest.py with the v3 design (value.stage required)."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
start = t.index('    peg = "A2B sells a majority stake to Bodhi Tree (12 Nov 2026)"')
end = t.index('    own = SKILL / "model" / "scorer_offsets.json"')
new = '''    peg = "Bodhi Tree to buy most of A2B for $180 million"
    agreed = "The deal is agreed, not closed; we check it has closed before we publish [S1]."

    def stage(title, stage_="agreed", careful=agreed, d8=None, drop=False):
        d = copy.deepcopy(doc)
        cc = copy.deepcopy(c)
        cc["title"] = title + " | In Tamil"
        cc["timing"]["peg"] = peg if stage_ != "not a deal" else cc["timing"]["peg"]
        cc["value"]["careful"] = careful if stage_ != "not a deal" else cc["value"]["careful"]
        cc["value"]["stage"] = stage_
        if drop:
            del cc["value"]["stage"]
        if d8 is not None:
            cc["drivers"]["D8"]["why"] = d8
        d["candidates"] = [cc]
        return st.stage_problems(d), st.stage_checks(d)

    normal = ["Why Jio Took Over Your Data Habit", "How Reels Took Over Tamil Cinema", "Why Every Shop Now Runs on UPI",
              "Your Metro Now Runs Till Midnight. Who Pays?", "Why Indians Have Bought More Gold Than Ever",
              "How Amul Now Controls 40% of India's Butter", "How AI Takes Over Your Job", "Who Really Owns Tata?",
              "Quick Commerce Takes Over Your Kirana's Customers", "Who Now Controls Your Gold Loan Rate?",
              "Tamil Nadu Has Bought Into EVs. Why?", "Jio vandhu ellaa data-vum took over pannidichu"]
    over = ["James Murdoch's Firm Now Owns Most of A2B", "Murdoch Took Over A2B", "Murdoch Takes Over A2B",
            "A2B Is Now Owned by Murdoch's Firm", "Murdoch's Firm Acquires A2B", "Murdoch's Firm Acquired A2B",
            "Murdoch's Firm Bought A2B for \\u20b91,600 Crore", "Murdoch Has Taken Control of A2B",
            "Murdoch Now Has Control of A2B", "A2B Now Belongs to Murdoch", "Murdoch's Son: The New Owner of A2B",
            "Murdoch Firm Completes A2B Buy", "Murdoch's firm took-over A2B", "Murdoch now  owns A2B",
            "Murdoch A2B-ah vaangitaaru", "A2B ippo Murdoch kaila", "A2B-oda pudhu owner Murdoch",
            "A2B Sold to Murdoch's Firm", "Bodhi Tree Now Holds Most of A2B", "Murdoch Owns Most of A2B",
            "Murdoch Controls A2B", "Murdoch Took Control of A2B", "Murdoch Purchased A2B", "Murdoch Buys A2B",
            "Murdoch Snaps Up A2B", "A2B Is Now Under Murdoch", "Murdoch Owns A2B Now", "Bodhi Tree Holds 51% of A2B"]
    safe = ["Murdoch's Son's Firm Is Taking Control of A2B", "Murdoch's Firm Is Buying A2B",
            "Murdoch's Firm Agreed to Pay \\u20b91,600 Crore for A2B", "Why Pay \\u20b91,600 Crore for a Sweet Shop?",
            "Who Will Own A2B?"]
    fb = [x for x in normal if stage(x, "not a deal")[0]]
    check("stage (review of 1.0.1): an idea marked 'not a deal' is never blocked, so normal titles like 'How Reels Took "
          "Over Tamil Cinema' pass", not fb, str(fb))
    miss = [x for x in over if not stage(x)[0]]
    check("stage (claude.ai test and confirmation): with value.stage 'agreed', 28 ways to overclaim the deal are refused "
          "('Now Owns', 'Acquires', 'Buys', 'Owns Most of', 'Took Control of', Tanglish 'vaangitaaru')", not miss, str(miss))
    blocked = [x for x in safe if stage(x)[0]]
    check("stage (claude.ai test): agreed-stage wording ('Is Taking Control of', 'Is Buying', 'Agreed to Pay', 'Who Will "
          "Own') passes", not blocked, str(blocked))
    slip, _ = stage("James Murdoch's Firm Now Owns Most of A2B", careful="Agreed on 12 Nov, not closed yet [S1].",
                    d8="Murdoch now controls A2B", drop=True)
    soft_p, soft_c = stage("James Murdoch's Firm Now Owns Most of A2B", "not a deal")
    d_soft = copy.deepcopy(doc)
    cs = copy.deepcopy(c)
    cs["title"], cs["timing"]["peg"], cs["value"]["stage"] = "James Murdoch's Firm Now Owns Most of A2B | In Tamil", peg, "not a deal"
    d_soft["candidates"] = [cs]
    check("stage (confirmation): a missing value.stage is refused (the realistic A2B slip); 'not a deal' on a real deal "
          "is not blocked but prints a check line", slip and "missing" in slip[0] and not st.stage_problems(d_soft)
          and st.stage_checks(d_soft) and not soft_p, f"{slip[:1]} {st.stage_checks(d_soft)[:1]}")
    check("stage (review of 1.0.1): 'Now Owns' passes only with value.stage 'closed' and Careful citing a source in the "
          "list ([S99] is refused); a finished-deal word in a driver why or in Careful is caught; 'talks' refuses 'Is "
          "Buying'; 'proposed' refuses 'Now Must'; 'in force' passes; a bad stage value is refused",
          not stage("Murdoch Now Owns A2B", "closed", "The deal closed on 2 Dec 2026 [S1].")[0]
          and stage("Murdoch Now Owns A2B", "closed", "The deal closed on 2 Dec 2026 [S99].")[0]
          and stage("Murdoch's Firm Is Taking Control of A2B", d8="Rupert Murdoch's son now controls A2B")[0]
          and stage("Murdoch's Firm Is Taking Control of A2B", careful="Bodhi Tree now owns 51% [S1].")[0]
          and stage("Murdoch's Firm Is Buying A2B", "talks", "Only talks so far [S1].")[0]
          and stage("Every Jeweller Now Must Show Wastage", "proposed", "A draft rule [S1].")[0]
          and not stage("From 1 Nov, Every Jeweller Must Show Wastage", "in force", "In force from 1 Nov [S1].")[0]
          and stage("Murdoch's Firm Is Buying A2B", "done")[0])
    dc = copy.deepcopy(doc)
    dc["candidates"][0]["value"]["why_it_works"] = ["Gold is the top thing Tamil viewers ask us to explain [S99]"]
    check("checks (review of 1.0.1): an inline [S#] that is not in the sources list is refused",
          any("S99" in e for e in st.cite_problems(dc)) and not st.cite_problems(doc), str(st.cite_problems(dc)))
    crash = []
    for weird in (5, True, 1.5, None, "x", [[1]], {"a": 1}, [1, 2]):
        for fn in (st.stage_problems, st.stage_checks, st.text_problems, st.cite_problems):
            try:
                fn({"candidates": weird})
                fn(weird)
            except Exception as e:  # noqa: BLE001
                crash.append(f"{fn.__name__} {weird!r}: {e!r}")
    lst = Path(tmpdir) / "list_candidates.json"
    lst.write_text("[1, 2]", encoding="utf-8")
    rc_l, txt_l = quiet(st.main, [str(lst), "--out-dir", str(Path(tmpdir) / "lst"), "--no-log"])
    check("checks (review of 1.0.1): malformed candidates never crash the text checks, and a top-level list exits 2",
          not crash and rc_l == 2 and "one JSON object" in txt_l, "; ".join(crash) + " | " + txt_l[-200:])
    d = copy.deepcopy(doc)
    d["candidates"][0]["title"] = "James Murdoch's Firm Now Owns Most of A2B | In Tamil"
    d["candidates"][0]["timing"]["peg"] = peg
    d["candidates"][0]["value"]["stage"] = "agreed"
    f = Path(tmpdir) / "stage_candidates.json"
    f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    rc, txt = quiet(st.main, [str(f), "--out-dir", str(Path(tmpdir) / "stage"), "--no-log"])
    check("stage (claude.ai test): score_topics.py exits 2 on the claude.ai A2B title with value.stage 'agreed'",
          rc == 2 and "'Now Owns'" in txt and "value.stage is 'agreed'" in txt, txt[-300:])
'''
t = t[:start] + new + t[end:]
old_doc = '''  round 4     after the first claude.ai test and its review: on a deal idea, finished-deal words ("now owns",
              "acquires", Tanglish too) need value.stage "closed" and a cited Careful line; ideas with no deal are not
              checked; malformed files never crash; the bundled Opus 5.5 scorer offsets load and match the repo copy;
              source labels ('Note:' for notes, links for www); SKILL.md and the scripts carry the same version'''
assert t.count(old_doc) == 1
t = t.replace(old_doc, '''  round 4     after the first claude.ai test, its review and the confirmation: value.stage is required; on a deal
              stage short of closed, finished-deal words ("now owns", "acquires", "buys", Tanglish too) are refused;
              "closed" needs Careful to cite a listed source; "not a deal" is never blocked (a check line instead);
              inline [S#] ids must exist; malformed files never crash; the bundled Opus 5.5 scorer offsets load and
              match the repo copy; source labels ('Note:' for notes, links for www); one version everywhere''')
p.write_text(t, encoding="utf-8", newline="\\n" if False else "\n")
print("patched", p)

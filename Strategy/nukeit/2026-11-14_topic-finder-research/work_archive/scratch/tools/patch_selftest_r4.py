"""Replace test_round4's stage checks in selftest.py with the v2 (deal-scoped) design."""
import sys
from pathlib import Path

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
start = t.index("    def stage(title, careful, field=\"title\"):")
end = t.index("    own = SKILL / \"model\" / \"scorer_offsets.json\"")
new = '''    peg = "A2B sells a majority stake to Bodhi Tree (12 Nov 2026)"
    agreed = "The deal is agreed, not closed; we check it has closed before we publish [S3]."

    def stage(title, deal=True, stage_="agreed", careful=agreed, d8=None):
        d = copy.deepcopy(doc)
        cc = copy.deepcopy(c)
        cc["title"] = title
        if deal:
            cc["timing"]["peg"] = peg
            cc["value"]["careful"] = careful
            if stage_ is not None:
                cc["value"]["stage"] = stage_
        if d8 is not None:
            cc["drivers"]["D8"]["why"] = d8
        d["candidates"] = [cc]
        return st.stage_problems(d)

    normal = ["Why Jio Took Over Your Data Habit", "How Reels Took Over Tamil Cinema", "Why Every Shop Now Runs on UPI",
              "Your Metro Now Runs Till Midnight. Who Pays?", "Why Indians Have Bought More Gold Than Ever",
              "How Amul Now Controls 40% of India's Butter", "How AI Takes Over Your Job",
              "Quick Commerce Takes Over Your Kirana's Customers", "Who Now Controls Your Gold Loan Rate?",
              "Tamil Nadu Has Bought Into EVs. Why?", "Jio vandhu ellaa data-vum took over pannidichu"]
    over = ["James Murdoch's Firm Now Owns Most of A2B", "Murdoch Took Over A2B", "Murdoch Takes Over A2B",
            "A2B Is Now Owned by Murdoch's Firm", "Murdoch's Firm Acquires A2B", "Murdoch's Firm Acquired A2B",
            "Murdoch's Firm Bought A2B for \\u20b91,600 Crore", "Murdoch Has Taken Control of A2B",
            "Murdoch Now Has Control of A2B", "A2B Now Belongs to Murdoch", "Murdoch's Son: The New Owner of A2B",
            "Murdoch Firm Completes A2B Buy", "Murdoch's firm took-over A2B", "Murdoch now  owns A2B",
            "Murdoch A2B-ah vaangitaaru", "A2B ippo Murdoch kaila", "A2B-oda pudhu owner Murdoch",
            "A2B Sold to Murdoch's Firm", "Bodhi Tree Now Holds Most of A2B"]
    safe = ["Murdoch's Son's Firm Is Taking Control of A2B", "Murdoch's Firm Is Buying A2B",
            "Murdoch's Firm Agreed to Pay \\u20b91,600 Crore for A2B", "Why Pay \\u20b91,600 Crore for a Sweet Shop?"]
    fb = [x for x in normal if stage(x + " | In Tamil", deal=False)]
    check("stage (review of 1.0.1): ideas that name no deal are not checked, so normal titles like 'How Reels Took Over "
          "Tamil Cinema' pass", not fb, str(fb))
    miss = [x for x in over if not stage(x + " | In Tamil")] + [x for x in over if not stage(x + " | In Tamil", stage_=None)]
    check("stage (claude.ai test): on a deal idea, 19 ways to overclaim an agreed deal are refused, with value.stage "
          "'agreed' and with no stage set", not miss, str(miss))
    blocked = [x for x in safe if stage(x + " | In Tamil")]
    check("stage (claude.ai test): agreed-stage wording ('Is Taking Control of', 'Is Buying', 'Agreed to Pay') passes",
          not blocked, str(blocked))
    check("stage (review of 1.0.1): 'Now Owns' passes only with value.stage 'closed' and a cited Careful line; a "
          "finished-deal word in a driver why is caught; a bad stage value is refused; 'not a deal' skips the check",
          not stage("Murdoch Now Owns A2B", stage_="closed", careful="The deal closed on 2 Dec 2026 [S3].")
          and stage("Murdoch Now Owns A2B", stage_="closed", careful="The deal closed.")
          and stage("Murdoch's Firm Is Taking Control of A2B", d8="Rupert Murdoch's son now controls A2B")
          and stage("Murdoch's Firm Is Buying A2B", stage_="done")
          and not stage("Murdoch Took Over A2B", stage_="not a deal"))
    crash = []
    for weird in (5, True, 1.5, None, "x", [[1]], {"a": 1}, [1, 2]):
        try:
            st.stage_problems({"candidates": weird})
            st.text_problems({"candidates": weird})
            st.stage_problems(weird)
            st.text_problems(weird)
        except Exception as e:  # noqa: BLE001
            crash.append(f"{weird!r}: {e!r}")
    lst = Path(tmpdir) / "list_candidates.json"
    lst.write_text("[1, 2]", encoding="utf-8")
    rc_l, txt_l = quiet(st.main, [str(lst), "--out-dir", str(Path(tmpdir) / "lst"), "--no-log"])
    check("checks (review of 1.0.1): malformed candidates never crash the text checks, and a top-level list exits 2",
          not crash and rc_l == 2 and "one JSON object" in txt_l, "; ".join(crash) + " | " + txt_l[-200:])
    d = copy.deepcopy(doc)
    d["candidates"][0]["title"] = "James Murdoch's Firm Now Owns Most of A2B | In Tamil"
    d["candidates"][0]["timing"]["peg"] = peg
    f = Path(tmpdir) / "stage_candidates.json"
    f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    rc, txt = quiet(st.main, [str(f), "--out-dir", str(Path(tmpdir) / "stage"), "--no-log"])
    check("stage (claude.ai test): score_topics.py exits 2 on the claude.ai A2B title and asks for value.stage",
          rc == 2 and "'Now Owns'" in txt and "value.stage" in txt, txt[-300:])
'''
t = t[:start] + new + t[end:]
old_labels = '''    labels = [mp.source_where(x) for x in ("https://www.dtnext.in/news/x", "references/channel_card.md; references/do_not_pitch.md",
                                           "chat web search notes, 15 Nov 2026", "to read during research", "")]
    check("sources (claude.ai test): 'File in our repo' only for real paths; notes read 'Note:'; empty shows nothing",
          labels[0].startswith("<a href=") and labels[1].startswith("File in our repo: ")
          and labels[2].startswith("Note: ") and labels[3].startswith("Note: ") and labels[4] == "", str(labels))'''
assert t.count(old_labels) == 1
t = t.replace(old_labels, '''    links = [mp.source_where(x) for x in ("https://www.dtnext.in/news/x", "HTTPS://Example.com/x", "www.dtnext.in/news/x")]
    files = [mp.source_where(x) for x in ("references/channel_card.md; references/do_not_pitch.md",
                                          ".claude/skills/nukeit-topic-finder/model/weights.json (timing block)",
                                          "channel_card.md")]
    notes = [mp.source_where(x) for x in ("chat web search notes, 15 Nov 2026", "to read during research",
                                          "joint statement, not yet located", "Tata/Mistry dispute notes", "50/50 split notes",
                                          "to read during research: RBI/SEBI filings", "httpfoo notes", "v1.2 notes")]
    check("sources (claude.ai test and review): web addresses are links (also 'www.' and upper case), 'File in our repo' "
          "only for real paths, every other note reads 'Note:', empty shows nothing",
          all(x.startswith("<a href=") for x in links) and all(x.startswith("File in our repo: ") for x in files)
          and all(x.startswith("Note: ") for x in notes) and mp.source_where("") == "" and mp.source_where(None) == "",
          str(links + files + notes))''')
old_doc = '''  round 4     after the first claude.ai test: finished-deal words ("now owns") refused unless Careful says the deal
              closed, the bundled Opus 5.5 scorer offsets load and match the repo copy, source labels ('Note:' for
              notes), SKILL.md and the scripts carry the same version'''
assert t.count(old_doc) == 1
t = t.replace(old_doc, '''  round 4     after the first claude.ai test and its review: on a deal idea, finished-deal words ("now owns",
              "acquires", Tanglish too) need value.stage "closed" and a cited Careful line; ideas with no deal are not
              checked; malformed files never crash; the bundled Opus 5.5 scorer offsets load and match the repo copy;
              source labels ('Note:' for notes, links for www); SKILL.md and the scripts carry the same version''')
p.write_text(t, encoding="utf-8", newline="\\n" if False else "\n")
print("patched", p)

"""1.0.2: version bump and selftest round 5 (fewer tool calls in Claude chat)."""
import sys
from pathlib import Path

sk = Path(sys.argv[1])


def rep(rel, old, new):
    p = sk / rel
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (rel, t.count(old), old[:50])
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok", rel)


rep("scripts/tf_common.py", 'SKILL_VERSION = "1.0.1"', 'SKILL_VERSION = "1.0.2"')
rep("references/signal_recipes.md", "nukeit-topic-finder/1.0.1 (contact", "nukeit-topic-finder/1.0.2 (contact")
rep("scripts/selftest.py", '''W = None


def main():''', '''def test_round5(tmpdir):
    """Fewer tool calls in Claude chat (claude.ai find-topics run, 15 Nov 2026)."""
    import brief
    import score_topics as st
    parts = brief.pack(brief.items(SKILL))
    text = "".join(t for _, t in parts)
    names = [n for n, _, _ in brief.PLAN]
    check("brief (round 5): the Chat references come in at most 5 parts of at most 25,000 characters, and every "
          "planned file is in them", len(parts) <= 5 and all(len(t) <= brief.LIMIT for _, t in parts)
          and all(f"references/{n}" in text for n in names), str([len(t) for _, t in parts]))
    check("brief (round 5): the rubric's worked example and the Shorts ids are left out; the Shorts titles and the "
          "DO NOT PITCH list stay", "Worked example by hand" not in text and "QAaR5Ul_7F4" not in text
          and "Why Brands Change Your Clothing Size" in text and "DO NOT PITCH" in text, "")
    rc_b, out_b = quiet(brief.main, ["--part", "1"])
    rc_x, out_x = quiet(brief.main, ["--part", "99"])
    check("brief (round 5): part 1 names how many parts there are and the next command; a part that does not exist "
          "exits 2", rc_b == 0 and f"part 1 of {len(parts)}" in out_b and "--part 2" in out_b and rc_x == 2, out_b[:200])
    rc, txt = quiet(st.main, [str(SKILL / "assets" / "candidates_example.json"), "--out-dir", str(Path(tmpdir) / "pg"),
                              "--page", "--scorer-offsets", str(SKILL / "model" / "scorer_offsets.json")])
    pg = Path(tmpdir) / "pg" / "nukeit_topic_finder" / "2026-11-14_topics.html"
    pages = list((Path(tmpdir) / "pg").rglob("*_topics.html"))
    check("page (round 5): score_topics.py --page scores, builds the page and names the files to present in one step",
          rc == 0 and pages and "present these together, in one step" in txt and "prediction_log.csv" in txt,
          txt[-300:] + f" | pages {pages} {pg}")


W = None


def main():''')
rep("scripts/selftest.py", "(test_round3, (tmpdir,)), (test_round4, (tmpdir,))):",
    "(test_round3, (tmpdir,)), (test_round4, (tmpdir,)),\n                         (test_round5, (tmpdir,))):")
rep("scripts/selftest.py", '''              source labels ('Note:' for notes, links for www); one version everywhere''',
    '''              source labels ('Note:' for notes, links for www); one version everywhere
  round 5     fewer tool calls in Claude chat: brief.py packs the references into at most 5 parts, and
              score_topics.py --page scores and builds the page in one command''')

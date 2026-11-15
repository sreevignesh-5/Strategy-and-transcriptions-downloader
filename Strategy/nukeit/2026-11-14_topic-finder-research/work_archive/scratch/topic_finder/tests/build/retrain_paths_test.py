"""Test only: run retrain.py on the SAMPLE Studio file with 5 and with 13 synthetic picked rows, keep the output."""
import csv
import sys
SK = "<repo>/.claude/skills/nukeit-topic-finder"
OUT = "<work folder>/tests/retrain_test"
sys.path.insert(0, SK + "/scripts")
import os  # noqa: E402
os.makedirs(OUT, exist_ok=True)
import retrain as rt  # noqa: E402
import score_topics as st  # noqa: E402
import tf_model as tm  # noqa: E402


def write_log(n, path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=st.LOG_COLUMNS)
        wr.writeheader()
        for i in range(n):
            r = {k: "" for k in st.LOG_COLUMNS}
            r.update(run_date="2026-01-01", topic_id=f"T{i}", title=f"sample {i}", format="long", pillar="P3", route="R1",
                     model_route="R1", vein=["money_systems", "other", "rise_fall"][i % 3], picked="yes",
                     video_id=f"SAMPLELONG{i + 1:02d}")
            for j, d in enumerate(tm.DRIVERS):
                r[d] = (i + j) % 4
            for f_ in tm.FLAGS:
                r[f_] = 0
            wr.writerow(r)


for n in (5, 13):
    p = f"{OUT}/log{n}.csv"
    write_log(n, p)
    print(f"===== {n} picked rows")
    rt.main(["--studio", SK + "/assets/sample_table_data.csv", "--log", p, "--today", "2026-11-14", "--out-dir", f"{OUT}/o{n}"]
            + (["--dry-run"] if n == 13 else []))

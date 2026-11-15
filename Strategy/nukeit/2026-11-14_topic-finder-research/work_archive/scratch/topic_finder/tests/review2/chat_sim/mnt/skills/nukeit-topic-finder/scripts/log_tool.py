"""The prediction log: mark what we picked, check our calls later, and see how they did.

Every scored topic is logged at pick time by score_topics.py (before anything is published, so there is no hindsight).
This tool fills in the rest.

Usage:
  python log_tool.py --list [--log FILE]
  python log_tool.py --pick T1 --run-date 2026-11-14 --video VIDEO_ID [--published 2026-11-28]
  python log_tool.py --followup [--today YYYY-MM-DD]   Wikipedia interest at +7 and +14 days for NOW topics that
                                                       have a trend_wiki article (cap 40 calls, 7 s apart, cache)
  python log_tool.py --views [--today YYYY-MM-DD]      public view counts at +7 and +14 days after publish for picked
                                                       videos (yt-dlp, at most 10 a run, 6 s apart, stop on a block)
  python log_tool.py --report                          how the timing calls and the picks did (Brier score, hits)
  python log_tool.py --import FILE                     add the rows of a prediction_log.csv made in Claude chat (its
                                                       outputs folder) to this log; rows already here are kept
Options: --out-dir DIR (same folder as score_topics.py), --log FILE.
Python 3.11, standard library only; yt-dlp is optional and called as a separate program.
"""
import argparse
import csv
import datetime
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402
from score_topics import LOG_COLUMNS  # noqa: E402

WARM = 0.10   # 03: "still worth a video" = interest at 10% of the peak or more


def load(path):
    path = Path(path)
    if not path.is_file():
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    path = Path(path)
    tmp = path.with_suffix(".tmp")
    cols = list(LOG_COLUMNS)
    for r in rows:
        for k in r:
            if k not in cols:
                cols.append(k)
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    os.replace(tmp, path)


def d(s):
    return datetime.date.fromisoformat(str(s)[:10])


def cmd_list(rows):
    if not rows:
        print("the log is empty")
        return 0
    by = {}
    for r in rows:
        by.setdefault(r["run_date"], []).append(r)
    for day in sorted(by):
        rs = by[day]
        go = sum(1 for r in rs if r["verdict"] == "GO")
        mb = sum(1 for r in rs if r["verdict"] == "MAYBE")
        print(f"{day}: {len(rs)} checked, {go} GO, {mb} MAYBE")
        for r in rs:
            mark = f" PICKED video {r['video_id']}" if (r.get("picked") or "").strip() else ""
            print(f"   {r['topic_id']:5} {r['verdict']:5} {r['format']:5} P {float(r['p_score'] or 0):.0f} {r['title'][:60]}{mark}")
    return 0


def cmd_pick(rows, a):
    hit = [r for r in rows if r["topic_id"] == a.pick and r["run_date"] == a.run_date]
    if not hit:
        print(f"no row with topic {a.pick} on {a.run_date}")
        return 1
    for r in hit:
        r["picked"] = "yes"
        r["video_id"] = a.video or r.get("video_id", "")
        if a.published:
            r["publish_date"] = a.published
    print(f"marked {a.pick} ({hit[0]['title'][:60]}) as picked" + (f", video {a.video}" if a.video else ""))
    return 0


def wiki_share(F, spec, run_date, today):
    """Share of the pick-day peak at +7 and +14 days (3-day mean around the day, like 03)."""
    lang, title = spec.split(":", 1)
    start = run_date - datetime.timedelta(days=35)
    end = min(today - datetime.timedelta(days=1), run_date + datetime.timedelta(days=15))
    t = title.replace(" ", "_")
    import urllib.parse
    url = (f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/"
           f"{urllib.parse.quote(t, safe='')}/daily/{start.strftime('%Y%m%d')}/{end.strftime('%Y%m%d')}")
    r = F.get(url, ttl_hours=24)
    if not r["ok"]:
        return None, r.get("error") or str(r["status"])
    items = json.loads(r["text"]).get("items", [])
    v = {datetime.date(int(i["timestamp"][:4]), int(i["timestamp"][4:6]), int(i["timestamp"][6:8])): i["views"] for i in items}
    peak = max((x for day, x in v.items() if day <= run_date), default=None)
    if not peak:
        return None, "no views before the pick day"
    out = {}
    for h in (7, 14):
        days = [run_date + datetime.timedelta(days=h + k) for k in (-1, 0, 1)]
        if all(x in v for x in days):
            out[h] = round(sum(v[x] for x in days) / 3.0 / peak, 4)
    return out, "ok"


def cmd_followup(rows, a, paths):
    today = d(a.today) if a.today else datetime.date.today()
    F = tc.Fetcher(paths.cache)
    n = 0
    for r in rows:
        if r.get("kind") != "NOW" or not r.get("trend_wiki"):
            continue
        rd = d(r["run_date"])
        need = [h for h in (7, 14) if today >= rd + datetime.timedelta(days=h + 2) and not r.get(f"trend_share_d{h}")]
        if not need:
            continue
        res, how = wiki_share(F, r["trend_wiki"], rd, today)
        n += 1
        if res is None:
            r["followup_note"] = f"{today}: {how}"
            continue
        for h in need:
            if h in res:
                r[f"trend_share_d{h}"] = res[h]
        r["followup_note"] = f"{today}: Wikipedia share filled"
        print(f"{r['topic_id']} {r['run_date']}: +7 {r.get('trend_share_d7')} +14 {r.get('trend_share_d14')}")
    print(f"follow-up done: {n} topics checked; calls {F.count}")
    return 0


def cmd_views(rows, a):
    today = d(a.today) if a.today else datetime.date.today()
    if not tc.ytdlp_available():
        print("yt-dlp is not installed; use YouTube Studio numbers instead")
        return 0
    done = 0
    for r in rows:
        if not (r.get("picked") or "").strip() or not r.get("video_id") or not r.get("publish_date"):
            continue
        pub = d(r["publish_date"])
        need = [h for h in (7, 14) if today >= pub + datetime.timedelta(days=h) and not r.get(f"views_d{h}")]
        if not need or done >= 10:
            continue
        p = subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "-j",
                            "https://www.youtube.com/watch?v=" + r["video_id"]], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=120)
        done += 1
        if tc.looks_blocked(p.stderr):
            print("YouTube blocked us; stopped. Use YouTube Studio numbers instead.")
            break
        try:
            vc = json.loads(p.stdout).get("view_count")
        except Exception:
            vc = None
        for h in need:
            if vc is not None and today <= pub + datetime.timedelta(days=h + 2):
                r[f"views_d{h}"] = vc
        r["followup_note"] = f"{today}: public views {vc} (public views changed meaning on 24 Aug 2026; retrain uses Studio)"
        time.sleep(6)
    print(f"views checked for {done} videos")
    return 0


def cmd_import(rows, path):
    """Merge a Chat prediction log into this one. A row is new when its (run_date, topic_id) is not here yet;
    existing rows win (they may already be marked picked)."""
    new = load(path)
    if not new:
        print(f"nothing to import from {path}")
        return 0, rows
    missing = [c for c in ("run_date", "topic_id", "verdict", "p_score") if c not in new[0]]
    if missing:
        print(f"{path} is not a prediction log (missing {', '.join(missing)})")
        return 1, rows
    have = {(r.get("run_date"), r.get("topic_id")) for r in rows}
    add = [r for r in new if (r.get("run_date"), r.get("topic_id")) not in have]
    print(f"imported {len(add)} rows from {path} ({len(new) - len(add)} were already in the log)")
    return 0, rows + add


def brier(pairs):
    return sum((p - y) ** 2 for p, y in pairs) / len(pairs) if pairs else None


def cmd_report(rows):
    pairs, by = [], {}
    for r in rows:
        if r.get("kind") != "NOW" or not r.get("p_still_publish"):
            continue
        h = int(float(r.get("timing_horizon_days") or 14))
        share = r.get(f"trend_share_d{7 if h <= 7 else 14}")
        if share in ("", None):
            continue
        y = 1.0 if float(share) >= WARM else 0.0
        p = float(r["p_still_publish"])
        pairs.append((p, y))
        by.setdefault(r["timing_decision"], []).append(y)
    print("Timing calls with a follow-up: " + str(len(pairs)))
    if pairs:
        print(f"  Brier score {brier(pairs):.3f} (lower is better; always saying the average gives "
              f"{brier([(sum(y for _, y in pairs) / len(pairs), y) for _, y in pairs]):.3f})")
        for k, ys in sorted(by.items()):
            print(f"  {k}: {sum(ys):.0f} of {len(ys)} were still wanted")
    picked = [r for r in rows if (r.get("picked") or "").strip() and r.get("views_d14") and r.get("usual_views")]
    print("Picked videos with views at +14 days: " + str(len(picked)))
    for flag, name in (("p_top_fifth", "P top fifth"), ("s2_leans_low", "views model leans low")):
        on = [r for r in picked if str(r.get(flag)).lower() == "true"]
        off = [r for r in picked if str(r.get(flag)).lower() != "true"]

        def hits(rs):
            return sum(1 for r in rs if float(r["views_d14"]) >= 2 * float(r["usual_views"]))
        if picked:
            print(f"  {name}: {hits(on)} big hits in {len(on)}; the rest: {hits(off)} in {len(off)} "
                  "(settles S2 vs P at retrain time; small numbers are mostly luck)")
    if len(pairs) < 20:
        print("Note: with fewer than 20 follow-ups these numbers are mostly noise.")
    return 0


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--log")
    ap.add_argument("--out-dir")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--pick")
    ap.add_argument("--run-date")
    ap.add_argument("--video")
    ap.add_argument("--published")
    ap.add_argument("--followup", action="store_true")
    ap.add_argument("--views", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--today")
    ap.add_argument("--import", dest="import_file")
    a = ap.parse_args(argv)
    paths = tc.Paths(out_dir=a.out_dir)
    log = Path(a.log) if a.log else paths.log_csv
    rows = load(log)
    if a.import_file:
        rc, rows = cmd_import(rows, a.import_file)
        if rc == 0:
            log.parent.mkdir(parents=True, exist_ok=True)
            save(log, rows)
        return rc
    if a.pick:
        if not a.run_date:
            print("--pick needs --run-date (the day the topic was scored)")
            return 1
        rc = cmd_pick(rows, a)
        if rc == 0:
            save(log, rows)
        return rc
    if a.followup:
        paths.ensure()
        rc = cmd_followup(rows, a, paths)
        save(log, rows)
        return rc
    if a.views:
        rc = cmd_views(rows, a)
        save(log, rows)
        return rc
    if a.report:
        return cmd_report(rows)
    return cmd_list(rows)


if __name__ == "__main__":
    sys.exit(main())

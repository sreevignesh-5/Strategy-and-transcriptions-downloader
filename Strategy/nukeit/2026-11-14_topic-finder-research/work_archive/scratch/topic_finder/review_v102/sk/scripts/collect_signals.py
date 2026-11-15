"""Collect free trend and audience signals (Claude Code, or a Chat sandbox with network egress).

Sources and polite caps per run (05 section 4.4, 03 section B, 04 section 8):
  Google Trends daily RSS, India and Tamil Nadu     2 calls, 3 s apart
  Google News RSS, Tamil and English                at most 15 calls, 3 s apart (default 6)
  Wikimedia daily page views (only for --wiki)      at most 40 calls, 7 s apart, obeys Retry-After
  Reddit RSS (r/Chennai, r/TamilNadu, ...)          at most 4 calls, 20 s apart; stops at the first 429
Every call has a 10 second timeout and a cache (Trends and News 3 hours, Reddit 6 hours, Wikimedia 24 hours).
Each run appends the Trends items to trend_history.jsonl, because the Trends feed keeps no history.

Usage:
  python collect_signals.py [--out-dir DIR] [--offline] [--skip reddit,news,trends,wiki] [--run-date YYYY-MM-DD]
                            [--news-query "தங்கம் விலை" ...] [--wiki en:Gold ...] [--max-news 6]
Writes <run folder>/signals.json and prints a short summary. A second call on the same run date MERGES into that
file: the sources fetched in this call replace their old sections, the rest are kept, and Wikipedia curves add up.
So step A7 (--skip trends,news,reddit --wiki ...) never wipes the Trends, News and Reddit read at step A3.
Python 3.11, standard library only.
Set TF_CONTACT to a team contact (the user's choice) so Wikimedia knows who is calling; never a personal email.
"""
import argparse
import datetime
import email.utils
import json
import os
import statistics
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tf_common as tc  # noqa: E402

TRENDS = {"IN": "https://trends.google.com/trending/rss?geo=IN", "IN-TN": "https://trends.google.com/trending/rss?geo=IN-TN"}
HT = "{https://trends.google.com/trending/rss}"
ATOM = "{http://www.w3.org/2005/Atom}"
NEWS_FEEDS = {
    "ta_top": "https://news.google.com/rss?hl=ta&gl=IN&ceid=IN:ta",
    "ta_business": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=ta&gl=IN&ceid=IN:ta",
    "en_in_business": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-IN&gl=IN&ceid=IN:en",
}
DEFAULT_NEWS_QUERIES = [("ta", "விலை உயர்வு"), ("en", "Tamil Nadu business")]
REDDIT = [
    "https://www.reddit.com/r/Chennai/top/.rss?t=week",
    "https://www.reddit.com/r/TamilNadu/top/.rss?t=week",
    "https://www.reddit.com/r/personalfinanceindia/top/.rss?t=week",
    "https://www.reddit.com/r/IndianConsumer/top/.rss?t=month",
]


def news_search_url(lang, q):
    qq = urllib.parse.quote(q + " when:7d")
    if lang == "ta":
        return f"https://news.google.com/rss/search?q={qq}&hl=ta&gl=IN&ceid=IN:ta"
    return f"https://news.google.com/rss/search?q={qq}&hl=en-IN&gl=IN&ceid=IN:en"


def _rss_date(s):
    try:
        return email.utils.parsedate_to_datetime(s).date().isoformat()
    except Exception:
        return None


def parse_trends(text):
    root = ET.fromstring(text)
    out = []
    for it in root.findall("./channel/item"):
        news = []
        for n in it.findall(HT + "news_item"):
            news.append({"title": n.findtext(HT + "news_item_title"), "url": n.findtext(HT + "news_item_url"),
                         "source": n.findtext(HT + "news_item_source")})
        out.append({"title": it.findtext("title"), "traffic": it.findtext(HT + "approx_traffic"),
                    "date": _rss_date(it.findtext("pubDate")), "news": news[:2]})
    return out


def traffic_number(s):
    """'2000+' -> 2000; '10K+' -> 10000."""
    if not s:
        return None
    t = s.replace(",", "").replace("+", "").strip().upper()
    mult = 1
    if t.endswith("K"):
        mult, t = 1000, t[:-1]
    elif t.endswith("M"):
        mult, t = 1000000, t[:-1]
    try:
        return int(float(t) * mult)
    except ValueError:
        return None


def parse_news(text, limit=40):
    root = ET.fromstring(text)
    out = []
    for it in root.findall("./channel/item")[:limit]:
        src = it.find("source")
        out.append({"title": it.findtext("title"), "url": it.findtext("link"), "date": _rss_date(it.findtext("pubDate")),
                    "source": src.text if src is not None else None})
    return out


def parse_reddit(text, limit=25):
    root = ET.fromstring(text)
    out = []
    for e in root.findall(ATOM + "entry")[:limit]:
        link = e.find(ATOM + "link")
        out.append({"title": e.findtext(ATOM + "title"), "url": link.get("href") if link is not None else None,
                    "date": (e.findtext(ATOM + "published") or e.findtext(ATOM + "updated") or "")[:10]})
    return out


def curve_stats(days):
    """days: [(YYYY-MM-DD, views)] in date order. Returns the inputs the timing step needs (03 section C step 1):
    peak, days_since_peak (k), share_of_peak_today (c, last day / peak), day2_share, rise_days, baseline,
    peak_over_baseline, status (rising if the last day is the peak)."""
    if not days:
        return None
    v = [float(x[1]) for x in days]
    pi = max(range(len(v)), key=lambda i: v[i])
    peak = v[pi]
    if peak <= 0:
        return None
    base_win = v[max(0, pi - 30):max(0, pi - 7)]
    baseline = statistics.median(base_win) if base_win else min(v)
    rise = 0
    i = pi - 1
    while i >= 0 and v[i] >= baseline + 0.10 * (peak - baseline) and v[i] < v[i + 1] + 1e-9:
        rise += 1
        i -= 1
    k = len(v) - 1 - pi
    return {"peak_date": days[pi][0], "peak_views": int(peak), "days_since_peak": k,
            "share_of_peak_today": round(v[-1] / peak, 4), "last_date": days[-1][0],
            "day2_share": round(v[pi + 2] / peak, 4) if pi + 2 < len(v) else None,
            "rise_days": rise, "baseline": round(baseline, 1),
            "peak_over_baseline": round(peak / baseline, 2) if baseline > 0 else None,
            "status": "rising" if k == 0 else "past_peak",
            "note": "Wikipedia user views; use status, peak_date, days_since_peak, share_of_peak_today, day2_share, "
                    "rise_days, peak_over_baseline and peak_views (as wiki_peak_views) in candidates.json timing "
                    "(days_since_peak counts from last_date, the day before the run)"}


def wiki_url(lang, title, start, end):
    t = urllib.parse.quote(title.replace(" ", "_"), safe="")
    return (f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/"
            f"{t}/daily/{start}/{end}")


def append_history(path, run_date, trends):
    path = Path(path)
    seen = set()
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
                seen.add((r["date"], r["geo"], r["title"]))
            except Exception:
                continue
    new = 0
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        for geo, items in trends.items():
            for it in items:
                key = (run_date, geo, it["title"])
                if key in seen:
                    continue
                f.write(json.dumps({"date": run_date, "geo": geo, "title": it["title"], "traffic": it["traffic"],
                                    "traffic_n": traffic_number(it["traffic"])}, ensure_ascii=False) + "\n")
                new += 1
    return new


def history_summary(path, run_date, days=14):
    """Our own curve for Trends items: on which of the last 14 days each title was in the feed, and its traffic."""
    path = Path(path)
    if not path.is_file():
        return {}
    d0 = datetime.date.fromisoformat(run_date) - datetime.timedelta(days=days)
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except Exception:
            continue
        if datetime.date.fromisoformat(r["date"]) < d0:
            continue
        k = f'{r["geo"]}|{r["title"]}'
        out.setdefault(k, []).append([r["date"], r.get("traffic_n")])
    return {k: sorted(v) for k, v in out.items()}


SECTIONS = ("trends", "news", "reddit")


def merge_signals(prev, new, fetched):
    """Merge this call's signals into an earlier file of the same run date. Sections fetched now replace the old
    ones (with their status lines); the others are kept; Wikipedia curves add up; logs append."""
    if not isinstance(prev, dict) or prev.get("run_date") != new["run_date"]:
        return new
    out = dict(prev)
    status = {k: v for k, v in (prev.get("status") or {}).items()
              if not any(k.startswith(sec + "_") for sec in fetched) and not (k == "reddit_stopped" and "reddit" in fetched)}
    for sec in SECTIONS:
        if sec in fetched:
            out[sec] = new[sec]
        else:
            out.setdefault(sec, {})
    if "trends" in fetched:
        for k in ("trends_history_new_rows", "trends_history"):
            if k in new:
                out[k] = new[k]
    out["wiki"] = dict(prev.get("wiki") or {})
    out["wiki"].update(new.get("wiki") or {})
    status.update(new.get("status") or {})
    out["status"] = status
    out["contact_set"] = new["contact_set"]
    out["calls"] = new.get("calls", {})
    out["log"] = list(prev.get("log") or []) + list(new.get("log") or [])
    out["merged_calls"] = list(prev.get("merged_calls") or []) + [{"fetched": sorted(fetched), "calls": new.get("calls", {})}]
    return out


def main(argv=None):
    tc.utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out-dir")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--skip", default="")
    ap.add_argument("--news-query", action="append", default=[], help="a Google News search (prefix 'en:' for English)")
    ap.add_argument("--wiki", action="append", default=[], help="lang:Article_title, for example en:Gold_as_an_investment")
    ap.add_argument("--max-news", type=int, default=6)
    tc.add_run_date_arg(ap)
    a = ap.parse_args(argv)
    skip = {s.strip() for s in a.skip.split(",") if s.strip()}
    paths = tc.Paths(date=a.run_date, out_dir=a.out_dir).ensure()
    run_date = paths.date
    F = tc.Fetcher(paths.cache, offline=a.offline)
    sig = {"run_date": run_date, "made_by": "collect_signals.py", "contact_set": bool(os.environ.get("TF_CONTACT")),
           "trends": {}, "news": {}, "reddit": {}, "wiki": {}, "status": {}}
    if "trends" not in skip:
        for geo, url in TRENDS.items():
            r = F.get(url, ttl_hours=3)
            if r["ok"]:
                try:
                    sig["trends"][geo] = parse_trends(r["text"])
                except ET.ParseError:
                    sig["status"][f"trends_{geo}"] = "could not read the feed"
            sig["status"][f"trends_{geo}"] = sig["status"].get(f"trends_{geo}") or (
                ("ok" + (" (cache)" if r.get("from_cache") else "")) if r["ok"] else (r.get("error") or str(r["status"])))
        if sig["trends"]:
            sig["trends_history_new_rows"] = append_history(paths.history, run_date, sig["trends"])
            sig["trends_history"] = history_summary(paths.history, run_date)
    if "news" not in skip:
        jobs = list(NEWS_FEEDS.items())
        qs = [((q.split(":", 1)[0], q.split(":", 1)[1]) if q.startswith(("en:", "ta:")) else ("ta", q)) for q in a.news_query]
        for lang, q in (qs or DEFAULT_NEWS_QUERIES):
            jobs.append((f"search_{lang}:{q}", news_search_url(lang, q)))
        for name, url in jobs[:max(0, min(a.max_news, 15))]:
            r = F.get(url, ttl_hours=3)
            if r["ok"]:
                try:
                    items = parse_news(r["text"])
                    per_day = {}
                    for it in items:
                        if it["date"]:
                            per_day[it["date"]] = per_day.get(it["date"], 0) + 1
                    sig["news"][name] = {"items": items[:15], "n_items": len(items), "per_day": dict(sorted(per_day.items()))}
                except ET.ParseError:
                    sig["status"][f"news_{name}"] = "could not read the feed"
                    continue
            sig["status"][f"news_{name}"] = ("ok" + (" (cache)" if r.get("from_cache") else "")) if r["ok"] else (r.get("error") or str(r["status"]))
    if "reddit" not in skip:
        for url in REDDIT[:4]:
            name = url.split("/r/")[1].split("/")[0]
            r = F.get(url, ttl_hours=6)
            if r["ok"]:
                try:
                    sig["reddit"][name] = parse_reddit(r["text"])
                except ET.ParseError:
                    sig["status"][f"reddit_{name}"] = "could not read the feed"
                    continue
            sig["status"][f"reddit_{name}"] = ("ok" + (" (cache)" if r.get("from_cache") else "")) if r["ok"] else (r.get("error") or str(r["status"]))
            if "www.reddit.com" in F.blocked:
                sig["status"]["reddit_stopped"] = F.blocked["www.reddit.com"]
                break
    if "wiki" not in skip and a.wiki:
        end = datetime.date.fromisoformat(run_date) - datetime.timedelta(days=1)
        start = end - datetime.timedelta(days=45)
        for spec in a.wiki[:40]:
            lang, title = (spec.split(":", 1) if ":" in spec else ("en", spec))
            r = F.get(wiki_url(lang, title, start.strftime("%Y%m%d"), end.strftime("%Y%m%d")), ttl_hours=24)
            if r["ok"]:
                try:
                    js = json.loads(r["text"])
                    days = [(f'{i["timestamp"][:4]}-{i["timestamp"][4:6]}-{i["timestamp"][6:8]}', i["views"]) for i in js.get("items", [])]
                    sig["wiki"][spec] = {"stats": curve_stats(days), "days": days[-21:]}
                except Exception:
                    sig["status"][f"wiki_{spec}"] = "could not read the reply"
                    continue
            sig["status"][f"wiki_{spec}"] = ("ok" + (" (cache)" if r.get("from_cache") else "")) if r["ok"] else (r.get("error") or str(r["status"]))
    sig["calls"] = F.count
    sig["log"] = F.log
    out = paths.run_dir / "signals.json"
    fetched = {sec for sec in SECTIONS if sec not in skip}
    prev = tc.read_json(out)
    merged = prev is not None and isinstance(prev, dict) and prev.get("run_date") == run_date
    sig = merge_signals(prev, sig, fetched)
    tc.write_json(out, sig)
    print(f"wrote {out}" + (f" (merged: kept {', '.join(sorted(set(SECTIONS) - fetched)) or 'nothing'} from the earlier call"
                            ", added this call's sources)" if merged else ""))
    print("status: " + "; ".join(f"{k} {v}" for k, v in sig["status"].items()))
    for geo, items in sig["trends"].items():
        print(f"Trends {geo}: " + "; ".join(f'{i["title"]} ({i["traffic"]})' for i in items[:10]))
    for name, d in sig["news"].items():
        print(f"News {name} ({d['n_items']} items): " + " | ".join((i["title"] or "")[:70] for i in d["items"][:4]))
    for name, posts in sig["reddit"].items():
        print(f"Reddit r/{name}: " + " | ".join((p["title"] or "")[:60] for p in posts[:6]))
    for spec, d in sig["wiki"].items():
        s = d["stats"] or {}
        print(f"Wikipedia {spec}: peak {s.get('peak_views')} on {s.get('peak_date')}, {s.get('days_since_peak')} days ago, "
              f"today {s.get('share_of_peak_today')} of peak, status {s.get('status')}")
    if not sig["contact_set"] and sig["wiki"]:
        print("note: TF_CONTACT is not set; Wikimedia asks for a contact in the User-Agent (a team contact the user sets)")
    print("calls this run: " + ", ".join(f"{h} {n}" for h, n in F.count.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())

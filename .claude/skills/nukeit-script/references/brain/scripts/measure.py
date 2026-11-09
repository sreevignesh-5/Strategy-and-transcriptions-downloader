#!/usr/bin/env python3
"""Measurement kit for the channel-strategy-brain skill. Standard library only (Python 3.8+).

Subcommands (run from the repo root; outputs go where you say, never into raw data folders):

  baseline     Medians, quartiles, tiers, era medians, neighbour outlier ratios, cadence, weekday and hour.
               python3 measure.py baseline META [--ids FILE] [--where col=value] [--snapshot YYYY-MM-DD]
                       [--tz +05:30] [--neighbours 5] [--out per_video.tsv]
               META = yt-dlp JSON (a list, or a dict of id -> record) or a TSV with a header row.

  transcripts  Per-file counts: clean words, words a minute, numbers a minute, first number, questions,
               turn phrases and re-hook interval, longest stretch with no knot, you vs we, sourcing words,
               CTA and sponsor words, words in the first 60 s, unclear share.
               python3 measure.py transcripts DIR [--lang tanglish|english|telugu|hindi] [--phrases FILE.json]
                       [--meta META] [--out counts.tsv]

  corr         Spearman correlation of every transcript count with views (optionally inside one year).
               python3 measure.py corr BASELINE.tsv COUNTS.tsv [--year 2026]

  reposts      Near-duplicate transcripts (word 5-gram Jaccard), so repost groups can be collapsed.
               python3 measure.py reposts DIR [--threshold 0.5]

  starts       The most common first words of lines (to discover a new language's connector bank).
               python3 measure.py starts DIR [--top 40] [--ids-hits FILE --ids-misses FILE]

  sweep        House-rule sweep: em or en dashes and emojis in any text file under PATH (file and line).
               python3 measure.py sweep PATH [PATH ...]

Transcript lines may be "[m:ss] text", "[h:mm:ss] text" or plain text (then positions are % of words).
Lines containing [unclear] are dropped from every count. Numbers marked [?] are counted but reported.
Quartiles use Python's statistics.quantiles default ("exclusive"), which matches the repo's decodes.
"""
import argparse
import csv
import datetime as dt
import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path
# Windows consoles and pipes may not be UTF-8: never crash on the rupee sign or Tamil text.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

# ---------- seed phrase banks (SEEDS: verify against the channel's own transcripts before trusting) ----------
SEEDS = {
    "tanglish": {
        "turn": ["aana", "aanaa", "aanaal", "but", "actually", "inga dhaan", "idhula twist", "innoru vishayam",
                 "seri", "illa", "yen", "yenna", "appo"],
        "question": ["yen", "eppadi", "enna", "yaaru", "evlo", "why", "how", "what"],
        "you": ["neenga", "unga", "ungal", "ungalukku", "ungaloda", "nee", "you", "your"],
        "we": ["namma", "naama", "nammal", "nammoda", "naamellaam", "we", "our", "us"],
        "me": ["naan", "naanum", "naanume", "enakku", "ennoda", "en", "i", "my"],
        "source": ["report", "data", "study", "research", "survey", "according", "padi", "solraanga", "solludhu"],
    },
    "english": {
        "turn": ["but", "however", "actually", "here's the thing", "the twist", "now", "and yet", "instead"],
        "question": ["why", "how", "what", "who", "which"],
        "you": ["you", "your", "you're"],
        "we": ["we", "our", "us", "let's"],
        "me": ["i", "my", "me", "i'm"],
        "source": ["report", "data", "study", "research", "survey", "according", "analysis", "filing"],
    },
    "telugu": {  # Roman-script Telugu (Tenglish). Seed guesses only: confirm with the transcripts and a native speaker.
        "turn": ["kaani", "ayithe", "aithe", "asalu", "ikkade", "but", "actually", "ante"],
        "question": ["enduku", "ela", "emiti", "enti", "evaru", "entha", "why", "how", "what"],
        "you": ["meeru", "mee", "meeku", "miku", "nuvvu", "nee", "neeku", "you", "your"],
        "we": ["manam", "mana", "manaki", "manaku", "memu", "maa", "we", "our"],
        "me": ["nenu", "naa", "naaku", "naku", "i", "my"],
        "source": ["report", "data", "study", "research", "survey", "according", "prakaram", "chebutundi"],
    },
    "hindi": {  # Roman-script Hindi (Hinglish). Seed guesses only.
        "turn": ["lekin", "par", "magar", "asal mein", "but", "actually", "yahi", "toh"],
        "question": ["kyun", "kyon", "kaise", "kya", "kaun", "kitna", "why", "how", "what"],
        "you": ["aap", "aapka", "aapke", "tum", "tumhara", "you", "your"],
        "we": ["hum", "hamara", "hamare", "apna", "we", "our"],
        "me": ["main", "mera", "mujhe", "maine", "i", "my"],
        "source": ["report", "data", "study", "research", "survey", "according", "mutabik", "anusar"],
    },
}
COMMON = {
    "cta": ["comment", "share", "subscribe", "follow", "like", "link", "description", "bell", "save"],
    "sponsor": ["sponsor", "sponsored", "back to the video", "#ad", "use code", "partner", "promo code"],
    "numword": ["lakh", "lakhs", "crore", "crores", "million", "billion", "trillion", "thousand", "hundred",
                "percent", "per cent"],
}

TS = re.compile(r"^\s*\[(\d{1,2}):(\d{2})(?::(\d{2}))?\]\s*(.*)$")
NUM = re.compile(r"(?<![\w])[₹$€£]?\d[\d,.]*%?")
WORD = re.compile(r"[^\s]+")


PUNCT = ".,!?;:\"'()[]{}<>"


def tokens(text):
    """Whitespace tokens with edge punctuation stripped. Works for any script (Python's \\w splits
    Telugu, Tamil and Hindi words at their vowel signs, so it is not used for words)."""
    return [w for w in (x.strip(PUNCT) for x in text.lower().split()) if w]


def phrase_regex(words):
    """A phrase matches only as whole words in any script; a hyphen may follow (Tanglish 'video-va')."""
    words = sorted(set(w.lower() for w in words), key=len, reverse=True)
    return re.compile(r"(?<![^\s\"'(\[-])(" + "|".join(re.escape(w) for w in words) +
                      r")(?=[\s.,!?;:\"')\]-]|$)", re.I)


# ---------- loading ----------
def load_meta(path, where=None, ids=None):
    p = Path(path)
    rows = []
    if p.suffix.lower() == ".json":
        d = json.loads(p.read_text(encoding="utf-8"))
        rows = list(d.values()) if isinstance(d, dict) else list(d)
    else:
        with p.open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
    out = []
    for r in rows:
        if where and any(str(r.get(k, "")) != v for k, v in where.items()):
            continue
        g = lambda *ks: next((r[k] for k in ks if k in r and str(r[k]).strip() not in ("", "NA", "None", "null")),
                             None)
        rid = g("id", "code", "video_id")
        if ids is not None and rid not in ids:
            continue
        views = g("view_count", "views")
        if views is None:
            continue
        out.append({
            "id": rid, "title": g("title", "label") or "",
            "upload_date": str(g("upload_date") or ""),
            "timestamp": int(float(g("timestamp"))) if g("timestamp") else None,
            "duration": float(g("duration", "duration_s", "sec") or 0),
            "views": int(float(views)),
            "likes": int(float(g("like_count", "likes") or 0)),
            "comments": int(float(g("comment_count", "comments") or 0)),
        })
    return out


def read_ids(path):
    return {l.split("\t")[0].strip() for l in Path(path).read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.lower().startswith(("id\t", "rank\t"))}


NOTE = re.compile(r"^\[[^\]]*\]$")  # a line that is only a bracketed note: [music], [merged into previous line]


def parse_transcript(path):
    """Return a list of (seconds or None, text) for every spoken line. Header lines (#) and
    note-only lines such as [music] or [merged into previous line] are skipped; [unclear] lines are kept
    (with their tag) so the unclear share can be measured."""
    lines = []
    for raw in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        if not raw.strip() or raw.lstrip().startswith(("#", "- **", "**")):
            continue  # headings and Markdown metadata bullets (URL, duration) are not speech
        m = TS.match(raw)
        if m:
            a, b, c, text = m.groups()
            sec = int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
        else:
            sec, text = None, raw
        text = text.strip()
        if not text or (NOTE.match(text) and "unclear" not in text.lower()):
            continue
        if sec is None and len(text.split()) > 40:
            # untimed captions often come as one long paragraph: split into sentences so positions work
            lines.extend((None, x.strip()) for x in re.split(r"(?<=[.?!])\s+", text) if x.strip())
        else:
            lines.append((sec, text))
    return lines


# ---------- helpers ----------
def quartiles(v):
    if len(v) < 4:
        return (min(v), st.median(v), max(v))
    q = st.quantiles(v, n=4)  # exclusive method
    return (q[0], q[1], q[2])


def rank(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    if len(a) < 3:
        return None
    ra, rb = rank(a), rank(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den if den else None


def fmt(x):
    if x is None:
        return "n/a"
    if isinstance(x, float) and not x.is_integer():
        return f"{int(x + 0.5):,}" if abs(x) >= 100 else f"{x:,.2f}"
    return f"{int(x):,}"


def tzinfo(s):
    sign = -1 if s.startswith("-") else 1
    h, m = s.lstrip("+-").split(":")
    return dt.timezone(sign * dt.timedelta(hours=int(h), minutes=int(m)))


# ---------- baseline ----------
def cmd_baseline(a):
    ids = read_ids(a.ids) if a.ids else None
    where = dict(w.split("=", 1) for w in (a.where or []))
    rows = load_meta(a.meta, where, ids)
    if not rows:
        sys.exit("No rows matched. Check --ids / --where and the column names.")
    snap = dt.date.fromisoformat(a.snapshot) if a.snapshot else dt.date.today()
    tz = tzinfo(a.tz)
    for r in rows:
        d = r["upload_date"]
        r["date"] = dt.date(int(d[:4]), int(d[4:6]), int(d[6:8])) if len(d) >= 8 else None
        r["age"] = (snap - r["date"]).days if r["date"] else None
        r["like_rate"] = r["likes"] / r["views"] if r["views"] else 0
        r["comment_rate"] = r["comments"] / r["views"] if r["views"] else 0
        r["vpd"] = r["views"] / r["age"] if r["age"] else None
        if r["timestamp"]:
            t = dt.datetime.fromtimestamp(r["timestamp"], tz)
            r["weekday"], r["hour"] = t.strftime("%a"), t.hour
        else:
            r["weekday"], r["hour"] = (r["date"].strftime("%a") if r["date"] else ""), None
    views = sorted(r["views"] for r in rows)
    q1, med, q3 = quartiles(views)
    years = defaultdict(list)
    for r in rows:
        if r["date"]:
            years[r["date"].year].append(r["views"])
    dated = sorted([r for r in rows if r["date"]], key=lambda r: r["date"])
    k = a.neighbours
    for i, r in enumerate(dated):
        nb = [x["views"] for x in dated[max(0, i - k):i] + dated[i + 1:i + 1 + k]]
        r["nb_ratio"] = r["views"] / st.median(nb) if nb else None
    for r in rows:
        r["x_median"] = r["views"] / med
        r["era_multiple"] = r["views"] / st.median(years[r["date"].year]) if r["date"] else None
        r["tier"] = "hit" if r["views"] >= q3 else ("miss" if r["views"] <= q1 else "average")
        r["provisional"] = "yes" if (r["age"] is not None and r["age"] < 30) else ""
        r.setdefault("nb_ratio", None)

    p = print
    p(f"# Baseline ({len(rows)} videos, snapshot {snap}, times in UTC{a.tz})\n")
    p("| Metric | Value |\n|---|---|")
    p(f"| Median views | {fmt(med)} |")
    p(f"| Q1 / Q3 views (tier cut-offs) | {fmt(q1)} / {fmt(q3)} |")
    p(f"| Mean views (do not use as a baseline) | {fmt(st.mean(views))} |")
    p(f"| Min / max views | {fmt(views[0])} / {fmt(views[-1])} |")
    p(f"| Top 2 videos' share of all views | {100 * sum(views[-2:]) / sum(views):.1f}% |")
    p(f"| Median like rate | {100 * st.median(r['like_rate'] for r in rows):.2f}% |")
    p(f"| Median comment rate | {100 * st.median(r['comment_rate'] for r in rows):.3f}% |")
    durs = [r["duration"] for r in rows if r["duration"]]
    if durs:
        p(f"| Median length | {fmt(st.median(durs))} s |")
    young = [r["id"] for r in rows if r["provisional"]]
    p(f"| Provisional (under 30 days old) | {len(young)}: {', '.join(young) or 'none'} |\n")
    p("## Era medians (by upload year)\n\n| Year | n | Median views | Median like rate |\n|---|---|---|---|")
    for y in sorted(years):
        lr = [r["like_rate"] for r in rows if r["date"] and r["date"].year == y]
        p(f"| {y} | {len(years[y])} | {fmt(st.median(years[y]))} | {100 * st.median(lr):.2f}% |")
    if len(dated) > 2:
        gaps = [(b["date"] - x["date"]).days for x, b in zip(dated, dated[1:])]
        p(f"\nCadence: median gap {st.median(gaps)} days between uploads (range {min(gaps)} to {max(gaps)}).")
    for key, label in (("weekday", "Weekday"), ("hour", "Upload hour")):
        groups = defaultdict(list)
        for r in rows:
            if r[key] not in (None, ""):
                groups[r[key]].append(r["views"])
        if groups:
            p(f"\n## {label} (n and median views; gaps inside the noise floor are not proof)\n")
            p(f"| {label} | n | Median views |\n|---|---|---|")
            for g in sorted(groups, key=lambda g: -len(groups[g])):
                p(f"| {g} | {len(groups[g])} | {fmt(st.median(groups[g]))} |")
    nbs = [r["nb_ratio"] for r in rows if r["nb_ratio"]]
    if nbs:
        p("\n## Neighbour outlier ratio (views / median of the " + str(k) +
          " uploads before and after, same set)\n")
        p(f"Middle half of ratios: {quartiles(sorted(nbs))[0]:.2f} to {quartiles(sorted(nbs))[2]:.2f}. "
          "A video above about 2x its neighbours is a true outlier for its time.\n")
        p("| Top outliers | Ratio | Views | Date |\n|---|---|---|---|")
        for r in sorted([r for r in rows if r["nb_ratio"]], key=lambda r: -r["nb_ratio"])[:5]:
            p(f"| {r['id']} {r['title'][:50]} | {r['nb_ratio']:.2f} | {fmt(r['views'])} | {r['date']} |")
    if a.out:
        cols = ["id", "title", "upload_date", "weekday", "hour", "duration", "views", "likes", "comments",
                "like_rate", "comment_rate", "age", "vpd", "x_median", "era_multiple", "nb_ratio", "tier",
                "provisional"]
        with open(a.out, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter="\t")
            w.writerow(cols)
            for r in sorted(rows, key=lambda r: -r["views"]):
                w.writerow([round(r[c], 4) if isinstance(r[c], float) else ("" if r[c] is None else r[c])
                            for c in cols])
        p(f"\nPer-video table written to {a.out}")


# ---------- transcripts ----------
def bank(a):
    b = {k: list(v) for k, v in SEEDS[a.lang].items()}
    b.update({k: list(v) for k, v in COMMON.items()})
    if a.phrases:
        for k, v in json.loads(Path(a.phrases).read_text(encoding="utf-8")).items():
            b[k] = v
    rx = {k: phrase_regex(v) for k, v in b.items() if v}
    # a number word right after a digit ("16,660 crore") is part of that number: do not count it twice
    words = sorted(set(w.lower() for w in b["numword"]), key=len, reverse=True)
    rx["numword"] = re.compile(r"(?<![\d,.])(?<![\d,.] )(" + "|".join(re.escape(w) for w in words) + r")(?![\w])", re.I)
    return rx


def count_file(path, rx, dur=None):
    lines = parse_transcript(path)
    total = len(lines)
    unclear = sum(1 for _, t in lines if "[unclear]" in t.lower())
    uncertain = sum(t.count("[?]") for _, t in lines)
    clean = [(s, re.sub(r"\[\?\]", "", t)) for s, t in lines if "[unclear]" not in t.lower()
             and "[song lyrics" not in t.lower()]
    timed = all(s is not None for s, _ in clean) and clean
    words = [len(WORD.findall(t)) for _, t in clean]
    nw = sum(words)
    if not dur:
        dur = (clean[-1][0] + 5) if timed else None
    mins = dur / 60 if dur else None
    # position of each line: seconds if timed, else % of words
    pos, acc = [], 0
    for (s, _), w in zip(clean, words):
        pos.append(s if timed else 100 * acc / max(nw, 1))
        acc += w
    c = Counter()
    knots, turns, firstnum = [], [], None
    for (s, t), p_ in zip(clean, pos):
        low = t.lower()
        n = len(NUM.findall(t)) + len(rx["numword"].findall(low))
        c["numbers"] += n
        if n and firstnum is None:
            firstnum = p_
        q = t.count("?")
        c["question_marks"] += q
        hit_turn = len(rx["turn"].findall(low))
        c["turn_phrases"] += hit_turn
        c["question_words"] += len(rx["question"].findall(low))
        for k in ("you", "we", "me", "source", "cta", "sponsor"):
            c[k] += len(rx[k].findall(low))
        if hit_turn:
            turns.append(p_)
        if q or hit_turn:
            knots.append(p_)
        if timed and s < 60:
            c["words_first_60s"] += len(WORD.findall(t))
    gap = lambda xs: st.median([b - a for a, b in zip(xs, xs[1:])]) if len(xs) > 2 else None
    end = dur if timed else 100
    longest = max([b - a for a, b in zip([0] + knots, knots + [end])]) if knots else end
    r = {
        "file": Path(path).stem, "lines": total, "unclear_pct": round(100 * unclear / max(total, 1), 1),
        "uncertain_marks": uncertain, "clean_words": nw, "duration_s": dur,
        "wpm": round(nw / mins, 1) if mins else "",
        "numbers": c["numbers"], "numbers_per_min": round(c["numbers"] / mins, 2) if mins else "",
        "first_number_at": round(firstnum, 1) if firstnum is not None else "",
        "question_marks": c["question_marks"], "question_words": c["question_words"],
        "turn_phrases": c["turn_phrases"], "rehook_interval": round(gap(turns), 1) if gap(turns) else "",
        "longest_no_knot": round(longest, 1),
        "you": c["you"], "we": c["we"], "you_we_ratio": round(c["you"] / c["we"], 2) if c["we"] else "",
        "me": c["me"], "source_words": c["source"], "cta_words": c["cta"], "sponsor_words": c["sponsor"],
        "words_first_60s": c["words_first_60s"] if timed else "",
        "position_unit": "seconds" if timed else "percent",
    }
    return r


def cmd_transcripts(a):
    rx = bank(a)
    durs = {}
    if a.meta:
        for r in load_meta(a.meta):
            durs[r["id"]] = r["duration"] or None
    files = sorted(Path(a.dir).glob("*.txt")) + sorted(Path(a.dir).glob("*.md"))
    if not files:
        sys.exit("No .txt or .md files in " + a.dir)
    rows = [count_file(f, rx, durs.get(f.stem)) for f in files]
    cols = list(rows[0].keys())
    out = open(a.out, "w", encoding="utf-8", newline="") if a.out else sys.stdout
    w = csv.writer(out, delimiter="\t")
    w.writerow(cols)
    for r in rows:
        w.writerow([r[c] for c in cols])
    if a.out:
        out.close()
        num = lambda k: [r[k] for r in rows if isinstance(r[k], (int, float))]
        print(f"{len(rows)} files counted, written to {a.out}")
        for k in ("clean_words", "wpm", "numbers_per_min", "first_number_at", "rehook_interval",
                  "longest_no_knot", "unclear_pct", "words_first_60s"):
            v = num(k)
            if v:
                print(f"  median {k}: {st.median(v):,.1f}")
        bad = [r["file"] for r in rows if r["unclear_pct"] > 15]
        if bad:
            print(f"  files over 15% unclear (do not decode their unclear middles): {', '.join(bad)}")


# ---------- corr ----------
def cmd_corr(a):
    base = {r["id"]: r for r in csv.DictReader(open(a.baseline, encoding="utf-8"), delimiter="\t")}
    cnt = list(csv.DictReader(open(a.counts, encoding="utf-8"), delimiter="\t"))
    joined = [(base[c["file"]], c) for c in cnt if c["file"] in base]
    if a.year:
        joined = [(b, c) for b, c in joined if b["upload_date"].startswith(str(a.year))]
    print(f"Spearman vs views, n = {len(joined)}{' (year ' + str(a.year) + ')' if a.year else ''}. "
          "Under n = 20, or |rho| under 0.3, treat as direction only (grade C).\n")
    print("| Count | rho |\n|---|---|")
    for k in cnt[0].keys():
        if k in ("file", "position_unit"):
            continue
        pairs = [(float(c[k]), float(b["views"])) for b, c in joined if c[k] not in ("", None)]
        if len(pairs) >= 5:
            rho = spearman([x for x, _ in pairs], [y for _, y in pairs])
            if rho is not None:
                print(f"| {k} | {rho:+.2f} |")


# ---------- reposts ----------
def shingles(text, n=5):
    w = tokens(text)
    return {" ".join(w[i:i + n]) for i in range(max(len(w) - n + 1, 0))}


def cmd_reposts(a):
    files = sorted(Path(a.dir).glob("*.txt"))
    sh = {f.stem: shingles(" ".join(t for _, t in parse_transcript(f) if "[unclear]" not in t)) for f in files}
    keys = list(sh)
    found = 0
    for i, x in enumerate(keys):
        for y in keys[i + 1:]:
            if sh[x] and sh[y]:
                j = len(sh[x] & sh[y]) / len(sh[x] | sh[y])
                if j >= a.threshold:
                    print(f"{x}\t{y}\tjaccard={j:.2f}")
                    found += 1
    print(f"{found} near-duplicate pairs at threshold {a.threshold}. Collapse each group to its best version "
          "before counting.", file=sys.stderr)


# ---------- starts ----------
def cmd_starts(a):
    def starts(paths):
        c, cover = Counter(), defaultdict(set)
        for f in paths:
            for _, t in parse_transcript(f):
                if "[unclear]" in t.lower():
                    continue
                w = tokens(t)
                for g in (w[:1], w[:2]):
                    if g:
                        key = " ".join(g)
                        c[key] += 1
                        cover[key].add(f.stem)
        return c, cover
    files = sorted(Path(a.dir).glob("*.txt"))
    c, cover = starts(files)
    print(f"Most common line starts across {len(files)} files (count, files covered). "
          "Turn words and connectors show up here; confirm meaning before adding to the bank.\n")
    for k, n in c.most_common(a.top):
        print(f"{n:5d}  {len(cover[k]):3d} files  {k}")
    if a.ids_hits and a.ids_misses:
        hits, misses = read_ids(a.ids_hits), read_ids(a.ids_misses)
        ch, _ = starts([f for f in files if f.stem in hits])
        cm, _ = starts([f for f in files if f.stem in misses])
        print("\nStarts used more in hits than misses (per file):")
        nh, nm = max(len(hits), 1), max(len(misses), 1)
        diff = sorted(set(ch) | set(cm), key=lambda k: -(ch[k] / nh - cm[k] / nm))
        for k in diff[:20]:
            print(f"  {k}: hits {ch[k] / nh:.1f} per file vs misses {cm[k] / nm:.1f}")


# ---------- sweep ----------
DASHES = re.compile("[\u2012\u2013\u2014\u2015]")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50]")


def cmd_sweep(a):
    hits = 0
    for root in a.paths:
        root = Path(root)
        files = [root] if root.is_file() else [f for f in root.rglob("*") if f.is_file()]
        for f in sorted(files):
            if f.suffix.lower() not in (".md", ".html", ".htm", ".txt", ".json", ".jsonl", ".py", ".tsv", ".csv"):
                continue
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                for kind, rx in (("DASH", DASHES), ("EMOJI", EMOJI)):
                    if rx.search(line):
                        hits += 1
                        print(f"{kind}\t{f}:{i}\t{line.strip()[:90]}")
    print(f"{hits} hits. Emojis are allowed only inside a title that copies the channel's own template.",
          file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("baseline")
    b.add_argument("meta")
    b.add_argument("--ids")
    b.add_argument("--where", action="append")
    b.add_argument("--snapshot")
    b.add_argument("--tz", default="+05:30")
    b.add_argument("--neighbours", type=int, default=5)
    b.add_argument("--out")
    t = sp.add_parser("transcripts")
    t.add_argument("dir")
    t.add_argument("--lang", default="tanglish", choices=sorted(SEEDS))
    t.add_argument("--phrases")
    t.add_argument("--meta")
    t.add_argument("--out")
    c = sp.add_parser("corr")
    c.add_argument("baseline")
    c.add_argument("counts")
    c.add_argument("--year", type=int)
    r = sp.add_parser("reposts")
    r.add_argument("dir")
    r.add_argument("--threshold", type=float, default=0.5)
    s = sp.add_parser("starts")
    s.add_argument("dir")
    s.add_argument("--top", type=int, default=40)
    s.add_argument("--ids-hits")
    s.add_argument("--ids-misses")
    w = sp.add_parser("sweep")
    w.add_argument("paths", nargs="+")
    a = ap.parse_args()
    {"baseline": cmd_baseline, "transcripts": cmd_transcripts, "corr": cmd_corr,
     "reposts": cmd_reposts, "starts": cmd_starts, "sweep": cmd_sweep}[a.cmd](a)


if __name__ == "__main__":
    main()

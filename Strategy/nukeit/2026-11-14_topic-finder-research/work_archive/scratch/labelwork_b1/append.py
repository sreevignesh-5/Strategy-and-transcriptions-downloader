import csv, os, sys

BASE = "<work folder>/model"
OUT = BASE + "/labels/labels_batch_1.csv"
BATCH = BASE + "/blind/batch_1.csv"
HEADER = ["item_id"] + [f"D{i}" for i in range(1, 13)] + [
    "pillar", "route", "vein", "tips_or_warning_list", "forecast",
    "policy_or_politics_debate", "news_peg", "pity_or_sadness",
    "fits_in_60_seconds", "unclear", "note"]
PILLARS = {"P1", "P2", "P3", "P4", "none"}
ROUTES = {"R1", "R2", "R3", "none"}
VEINS = {"fmcg_food_retail", "rise_fall", "autos", "local_business_earnings",
         "tech_startups", "x_vs_y", "money_systems", "politics_policy",
         "history_geopolitics", "cinema_celebrity", "sports", "crime_scam", "other"}


def validate(row):
    errs = []
    if len(row) != len(HEADER):
        return [f"wrong column count {len(row)}"]
    for i in range(1, 13):
        if row[i] not in {"0", "1", "2", "3"}:
            errs.append(f"D{i}={row[i]}")
    if row[13] not in PILLARS: errs.append(f"pillar={row[13]}")
    if row[14] not in ROUTES: errs.append(f"route={row[14]}")
    if row[15] not in VEINS: errs.append(f"vein={row[15]}")
    for j in range(16, 23):
        if row[j] not in {"0", "1"}:
            errs.append(f"{HEADER[j]}={row[j]}")
    n = len(row[23].split())
    if not row[23].strip() or '"' in row[23]:
        errs.append("bad note")
    elif n < 4 or n > 11:
        errs.append(f"note words={n}")
    return errs


def main(chunk_path):
    batch_ids = []
    with open(BATCH, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            batch_ids.append(r["item_id"])
    done = set()
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                done.add(r["item_id"])
    rows = []
    with open(chunk_path, encoding="utf-8", newline="") as f:
        for r in csv.reader(f):
            if not r or not r[0].strip():
                continue
            rows.append([c.strip() for c in r])
    bad = False
    for r in rows:
        e = validate(r)
        if r[0] not in batch_ids:
            e.append("id not in batch")
        if e:
            bad = True
            print(r[0], e)
    if bad:
        print("NOT APPENDED")
        sys.exit(1)
    new = [r for r in rows if r[0] not in done]
    write_header = not os.path.exists(OUT)
    with open(OUT, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        if write_header:
            w.writerow(HEADER)
        for r in new:
            w.writerow(r)
    # normalise file so note column is always quoted
    with open(OUT, encoding="utf-8", newline="") as f:
        allrows = list(csv.reader(f))
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(",".join(HEADER) + "\r\n")
        seen = set()
        for r in allrows[1:]:
            if r[0] in seen:
                continue
            seen.add(r[0])
            f.write(",".join(r[:23]) + ',"' + (r[23] if len(r) > 23 else "") + '"\r\n')
    print(f"appended {len(new)} (skipped {len(rows)-len(new)} already done); total now {len(seen)} of {len(batch_ids)}")


if __name__ == "__main__":
    main(sys.argv[1])

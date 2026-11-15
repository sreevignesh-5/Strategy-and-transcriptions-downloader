import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/youtube_supply.py"
patch(F, """def outlier_check(S, vid, run_date):
    \"\"\"Step 5 outlier proof for one video: its views against the median of its channel's nearby long uploads.
    2 requests (the video, then the channel's last 60 uploads), both from the same daily cap. yt-dlp only.\"\"\"
    if S.offline or not tc.ytdlp_available():
        return {"video_id": vid, "ok": False, "why": "needs yt-dlp and the network (not offline)"}
    out = {"video_id": vid, "url": "https://www.youtube.com/watch?v=" + vid}""",
"""def _outlier_cache_file(S, vid):
    return S.cache.parent / "yt_outlier" / (re.sub(r"[^A-Za-z0-9_-]", "_", vid) + ".json")


def outlier_check(S, vid, run_date):
    \"\"\"Step 5 outlier proof for one video: its views against the median of its channel's nearby long uploads.
    2 requests (the video, then the channel's last 60 uploads), both from the same daily cap. yt-dlp only.
    Cached for 24 hours by video id (offline: any age), like the searches.\"\"\"
    cf = _outlier_cache_file(S, vid)
    if cf.is_file():
        try:
            c = json.loads(cf.read_text(encoding="utf-8"))
            if (time.time() - c["t"]) / 3600 <= 24 or S.offline:
                return _outlier_age(dict(c["result"], from_cache=True), run_date)
        except (ValueError, KeyError, TypeError):
            pass
    if S.offline or not tc.ytdlp_available():
        return {"video_id": vid, "ok": False, "why": "needs yt-dlp and the network (not offline), and no cached result"}
    out = _outlier_fetch(S, vid)
    if out.get("ok"):
        cf.parent.mkdir(parents=True, exist_ok=True)
        cf.write_text(json.dumps({"t": time.time(), "result": out}, ensure_ascii=False), encoding="utf-8")
    return _outlier_age(out, run_date)


def _outlier_age(out, run_date):
    if out.get("ok") and out.get("date"):
        age = (tc.parse_date(run_date) - tc.parse_date(out["date"])).days
        out["age_days"] = age
        out["counts"] = out["multiple"] >= tm.RULES["outlier_min_multiple"] and 0 <= age <= tm.RULES["outlier_max_age_days"]
    return out


def _outlier_fetch(S, vid):
    out = {"video_id": vid, "url": "https://www.youtube.com/watch?v=" + vid}""", "outlier cache head")
patch(F, """    if S.blocked and not out.get("ok"):
        return dict(out, ok=False, why=S.blocked)
    if out.get("ok") and out.get("date"):
        age = (tc.parse_date(run_date) - tc.parse_date(out["date"])).days
        out["age_days"] = age
        out["counts"] = out["multiple"] >= tm.RULES["outlier_min_multiple"] and 0 <= age <= tm.RULES["outlier_max_age_days"]
    out["checked_on"] = tc.today_str()
    return out""", """    if S.blocked and not out.get("ok"):
        return dict(out, ok=False, why=S.blocked)
    out["checked_on"] = tc.today_str()
    return out""", "outlier tail")
patch(F, """Options: --out-dir DIR, --max-requests N (default 12 a day, the 05 cap), --offline (cache only), --run-date YYYY-MM-DD""",
"""Options: --out-dir DIR, --max-requests N (default 12 a day, the 05 cap), --offline (cache only), --run-date YYYY-MM-DD
Outlier results are cached for 24 hours by video id, like the searches.""", "doc")

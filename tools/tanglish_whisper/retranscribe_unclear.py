"""Step 4b (optional): re-transcribe only the [unclear] stretches, in the language actually spoken.

Why: the main pass forces Tamil (needed for Tanglish). When a speaker talks English for a while, Whisper forced
to Tamil sometimes invents formal Tamil. For each [unclear] stretch this script detects the spoken language on
that clip (English or Tamil) and transcribes the clip again in that language.

Run with the main environment, from the repo root:
  .venv/Scripts/python tools/tanglish_whisper/retranscribe_unclear.py <vocals_dir> <raw_dir> <tanglish_dir> <out_dir>

Writes <out_dir>/<id>.json: windows with start, end, the Tanglish line numbers they cover, detected language,
its probability, and the new text. A later merge step (Claude) uses English text as-is and converts new Tamil
text to Tanglish, keeping [unclear] where the new text is no better.
Only files whose Tanglish has the same number of lines as the raw file are processed (finished conversions).
"""
import json
import os
import sys
import time
from pathlib import Path

_nv = Path(sys.prefix) / "Lib" / "site-packages" / "nvidia"
for sub in ("cublas", "cudnn"):
    d = _nv / sub / "bin"
    if d.is_dir():
        os.add_dll_directory(str(d))
        os.environ["PATH"] = str(d) + os.pathsep + os.environ["PATH"]

from faster_whisper import WhisperModel, decode_audio  # noqa: E402

SR = 16000
MAX_WIN = 25.0
OPTS = dict(beam_size=5, condition_on_previous_text=False, temperature=[0.0, 0.2, 0.4, 0.6],
            compression_ratio_threshold=2.8, log_prob_threshold=-1.0, no_speech_threshold=None, vad_filter=False)


def lines_of(p):
    return [l for l in p.read_text(encoding="utf-8-sig").splitlines() if l.strip()]


def windows(segments, tang):
    """Group consecutive [unclear] lines into clips of at most MAX_WIN seconds."""
    wins, cur = [], None
    for i, (seg, line) in enumerate(zip(segments, tang)):
        if "[unclear]" not in line:
            cur = None
            continue
        s, e = seg["start"], seg["end"]
        if cur and s - cur["end"] < 1.0 and e - cur["start"] <= MAX_WIN:
            cur["end"], cur["lines"] = e, cur["lines"] + [i + 1]
        else:
            cur = {"start": s, "end": e, "lines": [i + 1]}
            wins.append(cur)
    return wins


def main(vocals, raw, tang_dir, out):
    out.mkdir(parents=True, exist_ok=True)
    model = WhisperModel("large-v3", device="cuda", compute_type="float16")
    for tp in sorted(tang_dir.glob("*.txt")):
        vid = tp.stem
        rj, wav, oj = raw / f"{vid}.json", vocals / f"{vid}.wav", out / f"{vid}.json"
        if oj.exists() or not rj.exists() or not wav.exists():
            continue
        segs = json.loads(rj.read_text(encoding="utf-8"))["segments"]
        tang = lines_of(tp)
        if len(tang) != len(segs):
            print(f"{vid}: skipped (conversion not finished: {len(tang)} vs {len(segs)} lines)", flush=True)
            continue
        t0 = time.time()
        audio = decode_audio(str(wav), sampling_rate=SR)
        res = []
        for w in windows(segs, tang):
            clip = audio[int(max(0, w["start"] - 0.2) * SR):int((w["end"] + 0.2) * SR)]
            if len(clip) < SR * 0.5:
                continue
            lang, prob, allp = model.detect_language(clip)
            p = dict(allp)
            use = "en" if p.get("en", 0) > p.get("ta", 0) else "ta"
            segs2, _ = model.transcribe(clip, language=use, **OPTS)
            text = " ".join(s.text.strip() for s in segs2).strip()
            res.append({**w, "start": round(w["start"], 2), "end": round(w["end"], 2), "detected": lang,
                        "p_en": round(p.get("en", 0), 3), "p_ta": round(p.get("ta", 0), 3), "used": use, "text": text})
        oj.write_text(json.dumps({"id": vid, "windows": res}, ensure_ascii=False, indent=1), encoding="utf-8")
        en = sum(1 for r in res if r["used"] == "en")
        print(f"{vid}: {len(res)} unclear windows re-done ({en} English, {len(res) - en} Tamil) in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]))

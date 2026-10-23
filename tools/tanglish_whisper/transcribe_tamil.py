"""Step 3: Whisper large-v3 (GPU) transcription of Tamil / Tanglish speech, with loop repair.

Run with the main environment:
  .venv/Scripts/python tools/tanglish_whisper/transcribe_tamil.py <vocals_dir> <videos.tsv> <raw_dir>

videos.tsv rows: id <TAB> duration_seconds <TAB> title
No prompt/hotwords are used: an English prompt makes Whisper translate the Tamil into English.
Writes <raw_dir>/<id>.json (segments) and <raw_dir>/<id>.txt ([m:ss] lines, Tamil script + English words).
NOT RECOMMENDED for Tamil (tested 23 Oct 2026): batched mode (WHISPER_BATCH=4) was 2-3.5x faster but lost words
(30 s chunks: 37-50% fewer words; 12 s chunks: 9% fewer, 6x more loop repairs). Keep the default 0 (normal mode).
WHISPER_COMPUTE=int8_float16 uses about half the GPU memory (lets 2 copies run at once on a 6 GB card).
Batched mode: set WHISPER_BATCH=N to transcribe N speech chunks at once on the GPU
(faster, same model and settings; loop repair and gap fill still run). Default 0 = one at a time.
WHISPER_CHUNK (default 12 s) keeps each batched chunk short: 30 s chunks of fast Tamil speech hit Whisper's
output-length limit and lost about 40% of the words in testing (23 Oct 2026). Use batch 4 on a 6 GB card.
"""
import json
import os
import sys
import time
import zlib
from pathlib import Path

# GPU libraries installed via pip (nvidia-cublas-cu12, nvidia-cudnn-cu12) live inside the venv.
_nv = Path(sys.prefix) / "Lib" / "site-packages" / "nvidia"
for sub in ("cublas", "cudnn"):
    d = _nv / sub / "bin"
    if d.is_dir():
        os.add_dll_directory(str(d))
        os.environ["PATH"] = str(d) + os.pathsep + os.environ["PATH"]

from faster_whisper import BatchedInferencePipeline, WhisperModel, decode_audio  # noqa: E402
from faster_whisper.vad import VadOptions, get_speech_timestamps  # noqa: E402

SR = 16000
VAD = dict(min_silence_duration_ms=500, speech_pad_ms=300)
BASE = dict(language="ta", beam_size=5, condition_on_previous_text=False,
            # Tamil script compresses more than English: normal Tamil text scores 1.8-2.5 and a
            # repetition loop about 4.5, so Whisper's English-tuned default (2.4) misfires.
            temperature=[0.0, 0.2, 0.4, 0.6, 0.8], compression_ratio_threshold=2.8,
            # No "silence" skipping: VAD already removes silence, and on voice-only Tamil audio
            # Whisper's no-speech check threw away real speech (a 34 s explanation in testing).
            log_prob_threshold=-1.0, no_speech_threshold=None)
MIN_GAP = 2.0  # seconds of detected speech with no transcript that triggers a re-transcription


def looped(text):
    """True if the text shows Whisper's repetition failure."""
    w = text.split()
    if len(w) >= 4:
        for n in (1, 2, 3):
            for i in range(len(w) - n * 4 + 1):
                chunk = w[i:i + n]
                if all(w[i + k * n:i + (k + 1) * n] == chunk for k in range(4)):
                    return True
    b = text.encode("utf-8")
    return len(b) > 120 and len(b) / len(zlib.compress(b)) > 3.0


def collapse(text):
    """Last resort: squash immediate repeats of 1-3 word chunks."""
    w = text.split()
    out = []
    for tok in w:
        out.append(tok)
        for n in (1, 2, 3):
            while len(out) >= 2 * n and out[-n:] == out[-2 * n:-n]:
                del out[-n:]
    return " ".join(out)


def transcribe_clip(model, audio, start, end, temps=(0.2, 0.4, 0.6, 0.8)):
    """Re-transcribe a span in ~12 s pieces; used to repair loops and fill dropped speech."""
    pieces, t = [], start
    while t < end - 0.3:
        a, b = max(0.0, t - 0.3), min(end + 0.3, t + 12.0)
        clip = audio[int(a * SR):int(b * SR)]
        segs, _ = model.transcribe(clip, **{**BASE, "temperature": list(temps)}, vad_filter=False)
        txt = " ".join(s.text.strip() for s in segs).strip()
        if looped(txt):
            txt = collapse(txt) + " [unclear]"
        if txt:
            pieces.append(txt)
        t += 12.0
    return " ".join(pieces).strip()


def uncovered_speech(audio, segments):
    """Spans the VAD hears as speech that no transcript segment covers (>= MIN_GAP seconds)."""
    speech = [(x["start"] / SR, x["end"] / SR) for x in get_speech_timestamps(audio, VadOptions(**VAD))]
    covered = sorted((s["start"], s["end"]) for s in segments)
    gaps = []
    for a, b in speech:
        cur = a
        for c, d in covered:
            if d <= cur or c >= b:
                continue
            if c - cur >= MIN_GAP:
                gaps.append((cur, c))
            cur = max(cur, d)
        if b - cur >= MIN_GAP:
            gaps.append((cur, b))
    total = sum(b - a for a, b in speech)
    return gaps, total


def main(vocals_dir, tsv, raw_dir):
    raw_dir.mkdir(parents=True, exist_ok=True)
    rows = [l.split("\t", 2) for l in tsv.read_text(encoding="utf-8").splitlines() if l.strip()]
    try:
        model = WhisperModel("large-v3", device="cuda", compute_type=os.environ.get("WHISPER_COMPUTE", "float16"))
    except Exception as e:  # no NVIDIA GPU: works, but roughly 10x slower
        print(f"GPU not available ({e}); using CPU", flush=True)
        model = WhisperModel("large-v3", device="cpu", compute_type="int8")
    batch = int(os.environ.get("WHISPER_BATCH", "0") or 0)
    batched = BatchedInferencePipeline(model=model) if batch > 0 else None
    if batched:
        print(f"Batched mode: {batch} chunks at a time", flush=True)
    for vid, _dur, title in rows:
        wav = vocals_dir / f"{vid}.wav"
        out_json = raw_dir / f"{vid}.json"
        if out_json.exists() or not wav.exists():
            continue
        t0 = time.time()
        audio = decode_audio(str(wav), sampling_rate=SR)
        if batched:
            segs, info = batched.transcribe(audio, **BASE, vad_filter=True, vad_parameters=VAD, batch_size=batch,
                                            chunk_length=int(os.environ.get("WHISPER_CHUNK", "12")))
        else:
            segs, info = model.transcribe(audio, **BASE, vad_filter=True, vad_parameters=VAD)
        segments, repaired = [], 0
        for s in segs:
            text = s.text.strip()
            if looped(text):
                text = transcribe_clip(model, audio, s.start, s.end)
                repaired += 1
            if text:
                segments.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": text})
        # Coverage check: re-transcribe any detected speech that produced no text.
        gaps, speech_sec = uncovered_speech(audio, segments)
        for a, b in gaps:
            text = transcribe_clip(model, audio, a, b, temps=(0.0, 0.2, 0.4, 0.6))
            if text:
                segments.append({"start": round(a, 2), "end": round(b, 2), "text": text, "gap_fill": True})
        segments.sort(key=lambda x: x["start"])
        missed = sum(b - a for a, b in uncovered_speech(audio, segments)[0])
        out_json.write_text(json.dumps({"id": vid, "title": title, "language": info.language,
                                        "language_probability": round(info.language_probability, 3),
                                        "repaired_segments": repaired, "gap_fills": len(gaps),
                                        "speech_seconds": round(speech_sec), "uncovered_seconds": round(missed),
                                        "segments": segments}, ensure_ascii=False, indent=1), encoding="utf-8")
        (raw_dir / f"{vid}.txt").write_text(
            "\n".join(f"[{int(x['start'] // 60)}:{int(x['start'] % 60):02d}] {x['text']}" for x in segments),
            encoding="utf-8")
        print(f"{vid}: {info.duration / 60:.1f} min in {time.time() - t0:.0f}s, {len(segments)} segments, "
              f"{repaired} loops repaired, {len(gaps)} gaps filled, {missed:.0f}s speech still uncovered "
              f"of {speech_sec:.0f}s, lang={info.language}", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))

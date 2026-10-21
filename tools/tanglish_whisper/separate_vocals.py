"""Step 2: strip background music with Demucs (htdemucs) so Whisper hears only the voice.

Run with the Demucs environment:  .venv-demucs/Scripts/python tools/tanglish_whisper/separate_vocals.py <audio_dir> <vocals_dir>
Audio is decoded with ffmpeg (not torchaudio) to avoid torchaudio I/O version issues.
"""
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from demucs.apply import apply_model
from demucs.pretrained import get_model

SR = 44100


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).T.copy()


def main(src, dst):
    dst.mkdir(parents=True, exist_ok=True)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = get_model("htdemucs").to(device).eval()
    vi = model.sources.index("vocals")
    for f in sorted(src.glob("*.m4a")) + sorted(src.glob("*.webm")) + sorted(src.glob("*.mp3")):
        out = dst / f"{f.stem}.wav"
        if out.exists():
            continue
        t = time.time()
        wav = torch.from_numpy(load(f))
        ref = wav.mean(0)
        mean, std = ref.mean(), ref.std() + 1e-8
        with torch.no_grad():
            sources = apply_model(model, ((wav - mean) / std)[None], device=device,
                                  split=True, overlap=0.25, progress=False)[0]
        vocals = (sources[vi] * std + mean).mean(0).cpu().numpy()  # mono
        peak = float(np.abs(vocals).max()) or 1.0
        sf.write(out, vocals / peak * 0.9, SR, subtype="PCM_16")
        print(f"{f.stem}: {wav.shape[1] / SR / 60:.1f} min separated in {time.time() - t:.0f}s on {device}", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))

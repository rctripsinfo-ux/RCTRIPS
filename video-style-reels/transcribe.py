#!/usr/bin/env python3
"""Print word-level timestamps for a clip: `start end word` per line."""
import subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

path = sys.argv[1]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(raw, np.float32)
model = WhisperModel(sys.argv[2] if len(sys.argv) > 2 else "small", device="cpu", compute_type="int8")
segs, _ = model.transcribe(audio, word_timestamps=True)
for s in segs:
    for w in s.words:
        print(f"{w.start:.2f} {w.end:.2f} {w.word.strip()}")

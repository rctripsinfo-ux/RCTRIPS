"""Looks for a music track inside finished videos by comparing the real sound (not file names): python3 tools/audio_find.py track out.csv video ...
score = height of the best match above the noise (sigma); > 12 is a clear match, < 8 is nothing."""
import csv, subprocess, sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
SR = 8000
def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-af", "highpass=f=60", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def white(x, n): F = np.fft.rfft(x, n); m = np.abs(F); k = 257; s = np.convolve(m, np.ones(k) / k, "same"); return F / (s + 1e-6)
T = load(sys.argv[1])
def one(f):
    try: a = load(f)
    except Exception as e: return [f, "error", ""]
    if len(a) < SR: return [f, "no sound", ""]
    a = a[:SR * 90]; n = 1 << int(np.ceil(np.log2(len(a) + len(T)))); c = np.fft.irfft(white(a, n) * np.conj(white(T, n)), n); i = int(np.argmax(c)); s = (c[i] - c.mean()) / c.std(); return [f, round(float(s), 1), round((i if i < n / 2 else i - n) / SR, 2)]
with ThreadPoolExecutor(4) as e: R = list(e.map(one, sys.argv[3:]))
csv.writer(open(sys.argv[2], "w")).writerows([["video", "match_sigma", "offset_s"]] + R)
for r in R: print(*r)

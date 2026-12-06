# Sprite-sheet animation test (owner 6 Dec: the character must stay whole, no broken limbs):
# Codex draws N frames of one action in ONE image (same character, same scale) -> split -> align on the feet -> play at 10-12 fps with soft in-betweens.
import subprocess, numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
D = "sprites"; W, H, FPS = 1920, 1080, 30; FLOOR = 980
def split(name, n):
    im = Image.open(f"{D}/{name}.png").convert("RGB"); a = np.asarray(im).astype(int)
    fg = a.min(-1) < 235; fg = ndimage.binary_closing(fg, iterations=4); fg = ndimage.binary_fill_holes(fg)
    lab, k = ndimage.label(fg); sl = ndimage.find_objects(lab); sz = ndimage.sum(fg, lab, range(1, k + 1))
    big = sorted([i for i in range(k) if sz[i] > fg.sum() / (n * 4)], key=lambda i: sl[i][1].start)[:n]
    out = []
    for i in big:
        ys, xs = sl[i]; crop = np.array(im.crop((xs.start, ys.start, xs.stop, ys.stop)).convert("RGBA"))
        m = (lab[ys, xs] == i + 1); white = (crop[..., :3].min(-1) > 238)
        # transparent = outside the figure, or white connected to the border
        wl, _ = ndimage.label(white); edge = set(np.unique(np.r_[wl[0], wl[-1], wl[:, 0], wl[:, -1]])) - {0}
        crop[..., 3] = np.where(m & ~np.isin(wl, list(edge)), 255, 0); out.append(Image.fromarray(crop))
    return out
def norm(frames, height):  # same scale for the whole set: tallest standing frame -> height px
    s = height / max(f.height for f in frames); return [f.resize((int(f.width * s), int(f.height * s)), Image.LANCZOS) for f in frames]
walk = norm(split("walk8", 8), 760); squat = norm(split("squat6", 6), 780); wave = norm(split("wave6", 6), 780)
def eio(p): p = min(1, max(0, p)); return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2
def blend(a, b, p):  # soft in-between of two frames on one canvas, feet aligned
    w = max(a.width, b.width); h = max(a.height, b.height); ca = Image.new("RGBA", (w, h)); cb = Image.new("RGBA", (w, h))
    ca.alpha_composite(a, ((w - a.width) // 2, h - a.height)); cb.alpha_composite(b, ((w - b.width) // 2, h - b.height)); return Image.blend(ca, cb, p)
def play(frames, t, fps, loop=True):
    f = t * fps; i = int(f); p = f - i; n = len(frames)
    if loop: return blend(frames[i % n], frames[(i + 1) % n], 0)
    i = min(i, n - 1); j = min(i + 1, n - 1); return blend(frames[i], frames[j], 0)
def frame(t):
    c = Image.new("RGBA", (W, H), (221, 239, 237, 255)); d = ImageDraw.Draw(c)
    d.rectangle([0, FLOOR, W, H], fill=(196, 224, 221, 255)); d.line([0, FLOOR, W, FLOOR], fill=(150, 196, 191, 255), width=4)
    if t < 5.0: x = -200 + (960 + 200) * min(1, t / 4.8); fig = play(walk, t, 10)
    elif t < 5.4: x = 960; fig = squat[0]
    elif t < 10.2:  # 2 squats: 0..5 then 5..0? sheet already returns to standing -> play once per 2.4 s
        x = 960; u = (t - 5.4) % 2.4; fig = play(squat, u, 6 / 2.4 * 1.0, loop=False)
    elif t < 10.8: x = 960; fig = squat[-1] if t < 10.5 else wave[0]
    else:
        x = 960; u = t - 10.8
        seq = [0, 1, 2, 3, 4, 3, 4, 3, 2, 1, 0]; f = u * 6; i = min(int(f), len(seq) - 2); fig = blend(wave[seq[i]], wave[seq[i + 1]], 0) if u < len(seq) / 6 else wave[0]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([x - 200, FLOOR - 20, x + 200, FLOOR + 16], fill=(0, 0, 0, 70)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    c.alpha_composite(fig, (int(x - fig.width / 2), FLOOR - fig.height + 8)); return c.convert("RGB")
if __name__ == "__main__":
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "sprite_demo_v.mp4"], stdin=subprocess.PIPE)
    for f in range(15 * FPS): ff.stdin.write(frame(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("DONE")

# usage: python3 tools/sprites.py sheet.png N out_dir [height_px]
# Approved animation method (owner 6 Dec 2026): split a Codex sprite sheet (N frames in one row) into frames,
# remove the white background, scale all to one height, and put every frame on ONE common canvas with the feet on the
# same baseline -> out_dir/f00.png ... (use them as a layer's `poses`, switching every 0.08-0.1 s; never cross-fade).
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
def split(path, n, height=900):
    im = Image.open(path).convert("RGB"); a = np.asarray(im).astype(int)
    fg = ndimage.binary_fill_holes(ndimage.binary_closing(a.min(-1) < 235, iterations=4))
    lab, k = ndimage.label(fg); sl = ndimage.find_objects(lab); sz = ndimage.sum(fg, lab, range(1, k + 1))
    big = sorted([i for i in range(k) if sz[i] > fg.sum() / (n * 4)], key=lambda i: sl[i][1].start)[:n]
    if len(big) < n:  # frames touch each other -> fall back to N equal columns of the figure band
        xs_all = np.nonzero(fg.any(0))[0]; x0, x1 = xs_all[0], xs_all[-1] + 1; step = (x1 - x0) / n; lab = np.zeros_like(lab); sl = []
        for j in range(n):
            a0, a1 = int(x0 + j * step), int(x0 + (j + 1) * step); lab[:, a0:a1] = np.where(fg[:, a0:a1], j + 1, 0)
            ys = np.nonzero(fg[:, a0:a1].any(1))[0]; sl.append((slice(ys[0], ys[-1] + 1), slice(a0, a1)))
        big = list(range(n))
    fr = []
    for i in big:
        ys, xs = sl[i]; crop = np.array(im.crop((xs.start, ys.start, xs.stop, ys.stop)).convert("RGBA"))
        mn = crop[..., :3].min(-1).astype(float)
        white = mn > 200; wl, _ = ndimage.label(white)  # 200 (not 238): also eats the light-grey anti-alias fringe ("lines" owner saw)
        edge = set(np.unique(np.r_[wl[0], wl[-1], wl[:, 0], wl[:, -1]])) - {0}
        cnt = np.bincount(wl.ravel()); big_hole = np.isin(wl, [j for j in range(1, len(cnt)) if cnt[j] > 1500 and j not in edge])
        keep = (lab[ys, xs] == i + 1) & ~np.isin(wl, list(edge)) & ~big_hole   # white gaps between limbs go too
        keep = ndimage.binary_erosion(keep, iterations=1)
        al = ndimage.gaussian_filter(keep.astype(float), 0.7)                    # soft, clean edge instead of jaggies
        crop[..., 3] = (np.clip(al * 1.6 - 0.3, 0, 1) * 255).astype(np.uint8); fr.append(Image.fromarray(crop))
    s = height / max(f.height for f in fr); fr = [f.resize((max(1, int(f.width * s)), max(1, int(f.height * s))), Image.LANCZOS) for f in fr]
    W, H = max(f.width for f in fr), max(f.height for f in fr); out = []
    for f in fr:
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.alpha_composite(f, ((W - f.width) // 2, H - f.height)); out.append(c)
    return out
if __name__ == "__main__":
    path, n, od = sys.argv[1], int(sys.argv[2]), sys.argv[3]; h = int(sys.argv[4]) if len(sys.argv) > 4 else 900
    os.makedirs(od, exist_ok=True); fr = split(path, n, h)
    for i, f in enumerate(fr): f.save(f"{od}/f{i:02d}.png")
    print(od, len(fr), "frames", fr[0].size)

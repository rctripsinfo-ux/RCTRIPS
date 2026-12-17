# usage: python3 tools/sprites.py sheet.png N out_dir [height_px]
# Approved animation method (owner 6 Dec 2026): split a Codex sprite sheet (N frames in one row) into frames,
# remove the white background, scale all to one height, and put every frame on ONE common canvas with the feet on the
# same baseline -> out_dir/f00.png ... (use them as a layer's `poses`, switching every 0.08-0.1 s; never cross-fade).
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
def matte(crop, own):
    """clean cut-out (owner 15 Dec: 'lines at the boundaries, unclear'): work at 2x, background = white connected to the border,
    soft alpha only in a thin edge band from how white each pixel is, then un-mix the white out of the edge colours (no grey halo)."""
    from PIL import Image as _I
    h, w = crop.shape[:2]; big = np.asarray(_I.fromarray(crop[..., :3]).resize((w * 2, h * 2), _I.LANCZOS)).astype(float)
    own2 = np.asarray(_I.fromarray(own.astype(np.uint8) * 255).resize((w * 2, h * 2), _I.NEAREST)) > 0
    mn = big.min(-1); white = mn > int(os.environ.get("SPR_WHITE", 228)); wl, _ = ndimage.label(white)  # SPR_WHITE=200 also drops a light grey wall
    edge = set(np.unique(np.r_[wl[0], wl[-1], wl[:, 0], wl[:, -1]])) - {0}
    cnt = np.bincount(wl.ravel()); holes = []
    for j in range(1, len(cnt)):  # enclosed white: a gap between limbs is framed by dark ink -> remove; the forehead H / eye whites sit on skin -> keep
        if j in edge or cnt[j] < 2500: continue
        if cnt[j] > 6000: holes.append(j); continue
        comp = wl == j; ring = ndimage.binary_dilation(comp, iterations=3) & ~comp
        if np.median(mn[ring]) < 120: holes.append(j)
    bg = np.isin(wl, list(edge) + holes) | ~own2
    band = ndimage.binary_dilation(bg, iterations=4) & ~bg
    a = np.where(bg, 0.0, 1.0)
    a[band] = np.clip((205 - mn[band]) / (205 - 95), 0, 1)   # light anti-alias grey outside the ink line goes fully transparent
    rgb = np.clip((big - (1 - a[..., None]) * 255) / np.maximum(a[..., None], 0.08), 0, 255)  # remove the white mixed into edges
    out = np.dstack([rgb, a * 255]).astype(np.uint8)
    return _I.fromarray(out, "RGBA").resize((w, h), _I.LANCZOS)

def sharpen(f, scale):
    """after upscaling (Codex draws ~860 px tall figures), restore crisp ink lines: unsharp mask on colour only, alpha untouched"""
    from PIL import ImageFilter
    if scale <= 1.02: return f
    arr = np.asarray(f).copy(); al = arr[..., 3]
    _, (iy, ix) = ndimage.distance_transform_edt(al < 128, return_indices=True)  # transparent pixels take the nearest edge colour,
    arr[..., :3] = arr[iy, ix, :3]                                                 # so sharpening sees no fake edge (no light rim)
    a = f.getchannel("A"); rgb = Image.fromarray(arr[..., :3]).filter(ImageFilter.UnsharpMask(radius=1.2 * scale, percent=85, threshold=2))
    rgb.putalpha(a); return rgb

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
        fr.append(matte(crop, lab[ys, xs] == i + 1))
    s = height / max(f.height for f in fr); fr = [sharpen(f.resize((max(1, int(f.width * s)), max(1, int(f.height * s))), Image.LANCZOS), s) for f in fr]
    W, H = max(f.width for f in fr), max(f.height for f in fr); out = []
    for f in fr:
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.alpha_composite(f, ((W - f.width) // 2, H - f.height)); out.append(c)
    return out
if __name__ == "__main__":
    path, n, od = sys.argv[1], int(sys.argv[2]), sys.argv[3]; h = int(sys.argv[4]) if len(sys.argv) > 4 else 900
    os.makedirs(od, exist_ok=True); fr = split(path, n, h)
    for i, f in enumerate(fr): f.save(f"{od}/f{i:02d}.png")
    print(od, len(fr), "frames", fr[0].size)

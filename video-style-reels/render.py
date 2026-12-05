#!/usr/bin/env python3
"""Real-estate "blue kinetic text" reel renderer.

Recreates the reference edit: lowercase blue-gradient words placed BEHIND the
presenter (person segmentation), small white lead-in words, a 3D arc of words
around the head, floating rounded photo cards, punch-in zooms, a white
"listing card" scene with a progress UI, zoom-blur transitions, white
silhouette flash, and pop / whoosh / ding sound effects.

Usage:  python3 render.py plan.json -o out.mp4 [--preview 2.0]
"""
import argparse, json, math, os, subprocess, sys, tempfile, wave
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- style ----
STYLE = {
    "font_big": "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf",
    "font_small": "/usr/share/fonts/opentype/inter/InterDisplay-Regular.otf",
    "font_ui": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
    "tracking": -0.055,                 # em, tight like SF Pro Display
    "blue_top": (150, 205, 255),        # light sky blue
    "blue_bot": (38, 118, 228),         # royal blue
    "blue_alpha": 0.90,                 # slightly see-through
    "small_color": (255, 255, 255),
    "small_alpha": 0.95,
    "text_shadow": 0.0,                 # set >0 for dark soft shadow behind text
    "bg_top": (236, 248, 253), "bg_bot": (206, 222, 230),   # white scene
    "card_radius": 0.12,                # fraction of card width
    "ui_blue": (52, 120, 232), "ui_green": (52, 199, 120), "ui_grey": (226, 231, 236),
}


def font(path, size):
    return _font(path, int(size))


@lru_cache(maxsize=256)
def _font(path, size):
    for p in (path, STYLE["font_big"], "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


# --------------------------------------------------------------- easing ----
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_back(x, s=1.9):
    x = clamp(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def lerp(a, b, t):
    return a + (b - a) * t


def keyed(keys, t):
    """keys: [[t, v...], ...] -> eased interpolation (per-key 'cut' if same t)."""
    if t <= keys[0][0]: return list(keys[0][1:])
    for k0, k1 in zip(keys, keys[1:]):
        if k0[0] <= t < k1[0]:
            u = ease_in_out((t - k0[0]) / max(1e-6, k1[0] - k0[0]))
            return [lerp(a, b, u) for a, b in zip(k0[1:], k1[1:])]
    return list(keys[-1][1:])


# -------------------------------------------------------------- sprites ----
def text_sprite(text, size, kind="big", tracking=None):
    """RGBA uint8 sprite of a word; 'big' = blue gradient, 'small' = white."""
    return _text_sprite(text, int(size), kind, STYLE["tracking"] if tracking is None else tracking)


@lru_cache(maxsize=128)
def _text_sprite(text, size, kind, tracking):
    f = font(STYLE["font_big" if kind.startswith("big") else "font_small"], size)
    pad = int(size * .35)
    widths = [f.getlength(c) for c in text]
    track = tracking * size
    w = int(sum(widths) + track * max(0, len(text) - 1)) + 2 * pad
    asc, desc = f.getmetrics()
    h = asc + desc + 2 * pad
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    x = pad
    for c, cw in zip(text, widths):
        d.text((x, pad), c, font=f, fill=255)
        x += cw + track
    m = np.array(mask).astype(np.float32) / 255
    if kind.startswith("big"):
        ys, = np.nonzero(m.max(1) > .1)
        y0, y1 = (ys.min(), ys.max()) if len(ys) else (0, h)
        g = np.clip((np.arange(h) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]
        top, bot = np.array(STYLE["blue_top"]), np.array(STYLE["blue_bot"])
        rgb = np.broadcast_to(top * (1 - g) + bot * g, (h, w, 3)).copy()
        # glossy top-edge highlight
        hi = np.clip(1 - (np.arange(h) - y0) / max(1, (y1 - y0) * .25), 0, 1)[:, None, None] * 40
        rgb = np.clip(rgb + hi, 0, 255)
        a = m * STYLE["blue_alpha"]
    else:
        col = STYLE.get("small_dark", (44, 56, 70)) if kind == "small_dark" else STYLE["small_color"]
        rgb = np.broadcast_to(np.array(col, np.float32), (h, w, 3)).copy()
        a = m * STYLE["small_alpha"]
    sh_a = 0 if kind in ("big_clean", "small_dark") else STYLE.get("text_shadow", 0)
    if sh_a:
        off = int(size * .03)
        sh = cv2.GaussianBlur(np.roll(m, off, 0), (0, 0), max(1.0, size * .045)) * sh_a
        oa = a + sh * (1 - a)
        rgb = rgb * (a / np.maximum(oa, 1e-6))[..., None]
        a = oa
    out = np.dstack([rgb, a * 255]).astype(np.uint8)
    return out


def rounded_card(img, w, radius_frac=None, border=True):
    """Image -> RGBA card sprite (cover-fit, rounded corners, soft shadow)."""
    return _rounded_card(id(img), img, int(w), radius_frac or STYLE["card_radius"], border)


_card_cache = {}


def _rounded_card(key, img, w, rf, border):
    k = (key, w, rf, border)
    if k in _card_cache: return _card_cache[k]
    h = int(w * img.shape[0] / img.shape[1])
    im = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
    r = int(w * rf)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    m = np.array(m)
    if border:  # thin light rim like the reference
        rim = Image.new("L", (w, h), 0)
        ImageDraw.Draw(rim).rounded_rectangle([0, 0, w - 1, h - 1], r, outline=255, width=max(1, w // 90))
        rim = np.array(rim)[..., None] / 255.0
        im = (im * (1 - rim * .6) + 255 * rim * .6).astype(np.uint8)
    spr = np.dstack([im, m])
    # shadow
    s = int(w * .12)
    out = np.zeros((h + 2 * s, w + 2 * s, 4), np.uint8)
    sh = np.zeros((h + 2 * s, w + 2 * s), np.float32)
    sh[s + s // 3:s + s // 3 + h, s:s + w] = m / 255.0
    sh = cv2.GaussianBlur(sh, (0, 0), s / 2.5) * .45
    out[..., 3] = (sh * 255).astype(np.uint8)
    out = alpha_over(out, spr, s, s)
    _card_cache[k] = out
    return out


# ----------------------------------------------------------- compositing ----
def alpha_over(dst, spr, x, y, opacity=1.0):
    """Composite RGBA/RGB sprite onto dst (RGB or RGBA, uint8) at x,y."""
    H, W = dst.shape[:2]; h, w = spr.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1 or opacity <= 0: return dst
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = s[..., 3:4] / 255 * opacity
    d = dst[y0:y1, x0:x1].astype(np.float32)
    if dst.shape[2] == 4:
        da = d[..., 3:4] / 255
        oa = a + da * (1 - a)
        rgb = (s[..., :3] * a + d[..., :3] * da * (1 - a)) / np.maximum(oa, 1e-6)
        dst[y0:y1, x0:x1] = np.dstack([rgb, oa * 255]).astype(np.uint8)
    else:
        dst[y0:y1, x0:x1] = (s[..., :3] * a + d * (1 - a)).astype(np.uint8)
    return dst


def transform_sprite(spr, scale=1.0, blur=0.0, mblur=(0, 0), rot=0.0, tilt=(0.0, 0.0)):
    """Scale / gaussian blur / directional motion blur / rotate / 3D tilt."""
    if scale != 1.0:
        spr = cv2.resize(spr, None, fx=max(scale, .02), fy=max(scale, .02), interpolation=cv2.INTER_LINEAR)
    h, w = spr.shape[:2]
    if tilt != (0.0, 0.0) or rot:
        pad = int(max(h, w) * .25)
        spr = cv2.copyMakeBorder(spr, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
        h, w = spr.shape[:2]
        cx, cy = w / 2, h / 2
        ry, rx = math.radians(tilt[0]), math.radians(tilt[1])
        f = max(w, h) * 1.6
        pts = []
        for px, py in [(-w / 2 + pad, -h / 2 + pad), (w / 2 - pad, -h / 2 + pad), (w / 2 - pad, h / 2 - pad), (-w / 2 + pad, h / 2 - pad)]:
            # rotate z, then y, then x
            cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            X, Y = px * cr - py * sr, px * sr + py * cr
            X, Z = X * math.cos(ry), X * math.sin(ry)
            Y, Z = Y * math.cos(rx) - Z * math.sin(rx), Y * math.sin(rx) + Z * math.cos(rx)
            k = f / (f + Z)
            pts.append((cx + X * k, cy + Y * k))
        src = np.float32([(pad, pad), (w - pad, pad), (w - pad, h - pad), (pad, h - pad)])
        M = cv2.getPerspectiveTransform(src, np.float32(pts))
        spr = cv2.warpPerspective(spr, M, (w, h), flags=cv2.INTER_LINEAR)
    if blur > .3:
        spr = cv2.GaussianBlur(spr, (0, 0), blur)
    mx, my = mblur
    L = int(math.hypot(mx, my))
    if L > 2:
        k = np.zeros((2 * L + 1, 2 * L + 1), np.float32)
        cv2.line(k, (L - int(mx / 2), L - int(my / 2)), (L + int(mx / 2), L + int(my / 2)), 1, 1)
        k /= k.sum()
        pad = L
        spr = cv2.copyMakeBorder(spr, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
        spr = cv2.filter2D(spr, -1, k)
    return spr


def place(dst, spr, cx, cy, opacity=1.0):
    h, w = spr.shape[:2]
    return alpha_over(dst, spr, cx - w / 2, cy - h / 2, opacity)


def zoom_frame(img, scale, cx, cy):
    """Crop-zoom around normalized (cx, cy); scale>=1 zooms in."""
    H, W = img.shape[:2]
    if scale >= 1:
        cx = clamp(cx, .5 / scale, 1 - .5 / scale); cy = clamp(cy, .5 / scale, 1 - .5 / scale)
    M = np.float32([[scale, 0, W / 2 - scale * cx * W], [0, scale, H / 2 - scale * cy * H]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def zoom_blur(img, strength, cx=.5, cy=.45, n=7):
    if strength < .005: return img
    acc = np.zeros_like(img, np.float32)
    for i in range(n):
        acc += zoom_frame(img, 1 + strength * i / (n - 1), cx, cy)
    return (acc / n).astype(np.uint8)


def grade(img, g):
    if not g: return img
    x = img.astype(np.float32) / 255
    c = g.get("contrast", 1.0)
    x = np.clip((x - .5) * c + .5, 0, 1)
    sat = g.get("saturation", 1.0)
    if sat != 1.0:
        l = x.mean(2, keepdims=True); x = np.clip(l + (x - l) * sat, 0, 1)
    x = np.clip(x + np.array(g.get("tint", [0, 0, 0]), np.float32) / 255, 0, 1)
    if g.get("shadow_lift"): x = x * (1 - g["shadow_lift"]) + g["shadow_lift"]
    if g.get("vignette"):
        H, W = x.shape[:2]
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 1.6
        x *= (1 - g["vignette"] * np.clip(r, 0, 1) ** 2)[..., None]
    return (x * 255).astype(np.uint8)


# ----------------------------------------------------------- segmentation ----
class Matte:
    def __init__(self, model):
        import mediapipe as mp
        from mediapipe.tasks.python import vision
        from mediapipe.tasks.python.core.base_options import BaseOptions
        self.mp = mp
        opts = vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=model),
                                            output_confidence_masks=True, running_mode=vision.RunningMode.VIDEO)
        self.seg = vision.ImageSegmenter.create_from_options(opts)
        self.prev = None

    def __call__(self, rgb, ms):
        res = self.seg.segment_for_video(self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)), ms)
        m = 1 - res.confidence_masks[0].numpy_view()   # 1 - background
        m = cv2.resize(m.astype(np.float32), (rgb.shape[1], rgb.shape[0]))
        m = np.clip((m - .35) / .3, 0, 1)
        n, lab, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8), 8)
        if n > 2:
            keep = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
            big = cv2.dilate((lab == keep).astype(np.uint8), np.ones((15, 15), np.uint8))
            m = m * big
        m = cv2.GaussianBlur(m, (0, 0), 1.2)
        if self.prev is not None: m = .6 * m + .4 * self.prev
        self.prev = m
        return m


def bbox(m):
    ys, xs = np.nonzero(m > .5)
    if len(xs) < 50: return None
    return xs.min(), ys.min(), xs.max(), ys.max()


# ----------------------------------------------------------------- layers ----
def word_state(ev, t, W, H):
    """Animated big word (+ optional small lead-in) -> list of (sprite, cx, cy, opacity)."""
    t0, t1 = ev["t0"], ev["t1"]
    if t < t0 - .01 or t > t1 + .25: return []
    size = ev.get("size", .2) * H * .5
    din, dout = ev.get("in", .2), ev.get("out", .14)
    u = (t - t0) / din
    v = (t - t1) / dout if t > t1 else 0
    style = ev.get("anim", "blur_scale")
    cx, cy = ev.get("x", .5) * W, ev.get("y", .2) * H
    scale, blur, mb, op, rot, tilt = 1, 0, (0, 0), 1, 0, (0, 0)
    e = ease_out(u)
    if style == "slide_left":     # sweeps in from the left with motion blur
        cx += (1 - e) * -W * .55; mb = ((1 - e) * W * .35, 0); op = clamp(u * 3)
    elif style == "slide_right":
        cx += (1 - e) * W * .55; mb = ((1 - e) * W * .35, 0); op = clamp(u * 3)
    elif style == "rise":
        cy += (1 - e) * H * .08; blur = (1 - e) * 10; op = clamp(u * 2.5)
    elif style == "spin":         # 3D swing in
        tilt = ((1 - e) * 75, 0); blur = (1 - e) * 6; op = clamp(u * 2.5); scale = .8 + .2 * e
    else:                         # blur_scale
        scale = 1.35 - .35 * e; blur = (1 - e) * 14; op = clamp(u * 2.5)
    drift = ev.get("drift", .04)
    scale *= 1 + drift * clamp((t - t0) / max(.1, t1 - t0))
    if v > 0:  # exit: blur + fly up + fade
        ev_ = ease_out(v); blur += ev_ * 14; op *= 1 - ev_; cy -= ev_ * H * .03; scale *= 1 + .1 * ev_
    max_w = ev.get("max_w", 0) * W
    bk = ev.get("big_kind", "big")
    base = text_sprite(ev["text"], size, bk)
    pad = int(size * .35)
    if max_w and base.shape[1] - 2 * pad > max_w:          # auto-fit inside safe margins
        size *= max_w / (base.shape[1] - 2 * pad)
        bk = ev.get("big_kind", "big")
    base = text_sprite(ev["text"], size, bk); pad = int(size * .35)
    if ev.get("baseline"):                                 # cy = text baseline, not box centre
        asc, desc = font(STYLE["font_big"], size).getmetrics()
        cy -= (asc - desc) / 2 * scale
    spr = transform_sprite(base, scale, blur, mb, 0, tilt)
    out = [(spr, cx, cy, op)]
    if ev.get("small"):
        sk = ev.get("small_kind", "small")
        ss = text_sprite(ev["small"], size * ev.get("small_ratio", .22), sk)
        if max_w and ss.shape[1] > max_w:
            ss = text_sprite(ev["small"], size * ev.get("small_ratio", .22) * max_w / ss.shape[1], sk)
        st0 = ev.get("small_t0", t0)
        su = ease_out((t - st0) / .2)
        if su > 0:
            big_w = (base.shape[1] - 2 * pad) * scale
            if ev.get("small_align", "left") == "left":
                sx = cx - big_w / 2 + (ss.shape[1] - 2 * int(size * ev.get("small_ratio", .22) * .35)) / 2
            else:
                sx = cx
            if ev.get("baseline"):
                asc, desc = font(STYLE["font_big"], size).getmetrics()
                top = cy - size * .05 * scale - (asc * .62) * scale   # approx x-height top of big word
                sy = top - ss.shape[0] * .32 + (1 - su) * 8
            else:
                sy = cy - size * .62 + (1 - su) * 8
            out.append((transform_sprite(ss, 1, (1 - su) * 6), sx, sy, op * su))
    return out


def arc_state(ev, t, W, H):
    """Words wrapped on a tilted 3D ring around the head ('hey, my name is')."""
    if t < ev["words"][0][1] - .01 or t > ev["t1"] + .3: return []
    cx, cy = ev.get("x", .5) * W, ev.get("y", .16) * H
    R = ev.get("radius", .30) * W
    size = ev.get("size", .065) * H
    f = font(STYLE["font_small"], size)
    spin = ev.get("spin", 55) * (t - ev["words"][0][1])           # deg / s
    out = []
    ang = ev.get("start_angle", 200)
    fade_all = 1 - ease_out((t - ev["t1"]) / .3) if t > ev["t1"] else 1
    for word, wt in ev["words"]:
        g = text_sprite(word, size, "small")
        span = (g.shape[1] - size * .7 + f.getlength(" ")) / R * 57.3
        a_vis = ease_out((t - wt) / .18)
        if a_vis > 0:
            th = math.radians(ang + span / 2 - spin)
            x = math.cos(th) * R
            y = math.sin(th) * R * .28                     # tilted ring (ellipse)
            depth = (math.sin(th) + 1) / 2                 # 1 = nearest the camera
            rot = math.degrees(math.atan2(math.cos(th) * .28, -math.sin(th)))
            rot = (rot + 90) % 180 - 90                    # keep text upright
            sx = max(.15, abs(math.sin(th)))               # foreshorten at ring sides
            spr = transform_sprite(g, .7 + .5 * depth, (1 - a_vis) * 6 + (1 - depth) * 1.5, (0, 0), rot)
            spr = cv2.resize(spr, (max(2, int(spr.shape[1] * sx)), spr.shape[0]))
            out.append((spr, cx + x, cy + y, a_vis * (.4 + .55 * depth) * fade_all, depth))
        ang += span
    return out


def cards_state(ev, t, W, H, imgs, box):
    """Floating rounded photo cards around the presenter's waist."""
    t0, t1 = ev["t0"], ev["t1"]
    if t < t0 - .01 or t > t1 + .3: return []
    if box is None: box = (W * .35, H * .3, W * .65, H * .95)
    bx0, by0, bx1, by1 = box
    pcx, ph = (bx0 + bx1) / 2, by1 - by0
    layout = ev.get("layout") or [
        # x (frac of W), y (frac of H), card width (frac of W), tilt_y deg, in front of presenter?
        [.16, .61, .21, 22, 0], [.33, .69, .2, 12, 1], [.56, .71, .21, -4, 1],
        [.8, .62, .2, -16, 1], [.9, .53, .18, -24, 0]]
    out = []
    pw = max(W * .18, bx1 - bx0)
    for i, (dx, dy, cw, ty, front) in enumerate(layout):
        img = imgs[ev.get("images", list(range(len(imgs))))[i % len(ev.get("images", imgs))] % len(imgs)]
        st = t0 + i * ev.get("stagger", .05)
        u = (t - st) / .28
        if u <= 0: continue
        e = ease_back(u)
        v = ease_out((t - t1) / .25) if t > t1 else 0
        bob = math.sin((t - t0) * 2.4 + i * 1.7) * H * .006
        scale = (.35 + .65 * e) * (1 - .4 * v)
        spr = transform_sprite(rounded_card(img, cw * W), scale, (1 - clamp(u * 1.6)) * 8 + v * 12,
                               (0, v * 60), ty * .25 * math.sin(i), (ty, 6))
        x = dx * W + (1 - e) * (pcx - dx * W) * .3
        y = dy * H + bob + v * H * .06
        out.append((spr, x, y, clamp(u * 3) * (1 - v), front))
    return out


def ui_card(W, label, progress, check):
    """'this listing' progress card (white rounded, 5 pills, green check)."""
    cw, ch = int(W * .66), int(W * .2)
    s = 4
    im = Image.new("RGBA", (cw * s, ch * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, cw * s - 1, ch * s - 1], int(ch * s * .16), fill=(255, 255, 255, 245))
    f = font(STYLE["font_ui"], ch * s * .13)
    d.text((cw * s * .06, ch * s * .16), label, font=f, fill=(20, 24, 30, 255))
    # check circle
    r = ch * s * .085
    ccx, ccy = cw * s * .92, ch * s * .24
    col = STYLE["ui_green"] if check > 0 else (200, 205, 210)
    d.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=col + (int(255 * (.35 + .65 * check)),))
    if check > .5:
        d.line([(ccx - r * .45, ccy), (ccx - r * .1, ccy + r * .35), (ccx + r * .5, ccy - r * .35)], fill=(255, 255, 255, 255), width=int(r * .25))
    n, gap = 5, cw * s * .015
    x0, x1 = cw * s * .06, cw * s * .94
    pw = (x1 - x0 - gap * (n - 1)) / n
    py, phh = ch * s * .5, ch * s * .11
    for i in range(n):
        a = x0 + i * (pw + gap)
        d.rounded_rectangle([a, py, a + pw, py + phh], int(phh / 2), fill=STYLE["ui_grey"])
        fill = clamp(progress * n - i)
        if fill > 0:
            d.rounded_rectangle([a, py, a + max(phh, pw * fill), py + phh], int(phh / 2), fill=STYLE["ui_blue"])
    # faint sub-line
    d.rounded_rectangle([x0, ch * s * .76, x0 + cw * s * .45, ch * s * .80], 6, fill=(232, 236, 240))
    im = im.resize((cw, ch), Image.LANCZOS)
    spr = np.array(im)
    sh = int(W * .05)
    out = np.zeros((ch + 2 * sh, cw + 2 * sh, 4), np.uint8)
    shadow = np.zeros(out.shape[:2], np.float32)
    shadow[sh + sh // 3:sh + sh // 3 + ch, sh:sh + cw] = spr[..., 3] / 255
    out[..., 3] = (cv2.GaussianBlur(shadow, (0, 0), sh / 2.5) * .22 * 255).astype(np.uint8)
    return alpha_over(out, spr, sh, sh)


def white_scene(ev, t, W, H, imgs):
    """The white 'listing card' scene: big image card + 'cool' + progress UI."""
    yy = np.linspace(0, 1, H)[:, None, None]
    bg = (np.array(STYLE["bg_top"]) * (1 - yy) + np.array(STYLE["bg_bot"]) * yy ** 2.2 + 0 * yy)
    frame = np.broadcast_to(bg, (H, W, 3)).astype(np.uint8).copy()
    lt = t - ev["t0"]
    push = 1 + .05 * (lt / max(.1, ev["t1"] - ev["t0"]))
    img = imgs[ev["image"] % len(imgs)] if ev.get("image") is not None else None
    # card zooms out of a blur
    u = ease_out(lt / .3)
    card = rounded_card(img, W * ev.get("card_w", .62), .1) if img is not None else None
    cx, cy = W * .5, H * ev.get("card_y", .52)
    word = ev.get("word")
    if word:  # big word behind the card's top edge, slides in from the right
        we = word_state({"text": word, "t0": ev["t0"] + ev.get("word_delay", .05), "t1": ev["t1"],
                         "x": .5, "y": ev.get("word_y", .36), "size": ev.get("word_size", .25),
                         "anim": ev.get("word_anim", "slide_right"), "drift": 0, "max_w": .86,
                         "small": ev.get("small"), "small_align": "center", "small_kind": "small_dark", "big_kind": "big_clean", "small_ratio": ev.get("small_ratio", .22),
                         "baseline": True}, t, W, H)
        for spr, x, y, op in we:
            place(frame, transform_sprite(spr, push), x, y, op)
    spr = None if card is None else transform_sprite(card, (1.25 - .25 * u) * push, (1 - u) * 16, (0, 0), 0, ((1 - u) * 10, (1 - u) * -12))
    if spr is not None: place(frame, spr, cx, cy, clamp(lt / .08))
    if ev.get("ui_label"):
        a, b = ev["ui_t0"], ev["ui_t1"]
        if t >= a - .05:
            uu = ease_out((t - a + .05) / .2)
            prog = clamp((t - a) / max(.05, b - a))
            chk = ease_out((t - b) / .12)
            ui = transform_sprite(ui_card(W, ev["ui_label"], ease_in_out(prog), chk), (.9 + .1 * uu) * push, (1 - uu) * 6)
            place(frame, ui, cx, H * ev.get("ui_y", .79) + (1 - uu) * 30, uu)
    return frame


# ----------------------------------------------------------------- render ----
def load_video(path, clean_boxes):
    cap = cv2.VideoCapture(path)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok: break
        f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
        for x, y, w, h in clean_boxes or []:
            m = np.zeros(f.shape[:2], np.uint8); m[y:y + h, x:x + w] = 255
            f = cv2.inpaint(f, m, 5, cv2.INPAINT_TELEA)
        frames.append(f)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    return frames, fps


def load_image(p):
    im = cv2.imread(p)
    if im is None: raise SystemExit(f"cannot read b-roll image {p}")
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


def render(plan, out_path, preview=None, base=None):
    base = base or os.path.dirname(os.path.abspath(plan["_path"]))
    P = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    frames, fps = load_video(P(plan["video"]), plan.get("clean_boxes"))
    H, W = frames[0].shape[:2]
    imgs = [load_image(P(p)) for p in plan.get("broll", [])] or [frames[0]]
    model = P(plan.get("seg_model", os.path.join(HERE, "models", "selfie_multiclass_256x256.tflite")))
    matte = Matte(model)
    evs = plan["events"]
    cam = next((e["keys"] for e in evs if e["type"] == "camera"), [[0, 1, .5, .5]])
    dur = len(frames) / fps
    times = [preview] if preview is not None else [i / fps for i in range(len(frames))]
    tmpdir = tempfile.mkdtemp()
    vid_tmp = os.path.join(tmpdir, "v.mp4")
    writer = None
    if preview is None:
        writer = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                   "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                                   "-pix_fmt", "yuv420p", vid_tmp], stdin=subprocess.PIPE)
    out_frame = None
    for fi, t in enumerate(times):
        idx = min(len(frames) - 1, int(round(t * fps)))
        if preview is not None:   # warm the matte with a few previous frames
            for j in range(max(0, idx - 3), idx):
                matte(frames[j], int(j * 1000 / fps))
        src = grade(frames[idx], plan.get("grade"))
        m = matte(frames[idx], int(idx * 1000 / fps)) if plan.get("segment", True) else np.zeros(frames[idx].shape[:2], np.float32)
        s, cx, cy = keyed(cam, t)
        bg = zoom_frame(src, s, cx, cy)
        mm = zoom_frame(m, s, cx, cy)
        box = bbox(mm)
        back, front = [], []
        scene = None
        for ev in evs:
            ty = ev["type"]
            if ty == "word":
                st = word_state(ev, t, W, H)
                (front if ev.get("layer") == "front" else back).extend(st)
            elif ty == "arc":
                for spr, x, y, op, depth in arc_state(ev, t, W, H):
                    (front if depth > .55 else back).append((spr, x, y, op))
            elif ty == "cards":
                for spr, x, y, op, fr in cards_state(ev, t, W, H, imgs, box):
                    (front if fr else back).append((spr, x, y, op))
            elif ty == "scene_card" and ev["t0"] <= t < ev["t1"]:
                scene = ev
        if scene:
            frame = white_scene(scene, t, W, H, imgs)
        else:
            frame = bg.copy()
            for spr, x, y, op in back: place(frame, spr, x, y, op)
            a = mm[..., None]
            frame = (frame * (1 - a) + bg * a).astype(np.uint8)          # presenter in front of text
            for ev in evs:   # white silhouette flash
                if ev["type"] == "flash" and ev["t"] <= t < ev["t"] + ev.get("dur", .15):
                    k = 1 - (t - ev["t"]) / ev.get("dur", .15)
                    glow = (cv2.GaussianBlur(mm, (0, 0), 2 + 8 * (1 - k)) * min(1, k * 1.6))[..., None]
                    frame = (frame * (1 - glow) + 255 * glow).astype(np.uint8)
            for spr, x, y, op in front: place(frame, spr, x, y, op)
        for ev in evs:   # zoom-blur transitions
            if ev["type"] == "transition":
                d = ev.get("dur", .16)
                u = (t - ev["t"]) / d
                if -1 < u < 1:
                    k = (1 - abs(u))
                    frame = zoom_blur(frame, ev.get("strength", .22) * k)
                    if ev.get("flash"):
                        frame = (frame * (1 - .25 * k) + 255 * .25 * k).astype(np.uint8)
        if writer: writer.stdin.write(frame.tobytes())
        out_frame = frame
        if writer and fi % 15 == 0:
            print(f"  frame {fi}/{len(times)}", file=sys.stderr)
    if preview is not None:
        Image.fromarray(out_frame).save(out_path); return
    writer.stdin.close(); writer.wait()
    aud = os.path.join(tmpdir, "a.wav")
    build_audio(plan, P, dur, aud)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid_tmp, "-i", aud, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", out_path], check=True)
    print("wrote", out_path)


# ------------------------------------------------------------------ audio ----
SR = 48000


def synth(kind):
    t = lambda d: np.arange(int(SR * d)) / SR
    if kind == "pop":        # bubbly UI pop
        x = t(.09); f = 900 * np.exp(-x * 30) + 380
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 45) * .6
    if kind == "ding":       # bright notification ding
        x = t(.9)
        return (np.sin(2 * np.pi * 1568 * x) + .5 * np.sin(2 * np.pi * 3136 * x) + .25 * np.sin(2 * np.pi * 2349 * x)) * np.exp(-x * 6) * .28
    if kind in ("whoosh", "swoosh"):   # filtered noise sweep
        d = .35 if kind == "whoosh" else .22
        x = t(d); n = np.random.default_rng(7).standard_normal(len(x))
        env = np.sin(np.pi * x / d) ** 2
        out = np.zeros_like(n); y = 0.0
        cut = np.linspace(.02, .35, len(x)) if kind == "whoosh" else np.linspace(.3, .05, len(x))
        for i in range(len(n)):
            y += cut[i] * (n[i] - y); out[i] = y
        return out / (np.abs(out).max() + 1e-9) * env * .5
    if kind == "click":
        x = t(.03); return np.sin(2 * np.pi * 2200 * x) * np.exp(-x * 200) * .5
    raise ValueError(kind)


def read_audio(path, dur):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-t", str(dur), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def build_audio(plan, P, dur, out):
    n = int(SR * dur) + SR
    mix = np.zeros(n, np.float32)
    a = plan.get("audio", {})
    if a.get("voice", True):
        v = read_audio(P(a.get("voice_file", plan["video"])), dur) * a.get("voice_gain", 1.0)
        mix[:len(v)] += v
    if a.get("music"):
        m = read_audio(P(a["music"]), dur) * a.get("music_gain", 1.0)
        fade = np.minimum(1, np.arange(len(m)) / (SR * .05))
        mix[:len(m)] += m * fade
    sfx_dir = a.get("sfx_dir")
    for kind, at, *g in plan.get("sfx", []):
        f = os.path.join(P(sfx_dir), kind + ".wav") if sfx_dir else None
        s = read_audio(f, 5) if f and os.path.exists(f) else synth(kind)
        i = int(at * SR); s = s[:n - i] * (g[0] if g else 1.0) * a.get("sfx_gain", .8)
        mix[i:i + len(s)] += s
    peak = np.abs(mix).max()
    if peak > .89: mix *= .89 / peak
    mix = mix[:int(SR * dur)]
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("-o", "--out", default="out.mp4")
    ap.add_argument("--preview", type=float, help="render one frame at this time to a PNG")
    a = ap.parse_args()
    plan = json.load(open(a.plan)); plan["_path"] = a.plan
    STYLE.update({k: tuple(v) if isinstance(v, list) else v for k, v in plan.get("style", {}).items()})
    render(plan, a.out, a.preview)

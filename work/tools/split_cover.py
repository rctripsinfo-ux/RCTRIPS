# usage: python3 tools/split_cover.py top_cut.png bottom_cut.png "TOP LABEL" "BOTTOM LABEL" "HEADLINE?" out.png [--flip-top] [--flip-bottom]
# Shorts cover in the winning plank formula, composed by code so H is always BIG (owner 4 Dec: "character dikh hi nahi raha"):
# dark-red top half (WRONG, red X) / teal bottom half (RIGHT, green check), torn white edge with a one-line headline, H fills each half.
import sys, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; RED, TEAL = (122, 26, 26), (15, 139, 133)
FONT = __file__.rsplit("/", 2)[0] + "/fonts/anton.woff2"
a = [x for x in sys.argv[1:] if not x.startswith("--")]; top, bot, tl, bl, head, out = a[:6]
c = Image.new("RGB", (W, H), RED); d = ImageDraw.Draw(c); d.rectangle([0, H // 2, W, H], fill=TEAL)
def load(path, flip):
    im = Image.open(path).convert("RGBA"); im = im.crop(im.getbbox())
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
TB, BB = (20, 230, W - 20, 885), (20, 1075, W - 20, 1730)
ti, bi = load(top, "--flip-top" in sys.argv), load(bot, "--flip-bottom" in sys.argv)
# ONE scale for both halves (same size H = fair comparison), as big as both boxes allow
S = min(min((b[2] - b[0]) / im.width, (b[3] - b[1]) / im.height) for im, b in ((ti, TB), (bi, BB)))
def fig(im, box):
    x0, y0, x1, y1 = box; im = im.resize((int(im.width * S), int(im.height * S)), Image.LANCZOS)
    px, py = x0 + (x1 - x0 - im.width) // 2, y1 - im.height
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([px + im.width * 0.1, y1 - 22, px + im.width * 0.9, y1 + 18], fill=(0, 0, 0, 110))
    c.paste(sh.filter(ImageFilter.GaussianBlur(14)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14))); c.paste(im, (px, py), im)
fig(ti, TB); fig(bi, BB)
# torn white edge across the middle + headline
rng = random.Random(7); pts_t = [(x, H // 2 - 70 + rng.randint(-10, 10)) for x in range(0, W + 30, 30)]; pts_b = [(x, H // 2 + 70 + rng.randint(-10, 10)) for x in range(W, -30, -30)]
d = ImageDraw.Draw(c); d.polygon(pts_t + pts_b, fill=(250, 250, 250))
def text(t, size, xy, fill, stroke, sw, anchor="mm"):
    f = ImageFont.truetype(FONT, size)
    while d.textlength(t, font=f) > W - 80: size -= 4; f = ImageFont.truetype(FONT, size)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), t, font=f, fill=(0, 0, 0, 150), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 150))
    c.paste(sh, (0, 0), sh); d.text(xy, t, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke)
text(head, 170, (W // 2, H // 2), (255, 255, 255), (15, 15, 15), 10)
LX = {"l": 40, "c": None, "r": -40}
def label(t, y, good, side="c"):  # white box, black outline, red X / green check + word; side l/c/r
    f = ImageFont.truetype(FONT, 76); tw = d.textlength(t, font=f); bw, bh = int(tw) + 140, 110
    x0 = (W - bw) // 2 if side == "c" else (40 if side == "l" else W - 40 - bw)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x0 + 8, y + 10, x0 + bw + 8, y + bh + 10], 14, fill=(0, 0, 0, 120)); c.paste(sh, (0, 0), sh)
    d.rounded_rectangle([x0, y, x0 + bw, y + bh], 14, fill=(255, 255, 255), outline=(15, 15, 15), width=6)
    ix, iy = x0 + 30, y + 22
    if good: d.line([(ix, iy + 42), (ix + 28, iy + 72), (ix + 80, iy + 6)], fill=(30, 170, 60), width=16, joint="curve")
    else: d.line([(ix + 6, iy + 6), (ix + 70, iy + 72)], fill=(220, 30, 30), width=16); d.line([(ix + 70, iy + 6), (ix + 6, iy + 72)], fill=(220, 30, 30), width=16)
    d.text((x0 + 125, y + bh // 2), t, font=f, fill=(15, 15, 15), anchor="lm")
opt = dict(x.split("=") for x in sys.argv[1:] if x.startswith("--lab"))  # --labtop=l:330 --labbot=r:1120
ts, ty = opt.get("--labtop", "l:300").split(":"); bs, by = opt.get("--labbot", "r:1120").split(":")
label(tl, int(ty), False, ts); label(bl, int(by), True, bs)
c.save(out); print(out)

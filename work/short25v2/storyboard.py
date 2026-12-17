# Storyboard for SHORT 25 v2 (owner 17 Dec: plan first, an image for every scene). Each frame is a real mock-up of the final shot:
# calm room background + HD pose + the handwritten SCORECARD on the wall (text lives in the room, no white label boxes) + caption line.
# usage: python3 short25v2/storyboard.py  -> short25v2/storyboard/sNN.png + storyboard_all.jpg
import os, glob
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f"{HERE}/short25v2"; HD = f"{HERE}/short25/hd"
W, H = 1080, 1920
MARK = f"{HERE}/fonts/permanentmarker.ttf"; CAP = f"{HERE}/fonts/rubik-800.woff2"
INK, RED, GRN = (40, 44, 52), (200, 50, 40), (40, 150, 80)
TEAL, TEAL_D, MAT = (207, 230, 227), (176, 210, 206), (236, 240, 238)   # owner 17 Dec: plain soft teal set (option A)
def bg(n):
    c = Image.new("RGBA", (W, H), TEAL + (255,))
    if n == "bg_floor": ImageDraw.Draw(c).rounded_rectangle([60, int(H * 0.715), W - 60, int(H * 0.745)], 18, fill=MAT + (255,))  # yoga mat
    return c
def wall(c, x0=0.86): ImageDraw.Draw(c).rectangle([int(W * x0), 0, W, H], fill=TEAL_D + (255,))  # flat wall for the wall drills
def put_r(c, im, h, right, feet):  # place a pose by its RIGHT edge (hands touching the wall)
    s = h * H / im.height; put(c, im, h, right - im.width * s / W / 2, feet)
def pose(n, i=0): return Image.open(sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]).convert("RGBA")
def put(c, im, h, cx, feet):  # pose by height (fraction of H), centre x, feet y
    s = h * H / im.height; im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh); w = im.width * 0.45
    d.ellipse([cx * W - w, feet * H - 18, cx * W + w, feet * H + 18], fill=(60, 40, 20, 60)); c.alpha_composite(sh)
    c.alpha_composite(im, (int(cx * W - im.width / 2), int(feet * H - im.height)))
def card(c, rows, ticks=(), x=0.7, y=0.03, w=0.27, zoom=False):  # handwritten scorecard pinned on the wall
    if zoom: x, y, w = 0.12, 0.2, 0.76
    pw, ph = int(W * w), int(W * w * (0.25 + 0.2 * len(rows))); p = Image.new("RGBA", (pw, ph), (252, 250, 243, 255)); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, pw - 1, ph - 1], outline=(200, 194, 180), width=3); f = ImageFont.truetype(MARK, int(pw * 0.085)); ft = ImageFont.truetype(MARK, int(pw * 0.11))
    d.text((pw * 0.08, pw * 0.05), "MY SCORE", font=ft, fill=INK)
    for i, r in enumerate(rows):
        yy = pw * 0.25 + i * pw * 0.2; d.text((pw * 0.08, yy), r, font=f, fill=INK)
        bx = pw * 0.8; d.rectangle([bx, yy + 6, bx + pw * 0.1, yy + 6 + pw * 0.1], outline=INK, width=4)
        if i in ticks: d.line([(bx + 6, yy + pw * 0.08), (bx + pw * 0.045, yy + pw * 0.14), (bx + pw * 0.13, yy - 4)], fill=GRN, width=9)
    p = p.rotate(-2 if not zoom else 1, expand=True, resample=Image.BICUBIC); c.alpha_composite(p, (int(W * x), int(H * y)))
    pin = ImageDraw.Draw(c); px = W * x + p.width / 2; pin.ellipse([px - 12, H * y + 4, px + 12, H * y + 28], fill=RED)
def note(c, text, x, y, size=64, col=INK, rot=-3):  # handwritten marker note in the room
    f = ImageFont.truetype(MARK, size); bb = f.getbbox(text); t = Image.new("RGBA", (bb[2] + 20, bb[3] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((10, 5), text, font=f, fill=col); t = t.rotate(rot, expand=True, resample=Image.BICUBIC); c.alpha_composite(t, (int(x * W - t.width / 2), int(y * H)))
def arrow(c, p0, p1, col=RED):
    d = ImageDraw.Draw(c); d.line([(p0[0] * W, p0[1] * H), (p1[0] * W, p1[1] * H)], fill=col, width=9)
    import math; a = math.atan2(p1[1] * H - p0[1] * H, p1[0] * W - p0[0] * W)
    for s in (2.6, -2.6): d.line([(p1[0] * W, p1[1] * H), (p1[0] * W + 40 * math.cos(a + s), p1[1] * H + 40 * math.sin(a + s))], fill=col, width=9)
def ring(c, sec, x=0.84, y=0.42, r=95):
    d = ImageDraw.Draw(c); X, Y = x * W, y * H; d.ellipse([X - r, Y - r, X + r, Y + r], fill=(255, 255, 255, 235), outline=INK, width=6)
    d.arc([X - r * .8, Y - r * .8, X + r * .8, Y + r * .8], -90, 200, fill=(15, 139, 133), width=14); f = ImageFont.truetype(MARK, 70); d.text((X, Y), str(sec), font=f, fill=INK, anchor="mm")
def caption(c, text):
    f = ImageFont.truetype(CAP, 52); d = ImageDraw.Draw(c); d.text((W / 2, H * 0.92), text, font=f, fill="white", anchor="mm", stroke_width=6, stroke_fill=(25, 28, 32))
ROWS = ["1  SQUAT", "2  WALL", "3  BALANCE", "4  LEG UP"]
SC = []
def scene(desc, say, build): SC.append((desc, say, build))
scene("HOOK. Soft teal set. H relaxed, smiling. Handwritten scorecard pinned at the top.", "Let's do a quick check-up... I failed two the first time.",
      lambda c: (card(c, ROWS), put(c, pose("h_intro"), 0.62, 0.42, 0.9)))
scene("Slow push-in to the scorecard (handwritten, pinned). No label box.", "Stand up, grab a pen, and keep score.", lambda c: card(c, ROWS, zoom=True))
scene("TEST 1. H shows the deep squat slowly. Marker note + arrow at the heels.", "Test one, the deep squat... tiny chair that keeps getting lower.",
      lambda c: (card(c, ROWS), put(c, pose("h_squat"), 0.5, 0.45, 0.9), note(c, "heels flat", 0.78, 0.74, col=GRN), arrow(c, (0.68, 0.8), (0.52, 0.87), GRN), ring(c, 30)))
scene("FAIL. Kabir tips backward (gentle shake). Red marker note.", "If your heels lift... like Kabir here, your ankles are stiff.",
      lambda c: (card(c, ROWS), put(c, pose("k_squat"), 0.55, 0.5, 0.9), note(c, "stiff ankles", 0.5, 0.3, col=RED)))
scene("FIX. H does slow ankle rocks at a flat wall, knee forward and back (2 drawings).", "The fix is easy. Face a wall... ten times, every morning.",
      lambda c: (wall(c), card(c, ROWS, ticks=[0], x=0.03), put_r(c, pose("rock", 1), 0.5, 0.865, 0.9), note(c, "10 x  every morning", 0.42, 0.32, size=56)))
scene("TEST 2. H back flat on the wall, arms like a goal post.", "Test two, the wall test... elbows and your wrists.",
      lambda c: (card(c, ROWS, ticks=[0]), put(c, pose("wall"), 0.62, 0.5, 0.9), note(c, "elbows + wrists touch?", 0.5, 0.25, size=54)))
scene("FAIL. Kabir can't reach the wall. Light joke about the phone.", "...Too much phone time, probably. Mine too.",
      lambda c: (card(c, ROWS, ticks=[0]), put(c, pose("k_wall"), 0.62, 0.5, 0.9), note(c, "tight chest", 0.24, 0.6, col=RED, rot=4)))
scene("FIX. Slow wall slides, arms up and down (2 drawings).", "The fix: slide your arms slowly up the wall... ten a day.",
      lambda c: (card(c, ROWS, ticks=[0, 1]), put(c, pose("wall", 1), 0.66, 0.5, 0.9)))
scene("TEST 3. Very slow push-in on H, one leg, eyes closed. 20 s ring.", "Test three. This one surprises everyone... twenty seconds.",
      lambda c: (card(c, ROWS, ticks=[0, 1]), put(c, pose("h_bal"), 0.64, 0.45, 0.9), ring(c, 20, x=0.82, y=0.4)))
scene("FAIL (humour). Kabir wobbles and tips over. 'Kabir lasted two.'", "Most people wobble in five seconds. Kabir lasted two...",
      lambda c: (card(c, ROWS, ticks=[0, 1]), put(c, pose("k_bal"), 0.66, 0.5, 0.92), note(c, "2 sec!", 0.24, 0.36, size=80, col=RED, rot=6)))
scene("FIX. H brushes his teeth on one leg (smile).", "The fix: brush your teeth on one leg... Free training.",
      lambda c: (card(c, ROWS, ticks=[0, 1, 2]), put(c, pose("h_brush"), 0.64, 0.45, 0.9)))
scene("TEST 4. Floor view, yoga mat. H raises one straight leg slowly.", "Test four. Lie on your back... Can it point straight up?",
      lambda c: (put(c, pose("h_leg"), 0.3, 0.5, 0.72), note(c, "knee straight", 0.7, 0.3, size=58, col=GRN)))
scene("FAIL. Kabir's leg stops halfway.", "If it stops halfway, your hamstrings are tight...",
      lambda c: (put(c, pose("k_leg"), 0.14, 0.5, 0.72), note(c, "tight hamstrings", 0.5, 0.36, col=RED)))
scene("FIX. Towel stretch, slow breathing (gentle zoom).", "The fix: loop a towel around your foot... thirty seconds, each leg.",
      lambda c: (put(c, pose("h_stretch"), 0.3, 0.5, 0.72), note(c, "breathe", 0.72, 0.3, size=64)))
scene("SCORE. Close-up of the scorecard, all ticks in. Friendly, no pressure.", "So, what's your score?... Everyone starts somewhere.",
      lambda c: (card(c, ROWS, ticks=[0, 1, 2, 3], zoom=True), note(c, "4/4 great", 0.5, 0.66, size=60, col=GRN), note(c, "2-3 normal", 0.5, 0.72, size=60), note(c, "0-1 start today", 0.5, 0.78, size=60, col=RED)))
scene("END (humour). H smiles, Kabir sheepish. 'Kabir already said four.'", "Comment your score below... Kabir already said four.",
      lambda c: (card(c, ROWS, ticks=[0, 1, 2, 3]), put(c, pose("h_intro"), 0.56, 0.32, 0.9), put(c, pose("k_base"), 0.52, 0.72, 0.9)))
if __name__ == "__main__":
    os.makedirs(f"{D}/storyboard", exist_ok=True); thumbs = []
    for i, (desc, say, build) in enumerate(SC, 1):
        floor = "Test four" in say or "If it stops" in say or "towel" in say
        c = bg("bg_floor" if floor else "bg_room"); build(c); caption(c, say.split("...")[0][:38]); c.convert("RGB").save(f"{D}/storyboard/s{i:02d}.png")
        t = c.convert("RGB").resize((360, 640), Image.LANCZOS); pane = Image.new("RGB", (380, 900), (255, 255, 255)); pane.paste(t, (10, 10))
        d = ImageDraw.Draw(pane); f = ImageFont.truetype(CAP, 20); fs = ImageFont.truetype(MARK, 19)
        d.text((10, 660), f"SCENE {i}", font=f, fill=(15, 139, 133))
        import textwrap
        y = 690
        for line in textwrap.wrap(desc, 36): d.text((10, y), line, font=fs, fill=INK); y += 24
        y += 6
        for line in textwrap.wrap('"' + say + '"', 38): d.text((10, y), line, font=fs, fill=(120, 120, 120)); y += 24
        thumbs.append(pane)
    cols = 4; rows = (len(thumbs) + cols - 1) // cols; sheet = Image.new("RGB", (cols * 380, rows * 900), (255, 255, 255))
    for i, t in enumerate(thumbs): sheet.paste(t, ((i % cols) * 380, (i // cols) * 900))
    sheet.save(f"{D}/storyboard_all.jpg", quality=88); print(len(SC), "scenes")

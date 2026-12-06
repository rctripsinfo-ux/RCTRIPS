# H puppet rig (side view, facing right): cut-out parts with joint pivots, forward kinematics, cubic-eased keyframes.
# Parts come from rig/parts/parts_side.png (Codex parts sheet) -> p00..p11. usage: python3 rig/rig.py demo out.mp4
import math, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + "/parts"
# piece: file, pivot (rel x,y), child joint (rel x,y)  [bone = pivot -> child]
P = {
 "head":  ("p00", (0.52, 0.90), (0.52, 0.10)),
 "torso": ("p01", (0.50, 0.86), (0.47, 0.16)),   # hip -> shoulder
 "uarmF": ("p02", (0.50, 0.14), (0.50, 0.88)), "uarmB": ("p03", (0.50, 0.14), (0.50, 0.88)),
 "farmF": ("p05", (0.08, 0.40), (0.95, 0.55)), "farmB": ("p04", (0.08, 0.45), (0.95, 0.55)),
 "thighF": ("p06", (0.50, 0.14), (0.50, 0.90)), "thighB": ("p07", (0.50, 0.14), (0.50, 0.90)),
 "shinF": ("p08", (0.50, 0.07), (0.50, 0.94)), "shinB": ("p09", (0.50, 0.07), (0.50, 0.94)),
 "footF": ("p10", (0.30, 0.18), (0.95, 0.80)), "footB": ("p11", (0.30, 0.18), (0.95, 0.80)),
}
NECK = (0.44, 0.05)   # on torso
S = 0.78; W, H = 1920, 1080; FLOOR = 950
IMG = {}
for k, (f, pv, ch) in P.items():
    im = Image.open(f"{D}/{f}.png").convert("RGBA"); im = im.resize((int(im.width * S), int(im.height * S)), Image.LANCZOS)
    if k.endswith("B") and k != "torso":  # far side: a bit darker for depth
        r, g, b, a = im.split(); dark = Image.merge("RGB", (r, g, b)).point(lambda v: int(v * 0.78)); im = Image.merge("RGBA", (*dark.split(), a))
    IMG[k] = im
def rel(k, p): im = IMG[k]; return (p[0] * im.width, p[1] * im.height)
def rest_angle(k):  # screen angle of the bone: 0 = pointing down, +90 = pointing right (forward)
    (px, py), (cx, cy) = rel(k, P[k][1]), rel(k, P[k][2]); return math.degrees(math.atan2(cx - px, cy - py))
REST = {k: rest_angle(k) for k in P}
def length(k): (px, py), (cx, cy) = rel(k, P[k][1]), rel(k, P[k][2]); return math.hypot(cx - px, cy - py)
def put(c, k, joint, ang):
    """draw piece k with its pivot on world point `joint`, bone pointing at screen angle `ang`; return world child joint"""
    im = IMG[k]; px, py = rel(k, P[k][1]); rot = ang - REST[k]  # rotate image CCW by -rot? (screen y down)
    r = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    # where did the pivot land? rotate pivot about image centre the same way PIL does (expand shifts by half size change)
    cx0, cy0 = im.width / 2, im.height / 2; t = math.radians(rot)
    dx, dy = px - cx0, py - cy0; nx = dx * math.cos(t) + dy * math.sin(t); ny = -dx * math.sin(t) + dy * math.cos(t)
    rpx, rpy = r.width / 2 + nx, r.height / 2 + ny
    c.alpha_composite(r, (int(round(joint[0] - rpx)), int(round(joint[1] - rpy))))
    L = length(k); a = math.radians(ang); return (joint[0] + L * math.sin(a), joint[1] + L * math.cos(a))
def bone_end(k, joint, ang): L = length(k); a = math.radians(ang); return (joint[0] + L * math.sin(a), joint[1] + L * math.cos(a))
def pose_draw(c, hip, q):
    """q: torso (lean, + forward), uaF/uaB (upper arm angle), elF/elB (elbow bend, + forward), thF/thB, knF/knB (knee bend >=0), ftF/ftB (foot tilt)"""
    tor = 180 - q["torso"]                     # torso bone points UP (180) leaning forward
    sh = bone_end("torso", hip, tor)
    # far side first
    e = bone_end("uarmB", sh, q["uaB"]); 
    put(c, "uarmB", sh, q["uaB"]); put(c, "farmB", e, q["uaB"] + q["elB"])
    k = bone_end("thighB", hip, q["thB"]); a = bone_end("shinB", k, q["thB"] - q["knB"])
    put(c, "thighB", hip, q["thB"]); put(c, "shinB", k, q["thB"] - q["knB"]); put(c, "footB", a, REST["footB"] + q.get("ftB", 0))
    nx, ny = rel("torso", NECK); hx, hy = rel("torso", P["torso"][1]); t = math.radians(tor - REST["torso"])
    dx, dy = nx - hx, ny - hy; neck = (hip[0] + dx * math.cos(t) + dy * math.sin(t), hip[1] - dx * math.sin(t) + dy * math.cos(t))
    put(c, "head", neck, 180 - q["torso"] * 0.5 + q.get("head", 0)); put(c, "torso", hip, tor)  # head first: shoulders hide the neck stump
    k = bone_end("thighF", hip, q["thF"]); a = bone_end("shinF", k, q["thF"] - q["knF"])
    put(c, "thighF", hip, q["thF"]); put(c, "shinF", k, q["thF"] - q["knF"]); put(c, "footF", a, REST["footF"] + q.get("ftF", 0))
    e = bone_end("uarmF", sh, q["uaF"]); put(c, "uarmF", sh, q["uaF"]); put(c, "farmF", e, q["uaF"] + q["elF"])
def leg_drop(q):  # how far the hip is above the lowest ankle -> keeps feet on the floor
    hip = (0, 0); lows = []
    for s in "FB":
        k = bone_end("thigh" + s, hip, q["th" + s]); a = bone_end("shin" + s, k, q["th" + s] - q["kn" + s]); lows.append(a[1])
    return max(lows)
ANK = 0.0
def eio(p): p = min(1, max(0, p)); return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2
def mix(a, b, p): return {k: a.get(k, 0) + (b.get(k, 0) - a.get(k, 0)) * p for k in set(a) | set(b)}
STAND = dict(torso=0, uaF=8, uaB=-6, elF=14, elB=12, thF=2, thB=-2, knF=2, knB=2)
SQUAT = dict(torso=38, uaF=82, uaB=78, elF=6, elB=6, thF=84, thB=80, knF=112, knB=108, ftF=0, ftB=0)
CROUCH = dict(torso=25, uaF=-35, uaB=-40, elF=20, elB=20, thF=50, thB=46, knF=80, knB=76)
JUMP = dict(torso=-4, uaF=165, uaB=160, elF=10, elB=10, thF=10, thB=-8, knF=25, knB=35)
POINT = dict(torso=-3, uaF=112, uaB=-8, elF=-6, elB=14, thF=2, thB=-2, knF=2, knB=2, head=-6)
WAVE0 = dict(torso=0, uaF=150, uaB=-6, elF=-35, elB=12, thF=2, thB=-2, knF=2, knB=2, head=-4)
WAVE1 = dict(WAVE0, elF=10)
def walk(ph, amp=1.0):
    s = math.sin(ph); c2 = math.sin(ph + math.pi)
    return dict(torso=4, uaF=-22 * s * amp, uaB=22 * s * amp, elF=18 + 10 * max(0, -s), elB=18 + 10 * max(0, s),
                thF=26 * s * amp, thB=26 * c2 * amp, knF=8 + 45 * max(0, math.sin(ph - 1.3)) * amp, knB=8 + 45 * max(0, math.sin(ph + math.pi - 1.3)) * amp)
FPS, DUR = 30, 15.0
def frame(t):
    c = Image.new("RGBA", (W, H), (221, 239, 237, 255)); d = ImageDraw.Draw(c)
    d.rectangle([0, FLOOR, W, H], fill=(196, 224, 221, 255)); d.line([0, FLOOR, W, FLOOR], fill=(150, 196, 191, 255), width=4)
    x = 960; jump = 0
    if t < 4.6:  # walk in
        p = eio(t / 4.6) * 0.15 + (t / 4.6) * 0.85; x = -250 + (960 + 250) * p; q = walk(t * 2 * math.pi * 1.05)
        if t > 3.9: q = mix(q, STAND, eio((t - 3.9) / 0.7))
    elif t < 7.0:  # wave
        u = t - 4.6
        if u < 0.4: q = mix(STAND, WAVE0, eio(u / 0.4))
        elif u < 2.0: w = (math.sin((u - 0.4) * 2 * math.pi * 2.2) + 1) / 2; q = mix(WAVE0, WAVE1, w)
        else: q = mix(WAVE0, STAND, eio((u - 2.0) / 0.4))
    elif t < 11.0:  # 2 squats
        u = (t - 7.0) % 2.0; p = eio(u / 1.0) if u < 1.0 else eio((2.0 - u) / 1.0); q = mix(STAND, SQUAT, p)
    elif t < 13.0:  # point forward
        u = t - 11.0; q = mix(STAND, POINT, eio(u / 0.5)) if u < 1.5 else mix(POINT, STAND, eio((u - 1.5) / 0.5))
    else:  # crouch + jump + land
        u = t - 13.0
        if u < 0.5: q = mix(STAND, CROUCH, eio(u / 0.5))
        elif u < 1.2: v = (u - 0.5) / 0.7; q = mix(CROUCH, JUMP, eio(min(1, v * 2.5))); jump = 260 * math.sin(math.pi * v)
        elif u < 1.6: q = mix(CROUCH, STAND, 0) if u < 1.35 else mix(CROUCH, STAND, eio((u - 1.35) / 0.25))
        else: q = STAND
        if 1.2 <= u < 1.35: q = mix(JUMP, CROUCH, eio((u - 1.2) / 0.15))
    for k in ("ftF", "ftB", "head"): q.setdefault(k, 0)
    foot_h = IMG["footF"].height * (1 - P["footF"][1][1]) * 0.85
    hip_y = FLOOR - foot_h - leg_drop(q) - jump; hip = (x, hip_y)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sc = max(0.4, 1 - jump / 400)
    ImageDraw.Draw(sh).ellipse([x - 170 * sc, FLOOR - 18 * sc, x + 190 * sc, FLOOR + 14 * sc], fill=(0, 0, 0, 70)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    pose_draw(c, hip, q); return c.convert("RGB")
if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "rig_demo.mp4"
    if sys.argv[1:2] == ["still"]:
        for t in (1.0, 5.5, 8.0, 11.8, 14.0): frame(t).resize((960, 540)).save(f"{out}_{t}.jpg")
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", out], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)): ff.stdin.write(frame(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("DONE", out)

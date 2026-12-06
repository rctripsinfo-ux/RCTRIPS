# LONG13 v2 "What Happens to Your Muscles on a Rest Day" (owner 6 Dec night): the video is explained by CHARACTER MOVEMENT.
# Mostly white set (a few pastel / night sets), animated props, hand-drawn doodles, and a DIFFERENT caption style + place every
# scene (stack / marker / bubble / note / top / tape / chalk), never on a body or face. No kinetic text, no labels, no AI scene images.
# usage: LUFS=-14 python3 long13d/long13v2_plan.py [t0 t1]
import os, sys; HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); sys.path.insert(0, f"{HERE}/long13")
import long13_plan as L
L.SPR_D = f"{HERE}/long13d/spr"
from director import render
S = L.S
def SPR(n, **k):  # missing sheet (Codex still busy) -> loud warning + stand-in, so previews still render
    import glob as _g
    if not _g.glob(f"{L.SPR_D}/{n}/f*.png"): print("MISSING SPRITE", n); n = "flex"
    return L.SPR(n, **k)
D = f"{HERE}/long13d/img"
WHITE, CREAM, MINT, BLUSH, SKY, NIGHT, BUTTER = (255, 255, 255), (250, 244, 232), (226, 244, 238), (251, 233, 229), (228, 239, 251), (26, 32, 56), (255, 246, 214)
def CAM(z0=1.0, z1=1.05, f0=(.5, .5), f1=None): return dict(layers=[], keys=[(0, z0, *f0), ("E", z1, *(f1 or f0))])
def BGD(n, z1=1.08): return dict(layers=[dict(at=0, w=1.0, x=0.5, y=0.5, asset=f"{D}/{n}.png", z=-1, puppet=False, breathe=False)], keys=[(0, 1.0, .5, .5), ("E", z1, .5, .5)])
def BLOB(x, col="teal", y=0.5, w=0.36, **k): return dict(at=k.pop("at", 0), w=w, x=x, y=y, asset=f"{D}/blob_{col}.png", puppet=False, breathe=False, **k)
def SHD(x, feet=0.88, w=0.2): return dict(at=0, w=w, x=x, y=feet, asset=f"{D}/shadow.png", puppet=False, breathe=False)
Y, HH = 0.52, 0.72
def HOLD(seq, n=200): return list(seq) + [seq[-1]] * n   # play once, then hold the last drawing (LOOP() for cycles)
def CH(n, x, seq, fps=4, y=Y, h=HH, deco="teal", **k):  # character + soft circle + floor shadow
    seq = HOLD(seq) if len(seq) < 60 else seq
    out = [] if deco is None else [BLOB(x, deco, y=y, w=h * 0.5), SHD(x, y + h / 2 - 0.01, h * 0.28)]
    return out + [SPR(n, fps=fps, x=x, y=y, h=h, seq=seq, **k)]
def PR(n, x, y, h, seq, fps=4, **k): return SPR(n, fps=fps, x=x, y=y, h=h, seq=HOLD(seq) if len(seq) < 60 else seq, **k)
def C(kind, x, y, **st): return dict(cap_side=(x, y), cap_style=dict(kind=kind, **st))
def SC_(text, base, sfx=(), extra=(), cap=None, **k):
    if base.get("set"): k["set"] = base["set"]   # pastel / night set per scene
    return S(text, base, [], list(sfx), extra=list(extra), **(cap or {}), **k)
def DO(kind, at, x, y, **k): return dict(kind=kind, at=at, x=x, y=y, color=k.pop("color", (230, 90, 40)), **k)  # hand-drawn marker doodle
LOOP = lambda a, n=24: (a * (200 // len(a) + 1))[:200]   # cycles for the whole scene
SC = [
 # ===== HOOK (approved demo v2 layout, captions now varied) =====
 SC_("It's your rest day.", CAM(), [(0, "es_ticktock2", .4)], CH("sit", 0.42, [0, 0, 0, 1, 1, 0]) + [PR("clock", 0.16, 0.76, 0.24, [0, 1, 2, 3], fps=6)], C("stack", 0.8, 0.42)),
 SC_("And you feel guilty.", CAM(1.0, 1.08, (.45, .45)), [("guilty.", "es_boing", .3)], CH("sit", 0.42, [2, 2, 3, 3, 5, 5, 5, 5, 5, 5], deco="red") + [PR("cloud", 0.42, 0.1, 0.16, [0, 1, 0, 1, 2, 1], at="guilty.", enter=("drop", 0.3))],
     C("marker", 0.8, 0.45)),
 SC_("Your gym bag is staring at you.", CAM(), [("staring", "es_squeak", .3)], CH("sit", 0.28, [1, 1, 1, 4, 4, 4, 1, 1, 1], deco="yel") + [PR("bag", 0.6, 0.76, 0.28, [0, 0, 0, 0, 1, 1, 1, 1, 2, 0, 0, 0, 0])],
     C("bubble", 0.82, 0.3, tail="l")),
 SC_("Your friend Kabir is already at the gym. Again.", BGD("bg_gym"), [(0, "es_whoosh", .3), ("Again.", "es_ding", .3)], [SPR("kcurl", fps=6, x=0.62, y=Y, h=0.76, seq=[0, 1, 2, 3, 3, 4, 5, 5])],
     C("tape", 0.3, 0.26), tr="squash"),
 SC_("But here's the twist. Your muscles don't grow in the gym.", CAM(), [("twist.", "es_rise", .3)],
     CH("twist", 0.64, [0, 1, 2, 2, 2, 2, 2, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4], deco="yel") + [PR("bulb", 0.64, 0.08, 0.13, LOOP([2, 3], 14), fps=5, at="twist.", until="Your", enter=("pop", 0.25))],
     C("stack", 0.22, 0.45), tr="squash"),
 SC_("They grow on days like today.", CAM(), [("grow", "es_rise", .3), ("today.", "es_ding", .3)], CH("stretch", 0.36, [0, 1, 2, 2, 2, 3, 4, 4, 4, 4, 4], y=0.47, h=0.82) + [PR("plant", 0.6, 0.73, 0.3, [0, 1, 2, 3, 4, 5, 5, 5, 5, 5], fps=3)],
     C("note", 0.84, 0.36)),
 SC_("So let's go inside your muscle and watch it happen, hour by hour.", CAM(1.0, 1.25, (.5, .5), (.8, .5)), [("inside", "es_rise", .3), ("hour", "es_whoosh2", .3)],
     CH("come", 0.2, [0, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]) + [PR("armdoor", 0.82, 0.5, 0.78, [0, 0, 0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3], fps=3)],
     C("top", 0.5, 0.1)),
 # ===== DAMAGE =====
 SC_("Hour zero. You just finished your workout.", CAM(), [(0, "es_tick", .3), ("finished", "es_thud", .3)],
     CH("pump", 0.6, [0, 1, 0, 1, 0, 1, 0, 1], deco="red") + [PR("clock", 0.2, 0.3, 0.22, [0, 1, 2, 3], fps=8, enter=("pop", 0.25))], C("marker", 0.24, 0.66)),
 SC_("From the outside, you look pumped.", CAM(1.0, 1.15, (.5, .45)), [("pumped.", "pec_bounce", .3)], CH("pump", 0.5, [2, 3, 3, 4, 4, 3, 3, 4, 4], h=0.82, y=0.47),
     C("stack", 0.82, 0.4), particles=[dict(at="pumped.", x=0.5, y=0.3, spread=0.5)]),
 SC_("From the inside, it looks like this.", CAM(), [("inside,", "es_whoosh", .3), ("this.", "es_pop", .3)], CH("magnify", 0.3, [0, 1, 1, 2, 3, 3, 4, 4, 4]) + [PR("wall", 0.72, 0.62, 0.42, [0], at="this.", enter=("pop", 0.3))],
     C("bubble", 0.6, 0.18, tail="l")),
 SC_("Tiny tears in the muscle fibers.", dict(CAM(1.0, 1.12, (.5, .55)), set=CREAM), [("tears", "bone_crack", .3)], [PR("wall", 0.5, 0.56, 0.62, [0, 0, 1, 1, 1, 1, 2, 2, 2, 2], fps=3)],
     C("tape", 0.5, 0.12), scribbles=[DO("circle", "fibers.", 0.5, 0.52, rx=0.2, ry=0.14)]),
 SC_("That's not bad. That's the signal.", CAM(), [("signal.", "gold_bell", .25)], CH("point", 0.32, [0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3]) + [PR("siren", 0.72, 0.62, 0.3, LOOP([0, 1, 2, 3], 30), fps=8, at="signal.", enter=("pop", 0.25))],
     C("stack", 0.72, 0.25, size=100)),
 SC_("Your body reads it as: we need to get stronger, fast.", dict(CAM(), set=BUTTER), [("stronger,", "es_rise", .3)], CH("megaphone", 0.38, LOOP([0, 1, 2, 1, 3, 4, 5, 4], 20), fps=5),
     C("bubble", 0.78, 0.25, tail="l", maxw=0.3), shake=[("fast.", .02)]),
 SC_("And then the crew shows up.", CAM(), [(0, "es_whoosh2", .3), ("crew", "running", .3)],
     [dict(SPR("march", fps=10, x=0.5, y=0.6, h=0.6, dur=8), track=[(0, -0.15, 0.6), (1.4, 0.55, 0.6)]), dict(SPR("march", fps=10, x=0.3, y=0.66, h=0.5, dur=8), track=[(0.2, -0.2, 0.66), (1.6, 0.3, 0.66)])],
     C("marker", 0.8, 0.22)),
 # ===== CLEANUP =====
 SC_("Hour one. First job: clean up the mess.", CAM(), [(0, "es_tick", .3), ("clean", "es_swish", .3)], CH("sweep", 0.55, LOOP([0, 1, 2, 3, 4, 3, 2, 1], 24), fps=6, deco="yel") + [PR("wall", 0.18, 0.66, 0.3, [2])],
     C("note", 0.82, 0.26)),
 SC_("This is inflammation, and it's normal.", CAM(1.0, 1.1, (.4, .5)), [("normal.", "es_ding", .3)], CH("talk", 0.32, LOOP([0, 1, 2, 3, 4, 5], 24), fps=6, h=0.7),
     C("stack", 0.78, 0.42), scribbles=[DO("check", "normal.", 0.78, 0.78, size=0.05, color=(40, 170, 90))]),
 SC_("Extra blood rushes in, bringing helpers.", dict(CAM(), set=BLUSH), [(0, "whistle_up", .25), ("helpers.", "es_pop", .3)],
     [dict(PR("ambulance", 0.5, 0.62, 0.34, LOOP([0, 1, 2, 3], 40), fps=10), track=[(0, -0.25, 0.62), (2.2, 0.55, 0.62)])], C("top", 0.5, 0.14)),
 SC_("That's why your muscle feels tight and a little swollen.", CAM(1.0, 1.12, (.45, .4)), [("swollen.", "es_boing", .3)], CH("swell", 0.4, [0, 1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 5], fps=3),
     C("marker", 0.8, 0.5), scribbles=[DO("circle", "swollen.", 0.3, 0.38, rx=0.07)]),
 SC_("Taking painkillers every single time? Not always a good idea.", CAM(), [("painkillers", "click_soft", .3), ("Not", "es_error", .3)],
     CH("nofinger", 0.62, [0, 0, 0, 1, 2, 3, 2, 1, 2, 3, 2, 1, 2, 3, 4, 5, 5, 5], fps=4, deco="red"), C("bubble", 0.25, 0.3, tail="r", maxw=0.3)),
 SC_("The cleanup is part of the repair.", dict(CAM(), set=MINT), [("repair.", "es_ding", .3)], CH("sweep", 0.3, LOOP([0, 1, 2, 3], 16), fps=6, deco=None) + CH("hammer", 0.7, LOOP([0, 1, 2, 3, 4, 5], 18), fps=6, deco=None, h=0.6, y=0.58),
     C("tape", 0.5, 0.12)),
 # ===== REBUILD =====
 SC_("Hour six. Now the real construction starts.", CAM(1.0, 1.08), [(0, "es_tick", .3), ("construction", "hammer", .3)], CH("hammer", 0.36, LOOP([0, 1, 2, 3, 4, 5], 30), fps=8, deco="yel", h=0.62, y=0.57) + [PR("wall", 0.75, 0.64, 0.34, [2, 2, 3])],
     C("stack", 0.8, 0.24, size=96)),
 SC_("Special repair cells wake up next to the fibers.", dict(CAM(), set=CREAM), [("wake", "stretch", .3)], CH("wake", 0.5, [0, 0, 1, 2, 3, 3, 4, 5, 5, 5, 5], fps=3, h=0.66, y=0.55, deco=None),
     C("marker", 0.5, 0.1, maxw=0.6)),
 SC_("They join the damaged fibers and make them thicker.", CAM(1.0, 1.15, (.6, .55)), [("thicker.", "es_rise", .3)], CH("hammer", 0.28, LOOP([0, 1, 2], 18), fps=6, h=0.55, y=0.6, deco=None) + [PR("wall", 0.66, 0.6, 0.48, [2, 2, 3, 3, 3, 4, 4, 4, 4], fps=2)],
     C("note", 0.84, 0.22, size=78, maxw=0.25)),
 SC_("But they need building material.", CAM(), [("material.", "es_pop", .3)], CH("idle", 0.5, [0, 1, 2, 2, 3, 3], fps=3, deco="teal"), C("bubble", 0.8, 0.25, tail="l", maxw=0.25)),
 SC_("Protein.", CAM(1.0, 1.2), [("Protein.", "es_ding", .3)], CH("flex", 0.5, [0, 1, 2, 2, 2], fps=6, h=0.82, y=0.47, deco="yel"), C("stack", 0.83, 0.42, size=150)),
 SC_("Eggs, dal, paneer, chicken, milk.", dict(CAM(), set=BUTTER), [("Eggs,", "es_pop", .3), ("dal,", "es_pop", .3), ("paneer,", "es_pop", .3), ("chicken,", "es_pop", .3), ("milk.", "es_pop", .3)],
     [PR("food", x, 0.55, 0.26, [i], at=w, enter=("pop", 0.25)) for i, (x, w) in enumerate([(0.14, "Eggs,"), (0.32, "dal,"), (0.5, "paneer,"), (0.68, "chicken,"), (0.86, "milk.")])],
     C("top", 0.5, 0.2)),
 SC_("Every meal is a delivery truck.", CAM(), [(0, "whoosh_big", .3), ("truck.", "desk_bell", .3)],
     [dict(PR("truck", 0.5, 0.64, 0.36, LOOP([0, 1, 2, 3], 40), fps=10), track=[(0, -0.25, 0.64), (2.0, 0.5, 0.64)])], C("tape", 0.5, 0.18)),
 SC_("Skip protein, and the workers just stand there.", dict(CAM(), set=CREAM), [("Skip", "whistle_down", .3), ("stand", "bruh", .3)], CH("idle", 0.36, LOOP([0, 1, 2, 3, 4, 5], 18), fps=3, deco=None) + CH("idle", 0.66, LOOP([3, 4, 5, 0, 1, 2], 18), fps=3, deco=None, h=0.62, y=0.57),
     C("marker", 0.5, 0.1, maxw=0.6)),
 SC_("Muscle building is highest in the first day after training,", CAM(), [("highest", "es_rise", .3)], CH("point", 0.26, [0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3], h=0.66, y=0.55) + [PR("gauge", 0.68, 0.5, 0.42, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], enter=("pop", 0.3))],
     C("note", 0.7, 0.86, size=60, maxw=0.45)),
 SC_("and for beginners it can stay high for up to two days.", CAM(), [("two", "es_ding", .3)], CH("talk", 0.68, LOOP([0, 1, 2, 3, 4, 5], 24), fps=6, h=0.7) + [PR("gauge", 0.28, 0.42, 0.36, [0, 0, 0, 1, 1, 1, 1, 1], fps=2)],
     C("stack", 0.28, 0.82, size=70)),
 # ===== NIGHT =====
 SC_("Now the most important shift: sleep.", dict(CAM(1.0, 1.1), set=NIGHT), [(0, "es_whoosh", .3), ("sleep.", "es_chime", .3)], [PR("sleep", 0.5, 0.58, 0.5, LOOP([0, 1, 2, 3, 2, 1], 24), fps=3)],
     C("chalk", 0.5, 0.15)),
 SC_("In deep sleep, your body releases growth hormone.", dict(CAM(1.0, 1.12, (.4, .55)), set=NIGHT), [("growth", "sparkle", .3)], [PR("sleep", 0.36, 0.6, 0.46, LOOP([0, 1, 2, 3, 2, 1], 30), fps=3)],
     C("chalk", 0.78, 0.4, maxw=0.3), particles=[dict(at="growth", x=0.36, y=0.4, spread=0.3, color=(255, 214, 79))]),
 SC_("The foreman yells: double speed!", dict(CAM(), set=BUTTER), [("yells:", "whistle_tweet", .3), ("double", "es_whoosh2", .3)],
     CH("megaphone", 0.22, LOOP([1, 2, 3, 4], 16), fps=6, h=0.66, y=0.55, deco=None) + [dict(SPR("run", fps=14, x=0.5, y=0.66, h=0.46, dur=8), at="double", track=[("double", 0.35, 0.66), ("speed!", 1.2, 0.66)])],
     C("bubble", 0.62, 0.2, tail="l", maxw=0.3), shake=[("speed!", .02)]),
 SC_("Eight hours of sleep, full crew.", CAM(), [("full", "es_cheer", .25)], [dict(SPR("march", fps=10, x=0.5, y=0.6, h=0.5, dur=8), track=[(0, -0.2, 0.62), (1.2, xx, 0.62)]) for xx in (0.25, 0.5, 0.75)],
     C("tape", 0.5, 0.14)),
 SC_("Five hours? Half the crew goes home.", dict(CAM(), set=CREAM), [("Half", "sad_sting", .3)], [SPR("march", fps=1, x=0.72, y=0.62, h=0.5, seq=[0], dur=8), dict(SPR("leave", fps=8, x=0.42, y=0.62, h=0.5, dur=8), track=[("Half", 0.42, 0.62), ("home.", -0.2, 0.62)], track_ease=False)],
     C("marker", 0.5, 0.12)),
 SC_("Your phone at midnight is stealing your gains.", dict(CAM(), set=NIGHT), [("stealing", "shush", .3)], [PR("phone", 0.3, 0.58, 0.5, LOOP([0, 1, 2, 3], 24), fps=3), dict(PR("thief", 0.6, 0.66, 0.4, LOOP([0, 1, 2, 3, 4, 5], 40), fps=8), at="stealing", track=[("stealing", 0.45, 0.66), ("gains.", 1.15, 0.66)])],
     C("chalk", 0.72, 0.18)),
 # ===== SORE =====
 SC_("Hour twenty four. Morning. You try to walk down the stairs.", dict(CAM(), set=SKY), [("Morning.", "birds", .3), ("stairs.", "ouch", .3)], CH("stairs", 0.42, LOOP([0, 1, 2, 3, 4, 5], 30), fps=4, deco=None),
     C("note", 0.82, 0.3, maxw=0.25)),
 SC_("That's the soreness, and it often peaks after one or two days.", CAM(), [("soreness,", "ouch", .3)], [dict(SPR("sore", fps=6, x=0.5, y=Y, h=HH, dur=10), track=[(0, 0.1, Y), (4.5, 0.6, Y)], track_ease=False)],
     C("stack", 0.83, 0.4, size=86), shake=[("soreness,", .01)]),
 SC_("Soreness doesn't mean the workout was good. It's just a noisy repair.", CAM(1.0, 1.08), [("noisy", "hammer", .3)], CH("think", 0.3, [0, 1, 2, 2, 2, 3, 4, 4, 4, 4], fps=3) + CH("hammer", 0.72, LOOP([0, 1, 2, 3, 4, 5], 24), fps=8, at="noisy", deco=None, h=0.56, y=0.6),
     C("bubble", 0.6, 0.18, tail="l", maxw=0.32)),
 SC_("And the worst thing you can do? Lie on the couch all day.", dict(CAM(1.0, 1.15), set=BLUSH), [("worst", "es_rise", .2), ("couch", "es_boing", .3)], [PR("couch", 0.42, 0.58, 0.62, [0, 0, 1, 1, 2, 2, 3, 3, 3, 3], fps=2)],
     C("marker", 0.82, 0.3, maxw=0.28), scribbles=[DO("arrow", "couch", 0.72, 0.42, x1=0.56, y1=0.52)]),
 SC_("A light walk brings more blood to the site.", CAM(), [("walk", "es_swish", .3)], [dict(SPR("walkhappy", fps=8, x=0.5, y=Y, h=HH, dur=10), track=[(0, -0.1, Y), (3.5, 0.55, Y)], track_ease=False), SHD(0.5)],
     C("top", 0.5, 0.1)),
 SC_("More blood, more deliveries, faster repair.", dict(CAM(), set=MINT), [("blood,", "es_pop", .3), ("deliveries,", "whoosh_big", .3), ("faster", "es_whoosh", .3)],
     [dict(PR("truck", 0.5, 0.62, 0.3, LOOP([0, 1, 2, 3], 40), fps=12), at="deliveries,", track=[("deliveries,", -0.2, 0.62), ("faster", 1.2, 0.62)]), PR("wall", 0.75, 0.62, 0.32, [2, 3], at="faster")],
     C("stack", 0.22, 0.4, size=96)),
 SC_("Meanwhile, your fuel tanks refill.", CAM(), [("refill.", "swoosh_up", .3)], CH("point", 0.3, [0, 1, 2, 3, 3, 3, 3, 3]) + [PR("tank", 0.7, 0.58, 0.46, [0, 1, 2, 3, 4, 4, 4], fps=2, at="fuel")],
     C("tape", 0.7, 0.14)),
 SC_("Rice, roti, fruit. That's the fuel for your next workout.", dict(CAM(), set=BUTTER), [("Rice,", "es_pop", .3), ("roti,", "es_pop", .3), ("fruit.", "es_pop", .3)],
     [PR("carbs", x, 0.5, 0.3, [i], at=w, enter=("pop", 0.25)) for i, (x, w) in enumerate([(0.2, "Rice,"), (0.5, "roti,"), (0.8, "fruit.")])], C("marker", 0.5, 0.84, maxw=0.7)),
 SC_("Train on empty tanks, and you're running on fumes.", CAM(), [("fumes.", "out_of_breath", .3)], [dict(SPR("fumes", fps=5, x=0.5, y=Y, h=HH, dur=10), track=[(0, 0.15, Y), (3.5, 0.55, Y)], track_ease=False), PR("tank", 0.83, 0.62, 0.3, [0])],
     C("bubble", 0.25, 0.18, tail="r", maxw=0.3)),
 # ===== BATTERY =====
 SC_("There's one more system people forget: your nervous system.", dict(CAM(1.0, 1.1), set=NIGHT), [("nervous", "electric", .3)], [PR("nerves", 0.4, Y, HH, LOOP([0, 1, 2, 3, 2, 1], 30), fps=6, at="nervous", enter=("pop", 0.3))],
     C("chalk", 0.78, 0.4, maxw=0.3)),
 SC_("It's the power grid that tells your muscles to fire.", dict(CAM(), set=NIGHT), [("fire.", "electric", .3)], [PR("nerves", 0.62, Y, HH, LOOP([0, 1, 2, 3], 30), fps=8)],
     C("chalk", 0.25, 0.35, maxw=0.3), shake=[("fire.", .015)]),
 SC_("Heavy training drains it.", CAM(), [("drains", "whistle_down", .3)], CH("heavy", 0.36, [0, 1, 2, 3, 3, 4, 4, 5], fps=3, deco="red") + [PR("battery", 0.74, 0.5, 0.34, [0, 1, 2, 3, 4, 4], fps=2)],
     C("stack", 0.74, 0.86, size=80)),
 SC_("Rest recharges it.", dict(CAM(), set=MINT), [("recharges", "level_start", .3)], [PR("hammock", 0.38, 0.58, 0.5, LOOP([0, 1, 2, 3, 2, 1], 18), fps=3), PR("battery", 0.78, 0.5, 0.34, [4, 3, 2, 1, 0, 0], fps=2)],
     C("note", 0.78, 0.15, size=64)),
 SC_("That's why after a rest day, the same weight suddenly feels lighter.", CAM(1.0, 1.1), [("lighter.", "es_ding", .3)], CH("easy", 0.38, LOOP([0, 1, 2, 3, 2, 1], 24), fps=4, deco="teal"),
     C("marker", 0.8, 0.4, maxw=0.3), particles=[dict(at="lighter.", x=0.38, y=0.2, spread=0.3)]),
 # ===== FLOOR =====
 SC_("Hour forty eight. Something amazing happened.", dict(CAM(1.0, 1.1), set=BUTTER), [("amazing", "sparkle", .3)], CH("magnify", 0.3, [0, 1, 2, 3, 3, 3, 3, 3]) + [PR("wall", 0.72, 0.62, 0.42, [4], at="amazing", enter=("pop", 0.3))],
     C("tape", 0.5, 0.12), particles=[dict(at="amazing", x=0.72, y=0.45, spread=0.3, color=(255, 190, 40))]),
 SC_("The crew didn't just fix the damage. They built a little extra, just in case.", CAM(1.0, 1.1, (.6, .5)), [("extra,", "whistle_up", .3)], [PR("building", 0.62, 0.5, 0.82, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 4, 4], fps=1.2)] + CH("hammer", 0.18, LOOP([0, 1, 2], 20), fps=6, deco=None, h=0.45, y=0.66),
     C("stack", 0.2, 0.3, size=72)),
 SC_("Coaches call it supercompensation.", CAM(), [("supercompensation.", "es_ding", .3)], CH("talk", 0.28, LOOP([0, 1, 2, 3, 4, 5], 18), fps=6, h=0.66, y=0.55), C("note", 0.7, 0.4, size=74, maxw=0.45)),
 SC_("Train, rest, come back stronger.", dict(CAM(), set=SKY), [("Train,", "es_thud", .3), ("rest,", "es_chime", .3), ("stronger.", "pec_bounce", .3)],
     [SPR("heavy", fps=4, x=0.18, y=0.56, h=0.5, seq=[1, 2, 3], until="rest,"), SPR("sleep", fps=3, x=0.5, y=0.62, h=0.34, seq=[0, 1, 2, 3], at="rest,", enter=("pop", 0.25)),
      SPR("flexbig", fps=4, x=0.82, y=0.54, h=0.6, seq=[0, 1, 2, 3, 4, 5], at="stronger.", enter=("pop", 0.25))],
     C("top", 0.5, 0.1), scribbles=[DO("arrow", "rest,", 0.28, 0.6, x1=0.38, y1=0.6), DO("arrow", "stronger.", 0.62, 0.6, x1=0.72, y1=0.6)]),
 SC_("That extra floor is your progress.", CAM(1.0, 1.15, (.5, .4)), [("progress.", "es_cheer", .25)], [PR("building", 0.4, 0.5, 0.82, [4])] + CH("flexbig", 0.78, [2, 3, 4, 4, 5, 5], fps=3, h=0.6, y=0.58, deco=None),
     C("marker", 0.78, 0.14), scribbles=[DO("circle", "extra", 0.4, 0.22, rx=0.1, ry=0.07)]),
 # ===== KABIR =====
 SC_("Now let's check on Kabir. Kabir trains every single day. Hard.", BGD("bg_gym"), [(0, "es_whoosh", .3), ("Hard.", "es_thud", .3)], [SPR("ktrain", fps=4, x=0.6, y=Y, h=0.76, seq=LOOP([0, 1, 2, 3, 4, 5], 30))],
     C("tape", 0.27, 0.3, maxw=0.3), tr="squash"),
 SC_("Every day, the crew starts fixing, and every day, a new wave of damage arrives.", CAM(), [("wave", "concrete_break", .3)], CH("hammer", 0.3, LOOP([0, 1, 2, 3, 4, 5], 30), fps=6, deco=None, h=0.55, y=0.6) + [PR("wall", 0.7, 0.62, 0.4, [3, 3, 3, 3, 3, 2, 2, 2, 2, 2], fps=1.5)],
     C("stack", 0.7, 0.2, size=70), shake=[("wave", .025)]),
 SC_("The building never gets its new floor. His numbers stall. His joints ache. He's always tired.", CAM(1.0, 1.1), [("ache.", "ouch", .3), ("tired.", "sad_sting", .3)],
     [SPR("ktired", fps=2, x=0.36, y=0.55, h=0.66, seq=[0, 1, 2, 3, 4, 5]), SHD(0.36, 0.88, 0.2), PR("battery", 0.78, 0.5, 0.3, [4], at="tired.", enter=("pop", 0.25))],
     C("bubble", 0.75, 0.2, tail="l", maxw=0.3)),
 SC_("One day, the whole thing starts to wobble.", dict(CAM(), set=CREAM), [("wobble.", "shiver", .3)], [PR("tower", 0.5, 0.5, 0.82, LOOP([0, 1, 0, 2, 0, 1, 2, 3], 16), fps=4)], C("marker", 0.82, 0.3, maxw=0.25), shake=[("wobble.", .02)]),
 SC_("That's what too much training with too little rest looks like.", CAM(), [("little", "sad_sting", .3)], [SPR("ktired", fps=2, x=0.62, y=0.55, h=0.66, seq=[5, 4, 5, 4]), SHD(0.62)], C("note", 0.22, 0.4, size=64, maxw=0.3)),
 SC_("More is not always better. Recovered is better.", dict(CAM(), set=MINT), [("Recovered", "es_ding", .3)], CH("flexbig", 0.5, [0, 1, 2, 3, 3, 4, 4, 5], fps=3, deco="teal"),
     C("stack", 0.82, 0.42, size=96), scribbles=[DO("check", "Recovered", 0.18, 0.4, size=0.06, color=(40, 170, 90))]),
 # ===== PLAN =====
 SC_("So what should a perfect rest day look like?", CAM(1.0, 1.08), [("perfect", "es_rise", .3)], CH("think", 0.5, [0, 1, 2, 2, 3, 4, 5, 5], fps=3, deco="yel"), C("bubble", 0.82, 0.22, tail="l", maxw=0.25)),
 SC_("Number one: protein at every meal, about one point six grams per kilo of body weight a day.", dict(CAM(), set=BUTTER), [("one:", "es_pop", .3)],
     CH("count", 0.22, [0], fps=1, h=0.66, y=0.55, deco=None) + [PR("food", 0.5 + 0.13 * (i - 1), 0.5, 0.2, [i], at="protein", enter=("pop", 0.25)) for i in range(3)], C("note", 0.62, 0.82, size=60, maxw=0.55)),
 SC_("Number two: sleep seven to nine hours. Phone away, room dark, same time every night.", dict(CAM(1.0, 1.06), set=NIGHT), [("two:", "es_pop", .3), ("Phone", "click", .3)],
     [PR("drawer", 0.38, 0.56, 0.56, [0, 0, 1, 1, 2, 3, 4, 5, 5, 5, 5, 5], fps=1.5)], C("chalk", 0.8, 0.35, maxw=0.28)),
 SC_("Number three: move a little. A walk, light stretching, some easy mobility.", CAM(), [("three:", "es_pop", .3), ("stretching,", "es_swish", .3)],
     [dict(SPR("walkhappy", fps=8, x=0.3, y=Y, h=HH, dur=10), until="light", track=[(0, -0.1, Y), ("light", 0.35, Y)], track_ease=False), SPR("stretchside", fps=3, x=0.4, y=Y, h=HH, seq=LOOP([0, 1, 2, 3, 4, 5], 18), at="light")],
     C("tape", 0.78, 0.3, maxw=0.3)),
 SC_("And number four: plan your rest. Train the same muscle again after about two days. Beginners, three full body days a week is plenty.", CAM(1.0, 1.08), [("four:", "es_pop", .3), ("plenty.", "es_ding", .3)],
     CH("point", 0.2, [0, 1, 2, 3, 3, 3, 3, 3], h=0.66, y=0.55, deco=None) + [PR("calendar", 0.62, 0.42, 0.56, [0, 1, 1, 2, 2, 3, 3, 3, 3, 3], fps=0.7)], C("marker", 0.62, 0.86, maxw=0.6)),
 # ===== END =====
 SC_("So next rest day, don't feel guilty.", dict(CAM(), set=MINT), [("guilty.", "es_ding", .3)], [PR("hammock", 0.42, 0.58, 0.52, LOOP([0, 1, 2, 3, 2, 1], 18), fps=3)], C("stack", 0.82, 0.38)),
 SC_("Your crew is working overtime.", CAM(), [("overtime.", "hammer", .3)], CH("hammer", 0.3, LOOP([0, 1, 2, 3, 4, 5], 24), fps=10, deco=None, h=0.55, y=0.6) + [dict(SPR("run", fps=14, x=0.5, y=0.66, h=0.44, dur=8), track=[(0, -0.1, 0.66), (2.5, 1.1, 0.66)], track_ease=False)],
     C("note", 0.75, 0.22)),
 SC_("You just have to feed them, let them sleep, and get out of their way.", CAM(), [("feed", "es_pop", .3), ("sleep,", "es_pop", .3), ("way.", "es_pop", .3)],
     [PR("food", 0.2, 0.5, 0.26, [3], at="feed", enter=("pop", 0.25)), SPR("sleep", fps=3, x=0.5, y=0.55, h=0.3, seq=LOOP([0, 1, 2, 3], 12), at="sleep,", enter=("pop", 0.25)),
      PR("hammock", 0.8, 0.52, 0.32, [0, 1, 2, 3], fps=3, at="way.", enter=("pop", 0.25))], C("top", 0.5, 0.86)),
 SC_("Rest isn't the opposite of training. It's the part where you actually grow.", dict(CAM(1.0, 1.15, (.5, .45)), set=BUTTER), [("grow.", "es_cheer", .25)],
     CH("flexbig", 0.38, [0, 1, 2, 3, 4, 5, 5, 5], fps=2, h=0.8, y=0.48, deco="yel") + [PR("plant", 0.7, 0.7, 0.34, [0, 1, 2, 3, 4, 5, 5, 5], fps=2)],
     C("marker", 0.75, 0.2, maxw=0.4), particles=[dict(at="grow.", x=0.5, y=0.3, spread=0.5)]),
 SC_("Comment how many rest days you take each week.", CAM(), [("Comment", "es_pop", .3)], CH("phone_type", 0.38, [0, 1, 1, 2, 2, 3, 3, 3], fps=2), C("bubble", 0.78, 0.25, tail="l", maxw=0.28)),
 SC_("And if you're a Kabir, send this to yourself.", CAM(), [("Kabir,", "es_boing", .3), ("yourself.", "es_ding", .3)],
     [SPR("ktired", fps=2, x=0.3, y=0.55, h=0.62, seq=[3, 4]), SHD(0.3)] + CH("wave", 0.72, LOOP([0, 1, 2, 3, 4, 5], 18), fps=6, deco="teal"), C("tape", 0.5, 0.1)),
]
assert [s["text"] for s in SC] == [s["text"] for s in L.SC], "scene text must match the voice"
PLAN = dict(L.PLAN, dir=f"{HERE}/scenes_long13v2", scenes=SC, set=WHITE, side_size=118)
if __name__ == "__main__":
    a = sys.argv[1:]
    render(PLAN, f"{HERE}/final/long13{'-preview' if a else ''}.mp4", **({"t0": float(a[0]), "t1": float(a[1])} if a else {}))

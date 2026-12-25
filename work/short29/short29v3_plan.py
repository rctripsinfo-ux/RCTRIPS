# SHORT 29 v3 "Useless Romanian Deadlifts?" (owner 25 Dec): background PLATES + characters that SLIDE IN and ACT (pose cut-outs),
# real SFX (strain grunt, bone crack, car arrive, door slam), camera zooms into the body part. Plan: short29/PLAN_v3.md
# usage: LUFS=-14 python3 short29/short29v3_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
V, TK = f"{HERE}/short29/v3", f"{HERE}/short25/hd/talk"
INTRO, PALMS, SHRUG, COUNT, CHEST, THUMB, SIDE, SQUAT = range(8)
def F(d, i): return sorted(glob.glob(f"{V}/hd/{d}/f*.png"))[i]
def PLATE(n): return dict(at=0, w=1.0, x=0.5, y=0.5, asset=f"{V}/plate_{n}.png", puppet=False, breathe=False, z=-1)
def SHOT(n): return dict(at=0, w=1.0, x=0.5, y=0.5, asset=f"{HERE}/short29/sb2/{n}.png", puppet=False, breathe=False, z=-1)
def H(pairs, x=0.5, **k): return act([(F("h", i), a) for i, a in pairs], w=0.66, x=x, y=0.474, z=2, **k)        # side view, feet at 0.82
def K(pairs, x=0.5, **k): return act([(F("k", i), a) for i, a in pairs], w=0.536, x=x, y=0.499, z=2, **k)        # Kabir 0.93x H height
def HT(pairs, x=0.5, w=0.746, **k): return act([(sorted(glob.glob(f"{TK}/f*.png"))[i], a) for i, a in pairs], w=w, x=x, y=0.82 - w * 1080 * 1500 / 910 / 2 / 1920, z=2, swap="flip", **k)
def CAR(pairs, **k): return act([(F("car", i), a) for i, a in pairs], w=1.57, x=0.71, y=0.543, z=1, **k)   # real car size (~0.65x H height), rear off-screen right
def RING(at, sec, x=0.8, y=0.17): return dict(at=at, x=x, y=y, r=0.07, dur=3.0, max=sec, unit="sec", color=(15, 139, 133))
CAP = dict(cap_side=(0.5, 0.9), cap_style=dict(kind="big", ink=(255, 255, 255), accent=(255, 214, 79), stroke=9, stroke_fill=(20, 20, 24)))
def SC(text, layers, sfx=(), tr="cut", keys=None, **k): return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, keys=keys or [(0, 1.0, .5, .5), ("E", 1.04, .5, .5)], **k, **CAP)
S = [
 SC("Most people turn Romanian deadlifts into a weird squat.", [PLATE("gym"), K([(0, 0), (1, "into"), (2, "weird")], enter=("slide_r", 0.45), shiver=[("weird", 1.4)])],
    [(0, "whoosh_soft", .3), ("weird", "strain_grunt", .55), ("squat.", "boing", .3)], keys=[(0, 1.0, .5, .5), ("weird", 1.0, .5, .5), ("E", 1.1, .5, .6)]),
 SC("Right now, you're just picking up groceries with bad posture.", [PLATE("mkt"), K([(3, 0), (4, "posture.")], enter=("slide_r", 0.4), shiver=[("picking", 1.6), ("posture.", 0.4)])],
    [(0, "whoosh_soft", .3), ("picking", "strain_grunt", .55), ("posture.", "bone_crack", .8)], tr="whip_l",
    keys=[(0, 1.0, .5, .5), ("posture.", 1.0, .5, .5), ("E", 1.15, .5, .52)]),
 SC("Your hamstrings only stretch when your hips move backward, not when you bend your knees.",
    [H([(0, 0), (1, "hamstrings"), (3, "stretch")], until="not", enter=("slide_l", 0.4)), K([(1, 0), (2, "bend")], at="not", enter=("slide_r", 0.3))],
    [(0, "whoosh_soft", .3), ("stretch", "es_rise", .3), ("not", "es_thud", .3), ("bend", "boing", .3)], tr="whip_r",
    keys=[(0, 1.0, .5, .5), ("stretch", 1.32, .42, .6), ("not", 1.0, .5, .5), ("E", 1.04, .5, .5)]),
 SC("Here's the fix.", [HT([(INTRO, 0)], enter=("fall", 0.35))], [(0, "es_thud", .45), ("fix.", "chime", .4)], tr="squash"),
 SC("Unlock your knees slightly and freeze them there.", [H([(0, 0)], enter=("slide_l", 0.35))], [(0, "whoosh_soft", .3), ("freeze", "es_tick", .35)],
    keys=[(0, 1.0, .5, .5), ("knees", 1.28, .5, .66), ("E", 1.3, .5, .66)]),
 SC("Push your hips straight back like you're closing a car door.",
    [PLATE("park"), CAR([(0, 0), (1, "door.")], enter=("slide_r", 0.6)), H([(0, 0), (1, "back")], x=0.46, at="hips", enter=("slide_l", 0.4), shiver=[("door.", 0.3)])],
    [(0, "car_arrive", .6), ("hips", "whoosh_soft", .3), ("door.", "door_slam", .7)], tr="whip_l",
    keys=[(0, 1.0, .5, .5), ("door.", 1.0, .5, .5), ("E", 1.06, .4, .55)]),
 SC("Slide the weights down your legs for three seconds, stop mid-shin, and stand back up.", [H([(0, 0), (1, "down"), (2, "stop"), (0, "stand")])],
    [("down", "swish", .3), ("stop", "es_ding", .3), ("stand", "swish", .3)], tr="whip_r", rings=[RING("three", 3)],
    keys=[(0, 1.0, .5, .5), ("stop", 1.12, .45, .62), ("stand", 1.0, .5, .5)]),
 SC("Save your back and grow your legs.", [PLATE("gym"), K([(5, 0)], x=0.70, enter=("slide_r", 0.4)), HT([(THUMB, 0)], x=0.22, w=0.56, at="grow", enter=("slide_l", 0.35))],
    [(0, "whoosh_soft", .3), ("grow", "chime", .4)], tr="whip_l"),
 SC("Test this on your next leg day.", [SHOT("s9")], [(0, "whoosh_soft", .3), ("leg", "pop_soft", .35)], tr="squash", keys=[(0, 1.12, .5, .4), ("E", 1.0, .5, .5)]),
]
PLAN = dict(plan(29, S), words=f"{HERE}/voice/short29_cut.words.json", voice=f"{HERE}/voice/short29_cut.wav", dir=f"{HERE}/scenes_s29v3",
            set=(207, 230, 227), music_db=24, sfx_db=18, duck=True, cap_words=2)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short29v3.mp4")

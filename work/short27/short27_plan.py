# SHORT 27 "Useless Tricep Pushdowns? Pin Your Elbows" (owner 22 Dec): ~31 s "Useless X?" format, Ask-Studio script, calm voice,
# soft teal set, caption D, HD action sequences at a cable machine (bad lean + standing nap -> good pinned elbows).
# Storyboard: short27/storyboard.jpg. usage: LUFS=-14 python3 short27/short27_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
HD, TK = f"{HERE}/short27/hd", f"{HERE}/short25/hd/talk"
TEAL = (207, 230, 227)
INTRO, PALMS, SHRUG, COUNT, CHEST, THUMB, SIDE, SQUAT = range(8)
def P(n, i=0): return sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]
def TALK(pairs, **k): return act([(sorted(glob.glob(f"{TK}/f*.png"))[i], a) for i, a in pairs], w=0.68, x=0.5, y=0.385, swap="flip", **k)
def BAD(pairs, **k): return act([(P("bad", i), a) for i, a in pairs], w=0.549, x=0.5, y=0.43, **k)     # bad set drawn ~1.16x bigger: scaled to match
def GOOD(pairs, **k): return act([(P("good", i), a) for i, a in pairs], w=0.489, x=0.5, y=0.401, **k)
def RING(at, sec, x=0.84, y=0.1): return dict(at=at, x=x, y=y, r=0.07, dur=2.0, max=sec, unit="sec", color=(15, 139, 133))
CAP = dict(cap_side=(0.5, 0.865), cap_style=dict(kind="big"))
CALM = [(0, 1.0, .5, .5), ("E", 1.04, .5, .48)]
def SC(text, layers, sfx=(), tr="cut", keys=None, **k): return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, keys=keys or CALM, **k, **CAP)
S = [
 SC("You do tricep pushdowns, but the back of your arms never grow?", [BAD([(0, 0), (1, "pushdowns,"), (0, "back"), (1, "never")])],
    [("pushdowns,", "swish", .25), ("never", "swish", .25), ("grow?", "boing", .3)], keys=[(0, 1.1, .5, .35), ("E", 1.0, .5, .5)]),
 SC("That's the problem.", [BAD([(1, 0)], shiver=[(0, 1.0)])], [(0, "es_thud", .3)]),
 SC("Look at your elbows.", [BAD([(0, 0)])], keys=[(0, 1.0, .5, .5), ("E", 1.15, .55, .4)]),
 SC("They're flaring out, and you're leaning your whole body weight on the bar.", [BAD([(0, 0), (1, "leaning"), (0, "weight"), (1, "bar.")])],
    [("flaring", "swish", .25), ("leaning", "swish", .25)]),
 SC("You're basically doing a standing nap.", [BAD([(2, 0)], shiver=[("nap.", 1.5)])], [("nap.", "boing", .35)], keys=[(0, 1.0, .5, .5), ("E", 1.12, .55, .35)]),
 SC("Pin your elbows tight to your ribs.", [GOOD([(0, 0)], enter=("rise", 0.4))], [("Pin", "chime", .4)], tr="squash", keys=[(0, 1.0, .5, .5), ("E", 1.1, .45, .4)]),
 SC("Keep your chest up, and only move your forearms.", [GOOD([(0, 0), (1, "forearms.")])], [("forearms.", "swish", .25)]),
 SC("Push down, squeeze for one second, and control it back up.", [GOOD([(1, 0), (2, "down,"), (1, "control"), (0, "up.")])],
    [("down,", "pop_soft", .3), ("squeeze", "es_ding", .3), ("control", "es_tick", .3)], rings=[RING("squeeze", 1)]),
 SC("Still elbows, bigger arms.", [GOOD([(0, 0), (1, "elbows,"), (2, "bigger")])], [("bigger", "chime", .4)], keys=[(0, 1.0, .5, .5), ("E", 1.08, .45, .4)]),
 SC("Try it on your next set.", [TALK([(THUMB, 0)], enter=("pop", 0.3))], [(0, "pop_soft", .3)], tr="squash"),
]
PLAN = dict(plan(27, S), words=f"{HERE}/voice/short27_cut.words.json", voice=f"{HERE}/voice/short27_cut.wav", dir=f"{HERE}/scenes_s27", set=TEAL,
            music_db=24, sfx_db=18, duck=True, cap_words=2)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short27.mp4")

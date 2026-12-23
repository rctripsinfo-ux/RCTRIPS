# SHORT 28 "Useless Chest Press? Tuck Your Elbows" (owner 23 Dec): ~32 s "Useless X?" format, Ask-Studio script, calm voice,
# soft teal set, caption D, HD action sequences on a bench (bad flared elbows + chest-on-vacation bubble -> good 45-degree elbows).
# Storyboard: short28/storyboard.jpg. usage: LUFS=-14 python3 short28/short28_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
HD, TK = f"{HERE}/short28/hd", f"{HERE}/short25/hd/talk"
TEAL = (207, 230, 227)
INTRO, PALMS, SHRUG, COUNT, CHEST, THUMB, SIDE, SQUAT = range(8)
def P(n, i=0): return sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]
def TALK(pairs, **k): return act([(sorted(glob.glob(f"{TK}/f*.png"))[i], a) for i, a in pairs], w=0.66, x=0.5, y=0.39, swap="flip", **k)
def BAD(pairs, **k): return act([(P("bad", i), a) for i, a in pairs], w=0.62, x=0.5, y=0.40, **k)
def GOOD(pairs, **k): return act([(P("good", i + 1), a) for i, a in pairs], w=0.515, x=0.5, y=0.40, **k)   # good f00 (dumbbells at the belly) is unused: 0 = tucked bottom, 1 = top
def RING(at, sec, x=0.85, y=0.1): return dict(at=at, x=x, y=y, r=0.07, dur=2.0, max=sec, unit="sec", color=(15, 139, 133))
CAP = dict(cap_side=(0.5, 0.865), cap_style=dict(kind="big"))
CALM = [(0, 1.0, .5, .5), ("E", 1.04, .5, .48)]
def SC(text, layers, sfx=(), tr="cut", keys=None, **k): return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, keys=keys or CALM, **k, **CAP)
S = [
 SC("You do chest press, but your chest never grows?", [BAD([(0, 0), (1, "press,"), (0, "chest"), (1, "grows?")])],
    [("press,", "swish", .25), ("grows?", "boing", .3)], keys=[(0, 1.1, .5, .35), ("E", 1.0, .5, .5)]),
 SC("That's the problem.", [BAD([(1, 0)], shiver=[(0, 1.0)])], [(0, "es_thud", .3)]),
 SC("Look at your elbows.", [BAD([(0, 0)])], keys=[(0, 1.0, .5, .5), ("E", 1.12, .5, .3)]),
 SC("They're flaring straight out to the sides.", [BAD([(0, 0)])], [("flaring", "swish", .25)]),
 SC("Right now, your shoulders are doing all the work while your chest is on vacation.", [BAD([(0, 0), (1, "shoulders"), (0, "work"), (2, "vacation.")])],
    [("shoulders", "swish", .25), ("vacation.", "boing", .35)]),
 SC("Tuck your elbows in to forty-five degrees.", [GOOD([(0, 0)], enter=("rise", 0.4))], [("Tuck", "chime", .4)], tr="squash", keys=[(0, 1.0, .5, .5), ("E", 1.1, .5, .35)]),
 SC("Plant your feet flat on the floor.", [GOOD([(0, 0)])], [("Plant", "es_thud", .3)], keys=[(0, 1.0, .5, .5), ("E", 1.1, .5, .62)]),
 SC("Lower the dumbbells slow to your mid-chest, then press straight up.", [GOOD([(1, 0), (0, "slow"), (1, "press")])],
    [("slow", "es_tick", .3), ("press", "pop_soft", .3)], rings=[RING("Lower", 3)]),
 SC("Better angle, bigger chest.", [GOOD([(0, 0), (1, "bigger")])], [("bigger", "chime", .4)], keys=[(0, 1.0, .5, .5), ("E", 1.08, .5, .35)]),
 SC("Try it on your next set.", [TALK([(THUMB, 0)], enter=("pop", 0.3))], [(0, "pop_soft", .3)], tr="squash"),
]
PLAN = dict(plan(28, S), words=f"{HERE}/voice/short28_cut.words.json", voice=f"{HERE}/voice/short28_cut.wav", dir=f"{HERE}/scenes_s28", set=TEAL,
            music_db=24, sfx_db=18, duck=True, cap_words=2)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short28.mp4")

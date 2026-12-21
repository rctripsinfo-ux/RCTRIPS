# SHORT 26 "Useless Lateral Raises? You're Training Your Neck" (owner 21 Dec): ~30 s "Useless X?" format (best retention 54-55%),
# Ask-Studio script, calm voice, soft teal set, caption D, HD action sequences (bad shrug raise -> drop the weight -> good raise).
# Storyboard: short26/storyboard.jpg. usage: LUFS=-14 python3 short26/short26_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
HD, TK = f"{HERE}/short26/hd", f"{HERE}/short25/hd/talk"
TEAL = (207, 230, 227)
INTRO, PALMS, SHRUG, COUNT, CHEST, THUMB, SIDE, SQUAT = range(8)
def P(n, i=0): return sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]
def TALK(pairs, **k): return act([(sorted(glob.glob(f"{TK}/f*.png"))[i], a) for i, a in pairs], w=0.66, x=0.5, y=0.388, swap="flip", **k)
def BAD(pairs, **k): return act([(P("bad", i), a) for i, a in pairs], w=0.6, x=0.5, y=0.41, **k)
def GOOD(pairs, **k): return act([(P("good", i), a) for i, a in pairs], w=0.759, x=0.5, y=0.41, **k)
def RING(at, sec, x=0.82, y=0.2): return dict(at=at, x=x, y=y, r=0.07, dur=3.0, max=sec, unit="sec", color=(15, 139, 133))
CAP = dict(cap_side=(0.5, 0.865), cap_style=dict(kind="big"))
CALM = [(0, 1.0, .5, .5), ("E", 1.04, .5, .48)]
def SC(text, layers, sfx=(), tr="cut", keys=None, **k): return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, keys=keys or CALM, **k, **CAP)
S = [
 SC("You do lateral raises, but your shoulders stay flat?", [BAD([(0, 0), (1, "raises,"), (2, "shoulders")])],
    [("raises,", "swish", .25), ("shoulders", "boing", .3)], keys=[(0, 1.1, .5, .3), ("E", 1.0, .5, .5)]),
 SC("That's the problem.", [BAD([(2, 0)], shiver=[(0, 1.0)])], [(0, "es_thud", .3)]),
 SC("Look at your traps.", [BAD([(2, 0)])], keys=[(0, 1.0, .5, .5), ("E", 1.15, .5, .3)]),
 SC("You're shrugging the weight up, and your neck is doing all the work.", [BAD([(0, 0), (1, "shrugging"), (2, "weight"), (1, "neck"), (2, "doing")])],
    [("shrugging", "swish", .25), ("neck", "swish", .25)]),
 SC("You're basically doing a weird shrug.", [BAD([(2, 0)], shiver=[("weird", 2.0)])], [("weird", "boing", .35)], keys=[(0, 1.0, .5, .5), ("E", 1.1, .5, .35)]),
 SC("Drop the weight.", [GOOD([(3, 0)], enter=("rise", 0.4))], [("Drop", "es_thud", .35)], tr="squash"),
 SC("Push your hands out toward the walls, not up toward the ceiling.", [GOOD([(0, 0), (1, "hands"), (2, "walls,")])],
    [("out", "swish", .25), ("walls,", "pop_soft", .3)]),
 SC("Stop when your arms hit shoulder height, and lower slow.", [GOOD([(2, 0), (1, "lower"), (0, "slow.")])],
    [("Stop", "es_ding", .3), ("lower", "es_tick", .3)], rings=[RING("lower", 3)]),
 SC("Lighter dumbbells, wider shoulders.", [GOOD([(0, 0), (1, "dumbbells,"), (2, "wider")])], [("wider", "chime", .4)],
    keys=[(0, 1.0, .5, .5), ("E", 1.08, .5, .35)]),
 SC("Try it on your next set.", [TALK([(THUMB, 0)], enter=("pop", 0.3))], [(0, "pop_soft", .3)], tr="squash"),
]
PLAN = dict(plan(26, S), words=f"{HERE}/voice/short26_cut.words.json", voice=f"{HERE}/voice/short26_cut.wav", dir=f"{HERE}/scenes_s26", set=TEAL,
            music_db=24, sfx_db=18, duck=True, cap_words=2)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short26.mp4")

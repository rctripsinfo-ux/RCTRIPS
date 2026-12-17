# SHORT 25 v2 MOTION DEMO v2 (owner 17 Dec): pose changes every 1-2 s while H talks (8 HD drawings on ONE canvas, card-flip swaps),
# characters enter/exit/move, clean sans chips, calm voice. Captions are stable (laid out once, words fade in): CAP=D big 1-2 words,
# CAP=E lower-third tag. usage: CAP=D LUFS=-14 python3 short25v2/demo_plan.py
import os, sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
HD, CH = f"{HERE}/short25/hd", f"{HERE}/short25v2/chips"
TEAL = (207, 230, 227); V = os.environ.get("CAP", "D")
INTRO, PALMS, SHRUG, COUNT, CHEST, THUMB, SIDE, SQUAT = range(8)
def P(n, i=0): return sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]
def H(pairs, w=0.6, x=0.5, y=0.48, **k): return act([(P("talk", i), a) for i, a in pairs], w=w, x=x, y=y, swap=k.pop("swap", "flip"), **k)
def K(n, w=0.33, x=0.72, y=0.5, **k): return act([(P(n), 0)], w=w, x=x, y=y, **k)
def CHIP(n, at, x, y, w=0.36, **k): return dict(at=at, w=w, x=x, y=y, asset=f"{CH}/{n}.png", enter=k.pop("enter", ("pop", 0.3)), puppet=False, breathe=False, z=4, **k)
CAP = dict(cap_side=(0.5, 0.86), cap_style=dict(kind="big") if V == "D" else dict(kind="lower"))
def SC(text, layers, sfx=(), tr="cut", **k): return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, **CAP, **k)
CALM = [(0, 1.0, .5, .5), ("E", 1.04, .5, .48)]
S = [
 SC("Let's do a quick check-up.", [H([(PALMS, 0), (INTRO, "check-up.")], enter=("slide_l", 0.7))], [(0, "whoosh_soft", .3)], keys=CALM),
 SC("Four simple tests.", [H([(COUNT, 0)])] + [CHIP(n, f"tests.+{i * 0.18:.2f}" if i else "Four", 0.27 + 0.46 * (i % 2), 0.13 + 0.075 * (i // 2), w=0.34)
     for i, n in enumerate(["squat", "wall", "balance", "legup"])], [("Four", "pop_soft", .3), ("tests.", "pop_soft", .3)], keys=CALM),
 SC("Most people who go to the gym fail at least one.", [dict(H([(PALMS, 0), (SIDE, "fail")]), track=[(0, 0.5, 0.5), (0.8, 0.3, 0.5)]),
     K("k_base", at="people", enter=("rise", 0.6)), CHIP("fail1", "fail", 0.72, 0.13, w=0.4)], [("people", "whoosh_soft", .3), ("fail", "pop_soft", .3)], keys=CALM),
 SC("Don't worry, I failed two the first time.", [H([(SHRUG, 0), (CHEST, "failed")], x=0.3), K("k_base", until="first", exit=("slide_r", 0.5))],
    [("first", "whoosh_soft", .3)], keys=[(0, 1.0, .5, .5), ("E", 1.1, .36, .44)]),
 SC("Stand up, grab a pen, and keep score.", [dict(H([(PALMS, 0), (THUMB, "score.")]), track=[(0, 0.3, 0.5), (0.7, 0.5, 0.5)]), CHIP("score", "score.", 0.5, 0.12, w=0.4)],
    [("score.", "pop_soft", .3)], keys=CALM, tr="squash"),
 SC("Test one, the deep squat.", [H([(COUNT, 0), (SQUAT, "deep")], w=0.66, x=0.46), CHIP("test1_big", 0, 0.5, 0.11, w=0.8, enter=("slide_r", 0.5))],
    [(0, "whoosh", .3), ("deep", "swish", .3)], keys=CALM, tr="squash"),
 SC("Feet shoulder width apart.", [H([(SQUAT, 0)], w=0.66, x=0.46), CHIP("feet", "Feet", 0.5, 0.7, w=0.6)], [("Feet", "pop_soft", .3)],
    keys=[(0, 1.0, .5, .5), ("E", 1.1, .5, .6)]),
 SC("Sit down slowly, like there's a tiny chair that keeps getting lower.", [H([(SQUAT, 0)], w=0.66, x=0.46)], [("chair", "pop_soft", .3)],
    keys=[(0, 1.1, .5, .6), ("E", 1.0, .5, .5)]),
 SC("Keep your heels flat, and hold for thirty seconds.", [H([(SQUAT, 0)], w=0.66, x=0.46), CHIP("heels", "heels", 0.74, 0.64, w=0.38)],
    [("heels", "pop_soft", .3), ("hold", "es_tick", .3)], rings=[dict(at="hold", x=0.8, y=0.3, r=0.07, dur=2.4, max=30, unit="sec", color=(15, 139, 133))], keys=CALM),
 SC("If your heels lift, or you start falling backward like Kabir here, your ankles are stiff.",
    [H([(SQUAT, 0)], w=0.66, x=0.46, until="falling", exit=("slide_l", 0.5)),
     K("k_squat", w=0.6, x=0.52, y=0.52, at="falling", enter=("slide_r", 0.6), shiver=[("backward", "Kabir")]), CHIP("stiff", "stiff.", 0.5, 0.14, w=0.46)],
    [("falling", "whoosh_soft", .3), ("stiff.", "pop_soft", .3)], keys=CALM),
]
PLAN = dict(plan(25, S), words=f"{HERE}/voice/s25demo_cut.words.json", voice=f"{HERE}/voice/s25demo_cut.wav", dir=f"{HERE}/scenes_s25d", set=TEAL,
            music_db=24, sfx_db=18, duck=True, cap_words=2 if V == "D" else 4)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short25v2_demo_{V}.mp4")

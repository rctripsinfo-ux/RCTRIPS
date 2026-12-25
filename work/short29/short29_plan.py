# SHORT 29 "Useless Romanian Deadlifts? Push Your Hips Back" (owner 25 Dec) - NEW STYLE: full-frame acted shots (Kabir makes the
# mistake, props act out each idea: groceries, rubber-band hamstring, car door), a different camera move on every shot, whip
# transitions, no on-screen text except bottom captions. Storyboard: short29/storyboard_v2.jpg. usage: LUFS=-14 python3 short29/short29_plan.py
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
SB = f"{HERE}/short29/sb2"
def SHOT(n, at=0, until=None, **k): return dict(at=at, until=until, w=1.0, x=0.5, y=0.5, asset=f"{SB}/{n}.png", puppet=False, breathe=False, z=-1, **k)
def RING(at, sec, x=0.82, y=0.16): return dict(at=at, x=x, y=y, r=0.07, dur=3.0, max=sec, unit="sec", color=(15, 139, 133))
CAP = dict(cap_side=(0.5, 0.88), cap_style=dict(kind="big", ink=(255, 255, 255), accent=(255, 214, 79), stroke=9, stroke_fill=(20, 20, 24)))
def SC(text, layers, sfx=(), tr="cut", keys=None, **k): return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, keys=keys, **k, **CAP)
IN, OUT = (lambda x, y, z=1.12: [(0, 1.0, .5, .5), ("E", z, x, y)]), (lambda x, y, z=1.15: [(0, z, x, y), ("E", 1.0, .5, .5)])
S = [
 SC("Most people turn Romanian deadlifts into a weird squat.", [SHOT("s1", shiver=[("weird", 1.2)])],
    [("weird", "boing", .35), ("squat.", "es_thud", .3)], keys=OUT(.55, .45)),
 SC("Right now, you're just picking up groceries with bad posture.", [SHOT("s2", until="groceries"), SHOT("s3", at="groceries")],
    [(0, "whoosh_soft", .3), ("groceries", "pop_soft", .3), ("posture.", "boing", .3)], tr="whip_l", keys=IN(.5, .45)),
 SC("Your hamstrings only stretch when your hips move backward, not when you bend your knees.", [SHOT("s4", until="not"), SHOT("s1", at="not")],
    [("stretch", "swish", .3), ("not", "es_thud", .3)], tr="whip_r", keys=IN(.45, .55, 1.1)),
 SC("Here's the fix.", [SHOT("s5")], [(0, "chime", .4)], tr="squash", keys=[(0, 1.06, .45, .5), ("E", 1.0, .5, .5)]),
 SC("Unlock your knees slightly and freeze them there.", [SHOT("s5")], [("freeze", "es_tick", .3)], keys=IN(.5, .6, 1.1)),
 SC("Push your hips straight back like you're closing a car door.", [SHOT("s6")], [("hips", "whoosh_soft", .3), ("door.", "es_thud", .4)],
    tr="whip_l", keys=OUT(.3, .45)),
 SC("Slide the weights down your legs for three seconds, stop mid-shin, and stand back up.", [SHOT("s7")],
    [("Slide", "swish", .3), ("stop", "es_ding", .3)], tr="whip_r", keys=IN(.45, .6, 1.1)),
 SC("Save your back and grow your legs.", [SHOT("s8")], [("Save", "chime", .4)], tr="whip_l", keys=OUT(.4, .6)),
 SC("Test this on your next leg day.", [SHOT("s9")], [("leg", "pop_soft", .3)], tr="squash", keys=IN(.5, .3, 1.08)),
]
PLAN = dict(plan(29, S), words=f"{HERE}/voice/short29_cut.words.json", voice=f"{HERE}/voice/short29_cut.wav", dir=f"{HERE}/scenes_s29",
            set=(207, 230, 227), music_db=24, sfx_db=18, duck=True, cap_words=2)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short29.mp4")

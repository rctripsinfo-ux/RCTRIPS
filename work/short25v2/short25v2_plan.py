# SHORT 25 v2 "4 Body Tests Most Gym-Goers Fail" (owner 17 Dec, new standard): calm voice (no speed-up), plain soft teal set,
# caption style D (big 1-2 words, stable), H changes pose every 1-2 s while talking (card-flip swaps on one canvas), characters enter /
# exit / move, clean sans chips next to the body (no handwriting, no top label box), flat wall + mat props. Storyboard: short25v2/storyboard_all.jpg
# usage: LUFS=-14 python3 short25v2/short25v2_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
HD, CH = f"{HERE}/short25/hd", f"{HERE}/short25v2/chips"
TEAL = (207, 230, 227)
INTRO, PALMS, SHRUG, COUNT, CHEST, THUMB, SIDE, SQUAT = range(8)
def P(n, i=0): return sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]
def H(pairs, w=0.6, x=0.5, y=0.48, **k): return act([(P("talk", i), a) for i, a in pairs], w=w, x=x, y=y, swap=k.pop("swap", "flip"), **k)
def A(n, pairs, w, x=0.5, y=0.48, **k): return act([(P(n, i), a) for i, a in pairs], w=w, x=x, y=y, swap=k.pop("swap", "flip"), **k)  # any pose set
def LOOP(n, w, step=1.0, x=0.5, y=0.48, **k): return act([(P(n, i % 2), round(i * step, 2)) for i in range(40)], w=w, x=x, y=y, **k)
def K(n, w=0.33, x=0.72, y=0.48, **k): return act([(P(n), 0)], w=w, x=x, y=y, **k)
def CHIP(n, at, x, y, w=0.4, **k): return dict(at=at, w=w, x=x, y=y, asset=f"{CH}/{n}.png", enter=k.pop("enter", ("pop", 0.3)), puppet=False, breathe=False, z=4, **k)
def PROP(n, w, x, y, **k): return dict(at=k.pop("at", 0), w=w, x=x, y=y, asset=f"{CH}/{n}.png", puppet=False, breathe=False, z=-1, **k)
def RING(at, sec, x=0.82, y=0.27): return dict(at=at, x=x, y=y, r=0.07, dur=2.6, max=sec, unit="sec", color=(15, 139, 133))
CAP = dict(cap_side=(0.5, 0.865), cap_style=dict(kind="big"))
def SC(text, layers, sfx=(), tr="cut", keys=None, **k):
    return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, keys=keys or CALM, **CAP, **k)
CALM = [(0, 1.0, .5, .5), ("E", 1.04, .5, .48)]
PUSH = lambda fx=.5, fy=.45, z=1.1: [(0, 1.0, .5, .5), ("E", z, fx, fy)]
WALL, MAT = PROP("prop_wall", 0.2, 0.94, 0.5), PROP("prop_mat", 0.92, 0.5, 0.69)  # props named prop_* so they never overwrite a chip
S = [
 # ---- HOOK ----
 SC("Let's do a quick check-up.", [H([(PALMS, 0), (INTRO, "check-up.")])], [(0, "whoosh_soft", .3)], keys=[(0, 1.08, .5, .42), ("E", 1.0, .5, .5)]),  # frame 1 = H already in view (no slide smear)
 SC("Four simple tests.", [H([(COUNT, 0)])] + [CHIP(n, f"tests.+{i * 0.18:.2f}" if i else "Four", 0.27 + 0.46 * (i % 2), 0.12 + 0.075 * (i // 2), w=0.34)
     for i, n in enumerate(["squat", "wall", "balance", "legup"])], [("Four", "pop_soft", .3), ("tests.", "pop_soft", .3)]),
 SC("Most people who go to the gym fail at least one.", [dict(H([(PALMS, 0), (SIDE, "fail")]), track=[(0, 0.5, 0.48), (0.8, 0.3, 0.48)]),
     K("k_base", at="people", enter=("rise", 0.6)), CHIP("fail1", "fail", 0.72, 0.12)], [("people", "whoosh_soft", .3), ("fail", "pop_soft", .3)]),
 SC("Don't worry, I failed two the first time.", [H([(SHRUG, 0), (CHEST, "failed")], x=0.3), K("k_base", until="first", exit=("slide_r", 0.5))],
    [("first", "whoosh_soft", .3)], keys=PUSH(.36, .44)),
 SC("Stand up, grab a pen, and keep score.", [dict(H([(PALMS, 0), (THUMB, "score.")]), track=[(0, 0.3, 0.48), (0.7, 0.5, 0.48)]), CHIP("score", "score.", 0.5, 0.11)],
    [("score.", "pop_soft", .3)], tr="squash"),
 # ---- TEST 1: deep squat ----
 SC("Test one, the deep squat.", [H([(COUNT, 0), (SQUAT, "deep")], w=0.66, x=0.46), CHIP("test1_big", 0, 0.5, 0.1, w=0.8, enter=("slide_r", 0.5))],
    [(0, "whoosh", .3), ("deep", "swish", .3)], tr="squash"),
 SC("Feet shoulder width apart.", [H([(SQUAT, 0)], w=0.66, x=0.46), CHIP("feet", "Feet", 0.5, 0.7, w=0.6)], [("Feet", "pop_soft", .3)], keys=PUSH(.5, .6)),
 SC("Sit down slowly, like there's a tiny chair that keeps getting lower.", [H([(SQUAT, 0)], w=0.66, x=0.46)], [("chair", "pop_soft", .3)], keys=[(0, 1.1, .5, .6), ("E", 1.0, .5, .5)]),
 SC("Keep your heels flat, and hold for thirty seconds.", [H([(SQUAT, 0)], w=0.66, x=0.46), CHIP("heels", "heels", 0.74, 0.64, w=0.38)],
    [("heels", "pop_soft", .3), ("hold", "es_tick", .3)], rings=[RING("hold", 30, y=0.3)]),
 SC("If your heels lift, or you start falling backward like Kabir here, your ankles are stiff.",
    [H([(SQUAT, 0)], w=0.66, x=0.46, until="falling", exit=("slide_l", 0.5)),
     K("k_squat", w=0.62, x=0.52, y=0.5, at="falling", enter=("slide_r", 0.6), shiver=[("backward", "Kabir")]), CHIP("stiff", "stiff.", 0.5, 0.13, w=0.46)],
    [("falling", "whoosh_soft", .3), ("stiff.", "pop_soft", .3)]),
 SC("The fix is easy.", [H([(PALMS, 0), (THUMB, "easy.")], enter=("rise", 0.5))], [(0, "whoosh_soft", .3), ("easy.", "chime", .4)], tr="squash"),
 SC("Face a wall, one foot forward.", [WALL, A("rock", [(0, 0)], w=0.78, x=0.5, y=0.5, enter=("slide_l", 0.5))], [(0, "whoosh_soft", .3)]),
 SC("Gently push your knee toward the wall, heel down.", [WALL, LOOP("rock", 0.78, step=1.1, x=0.5, y=0.5), CHIP("heels", "heel", 0.3, 0.78, w=0.38)],
    [("knee", "pop_soft", .3)], keys=PUSH(.5, .55)),
 SC("Back and forth, ten times, every morning.", [WALL, LOOP("rock", 0.78, step=0.9, x=0.5, y=0.5), CHIP("rocks", "ten", 0.42, 0.12, w=0.5),
     CHIP("morning", "morning.", 0.42, 0.19, w=0.42)], [("ten", "pop_soft", .3), ("morning.", "pop_soft", .3)]),
 # ---- TEST 2: wall test ----
 SC("Test two, the wall test.", [H([(COUNT, 0), (INTRO, "wall")]), CHIP("test2_big", 0, 0.5, 0.1, w=0.8, enter=("slide_r", 0.5))], [(0, "whoosh", .3)], tr="brush"),
 SC("Stand with your back flat against a wall.", [A("wall", [(0, 0)], w=0.56, enter=("rise", 0.5))], [(0, "whoosh_soft", .3)]),
 SC("Raise your arms like a goal post.", [A("wall", [(0, 0)], w=0.56)], [("goal", "pop_soft", .3)], keys=PUSH(.5, .38)),
 SC("Now try to touch the wall with your elbows and your wrists.", [A("wall", [(0, 0)], w=0.56), CHIP("touch", "elbows", 0.5, 0.11, w=0.7)], [("elbows", "pop_soft", .3)]),
 SC("If they won't reach, your chest is tight and your upper back is rounding forward.", [K("k_wall", w=0.45, x=0.5, y=0.48, enter=("slide_r", 0.5)),
     CHIP("chest", "chest", 0.5, 0.11, w=0.44)], [(0, "whoosh_soft", .3), ("chest", "pop_soft", .3)]),
 SC("Too much phone time, probably.", [K("k_wall", w=0.45, x=0.5, y=0.48), CHIP("phone", "phone", 0.5, 0.11, w=0.48)], [("phone", "boing", .3)]),
 SC("Mine too.", [H([(SHRUG, 0)], enter=("slide_l", 0.4))], [(0, "whoosh_soft", .3)]),
 SC("The fix: slide your arms slowly up the wall, and back down.", [LOOP("wall", 0.56, step=1.0)], [("slide", "swish", .3)], tr="squash"),
 SC("Ten slow slides a day.", [LOOP("wall", 0.56, step=0.9), CHIP("slides", "Ten", 0.5, 0.11, w=0.6)], [("Ten", "pop_soft", .3)]),
 # ---- TEST 3: one leg, eyes closed ----
 SC("Test three.", [H([(COUNT, 0)]), CHIP("test3_big", 0, 0.5, 0.1, w=0.8, enter=("slide_r", 0.5))], [(0, "whoosh", .3)], tr="brush"),
 SC("This one surprises everyone.", [H([(SIDE, 0), (PALMS, "everyone.")])], [("surprises", "es_rise", .3)], keys=PUSH(.5, .4, 1.08)),
 SC("Stand on one leg, close your eyes, and hold for twenty seconds.", [K("h_bal", w=0.46, x=0.46, y=0.47, enter=("rise", 0.5)), CHIP("eyes", "close", 0.5, 0.11, w=0.56)],
    [("close", "pop_soft", .3), ("hold", "es_tick", .3)], rings=[RING("hold", 20, x=0.84, y=0.3)], keys=PUSH(.46, .4, 1.06)),
 SC("Most people wobble in five seconds.", [K("k_bal", w=0.56, x=0.5, y=0.48, enter=("slide_r", 0.5), shiver=[("wobble", 2.4)]), CHIP("wobble", "wobble", 0.5, 0.11, w=0.5)],
    [("wobble", "boing", .3)]),
 SC("Kabir lasted two.", [K("k_bal", w=0.56, x=0.5, y=0.48, exit=("fall", 0.6), until="two."), CHIP("kabir2", "two.", 0.5, 0.11, w=0.42)], [("two.", "es_thud", .3)]),
 SC("Weak balance means weak ankles and hips, and that's how injuries happen.", [H([(PALMS, 0), (COUNT, "ankles"), (SHRUG, "injuries")]), CHIP("injury", "injuries", 0.5, 0.11, w=0.46)],
    [("injuries", "pop_soft", .3)]),
 SC("The fix: brush your teeth on one leg.", [K("h_brush", w=0.5, x=0.5, y=0.47, enter=("rise", 0.5)), CHIP("brush", "brush", 0.5, 0.11, w=0.46)], [("brush", "chime", .4)], tr="squash"),
 SC("Two minutes, twice a day.", [K("h_brush", w=0.5, x=0.5, y=0.47), CHIP("twice", "Two", 0.5, 0.11, w=0.56)], [("Two", "pop_soft", .3)]),
 SC("Free training.", [H([(THUMB, 0)])], [("Free", "pop_soft", .3)], keys=PUSH(.5, .42, 1.08)),
 # ---- TEST 4: straight leg raise ----
 SC("Test four.", [H([(COUNT, 0)]), CHIP("test4_big", 0, 0.5, 0.1, w=0.8, enter=("slide_r", 0.5))], [(0, "whoosh", .3)], tr="brush"),
 SC("Lie on your back.", [MAT, K("h_leg", w=0.9, x=0.5, y=0.5, enter=("slide_l", 0.5))], [(0, "whoosh_soft", .3)]),
 SC("Keep one leg flat, and slowly raise the other one, knee straight.", [MAT, K("h_leg", w=0.9, x=0.5, y=0.5), CHIP("knee", "knee", 0.74, 0.22, w=0.44)],
    [("knee", "pop_soft", .3)], keys=PUSH(.6, .4, 1.08)),
 SC("Can it point straight up?", [MAT, K("h_leg", w=0.9, x=0.5, y=0.5)], [("up?", "es_ding", .3)]),
 SC("If it stops halfway, your hamstrings are tight, and your lower back pays the bill.", [MAT, K("k_leg", w=0.9, x=0.5, y=0.58, enter=("slide_r", 0.5)),
     CHIP("ham", "hamstrings", 0.5, 0.2, w=0.52), CHIP("back", "lower", 0.5, 0.27, w=0.48)], [("hamstrings", "pop_soft", .3), ("lower", "pop_soft", .3)]),
 SC("The fix: loop a towel around your foot, and gently pull the straight leg toward you.", [MAT, K("h_stretch", w=0.9, x=0.5, y=0.49, enter=("slide_l", 0.5)),
     CHIP("towel", "towel", 0.5, 0.2, w=0.46)], [("towel", "chime", .4)], tr="squash", keys=PUSH(.5, .45, 1.06)),
 SC("Breathe.", [MAT, K("h_stretch", w=0.9, x=0.5, y=0.49)], [("Breathe.", "pop_soft", .2)]),
 SC("Thirty seconds, each leg.", [MAT, K("h_stretch", w=0.9, x=0.5, y=0.49), CHIP("each", "Thirty", 0.5, 0.2, w=0.5)], rings=[RING("Thirty", 30, y=0.3)]),
 # ---- SCORE ----
 SC("So, what's your score?", [H([(PALMS, 0)], enter=("rise", 0.5))], [(0, "whoosh_soft", .3)], tr="squash"),
 SC("Four out of four?", [H([(COUNT, 0)]), CHIP("s4", "Four", 0.5, 0.11, w=0.5)], [("Four", "pop_soft", .3)]),
 SC("Great job.", [H([(THUMB, 0)]), CHIP("s4", 0, 0.5, 0.11, w=0.5, enter=("cut", 0))], [("Great", "es_cheer", .2)]),
 SC("Two or three?", [H([(PALMS, 0)]), CHIP("s23", "Two", 0.5, 0.11, w=0.6)], [("Two", "pop_soft", .3)]),
 SC("Totally normal, just start the fixes.", [H([(SIDE, 0)]), CHIP("s23", 0, 0.5, 0.11, w=0.6, enter=("cut", 0))], [("fixes.", "pop_soft", .3)]),
 SC("Zero or one?", [H([(SHRUG, 0)]), CHIP("s01", "Zero", 0.5, 0.11, w=0.54)], [("Zero", "pop_soft", .3)]),
 SC("That's okay too.", [H([(CHEST, 0)]), CHIP("s01", 0, 0.5, 0.11, w=0.54, enter=("cut", 0))], []),
 SC("Everyone starts somewhere.", [H([(PALMS, 0)])], [("somewhere.", "chime", .3)], keys=PUSH(.5, .42, 1.08)),
 SC("Comment your score below, and be honest.", [H([(INTRO, 0)], x=0.32), K("k_base", at="honest.", enter=("rise", 0.5)), CHIP("comment", "Comment", 0.5, 0.11, w=0.6)],
    [("Comment", "pop_soft", .3), ("honest.", "whoosh_soft", .3)], tr="squash"),
 SC("Kabir already said four.", [H([(SHRUG, 0)], x=0.32), K("k_base"), CHIP("honest", "four.", 0.5, 0.11, w=0.4)], [("four.", "boing", .3)], keys=PUSH(.6, .45, 1.08)),
]
PLAN = dict(plan(25, S), words=f"{HERE}/voice/short25v2_cut.words.json", voice=f"{HERE}/voice/short25v2_cut.wav", dir=f"{HERE}/scenes_s25v2", set=TEAL,
            music_db=24, sfx_db=18, duck=True, cap_words=2)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short25v2.mp4")

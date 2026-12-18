# SHORT 25 v3 "4 Body Tests Most Gym-Goers Fail" (owner 18 Dec): ~1 minute, the character DOES every exercise as a short action
# sequence (stand -> turn -> go down -> hold + timer), Kabir's fails move (wobble -> fall), calm voice, soft teal set, caption D,
# clean chips, talking poses only between actions. Storyboard: short25v3/storyboard_motion.jpg
# usage: LUFS=-14 python3 short25v3/short25v3_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
HD, CH = f"{HERE}/short25/hd", f"{HERE}/short25v2/chips"
TEAL = (207, 230, 227)
INTRO, PALMS, SHRUG, COUNT, CHEST, THUMB, SIDE, SQUAT = range(8)
def P(n, i=0): return sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]
def TALK(pairs, w=0.6, x=0.5, y=0.48, **k): return act([(P("talk", i), a) for i, a in pairs], w=w, x=x, y=y, swap="flip", **k)
def SEQ(n, pairs, w, x=0.5, y=0.48, **k): return act([(P(n, i), a) for i, a in pairs], w=w, x=x, y=y, **k)   # exercise frames: hard switches
def LOOP(n, w, frames, step, x=0.5, y=0.48, **k): return act([(P(n, frames[i % len(frames)]), round(i * step, 2)) for i in range(60)], w=w, x=x, y=y, **k)
def CHIP(n, at, x=0.5, y=0.11, w=0.44, **k): return dict(at=at, w=w, x=x, y=y, asset=f"{CH}/{n}.png", enter=k.pop("enter", ("pop", 0.3)), puppet=False, breathe=False, z=4, **k)
def PROP(n, w, x, y): return dict(at=0, w=w, x=x, y=y, asset=f"{CH}/{n}.png", puppet=False, breathe=False, z=-1)
def RING(at, sec, x=0.82, y=0.27): return dict(at=at, x=x, y=y, r=0.07, dur=2.6, max=sec, unit="sec", color=(15, 139, 133))
CAP = dict(cap_side=(0.5, 0.865), cap_style=dict(kind="big"))
CALM = [(0, 1.0, .5, .5), ("E", 1.04, .5, .48)]
def SC(text, layers, sfx=(), tr="cut", keys=None, **k): return dict(text=text, poses=[], layers=layers, sfx=list(sfx), tr=tr, keys=keys or CALM, **CAP, **k)
WALL, MAT = PROP("prop_wall", 0.2, 0.94, 0.5), PROP("prop_mat", 0.92, 0.5, 0.69)
SQ = dict(w=0.6, x=0.46)
S = [
 # ---- HOOK ----
 SC("Four quick tests.", [TALK([(COUNT, 0), (PALMS, "tests.")])] + [CHIP(n, f"quick+{i * 0.15:.2f}", 0.27 + 0.46 * (i % 2), 0.12 + 0.075 * (i // 2), w=0.34)
     for i, n in enumerate(["squat", "wall", "balance", "legup"])], [(0, "whoosh_soft", .3), ("quick", "pop_soft", .3)], keys=[(0, 1.08, .5, .42), ("E", 1.0, .5, .5)]),
 SC("Most gym-goers fail at least one.", [dict(TALK([(PALMS, 0), (SIDE, "fail")]), track=[(0, 0.5, 0.48), (0.7, 0.3, 0.48)]),
     act([(P("k_base"), 0)], w=0.33, x=0.72, y=0.48, at="gym-goers", enter=("rise", 0.5)), CHIP("fail1", "fail", 0.72, 0.12, w=0.4)], [("gym-goers", "whoosh_soft", .3), ("fail", "pop_soft", .3)]),
 SC("Keep score.", [TALK([(THUMB, 0)], x=0.3), act([(P("k_base"), 0)], w=0.33, x=0.72, y=0.48, exit=("slide_r", 0.4), until="score.")], [("score.", "pop_soft", .3)]),
 # ---- TEST 1: deep squat (stand -> turn -> side -> half -> deep hold) ----
 SC("Test one.", [SEQ("seq_sq", [(0, 0)], **SQ), CHIP("test1_big", 0, w=0.8, enter=("slide_r", 0.5))], [(0, "whoosh", .3)], tr="squash"),
 SC("Squat all the way down, heels flat.", [SEQ("seq_sq", [(0, 0), (1, "Squat"), (2, "all"), (3, "way"), (4, "down,")], **SQ), CHIP("heels", "heels", 0.74, 0.64, w=0.38)],
    [("Squat", "swish", .25), ("down,", "es_thud", .25), ("heels", "pop_soft", .3)]),
 SC("Hold for thirty seconds.", [SEQ("seq_sq", [(4, 0)], **SQ)], [("Hold", "es_tick", .3)], rings=[RING("Hold", 30, y=0.3)], keys=[(0, 1.0, .5, .5), ("E", 1.08, .5, .55)]),
 SC("Heels lifting?", [SEQ("seq_ksq", [(0, 0), (1, "lifting?")], w=0.6, x=0.5, y=0.5, enter=("slide_r", 0.4))], [(0, "whoosh_soft", .3), ("lifting?", "boing", .3)]),
 SC("Your ankles are stiff.", [SEQ("seq_ksq", [(1, 0)], w=0.6, x=0.5, y=0.5, shiver=[(0, 1.2)]), CHIP("stiff", "stiff.", w=0.46)], [("stiff.", "pop_soft", .3)]),
 SC("The fix: ten slow ankle rocks against a wall.", [WALL, LOOP("rock", 0.78, [0, 1], 0.9, x=0.5, y=0.5), CHIP("rocks", "ten", w=0.5)],
    [("fix:", "chime", .4), ("ten", "pop_soft", .3)], tr="squash"),
 # ---- TEST 2: wall test (arms down -> rise -> goal post) ----
 SC("Test two.", [SEQ("seq_wall", [(0, 0)], w=0.58), CHIP("test2_big", 0, w=0.8, enter=("slide_r", 0.5))], [(0, "whoosh", .3)], tr="squash"),
 SC("Back flat on a wall, arms like a goal post.", [SEQ("seq_wall", [(0, 0), (1, "arms"), (2, "goal")], w=0.58)], [("arms", "swish", .25), ("goal", "pop_soft", .3)]),
 SC("Do your elbows and wrists touch the wall?", [SEQ("seq_wall", [(2, 0)], w=0.58), CHIP("touch", "elbows", w=0.7)], [("elbows", "pop_soft", .3)], keys=[(0, 1.0, .5, .5), ("E", 1.08, .5, .4)]),
 SC("If not, your chest is tight.", [act([(P("k_wall"), 0)], w=0.45, x=0.5, y=0.48, enter=("slide_r", 0.4)), CHIP("chest", "chest", w=0.44)], [(0, "whoosh_soft", .3), ("tight.", "pop_soft", .3)]),
 SC("The fix: ten slow wall slides a day.", [LOOP("seq_wall", 0.58, [2, 3], 0.9), CHIP("slides", "ten", w=0.6)], [("fix:", "chime", .4), ("ten", "pop_soft", .3)], tr="squash"),
 # ---- TEST 3: balance (stand -> knee up -> eyes closed hold); Kabir wobbles and falls ----
 SC("Test three.", [SEQ("seq_bal", [(0, 0)], w=0.45), CHIP("test3_big", 0, w=0.8, enter=("slide_r", 0.5))], [(0, "whoosh", .3)], tr="squash"),
 SC("One leg, eyes closed, twenty seconds.", [SEQ("seq_bal", [(0, 0), (1, "leg,"), (2, "eyes")], w=0.45)], [("leg,", "swish", .25), ("eyes", "pop_soft", .3)],
    rings=[RING("twenty", 20, y=0.3)]),
 SC("Most people wobble in five.", [SEQ("seq_kbal", [(0, 0), (1, "people"), (2, "wobble")], w=0.58, x=0.5, y=0.48, shiver=[("wobble", 2.5)], enter=("slide_r", 0.4)),
     CHIP("wobble", "wobble", w=0.5)], [(0, "whoosh_soft", .3), ("wobble", "boing", .3)]),
 SC("Kabir lasted two.", [SEQ("seq_kbal", [(2, 0), (3, "lasted")], w=0.58, x=0.5, y=0.5), CHIP("kabir2", "two.", w=0.42)], [("lasted", "es_thud", .3), ("two.", "pop_soft", .3)]),
 SC("The fix: brush your teeth on one leg.", [act([(P("h_brush"), 0)], w=0.5, x=0.5, y=0.47, enter=("rise", 0.5)), CHIP("brush", "brush", w=0.46)], [("fix:", "chime", .4)], tr="squash"),
 # ---- TEST 4: leg raise (flat -> 45 -> 90); Kabir stops halfway; towel stretch ----
 SC("Test four.", [MAT, SEQ("seq_leg", [(0, 0)], w=0.9, y=0.5), CHIP("test4_big", 0, w=0.8, enter=("slide_r", 0.5))], [(0, "whoosh", .3)], tr="squash"),
 SC("Lie down and raise one straight leg.", [MAT, SEQ("seq_leg", [(0, 0), (1, "raise"), (2, "straight")], w=0.9, y=0.5)], [("raise", "swish", .25)]),
 SC("Can it point straight up?", [MAT, SEQ("seq_leg", [(2, 0)], w=0.9, y=0.5), CHIP("knee", "point", 0.74, 0.22, w=0.44)], [("up?", "es_ding", .3)], keys=[(0, 1.0, .5, .5), ("E", 1.08, .6, .42)]),
 SC("If not, your hamstrings are tight.", [MAT, act([(P("k_leg"), 0)], w=0.9, x=0.5, y=0.58, enter=("slide_r", 0.4)), CHIP("ham", "hamstrings", 0.5, 0.2, w=0.52)],
    [(0, "whoosh_soft", .3), ("hamstrings", "pop_soft", .3)]),
 SC("The fix: a towel stretch, thirty seconds a leg.", [MAT, act([(P("h_stretch"), 0)], w=0.9, x=0.5, y=0.49, enter=("slide_l", 0.4)), CHIP("each", "thirty", 0.5, 0.2, w=0.5)],
    [("fix:", "chime", .4)], rings=[RING("thirty", 30, y=0.32)], tr="squash"),
 # ---- END ----
 SC("Comment your score.", [TALK([(PALMS, 0), (INTRO, "score.")], x=0.32), CHIP("comment", "Comment", w=0.6)], [("Comment", "pop_soft", .3)], tr="squash"),
 SC("Kabir already said four.", [TALK([(SHRUG, 0)], x=0.32), act([(P("k_base"), 0)], w=0.33, x=0.72, y=0.48, enter=("rise", 0.5)), CHIP("honest", "four.", w=0.4)],
    [(0, "whoosh_soft", .3), ("four.", "boing", .3)], keys=[(0, 1.0, .5, .5), ("E", 1.08, .6, .45)]),
]
PLAN = dict(plan(25, S), words=f"{HERE}/voice/short25v3_cut.words.json", voice=f"{HERE}/voice/short25v3_cut.wav", dir=f"{HERE}/scenes_s25v3", set=TEAL,
            music_db=24, sfx_db=18, duck=True, cap_words=2)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short25v3.mp4")

# SHORT 18 "Lunges Wobbly? Do This to Stay Balanced" in the Day-1 "Build Muscle the Lazy Way" format.
# Hook = a feeling the viewer already knows (wobbling like on a tightrope), frame 1 = the tightrope lunge, big. Self-review: LESSONS.md checklist.
# usage: LUFS=-14 python3 short18/short18_plan.py
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
I = f"{HERE}/short18/img"
def B(n): return f"{I}/{n}_al.png"
def LG(seq, **k): return act([(B(p), a) for p, a in seq], **{"w": 0.9, "y": 0.53, **k})
def REPS(a, b, n, step, t0=0.0): return [(a if i % 2 == 0 else b, round(t0 + i * step, 2)) for i in range(n)]
def INS(at, n, crop, mark, until=None): return dict(at=at, until=until, asset=B(n), crop=crop, x=0.82, y=0.14, r=0.12, bg=(236, 230, 214), mark=mark, mark_delay=0.15)
QUAD, KNEE, BACK = (0.7, 0.59, 0.25), (0.71, 0.65, 0.22), (0.43, 0.46, 0.25)
S = [
 dict(text="Doing lunges and wobbling like you're on a tightrope?", poses=[], layers=[LG([("lg_top", 0), ("lg_rope", "lunges")], shiver=[("wobbling", "tightrope?")])],
      labels=[lab("tightrope?", "TIGHTROPE?", y=0.12)], keys=hook_keys((.5, .5)), sfx=[(0, "whoosh_big", .2), ("wobbling", "es_boing", .25)]),
 dict(text="It's not your balance. It's your feet.", poses=[], tr="squash", d=0.37, layers=[LG([("lg_rope", 0)])], labels=[lab("feet.", "IT'S YOUR FEET", y=0.12)],
      sfx=[("feet.", "pop", .3)]),
 dict(text="I almost fell on my face yesterday.", poses=[], tr="cut", layers=[LG([("lg_rope", 0)], shiver=[(0, "yesterday.")]), mini("mini_laugh_cut")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3), ("fell", "es_fall", .25)]),
 card("Mistake one.", "#1", "FEET ON ONE LINE", "brush"),
 dict(text="Feet on one line, like a tightrope. That's why you tip over.", poses=[], tr="brush", d=0.3, layers=[LG([("lg_top", 0), ("lg_rope", "line,")], enter=("slide_r", 0.5), shiver=[("tip", "over.")])],
      labels=[lab("line,", "ONE LINE", y=0.12, until="tip"), lab("tip", "= YOU TIP OVER", y=0.12)], sfx=[("line,", "pop", .3), ("tip", "es_fall", .25)]),
 card("Mistake two.", "#2", "KNEE CAVES IN", "brush"),
 dict(text="Front knee caving inward. That's where knee pain starts.", poses=[], tr="brush", d=0.3, layers=[LG([("lg_good", 0), ("lg_cave", "caving")], enter=("slide_r", 0.5))],
      labels=[lab("caving", "KNEE CAVES IN", y=0.12, until="pain"), lab("pain", "= KNEE PAIN", y=0.12)], insets=[INS("pain", "lg_cave", KNEE, "x")],
      sfx=[("caving", "pop", .3), ("pain", "es_error", .25)]),
 card("Mistake three.", "#3", "LEANING FORWARD", "iris:1.0,0.4"),
 dict(text="Leaning way forward. Your back works, your legs don't.", poses=[], tr="brush", d=0.3, layers=[LG([("lg_good", 0), ("lg_lean", "Leaning")], enter=("slide_r", 0.5))],
      labels=[lab("Leaning", "LEANING FORWARD", y=0.12, until="back"), lab("back", "BACK WORKS, LEGS DON'T", y=0.12)], insets=[INS("back", "lg_lean", BACK, "x")],
      sfx=[("Leaning", "pop", .3), ("back", "es_error", .25)]),
 dict(text="The fix. Feet hip width apart, like train tracks, not a tightrope.", poses=[], tr="squash", d=0.37, layers=[LG([("lg_top", 0), ("lg_good", "train")])],
      labels=[lab("fix.", "THE FIX", y=0.08), lab("hip", "HIP WIDTH", y=0.15, until="train"), lab("train", "TRAIN TRACKS", y=0.15)],
      sfx=[("fix.", "chime", .4), ("hip", "pop", .3), ("train", "pop", .3)]),
 dict(text="Front knee over your middle toes. Chest tall, then drop the back knee straight down.", poses=[], tr="cut",
      layers=[LG([("lg_top", 0), ("lg_good", "knee"), ("lg_top", "Chest"), ("lg_good_red", "drop")])],
      labels=[lab("toes.", "KNEE OVER TOES", y=0.08, until="Chest"), lab("Chest", "CHEST TALL", y=0.08, until="drop"), lab("drop", "BACK KNEE DOWN", y=0.08)],
      insets=[INS("drop", "lg_good_red", QUAD, "tick")], sfx=[("toes.", "pop", .3), ("Chest", "pop", .3), ("drop", "es_thud", .25)]),
 dict(text="Whoa, steady! And my legs are burning.", poses=[], tr="cut", layers=[LG(REPS("lg_top", "lg_good_red", 6, 0.55)), mini("mini_laugh_cut", "l")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 dict(text="Exactly. Three sets of ten per leg. Hold a wall if you need to.", poses=[], tr="fade", d=0.3, layers=[LG(REPS("lg_top", "lg_good_red", 10, 0.5))],
      labels=[lab("Three", "3 x 10 PER LEG", y=0.08, until="wall"), lab("wall", "HOLD A WALL = OK", y=0.08)], particles=[dict(at="Three", x=0.5, y=0.4, spread=0.4)],
      sfx=[("Three", "pop", .3), ("wall", "pop", .3)]),
 dict(text="Do you wobble on lunges? Comment yes or no.", poses=[], tr="cut", layers=[act([("g_think", 0), ("g_point", "Comment")]), mini("s9_mini_point_cut")],
      labels=[lab("Comment", "YES or NO?", y=0.14)], keys=[(0, 1.04, .5, .5)], sfx=[(0, "pop_soft", .3), ("Comment", "pop", .3)]),
]
PLAN = dict(plan(18, S), words=f"{HERE}/voice/short18_cut.words.json", voice=f"{HERE}/voice/short18_cut.wav", dir=f"{HERE}/scenes_s17", music_db=22, sfx_db=16, duck=True, cap_y=0.88)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short18.mp4")

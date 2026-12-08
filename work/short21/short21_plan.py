# SHORT 21 "Useless Pull-Ups? You're Doing Half Reps" (topic list 8 Dec, #1). Hook formula: viewer's habit + number + "that's the problem".
# Sprite-sheet animation, labels fixed above the head, captions under the feet, cover = 2D vector "one red muscle" (lats).
# usage: LUFS=-14 python3 short21/short21_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
SP = f"{HERE}/short21/spr"
YS = {"full": 0.46}
SCALE = {"half": 0.5, "full": 0.32, "talk3": 0.4}
def fr(n): return sorted(glob.glob(f"{SP}/{n}/f*.png"))
def ANIM(n, seq, fps=8, dur=12, **k):  # full-rep station sits higher (taller canvas)
    f = fr(n); poses = [(f[seq[i % len(seq)]], round(i / fps, 3)) for i in range(int(dur * fps))]
    return act(poses, **{"w": SCALE[n], "y": YS.get(n, 0.5), **k})
def TIMED(n, pairs, **k): f = fr(n); return act([(f[i], t) for i, t in pairs], **{"w": SCALE[n], "y": YS.get(n, 0.5), **k})
HALF = [0, 1, 2, 2, 3, 4, 5, 5, 6, 7]
FULL = [0, 1, 2, 3, 4, 4, 5, 6, 0, 0]
L = lambda at, t, **k: lab(at, t, y=k.pop("y", 0.08), fixed=True, **k)
S = [
 dict(text="You can do five pull-ups, but your back still looks flat?", poses=[], layers=[ANIM("half", [2, 3, 4, 5, 5, 6, 7, 0, 1, 2], fps=8)],
      labels=[L(0, "5 PULL-UPS?", until="flat?"), L("flat?", "BACK STILL FLAT?")], keys=hook_keys((.5, .3)),
      sfx=[(0, "whoosh_big", .2), ("five", "es_thud", .3), ("flat?", "es_error", .25)]),
 dict(text="That's the problem.", poses=[], tr="squash", d=0.3, layers=[TIMED("half", [(2, 0)])], labels=[L("problem.", "HALF REPS")], sfx=[("problem.", "pop", .3)], shake=[("problem.", .02)]),
 dict(text="You start with bent arms, and you stop with your chin under the bar.", poses=[], tr="cut", layers=[TIMED("half", [(0, 0), (1, "stop"), (2, "chin")])],
      labels=[L("bent", "BENT ARMS", until="chin"), L("chin", "CHIN UNDER BAR")], sfx=[("bent", "pop", .3), ("chin", "es_error", .25)]),
 dict(text="Those are half reps.", poses=[], tr="cut", layers=[ANIM("half", HALF, fps=8)], labels=[L("half", "HALF REPS = HALF BACK")], sfx=[("half", "es_boing", .3)]),
 dict(text="Start every rep from a dead hang, arms fully straight.", poses=[], tr="brush", d=0.3, layers=[TIMED("full", [(0, 0)])],
      labels=[L("dead", "DEAD HANG", until="straight."), L("straight.", "ARMS STRAIGHT")], sfx=[("dead", "chime", .4), ("straight.", "pop", .3)]),
 dict(text="Pull until your chin clears the bar, then lower slow, all the way down.", poses=[], tr="cut",
      layers=[TIMED("full", [(0, 0), (1, "Pull"), (2, "Pull+0.25"), (3, "chin"), (4, "clears"), (5, "lower"), (6, "slow,+0.4"), (0, "down.")])],
      labels=[L("chin", "CHIN OVER BAR", until="lower"), L("lower", "LOWER SLOW")], sfx=[("chin", "pop", .3), ("lower", "pop", .3)]),
 dict(text="Three clean reps beat ten half reps.", poses=[], tr="squash", d=0.3, layers=[ANIM("full", FULL, fps=6)],
      labels=[L("Three", "3 CLEAN > 10 HALF")], particles=[dict(at="beat", x=0.5, y=0.35, spread=0.3)], sfx=[("Three", "pop", .3), ("beat", "es_ding", .3)]),
 dict(text="Count yours tonight.", poses=[], tr="cut", layers=[TIMED("talk3", [(1, 0), (5, "tonight.")])], labels=[L("Count", "COUNT YOURS")], sfx=[("Count", "pop", .3)]),
]
PLAN = dict(plan(21, S), words=f"{HERE}/voice/short21_cut.words.json", voice=f"{HERE}/voice/short21_cut.wav", dir=f"{HERE}/scenes_s21", music_db=22, sfx_db=16, duck=True, cap_y=0.87)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short21.mp4")

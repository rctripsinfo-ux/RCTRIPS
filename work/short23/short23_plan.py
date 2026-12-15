# SHORT 23 "Lat Pulldown Wrong? Stop Pulling Behind Your Neck" (topic list 15 Dec, #7). Hook: viewer's habit + "that's the problem".
# Sprite animation (front sheet flipped so both face right), labels fixed above, captions below, cover = 2D vector lats.
# usage: LUFS=-14 python3 short23/short23_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
SP = f"{HERE}/short23/spr"
SCALE = {"behind": 0.52, "front": 0.52, "talk5": 0.56}
FLIP = {"front": True}
def fr(n): return sorted(glob.glob(f"{SP}/{n}/f*.png"))
def ANIM(n, seq, fps=8, dur=12, **k):
    f = fr(n); poses = [(f[seq[i % len(seq)]], round(i / fps, 3)) for i in range(int(dur * fps))]
    return act(poses, **{"w": SCALE[n], "y": 0.49, "flip": FLIP.get(n, False), **k})
def TIMED(n, pairs, **k): f = fr(n); return act([(f[i], t) for i, t in pairs], **{"w": SCALE[n], "y": 0.49, "flip": FLIP.get(n, False), **k})
BEH = [0, 1, 2, 3, 4, 4, 5, 6, 7, 7]
FRO = [0, 1, 2, 3, 4, 4, 4, 5, 6, 7, 7]
L = lambda at, t, **k: lab(at, t, y=k.pop("y", 0.1), fixed=True, **k)
S = [
 dict(text="You pull the bar behind your neck, but your back isn't getting wider?", poses=[], layers=[ANIM("behind", [3, 4, 4, 5, 6, 7, 0, 1, 2, 3], fps=8)],
      labels=[L(0, "BEHIND THE NECK?", until="wider?"), L("wider?", "BACK NOT WIDER?")], keys=hook_keys((.5, .4)),
      sfx=[(0, "whoosh_big", .2), ("neck,", "es_thud", .3), ("wider?", "es_error", .25)]),
 dict(text="That's the problem.", poses=[], tr="squash", d=0.3, layers=[TIMED("behind", [(4, 0)])], labels=[L("problem.", "WRONG BAR PATH")], sfx=[("problem.", "pop", .3)], shake=[("problem.", .02)]),
 dict(text="Behind the neck, your shoulders twist into a bad angle, and your lats barely work.", poses=[], tr="cut", layers=[ANIM("behind", BEH, fps=7)],
      labels=[L("shoulders", "SHOULDERS TWIST", until="lats"), L("lats", "LATS BARELY WORK")], sfx=[("shoulders", "es_error", .25), ("lats", "pop", .3)]),
 dict(text="Lean back a little, chest up.", poses=[], tr="brush", d=0.3, layers=[TIMED("front", [(0, 0), (1, "chest")])],
      labels=[L("Lean", "LEAN BACK", until="chest"), L("chest", "CHEST UP")], sfx=[("Lean", "chime", .4), ("chest", "pop", .3)]),
 dict(text="Pull the bar to your upper chest, elbows down and back.", poses=[], tr="cut",
      layers=[TIMED("front", [(1, 0), (2, "bar"), (3, "upper"), (4, "chest,"), (4, "elbows")])],
      labels=[L("upper", "BAR TO UPPER CHEST", until="elbows"), L("elbows", "ELBOWS DOWN + BACK")], sfx=[("upper", "pop", .3), ("elbows", "pop", .3)]),
 dict(text="Squeeze for one second, then let it rise slow.", poses=[], tr="cut", layers=[TIMED("front", [(4, 0), (5, "rise"), (6, "slow."), (7, "slow.+0.6")])],
      labels=[L("Squeeze", "SQUEEZE 1 s", until="rise"), L("rise", "RISE SLOW")], sfx=[("Squeeze", "es_grit", .25), ("rise", "pop", .3)]),
 dict(text="Front pull, wider back.", poses=[], tr="squash", d=0.3, layers=[TIMED("talk5", [(3, 0), (4, "wider")])], labels=[L("Front", "FRONT PULL = WIDER BACK")],
      sfx=[("Front", "pop", .3), ("wider", "es_ding", .3)]),
 dict(text="Fix it on your next set.", poses=[], tr="cut", layers=[TIMED("talk5", [(0, 0), (5, "next")])], labels=[L("Fix", "FIX IT NEXT SET")], sfx=[("Fix", "pop", .3)]),
]
PLAN = dict(plan(23, S), words=f"{HERE}/voice/short23_cut.words.json", voice=f"{HERE}/voice/short23_cut.wav", dir=f"{HERE}/scenes_s23", music_db=22, sfx_db=16, duck=True, cap_y=0.87)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short23.mp4")

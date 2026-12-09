# SHORT 22 "Useless Russian Twists? Only Your Arms Move" (topic list 9 Dec, #1). Hook: viewer's habit + number + "that's the problem".
# Sprite animation, labels fixed above the head, captions under the body, cover = 2D vector "one red muscle" (obliques).
# usage: LUFS=-14 python3 short22/short22_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
SP = f"{HERE}/short22/spr"
SCALE = {"fake": 0.56, "real": 0.53, "talk4": 0.4}
def fr(n): return sorted(glob.glob(f"{SP}/{n}/f*.png"))
def ANIM(n, seq, fps=8, dur=12, **k):
    f = fr(n); poses = [(f[seq[i % len(seq)]], round(i / fps, 3)) for i in range(int(dur * fps))]
    return act(poses, **{"w": SCALE[n], "y": 0.5, **k})
def TIMED(n, pairs, **k): f = fr(n); return act([(f[i], t) for i, t in pairs], **{"w": SCALE[n], "y": 0.5, **k})
FAKE = [0, 1, 2, 2, 3, 4, 5, 5, 6, 7]
REAL = [0, 1, 2, 2, 2, 3, 4, 5, 5, 5, 6, 7]
L = lambda at, t, **k: lab(at, t, y=k.pop("y", 0.1), fixed=True, **k)
S = [
 dict(text="You do fifty Russian twists, but your waist looks the same?", poses=[], layers=[ANIM("fake", FAKE, fps=10)],
      labels=[L(0, "50 TWISTS?", until="same?"), L("same?", "WAIST THE SAME?")], keys=hook_keys((.5, .4)),
      sfx=[(0, "whoosh_big", .2), ("fifty", "es_thud", .3), ("same?", "es_error", .25)]),
 dict(text="That's the problem.", poses=[], tr="squash", d=0.3, layers=[ANIM("fake", [2, 5], fps=4)], labels=[L("problem.", "ONLY ARMS MOVE")], sfx=[("problem.", "pop", .3)], shake=[("problem.", .02)]),
 dict(text="Only your arms move.", poses=[], tr="cut", layers=[ANIM("fake", FAKE, fps=8)], labels=[L("arms", "ARMS ONLY")], sfx=[("arms", "pop", .3)]),
 dict(text="Your shoulders stay still, so your obliques do nothing.", poses=[], tr="cut", layers=[ANIM("fake", FAKE, fps=8)],
      labels=[L("shoulders", "SHOULDERS STILL", until="obliques"), L("obliques", "OBLIQUES: 0%")], sfx=[("shoulders", "pop", .3), ("nothing.", "es_error", .25)]),
 dict(text="Lean back a little, chest up.", poses=[], tr="brush", d=0.3, layers=[TIMED("real", [(0, 0)])],
      labels=[L("Lean", "LEAN BACK", until="chest"), L("chest", "CHEST UP")], sfx=[("Lean", "chime", .4), ("chest", "pop", .3)]),
 dict(text="Turn your whole chest to the side, until your elbow points behind you.", poses=[], tr="cut",
      layers=[TIMED("real", [(0, 0), (1, "Turn"), (2, "whole"), (2, "side,"), (3, "until"), (4, "elbow"), (5, "points"), (5, "behind")])],
      labels=[L("whole", "TURN THE WHOLE CHEST", until="elbow"), L("elbow", "ELBOW BEHIND YOU")], sfx=[("Turn", "swish", .3), ("elbow", "pop", .3)]),
 dict(text="Slow, both sides.", poses=[], tr="cut", layers=[ANIM("real", REAL, fps=5)], labels=[L("Slow,", "SLOW, BOTH SIDES")], sfx=[("Slow,", "pop", .3)]),
 dict(text="Your sides will burn in ten reps.", poses=[], tr="cut", layers=[ANIM("real", REAL, fps=6)], labels=[L("burn", "BURN IN 10 REPS")], sfx=[("burn", "es_grit", .25)]),
 dict(text="Ten real twists beat fifty fake ones.", poses=[], tr="squash", d=0.3, layers=[TIMED("talk4", [(4, 0), (3, "fifty")])],
      labels=[L("Ten", "10 REAL > 50 FAKE")], sfx=[("Ten", "pop", .3), ("beat", "es_ding", .3)]),
 dict(text="Try it today.", poses=[], tr="cut", layers=[TIMED("talk4", [(0, 0), (5, "today.")])], labels=[L("Try", "TRY IT TODAY")], sfx=[("Try", "pop", .3)]),
]
PLAN = dict(plan(22, S), words=f"{HERE}/voice/short22_cut.words.json", voice=f"{HERE}/voice/short22_cut.wav", dir=f"{HERE}/scenes_s22", music_db=22, sfx_db=16, duck=True, cap_y=0.87)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short22.mp4")

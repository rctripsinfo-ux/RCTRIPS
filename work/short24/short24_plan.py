# SHORT 24 "Useless Dumbbell Rows? You're Using Your Back, Not Lats" (owner's own script, 16 Dec): red X slam on the mistake, arrows on the
# twist + shrug, side-by-side wrong/right, "ELBOW TO POCKET = LATS ON FIRE", end card "PULL BACK, NOT UP". Voice sped 1.25x to 32.7 s.
# usage: LUFS=-14 python3 short24/short24_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
# v2 (owner 16 Dec "poses blur"): HD poses, ONE pose per Codex image (tools/poses_hd.py), 4 drawings per action; old frame numbers remapped.
SP = f"{HERE}/short24/hd"
DIRS = {"rowbad": "bad", "rowgood": "good", "talk6": "talk"}
SCALE = {"rowbad": 0.76, "rowgood": 0.8, "talk6": 0.456}
REMAP = {"rowbad": {0: 0, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 0}, "rowgood": {0: 0, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 0},
         "talk6": {0: 0, 1: 0, 2: 1, 3: 2, 4: 2, 5: 3}}
def fr(n): return sorted(glob.glob(f"{SP}/{DIRS[n]}/f*.png"))
def ANIM(n, seq, fps=8, dur=12, **k):
    f = fr(n); seq = [REMAP[n][i] for i in seq]; poses = [(f[seq[i % len(seq)]], round(i / fps, 3)) for i in range(int(dur * fps))]
    return act(poses, **{"w": SCALE[n], "y": 0.5, **k})
def TIMED(n, pairs, **k): f = fr(n); return act([(f[REMAP[n][i]], t) for i, t in pairs], **{"w": SCALE[n], "y": 0.5, **k})
BAD = [0, 1, 2, 3, 4, 4, 5, 6, 7]
GOOD = [0, 1, 2, 3, 4, 4, 4, 5, 6, 7, 7]
L = lambda at, t, **k: lab(at, t, y=k.pop("y", 0.1), fixed=True, **k)
RED, GRN = (225, 40, 40), (40, 170, 90)
def SIDE():  # side-by-side: wrong (left, red X) vs right (right, green tick)
    return [ANIM("rowbad", BAD, fps=7, w=0.446, x=0.26, y=0.52), ANIM("rowgood", GOOD, fps=6, w=0.467, x=0.75, y=0.52)]
SIDEMARK = [dict(kind="x", at=0, x=0.26, y=0.76, size=0.05, color=RED, wd=14), dict(kind="check", at=0, x=0.75, y=0.76, size=0.05, color=GRN, wd=14)]
S = [
 dict(text="Stop!", poses=[], layers=[ANIM("rowbad", [3, 4, 4, 5, 6, 7, 0, 1, 2], fps=10)], keys=[(0, 1.15, .5, .45), (0.35, 1.0, .5, .5), ("E", 1.03, .5, .5)],  # no 1.9x hook zoom: it blurred frame 1
      scribbles=[dict(kind="x", at=0.05, x=0.5, y=0.45, size=0.3, color=RED, wd=26, dur=0.18)], sfx=[(0, "whoosh_big", .2), (0.05, "es_impact", .35)], shake=[(0.05, .03)]),
 dict(text="You're not training your lats.", poses=[], tr="cut", layers=[TIMED("talk6", [(0, 0)])], labels=[L("not", "NOT YOUR LATS")], sfx=[("not", "es_error", .25)]),
 dict(text="You're just swinging a dumbbell around and calling it a workout.", poses=[], tr="cut", layers=[ANIM("rowbad", BAD, fps=9)],
      labels=[L("swinging", "JUST SWINGING")], sfx=[("swinging", "es_boing", .3)]),
 dict(text="Look at this.", poses=[], tr="cut", layers=[ANIM("rowbad", BAD, fps=4)], keys=[(0, 1.0, .5, .5), ("E", 1.05, .5, .45)], sfx=[("Look", "pop", .3)]),
 dict(text="Your body is twisting, your shoulder is shrugging up to your ear, and your back is doing all the work.", poses=[], tr="cut",
      layers=[TIMED("rowbad", [(2, 0), (3, "twisting,"), (4, "shrugging"), (4, "back")])],
      labels=[L("twisting,", "BODY TWISTS", until="shrugging"), L("shrugging", "SHOULDER SHRUGS", until="back"), L("back", "WRONG MUSCLES WORK")],
      scribbles=[dict(kind="arrow", at="twisting,", x=0.05, y=0.62, x1=0.2, y1=0.5, color=RED), dict(kind="arrow", at="shrugging", x=0.86, y=0.16, x1=0.66, y1=0.28, color=RED)],
      sfx=[("twisting,", "es_error", .25), ("shrugging", "es_error", .25)]),
 dict(text="Your lats?", poses=[], tr="squash", d=0.3, layers=[TIMED("talk6", [(3, 0)])], sfx=[("lats?", "pop", .3)]),
 dict(text="Completely asleep.", poses=[], tr="cut", layers=[TIMED("talk6", [(2, 0)])], labels=[L("asleep.", "LATS ASLEEP")], sfx=[("asleep.", "es_boing", .3)]),
 dict(text="You're wasting your time.", poses=[], tr="cut", layers=[TIMED("talk6", [(2, 0), (0, "time.")])], labels=[L("wasting", "WASTED TIME")], sfx=[("wasting", "es_error", .25)]),
 dict(text="Here's the fix.", poses=[], tr="brush", d=0.3, layers=SIDE(), scribbles=SIDEMARK, labels=[L("fix.", "THE FIX")], sfx=[("fix.", "chime", .4)]),
 dict(text="Plant your free hand on a bench.", poses=[], tr="cut", layers=SIDE(), scribbles=SIDEMARK, labels=[L("Plant", "HAND ON THE BENCH")], sfx=[("Plant", "pop", .3)]),
 dict(text="Lock your body still like a statue.", poses=[], tr="cut", layers=SIDE(), scribbles=SIDEMARK, labels=[L("Lock", "BODY LOCKED")], sfx=[("Lock", "es_thud", .3)]),
 dict(text="Now, don't pull the weight up.", poses=[], tr="squash", d=0.3, layers=[TIMED("rowgood", [(0, 0)])], labels=[L("don't", "DON'T PULL UP")], sfx=[("don't", "es_error", .25)]),
 dict(text="Pull your elbow back and down toward your hip.", poses=[], tr="cut", layers=[TIMED("rowgood", [(0, 0), (1, "elbow"), (2, "back"), (3, "down"), (4, "hip.")])],
      labels=[L("elbow", "ELBOW BACK + DOWN")], scribbles=[dict(kind="arrow", at="back", x=0.66, y=0.19, x1=0.38, y1=0.22, bend=-0.12, color=GRN)], sfx=[("elbow", "pop", .3), ("hip.", "pop", .3)]),
 dict(text="Imagine you're trying to put your elbow in your back pocket.", poses=[], tr="cut", layers=[TIMED("rowgood", [(4, 0)])], keys=[(0, 1.0, .5, .5), ("E", 1.05, .45, .45)],
      labels=[L("pocket.", "ELBOW TO POCKET")], sfx=[("pocket.", "es_ding", .3)]),
 dict(text="And keep that shoulder pulled away from your ear the whole time.", poses=[], tr="cut", layers=[ANIM("rowgood", GOOD, fps=5)], labels=[L("shoulder", "SHOULDER DOWN")], sfx=[("shoulder", "pop", .3)]),
 dict(text="Feel that?", poses=[], tr="cut", layers=[ANIM("rowgood", GOOD, fps=6)], sfx=[("Feel", "pop", .3)]),
 dict(text="That's your lat waking up.", poses=[], tr="cut", layers=[ANIM("rowgood", GOOD, fps=6)], labels=[L("lat", "ELBOW TO POCKET = LATS ON FIRE")], sfx=[("waking", "es_rise", .3)]),
 dict(text="Do this on your next set and your back will thank you.", poses=[], tr="squash", d=0.3, layers=[TIMED("talk6", [(4, 0), (5, "thank")])], labels=[L("next", "DO IT NEXT SET")], sfx=[("next", "pop", .3)]),
 dict(text="Now go fix it!", poses=[], tr="cut", layers=[TIMED("talk6", [(0, 0)])], labels=[L("fix", "PULL BACK, NOT UP")], sfx=[("fix", "es_ding", .3)]),
]
PLAN = dict(plan(24, S), words=f"{HERE}/voice/short24_cut.words.json", voice=f"{HERE}/voice/short24_cut.wav", dir=f"{HERE}/scenes_s24", music_db=22, sfx_db=16, duck=True, cap_y=0.87)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short24.mp4")

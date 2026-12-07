# SHORT 20 "Useless Curls? Stop Swinging" (topic list 7 Dec, #5). Hook formula (LESSONS analytics): viewer's own habit + number +
# "that's the problem"; frame 1 = the swing curl, big. Sprite-sheet animation (approved method), labels off the body, 26 s, loops.
# usage: LUFS=-14 python3 short20/short20_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
SP = f"{HERE}/short20/spr"
SCALE = {"strict": 0.265, "swing": 0.33}
def fr(n): return sorted(glob.glob(f"{SP}/{n}/f*.png"))
def ANIM(n, seq, fps=8, dur=12, **k):  # sprite frames as timed poses (hard switches)
    f = fr(n); poses = [(f[seq[i % len(seq)]], round(i / fps, 3)) for i in range(int(dur * fps))]
    return act(poses, **{"w": SCALE.get(n, 0.33), "y": 0.47, **k})
def TIMED(n, pairs, **k): f = fr(n); return act([(f[i], t) for i, t in pairs], **{"w": SCALE.get(n, 0.33), "y": 0.47, **k})
SWING = [0, 1, 2, 3, 4, 4, 5, 6, 7, 7]
S = [
 dict(text="You curl twenty kilos, but your arms never grow?", poses=[], layers=[ANIM("swing", [4, 4, 4, 5, 6, 7, 0, 1, 2, 3, 4, 4, 5, 6, 7, 7, 0, 1, 2, 3], fps=9)],
      labels=[lab(0, "20 KG", x=0.8, y=0.42), lab("never", "ARMS NOT GROWING?", y=0.1, fixed=True)], keys=hook_keys((.5, .3)),
      sfx=[(0, "whoosh_big", .2), ("twenty", "es_thud", .3), ("never", "es_error", .25)]),
 dict(text="That's the problem.", poses=[], tr="squash", d=0.3, layers=[ANIM("swing", [3, 4, 4, 4, 4, 4], fps=6)],
      labels=[lab("problem.", "THE SWING", y=0.09, fixed=True)], sfx=[("problem.", "pop", .3)], shake=[("problem.", .02)]),
 dict(text="Look at your back. It swings.", poses=[], tr="cut", layers=[ANIM("swing", SWING, fps=7)], keys=[(0, 1.0, .5, .5), ("E", 1.05, .5, .5)],
      labels=[lab("swings.", "BACK SWINGS", y=0.09, fixed=True)], sfx=[("swings.", "es_boing", .3)]),
 dict(text="Your hips throw the weight up, not your biceps.", poses=[], tr="cut", layers=[ANIM("swing", SWING, fps=9)],
      labels=[lab("hips", "HIPS DO THE WORK", y=0.09, fixed=True, until="biceps."), lab("biceps.", "BICEPS: 0%", y=0.09, fixed=True)], sfx=[("hips", "pop", .3), ("biceps.", "es_error", .25)]),
 dict(text="Drop to twelve.", poses=[], tr="brush", d=0.3, layers=[TIMED("strict", [(0, 0)])], labels=[lab("twelve.", "12 KG", x=0.78, y=0.42)], sfx=[("twelve.", "chime", .4)]),
 dict(text="Pin your elbows to your sides.", poses=[], tr="cut", layers=[TIMED("strict", [(0, 0), (1, 0.6), (0, 1.2)])], keys=[(0, 1.0, .5, .5), ("E", 1.05, .5, .5)],
      labels=[lab("elbows", "ELBOWS PINNED", y=0.09, fixed=True)], sfx=[("elbows", "pop", .3)]),
 dict(text="Curl up, squeeze for one second, lower for three.", poses=[], tr="cut",
      layers=[TIMED("strict", [(0, 0), (1, "up,"), (2, "up,+0.15"), (3, "squeeze"), (4, "squeeze+0.5"), (5, "lower"), (6, "lower+0.8"), (7, "three.")])],
      labels=[lab("up,", "UP", y=0.09, fixed=True, until="squeeze"), lab("squeeze", "SQUEEZE 1 s", y=0.09, fixed=True, until="lower"), lab("lower", "DOWN 3 s", y=0.09, fixed=True)],
      sfx=[("up,", "pop", .3), ("squeeze", "es_grit", .25), ("lower", "pop", .3)]),
 dict(text="No swing, no momentum.", poses=[], tr="cut", layers=[ANIM("strict", [0, 1, 2, 3, 4, 4, 5, 6, 7, 7], fps=6)], labels=[lab("No", "NO SWING", y=0.09, fixed=True)], sfx=[("No", "pop", .3)]),
 dict(text="Every inch of the rep is pure biceps.", poses=[], tr="cut", layers=[ANIM("strict", [3, 4, 4, 4, 3, 4, 4, 4], fps=4)], keys=[(0, 1.0, .5, .5), ("E", 1.05, .5, .5)],
      labels=[lab("pure", "100% BICEPS", y=0.09, fixed=True)], particles=[dict(at="pure", x=0.45, y=0.35, spread=0.3)], sfx=[("pure", "es_ding", .3)]),
 dict(text="Lighter weight, bigger arms.", poses=[], tr="squash", d=0.3, layers=[TIMED("talk2", [(3, 0), (2, "bigger")], w=0.4, y=0.47)],
      labels=[lab("Lighter", "LIGHTER = BIGGER", y=0.09, fixed=True)], sfx=[("Lighter", "pop", .3), ("bigger", "es_flex" if False else "pec_bounce", .3)]),
 dict(text="Try it on your next set.", poses=[], tr="cut", layers=[TIMED("talk2", [(0, 0), (5, "next")], w=0.4, y=0.47)],
      labels=[lab("Try", "TRY IT NEXT SET", y=0.09, fixed=True)], sfx=[("Try", "pop", .3), ("next", "es_ding", .3)]),
]
PLAN = dict(plan(20, S), words=f"{HERE}/voice/short20_cut.words.json", voice=f"{HERE}/voice/short20_cut.wav", dir=f"{HERE}/scenes_s20", music_db=22, sfx_db=16, duck=True, cap_y=0.87)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short20.mp4")

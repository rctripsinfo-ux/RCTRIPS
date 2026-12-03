# SHORT 17 "Dips Hurting Your Shoulders? The Safe Way to Do Them" (chair dips) in the Day-1 "Build Muscle the Lazy Way" format.
# Hook = a pain the viewer already knows (front of the shoulder hurts), frame 1 = the too-deep dip, big.
# usage: LUFS=-14 python3 short17/short17_plan.py
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
I = f"{HERE}/short17/img"
def B(n): return f"{I}/{n}_al.png"
def DP(seq, **k): return act([(B(p), a) for p, a in seq], **{"w": 0.96, "y": 0.58, **k})
def REPS(a, b, n, step, t0=0.0): return [(a if i % 2 == 0 else b, round(t0 + i * step, 2)) for i in range(n)]
def INS(at, n, crop, mark, until=None): return dict(at=at, until=until, asset=B(n), crop=crop, x=0.82, y=0.14, r=0.12, bg=(236, 230, 214), mark=mark, mark_delay=0.15)
DEEP, FLARE, FAR, TRI = (0.5, 0.44, 0.25), (0.47, 0.37, 0.25), (0.37, 0.33, 0.25), (0.65, 0.4, 0.25)
S = [
 dict(text="Doing chair dips and the front of your shoulder hurts?", poses=[], layers=[DP(REPS("dp_top", "dp_deep", 6, 0.45))], labels=[lab("shoulder", "SHOULDER HURTS?", y=0.14)],
      insets=[INS("hurts?", "dp_deep", DEEP, "x")], keys=hook_keys((.5, .45)), sfx=[(0, "whoosh_big", .2), ("shoulder", "es_error", .25)]),
 dict(text="It's not your triceps. It's how deep you go.", poses=[], tr="squash", d=0.37, layers=[DP([("dp_top", 0), ("dp_deep", "deep")])], labels=[lab("deep", "HOW DEEP YOU GO", y=0.14)],
      shake=[("deep", .03)], sfx=[("deep", "es_thud", .3)]),
 dict(text="Deeper means more gains, right?", poses=[], tr="cut", layers=[DP([("dp_deep", 0)]), mini("s6_mini_squint_cut")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 dict(text="Wrong.", poses=[], tr="cut", layers=[act([("g_point", 0)])], labels=[lab(0, "WRONG", y=0.14)], sfx=[(0, "es_error", .25)]),
 card("Mistake one.", "#1", "TOO DEEP", "brush"),
 dict(text="Going too deep. Past ninety degrees, your shoulder rolls forward and gets squeezed.", poses=[], tr="brush", d=0.3,
      layers=[DP([("dp_top", 0), ("dp_good", "deep."), ("dp_deep", "Past")], enter=("slide_r", 0.5), shiver=[("squeezed.", "squeezed.+0.8")])],
      labels=[lab("Past", "PAST 90° = PAIN", y=0.14)], insets=[INS("rolls", "dp_deep", DEEP, "x")], sfx=[("Past", "pop", .3), ("squeezed.", "es_grit", .3)]),
 card("Mistake two.", "#2", "ELBOWS OUT", "brush"),
 dict(text="Elbows flaring out to the sides. Now your shoulders take the load, not your triceps.", poses=[], tr="brush", d=0.3, layers=[DP([("dp_top", 0), ("dp_flare", "flaring")], enter=("slide_r", 0.5))],
      labels=[lab("flaring", "ELBOWS OUT", y=0.14, until="shoulders"), lab("shoulders", "SHOULDERS DO THE WORK", y=0.14)], insets=[INS("shoulders", "dp_flare", FLARE, "x")],
      sfx=[("flaring", "pop", .3), ("shoulders", "es_error", .25)]),
 card("Mistake three.", "#3", "HIPS AWAY", "iris:1.0,0.4"),
 dict(text="Hips drifting away from the chair. That pulls your shoulders forward even more.", poses=[], tr="brush", d=0.3, layers=[DP([("dp_top", 0), ("dp_far", "drifting")], enter=("slide_r", 0.5))],
      labels=[lab("drifting", "HIPS AWAY", y=0.14, until="pulls"), lab("pulls", "SHOULDERS PULLED FORWARD", y=0.14)], insets=[INS("pulls", "dp_far", FAR, "x")],
      sfx=[("drifting", "pop", .3), ("pulls", "es_error", .25)]),
 dict(text="The fix. Hips close to the chair, elbows pointing straight back.", poses=[], tr="squash", d=0.37, layers=[DP([("dp_top", 0), ("dp_good", "elbows")])],
      labels=[lab("fix.", "THE FIX", y=0.1), lab("Hips", "HIPS CLOSE", y=0.17, until="elbows"), lab("elbows", "ELBOWS BACK", y=0.17)],
      sfx=[("fix.", "chime", .4), ("Hips", "pop", .3), ("elbows", "pop", .3)]),
 dict(text="Lower only until your upper arms are parallel to the floor. Chest up, shoulders down, then push up.", poses=[], tr="cut",
      layers=[DP([("dp_top", 0), ("dp_good", "Lower"), ("dp_good_red", "parallel"), ("dp_top", "push")])],
      labels=[lab("parallel", "STOP AT 90°", y=0.1), lab("Chest", "CHEST UP", y=0.17, until="push"), lab("push", "PUSH UP", y=0.17)], insets=[INS("parallel", "dp_good_red", TRI, "tick")],
      sfx=[("parallel", "pop", .3), ("Chest", "pop", .3), ("push", "whoosh_short", .25)]),
 dict(text="Wow. Less depth, and my triceps are burning.", poses=[], tr="cut", layers=[DP(REPS("dp_top", "dp_good_red", 8, 0.45)), mini("mini_laugh_cut", "l")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 dict(text="Exactly. Three sets of ten. Bend your knees to make it easier.", poses=[], tr="fade", d=0.3, layers=[DP(REPS("dp_top", "dp_good_red", 10, 0.5))],
      labels=stack([("Three", "3 x 10"), ("knees", "BEND KNEES = EASIER")], y0=0.1, dy=0.065), particles=[dict(at="Three", x=0.5, y=0.4, spread=0.4)],
      sfx=[("Three", "pop", .3), ("knees", "pop", .3)]),
 dict(text="Does your shoulder hurt on dips? Yes or no below.", poses=[], tr="cut", layers=[act([("g_think", 0), ("g_point", "Yes")]), mini("s9_mini_point_cut")],
      labels=[lab("Yes", "YES or NO?", y=0.14)], keys=[(0, 1.04, .5, .5)], sfx=[(0, "pop_soft", .3), ("Yes", "pop", .3)]),
]
PLAN = dict(plan(17, S), words=f"{HERE}/voice/short17_cut.words.json", voice=f"{HERE}/voice/short17_cut.wav", dir=f"{HERE}/scenes_s17", music_db=22, sfx_db=16, duck=True)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short17.mp4")

# SHORT 19 "Useless Mountain Climbers? Stop Bouncing Your Hips" in the Day-1 "Build Muscle the Lazy Way" format.
# Hook = a feeling the viewer already knows (out of breath, abs feel nothing), frame 1 = the butt-up / bouncing climber, big.
# Self-review: LESSONS.md checklist (label_qa clean, cap_y .88 for full-body poses, no fixed labels, no E-anchors).
# usage: LUFS=-14 python3 short19/short19_plan.py
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
I = f"{HERE}/short19/img"
def B(n): return f"{I}/{n}_al.png"
def MC(seq, **k): return act([(B(p), a) for p, a in seq], **{"w": 1.0, "y": 0.5, **k})
def REPS(a, b, n, step, t0=0.0): return [(a if i % 2 == 0 else b, round(t0 + i * step, 2)) for i in range(n)]
def INS(at, n, crop, mark, until=None): return dict(at=at, until=until, asset=B(n), crop=crop, x=0.82, y=0.14, r=0.12, bg=(236, 230, 214), mark=mark, mark_delay=0.15)
ABS, WRIST = (0.64, 0.45, 0.25), (0.76, 0.54, 0.25)
S = [
 dict(text="Doing mountain climbers, out of breath, but your abs feel nothing?", poses=[], layers=[MC(REPS("mc_bounce", "mc_butt", 10, 0.3))],
      labels=[lab("nothing?", "ABS FEEL NOTHING?", y=0.2)], keys=hook_keys((.5, .45)), sfx=[(0, "whoosh_big", .2), ("breath,", "es_boing", .25), ("nothing?", "es_error", .25)]),
 dict(text="Your hips are the problem.", poses=[], tr="squash", d=0.37, layers=[MC([("mc_butt", 0)])], labels=[lab("hips", "IT'S YOUR HIPS", y=0.2)], sfx=[("hips", "pop", .3)]),
 dict(text="I thought I was just unfit.", poses=[], tr="cut", layers=[MC(REPS("mc_bounce", "mc_butt", 6, 0.3)), mini("s6_mini_squint_cut")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 card("Mistake one.", "#1", "BUTT UP", "brush"),
 dict(text="Butt up in the air. Now it's easy, and your abs switch off.", poses=[], tr="brush", d=0.3, layers=[MC([("mc_plank", 0), ("mc_butt", "Butt")], enter=("slide_r", 0.5))],
      labels=[lab("air.", "BUTT UP", y=0.2, until="abs"), lab("abs", "ABS SWITCH OFF", y=0.2)], sfx=[("Butt", "pop", .3), ("abs", "es_error", .25)]),
 card("Mistake two.", "#2", "BOUNCING HIPS", "brush"),
 dict(text="Hips bouncing up and down with every step. That's just cardio, not core.", poses=[], tr="brush", d=0.3, layers=[MC(REPS("mc_bounce", "mc_knee", 10, 0.28), enter=("slide_r", 0.5))],
      labels=[lab("bouncing", "BOUNCING HIPS", y=0.2, until="cardio,"), lab("cardio,", "CARDIO, NOT CORE", y=0.2)], sfx=[("bouncing", "es_boing", .3), ("cardio,", "es_error", .25)]),
 card("Mistake three.", "#3", "HANDS TOO FAR", "iris:1.0,0.4"),
 dict(text="Hands way in front of your shoulders. Your wrists and shoulders take the beating.", poses=[], tr="brush", d=0.3, layers=[MC([("mc_plank", 0), ("mc_hands", "Hands")], enter=("slide_r", 0.5))],
      labels=[lab("Hands", "HANDS TOO FAR", y=0.2, until="wrists"), lab("wrists", "WRISTS HURT", y=0.2)], insets=[INS("wrists", "mc_hands", WRIST, "x")],
      sfx=[("Hands", "pop", .3), ("wrists", "es_error", .25)]),
 dict(text="The fix. Hands under your shoulders, body flat like a plank.", poses=[], tr="squash", d=0.37, layers=[MC([("mc_butt", 0), ("mc_plank", "Hands")])],
      labels=[lab("fix.", "THE FIX", y=0.14), lab("Hands", "HANDS UNDER SHOULDERS", y=0.21, until="flat"), lab("flat", "BODY FLAT", y=0.21)],
      sfx=[("fix.", "chime", .4), ("Hands", "pop", .3), ("flat", "pop", .3)]),
 dict(text="Drive one knee toward your chest, keep your hips still, then switch. Slow and controlled.", poses=[], tr="cut",
      layers=[MC([("mc_plank", 0), ("mc_knee", "knee"), ("mc_plank", "switch."), ("mc_knee_red", "Slow")])],
      labels=[lab("knee", "KNEE TO CHEST", y=0.14, until="hips"), lab("hips", "HIPS STILL", y=0.14, until="Slow"), lab("Slow", "SLOW + CONTROLLED", y=0.14)],
      insets=[INS("Slow", "mc_knee_red", ABS, "tick")], sfx=[("knee", "pop", .3), ("hips", "pop", .3), ("Slow", "pop", .3)]),
 dict(text="Slow?! Now my abs are on fire!", poses=[], tr="cut", layers=[MC(REPS("mc_plank", "mc_knee_red", 6, 0.6)), mini("mini_laugh_cut", "l")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3), ("fire!", "es_grit", .25)]),
 dict(text="Exactly. Three sets of twenty slow reps. Speed comes later.", poses=[], tr="fade", d=0.3, layers=[MC(REPS("mc_plank", "mc_knee_red", 10, 0.55))],
      labels=[lab("Three", "3 x 20 SLOW", y=0.2, until="Speed"), lab("Speed", "SPEED COMES LATER", y=0.2)], particles=[dict(at="Three", x=0.5, y=0.4, spread=0.4)],
      sfx=[("Three", "pop", .3), ("Speed", "pop", .3)]),
 dict(text="Were you bouncing too? Comment yes or no.", poses=[], tr="cut", layers=[act([("g_think", 0), ("g_point", "Comment")]), mini("s9_mini_point_cut")],
      labels=[lab("Comment", "YES or NO?", y=0.14)], keys=[(0, 1.04, .5, .5)], sfx=[(0, "pop_soft", .3), ("Comment", "pop", .3)]),
]
PLAN = dict(plan(19, S), words=f"{HERE}/voice/short19_cut.words.json", voice=f"{HERE}/voice/short19_cut.wav", dir=f"{HERE}/scenes_s19", music_db=22, sfx_db=16, duck=True, cap_y=0.88)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short19.mp4")

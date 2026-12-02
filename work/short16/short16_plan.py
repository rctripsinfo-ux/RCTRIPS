# SHORT 16 "You're Doing Crunches Wrong: Here's Why Your Neck Hurts" in the Day-1 "Build Muscle the Lazy Way" format.
# Hook = a pain the viewer already knows (neck hurts more than abs), frame 1 = the exact bad crunch, big.
# usage: LUFS=-14 python3 short16/short16_plan.py
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
I = f"{HERE}/short16/img"
def B(n): return f"{I}/{n}_al.png"
def CR(seq, **k): return act([(B(p), a) for p, a in seq], **{"w": 1.0, "y": 0.56, **k})
def REPS(a, b, n, step, t0=0.0): return [(a if i % 2 == 0 else b, round(t0 + i * step, 2)) for i in range(n)]
def INS(at, n, crop, mark, until=None): return dict(at=at, until=until, asset=B(n), crop=crop, x=0.8, y=0.16, r=0.12, bg=(236, 230, 214), mark=mark, mark_delay=0.15)
NECK, HIP, ABS = (0.14, 0.62, 0.25), (0.53, 0.62, 0.25), (0.43, 0.72, 0.25)
S = [
 dict(text="Doing crunches and your neck hurts more than your abs?", poses=[], layers=[CR(REPS("cn_pull", "cn_down", 8, 0.35))], labels=[lab("neck", "NECK HURTS?", y=0.3)],
      insets=[INS("neck", "cn_pull", NECK, "x")], keys=hook_keys((.3, .55)), sfx=[(0, "whoosh_big", .2), ("neck", "es_error", .25)]),
 dict(text="You're not alone. Almost everyone does this.", poses=[], tr="squash", d=0.37, layers=[CR(REPS("cn_down", "cn_pull", 6, 0.4))], labels=[lab("everyone", "ALMOST EVERYONE", y=0.3)],
      sfx=[("everyone", "pop", .3)]),
 dict(text="Guilty. My neck is on fire.", poses=[], tr="cut", layers=[CR([("cn_pull", 0)]), mini("s3_mini_disappointed_cut")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3), ("fire.", "es_grit", .25)]),
 card("Mistake one.", "#1", "PULLING YOUR HEAD", "brush"),
 dict(text="You pull your head with your hands.", poses=[], tr="brush", d=0.3, layers=[CR(REPS("cn_down", "cn_pull", 6, 0.35), enter=("slide_r", 0.5))], labels=[lab("pull", "PULLING HEAD", y=0.3)],
      insets=[INS("hands.", "cn_pull", NECK, "x")], sfx=[("pull", "pop", .3), ("hands.", "es_error", .25)]),
 dict(text="Your neck does the work, your abs just watch.", poses=[], tr="cut", layers=[CR([("cn_pull", 0)], shiver=[("neck", "work,")])],
      labels=[lab("neck", "NECK WORKS", y=0.24), lab("watch.", "ABS JUST WATCH", y=0.31)], keys=[(0, 1.0, .5, .5), ("E", 1.12, .3, .6)], sfx=[("neck", "pop", .3), ("watch.", "es_boing", .25)]),
 card("Mistake two.", "#2", "SITTING ALL THE WAY UP", "brush"),
 dict(text="You sit all the way up.", poses=[], tr="brush", d=0.3, layers=[CR([("cn_down", 0), ("cn_situp", "sit")], ghost=dict(asset=B("cn_down"), at="sit", alpha=0.3))],
      labels=[lab("up.", "FULL SIT-UP", y=0.3)], sfx=[("sit", "whoosh_short", .25), ("up.", "pop", .3)]),
 dict(text="Halfway, your abs switch off and your hip flexors take over.", poses=[], tr="cut", layers=[CR([("cn_situp", 0)])],
      labels=[lab("off", "ABS SWITCH OFF", y=0.24, until="hip"), lab("hip", "HIP FLEXORS TAKE OVER", y=0.24)], insets=[INS("hip", "cn_situp", HIP, "x")],
      sfx=[("off", "es_error", .25), ("hip", "pop", .3)]),
 card("The fix.", "#3", "SHORT + SLOW", "iris:1.0,0.4"),
 dict(text="Fingertips lightly behind your ears, elbows wide.", poses=[], tr="brush", d=0.3, layers=[CR([("cn_down", 0)], enter=("slide_r", 0.5))],
      labels=[lab("Fingertips", "FINGERTIPS ONLY", y=0.24), lab("elbows", "ELBOWS WIDE", y=0.31)], keys=[(0, 1.0, .5, .5), ("E", 1.15, .25, .6)],
      sfx=[("Fingertips", "pop", .3), ("elbows", "pop", .3)]),
 dict(text="Keep a fist of space between your chin and chest.", poses=[], tr="cut", layers=[CR([("cn_up", 0)])], labels=[lab("fist", "FIST OF SPACE", y=0.3)],
      arcs=[dict(at="fist", x=0.2, y=0.6, r=0.07, a0=200, a1=380)], keys=[(0, 1.0, .5, .5), ("E", 1.15, .25, .6)], sfx=[("fist", "pop", .3)]),
 dict(text="Curl your ribs toward your hips, just until your shoulder blades lift.", poses=[], tr="cut", layers=[CR([("cn_down", 0), ("cn_up", "Curl"), ("cn_down", "hips,"), ("cn_up", "shoulder")])],
      labels=[lab("ribs", "RIBS TO HIPS", y=0.24, until="blades"), lab("blades", "SHOULDER BLADES UP", y=0.24)], sfx=[("ribs", "pop", .3), ("blades", "pop", .3)]),
 dict(text="Squeeze, then lower slowly.", poses=[], tr="cut", layers=[CR([("cn_up_red", 0), ("cn_down", "lower")])], labels=[lab("Squeeze,", "SQUEEZE", y=0.24), lab("slowly.", "LOWER SLOWLY", y=0.31)],
      insets=[INS("Squeeze,", "cn_up_red", ABS, "tick")], sfx=[("Squeeze,", "pop", .3), ("slowly.", "chime", .4)]),
 dict(text="That's tiny! But my abs are actually burning.", poses=[], tr="cut", layers=[CR(REPS("cn_down", "cn_up_red", 8, 0.45)), mini("mini_laugh_cut", "l")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 dict(text="That's the point. Three sets of fifteen slow crunches. Short range, real squeeze.", poses=[], tr="fade", d=0.3, layers=[CR(REPS("cn_down", "cn_up_red", 12, 0.55))],
      labels=stack([("Three", "3 x 15 SLOW"), ("Short", "SHORT RANGE"), ("real", "REAL SQUEEZE")], y0=0.18, dy=0.065), particles=[dict(at="squeeze.", x=0.45, y=0.5, spread=0.4)],
      sfx=[("Three", "pop", .3), ("Short", "pop", .3), ("real", "pop", .3), ("squeeze.", "chime", .4)]),
 dict(text="Did your neck hurt before? Yes or no in the comments.", poses=[], tr="cut", layers=[act([("g_think", 0), ("g_point", "Yes")]), mini("s9_mini_point_cut")],
      labels=[lab("Yes", "YES or NO?", y=0.14)], keys=[(0, 1.04, .5, .5)], sfx=[(0, "pop_soft", .3), ("Yes", "pop", .3)]),
]
PLAN = dict(plan(16, S), words=f"{HERE}/voice/short16_cut.words.json", voice=f"{HERE}/voice/short16_cut.wav", dir=f"{HERE}/scenes_s16", music_db=22, sfx_db=16, duck=True)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short16.mp4")

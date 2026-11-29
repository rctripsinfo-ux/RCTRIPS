# SHORT 14 "Why Your Plank Is Useless (And the 10-Second Fix)" in the Day-1 "Build Muscle the Lazy Way" format (owner, 28 Nov 2026):
# white set, act() pose swaps, auto-placed labels, #N slate cards, inset badges with tick/X, brush/squash/iris transitions, Mini-H cameo with focus blur.
# usage: LUFS=-14 python3 short14/short14_plan.py
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
I = f"{HERE}/short14/img"
def B(n): return f"{I}/{n}_al.png"
def PK(seq, **k): return act([(B(p), a) for p, a in seq], **{"w": 1.0, "y": 0.56, **k})          # plank poses (side view, one canvas)
def REPS(a, b, n, step, t0=0.0): return [(a if i % 2 == 0 else b, round(t0 + i * step, 2)) for i in range(n)]
def INS(at, n, crop, mark, until=None): return dict(at=at, until=until, asset=B(n), crop=crop, x=0.8, y=0.16, r=0.12, bg=(236, 230, 214), mark=mark, mark_delay=0.15)
BACK, ABS = (0.46, 0.62, 0.25), (0.43, 0.53, 0.25)
S = [
 dict(text="You can hold a plank for two minutes?", poses=[], layers=[PK([("pk_ok", 0), ("pk_shake", "plank")], shiver=[("plank", "minutes?")])], labels=[lab("two", "2 MINUTES?", y=0.3)],
      keys=hook_keys((.45, .5)), sfx=[(0, "whoosh_big", .2), ("two", "pop", .3)]),
 dict(text="That's the problem. Your plank is probably useless.", poses=[], tr="squash", d=0.37, layers=[PK([("pk_sag", 0)])], labels=[lab("useless.", "USELESS", y=0.3)],
      insets=[INS("useless.", "pk_sag", BACK, "x")], shake=[("useless.", .03)], sfx=[("problem.", "es_error", .25), ("useless.", "pop", .3)]),
 dict(text="Useless? I was shaking the whole time!", poses=[], tr="cut", layers=[PK([("pk_shake", 0)], shiver=[(0, "time!")]), mini("s3_mini_disappointed_cut")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 dict(text="Shaking from the wrong muscles.", poses=[], tr="cut", layers=[PK([("pk_shake", 0)], shiver=[(0, "muscles.")])], labels=[lab("wrong", "WRONG MUSCLES", y=0.3)], sfx=[("wrong", "es_error", .25)]),
 dict(text="Look. Hips sagging, your lower back takes the load, not your abs.", poses=[], tr="brush", d=0.3, layers=[PK([("pk_ok", 0), ("pk_sag", "sagging,")], ghost=dict(asset=B("pk_ok"), at="sagging,", alpha=0.3))],
      labels=[lab("sagging,", "HIPS SAG", y=0.28, until="abs."), lab("abs.", "BACK WORKS, NOT ABS", y=0.28)], insets=[INS("back", "pk_sag", BACK, "x")],
      keys=[(0, 1.0, .5, .5), ("E", 1.08, .5, .55)], sfx=[("sagging,", "pop", .3), ("back", "es_error", .25)]),
 dict(text="Or hips too high. Then it's just resting.", poses=[], tr="squash", d=0.37, layers=[PK([("pk_high", 0)])], labels=[lab("high.", "TOO HIGH", y=0.2, until="resting."), lab("resting.", "= RESTING", y=0.2)],
      sfx=[("high.", "pop", .3), ("resting.", "es_boing", .25)]),
 dict(text="Here's the ten-second fix.", poses=[], tr="cut", layers=[act([("g_point", 0), ("g_thumbs", "fix.")])], labels=[lab("ten-second", "10-SECOND FIX", y=0.14)], sfx=[("ten-second", "pop", .3)]),
 card("Fix one.", "#1", "STRAIGHT LINE", "brush"),
 dict(text="Body in one straight line, head to heels.", poses=[], tr="brush", d=0.3, layers=[PK([("pk_sag", 0), ("pk_ok", "straight")], enter=("slide_r", 0.5))],
      labels=[lab("head", "HEAD TO HEELS", y=0.28)], arcs=[dict(at="line,", x=0.5, y=0.45, r=0.1, a0=180, a1=360)], sfx=[("straight", "whoosh_short", .25), ("head", "pop", .3)]),
 card("Fix two.", "#2", "SQUEEZE", "brush"),
 dict(text="Squeeze your glutes and pull your belly button in, like someone's about to punch you.", poses=[], tr="brush", d=0.3, layers=[PK([("pk_ok", 0), ("pk_red", "Squeeze")], enter=("slide_r", 0.5))],
      labels=[lab("glutes", "SQUEEZE GLUTES", y=0.24), lab("belly", "BELLY BUTTON IN", y=0.31)], insets=[INS("belly", "pk_red", ABS, "tick")], shake=[("punch", .04)],
      sfx=[("Squeeze", "pop", .3), ("belly", "pop", .3), ("punch", "es_impact", .2)]),
 card("Fix three.", "#3", "PUSH + PULL", "iris:1.0,0.4"),
 dict(text="Push the floor away with your forearms and pull your elbows toward your toes.", poses=[], tr="brush", d=0.3, layers=[PK([("pk_red", 0), ("pk_push", "Push")])],
      labels=[lab("Push", "PUSH THE FLOOR", y=0.24), lab("pull", "ELBOWS TO TOES", y=0.31)], sfx=[("Push", "pop", .3), ("pull", "pop", .3)]),
 dict(text="Okay... ten seconds feels like a minute now.", poses=[], tr="cut", layers=[PK([("pk_shake", 0)], shiver=[(0, "now.")]), mini("s6_mini_squint_cut", "l")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3), ("minute", "es_grit", .25)]),
 dict(text="Exactly. That's a real plank.", poses=[], tr="cut", layers=[PK([("pk_red", 0)])], labels=[lab("real", "REAL PLANK", y=0.28)], particles=[dict(at="plank.", x=0.5, y=0.45, spread=0.4)],
      sfx=[("real", "chime", .4)]),
 dict(text="Do five holds of ten seconds. Quality beats time.", poses=[], tr="fade", d=0.3, layers=[PK([("pk_ok", 0), ("pk_red", "Quality")])],
      labels=stack([("five", "5 x 10 SEC"), ("Quality", "QUALITY > TIME")], y0=0.22, dy=0.07), sfx=[("five", "pop", .3), ("Quality", "pop", .3)]),
 dict(text="How long can you hold the real one? Comment your time.", poses=[], tr="cut", layers=[act([("g_think", 0), ("g_point", "Comment")]), mini("s9_mini_point_cut")],
      labels=[lab("Comment", "COMMENT YOUR TIME", y=0.14)], keys=[(0, 1.04, .5, .5)], sfx=[(0, "pop_soft", .3), ("Comment", "pop", .3)]),
]
PLAN = dict(plan(13, S), words=f"{HERE}/voice/short14_cut.words.json", voice=f"{HERE}/voice/short14_cut.wav", dir=f"{HERE}/scenes_s13", music_db=22, sfx_db=16, duck=True)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short14.mp4")

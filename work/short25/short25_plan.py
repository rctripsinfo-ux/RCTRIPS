# SHORT 25 "4 Body Tests Most Gym-Goers Fail (Can You Pass #3?)" (owner 16 Dec: real value, something different). Interactive test format:
# H passes, Kabir fails each test, a fix after every test, stopwatch rings on the timed holds, number cards between tests. HD poses
# (one pose per Codex image, tools/poses_hd.py). Voice sped 1.2x to 64 s.
# usage: LUFS=-14 python3 short25/short25_plan.py
import sys, glob; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
HD = f"{HERE}/short25/hd"
def P(n, i=0): return sorted(glob.glob(f"{HD}/{n}/f*.png"))[i]
def ONE(n, w, x=0.5, y=0.5, **k): return act([(P(n), 0)], w=w, x=x, y=y, **k)
def LOOP2(n, w, step=0.9, x=0.5, y=0.5, **k): return act([(P(n, i % 2), round(i * step, 2)) for i in range(30)], w=w, x=x, y=y, **k)
L = lambda at, t, **k: lab(at, t, y=k.pop("y", 0.1), fixed=True, **k)
RED, GRN = (225, 40, 40), (40, 170, 90)
def RING(at, sec, x=0.82, y=0.27): return dict(at=at, x=x, y=y, r=0.075, dur=2.6, max=sec, unit="sec", color=(15, 139, 133))
def FAILX(at, x, y): return dict(kind="x", at=at, x=x, y=y, size=0.045, color=RED, wd=13)
def OK(at, x, y): return dict(kind="check", at=at, x=x, y=y, size=0.05, color=GRN, wd=13)
H_W, K_W = 0.44, 0.34   # standing H / Kabir widths (canvases 658x1500 / 508x1500)
S = [
 dict(text="Most people who go to the gym fail at least one of these four tests.", poses=[],
      layers=[ONE("h_intro", 0.4, x=0.3, y=0.5), ONE("k_base", 0.31, x=0.74, y=0.5)],
      labels=[L(0, "CAN YOU PASS ALL 4?", until="four"), L("four", "4 TESTS")], keys=[(0, 1.12, .5, .45), (0.35, 1.0, .5, .5), ("E", 1.03, .5, .5)],
      sfx=[(0, "whoosh_big", .2), ("fail", "es_error", .25), ("four", "pop", .3)]),
 dict(text="Stand up, try each one, and keep score.", poses=[], tr="cut", layers=[ONE("h_intro", H_W)], labels=[L("score.", "KEEP SCORE: _ / 4")], sfx=[("score.", "pop", .3)]),
 # ---- TEST 1: deep squat ----
 card("Test one.", "1", "DEEP SQUAT HOLD", "brush"),
 dict(text="Squat all the way down, heels flat on the floor, and hold for thirty seconds.", poses=[], tr="brush", d=0.3, layers=[ONE("h_squat", 0.6, x=0.42, y=0.55)],
      labels=[L("heels", "HEELS FLAT")], rings=[RING("hold", 30)], scribbles=[OK("flat", 0.24, 0.8)], sfx=[("heels", "pop", .3), ("hold", "es_tick", .3)]),
 dict(text="Heels lifting or falling backward?", poses=[], tr="cut", layers=[ONE("k_squat", 0.62, x=0.5, y=0.52, shiver=[(0, "backward?")])],
      labels=[L("Heels", "HEELS UP = FAIL")], scribbles=[FAILX("Heels", 0.82, 0.72)], sfx=[("Heels", "es_error", .25)]),
 dict(text="Your ankles are stiff.", poses=[], tr="cut", layers=[ONE("k_squat", 0.62, x=0.5, y=0.52)], labels=[L("stiff.", "STIFF ANKLES")], sfx=[("stiff.", "es_boing", .3)]),
 dict(text="Fix: ten slow ankle rocks against a wall, every morning.", poses=[], tr="squash", d=0.3, layers=[LOOP2("rock", 0.56, step=0.8, x=0.48, y=0.5)],
      labels=[L("Fix:", "FIX: 10 ANKLE ROCKS")], sfx=[("Fix:", "chime", .4)]),
 # ---- TEST 2: wall angel ----
 card("Test two.", "2", "WALL TEST", "brush"),
 dict(text="Stand with your back flat on a wall, arms up like a goal post.", poses=[], tr="brush", d=0.3, layers=[act([(P("wall"), 0)], w=0.55, y=0.5)],
      labels=[L("back", "BACK ON THE WALL", until="arms"), L("arms", "ARMS = GOAL POST")], sfx=[("back", "pop", .3), ("arms", "pop", .3)]),
 dict(text="Can your elbows and wrists touch the wall?", poses=[], tr="cut", layers=[act([(P("wall"), 0)], w=0.55, y=0.5)],
      labels=[L("elbows", "ELBOWS + WRISTS TOUCH?")], scribbles=[OK("wall?", 0.86, 0.32)], sfx=[("touch", "es_ding", .3)]),
 dict(text="If not, a tight chest and a rounded upper back are pulling you forward.", poses=[], tr="cut", layers=[ONE("k_wall", 0.55, y=0.5)],
      labels=[L("tight", "TIGHT CHEST", until="rounded"), L("rounded", "ROUNDED UPPER BACK")], scribbles=[FAILX("tight", 0.88, 0.74)], sfx=[("tight", "es_error", .25)]),
 dict(text="Fix: ten slow wall slides a day.", poses=[], tr="squash", d=0.3, layers=[LOOP2("wall", 0.55, step=0.9, y=0.5)], labels=[L("Fix:", "FIX: 10 WALL SLIDES")], sfx=[("Fix:", "chime", .4)]),
 # ---- TEST 3: one leg, eyes closed ----
 card("Test three.", "3", "EYES CLOSED BALANCE", "iris:1.0,0.4"),
 dict(text="This one surprises everyone.", poses=[], tr="brush", d=0.3, layers=[ONE("h_intro", H_W)], labels=[L("surprises", "THE SURPRISE")], sfx=[("surprises", "es_rise", .3)]),
 dict(text="Stand on one leg, close your eyes, and hold for twenty seconds.", poses=[], tr="cut", layers=[ONE("h_bal", 0.41, x=0.42, y=0.5)],
      labels=[L("one", "1 LEG", until="close"), L("close", "EYES CLOSED")], rings=[RING("hold", 20)], sfx=[("close", "pop", .3), ("hold", "es_tick", .3)]),
 dict(text="Most people wobble in five.", poses=[], tr="cut", layers=[ONE("k_bal", 0.52, y=0.5, shiver=[(0, 3.0)])], labels=[L("wobble", "WOBBLE IN 5 s")],
      scribbles=[FAILX("five.", 0.86, 0.74)], sfx=[("wobble", "es_boing", .3)]),
 dict(text="Weak balance means weak ankles and hips, and more injuries.", poses=[], tr="cut", layers=[ONE("k_bal", 0.52, y=0.5)],
      labels=[L("Weak", "WEAK ANKLES + HIPS", until="injuries."), L("injuries.", "MORE INJURIES")], sfx=[("injuries.", "es_error", .25)]),
 dict(text="Fix: brush your teeth on one leg.", poses=[], tr="squash", d=0.3, layers=[ONE("h_brush", 0.49, y=0.5)], labels=[L("Fix:", "FIX: BRUSH ON 1 LEG")], sfx=[("Fix:", "chime", .4), ("teeth", "es_ding", .3)]),
 # ---- TEST 4: straight leg raise ----
 card("Test four.", "4", "STRAIGHT LEG RAISE", "brush"),
 dict(text="Lie on your back and raise one straight leg.", poses=[], tr="brush", d=0.3, layers=[ONE("h_leg", 0.9, y=0.5)], labels=[L("straight", "STRAIGHT LEG UP")], sfx=[("raise", "pop", .3)]),
 dict(text="Can it reach ninety degrees?", poses=[], tr="cut", layers=[ONE("h_leg", 0.9, y=0.5)], labels=[L("ninety", "90°?")], scribbles=[OK("degrees?", 0.82, 0.3)], sfx=[("ninety", "es_ding", .3)]),
 dict(text="If not, your hamstrings are tight, and your lower back pays for it.", poses=[], tr="cut", layers=[ONE("k_leg", 0.9, y=0.55)],
      labels=[L("hamstrings", "TIGHT HAMSTRINGS", until="lower"), L("lower", "LOWER BACK PAYS")], scribbles=[FAILX("hamstrings", 0.86, 0.36)], sfx=[("hamstrings", "es_error", .25)]),
 dict(text="Fix: this stretch, thirty seconds, each leg.", poses=[], tr="squash", d=0.3, layers=[ONE("h_stretch", 0.9, y=0.5)], labels=[L("Fix:", "FIX: 30 s EACH LEG")],
      rings=[RING("thirty", 30, y=0.28)], sfx=[("Fix:", "chime", .4)]),
 # ---- SCORE ----
 dict(text="Score four? You're in the top few.", poses=[], tr="squash", d=0.3, layers=[ONE("h_intro", H_W)], labels=[L("four?", "4 / 4 = TOP FEW")], particles=[dict(at="top", x=0.5, y=0.08, spread=0.6)], sfx=[("four?", "es_cheer", .25)]),
 dict(text="Two or three? Normal, but fix them now.", poses=[], tr="cut", layers=[ONE("h_intro", 0.36, x=0.3, y=0.5), ONE("k_base", 0.28, x=0.74, y=0.5)], labels=[L("Two", "2-3 = NORMAL")], sfx=[("Two", "pop", .3)]),
 dict(text="Zero or one? Start today, these fixes take five minutes.", poses=[], tr="cut", layers=[ONE("k_base", K_W)], labels=[L("Zero", "0-1 = START TODAY", until="five"), L("five", "5 MIN A DAY")], sfx=[("Zero", "es_boing", .3), ("five", "pop", .3)]),
 dict(text="Comment your score.", poses=[], tr="squash", d=0.3, layers=[ONE("h_intro", H_W)], labels=[L("Comment", "COMMENT YOUR SCORE")], sfx=[("Comment", "pop", .3)]),
 dict(text="Let's see who's honest.", poses=[], tr="cut", layers=[ONE("h_intro", 0.36, x=0.3, y=0.5), ONE("k_base", 0.28, x=0.74, y=0.5)], labels=[L("honest.", "BE HONEST")], sfx=[("honest.", "es_ding", .3)]),
]
PLAN = dict(plan(25, S), words=f"{HERE}/voice/short25_cut.words.json", voice=f"{HERE}/voice/short25_cut.wav", dir=f"{HERE}/scenes_s25", music_db=22, sfx_db=16, duck=True, cap_y=0.87)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short25.mp4")

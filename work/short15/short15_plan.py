# SHORT 15 "How Many Reps Should You Do? (Strength vs Size, Simply Explained)" in the Day-1 "Build Muscle the Lazy Way" format:
# white set, act() pose swaps (curl reps on one canvas), auto-placed labels, #N slate cards, inset badges, brush/squash/iris, Mini-H cameos.
# usage: LUFS=-14 python3 short15/short15_plan.py
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/week1")
from w1 import *
from director import render
I, P3 = f"{HERE}/short15/img", f"{HERE}/pilot3/img"
def C(n): return f"{I}/{n}_al.png"
def CU(seq, **k): return act([(C(p), a) for p, a in seq], **{"w": 0.82, "y": 0.58, **k})
def REPS(a, b, n, step, t0=0.0): return [(a if i % 2 == 0 else b, round(t0 + i * step, 2)) for i in range(n)]
BIC = dict(asset=f"{P3}/anat_biceps.png", crop=(0.45, 0.5, 0.8), x=0.8, y=0.16, r=0.12, bg=(236, 230, 214))
S = [
 dict(text="Ten reps? Twenty? Fifty?", poses=[], layers=[CU(REPS("curl_a", "curl_b", 8, 0.22))],
      labels=[lab("Ten", "10?", x=0.2, y=0.22), lab("Twenty?", "20?", x=0.5, y=0.14), lab("Fifty?", "50?", x=0.8, y=0.22)], keys=hook_keys((.5, .4)),
      sfx=[(0, "whoosh_big", .2), ("Ten", "pop", .3), ("Twenty?", "pop", .3), ("Fifty?", "pop", .3)]),
 dict(text="Pick random numbers, get random results.", poses=[], tr="squash", d=0.37, layers=[act([("g_shrug", 0), ("g_facepalm", "results.")])],
      labels=[lab("random", "RANDOM REPS", y=0.2), lab("results.", "= RANDOM RESULTS", y=0.27)], sfx=[("random", "pop", .3), ("results.", "es_error", .25)]),
 dict(text="I just stop when I get bored.", poses=[], tr="cut", layers=[CU(REPS("rp_light_a", "rp_light_b", 6, 0.4)), mini("mini_laugh_cut")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 dict(text="That's the problem. Here's the simple rule.", poses=[], tr="cut", layers=[act([("g_facepalm", 0), ("g_point", "Here's")])], labels=[lab("rule.", "THE SIMPLE RULE", y=0.16)],
      sfx=[("problem.", "es_error", .25), ("rule.", "pop", .3)]),
 card("Range one.", "#1", "3-6 REPS", "brush"),
 dict(text="Three to six heavy reps. That builds strength.", poses=[], tr="brush", d=0.3, layers=[CU(REPS("rp_heavy_a", "rp_heavy_b", 6, 0.55), enter=("slide_r", 0.5), shiver=[("heavy", "strength.")])],
      labels=[lab("heavy", "3-6 HEAVY REPS", y=0.16), lab("strength.", "= STRENGTH", y=0.23)], shake=[("heavy", .02)], sfx=[("heavy", "es_thud", .3), ("strength.", "pop", .3)]),
 card("Range two.", "#2", "8-15 REPS", "brush"),
 dict(text="Eight to fifteen reps. That's the sweet spot for muscle size.", poses=[], tr="brush", d=0.3,
      layers=[dict(at=0, w=0.82, x=0.5, y=0.58, enter=("slide_r", 0.5), poses=[(C(p), a) for p, a in REPS("curl_a", "curl_b", 10, 0.36)],
                   ghost=dict(asset=C("curl_a"), at="sweet", alpha=0.3), highlight=dict(base=C("curl_b"), asset=C("curl_b_red"), at="size."))],
      labels=[lab("Eight", "8-15 REPS", y=0.24), lab("sweet", "= MUSCLE SIZE", y=0.31)], insets=[dict(at="size.", mark="tick", **BIC)], particles=[dict(at="size.", x=0.5, y=0.45, spread=0.4)],
      sfx=[("Eight", "pop", .3), ("sweet", "pop", .3), ("size.", "chime", .4)]),
 card("Range three.", "#3", "20+ REPS", "iris:1.0,0.4"),
 dict(text="Twenty plus easy reps. That builds endurance, not much size.", poses=[], tr="brush", d=0.3, layers=[CU(REPS("rp_light_a", "rp_light_b", 14, 0.25), enter=("slide_r", 0.5))],
      labels=[lab("easy", "20+ EASY REPS", y=0.16), lab("endurance,", "= ENDURANCE", y=0.23), lab("size.", "NOT MUCH SIZE", y=0.3)],
      sfx=[("easy", "pop", .3), ("endurance,", "pop", .3), ("size.", "es_error", .25)]),
 dict(text="So for bigger arms, eight to fifteen?", poses=[], tr="cut", layers=[CU([("curl_b", 0)]), mini("s6_mini_squint_cut", "l")], keys=[(0, 1.05, .5, .5)], sfx=[(0, "pop_soft", .3)]),
 dict(text="Yes. But here's the secret.", poses=[], tr="cut", layers=[act([("g_thumbs", 0), ("g_point", "secret.")])], labels=[lab("secret.", "THE SECRET", y=0.16)], sfx=[("Yes.", "pop", .3), ("secret.", "es_rise", .25)]),
 dict(text="The last two reps must feel hard.", poses=[], tr="squash", d=0.37, layers=[CU([("curl_a", 0), ("rp_burn", "last")], shiver=[("last", "hard.")])],
      labels=[lab("last", "LAST 2 REPS = HARD", y=0.16)], insets=[dict(at="hard.", mark="tick", **{**BIC, "asset": C("rp_burn"), "crop": (0.15, 0.24, 0.25)})], sfx=[("last", "es_grit", .3), ("hard.", "pop", .3)]),
 dict(text="If rep fifteen feels easy, the number doesn't matter.", poses=[], tr="cut", layers=[CU(REPS("rp_light_a", "rp_light_b", 6, 0.4))],
      labels=[lab("easy,", "EASY 15?", y=0.16), lab("matter.", "DOESN'T COUNT", y=0.23)], sfx=[("easy,", "es_boing", .25), ("matter.", "es_error", .25)]),
 dict(text="Make it harder. Go slower, add weight, or pause at the top.", poses=[], tr="fade", d=0.3, layers=[CU([("curl_a", 0), ("curl_b", "slower,"), ("rp_heavy_b", "weight,"), ("rp_burn", "pause")])],
      labels=stack([("slower,", "1. GO SLOWER"), ("weight,", "2. ADD WEIGHT"), ("pause", "3. PAUSE AT THE TOP")], y0=0.12, dy=0.065), sfx=[("slower,", "pop", .3), ("weight,", "pop", .3), ("pause", "pop", .3)]),
 dict(text="What's your usual number? Comment below.", poses=[], tr="cut", layers=[act([("g_think", 0), ("g_point", "Comment")]), mini("s9_mini_point_cut")],
      labels=[lab("Comment", "COMMENT YOUR NUMBER", y=0.14)], keys=[(0, 1.04, .5, .5)], sfx=[(0, "pop_soft", .3), ("Comment", "pop", .3)]),
]
PLAN = dict(plan(15, S), words=f"{HERE}/voice/short15_cut.words.json", voice=f"{HERE}/voice/short15_cut.wav", dir=f"{HERE}/scenes_s15", music_db=22, sfx_db=16, duck=True)
if __name__ == "__main__": render(PLAN, f"{HERE}/final/short15.mp4")

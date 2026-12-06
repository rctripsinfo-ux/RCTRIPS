# LONG 13 "What Happens to Your Muscles on a Rest Day (Hour by Hour)" 16:9. Yellow-Dude standard (research/yellowdude/ANALYSIS.md):
# one visual metaphor per sentence (Codex scenes), 3-5 s shots, camera moving on every shot, sprite-sheet animated characters
# (approved 6 Dec: whole character, hard frame switches, never cut-out rigs), 48-hour clock label, no Mini-H.
# usage: LUFS=-14 python3 long13/long13_plan.py [t0 t1]
import os, sys, glob; os.environ["LANDSCAPE"] = "1"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from PIL import Image
from director import render, W, H
IMG, SPR_D = f"{HERE}/long13/img", f"{HERE}/long13/spr"
INK, WHITE, RED, TEAL, YEL, GRN = (20, 24, 30), (255, 255, 255), (214, 48, 49), (15, 139, 133), (255, 214, 79), (60, 200, 120)
def img(n):
    for f in (f"{IMG}/{n}.png", f"{HERE}/long13/concept/{n}.png"):
        if os.path.exists(f): return f
    raise FileNotFoundError(n)
def BG(n, z0=1.0, z1=1.08, f0=(.5, .5), f1=None):  # full Codex scene + a camera move (push / pan)
    return dict(layers=[dict(at=0, w=1.0, x=0.5, y=0.5, asset=img(n), z=-1, puppet=False, breathe=False)], keys=[(0, z0, *f0), ("E", z1, *(f1 or f0))])
def frames(n): return sorted(glob.glob(f"{SPR_D}/{n}/f*.png"))
def wfor(p, h): im = Image.open(p); return h * H * im.width / im.height / W
def SPR(n, fps=10, x=0.5, y=0.55, h=0.8, dur=14, seq=None, **k):  # sprite-sheet animation: hard frame switches
    fr = frames(n); idx = seq or list(range(len(fr)))
    poses = [(fr[idx[i % len(idx)]], round(i / fps, 3)) for i in range(int(dur * fps))]
    return dict(at=k.pop("at", 0), until=k.pop("until", None), w=wfor(fr[0], h), x=x, y=y, poses=poses, puppet=False, breathe=False, **k)
def RUN(n="wk_run", y=0.78, h=0.2, t0=0, t1=4, x0=-0.1, x1=1.1, fps=12, **k):  # sprite that also travels across
    d = SPR(n, fps=fps, x=x1, y=y, h=h, at=t0, **k); d["track"] = [(t0, x0, y), (t1, x1, y)]; return d
def K(at, text, x=0.5, y=0.16, size=120, color=WHITE, until=None, frm="b"):
    return dict(at=at, text=text, x=x, y=y, size=size, color=color, until=until, stroke=10, stroke_fill=INK, **{"from": frm})
CLOCK = {}
def S(text, base, kin=(), sfx=(), clock=None, extra=(), **k):
    d = dict(text=text, poses=[], tr=k.pop("tr", "cut"), layers=list(base["layers"]) + list(extra), keys=k.pop("keys", base["keys"]), kinetic=list(kin), sfx=list(sfx), **k)
    if clock: d["kinetic"].append(dict(at=0, text=clock, x=0.1, y=0.07, size=58, color=YEL, stroke=8, stroke_fill=INK, **{"from": "l"}))
    return d
SET = dict(layers=[], keys=[(0, 1.0, .5, .5), ("E", 1.05, .5, .5)])   # plain teal set for character-only shots
def TALK(**k): return SPR("talk", **{"fps": 6, "x": 0.5, "y": 0.62, "h": 0.75, **k})
CTR = lambda at, a, b, dur, label, col=TEAL, x=0.78, y=0.45: dict(at=at, a=a, b=b, dur=dur, x=x, y=y, size=230, color=col, label=label, stroke=8)
P = lambda *a: [(t, "es_pop", .3) for t in a]
H0, H1, H6, H16, H24, H48 = "HOUR 0", "HOUR 1", "HOUR 6", "HOUR 16", "HOUR 24", "HOUR 48"
SC = [
 # ===== HOOK =====
 S("It's your rest day.", BG("s_bedroom", 1.25, 1.1, (.5, .55)), [K("rest", "REST DAY", 0.5, 0.14, 130)], [(0, "es_ticktock2", .4), ("rest", "es_pop", .3)]),
 S("And you feel guilty.", BG("s_bedroom", 1.1, 1.45, (.5, .55), (.4, .4)), [K("guilty.", "GUILTY?", 0.75, 0.2, 140, RED)], [("guilty.", "es_boing", .3)]),
 S("Your gym bag is staring at you.", BG("s_bedroom", 1.0, 1.5, (.5, .5), (.6, .75)), [K("staring", "STARING...", 0.3, 0.2, 110)], [("staring", "es_squeak", .3)]),
 S("Your friend Kabir is already at the gym. Again.", BG("s_phone", 1.0, 1.15), [K("Again.", "AGAIN.", 0.78, 0.2, 150, RED)], [(0, "es_whoosh", .3), ("Kabir", "es_ding", .3), ("Again.", "es_ding", .3)], tr="squash"),
 S("But here's the twist. Your muscles don't grow in the gym.", SET, [K("twist.", "THE TWIST", 0.5, 0.12, 110, YEL), K("gym.", "NOT IN THE GYM", 0.5, 0.25, 120, RED)],
   [("twist.", "es_rise", .3), ("gym.", "es_error", .3)], extra=[TALK()], shake=[("gym.", .03)]),
 S("They grow on days like today.", SET, [K("today.", "TODAY", 0.5, 0.16, 220, GRN)], [("today.", "es_ding", .3)], extra=[SPR("point", fps=8, x=0.5, y=0.58, h=0.9, seq=[0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3])]),
 S("So let's go inside your muscle and watch it happen, hour by hour.", BG("c1_site", 1.0, 1.7, (.3, .5), (.5, .55)), [K("hour", "HOUR BY HOUR", 0.5, 0.12, 120, YEL)],
   [(0, "es_whoosh2", .3), ("inside", "es_rise", .3)], clock=H0),
 # ===== DAMAGE =====
 S("Hour zero. You just finished your workout.", SET, [K("workout.", "WORKOUT DONE", 0.5, 0.12, 110)], [(0, "es_tick", .3), ("finished", "es_thud", .3)], clock=H0,
   extra=[SPR("squat", fps=6, x=0.5, y=0.58, h=0.85, seq=[0, 1, 2, 3, 4, 5])]),
 S("From the outside, you look pumped.", BG("s_pumped", 1.0, 1.12), [K("pumped.", "PUMPED", 0.25, 0.18, 150, YEL)], [("pumped.", "es_ding", .3)], clock=H0),
 S("From the inside, it looks like this.", BG("s_fibers", 1.5, 1.0), [], [(0, "es_whoosh2", .3), ("this.", "es_rise", .3)], clock=H0, tr="squash"),
 S("Tiny tears in the muscle fibers.", BG("s_fibers", 1.0, 1.5, (.5, .5), (.45, .55)), [K("tears", "TINY TEARS", 0.5, 0.14, 140, RED)], [("tears", "es_impact", .25)], clock=H0, shake=[("tears", .02)]),
 S("That's not bad. That's the signal.", BG("s_fibers", 1.3, 1.1, (.5, .3)), [K("bad.", "NOT BAD", 0.3, 0.2, 110), K("signal.", "= THE SIGNAL", 0.68, 0.32, 110, YEL)], [("bad.", "es_pop", .3), ("signal.", "es_ding", .3)], clock=H0),
 S("Your body reads it as: we need to get stronger, fast.", SET, [K("stronger,", "STRONGER, FAST", 0.5, 0.12, 120, YEL)], [("stronger,", "es_rise", .3)], clock=H0,
   extra=[SPR("flex", fps=8, x=0.5, y=0.58, h=0.9, seq=[0, 1, 2, 3, 4, 3, 4, 3, 4, 3, 4, 3, 4])]),
 S("And then the crew shows up.", BG("s_crew_march", 1.1, 1.0, (.3, .5), (.6, .5)), [K("crew", "THE REPAIR CREW", 0.5, 0.12, 110, YEL)], [(0, "es_drum", .3), ("crew", "es_cheer", .2)], clock=H0,
   extra=[RUN(y=0.86, h=0.2, t0=0.2, t1=3.2), RUN(y=0.9, h=0.22, t0=0.6, t1=3.6)]),
 # ===== CLEANUP =====
 S("Hour one. First job: clean up the mess.", BG("s_cleanup", 1.0, 1.1, (.4, .5)), [K("mess.", "CLEAN UP", 0.5, 0.12, 120)], [(0, "es_tick", .3), ("mess.", "es_swish", .3)], clock=H1,
   extra=[RUN("wk_carry", y=0.88, h=0.2, t0=0.3, t1=4.0, fps=10)]),
 S("This is inflammation, and it's normal.", BG("s_cleanup", 1.2, 1.35, (.65, .5), (.7, .45)), [K("inflammation,", "INFLAMMATION", 0.5, 0.12, 110, RED), K("normal.", "= NORMAL", 0.5, 0.24, 110, GRN)],
   [("inflammation,", "es_rise", .3), ("normal.", "es_ding", .3)], clock=H1),
 S("Extra blood rushes in, bringing helpers.", BG("s_cleanup", 1.3, 1.1, (.4, .7), (.5, .6)), [K("blood", "+ BLOOD", 0.25, 0.15, 140, RED)], [("rushes", "es_whoosh2", .3)], clock=H1),
 S("That's why your muscle feels tight and a little swollen.", BG("s_swollen", 1.0, 1.15, (.45, .5)), [K("tight", "TIGHT", 0.75, 0.15, 120), K("swollen.", "+ SWOLLEN", 0.75, 0.27, 110)], [("tight", "es_squeak", .3), ("swollen.", "es_boing", .3)], clock=H1),
 S("Taking painkillers every single time? Not always a good idea.", BG("s_swollen", 1.1, 1.5, (.5, .5), (.7, .45)), [K("Not", "NOT ALWAYS", 0.3, 0.15, 120, RED)], [("painkillers", "es_pop", .3), ("Not", "es_error", .3)], clock=H1),
 S("The cleanup is part of the repair.", BG("s_cleanup", 1.0, 1.05), [K("repair.", "CLEANUP = REPAIR", 0.5, 0.12, 110, GRN)], [("repair.", "es_ding", .3)], clock=H1,
   extra=[SPR("wk_hammer", fps=10, x=0.2, y=0.82, h=0.24), SPR("wk_hammer", fps=10, x=0.82, y=0.84, h=0.24, seq=[3, 4, 5, 0, 1, 2])]),
 # ===== REBUILD =====
 S("Hour six. Now the real construction starts.", BG("c1_site", 1.0, 1.15, (.6, .5)), [K("construction", "CONSTRUCTION", 0.62, 0.12, 120, YEL)], [(0, "es_tick", .3), ("construction", "es_drum", .3)], clock=H6, tr="squash",
   extra=[SPR("wk_hammer", fps=10, x=0.88, y=0.84, h=0.22)]),
 S("Special repair cells wake up next to the fibers.", BG("s_bunks", 1.0, 1.15), [K("cells", "REPAIR CELLS", 0.5, 0.12, 120, YEL)], [("wake", "es_ticktock", .3)], clock=H6),
 S("They join the damaged fibers and make them thicker.", BG("s_wrap", 1.0, 1.2, (.5, .55)), [K("thicker.", "THICKER", 0.5, 0.13, 160, GRN)], [("thicker.", "es_rise", .3)], clock=H6),
 S("But they need building material.", BG("s_bored", 1.0, 1.1), [K("material.", "MATERIAL?", 0.5, 0.13, 130)], [("material.", "es_boing", .3)], clock=H6),
 S("Protein.", BG("s_bricks", 1.3, 1.15, (.4, .5)), [K(0, "PROTEIN", 0.5, 0.15, 200, YEL)], [(0, "es_impact", .25)], clock=H6),
 S("Eggs, dal, paneer, chicken, milk.", BG("s_bricks", 1.1, 1.35, (.5, .5), (.65, .45)),
   [K("Eggs,", "EGGS", 0.15, 0.12, 80), K("dal,", "DAL", 0.32, 0.12, 80), K("paneer,", "PANEER", 0.5, 0.12, 80), K("chicken,", "CHICKEN", 0.7, 0.12, 80), K("milk.", "MILK", 0.87, 0.12, 80)],
   P("Eggs,", "dal,", "paneer,", "chicken,", "milk."), clock=H6),
 S("Every meal is a delivery truck.", BG("s_eating", 1.0, 1.15, (.5, .55)), [K("truck.", "MEAL = DELIVERY", 0.5, 0.12, 110, YEL)], [("truck.", "es_swish", .3)], clock=H6),
 S("Skip protein, and the workers just stand there.", BG("s_bored", 1.15, 1.0), [K("Skip", "NO PROTEIN", 0.5, 0.12, 120, RED), K("stand", "= NO BUILDING", 0.5, 0.24, 100)], [("Skip", "es_error", .3), ("stand", "es_boing", .3)], clock=H6),
 S("Muscle building is highest in the first day after training,", SET, [K("highest", "BUILD SPEED: MAX", 0.32, 0.14, 100, GRN)], [("highest", "es_rise", .3)], clock=H6,
   counters=[CTR("highest", 0, 100, 1.4, "% BUILD SPEED", GRN)], extra=[TALK(x=0.3)]),
 S("and for beginners it can stay high for up to two days.", SET, [K("two", "UP TO 48 HOURS", 0.32, 0.14, 100, YEL)], [("two", "es_ding", .3)], clock=H6,
   counters=[CTR(0, 48, 48, 0.1, "HOURS", YEL)], extra=[TALK(x=0.3)]),
 # ===== NIGHT =====
 S("Now the most important shift: sleep.", BG("s_sleep", 1.0, 1.15), [K("sleep.", "SLEEP", 0.5, 0.14, 190, YEL)], [(0, "es_whoosh", .3), ("sleep.", "es_ding", .3)], clock=H16, tr="squash"),
 S("In deep sleep, your body releases growth hormone.", BG("c3_night", 1.4, 1.2, (.25, .5), (.3, .5)), [K("growth", "GROWTH HORMONE", 0.5, 0.12, 110, YEL)], [("growth", "es_rise", .3)], clock=H16),
 S("The foreman yells: double speed!", BG("s_nightshift", 1.0, 1.15), [K("double", "DOUBLE SPEED!", 0.5, 0.14, 160, YEL)], [("yells:", "es_impact", .25), ("double", "es_whoosh2", .3)], clock=H16,
   shake=[("double", .03)], extra=[RUN(y=0.88, h=0.2, t0=0.2, t1=1.6, fps=16), RUN(y=0.92, h=0.22, t0=0.5, t1=1.9, fps=16)]),
 S("Eight hours of sleep, full crew.", BG("s_nightshift", 1.15, 1.0, (.6, .5)), [K("Eight", "8 HOURS", 0.3, 0.14, 130, GRN), K("full", "= FULL CREW", 0.7, 0.14, 110, GRN)], [("Eight", "es_pop", .3), ("full", "es_ding", .3)], clock=H16),
 S("Five hours? Half the crew goes home.", BG("s_phone_night", 1.0, 1.12, (.45, .5)), [K("Five", "5 HOURS", 0.3, 0.14, 130, RED), K("Half", "= HALF CREW", 0.7, 0.14, 110, RED)], [("Five", "es_error", .3), ("Half", "es_boing", .3)], clock=H16),
 S("Your phone at midnight is stealing your gains.", BG("s_phone_night", 1.1, 1.5, (.5, .5), (.75, .6)), [K("stealing", "STOLEN GAINS", 0.35, 0.14, 120, RED)], [("stealing", "es_squeak", .3)], clock=H16),
 # ===== SORE =====
 S("Hour twenty four. Morning. You try to walk down the stairs.", SET, [K("stairs.", "THE STAIRS...", 0.5, 0.12, 120)], [(0, "es_tick", .3), ("walk", "es_squeak", .3), ("stairs.", "es_squeak", .3)], clock=H24,
   extra=[RUN("stairs", y=0.58, h=0.85, t0=0.0, t1=6.0, x0=0.3, x1=0.7, fps=5)]),
 S("That's the soreness, and it often peaks after one or two days.", BG("s_sirens", 1.0, 1.12), [K("soreness,", "SORENESS", 0.5, 0.12, 130, RED), K("peaks", "PEAKS: DAY 1-2", 0.5, 0.24, 100)],
   [("soreness,", "es_rise", .3), ("peaks", "es_pop", .3)], clock=H24, extra=[SPR("wk_hammer", fps=10, x=0.85, y=0.84, h=0.22)]),
 S("Soreness doesn't mean the workout was good. It's just a noisy repair.", BG("s_sirens", 1.2, 1.4, (.4, .5), (.5, .45)), [K("doesn't", "SORE IS NOT GROWTH", 0.5, 0.12, 100, RED), K("noisy", "NOISY REPAIR", 0.5, 0.24, 100, YEL)],
   [("doesn't", "es_error", .3), ("noisy", "es_teeth", .3)], clock=H24),
 S("And the worst thing you can do? Lie on the couch all day.", BG("s_couch", 1.0, 1.15), [K("couch", "COUCH ALL DAY", 0.5, 0.12, 120, RED)], [("worst", "es_rise", .2), ("couch", "es_boing", .3)], clock=H24, tr="squash"),
 S("A light walk brings more blood to the site.", BG("s_park", 1.0, 1.1, (.4, .5), (.55, .5)), [K("walk", "LIGHT WALK", 0.5, 0.12, 130, GRN)], [("walk", "es_swish", .3)], clock=H24),
 S("More blood, more deliveries, faster repair.", BG("s_bricks", 1.0, 1.1), [K("blood,", "+ BLOOD", 0.2, 0.14, 100), K("deliveries,", "+ DELIVERIES", 0.5, 0.14, 100), K("faster", "FASTER REPAIR", 0.8, 0.14, 100, GRN)],
   P("blood,", "deliveries,", "faster"), clock=H24, extra=[RUN("wk_carry", y=0.9, h=0.2, t0=0.0, t1=3.0, fps=12)]),
 S("Meanwhile, your fuel tanks refill.", BG("s_fuel", 1.0, 1.12), [K("fuel", "FUEL TANKS", 0.5, 0.12, 130, YEL)], [("refill.", "es_rise", .3)], clock=H24),
 S("Rice, roti, fruit. That's the fuel for your next workout.", BG("s_fuel", 1.15, 1.35, (.5, .4)), [K("Rice,", "RICE", 0.2, 0.12, 100), K("roti,", "ROTI", 0.5, 0.12, 100), K("fruit.", "FRUIT", 0.8, 0.12, 100)], P("Rice,", "roti,", "fruit."), clock=H24),
 S("Train on empty tanks, and you're running on fumes.", BG("s_treadmill", 1.0, 1.12), [K("empty", "EMPTY TANK", 0.7, 0.14, 120, RED)], [("empty", "es_error", .3), ("fumes.", "es_fall", .3)], clock=H24),
 # ===== BATTERY =====
 S("There's one more system people forget: your nervous system.", BG("s_nerves", 1.0, 1.12), [K("nervous", "NERVOUS SYSTEM", 0.5, 0.12, 120, YEL)], [("nervous", "es_rise", .3)], clock=H24, tr="squash"),
 S("It's the power grid that tells your muscles to fire.", BG("s_nerves", 1.15, 1.4, (.5, .5), (.7, .55)), [K("grid", "POWER GRID", 0.35, 0.14, 120, YEL)], [("grid", "es_click", .4), ("fire.", "es_impact", .2)], clock=H24),
 S("Heavy training drains it.", BG("s_battery", 1.0, 1.1), [K("drains", "DRAINED", 0.3, 0.14, 130, RED)], [("drains", "es_error", .3)], clock=H24, counters=[CTR("drains", 100, 20, 1.0, "% BATTERY", RED, 0.8, 0.45)]),
 S("Rest recharges it.", SET, [K("recharges", "RECHARGED", 0.3, 0.14, 130, GRN)], [("recharges", "es_rise", .3)], clock=H24, counters=[CTR(0, 20, 100, 1.2, "% BATTERY", GRN, 0.78, 0.45)],
   extra=[SPR("flex", fps=8, x=0.32, y=0.58, h=0.85, seq=[0, 1, 2, 3, 4, 3, 4, 3, 4, 3, 4])]),
 S("That's why after a rest day, the same weight suddenly feels lighter.", BG("s_feather", 1.0, 1.15), [K("lighter.", "FEELS LIGHTER", 0.5, 0.12, 130, GRN)], [("lighter.", "es_whoosh2", .3)], clock=H24),
 # ===== FLOOR =====
 S("Hour forty eight. Something amazing happened.", BG("c4_floor", 1.3, 1.05, (.5, .5)), [K("amazing", "AMAZING", 0.5, 0.12, 150, YEL)], [(0, "es_tick", .3), ("amazing", "es_cheer", .25)], clock=H48, tr="squash"),
 S("The crew didn't just fix the damage. They built a little extra, just in case.", BG("c4_floor", 1.1, 1.5, (.5, .5), (.75, .35)), [K("extra,", "+1 FLOOR", 0.25, 0.15, 160, GRN)], [("fix", "es_pop", .3), ("extra,", "es_ding", .3)], clock=H48),
 S("Coaches call it supercompensation.", BG("s_graph", 1.0, 1.08), [K("supercompensation.", "SUPERCOMPENSATION", 0.5, 0.1, 100, YEL)], [("supercompensation.", "es_rise", .3)], clock=H48),
 S("Train, rest, come back stronger.", BG("s_graph", 1.08, 1.25, (.5, .5), (.65, .5)), [K("Train,", "TRAIN", 0.2, 0.12, 110), K("rest,", "REST", 0.5, 0.12, 110), K("stronger.", "STRONGER", 0.8, 0.12, 110, GRN)], P("Train,", "rest,", "stronger."), clock=H48),
 S("That extra floor is your progress.", BG("s_rooftop", 1.0, 1.12, (.5, .45)), [K("progress.", "PROGRESS", 0.5, 0.12, 160, GRN)], [("progress.", "es_ding", .3)], clock=H48, particles=[dict(at="progress.", x=0.5, y=0.35, spread=0.45)]),
 # ===== KABIR =====
 S("Now let's check on Kabir. Kabir trains every single day. Hard.", BG("s_kabir_train", 1.0, 1.12), [K("every", "7 / 7 DAYS", 0.75, 0.14, 130, RED)], [(0, "es_whoosh", .3), ("every", "es_pop", .3), ("Hard.", "es_impact", .2)], tr="squash"),
 S("Every day, the crew starts fixing, and every day, a new wave of damage arrives.", BG("s_wrecking", 1.0, 1.15), [K("damage", "NEW DAMAGE", 0.5, 0.12, 130, RED)], [("fixing,", "es_drum", .3), ("damage", "es_impact", .25)], shake=[("damage", .04)]),
 S("The building never gets its new floor. His numbers stall. His joints ache. He's always tired.", BG("s_kabir_tired", 1.0, 1.12),
   [K("never", "NO NEW FLOOR", 0.5, 0.1, 100, RED), K("stall.", "STALL", 0.2, 0.22, 100), K("ache.", "ACHE", 0.5, 0.22, 100), K("tired.", "TIRED", 0.8, 0.22, 100)],
   [("never", "es_error", .3), ("stall.", "es_pop", .3), ("ache.", "es_pop", .3), ("tired.", "es_pop", .3)]),
 S("One day, the whole thing starts to wobble.", BG("s_collapse", 1.0, 1.12), [K("wobble.", "WOBBLE", 0.5, 0.12, 150, RED)], [("wobble.", "es_fall", .3)], shake=[("wobble.", .05)]),
 S("That's what too much training with too little rest looks like.", BG("s_collapse", 1.15, 1.35, (.5, .5), (.5, .4)), [K("much", "TOO MUCH TRAINING", 0.5, 0.12, 100, RED), K("little", "TOO LITTLE REST", 0.5, 0.24, 100, RED)], [("much", "es_error", .3), ("little", "es_error", .3)]),
 S("More is not always better. Recovered is better.", SET, [K("More", "MORE?", 0.3, 0.14, 130, RED, until="Recovered"), K("Recovered", "RECOVERED", 0.3, 0.14, 150, GRN)], [("More", "es_error", .3), ("Recovered", "es_ding", .3)],
   extra=[SPR("point", fps=8, x=0.68, y=0.58, h=0.9, seq=[0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3])]),
 # ===== PLAN =====
 S("So what should a perfect rest day look like?", SET, [K("perfect", "THE PERFECT REST DAY", 0.5, 0.12, 110, YEL)], [(0, "es_whoosh", .3), ("perfect", "es_pop", .3)], extra=[TALK()], tr="squash"),
 S("Number one: protein at every meal, about one point six grams per kilo of body weight a day.", BG("s_plate", 1.0, 1.15), [K("one:", "1. PROTEIN", 0.5, 0.1, 120, YEL), K("six", "1.6 g PER KG / DAY", 0.5, 0.22, 100)], [("one:", "es_pop", .3), ("six", "es_ding", .3)]),
 S("Number two: sleep seven to nine hours. Phone away, room dark, same time every night.", BG("s_drawer", 1.0, 1.15), [K("two:", "2. SLEEP 7-9 H", 0.5, 0.1, 120, YEL), K("Phone", "PHONE AWAY", 0.5, 0.22, 100)], [("two:", "es_pop", .3), ("Phone", "es_click", .4)]),
 S("Number three: move a little. A walk, light stretching, some easy mobility.", SET, [K("three:", "3. MOVE A LITTLE", 0.5, 0.12, 120, YEL)], [("three:", "es_pop", .3)],
   extra=[RUN("walk", y=0.58, h=0.85, t0=0.0, t1=6.0, x0=0.12, x1=0.88, fps=10)]),
 S("And number four: plan your rest. Train the same muscle again after about two days. Beginners, three full body days a week is plenty.", BG("s_calendar", 1.0, 1.15),
   [K("four:", "4. PLAN YOUR REST", 0.5, 0.1, 110, YEL), K("two", "SAME MUSCLE: EVERY 2 DAYS", 0.5, 0.21, 80), K("three", "3 DAYS / WEEK", 0.5, 0.31, 100, GRN)], [("four:", "es_pop", .3), ("two", "es_pop", .3), ("three", "es_ding", .3)]),
 # ===== END =====
 S("So next rest day, don't feel guilty.", BG("s_bedroom", 1.2, 1.0, (.5, .5)), [K("guilty.", "NO GUILT", 0.5, 0.14, 150, GRN)], [("guilty.", "es_ding", .3)], tr="squash"),
 S("Your crew is working overtime.", BG("c1_site", 1.3, 1.5, (.5, .55)), [K("overtime.", "OVERTIME", 0.5, 0.12, 150, YEL)], [(0, "es_drum", .3)], extra=[SPR("wk_hammer", fps=10, x=0.85, y=0.84, h=0.22)]),
 S("You just have to feed them, let them sleep, and get out of their way.", SET, [K("feed", "FEED", 0.2, 0.14, 120, YEL), K("sleep,", "SLEEP", 0.5, 0.14, 120, YEL), K("way.", "MOVE", 0.8, 0.14, 120, YEL)],
   P("feed", "sleep,", "way."), extra=[TALK(y=0.6)]),
 S("Rest isn't the opposite of training. It's the part where you actually grow.", BG("s_rooftop", 1.0, 1.15, (.5, .4)), [K("grow.", "WHERE YOU GROW", 0.5, 0.12, 140, GRN)], [("grow.", "es_cheer", .25)], particles=[dict(at="grow.", x=0.5, y=0.3, spread=0.5)]),
 S("Comment how many rest days you take each week.", SET, [K("Comment", "HOW MANY REST DAYS?", 0.5, 0.12, 110, YEL), K("week.", "0? 1? 2? 3?", 0.5, 0.24, 110)], [("Comment", "es_pop", .3), ("week.", "es_pop", .3)],
   extra=[SPR("point", fps=8, x=0.5, y=0.6, h=0.85, seq=[0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3])]),
 S("And if you're a Kabir, send this to yourself.", BG("s_kabir_tired", 1.0, 1.2), [K("yourself.", "SEND IT TO YOURSELF", 0.5, 0.12, 100, YEL)], [("Kabir,", "es_boing", .3), ("yourself.", "es_ding", .3)]),
]
PLAN = dict(dir=f"{HERE}/scenes_long13", words=f"{HERE}/voice/long13_cut.words.json", voice=f"{HERE}/voice/long13_cut.wav",
            music=f"{HERE}/music/hyper_lillian_thorn.mp3", music_db=22, sfx_db=16, duck=True, set=(221, 239, 237),
            scenes=SC, cap_mode="build", cap_swipe=True, cap_words=3, cap_size=84, cap_y=0.9, cap_color=(255, 255, 255), cap_mini=(255, 255, 255), cap_stroke=7,
            cap_stroke_fill=(20, 22, 28), cap_font=f"{HERE}/fonts/anton.woff2", cap_upper=True, cap_gap=10,
            lead=0.06, tail=1.0, keywords=[], breathe=False, puppet=False, pose_pop=0.0, text_overlay=True, dip_color=(10, 12, 18))
if __name__ == "__main__":
    a = sys.argv[1:]
    render(PLAN, f"{HERE}/final/long13{'-preview' if a else ''}.mp4", **({"t0": float(a[0]), "t1": float(a[1])} if a else {}))

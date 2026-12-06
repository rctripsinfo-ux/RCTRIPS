# LONG13 DEMO v2 (owner 6 Dec): character movement explains the video, mostly WHITE background, captions BESIDE the character
# (stacked words, newest in teal), animated props with the character, soft colour circle + floor shadow, clean sprite matte.
import os, sys; HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); sys.path.insert(0, f"{HERE}/long13")
import long13_plan as L
L.SPR_D = f"{HERE}/long13d/spr"
from director import render
SPR, S = L.SPR, L.S
D = f"{HERE}/long13d/img"
def WH(z1=1.05): return dict(layers=[], keys=[(0, 1.0, .5, .5), ("E", z1, .5, .5)])
def BGD(n): return dict(layers=[dict(at=0, w=1.0, x=0.5, y=0.5, asset=f"{D}/{n}.png", z=-1, puppet=False, breathe=False)], keys=[(0, 1.0, .5, .5), ("E", 1.08, .5, .5)])
def DECO(x, col="teal", y=0.5, w=0.36, feet=0.88, sw=0.2):   # soft colour circle behind + shadow under the feet
    return [dict(at=0, w=w, x=x, y=y, asset=f"{D}/blob_{col}.png", puppet=False, breathe=False),
            dict(at=0, w=sw, x=x, y=feet, asset=f"{D}/shadow.png", puppet=False, breathe=False)]
Y, HH = 0.52, 0.72
def H(n, x, seq, fps=4, **k): return SPR(n, fps=fps, x=x, y=k.pop("y", Y), h=k.pop("h", HH), seq=seq, **k)
SC = [
 S("It's your rest day.", WH(), [], [(0, "es_ticktock2", .4)], cap_side=(0.8, 0.42),
   extra=DECO(0.42) + [H("sit", 0.42, [0, 0, 0, 1, 1, 0]), SPR("clock", fps=6, x=0.16, y=0.76, h=0.24, seq=[0, 1, 2, 3])]),
 S("And you feel guilty.", WH(), [], [("guilty.", "es_boing", .3)], cap_side=(0.8, 0.45),
   extra=DECO(0.42, "red") + [H("sit", 0.42, [2, 2, 3, 3, 5, 5, 5, 5, 5, 5]), SPR("cloud", fps=4, x=0.42, y=0.1, h=0.16, seq=[0, 1, 0, 1, 2, 1], at="guilty.")]),
 S("Your gym bag is staring at you.", WH(), [], [("staring", "es_squeak", .3)], cap_side=(0.86, 0.42),
   extra=DECO(0.28, "yel") + [H("sit", 0.28, [1, 1, 1, 4, 4, 4, 1, 1, 1]), SPR("bag", fps=4, x=0.58, y=0.76, h=0.28, seq=[0, 0, 0, 0, 1, 1, 1, 1, 2, 0, 0, 0, 0])]),
 S("Your friend Kabir is already at the gym. Again.", BGD("bg_gym"), [], [(0, "es_whoosh", .3), ("Again.", "es_ding", .3)], tr="squash", cap_side=(0.3, 0.28),
   extra=[SPR("kcurl", fps=6, x=0.62, y=Y, h=HH + 0.04, seq=[0, 1, 2, 3, 3, 4, 5, 5])]),
 S("But here's the twist. Your muscles don't grow in the gym.", WH(), [], [("twist.", "es_rise", .3)], tr="squash", cap_side=(0.22, 0.45),
   extra=DECO(0.64, "yel") + [H("twist", 0.64, [0, 1, 2, 2, 2, 2, 2, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]),
          SPR("bulb", fps=5, x=0.64, y=0.08, h=0.13, seq=[0, 1, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3], at="twist.", until="Your")]),
 S("They grow on days like today.", WH(), [], [("grow", "es_rise", .3), ("today.", "es_ding", .3)], cap_side=(0.84, 0.42),
   extra=DECO(0.36) + [H("stretch", 0.36, [0, 1, 2, 2, 2, 3, 4, 4, 4, 4, 4], y=0.47, h=0.82), SPR("plant", fps=3, x=0.6, y=0.73, h=0.3, seq=[0, 1, 2, 3, 4, 5, 5, 5, 5, 5])]),
 S("So let's go inside your muscle and watch it happen, hour by hour.", WH(), [], [("inside", "es_rise", .3), ("hour", "es_whoosh2", .3)], cap_side=(0.5, 0.4),
   extra=DECO(0.2, "teal") + [H("come", 0.2, [0, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]),
          SPR("armdoor", fps=3, x=0.82, y=0.5, h=0.78, seq=[0, 0, 0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3])]),
] + L.SC[7:]
PLAN = dict(L.PLAN, dir=f"{HERE}/scenes_long13d", scenes=SC, set=(255, 255, 255), side_size=118)
if __name__ == "__main__":
    render(PLAN, f"{HERE}/final/long13_demo.mp4", t0=0.0, t1=19.6)

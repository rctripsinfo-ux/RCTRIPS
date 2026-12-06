# LONG13 DEMO (owner 6 Dec): character movement explains the video, mostly WHITE background, captions only, no text on screen.
import os, sys; HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); sys.path.insert(0, f"{HERE}/long13")
import long13_plan as L
L.SPR_D = f"{HERE}/long13d/spr"
from director import render
SPR, S, RUN = L.SPR, L.S, L.RUN
WHITE = dict(layers=[], keys=[(0, 1.0, .5, .5), ("E", 1.06, .5, .5)])
def BGD(n, z0=1.0, z1=1.08): return dict(layers=[dict(at=0, w=1.0, x=0.5, y=0.5, asset=f"{HERE}/long13d/img/{n}.png", z=-1, puppet=False, breathe=False)], keys=[(0, z0, .5, .5), ("E", z1, .5, .5)])
Y, HH = 0.41, 0.74          # feet at ~0.78, captions at 0.9 never touch the body
SC = [
 S("It's your rest day.", WHITE, [], [(0, "es_ticktock2", .4)], extra=[SPR("sit", fps=3, x=0.5, y=Y, h=HH, seq=[0, 0, 0, 1, 1, 0])]),
 S("And you feel guilty.", WHITE, [], [("guilty.", "es_boing", .3)], extra=[SPR("sit", fps=4, x=0.5, y=Y, h=HH, seq=[2, 2, 3, 3, 5, 5, 5, 5, 5, 5])]),
 S("Your gym bag is staring at you.", WHITE, [], [("staring", "es_squeak", .3)],
   extra=[SPR("sit", fps=3, x=0.3, y=Y, h=HH, seq=[1, 1, 1, 4, 4, 4, 1, 1, 1]), SPR("bag", fps=4, x=0.75, y=0.62, h=0.3, seq=[0, 0, 0, 0, 1, 1, 1, 1, 2, 0, 0, 0, 0])]),
 S("Your friend Kabir is already at the gym. Again.", BGD("bg_gym", 1.0, 1.1), [], [(0, "es_whoosh", .3), ("Again.", "es_ding", .3)], tr="squash",
   extra=[SPR("kcurl", fps=6, x=0.55, y=Y + 0.02, h=HH + 0.04, seq=[0, 1, 2, 3, 3, 4, 5, 5])]),
 S("But here's the twist. Your muscles don't grow in the gym.", WHITE, [], [("twist.", "es_rise", .3)], tr="squash",
   extra=[SPR("twist", fps=4, x=0.5, y=Y, h=HH, seq=[0, 1, 2, 2, 2, 2, 2, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4])]),
 S("They grow on days like today.", WHITE, [], [("today.", "es_ding", .3)], extra=[SPR("stretch", fps=4, x=0.5, y=0.36, h=0.84, seq=[0, 1, 2, 2, 2, 3, 4, 4, 4, 4, 4])]),
 S("So let's go inside your muscle and watch it happen, hour by hour.", WHITE, [], [("inside", "es_rise", .3)],
   extra=[SPR("come", fps=4, x=0.5, y=Y, h=HH, seq=[0, 1, 2, 1, 2, 1, 2, 3, 3, 4, 5, 5, 5, 5, 5, 5])]),
] + L.SC[7:]
PLAN = dict(L.PLAN, dir=f"{HERE}/scenes_long13d", scenes=SC, set=(255, 255, 255))
if __name__ == "__main__":
    render(PLAN, f"{HERE}/final/long13_demo.mp4", t0=0.0, t1=19.6)

#!/usr/bin/env python3
"""Builds plan.json for the 60 s business talking-head edit (blue kinetic-text style)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
TEXT_Y = .70        # baseline of big words: on the chest, above the Reels caption zone
SAFE_W = .80        # max text width (keeps clear of edges and the Reels side buttons)

# (small lead-in, BIG word, t_small, t_big, t_out, anim)
BEATS = [
    ("as i said in", "life", .30, .90, 1.20, "blur_scale"),
    ("not able to go", "far", 1.46, 2.40, 2.75, "rise"),
    ("unless you have", "insider", 2.78, 3.74, 4.38, "slide_left"),
    ("", "knowledge", 4.40, 4.40, 5.15, "blur_scale"),
    ("you have to pay to", "play", 9.02, 9.38, 9.92, "spin"),
    ("pay to actually", "learn", 10.44, 11.18, 11.88, "blur_scale"),
    ("or you join a", "company", 11.90, 12.76, 13.24, "slide_left"),
    ("work through the", "ranks", 13.26, 13.88, 14.36, "rise"),
    ("months and even", "years", 15.30, 15.94, 16.22, "blur_scale"),
    ("you get this insider", "information", 16.24, 17.10, 18.20, "slide_left"),
    ("ladies and", "gentlemen", 18.42, 18.72, 19.40, "spin"),
    ("there's this", "secret", 20.50, 20.82, 21.20, "blur_scale"),
    ("secret", "ai tech", 21.22, 21.24, 22.74, "slide_left"),
    ("", "guarantees", 22.76, 23.38, 24.20, "rise"),
    ("you're going to become a", "millionaire", 24.54, 25.14, 25.90, "blur_scale"),
    ("and all this", "bs", 25.94, 25.98, 26.62, "spin"),
    ("that's not the way it", "works", 26.66, 27.54, 28.26, "blur_scale"),
    ("the world has", "changed", 28.30, 28.68, 29.14, "slide_left"),
    ("of course, the", "opportunities", 29.16, 29.70, 30.90, "rise"),
    ("the way we conduct", "business", 30.96, 31.56, 32.70, "blur_scale"),
    ("at the end of the", "day", 33.06, 33.56, 34.20, "spin"),
    ("tried, tested & will always", "remain", 37.60, 38.34, 38.88, "blur_scale"),
    ("100 years", "ago", 39.72, 40.18, 40.45, "rise"),
    ("i don't care if it's", "now", 40.48, 40.98, 41.34, "blur_scale"),
    ("in 100 years", "from now", 42.00, 42.40, 43.10, "slide_left"),
    ("you can", "never", 43.12, 43.60, 43.96, "blur_scale"),
    ("", "ever", 43.98, 43.98, 44.30, "blur_scale"),
    ("", "ever", 44.32, 44.32, 44.62, "blur_scale"),
    ("go", "wrong", 44.64, 44.92, 45.70, "rise"),
    ("by being a", "teenager", 45.36, 45.72, 46.95, "slide_left"),
    ("being an", "apprentice", 46.98, 47.18, 48.20, "blur_scale"),
    ("soaking in as much", "information", 48.22, 49.22, 50.38, "spin"),
    ("getting the insider", "knowledge", 50.40, 51.26, 52.70, "slide_left"),
    ("a few years", "later", 53.14, 53.74, 54.50, "rise"),
    ("start your own", "business", 56.36, 56.76, 57.26, "blur_scale"),
    ("start your own", "idea", 57.28, 57.98, 58.50, "slide_left"),
    ("start your own", "venture", 58.54, 59.10, 60.20, "spin"),
]

# white "UI card" scenes: (t0, t1, small, word, ui label, ui fill start, ui fill end)
SCENES = [
    (5.95, 7.35, "knowledge is behind a", "wall", "insider knowledge", 6.35, 7.05),
    (34.20, 37.55, "business", "principles", "tried & tested", 36.30, 37.15),
    (54.62, 56.32, "use that to", "launchpad", "your own business", 55.30, 56.05),
]

# hard punch-ins (time, zoom); each eases back out
PUNCH = [(3.74, 1.18), (9.38, 1.14), (13.88, 1.15), (21.24, 1.2), (25.14, 1.25), (28.68, 1.14),
         (33.56, 1.16), (43.60, 1.12), (43.98, 1.22), (44.32, 1.32), (47.18, 1.15), (51.26, 1.18),
         (57.98, 1.15), (59.10, 1.22)]

CX, CY = .5, .36     # zoom centre: the face

events, sfx = [], []
keys = [[0, 1.0, CX, CY]]
for i, (t, z) in enumerate(PUNCH):
    nxt = PUNCH[i + 1][0] if i + 1 < len(PUNCH) else 60.1
    keys += [[t - .01, keys[-1][1], CX, CY], [t, z, CX, CY],
             [min(nxt - .02, t + 1.6), 1.02 if nxt - t > .6 else z, CX, CY]]
    sfx.append(["whoosh", t - .12, .6])
keys.sort(key=lambda k: k[0])
events.append({"type": "camera", "keys": keys})
events.append({"type": "flash", "t": 0.0, "dur": .16})
sfx.append(["whoosh", 0.0, .7])

for small, big, ts, tb, tout, anim in BEATS:
    ev = {"type": "word", "text": big, "t0": tb, "t1": tout, "x": .5, "y": TEXT_Y, "size": .21,
          "anim": anim, "layer": "front", "baseline": True, "max_w": SAFE_W, "drift": .03,
          "small_align": "center", "small_ratio": .3}
    if small:
        ev.update(small=small, small_t0=ts)
    events.append(ev)
    sfx.append(["pop", tb, .35])

for t0, t1, small, word, label, a, b in SCENES:
    events += [{"type": "transition", "t": t0, "dur": .14, "strength": .3, "flash": True},
               {"type": "scene_card", "t0": t0, "t1": t1, "image": None, "small": small, "word": word,
                "word_y": .5, "word_size": .26, "small_ratio": .3, "ui_label": label, "ui_t0": a, "ui_t1": b, "ui_y": .63},
               {"type": "transition", "t": t1, "dur": .16, "strength": .35}]
    sfx += [["whoosh", t0 - .14, .8], ["click", a + (b - a) * .3, .5], ["click", a + (b - a) * .65, .5],
            ["ding", b, .7], ["swoosh", t1 - .1, .7]]

plan = {
    "video": "raw.mp4",
    "style": {"text_shadow": .6, "blue_top": [165, 214, 255], "blue_bot": [58, 138, 240]},
    "grade": {"contrast": 1.04, "saturation": 1.05, "vignette": .15},
    "events": events,
    "audio": {"voice": True, "sfx_gain": .55},
    "sfx": sorted(sfx, key=lambda x: x[1]),
}
json.dump(plan, open(os.path.join(HERE, "plan.json"), "w"), indent=1)
print(len(events), "events,", len(sfx), "sfx")

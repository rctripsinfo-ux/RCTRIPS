# "Blue kinetic text" real-estate reel: style breakdown

Reference: 5.13 s, 720×1280, 30 fps vertical reel. I analysed it frame by frame at 10 fps with rea-video (stems, OCR, SFX detection) and by sampling pixels.
Raw clip: one continuous handheld/gimbal shot. The presenter walks toward the camera in front of a modern house and talks to camera.

## Timeline (seconds)

| t | Speech | Visual |
|---|---|---|
| 0.00–0.13 | "Hey," | **White silhouette flash**: the presenter's matte is filled solid white with a soft glow, then fades out within about 4 frames. |
| 0.00–1.28 | "Hey, I'm Alexis" | **3D ring text**: "hey, my name is" in small white words wrapped on a tilted ring around the head. Each word blurs in when it is spoken and the ring slowly rotates. **Photo cards**: 5 rounded listing photos pop in at waist height with an overshoot, staggered about 50 ms apart. They are tilted in 3D, bob gently, and some sit in front of the presenter while others sit behind. |
| 0.78–1.27 | "Alexis" | Big blue word **"alexis"** swings in in 3D above the head, behind the presenter. |
| 1.30 | "but" | **Hard punch-in**: a jump cut to about 1.9× zoom on the face. Cards and arc words fly out with blur. |
| 1.40–3.00 | "absolutely nothing" | **"nothing"** sweeps in from the left with horizontal motion blur. It is huge, overflows both edges and sits **behind the head**. A small white "absolutely" appears above its left edge (cut off by the frame edge, as in the reference). The camera slowly pulls back from 1.9× to about 1.1×. |
| 2.50–3.02 | "I say" | **"say"** rises in **in front of** the body at waist height. |
| 3.05–3.15 | — | **Zoom-blur + white-flash transition**. |
| 3.07–4.30 | "will be as cool as this listing" | **White scene**: a cool off-white gradient background. The hero listing photo is a large rounded card that zooms in out of blur. **"cool"** slides in from the right behind the card's top edge. A **"this listing" UI card** follows: a white rounded panel with 5 blue pill segments that fill left to right (about 0.45 s), and a **green check** lights up when it is complete. Everything slowly pushes in. |
| 4.30–4.40 | — | Zoom-blur transition back to the presenter (wide). |
| 4.40–5.13 | "come take a look" | **"look"** blurs and scales in behind the head, with small white "come take a" above it. The cards pop in again around the waist while she makes an open-arms gesture. |

## Typography

- **Font**: SF Pro Display / Helvetica Neue Medium look. I use **Inter Display Medium** for the big words and Inter Display Regular for the small ones, with very tight tracking (−0.055 em). All text is lowercase.
- **Big words**: a vertical gradient from light sky blue `#96CDFF` at the top to royal blue `#2676E4` at the bottom, with a glossy highlight on the top edge and about 90% opacity, so the background shows through slightly.
- **Big word size**: 15–30% of frame height. Words are allowed to overflow the frame edges.
- **Small lead-in words**: white, about 92% opacity, roughly 13–22% of the big word's size, left-aligned just above the big word.
- **Depth**: most big words sit **behind the presenter** using a person segmentation matte. An occasional word ("say") goes in front of her for variety.
- **Animations**: blur + scale (1.35 → 1), sweep with directional motion blur, 3D swing (rotate Y 75° → 0), rise. Entrances take about 0.2 s with an ease-out curve. Exits blur, float up and fade.

## Cards and UI

- Photo cards: corner radius about 12% of the card width, a thin light rim, a soft drop shadow, a 3D tilt of ±25°, a 0.28 s pop with ease-back overshoot, and a slow bob.
- UI card: white panel with a 16% corner radius, "this listing" in Inter SemiBold dark text, grey pills `#E2E7EC` that fill with blue `#3478E8`, and a green `#34C778` check circle.
- White scene background: `#ECF8FD` at the top fading to `#CEDEE6` at the bottom.

## Camera and grade

- Punch-in jump cut on the first beat change (1.0 → 1.9×), then a slow ease-out pull-back. Each scene change uses a zoom-blur transition lasting about 0.15 s.
- Grade: contrast 1.12, saturation 1.15, cool shadows (tint −3/0/+5), light vignette.

## Sound

The edited file and the "before" file have **identical audio**: the sound design was mixed in before the comparison was exported. rea-video stem separation found:

- **Voice**: female, clear and close-miked (or TTS-like). Loudness −17 dBFS.
- **Music bed**: about −24 dBFS under the voice, running continuously across all cuts.
- **SFX hits**: around 0.0–0.2 s (intro pop/whoosh), 1.0–1.3 s (whoosh into the punch-in), 1.8 s, 2.8–2.9 s (whoosh into the white scene), 3.4 s (ding when "cool" appears and the check completes), and 4.6–4.8 s (pops when the cards appear).
- Rule of thumb: **whoosh on every transition or zoom, pop on every card or word pop, ding on the "success" moment.**

The renderer synthesizes the pop, whoosh, swoosh, click and ding sounds. You can also drop your own `pop.wav`, `whoosh.wav` and so on into a folder and set `audio.sfx_dir` to use them instead.

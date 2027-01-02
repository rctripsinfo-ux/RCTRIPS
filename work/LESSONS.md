# Self-review log (owner, 4 Dec 2026): after EVERY video, look for my own mistakes, fix them, and write the lesson here.
# Read this whole file BEFORE planning a new video. Each new video must not repeat any mistake listed here.

## Checklist before render
1. Run `python3 tools/label_qa.py <plan.py> sheet.jpg` (labels on faces, figures, other labels, out of frame, and circle badges vs labels / frame edge). Fix every flag, then run it again until it is clean.
2. Look at a contact sheet (one frame every 2.5 s). Check:
   - Overlaps.
   - Clipped text.
   - Ghost layers that look like white blobs.
   - Every pose shows the correct form.
3. Exercise form: compare each pose with a textbook image in your head. Joint angles, what stays on the floor, and which muscle glows.
4. Check that the first 3 s show the exact mistake, big, with the known-pain line.
5. Audio: final upload file at -14 LUFS, peak <= -1 dB. Run alimiter AFTER append_thumb (the cover concat pushed peaks to +2 dB once).

## Mistakes found so far (never repeat)
- 17 (dips): circle badge at x .82 y .14 sat on top of labels placed at y .14.
  - Fix: the engine's place() now keeps labels out of the inset circles, and label_qa flags INSET-LABEL / INSET-OUTSIDE.
- 17: a ghost of the top pose at alpha .25 looked like a white blob. Use ghost only when the two poses barely differ in outline.
- 16 (crunches): two labels in one scene landed on the same spot.
  - Fix: give the first label `until=` the second label's word, and put both at the same y.
- 13 (glute bridge): "correct" poses had wrong form (sagging hips, feet too far, feet in the air).
  - Fix: write prompts with exact joint positions and check each pose before use.
- 13: an old-base pose mixed with new-base poses changed the face and scale. All poses of one video come from ONE base image.
- 12 (calf): text was hidden by a camera zoom (keys pushed y to .8). Put text inside the zoomed view.
- 12: an enclosed white area (between the legs or rails) stayed opaque after the cutout. Always remove enclosed white areas over 1500 px.
- Anchors: keys/shiver anchors starting with "E" are read as "end". Never anchor on words like "Exactly."; use seconds.
- SFX names: only use names that exist (es_* pack, or tool-patches/sfx). "error"/"tick" crashed the render; use "es_error"/"es_tick".
- New container: run setup_env.sh (it copies tool-patches/sfx), then check `codex login status` BEFORE starting image jobs.
- 18 (lunges): captions (cap_y .8) ran over H's legs and feet in full-body poses.
  - Fix: full-body exercise shorts use `cap_y=0.88` and figure `y=0.53, w=0.9`.
- 18: the first lunge "top" and "knee cave" poses did not show the point clearly (feet flat; knee not visibly inward).
  - Fix: name the exact joint direction in the prompt ("knee points toward the middle of the body, well inside the big toe") and regenerate before using.
- 18: a fixed label (`fixed=True`) sat on the gesture pose's face. Never use `fixed=True` on a scene with a big talking pose; let place() choose.
- 18 cover (owner: "not good"): the halves used different camera angles, the top did not even read as a lunge (it looked like falling or running), and the labels were abstract words ("TIGHTROPE/TRAIN TRACKS").
  - Fix: use the winning plank cover (`short14/thumb/pt_b.png`) as the layout reference.
  - Use the SAME pose and angle in both halves, and the view where the mistake reads best. For lunges that is the SIDE view (lean vs upright). Front-view lunges look small and unclear.
  - Use plain labels.
- 18 cover v2 (owner: "character dikh hi nahi raha"): Codex drew H tiny inside the split layout.
  - Fix: covers are now COMPOSED BY CODE with `tools/split_cover.py top_cut.png bottom_cut.png "WRONG" "RIGHT" "HEADLINE?" out.png --labtop=l:300 --labbot=r:1130`.
  - Codex only makes the two cut-out poses (same base, side view). The script uses ONE scale for both halves, as big as fits, plus a shadow, the torn edge, the headline and the label boxes.
- 18 cover v3 (owner: still bad): the code-composed cover was big but looked flat and empty (a dead red area, no polish).
  - What WORKED: a Codex EDIT of the winning plank cover (`short14/thumb/pt_b.png`) as the template, plus the two side-view pose images as refs.
  - Prompt: "keep its EXACT layout... replace the figures with <exercise>... each figure as BIG as the plank figures were, filling almost the full width".
  - The result is big, polished and on-brand. Use this as the DEFAULT cover method. split_cover.py is only a fallback.
- 18: owner picked "USELESS LUNGES?" + LEANING/UPRIGHT over "LUNGES WRONG?" + BACK PAIN/BIG LEGS. The "USELESS <EXERCISE>?" headline wins again (plank too).
- 19 (mountain climbers): horizontal poses (plank / climber / bridge) at w=1.0 still leave a lot of white above and below. Accept it for floor exercises, but keep labels near the figure (y .2), not at the very top.
- 19: when a label is replaced with `until=`, the new label briefly appears one row above while the old one fades out. That reads fine (no overlap), so keep it.
- ANALYTICS 6 Dec (content/analytics_2026-12-06.md): Shorts views come from "stayed to watch" (the first 1-2 s), not the cover.
  - Plank 69%, lunges 36%.
  - Hook formula that wins: viewer's own habit + a number + "that's the problem" ("You hold a plank for 2 minutes? That's the problem.").
  - Target length 30-35 s: our 44 s shorts lose half the viewers.
- COVERS 6 Dec (owner: "the whole game is the thumbnail + the first 3 seconds"): see the scorecard in the thumbnail skill.
  - Contrast always. Numbers in the label boxes beat words (top 3 covers all use numbers). No single-figure covers.
- GOAL 6 Dec: 10K+ per Short. Plan: 20-28 s, loop ending, frame-1 text hook, cut filler. Targets: stayed >= 75%, viewed >= 90%.
- ANIMATION (owner, 6 Dec 2026):
  - REJECTED: cut-out puppet rig (separate head, arms and legs on joints). The joints showed, the neck stuck out, the limbs looked broken. Never do this.
  - APPROVED: SPRITE-SHEET animation. UPDATE 16 Dec: use HD single-pose images (tools/poses_hd.py), not 8-frame sheets (blurry). Codex draws 6-8 frames of ONE action in ONE image (same character, same scale, feet on one baseline). `work/rig/sprite_demo.py` splits the frames, aligns them on the feet and plays them at about 10 fps.
  - NO cross-fade blending between frames: it makes ghost doubles. Use hard frame switches.
  - Use 12-16 frames for smoother actions.

## long13 (6 Dec 2026)
- RUN/walk sprite that crosses the whole frame (x -0.15 -> 1.15) leaves an EMPTY shot once it exits. Keep travel inside 0.1-0.9 unless the next cut is immediate.
- 3 kinetic words on the same row (x .2/.5/.8, same y) collide when long. Stack them vertically (y .1/.2/.3) at x .5.
- Long video QA: contact sheet fps=1/6 tile 8x6 before AND after the full render; check LUFS -14 / peak <= -1 with ebur128.

## OWNER REJECTED long13 STYLE (6 Dec 2026) - HARD RULES FOR ALL LONG VIDEOS
- The video must be explained by CHARACTER MOVEMENT (H/Kabir acting with sprite animation), NOT by a slideshow of AI-generated scene images.
- NO on-screen text except the bottom captions. No kinetic words, no red text, no labels, no "HOUR X" clock.
- NEVER any text over a body or face.
- NO "inside the muscle" red worlds / tiny worker crews / busy AI scenes: looks messy and AI-generated.
- Clean simple background, character big and readable, one clear action per sentence.
- Background is mostly PLAIN WHITE: H works, shows and explains things on white. A simple scene background only occasionally, not everywhere (owner 6 Dec).
- Demo v1 rejected (6 Dec): plain white + lone character = boring; captions only at bottom = boring; grey jagged fringe lines around sprites = unfinished.
  Fixes: tools/sprites.py matte now eats the fringe (white<200 edge-connected), removes white gaps >1500 px, 1 px erode + soft feather.
  director.py: per-scene cap_side=(x, y) -> words stacked beside the character, newest word teal. Add animated PROPS (Codex sprite sheets)
  + soft colour circle + floor shadow with the character every scene.
- long13 v2 (6 Dec night): every scene different = rotate caption style (stack/marker/bubble/note/top/tape/chalk) + place + set colour
  (white, cream, mint, blush, sky, butter, night) + a prop/doodle per scene. Per-scene set must be passed to S(**k) (base dict "set" was lost).
  Layer "track" anchors cannot be "E" (use seconds). Sprites hold the last drawing (HOLD) unless LOOP is meant.
  Codex ChatGPT plan hits a usage limit after ~25 images in a row: queue the rest for the reset time printed in job_*/log.txt.
- final/long13.mp4 v2 = 44 MB (white sets compress well), committed.
- 20 (curls, 7 Dec): sprite sheets of different canvas widths come out at different heights at the same w -> per-sprite scale (SCALE dict).
  Side-view standing figure in a Short: w .33 (canvas 375x1200), y .47, labels fixed at y .09 above the head, cap_y .87. Big zoom keys cropped the figure: keep <= 1.05.
  Peak after append_thumb + alimiter 0.84 was -0.9 dB: use limit=0.8.
- 21 (pull-ups, 8 Dec): hanging exercises: ask Codex for the SAME pull-up station (2 posts + bar) in every frame so feet-baseline alignment keeps the bar still. Sheets with taller canvases need their own w and y (YS/SCALE dicts). A thin-looking frame on a contact sheet can just be a squash/brush transition: check the frame next to it before regenerating.
- 22 (russian twist, 9 Dec): seated sprites work with the feet baseline; keep particles OFF the body (owner: no clutter on the body), so none on figure scenes.
- 23 (lat pulldown, 15 Dec): Codex drew the two machine sheets facing opposite ways -> layer flip=True on one. Machine sheets at w .52 y .49 keep the seat off the captions. A cover with a cable crossing the face (lp_b) is out.
- SPRITE EDGES (owner 15 Dec: "lines at the boundaries, unclear, no smoothness"): Codex draws each pose only ~860 px tall (8 per 1920x1080 sheet), so upscaling made soft edges + a grey anti-alias glow around the outline.
  Fix in tools/sprites.py: matte() works at 2x, background = border-connected white (+ big holes), alpha only in a thin edge band with a steep ramp ((205-min)/(205-95)) so light grey fringe goes transparent, white un-mixed from edge colours;
  then sharpen(): transparent pixels take the nearest edge colour (no fake edge) + UnsharpMask after the upscale. Re-split old sheets before re-rendering. pip installs of upscalers are blocked here.
- 24 (dumbbell row, owner script, 16 Dec): owner gave a 32 s script -> TTS 40.9 s, sped with atempo 1.25 + word times /1.25 (voice/short24_slow.* kept). New scribble kind 'x' (two separate strokes; first version joined them into an N). Arrows on the mistake start OFF the body and only touch the edge.
- HD POSES (owner 16 Dec: "pose images bahut blur, HD clear chahiye, first pose bekar"): root cause = 8 poses per 1920x1080 Codex sheet (~240 px wide each) + the 1.9x hook zoom on frame 1.
  NEW DEFAULT: ONE pose per Codex image (vertical 9:16, figure ~85% of height = ~1500 px). Step 1: generate pose 0 of each action. Step 2: the other poses as EDITS of pose 0
  ("keep everything identical, change only ...") so character, bench, camera and scale match. Cut with tools/poses_hd.py out_dir img0..imgN --h 1500 (downscale only, never upscale).
  4 key drawings per action is enough (hard switches). No hook zoom above 1.15x on character art. Prompts: short24/img/hd1.tsv + hd2.tsv.
- 25 (4 body tests, 17 Dec): interactive TEST format (H passes, Kabir fails, a fix per test, number cards, stopwatch rings). Script ran 77 s at normal speed -> 1.2x = 64 s. A light grey wall drawn by Codex: cut with SPR_WHITE=200 tools/poses_hd.py. Cover check: the red muscle must be anatomically right (calf behind the shin, not in front).
- 25 cover (owner 17 Dec: 'thumbnail acha nahi, pose mein hi koi thumbnail lelo'): the generated 2D red-muscle cover was rejected for this TEST video; a cover made from the video's own HD poses (H steady vs Kabir falling, white bg) was used. For test/compare videos, try the poses-from-the-video cover. UPDATE: owner said "no good" to those too; the red/teal split template edit (short14 pt_b + both characters, numbers in the boxes) is the fallback that worked (short25 sp_a).

## OWNER DIRECTION 17 Dec 2026 (all future videos) - CALM, PERSONAL, PLANNED
- VOICE: too fast + weird. NEVER speed the voice up (no atempo 1.2/1.25). tools/dialogue_voice.py now defaults to CALM=1: warm unhurried delivery, speed 0.95, 0.7 s pause between lines. If a script runs long, CUT WORDS, never speed up.
- PACE: calm, smooth video. Nothing "fatafat". Hold each shot long enough to understand it; slow, gentle moves; fewer cuts.
- LANGUAGE: very easy words. Explain EVERY move step by step (where the feet go, what to feel, how to breathe), like helping a friend. Personal touch ("I used to do this too").
- HUMOUR: a little, natural, from H himself or from Kabir's situation. NO Mini-H / small joke character (owner dislikes it).
- BACKGROUND: not always a plain white set. Give scenes a real, simple, calm place (home corner, park, gym, bedroom) that fits the story.
- TEXT: stop the same robotic white label box dropping from the top in every scene. Each video: decide what is unique (how text appears, or no text at all).
- PROCESS: PLAN FIRST. Before building, make a STORYBOARD with an IMAGE for EVERY scene (what we see, what H does, what is said, the background, the text style) and show it to the owner. Build only after approval.
- CUTOUT 17 Dec (owner: 'white behind the poses clearly visible'): matte now removes enclosed white gaps framed by dark ink (>2500 px at 2x) but keeps the forehead H / eye whites (framed by skin). Codex 'against a wall' poses come with grey wall shadows that can't be cut: generate them with 'NO wall, NO shadows, plain white' and draw the wall ourselves.
- MOTION + TEXT STYLE 17 Dec (owner: bottom captions not nice, same 'MY SCORE' everywhere, character stands in one place, wants pose changes with a move, dislikes handwritten fonts):
  director.py: layer swap="flip" (card-flip turn on a pose change) / "hop"; caption kind "pill" (white rounded box, Rubik, spoken word teal).
  Characters enter/exit with slide_l/slide_r/rise/fall and walk across with track; they change place scene to scene.
  Notes = clean sans "chips" (white pill + coloured dot, short25v2/chips) that pop next to the body. No handwriting fonts.
  Poses that flip into each other must share ONE canvas (tools/poses_hd.py with both images) or the size jumps.
  Demo: short25v2/demo_plan.py -> final/short25v2_demo.mp4.
- CAPTIONS 17 Dec: owner picked D (big 1-2 Anton words, spoken word teal, soft white glow, no box) and E (lower-third teal tag, italic white, spoken word yellow) from short25v2/captions_preview.jpg. Both are 'fixed' captions (cap_fixed): the chunk is laid out once and words fade in, so nothing jumps. D: cap_words=2, E: cap_words=4. TALKING: 6 talk poses + intro + exercise on ONE canvas (short25/hd/talk), flip-swap every 1-2 s while H talks.
- 25 v2 (17 Dec): first full video in the new standard (calm voice 129 s, teal set, caption D, talk-pose flips, chips, wall/mat props). Never start a video with a slide-in: the slide smear makes frame 1 a thin line. Wall drills: the hands must touch the drawn wall (pose x .5, wall at .84-1.0).
- BUG 17 Dec: the flat wall prop was saved as chips/wall.png and overwrote the 'WALL' chip -> a teal bar popped over H in the hook. Props are now prop_*.png. Never reuse a chip name for a prop.
- OWNER 18 Dec: 'video achhi hai, but character exercise karta hua nahi dikh raha, koi attractive cheez nahi'. Rule: keep Shorts ~1 MIN, and show every exercise as a SHORT ACTION SEQUENCE (stand -> turn -> go down -> hold + timer), 3-5 HD drawings per action, each an EDIT of the previous one (consistent), cut together with tools/poses_hd.py so they share one canvas. Talking poses only between actions. Kabir's fails also move (wobble -> fall).
- long13 Drive package (20 Dec): folder YT Uploads/2026-12-20_13_muscles-on-rest-day (id 1lmb9N6SgPC_u3pFa8Bv6AKR018X3OmWu), thumb_1..3 uploaded; video.mp4 (44 MB) and metadata.json sent in chat (connector limit ~7 MB).
- 21 Dec (short26): owner asked "character itna chhota/bada kyu". Cause 1: storyboard panels squeezed 2-3 poses side by side. Cause 2: a wide-arms pose (lateral raise top) is drawn smaller by Codex (fits the width). FIX: one pose per storyboard frame at ONE scale; after poses_hd, rescale wide poses so head-to-feet height matches the others (widen the shared canvas).
- OWNER 25 Dec (short29 RDL): "har pose same jagah khada, boring". NEW STYLE approved: full-frame ACTED SHOTS (one Codex image per shot: different camera - wide / close-up / muscle close-up; different place - gym, supermarket, parking), Kabir makes the mistake, props act out each idea (groceries, rubber-band hamstring, car door), simple icons (red X / green check) instead of words, a camera move on every shot (keys zoom/pan, <=1.15x), whip_l/whip_r transitions. Only bottom captions; on busy images use cap_style ink white + accent yellow + stroke 9 dark (new director option stroke/stroke_fill). Kabir must be LEAN (Codex makes him muscular: say "lean, slim, NOT muscular"). Plan: short29/short29_plan.py (SHOT helper).
- 25 Dec short29 v3 (owner: "background rahe, character slide hoke aaye, acting kare, awaaz aaye"): METHOD = empty background PLATES (Codex: "remove every person" from a scene shot) + HD pose cut-outs per character (each pose an edit of the first) + prop cut-outs (car open/closed). Characters enter (slide_l/slide_r/fall), pose swaps on words, shiver while straining, camera keys zoom into the body part (<=1.3x). Real-size props (car ~0.65x H height, rear off-screen). New SFX in work/sfx: strain_grunt, bone_crack, car_arrive, door_slam (Openverse API throttled 429: built from library sounds). Plan file: short29/short29v3_plan.py.
- CAPTIONS (owner 25 Dec): Anton 2-word "big" captions = too big, big gaps. Owner liked preview styles 1 "clean" (Poppins Black caps 62 px, white + 6 px black stroke, spoken word yellow) and 3 "wpill" (spoken word in a yellow pill, 58 px). director cap_style kind="clean"/"wpill" (cap_exact): 4 words per chunk (cap_words=4), whole chunk shown, gap 16 px, y=0.875. VERIFIED pixel-exact vs short29/capstyles/cap1.png + cap3.png (same x span, y and word gaps). Always re-measure after changes.
- 26 Dec TEST (owner, private, not for upload): rebuilt a 6 min reference video 1:1 with H -> final/long_wrist_test.mp4. NEW ENGINE for long videos: `ren_test/` = HTML canvas motion graphics (black background, H in full colour with a thin light rim outline, Anton/Montserrat text, pills with leader lines, X-ray, stopwatch, calendars, progress menu). lib.js = drawing kit, scenes.js = every scene timed in REFERENCE seconds, map.js maps them to our voice word by word. Preview: `node snap.js out.jpg 12 45.5 ...`; render: 4 x `node render.js w 4 parts/pw.mp4` (6 min video in ~3 min), sound: cues.js + mix.py. Codex art on flat black needs NO cut-out; run 5 jobs in parallel (28 images in ~15 min). Edits of one image ("same outline") overlap perfectly (skin -> X-ray wipe).

## LONG VIDEO ENGINE (owner 26 Dec: "all long videos in this style") - copy `long14/` for the next one
1. script.txt with [SECTION] lines and "H: ..." lines (~800 words = ~5:20). Our own script, never another channel's.
2. Split into p1..p8.txt (~100-150 words each) -> `tools/dialogue_voice.py l14pN pN.txt`. Gemini free TTS = ~10 calls a day; on error 429 wait for the 08:00 UTC reset (3.1 model rejected by the owner). Measure takes with pitch.py: if a part's median differs >10 % from the others, fix with ffmpeg `rubberband=pitch=K:formant=preserved` (length unchanged). `place.py` joins them (levels, 0.5 s pauses, 1.1 s before a chapter) and prints every line's time.
3. Art: Codex on FLAT BLACK with a thin light rim outline, bare or full colour, 5 jobs in parallel; no cut-out needed. State changes = EDITS of the same image (arm -> xr / thick / muscle, house0 -> house1, rice -> fist). Two black images may not cross-fade while one scales in (a black square shows): let the old one fade first.
4. scenes.js: S(start, end, draw, 'cut'|'flash'), time every element with A(line,'word',nth). lib.js has head, pill, stamp, cross, circ, frame, clock, cal, reps, glow, target, chapter, menu, warn.
5. Check with `node snap.js out.jpg t1 t2 ...` (keep x < 1600 at the top right: menu), then 4 x `node render.js w 4 parts/pw.mp4`, `node cues.js`, `python3 mix.py`, concat. A fix in one place = re-render only that quarter.
6. OWNER 26 Dec: long14 v1 "not like the video made before, not satisfied"; v2 (`long14v2/`, final/long14v2.mp4) fixes it. Measured with dens.js: v1 had 146 words/min, a new scene every 7.5 s, 0.72 events/s; the liked test had 184, 5.6 s, 0.85. TARGETS for every long video: ~1100-1200 words for ~6:15 (~185 words/min incl. pauses), long flowing sentences (not chopped 4-word ones), a STORY with open loops (problem -> "built small?" -> who does it right -> bad news -> confession -> why -> secret -> fix -> 4 jobs -> plan -> callback), a new scene every 4-5 s (85+ scenes), ~1 event per second, a picture or a joke for every sentence.
7. Voice: ONE model for the whole video. A single long take of gemini-2.5-flash speeds up (179 -> 250 words/min): place.py slows each line to max 200 with atempo (never faster) and levels it. gemini-3.1 takes jump in pitch (115-162 Hz): avoid.
8. `bash snapall.sh` writes the middle + end time of every scene to /tmp/ts.txt: look at all of them before rendering.
- VOICE (owner 27 Dec, short30): the gemini-3.1 voice + pitch shift was REJECTED ("so bad, I want the voice we used before"). Final videos use ONLY gemini-2.5-flash-preview-tts, Fenrir, no pitch shift. Check every take with long14v2/pitch.py: median must be ~108-130 Hz like short26-29, else take again. On 429 WAIT for the reset (08:00 UTC), never switch model.
- 28 Dec, short35 (owner's production brief, white 2D explainer): REAL MOTION FROM ONE STILL, no extra images. `short35/scenes.js`: `crun()` bends the side-view body slice by slice around the lower back (true crunch, any angle), walking = the lower rows stretched left / right around the crotch line, `ana()` = one transform for skin / fat / abs / definition layers (t0, fat, abs+tm, t1 share one outline). TWO POSES PER SHEET (7 generations = 13 assets, 11 % of the 5-hour limit). `cut.py` cuts poses from white sheets and builds the fat layer, the red abs and the pointing lean H in code.
- 29 Dec, short36 sample (owner rejected short35 as "animated PowerPoint"; wants organic motion, full vertical frame, anatomy INSIDE the body, connected camera): NEW METHOD `short36/morph.py` + `render.py` (numpy/OpenCV, no canvas). 1) Codex draws KEY POSES as edits of one image (same camera, same framing; 6 images = 6 % of the limit). 2) `morph.py`: cut out H, thin-plate landmark morph between poses (face, hands, chest, belly together; cross-fade only in the middle 20 %), poking arm = own layer, clean mat plate behind. 3) `render.py`: one continuous camera (navel match cut), local warps for breathing, jiggle, muscle squeeze, reveal masks between aligned anatomy edits (b0 skin, b1 glass, b2 cutaway). Preview: `python3 morph.py; python3 render.py snap out.jpg t1 t2 ...`. A big restyle always gets a 10-12 s sample first.

## short36 sample v2 (29 Dec): no-ghosting character animation
- Never crossfade poses. One drawing per body part per frame, hard swap where the warped shapes match, extra in-between drawings (a05, am) for big moves.
- Do not warp a key pose far (lying head became pointed): limit its share, swap earlier. Contact marks (finger dent) belong to the drawing used only AFTER the contact.
- Patch hidden body parts from the sibling drawing without the arm (b0), at rest show that original drawing itself.
- Always look at EVERY frame in numbered contact sheets: the 1-frame defects were invisible in spot checks.

## short36 FULL video (29 Dec): `render2.py` (scenes), `dense.py` (in-betweens), `walk.py` (walk rig), `cues2.py` + `mix2.py` (sound), `join.sh`, `sync.py`
- 14 new images for 44 s (15 % -> 36 % of the limit). Order: sheet of key poses first, then everything else by mesh.
- Whole-body warps break when an arm crosses the body: use layers (arm, leg, shorts, torso), each with its own mesh. Keep the elbow joined: shear the forearm, do not rotate a cut piece.
- Walk: lock the lowest boot point to the ground, otherwise he floats over his shadow.
- Labels in close-ups: check the widest zoom, not only one frame. Render in parallel per scene, re-render only the scene that changed.

## Codex limit (29 Dec)
- Model is `gpt-6-luna`, low effort, in every run.sh (owner: cheapest model only). Test image `long15/art/rev1.png`: same quality as before.
- `codex_limit.py` used to show 0 % when its last log was from an older window, although 72 % was already used elsewhere. It now makes one tiny text call first to read the real number.

## short37 (30 Dec): exercise movement from 2 drawings, black style (`short37/rig.py`)
- One exercise = drawing A (start) + drawing B (end, made as an EDIT of A, hands at the same place). `rig.py` bends the arms of A with bones (shoulder, elbow, fist fixed on the bar) for 0-93 % of the way, then shows B untouched. No crossfade, no in-between images. 81 frames per exercise in `cache/` (rebuild: `python3 rig.py h_pull 81`, also b_pull, h_bench, b_bench; 4 in parallel ~2 min; `rig.py still`, `arm.py`).
- Needs: joint points and arm outline of each drawing (read them from a grid picture). Head and torso move by the head height, not by the shoulders, otherwise the swap to B jumps.
- `arm.py`: lays an existing muscle drawing into an existing skin drawing (landmarks), so the anatomy reveal is one arm.
- Scenes: canvas engine of short31 (`scenes.js`), parallel `render.js`, `join.sh`. 60 kg athlete = `short37/art/b_*.png` (curly hair, teal shorts), reuse him.
- 6 images = 3 % of the 5-hour limit.
- 31 Dec, short37 (owner rejected BOTH arm rigs, stretched and rigid): TWO-POSE METHOD for every exercise. 2 untouched drawings (start, end), same scale, camera and grip, hard switch every 0.35-0.50 s, bar never moves. No bending, warping, morphing, crossfade, in-between poses. `short37/poses.py` (background out, one steel bar) -> `st([[t,pose],...])` in `scenes.js`. The `rig.py` movement section above is only used for its cut-out functions. `demo.sh tmp out.mp4 a-b c-d` = 720p preview of chosen seconds in ~12 s. Status: `final/short37_v3_demo.mp4` waits for the owner's OK, then render the full video (render.js x4, join.sh).
- 31 Dec, short38 "Useless squats? Your heels are lifting" (owner's production brief, two voices): `short38/` = kit of short37 + `cut.py` (sprites, flip) + `scenes.js`. Second voice: `SECOND=Puck python3 tools/dialogue_voice.py ...` (M: lines, normal adult voice). Reused: flat squat (short25), knee-to-wall start = flipped lunge (week2). New: sq_up, ankle. DONE: `final/short38_upload.mp4` (34.5 s).
- short38 tricks: (1) END POSE AGAINST A WALL: draw the flat grey wall INTO the reference picture at the right distance and ask "the kneecap just touches the edge", then paint it out (`cut.py`) and draw the real wall in code; without the wall Codex moves the knee too little or too far. (2) Give the picture free space on the side the body moves to (square canvas). (3) No floating: `floor()` with depth + `contact()` shadows only under the parts that touch; same toe point for every pose. (4) Joint movement graphic: axis line and arc turn round the real joint centre.
- 1 Jan 2027, short39 "Lower back hurts on deadlifts?" (two voices, demo first): `short39/` = kit of short38. Poses stand_db / bad / hinge share ONE frame (`cut.py place()` matches the front shoe), coloured muscles are separate layers (`*_m`). CAR DOOR in code: body with open doorway + door panel drawn in strips (`car(X,Y,k,angle)`), car faces right so his hips push the free edge shut; hands stay on the dumbbells, so the same hinge becomes the exercise. Sound `sfx/car_door.wav`. Owner's cover: `short39/cover_owner.png` (last 0.1 s of the full video). 4 new images. Owner rated that demo 7.5/10 -> V2 below.
- 1 Jan 2027, short39 V2 (owner asked for 10/10): (1) IN-BETWEEN DRAWINGS are allowed again when they are own complete drawings, never blends: `GOOD`=stand_db,m05,m0,m1,hinge,m3 and `BAD`=stand_db,bm0,bm,bad; `act(seq,[[t,index,seconds]...])` steps through them in ~0.45 s, slow-fast-slow. Ask Codex for "in-between of picture 1 and 2"; it lands near the middle, so order the results by head height. (2) SKELETON twins (`hinge_x`, `bad_x`): "edit into X-ray, same outline" from the 961x1692 picture fits the skin drawing exactly -> `lens()`, panels, glowing spine. (3) CAR: closed car + edit "front door removed"; door cut from the closed one and turned in `car()`. The door starts when the hips touch it. (4) Real motion blur: page.html averages 4 moments per frame. (5) `view()` = camera moves, `kt()` = words sliding out of a mask on the spoken word. (6) Every scene another composition; text stays above y 1500. 11 new images, 27 % of the 5-hour limit. DONE: `final/short39_upload.mp4` (33.4 s).
- 2 Jan 2027, short40 "The Push-Up Staircase": surfaces as a flat GREEN block in the drawing (`cut.py` keys it out), real bench / counter / box drawn in code at the same edge. Ask for the bottom pose first, then the middle from both. Two parallel Codex jobs can return the SAME picture: look at every result. Close-up drawing of a crop (x4.267) lies exactly on the full drawing (`handsLayer()`). World camera `cam3()`, steps painted once in `stepArt()`. `shot()` must stop its blur samples at a scene cut. Owner notes: big figure, still camera during a rep, no trails, text above y 1536, max 5 words.

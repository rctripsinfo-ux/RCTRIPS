# Short 41 "The 30-Second Rest Myth" / "The Set That Failed": production record
| Step | Status |
|---|---|
| Script (81 words, unchanged) and first originality review | approved by the owner, 2 Jan 2027 |
| Demo 1, stopwatch concept | REJECTED, 5.5/10 (`FEEDBACK_1_REDIRECTION.md`); files kept in `../demo1_rejected/` |
| Demo 2, story concept | `../../final/short41_demo2.mp4`, 12.3 s, 369 frames, -14.4 LUFS. REJECTED, 5.2/10 (`FEEDBACK_2_KEYFRAME_FIRST.md`); files kept in `../demo2_rejected/` |
| Opening keyframe | `../../final/short41_opening_keyframe.png`, label order in `short41_opening_label_order.png`. APPROVED by the owner, 2 Jan 2027 ("Approve keyframe") |
| Animated opening | `../../final/short41_opening_animated.mp4`, 7.0 s, 210 frames. 6.8/10, refinement ordered (`FEEDBACK_3_OPENING_REFINEMENT.md`), old files in `../opening1/` |
| Opening, refined | `../../final/short41_opening_v2.mp4`, 5.0 s, 150 frames, -14.5 LUFS. OWNER APPROVAL: PENDING |
| Scenes after 12.3 s | not built, as ordered |
| Voice | Gemini Fenrir, one take, not sped up, median 131 Hz. The pause after the first line is 0.5 s longer for the rewind |
| Drawings | 7: curl_a, curl_m, curl_b, tired, prep, seat, strain. One of the two allowed extra drawings is still free (ending) |
| Codex | demo 2: 46 % to 48 % of the 5-hour window; whole Short so far 39 % to 48 %, week 11 % to 13 % |
| Music, sounds | new score for this film, `../score.py`; new own sounds `../../sfx/own/`; audio gate CLEARED; nobody has judged the sound by ear yet |

## Demo 2, shot list
1. 0.0 to 2.6 s: dumbbell rises, H cannot finish, punch-in, short freeze on "30", 30 SEC REST, push to the face.
2. 2.6 to 4.0 s: the picture becomes a comic panel; the camera runs back to him gripping too early, then to the earlier set.
3. 4.0 to 7.6 s: biceps close-up with traced mask and heat, then the wider curl, BURN is not GROWTH.
4. 7.6 to 12.3 s: end of the set, 30 SEC REST, short sit, match cut from the dumbbells on the floor to the grip, heat still in the muscle, two panels close on the label.

Originality: no stopwatch, no progress bar, no ticking left. Comic panels were also used in Short 40 (two slanted cards); here they form a strip that the camera runs backwards, and a closing pair.
Science: unchanged, see `RESEARCH.md`. Heat left in the muscle is a picture for "not recovered", not a measurement.
Checked: contact sheet at 6 frames per second, 9 enlarged frames.

Deviations: the low camera is made by framing and a slight tilt, because the later match cut needs the same drawing angle as the full curl; 12.3 s instead of 10 to 12 s, so the third sentence is not cut; the far dumbbell leaves the picture in the punch-in.
Known weaknesses: in the struggle only the whole figure trembles (one drawing); three drawings per curl read as poses; the last panel picture holds for about 0.6 s; the contracted biceps is small in the wide view.

## Opening keyframe (after the second rejection)
Two existing drawings (curl_b, strain) in one scale and one position, yellow band between them, way of the weights drawn beside the body. No new drawing, no Codex use, no voice or music work.
Labels: FIRST SET, 30s REST and NEXT SET are six words, so they never stand together. Order: FIRST SET + NEXT SET, FIRST SET + 30s REST, 30s REST + NEXT SET (= keyframe).
Self-check without sound, by the maker, not by test viewers: topic, problem, relation and direction of the eye are readable in the still; movement cannot be judged in a still.
Open points: the struggling face shows clenched teeth; the lower tip of the guide line lies near the 20 percent line; the top half has no label in the keyframe moment.
Music and sound of demo 2 (rewind stop) do not fit any more and have to be changed for the animated opening.

## Animated opening (7.0 s)
0 to 3.5 s: the approved poster, camera fixed. On "30" the yellow line opens into the band; on "between sets" FIRST SET goes, the top half steps back, arrow and NEXT SET come, a marker runs up the guide line, stops, and the missing part lights up once.
3.5 to 7.0 s: one still picture (curl_m), body dimmed, biceps traced and filled, BURN, not-equal sign, GROWTH on their words. One cut in total, no camera move, no motion blur, no glow, no shaking.
No new drawing, no Codex use. Voice: same take; the longer pause made for the rewind is taken out again.
Music: `../score.py`, second version (s41_next_set), not heard by the owner yet. Audio gate CLEARED. Four quiet sounds.
Measured: 148 of 209 frame changes are practically still; the only large jump is the cut at 3.5 s. This says nothing about audience interest.
Open points: NEXT SET leaves for about one second and comes back (five-word limit); both figures stay still, the failed movement is told by the guide line only.

## Opening, refined (5.0 s)
0 to 1.4 s: first set, one whole repetition down and up again with curl_b, curl_m, curl_a; a marker runs along the way and closes the ring. 30s REST and the word EXAMPLE stand in the band from the first frame.
1.5 to 2.2 s: the band grows on "30 seconds". 2.2 to 3.4 s: arrow, NEXT SET, lower H goes tired, curl_m, strain and stops; the part of the way he misses turns red.
3.5 to 5.0 s: the band opens up and down and shows the same stuck repetition from near; the skin over the biceps opens to the muscle.
No camera move, no shaking, no warping, no new drawing, no Codex use. Most text at one time: five words.
Drawings: the light outline is replaced by a 1 px dark edge, no dimming. Muscle: the light and shade of the skin drawing recoloured inside the traced shape, two heads and fibre lines drawn in code (`cut.py`); an illustration, not a medical plate.
The arm drawings of short37 were tried for this and left out: the two pictures do not fit each other.
Self-check without sound, by the maker, not by test viewers.
Open points: three drawings per repetition, so the arm moves in steps while the marker glides; for about 0.3 s the lower H shows the calm face of curl_m between two strained faces; the figures are smaller than in the keyframe because the whole way of the weights must be visible.

## Refined opening rejected by the owner (2 Jan 2027): "first frame ... very boring"
Three new first frames as stills, `../hooks/A.png` (same weight, giant dumbbell, a visual exaggeration), `B.png` (low camera, fist and dumbbell in front), `C.png` (burning biceps). Three new drawings, prompts in `../art/h1.tsv`, Codex 52 % to 53 % of the 5-hour window. Drawings so far: 10. OWNER CHOICE: PENDING. Nothing animated yet.

## Complete restart: "The Interrupted Rest" (`FEEDBACK_4_OPENING_RECREATION.md`, 2 Jan 2027)
All earlier openings and the three first-frame options are dropped. Two new complete scene illustrations, `../art/sit.png` and `../art/reach.png` (prompts `../art/i1.tsv`, `i2.tsv`), both accepted at the first try; Codex 54 % to 55 % of the 5-hour window. Bench, shoes and dumbbells stay in the same place in both.
Keyframes: `../../final/short41_restart_keyframe_1.png` (RUSHING YOUR REST?) and `_2.png` (30 SECONDS?), built by `../opening3/make.js`. Changes in code: a little sharpening, the dim floor fades to pure black at the edges, scene placed higher so the hand and most of the dumbbells are less hidden by the app's own text.
CONDITIONALLY APPROVED by the owner, 8.6/10, static pictures only (`FEEDBACK_5_KEYFRAMES_APPROVED.md`).
Open points: between the two pictures there is no in-between drawing, so the reach will be a clean change of pose; in picture 2 the belt buckle is drawn a little differently; hand and dumbbells lie near the lower 20 percent, all text is at the top.

## Opening "The Interrupted Rest", animated (2 Jan 2027)
`../../final/short41_opening_v3.mp4`, 5.0 s, 150 frames, -14.5 LUFS, audio gate CLEARED. OWNER APPROVAL: PENDING.
0 to 1.5 s sit, RUSHING YOUR REST?; 1.48 s headline ONLY 30s REST?; 1.70 s lean; 2.23 s grip with its own sound, held to 3.5 s; straight cut to the curl; biceps opens on "muscle", BURN and the not-equal sign on their words.
One new drawing, `../art/lean.png` (prompt `i3.tsv`), first try. Codex stayed at 55 % of the 5-hour window by the meter.
Headline 15 % smaller (142 to 121 px). Scene 58 px higher. `../plates.py`: bench ends, shoes, second dumbbell and floor come from the first picture in all three frames. Measured after taking out the slow push: 0 px movement of the bench and the second dumbbell.
Poses change by hard steps on whole frames; no blend, warp, blur or shake. Push 4 % over 3.5 s.
Curl picture: old drawing curl_m, lit again in code to match the bench scene; fibres drawn in code as in the version before.
Sound: same voice take, music s41_next_set with a new quiet start without drums, own sounds gym_room and grip.
Open points: three drawings, so the reach has two visible steps, the middle one stands for about half a second; the curl drawing is older and a little simpler than the bench scene; sound not judged by ear here.

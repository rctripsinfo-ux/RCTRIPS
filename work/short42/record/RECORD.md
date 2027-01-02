# Short 42 "Two Weights, One Lesson": production record
Phase: rendered demo of the first 15 consecutive seconds, `../../final/short42_demo_15s.mp4`. OWNER APPROVAL PENDING. The rest of the film is not built yet.
| Item | State |
|---|---|
| Script | working script, 84 words, used word for word; no other version came from AI Studio |
| Voice | Gemini TTS, Fenrir, one take, normal speed, median pitch 121 Hz; whole script recorded |
| Demo | 1080x1920, 30 fps, 461 frames (15.4 s), -14.5 LUFS, peak -1.3 dBFS; ends in the middle of sentence 4 because it is the real opening of the film |
| Audio gate | AUDIO CLEARED |
| Drawings | rack, light press start/middle/top, heavy press start/middle/top (7 of 8); closing picture still to draw |
| Registration | head, belt, bench and shoe 0 px between poses (light top: 1 px) |
| Colour | skin hue 22 to 23, saturation 49 to 50, brightness 81; Short 40: 24, 49, 82 |
Generations: 4 in the style phase; then the five remaining poses, with a duplicate light start and a wrong heavy middle drawn again. Rejected pictures: `../art/rejected/`. Codex: 31 % of the 5-hour window after the last one.
Checked by eye: frames at 4 per second and stills. Repaired after the first render: empty left side at 5.7 s, right dumbbell cut off in scene 2.
Not checked: nobody has judged the voice, music and sounds by ear; exercise form was not checked by a trainer.

## Revision 2 after the creative director's review (demo 1 not approved)
File: `../../final/short42_demo_v2.mp4`, 15.4 s, 461 frames, about -14.5 LUFS, audio gate cleared. OWNER APPROVAL PENDING; full production not started.
- Script and voice recording unchanged.
- 0 to 5 s: heavy press close-up, NEED HEAVY WEIGHTS?; match cut on "build" to the light press with the same camera and size; the same deltoid stays highlighted over the cut (SAME MUSCLE). Rack, focus corners and zooms removed.
- 5.7 to 9.4 s: EFFORT points to the shoulder, LOAD to the dumbbell; together LOAD is not equal to EFFORT.
- 9.4 to 13.4 s: effort bars removed. EARLIER REPS: two repetitions, the way up in about 0.2 s. LATER REPS / MORE CHALLENGING: one repetition, about 1.3 s, with the longest hold in the middle. Illustration of speed, no measured values, no counts.
- 13.4 s on: rack with both pairs, one slow move, SCHOENFELD ET AL. 2017.
- Deltoid traced separately on light_a, light_am, light_m, light_mb, light_b and heavy_b; translucent, ink shading visible, fibres, no outline.
- New drawings: 2 (light_am, light_mb: in-betweens for the slow repetition). Total 9 of 8 planned, allowed by this review; the closing picture would be the tenth. Codex 34 to 35 % of the 5-hour window.
- Repair in code: the back rest behind the neck was missing in three poses (`plates.py`).
- Not checked: sound by ear; exercise form by a trainer.

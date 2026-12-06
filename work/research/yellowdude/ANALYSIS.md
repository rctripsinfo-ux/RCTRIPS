# Yellow Dude: 24 long videos, re-analysed at 2 frames per second (6 Dec 2026)
Saved permanently (owner rule: never redo an analysis):
- `transcripts/` holds all 24 transcripts with timestamps.
- `metrics.json` holds the per-video numbers.
- `sheets/` holds 370 contact sheets. Each sheet covers 30 s at 2 fps (60 frames); each row is 5 s.
- `drive_ids.txt` maps Y01..Y24 to the owner's Drive files. The raw videos stay in Drive folder "YEALLOW DUDE" (1SI8G_wAQe_bKx4nJ5Zs6lmv4G1xWNmcG).
- To redo or extend: `tools/analyze_refs.sh` + `tools/ref_transcribe.py`.

## How it was measured
- **Frames:** every video at 2 fps, 22,200 frames in total. Each frame was scaled to 80x45 grey and compared with the previous one by mean absolute difference.
  - A difference above 28 counts as a shot change.
  - Below 1.5 is a "still" frame, above 6 is a "moving" frame.
- **Words:** faster-whisper base.en, timestamped segments, giving words per minute.
- **By eye:** 2-fps sheets of the first minute of Y03, Y09 (2:00-2:30), Y11, Y14 (0-60 s), Y16, Y17 and Y23. These were read frame by frame for every visual idea.

## 1. Numbers (median of 24)
| | Yellow Dude | Our long videos (long09-12) |
|---|---|---|
| Length | 8 min (4-11) | 2:13-2:56 |
| Shots per minute | 7.7 (best ones 10-18: Y14 17.9, Y16 13.3, Y24 11.0) | ~4-6 |
| Average shot | 7.6 s (best 3.3-5.5 s) | 10-15 s |
| Frames with motion | 33% (best 46-49%) | lower; poses swap, the body rarely moves |
| Still frames | 34% | high |
| Words per minute | 146 | ~150 |
Their fastest-cut videos (Y14, Y16, Y11, Y23, Y24, Y03) are also the most "creative": a new visual joke every 3-5 s.

## 2. The creative toolbox (what we saw, with examples)
Every sentence becomes a VISUAL METAPHOR. The character acts it out, and the impossible is normal.

1. **Literal metaphors / impossible things**
   - Muscles become cartoon characters with faces that react: Y14 a red muscle in a boxing glove, punching.
   - The pull-up bar bends and cracks, plaster falls (Y16).
   - "Your shoulders throw a tantrum": a red-glowing shoulder with an "I'm fine..." speech bubble (Y23).
   - A coffee cup balances on his back during the plank: "so stable you could drink coffee" (Y09).
   - A brain with a clock inside it for "neural gains" (Y09).
2. **The character goes INTO objects or the world**
   - Character figures live inside a calendar grid (Mon-Sun boxes), one pose per day (Y14).
   - The camera dives into a phone screen showing an Instagram post (Y14).
   - A film strip of gym photos scrolls behind him (Y14).
   - Clocks multiply into a wall of clocks: "= 30 minutes" (Y03).
3. **Everyday objects as gym gear (home humour):** a laundry rope and a shower rod tried as pull-up bars, a clothes rack with T-shirts used as a bar (Y16). A door with a "CLOSED" sign: gym closed, rest day (Y14).
4. **Clones and crowds**
   - Three copies of the hero side by side (Y11, Y14).
   - A row of tiny figures each doing a different exercise across the screen (Y03, Y17).
   - Ghost trails of the previous pose (Y16).
5. **Diagram worlds that come alive**
   - Mind-map bubbles pop around his head (Y17).
   - Progress bars ("BURPEES COUNTER 0-100", Y17) and pressure bars rising (Y23).
   - Day timelines (MONDAY... SUNDAY) with a figure per day (Y17).
   - Huge live timers 00:06 -> 01:30 while he shakes and sweat pools (Y09).
   - Tally marks for weekly sets (Y14).
6. **Power-up effects:** a glow, aura, rays or sparkles when he "levels up" (Y14), flames around him for "fired up" (Y14, Y17), sweat puddles and shaking lines for effort (Y09), and red overlay heat on working muscles.
7. **Kinetic typography that interacts with the hero**
   - A big word ("IT'S NOT", "CALISTHENICS", "STRENGTH / MOBILITY / ENDURANCE") assembles letter by letter.
   - The hero pushes it, stands behind it, or breaks it (Y11).
   - Section titles fill the screen ("TRAIN 2-3 TIMES A WEEK", "NEURAL GAINS #WEEK 2").
8. **Camera language**
   - A fast push-in until the frame is one texture (abs, skin), then a cut (Y17).
   - Circle vignette spotlights (Y17).
   - Diagonal whip pans and shapes wiping across (Y16, Y23).
   - Split screens: wrong (red skin) vs right (yellow) (Y14).
   - Every 3-5 s the framing changes: wide, medium, close-up, macro.
9. **Background:** one flat pastel per video (light blue, lilac, cream), with minimal props drawn in the same flat style. The colour also marks sections; a darker band is used for titles.
10. **Hooks** (first 10 s, from the transcripts). One is relatable, one is a challenge, and one is a story start:
    - Relatable: "Every morning you wake up and swear you'll start training your abs. Then the snooze button hits harder than your motivation."
    - Challenge: "Go hang from a bar right now... you'll last 10 seconds."
    - Story: "Dead hangs look stupidly simple... so obviously I thought 60 seconds? Easy."
    - Each is followed by a promise and a number ("I tested it for 30 days, starting at 23 seconds and finishing at 247").

## 3. Structure of a typical video
1. Hook (relatable pain or challenge) + a number + a promise, 0-15 s.
2. Section card.
3. Each point follows the same pattern: a claim, a visual metaphor, the science shown as a diagram, a demo of the move, then a callback joke.
4. Sections end with a "level up" moment.
5. Mid-video re-hook ("but here's what surprised me").
6. Recap montage.
7. The CTA is short.
Videos run 7-11 min at 146 wpm, with no dead air.

## 4. What WE change for our long videos (owner, 6 Dec)
- **No Mini-H in long videos** (the owner finds it boring). The hero is H alone; Kabir appears only as a contrast character.
- **Every sentence = one visual metaphor shot, made with Codex.** Two kinds:
  - Full scene images: H inside a calendar, H's muscles as cartoon boxers, the bar bending, noodles for weak arms, coffee on a plank.
  - Cut-out props that move.
- **Shot length 3-5 s, 10+ shots per minute.** Camera moves on every shot: push-in, pan, whip, circle spotlight, split screen.
- **Motion in ~45% of frames.** Animate within the shot: props slide in, counters run, clones appear, sweat drips, glow pulses, letters assemble.
- **One flat pastel background per video,** with a darker title band. Kinetic big words that H interacts with (stands behind, pushes, breaks).
- **Length 6-8 min, 145-150 wpm,** with a live timer, progress bar or calendar device that runs through the whole video, so viewers stay to see the end number.
- **Plan each video as a SHOT LIST first:** line -> metaphor -> Codex image prompt -> motion -> SFX. Then generate images in batches of 3.

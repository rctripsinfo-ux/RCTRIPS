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

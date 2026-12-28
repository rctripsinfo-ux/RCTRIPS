# video-style-reels

Renders the "blue kinetic text" real-estate reel style onto any raw talking-head clip. The full breakdown of the style is in [STYLE_GUIDE.md](STYLE_GUIDE.md).

## Setup (once per machine)

```bash
pip install mediapipe opencv-python-headless pillow numpy faster-whisper
apt-get install -y libegl1 libgles2 ffmpeg   # mediapipe needs EGL on Linux
```

The segmentation model ships in `models/`. The fonts are Inter / Inter Display (`apt-get install fonts-inter`); you can change the paths in `STYLE` at the top of `render.py`.

## Make a new reel

1. Get word timings for your clip:
   ```bash
   python3 transcribe.py my_clip.mp4 > words.txt
   ```
2. Copy `demo/plan.json`, then edit it:
   - `video`: your raw clip
   - `broll`: your listing photos
   - the times of each event, taken from `words.txt`: 1 big word per beat, small lead-in words, cards on the intro and the CTA, and the white scene on the "listing" line
3. Preview single frames, then render the full video:
   ```bash
   python3 render.py plan.json --preview 1.8 -o check.png
   ```
   ```bash
   python3 render.py plan.json -o final.mp4
   ```

## Event types (plan.json)

| type | key fields |
|---|---|
| `camera` | `keys: [[t, scale, cx, cy], ...]`. When 2 keys are 0.01 s apart, you get a hard punch-in cut. |
| `flash` | white silhouette at `t` for `dur` |
| `arc` | `words: [[word, t], ...]`, `t1`, `y`, `radius`, `size`, `start_angle`, `spin` |
| `word` | `text`, `t0`, `t1`, `x`, `y`, `size`, `anim` (`blur_scale`, `slide_left`, `slide_right`, `rise`, `spin`), `layer` (`back` by default, or `front`), `small`, `small_t0`, `small_ratio` |
| `cards` | `t0`, `t1`, `images` (indexes into `broll`), optional `layout: [[x, y, w, tilt, front], ...]` |
| `scene_card` | white scene: `t0`, `t1`, `image`, `word`, `ui_label`, `ui_t0`, `ui_t1` |
| `transition` | zoom blur at `t`, `dur`, `strength`, `flash` |

`sfx: [[kind, t, gain?], ...]` takes the kinds `pop`, `whoosh`, `swoosh`, `click` and `ding`. `audio` takes `voice_file`, `music`, `music_gain`, `sfx_gain` and `sfx_dir`.

## Demo

`demo/plan.json` reproduces the reference timing on the supplied raw clip:

- `demo/demo_output.mp4` is the rendered result.
- `demo/compare_raw_mine_reference.mp4` shows the raw clip, this render and the reference side by side.

The demo b-roll images are crops from the reference video, so swap in real listing photos.

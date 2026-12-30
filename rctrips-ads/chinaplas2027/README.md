# RC Trips - CHINAPLAS 2027 video ad (Remotion, 1080x1920, 30 fps)
- `src/config.ts`: hook words, CTA, city, contact, colours. `src/Demo.tsx`: scenes 1-2 (approved demo needed before the rest). `src/DepthScene.tsx`: 2.5D camera from depth maps. `src/Laptop.tsx`: screen content.
- `script/vo.txt` = final approved voice-over (never change), `script/subtitles.txt` = phrases, times in `src/words.json`.
- Order: `gen/*.tsv` images (work/tools/codex_images.py) -> `scripts/prep.py` (cut-outs, depth) -> `scripts/make_voice.py` -> `scripts/audio.py` (original music + effects) -> `./render.sh Demo out/x.mp4` -> `scripts/odd.py` (broken frame check).
- Render only with chrome-headless-shell (render.sh); the full Chromium gives torn frames. `node_modules` is a link to ~/reel-engine-tool/node_modules (or `npm install`).
- `gen/b.tsv` holds the prompts of the images still to make (15). Facts checked on rctrips.com (package page, 30 Dec 2026).

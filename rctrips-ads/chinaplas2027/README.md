# RC Trips - CHINAPLAS 2027 video ad (Remotion, 1080x1920, 30 fps)
## STATUS 30 Dec: v2 (red carpet concept, orange/teal circles) scored 5.5/10 and REJECTED. v3 in progress, everything below about v2 is history.
- v3 rules (owner): documentary B2B look; only navy #003070, royal #004795, red #B5292F, white (yellow rare); one font (Manrope); no red carpets, scribbles, circles, banners, rounded boxes, cropped eyes; photos keep natural colours; people busy, never posing; voice-over script unchanged, no new spoken lines.
- Workflow: 6 keyframes -> owner OK -> 12-15 s preview -> owner OK -> full video. Do NOT render more before the OK.
- Keyframes: `src/Keyframes.tsx`, `./kf.sh sheet.jpg`, pictures `gen3/`, sheet `out/keyframes/`. Text only between y 270 and 1250 (Meta safe zone).
- LOGO (owner 30 Dec): the Red Carpet logo stays EXACTLY as it is. Only `public/brand/red-carpet-logo.png` (byte-identical to the website original, 500x500), never redrawn, recoloured, cropped, stretched, animated in parts or covered; never larger than 500 px.
- Social proof (677 Indian delegates, CHINAPLAS 2026, Champion - Distinction of the Year): ONLY with the original brochure and photos from the owner, never generated, faces unaltered. Not found on rctrips.com, in Drive or here. Still a placeholder.
- City picture in 6A is generated, replace with a real licensed Shenzhen / venue photo.
- Creative direction (owner, 30 Dec): demo v1 (photo + subtitle, laptop screens, zooms) was REJECTED as "AI slideshow". v2 idea = "the red carpet": a mould opens on CHINAPLAS, each worry is its own poster whose type behaves like its subject (plane uncovers FLIGHTS?, ink stamp VISA?, lift letters HOTEL?, road paint TRANSFERS?), a tangled red thread is pulled straight and becomes the red carpet into the fair. Keep this language for the rest of the ad. No fake booking screens or maps, no zoom as the main effect, every frame a designed composition.
- Opening approved 30 Dec, then owner asked for the CHINAPLAS look + full video. `src/Opening.tsx`: 0-14.7 s, `src/Rest.tsx`: 14.7-50.4 s + `Cover`. Scene list: `MANIFEST.md`. `src/config.ts`: hook words, contact, colours. `src/DepthScene.tsx`: 2.5D camera from depth maps. `node stills.mjs out.jpg t1 t2 ..`: contact sheet in 12 s, always look before a full render.
- Check generated places: the first street picture showed Shanghai towers, wrong city for this ad.
- `script/vo.txt` = final approved voice-over (never change), `script/subtitles.txt` = phrases, times in `src/words.json`.
- Order: `gen/*.tsv` images (work/tools/codex_images.py) -> `scripts/prep.py` (cut-outs, depth) -> `scripts/make_voice.py` -> `scripts/audio.py` (original music + effects) -> `./render.sh Ad out/x.mp4` -> `scripts/odd.py` (broken frame check).
- Render only with chrome-headless-shell (render.sh); the full Chromium gives torn frames. `node_modules` is a link to ~/reel-engine-tool/node_modules (or `npm install`).
- `gen/b.tsv` holds the prompts of images for the remaining scenes. Facts checked on rctrips.com (package page, 30 Dec 2026).
- Headlines must never cover faces: move the picture down (translateY) and let a solid gradient carry the text.
- Final: `ffmpeg` mux with `public/audio/mix_full.wav`, loudnorm -14 LUFS.

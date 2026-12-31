# Red Carpet Tours: "The Journey Continues" (2026 review, welcome 2027)
1080x1920, 30 fps, 62.5 s. Real 3D (Blender Cycles) with typography, transitions and grade in a canvas compositor. Voice, original music and sound design.

## Build
1. `blender/prep_textures.py` makes `tex/` (needs npm world-atlas 2.0.2).
2. `blender/queue.sh` renders the 3D scenes into `render/` (about 1 hour on 4 cores; resumes). Blender 5.x as the Python module `bpy` in `~/bl/v`.
3. `python3 blender/inbetween.py B D E F G H` fills the odd frames of the slow camera scenes (optical flow).
4. `python3 audio/score.py; python3 audio/mix.py` music and mix (fluidsynth + MuseScore General soundfont).
5. `node src/render.js <worker> <workers> out.mp4` for each worker, join, add `audio/mix.wav`.
Quick stills: `blender/look.sh`, `src/snap.js`.

## Scenes (blender/shots.py, src/film.js)
A take-off from the carpet runway through "2026" · B globe with red routes · C trade-fair hall · D 677 / Champion · E golden-hour memories · F THANK YOU photo wall · G 2027 sunrise · H logo end frame

## Facts and pictures
- Every traveller photograph is a genuine group photo from rctrips-website.vercel.app/groups, only cropped or framed. Pictures in `gen/` are conceptual environments without people from the company.
- From the website: Official Travel Partner of Messe Düsseldorf India, on the ground since 2007.
- From the owner's CHINAPLAS brief, not on the website: 677 Indian delegates, Champion / Distinction of the Year at CHINAPLAS 2026. Needs the owner's confirmation before publishing.
- Photos labelled 2025 on the website are not presented as 2026 events.
- Logos are the original files in `brand/`, never changed.

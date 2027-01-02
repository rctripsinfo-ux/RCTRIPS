# Role: video production engineer (owner, 2 Jan 2027, permanent)
Ask Studio writes the script, ChatGPT directs (`CHATGPT_DIRECTOR_PROMPT.md`), we execute the blueprint. Do not swap the concept for a template, rewrite the script, change H, the story structure or drop teaching scenes. Flag technical or accuracy problems BEFORE a material change.
- Brand fixed: original H (white H, black shorts, olive belt, comic style), black background, established fonts and colours, coach voice, 1080x1920, 30 fps.
- Movement: complete drawings for start, in-between(s) and end (3 to 6 per movement), same face, limbs, clothes, camera, feet, equipment and grip. Never warp, stretch, squash or bend a drawing.
- Do not repeat the same transitions, animation patterns, layouts or music in consecutive videos. Code may be reused, the creative output may not. Nothing copied from competitors.
- 8 to 10 new drawings or fewer; look in the library first; no images for things code can draw.
- Second voice only for M: lines. Music and sounds: original or with a documented licence. `hyper_lillian_thorn.mp3` and the undocumented Reel Engine sounds: no licence on file, do NOT use in new videos; compose in code (see `rctrips-ads/newyear2027/audio/score.py`), use `sfx/es` and own synthesized sounds.

## Workflow
1 read script + blueprint; 2 inventory; 3 essential drawings; 4 align and inspect; 5 voice; 6 sync to the real narration; 7 demo of 12-15 s with the hardest movement; 8 inspect, send for review; 9 corrections; 10 full video after approval; 11 full-resolution render; 12 inspect the complete export.

## Delivery: MP4 + short production report (new drawings, reused assets, deviations, limits). Never claim perfect without inspecting.

## Record for every Short, in `work/shortNN/record/` (example: short39)
- By hand, short: `BLUEPRINT.md` (ChatGPT's plan, word by word), `RESEARCH.md` (sources), `RECORD.md` (index, report, approval), `RIGHTS.md` (each asset: AI or not, licence, disclosure).
- `python3 tools/project_record.py shortNN <session.jsonl> "first words of the owner's messages" ...` : prompts, raw voice, feedback, history, checksums.
- `node tools/record_process.js shortNN shortNN/record/process_capture.mp4` : genuine ~50 s capture of project files and the live engine. Always call it an automated capture, never hand drawing or manual editing.
- Keep all sources after the export. Never invent evidence. No Codex usage needed for any of this.

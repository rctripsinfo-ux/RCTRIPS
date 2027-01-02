# Image generation (Codex + ChatGPT Plus)

When the user asks to generate an image, use the Codex CLI signed in with their ChatGPT account. Do NOT ask for an OpenAI API key or call api.openai.com directly.

1. Install if missing: `npm install -g @openai/codex`
2. Check `codex login status`. If not logged in, run `codex login --device-auth` in the background (output to a file), then give the user the link https://auth.openai.com/codex/device and the one-time code, and wait for them to say "done".
3. Generate:
   `codex exec -m gpt-6-luna -c model_reasoning_effort=low --sandbox workspace-write --skip-git-repo-check "Use your built-in image generation tool to create: <prompt>. Save it as <name>.png in the current directory."`
   (Generated files also land in `~/.codex/generated_images/`.)
4. Send the image to the user. For the Effortless Exercise Shorts, ALWAYS commit the generated images (owner, 15 Nov 2026), so another machine can rebuild the videos.

## Workflow (agent-skills)

Skills from addyosmani/agent-skills (commit 39b723c, MIT) are vendored in `.claude/` and load automatically in every session.

- For any engineering task, check `.claude/skills/using-agent-skills/SKILL.md` and apply the matching skill.
- Lifecycle: `/spec` → `/plan` → `/build` (or `/build auto`) → `/test` → `/review` → `/ship`.
- Other commands: `/constraints`, `/code-simplify`, `/webperf`.
- Subagents: `code-reviewer`, `security-auditor`, `test-engineer`, `web-performance-auditor`.
- Shared checklists: `.claude/references/`.

## Effortless Exercise Shorts (main project in this repo)
- How every video is made: `.claude/skills/shorts-director/SKILL.md`, section "THE METHOD". Thumbnails: `.claude/skills/effortless-exercise-thumbnail-prompts/SKILL.md`.
- Topics (27 Nov 2026): "Workouts Made Simple" problem + fix, backlog in `work/content/topics_workouts_made_simple.md`.
- NEW VIDEO request: first give topic ideas with the prompt in `work/content/TOPIC_PROMPT.md` (10 ideas), owner picks, then build. Read `work/LESSONS.md` before building.
- Creativity rule: rotate format + cover style per `work/content/CREATIVE_PLAYBOOK.md`, never the same pattern 2 days running.
- New machine: `bash work/setup_env.sh`, then follow `work/HANDOFF-PROMPT.md`.
- SCRIPT FIRST (owner 27 Dec): for EVERY video (Short or long) first send the script in chat and STOP. No voice, images or video until the owner approves the script.
- VIDEO ONLY (owner 29 Dec, REPLACES "SCRIPT FIRST" and every rule about topic ideas, titles, descriptions, tags and pinned comments): deliver ONLY the finished video. The owner brings the script. Do not write or send a script, title, description or comment unless the owner asks for it in that message.
- AUDIO (owner 2 Jan 2027): never use `hyper_lillian_thorn` or `above_planets` or undocumented sounds in new videos. Library, inventory and check: `work/audio_records/README.md`, `work/tools/audio_gate.py`.
- ROLE (owner 2 Jan 2027, permanent): production engineer. Ask Studio = script, ChatGPT = creative direction, we execute the blueprint exactly, demo first, and keep an original production record per Short. Read `work/content/PRODUCTION_ENGINEER.md` before every Short. Do not start without script + blueprint. Deliver the video with a short production report.
- APPROVAL WORKFLOW (owner 2 Jan 2027, permanent, REPLACES every earlier rule about approving storyboards, keyframes, poses or test images for Shorts): never ask for approval of single images, poses, layouts, colours or storyboards. Choose, check and repair everything internally. First deliverable = a fully rendered demo of the FIRST 15 CONSECUTIVE SECONDS of the final film (final drawings, animation, narration, music, sounds, type, word-level sync). Ask for approval only with that demo, then finish the whole film. Keep Codex use low, regenerate only defective drawings. Colours of H: natural skin as in Short 40 (saturation about 49), neutral light, never the orange-bronze look of Short 41.
- STYLE LOCKED (owner 27 Dec): Shorts AND long videos both use the look of `work/long14v2/` (same colours, fonts and elements): `work/STYLE_LOCK.md`. Each long video also gets a companion Short that gives real value by itself and sends viewers to the long one (related video).
- LONG videos (owner 26 Dec, REPLACES the 6 Dec white-background rule): ALL long videos in the BLACK MOTION-GRAPHICS style of `work/long14v2/` (HTML canvas engine: black background, H in full colour with a thin light rim, big Anton words and pills timed on the voice, X-ray / muscle glow, stopwatch, calendars, chapter tags, progress menu, blur cuts). Always our OWN script and own scene ideas. No Mini-H. How to: LESSONS.md "LONG VIDEO ENGINE".
- After every finished LONG video: build the Google Drive upload package (Shorts: owner uploads by hand), see `work/UPLOAD_PACKAGE.md`.
- ALL VIDEOS (owner 17 Dec): calm unhurried voice (never sped up), calm smooth pacing, very easy step-by-step explanations with a personal touch, a little humour (no Mini-H), real simple backgrounds (not always plain white), no robotic top label box every scene. ALWAYS make a storyboard with an image for every scene and get approval BEFORE building. See LESSONS.md "OWNER DIRECTION 17 Dec".
- STRATEGY (owner 20 Dec): follow `work/content/YT_STRATEGY.md` (title+thumbnail first, 25-35 s "Useless X?" Shorts, log every Short in `work/content/SHORTS_LOG.md`, pin a question comment).
- The owner reads replies in Hinglish. Scripts, titles and prompts are in English. Keep usage low.
- VOICE LOCKED (owner 27 Dec, picked from 5 samples): the old channel voice, Gemini `gemini-2.5-flash-preview-tts` Fenrir via `work/tools/dialogue_voice.py`, no pitch shift, never sped up. Median pitch must be ~108-130 Hz (`long14v2/pitch.py`), else retake. On 429 wait for the 08:00 UTC reset, never switch model. Reference: `work/voice/samples/voice5_Purani_Fenrir.mp3`.
- SHORTS SCRIPT FORMULA (owner 27 Dec): Hook → Truth → Promise → Fix → Numbers → Payoff → Next video, parts joined by "but"/"therefore", never "and then": `work/content/SCRIPT_FORMULA.md`.
- H NEVER RESTYLED (owner 28 Dec): whatever reference style a video follows, H keeps his ORIGINAL drawing (ref_h.png: detailed ink comic, same face, body, shading). Only backgrounds, props, layout and editing follow the reference.
- CODEX MODEL (owner 29 Dec): ALWAYS the cheapest model, `gpt-6-luna` with low effort, never the default (gpt-6.3-astra). New run.sh files must carry the same flags.
- EXERCISE MOVEMENT (owner 1-2 Jan 2027, REPLACES the two-drawings rule): 3 to 6 complete, anatomically correct drawings per movement (start, in-betweens, end; same scale, camera, grip, feet), shown one after another. Never bend, warp, stretch, morph or crossfade a body. How: `work/short39/cut.py`, `act()` in `scenes.js`, LESSONS.md.
- IMAGE BUDGET (owner 28 Dec, angry that 83 images used up the whole Codex limit): check `python3 work/tools/codex_limit.py` first; make images ONLY with `work/tools/codex_images.py` (stops at 60 % of the 5-hour limit). Max ~8 new images per Short, ~25 per long video. Reuse existing art first (`long14v2/art`, `long15/art`, `short30-32/art`), do effects in code. A new look: ONE test image, owner's OK, then the rest.

## RC Trips advertisements
- Separate from the YouTube channel: `rctrips-ads/<name>/`, own brand colours, photorealistic, Remotion. Read the README there. The Effortless Exercise rules about style, H and voice do not apply; the Codex model and image-limit rules do. For a big ad: 10-second demo first, owner's OK, then the rest.
- LOGO (owner 30 Dec): the Red Carpet logo stays exactly as it is, only the original file (`rctrips-ads/chinaplas2027/public/brand/red-carpet-logo.png`), never redrawn, recoloured, cropped or restyled.

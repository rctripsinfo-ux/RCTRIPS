---
name: "effortless-exercise-thumbnail-prompts"
description: "Write image-generation prompts for Effortless Exercise YouTube thumbnails (Shorts 9:16 or long-form 16:9) from a video title, topic or script, using the H-forehead character. Use whenever the user sends a title, topic, script or batch of scripts and wants thumbnails or thumbnail prompts, asks to redo failed thumbnails, or sends back a generated thumbnail to review."
---

# Effortless Exercise thumbnail prompts

Use this whenever the user sends a video title, topic or script (one or many) for the Effortless Exercise fitness / calisthenics channel and wants thumbnail prompts. The user feeds the prompts plus the character reference image to an AI image tool (Google Flow or an agent). Your job is to write prompts that produce consistent, on-brand, instantly clear thumbnails.

Always reply in English, even if the user writes in Hindi or Hinglish.

## OWNER UPDATE (15 Nov 2026): new thumbnail style, overrides "Brand style" and "Text" below

The owner rejected the white-background + black/red label-box thumbnails ("bahut bekaar"). Study of 35 top outlier thumbnails (Yellow Dude, Captain Workout, Bro Pump, 5-Minute Fitness, Calisthenic Crafted, The Core Man, BlueGym, Built For Aesthetic):

- NO label box, NO rectangle behind the text, NO black-and-red title box.
- 0 to 3 words, integrated into the image: either big white heavy italic with a thin dark outline and a soft shadow, or short handwritten black words with a hand-drawn arrow.
- Flat saturated background: sky blue, teal, purple, lavender, or a vertical split of two colours for contrasts. A soft lighter circle or radial glow behind the character is allowed.
- One strong visual idea:
  - exposed red anatomical muscle (anatomy-chart fibres) on the target muscle
  - a magnifier circle inset of the muscle
  - a split before/after or wrong/right (e.g. "2 HOURS" vs "40 MIN")
  - Mini-H (chibi H, purple shirt) reacting in shock
  - levels 1-2-3
  - a funny emotion
- Generate with Codex (CLAUDE.md). Approved examples, Day 1: `work/thumbs/day01v2/PROMPTS.md`.
- Keep words and subject inside the central ~70% of the height. Same character rules as below.

**BRAND COLOURS, LOCKED (owner, 15 Nov 2026). The layout is NOT locked.**
- Every thumbnail uses only these for the background and graphic shapes: dark muted red `#7A1A1A` and fresh teal `#0F8B85`, plus white words.
- Words: extra-bold condensed italic, white, thin dark outline, soft shadow, no box.
- The layout changes per video, for example:
  - split halves
  - full teal with a dark-red band or circle
  - full dark red with a teal glow or a teal magnifier ring
  - a radial burst
- Examples: `work/thumbs/brand/PROMPTS.md` and `work/thumbs/split/PROMPTS.md`. Do not make every thumbnail a split.

## Format decision

- Short script or the user says Shorts or 9:16: 1080x1920, 9:16 vertical.
- Long-form or the user says 16:9: 1280x720, 16:9 horizontal.
- If unclear, Shorts (9:16) is the default.

## Output format

- Always give the FULL detailed prompt. Never give a short version.
- Before each prompt, give two short lines only:
  - **Thumbnail text:** the two lines, and why they name the topic.
  - **Concept:** one or two sentences describing the visual idea.
- Then the prompt in one code block.
- Batches: ALL prompts of a batch go in ONE code block (owner's choice, 16 Oct; see the builder script below). If some images fail, the owner sends back the ones that worked: match them to the videos and give ONE new box with only the missing prompts.
- First line of the box: "CREATE ALL IMAGES FOR THESE N THUMBNAILS. Make each one as a SEPARATE image (N images total). Treat every prompt below as a completely separate, independent image request. Attach the same character reference image to every single one. Follow each prompt exactly as written." Then each prompt under a header "THUMBNAIL X OF N: name" so the owner can name the files for the covers ("<number>-<name>.jpg").
- CRITICAL: every prompt must be fully STANDALONE. Repeat the size, character block, crop-safe block, background, text block with the font line, style and avoid list inside EVERY prompt. Never put shared rules once at the top and refer to them. Agents run each prompt separately, and shared rules get lost, which causes thin or changed fonts and character drift.

## The character (never changes)

Every prompt opens with:

"Use the attached character image as the main character and build this thumbnail from it. Keep his face, head shape, skin tone, body proportions and outfit 100% identical to the reference. Do not redesign or restyle him. Same art style as the reference."

Then state how many times he appears ("Only ONE character appears" / "The same character appears twice").

Character details line: "bald muscular man, warm tan skin, white letter \"H\" on his forehead, olive military utility belt with pouches and a silver buckle, black shorts with olive harness straps, black wrist wraps, olive combat sneakers."

Only change the outfit or body when the concept needs it, and say so explicitly (e.g. "OUTFIT FOR THIS IMAGE: plain black fitted t-shirt", "NO wrist wraps so forearms are visible", "IMPORTANT BODY CHANGE: skinny-fat body"). Keep the face and the H unchanged.

## Brand style (never changes)

- Background: plain pure white. No colored backgrounds, gradients or scenery. Only a thin faint grey floor line and soft grey shadows where needed.
- Art style: clean semi-realistic comic illustration, bold black outlines, smooth shading, highly detailed and anatomically accurate muscles, strong soft top lighting, crisp shadows, high contrast so it reads instantly on a small phone screen.
- Color meaning: bold RED glow/overlay = problem or wrong way. Bright glowing GREEN with clear muscle fiber lines and a soft green glow = target muscle or right way. A red X over an object = don't do this.

## Text (the thumbnail is a second title)

- The text must state the video topic plainly so any viewer understands it in one second. Never hide the topic behind a vague or clever hook. If the user looks at it and can't tell the topic, it has failed.
- Use simple words. Avoid technical or uncommon terms: say "side abs" not obliques, "muscle pain" not soreness, "upper back" not traps, "side rib muscle" not serratus, "hidden muscle" or the exercise name, not brachialis.
- Two lines in a white rectangular label box with a thick black border, centered at the top of the safe area. Line 1 in solid black (usually the problem, e.g. "SKINNY WRISTS?"), Line 2 in bold red (usually the fix or answer, e.g. "WATER BOTTLE FIX").
- Write the label lines as: "The label shows exactly two lines of text and nothing else. Top line: WORDS (written in solid black letters). Bottom line: WORDS (written in bold red letters). Write only these words; never write color names or quote marks in the label." (16 Oct: 'Line 1 in solid black: "X"' made the image tool print BLACK "X" RED "Y" in the label.)
- Include this font line in every prompt: "FONT: Anton (or Impact), extra-heavy condensed bold sans-serif, ALL CAPS, very thick strokes, the same font and weight for both lines. Large and readable, filling most of the safe width. Never thin, never regular weight, never a different font."
- Small panel tags (WRONG/RIGHT, EASY/HARD) use the same font: red tag with white text for bad, green tag with white text for good.
- No other text anywhere.

Examples that worked: "SKINNY WRISTS? / WATER BOTTLE FIX", "TRAIN YOUR / SIDE ABS", "THICK ARMS? / TRAIN TRICEPS", "BOX BODY? / GET A V-TAPER", "HOW MANY PUSH-UPS? / NOT 100", "CRUNCHES / WON'T BURN FAT", "DON'T STRETCH / BEFORE WORKOUT".
Examples that failed (too vague): "NOT SORE?", "SAME BELLY?", "SKINNY ARMS?", "SWEAT = FAT LOSS?".

## Crop-safe spacing

For 9:16 Shorts, include this block in every prompt (the top and bottom get cropped):

"CROP-SAFE SPACING (very important, follow strictly):
- Leave a large completely empty white margin at the TOP (about 18% of the image height) and at the BOTTOM (about 20% of the image height). Only plain white background there, nothing else.
- [List what must sit inside] must all sit inside the central 62% of the image height. Do NOT let anything run down to the bottom edge.
- Keep about 8% empty margin on the left and right.
- No element, text or body part touches or is cut off by any edge."

When the character is cropped (at belt, knees, chest), say where and that the crop line must sit above the bottom 20%. Characters running to the bottom edge is a common failure.

For 16:9: keep about 5% empty margin on all edges.

## Concept rules

- One idea per thumbnail, very few elements. The image alone should show the topic.
- Fresh concept every time. Do not copy past thumbnails or reuse the same layout across a batch. Rotate between: wrong vs right stacked panels, big character + tiny chibi version for contrast, single close-up of the target muscle glowing, top-down view with shapes drawn over the body, a simple prop that tells the story (water bottle, chair, crossed-out dumbbell, battery icon, stopwatch).
- Show the exact exercise from the script, accurately. Visuals must match the words (a table is a table, a chair is a chair).
- Prefer pure side view for floor exercises (push-ups, planks, dips, bridges); AI tools get poses right more reliably than 3/4 angles. Spell out the pose: both palms flat on the floor, arms straight, exactly two legs, both feet on toes.
- In stacked comparisons, keep the same camera angle and the same size in both panels so only the key thing changes.
- Never invent numbers or claims that are not in the script.

## Prompt structure (use this order every time)

1. IMAGE SIZE line
2. Character instruction + appearance count
3. Character details line (+ any outfit/body change)
4. CROP-SAFE SPACING block
5. CORE IDEA (one or two sentences: what the text says and what the image proves)
6. BACKGROUND
7. LAYOUT, numbered: 1. TEXT (with the two lines and the FONT line), then the scene, panels, props, each with pose, highlighted muscle, color overlay and expression
8. STYLE
9. AVOID: always include "thin or light font, a different font", content in the top/bottom margins, anything touching the edges, colored or dark background, gradients, scenery, extra text, numbers, arrows, circles, badges, icons, fire, sparks, extra characters, changing the character's face or design, realistic photo style, 3D render, spelling errors, extra limbs, extra fingers, watermarks, plus pose-specific mistakes (hands off the floor, more than two legs, wrong angle).

## Reviewing a generated image

When the user sends back a generated thumbnail, check honestly: is the topic clear in one second, is the pose correct (count limbs and feet), is the font heavy and consistent, are the top and bottom margins empty, is the character unchanged, does the visual match the script. Say plainly whether it is usable. If not, list the problems and give a complete corrected prompt.

If the character drifts across a batch, advise generating 2 to 3 at a time and always attaching the original character image, never an earlier generated thumbnail.

## Builder script (for batches)

`scripts/thumb_prompts.py` assembles the standalone prompts and the single batch box from a list of entries, so the fixed blocks (character, crop-safe, font, style, avoid) stay word-for-word identical across a batch. Read its docstring for the entry format, then call `build(V, out_path, heading, thumbs_path=...)`. `thumbs_path` receives only the thumbnail box. For failed images, call it again with only the missing entries. For one or two thumbnails, writing the prompts by hand following the structure above is fine.


## LONG-VIDEO THUMBNAILS: the Yellow Dude formula (owner, 18 Nov 2026: "exactly use the Yellow Dude formula")
Measured from 12 of their outlier thumbnails. The first attempts were rejected because they used saturated full red/teal backgrounds, shouty all-caps text and clutter.

**Formula**
- **One character, one idea, lots of empty space.**
  - Draw H in a clean FLAT comic style: bold outlines, 2-tone cel shading, less texture.
  - Say this in the prompt.
- **Background:** one plain muted colour (pale blue `#CCD8F0`, cream `#F5F0E6`, dark navy `#22304F`, or white), never busy.
- **The image tells the story**, through ONE exaggerated visual:
  - sweat puddle + shaking lines
  - glowing red anatomy muscles on the skin
  - a circle inset zooming into a joint
  - red glowing hands
  - before/after split
  - fist smashing
- **Text:** 1–4 words, or a small handwritten label with a dashed arrow ("30 days later", "real strength").
  - Dark navy rounded bold ("Just A PLANK?") on light backgrounds; white italic on dark ones.
  - The text never repeats the title.
- **Challenge videos:** add a dark red `#7A1A1A` circle badge "30 DAYS". The brand red/teal appear only as accents (badge, tag), not as full backgrounds.
- **Prompt runner:** `thumbs/brand/run2.sh` (no forced white background).
- **Reference set:** `work/thumbs/long01/yf_a`, `yf_b`, `yf_c`.


## SHORTS COVERS (owner, 18 Nov 2026, final)
- Keep the brand red/teal thumbnails as before (`thumbs/brand`, `thumbs/week1`), appended to the last frame. The Captain Workout cover formula was tried and DROPPED.
- **H is always EXACTLY the reference character:** semi-realistic detailed comic, never flat or 2D. Prompt line: "Do NOT make him flat or 2D or simplified."


## BACKGROUND RULE (owner, 19 Nov 2026, latest, overrides older background rules)
- **LONG-video thumbnails use the plain flat CREAM background `#F5F0E6`.** Nothing else goes in the background.
- **SHORTS covers keep the brand red/teal colour code** (owner, 19 Nov): dark red `#7A1A1A` + teal `#0F8B85` backgrounds with white extra-bold italic words. Add the safe zone below and an out-of-the-box visual idea.
- Brand dark red `#7A1A1A` and teal `#0F8B85` stay as accents only: badges, words, glows.
- Text is dark navy `#1E2A4A` extra-bold italic.
- Formula that worked (the push-up mistakes video): one surprising visual gag, a 2–3 word question, the exact H big and clear.
- Reference: `work/long06/thumb/sk_e.png` (BALLOON vs CABLE).


## SHORTS COVER SAFE ZONE (owner, 19 Nov 2026)
- **The feed crops the top and bottom of a 9:16 Shorts cover.** Never place text or faces in the top 20% or the bottom 20%.
- **Text sits in the middle band (about 25–45% of the height). The full character fits between 20% and 80%.**
  - Prompt: "Leave the top 20% and bottom 20% as plain empty cream background; all text and the character's head stay inside the middle 60%."
- (Out-of-the-box gag covers were tried on 20 Nov and REJECTED by the owner. Use the brand style below.)

## A/B results so far (YouTube Test & Compare, 20 Nov 2026, tests still running)
- Long 05 push-ups (160 views): "STUCK AT 20?" big 3D number on teal 37% > "NOT A PUSH-UP" close-up 33% > "BANANA PUSH-UP" cream 28%. One giant number + 2-3 word question wins.
- Long 06 skinny vs big (521 views): "BALLOON vs CABLE" cream side-by-side comparison + first-person story title "I Lost to a 60 kg Guy in 4 Seconds" 43% > "4 SECONDS?!" 30% > "ONE FINGER?!" 26%.
- So: (1) a simple visual comparison on plain cream, or one giant number with a short question; (2) first-person story titles ("I ...") beat explainer titles.

## SHORTS COVERS: ALWAYS THE ORIGINAL BRAND STYLE (owner, 20 Nov 2026, final)
Reference covers: `work/thumbs/brand/day0X.png` (e.g. day04 arm levels, day06 WHY IT HURTS, day07_t LOW TESTOSTERONE?).
- ONE flat background: brand dark red `#7A1A1A` OR teal `#0F8B85` (optionally a soft glow of the other colour behind H). No split diagonal, no scenes.
- H big in the frame (chest-up or full body), exact semi-realistic H, one simple pose that shows the topic.
- At most ONE simple supporting graphic: a circle inset zoom (e.g. tendon), a battery, a row of icons/numbers. No absurd gags.
- 1-3 huge white extra-bold italic words with a dark outline at the top (keep them below the top 10% so nothing is cut).
- If a brand cover already exists for that day, use it as is.

## SHORTS COVER: APPROVED FORMULA (owner, 23 Nov 2026, latest, overrides older Shorts rules)
Approved: `work/short10/thumb/cw_a.png` (push-up 10 vs 40). Captain-Workout split style in brand colours:
- Top half dark red `#7A1A1A`, bottom half teal `#0F8B85`, split by a TORN diagonal paper edge.
- Top = the bad/low version of H (collapsed, struggling), bottom = the good/high version (strong, confident). H big, cropped close.
- Only white label boxes with a thick black outline and a big black number/1-2 words ("10", "40"). No title.
- Must be understood in one second without reading. Everything inside the middle 60% of the height (Shorts safe zone).
- Rejected for Shorts: cream backgrounds, heart/metaphor gags the owner could not read at a glance, handwritten-notes covers.

## LONG THUMBNAILS: TEAL + NO TEXT (owner, 23 Nov 2026, latest, overrides the cream rule)
- Background: plain flat brand TEAL `#0F8B85` (the two teal thumbnails, STUCK AT 20 and ONE FINGER, performed best).
- NO TEXT (or at most one number). The poses must tell the whole story: very detailed, exaggerated, readable poses and props,
  usually a side-by-side before/after or wrong/right, so a viewer understands the video without reading anything.
- H exactly the reference character, big and close. Dark red `#7A1A1A` / green glow only as accents (glowing muscles, X / tick shapes, arrows).

## SHORTS COVERS: UPDATE (owner, 26 Nov 2026)
- The plain torn-split covers stopped working. Fantasy covers were rejected too: glow, aura, lightning, ropes and speed lines.
- The cover is the SECOND TITLE. One glance must show what the video is about, e.g. the actual move: sit on the floor -> stand up, hands off the floor.
- Use realistic, natural proportions. Never a squashed or distorted head.
- Flat red #7A1A1A or teal #0F8B85 background.
- Big white outlined text that states the question or challenge.
- Examples: `work/short11/thumb/st_f`..`st_i` (`jobs3.tsv`).

## CHANNEL THUMBNAIL REVIEW (owner screenshots, 27 Nov 2026)
- SHORTS: the old style did best (most 1K-1.9K).
  - White/cream background.
  - Big 3-4 word problem headline in colourful 3D text (red/blue/green), e.g. "Small Arms? It's Your Forearms", "STOP These 5 Push Up Mistakes!".
  - H shows the actual exercise.
  - Red X vs green check.
- SHORTS: the flat red/teal covers were mixed (28-1.3K).
  - The winners among them were level/number tests: "10 vs 40", "1 2 3 4 5 arms".
  - Topic decides more than style.
- LONG: all thumbnails are teal.
  - Best was "ONE FINGER?! 60 KG" (709): a human contrast (H vs lean Kabir), a curiosity gap, and text that does NOT repeat the title.
  - Weakest were the ones that repeat the title ("100 SQUATS A DAY" 18) or are cluttered with props ("FOREARMS?" 80).
- LONG: views also follow length.
  - 3:51-5:19 = 329-709 views; 2:13-2:56 = 18-211.
  - Make long videos 5-8 min.
- Rule from now on:
  - The thumbnail text adds curiosity and never copies the title.
  - One clear contrast or one clear problem.
  - The real exercise is visible.
  - Shorts go back to the white-background problem/fix style, the brand colours stay as accents.
  - Test it next to the old 1K+ covers.

## THUMBNAIL DECIDES THE VIEWS (owner, 2 Dec 2026)
Results:
- Plank short ("USELESS PLANK?", ~2K views, best of the new shorts).
- Reps short ("HOW MANY REPS?", under 500).
Why the plank cover won:
1. ONE famous exercise, drawn BIG, in the exact pose people do at home. The viewer recognises himself in one glance.
2. The SAME exercise shown wrong (red half) vs right (green half). The mistake is visible in the body shape: hips sagging.
3. A 2-word verdict that stings: "USELESS PLANK?". Plus 2 label boxes that contrast numbers people know ("2 MIN" vs "10 SEC").
Why the reps cover lost:
- An abstract idea ("how many reps"), so there is no visible mistake.
- Small figures, and props (tiny pink dumbbells) instead of a body-shape error.
Rule for every cover:
- Before writing the prompt, answer: "Which common exercise or body part, and what visible mistake?"
- If there is no visible mistake, change the angle until there is one (e.g. "Your curls are too fast", not "how many reps").
- Make 2-3 variants and pick the one with the clearest wrong-vs-right body shape.

## SHORTS COVER, PRO VERSION (owner, 4 Dec 2026: "this type works, make it more professional")
Keep the formula:
- Red top / teal bottom torn split.
- The same exercise wrong vs right, with the visible mistake glowing red.
- Two white label boxes with a red X and a green check.
- A 2-3 word question on the tear.

Refine it:
- Same H scale and the same camera angle in both halves, H large (about 70% of each half's width), centred.
- Clean studio lighting, one soft drop shadow under H and under the label boxes.
- No stray props, no double chairs. The floor is a subtle line.
- Label boxes the same size, aligned on one vertical line, with thin black outlines and a bold sans font.
- Headline: one line, the same width as the image minus margins. White with a thick black outline and a slight 3D shadow.
- Generate 2 variants, then pick the one where the mistake reads in under 1 second.

## SHORTS COVER = COMPOSED BY CODE (owner, 4 Dec 2026: H was too small in Codex layouts)
1. Codex makes two cut-out poses on white from ONE base: the wrong pose (mistake glowing red) and the right pose (target muscle red). Use a clear side view.
2. Cut both out with `tools/cutout_white.py` (NOCROP=1).
3. Run `tools/split_cover.py wrong_c.png right_c.png "WRONG WORD" "RIGHT WORD" "HEADLINE?" out.png --labtop=l:300 --labbot=r:1130`. Move the label boxes (l/c/r : y) so they do not cover a face.
4. Check that H is big and has the same scale in both halves, and that no label covers a face.

## SHORTS COVER DEFAULT METHOD (owner, 4 Dec 2026, after 3 rejected tries)
1. Make the two side-view pose images from one base. WRONG pose: the mistake glows red. RIGHT pose: the target muscle glows red.
2. Run ONE Codex job with refs `short14/thumb/pt_b.png` (the winning plank cover = template), wrong.png and right.png. Prompt: "Edit the FIRST image and keep its EXACT layout, colours, torn edge, label boxes, font, sizes and positions. Replace the two plank figures with <exercise> figures, the SECOND image for the top, the THIRD for the bottom. Each figure as BIG as the plank figures, filling almost the full width of its half, same scale in both halves."
3. Labels say the stake, not jargon. Examples: "BACK PAIN" vs "BIG LEGS", "2 MIN" vs "10 SEC". The headline is "<EXERCISE> WRONG?" or "USELESS <EXERCISE>?".
4. Make 2 variants (label wording) and send both.
Note: this replaces the "composed by code" note above, which is now a fallback only.

## SHORTS COVER SCORECARD (owner screenshots, 6 Dec 2026)
| Cover | Views |
|---|---|
| USELESS PLANK? 2 MIN vs 10 SEC | 2.3K |
| 2 HOURS vs 40 MIN (lazy muscle) | 1.5K |
| 10 vs 40 push-ups | 1.4K |
| Sweat (H flexing + arrow + handwritten line) | 1.4K |
| NECK HURTS? | 1.4K |
| SHOULDER PAIN? | 1.4K |
| Arm level 1-5 | 1.3K |
| YOUR AGE? | 1.3K |
| WRONG MUSCLE? | 1.2K |
| USELESS CLIMBERS? | 1.2K |
| HOW MANY REPS? | 1.1K |
| USELESS LUNGES? | 1K |
| Calves close-up | 1K |
| Biceps anatomy chart | 391 |
| STAND UP NO HANDS (one figure, no X/check) | 239 |
| SIT/WALK | 209 |
| 5 HABITS TESTOSTERONE (icons) | 32 |

Rules from this:
1. ALWAYS a contrast: wrong vs right, or number vs number. One lonely figure flops (239).
2. NUMBERS beat words in the label boxes. The top 3 all use numbers (2 MIN/10 SEC, 2 HOURS/40 MIN, 10/40). Put a number on the wrong side and on the right side whenever the script allows it (time, reps, seconds, degrees, "100 vs 20").
3. Show the whole exercise, H recognisable. Leg-only close-ups (calf) and anatomy charts do worse.
4. Never icons, lifestyle or hormone topics (32 views).
5. The headline is a pain or a verdict the viewer feels ("USELESS PLANK?", "NECK HURTS?"), max 2-3 words.

## OWNER STYLE 7 Dec 2026: "ONE RED MUSCLE" close-up (owner: "i want thumbnail like this", ref 1.2M-view Short "3 Gym Mistakes Killing Your Gains")
- FINAL (owner 7 Dec, after 2 rejects): plain pure WHITE background + H as a PROFESSIONAL clean 2D VECTOR illustration (premium motion-graphics look: smooth flat colours, soft subtle gradients, crisp uniform outlines, accurate simplified anatomy). Owner: "2d main hi, na cartoon jaise na realistic". Prompt: short20/thumb/j4.tsv (v4_*).
- Rejected: semi-realistic 3D-shaded version (r3_*, too realistic); cheap flat cel-shaded version on grey (nw_*).
- (first try, rejected: plain flat grey-blue background #C5CED6 + flat cel shading.) Big tight CLOSE-UP of H (head + chest + one arm, cropped at the stomach).
- ONLY ONE muscle painted bright glowing orange-red with fibre lines (the muscle the video is about, or the wrong muscle doing the work).
- No headline, no labels, no arrows, no text. Reference image: work/short20/thumb/ref_style.png. Prompt template: work/short20/thumb/j2.tsv. First used: short20 (owner picked v4_a = biceps flex).

## OWNER PICK 19 Dec 2026: "teal hero + prop" cover (short25 v3, v4_a) - "aise hi thumbnail chahiye"
- Plain flat brand TEAL #0F8B85 background. H BIG in the centre doing the key move (full body, correct form), one big soft white prop behind him that tells the idea (e.g. a giant stopwatch "20").
- Top: huge white extra-bold italic question with a thin dark outline ("CAN YOU DO 20 SEC?"). Bottom: dark red #7A1A1A label box with white text ("MOST FAIL IN 5").
- SAFE MARGINS (owner): leave an EMPTY band at the TOP (~9% of the height) and the BOTTOM (~11%); nothing may touch or be cut by an edge. Put this sentence in every prompt.
- Check the face: if the move needs closed eyes, zoom in and confirm. Prompt: work/short25/thumb/j4.tsv.

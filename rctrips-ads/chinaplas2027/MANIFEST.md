# Production manifest: RCTrips_CHINAPLAS2027_English_VideoAd.mp4 (50.4 s, 1080x1920, 30 fps, English)
Colour logic: worries = royal blue, CHINAPLAS = orange / amber / teal with circles and capsules (inspired by the fair's palette, no official logo or artwork), RC Trips = red (logo red, red carpet).

| Time | Scene | Picture (gen/) | On-screen text |
|---|---|---|---|
| 0.0-2.2 | Mould closes, opens on the fair | jaws, hero, pour | CHINAPLAS 2027 |
| 2.2-3.5 | Whose job is it? | eyes | BUT WHO'S GOING TO ARRANGE |
| 3.5-6.9 | Four worries, four posters | clouds, under, stamp, page, facade, street, coachf | FLIGHTS? VISA? HOTEL? TRANSFERS? |
| 6.9-8.2 | The knot, pulled into a red carpet | up, under, coachf, stamp | the four questions |
| 8.2-9.7 | Into the fair | hall, back | YOU'RE GOING TO CHINA |
| 9.7-14.7 | Purpose of the trip | arm, hero, meet, shake, robot, pour, mould, walk | NEW MACHINERY / GLOBAL SUPPLIERS / BUSINESS OPPORTUNITIES |
| 14.7-16.5 | Brand | original logo | RC TRIPS |
| 16.5-23.2 | The same four, solved | airport, plane, passport, facade, room, road, coach | RETURN FLIGHTS / VISA ARRANGEMENTS / 4-STAR HOTEL / LUXURY AC COACH |
| 23.2-29.2 | Indian dinner | return, thalitop, thali, buffet, dinner | AFTER A BUSY DAY / DAILY INDIAN DINNER / IN THE COMFORT OF YOUR HOTEL |
| 29.2-31.0 | Support | lobby, team | DEDICATED TOUR MANAGER |
| 31.0-35.7 | Less managing, more business | extrude, exam | LESS TIME MANAGING YOUR TRIP / MORE TIME / FOCUS ON YOUR BUSINESS |
| 35.7-41.0 | Exhibition reveal | skyline (Shenzhen, China Resources Tower) | CHINAPLAS 2027 / SHENZHEN, CHINA / 13-16 APRIL 2027 / SHENZHEN WORLD EXHIBITION & CONVENTION CENTER |
| 41.0-44.4 | Emotional line | stride, clouds, plane, coach | YOU FOCUS ON THE FAIR. / WE TAKE CARE OF THE JOURNEY. |
| 44.4-50.4 | End screen (6 s) | original logo | CHINAPLAS 2027, dates, GET YOUR EXCLUSIVE TOUR PACKAGE, ENQUIRE NOW, phone, web, e-mail |

- Voice: Gemini TTS "Iapetus", `public/audio/vo_iapetus.wav`, script `script/vo.txt` (approved, unchanged). Music and effects: synthesized in `scripts/audio.py`, no third-party samples (`music_full.wav`, `sfx_full.wav`).
- All people and exhibition pictures are generated: "Illustrative visuals" is shown. No real delegation photos were available. No prices, discounts or visa guarantee.
- New version: words, city, phone and highlights in `src/config.ts`; a new language needs `script/vo.txt`, `script/subtitles.txt`, a new voice and word times in `src/words.json`.

# Audio usage inventory (2 Jan 2027)
Files: `AUDIO_ASSETS.csv` = every music and sound file with source, licence, date, clearance. `MUSIC_IN_VIDEOS.csv` = which track is really inside each finished file.
Method: `tools/audio_find.py` compares the sound of the track with the sound of each video (score above 12 = clear match, everything else was below 10). File names were not trusted. No video was changed or deleted.

## Track 1: "Hyper", Lillian Thorn
- Identification: artist and title come from the file name; the original length stored in the file (159.1 s = 2:39) equals the commercial single.
- Release: single, 30 November 2024, through AvidPlay, 2:39, genre Pop: https://www.shazam.com/en-us/song/1783006720/hyper ; https://open.spotify.com/intl-es/track/5JjQxFYRPkoNobqNHXxXQ4
- The file has Apple / iTunes type tags. It looks like a normal commercial release, not a stock-music licence. No licence, receipt or permission is on file. STATUS: NOT CLEARED, do not use.
- Exact place it was downloaded from: NOT KNOWN. HANDOFF.md (1 Nov 2026) only says that the owner supplies the new track.
- Found in 117 finished files (with demos and versions). Upload files and long videos: day02, day03, day04, day04_v3, day05, day05_v3, day06, day06_v3, day07, day07_v3, day08, day08_v3, long01, long02_demo, long03_demo, long04, long05, long06, long07, long08, long09, long10, long11, long12, long13, long13_demo, long14, long14v2, long_wrist_test, short10, short11, short12, short13, short14, short15, short16, short17, short18, short19, short20, short21, short22, short23, short24, short25, short25v2, short25v3, short26, short27, short28, short29, short29v3, short29v3_clean, short29v3_wpill, short30, short31, short32, short34, short35, short36, short37, short38, short39.

## Track 2: "Above Planets" (older default)
- Artist (found 2 Jan 2027): Patrick Patrikios, listed elsewhere as a YouTube Audio Library track. Licence still to be confirmed in Studio. STATUS: NOT CLEARED.
- Found in 43 finished files: abspain, abspain2, armsmall, backglutes, backglutes2, backglutes3, backglutes4, belly, belly1, belly1n, belly3, belly4, belly5, belly6, day09, day10, day11, day12, day13, day14, day18, day2, day20, day21, day23, day2b, day3, day3b, day3c, day3d, deadhang30, forearms, forearms2, forearms3, neckpain, posture, posture2, pushdemo, pushup3, pushup5, situpback, skinnyfat, smallarms. (`neckpain-music` contains both tracks; listed under the stronger one.)

## Claims check in YouTube Studio
| Recorded | Checked by | Where | Result |
|---|---|---|---|
| 2 Jan 2027 | channel owner (own statement; no screenshot on file) | Studio, filter "Claims", sections Shorts and Videos | no matching videos in either section |

What it means: no active claim was shown on that day. It is NOT a licence. YouTube says claims can also arrive later on existing videos (support.google.com/youtube/answer/6013276). "Hyper" stays NOT CLEARED. Repeat the check about once a month and add a row.

## Rights investigation log
- 2 Jan 2027, "Hyper": label / distributor on the release is AvidPlay (artist distribution service). No official artist site and no licensing contact found by web search. Next step: ask the artist or AvidPlay in writing, or find the original purchase / download receipt. OPEN.
- 2 Jan 2027, "Above Planets": artist is Patrick Patrikios; several YouTube uploads and directory.audio list it as a YouTube Audio Library track (added 25 Oct 2019). Our file carries the tag "encoder=Google" and is 144.1 s long. That fits, but is not proof. Listings disagree about attribution. Next step: owner opens Studio > Audio Library, searches "Above Planets" and records licence type and length (should be 2:24). NOT CLEARED until then.
- Reel Engine sound effects (26 files): no source found yet. OPEN; replaced in new videos.

## Kinds of files
The column `kind` separates upload versions, duplicate renders, demos or tests, and early versions. The column `published?` says YES only when Studio numbers are in our log; everything else is NOT CONFIRMED and waits for the owner.

## Not known from here (owner can see it in YouTube Studio)
- Which of these files were published, and under which title. Studio > Content > column Restrictions shows copyright claims.
- long15 is not in `final/`, so its sound could not be tested.

## Rules for new videos
1. Run `python3 tools/audio_gate.py shortNN` before every mix and export. It stops when a sound or track is not cleared.
2. Music: choose from `music/library/` by the director's mood. Not the same track in two consecutive videos. New music only when nothing fits.
3. Sounds: `sfx/es/*`, `sfx/car_door.wav`, own synthesized ones. Replace: whoosh_* -> es_whoosh / es_whoosh2, swish -> es_swish, click_soft -> es_click, pop -> es_pop, slap -> es_thud, chime -> es_chime, ding -> es_ding, counter -> es_counter, riser -> es_rise.
4. YouTube Audio Library tracks: the owner downloads them in Studio (we have no login). Send the file with its name, artist and licence type; a new row goes into AUDIO_ASSETS.csv before use.
5. The library tracks were written as code by an AI assistant. Record that, and do not call them human-composed. Own work does not mean a guarantee against Content ID claims.

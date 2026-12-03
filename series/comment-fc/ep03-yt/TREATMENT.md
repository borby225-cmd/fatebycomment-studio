# Comment FC, Episode 3, YouTube version

Same episode as `../ep03` (the Instagram version), with a YouTube-specific cold open (owner, 2026-12-03): on YouTube nobody commented a vote; viewers voted by liking our "B = RIGHT FOOT (0 GOALS EVER)" comment (4 likes). So this version drops the @davidbr0wn51 segment (he commented on Instagram) and opens on our YouTube comment card (tag YT, 4 likes) and the YOU CHOSE: RIGHT FOOT stamp.

New opening lines: "Never scored. Sixteen years." / "You picked it anyway." / "Leo's right foot." (hook "Never scored, 16 years. You picked it anyway." scored 84.4). From "Their keeper studied 31 left-footed goals." on, identical to the Instagram version (same voice files, same scenes).

## Logic check (YouTube-specific parts)
| check | result |
|---|---|
| platform credited | YT tag, YouTube handle @fatebycomment-1, YouTube like count (4, owner-reported) |
| no Instagram material | no David card, no IG tag, no "Sorry, David" in voice, subtitles, score or description |
| cover frame | FIXED: the scene-cut dim no longer fires at 0 s |
| everything else | as in ../ep03/TREATMENT.md (passed) |

## Arms rebuilt (owner feedback, 2026-12-03)
The shove used two flat rectangles. Replaced with articulated arms (shoulder, elbow, hand; two-bone IK so the hands land exactly on the target) drawn over arm-less body sprites, so no character has extra arms.
| check | result |
|---|---|
| the shove | side view, facing each other: Kessler walks in (arms swinging), plants, leans back with elbows back, thrusts both arms; the hands land on Leo's chest (IK target), impact star; Leo knocked back 22 px with a stumble and flailing arms; Kessler's arms follow through and drop |
| the referee | runs in from the right in side view with swinging arms |
| the red card | the referee draws it from his pocket and holds it up above his own head; it is always in his hand (was floating over Kessler with the hand short of it) |
| the celebration | Leo's arms raised and waving from the shoulders (were blocks over a body that still had its arms down) |

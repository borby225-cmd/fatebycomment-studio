# Comment FC, Episode 1: "Money or minutes?": treatment

Style: 16-bit Pixel RPG (lemo-opuscar `pixel-rpg`), adapted to a vertical 9:16 reel: a 180×320 framebuffer scaled ×6 to 1080×1920.
Sports Telestrator was the first pick but it is built on real broadcast footage; this series is fictional, so it moved to a style that draws everything.
The script is the owner's approved one (`../ep01-script.md`); it is not rewritten here.

## Three structures
1. **A career as a save file**: the episode is one save slot being filled in, ending on the slot's first unanswered prompt. Neat, but static.
2. **A game run from PRESS START**: hook, character status screen, two "quests" (the clubs), an encounter, and a choice menu the viewer has to answer. Each beat of the script lands on one game system.
3. **A turn-based duel between the clubs**: Harbour City vs Northgate as two parties taking turns. Strong for episode 1's choice but it buries Leo, and the series is about Leo.

**Chosen: 2.** Every line of the script has a native game screen (status screen for "left foot only", item fanfare for the wage, encounter swirl for "against Harbour City", a menu for the decision), and the series ends every episode on that same menu, so it becomes the show's signature.

## Logline and arc
A sixteen-year-old who has never chosen anything is offered money or minutes, and hands the choice to you.
Setup: the stakes (a CAREER bar) and who Leo is. Turn: two clubs, and the twist that the poor club's debut is against the rich one. Ending: an open menu, cursor waiting.

## Benchmark
Learn: game UI as narration, palette as feeling, one protected colour as a thread. Don't learn: any existing game's frames, fonts, melodies; no parody.

## Protected colour
Leo's **gold left boot**. It never dims or changes with the palette, and in later episodes it is the series' thread.

## Shot list (times from timeline.json)
| # | time | framing | what | why |
|---|---|---|---|---|
| 1 | 0.0–5.4 | full, locked, night pitch | Leo under a floodlight; a CAREER bar flashes and drains, the screen shakes on frame 1; a hand cursor drops onto Leo on "your comment decides" | motion and stakes in the first frame; the cursor makes the viewer the player |
| 2 | 5.4–10.1 | locked, UI on two thirds | status screen: portrait, LEFT FOOT 5 stars in gold, RIGHT FOOT 1 star, then its item description "USE: STANDING ON" | the joke delivered as game UI |
| 3a | 10.1–13.0 | side-scroll, school pitch | Leo scores; a GOALS counter rolls to 31 | watch it happen first |
| 3b | 13.0–15.7 | wide, school front | a tiny school with a sign PUPILS: 140 | the deflating number gets its own frame |
| 4 | 15.7–18.2 | medium, bedroom at dawn | palette steps from night to morning; two phones ring | morning by palette, not by alpha |
| 5a | 18.2–21.4 | tilt up, huge gold stadium | HARBOUR CITY; item fanfare: £40,000 / WEEK | money as an item-get |
| 5b | 21.4–24.9 | medium, bench | Leo on the under-21s bench; calendar pages flip, cobweb grows | "possibly forever" as time passing |
| 6a | 24.9–30.5 | wide, small rainy ground + league table | NORTHGATE ROVERS, bottom of a table; then the offer window £900 / WEEK + DEBUT: SAT | poverty by palette (rain, fewer colours) |
| 6b | 30.5–32.3 | battle side view | encounter swirl into a battle: tiny Northgate vs giant Harbour City | the twist as an encounter |
| 7a | 32.3–36.7 | medium, kitchen | Mum's portrait dialog: WHAT DO YOU ACTUALLY WANT? | the sensible question |
| 7b | 36.7–38.7 | insert, phone screen | the comments open | the handoff to the viewer |
| 8 | 38.7–end | locked menu | MONEY / MINUTES menu, hand cursor bobbing between, stopping when Leo hesitates; COMMENT A OR B | the series' end card; the last line loops into the hook |

## Score and sound
Original chiptune, 132 BPM: pulse lead, triangle bass, noise drums, echo. Hook: two tense bars on one note. Status: bouncy. Harbour City: major fanfare. Northgate: same motif in minor, thinner. Battle: double-time. Kitchen: bass only. Menu: a loop left on the dominant, unresolved.
Foley: cursor blips, text blips, phone ring, coin/item jingle, encounter swirl, shake thump, palette step ticks. Music ducks ~8 dB under the voice. Voice: Kokoro `bm_george`, deadpan.

## Type and subtitles
The dialog box is the subtitle, drawn in the framebuffer inside the reel safe zone (output y 230–1440, right 230 px clear): an original 5×7 pixel font in capitals, typing with the voice. Cards (6 words max) sit in a thin system window near the top of the safe zone.

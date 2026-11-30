# Research: Instagram pass (2026-11-30)

Method: /ig-viral, read by hand in a browser signed in as @fatebycomment. Companion to the YouTube-only pass in `2026-11-30-comment-driven-mc.md`.
Sample: 43 reels across 4 accounts (owner-approved list). Raw data with links: `captured-ig-2026-11-30.tsv`.
Outlier = views / that account's median over its 12 most recent reels (7 for @trz_ftb_2).
Hook = caption opening, not the spoken line (no transcripts). Formulas were matched against `ig-reel/hooks.json` with a PowerShell port of `swipe.py`, because Python isn't installed on this machine. Hook scores were skipped.

**Confidence: low.** That's 4 accounts against the skill's minimum of 6. Also, 5 of the 6 outliers are pinned reels, which are older (more time to collect views) and hand-picked by the creator. Treat everything below as leads to test, not findings.

## Accounts
| account | followers | median views | role |
|---|---|---|---|
| @trz_ftb | 238K | 65,650 | direct, outsized (choice-driven animated horror) |
| @trz_ftb_2 | 16.4K | 612,000 | direct (its second account, 7 reels) |
| @oneyearinside | 12.6K | 2,366 | direct (animated survival series) |
| @whatifbagel | 63K | 374,000 | adjacent (absurd sports). Formula only: style-reference rule in CLAUDE.md |

Instagram search found almost nothing else in this niche: every other "comment decides", "your call" or "sports what if" account had under 100 followers. Our account (@fatebycomment) has 0, so the skill's "within 10x of your size" rule can't be met yet.

## Outliers at 3x and above (6 of 43)
| x | views | account | hook | pinned |
|---|---|---|---|---|
| 1268 | 3,000,000 | @oneyearinside | Trapped in Walmart after closing for 1 year. Part 1, full story 2/9. | yes |
| 119 | 282,000 | @oneyearinside | Trapped in Walmart after closing for 1 year. Part 1, full story 1/9. | yes |
| 12.6 | 4,700,000 | @whatifbagel | Manchester United are ONE win away from five straight. Standing in their way: 10 blind footballers. | yes |
| 9.9 | 3,700,000 | @whatifbagel | In 2007, Tom Brady threw 50 touchdowns ... | yes |
| 5.2 | 3,200,000 | @trz_ftb_2 | School Bus. Everyone fell asleep... Would you jump out? Part 1 | no |
| 4.8 | 1,800,000 | @whatifbagel | Drake Maye finally faces a legitimate NFL defense. 11 folding chairs. | yes |

## 1. What over-indexes
The classifier named none of them: all 43 hooks are outside the 26 formulas, so formula counts say nothing. Read by hand, the patterns are:

- **Part 1 carries the series.** Every series in the sample decays after its first part:
  - School Bus: 3.2M, 1.1M, 606K, 835K, 612K, 356K.
  - Lockdown Ch.2: Part 1 124K, Part 2 20K.
  - Walmart: Part 1 is the 3M reel.

  A "fate by comment" series lives or dies on episode 1. Later parts mostly feed on people who arrive from Part 1.
- **The wording of the comment ask made no visible difference.** Two styles in the sample:
  - @trz_ftb_2: "Comment what you would do. The top answer decides Part N" under an open "Would you ...?" question. 1,730 / 607 / 441 / 328 / 292 comments, but that's about 1 comment per 1,810 to 2,080 views.
  - @oneyearinside: "Would you X or Y?" plus a numbered "1. / 2." list. Only 0 to 5 comments per reel, but at about 1 per 590 to 2,430 views, which is the same or better.

  The difference in raw comment counts is reach, not wording. Nothing here says one style of ask beats the other.
- **@whatifbagel: statement setups beat "Could X ...?" questions.**
  - Statement hooks (a real fact or stat, then the absurd opponent as a short second beat): median 4.8x, 5 reels.
  - "Could [player/team] [absurd]?" hooks: median 0.4x, 7 reels.
  - Caveat: 3 of the 5 statement reels are pinned. Without them it's 2 reels (1.2x, 0.7x) against 7, still ahead but tiny.
  - This matters because `channel/voice.md` makes the yes/no "Could ...?" question our default hook.
- Their two sponsored reels (Splash Sports ad copy) are both near the bottom (0.3x, 0.1x).

## 2. Top third vs bottom third, structurally
- Hook length: no difference (median 13.5 words top, 14 bottom).
- Top third: series openers (Part 1) and setups that state a real situation before the twist.
- Bottom third: later series parts, sponsored posts, and puns or premises that need a second read (texting their ex, Godzilla vs Ohtani).
- @trz_ftb's first-person "My bully..." / "My school says..." mysteries all sit at 0.6 to 1.1x. That's the account's normal day.

## 3. Unclassified (43 of 43)
Two shapes repeat and aren't in `hooks.json`. Worth adding:
- **Binary Cliffhanger** (also found in the YouTube pass): `[Series]. [what you just did]... Would you [next move]? Part N`, then "top answer decides Part N+1".
- **Absurd Matchup Setup**: `[real fact or stat about the team]. [Standing in their way / finally faces]: [absurd opponent].` The opponent is the punchline and gets its own short beat.

## Gaps (same as the YouTube pass, now confirmed on Instagram)
- Nobody on Instagram runs a comment-driven *sports* story with one recurring character. The comment-vote format is all horror, survival or school mystery.
- The sports-hypothetical format (@whatifbagel) has no audience vote at all: every reel ends on a fixed outcome.

## Your version (hook lines for the owner to approve, not production)
Bracketed stats must be real and current before use. None of these reuse a @whatifbagel premise.
1. **Binary Cliffhanger, Comment FC:** "Comment FC. Part 1. Eighteen years old, one contract on the table. Money or minutes? Top comment decides Part 2."
2. **Absurd Matchup Setup, statement first:** "[Club] have [real stat, e.g. won N of their last M]. Next up: [absurd opponent]." Test it against our default "Could [club] beat [absurd opponent]?" on the same premise.
3. **Part 1 first:** every arc's opener gets the strongest premise and the most production time, because later parts mostly feed on Part 1's audience. The wording of the comment ask is a free choice; nothing in this sample favours one style.

## Next
- Get to 6+ accounts before believing any of this. The fastest source is the owner's own Instagram Saved collection.
- Re-check after Comment FC ep01 goes out (with the owner's approval): compare its comment rate with the 1 per 600 to 2,400 views above.

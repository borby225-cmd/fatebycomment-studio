# Progress

Last updated: 2026-11-30.

## Status in one paragraph
Comment FC episode 1 ("Money or minutes?") is published on YouTube and Instagram. The audience vote closes 2026-12-01 11:09 UTC. A scheduled task fires at 11:15 UTC that day to count the vote, credit the top commenter, and produce episode 2 (uploaded PRIVATE for the owner's review). TikTok is not connected yet.

## Accounts and IDs (no secrets here)
| What | ID / handle |
|---|---|
| YouTube channel | Fate By Comment, @fatebycomment-1, channel `UCnk1Mrm8yXU2XXWzD-VFU3A` |
| Instagram | @fatebycomment (Business/Creator), ig_user_id `29359057127093881` |
| GitHub repo | `borby225-cmd/fatebycomment-studio` (default branch `main`) |
| TikTok | not connected (see Open problems) |
| Connections | Composio: YouTube, Instagram, GitHub (all active as of 2026-11-30) |
| Owner's computer | "Fuji" (Windows), Claude desktop app, Remote Control on, folder `C:\Users\Administrator\Documents\fatebycomment`. It is not offered to cloud sessions; a session started on Fuji did the Instagram research. |

## Episodes
| Ep | Title | Status | YouTube | Instagram |
|---|---|---|---|---|
| 1 | Money or minutes? | PUBLISHED 2026-11-30 (owner approved) | [hZaV6YdIjC8](https://www.youtube.com/watch?v=hZaV6YdIjC8) public | [DgXQwr2tvt1](https://www.instagram.com/reel/DgXQwr2tvt1/), media id `17884542828632193`, posted 11:09 UTC |
| 2 | (from the vote) | scheduled: production starts 2026-12-01 11:15 UTC | - | - |

Votes seen so far on ep 1 (checked 2026-11-30 ~11:50 UTC): Instagram "Minutes!!!" by @berintan_tudor_14, 3 likes. YouTube: only the channel's own A/B explainer comments (excluded).

## Scheduled tasks
- `trig_014iqitugpeJhqAxirtXb7Fv`, once at **2026-12-01 11:15 UTC**, fires into the original session: count the ep 1 vote on both platforms, record it in `STORY.md`, produce ep 2 per `WORKFLOW.md`, upload PRIVATE, draft Instagram, retry the test-video delete, report to the owner.

## Done
- 2026-11-30: repo set up (skills, bootstrap, voice profile from 3 reference reels); Composio connections; upload and delivery route verified end to end.
- 2026-11-30: niche research on YouTube (354 Shorts, 14 channels) and Instagram (43 reels, 4 accounts, done from a session on Fuji). See `research/`.
- 2026-11-30: series chosen (Comment FC), ep 1 scripted, approved, rendered (16-bit Pixel RPG, 9:16, 44.9 s), approved, published on both platforms.
- 2026-11-30: vote counting verified (both platforms return comments with like counts and handles).

## Next
1. 2026-12-01 11:15 UTC: scheduled vote count + ep 2 production (see above). Send the owner the tally, script, private link and file.
2. After the owner approves ep 2: publish on YouTube + Instagram, post the A/B explainer comments, A/B key in description/caption, remind the owner to pin.
3. After ep 2 is out: compare ep 1's comment rate with the research benchmark (about 1 comment per 600-2,400 views).
4. Grow the Instagram research sample to 6+ accounts (owner's Saved collection is the fastest source).

## Open problems
- **YouTube quota:** the Composio-managed YouTube app shares a daily quota. Deleting the private test video `sbSqSFTQiSM` failed twice with `quotaExceeded`; uploads could fail the same way. Fix: the owner creates their own Google Cloud project (YouTube Data API v3 + OAuth client) and enters it as a custom auth config in Composio. Pending the owner.
- **Old test video** `sbSqSFTQiSM` (private, 3 s) still on the channel. Retry the delete.
- **TikTok:** Composio has no managed TikTok auth; the owner's own TikTok developer app lacks the scopes. Needs the Content Posting API product with Direct Post, scopes `video.upload`, `video.publish`, `user.info.basic`. Unaudited apps can only post privately. Until then, deliver a TikTok-ready file for manual upload.
- **Pinning comments:** neither API supports it. The owner can't pin yet (account verification). Workaround in `WORKFLOW.md`.
- **Cloud-machine limits:** YouTube full video pages bot-check this machine (titles and view counts via `yt-dlp --flat-playlist` still work); instagram.com is not reachable from here.

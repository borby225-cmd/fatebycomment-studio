# Fate By Comment: channel notes

## Standing rules (from the owner)
- The three @whatifbagel reels in voice.md are a STYLE REFERENCE ONLY. Never reuse their premises, scenarios, jokes, lines or captions. Borrow format and tone only.
- Every content cycle starts with /ig-viral research.
- Nothing goes public without the owner's approval (until they say otherwise).
- Video plans will come from the owner; don't start producing content before that.

## Accounts (connected via Composio, 2026-11-30)
- YouTube: Fate By Comment (@fatebycomment-1), channel UCnk1Mrm8yXU2XXWzD-VFU3A
- Instagram: @fatebycomment, ig_user_id 29359057127093881 (two-step: create container, then publish)
- TikTok: not connected (Composio needs your own TikTok developer app)

## Pipeline status
- Upload path verified: private YouTube test video sbSqSFTQiSM; Instagram container 18136873855819318 created, NOT published.
- lemo-opuscar library at ~/lemo-opuscar, core + voice packages installed.
- ffmpeg 7 installed by scripts/bootstrap.sh (static build); lemo-opuscar ready.
- Delivery route verified: render -> commit to renders/ on branch `studio` -> push -> Composio sandbox fetches the blob via GitHub API
  (proxy_execute GET /repos/borby225-cmd/fatebycomment-studio/git/blobs/<sha>, base64, up to 100MB) -> upload_local_file -> s3key
  -> YOUTUBE_MULTIPART_UPLOAD_VIDEO / INSTAGRAM_POST_IG_USER_MEDIA. Checksums matched end to end.
- TikTok: blocked on TikTok developer app scopes (needs Content Posting API: video.upload, video.publish). Until then, deliver a TikTok-ready file for manual upload.

## Episodes
- Comment FC ep01 "Money or minutes?": rendered 2026-11-30 (series/comment-fc/ep01, renders/comment-fc-ep01.mp4).
  PUBLISHED 2026-11-30 with owner approval.
  YouTube: https://www.youtube.com/watch?v=hZaV6YdIjC8 (public)
  Instagram: https://www.instagram.com/reel/DgXQwr2tvt1/ (media id 17884542828632193), posted 11:09 UTC
  Vote closes 24h after posting: 2026-12-01 11:09 UTC.
- Old test video sbSqSFTQiSM still on the channel (private): delete failed twice on YouTube quota; retry.

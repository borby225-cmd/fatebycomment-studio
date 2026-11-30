# Comment FC: production standard (from ep02 on)

The owner asked for more effort per episode than ep01. Every episode meets all of this before it goes to the owner.

## 1. Vote count (24h after the Instagram post)
- Read top-level comments on BOTH the YouTube video and the Instagram Reel (with like counts).
- A vote is a comment that clearly picks one option (A/B, the option's word, or an obvious synonym). Ignore spam, abuse, bots, the channel's own comments.
- Decision = the single most-liked vote across both platforms. If the top votes on each platform disagree, the one with more likes wins. Exact tie, or no votes at all: **Mum decides** (in-story, and the episode says so).
- Record the tally (both platforms, counts per option, the winning comment, handle, likes, platform) in `canon.md`.
- How (verified 2026-11-30):
  - YouTube: `YOUTUBE_LIST_COMMENT_THREADS2` part=snippet, videoId, order=relevance, maxResults=100, textFormat=plainText; page with nextPageToken. Votes = topLevelComment.snippet.textOriginal, likeCount, authorDisplayName. Exclude authorChannelId UCnk1Mrm8yXU2XXWzD-VFU3A (our channel's own A/B explainer comments).
  - Instagram: `INSTAGRAM_GET_IG_MEDIA_COMMENTS` with fields `id,text,from,like_count,timestamp` (the handle is in `from.username`; plain `username` comes back empty). Page with paging.cursors.after. Exclude from.username == fatebycomment.
- Pinning is not possible through either platform's API. Instead, at publish time post our own explainer comments (`YOUTUBE_POST_COMMENT`, `INSTAGRAM_POST_IG_MEDIA_COMMENTS`): "A = ..." and "B = ...", and put the A/B key in the YouTube description and the Instagram caption.

## 2. Credit the top commenter (cold open, first 3-4 s)
- Like creators who reply to a comment with a video: the episode opens on the winning comment as a reply sticker, but redrawn in our pixel-RPG style (not a screenshot):
  a pixel window with a speech-bubble tail, a small avatar block, `@handle` and the comment text in the pixel font, a pixel heart with the real like count, and a platform tag (YT / IG).
- Animated: window slides in, the text types, the heart pops with a blip, then a "YOU CHOSE: X" stamp lands and the scene starts.
- Use the handle and words exactly as posted (shorten with "..." only if needed to fit). Skip a winner whose handle or text is offensive; take the next one.

## 3. Script
- Continuation of `canon.md`: consequences persist, the choice is never undone. Same voice (`channel/voice.md`).
- Run /ig-reel properly: three hooks, hookscore >= 70, beats.py clean, /ig-human PASS.
- Test the research lead: a statement-first hook (real situation, then the twist) rather than a "Could...?" question (research/2026-11-30-instagram.md).
- End on a new binary choice ("A or B?") and the menu end card; last line loops into the hook.

## 4. Picture: more effort than ep01
- Reuse and extend `ep01/index.html` (same palette, font, Leo with the gold left boot, windows, menu end card). Copy it into the new episode folder; never edit ep01.
- Upgrades required:
  - Real animation, not held poses: Leo walk cycle (4+ frames), kick, celebrate, slump; Mum and new characters get sprites and portraits with at least two expressions.
  - At least one proper match moment: players moving, ball physics, a crowd that reacts, a score bar.
  - Camera: side-scroll with parallax, integer-pixel pushes/tilts, screen shake on impacts.
  - No shot held static longer than ~2.5 s; a visual change on every beat.
  - Weather, light and palette carry mood (night/rain/dawn tables, a palette flood for the big moment).
  - More foley and a score that follows the story beats.
- Review stills and a contact sheet; fix everything in one round before delivering.

## 5. Delivery
- Voice passes asr_check; mux at -14 LUFS; subtitles_en.srt; CREDITS; build.sh; commit to `main` and push.
- Upload to YouTube as PRIVATE and prepare (do not publish) the Instagram Reel caption. Send the owner the file and the private link.
- **Never publish publicly without the owner's explicit approval.**

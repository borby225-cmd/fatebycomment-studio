# Workflow

How every job in this project is done. Verified methods only; if one changes, update it here.

## 0. Setup in a fresh session
`sh scripts/bootstrap.sh` from the repo root. It installs:
- **ffmpeg 7** (static build from johnvansickle.com into `~/opt`, linked in `~/.local/bin`). The library rejects ffmpeg 6.
- **agent-reach** CLI (`uv tool install`), the skill is in `.claude/skills/agent-reach`.
- **lemo-opuscar** library at `~/lemo-opuscar` (`$LIB`) with the core and voice packages (Kokoro TTS, faster-whisper).
- copies `channel/voice.md` to `~/.claude/instagram/voice.md` (read by the ig-* skills).
- **OpenMontage** at `~/openmontage` (pinned commit ba0f204, AGPL-3.0, Python venv at `~/openmontage/.venv`). A full agentic video pipeline (stock-footage montage, Remotion composer, ink-theater mocap puppets, many paid AI providers). Kept outside the repo and NOT added to `.claude/skills` (141 skills with broad triggers, and its own CLAUDE.md that tries to take over the session). Use it by reading `~/openmontage/AGENT_GUIDE.md` for a specific job; its paid providers need keys we don't have, so only the free/local tools work. Never run its publish steps (our approval rule).
- The **animate** skill (cth9191/animate, MIT, commit 7e5eb56) is in `.claude/skills/animate`: procedural canvas animation with a `pixel` style, story/look/storyboard check-ins and measured review (`tools/review.mjs`). Needs Node, Playwright (pre-installed) and ffmpeg. Pieces go in `pieces/<name>/`.

## 1. Research (start of every content cycle): `/ig-viral`
- Rank by **outlier multiple** = views / that account's median. 2x+ is a hit, 5x+ is what we reference.
- **YouTube** (works from the cloud): `~/.local/share/uv/tools/agent-reach/bin/yt-dlp --flat-playlist -J "ytsearch30:<query>"` and `.../channel/<UC id>/shorts` for view counts. Full video pages and auto-captions are bot-checked from this machine, so hooks come from titles.
- **Instagram**: not reachable from the cloud (profiles and video redirect to login). `agent-reach read <reel url>` returns a reel's caption and top comments through the Jina reader (r.jina.ai, a third-party service), but not the video; profiles return the login page. The skill forbids scraping services for research. Do it from a session on the owner's computer (signed in), or from owner screenshots of Reels tabs.
- Write a dated note in `research/`, the raw TSV, and run `python3 .claude/skills/ig-viral/swipe.py <tsv> --out research/swipe-<date>.md`.

## 2. Script: `/ig-reel` then `/ig-human`
- **Stranger-first opening (yt-audit, 2026-12-03):** the first frame shows Leo and this episode's situation with one big readable line stating the premise and the question; the commenter credit appears at ~1.5-4 s as a smaller sticker over the action, never as the opening frame. YouTube titles: premise first, under ~55 characters, episode number last and short ("(Ep 4)"), no " | Comment FC Ep N" suffix.
- For the YouTube cut, also use the yt-* skills: `/yt-shorts` (Shorts framing), `/yt-package` (title + thumbnail pairing), `/yt-seo` (description and tags), `/yt-comment` (comment triage), `/yt-retention` (read the retention export), `/yt-viral` (YouTube research).
- **From the owner's strategy reference (research/2026-12-03-strategy-reel.md):**
  - every episode asks its own question in the hook and pays it off inside the same video (the last vote's outcome), before posing the new choice;
  - check the three E's: entertainment, emotion, and an educational beat where it fits (a real football rule or fact);
  - watch time first: no dead air, the biggest visual payoff in the second half, the end card loops;
  - write three hook/cold-open variants; at 200+ Instagram followers post them as trial reels and share the winner; until then, A/B them across the YouTube and Instagram cuts;
  - re-cut and repost any episode that beats the channel median by 2x+ about a month later; never publish a weak episode to keep a schedule.
- Read `channel/voice.md` and `STORY.md` first. Continue the canon; never undo a choice.
- **35 seconds or less (owner, 2026-12-04, from research/2026-12-04-audit.md):** viewers watched ~11-15 s of every episode while episodes grew from 45 s to 59 s. The previous vote's payoff lands inside the first 10 s; one beat per scene; no recap beyond one line; the new choice still closes the episode. Check with `beats.py --target 33`; anything over 35 s is cut before production.
- **Head fake + second loop (owner, 2026-12-05, from research/2026-12-05-owner-links.md), from ep 5 on:**
  - *Head fake* inside the vote payoff (first 10 s): set the viewer up to expect the obvious result of the choice they made, then turn it within 1-2 beats. The turn must follow from canon and the choice (never undo or cheat it); the choice still has the cost the episode promised. One head fake per episode.
  - *Second loop*: open one smaller question mid-episode (about 12-25 s; a visual or a line, e.g. someone watching from the stand, an unread message) that is NOT answered in this episode, so the new A/B choice closes one loop while this one stays open. Pay it off in a later episode (within 3 episodes). Record every open loop and its payoff in STORY.md under "Open loops".
  - Both must fit inside the 35 s limit: they replace beats, they don't add time.
- Three hooks, score with `python3 .claude/skills/ig-reel/hookscore.py hooks.txt`; the winner must be **70+** (ep 1: 83).
- Time with `beats.py script.txt --target <s>`: hook under 3 s, no beat over 4 s without a visual change, last line echoes a hook word (the loop).
- `python3 .claude/skills/ig-human/detect.py script.txt` must PASS (ep 1: 81.1). No em dashes.
- End on a binary choice spoken once ("A or B?"), then the "most liked comment decides" line.
- Show the owner the script for approval unless the run is the scheduled post-vote production (then it goes with the private review upload).
- Save as `series/comment-fc/epNN-script.md` (voiceover + on-screen cards with times).

## 3. Production standard (from ep 2 on: more effort than ep 1)
Style: lemo-opuscar **16-bit Pixel RPG**, adapted to 9:16. Engine: copy `series/comment-fc/ep01/index.html` into the new episode folder and extend it; never edit a finished episode.
- Framebuffer 180x320 indexed (ENDESGA-32 + protected gold index 32 for Leo's left boot), scaled x6 to 1080x1920, 24 fps.
- **Safe zone** (Reels/Shorts UI): text only inside output y 230-1440 (framebuffer y 38-240) and away from the right 230 px (framebuffer x > 142). Dialog box = burned-in subtitles at framebuffer y 184-234; cards at y 40.
- Leo and other characters drawn at 2x; portraits 20x20; original 5x7 pixel font (capitals).
- **Required upgrades over ep 1:**
  - **arms: the sprite's own rectangle arm, rotated (owner, 2026-12-03):** keep the original front-facing style. Draw moving arms with `rArm(shoulderX, shoulderY, angle, sleeveColour, skinColour)` over `LEO_NOARM` bodies (helper `person(x,y,kit,aL,aR)`): a 2x4 px block at 1x (3 px sleeve, 1 px hand, ink outline), rotated about the shoulder, so its length never changes. Never stretch an arm to reach something; move the body instead. Swings go the short way (back, then forward and up), never over the head. Contact moments are checked frame by frame. Engine: `series/comment-fc/ep03-yt/index.html`.
  - real animation, not held poses: Leo walk cycle (4+ frames), kick, celebrate, slump; new characters get sprites and portraits with 2+ expressions;
  - at least one proper match moment (players moving, ball physics, a reacting crowd, a score bar);
  - camera: side-scroll with parallax, integer-pixel pushes/tilts, screen shake on impacts;
  - nothing static longer than ~2.5 s; a visual change on every beat;
  - palette carries mood (night/rain/dawn tables, a palette flood for the big moment);
  - more foley and a score that follows the beats.
- **Per-platform credit (owner, 2026-12-03):** the YouTube upload credits YouTube comments (tag YT), the Instagram upload credits Instagram comments (tag IG). If the platforms' winning comments differ, render two cold opens (episode folder `epNN` for Instagram, `epNN-yt` for YouTube).
- **Cold open, top-commenter credit (3-4 s):** the winning comment as a reply sticker redrawn in pixel style: window with speech-bubble tail, avatar block, `@handle`, the comment text typing, a pixel heart with the real like count, platform tag YT/IG; then a "YOU CHOSE: X" stamp. Exact words ("..." only to fit). Skip offensive winners.
- **End card:** the A/B menu with a hesitating hand cursor and "COMMENT A OR B".

### Production steps (lemo-opuscar)
Run from `$LIB=~/lemo-opuscar`, project folder `P=series/comment-fc/epNN` (absolute path):
1. `TREATMENT.md` (three structures, shot list, sound table) before touching the demo.
2. Voice: `lines.json` (`voice: bm_george`, `lang: en-gb`, `speed: 1.15`; numbers spelled out, an `asr` field for how Whisper writes them) then `.venv/bin/python core/tts/tts.py $P/lines.json $P/voice` and `.venv/bin/python core/tts/asr_check.py $P/lines.json $P/voice --lang en --model small.en` until 0 mismatches. Ep 1 fix: "Monday morning. Two clubs. Call." to stop "call" being heard as "called".
3. Timeline: voice durations + gaps into `timeline.json` / `timeline.js` (with word timestamps from `voice/words.json` for subtitle page breaks).
3b. **Animatic check (owner, 2026-12-05; from ep 6 on), before full animation:** build `index.html` first as an animatic: every shot as its key frame(s) (still pixel art, final layout, characters, props, cards and subtitles in place), held and cut to the real voice timeline from step 3, with rough moves only (pans, a single in-between for the main action). Render it (`node core/render/video.mjs $P --size 540x960 --fps 12 --out $P/out/animatic.mp4`) plus a contact sheet of every key frame, and run the **logic check (step 8) on the animatic**: direction, left/right, scale, space, continuity, completeness, plus the 35 s limit, the head fake and the second loop landing where the script says. Fix everything there, then animate on top of the same file. Write the result in `TREATMENT.md` ("Animatic check"). In a session with the owner, show them the animatic and wait for a thumbs up; in the scheduled post-vote run, do the check yourself and include the animatic with the private review upload. Step 8 still runs on the final.
4. Picture: `index.html` (page contract: `window.render(t)`, `window.DUR`, `window.READY`, `window.EV` sound cues). Review: `node core/render/still.mjs $P <times> --size 1080x1920` and `core/render/sheet.py` contact sheets; fix everything in one round.
5. Sound: `node core/render/events.mjs $P --size 1080x1920`, then `.venv/bin/python $P/mix.py` (original chiptune + foley + voice, music ~10 dB under voice, ducked).
6. Frames: `node core/render/video.mjs $P --size 1080x1920 --fps 24 --workers 4 --out $P/out/video.mp4`.
7. Master: `sh core/render/mux.sh $P/out/video.mp4 $P/mix.wav $P/comment-fc-epNN.mp4 24 0` (-14 LUFS, grain 0).
8. **Logic check (owner, 2026-12-02), before delivery, on a contact sheet of every shot plus 0.3 s strips of every action:**
   - **Direction and orientation:** a character diving or falling leads with the head in the direction of travel (dive left = head on the left, legs on the right; use `sprRotL` for leftward, `sprRot` for rightward). Facing direction matches movement. Screen direction stays consistent across cuts (who is on which side).
   - **Left/right body logic:** Leo's gold boot is his LEFT foot: on the viewer's right in front view, the viewer's left in back view, the near foot in right-facing side view.
   - **Scale:** characters in the same shot are drawn at the same scale unless the shot is deliberately a close-up or far away.
   - **Space:** people are where they physically should be (a penalty taker stands in front of the goal, not inside it; the keeper on his line; the ball travels from the foot to where the script says).
   - **Continuity:** score, clock, kits, injuries and props match the previous shot and the previous episode's canon.
   - **Completeness:** everything the treatment promises (cards, props, effects) is actually drawn; protected colours stay coloured in grey/flood palettes.
   - Write the result in the episode's `TREATMENT.md` ("Logic check") and fix every failure before delivery.
9. Deliver in the folder: mp4, `poster.jpg`, `subtitles_en.srt` (`core/render/srt.py`), `TREATMENT.md`, `CREDITS`, one-command `build.sh`. Check the first frame is clean (it is the cover).

## 4. Delivery route (cloud machine to the platforms)
1. Copy the final mp4 to `renders/`, commit, push to `main`. Get the blob SHA: `git ls-tree HEAD renders/<file>`.
2. In the Composio workbench: `proxy_execute("GET", "/repos/borby225-cmd/fatebycomment-studio/git/blobs/<sha>", "github")`, base64-decode, check the md5 against `md5sum` locally, then `upload_local_file(path)` to get an `s3key` (works up to 100 MB).
2b. **Cover / thumbnail (owner, 2026-12-04):** every episode gets a cover with an EP N band: `python3 scripts/cover.py renders/comment-fc-<episode>.mp4 <N> covers/<episode>.jpg` (the video's real first frame, which is what both platforms show plus "EP N  COMMENT FC" in our pixel font, inside Instagram's grid crop). Commit it, stage it through the workbench like the video, then: YouTube `YOUTUBE_UPDATE_THUMBNAIL` (videoId, thumbnailUrl = the `s3_url` from `upload_local_file`) right after the upload; Instagram pass `cover_url` (same kind of URL) in `INSTAGRAM_POST_IG_USER_MEDIA`. The API cannot change a posted reel's cover; the owner does that in the app.
3. **Review upload:** `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with `privacyStatus: private`, categoryId 17, `videoFile: {name, mimetype: "video/mp4", s3key}` (a bare s3key string is rejected). Send the owner the file (SendUserFile) and the private link.
4. **Publish, only after explicit approval:**
   - YouTube: `YOUTUBE_UPDATE_VIDEO` `privacy_status: public`.
   - Instagram: `INSTAGRAM_POST_IG_USER_MEDIA` (ig_user_id, `media_type: REELS`, `share_to_feed: true`, caption, `video_file` with the s3key) then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` (`max_wait_seconds: 240`), then `INSTAGRAM_GET_IG_MEDIA` for the permalink.
   - Put the A/B key in the YouTube description and the Instagram caption (caption pattern: punchline, one-word beat, "most liked comment decides", 4-5 hashtags; no em dashes).
   - Do NOT post A/B explainer comments (owner, 2026-12-02): viewers vote in their own comments. The A/B key lives in the caption, description and end card.
5. Record IDs, links and post time in `PROGRESS.md`, the post in `channel/log.md`, and the open vote in `STORY.md`.

## 5. Vote count (24 h after the Instagram post)
- YouTube: `YOUTUBE_LIST_COMMENT_THREADS2` part=snippet, videoId, order=relevance, maxResults=100, textFormat=plainText, page with nextPageToken. Use `topLevelComment.snippet` textOriginal, likeCount, authorDisplayName. Exclude authorChannelId `UCnk1Mrm8yXU2XXWzD-VFU3A` (our own comments).
- Instagram: `INSTAGRAM_GET_IG_MEDIA_COMMENTS` with fields `id,text,from,like_count,timestamp` (handle is `from.username`; the plain `username` field comes back empty). Page with `paging.cursors.after`. Exclude `fatebycomment`.
- A vote = a comment that clearly picks one option (A/B, the option word, an obvious synonym). Ignore spam, abuse, bots.
- **No explainer comments from ep 3 on (owner, 2026-12-02).** For ep 1-2 (which have them), likes on our "A = ..."/"B = ..." comments count as votes for that option.
- **Decision = the single most-liked vote across both platforms.** Exact tie or no votes: Mum decides (in-story, and the episode says so).
- **Who gets the credit card:** the most-liked real (non-channel) comment that picked the winning option. If no real comment picked it (the win came from likes on our explainer), the cold open credits "the comment section": our explainer card with its like count, e.g. "B = RIGHT FOOT, 3 LIKES".
- Record the full tally (per platform, per option), the winning comment, handle, likes and platform in `STORY.md`.

## 6. Scheduling
- Use `create_trigger` with `run_once_at` (UTC) to fire into the session, for vote counts. Write the prompt so it works from a fresh container: point it at `CLAUDE.md`'s resume checklist.

## 7. Verified tricks and fixes (from the ep 4 run, 2026-12-04)
- **Engine reuse:** `series/comment-fc/ep04-yt/index.html` is self-contained (helpers, `rArm`/`person`, `kess()`, `sticker()` for long handles, `pitch()`, `ring()`, `clinic()`, 16 scenes `s0`-`s15` dispatched from table `SC`, cuts in `CUTS`). It picks the cut from the first line id (`y01` YouTube, `i01` Instagram). Copy the folder, replace scenes and `T`.
- **Timeline:** `tl.py` in the episode folder builds `timeline.json/js` from `voice/dur.json` + `voice/words.json` (per-line gaps in `GAP`). `voice/words.json` is written by `asr_check.py`, not by `tts.py`.
- **Instagram cut reusing YouTube voices:** copy `n*.wav`, copy `y02.wav` to `i03.wav` if the text is the same, TTS only the new lines into a scratch folder, merge `dur.json`, then run `asr_check.py` on the full list (it rewrites `words.json`).
- **Subtitles:** cues from `timeline.json` using each line's `sub` field (sentence case), then `core/render/srt.py cues.json subtitles_en.srt`.
- **Kokoro mishearings fixed:** "Leo points at" was heard as "Poyntz" (now "points straight at"); "Play hurt" was heard as "Play heard" (now "Play injured"); "Most liked comment decides" was heard as "Most like" at sentence start (now "The most liked comment decides"). "Harbour" is heard as "Harbor" and "Kingsmoor" as "Kingsmore": use the `asr` field.
- **Never `rm -rf` the shell's current directory** (the safety check blocks it); `stills/` is in each episode's `.gitignore`.
- **Insights in one call:** Instagram `INSTAGRAM_GET_IG_USER_MEDIA` with fields `id,permalink,timestamp,like_count,comments_count,insights.metric(views,reach,saved,shares,total_interactions,ig_reels_avg_watch_time,reels_skip_rate)`; account level `INSTAGRAM_GET_USER_INSIGHTS` (`metric_type: total_value`, unix `since`/`until`). YouTube `YOUTUBE_QUERY_ANALYTICS` (`ids: channel==MINE`, dimensions `video`, or `elapsedVideoTimeRatio` with `filters: video==ID` for retention; Analytics lags ~2 days).

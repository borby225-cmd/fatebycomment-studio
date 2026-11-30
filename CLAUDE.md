# Fate By Comment studio

Production repo for the Fate By Comment channels (YouTube @fatebycomment-1, Instagram @fatebycomment; TikTok pending).

## First thing in a new session
Run `sh scripts/bootstrap.sh` (installs ffmpeg 7, agent-reach, the lemo-opuscar library, and puts `channel/voice.md` where the ig-* skills read it).

## Standing rules from the owner
- The @whatifbagel reels listed in `channel/voice.md` are a STYLE REFERENCE ONLY. Never reuse their premises, scenarios, jokes, lines or captions.
- Every content cycle starts with `/ig-viral` research.
- Nothing is published publicly without the owner's explicit approval. Test uploads go up as private (YouTube) or unpublished containers (Instagram).
- Video plans come from the owner; don't start producing content before they've given them.

## Layout
- `channel/voice.md`: voice and format; `channel/NOTES.md`: accounts, IDs, pipeline status.
- `renders/`: finished videos. Uploads pull them from GitHub through the Composio GitHub connection.
- `.claude/skills/`: ig-* (MIT, Jakeschincariol/instagram-agent-skill), lemo-opuscar, agent-reach, skill-inspector.

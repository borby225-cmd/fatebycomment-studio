# Fate By Comment studio

Production repo for the **Fate By Comment** channels: animated shorts where the audience's comments decide what the main character does next.
Current series: **Comment FC** (a 16-year-old footballer, Leo Marsh, whose career is decided by the most-liked comment).

This file and the four below are the project's memory. A new session must be able to resume from them alone, without the earlier conversation.

| File | What it holds | Update it when |
|---|---|---|
| `CLAUDE.md` | rules, how to resume, file map (this file) | a standing rule or the layout changes |
| `PROGRESS.md` | current status, accounts and IDs, what's done, what's next, open problems | after any significant step (render, upload, publish, vote, setup change, failure) |
| `WORKFLOW.md` | how to do each job: tools, commands, the production standard, delivery, vote count | a method changes or a new one is verified |
| `STORY.md` | the series bible and canon (characters, world, every episode's choice and result) | an episode is scripted, published or its vote is counted |
| `DECISIONS.md` | dated decisions with the reason | the owner decides something, or we choose between options |

**Update protocol:** after significant progress, update the right file(s) in the same commit as the work, then push to `main`. Never store API keys, passwords, tokens or client secrets anywhere in this repo (account and video IDs are fine).

## Resume checklist (fresh session)
1. Run `sh scripts/bootstrap.sh` from the repo root (installs ffmpeg 7, the agent-reach CLI, the lemo-opuscar library at `~/lemo-opuscar` with core + voice packages, OpenMontage at `~/openmontage`, and copies `channel/voice.md` to `~/.claude/instagram/voice.md`).
2. Read `PROGRESS.md` ("Next" and "Open problems"), then `STORY.md`, then the part of `WORKFLOW.md` you need.
3. Check the Composio connections (YouTube, Instagram, GitHub) are active: `COMPOSIO_MANAGE_CONNECTIONS` with action `list`.
4. If a scheduled task is due or has fired, `PROGRESS.md` says what it does.

## Standing rules from the owner
- **Nothing is published publicly without the owner's explicit approval.** Review uploads go to YouTube as PRIVATE; Instagram is drafted, not published.
- The @whatifbagel reels listed in `channel/voice.md` are a **style reference only**. Never reuse their premises, scenarios, jokes, lines or captions.
- Every content cycle starts with `/ig-viral` research (findings in `research/`).
- Video plans come from the owner. Comment FC is the approved series; each new episode continues the story from the vote.
- Put real effort into every episode (see the production standard in `WORKFLOW.md`), and run the **logic check** (direction, orientation, scale, positions, continuity) before every delivery. Each episode should have more animation than the last.
- No A/B explainer comments from ep 3 on; votes are viewers' own comments (owner, 2026-12-02). For ep 1-2, likes on our explainers counted as votes.
- Push directly to `main` (owner's instruction, 2026-11-30).
- Credit the top commenter at the start of each episode, redrawn in our pixel style (not a screenshot).
- Put the A/B key in the caption, description and end card (no pinned or explainer comments).

## Layout
- `PROGRESS.md`, `WORKFLOW.md`, `STORY.md`, `DECISIONS.md`: memory (above).
- `channel/voice.md`: narration voice and format. `channel/log.md`: posting log read by the `/ig-audit` skill.
- `research/`: `/ig-viral` research passes (YouTube and Instagram), raw captures and the swipe file.
- `series/comment-fc/epNN/`: one folder per episode (script, treatment, engine `index.html`, voice, mix, build.sh, final mp4, CREDITS, subtitles). `series/comment-fc/epNN-script.md`: approved scripts.
- `renders/`: final videos, pulled from GitHub by the uploader.
- `.claude/skills/`: ig-* (MIT, Jakeschincariol/instagram-agent-skill), yt-* (MIT, Jakeschincariol/youtube-agent-skill), lemo-opuscar, agent-reach, skill-inspector, animate (MIT, cth9191/animate). OpenMontage lives outside the repo at `~/openmontage` (installed by bootstrap).
- `scripts/bootstrap.sh`: one-command setup for a fresh session.

#!/bin/sh
# Set up a fresh cloud session for Fate By Comment production. Safe to re-run.
# Run from the repo root: sh scripts/bootstrap.sh
set -e
REPO=$(cd "$(dirname "$0")/.." && pwd)

# 1. Voice file where the ig-* skills look for it
mkdir -p "$HOME/.claude/instagram"
cp "$REPO/channel/voice.md" "$HOME/.claude/instagram/voice.md"

# 2. ffmpeg 7+ (lemo-opuscar rejects 6.x). Static build from johnvansickle.com
if ! ffmpeg -version 2>/dev/null | head -1 | grep -qE 'version (n)?([7-9]|[1-9][0-9])\.'; then
  mkdir -p "$HOME/opt" "$HOME/.local/bin"
  curl -sSfL -o "$HOME/opt/ffmpeg.tar.xz" https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz
  tar xf "$HOME/opt/ffmpeg.tar.xz" -C "$HOME/opt" && rm "$HOME/opt/ffmpeg.tar.xz"
  d=$(ls -d "$HOME"/opt/ffmpeg-*-amd64-static | tail -1)
  ln -sf "$d/ffmpeg" "$HOME/.local/bin/ffmpeg"
  ln -sf "$d/ffprobe" "$HOME/.local/bin/ffprobe"
fi

# 3. agent-reach CLI (the skill itself is in .claude/skills)
command -v agent-reach >/dev/null || uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip

# 4. lemo-opuscar style library + core and voice packages (~/lemo-opuscar)
sh "$REPO/.claude/skills/lemo-opuscar/scripts/setup.sh"
sh "$REPO/.claude/skills/lemo-opuscar/scripts/setup.sh" deps voice

# 5. OpenMontage (AGPL video-production toolkit), outside the repo, pinned. Not merged into .claude/skills.
OM_REV=ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745
if [ ! -d "$HOME/openmontage/.git" ]; then
  git clone -q https://github.com/openmontageinc/openmontage "$HOME/openmontage"
fi
git -C "$HOME/openmontage" fetch -q origin "$OM_REV" 2>/dev/null || true
git -C "$HOME/openmontage" checkout -q --detach "$OM_REV"
[ -x "$HOME/openmontage/.venv/bin/python" ] || python3 -m venv "$HOME/openmontage/.venv"
"$HOME/openmontage/.venv/bin/pip" install -q -r "$HOME/openmontage/requirements.txt"

echo "bootstrap done"

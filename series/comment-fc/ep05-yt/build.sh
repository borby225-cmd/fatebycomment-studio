#!/bin/sh
# One command: voice -> check -> cues -> mix -> frames -> master. Needs the lemo-opuscar library (scripts/bootstrap.sh).
set -e
LIB=${LIB:-$HOME/lemo-opuscar}
P=$(cd "$(dirname "$0")" && pwd)
cd "$LIB"
[ -f "$P/voice/dur.json" ] || .venv/bin/python core/tts/tts.py "$P/lines.json" "$P/voice"
python3 "$P/tl.py" >/dev/null
.venv/bin/python core/tts/asr_check.py "$P/lines.json" "$P/voice" --lang en --model small.en
node core/render/events.mjs "$P" --size 1080x1920
.venv/bin/python "$P/mix.py"
node core/render/video.mjs "$P" --size 1080x1920 --fps 24 --workers 4 --out "$P/out/video.mp4"
sh core/render/mux.sh "$P/out/video.mp4" "$P/mix.wav" "$P/comment-fc-ep05-yt.mp4" 24 0

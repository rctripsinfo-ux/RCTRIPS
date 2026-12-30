#!/bin/bash
# render.sh <Composition> <out.mp4> [scale]
cd "$(dirname "$0")"; node_modules/.bin/remotion render src/index.ts "$1" "$2" --scale="${3:-1}" --crf="${4:-16}" --concurrency=4 --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell --chrome-mode=headless-shell --gl=swangle > "$2.log" 2>&1; tail -c 200 "$2.log"

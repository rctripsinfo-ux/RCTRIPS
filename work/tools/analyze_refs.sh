#!/bin/bash
# usage: bash tools/analyze_refs.sh <dir_with_mp4s> <out_dir>
# Reference-video analysis kit (owner 6 Dec 2026: "save every analysis so we never redo it").
#  1) frames at 2 fps (320x180) -> <out>/_frames (scratch, not committed)
#  2) transcripts with timestamps (faster-whisper base.en) -> <out>/transcripts/*.json
#  3) per-video metrics (shots, avg shot length, cuts/min, still %, moving %, words/min, first line) -> <out>/metrics.json
#  4) contact sheets, 60 frames = 30 s each (row = 5 s) -> <out>/sheets/*.jpg  (commit these + transcripts + metrics + report)
set -e; IN=$1; OUT=$2; mkdir -p $OUT/_frames $OUT/transcripts $OUT/sheets
for f in $IN/*.mp4; do n=$(basename $f .mp4); mkdir -p $OUT/_frames/$n; [ -n "$(ls $OUT/_frames/$n)" ] || ffmpeg -loglevel error -i $f -vf "fps=2,scale=320:180" -q:v 5 $OUT/_frames/$n/%05d.jpg; done
mkdir -p $OUT/raw && ln -sf $(realpath $IN)/*.mp4 $OUT/raw/ 2>/dev/null || true
mkdir -p $OUT/tx && python3 -I $(dirname $0)/ref_transcribe.py $OUT && cp $OUT/tx/*.json $OUT/transcripts/
echo "now run the metrics/sheets step (see research/yellowdude/ANALYSIS.md, section 'How it was measured')"

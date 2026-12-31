#!/bin/bash
# join.sh <folder with p0..p3.mp4>: concat, mux, loudness -> ../final/short38_upload.mp4
cd "$(dirname "$0")"; for i in 0 1 2 3; do echo "file '$1/p$i.mp4'"; done > $1/l.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i $1/l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest ../final/short38_upload.mp4

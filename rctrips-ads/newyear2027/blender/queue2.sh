#!/bin/bash
# after queue.sh: real renders for the odd frames where optical flow smears, the rest are filled, then the film is composed and joined.
cd "$(dirname "$0")/.."; export THREADS=2; while pgrep -f "blender/queue.s[h]" >/dev/null; do sleep 3; done
run(){ xargs -P2 -L1 sh -c '~/bl/v/bin/python blender/shots.py $0 render/$0 $1 $2 $3 $4 5 >> render/log2.txt 2>&1'; }
printf 'B 37 135 2 90\nB 137 235 2 90\nG 1 71 2 90\nG 73 141 2 90\nG 225 275 2 90\nE 1 151 2 100\nE 153 299 2 100\n' | run
JOBS=1 python3 blender/flowcheck.py D F H | tee render/jobs2.txt | run
python3 blender/inbetween.py B D E F G H
for w in 0 1 2 3; do node src/render.js $w 4 render/part$w.mp4 > render/part$w.log 2>&1 & done; wait
printf "file part%s.mp4\n" 0 1 2 3 > render/parts.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i render/parts.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart out/RedCarpetTours_NewYear2027_Film.mp4
cat render/part*.log; ls -la out; for s in A B C D E F G H; do echo $s $(ls render/$s | wc -l); done

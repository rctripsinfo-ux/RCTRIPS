#!/bin/bash
# fast final render: 2 processes x 2 threads, 5 samples + denoiser. Slow camera scenes on every 2nd frame (inbetween.py fills the rest). Resumes where it stopped.
cd "$(dirname "$0")/.."; export THREADS=2; mkdir -p render
cat > render/jobs.txt <<J
A 0 84 1 90
A 85 168 1 90
G 0 412 4 90
G 2 412 4 90
B 0 244 4 90
B 2 244 4 90
C 0 94 1 100
C 95 188 1 100
D 0 150 4 90
D 2 150 4 90
E 0 300 4 100
E 2 300 4 100
F 0 224 4 90
F 2 224 4 90
H 0 188 4 90
H 2 188 4 90
J
xargs -P2 -L1 sh -c '~/bl/v/bin/python blender/shots.py $0 render/$0 $1 $2 $3 $4 5 >> render/log.txt 2>&1' < render/jobs.txt; echo ALL DONE

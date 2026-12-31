#!/bin/bash
# look.sh <shot> <sheet.jpg> <scale%> <spp> f1 f2 ... : quick stills in one strip
cd "$(dirname "$0")/.."; s=$1;o=$2;sc=$3;sp=$4;shift 4;rm -rf /tmp/lk_$s;for f in "$@";do echo $f;done | xargs -P2 -I{} ~/bl/v/bin/python blender/shots.py $s /tmp/lk_$s {} {} 2 $sc $sp 2>&1 | grep -iE "error|line [0-9]" | grep -v CUEW | head -5
ffmpeg -loglevel error -y -pattern_type glob -i "/tmp/lk_$s/*.jpg" -vf "tile=${COLS:-$#}x${ROWS:-1}:padding=6" -frames:v 1 $o

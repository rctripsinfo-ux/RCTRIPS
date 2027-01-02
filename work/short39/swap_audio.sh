#!/bin/bash
# swap_audio.sh <old.mp4> <new.mp4>: keeps the picture bit for bit, puts the new mix.wav under it (same fade and loudness as join.sh)
cd "$(dirname "$0")"; L=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$1")
ffmpeg -loglevel error -y -i "$1" -i mix.wav -filter_complex "[1:a]atrim=0:$L,afade=t=out:st=$(python3 -c "print($L-.25)"):d=0.25,loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.15,alimiter=limit=0.84:level=0[s]" -map 0:v -map "[s]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$2"

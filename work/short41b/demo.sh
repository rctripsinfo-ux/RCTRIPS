#!/bin/bash
# demo.sh <tmp> <out.mp4> <cuts a b c ...> -- <video ranges a-b ...> : 1080p; sound = the ranges before "--" (a-b), picture = the ranges after it, all rendered at once
cd "$(dirname "$0")"; T=$1; O=$2; shift 2; AU=(); while [ "$1" != "--" ]; do AU+=($1); shift; done; shift; : > $T/d.txt; k=0
for r in "$@"; do a=${r%-*}; b=${r#*-}; node -e "
const {chromium}=require('playwright'),{spawn}=require('child_process');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://$PWD/page.html');await p.evaluate(()=>init());const f=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','$T/d$k.mp4']);for(let i=Math.round($a*30);i<Math.round($b*30);i++)if(!f.stdin.write(Buffer.from(await p.evaluate(t=>shot(t),i/30),'base64')))await new Promise(r=>f.stdin.once('drain',r));f.stdin.end();await new Promise(r=>f.on('close',r));await b.close()})()" &
echo "file '$T/d$k.mp4'" >> $T/d.txt; k=$((k+1)); done; wait
F=""; C=""; k=0; for r in "${AU[@]}"; do F+=$(python3 -c "a,b=[round(float(x)*30)/30 for x in '$r'.split('-')];print(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-.06}:d=0.06[a$k];')"); C+="[a$k]"; k=$((k+1)); done
ffmpeg -loglevel error -y -i mix.wav -filter_complex "$F${C}concat=n=$k:v=0:a=1,loudnorm=I=-14:TP=-1.5[a]" -map "[a]" -ar 48000 $T/d.wav
ffmpeg -loglevel error -y -f concat -safe 0 -i $T/d.txt -i $T/d.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest "$O"

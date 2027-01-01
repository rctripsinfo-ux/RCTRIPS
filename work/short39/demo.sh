#!/bin/bash
# demo.sh <tmp> <out.mp4> a-b a-b ...  : light 720p preview of chosen time ranges (4 at once), sound from mix.wav
cd "$(dirname "$0")"; T=$1; O=$2; shift 2; k=0; : > $T/d.txt; F=""; C=""
for r in "$@"; do a=${r%-*}; b=${r#*-}; node -e "
const {chromium}=require('playwright'),{spawn}=require('child_process');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://$PWD/page.html');await p.evaluate(()=>init());const f=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=720:-2','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','$T/d$k.mp4']);for(let i=Math.round($a*30);i<Math.round($b*30);i++){f.stdin.write(Buffer.from(await p.evaluate(t=>shot(t),i/30),'base64'))}f.stdin.end();await new Promise(r=>f.on('close',r));await b.close()})()" &
echo "file '$T/d$k.mp4'" >> $T/d.txt; d=$(python3 -c "print(round((round($b*30)-round($a*30))/30,4),round(round($a*30)/30,4))"); set -- "$@"; L=${d% *}; s=${d#* }
F="$F[0:a]atrim=$s:$(python3 -c "print($s+$L)"),asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=$(python3 -c "print($L-.04)"):d=0.04[a$k];"; C="$C[a$k]"; k=$((k+1)); done; wait
ffmpeg -loglevel error -y -i mix.wav -filter_complex "$F${C}concat=n=$k:v=0:a=1,loudnorm=I=-14:TP=-1.5[a]" -map "[a]" -ar 48000 $T/d.wav
ffmpeg -loglevel error -y -f concat -safe 0 -i $T/d.txt -i $T/d.wav -c:v copy -c:a aac -b:a 160k -movflags +faststart -shortest "$O"

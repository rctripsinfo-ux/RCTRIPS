for f in a00 a01 a02 a03 a04 b1 b2 a06 b3 b5 b4 a08 c1 c2; do echo "file '$f.mp4'"; done > parts/l.txt
ffmpeg -loglevel error -y -f concat -i parts/l.txt -i mix_full.wav -af "volume=1.5dB,alimiter=limit=0.8:level=false" -c:v libx264 -preset fast -crf 17 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart ../final/short36_upload.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 ../final/short36_upload.mp4

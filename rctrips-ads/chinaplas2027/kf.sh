#!/bin/bash
# kf.sh <sheet.jpg>: crop gen3 pictures to 1080x1920, render the keyframes, contact sheet
cd "$(dirname "$0")"; mkdir -p public/img3 out/keyframes
python3 - <<'P'
import cv2,os
for a in [f for f in os.listdir('gen3') if f.endswith('.png') and f[:-4] not in('ref','k2_src')]:
    i=cv2.imread('gen3/'+a);k=max(1080/i.shape[1],1920/i.shape[0]);i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);y=(i.shape[0]-1920)//2;x=(i.shape[1]-1080)//2;cv2.imwrite(f'public/img3/{a[:-4]}.jpg',i[y:y+1920,x:x+1080],[1,94])
if not os.path.exists('public/img3/city.jpg'): cv2.imwrite('public/img3/city.jpg',cv2.imread('public/img/skyline.jpg'),[1,94])
P
node keyframes.mjs out/keyframes K1 K2 K3 K4 K5 K6 K7 2>&1 | grep -iE "error" ; python3 -c "
import cv2,numpy as np;cv2.imwrite('$1',np.hstack([cv2.copyMakeBorder(cv2.resize(cv2.imread(f'out/keyframes/K{k}.png'),(480,853),interpolation=cv2.INTER_AREA),8,8,8,8,cv2.BORDER_CONSTANT,value=(255,255,255)) for k in range(1,8)]))"

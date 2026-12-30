#!/bin/bash
# kf.sh <sheet.jpg>: static keyframes (scripts/prep3.py first), contact sheet
cd "$(dirname "$0")"; mkdir -p out/keyframes; rm -f out/keyframes/*.png; L="KSol KSup KDin KProof KRev KCta"
node keyframes.mjs out/keyframes $L 2>&1 | grep -iE "error"; python3 -c "
import cv2,numpy as np;cv2.imwrite('$1',np.hstack([cv2.copyMakeBorder(cv2.resize(cv2.imread(f'out/keyframes/{k}.png'),(480,853),interpolation=cv2.INTER_AREA),8,8,8,8,cv2.BORDER_CONSTANT,value=(255,255,255)) for k in '$L'.split()]))"

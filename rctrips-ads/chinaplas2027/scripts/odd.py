# finds single broken frames: a frame unlike both neighbours while the neighbours agree. usage: odd.py video.mp4
import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(cv2.resize(f,(135,240)).astype(float))
o=[i for i in range(1,len(F)-1) if min(np.abs(F[i]-F[i-1]).mean(),np.abs(F[i]-F[i+1]).mean())>1.7*np.abs(F[i-1]-F[i+1]).mean()+3];print(len(F),'frames, odd:',o)

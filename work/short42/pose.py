import cv2,numpy as np
a=cv2.resize(cv2.imread('art/light_a.png'),(1080,1919),interpolation=cv2.INTER_LANCZOS4);a=cv2.copyMakeBorder(a,0,1,0,0,cv2.BORDER_REPLICATE).astype(np.float32)
y=np.mgrid[0:1920,0:1080][0];a*=(1-np.clip((y-1790)/120,0,1))[...,None];cv2.imwrite('../final/short42_press_pose_A.png',a.astype(np.uint8))

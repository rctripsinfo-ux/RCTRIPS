# makes tex/ (git-ignored). First: npm pack world-atlas@2.0.2 && tar xzf world-atlas-2.0.2.tgz -C /tmp ; run from the project folder
import json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
t=json.load(open('/tmp/package/land-50m.json'));s,tr=t['transform']['scale'],t['transform']['translate'];A=[]
for a in t['arcs']:
    x=y=0;p=[]
    for dx,dy in a: x+=dx;y+=dy;p.append((x*s[0]+tr[0],y*s[1]+tr[1]))
    A.append(p)
W,H=8192,4096;im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);line=Image.new('L',(W,H),0);dl=ImageDraw.Draw(line)
xy=lambda p:[((a+180)/360*W,(90-b)/180*H) for a,b in p]
def ring(r):
    o=[]
    for i in r: q=A[i] if i>=0 else A[~i][::-1];o+=q if not o else q[1:]
    return o
for g in t['objects']['land']['geometries']:
    for poly in(g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
        for k,r in enumerate(poly):
            p=xy(ring(r));d.polygon(p,fill=0 if k else 255)
            for a,b in zip(p,p[1:]):
                if abs(a[0]-b[0])<W/2: dl.line([a,b],fill=255,width=5)
im.filter(ImageFilter.GaussianBlur(2)).resize((4096,2048),1).save('tex/land.png');line.resize((4096,2048),1).save('tex/coast.png')
# photo tiles: 3:2 crops of every genuine photograph for the walls (light, only cropped)
import glob,os
os.makedirs('tex/t',exist_ok=True)
for f in sorted(glob.glob('photos/*.jpg')):
    a=Image.open(f).convert('RGB');w,h=a.size;r=1.5;nw,nh=(int(h*r),h) if w/h>r else (w,int(w/r));x=(w-nw)//2;y=int((h-nh)*.55);a.crop((x,y,x+nw,y+nh)).resize((768,512),1).save('tex/t/'+os.path.basename(f).replace('full-',''),quality=92)
print(len(os.listdir('tex/t')))

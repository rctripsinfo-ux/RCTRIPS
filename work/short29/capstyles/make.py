# caption style previews on one frame (owner 25 Dec: captions too big, 2 words, big gap)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/-home-user-RCTRIPS/f65a6850-013c-516e-9b3b-e864c19f0b00/scratchpad'
clean=Image.open(f'{S}/base.png').convert('RGBA'); C='/home/user/RCTRIPS/work/fonts/cap/'
def F(n,s,var=None):
  f=ImageFont.truetype(C+n,s)
  if var:
    try: f.set_variation_by_name(var)
    except Exception: pass
  return f
words=["Push","your","hips","straight"]; act=2; Y=1640; WH=(255,255,255); YE=(255,214,79)
def line(d,f,ws,y,cols,stroke=0,sf=(0,0,0),gap=18):
  wd=[d.textlength(w,font=f) for w in ws]; x=540-(sum(wd)+gap*(len(ws)-1))/2
  for w,ww,c in zip(ws,wd,cols): d.text((x,y),w,font=f,fill=c,stroke_width=stroke,stroke_fill=sf); x+=ww+gap
def new(): im=clean.copy(); return im, ImageDraw.Draw(im)
cols=[YE if i==act else WH for i in range(4)]; out=[]
im,d=new(); line(d,F('Poppins-Black.ttf',62),[w.upper() for w in words],Y,cols,stroke=6,gap=16); out.append(('1 Clean bold',im))
im,d=new(); f=F('Montserrat.ttf',54,'Bold'); tot=sum(d.textlength(w,font=f) for w in words)+14*3
d.rounded_rectangle([540-tot/2-28,Y-14,540+tot/2+28,Y+78],22,fill=(15,15,20,200)); line(d,f,words,Y,cols,gap=14); out.append(('2 Dark box',im))
im,d=new(); f=F('Poppins-Black.ttf',58); ws=[w.upper() for w in words]; wd=[d.textlength(w,font=f) for w in ws]; x=540-(sum(wd)+48)/2
for i,(w,ww) in enumerate(zip(ws,wd)):
  if i==act: d.rounded_rectangle([x-14,Y-4,x+ww+14,Y+76],18,fill=YE); d.text((x,Y),w,font=f,fill=(20,20,24))
  else: d.text((x,Y),w,font=f,fill=WH,stroke_width=5,stroke_fill=(0,0,0))
  x+=ww+16
out.append(('3 Word pill',im))
im,d=new(); f=F('Montserrat.ttf',44,'SemiBold'); L=["Push your hips straight back","like you're closing a car door."]
sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
for k,t in enumerate(L): w=d.textlength(t,font=f); ds.text((540-w/2+3,Y-10+k*58+3),t,font=f,fill=(0,0,0,230))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4))); d=ImageDraw.Draw(im)
for k,t in enumerate(L): w=d.textlength(t,font=f); d.text((540-w/2,Y-10+k*58),t,font=f,fill=WH)
out.append(('4 Small subtitle',im))
im,d=new(); fs=F('Kanit-BlackItalic.ttf',56); fb=F('Kanit-BlackItalic.ttf',72); ws=[w.upper() for w in words]
wd=[d.textlength(w,font=fb if i==act else fs) for i,w in enumerate(ws)]; x=540-(sum(wd)+42)/2
for i,(w,ww) in enumerate(zip(ws,wd)): d.text((x,Y-(10 if i==act else 0)),w,font=fb if i==act else fs,fill=(120,230,120) if i==act else WH,stroke_width=6,stroke_fill=(0,0,0)); x+=ww+14
out.append(('5 Italic pop',im))
im,d=new(); line(d,F('Fredoka.ttf',62,'Bold'),words,Y,cols,stroke=7,sf=(10,90,85),gap=16); out.append(('6 Friendly round',im))
W,H=360,640; lab=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
c=Image.new('RGB',(3*W+20,2*(H+40)+10),'white'); dc=ImageDraw.Draw(c)
for i,(n,im) in enumerate(out):
  im.convert('RGB').save(f'/home/user/RCTRIPS/work/short29/capstyles/cap{i+1}.png')
  x,y=(i%3)*(W+10),(i//3)*(H+50); c.paste(im.convert('RGB').crop((0,960,1080,1920)).resize((W,H//2*1),Image.LANCZOS).resize((W,H)) if False else im.convert('RGB').resize((W,H),Image.LANCZOS),(x,y)); dc.text((x+6,y+H+6),n,font=lab,fill='black')
c.save('/home/user/RCTRIPS/work/short29/capstyles/compare.jpg',quality=90)
# close-up strip of just the caption area at real size (half)
strip=Image.new('RGB',(1080,6*230),'white')
for i,(n,im) in enumerate(out): strip.paste(im.convert('RGB').crop((0,1580,1080,1810)),(0,i*230))
strip.resize((540,690)).save('/home/user/RCTRIPS/work/short29/capstyles/closeup.jpg',quality=90)

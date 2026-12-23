from PIL import Image,ImageDraw,ImageFont
T=(207,230,227); W,H=320,569
fr=[("1 Hook","bad/f00"),("1 Hook","bad/f01"),("2 Elbows out","bad/f00"),("2 Shoulders work","bad/f01"),("2 Vacation","bad/f02"),
("3 Tuck 45","good/f01"),("3 Press up","good/f02"),("3 Lower slow","good/f01"),("4 Bigger chest","good/f02"),("4 End","talk/f05")]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
c=Image.new('RGB',(5*W+40,2*H+10),'white'); d=ImageDraw.Draw(c)
SC={'bad':0.84*H/1500,'good':0.84*H/1500,'talk':0.84*H/1500}
for i,(t,q) in enumerate(fr):
  x,y=(i%5)*(W+10),(i//5)*(H+10); p=Image.new('RGB',(W,H),T)
  src=f"short28/hd/{q}.png" if not q.startswith("talk") else f"short25/hd/{q}.png"
  im=Image.open(src).convert('RGBA'); s=SC[q.split('/')[0]]; im=im.resize((int(im.width*s),int(im.height*s)))
  p.paste(im,((W-im.width)//2,int(H*0.93)-im.height),im); c.paste(p,(x,y)); d.text((x+8,y+6),t,font=f,fill=(10,80,75))
c.save('short28/storyboard.jpg',quality=88)

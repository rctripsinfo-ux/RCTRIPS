from PIL import Image,ImageDraw,ImageFont
import sys;S=sys.argv[1]+'/'  # folder with f1,f3,f6,f7.png: Preview frames at 1.9, 7.6, 11.9, 13.8 s
L=[("1  Opening hook",S+"f1.png"),("2  Pain points",S+"f3.png"),("3a  Suppliers",S+"f6.png"),("3b  Opportunity",S+"f7.png"),("4  RC Trips solution",K+"KSol.png"),("5  Indian dinner",K+"KDin.png"),("6  Proof (needs PDF)",K+"KProof.png"),("7  Tour manager",K+"KSup.png"),("8  Event reveal",K+"KRev.png"),("9  Final CTA",K+"KCta.png")]
w,h,g=432,768,28
im=Image.new("RGB",(5*(w+g)+g,2*(h+80)+g),"white");d=ImageDraw.Draw(im)
f=ImageFont.truetype("public/fonts/Montserrat.ttf",28);f.set_variation_by_axes([700])
for i,(t,p) in enumerate(L):
    x=g+(i%5)*(w+g);y=g+(i//5)*(h+80)
    d.text((x,y),t,font=f,fill="#003070");im.paste(Image.open(p).convert("RGB").resize((w,h),1),(x,y+44))
im.save(K+"RCTrips_CHINAPLAS2027_Keyframes_v3_revised.jpg",quality=92)

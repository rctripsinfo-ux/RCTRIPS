// SHORT 38 "Useless squats? Your heels are lifting". Two-pose method, sprites from cut.py, black style and kit of short37. Voice 1 = narrator, voice 2 = H.
const cln=s=>s.toLowerCase().replace(/[^a-z0-9'-]/g,'');
function A(n,w,k=1){const l=LINES[n-1];if(!w)return l[0][1];for(const q of l)if(cln(q[0])==w&&--k==0)return q[1];throw Error('no word '+n+' '+w)}
const E=n=>{const l=LINES[n-1];return l[l.length-1][1]},SC=[],S=(a,b,fn,tr)=>SC.push({a,b,fn,tr:tr||'cut'});
const sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,q)=>a+(b-a)*q,ss=(a,d)=>sm((T-a)/d);
/** value over time: [[t,v],...] eased between the points */
const kv=K=>{if(T<=K[0][0])return K[0][1];for(let i=0;i<K.length-1;i++)if(T<K[i+1][0])return lp(K[i][1],K[i+1][1],sm((T-K[i][0])/(K[i+1][0]-K[i][0])));return K[K.length-1][1]};
const fr=(n,p)=>IM[n+(p<.5?'_a':'_b')];
/** two-pose timing: [[t,pose],...], pose 0 = start (hang / arms locked), 1 = end (chin over bar / bar on chest); switches at once */
const st=(K,snd)=>{let v=K[0][1];for(const[t,p]of K){if(T>=t)v=p;if(snd&&t>0)sfx(snd,t,.20)}return v};
/** steady reps from t0 every d seconds, starting with pose v0 */
const reps2=(t0,d,n,v0=0,snd)=>st(Array.from({length:n},(_,i)=>[t0+i*d,(i+v0)%2]),snd);
const tick=(x,y,s,r)=>{const q=pr(r,.22,back);if(T<r)return;sfx('es_ding',r,.22);c.save();c.translate(x,y);c.scale(q,q);c.fillStyle=G;c.beginPath();c.arc(0,0,s,0,7);c.fill();check(0,0,s*.95,W,pr(r+.04,.25),s*.22);c.restore()};
const jt=(p,col,r=15)=>{c.fillStyle='#000';c.beginPath();c.arc(p[0],p[1],r+5,0,7);c.fill();c.fillStyle=col;c.beginPath();c.arc(p[0],p[1],r,0,7);c.fill()};
const line=(p,q,col,lw,d)=>{c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';if(d)c.setLineDash(d);c.beginPath();c.moveTo(...p);c.lineTo(...q);c.stroke();c.setLineDash([]);c.lineCap='butt'};
const cam=(z,x,y)=>{c.translate(x,y);c.scale(z,z);c.translate(-x,-y)};
const topdark=(y0,y1)=>{const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'#000');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,1080,y1)};


const ring2=(x,y,r,col,t0,lw=12)=>{const q=pr(t0,.28);if(q<=0)return;c.save();c.shadowColor=col;c.shadowBlur=22;c.strokeStyle=col;c.lineWidth=lw;c.beginPath();c.arc(x,y,r*(1.25-.25*q)*(1+.02*Math.sin(T*8)),-1.57,-1.57+6.283*q);c.stroke();c.restore()};
const pop=(x,y,s,parts,t0,o={})=>{if(T<t0)return;const q=eo(cl((T-t0)/.18));if(o.s)sfx(o.s,t0,o.v||.45);c.save();c.translate(x,y+(1-q)*26);c.scale(.86+.14*q,.86+.14*q);al(cl((T-t0)/.10)*(o.out?1-cl((T-o.out)/.12):1),()=>text(0,0,s,'A',parts,{stroke:s*.12}));c.restore()};
/** squat: toe tip and sole always on the same point (X,Y). up = heels lifted */
const TOE=[475,1524],DU=[28,21];
function squat(up,X,Y,k,a=1){const i=IM[up?'sq_up':'sq_flat'],d=up?DU:[0,0];al(a,()=>c.drawImage(i,X-(TOE[0]-d[0])*k,Y-(TOE[1]-d[1])*k,i.width*k,i.height*k));return(u,v)=>[X+(u-TOE[0])*k,Y+(v-TOE[1])*k]}
const HEEL=[192,1412],KNEE=[565,1062],ANK=[285,1345];
const ground=(y,col='#6b6e76',x0=60,x1=1020)=>{c.fillStyle=col;c.fillRect(x0,y,x1-x0,7)};
/** a floor with depth: both feet stand on it, dark contact shadows under what really touches */
const floor=(Y,k,o={})=>{const h0=62*k,h1=(o.h1||95)*k,g=c.createLinearGradient(0,Y-h0,0,Y+h1);g.addColorStop(0,'#3b3e46');g.addColorStop(.45,'#2a2c33');g.addColorStop(1,'#08080a');c.fillStyle=g;c.fillRect(o.x0??0,Y-h0,(o.x1??1080)-(o.x0??0),h0+h1);c.fillStyle='#565a64';c.fillRect(o.x0??0,Y-h0,(o.x1??1080)-(o.x0??0),3)};
const contact=(x0,x1,y,h)=>{c.save();c.translate((x0+x1)/2,y);c.scale((x1-x0)/2,h);const g=c.createRadialGradient(0,0,.2,0,0,1);g.addColorStop(0,'rgba(0,0,0,.95)');g.addColorStop(.75,'rgba(0,0,0,.75)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()};
/** squat standing on the floor: only the front of the feet touches when the heels are up */
function squatF(up,X,Y,k,a=1){const p=(u,v)=>[X+(u-TOE[0])*k,Y+(v-TOE[1])*k];const n=up?[[305,505,1524],[355,535,1500]]:[[128,500,1524],[300,535,1476]];for(const[u0,u1,v]of n)contact(p(u0,v)[0],p(u1,v)[0],p(0,v)[1]-2*k,17*k);return squat(up,X,Y,k,a)}
/** knee-to-wall: a start, b knee on the wall + heel down, c knee on the wall + heel up. Same toe tip, same wall for all three */
const KT={a:[954,1239],b:[984,1239],c:[982,1236]},GAP=72;
function kw(n,X,Y,k){const i=IM['kw_'+n],t=KT[n],p=(u,v)=>[X+(u-984)*k,Y+(v-1239)*k];const s=n=='c'?[880,992]:[772,992];contact(p(s[0],0)[0],p(s[1],0)[0],Y-2*k,13*k);contact(p(50,0)[0],p(180,0)[0],Y-2*k,11*k);c.drawImage(i,X-t[0]*k,Y-t[1]*k,i.width*k,i.height*k);return p}
/** whole test set: floor, figure, wall in front of nothing, always at toe + GAP */
function kset(n,X,Y,k,o={}){floor(Y,k);const p=kw(n,X,Y,k);wall(X+GAP*k,o.top??430,Y+4);return p}
const KKN={a:[938,785],b:[1040,790],c:[1040,785]},KHL={b:[795,1185],c:[800,1130]};
const wall=(x,y0,y1,a=1)=>al(a,()=>{const g=c.createLinearGradient(x,0,1080,0);g.addColorStop(0,'#8b8f98');g.addColorStop(.12,'#5d6069');g.addColorStop(1,'#33353b');c.fillStyle=g;c.fillRect(x,y0,1080-x,y1-y0);c.fillStyle='#d9dce2';c.fillRect(x,y0,6,y1-y0)});
/** speech bubble with a tail to the mouth */
const bubble=(x,y,w,h,parts,s,to,t0,out=99)=>{const q=pr(t0,.22,back);if(T<t0)return;sfx('pop',t0,.4);al(cl((T-t0)/.08)*(1-cl((T-out)/.12)),()=>{c.save();c.translate(to[0],to[1]);c.scale(q,q);c.translate(-to[0],-to[1]);c.fillStyle='#fff';c.beginPath();const u=to[1]<y?-1:1;c.moveTo(x-w*.30,y+u*h*.42);c.lineTo(to[0],to[1]);c.lineTo(x-w*.08,y+u*h*.42);c.fill();rr(x-w/2,y-h/2,w,h,46);c.fill();F(s,'A');text(x,y+4,s,'A',parts);c.restore()})};

// ---------------- times
const t2=A(1,'your',2)-.12,t3=A(2)-.14,t4=A(3)-.12,tq=A(3,'try')-.14,t5=A(4)-.12,zi=A(1,'lift')-.06;

// 1 HOOK: the heels pop up, then straight to the heel
S(0,zi,()=>{const up=st([[0,0],[.22,1]],'click_soft'),floorP=floor(1690,1.07),P=squatF(up,533,1690,1.07);
 sfx('es_impact',.03,.5);const h=P(...HEEL);if(up){ring2(h[0]+10,h[1]+18,118,R,.24);arrow(h[0]-118,h[1]+110,h[1]-60,R,.30,null,{lw:24})}
 pop(540,158,128,[['USELESS',W]],-.05);pop(540,312,170,[['SQUATS?',Y]],.0)});
S(zi,t2,()=>{const up=st([[zi,1],[zi+.52,0],[zi+.92,1]],'click_soft'),k=2.25,_=floor(1400,k,{h1:150}),P=squatF(up,880,1400,k),h=P(...HEEL);sfx('whoosh_fast',zi,.35);
 if(up){const x=h[0]+12;c.save();c.globalAlpha=.30;c.fillStyle=R;const b=P(330,1522);c.beginPath();c.moveTo(h[0]+6,h[1]+4);c.lineTo(...b);c.lineTo(h[0]+6,1400);c.fill();c.restore();ring2(h[0]+40,h[1]+10,215,R,zi+.04,16);arrow(h[0]-108,1396,h[1]-70,R,zi+.10,null,{lw:32})}
 topdark(470,600);pop(540,250,176,[['HEELS',W]],zi+.02,{s:'es_thud'});pop(540,440,190,[['LIFTING?',R]],zi+.10)});

// 2 ANKLE: quick push into the joint
S(t2,t3,()=>{const q=eo(cl((T-t2)/.55)),k=lp(.98,1.30,q)+.02*(T-t2),J=[254,1100],X=lp(480,440,q),Y=lp(1240,1210,q),Y0='#FFC629',i=IM.ankle;c.drawImage(i,X-J[0]*k,Y-J[1]*k,i.width*k,i.height*k);sfx('whoosh_soft',t2,.35);
 const g=c.createRadialGradient(X,Y,10,X,Y,190*k);g.addColorStop(0,'rgba(255,80,40,.85)');g.addColorStop(.5,'rgba(255,60,40,.45)');g.addColorStop(1,'rgba(255,60,40,0)');al(pr(t2+.25,.3)*(.78+.22*Math.sin(T*7)),()=>{c.fillStyle=g;c.fillRect(0,0,1080,1920)});ring2(X,Y,150*k*.8,O,t2+.30,14);
 const a=A(1,'ankles')+.06;if(T>a){ // the shin axis swings forward round the centre of the joint: that is the movement
  sfx('swish',a,.35);const a0=-1.406,sw=.5-.5*Math.cos(cl((T-a)/.75)*Math.PI),a1=a0+.36*sw,L=600,at=(r,g)=>[X+r*Math.cos(g),Y+r*Math.sin(g)];al(pr(a,.15),()=>{line(at(70,a0),at(L,a0),'rgba(255,255,255,.75)',7,[20,16]);
   c.fillStyle='rgba(255,198,41,.20)';c.beginPath();c.moveTo(X,Y);c.arc(X,Y,L-40,a0,a1);c.fill();line(at(70,a1),at(L,a1),Y0,12);if(sw>.05)arc(X,Y,L-90,L-90,a0,a0+.36,Y0,sw,18);jt([X,Y],Y0,20)})}
 topdark(400,520);pop(540,232,168,[['ANKLE',CY]],A(1,'ankles')-.14,{s:'es_thud'});pop(540,400,150,[['MOBILITY',W]],A(1,'ankles')+.06);
 const b=A(1,'holding')-.10;if(T>b){const s=70,w=560;al(pr(b,.18),()=>{rr(540-w/2,1590,w,124,30);c.fillStyle='rgba(0,0,0,.9)';c.fill();c.strokeStyle=R;c.lineWidth=6;c.stroke();text(540,1656,s,'A',[['HOLDING YOU BACK?',R]])});sfx('click_soft',b,.4)}});

// 3 TWO VOICES: camera goes into the knee he blames, then slides down the shin to the ankle
S(t3,tq,()=>{const z1=A(2,'i',2)-.05,mv=eio(cl((T-A(3,'not')+.30)/.62)),in1=eio(cl((T-z1)/.55)),K=[KNEE[0]-DU[0]-6,KNEE[1]],N=[ANK[0]+6,ANK[1]+20];
 const k=lp(1.07,2.05,in1)+.10*mv,fx=lp(lp(481,K[0],in1),N[0],mv),fy=lp(lp(1005,K[1],in1),N[1],mv),X=540+(TOE[0]-fx)*k,Yy=lp(lp(1135,1080,in1),1080,mv)+(TOE[1]-fy)*k;
 floor(Yy,k,{h1:150});const P=squatF(1,X,Yy,k),kn=P(KNEE[0],KNEE[1]),an=P(...ANK);sfx('whoosh_soft',t3,.3);sfx('whoosh_fast',z1,.28);
 const f=[lp(kn[0],an[0],mv),lp(kn[1],an[1],mv)],g=c.createRadialGradient(...f,150*k*.7,...f,430*k*.7);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.60)');al(in1,()=>{c.fillStyle=g;c.fillRect(0,0,1080,1920)});
 const hot=A(2,'bad')-.16;al(1-cl(mv*2),()=>{glow(kn,125*k*.75,125*k*.75,'#ff5a4a',pr(hot,.2)*.9*pulse(1.2));ring2(kn[0],kn[1],130*k*.72,R,hot,15)});
 topdark(330,470);bubble(600,300,760,250,[['BAD ',DK],['KNEES?',R]],150,[250,84],A(2,'bad')-.22,t4-.02);
 if(T>t4)pop(540,270,184,[['MAYBE ',W],['NOT',Y]],t4+.02,{s:'es_thud'});
 if(mv>0){sfx('whoosh_swipe',A(3,'not')-.30,.35);const a0=P(KNEE[0]-60,KNEE[1]+95),b0=[lp(a0[0],an[0]+105*k*.62,mv),lp(a0[1],an[1]-125*k*.62,mv)];c.save();c.shadowColor=Y;c.shadowBlur=20;line(a0,b0,Y,20);if(mv>.12){const d=Math.atan2(an[1]-125*k*.62-a0[1],an[0]+105*k*.62-a0[0]);c.translate(...b0);c.rotate(d);c.fillStyle=Y;c.beginPath();c.moveTo(-14,-48);c.lineTo(70,0);c.lineTo(-14,48);c.fill()}c.restore()}
 const e=A(3,'not')+.30;ring2(an[0],an[1],150*k*.62,Y,e,16);if(T>e){const w=470;al(pr(e+.05,.15),()=>{rr(540-w/2,1560,w,130,30);c.fillStyle='rgba(0,0,0,.9)';c.fill();c.strokeStyle=Y;c.lineWidth=6;c.stroke();text(540,1628,84,'A',[['THE ANKLE?',Y]])})}});

// ---- the test. One set for scenes 4-8: toe tip, wall, floor and camera height never change inside a shot
const FULL={X:864,Y:1640,k:.88},CLOSE={X:760,Y:1560,k:1.72};
const t6=A(4,'can')-.14,t7=A(5)-.12,t8=A(6)-.12,t9=A(7)-.12,t10=A(8)-.12,t11=A(9)-.12;
// 4 QUICK ANKLE TEST
S(tq,t5,()=>{const{X,Y,k}=FULL;kset('a',X,Y,k,{top:520});sfx('whoosh_fast',tq,.3);topdark(430,510);pop(540,196,140,[['QUICK',W]],tq+.04,{s:'pop',v:.5});pop(540,350,150,[['ANKLE TEST',CY]],A(3,'quick')-.05,{s:'es_thud'});clock(170,860,104,.10+.55*cl((T-tq)/2),'','',tq+.30,null,{})});

// 5 ABOUT 4 INCHES
S(t5,t6,()=>{const k=2.55,X=745,Yy=1330,p=kset('a',X,Yy,k,{top:500}),w=X+GAP*k;sfx('whoosh_fast',t5,.3);
 const a=A(4,'about')-.12,q=eo(cl((T-a)/.35));if(T<a+.1)ring2(p(955,0)[0],p(0,1200)[1],120,'#FFC629',A(4,'toes')-.10,12);
 if(T>a){sfx('swish',a,.4);const y=Yy+112;for(const x of[X,w])line([x,Yy-150],[x,y+40],'#FFC629',6,[14,12]);const m=(X+w)/2,h=(w-X)/2*q;line([m-h,y],[m+h,y],'#FFC629',16);if(q>.9)for(const d of[-1,1]){c.fillStyle='#FFC629';c.beginPath();c.moveTo(m+d*h,y);c.lineTo(m+d*(h-34),y-26);c.lineTo(m+d*(h-34),y+26);c.fill()}
  pop(m-150,y+130,118,[['ABOUT 4 INCHES','#FFC629']],A(4,'four')-.14,{s:'es_thud'});const e=A(4,'inches')+.18;if(T>e)al(pr(e,.18),()=>{rr(m-150-118,y+212,236,82,41);c.fillStyle='#111114';c.fill();c.strokeStyle='#8b8d94';c.lineWidth=4;c.stroke();text(m-150,y+255,46,'M',[['10 CM',W]])})}
 topdark(400,520);pop(540,196,140,[['TOES',W]],t5+.04);pop(540,350,150,[['FROM THE WALL',CY]],A(4,'from')-.12,{s:'pop_soft'})});

// 6 KNEE TO WALL, HEEL DOWN
{const tc=A(4,'without')-.12,a1=A(4,'touch')-.02;
S(t6,tc,()=>{const n=st([[t6,0],[a1,1]],'click_soft'),{X,Y,k}=FULL,p=kset(n?'b':'a',X,Y,k,{top:520});sfx('whoosh_soft',t6,.3);const kn=p(...KKN.a),ww=X+GAP*k;
 if(!n)harrow(kn[0]+10,ww-6,kn[1]+4,G,t6+.22,null);else ring2(ww-34,p(0,795)[1],84,G,a1+.02,12);
 topdark(430,510);pop(540,196,140,[['KNEE',W]],A(4,'knee')-.14,{s:'pop_soft'});pop(540,350,150,[['TO THE WALL?',CY]],A(4,'touch')-.10,{s:'es_thud'})});
S(tc,t7,()=>{const n=st([[tc,0],[tc+.42,1]],'click_soft'),{X,Y:Yy,k}=CLOSE,p=kset(n?'b':'a',X,Yy,k),ww=X+GAP*k;sfx('whoosh_fast',tc,.3);const hd=p(n?800:830-30,1205),kn=p(...KKN.a);
 if(!n)harrow(kn[0]+14,ww-6,kn[1]+6,G,tc+.05,null);line([p(770,0)[0],Yy+14],[X+6,Yy+14],G,14);ring2(hd[0],hd[1],112,G,A(4,'heel')-.16,15);if(T>A(4,'heel')+.25)tick(hd[0]-150,hd[1]-120,50,A(4,'heel')+.25);
 topdark(430,540);pop(540,196,140,[['KEEP HEEL',W]],tc+.04,{s:'es_thud'});pop(540,360,180,[['DOWN',G]],A(4,'heel')-.14,{s:'pop_soft'})})}

// 7 the failed version, then the two feet next to each other
{const tm=A(5,'ankle')-.12;
S(t7,tm,()=>{const n=st([[t7,0],[t7+.26,1]],'click_soft'),{X,Y:Yy,k}=CLOSE,p=kset(n?'c':'a',X,Yy,k);sfx('es_error',t7+.28,.3);if(n){const h=p(...KHL.c);ring2(h[0],h[1],125,R,t7+.28,16);arrow(h[0]-165,Yy-4,h[1]-30,R,t7+.32,null,{lw:28})}
 topdark(430,540);pop(540,196,140,[['HEEL',W]],t7+.02);pop(540,360,180,[['LIFTS?',R]],t7+.22,{s:'es_thud'})});
S(tm,t8,()=>{const row=(n,y0,col,parts,ok,t0)=>{const h=640,k=1.62,X=700,Yy=y0+h-70;c.save();rr(30,y0,1020,h,34);c.clip();c.fillStyle='#000';c.fillRect(0,y0,1080,h);floor(Yy,k,{h1:60});const p=kw(n,X,Yy,k);wall(X+GAP*k,y0,Yy+4);const g=c.createLinearGradient(0,y0,0,y0+150);g.addColorStop(0,'rgba(0,0,0,.8)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,y0,1080,150);
  const q=p(...KHL[n]);ring2(q[0],q[1]+(ok?14:0),104,col,t0+.12,14);c.restore();rr(30,y0,1020,h,34);c.strokeStyle=col;c.lineWidth=8;c.stroke();const w=txtW(parts,96,'A')+70;rr(54,y0+28,w,130,26);c.fillStyle='rgba(0,0,0,.92)';c.fill();text(54+w/2,y0+97,96,'A',parts);if(ok)tick(130,y0+h-110,54,t0+.3);else if(T>t0+.3){c.fillStyle=R;c.beginPath();c.arc(130,y0+h-110,54,0,7);c.fill();c.strokeStyle='#fff';c.lineWidth=14;c.lineCap='round';for(const d of[-1,1]){c.beginPath();c.moveTo(130-22,y0+h-110-22*d);c.lineTo(130+22,y0+h-110+22*d);c.stroke()}c.lineCap='butt'}};
 sfx('whoosh_soft',tm,.3);row('b',420,G,[['HEEL DOWN',G]],1,tm);const t=A(5,'mobility')-.05;if(T>t){sfx('es_thud',t,.35);row('c',1090,R,[['HEEL UP',R]],0,t)}pop(540,250,128,[['ANKLE ',CY],['MOBILITY?',W]],tm+.04)})}

// 8 ANKLE ROCKS: slow, only the two drawings
S(t8,t9,()=>{const a=t8+.30,d=.62,n=reps2(a,d,6,1,'click_soft'),on=T<a?0:n,{X,Y:Yy,k}={X:745,Y:1600,k:1.36},p=kset(on?'b':'a',X,Yy,k),ww=X+GAP*k,cnt3=T<a?0:Math.min(3,1+Math.floor((T-a)/(2*d)));sfx('whoosh_soft',t8,.3);
 const J=p(845,1122),r=395*k*.9;{const f=on?1:-1,a0=-1.50,a1=-1.02;c.save();c.shadowColor=CY;c.shadowBlur=14;arc(J[0],J[1],r,r,f>0?a0:a1,f>0?a1:a0,CY,1,16);c.restore();jt(J,CY,18)}
 line([p(770,0)[0],Yy+12],[X+4,Yy+12],G,12);
 const cx=(ww+1080)/2+4,cy=790;c.fillStyle='rgba(0,0,0,.82)';c.beginPath();c.arc(cx,cy,102,0,7);c.fill();c.strokeStyle='#3a3c44';c.lineWidth=16;c.beginPath();c.arc(cx,cy,88,0,7);c.stroke();c.strokeStyle='#FFC629';c.lineCap='round';c.beginPath();c.arc(cx,cy,88,-1.571,-1.571+6.283*Math.max(.001,cnt3/10));c.stroke();c.lineCap='butt';text(cx,cy-10,86,'A',[[String(cnt3),W]]);text(cx,cy+46,24,'M',[['OF 10','#a9abb3']]);
 topdark(430,540);pop(540,196,140,[['10 ',Y],['SLOW REPS',W]],A(6,'10')-.12,{s:'es_thud'});pop(540,356,160,[['PER SIDE',CY]],A(6,'per')-.12,{s:'es_thud'})});

// 9 RETEST: same camera as the hook, heels stay down
S(t9,t10,()=>{const n=st([[t9,0],[t9+.52,1]],'click_soft'),X=533,Yy=1690,k=1.07;floor(Yy,k);
 if(!n){const i=IM.stand,p=u=>X+(u-652)*k;contact(p(395),p(662),Yy-2,16);c.drawImage(i,X-652*k,Yy-1559*k,i.width*k,i.height*k)}else{const P=squatF(0,X,Yy,k),h=P(195,1455),f=A(7,'heels')-.08;c.save();c.shadowColor=G;c.shadowBlur=20;line([P(140,0)[0],Yy+16],[lp(P(140,0)[0],P(480,0)[0],eo(cl((T-f)/.35))),Yy+16],G,16);c.restore();if(T>f){ring2(h[0],h[1],118,G,f,14);sfx('es_chime',f+.1,.3)}if(T>A(7,'flat')+.1)tick(880,1440,92,A(7,'flat')+.1)}
 sfx('whoosh_soft',t9,.3);if(T<A(7,'heels')-.12)n?bubble(700,250,440,210,[['WHOA!',DK]],130,[372,520],t9+.05):bubble(830,130,420,190,[['WHOA!',DK]],130,[520,330],t9+.05);else topdark(300,330);pop(540,150,120,[['HEELS',W]],A(7,'heels')-.10,{s:'pop_soft'});pop(540,300,170,[['FLAT!',G]],A(7,'flat')-.12,{s:'es_thud'})});

// 10 + 11 same two drawings side by side, heel close-ups below; then the question
const pair=(ask)=>{const k=.545,Yy=1130;for(const[s,up,col]of[[0,1,R],[1,0,G]]){const x0=s*540;c.save();c.beginPath();c.rect(x0,430,540,1500);c.clip();floor(Yy,k,{x0:x0+14,x1:x0+526,h1:60});const X=x0+272,P=squatF(up,X,Yy,k),h=P(...(up?HEEL:[195,1450]));ring2(h[0]+4,h[1]+6,62,col,t10+.18,9);
  if(!ask){const cx=x0+270,cy=1470,r=218;c.save();c.beginPath();c.arc(cx,cy,r,0,7);c.clip();c.fillStyle='#000';c.fillRect(x0,cy-r,540,2*r);const kk=1.18,yy=cy+118;floor(yy,kk,{x0,x1:x0+540,h1:110});squatF(up,cx+(475-315)*kk,yy,kk);c.restore();c.strokeStyle=col;c.lineWidth=12;c.beginPath();c.arc(cx,cy,r,0,7);c.stroke()}
  c.restore();rr(x0+14,452,512,ask?800:1260,30);c.strokeStyle=col;c.lineWidth=8;c.stroke()}};
S(t10,t11,()=>{pair(0);sfx('whoosh_soft',t10,.3);topdark(300,440);pop(540,170,130,[['BETTER',W]],t10+.03);const w=A(8,'control')-.14;if(T<w)pop(540,326,150,[['ANKLE MOBILITY',CY]],A(8,'ankle')-.12,{s:'pop_soft'});else pop(540,326,170,[['CONTROL',G]],w,{s:'es_thud'})});
S(t11,99,()=>{pair(1);topdark(300,440);pop(540,170,120,[['DO YOUR',W]],t11+.03,{s:'pop_soft'});pop(540,322,150,[['HEELS LIFT?',Y]],A(9,'heels')-.10,{s:'es_thud'});
 const b=(x,t,col,t0)=>{if(T<t0)return;sfx('pop',t0,.5);const q=pr(t0,.22,back);c.save();c.translate(x,1420);c.scale(q,q);rr(-215,-110,430,220,50);c.fillStyle=col;c.fill();text(0,6,150,'A',[[t,'#fff']]);c.restore()};b(270,'YES',R,A(9,'yes')-.12);b(810,'NO',G,A(9,'no')-.10);const k=A(9,'comment')-.10;if(T>k)al(pr(k,.18),()=>text(540,1640,70,'A',[['COMMENT BELOW','#c9ccd2']]))});

function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

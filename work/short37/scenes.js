// SHORT 37 "Why Big Muscles Don't Always Mean More Strength". Black style of short31. TWO-POSE METHOD: every exercise = 2 untouched drawings (poses.py), hard switch. A(line,'word') = second the word is spoken.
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
/** pull-up sprite: bar at y, body centre at x, scale k, clipped to [x0,x1] */
function pull(w,x,y,k,p,o={}){const i=fr(w+'_pull',p);al(o.a??1,()=>{c.beginPath();c.rect(o.x0??0,0,(o.x1??1080)-(o.x0??0),1920);c.clip();c.drawImage(i,x-468*k,y-300*k,i.width*k,i.height*k)})}
const barFull=(y,k,x0=0,x1=1080)=>{const r=12*k,g=c.createLinearGradient(0,y-r,0,y+r);for(const[s,v]of[[0,60],[.1,120],[.32,235],[.45,250],[.65,150],[.9,70],[1,40]])g.addColorStop(s,`rgb(${v},${v},${v})`);c.fillStyle=g;c.fillRect(x0,y-r,x1-x0,2*r)};
/** bench sprite: x,y = bar centre with straight arms */
const HUB={h:[469,166],b:[510,129]},BJ={h:{S:[[432,640],[395,680]],E:[[489,479],[488,765]],H:[[469,166],[463,499]]}};
function bench(w,x,y,k,p,o={}){const i=fr(w+'_bench',p);al(o.a??1,()=>c.drawImage(i,x-HUB[w][0]*k,y-HUB[w][1]*k,i.width*k,i.height*k));return(u,v)=>[x+(u-HUB[w][0])*k,y+(v-HUB[w][1])*k]}
const joints=p=>p<.5?{S:[437,630],E:[489,479],W:[485,338],H:[469,166]}:{S:[395,684],E:[488,765],W:[478,655],H:[463,499]};
const still=(n,x,foot,k,o={})=>{const i=IM[n],b={h_stand:[300,1025],b_stand:[468,1574]}[n],br=1+.005*Math.sin(T*3+(o.ph||0));al(o.a??1,()=>c.drawImage(i,x-b[0]*k,foot-b[1]*k*br,i.width*k,i.height*k*br))};
const tick=(x,y,s,r)=>{const q=pr(r,.22,back);if(T<r)return;sfx('es_ding',r,.22);c.save();c.translate(x,y);c.scale(q,q);c.fillStyle=G;c.beginPath();c.arc(0,0,s,0,7);c.fill();check(0,0,s*.95,W,pr(r+.04,.25),s*.22);c.restore()};
const jt=(p,col,r=15)=>{c.fillStyle='#000';c.beginPath();c.arc(p[0],p[1],r+5,0,7);c.fill();c.fillStyle=col;c.beginPath();c.arc(p[0],p[1],r,0,7);c.fill()};
const line=(p,q,col,lw,d)=>{c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';if(d)c.setLineDash(d);c.beginPath();c.moveTo(...p);c.lineTo(...q);c.stroke();c.setLineDash([]);c.lineCap='butt'};
const cam=(z,x,y)=>{c.translate(x,y);c.scale(z,z);c.translate(-x,-y)};
const topdark=(y0,y1)=>{const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'#000');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,1080,y1)};

// ---------------- times
const t1=0,t2=A(2)-.12,t3=A(3)-.12,t4=A(4)-.12,t5=A(5)-.12,tb=A(5,'bench')-.10,tf=A(5,'flip')-.10,t6=A(6)-.12,tT=A(6,'but')-.06,tL=A(6,'leverage')-.10,tP=A(6,'practice')-.15,t7=A(7)-.12,tw=A(7,'performing')-.14,tn=A(7,"aren't")-.10,t8=A(8)-.12;

// 1 HOOK: whole question at once; wide = who is up, close = chin over the bar against stuck under it
const hookHead=()=>{const q=back(cl((T-.02)/.2)),k=.8+.2*q;al(cl((T-.02)/.08),()=>{c.save();c.translate(540,300);c.scale(k,k);text(0,-92,150,'A',[['SMALLER, BUT',W]],{stroke:18});text(0,92,206,'A',[['STRONGER?',Y]],{stroke:20});c.restore()})};
{const cu=1.22;S(t1,cu,()=>{const pb=st([[0,0],[.20,1],[.62,0],[1.0,1]],'click_soft'),ph=st([[0,0],[.62,1]]);
 pull('h',268,800,.90,ph,{x0:0,x1:534});pull('b',812,800,.86,pb,{x0:546,x1:1080});sfx('es_impact',.02,.55);sfx('hammer',.05,.22);sfx('stretch',.5,.16);topdark(450,540);hookHead()});
S(cu,t2,()=>{const z=0,pb=st([[cu,0],[cu+.38,1],[cu+.80,0],[cu+1.10,1]],'click_soft'),ph=0;
 pull('h',272,850,1.10+z,ph,{x0:0,x1:534});pull('b',812,850,1.02+z,pb,{x0:546,x1:1080});sfx('whoosh_fast',cu,.28);sfx('strain_grunt',cu+.15,.16);const g=c.createLinearGradient(0,1560,0,1920);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(0,1560,1080,360);topdark(450,560);hookHead()})}

// 2 TWO GUYS on two scales
const lcd=(x,y,w,to,r,col,on)=>{const v=Math.round(to*cl((T-r)/.55));const g=c.createLinearGradient(0,y,0,y+120);g.addColorStop(0,'#3a3d44');g.addColorStop(1,'#15161a');c.fillStyle=g;rr(x-w/2,y,w,112,22);c.fill();c.strokeStyle=on?col:'#5a5d66';c.lineWidth=4;c.stroke();rr(x-118,y+18,236,78,12);c.fillStyle='#07130d';c.fill();text(x,y+59,60,'A',[[T<r?'0.0':v+'.0',T<r?'#3d5a4a':W],[' KG','#8a9a91']])};
{const o=A(2,'one')-.12,th=A(2,'the')-.10,a=A(2,'90')-.34,b=A(2,'60')-.40,en=E(2)-.12;
const two=(q,la,lb)=>{c.save();c.translate(-(1-q)*260,0);still('h_stand',282,1560,1.17);c.restore();c.save();c.translate((1-q)*260,0);still('b_stand',818,1560,.705,{ph:1});c.restore();lcd(276,1566,490,90,la,W,T>la);lcd(818,1566,440,60,lb,W,T>lb)};
S(t2,o,()=>{two(eo(cl((T-t2)/.26)),99,99);sfx('whoosh_soft',t2,.3);head(540,236,124,[['THESE ',W],['TWO GUYS',Y]],A(2,'these')-.25,null)});
/** close-up on the scale: body, big weight, readable display */
const close=(n,k,x0,top,num,r,t0)=>{const i=IM[n],z=k*(1+.035*ss(t0,2.2));c.drawImage(i,540-x0*z,560-top*z,i.width*z,i.height*z);const g=c.createLinearGradient(0,1180,0,1470);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(0,1180,1080,740);
 const on=T>r,Y0=1440;c.fillStyle='#1b1d22';rr(150,Y0,780,250,44);c.fill();c.strokeStyle=on?W:'#5a5d66';c.lineWidth=7;c.stroke();rr(210,Y0+42,660,166,24);c.fillStyle='#07130d';c.fill();const v=on?Math.min(num,Math.round(num*cl((T-r)/.12))):0;text(540,Y0+130,140,'A',[[v+'.0',on?W:'#3d5a4a'],[' KG','#8a9a91']]);
 sfx('whoosh_fast',t0,.28);if(on){sfx('es_impact',r+.02,.5);const q=1+(1-eo(cl((T-r)/.16)))*.5;c.save();c.translate(540,300);c.scale(q,q);al(cl((T-r)/.07),()=>text(0,0,250,'A',[[num+' KG',Y]],{stroke:24}));c.restore()}};
S(o,th,()=>close('h_cross',1.32,472,90,90,a,o));S(th,en,()=>close('b_stand',1.32,468,45,60,b,th));
S(en,t3,()=>{two(1,0,0);sfx('whoosh_fast',en,.25);text(276,276,176,'A',[['90 KG',W]],{stroke:18});text(818,276,176,'A',[['60 KG',W]],{stroke:18})})}

// 3 THIRTY EXTRA KILOS: his own body, no plates
S(t3,t4,()=>{const e=A(3,'has')-.05,m=A(3,'30')-.42,s=A(3,'30')-.08,li=A(3,'to')-.02,tr=0;
 c.save();c.translate(0,tr);const ph=st([[t3,0],[li+.46,1]]),pb=st([[t3,0],[li,1],[li+.36,0],[li+.70,1]],'click_soft');
 const dm=kv([[A(3,'bigger')-.15,1],[A(3,'bigger')+.1,.4],[li-.25,.4],[li,1]]);
 pull('h',270,810,.76,ph,{x0:0,x1:530});pull('b',812,810,.76,pb,{x0:550,x1:1080,a:dm});
 const up=(x,col,n,r)=>{for(let j=0;j<n;j++)arrow(x,1610-j*0,1370,col,r,null,{lw:20,bob:1})};
 up(500,R,1,li-.1);up(1030,W,1,li-.1);c.restore();
 topdark(500,560);
 // numbers travel into the sum
 const q=ss(m,.34),n9=pr(A(3,'pull-up')-.25,.25),n6=pr(A(3,'pull-up')-.10,.25),y=lp(600,250,q),sz=lp(120,136,q);sfx('pop_soft',A(3,'pull-up')-.25,.35);sfx('whoosh_swipe',m,.3);
 al(n9,()=>text(lp(270,165,q),y,sz,'A',[['90',W],[q<.5?' KG':'',W]]));al(n6*lp(dm,1,q),()=>text(lp(812,455,q),y,sz,'A',[['60',W],[q<.5?' KG':'',W]]));
 al(ss(m+.2,.16),()=>{text(312,250,136,'A',[['−',W]]);text(604,250,136,'A',[['=',W]])});
 if(T>s){const k=1+(1-eo(cl((T-s)/.18)))*.7;sfx('es_impact',s,.6);c.save();c.translate(858,250);c.scale(k,k);al(cl((T-s)/.08),()=>text(0,0,150,'A',[['30 KG',R]]));c.restore();
  head(540,424,104,[['EXTRA ',R],['TO LIFT',W]],A(3,'extra')-.05,null)}
});

// 4 PRACTICE: three sessions, three framings
{const r0=t4,d=(t5-t4)/3,F=[[1.12,540,800],[1.62,540,900],[1.22,540,830]];
for(let s=0;s<3;s++)S(r0+s*d,s==2?t5:r0+(s+1)*d,()=>{const a=r0+s*d,[k,x,y]=F[s],last=s==2;const p=st(last?[[a,0],[a+.40,1]]:[[a,0],[a+.40,1],[a+.86,0]],'click_soft');
 const zz=last?1+9*Math.pow(cl((T-(t5-.26))/.26),2.2):1;cam(zz,540,y);pull('b',x,y,k,p);cam(1/zz,540,y);
 sfx('whoosh_fast',a,s?.28:.2);sfx('hammer',a+.03,.12);
 topdark(330,s==1?560:520);al(1-cl((T-(t5-.3))/.12),()=>{
 const pq=A(4,'practises')-.12;head(540,230,130,[['MORE ',W]],r0+.18,null,{s:'pop_soft'});if(T>pq-.02)head(540,390,176,[['PRACTICE',G]],pq,null,{s:'es_thud'});
 for(let j=0;j<=s;j++){const X=230+j*310,Yy=1640;al(j<s?.75:pr(a,.2),()=>{rr(X-140,Yy-44,280,88,44);c.fillStyle='rgba(8,8,10,.92)';c.fill();c.strokeStyle=(j<s||T>a+.52)?G:'#8b8d94';c.lineWidth=5;c.stroke();text(X-22,Yy+2,36,'M',[['SESSION '+(j+1),W]]);});const tk=r0+j*d+.52;if(T>tk)tick(X+112,Yy-34,30,tk)}});
})}

// 5 bar becomes a barbell, then both bench. On FLIP they change places.
S(t5,tb,()=>{const y=960,q=ss(t5,.5),k=lp(10,1.9,eo(cl((T-t5)/.34)));barFull(y,k);
 const pl=(sx,r)=>{const z=eo(cl((T-r)/.20)),X=540+sx*lp(950,330,z);[[0,430,84],[96,340,60]].forEach(([dx,hh,ww])=>{const xx=X+sx*dx,g=c.createLinearGradient(xx-ww/2,0,xx+ww/2,0);g.addColorStop(0,'#17181b');g.addColorStop(.35,'#4a4d54');g.addColorStop(1,'#101113');c.fillStyle=g;rr(xx-ww/2,y-hh,ww,hh*2,16);c.fill();c.strokeStyle='#c9ccd2';c.lineWidth=4;c.stroke()});c.fillStyle='#b9bcc3';rr(X-sx*64-14,y-44,28,88,6);c.fill()};
 pl(-1,t5+.22);pl(1,t5+.40);sfx('crush',t5+.38,.18);sfx('es_thud',t5+.36,.5);sfx('hammer',t5+.56,.4);sfx('es_thud',t5+.54,.45);
 head(540,268,118,[['NOW THE ',W],['BENCH PRESS',Y]],A(5,'put')-.05,null)});
S(tb,t6,()=>{const f=eio(cl((T-tf)/.34)),k=.72,yT=640,yB=1320,D=860,ph=st([[tb,0],[tb+.42,1],[tb+.84,0],[tb+1.26,1],[tb+1.68,0],[tf-.20,1],[tf+.62,0]],'click_soft'),pb=st([[tb,1],[tb+.42,0],[tb+.84,1],[tb+1.26,0],[tb+1.68,1],[tf-.40,0]]),pc=1;
 // the board turns like a wheel: he rolls out at the top, H rolls up into first place, nobody crosses anybody
 c.save();c.beginPath();c.rect(0,430,1080,1490);c.clip();if(f>.5)al((f-.5)*1.9,()=>{const g=c.createRadialGradient(500,860,40,500,860,600);g.addColorStop(0,'rgba(255,198,41,.28)');g.addColorStop(1,'rgba(255,198,41,0)');c.fillStyle=g;c.fillRect(0,430,1080,900)});
 if(f<1)bench('b',372,yT+40-D*f,k*.96,pb);bench('h',352,lp(yB,yT,f),k,ph);if(f>0)bench('b',372,yB+40+D*(1-f),k*.96,pc,{a:.62});c.restore();
 sfx('whoosh_fast',tb,.25);sfx('hammer',tb+.55,.2);sfx('whoosh_big',tf-.05,.5);sfx('es_impact',tf+.30,.6);if(T>tf+.70)tick(960,640,58,tf+.70);
 topdark(420,470);head(540,268,118,[['BENCH ',W],['PRESS',Y]],tb-.5,A(5,'result')-.36);head(540,232,122,[['THE RESULT',W]],A(5,'result')-.10,null);if(T>A(5,'could')-.1)head(372,382,140,[['COULD',W]],A(5,'could')-.02,null,{s:'pop_soft'});if(T>tf-.02)head(732,382,176,[['FLIP',Y]],tf,null,{s:'es_thud'});
 });

// 6 MUSCLE SIZE: the reveal stays inside the same arm
S(t6,tT,()=>{const g=ss(t6,1.5),k=lp(1.0,1.10,g),x=1080-949*k+8,y=lp(430,360,g);const D=(n,a=1)=>al(a,()=>c.drawImage(IM[n],x,y,IM[n].width*k,IM[n].height*k));D('arm_skin');
 const r=t6+.22,q=eio(cl((T-r)/.62)),X=x+k*(980-990*q);if(q>0){c.save();c.beginPath();c.rect(X,0,1080-X,1920);c.clip();D('arm_in');c.restore();if(q<1){c.shadowColor=CY;c.shadowBlur=30;c.fillStyle=CY;c.fillRect(X-4,480,8,1500*k);c.shadowBlur=0}}
 sfx('magic',r,.22);sfx('whoosh_soft',t6,.25);const m=A(6,'matters')-.1;if(T>m)al(pr(m,.2),()=>{const P=[x+560*k,y+960*k];ring(P,190,CY,m,null,{ry:150,lw:8});});
 topdark(420,520);head(540,300,160,[['MUSCLE ',W],['SIZE',CY]],t6+.02,null,{s:'es_thud'})});

// 7 TECHNIQUE: bar path and joints on the real lift
S(tT,tL,()=>{const k=1.06,dn=tT+.42,up=dn+.52,p=st([[tT,0],[dn,1],[up,0]],'click_soft'),pt=bench('h',470,720,k,p),J=joints(p),s=pt(...J.S),e=pt(...J.E),h=pt(...J.H);
 const top=pt(469,166),bot=pt(463,499),Lx=top[0]+214*k,q=cl((T-tT-.05)/(dn-tT+.05)),u=ss(dn+.12,up-dn),y1=lp(top[1],bot[1],q);c.save();c.shadowColor=CY;c.shadowBlur=18;line([Lx,top[1]],[Lx-10*q,y1],CY,12);if(u>0)line([Lx-10,bot[1]],[lp(Lx-10,Lx+34,u),lp(bot[1],top[1],u)],CY,12);c.shadowBlur=0;jt(u>0?[lp(Lx-10,Lx+34,u),lp(bot[1],top[1],u)]:[Lx-10*q,y1],W,16);c.restore();
 const a=pr(tT+.15,.25);al(a,()=>{const w=pt(...J.W);line(s,e,CY,9);line(e,w,CY,9);line(w,h,CY,9);for(const v of[s,e,h])jt(v,CY,17)});
 sfx('swish',tT,.3);topdark(330,440);head(540,270,176,[['TECHNIQUE',CY]],A(6,'technique')-.16,null,{s:'es_thud'});if(T<A(6,'technique')-.16)head(540,270,120,[['BUT SO DO…',W]],tT+.02,null)});

// 8 LEVERAGE on the two real poses: how far the load line sits from the shoulder joint
S(tL,tP,()=>{const k=1.62,lng=T>tL+.36,p=lng?1:0,pt=bench('h',530,520,k,p),J=joints(p),s=pt(...J.S),e=pt(...J.E),w=pt(...J.W),h=pt(...J.H);
 c.fillStyle='rgba(0,0,0,.34)';c.fillRect(0,0,1080,1920);line(s,e,CY,14);line(e,w,CY,14);
 line(h,[h[0],s[1]+110],R,8,[18,16]);arrow(h[0],h[1]+30,h[1]+215,R,tL-.3,null,{lw:26});
 const y=s[1]+4;line([h[0],y],[s[0],y],Y,18);for(const x of[h[0],s[0]])line([x,y-34],[x,y+34],Y,10);jt(s,CY,26);jt(e,CY,22);jt(w,CY,18);
 sfx('whoosh_swipe',tL,.3);if(lng)sfx('es_thud',tL+.36,.4);const lab=(t,col)=>{F(76,'A');const m=c.measureText(t).width;rr(540-m/2-34,1600,m+68,124,24);c.fillStyle='rgba(0,0,0,.9)';c.fill();c.strokeStyle=col;c.lineWidth=6;c.stroke();text(540,1666,76,'A',[[t,col]])};lng?lab('LONGER LEVER = HARDER',Y):lab('SHORT LEVER',W);
 topdark(400,520);head(540,280,190,[['LEVER',W],['AGE',CY]],tL-.12,null,{s:'es_thud'})});

// 9 PRACTICE: everybody at his own lift
{const m=A(6,'practice')+.34;S(tP,m,()=>{const p=st([[tP,1],[tP+.28,0]],'click_soft');bench('h',420,830,.98,p);tick(900,1010,64,tP+.28);sfx('whoosh_fast',tP,.25);topdark(300,420);head(540,300,180,[['PRACTICE',G]],A(6,'practice')-.14,null,{s:'es_thud'})});
S(m,t7,()=>{const p=st([[m,0],[m+.28,1]],'click_soft');pull('b',540,830,1.2,p);sfx('whoosh_fast',m,.25);if(T>m+.3)tick(900,1190,64,m+.3);topdark(330,440);F(180,'A');text(540,300,180,'A',[['PRACTICE',G]],{stroke:18})})}

// 10 LOOKING STRONG / VERSUS / PERFORMING WELL
S(t7,tw,()=>{const k=lp(1.10,1.19,ss(t7,1.5)),i=IM.dbl,h=945*k,w=1680*k;c.drawImage(i,540-w*.5,1130-h*.5,w,h);topdark(470,540);sfx('whoosh_soft',t7,.3);head(540,240,122,[['LOOKING',W]],A(7,'looking')-.12,null);if(T>A(7,'strong')-.14)head(540,410,180,[['STRONG',Y]],A(7,'strong')-.12,null,{s:'es_thud'})});
S(tw,tn,()=>{const mid=1190;c.save();c.beginPath();c.rect(0,470,1080,mid-470-5);c.clip();bench('h',400,690,.72,st([[tw,1],[tw+.42,0]],'click_soft'));c.restore();c.save();c.beginPath();c.rect(0,mid+5,1080,800);c.clip();pull('b',540,1500,.98,st([[tw,0],[tw+.56,1]]));c.restore();c.fillStyle='#5a5d66';c.fillRect(0,mid-3,1080,6);
 tick(960,600,54,tw+.5);tick(960,mid+130,54,tw+.64);sfx('whoosh_fast',tw,.25);topdark(440,500);head(540,218,122,[['PERFORMING',W]],tw+.04,null);if(T>A(7,'well')-.14)head(540,372,156,[['WELL',G]],A(7,'well')-.12,null,{s:'es_thud'})});
S(tn,t8,()=>{const q=eo(cl((T-tn)/.28));c.save();c.translate(-(1-q)*200,0);still('h_stand',282,1740,1.13);c.restore();c.save();c.translate((1-q)*200,0);still('b_stand',812,1740,.68,{ph:1});c.restore();sfx('whoosh_soft',tn,.25);
 al(pr(tn+.02,.2),()=>text(540,200,116,'A',[['LOOKING STRONG',W]]));if(T>tn+.16)head(540,336,92,[['VERSUS',Y]],tn+.18,null,{s:'pop_soft'});if(T>A(7,'always')-.05)head(540,472,116,[['PERFORMING WELL',W]],A(7,'always')-.02,null,{s:'es_thud'})});

// 11 TAKEAWAY
S(t8,99,()=>{const z=1;cam(z,540,1100);const c1=1.15,a=t8,ph=st([[a,1],[a+.45,0],[a+.9,1],[a+1.35,0],[a+1.8,1],[a+2.25,0]]),pb=st([[a,0],[a+.45,1],[a+.9,0],[a+1.35,1],[a+1.8,0],[a+2.25,1]],'click_soft');
 pull('b',775,660,.55,pb);bench('h',330,1330,.70,ph);cam(1/z,540,1100);sfx('whoosh_soft',t8,.3);sfx('hammer',a+.6,.14);
 topdark(420,480);head(540,236,140,[['TRAIN FOR',W]],A(8,'train')-.06,null);const g=A(8,'what')-.08;if(T>g-.02)head(540,404,172,[['YOUR GOAL.',G]],g,null,{s:'es_impact'});});

function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

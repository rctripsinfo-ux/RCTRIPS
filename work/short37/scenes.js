// SHORT 37 "Why Big Muscles Don't Always Mean More Strength". Black style of short31, bodies from rig.py (81 bent frames per exercise). A(line,'word') = second the word is spoken.
const cln=s=>s.toLowerCase().replace(/[^a-z0-9'-]/g,'');
function A(n,w,k=1){const l=LINES[n-1];if(!w)return l[0][1];for(const q of l)if(cln(q[0])==w&&--k==0)return q[1];throw Error('no word '+n+' '+w)}
const E=n=>{const l=LINES[n-1];return l[l.length-1][1]},SC=[],S=(a,b,fn,tr)=>SC.push({a,b,fn,tr:tr||'cut'});
const sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,q)=>a+(b-a)*q,ss=(a,d)=>sm((T-a)/d);
/** value over time: [[t,v],...] eased between the points */
const kv=K=>{if(T<=K[0][0])return K[0][1];for(let i=0;i<K.length-1;i++)if(T<K[i+1][0])return lp(K[i][1],K[i+1][1],sm((T-K[i][0])/(K[i+1][0]-K[i][0])));return K[K.length-1][1]};
const fr=(n,p)=>IM[n+'_'+String(Math.round(cl(p)*(NF-1))).padStart(2,'0')];
/** pull-up sprite: bar at y, body centre at x, scale k, clipped to [x0,x1] */
function pull(w,x,y,k,p,o={}){const i=fr(w+'_pull',p);al(o.a??1,()=>{c.beginPath();c.rect(o.x0??0,0,(o.x1??1080)-(o.x0??0),1920);c.clip();c.drawImage(i,x-468*k,y-300*k,i.width*k,i.height*k)})}
const barFull=(y,k,x0=0,x1=1080)=>{const r=12*k,g=c.createLinearGradient(0,y-r,0,y+r);for(const[s,v]of[[0,60],[.1,120],[.32,235],[.45,250],[.65,150],[.9,70],[1,40]])g.addColorStop(s,`rgb(${v},${v},${v})`);c.fillStyle=g;c.fillRect(x0,y-r,x1-x0,2*r)};
/** bench sprite: x,y = bar centre with straight arms */
const HUB={h:[469,166],b:[510,129]},BJ={h:{S:[[432,640],[395,680]],E:[[489,479],[488,765]],H:[[469,166],[463,499]]}};
function bench(w,x,y,k,p,o={}){const i=fr(w+'_bench',p);al(o.a??1,()=>c.drawImage(i,x-HUB[w][0]*k,y-HUB[w][1]*k,i.width*k,i.height*k));return(u,v)=>[x+(u-HUB[w][0])*k,y+(v-HUB[w][1])*k]}
function joints(p){const j=BJ.h,L=(a)=>[lp(a[0][0],a[1][0],p),lp(a[0][1],a[1][1],p)],d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);const s=L(j.S),h=L(j.H),u=lp(d(j.S[0],j.E[0]),d(j.S[1],j.E[1]),p),f=lp(d(j.E[0],j.H[0]),d(j.E[1],j.H[1]),p),D=Math.min(d(s,h),(u+f)*.9995),a=Math.acos(cl((u*u+D*D-f*f)/(2*u*D),-1,1)),t=Math.atan2(h[1]-s[1],h[0]-s[0]);return{S:s,H:h,E:[s[0]+u*Math.cos(t+a),s[1]+u*Math.sin(t+a)]}}
const still=(n,x,foot,k,o={})=>{const i=IM[n],b={h_stand:[300,1025],b_stand:[468,1574]}[n],br=1+.005*Math.sin(T*3+(o.ph||0));al(o.a??1,()=>c.drawImage(i,x-b[0]*k,foot-b[1]*k*br,i.width*k,i.height*k*br))};
const tick=(x,y,s,r)=>{const q=pr(r,.22,back);if(T<r)return;sfx('es_ding',r,.22);c.save();c.translate(x,y);c.scale(q,q);c.fillStyle=G;c.beginPath();c.arc(0,0,s,0,7);c.fill();check(0,0,s*.95,W,pr(r+.04,.25),s*.22);c.restore()};
const jt=(p,col,r=15)=>{c.fillStyle='#000';c.beginPath();c.arc(p[0],p[1],r+5,0,7);c.fill();c.fillStyle=col;c.beginPath();c.arc(p[0],p[1],r,0,7);c.fill()};
const line=(p,q,col,lw,d)=>{c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';if(d)c.setLineDash(d);c.beginPath();c.moveTo(...p);c.lineTo(...q);c.stroke();c.setLineDash([]);c.lineCap='butt'};
const cam=(z,x,y)=>{c.translate(x,y);c.scale(z,z);c.translate(-x,-y)};
const topdark=(y0,y1)=>{const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'#000');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,1080,y1)};

// ---------------- times
const t1=0,t2=A(2)-.12,t3=A(3)-.12,t4=A(4)-.12,t5=A(5)-.12,tb=A(5,'bench')-.10,tf=A(5,'flip')-.10,t6=A(6)-.12,tT=A(6,'but')-.06,tL=A(6,'leverage')-.10,tP=A(6,'practice')-.15,t7=A(7)-.12,tw=A(7,'performing')-.14,tn=A(7,"aren't")-.10,t8=A(8)-.12;

// 1 HOOK: he is already up, H is still fighting
S(t1,t2,()=>{const z=lp(1,1.045,ss(.2,2.2));cam(z,540,900);
 const pb=kv([[0,.45],[.24,1],[.95,1],[1.45,.12],[2.05,1],[3,1]]),ph=kv([[0,.18],[.75,.50],[1.35,.52],[1.9,.46],[2.7,.54]])+(T>.5?.007*Math.sin(T*46):0);
 pull('h',270,760,.80,ph,{x0:0,x1:530});pull('b',812,760,.80,pb,{x0:550,x1:1080});
 sfx('es_impact',.02,.55);sfx('hammer',.05,.22);sfx('es_swish',.42,.3);sfx('stretch',.7,.18);sfx('strain_grunt',.9,.16);
 cam(1/z,540,900);
 head(540,232,132,[['SMALLER, ',W],['BUT',W]],.10,null,{s:'pop_soft'});head(540,408,176,[['STRONGER?',Y]],A(1,'stronger')-.12,null,{s:'es_thud'})});

// 2 TWO GUYS on two scales
const lcd=(x,y,w,to,r,col,on)=>{const v=Math.round(to*cl((T-r)/.55));const g=c.createLinearGradient(0,y,0,y+120);g.addColorStop(0,'#3a3d44');g.addColorStop(1,'#15161a');c.fillStyle=g;rr(x-w/2,y,w,112,22);c.fill();c.strokeStyle=on?col:'#5a5d66';c.lineWidth=4;c.stroke();rr(x-118,y+18,236,78,12);c.fillStyle='#07130d';c.fill();text(x,y+59,60,'A',[[T<r?'0.0':v+'.0',T<r?'#3d5a4a':W],[' KG','#8a9a91']])};
S(t2,t3,()=>{const a=A(2,'90')-.30,b=A(2,'the')-.02,b6=A(2,'60')-.26,en=E(2)-.05;
 const h=kv([[t2,1],[A(2,'one')-.1,1],[a-.02,1],[b-.05,1],[b+.15,.32],[en-.1,.32],[en+.12,1]]),l=kv([[A(2,'one')-.14,1],[A(2,'one')+.1,.32],[b-.05,.32],[b+.15,1],[99,1]]);
 const q=eo(cl((T-t2)/.30));c.save();c.translate(-(1-q)*260,0);still('h_stand',282,1560,1.17,{a:h});c.restore();c.save();c.translate((1-q)*260,0);still('b_stand',818,1560,.705,{a:l,ph:1});c.restore();
 al(.35+.65*h,()=>lcd(276,1566,490,90,a,W,T>a&&h>.6));al(.35+.65*l,()=>lcd(818,1566,440,60,b6,W,T>b6&&l>.6));sfx('counter',a,.32);sfx('counter',b6,.3);sfx('whoosh_soft',t2,.3);
 head(540,236,112,[['THESE ',W],['TWO GUYS',Y]],A(2,'these')-.2,A(2,'one')-.12);
 if(T>a)al(.45+.55*h,()=>head(276,268,172,[['90 ',W],['KG',W]],a+.12,null,{s:'es_thud'}));if(T>b6)head(818,268,172,[['60 ',W],['KG',W]],b6+.1,null,{s:'es_thud'})});

// 3 THIRTY EXTRA KILOS: his own body, no plates
S(t3,t4,()=>{const e=A(3,'has')-.05,m=A(3,'30')-.42,s=A(3,'30')-.08,li=A(3,'to')-.02,tr=kv([[li,0],[t4,-34]]);
 c.save();c.translate(0,tr);const ph=kv([[t3,0],[li,.02],[t4-.05,.62]])+(T>li+.2?.006*Math.sin(T*46):0),pb=kv([[t3,0],[li-.05,0],[li+.42,1],[t4,1]]);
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
for(let s=0;s<3;s++)S(r0+s*d,s==2?t5:r0+(s+1)*d,()=>{const a=r0+s*d,[k,x,y]=F[s],last=s==2;const p=kv([[a-.1,.05],[a+d*.46,1],[a+d*.72,1],[a+d+.08,last?1:.12]]);
 const zz=last?1+9*Math.pow(cl((T-(t5-.26))/.26),2.2):1;cam(zz,540,y);pull('b',x,y,k,p);cam(1/zz,540,y);
 sfx('whoosh_fast',a,s?.28:.2);sfx('hammer',a+.03,.12);
 topdark(330,s==1?560:520);al(1-cl((T-(t5-.3))/.12),()=>{
 const pq=A(4,'practises')-.12;head(540,230,130,[['MORE ',W]],r0+.18,null,{s:'pop_soft'});if(T>pq-.02)head(540,390,176,[['PRACTICE',G]],pq,null,{s:'es_thud'});
 for(let j=0;j<=s;j++){const X=230+j*310,Yy=1640;al(j<s?.75:pr(a,.2),()=>{rr(X-140,Yy-44,280,88,44);c.fillStyle='rgba(8,8,10,.92)';c.fill();c.strokeStyle=(j<s||T>a+d*.46)?G:'#8b8d94';c.lineWidth=5;c.stroke();text(X-22,Yy+2,36,'M',[['SESSION '+(j+1),W]]);});const tk=r0+j*d+d*.46;if(T>tk)tick(X+112,Yy-34,30,tk)}});
})}

// 5 bar becomes a barbell, then both bench. On FLIP they change places.
S(t5,tb,()=>{const y=960,q=ss(t5,.5),k=lp(10,1.9,eo(cl((T-t5)/.34)));barFull(y,k);
 const pl=(sx,r)=>{const z=eo(cl((T-r)/.20)),X=540+sx*lp(950,330,z);[[0,430,84],[96,340,60]].forEach(([dx,hh,ww])=>{const xx=X+sx*dx,g=c.createLinearGradient(xx-ww/2,0,xx+ww/2,0);g.addColorStop(0,'#17181b');g.addColorStop(.35,'#4a4d54');g.addColorStop(1,'#101113');c.fillStyle=g;rr(xx-ww/2,y-hh,ww,hh*2,16);c.fill();c.strokeStyle='#c9ccd2';c.lineWidth=4;c.stroke()});c.fillStyle='#b9bcc3';rr(X-sx*64-14,y-44,28,88,6);c.fill()};
 pl(-1,t5+.22);pl(1,t5+.40);sfx('crush',t5+.38,.18);sfx('es_thud',t5+.36,.5);sfx('hammer',t5+.56,.4);sfx('es_thud',t5+.54,.45);
 head(540,268,118,[['NOW THE ',W],['BENCH PRESS',Y]],A(5,'put')-.05,null)});
S(tb,t6,()=>{const f=ss(tf,.30),k=.70,yT=640,yB=1330,ph=kv([[tb,0],[tb+.55,1],[tb+.8,1],[tb+1.35,0],[tf-.25,0],[tf+.05,.85],[tf+.42,0],[t6,0]]),pb=kv([[tb+.35,0],[tb+1.0,1],[tb+1.2,1],[tb+2.0,0],[tf-.1,.05],[t6,.55]])+(T>tf+.2?.008*Math.sin(T*44):0);
 // b starts on top (he won the last round), H takes the place
 const yh=lp(yB,yT,f),yb=lp(yT+40,yB+40,f),ar=Math.sin(f*Math.PI);
 if(f>.6)al((f-.6)*2.5*.9,()=>{const g=c.createRadialGradient(480,yh+150,40,480,yh+150,620);g.addColorStop(0,'rgba(255,198,41,.30)');g.addColorStop(1,'rgba(255,198,41,0)');c.fillStyle=g;c.fillRect(0,yh-480,1080,1200)});
 bench('b',360-ar*70,yb,k*.96,pb,{a:lp(1,.55,f)});bench('h',360+ar*90,yh,k*lp(1,1.04,f),ph);
 sfx('whoosh_fast',tb,.25);sfx('hammer',tb+.55,.2);sfx('whoosh_big',tf-.05,.5);sfx('es_impact',tf+.22,.65);
 topdark(400,470);head(540,268,118,[['BENCH ',W],['PRESS',Y]],tb-.5,A(5,'result')-.36);head(540,232,122,[['THE RESULT',W]],A(5,'result')-.10,null);if(T>A(5,'could')-.1)head(372,382,140,[['COULD',W]],A(5,'could')-.02,null,{s:'pop_soft'});if(T>tf-.02)head(732,382,176,[['FLIP',Y]],tf,null,{s:'es_thud'});
 });

// 6 MUSCLE SIZE: the reveal stays inside the same arm
S(t6,tT,()=>{const g=ss(t6,1.5),k=lp(1.0,1.10,g),x=1080-949*k+8,y=lp(430,360,g);const D=(n,a=1)=>al(a,()=>c.drawImage(IM[n],x,y,IM[n].width*k,IM[n].height*k));D('arm_skin');
 const r=t6+.22,q=eio(cl((T-r)/.62)),X=x+k*(980-990*q);if(q>0){c.save();c.beginPath();c.rect(X,0,1080-X,1920);c.clip();D('arm_in');c.restore();if(q<1){c.shadowColor=CY;c.shadowBlur=30;c.fillStyle=CY;c.fillRect(X-4,480,8,1500*k);c.shadowBlur=0}}
 sfx('magic',r,.22);sfx('whoosh_soft',t6,.25);const m=A(6,'matters')-.1;if(T>m)al(pr(m,.2),()=>{const P=[x+560*k,y+960*k];ring(P,190,CY,m,null,{ry:150,lw:8});});
 topdark(420,520);head(540,300,160,[['MUSCLE ',W],['SIZE',CY]],t6+.02,null,{s:'es_thud'})});

// 7 TECHNIQUE: bar path and joints on the real lift
S(tT,tL,()=>{const k=1.06,P0=tT-.1,p=kv([[P0,0],[P0+.62,1],[P0+.72,1],[tL+.05,0]]),pt=bench('h',470,720,k,p),J=joints(p),s=pt(...J.S),e=pt(...J.E),h=pt(...J.H);
 const top=pt(469,166),bot=pt(463,499),Lx=top[0]+214*k;c.save();c.shadowColor=CY;c.shadowBlur=18;const yy=h[1];line([Lx,top[1]],[Lx-10,T<P0+.65?yy:bot[1]],CY,12);if(T>=P0+.65)line([Lx-10,bot[1]],[Lx+34,yy],CY,12);c.shadowBlur=0;jt([T<P0+.65?lp(Lx,Lx-10,p):lp(Lx+34,Lx-10,p),yy],W,16);c.restore();
 const a=pr(tT+.15,.25);al(a,()=>{line(s,e,CY,9);line(e,h,CY,9);for(const v of[s,e,h])jt(v,CY,17)});
 sfx('swish',tT,.3);topdark(330,440);head(540,270,176,[['TECHNIQUE',CY]],A(6,'technique')-.16,null,{s:'es_thud'});if(T<A(6,'technique')-.16)head(540,270,120,[['BUT SO DO…',W]],tT+.02,null)});

// 8 LEVERAGE: same weight, two arm lengths
S(tL,tP,()=>{const q=eo(cl((T-tL)/.30)),row=(y,L,col,lab)=>{const s=[230,y],a=-.32,h=[230+L*q*Math.cos(a),y+L*q*Math.sin(a)];
  c.strokeStyle='#3c3f47';c.lineWidth=10;line([150,y+130],[310,y+130],'#3c3f47',10);line([230,y+130],s,'#5a5d66',16);line(s,h,W,30);line([s[0],y+64],[h[0],y+64],col,10);for(const x of[s[0],h[0]])line([x,y+40],[x,y+88],col,8);line([h[0],h[1]],[h[0],y+64],col,4,[10,12]);jt(s,CY,24);
  c.save();c.translate(...h);c.fillStyle='#26282d';c.beginPath();c.arc(0,0,84,0,7);c.fill();c.strokeStyle='#c9ccd2';c.lineWidth=5;c.stroke();c.beginPath();c.arc(0,0,58,0,7);c.stroke();c.fillStyle='#c9ccd2';c.beginPath();c.arc(0,0,18,0,7);c.fill();c.restore();
  arrow(h[0],h[1]+96,h[1]+186,R,tL+.12,null,{lw:20});al(pr(tL+.12,.2),()=>text((s[0]+h[0])/2,y+128,52,'M',[[lab,col]]))};
 row(820,330,G,'SHORT LEVER');row(1330,640,Y,'LONG LEVER');sfx('whoosh_swipe',tL,.3);sfx('es_tick',tL+.14,.3);
 head(540,300,190,[['LEVER',W],['AGE',CY]],tL+.02,null,{s:'es_thud'})});

// 9 PRACTICE: everybody at his own lift
{const m=A(6,'practice')+.34;S(tP,m,()=>{const p=kv([[tP-.1,.8],[tP+.32,0],[m,0]]);bench('h',420,830,.98,p);tick(900,1010,64,tP+.28);sfx('whoosh_fast',tP,.25);topdark(300,420);head(540,300,180,[['PRACTICE',G]],A(6,'practice')-.14,null,{s:'es_thud'})});
S(m,t7,()=>{const p=kv([[m-.05,.35],[m+.30,1],[t7,1]]);pull('b',540,830,1.2,p);sfx('whoosh_fast',m,.25);if(T>m+.3)tick(900,1190,64,m+.3);topdark(330,440);F(180,'A');text(540,300,180,'A',[['PRACTICE',G]],{stroke:18})})}

// 10 LOOKING STRONG / VERSUS / PERFORMING WELL
S(t7,tw,()=>{const k=lp(1.10,1.19,ss(t7,1.5)),i=IM.dbl,h=945*k,w=1680*k;c.drawImage(i,540-w*.5,1130-h*.5,w,h);topdark(470,540);sfx('whoosh_soft',t7,.3);head(540,240,122,[['LOOKING',W]],A(7,'looking')-.12,null);if(T>A(7,'strong')-.14)head(540,410,180,[['STRONG',Y]],A(7,'strong')-.12,null,{s:'es_thud'})});
S(tw,tn,()=>{const mid=1190;c.save();c.beginPath();c.rect(0,470,1080,mid-470-5);c.clip();bench('h',400,690,.72,kv([[tw-.1,.9],[tw+.5,0],[tn,0]]));c.restore();c.save();c.beginPath();c.rect(0,mid+5,1080,800);c.clip();pull('b',540,1500,.98,kv([[tw,.2],[tw+.62,1],[tn+1,1]]));c.restore();c.fillStyle='#5a5d66';c.fillRect(0,mid-3,1080,6);
 tick(960,600,54,tw+.5);tick(960,mid+130,54,tw+.64);sfx('whoosh_fast',tw,.25);topdark(440,500);head(540,218,122,[['PERFORMING',W]],tw+.04,null);if(T>A(7,'well')-.14)head(540,372,156,[['WELL',G]],A(7,'well')-.12,null,{s:'es_thud'})});
S(tn,t8,()=>{const q=eo(cl((T-tn)/.28));c.save();c.translate(-(1-q)*200,0);still('h_stand',282,1740,1.13);c.restore();c.save();c.translate((1-q)*200,0);still('b_stand',812,1740,.68,{ph:1});c.restore();sfx('whoosh_soft',tn,.25);
 al(pr(tn+.02,.2),()=>text(540,200,116,'A',[['LOOKING STRONG',W]]));if(T>tn+.16)head(540,336,92,[['VERSUS',Y]],tn+.18,null,{s:'pop_soft'});if(T>A(7,'always')-.05)head(540,472,116,[['PERFORMING WELL',W]],A(7,'always')-.02,null,{s:'es_thud'})});

// 11 TAKEAWAY
S(t8,99,()=>{const z=lp(1,1.03,ss(t8,3));cam(z,540,1100);const c1=1.15,a=t8,ph=kv([[a-.2,.7],[a+.4,0],[a+.75,0],[a+1.4,1],[a+1.6,1],[a+2.2,0],[99,0]]),pb=kv([[a-.15,.2],[a+.5,1],[a+.95,1],[a+1.55,.28],[a+2.15,1],[99,1]]);
 pull('b',775,680,.56,pb);bench('h',330,1310,.70,ph);cam(1/z,540,1100);sfx('whoosh_soft',t8,.3);sfx('hammer',a+.6,.14);
 topdark(420,480);head(540,236,140,[['TRAIN FOR',W]],A(8,'train')-.06,null);const g=A(8,'what')-.08;if(T>g-.02)head(540,404,172,[['YOUR GOAL.',G]],g,null,{s:'es_impact'});});

function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

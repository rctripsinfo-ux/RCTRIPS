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
/** knee-to-wall pose a (start), b (knee forward), c (heel up): toe tip on (X,Y) */
const KT=[935,1462];function kw(n,X,Y,k){const i=IM['kw_'+n];c.drawImage(i,X-KT[0]*k,Y-KT[1]*k,i.width*k,i.height*k);return(u,v)=>[X+(u-KT[0])*k,Y+(v-KT[1])*k]}
const wall=(x,y0,y1,a=1)=>al(a,()=>{const g=c.createLinearGradient(x,0,1080,0);g.addColorStop(0,'#8b8f98');g.addColorStop(.12,'#5d6069');g.addColorStop(1,'#33353b');c.fillStyle=g;c.fillRect(x,y0,1080-x,y1-y0);c.fillStyle='#d9dce2';c.fillRect(x,y0,6,y1-y0)});
/** speech bubble with a tail to the mouth */
const bubble=(x,y,w,h,parts,s,to,t0,out=99)=>{const q=pr(t0,.22,back);if(T<t0)return;sfx('pop',t0,.4);al(cl((T-t0)/.08)*(1-cl((T-out)/.12)),()=>{c.save();c.translate(to[0],to[1]);c.scale(q,q);c.translate(-to[0],-to[1]);c.fillStyle='#fff';c.beginPath();c.moveTo(x-w*.30,y+h*.42);c.lineTo(to[0],to[1]);c.lineTo(x-w*.08,y+h*.42);c.fill();rr(x-w/2,y-h/2,w,h,46);c.fill();F(s,'A');text(x,y+4,s,'A',parts);c.restore()})};

// ---------------- times
const t2=A(1,'your',2)-.12,t3=A(2)-.14,t4=A(3)-.12,tq=A(3,'try')-.14,t5=A(4)-.12,zi=A(1,'lift')-.06;

// 1 HOOK: the heels pop up, then straight to the heel
S(0,zi,()=>{const up=st([[0,0],[.22,1]],'click_soft'),P=squat(up,533,1690,1.07);ground(1692);
 sfx('es_impact',.03,.5);const h=P(...HEEL);if(up){ring2(h[0]+10,h[1]+18,118,R,.24);arrow(h[0]-118,h[1]+110,h[1]-60,R,.30,null,{lw:24})}
 pop(540,158,128,[['USELESS',W]],-.05);pop(540,312,170,[['SQUATS?',Y]],.0)});
S(zi,t2,()=>{const up=st([[zi,1],[zi+.52,0],[zi+.92,1]],'click_soft'),k=2.25,P=squat(up,880,1430,k),h=P(...HEEL);ground(1432,up?R:'#6b6e76',0,1080);sfx('whoosh_fast',zi,.35);
 if(up){const x=h[0]+12;c.save();c.globalAlpha=.30;c.fillStyle=R;const b=P(345,1524);c.beginPath();c.moveTo(h[0]+6,h[1]+4);c.lineTo(...b);c.lineTo(h[0]+6,1430);c.fill();c.restore();ring2(h[0]+40,h[1]+10,215,R,zi+.04,16);arrow(h[0]-108,1420,h[1]-70,R,zi+.10,null,{lw:32})}
 topdark(470,600);pop(540,250,176,[['HEELS',W]],zi+.02,{s:'es_thud'});pop(540,440,190,[['LIFTING?',R]],zi+.10)});

// 2 ANKLE: quick push into the joint
S(t2,t3,()=>{const q=eo(cl((T-t2)/.55)),k=lp(.98,1.30,q)+.02*(T-t2),J=[254,1100],X=lp(500,470,q),Y=lp(1240,1210,q),i=IM.ankle;c.drawImage(i,X-J[0]*k,Y-J[1]*k,i.width*k,i.height*k);sfx('whoosh_soft',t2,.35);
 const g=c.createRadialGradient(X,Y,10,X,Y,190*k);g.addColorStop(0,'rgba(255,80,40,.85)');g.addColorStop(.5,'rgba(255,60,40,.45)');g.addColorStop(1,'rgba(255,60,40,0)');al(pr(t2+.25,.3)*(.78+.22*Math.sin(T*7)),()=>{c.fillStyle=g;c.fillRect(0,0,1080,1920)});ring2(X,Y,150*k*.8,O,t2+.30,14);
 const a=A(1,'ankles')+.10;if(T>a){sfx('swish',a,.35);arc(X,Y,600,600,-1.60,-.92,'#FFC629',eo(cl((T-a)/.5)),20)}
 topdark(400,520);pop(540,232,168,[['ANKLE',CY]],A(1,'ankles')-.14,{s:'es_thud'});pop(540,400,150,[['MOBILITY',W]],A(1,'ankles')+.06);
 const b=A(1,'holding')-.10;if(T>b){const s=70,w=560;al(pr(b,.18),()=>{rr(540-w/2,1590,w,124,30);c.fillStyle='rgba(0,0,0,.9)';c.fill();c.strokeStyle=R;c.lineWidth=6;c.stroke();text(540,1656,s,'A',[['HOLDING YOU BACK?',R]])});sfx('click_soft',b,.4)}});

// 3 TWO VOICES: he blames the knee, the pointer goes to the ankle
S(t3,tq,()=>{const no=t4+.0,mv=ss(A(3,'not')-.22,.42),P=squat(1,533,1690,1.07);ground(1692);const kn=P(...KNEE),an=P(...ANK);
 const f=[lp(kn[0],an[0],mv),lp(kn[1],an[1],mv)],g=c.createRadialGradient(...f,110,...f,430);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.58)');al(pr(t3+.05,.2),()=>{c.fillStyle=g;c.fillRect(0,0,1080,1920)});
 al(1-mv,()=>{glow(kn,130,130,'#ff5a4a',pr(A(2,'bad')-.2,.2)*.9);ring2(kn[0],kn[1],140,R,A(2,'bad')-.18)});
 const m=P(330,520);bubble(735,330,620,230,[['BAD ',DK],['KNEES?',R]],124,[m[0]+20,m[1]],A(2,'bad')-.30,no-.02);sfx('whoosh_soft',t3,.3);
 if(T>no){pop(540,240,170,[['MAYBE ',W],['NOT',Y]],no+.02,{s:'es_thud'});if(mv>0){sfx('whoosh_swipe',A(3,'not')-.22,.35);c.save();c.shadowColor=Y;c.shadowBlur=20;const b=[lp(kn[0],an[0]+120,mv),lp(kn[1],an[1]-110,mv)];line([kn[0]-60,kn[1]+90],b,Y,18);if(mv>.55){const d=Math.atan2(an[1]-110-kn[1]-90,an[0]+120-kn[0]+60);c.translate(...b);c.rotate(d);c.fillStyle=Y;c.beginPath();c.moveTo(-10,-42);c.lineTo(62,0);c.lineTo(-10,42);c.fill()}c.restore()}
  if(mv>=1){ring2(an[0],an[1],150,Y,A(3,'not')+.20);pop(300,1800,92,[['ANKLE',Y]],A(3,'not')+.28)}}});

// 4 QUICK ANKLE TEST
const WX=873,KY=1600,KK=.86,KX=WX-65*KK;
S(tq,t5,()=>{const q=eo(cl((T-tq)/.3));wall(WX,560,KY+4,q);ground(KY,'#6b6e76',40,1080);c.save();c.translate(-(1-q)*180,0);kw('a',KX,KY,KK);c.restore();sfx('whoosh_fast',tq,.3);
 pop(540,226,150,[['QUICK',Y]],tq+.04,{s:'pop',v:.5});pop(540,392,150,[['ANKLE TEST',W]],A(3,'quick')-.05,{s:'es_thud'});clock(190,820,112,.18+.5*cl((T-tq)/2),'','',tq+.35,null,{})});

function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

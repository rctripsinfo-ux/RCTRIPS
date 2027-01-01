// SHORT 39 V2 "Lower back hurts on deadlifts? Stop doing this". Own in-between drawings, skeleton views, real door hinge. Voice H = coach, M = the guy.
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
const floor=(Y,k,o={})=>{const h0=62*k,h1=(o.h1||95)*k,g=c.createLinearGradient(0,Y-h0,0,Y+h1);g.addColorStop(0,'#3b3e46');g.addColorStop(.45,'#2a2c33');g.addColorStop(1,'#08080a');c.fillStyle=g;c.fillRect(o.x0??0,Y-h0,(o.x1??1080)-(o.x0??0),h0+h1);c.fillStyle='#565a64';c.fillRect(o.x0??0,Y-h0,(o.x1??1080)-(o.x0??0),3)};
const contact=(x0,x1,y,h)=>{c.save();c.translate((x0+x1)/2,y);c.scale((x1-x0)/2,h);const g=c.createRadialGradient(0,0,.2,0,0,1);g.addColorStop(0,'rgba(0,0,0,.95)');g.addColorStop(.75,'rgba(0,0,0,.75)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()};
const bubble=(x,y,w,h,parts,s,to,t0,out=99)=>{const q=pr(t0,.22,back);if(T<t0)return;sfx('pop',t0,.4);al(cl((T-t0)/.08)*(1-cl((T-out)/.12)),()=>{c.save();c.translate(to[0],to[1]);c.scale(q,q);c.translate(-to[0],-to[1]);c.fillStyle='#fff';c.beginPath();const u=to[1]<y?-1:1;c.moveTo(x-w*.30,y+u*h*.42);c.lineTo(to[0],to[1]);c.lineTo(x-w*.08,y+u*h*.42);c.fill();rr(x-w/2,y-h/2,w,h,46);c.fill();F(s,'A');text(x,y+4,s,'A',parts);c.restore()})};
/** one figure: all poses share one frame (cut.py), (X,Y) = middle of the front shoe sole. m = opacity of the coloured muscle */
const FT=[412,1552],MU={bad:'bad_m',hinge:'hinge_m'};
function fig(n,X,Y,k,m=0){const p=(u,v)=>[X+(u-FT[0])*k,Y+(v-FT[1])*k],i=IM[n];contact(p(292,0)[0],p(534,0)[0],Y-3*k,15*k);c.drawImage(i,...p(0,0),i.width*k,i.height*k);if(m>0&&MU[n])al(cl(m),()=>c.drawImage(IM[MU[n]],...p(0,0),i.width*k,i.height*k));return p}
const H={stand:'stand_db',bad:'bad',hinge:'hinge'};
/** smooth line through points, drawn up to q */
function curve(pts,q,col,lw,o={}){if(q<=0)return;const S=[];for(let i=0;i<pts.length-1;i++){const a=pts[Math.max(0,i-1)],b=pts[i],d=pts[i+1],e=pts[Math.min(pts.length-1,i+2)];for(let j=0;j<14;j++){const t=j/14,f=u=>.5*(2*b[u]+(d[u]-a[u])*t+(2*a[u]-5*b[u]+4*d[u]-e[u])*t*t+(3*b[u]-a[u]-3*d[u]+e[u])*t*t*t);S.push([f(0),f(1)])}}S.push(pts[pts.length-1]);const n=Math.max(1,Math.floor(q*(S.length-1)));c.save();c.shadowColor=col;c.shadowBlur=o.blur??20;c.strokeStyle=col;c.lineWidth=lw;c.lineCap=c.lineJoin='round';if(o.dash)c.setLineDash(o.dash);c.beginPath();c.moveTo(...S[0]);for(let i=1;i<=n;i++)c.lineTo(...S[i]);c.stroke();c.setLineDash([]);if(o.dots)for(let i=0;i<=n;i+=14)jt(S[i],col,lw*.85);if(o.head){const a=S[Math.max(0,n-3)],b=S[n],d=Math.atan2(b[1]-a[1],b[0]-a[0]);c.translate(...b);c.rotate(d);c.fillStyle=col;c.beginPath();c.moveTo(-lw*.6,-lw*2);c.lineTo(lw*3,0);c.lineTo(-lw*.6,lw*2);c.fill()}c.restore()}
const SP_BAD=[[231,760],[263,702],[319,648],[399,618],[463,614],[529,638],[589,698],[629,764]].map(([x,y])=>[x-4,y-12]),SP_OK=[[262,672],[350,608],[440,552],[530,509],[632,470]];
const head2=(a,b,t0,o={})=>{pop(540,o.y0||150,o.s0||140,a,t0,{s:'es_thud',out:o.out});if(b)pop(540,o.y1||318,o.s1||165,b,o.t1??t0+.08,{s:o.t1?'pop_soft':undefined,out:o.out})};
/** arrow pointing left, with a tail that grows */
const larrow=(x0,x1,y,col,t0,lw=34)=>{const q=pr(t0,.30,back);if(T<t0)return;sfx('swish',t0,.35);const e=x0+(x1-x0)*q+10*Math.sin(T*9);c.save();c.shadowColor=col;c.shadowBlur=18;c.fillStyle=col;c.fillRect(e+lw*1.6,y-lw/2,Math.max(0,x0-e-lw*1.6),lw);c.beginPath();c.moveTo(e+lw*1.8,y-lw*1.5);c.lineTo(e,y);c.lineTo(e+lw*1.8,y+lw*1.5);c.fill();c.restore()};
const label=(x,y,s,parts,col,t0)=>{if(T<t0)return;sfx('click_soft',t0,.4);al(pr(t0,.16),()=>{const w=txtW(parts,s,'A')+s*.8;rr(x-w/2,y-s*.82,w,s*1.6,s*.35);c.fillStyle='rgba(0,0,0,.92)';c.fill();c.strokeStyle=col;c.lineWidth=6;c.stroke();text(x,y+s*.03,s,'A',parts)})};


// ================= V2 KIT: pose sequences (own drawings only), camera, kinetic words, skeleton =================
const GOOD=['stand_db','m05','m0','m1','hinge','m3'],BAD=['stand_db','bm0','bm','bad'],FR=()=>Math.floor(T*30+.001)/30;
/** K=[[t,index,seconds],...]: from each t the body moves to drawing index, fast in the middle, slow at both ends. Never blended or bent */
const idx=(K,t)=>{let v=K[0][1];for(let i=1;i<K.length;i++){const[a,b,d]=K[i];if(t<a)break;v=v+(b-v)*sm((t-a)/d)}return Math.round(v)};
/** figure from a sequence; for one frame after a change the last drawing stays behind it as a light trail */
function act(A_,K,X,Y,k,o={}){const t=FR(),n=A_[idx(K,t)],q=A_[idx(K,t-1/30)];if(!o.nofloor)floor(Y,k,o.fl||{});if(q!=n)al(.07,()=>{const i=IM[q];c.drawImage(i,X-FT[0]*k,Y-FT[1]*k,i.width*k,i.height*k)});const p=fig(n,X,Y,k,o.m||0);p.n=n;return p}
/** camera: [t, zoom, u, v, screen x, screen y] -> where the figure stands on the screen */
const view=K=>{const g=i=>kv(K.map(q=>[q[0],q[i]])),k=Math.exp(kv(K.map(q=>[q[0],Math.log(q[1])])));return[g(4)+(FT[0]-g(2))*k,g(5)+(FT[1]-g(3))*k,k]};
/** one word slides up out of a mask exactly when it is spoken. a: l c r */
function kt(x,y,s,str,col,t0,o={}){if(T<t0||(o.out&&T>o.out+.16))return;const q=eo(cl((T-t0)/.20)),u=o.out?sm((T-o.out)/.16):0,w=txtW([[str,col]],s,'A'),X=o.a=='l'?x:o.a=='r'?x-w:x-w/2;if(o.snd)sfx(o.snd,t0,o.v||.3);c.save();c.beginPath();c.rect(X-30,y-s*.66,w+60,s*1.30);c.clip();const yy=y+(1-q)*s*1.15-u*s*1.15;F(s,'A');c.textBaseline='middle';c.lineJoin='round';c.strokeStyle='#000';c.lineWidth=s*.11;c.strokeText(str,X,yy);c.fillStyle=col;c.fillText(str,X,yy);if(o.ul){c.fillStyle=o.ul;c.fillRect(X,y+s*.53,w*eo(cl((T-t0-.12)/.25)),s*.07)}c.restore()}
const SX_OK=[[300,788],[350,728],[400,675],[445,632],[505,607],[570,598],[615,575],[655,545]],SX_BAD=[[290,775],[310,730],[340,700],[390,675],[450,670],[505,685],[550,720],[580,765],[610,805],[645,835]],HIPJ=[268,863];
/** skeleton view; part of the spine can glow */
function xr(n,X,Y,k,o={}){const p=(u,v)=>[X+(u-FT[0])*k,Y+(v-FT[1])*k],i=IM[n+'_x'];c.drawImage(i,...p(0,0),i.width*k,i.height*k);if(o.glow>0){const Q=n=='bad'?[SX_BAD.slice(0,o.n||5)]:[SX_OK.slice(0,4),[[578,596],[600,586],[625,568],[655,545]]];c.save();for(const S of Q){c.globalCompositeOperation='color';al(o.glow,()=>curve(S.map(q=>p(...q)),1,o.col,40*k,{blur:0}));c.globalCompositeOperation='lighter';al(o.glow*.35,()=>curve(S.map(q=>p(...q)),1,o.col,30*k,{blur:30}))}c.restore()}return p}
/** round lens that opens from a point */
function lens(x,y,r,col,t0,t1,fn,from){const q=pr(t0,.34)*(t1?1-sm((T-t1)/.22):1);if(T<t0||q<=.01)return;sfx('es_swish',t0,.35);const R0=r*q,cx=from?lp(from[0],x,q):x,cy=from?lp(from[1],y,q):y;if(from){c.strokeStyle=col;c.lineWidth=5;for(const s of[-1,1]){c.beginPath();c.moveTo(from[0],from[1]+s*(from[2]||40));c.lineTo(cx-R0*.3,cy+s*R0*.95);c.stroke()}c.beginPath();c.arc(from[0],from[1],from[2]||40,0,7);c.stroke()}c.save();c.beginPath();c.arc(cx,cy,R0,0,7);c.fillStyle='#000';c.fill();c.clip();fn();c.restore();c.save();c.shadowColor=col;c.shadowBlur=18;c.strokeStyle=col;c.lineWidth=10;c.beginPath();c.arc(cx,cy,R0,0,7);c.stroke();c.restore()}
const xmark=(x,y,s,t0)=>{if(T<t0)return;sfx('es_error',t0,.20);const q=pr(t0,.2,back);c.save();c.translate(x,y);c.scale(q,q);c.fillStyle=R;c.beginPath();c.arc(0,0,s,0,7);c.fill();c.strokeStyle='#fff';c.lineWidth=s*.24;c.lineCap='round';for(const d of[-1,1]){c.beginPath();c.moveTo(-s*.4,-s*.4*d);c.lineTo(s*.4,s*.4*d);c.stroke()}c.restore()};

/** car (1536x1024 drawing, faces right). th = door angle in degrees; the panel turns around its real hinge, the free edge comes towards us */
const CAR={hx:1090,sole:872,hor:470},DE=[[634,266],[645,330],[655,400],[664,440],[672,520],[677,600],[677,680],[672,737]];
function car(X,Y,k,th){const p=(u,v)=>[X+(u-CAR.hx)*k,Y+(v-CAR.sole)*k],b=IM.car_body,d=IM.door;for(const[u0,u1]of[[150,385],[1130,1365]])contact(p(u0,0)[0],p(u1,0)[0],Y-3,24*k);contact(p(300,0)[0],p(1250,0)[0],Y-6,30*k);c.drawImage(b,...p(0,0),b.width*k,b.height*k);
 const a=th*Math.PI/180,sn=Math.sin(a),cs=Math.cos(a),pj=(u,v)=>{const w=CAR.hx-u,z=1/(1-w*sn*.00052);return p(CAR.hx-w*cs*z,CAR.hor+(v-CAR.hor)*z)};
 if(th>.5){const sh=c.createLinearGradient(p(670,0)[0],0,p(1090,0)[0],0);sh.addColorStop(0,'rgba(0,0,0,0)');sh.addColorStop(1,'rgba(0,0,0,.55)');c.save();c.globalAlpha*=cl(th/40);c.fillStyle=sh;c.beginPath();c.rect(p(690,0)[0],p(0,280)[1],400*k,455*k);c.globalCompositeOperation='source-atop';c.fill();c.restore()}
 const N=120,u0=626,u1=1094;for(let j=0;j<N;j++){const a0=u0+(u1-u0)*j/N,a1=u0+(u1-u0)*(j+1)/N,l=pj(a0,0),r=pj(a1,0),bt=pj(a0,d.height);c.drawImage(d,a0,0,a1-a0,d.height,l[0]-.5,l[1],r[0]-l[0]+1.5,bt[1]-l[1])}
 if(th>.5){c.save();c.fillStyle='rgba(4,10,24,'+(.34*sn)+')';c.beginPath();DE.forEach((q,i)=>c[i?'lineTo':'moveTo'](...pj(...q)));for(const q of[[1062,740],[1082,660],[1092,520],[1088,463],[985,352],[880,294],[760,270]])c.lineTo(...pj(...q));c.fill();
  const w=30*sn*k*1.2,E=DE.map(q=>pj(...q));c.beginPath();E.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));[...E].reverse().forEach((q,i)=>c.lineTo(q[0]-w,q[1]+(i==0?-8:0)*sn*k));c.closePath();const g=c.createLinearGradient(E[4][0]-w,0,E[4][0],0);g.addColorStop(0,'#1a2f4a');g.addColorStop(.35,'#3f6f9f');g.addColorStop(1,'#1b3350');c.fillStyle=g;c.fill();c.strokeStyle='#05070c';c.lineWidth=3.2*k;c.lineJoin='round';c.stroke();const m=pj(675,560);c.fillStyle='#c9ced6';c.fillRect(m[0]-w*.72,m[1]-16*k,w*.44,32*k);c.strokeRect(m[0]-w*.72,m[1]-16*k,w*.44,32*k);c.restore()}
 return{p,edge:pj(677,600)[0]-30*sn*k*1.2}}

// ---------------- times
const t2=A(2)-.12,t3=A(3)-.10,t4=A(4)-.10,t5=A(5)-.10,t6=A(6)-.08,t7=A(7)-.10,t8=A(8)-.12,t9=A(9)-.10,t10=A(10)-.12;
const LB=[318,738],HAM=[262,1040],VEND=LINES[9][LINES[9].length-1][1]+.34;

// 1 HOOK: already falling into the bad rep. One camera move: whole body -> lower back -> skeleton -> legs
{const go=A(1,'feeling')-.16,op=A(1,'more')-.02,lw=A(1,'lower')-.06,lg=A(1,'than')+.02;
S(0,t2,()=>{const C=view([[0,1.04,440,1060,545,1150],[go,1.13,440,1060,545,1150],[go+.62,2.75,...LB,560,1130],[lg,2.95,...LB,560,1130],[lg+.42,2.25,...[285,1075],500,1060],[t2,2.32,285,1075,500,1060]]);
 const P=act(BAD,[[0,2],[.04,3,.10],[.95,2,.22],[1.30,3,.20]],...C,{m:T<op+.1?.95:1-sm((T-lg)/.3)});sfx('es_impact',.06,.42);sfx('es_thud',1.38,.22);sfx('whoosh_fast',go,.35);
 if(P.n=='bad')curve(SP_BAD.map(q=>P(...q)),T<1.2?eo(cl((T-.10)/.35)):eo(cl((T-1.46)/.35))*(1-sm((T-op)/.2)),R,T<go?15:20);
 const b=P(...LB);lens(b[0]+10,b[1]-10,470,CY,op,lg-.05,()=>{const Q=xr('bad',...C,{glow:pr(op+.22,.3)*(.85+.15*Math.sin(T*9)),col:R,n:4});curve(SX_BAD.slice(0,5).map(([x,y])=>Q(x-34+ (x-290)*.10,y-40)),eo(cl((T-op-.25)/.45)),R,16,{head:0})});
 if(T>lg){const h=P(268,1060);al(pr(lg+.3,.2),()=>{c.setLineDash([34,22]);c.lineDashOffset=-T*60;c.strokeStyle=G;c.lineWidth=12;c.beginPath();c.ellipse(h[0]+20,h[1],165,300,-.12,0,7);c.stroke();c.setLineDash([])})}
 if(T<go+.3)topdark(330,430);kt(540,150,176,'LOWER BACK',W,-.3,{out:go});kt(540,352,216,'HURTS?',R,-.2,{out:go});
 if(T>go+.2)topdark(430,560);kt(540,190,150,'FEELING IT IN',W,A(1,'in')-.2,{out:lg});kt(540,372,186,'LOWER BACK?',R,lw,{out:lg,snd:'pop_soft'});kt(540,190,150,'NOT YOUR',W,lg+.12);kt(540,372,220,'LEGS?',G,A(1,'legs')-.06,{snd:'pop_soft'})})}

// 2 THE MISCONCEPTION: the camera follows the dumbbells down to the floor
{const a=A(2,'touch')-.12,f=A(2,'floor')-.06;
S(t2,t3,()=>{const C=view([[t2,1.02,420,820,400,1060],[a,1.05,420,820,400,1060],[a+.62,1.95,500,1400,500,1180],[t3,2.05,500,1400,500,1180]]),P=act(BAD,[[t2,0],[a,3,.55]],...C);sfx('whoosh_soft',a,.35);sfx('es_thud',a+.5,.25);
 if(T<a+.05)bubble(735,330,560,210,[['I THOUGHT...',DK]],100,P(492,262),t2+.06,a-.02);
 else{const y0=P(0,1428)[1],y1=C[1]+4*C[2],x=P(690,0)[0];if(T>a+.45){const q=pr(a+.45,.2);al(q,()=>{line([x-120,y0],[x+70,y0],Y,7,[16,12]);line([x-120,y1],[x+70,y1],Y,7,[16,12]);const m=(y0+y1)/2;line([x,m-(m-y0-34)*q],[x,m+(y1-34-m)*q],Y,14);for(const[d,yy]of[[-1,y0],[1,y1]]){c.fillStyle=Y;c.beginPath();c.moveTo(x,yy+d*-4);c.lineTo(x-28,yy-d*42);c.lineTo(x+28,yy-d*42);c.fill()}})}
  topdark(420,540);kt(330,190,190,'TOUCH',W,a+.04,{snd:'pop_soft'});kt(330,385,190,'THE',W,A(2,'the')-.06);kt(700,385,190,'FLOOR',Y,f,{snd:'pop_soft'});const q=pr(f+.16,.25,back);if(T>f+.16){c.save();c.translate(990,340);c.rotate(.12);c.scale(q,q);text(0,0,260,'A',[['?',R]],{stroke:24});c.restore();sfx('es_error',f+.18,.18)}}})}

// 3 PATTERN INTERRUPT: the mistake becomes a card that is thrown away, the good rep steps in
{const ex=A(3,'exercise')-.08,tr=A(3,'try')-.16,ins=A(3,'instead')-.06;
S(t3,t4,()=>{if(T>tr-.05){const K=[[0,0],[ins-.04,4,.46]],C=view([[tr,1.02,420,1552,360,1690],[t4,1.07,420,1552,360,1690]]);const u=eo(cl((T-tr)/.34));c.save();c.translate((1-u)*900,0);const g=c.createRadialGradient(400,1150,60,400,1150,800);g.addColorStop(0,G+'30');g.addColorStop(1,G+'00');c.fillStyle=g;c.fillRect(-900,0,2200,1920);const P=act(GOOD,K,...C);curve(SP_OK.map(z=>P(...z)),eo(cl((T-ins-.45)/.35)),G,15);c.restore();sfx('whoosh_swipe',tr,.4);
  kt(1030,1010,150,'TRY',W,A(3,'try')-.04,{a:'r'});kt(1030,1160,150,'THIS',W,A(3,'this',2)-.04,{a:'r'});kt(1030,1318,172,'INSTEAD',G,ins,{a:'r',ul:G});if(T>ins+.5)tick(915,1490,64,ins+.5)}
 const o=eio(cl((T-tr)/.36));if(o<1){const q=eo(cl((T-t3)/.24)),sh=T<t3+.3?10*Math.sin(T*85)*(1-(T-t3)/.3):0;c.save();c.translate(540-1300*o+sh,1085+160*o);c.rotate(lp(0,-.045,q)-.5*o);const z=lp(1.35,1,q)+.035*(T-t3);c.scale(z,z);const w=860,h=1060;rr(-w/2,-h/2,w,h,34);c.fillStyle='#000';c.fill();c.save();c.clip();const g=c.createRadialGradient(0,-80,60,0,-80,700);g.addColorStop(0,'#5a1014');g.addColorStop(1,'#0c0304');c.fillStyle=g;c.fillRect(-w/2,-h/2,w,h);const k=.93,X=-45,Yy=440;floor(Yy,k,{x0:-w/2,x1:w/2});const P=fig('bad',X,Yy,k,.9);curve(SP_BAD.map(z_=>P(...z_)),1,R,15);c.restore();rr(-w/2,-h/2,w,h,34);c.strokeStyle=R;c.lineWidth=14;c.stroke();
  if(T>ex){const a=pr(ex,.13),b=pr(ex+.10,.13);c.lineCap='round';c.strokeStyle=R;c.lineWidth=34;c.shadowColor='#000';c.shadowBlur=18;if(a>0){c.beginPath();c.moveTo(-330,-400);c.lineTo(-330+660*a,-400+800*a);c.stroke()}if(b>0&&T>ex+.1){c.beginPath();c.moveTo(330,-400);c.lineTo(330-660*b,-400+800*b);c.stroke()}}c.restore();sfx('es_impact',t3,.34);sfx('slap',ex,.25)}
 kt(540,200,250,'STOP',R,t3+.02,{out:tr});kt(540,404,150,'OVERREACHING',W,A(3,'with')-.02,{out:tr,snd:'pop_soft'})})}

// 4 KNEES: a lens shows the joint while the whole body does it
{const kn=A(4,'knees')-.10,sl=A(4,'slightly')-.10;
S(t4,t5,()=>{const K=[[0,0],[sl,2,.34]],X=300,Yy=1700,k=.87,P=act(GOOD,K,X,Yy,k),n=P.n,KP={stand_db:[[317,862],[331,1130],[346,1425]],m05:[[298,862],[334,1130],[349,1425]]}[n]||[[270,862],[337,1130],[353,1425]],q=P(325,1135);
 lens(735,1130,318,Y,kn,null,()=>{const kk=1.50,LX=735+(FT[0]-325)*kk,LY=1130+(FT[1]-1135)*kk,Q=fig(n,LX,LY,kk),[h,j,a]=KP.map(z=>Q(...z));const dS=Math.atan2(j[1]-a[1],j[0]-a[0]),dT=Math.atan2(h[1]-j[1],h[0]-j[0]);line(j,[j[0]+390*Math.cos(dS),j[1]+390*Math.sin(dS)],'rgba(255,255,255,.75)',7,[18,14]);if(dS-dT>.05){c.fillStyle='rgba(255,198,41,.38)';c.beginPath();c.moveTo(...j);c.arc(j[0],j[1],262,dS,dT,true);c.fill()}line(j,h,CY,13);line(j,a,CY,13);for(const z of[h,a])jt(z,CY,17);jt(j,Y,24)},[q[0],q[1],62]);
 sfx('pop_soft',sl+.25,.3);kt(60,180,150,'BEND YOUR',W,t4+.02,{a:'l',out:sl-.02});kt(60,345,210,'KNEES',Y,kn,{a:'l',out:sl-.02});kt(60,180,210,'SLIGHT',Y,sl+.06,{a:'l',snd:'pop_soft'});kt(60,345,150,'KNEE BEND',W,sl+.16,{a:'l'})})}

// 5 THE CAR DOOR: he pushes it shut with his hips, both hands full. Then the car leaves and the same pose is the exercise
const KC={X:650,Y:1690,k:.90};
{const hp=A(5,'hips')-.08,bk=A(5,'back')-.08,go=A(5,'shutting')-.12,hit=A(5,'door')-.02,lv=A(5,'with')+.10,jt0=A(5,'your',2)-.10;
S(t5,t6,()=>{const K=[[0,0],[bk,1,.16],[go,4,.54]],p=cl((T-go-.06)/(hit-go-.06)),th=T<go+.06?62-4*sm((T-bk)/.2):58*(1-Math.pow(p,2.5)),rock=T>hit?Math.exp(-(T-hit)*9)*Math.sin((T-hit)*46)*7:0;
 const z=kv([[t5,.60],[t5+.28,.62],[bk+.05,1.0],[go,1.04],[hit,1.10],[lv,1.10],[lv+.5,1]]),fx=kv([[t5+.28,420],[bk+.05,520],[go,530],[hit,580],[lv,580],[lv+.5,540]]),fy=1250;
 c.save();c.translate(540,lp(1210,1250,cl((z-.6)/.4)));c.scale(z,z);c.translate(-fx,-fy);const gone=sm((T-lv)/.42);
 {const h0=56,g=c.createLinearGradient(0,KC.Y-h0,0,KC.Y+130);g.addColorStop(0,'#3b3e46');g.addColorStop(.4,'#2a2c33');g.addColorStop(1,'#08080a');c.fillStyle=g;c.fillRect(-900,KC.Y-h0,3000,h0+130);c.fillStyle='#565a64';c.fillRect(-900,KC.Y-h0,3000,3)}
 if(gone<1){c.save();c.beginPath();c.rect(-1000,-400,2650*(1-gone)+0,2600);c.clip();c.translate(0,rock*.5);c.rotate(rock*.0004);car(862,1664,1.58,th);c.restore();if(gone>0){const x=-1000+2650*(1-gone);const g=c.createLinearGradient(x-260,0,x,0);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(x-260,300,262,1334)}}
 const P=act(GOOD,K,KC.X,KC.Y,KC.k,{nofloor:1}),ux={stand_db:222,m05:205,m0:182,m1:166,hinge:156}[P.n];const hip=P(ux,820);
 if(T>hp&&T<hit)larrow(hip[0]-26,hip[0]-215,hip[1]-150,Y,hp,40);
 if(T>jt0){const J=P(...HIPJ);lens(330,1010,265,CY,jt0,null,()=>{const kk=1.75,LX=330+(FT[0]-285)*kk,LY=1010+(FT[1]-858)*kk,Q=xr('hinge',LX,LY,kk),j=Q(...HIPJ);c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(...j,4,...j,90);g.addColorStop(0,'rgba(50,188,227,.75)');g.addColorStop(1,'rgba(50,188,227,0)');c.fillStyle=g;c.fillRect(0,0,1080,1920);c.restore();arc(j[0],j[1],150,150,-1.15,-2.55,Y,pr(jt0+.25,.35),16);jt(j,CY,15)},[J[0],J[1],44])}
 c.restore();
 sfx('whoosh_soft',t5,.3);sfx('whoosh_fast',t5+.3,.3);sfx('car_door',hit-.015,.85);if(T>lv)sfx('whoosh_swipe',lv,.3);
 kt(540,190,190,'PUSH YOUR',W,t5+.02,{out:hp-.04});kt(318,190,225,'HIPS',W,hp,{snd:'pop_soft'});kt(756,190,225,'BACK',Y,bk,{snd:'es_thud',v:.35});
 if(T>go-.35&&T<lv)kt(540,372,88,'LIKE SHUTTING A CAR DOOR',W,A(5,'like')-.05,{out:lv-.18});if(T>jt0+.1)kt(540,385,104,'MOVE AT THE HIP JOINT',CY,jt0+.1)})}

// 6 WEIGHTS: the camera rides down with the dumbbells
{const w=A(6,'weights')-.10,g=A(6,'close')-.10,l=A(6,'legs')-.08;
S(t6,t7,()=>{const up=t6+.06,K=[[0,4],[up,0,.36],[g,5,.62]],HV=kv([[up,1120],[up+.36,930],[g+.05,930],[g+.62,1165]]),C=view([[t6,KC.k,412,1552,KC.X,KC.Y],[t6+.46,1.72,440,1010,470,1120],[t7,1.80,440,1010,470,1120]]);C[1]-=(HV-1010)*.55*cl((C[2]-.9)/.8);const P=act(GOOD,K,...C);sfx('whoosh_fast',t6,.3);
 const o=1-sm((T-g)/.2);al(o,()=>{curve([[600,930],[690,1060],[716,1200],[690,1330]].map(q=>P(...q)),eo(cl((T-t6-.38)/.35)),R,13,{dash:[26,24],head:1});if(T>w+.08){const q=P(735,1030);xmark(Math.min(q[0],960),q[1],58,w+.08)}});
 if(T>g){const y0=P(0,780)[1],y1=P(0,HV+30)[1];curve([P(372,800),P(372,900),P(372,1000),P(372,Math.max(1010,HV+40))],1,G,18,{head:1});if(T>l)tick(930,1330,72,l+.1)}
 topdark(430,560);kt(540,200,150,'KEEP THE WEIGHTS',W,t6+.06);kt(540,390,230,'CLOSE',G,g,{snd:'es_thud',v:.35,ul:G})})}

// 7a STRETCH: whole rep, then the camera moves to the back of the thigh and the muscle lights up from top to bottom
{const lo=A(7,'until')-.20,s=A(7,'stretch')-.10,w=A(7,'without')-.12,th=A(7,'thighs')-.10;
S(t7,w,()=>{const C=view([[t7,.91,420,1552,560,1700],[s-.02,.96,420,1552,560,1700],[s+.55,2.35,...HAM,430,1090],[w,2.5,...HAM,430,1090]]),P=act(GOOD,[[0,0],[lo,4,.50]],...C),q=sm((T-s-.18)/.5);sfx('whoosh_soft',lo,.3);sfx('whoosh_fast',s,.3);
 if(q>0&&P.n=='hinge'){const a=P(150,905),b=P(420,1185);c.save();c.beginPath();c.rect(a[0],a[1],b[0]-a[0],(b[1]-a[1])*q);c.clip();const i=IM.hinge_m,k=C[2];c.globalAlpha=.90+.10*Math.sin(T*8);c.drawImage(i,...P(0,0),i.width*k,i.height*k);c.restore();sfx('es_rise',s+.18,.16)}
 if(T>s+.6){const u=cl((T-s-.6)/.35),m=P(190,1030),e=eo(u)*150;for(const d of[-1,1]){const y0=m[1]+d*40,y1=m[1]+d*(70+e);line([m[0]+(d<0?-4:6),y0],[m[0]+(d<0?-34:36),y1],Y,16);c.save();c.translate(m[0]+(d<0?-34:36),y1);c.rotate(Math.atan2(d,d<0?-.18:.18));c.fillStyle=Y;c.beginPath();c.moveTo(-10,-38);c.lineTo(54,0);c.lineTo(-10,38);c.fill();c.restore()}sfx('swish',s+.6,.25)}
 if(T>th){const h=P(285,1060);al(pr(th,.2),()=>{line([h[0],h[1]],[770,1420],CY,6);jt(h,CY,13)});label(790,1462,84,[['HAMSTRINGS',CY]],CY,th)}
 if(T>s+.2)topdark(430,560);kt(540,180,170,'LOWER UNTIL',W,t7+.03,{out:s-.14});kt(540,200,150,'YOU FEEL A',W,s-.04);kt(540,385,220,'STRETCH',Y,s+.02,{snd:'es_thud',v:.3,ul:Y})});
// 7b the two spines under each other
S(w,t8,()=>{const r=A(7,'rounding')-.10,b=A(7,'back',2)-.08,pan=(y0,h,n,col,dir,t0,k,fy,S1,ok,t1,wd)=>{const q=eo(cl((T-t0)/.34));if(T<t0)return;c.save();c.translate(dir*(1-q)*1100,0);rr(30,y0,1020,h,36);c.fillStyle='#000';c.fill();c.save();c.clip();const g=c.createRadialGradient(480,y0+h/2,40,480,y0+h/2,700);g.addColorStop(0,col+'38');g.addColorStop(1,col+'05');c.fillStyle=g;c.fillRect(0,y0,1080,h);const kk=k*(1+.03*(T-t0)),X=430+(FT[0]-430)*kk,Yy=y0+h*.52+(FT[1]-fy)*kk,P=xr(n,X,Yy,kk,{glow:pr(t0+.25,.35),col,n:9});const O=S1.map(([x,y],i)=>{const a=S1[Math.max(0,i-1)],e=S1[Math.min(S1.length-1,i+1)],L=Math.hypot(e[0]-a[0],e[1]-a[1]);return P(x+(e[1]-a[1])/L*58,y-(e[0]-a[0])/L*58)});curve(O,eo(cl((T-t0-.22)/.5)),col,16);c.restore();rr(30,y0,1020,h,36);c.strokeStyle=col;c.lineWidth=9;c.stroke();if(ok)tick(955,y0+92,56,t1);else xmark(955,y0+92,56,t1);c.restore();kt(1010,y0+h-84,112,wd,col,t1,{a:'r'})};
 sfx('whoosh_swipe',w,.35);pan(330,600,'bad',R,-1,w,1.22,785,SX_BAD,0,r,'ROUNDED');pan(965,600,'hinge',G,1,w+.24,1.22,720,SX_OK,1,b,'NEUTRAL');sfx('whoosh_soft',w+.24,.3);kt(540,200,140,'DO NOT ROUND',W,w+.05)})}

// 8 IT WORKS: his face, then his legs
{const c1=A(8,'really')-.10,l=A(8,'legs')-.10;
S(t8,c1,()=>{const k=2.45+.16*(T-t8),X=470+(FT[0]-380)*k,Yy=1120+(FT[1]-330)*k;const g=c.createRadialGradient(540,900,80,540,900,900);g.addColorStop(0,'#4a3606');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(0,0,1080,1920);const q=pr(t8+.02,.25,back);c.save();c.translate(540,420);c.scale(q,q);text(0,0,455,'A',[['WOW!',Y]]);c.restore();fig('stand_db',X,Yy,k);sfx('es_pop',t8+.03,.35)});
S(c1,t9,()=>{const C=view([[c1,.88,400,1552,540,1700],[l+.05,1.0,400,1552,580,1700],[t9,1.10,380,1400,580,1540]]),P=act(GOOD,[[0,0],[c1+.02,4,.44]],...C,{m:cl((T-c1-.3)/.15)});sfx('whoosh_soft',c1,.3);if(P.n=='hinge'){const h=P(...HAM);ring2(h[0],h[1],132,G,c1+.46,13)}
 kt(540,200,170,'I FEEL MY LEGS',W,c1+.02,{out:l+.24});kt(540,170,150,"THAT'S",W,l+.36);kt(540,355,210,'BETTER!',G,l+.44,{snd:'es_chime',v:.3});if(T>l+.2)tick(905,1480,76,l+.2)})}

// 9 SIDE BY SIDE: both do the same rep, the paths show the difference
S(t9,t10,()=>{const b1=A(9,'better')-.08,c1=A(9,'control')-.08,b2=A(9,'better',2)-.08,te=A(9,'technique')-.08,q=eo(cl((T-t9+.05)/.34)),d=70,half=(s)=>{const bad=s<0,col=bad?R:G,off=(1-q)*380*s;c.save();c.beginPath();if(bad){c.moveTo(0,440);c.lineTo(540+d/2,440);c.lineTo(540-d/2,1500);c.lineTo(0,1500)}else{c.moveTo(540+d/2,440);c.lineTo(1080,440);c.lineTo(1080,1500);c.lineTo(540-d/2,1500)}c.clip();c.translate(off,0);const g=c.createLinearGradient(0,440,0,1500);g.addColorStop(0,col+'10');g.addColorStop(1,col+'4a');c.fillStyle=g;c.fillRect(-600,440,2280,1060);const k=.69,K=[[0,0],[t9+.45,bad?3:4,.42],[b2-.35,0,.38],[te-.10,bad?3:4,.42]],X=bad?262:800,Yy=1450,P=act(bad?BAD:GOOD,K,X,Yy,k,{m:1,fl:{h1:40}}),n=P.n,dn=n==(bad?'bad':'hinge');
  const path=bad?[[612,930],[655,1060],[680,1190],[688,1330]]:[[600,930],[606,1000],[608,1060],[608,1130]];if(T>t9+.5)curve(path.map(z=>P(...z)),eo(cl((T-t9-.5)/.4)),'#ffffff',9,{blur:8,dash:[16,14],head:1});if(dn)curve((bad?SP_BAD:SP_OK).map(z=>P(...z)),1,col,12);c.restore()};
 half(-1);half(1);c.save();c.globalAlpha*=q;c.strokeStyle='#fff';c.lineWidth=9;c.beginPath();c.moveTo(540+d/2,440);c.lineTo(540-d/2,1500);c.stroke();c.restore();sfx('whoosh_swipe',t9,.35);
 if(T>t9+.5)sfx('pop_soft',t9+.5,.3);kt(262,1575,76,'EXCESSIVE REACH',R,t9+.42);kt(800,1575,76,'CONTROLLED HINGE',G,t9+.62);xmark(86,530,46,t9+.55);if(T>t9+.75)tick(994,530,46,t9+.75);
 kt(540,240,220,'EXACTLY',W,t9+.04,{out:b1-.05});kt(540,140,130,'BETTER',W,b1);kt(540,312,190,'CONTROL',G,c1,{out:b2-.04,snd:'pop_soft'});kt(540,312,190,'TECHNIQUE',G,te,{snd:'pop_soft'})});

// 10 QUESTION: starts on the muscle, pulls out
S(t10,99,()=>{const z=eio(cl((T-t10)/.75)),k=lp(1.9,.80,z),i=IM.back2,fx=480,fy=lp(540,830,z),X=540-fx*k,Yy=lp(1060,1060,z)-fy*k,P=(u,v)=>[X+u*k,Yy+v*k],cm=A(10,'comment')-.08,b=A(10,'back')-.10,l=A(10,'legs')-.10;c.drawImage(i,X,Yy,i.width*k,i.height*k);sfx('whoosh_soft',t10,.35);
 const pu=(x,y,w,h,col,a)=>al(a,()=>{c.globalCompositeOperation='lighter';c.translate(x,y);c.scale(w*k/.8,h*k/.8);const g=c.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill()}),B=P(480,530),L1=P(372,980),L2=P(588,980),on=T>l?2:T>b?1:0;
 pu(...B,170,190,'rgba(255,40,40,.55)',on==1?1:.35+.25*Math.sin(T*6));for(const q of[L1,L2])pu(...q,110,150,'rgba(40,220,80,.5)',on==2?1:.35-.25*Math.sin(T*6));
 topdark(330,470);kt(540,160,130,'WHERE DO YOU',W,t10+.02,{out:cm-.05});kt(540,335,190,'FEEL IT?',Y,A(10,'feel')-.08,{out:cm-.05,snd:'pop_soft'});{const s0=184,w1=txtW([['BACK ',R]],s0,'A'),w2=txtW([['OR ',W]],s0,'A'),x0=540-txtW([['BACK OR LEGS?',W]],s0,'A')/2;kt(x0,235,s0,'BACK',R,b,{a:'l'});kt(x0+w1,235,s0,'OR',W,A(10,'or')-.08,{a:'l'});kt(x0+w1+w2,235,s0,'LEGS?',G,l,{a:'l'})}if(T>cm&&T<b)kt(540,235,150,'COMMENT',W,cm,{out:b-.06});
 const tg=(x,y,tx,col,t0,to)=>{if(T<t0)return;sfx('es_pop',t0,.35);const q=pr(t0,.22,back);line([x,y],to,col,7);c.save();c.translate(x,y);c.scale(q,q);rr(-135,-70,270,140,34);c.fillStyle=col;c.fill();text(0,4,96,'A',[[tx,'#fff']]);c.restore()};tg(165,1380,'BACK',R,b,[B[0]-60,B[1]+30]);tg(915,1380,'LEGS',G,l,[L2[0]+30,L2[1]])});

function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

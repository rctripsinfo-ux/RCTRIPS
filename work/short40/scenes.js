// SHORT 40 "The Push-Up Staircase". Own complete drawings, surfaces and staircase drawn in code, one narrator. Drawing kit from short39.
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
/** smooth line through points, drawn up to q */
function curve(pts,q,col,lw,o={}){if(q<=0)return;const S=[];for(let i=0;i<pts.length-1;i++){const a=pts[Math.max(0,i-1)],b=pts[i],d=pts[i+1],e=pts[Math.min(pts.length-1,i+2)];for(let j=0;j<14;j++){const t=j/14,f=u=>.5*(2*b[u]+(d[u]-a[u])*t+(2*a[u]-5*b[u]+4*d[u]-e[u])*t*t+(3*b[u]-a[u]-3*d[u]+e[u])*t*t*t);S.push([f(0),f(1)])}}S.push(pts[pts.length-1]);const n=Math.max(1,Math.floor(q*(S.length-1)));c.save();c.shadowColor=col;c.shadowBlur=o.blur??20;c.strokeStyle=col;c.lineWidth=lw;c.lineCap=c.lineJoin='round';if(o.dash)c.setLineDash(o.dash);c.beginPath();c.moveTo(...S[0]);for(let i=1;i<=n;i++)c.lineTo(...S[i]);c.stroke();c.setLineDash([]);if(o.dots)for(let i=0;i<=n;i+=14)jt(S[i],col,lw*.85);if(o.head){const a=S[Math.max(0,n-3)],b=S[n],d=Math.atan2(b[1]-a[1],b[0]-a[0]);c.translate(...b);c.rotate(d);c.fillStyle=col;c.beginPath();c.moveTo(-lw*.6,-lw*2);c.lineTo(lw*3,0);c.lineTo(-lw*.6,lw*2);c.fill()}c.restore()}
/** arrow pointing left, with a tail that grows */
const larrow=(x0,x1,y,col,t0,lw=34)=>{const q=pr(t0,.30,back);if(T<t0)return;sfx('swish',t0,.35);const e=x0+(x1-x0)*q+10*Math.sin(T*9);c.save();c.shadowColor=col;c.shadowBlur=18;c.fillStyle=col;c.fillRect(e+lw*1.6,y-lw/2,Math.max(0,x0-e-lw*1.6),lw);c.beginPath();c.moveTo(e+lw*1.8,y-lw*1.5);c.lineTo(e,y);c.lineTo(e+lw*1.8,y+lw*1.5);c.fill();c.restore()};
const label=(x,y,s,parts,col,t0)=>{if(T<t0)return;sfx('click_soft',t0,.4);al(pr(t0,.16),()=>{const w=txtW(parts,s,'A')+s*.8;rr(x-w/2,y-s*.82,w,s*1.6,s*.35);c.fillStyle='rgba(0,0,0,.92)';c.fill();c.strokeStyle=col;c.lineWidth=6;c.stroke();text(x,y+s*.03,s,'A',parts)})};


/** one word slides up out of a mask exactly when it is spoken. a: l c r */
function kt(x,y,s,str,col,t0,o={}){if(T<t0||(o.out&&T>o.out+.16))return;const q=eo(cl((T-t0)/.20)),u=o.out?sm((T-o.out)/.16):0,w=txtW([[str,col]],s,'A'),X=o.a=='l'?x:o.a=='r'?x-w:x-w/2;if(o.snd)sfx(o.snd,t0,o.v||.3);c.save();c.beginPath();c.rect(X-30,y-s*.66,w+60,s*1.30);c.clip();const yy=y+(1-q)*s*1.15-u*s*1.15;F(s,'A');c.textBaseline='middle';c.lineJoin='round';c.strokeStyle='#000';c.lineWidth=s*.11;c.strokeText(str,X,yy);c.fillStyle=col;c.fillText(str,X,yy);if(o.ul){c.fillStyle=o.ul;c.fillRect(X,y+s*.53,w*eo(cl((T-t0-.12)/.25)),s*.07)}c.restore()}
/** round lens that opens from a point */
function lens(x,y,r,col,t0,t1,fn,from){const q=pr(t0,.34)*(t1?1-sm((T-t1)/.22):1);if(T<t0||q<=.01)return;sfx('es_swish',t0,.35);const R0=r*q,cx=from?lp(from[0],x,q):x,cy=from?lp(from[1],y,q):y;if(from){c.strokeStyle=col;c.lineWidth=5;for(const s of[-1,1]){c.beginPath();c.moveTo(from[0],from[1]+s*(from[2]||40));c.lineTo(cx-R0*.3,cy+s*R0*.95);c.stroke()}c.beginPath();c.arc(from[0],from[1],from[2]||40,0,7);c.stroke()}c.save();c.beginPath();c.arc(cx,cy,R0,0,7);c.fillStyle='#000';c.fill();c.clip();fn();c.restore();c.save();c.shadowColor=col;c.shadowBlur=18;c.strokeStyle=col;c.lineWidth=10;c.beginPath();c.arc(cx,cy,R0,0,7);c.stroke();c.restore()}
const xmark=(x,y,s,t0)=>{if(T<t0)return;sfx('es_error',t0,.20);const q=pr(t0,.2,back);c.save();c.translate(x,y);c.scale(q,q);c.fillStyle=R;c.beginPath();c.arc(0,0,s,0,7);c.fill();c.strokeStyle='#fff';c.lineWidth=s*.24;c.lineCap='round';for(const d of[-1,1]){c.beginPath();c.moveTo(-s*.4,-s*.4*d);c.lineTo(s*.4,s*.4*d);c.stroke()}c.restore()};


// ================= FIGURES: each pose is its own complete drawing; positions are world units (1330 = body height of H)
const FR=()=>Math.floor(T*30+.001)/30;
/** [scale to the common body size, x and y of the toe tip on the ground in the drawing] */
const PO={inc_a:[1,327,987],inc_m:[1,327,987],inc_b:[1,328,987],lo_a:[1,327,987],hi_a:[1.21,429,988],flo_a:[1.02,259,842],knee_a:[.84,560,901],knee_m:[.84,560,901],knee_b:[.84,560,901]};
const INC=['inc_a','inc_m','inc_b'],KNE=['knee_a','knee_m','knee_b'];
/** K=[[t,pose],...] hard steps between complete drawings, on whole frames */
const at=(K,t)=>{let v=K[0][1];for(const[a,p]of K)if(t>=a-.001)v=p;return v};
/** one controlled repetition: slow down, short stop at the bottom, a little faster up */
const rep=(t,o={})=>{const a=o.a||.25,h=o.h||.34,u=o.u||.15;return[[0,0],[t,1],[t+a,2],[t+a+h,1],[t+a+h+u,0]]};
/** figure with its toe (or knee) point at world X,Y; c is already in world space */
function fig(n,X,Y,a=1){const[s,u,v]=PO[n],i=IM[n];al(a,()=>c.drawImage(i,X-u*s,Y-v*s,i.width*s,i.height*s));return(x,y)=>[X+(x+10-u)*s,Y+(y+10-v)*s]}
const act=(S,K,X,Y)=>{const n=S[at(K,FR())],p=fig(n,X,Y);p.n=n;return p}; // no trail, no blend
/** world camera: keys [t, zoom, world x, world y, screen x, screen y, roll]; one eased path, zoom in log steps */
const cam3=K=>{const g=i=>kv(K.map(q=>[q[0],q[i]||0])),z=Math.exp(kv(K.map(q=>[q[0],Math.log(q[1])])));c.translate(g(4),g(5));c.rotate(g(6));c.scale(z,z);c.translate(-g(2),-g(3));return{z,S:(x,y)=>{const r=g(6),dx=(x-g(2))*z,dy=(y-g(3))*z;return[g(4)+dx*Math.cos(r)-dy*Math.sin(r),g(5)+dx*Math.sin(r)+dy*Math.cos(r)]}}};
// ---- ground and the three stable surfaces, drawn in code. x = left edge, y = ground, h = height; the hands rest on the front edge of the top
const INK='#07080b';
const shade=(x0,y0,x1,y1,...C)=>{const g=c.createLinearGradient(x0,y0,x1,y1);C.forEach((q,i)=>g.addColorStop(i/(C.length-1),q));return g};
const quad=(P,f,lw=5)=>{c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fillStyle=f;c.fill();if(lw){c.strokeStyle=INK;c.lineWidth=lw;c.lineJoin='round';c.stroke()}};
const soft=(x0,x1,y,h)=>{c.save();c.translate((x0+x1)/2,y);c.scale((x1-x0)/2,h);const g=c.createRadialGradient(0,0,.1,0,0,1);g.addColorStop(0,'rgba(0,0,0,.9)');g.addColorStop(.7,'rgba(0,0,0,.6)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()};
const ground2=(x0,x1,y,o={})=>{c.fillStyle=shade(0,y-46,0,y+(o.h||150),'#454953','#2b2e36','#0b0c0f');c.fillRect(x0,y-46,x1-x0,46+(o.h||150));c.fillStyle='#6a6f7b';c.fillRect(x0,y-46,x1-x0,4)};
const wood=(x,y,w,h)=>{c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.fillStyle=shade(x,y,x+w,y+h,'#c79458','#a97540','#835629');c.fillRect(x,y,w,h);c.strokeStyle='rgba(70,38,14,.38)';c.lineWidth=3;for(let i=0;i<9;i++){const yy=y+h*(i+.5)/9;c.beginPath();c.moveTo(x,yy);c.bezierCurveTo(x+w*.3,yy+((i*37)%17-8),x+w*.6,yy-((i*53)%19-9),x+w,yy+((i*29)%13-6));c.stroke()}c.restore()};
function bench(x,y,h){const w=560,t=y-h;soft(x-30,x+w+30,y+4,26);for(const u of[x+62,x+w-112]){quad([[u,t+70],[u+50,t+70],[u+50,y-26],[u,y-26]],shade(u,0,u+50,0,'#8f96a3','#d5dae2','#6c7380'));quad([[u-58,y-30],[u+108,y-30],[u+122,y+4],[u-72,y+4]],shade(0,y-30,0,y+4,'#aab1bd','#4d525d'))}quad([[x+50,t+54],[x+w-50,t+54],[x+w-50,t+84],[x+50,t+84]],shade(0,t+54,0,t+84,'#c3c9d3','#737a87'));c.beginPath();c.roundRect(x,t-20,w,78,24);c.fillStyle=shade(0,t-20,0,t+58,'#4a5160','#2b303b','#14171d');c.fill();c.strokeStyle=INK;c.lineWidth=6;c.stroke();c.beginPath();c.roundRect(x+5,t-16,w-10,22,11);c.fillStyle='rgba(160,172,196,.34)';c.fill();c.strokeStyle='#e0352f';c.lineWidth=5;c.beginPath();c.moveTo(x+16,t+40);c.lineTo(x+w-16,t+40);c.stroke()}
function counter(x,y,h){const w=620,t=y-h;soft(x-20,x+w+40,y+4,26);quad([[x+22,t+40],[x+w-10,t+40],[x+w-10,y-34],[x+22,y-34]],shade(x,0,x+w,0,'#e9e6df','#cfcac0','#b4aea3'));quad([[x+44,y-34],[x+w-24,y-34],[x+w-24,y+2],[x+44,y+2]],'#2a2622');for(let i=0;i<2;i++){const a=x+44+i*276,b=a+254;quad([[a,t+66],[b,t+66],[b,y-58],[a,y-58]],shade(a,t,b,y,'#f4f1ea','#d8d3c9'),4);quad([[a+26,t+94],[b-26,t+94],[b-26,y-86],[a+26,y-86]],shade(a,t,b,y,'#dcd7cc','#eae6dd'),3);const hx=i?a+36:b-52;c.beginPath();c.roundRect(hx,t+150,16,110,8);c.fillStyle=shade(hx,0,hx+16,0,'#8b919c','#e9edf3','#7a808b');c.fill();c.strokeStyle=INK;c.lineWidth=3;c.stroke()}c.save();c.beginPath();c.roundRect(x-10,t-18,w+40,62,8);c.clip();wood(x-10,t-18,w+40,62);c.fillStyle='rgba(255,225,175,.35)';c.fillRect(x-10,t-18,w+40,20);c.restore();c.beginPath();c.roundRect(x-10,t-18,w+40,62,8);c.strokeStyle=INK;c.lineWidth=6;c.stroke()}
function plinth(x,y,h){const w=560,t=y-h;soft(x-20,x+w+30,y+4,24);wood(x,t-16,w,h+18);c.fillStyle='rgba(255,225,175,.40)';c.fillRect(x,t-16,w,20);c.strokeStyle=INK;c.lineWidth=6;c.strokeRect(x,t-16,w,h+18);for(const u of[x+34,x+w-34])for(const v of[t+34,y-24]){c.fillStyle='#4a3520';c.beginPath();c.arc(u,v,7,0,7);c.fill()}c.beginPath();c.roundRect(x+w/2-62,t+h*.44,124,30,15);c.fillStyle='#3a2612';c.fill();c.lineWidth=4;c.stroke()}
/** cyan body line with end caps; q = drawn part */
const bline=(a,b,q,col=CY,lw=15)=>{if(q<=0)return;const e=[lp(a[0],b[0],q),lp(a[1],b[1],q)];c.save();c.shadowColor=col;c.shadowBlur=26;line(a,e,col,lw);c.restore();jt(a,col,lw*1.25);if(q>.98)jt(b,col,lw*1.25)};

// ---------------- times (spoken words)
const tS=A(1,'should')-.10,tK=A(2)-.10,tB=A(2,'but')-.10,tI=A(3)-.10,tJ=A(3,'just')-.12,tH=A(4)-.12,tG=A(6)-.10,tT=A(6,'try')-.10,END=LINES[5][LINES[5].length-1][1]+.45;
const G0=1640; // ground line on the screen for the exercise shots

// 1 HANDS: extreme close-up on the bench, one pull back to the whole position. hands.png covers exactly the same spot of inc_a (x4.267) and only adds detail while we are close
let HD=null;const handsLayer=()=>{if(HD)return HD;const i=IM.hands;HD=document.createElement('canvas');HD.width=i.width;HD.height=i.height;const x=HD.getContext('2d');x.drawImage(i,0,0);x.globalCompositeOperation='destination-in';const g=x.createLinearGradient(0,20,0,230);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');x.fillStyle=g;x.fillRect(0,0,i.width,i.height);return HD};
const shot1=()=>{const Q=cam3([[0,3.9,1125,655,520,760],[.50,3.60,1125,655,520,760],[1.55,.835,745,560,542,770],[tS+.5,.855,745,560,542,770]]);ground2(-2000,4000,977,{h:330});bench(1042,977,294);soft(120,345,982,18);fig('inc_a',317,977);const a=cl((Q.z-1.7)/.7);if(a>0)al(a,()=>{const s=1/4.2667;c.drawImage(handsLayer(),980-10*s,520-10*s,IM.hands.width*s,IM.hands.height*s)})};
S(0,tS+.34,()=>{const o=eio(cl((T-tS)/.34));c.save();c.translate(0,-1950*o);shot1();c.restore();sfx('es_impact',.05,.34);sfx('whoosh_fast',.55,.35);
 if(T<tS){kt(540,1285,150,"CAN'T DO A",W,-.3,{out:tS-.14});kt(540,1437,162,'FULL PUSH-UP?',Y,A(1,'full')-.10,{out:tS-.14})}});

// 2 THE CHOICE: the first shot leaves upwards, the two slanted cards follow it from below, edge to edge. Inside, floor and bench stay level
{const kn=A(1,'knees')-.20,be=A(1,'or')-.06,bw=A(1,'bench')-.12;
S(tS,tK,()=>{const o=eio(cl((T-tS)/.34));c.save();c.translate(0,1950*(1-o));
 const card=(P,col,lit,fn)=>{c.save();const tr=()=>{c.beginPath();P.forEach((z,i)=>c[i?'lineTo':'moveTo'](...z));c.closePath()};tr();c.save();c.clip();c.save();fn();c.restore();if(lit<1)al(1-lit,()=>{c.fillStyle='rgba(0,0,0,.72)';c.fillRect(-50,-50,1200,2000)});c.restore();tr();c.strokeStyle=col;c.globalAlpha*=.35+.65*lit;c.lineWidth=14;c.lineJoin='round';c.stroke();c.restore()};
 const l2=sm((T-be)/.25),l1=1-.62*l2+.62*sm((T-be-.95)/.3);
 card([[-40,140],[1120,-60],[1120,760],[-40,960]],CY,l1,()=>{c.fillStyle=shade(0,0,1080,960,'#11495a','#071a21');c.fillRect(-50,-100,1200,1200);c.translate(545,742);c.scale(.90,.90);c.translate(-748,0);ground2(-900,2500,0,{h:400});soft(330,620,4,20);soft(950,1180,8,18);act(KNE,[[0,0],[kn+.10,1],[kn+.35,2],[be+.05,1],[be+.20,0]],560,0)});
 card([[-40,1010],[1120,810],[1120,1590],[-40,1790]],Y,.0+1*l2,()=>{c.fillStyle=shade(0,810,1080,1790,'#5a440a','#171104');c.fillRect(-50,760,1200,1200);c.translate(520,1592);c.scale(.80,.80);c.translate(-440,0);ground2(-900,2600,0,{h:400});bench(725,0,294);soft(-200,30,4,20);act(INC,[[0,0],[bw-.15,1],[bw+.10,2]],0,0)});
 c.save();c.translate(262,262);c.rotate(-.171);kt(0,0,190,'KNEES',CY,kn);c.restore();c.save();c.translate(338,1080);c.rotate(-.171);kt(0,0,168,'OR BENCH?',Y,bw);c.restore();c.restore();
 sfx('whoosh_swipe',tS,.38);sfx('es_thud',be,.22)})}

// 3 + 4 KNEE PUSH-UP: one controlled rep with a still camera, then the line from the head through the hips to the knees
const KL={h:[1262,205],m:[775,655],k:[597,820]},IL={h:[1142,62],k:[505,660],f:[172,905]};
{const us=A(2,'useful')-.10,sh=A(2,'shorten')-.08,li=A(2,'line')-.08,bo=A(2,'body')-.06,z=.90;
S(tK,tI,()=>{c.save();const Q=cam3([[tK,z,745,-300,540,1085],[bo,z,745,-300,540,1085],[bo+.55,1.0,800,-300,540,1085],[tI,1.02,800,-300,540,1085]]);ground2(-2000,4000,0,{h:640});soft(330,620,4,20);soft(950,1180,8,18);const P=act(KNE,rep(tK+.16,{a:.25,h:.32,u:.15}),560,0);c.restore();
 if(T>sh){const a=Q.S(...P(...KL.h)),m=Q.S(...P(...KL.m)),b=Q.S(...P(...KL.k)),q=cl((T-sh)/.75);bline(a,b,eo(q),CY,20);if(q>.55)jt(m,W,17);if(q>.98)ring2(b[0],b[1],74,CY,sh+.75,10);sfx('es_rise',sh,.16)}
 if(T<tB){kt(60,225,255,'KNEE',W,tK+.04,{a:'l',out:tB-.16});kt(60,455,190,'PUSH-UPS',W,A(2,'push-ups')-.08,{a:'l',out:tB-.16});if(T>us&&T<tB-.02){kt(1020,225,178,'USEFUL',G,us,{a:'r',out:tB-.16});if(T<tB-.14)tick(945,420,62,us+.14)}}
 kt(60,225,250,'SHORTER',W,sh,{a:'l'});kt(60,492,280,'LINE',CY,li,{a:'l'})})}

// 5 INCLINE: rep with a still camera; then both bodies under each other in the same scale, short line against long line
{const cp=A(3,'that')-.10,lg=A(3,'long')-.10,hd=A(3,'head')-.10,hl=A(3,'to')-.02,z=.845;
S(tI,cp,()=>{c.save();cam3([[tI,z,420,-430,540,1010]]);ground2(-2000,4000,0,{h:600});bench(725,0,294);soft(-200,30,4,20);act(INC,rep(A(3,'push-ups')-.18,{a:.26,h:.34,u:.15}),0,0);c.restore();sfx('whoosh_soft',tI,.25);
 kt(540,290,330,'INCLINE',W,tI+.03)});
S(cp,tJ,()=>{const q=eo(cl((T-cp)/.35)),k=.742,g1=700,g2=1496,pt=(x0,y0,n,X,x,y)=>{const[s,u,v]=PO[n];return[x0+(X+(x+10-u)*s)*k,y0+(y+10-v)*s*k]};
 // upper half: knees
 c.save();c.beginPath();c.rect(0,0,1080,760);c.clip();c.translate(0,-760*(1-q));c.fillStyle=shade(0,0,0,760,'#0b2c37','#061216');c.fillRect(0,0,1080,760);c.save();c.translate(540-748*k,g1);c.scale(k,k);ground2(-900,2500,0,{h:90});soft(330,620,4,20);soft(950,1180,8,18);fig('knee_a',560,0);c.restore();
 const dy=-760*(1-q);if(T>cp+.2){const a=pt(540-748*k,g1,'knee_a',560,...KL.h),b=pt(540-748*k,g1,'knee_a',560,...KL.k);bline(a,b,eo(cl((T-cp-.2)/.35)),CY,17)}c.restore();
 // lower half: incline
 c.save();c.translate(0,0);c.beginPath();c.rect(0,772,1080,1148);c.clip();c.save();c.translate(540-420*k,g2);c.scale(k,k);ground2(-900,2600,0,{h:420});bench(725,0,294);soft(-200,30,4,20);fig('inc_a',0,0);c.restore();
 const X0=540-420*k,a=pt(X0,g2,'inc_a',0,...IL.h),m=pt(X0,g2,'inc_a',0,...IL.k),b=pt(X0,g2,'inc_a',0,...IL.f);if(T>hd){const u=eo(cl((T-hd)/.34)),w=eo(cl((T-hl)/.42));bline(a,m,u,CY,20);if(w>0)bline(m,b,w,CY,20);if(u>.98){jt(a,CY,25);jt(m,W,18)}if(w>.98)ring2(b[0],b[1],70,CY,hl+.42,10)}c.restore();
 c.fillStyle='#fff';c.fillRect(0,760,1080*q,12);
 kt(50,190,150,'SHORTER',W,cp+.25,{a:'l'});kt(50,920,210,'LONGER',CY,lg,{a:'l'});sfx('es_thud',cp,.25);sfx('es_rise',hd,.18)});
// 6 the same line, now on the floor
S(tJ,tH,()=>{const q=eio(cl((T-tJ)/.34));c.save();const Q=cam3([[tJ,.742,420,-430,540,1177],[tJ+.38,.825,495,-300,540,1060],[tH,.84,495,-300,540,1060]]);ground2(-2000,4000,0,{h:640});soft(-170,30,4,20);soft(930,1120,6,16);const P=fig('flo_a',0,0);c.restore();sfx('es_thud',tJ,.3);
 const w=(x,y)=>Q.S(x-317,y-977),i0=w(...IL.h),i1=w(...IL.f),f0=Q.S(...P(1285,262)),f1=Q.S(...P(140,735));bline([lp(i0[0],f0[0],q),lp(i0[1],f0[1],q)],[lp(i1[0],f1[0],q),lp(i1[1],f1[1],q)],1,CY,20);
 kt(540,215,190,'JUST LIKE A',W,tJ+.04);kt(540,430,188,'FULL PUSH-UP',CY,A(3,'full')-.08)})}

// 7-10 THE PUSH-UP STAIRCASE: real stone steps that come down towards the viewer, one surface on each. Nothing moves except the camera and the light
const ST=[{n:'hi_a',w:'COUNTER',x:0,y:0,top:-1210},{n:'inc_a',w:'BENCH',x:575,y:905,top:-1000},{n:'lo_a',w:'BOX',x:975,y:1665,top:-860},{n:'flo_a',w:'FLOOR',x:1255,y:2290,top:-700}],SL=i=>-900-i*130,SR=i=>2760+i*130,BOT=3100;
/** every step is painted once (art never changes), then only its light changes */
const SC_=[];const stepArt=i=>{if(SC_[i])return SC_[i];const s=ST[i],q=document.createElement('canvas'),x0=SL(i)-20,y0=s.top,nx=ST[i+1],h=(nx?nx.y-s.y:BOT-s.y)+80;q.width=SR(i)-SL(i)+40;q.height=-y0+h+60;const old=c;c=q.getContext('2d');c.translate(-x0,-y0);const L=SL(i),R0=SR(i);
 quad([[L+70,-92],[R0-70,-92],[R0,46],[L,46]],shade(0,-92,0,46,'#59606e','#98a0b0'),0);c.fillStyle=shade(0,46,0,h,'#565d6b','#363b46','#20232a');c.fillRect(L,46,R0-L,h);c.fillStyle='#c3cad8';c.fillRect(L,40,R0-L,10);c.strokeStyle='rgba(0,0,0,.34)';c.lineWidth=6;
 const rows=Math.max(1,Math.round((h-60)/250));for(let r=0;r<rows;r++){const ya=50+r*(h-50)/rows,yb=50+(r+1)*(h-50)/rows;c.beginPath();c.moveTo(L,yb);c.lineTo(R0,yb);c.stroke();for(let u=L+(r%2?190:380);u<R0;u+=380){c.beginPath();c.moveTo(u,ya);c.lineTo(u,yb);c.stroke()}}
 let sd=7+i;for(let k=0;k<420;k++){sd=(sd*16807)%2147483647;const u=L+(sd%10000)/10000*(R0-L);sd=(sd*16807)%2147483647;const v=50+(sd%10000)/10000*(h-60);c.fillStyle=k%2?'rgba(255,255,255,.04)':'rgba(0,0,0,.09)';c.fillRect(u,v,16+(sd%30),5)}
 soft(s.x-210,s.x+40,6,20);if(i==0)counter(s.x+(982+10-429)*1.21,0,518);if(i==1)bench(s.x+725,0,294);if(i==2)plinth(s.x+748,0,145);if(i==3)soft(s.x+930,s.x+1120,6,18);fig(s.n,s.x,0);c=old;return SC_[i]={q,x:x0,y:s.y+y0}};
/** word on the wall next to its step: [x, y above the step, size, align] in world units */
const WP=[[1400,-150,265,'l'],[-395,-165,265,'l'],[-395,-165,265,'l'],[-395,-165,265,'l']];
function stairs(lit,word,gold=()=>0){ST.forEach((s,i)=>{const on=lit(i),a=stepArt(i);c.save();c.filter=`brightness(${(.24+.80*on).toFixed(3)}) saturate(${(.5+.5*on).toFixed(3)})`;c.drawImage(a.q,a.x,a.y);c.restore();
  const col=i==3?G:CY;if(on>.03)al(on,()=>{c.save();c.shadowColor=col;c.shadowBlur=40;c.fillStyle=col;c.fillRect(SL(i),s.y+38,SR(i)-SL(i),15);c.restore()});
  const gq=gold(i);if(gq>0){const m=1020,h=1950*gq;c.save();c.shadowColor=Y;c.shadowBlur=60;c.fillStyle=Y;c.fillRect(m-h,s.y+28,2*h,32);c.restore()} // behind the next figure, in front of its own step
  const w=word(i);if(w>.01){const[x,y,z]=WP[i];al(w,()=>text(x,s.y+y,z,'A',[[s.w,i==3?G:W]],{left:1,stroke:26}))}})}
{const g1=A(4,'as')-.05,s2=A(4,'get')-.05,s3=A(4,'move')-.02,lo=A(4,'lower')-.10,sb=A(4,'stable')-.12,m=A(5)-.10,gr=A(5,'gradually')-.10,re=A(5,'resistance')-.10,f=A(6,'full')-.20,hi=A(6,'higher')-.10,ab=.352,AY=.0;
 const CX=i=>ST[i].x+[530,545,548,495][i],P0=(t,i,z,sy=1075,dy=-430)=>[t,z,CX(i),ST[i].y+dy,540,sy],ALL=t=>[t,ab,1020,560,540,938];
 const C=[P0(tH,0,.755,985,-500),P0(sb-.05,0,.755,985,-500),[sb+.40,1.80,ST[0].x+835,-470,540,1010],[g1-.02,1.86,ST[0].x+835,-470,540,1010],P0(s2+.45,1,.765,1010),P0(s3,1,.775,1010),P0(lo+.12,2,.77,1055,-360),P0(m,2,.78,1055,-360),ALL(m+.62),ALL(tG-.1),P0(f+.05,3,.80,1060,-300),P0(tT,3,.815,1060,-300),ALL(tT+.80),ALL(99)];
 const seq=[m+.45,gr-.02,gr+.30,gr+.62],all=i=>sm((T-seq[i])/.22)*(1-sm((T-tG+.05)/.2));
 const lit=i=>{let v=i==0?sm((T-tH+.1)/.3)*(1-sm((T-s2)/.3)):i==1?sm((T-s2)/.3)*(1-sm((T-s3-.2)/.3)):i==2?sm((T-s3-.2)/.3)*(1-sm((T-m)/.3)):0;v=Math.max(v,all(i));if(i==3)v=Math.max(v,sm((T-tG)/.3));if(T>tT&&i<3)v=Math.max(v,(i?.72:.9)*sm((T-tT)/.6));if(i==0)v=Math.max(v,sm((T-hi)/.25));if(T>hi)v=Math.max(v,sm((T-A(6,'knees')-.05-i*.42)/.25));return v};
 const word=i=>{const fin=T>tT+.35?(i==0||i==3?sm((T-tT-.35)/.25):0):0;return Math.max(all(i),fin)};
 S(tH,99,()=>{c.save();cam3(C);stairs(lit,word,i=>{const t=i?A(6,'knees')+.05+i*.42:hi;return T>t?pr(t,.35):0});
  if(T>gr){const q=sm((T-gr)/1.25)*(1-sm((T-tG+.1)/.2));if(q>0){ // gradually more: the arrow starts thin and ends thick
   const a=[2225,-60],b=[2405,1230],e=[lp(a[0],b[0],q),lp(a[1],b[1],q)],d=Math.atan2(b[1]-a[1],b[0]-a[0]),n=[-Math.sin(d),Math.cos(d)],w0=12,w1=lp(12,72,q);c.save();c.shadowColor=Y;c.shadowBlur=30;c.fillStyle=Y;c.beginPath();c.moveTo(a[0]+n[0]*w0,a[1]+n[1]*w0);c.lineTo(e[0]+n[0]*w1,e[1]+n[1]*w1);c.lineTo(e[0]+n[0]*w1*2,e[1]+n[1]*w1*2);c.lineTo(e[0]+Math.cos(d)*w1*2.5,e[1]+Math.sin(d)*w1*2.5);c.lineTo(e[0]-n[0]*w1*2,e[1]-n[1]*w1*2);c.lineTo(e[0]-n[0]*w1,e[1]-n[1]*w1);c.lineTo(a[0]-n[0]*w0,a[1]-n[1]*w0);c.closePath();c.fill();c.restore()}}
  c.restore();
  sfx('whoosh_soft',tH,.25);sfx('es_thud',s2+.40,.28);sfx('es_thud',lo+.08,.28);sfx('whoosh_soft',m,.3);sfx('whoosh_soft',tG,.25);sfx('es_chime',f+.1,.22);sfx('whoosh_soft',tT,.3);sfx('es_impact',hi,.26);
  {const near=T<m+.1||(T>tG+.3&&T<tT+.2);topdark(near?270:180,near?440:290)}
  const lab=(w,t0,t1,col=W)=>kt(60,1455,150,w,col,t0,{a:'l',out:t1}); // the surface we look at
  kt(540,205,250,'START HIGH',Y,A(4,'start')-.06,{out:g1});lab('COUNTER',A(4,'high')-.10,sb-.08);
  kt(540,205,195,'GET STRONGER',W,s2,{out:s3});lab('BENCH',s2+.30,s3+.05);
  kt(540,205,190,'HANDS LOWER',Y,s3+.05,{out:m-.02});lab('BOX',lo,m-.02);
  kt(540,200,162,'SAME MOVEMENT',W,m+.02,{out:seq[0]+.10});kt(540,200,222,'RESISTANCE',Y,re,{out:tG-.04});
  kt(540,175,160,'THE GOAL',W,A(6,'goal')-.10,{out:tT});kt(540,372,205,'FULL PUSH-UP',G,f,{out:tT});
  {const s0=205,w0=txtW([['START ',W]],s0,'A'),x0=540-txtW([['START HIGHER',W]],s0,'A')/2;kt(x0,200,s0,'START',Y,A(6,'starting')-.08,{a:'l'});kt(x0+w0,200,s0,'HIGHER',Y,hi,{a:'l'})}})}

function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

/** cover frame in the channel's teal cover look, from the same drawings */
function cover(){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.shadowBlur=0;c.filter='none';c.fillStyle='#05908a';c.fillRect(0,0,1080,1920);c.textAlign='left';text(540,300,236,'A',[["CAN'T DO",W]]);text(540,548,236,'A',[['PUSH-UPS?',W]]);
 c.save();c.translate(540,1560);c.scale(.80,.80);c.translate(-440,0);c.save();c.fillStyle='rgba(0,0,0,.22)';for(const[a,b]of[[-190,40],[720,1290]]){c.beginPath();c.ellipse((a+b)/2,8,(b-a)/2,20,0,0,7);c.fill()}c.restore();bench(725,0,294);fig('inc_a',0,0);c.restore();
 c.save();c.strokeStyle='#0b0c10';c.fillStyle='#FFC629';c.lineJoin='round';c.lineWidth=12;c.beginPath();c.moveTo(705,1700);c.quadraticCurveTo(905,1660,915,1440);c.lineTo(975,1446);c.lineTo(893,1318);c.lineTo(806,1432);c.lineTo(862,1436);c.quadraticCurveTo(850,1600,690,1652);c.closePath();c.stroke();c.fill();c.restore()}

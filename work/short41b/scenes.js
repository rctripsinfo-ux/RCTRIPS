// SHORT 41 rebuild, "THE MISSING REPS". Ten new scene drawings, training journal written in code, one narrator. Editing kit from short40.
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
const label=(x,y,s,parts,col,t0)=>{if(T<t0)return;sfx('click_soft',t0,.4);al(pr(t0,.16),()=>{const w=txtW(parts,s,'A')+s*.8;rr(x-w/2,y-s*.82,w,s*1.6,s*.35);c.fillStyle='#000';c.fill();c.strokeStyle=col;c.lineWidth=6;c.stroke();text(x,y+s*.03,s,'A',parts)})};


/** one word slides up out of a mask exactly when it is spoken. a: l c r */
function kt(x,y,s,str,col,t0,o={}){if(T<t0||(o.out&&T>o.out+.16))return;const q=eo(cl((T-t0)/.20)),u=o.out?sm((T-o.out)/.16):0,w=txtW([[str,col]],s,'A'),X=o.a=='l'?x:o.a=='r'?x-w:x-w/2;if(o.snd)sfx(o.snd,t0,o.v||.3);c.save();c.beginPath();c.rect(X-30,y-s*.66,w+60,s*1.30);c.clip();const yy=y+(1-q)*s*1.15-u*s*1.15;F(s,'A');c.textBaseline='middle';c.lineJoin='round';c.strokeStyle='#000';c.lineWidth=s*.11;c.strokeText(str,X,yy);c.fillStyle=col;c.fillText(str,X,yy);if(o.ul){c.fillStyle=o.ul;c.fillRect(X,y+s*.53,w*eo(cl((T-t0-.12)/.25)),s*.07)}c.restore()}
/** round lens that opens from a point */
function lens(x,y,r,col,t0,t1,fn,from){const q=pr(t0,.34)*(t1?1-sm((T-t1)/.22):1);if(T<t0||q<=.01)return;sfx('es_swish',t0,.35);const R0=r*q,cx=from?lp(from[0],x,q):x,cy=from?lp(from[1],y,q):y;if(from){c.strokeStyle=col;c.lineWidth=5;for(const s of[-1,1]){c.beginPath();c.moveTo(from[0],from[1]+s*(from[2]||40));c.lineTo(cx-R0*.3,cy+s*R0*.95);c.stroke()}c.beginPath();c.arc(from[0],from[1],from[2]||40,0,7);c.stroke()}c.save();c.beginPath();c.arc(cx,cy,R0,0,7);c.fillStyle='#000';c.fill();c.clip();fn();c.restore();c.save();c.shadowColor=col;c.shadowBlur=18;c.strokeStyle=col;c.lineWidth=10;c.beginPath();c.arc(cx,cy,R0,0,7);c.stroke();c.restore()}
const xmark=(x,y,s,t0)=>{if(T<t0)return;sfx('es_error',t0,.20);const q=pr(t0,.2,back);c.save();c.translate(x,y);c.scale(q,q);c.fillStyle=R;c.beginPath();c.arc(0,0,s,0,7);c.fill();c.strokeStyle='#fff';c.lineWidth=s*.24;c.lineCap='round';for(const d of[-1,1]){c.beginPath();c.moveTo(-s*.4,-s*.4*d);c.lineTo(s*.4,s*.4*d);c.stroke()}c.restore()};


const FR=()=>Math.floor(T*30+.001)/30;
const at=(K,t)=>{let v=K[0][1];for(const[a,p]of K)if(t>=a-.001)v=p;return v};
const cam3=K=>{const g=i=>kv(K.map(q=>[q[0],q[i]||0])),z=Math.exp(kv(K.map(q=>[q[0],Math.log(q[1])])));c.translate(g(4),g(5));c.rotate(g(6));c.scale(z,z);c.translate(-g(2),-g(3));return{z,S:(x,y)=>{const r=g(6),dx=(x-g(2))*z,dy=(y-g(3))*z;return[g(4)+dx*Math.cos(r)-dy*Math.sin(r),g(5)+dx*Math.sin(r)+dy*Math.cos(r)]}}};
const INK='#2b2620';
const shade=(x0,y0,x1,y1,...C)=>{const g=c.createLinearGradient(x0,y0,x1,y1);C.forEach((q,i)=>g.addColorStop(i/(C.length-1),q));return g};
const quad=(P,f,lw=5)=>{c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fillStyle=f;c.fill();if(lw){c.strokeStyle=INK;c.lineWidth=lw;c.lineJoin='round';c.stroke()}};
const soft=(x0,x1,y,h)=>{c.save();c.translate((x0+x1)/2,y);c.scale((x1-x0)/2,h);const g=c.createRadialGradient(0,0,.1,0,0,1);g.addColorStop(0,'rgba(0,0,0,.9)');g.addColorStop(.7,'rgba(0,0,0,.6)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()};
/** the not-equal sign, drawn so it exists in the same weight as the type */
/** words of one line in fixed places; each one rises out of its mask when it is spoken: W=[[word,colour,t],...]; NEQ = drawn sign */
function row(y,s,W_,o={}){F(s,'A');const gap=s*.24,w=W_.map(q=>q[0]=='NEQ'?s*.62:txtW([[q[0],q[1]]],s,'A')),tot=w.reduce((a,b)=>a+b)+gap*(w.length-1),mx=o.max||990;if(tot>mx)return row(y,s*mx/tot,W_,o);let x=o.x??(540-tot/2);W_.forEach((q,i)=>{if(q[0]=='NEQ')neq(x+w[i]/2,y,s,q[2],o.out);else kt(x,y,s,q[0],q[1],q[2],{a:'l',out:o.out});x+=w[i]+gap})}

const neq=(x,y,s,t0,out)=>{if(T<t0||(out&&T>out))return;c.save();c.translate(x,y-s*.13);al(cl((T-t0)/.14),()=>{for(const[col,e]of[['#000',s*.10],[W,0]]){c.fillStyle=col;for(const d of[-.17,.17])c.fillRect(-s*.30-e/2,d*s-s*.065-e/2,s*.60+e,s*.13+e);c.save();c.rotate(.42);c.fillRect(-s*.06-e/2,-s*.44-e/2,s*.12+e,s*.88+e);c.restore()}});c.restore()};
const two=(x,y,s,a,b,col)=>{F(s,'A');text(x,y,s,'A',[[a,col]],{left:1});text(x,y+s*1.13,s,'A',[[b,col]],{left:1})};

// ================= KIT OF THIS FILM
const INK_='#2b2620',G_='#22C55E';const fade=(t0,d=.14)=>cl((T-t0)/d),out=(t1,d=.12)=>1-cl((T-t1)/d);
/** headline line: short fade and 12 px rise, then it stands still */
const hl=(x,y,s,parts,t0,t1)=>{if(T<t0||(t1&&T>t1+.12))return;const q=eo(fade(t0,.18));al(Math.min(q,t1?out(t1):1),()=>text(x,y+12*(1-q),s,'A',parts,{left:1}))};
/** full-frame plate, moved by dy, slow push z from z0 to z1 between a and b around fx,fy */
const plate=(n,dy,a,b,z0=1,z1=1,fx=540,fy=900)=>{const q=cl((T-a)/(b-a)),z=z0+(z1-z0)*(.5*q+.5*sm(q));c.translate(fx,fy);c.scale(z,z);c.translate(-fx,-fy+dy);c.drawImage(IM[n],0,0,1080,1920)};
/** the row: poses on whole frames; K=[[t,'a'|'m'|'b'],...] */
const rowPose=K=>{let v=K[0][1];for(const[t,p]of K)if(FR()>=t-.001)v=p;return'row_'+v};
/** pencil stroke of the journal: slightly uneven graphite line, drawn up to q */
function stroke(P,q,w=9,col=INK,a=.92){if(q<=0)return;const n=24,pts=[];for(let i=0;i<=n;i++){const u=i/n*(P.length-1),k=Math.min(P.length-2,Math.floor(u)),f=u-k;pts.push([P[k][0]+(P[k+1][0]-P[k][0])*f+Math.sin(i*.42+P[0][0])*1.3,P[k][1]+(P[k+1][1]-P[k][1])*f+Math.cos(i*.35+P[0][1])*1.1])}const m=Math.max(1,Math.round(q*n));al(a,()=>{c.strokeStyle=col;c.lineCap=c.lineJoin='round';for(const[o,l]of[[0,w],[1.6,w*.45]]){c.globalAlpha*=o?.55:1;c.lineWidth=l;c.beginPath();for(let i=0;i<=m;i++)c[i?'lineTo':'moveTo'](pts[i][0]+o,pts[i][1]+o*.6);c.stroke()}})}
/** hand with pencil, tip at x,y; lifted = moves the soft shadow away */
const hand=(x,y,z=1)=>{const i=IM.hand;c.save();c.translate(x-51*z,y-464*z);c.scale(z,z);c.save();c.globalAlpha*=.30;c.filter='brightness(0) blur(14px)';c.drawImage(i,26,34);c.restore();c.drawImage(i,0,0);c.restore()};
/** overhead journal. y = top of the picture; page reaches from about y+140 to y+1485, x 63..1018 */
const J={z:.9,x:-64};const book=(y,top=90)=>{const i=IM.journal;c.drawImage(i,J.x,y,i.width*J.z,i.height*J.z);const g=c.createLinearGradient(0,y,0,y+top);g.addColorStop(0,'#000');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,y-2,1080,top)};
const ink=(x,y,s,t,col=INK,a=1)=>al(a,()=>{F(s,'A');c.textBaseline='middle';c.fillStyle=col;c.fillText(t,x,y)});
/** one SET entry: pencil frame and word */
const entry=(y,q=1,h=176)=>{const x0=262,x1=900;stroke([[x0,y],[x1,y+2],[x1-2,y+h],[x0+1,y+h],[x0,y]],q,7);ink(x0+44,y+h/2+8,118,'SET',INK,q);for(let i=0;i<3;i++)stroke([[560,y+48+i*40],[850,y+48+i*40]],q,4,INK,.28)};
/** the rest space as a measuring bracket beside the entries */
const bracket=(y0,y1,col,w=12,x=196,q=1)=>{const m=(y0+y1)/2,a=lp(m,y0,q),b=lp(m,y1,q);c.strokeStyle=col;c.lineWidth=w;c.lineCap=c.lineJoin='round';c.beginPath();c.moveTo(x+34,a);c.lineTo(x,a);c.lineTo(x,b);c.lineTo(x+34,b);c.stroke()};
/** repetition marks on the small journal in front: full = finished, half = the one that stays open */
const MX=i=>250+i*120,MY0=1352,MY1=1486;
const markAt=(i,q,o={})=>stroke([[MX(i)+6,MY0],[MX(i)-4,lp(MY0,MY1,o.len||1)]],q,13,o.col||INK,o.a||.95);
/** hand path: keys [t,x,y] eased */
const hpos=K=>[kv(K.map(k=>[k[0],k[1]])),kv(K.map(k=>[k[0],k[2]]))];

// ---------------- times (spoken words)
const w30=A(1,'30')-.05,t1b=A(1,'sets')-.16,t1c=t1b+.36,t2=A(2)-.10,mu=A(2,'muscle')-.02,bu=A(2,'burn')-.06,no=A(2,"doesn't")-.06,gr=A(2,'building')-.06,t3=A(3)-.12,ru=A(3,'rush')-.06,t3b=A(3,'set')+.02,en=A(3,'time')-.10,t4=A(4)-.12,t5=A(5)-.12,n9=A(5,'90')-.06,t5b=A(5,'minutes')-.06,t6=A(5,'take')-.10,lo=A(5,'longer')-.06,he=A(5,'heavy')-.06,nd=A(5,'if')-.04,t7=A(6)-.10,be=A(6,'better')-.06,t8=A(7)-.12,mk=A(7,'make')-.08,cs=A(7,'set')-.08;

// 1 cable row from the first frame
S(0,t1b,()=>{const K=[[0,'b'],[.42,'m'],[.60,'a'],[1.02,'m'],[1.20,'b'],[1.78,'m'],[1.96,'a'],[2.34,'m'],[2.50,'b']];c.save();plate(rowPose(K),-90,0,t1b,1,1.02,420,1000);c.restore();
 const e=eio(cl((T-w30)/.18));text(60,150,140,'A',[['ONLY',W]],{left:1});c.save();c.translate(60,302);c.scale(1+.13*e,1+.13*e);text(0,0,140,'A',[['30s REST?',Y]],{left:1});c.restore();
 if(e>0){F(140,'A');const w=c.measureText('30s').width*1.13;c.fillStyle=Y;c.fillRect(62,392,w*e,11)}sfx('cable_back',.36,.30);sfx('cable',.96,.42);sfx('plates',.64,.14);sfx('cable_back',1.72,.26);sfx('cable',2.28,.36)});
S(t1b,t1c,()=>{c.save();c.translate(520,900);c.scale(2.7,2.7);c.translate(-318,-1165);c.drawImage(IM.row_b,0,0,1080,1920);c.restore();sfx('grip',t1b,.30)});
// the handle becomes the pencil: a repetition is written down
S(t1c,t2,()=>{book(0,1);const q=cl((T-t1c-.16)/.20),x=i=>330+i*118;entry(330,1,190);for(let i=0;i<3;i++)stroke([[x(i)+5,760],[x(i)-5,940]],1,14);stroke([[x(3)+5,760],[x(3)-5,940]],q,14);const[a,b]=hpos([[t1c-.1,x(3)+70,700],[t1c+.16,x(3)+5,760],[t1c+.36,x(3)-5,940],[t2,x(3)+60,985]]);hand(a,b);sfx('pencil',t1c+.15,.55)});

// 2 rear view, one annotation
const LAT=[[[246,1200],[240,1150],[262,1112],[284,1092],[306,1118],[340,1140],[366,1122],[374,1172],[389,1222],[396,1266],[378,1302],[344,1334],[314,1374],[292,1410],[272,1350],[256,1275]],[[75,1078],[97,1090],[122,1098],[160,1096],[190,1130],[222,1180],[236,1250],[236,1330],[230,1408],[203,1355],[180,1302],[160,1252],[134,1210],[108,1152],[88,1128]]],MID=[[[222,1096],[217,1012],[234,966],[264,984],[291,1000],[276,1060],[252,1112],[236,1142]],[[211,1092],[206,1004],[172,972],[131,984],[150,1048],[190,1112],[226,1150]]];
const smooth=P=>{const n=P.length,g=(i,k)=>P[(i+n)%n][k];c.beginPath();c.moveTo(...P[0]);for(let i=0;i<n;i++){const f=k=>[g(i,k)+(g(i+1,k)-g(i-1,k))/7,g(i+1,k)-(g(i+2,k)-g(i,k))/7,g(i+1,k)],x=f(0),y=f(1);c.bezierCurveTo(x[0],y[0],x[1],y[1],x[2],y[2])}c.closePath()};
const LEAD=[[168,1010],[46,872],[46,470]],lead=(q0,q1)=>{const L=[Math.hypot(122,138),402],tot=L[0]+L[1],pt=u=>{const d=u*tot;return d<L[0]?[lp(168,46,d/L[0]),lp(1010,872,d/L[0])]:[46,872-(d-L[0])]};c.strokeStyle=CY;c.lineWidth=6;c.lineCap=c.lineJoin='round';c.beginPath();for(let i=0;i<=40;i++){const p=pt(lp(q0,q1,i/40));c[i?'lineTo':'moveTo'](...p)}c.stroke()};
S(t2,t3,()=>{c.save();plate('rear',0,t2,t3,1,1.02,300,1100);const off=eio(cl((T-t3+.42)/.30)),q=eio(cl((T-mu)/.60));
 if(q>0){const a=(1-off);c.save();c.beginPath();c.rect(0,lp(930,1420,1-q),1080,2000);c.clip();for(const P of[...LAT,...MID]){al(a*.58,()=>{c.save();smooth(P);c.clip();c.globalCompositeOperation='color';c.fillStyle=CY;c.fillRect(0,900,600,600);c.restore()});al(a*.85,()=>{smooth(P);c.strokeStyle=CY;c.lineWidth=2.6;c.stroke()})}c.restore();
  const l=eio(cl((T-mu-.30)/.45));if(l>0){lead(off*.24,1);if(off<1)al(1-off,()=>jt([168,1010],CY,9))}}c.restore();
 hl(74,172,140,[['BURN ',R]],bu,t3-.30);F(140,'A');hl(74+c.measureText('BURN ').width,172,140,[["ISN'T",W]],no,t3-.30);hl(74,330,140,[['GROWTH',Y]],gr,t3-.30);sfx('cable',t2+.05,.22);sfx('es_click',mu+.72,.28)});

// 3 the journal: SET, REST, SET; the rest space is squeezed on "rush". The cyan line of the back becomes the bracket
const JY=180,E1=470,EH=176;
const plan=(G,col,lab,q=1,o={})=>{entry(E1);const y0=E1+EH,y1=y0+G;bracket(y0+16,y1-16,col,12,196,q);entry(y1);if(lab){const s=Math.min(150,G*.62);ink(300,(y0+y1)/2+s*.06,s,'REST',lab)}};
S(t3,t3b,()=>{book(JY);const r=eio(cl((T-ru-.10)/.34)),G=lp(470,104,r),k=eio(cl((T-t3)/.24));const y0=E1+EH,y1=y0+G;entry(E1);entry(y1);const s=Math.min(150,G*.66);ink(300,(y0+y1)/2+s*.06,s,'REST',r>.5?'#c4261d':INK,cl((T-t3-.06)/.12));
 const X=lp(46,196,k),a=lp(470,y0+16,k),b=lp(872,y1-16,k),col=r>.5?'#c4261d':'#1690b5';c.strokeStyle=col;c.lineWidth=lp(6,12,k);c.lineCap=c.lineJoin='round';c.beginPath();c.moveTo(X+34*k,a);c.lineTo(X,a);c.lineTo(X,b);c.lineTo(X+34*k,b);c.stroke();sfx('page',ru+.02,.38)});
// he rests for a moment, then he is back at the handle
S(t3b,t4,()=>{const back=T>=en;c.save();if(back)plate('prep',-90,en,t4,1,1.02,560,1000);else plate('rest',-90,t3b,en,1.0,1.02,420,950);c.restore();hl(60,150,128,[['REST ',Y],['IS PART',W]],t3b+.10);hl(60,290,128,[['OF TRAINING',W]],t3b+.55);if(back)sfx('grip',en+.05,.55)});

// 4 the same row again, the journal in front: marks, and one that stays unfinished
const card=(y)=>{book(y,1)},CY0=1075;
const marks=(n,q)=>{for(let i=0;i<n;i++)markAt(i,1);if(q!==undefined)markAt(n,q)};
S(t4,t5,()=>{const a=t4,fe=A(4,'fewer')-.06,re=A(4,'reps')-.10,K=[[0,'a'],[a+.22,'m'],[a+.40,'b'],[a+.92,'m'],[a+1.10,'a'],[a+1.48,'m']];c.save();plate(rowPose(K),-232,t4,t5,1,1,540,900);c.restore();
 const up=eio(cl((T-a-.18)/.36)),y=lp(1960,CY0,up);c.save();c.translate(0,y-CY0);const sh=c.createLinearGradient(0,CY0-120,0,CY0+30);sh.addColorStop(0,'rgba(0,0,0,0)');sh.addColorStop(1,'rgba(0,0,0,.9)');c.fillStyle=sh;c.fillRect(0,CY0-120,1080,160);card(CY0);
 const m1=a+.70,m2=re+.02;for(let i=0;i<3;i++)markAt(i,1);markAt(3,cl((T-m1)/.20));const q=cl((T-m2)/.30);markAt(4,q,{len:.46,a:.8});if(T>m2+.45)al(.55*cl((T-m2-.45)/.25),()=>{c.setLineDash([3,17]);c.strokeStyle=INK;c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(MX(4)+1,lp(MY0,MY1,.62));c.lineTo(MX(4)-4,MY1);c.stroke();c.setLineDash([])});
 const[hx,hy]=hpos([[a+.3,MX(3)+90,MY0-10],[m1,MX(3)+6,MY0],[m1+.2,MX(3)-4,MY1],[m2-.28,MX(4)+34,MY0+40],[m2,MX(4)+6,MY0],[m2+.30,MX(4)+1,lp(MY0,MY1,.46)],[t5-.62,MX(4)+1,lp(MY0,MY1,.46)],[t5-.05,MX(4)+150,MY0-150]]);hand(hx,hy);c.restore();
 hl(60,135,122,[['FEWER',W]],fe);hl(60,268,122,[['QUALITY REPS?',Y]],re);sfx('cable',a+.16,.36);sfx('cable_back',a+.86,.28);sfx('plates',a+1.12,.14);sfx('page',a+.16,.28);sfx('pencil',m1,.5);sfx('pencil',m2,.45);sfx('cable',a+1.42,.22)});

// 5 the rest space gets its room
S(t5,t5b,()=>{const rs=A(5,'resting')-.22,r=eio(cl((T-rs)/.62)),G=lp(104,500,r);book(JY+20);c.save();c.translate(0,20);entry(E1);entry(E1+EH+G);const y0=E1+EH,y1=y0+G;const green=cl((T-rs)/.3);bracket(y0+16,y1-16,green>.5?'#149a46':'#c4261d',13);if(r>.85)al(cl((r-.85)/.15),()=>{c.fillStyle='rgba(34,197,94,.16)';rr(262,y0+22,638,G-44,18);c.fill();c.strokeStyle='#149a46';c.lineWidth=5;c.setLineDash([16,14]);rr(262,y0+22,638,G-44,18);c.stroke();c.setLineDash([])});
 const[hx,hy]=hpos([[t5-.1,760,y0+40],[rs,640,y0+52],[rs+.62,700,E1+EH+500-20],[rs+1.1,930,1420]]);hand(hx,hy);c.restore();hl(60,108,118,[['90–120 ',G_]],n9);hl(60,230,118,[['SEC REST',W]],A(5,'seconds')-.06);sfx('pencil',rs+.05,.35);sfx('pencil',rs+.34,.35)});

S(t5b,t6,()=>{c.save();c.translate(540,960);const q=cl((T-t5b)/(t6-t5b));c.scale(1.26+.02*q,1.26+.02*q);c.translate(-470,-1085);c.drawImage(IM.rest,0,0,1080,1920);c.restore();topdark(330,470);hl(60,150,140,[['90–120 ',G_]],-1);hl(60,302,140,[['SEC REST',W]],-1);turn(t6-.26,0)});
/** a cream page turned over the binding: covers the picture from below, then leaves at the top */
function turn(t0){const q=(T-t0)/.52;if(q<=0||q>=1)return;const e=eio(q),b=lp(1920,-60,e<.5?e*2:1),y0=e<.5?lp(1980,0,e*2):0,y1=e<.5?1980:lp(1980,-40,(e-.5)*2);c.fillStyle='#f3e2c4';c.fillRect(0,y0,1080,y1-y0);c.strokeStyle='rgba(120,100,70,.30)';c.lineWidth=2;for(let y=60;y<1920;y+=52)if(y>y0&&y<y1){c.beginPath();c.moveTo(0,y);c.lineTo(1080,y);c.stroke()}const g=c.createLinearGradient(0,y0-70,0,y0);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.6)');c.fillStyle=g;c.fillRect(0,y0-70,1080,70);const k=c.createLinearGradient(0,y1-160,0,y1);k.addColorStop(0,'rgba(90,66,36,0)');k.addColorStop(1,'rgba(90,66,36,.45)');c.fillStyle=k;c.fillRect(0,y1-160,1080,160);sfx('page',t0+.02,.55)}

// 6 heavy plates from below
S(t6,t7,()=>{const q=cl((T-t6)/(t7-t6)),z=1+.03*q,li=sm((T-t7+.50)/.50),d=74*li,I=IM.stack;c.save();c.translate(540,1300);c.scale(z,z);c.translate(-540,-1300);c.drawImage(I,0,0);if(li>0){const x=196,w=690,y0=770,y1=1577;c.fillStyle='#050506';c.fillRect(x,y1-d-2,w,d+2);for(const rx of[330,733])c.drawImage(I,rx,600,92,d,rx,y1-d,92,d);c.drawImage(I,x+150,y0,w-300,40,x+150,y0-d,w-300,40);c.drawImage(I,x,y0+40,w,y1-y0-40,x,y0+40-d,w,y1-y0-40);c.drawImage(I,420,y1-2,110,34,555,y1-2,110,34);c.save();c.beginPath();c.arc(604,1560-d,37,0,7);c.clip();c.drawImage(I,0,-d);c.restore()}c.restore();
 hl(60,135,126,[['HEAVIER LIFTS?',W]],t6+.24);hl(60,272,126,[['REST ',W],['LONGER',Y]],lo);const g=eo(cl((T-he)/.35)),e=eio(cl((T-nd)/.5)),y=392;if(g>0){c.strokeStyle=G_;c.lineWidth=12;c.lineCap='round';c.beginPath();c.moveTo(66,y-24);c.lineTo(66,y+24);c.moveTo(66,y);c.lineTo(66+470*g,y);c.stroke();if(e>0){c.setLineDash([2,26]);c.beginPath();c.moveTo(566,y);c.lineTo(566+430*e,y);c.stroke();c.setLineDash([])}const x=66+470*g+(e>0?470*e:0);c.beginPath();c.moveTo(x,y-24);c.lineTo(x,y+24);c.stroke()}
 if(T<t6+.30)turn(t6-.26);sfx('plates',t7-.46,.42)});

// 7 the same row, controlled; the open mark is finished
S(t7,t8,()=>{const a=t7,K=[[0,'a'],[a+.16,'m'],[a+.36,'b'],[a+1.10,'m'],[a+1.34,'a'],[a+1.86,'m'],[a+2.08,'b'],[a+2.95,'m']],m=be-.02;c.save();plate(rowPose(K),-232,t7,t8,1,1);c.restore();c.save();card(CY0);for(let i=0;i<4;i++)markAt(i,1);markAt(4,1,{len:.46,a:.8});const q=cl((T-m)/.26);if(q>0)stroke([[MX(4)+4,lp(MY0,MY1,.40)],[MX(4)-4,MY1]],q,14,'#149a46');if(T>m+.34)stroke([[MX(5)-26,MY0+74],[MX(5)+4,MY0+112],[MX(5)+66,MY0+14]],cl((T-m-.34)/.24),15,'#149a46');
 const[hx,hy]=hpos([[a,MX(4)+190,MY0-60],[m-.40,MX(4)+120,MY0],[m,MX(4)+4,lp(MY0,MY1,.40)],[m+.26,MX(4)-4,MY1],[m+.34,MX(5)-26,MY0+74],[m+.43,MX(5)+4,MY0+112],[m+.58,MX(5)+66,MY0+14],[t8,MX(5)+170,MY0+60]]);hand(hx,hy);c.restore();
 const p=A(6,'perform')-.08;hl(60,135,122,[['BETTER',G_]],p);hl(60,268,122,[['SET QUALITY',W]],p+.18);sfx('cable',a+.08,.40);sfx('cable_back',a+1.04,.28);sfx('cable',a+1.80,.40);sfx('pencil',m,.5);sfx('pencil',m+.34,.45)});

// 8 the journal stays in front, he takes his break
const Q=[[198,1345],[800,1341],[1032,1839],[52,1839]];const HM=(()=>{const[[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=Q,dx1=x1-x2,dx2=x3-x2,sx=x0-x1+x2-x3,dy1=y1-y2,dy2=y3-y2,sy=y0-y1+y2-y3,d=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/d,h=(dx1*sy-sx*dy1)/d;return(u,v)=>{const w=g*u+h*v+1;return[((x1-x0+g*x1)*u+(x3-x0+h*x3)*v+x0)/w,((y1-y0+g*y1)*u+(y3-y0+h*y3)*v+y0)/w]}})();
S(t8,99,()=>{const e=cl((T-t8)/(DUR-t8)),I=IM.final,dy=34,lay=(z,clip)=>{c.save();c.translate(540,1900);c.scale(z,z);c.translate(-540,-1900+dy);if(clip){c.beginPath();c.moveTo(-60,1492);c.lineTo(50,1384);c.lineTo(96,1342);c.lineTo(150,1328);c.lineTo(850,1328);c.lineTo(930,1352);c.lineTo(1000,1440);c.lineTo(1140,1640);c.lineTo(1140,2100);c.lineTo(-60,2100);c.closePath();c.clip()}c.drawImage(I,0,0,1080,1920);if(clip){const st=(P,w,col)=>{const p=P.map(q=>HM(...q));stroke(p,1,w,col)};for(let r=0;r<2;r++)for(let i=0;i<5;i++)st([[.16+i*.13,.09+r*.20],[.155+i*.13,.21+r*.20]],8+r*2,INK);const tk=(r)=>[[.83,.15+r*.20],[.87,.20+r*.20],[.95,.08+r*.20]];for(let r=0;r<2;r++)st(tk(r),9+r*2,'#149a46')}c.restore()};lay(1+.012*e);lay(1+.040*e,1);const g=c.createLinearGradient(0,1880,0,1920);
 hl(60,118,112,[['MAKE EVERY ',W]],mk);F(112,'A');hl(60+c.measureText('MAKE EVERY ').width,118,112,[['SET COUNT',Y]],cs);sfx('plates',t8+.08,.12);sfx('journal',E(7)+.95,.55)});
/** thumbnail: the row drawing, larger, with the journal as second element */
function cover(){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';c.shadowBlur=0;c.fillStyle='#000';c.fillRect(0,0,1080,1920);T=99;c.save();c.translate(0,70);c.scale(1.10,1.10);c.translate(-4,0);c.drawImage(IM.rear,0,0,1080,1920);c.restore();
 c.save();c.translate(835,1560);c.rotate(.08);c.shadowColor='rgba(0,0,0,.9)';c.shadowBlur=50;c.scale(.34,.34);c.beginPath();c.rect(95,70,1180,1660);c.translate(-679,-905);const i=IM.journal;c.save();c.beginPath();c.roundRect(118,88,1118,1590,40);c.clip();c.drawImage(i,0,0);c.restore();c.shadowBlur=0;for(let k=0;k<5;k++)stroke([[330+k*150,520],[318+k*150,k==4?640:800]],1,30,INK);c.restore();
 text(540,190,235,'A',[['REST TOO',W]]);text(540,448,235,'A',[['LITTLE?',Y]])}
function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

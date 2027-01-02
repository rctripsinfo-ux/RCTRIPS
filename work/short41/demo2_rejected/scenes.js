// SHORT 41 "The 30-Second Rest Myth". "The Set That Failed" (redirection of 2 Jan 2027). Own drawings; panels, labels, muscle masks in code, one narrator. Kit from short40.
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


const FR=()=>Math.floor(T*30+.001)/30;
const at=(K,t)=>{let v=K[0][1];for(const[a,p]of K)if(t>=a-.001)v=p;return v};
const cam3=K=>{const g=i=>kv(K.map(q=>[q[0],q[i]||0])),z=Math.exp(kv(K.map(q=>[q[0],Math.log(q[1])])));c.translate(g(4),g(5));c.rotate(g(6));c.scale(z,z);c.translate(-g(2),-g(3));return{z,S:(x,y)=>{const r=g(6),dx=(x-g(2))*z,dy=(y-g(3))*z;return[g(4)+dx*Math.cos(r)-dy*Math.sin(r),g(5)+dx*Math.sin(r)+dy*Math.cos(r)]}}};
const INK='#07080b';
const shade=(x0,y0,x1,y1,...C)=>{const g=c.createLinearGradient(x0,y0,x1,y1);C.forEach((q,i)=>g.addColorStop(i/(C.length-1),q));return g};
const quad=(P,f,lw=5)=>{c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fillStyle=f;c.fill();if(lw){c.strokeStyle=INK;c.lineWidth=lw;c.lineJoin='round';c.stroke()}};
const soft=(x0,x1,y,h)=>{c.save();c.translate((x0+x1)/2,y);c.scale((x1-x0)/2,h);const g=c.createRadialGradient(0,0,.1,0,0,1);g.addColorStop(0,'rgba(0,0,0,.9)');g.addColorStop(.7,'rgba(0,0,0,.6)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()};
/** the not-equal sign, drawn so it exists in the same weight as the type */
const neq=(x,y,s,t0,out)=>{if(T<t0||(out&&T>out))return;const q=back(cl((T-t0)/.2));c.save();c.translate(x,y);c.scale(2.2-1.2*q,2.2-1.2*q);al(cl((T-t0)/.08),()=>{for(const[col,e]of[['#000',s*.10],[W,0]]){c.fillStyle=col;for(const d of[-.17,.17])c.fillRect(-s*.30-e/2,d*s-s*.065-e/2,s*.60+e,s*.13+e);c.save();c.rotate(.42);c.fillRect(-s*.06-e/2,-s*.44-e/2,s*.12+e,s*.88+e);c.restore()}});c.restore()};
/** words of one line in fixed places; each one rises out of its mask when it is spoken: W=[[word,colour,t],...]; NEQ = drawn sign */
function row(y,s,W_,o={}){F(s,'A');const gap=s*.24,w=W_.map(q=>q[0]=='NEQ'?s*.62:txtW([[q[0],q[1]]],s,'A')),tot=w.reduce((a,b)=>a+b)+gap*(w.length-1),mx=o.max||990;if(tot>mx)return row(y,s*mx/tot,W_,o);let x=o.x??(540-tot/2);W_.forEach((q,i)=>{if(q[0]=='NEQ')neq(x+w[i]/2,y,s,q[2],o.out);else kt(x,y,s,q[0],q[1],q[2],{a:'l',out:o.out});x+=w[i]+gap})}

// ================= OBJECTS of this Short
/** complete drawing, world = pixels of the drawing (stored at 2x) */
const fig=(n,g=0)=>{const i=IM[n];if(g>0)c.filter=`grayscale(${g}) brightness(${1-.12*g})`;c.drawImage(i,-10,-10,i.width/2,i.height/2);c.filter='none'};
const pad=(x,y,rx,ry)=>{c.save();c.translate(x,y);c.scale(rx,ry);const g=c.createRadialGradient(0,0,.05,0,0,1);g.addColorStop(0,'rgba(122,132,152,.60)');g.addColorStop(.55,'rgba(70,77,92,.35)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()};
const shake=(t0,a=16)=>{const u=T-t0;if(u<0||u>.35)return;const k=a*(1-u/.35);c.translate(Math.sin(u*95)*k,Math.cos(u*80)*k)};
/** biceps of the near arm, traced along the ink lines of each single drawing. p outline, ax muscle direction */
const BI={curl_a:{p:[[322,441],[340,427],[358,417],[375,408],[381,425],[383,452],[380,478],[373,505],[362,532],[350,553],[334,561],[319,556],[314,535],[318,500],[317,470]],ax:[362,414,328,558]},
 curl_m:{p:[[298,441],[312,429],[335,418],[364,407],[370,425],[370,450],[365,475],[354,499],[338,518],[325,513],[308,510],[293,511],[287,497],[288,475],[294,455]],ax:[345,414,312,512]},
 curl_b:{p:[[262,426],[282,427],[300,424],[312,418],[314,428],[309,444],[304,456],[297,468],[284,475],[268,479],[255,478],[249,468],[248,454],[252,438]],ax:[300,422,264,480]},
 strain:{p:[[280,425],[300,418],[325,412],[345,409],[362,406],[367,420],[369,440],[366,460],[361,477],[348,497],[334,486],[320,481],[304,481],[286,487],[275,490],[270,474],[272,455]],ax:[335,410,300,484]},
 prep:{p:[[245,627],[280,613],[334,607],[341,640],[345,680],[340,720],[327,764],[307,804],[284,832],[251,847],[240,839],[238,815],[226,768],[217,720],[222,670],[231,640]],ax:[310,611,258,845]}};
const path=P=>{const n=P.length,g=(i,k)=>P[(i+n)%n][k];c.beginPath();c.moveTo(...P[0]);for(let i=0;i<n;i++){const f=k=>[g(i,k)+(g(i+1,k)-g(i-1,k))/7,g(i+1,k)-(g(i+2,k)-g(i,k))/7,g(i+1,k)],x=f(0),y=f(1);c.bezierCurveTo(x[0],y[0],x[1],y[1],x[2],y[2])}c.closePath()};
/** q = how far the scan has run along the muscle, h = heat 0..1, lw = line width in drawing pixels */
function muscle(n,q,h=0,lw=2){if(q<=0)return;const{p,ax}=BI[n],L=Math.hypot(ax[2]-ax[0],ax[3]-ax[1]),d=[(ax[2]-ax[0])/L,(ax[3]-ax[1])/L],R0=L*.85;
 if(h>0){c.save();al(h,()=>{for(const[w,a]of[[L*.34,.10],[L*.20,.16],[L*.09,.28]]){path(p);c.lineJoin='round';c.strokeStyle=`rgba(255,52,52,${a})`;c.lineWidth=w;c.stroke()}});c.restore()}
 c.save();path(p);c.clip();c.save();c.translate(ax[0],ax[1]);c.rotate(Math.atan2(d[1],d[0]));c.beginPath();c.rect(-L*.4,-R0*2,L*.4+L*1.3*q,R0*4);c.clip();
 c.globalCompositeOperation='color';c.fillStyle=CY;c.fillRect(-L,-R0*2,L*3,R0*4);c.globalCompositeOperation='overlay';c.globalAlpha*=.45;c.fillRect(-L,-R0*2,L*3,R0*4);c.globalAlpha/=.45;c.globalCompositeOperation='source-over';
 c.strokeStyle='rgba(215,248,255,.50)';c.lineWidth=lw*.45;for(let i=-7;i<=7;i++){c.beginPath();c.moveTo(-L*.05,i*L*.035);c.quadraticCurveTo(L*.5,i*L*.085,L*1.05,i*L*.03);c.stroke()}
 if(h>0){const g=c.createLinearGradient(0,0,L,0);g.addColorStop(0,'rgba(255,52,52,0)');g.addColorStop(.5,`rgba(255,52,52,${.55*h})`);g.addColorStop(1,'rgba(255,52,52,0)');c.fillStyle=g;c.fillRect(-L,-R0*2,L*3,R0*4)}
 if(q<1){c.fillStyle='#fff';c.fillRect(L*1.3*q-lw*1.4,-R0*2,lw*1.4,R0*4)}c.restore();c.restore();al(cl(q*1.5-.5),()=>{path(p);c.strokeStyle=CY;c.lineWidth=lw;c.lineJoin='round';c.stroke()})}
/** compact label: 30 SEC (yellow) REST (white) on a tilted comic plate */
function tag(x,y,s,t0,o={}){const q=t0<-5?1:back(cl((T-t0)/.18));if(T<t0)return;c.save();c.translate(x,y);c.rotate(o.rot??-.06);c.scale(q*(o.sx||1),q*(o.sy||1));F(s,'A');const a=[['30 SEC',Y]],w=Math.max(txtW(a,s,'A'),txtW([['REST',W]],s,'A'))+s*.5,h=s*2.35;if(o.one){const P=[['30 SEC ',Y],['REST',W]],w1=txtW(P,s,'A')+s*.6;c.fillStyle='#000';c.strokeStyle='#fff';c.lineWidth=s*.07;c.beginPath();c.rect(-w1/2,-s*.72,w1,s*1.44);c.fill();c.stroke();text(0,s*.03,s,'A',P)}else{c.fillStyle='#000';c.strokeStyle='#fff';c.lineWidth=s*.07;c.beginPath();c.rect(-w/2,-h/2,w,h);c.fill();c.stroke();text(0,-s*.52,s,'A',a);text(0,s*.58,s,'A',[['REST',W]])}c.restore()}
/** comic panel: slanted frame, e = how far the frame is pushed outside the picture */
function panel(P,fn,lw=12){c.save();const tr=()=>{c.beginPath();P.forEach((z,i)=>c[i?'lineTo':'moveTo'](...z));c.closePath()};tr();c.save();c.clip();c.fillStyle='#000';c.fillRect(-9000,-9000,20000,20000);fn();c.restore();tr();c.strokeStyle='#fff';c.lineWidth=lw;c.lineJoin='miter';c.stroke();c.restore()}

// ---------------- times (spoken words)
const c30=A(1,'30')-.02,r0=2.60,r1=2.84,rB=3.04,rB2=3.50,rA=3.70,t2=A(2)-.06,mu=A(2,'muscle')-.06,bu=A(2,'burn')-.08,no=A(2,"doesn't")-.08,gr=A(2,'building')-.08,t3=A(3)-.12,t4=A(4)-.14;

// 1 THE SET THAT FAILS: dumbbells rise into the picture, H is stuck, punch-in, freeze on "30"
const strainShot=()=>{const frz=T>c30&&T<c30+.42,am=T>r0?0:frz?0:cl((T-.18)/.3);c.save();cam3([[0,3.0,345,700,540,1120],[.14,3.0,345,560,540,1150],[.52,1.60,520,345,540,995],[1.14,1.63,520,345,540,1000],[c30,2.35,400,380,520,1075],[2.06,2.39,400,380,520,1075],[2.34,3.35,470,200,640,760],[r0,3.42,470,200,640,760]].map(k=>[...k,k[0]<.2?-.05:k[0]<1.2?-.035:-.05]));const n=T<.10?'curl_m':'strain';c.translate(am*1.5*Math.sin(T*61),am*1.1*Math.sin(T*47+1));fig(n);c.restore()};
S(0,r0,()=>{c.save();shake(c30,16);strainShot();c.restore();if(T>c30&&T<c30+.07)al(.35,()=>{c.fillStyle='#fff';c.fillRect(0,0,1080,1920)});if(T<c30-.02)topdark(440,520);
 if(T<c30-.02){kt(540,150,190,"WHY CAN'T HE",W,.02,{out:c30-.16});kt(540,372,235,'FINISH?',Y,.30,{out:c30-.16})}
 tag(218,470,128,c30);sfx('hit_low',.02,.75);sfx('iron',.10,.40);sfx('hit_low',c30,.80);sfx('panel',c30+.02,.35)});
// 2 REWIND: the frozen picture becomes the last panel of a strip, the camera runs backwards over the panels
const STEP=1180,para=(i,e)=>{const x=i*STEP,s=70;return[[x+s-e,-e],[x+1080+s*.4+e,-e],[x+1080-s+e,1920+e],[x-s*.4-e,1920+e]]};
const prepFull=g=>{c.save();c.translate(540,1010);c.scale(1.17,1.17);c.translate(-470,-836);fig('prep',g);c.restore()};
const closeK=[[t2-.02,4.15,318,470,540,985],[no-.10,4.35,306,458,540,985]];
S(r0,t2,()=>{const e0=eio(cl((T-r0)/(r1-r0))),e1=eio(cl((T-3.80)/(t2-3.80))),z=lp(1,.78,e0)*lp(1,1/.78,e1),cx=kv([[r0,2*STEP+540],[r1-.05,2*STEP+540],[rB,STEP+395],[rB2,STEP+380],[rA,540]]);c.save();c.translate(540,960);c.scale(z,z);c.translate(-cx,-960);
 if(T<rB+.02)panel(para(2,150*(1-e0)),()=>{c.save();c.translate(2*STEP,0);strainShot();tag(218,470,128,-9);c.restore()});
 panel(para(1,0),()=>{c.save();c.translate(STEP,0);prepFull(.9*sm((rB2+.1-T)/.2+1));c.restore()});
 panel(para(0,220*e1),()=>{const n=T<3.70?'tired':T<3.82?'curl_a':'curl_m';c.save();cam3([[3.5,1.32,478,470,540,980],[3.78,1.32,478,470,540,980],[t2-.02,4.15,318,470,540,985]]);fig(n,.9*(1-sm((T-3.78)/.25)));c.restore()});
 if(T<rA)tag(STEP-48,1000,112,-9,{rot:-.06});c.restore();
 if(T<t2-.1&&(T*6%1)<.72){c.fillStyle=Y;for(const x of[70,150]){c.beginPath();c.moveTo(x+72,70);c.lineTo(x,118);c.lineTo(x+72,166);c.fill()}}
 sfx('rewind',r0+.05,.75);sfx('panel',rB,.35);sfx('panel',rA,.35)});
// 3 BURN is not GROWTH: working muscle close up, then the whole exercise
S(t2,t3,()=>{const K=[[t2,1],[4.60,2],[5.52,1],[5.68,0],[6.10,1],[6.25,2],[6.92,1],[7.08,0]],n=['curl_a','curl_m','curl_b'][at(K,FR())],w=eio(cl((T-no+.06)/.34));c.save();cam3([...closeK,[no-.06,4.35,306,458,540,985],[no+.28,1.13,487,600,540,1222],[t3,1.16,487,600,540,1222]]);fig(n);const h=pr(bu,.25)*(1-.75*sm((T-no-.5)/.4))*(.82+.18*Math.sin(T*9));muscle(n,eo(cl((T-mu)/.34)),h,lp(1.5,3.6,w));c.restore();
 if(T<no+.1)kt(540,265,420,'BURN',R,bu,{out:no-.20});row(190,250,[['BURN',R,no+.02],['NEQ',W,no+.10]]);kt(540,462,290,'GROWTH',Y,gr,{});sfx('es_rise',mu,.16);sfx('es_click',no+.10,.6);sfx('hit_low',gr,.35);sfx('iron',4.60,.14);sfx('iron',6.25,.14)});
// 4 TOO SOON: previous set ends, 30 SEC REST, he sits for a moment and grips the weights again
const e3=A(3,'enough')-.06,cl3=A(3,'recover'),g0=9.64;
S(t3,g0,()=>{const Yc=kv([[8.34,0],[8.60,1170],[8.92,1190],[9.14,2340]]);c.save();c.translate(0,-Yc);
 panel([[-40,-60],[1120,-60],[1120,1900],[-40,1980]],()=>{c.save();cam3([[t3,1.70,500,190,540,450],[8.02,1.74,500,200,540,450],[8.36,1.56,470,800,540,1060]]);fig('tired');c.restore()});
 panel([[-40,2420],[1120,2340],[1120,4400],[-40,4400]],()=>{c.save();cam3([[8.3,1.15,470,820,540,2340+1040],[9.30,1.18,470,820,540,2340+1040],[g0,3.5,800,1332,540,2340+1010]]);pad(470,1440,520,70);fig('seat');c.restore()});
 tag(540,2155,150,-9,{one:1,rot:-.07});c.restore();sfx('es_whoosh',8.36,.30);sfx('panel',8.62,.45);sfx('es_swish',8.95,.25)});
const grip=()=>{c.save();shake(g0,10);cam3([[g0,2.15,300,1300,540,1115],[9.86,2.2,300,1300,540,1115],[10.34,2.55,283,725,540,960],[e3,2.62,283,725,540,960]]);fig('prep');muscle('prep',eo(cl((T-10.22)/.3)),.9*(.8+.2*Math.sin(T*9)),2.6);c.restore()};
S(g0,e3,()=>{grip();sfx('iron',g0,.55);sfx('es_rise',10.1,.16)});
S(e3,t4,()=>{const q=eo(cl((T-e3)/.18)),cz=eio(cl((T-e3-.24)/(cl3-e3-.24))),gap=lp(300,26,cz),m=945,up=-(1-q)*1000,dn=(1-q)*1000,zz=1+.035*ss(e3,t4-e3);if(q<.999)grip();c.save();shake(cl3,18);c.save();c.translate(0,up-gap/2);panel([[-40,-400],[1120,-400],[1120,m-45],[-40,m+45]],()=>{c.save();c.translate(540,560+gap/2);c.scale(3.0*zz,3.0*zz);c.translate(-448,-262);fig('tired');c.restore()});c.restore();
 c.save();c.translate(0,dn+gap/2);panel([[-40,m+45],[1120,m-45],[1120,2500],[-40,2500]],()=>{c.save();c.translate(540,1440-gap/2);c.scale(2.0*zz,2.0*zz);c.translate(-318,-1275);fig('prep');c.restore()});c.restore();
 const b=T>cl3?1+.16*Math.exp(-(T-cl3)*9)*Math.cos((T-cl3)*30):1;al(q,()=>tag(540,m,150*b,-9,{one:1,rot:-.075}));c.restore();sfx('panel',e3+.1,.45);sfx('hit_low',cl3,.75)});
function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

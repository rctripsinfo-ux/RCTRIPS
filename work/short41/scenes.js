// SHORT 41 "The 30-Second Rest Myth". Own drawings, stopwatch and indicator drawn in code, one narrator. Kit from short40.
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
// ================= OBJECTS of this Short, drawn in code
const mmss=s=>{s=Math.floor(s+1e-6);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')};
/** the stopwatch, main object. s = seconds shown, mark = second where a flag sits, col = colour of the run arc */
function watch(x,y,r,s,o={}){const col=o.col||Y;c.save();c.translate(x,y);c.scale(r/100,r/100);if(o.rot)c.rotate(o.rot);
 // crown, side buttons, body
 for(const a of[-.72,.72]){c.save();c.rotate(a);c.fillStyle=shade(-9,0,9,0,'#5d636e','#dfe4ec','#555b66');c.strokeStyle=INK;c.lineWidth=2;rr(-9,-118,18,20,3);c.fill();c.stroke();c.restore()}
 c.fillStyle=shade(-9,0,9,0,'#6d737e','#eef1f6','#5b616c');c.strokeStyle=INK;c.lineWidth=2.2;c.fillRect(-7,-118,14,24);c.strokeRect(-7,-118,14,24);const pd=o.press||0;rr(-17,-134+pd*6,34,18,5);c.fill();c.stroke();c.lineWidth=1.4;for(let i=-11;i<=11;i+=5.5){c.beginPath();c.moveTo(i,-132+pd*6);c.lineTo(i,-119+pd*6);c.stroke()}
 c.fillStyle=shade(-90,-90,90,90,'#f4f6fa','#8a919d','#3f444e','#a9b0bb');c.beginPath();c.arc(0,0,103,0,7);c.fill();c.strokeStyle=INK;c.lineWidth=2.6;c.stroke();
 c.fillStyle='#14161b';c.beginPath();c.arc(0,0,91,0,7);c.fill();c.stroke();const g=c.createRadialGradient(0,-20,10,0,0,91);g.addColorStop(0,'#262a33');g.addColorStop(1,'#0c0d11');c.fillStyle=g;c.beginPath();c.arc(0,0,89,0,7);c.fill();
 // one turn = 60 s (or o.full)
 const turn=o.full||60,an=-1.5708+6.2832*(s/turn);
 c.lineCap='butt';c.strokeStyle='#2f343e';c.lineWidth=9;c.beginPath();c.arc(0,0,78,0,7);c.stroke();
 const q=s/turn;if(q>0){c.save();c.shadowColor=col;c.shadowBlur=14;c.strokeStyle=col;c.beginPath();c.arc(0,0,78,-1.5708,-1.5708+6.2832*Math.min(1,q));c.stroke();c.restore()}
 for(let i=0;i<60;i++){const b=i%5==0;c.save();c.rotate(i*Math.PI/30);c.fillStyle=b?'#fff':'#8f96a3';c.fillRect(b?-1:-.5,-70,b?2:1,b?8:5);c.restore()}
 if(o.mark){c.save();c.rotate(6.2832*o.mark/turn);c.fillStyle=o.mcol||R;c.strokeStyle=INK;c.lineWidth=1;c.beginPath();c.moveTo(0,-71);c.lineTo(-6,-60);c.lineTo(6,-60);c.closePath();c.fill();c.stroke();c.restore()}
 // hand runs outside the window
 c.save();c.rotate(an+1.5708);c.fillStyle=o.hcol||'#fff';c.strokeStyle=INK;c.lineWidth=.9;c.beginPath();c.moveTo(-1.8,-31);c.lineTo(1.8,-31);c.lineTo(.8,-84);c.lineTo(-.8,-84);c.closePath();c.fill();c.stroke();c.restore();
 // digital window
 rr(-52,-25,104,50,8);c.fillStyle='#050608';c.fill();c.strokeStyle='#4c525e';c.lineWidth=1.8;c.stroke();c.save();c.shadowColor=o.dcol||W;c.shadowBlur=3;F(42,'A');c.fillStyle=o.dcol||W;c.textBaseline='middle';const t=mmss(o.show??s),cw=20.5,ww=[cw,cw,11,cw,cw];let X=-ww.reduce((a,b)=>a+b)/2;[...t].forEach((ch,i)=>{c.fillText(ch,X+ww[i]/2-c.measureText(ch).width/2,ch==':'?2.5:5.5);X+=ww[i]});c.restore();
 // glass
 c.save();c.beginPath();c.arc(0,0,88,0,7);c.clip();c.globalAlpha*=.10;c.fillStyle='#fff';c.beginPath();c.arc(0,0,88,3.5,5.0);c.arc(-26,30,104,4.9,3.9,true);c.fill();c.restore();c.restore()}
/** conceptual recovery indicator: no numbers, only "more" or "less". v 0..1, goal = right end */
function recov(x,y,w,h,v,col,o={}){c.save();c.translate(x,y);rr(0,0,w,h,h/2);c.fillStyle='#15181e';c.fill();c.save();c.clip();const X=w*v;c.fillStyle=shade(0,0,0,h,'#fff',col,col);c.globalAlpha*=.96;c.fillRect(0,0,X,h);c.fillStyle='rgba(0,0,0,.22)';for(let i=-2;i<w/36+2;i++){const u=i*36+((o.run?T*46:0)%36);if(u<X){c.beginPath();c.moveTo(u,h);c.lineTo(u+20,0);c.lineTo(u+32,0);c.lineTo(u+12,h);c.fill()}}c.fillStyle='#000';c.fillRect(X,0,w-X,h);c.fillStyle='#15181e';c.fillRect(X,0,w-X,h);if(o.miss){const a=.45+.35*Math.sin(T*9);c.globalAlpha=a;c.fillStyle=R;for(let u=X+14;u<w;u+=40){c.beginPath();c.moveTo(u,h);c.lineTo(u+18,0);c.lineTo(u+28,0);c.lineTo(u+10,h);c.fill()}}c.restore();rr(0,0,w,h,h/2);c.strokeStyle=o.edge||'#e9edf3';c.lineWidth=7;c.stroke();if(v>0&&v<.995){c.strokeStyle='#fff';c.lineWidth=8;c.beginPath();c.moveTo(X,-10);c.lineTo(X,h+10);c.stroke()}c.restore()}
/** dim floor under seated or standing H */
const pad=(x,y,rx,ry)=>{c.save();c.translate(x,y);c.scale(rx,ry);const g=c.createRadialGradient(0,0,.05,0,0,1);g.addColorStop(0,'rgba(122,132,152,.60)');g.addColorStop(.55,'rgba(70,77,92,.35)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()};
/** complete drawing placed with its frame origin at world 0,0 (all curl drawings share one frame) */
const fig=n=>c.drawImage(IM[n],-10,-10);
const CURL=['curl_a','curl_m','curl_b'];
// biceps of the near arm, traced on each drawing
const BI=[[[334,436],[376,408],[384,452],[378,505],[352,556],[326,548],[312,492]],[[322,438],[364,410],[371,455],[356,508],[330,512],[302,508],[302,470]],[[256,438],[287,425],[314,421],[309,449],[297,472],[257,483],[249,462]]];
const blob=P=>{c.beginPath();const n=P.length,m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];c.moveTo(...m(P[n-1],P[0]));for(let i=0;i<n;i++)c.quadraticCurveTo(...P[i],...m(P[i],P[(i+1)%n]));c.closePath()};
function biceps(k,a){const P=BI[k];al(a,()=>{c.save();blob(P);c.clip();c.globalCompositeOperation='color';c.fillStyle=CY;c.fillRect(100,300,400,400);c.globalCompositeOperation='screen';c.globalAlpha*=.14;c.fillRect(100,300,400,400);c.globalAlpha/=.14;c.globalCompositeOperation='source-over';const top=[(P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2],bot=[(P[4][0]+P[5][0])/2,(P[4][1]+P[5][1])/2],d=[bot[0]-top[0],bot[1]-top[1]],N=Math.hypot(...d),u=[-d[1]/N,d[0]/N];c.strokeStyle='rgba(225,250,255,.55)';c.lineWidth=1.6;for(let i=-5;i<=5;i++){c.beginPath();c.moveTo(top[0]+u[0]*i*4,top[1]+u[1]*i*4);c.quadraticCurveTo((top[0]+bot[0])/2+u[0]*i*11,(top[1]+bot[1])/2+u[1]*i*11,bot[0]+u[0]*i*4,bot[1]+u[1]*i*4);c.stroke()}c.restore();c.save();blob(P);c.shadowColor=CY;c.shadowBlur=22;c.strokeStyle=CY;c.lineWidth=3.4;c.stroke();c.restore()})}
/** heat: glow and rising wisps, a layer of its own, never touches the drawing */
function heat(x,y,a){if(a<=0)return;al(a,()=>{c.globalCompositeOperation='screen';const r=150*(1+.05*Math.sin(T*7)),g=c.createRadialGradient(x,y,10,x,y,r);g.addColorStop(0,'rgba(255,52,52,.72)');g.addColorStop(.5,'rgba(255,60,30,.36)');g.addColorStop(1,'rgba(255,40,20,0)');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.lineCap='round';for(let i=0;i<9;i++){const p=(T*.75+i*.37)%1,X=x-78+((i*67)%150),Y0=y+70-p*210;c.strokeStyle='rgba(255,96,52,'+(.95*Math.sin(p*3.1416))+')';c.lineWidth=5-3*p;c.beginPath();for(let j=0;j<=8;j++){const yy=Y0-j*8,xx=X+Math.sin(j*.7+T*6+i)*6;c[j?'lineTo':'moveTo'](xx,yy)}c.stroke()}})}
/** the not-equal sign, drawn so it exists in the same weight as the type */
const neq=(x,y,s,t0,out)=>{if(T<t0||(out&&T>out))return;const q=back(cl((T-t0)/.2));c.save();c.translate(x,y);c.scale(2.2-1.2*q,2.2-1.2*q);al(cl((T-t0)/.08),()=>{for(const[col,e]of[['#000',s*.10],[W,0]]){c.fillStyle=col;for(const d of[-.17,.17])c.fillRect(-s*.30-e/2,d*s-s*.065-e/2,s*.60+e,s*.13+e);c.save();c.rotate(.42);c.fillRect(-s*.06-e/2,-s*.44-e/2,s*.12+e,s*.88+e);c.restore()}});c.restore()};
const shake=(t0,a=16)=>{const u=T-t0;if(u<0||u>.35)return;const k=a*(1-u/.35);c.translate(Math.sin(u*95)*k,Math.cos(u*80)*k)};

// ---------------- times (spoken words)
const c30=A(1,'30')+.02,tH=A(1,'seconds')+.16,t2=A(2)-.08,pu=E(2)-.06,t3=A(3)-.10,al30=A(3,'next')+.02,t3b=A(3,'set')+.12,t4=A(4)-.12,t5=A(5)-.10,t6=A(5,'take')-.14;

/** words of one line in fixed places; each one rises out of its mask when it is spoken: W=[[word,colour,t],...]; NEQ = drawn sign */
function row(y,s,W_,o={}){F(s,'A');const gap=s*.24,w=W_.map(q=>q[0]=='NEQ'?s*.62:txtW([[q[0],q[1]]],s,'A')),tot=w.reduce((a,b)=>a+b)+gap*(w.length-1),mx=o.max||990;if(tot>mx)return row(y,s*mx/tot,W_,o);let x=o.x??(540-tot/2);W_.forEach((q,i)=>{if(q[0]=='NEQ')neq(x+w[i]/2,y,s,q[2],o.out);else kt(x,y,s,q[0],q[1],q[2],{a:'l',out:o.out});x+=w[i]+gap})}

// 1 STOPWATCH 27..30, then hard cut: low view of H gripping the dumbbells
const line1=()=>row(180,170,[['ONLY',W,A(1,'just')-.10],['30 SECONDS?',Y,c30-.08]]);
S(0,tH,()=>{const tk_=[0,.50,1.0,c30],k=tk_.filter(a=>T>=a-.001).length-1,s=27+k,hs=k?s-1+back(cl((T-tk_[k])/.12)):s;c.save();shake(c30,12);const z=kv([[0,2.0],[c30-.15,1.06],[tH,1.02]]);c.translate(540,1050);c.scale(z,z);watch(0,0,490,hs,{show:s,mark:30,col:s>=30?R:Y,dcol:s>=30?R:W});c.restore();for(const t of[.50,1.0,c30])sfx('es_tick',t,t==c30?.9:.65);line1()});
const shot1b=()=>{c.save();shake(tH,18);cam3([[tH,2.5,330,1270,540,960],[tH+.45,1.20,470,836,540,1195],[t2+.3,1.17,470,836,540,1180]]);fig('prep');c.restore();topdark(215,262);line1()};
// 2 BURN is not GROWTH: curl from complete drawings; anatomy and heat are their own layers
const bu=A(2,'burn')-.08,no=A(2,"doesn't")-.06,gr=A(2,'building')-.08;
const shot2=()=>{const t0=A(2,'muscle'),K=[[0,0],[t0,1],[t0+.15,2],[no+.55,1],[no+.85,0],[gr+.10,1],[gr+.25,2]],p=at(K,FR());c.save();const q=Math.pow(cl((T-pu)/.34),2.4),z=1.8*Math.pow(4.4,q);c.translate(lp(540,540,q),lp(960,960,q));c.scale(z,z);c.translate(-lp(462,288,q),-lp(400,450,q));
 fig(CURL[p]);const P=BI[p],cx=P.reduce((a,b)=>a+b[0],0)/P.length,cy=P.reduce((a,b)=>a+b[1],0)/P.length;heat(cx,cy,pr(bu,.35)*(.75+.25*Math.sin(T*8)));biceps(p,pr(t0-.05,.25)*(p==0?.75:1));c.restore();if(q<.02)topdark(240,320);
 if(T<pu+.16)row(180,190,[['BURN',R,bu],['NEQ',W,no],['GROWTH',Y,gr]],{out:pu});sfx('es_swish',t0,.18);sfx('es_rise',bu,.14);sfx('es_click',no,.6)};
S(tH,t2,()=>{shot1b();sfx('es_impact',tH,.55);const q=Math.pow(cl((T-t2+.34)/.34),2);if(q>0){const r=q*1250;c.save();c.beginPath();c.arc(540,1050,r,0,7);c.clip();c.fillStyle='#000';c.fillRect(0,0,1080,1920);shot2();c.restore();const w=40+60*q;for(const[d,col,l]of[[0,INK,w+14],[0,'#c9ced8',w],[w*.28,'#767d89',w*.3],[-w*.42,Y,10]]){c.strokeStyle=col;c.lineWidth=l;c.beginPath();c.arc(540,1050,Math.max(.1,r+d),0,7);c.stroke()}sfx('es_swish',t2-.32,.35)}});
S(t2,t3,()=>shot2());
// 3 RECOVERY, cut short: H on the bench, the clock runs to 30, the alarm ends the break
const bar0=.0,barS=.42;
S(t3,t3b,()=>{const s=30*cl((T-t3-.12)/(al30-t3-.12)),on=T>=al30;c.save();if(on)c.translate(5*Math.sin(T*90),0);pad(430,1772,560,95);c.save();c.translate(0,452);c.scale(.92,.92);fig('seat');c.restore();c.restore();
 c.save();c.translate(745,425);if(on){const a=.06*Math.sin(T*75);c.rotate(a)}watch(0,0,272,s,{mark:30,col:on?R:CY,dcol:on?R:W});c.restore();if(on)for(let i=0;i<2;i++){const u=((T-al30)*2.6+i*.5)%1;al(1-u,()=>{c.strokeStyle=R;c.lineWidth=10;c.beginPath();c.arc(745,425,292+u*110,0,7);c.stroke()})}
 kt(580,775,112,'RECOVERY',on?R:CY,t3+.05,{a:'l'});recov(575,850,450,64,barS*Math.pow(s/30,.8),on?R:CY,{run:!on});for(let i=1;i<4;i++)sfx('es_tick',t3+.12+i*.27,.4);sfx('es_error',al30,.30)});
S(t3b,t4,()=>{const nf=A(3,"haven't")-.10,re=A(3,'recover')-.10,en=A(3,'enough')-.05,k=sm((T-nf+.08)/.2);c.save();shake(t3b,12);cam3([[t3b,1.30,470,836,540,1000],[nf-.45,1.20,470,836,540,960],[nf-.05,1.24,500,420,540,1100],[en+.35,1.24,500,420,540,1100],[re,1.55,520,330,540,1085],[t4,1.60,520,330,540,1095]]);fig('prep');c.restore();
 if(k>0){al(k,()=>{topdark(600,640)});row(165,215,[['NOT',Y,nf],['FULLY',Y,nf+.10]]);row(395,215,[['RECOVERED',Y,re-.45]]);al(k,()=>recov(70,545,940,78,barS,R,{miss:T>en}))}sfx('es_impact',t3b,.32);sfx('es_thud',nf+.02,.22)});
// 5 THE BETTER BREAK: the clock gets its time, the indicator gets full
{const n9=A(5,'90')-.08,s9=A(5,'seconds')+.05,to=A(5,'two')-.06,m2=A(5,'minutes')+.05;
S(t5,t6,()=>{const s=kv([[t5+.15,0],[s9-.1,90],[to,90],[m2+.15,120]]),v=kv([[t5+.15,.0],[s9-.1,.78],[to,.82],[m2+.3,1]]),q=eo(cl((T-t5)/.35)),z=1+.03*ss(t5,t6-t5);c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);
 pad(540,1862,470,62);c.save();c.translate(292,1160);c.scale(.5,.5);fig('seat');c.restore();
 c.save();c.translate(540,872-(1-q)*1000);watch(0,0,312,s,{full:120,mark:90,mcol:G,col:G,dcol:s>=89.9?G:W});c.restore();al(q,()=>recov(150,1222,780,54,v,G,{run:v<.995}));if(v>.995)tick(930,1249,46,m2+.3);c.restore();
 row(178,215,[['90–120',G,n9]],{max:900});row(355,140,[['SEC',W,s9-.25],['REST',W,s9-.10]]);for(let t=t5+.35;t<m2;t+=.5)sfx('es_tick',t,.28);sfx('es_chime',m2+.3,.30)})}
function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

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
const label=(x,y,s,parts,col,t0)=>{if(T<t0)return;sfx('click_soft',t0,.4);al(pr(t0,.16),()=>{const w=txtW(parts,s,'A')+s*.8;rr(x-w/2,y-s*.82,w,s*1.6,s*.35);c.fillStyle='#000';c.fill();c.strokeStyle=col;c.lineWidth=6;c.stroke();text(x,y+s*.03,s,'A',parts)})};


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
const neq=(x,y,s,t0,out)=>{if(T<t0||(out&&T>out))return;c.save();c.translate(x,y-s*.13);al(cl((T-t0)/.14),()=>{for(const[col,e]of[['#000',s*.10],[W,0]]){c.fillStyle=col;for(const d of[-.17,.17])c.fillRect(-s*.30-e/2,d*s-s*.065-e/2,s*.60+e,s*.13+e);c.save();c.rotate(.42);c.fillRect(-s*.06-e/2,-s*.44-e/2,s*.12+e,s*.88+e);c.restore()}});c.restore()};
/** words of one line in fixed places; each one rises out of its mask when it is spoken: W=[[word,colour,t],...]; NEQ = drawn sign */
function row(y,s,W_,o={}){F(s,'A');const gap=s*.24,w=W_.map(q=>q[0]=='NEQ'?s*.62:txtW([[q[0],q[1]]],s,'A')),tot=w.reduce((a,b)=>a+b)+gap*(w.length-1),mx=o.max||990;if(tot>mx)return row(y,s*mx/tot,W_,o);let x=o.x??(540-tot/2);W_.forEach((q,i)=>{if(q[0]=='NEQ')neq(x+w[i]/2,y,s,q[2],o.out);else kt(x,y,s,q[0],q[1],q[2],{a:'l',out:o.out});x+=w[i]+gap})}

// ================= OPENING: one fixed poster. Same H, same scale, same place in both halves, so only the height of the weights differs
const fig=n=>{const i=IM[n];c.drawImage(i,-10,-10,i.width/2,i.height/2)};
const Z=1.05,X0=104,Y1=48,BAND=[700,862],Y2=852; // both drawings share X0 and Z
/** way of the outer plate, from the forearm level up to the top of the curl; world = drawing pixels, next to the body */
const WAY=[[884,640],[889,580],[882,505],[862,425],[828,352]];
const spline=()=>{const o=[];for(let i=0;i<WAY.length-1;i++){const a=WAY[Math.max(0,i-1)],b=WAY[i],d=WAY[i+1],e=WAY[Math.min(WAY.length-1,i+2)];for(let j=0;j<20;j++){const t=j/20,f=u=>.5*(2*b[u]+(d[u]-a[u])*t+(2*a[u]-5*b[u]+4*d[u]-e[u])*t*t+(3*b[u]-a[u]-3*d[u]+e[u])*t*t*t);o.push([f(0),f(1)])}}o.push(WAY[WAY.length-1]);return o};
/** reach = finished part. o.dim = strength of the open part, o.run = 0..1 position of the marker on the finished part, o.dots = 0..1 how far the open dots are lit, o.ring = size of the empty ring */
function way(reach,col,o={}){const P=spline(),L=P.length-1,k=Math.round(reach*L),e=P[L],line_=(a,b,w,lw)=>{c.strokeStyle=w;c.lineWidth=lw;c.lineCap=c.lineJoin='round';c.beginPath();for(let i=a;i<=b;i++)c[i>a?'lineTo':'moveTo'](...P[i]);c.stroke()};
 line_(0,k,reach<1?W:col,15);if(reach>=1){c.fillStyle=col;c.beginPath();c.arc(...e,28,0,7);c.fill();return}
 const D=[],a=k+5,b=L-12,n=5;for(let i=0;i<n;i++)D.push(P[Math.round(a+(b-a)*i/(n-1))]);D.forEach((p,i)=>{const lit=cl((o.dots??1)*(n+1)-i);al(lp(o.dim??1,1,lit),()=>{c.fillStyle=col;c.beginPath();c.arc(...p,7.2,0,7);c.fill()})});
 al(lp(o.dim??1,1,cl((o.dots??1)*(n+1)-n)),()=>{c.strokeStyle=col;c.lineWidth=10;c.beginPath();c.arc(...e,23*(o.ring||1),0,7);c.stroke()});
 if(o.run!==undefined){const p=P[Math.round(k*o.run)];c.fillStyle='#000';c.beginPath();c.arc(...p,21,0,7);c.fill();c.fillStyle=W;c.beginPath();c.arc(...p,15,0,7);c.fill()}}
const two=(x,y,s,a,b,col)=>{F(s,'A');text(x,y,s,'A',[[a,col]],{left:1});text(x,y+s*1.13,s,'A',[[b,col]],{left:1})};
/** biceps of the near arm, traced along the ink lines of each single drawing. p outline, ax muscle direction */
const BI={curl_a:{p:[[322,441],[340,427],[358,417],[375,408],[381,425],[383,452],[380,478],[373,505],[362,532],[350,553],[334,561],[319,556],[314,535],[318,500],[317,470]],ax:[362,414,328,558]},
 curl_m:{p:[[298,441],[312,429],[335,418],[364,407],[370,425],[370,450],[365,475],[354,499],[338,518],[325,513],[308,510],[293,511],[287,497],[288,475],[294,455]],ax:[345,414,312,512]},
 curl_b:{p:[[262,426],[282,427],[300,424],[312,418],[314,428],[309,444],[304,456],[297,468],[284,475],[268,479],[255,478],[249,468],[248,454],[252,438]],ax:[300,422,264,480]},
 strain:{p:[[280,425],[300,418],[325,412],[345,409],[362,406],[367,420],[369,440],[366,460],[361,477],[348,497],[334,486],[320,481],[304,481],[286,487],[275,490],[270,474],[272,455]],ax:[335,410,300,484]},
 prep:{p:[[245,627],[280,613],[334,607],[341,640],[345,680],[340,720],[327,764],[307,804],[284,832],[251,847],[240,839],[238,815],[226,768],[217,720],[222,670],[231,640]],ax:[310,611,258,845]}};
const path=P=>{const n=P.length,g=(i,k)=>P[(i+n)%n][k];c.beginPath();c.moveTo(...P[0]);for(let i=0;i<n;i++){const f=k=>[g(i,k)+(g(i+1,k)-g(i-1,k))/7,g(i+1,k)-(g(i+2,k)-g(i,k))/7,g(i+1,k)],x=f(0),y=f(1);c.bezierCurveTo(x[0],y[0],x[1],y[1],x[2],y[2])}c.closePath()};

// ---------------- times (spoken words)
const t30=A(1,'30')-.06,tb=A(1,'between')-.02,ts=A(1,'sets')-.10,t2=A(2)-.10,mu=A(2,'muscle'),bu=A(2,'burn')-.08,no=A(2,"doesn't")-.06,gr=A(2,'building')-.08,t3=A(3)-.10;
const fade=(a,b)=>ss(a,.18)*(b?1-ss(b,.18):1);
// 1 FIRST SET, 30s REST, NEXT SET: the approved poster, nothing but the band, the labels and the guide line moves
S(0,t2,()=>{const g=eio(cl((T-t30)/.30)),m=(BAND[0]+BAND[1])/2,y0=lp(m-5,BAND[0],g),y1=lp(m+5,BAND[1],g),on=ss(tb,.30),run=eio(cl((T-tb-.12)/.42)),dots=cl((T-ts-.18)/.35);
 c.save();c.beginPath();c.rect(0,0,1080,BAND[0]);c.clip();c.translate(X0,Y1);c.scale(Z,Z);fig('curl_b');way(1,G);c.restore();al(.45*on,()=>{c.fillStyle='#000';c.fillRect(0,0,1080,BAND[0])});
 c.save();c.beginPath();c.rect(0,BAND[1],1080,1920);c.clip();c.translate(X0,Y2);c.scale(Z,Z);fig('strain');way(.47,R,{dim:lp(1,.35,ss(tb,.15)),dots:T<tb?0:dots,run:T>tb+.1?run:undefined,ring:1+.28*Math.sin(Math.PI*cl((T-ts-.46)/.28))});c.restore();
 const q=c.createLinearGradient(0,1560,0,1840);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'#000');c.fillStyle=q;c.fillRect(0,1560,1080,360);
 c.fillStyle=Y;c.fillRect(0,y0,1080,y1-y0);if(on>0){c.beginPath();c.moveTo(130,BAND[1]-1);c.lineTo(226,BAND[1]-1);c.lineTo(178,BAND[1]+46*on);c.fill()}
 if(g>.05){c.save();c.beginPath();c.rect(0,y0,1080,y1-y0);c.clip();text(540,m+16,132,'A',[['30s REST','#000']]);c.restore()}
 al(fade(-1,tb-.16),()=>two(56,136,138,'FIRST','SET',W));al(T<t30?fade(-1,t30-.20):ss(tb+.10,.2),()=>two(56,1010,138,'NEXT','SET',W));
 sfx('hit_low',t30+.05,.40);sfx('es_click',tb+.12,.35);sfx('iron',tb+.50,.22)});
// 2 BURN is not GROWTH: one still picture, the biceps is traced, then filled; the rest of the body steps back
S(t2,t3,()=>{const z=2.25,x=540-345*z,y=455-46*z,dim=ss(mu,.45),tr=eio(cl((T-mu)/.55)),fi=eio(cl((T-mu-.35)/.50));c.save();c.translate(x,y);c.scale(z,z);fig('curl_m');al(.58*dim,()=>{c.fillStyle='#000';c.fillRect(-300,-50,1500,1300)});
 const{p,ax}=BI.curl_m,L=Math.hypot(ax[2]-ax[0],ax[3]-ax[1]);c.save();path(p);c.clip();if(dim>0)c.drawImage(IM.curl_m,-10,-10,IM.curl_m.width/2,IM.curl_m.height/2);
 c.translate(ax[0],ax[1]);c.rotate(Math.atan2(ax[3]-ax[1],ax[2]-ax[0]));c.beginPath();c.rect(-L*.4,-L*2,L*.4+L*1.25*fi,L*4);c.clip();if(fi>0){c.globalCompositeOperation='color';c.fillStyle=CY;c.fillRect(-L,-L*2,L*3,L*4);c.globalCompositeOperation='source-over';c.strokeStyle='rgba(225,250,255,.62)';c.lineWidth=1.1;for(let i=-7;i<=7;i++){c.beginPath();c.moveTo(-L*.05,i*L*.035);c.quadraticCurveTo(L*.5,i*L*.085,L*1.05,i*L*.03);c.stroke()}}c.restore();
 if(tr>0){path(p);c.strokeStyle=CY;c.lineWidth=3.2;c.lineJoin='round';const N=330;c.setLineDash([N*tr,N*2]);c.stroke();c.setLineDash([])}c.restore();
 const g=c.createLinearGradient(0,1560,0,1900);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(0,1560,1080,360);
 row(232,205,[['BURN',R,bu],['NEQ',W,no],['GROWTH',Y,gr]]);sfx('es_click',no+.02,.5)});
function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

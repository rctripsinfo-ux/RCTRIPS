// SHORT 42 "TWO WEIGHTS, ONE LESSON". Own scene drawings, neutral light, one narrator. Editing kit from short40.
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
const G_='#22C55E';
/** one-line headline, 90 px from the left, at most 880 px wide. W=[[word,colour,t0],...]; each part comes in within 5 frames, then stands still */
function head1(W_,t1,y=204,mx=880,s0=124){F(s0,'A');c.textBaseline='alphabetic';const tot=c.measureText(W_.map(q=>q[0]).join('')).width,s=Math.min(s0,s0*mx/tot);let x=90;for(const[t,col,t0]of W_){F(s,'A');const w=c.measureText(t).width;if(T>=t0&&!(t1&&T>t1+.14)){const q=t0<0?1:eo(cl((T-t0)/.17)),a=t1?1-cl((T-t1)/.14):1;al(Math.min(q,a),()=>{F(s,'A');c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(t,x,y+10*(1-q))})}x+=w}c.textBaseline='middle';return s}
/** plate placed by a point: world (wx,wy) of the 1080x1920 plate stands at screen (sx,sy), zoom z */
const put=(n,z,wx,wy,sx,sy)=>{c.translate(sx,sy);c.scale(z,z);c.translate(-wx,-wy);c.drawImage(IM[n],0,0,1080,1920)};
const fadeB=(y0,y1)=>{const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(0,y0,1080,1920-y0)};
/** focus marks: four corners around an area [x0,y0,x1,y1] */
const marks=(B,a,col=W)=>al(a,()=>{const[x0,y0,x1,y1]=B,l=54;c.strokeStyle=col;c.lineWidth=7;c.lineCap=c.lineJoin='round';for(const[x,y,i,j]of[[x0,y0,1,1],[x1,y0,-1,1],[x1,y1,-1,-1],[x0,y1,1,-1]]){c.beginPath();c.moveTo(x+i*l,y);c.lineTo(x,y);c.lineTo(x,y+j*l);c.stroke()}});
const pose=K=>{let v=K[0][1];for(const[t,p]of K)if(FR()>=t-.001)v=p;return v};
const shapeP=P=>{const n=P.length,g=(i,k)=>P[(i+n)%n][k];c.beginPath();c.moveTo(...P[0]);for(let i=0;i<n;i++){const f=k=>[g(i,k)+(g(i+1,k)-g(i-1,k))/7,g(i+1,k)-(g(i+2,k)-g(i,k))/7,g(i+1,k)],x=f(0),y=f(1);c.bezierCurveTo(x[0],y[0],x[1],y[1],x[2],y[2])}c.closePath()};
// visible part of both deltoids, traced on the ink lines of every pose: [outline, origin edge (from, to), insertion]
const DL={
light_a:[[[[238,915],[241,895],[253,873],[273,855],[297,844],[325,839],[352,839],[376,843],[394,852],[407,867],[404,885],[394,903],[379,920],[363,934],[347,937],[330,927],[305,916],[275,911],[255,913]],[352,836],[372,930],[236,916]],[[[570,858],[591,852],[612,854],[633,864],[651,881],[662,900],[669,923],[660,926],[651,928],[647,914],[633,896],[611,879],[588,866]],[590,850],[572,860],[664,930]]],
light_m:[[[[280,807],[300,798],[325,795],[352,799],[380,819],[402,844],[378,845],[352,850],[334,858],[326,862],[316,842],[300,822]],[362,800],[398,848],[270,818]],[[[555,841],[574,822],[600,809],[622,807],[645,812],[660,820],[646,835],[638,850],[636,863],[624,853],[600,848],[572,849]],[556,845],[598,806],[664,826]]],
light_b:[[[[349,779],[371,784],[392,796],[407,813],[420,835],[402,845],[388,861],[379,884],[372,894],[362,862],[352,830],[347,804]],[418,832],[376,890],[344,776]],[[[534,824],[548,805],[570,790],[599,779],[604,800],[609,820],[611,851],[600,845],[580,839],[560,838],[545,838]],[536,826],[600,848],[604,776]]],
light_am:[[[[243,893],[253,874],[272,856],[298,843],[325,837],[355,838],[380,845],[396,855],[404,866],[399,884],[384,904],[366,920],[346,927],[328,917],[306,901],[286,893],[264,890]],[366,838],[366,922],[240,896]],[[[562,857],[585,850],[607,849],[630,855],[650,868],[664,882],[673,893],[661,899],[648,912],[637,898],[618,880],[594,868]],[566,856],[612,878],[670,896]]],
light_mb:[[[[340,781],[362,787],[386,800],[402,820],[413,840],[394,848],[378,862],[368,884],[360,893],[352,866],[344,838],[339,808]],[411,837],[364,888],[334,778]],[[[544,836],[556,817],[574,801],[597,790],[617,783],[620,805],[625,825],[624,860],[612,851],[594,844],[570,842],[552,843]],[546,838],[612,856],[622,778]]],
heavy_b:[[[[326,785],[350,790],[373,799],[393,815],[412,840],[391,848],[375,862],[363,882],[352,870],[342,845],[330,825],[325,808]],[410,837],[364,878],[320,782]],[[[540,838],[552,820],[571,805],[595,793],[618,785],[622,805],[624,830],[622,867],[610,857],[590,849],[565,848],[550,846]],[541,840],[610,860],[622,782]]]};
/** translucent deltoid: the ink shading stays visible, the edge is soft, fine fibres run from the collar bone to the upper arm */
function deltoid(n,a){const D=DL[n];if(!D||a<=.01)return;for(const[P,o0,o1,ins]of D){c.save();shapeP(P);c.clip();
 al(a*.80,()=>{c.globalCompositeOperation='color';const g=c.createLinearGradient((o0[0]+o1[0])/2,(o0[1]+o1[1])/2,...ins);g.addColorStop(0,'rgba(50,188,227,.72)');g.addColorStop(.45,CY);g.addColorStop(1,'rgba(50,188,227,.55)');c.fillStyle=g;c.fillRect(200,740,520,220)});
 al(a*.34,()=>{c.globalCompositeOperation='multiply';c.fillStyle='#4f9fb8';c.fillRect(200,740,520,220)});
 const mx=(o0[0]+o1[0])/2,my=(o0[1]+o1[1])/2;for(let i=0;i<9;i++){const q=i/8,x=lp(o0[0],o1[0],q),y=lp(o0[1],o1[1],q),bx=lp(x,ins[0],.45)+(x-mx)*.35,by=lp(y,ins[1],.45)+(y-my)*.35;al(a*(i%2?.30:.17),()=>{c.strokeStyle=i%2?'#0d4a5e':'#d9f6ff';c.lineWidth=i%2?1.5:1.1;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(bx,by,...ins);c.stroke()})}c.restore()}}

// ---------------- times (spoken words)
const he=A(1,'heaviest'),bu=A(1,'build')-.06,mu=A(1,'muscle')-.04,an=A(1,'and')-.06,ms=A(2,'muscles')-.04,ct=A(2,'count'),nu=A(2,'number')-.05,wt=A(2,'weight')-.04,t3=A(3)-.10,pu=A(3,'pushed')-.06,ne=A(3,'near'),en=A(3,'end')-.05,t4=A(4)-.14,li=A(4,'lighter')-.06;

// 1-3 one unbroken press: the camera only moves where the explanation moves on
const press=[[0,'heavy_m'],[.34,'heavy_b'],[he-.18,'heavy_m'],[he+.14,'heavy_a'],[he+.80,'heavy_m'],[he+1.28,'heavy_b'],
 [bu,'light_mb'],[an+.04,'light_m'],[an+.26,'light_am'],[an+.44,'light_a'],
 [ms+.22,'light_am'],[ms+.38,'light_m'],[ms+.56,'light_mb'],[ct+.18,'light_m'],[ct+.34,'light_am'],[ct+.50,'light_a'],
 // earlier reps: even, easy
 ...[0,1].flatMap(i=>{const t=t3+.02+i*.98;return[[t,'light_am'],[t+.09,'light_m'],[t+.19,'light_mb'],[t+.56,'light_m'],[t+.68,'light_am'],[t+.80,'light_a']]}),
 // a later rep: the same way up takes three times as long and slows down in the middle
 [pu+.14,'light_am'],[pu+.54,'light_m'],[pu+1.42,'light_mb']];
// camera: zoom, world point, screen point
const CAM=[[0,1.37,406,760,540,835],[an-.02,1.42,406,760,540,843],[an+1.00,1.22,478,760,540,842],[t3-.30,1.22,478,760,540,842],[t3+.35,1.02,500,960,560,980],[pu,1.02,500,960,560,980],[t4,1.24,478,800,540,900]];
const LOOK={light_a:[590,862],light_am:[600,850],light_m:[606,824],light_mb:[600,815],light_b:[574,800]};
const lead=(x0,y0,y1,x2,y2,col,q)=>{if(q<=0)return;const L1=Math.abs(y1-y0),L2=Math.hypot(x2-x0,y2-y1),d=q*(L1+L2),u=Math.min(1,d/L1),v=cl((d-L1)/Math.max(1,L2));c.strokeStyle='#000';c.lineJoin='round';for(const[w,k]of[[11,'#000'],[5,col]]){c.strokeStyle=k;c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.lineTo(x0,lp(y0,y1,u));if(v>0)c.lineTo(lp(x0,x2,v),lp(y1,y2,v));c.stroke()}if(q>=1){c.fillStyle='#000';c.beginPath();c.arc(x2,y2,13,0,7);c.fill();c.fillStyle=col;c.beginPath();c.arc(x2,y2,9,0,7);c.fill()}};
const cap=(P,t0,t1)=>head1(P.map(([w,k])=>[w,k,t0]),t1);
S(0,t4,()=>{const n=pose(press);c.save();const V=cam3(CAM.map(k=>[...k,0]));c.drawImage(IM[n],0,0,1080,1920);
 // the same shoulder muscle on both sides of the match cut; later: the muscle that is being pushed
 const a1=sm((T-bu+.62)/.30)*(1-sm((T-an+.16)/.16)),a2=sm((T-ms)/.25)*(1-sm((T-nu+.10)/.25)),a3=sm((T-pu-.54)/.30);deltoid(n,Math.max(a1,a2,a3*.95));
 c.restore();
 // what is written on the weight against what the muscle has to do
 const ld=sm((T-nu)/.22)*(1-sm((T-t3+.24)/.18)),ef=eo(cl((T-ms-.04)/.17))*(1-sm((T-t3+.24)/.18));
 if(ld>0){const D=V.S(205,745);al(.60*ld,()=>{const g=c.createRadialGradient(D[0],D[1],150,D[0],D[1],430);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(0,300,1080,1620)})}
 if(T>ms&&ef>0){const p=V.S(...(LOOK[n]||LOOK.light_a)),x=V.S(590,0)[0];al(ef*(1-.5*ld*(1-sm((T-wt)/.2))),()=>{F(124,'A');c.textBaseline='alphabetic';c.fillStyle=Y;c.fillText('EFFORT',600,204);lead(x,236,p[1]-60,p[0],p[1],Y,eio(cl((T-ms-.08)/.30)))})}
 if(ld>0){const p=V.S(138,738);al(ld,()=>{F(124,'A');c.textBaseline='alphabetic';c.fillStyle=W;c.fillText('LOAD',90,204);lead(p[0],236,p[1]-40,p[0],p[1],W,eio(cl((T-nu-.04)/.26)))});neq(460,172,124,wt,t3-.10)}
 fadeB(1680,1880);
 head1([['NEED ',W,-1],['HEAVY ',Y,-1],['WEIGHTS?',W,-1]],bu-.14);
 cap([['SAME ',W],['MUSCLE',CY]],mu,an+.55);
 cap([['EARLIER ',W],['REPS',W]],t3+.10,pu-.12);cap([['LATER ',Y],['REPS',W]],pu+.02,en-.14);cap([['MORE ',W],['CHALLENGING',Y]],en,t4-.10);
 sfx('plates',.02,.34);sfx('iron',.36,.26);sfx('grip',he+.16,.30);sfx('plates',he+1.28,.28);sfx('iron',bu,.34);sfx('es_click',mu,.20);sfx('es_click',ms+.02,.20);sfx('es_click',nu+.02,.26);sfx('es_click',wt,.22);
 sfx('iron',t3+.29,.14);sfx('iron',t3+1.27,.14);sfx('grip',pu+.46,.36);sfx('iron',pu+1.44,.24);sfx('es_click',en,.20)});

// 4 what studies found: both loads on the rack, one slow move towards the light pair. He chooses a weight, he is not in an experiment.
const source=(t0)=>{const q=eo(cl((T-t0)/.17));if(q<=0)return;al(q,()=>{const s='SCHOENFELD ET AL. 2017';F(36,'M');const w=c.measureText(s).width;c.fillStyle='#0b0c0f';c.fillRect(90,1452,w+50,66);c.fillStyle=CY;c.fillRect(90,1452,7,66);c.textBaseline='middle';c.fillStyle=W;F(36,'M');c.fillText(s,118,1486)})};
S(t4,99,()=>{const q=eio(cl((T-t4-.15)/1.75));c.save();put('rack',Math.exp(lp(0,Math.log(1.50),q)),lp(540,690,q),lp(1090,1100,q),540,lp(1124,980,q));c.restore();al(q,()=>topdark(215,420));fadeB(1560,1860);source(A(4)+.02);
 head1([['LIGHTER ',Y,li],['WEIGHTS',W,A(4,'weights')-.05]]);sfx('grip',t4+.04,.4);sfx('es_click',li,.22)});
function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

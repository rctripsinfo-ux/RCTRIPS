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
// both deltoids, traced on light_a
const DEL=[[[238,915],[241,895],[253,873],[273,855],[297,844],[325,839],[352,839],[376,843],[394,852],[407,867],[404,885],[394,903],[379,920],[363,934],[347,937],[330,927],[305,916],[275,911],[255,913]],[[570,858],[591,852],[612,854],[633,864],[651,881],[662,900],[669,923],[660,926],[651,928],[647,914],[633,896],[611,879],[588,866]]];

// ---------------- times (spoken words)
const he=A(1,'heaviest')-.06,gy=A(1,'build')-.10,wh=A(1,'and')-.10,t2=A(2)-.16,mc=A(2,'muscles'),dn=A(2,"don't")-.04,co=A(2,'count')-.06,t3=A(3)-.10,hd=A(3,'hard')-.05,ne=A(3,'near')-.05,t4=A(4)-.14,li=A(4,'lighter')-.06,CUTD=15.36;

// 1 the choice at the rack: whole scene, the heavy pair, whole scene again with the eye led to the small pair
const gm=A(1,'in')-.06,HEADQ=()=>head1([['LIGHT WEIGHTS ',W,-1],['WORK?',Y,-1]]);
const wide=()=>{const q=cl(T/wh);c.save();c.translate(540,1100);c.scale(1+.025*q,1+.025*q);c.translate(-540,-1100);c.drawImage(IM.rack,0,34,1080,1920);if(T>gm){const m=eio(cl((T-gy)/.42)),B=[14,1056,556,1652],C=[516,1136,934,1322];marks(B.map((v,i)=>lp(v,C[i],m)),1,W)}c.restore();fadeB(1770,1900);HEADQ()};
S(0,he,()=>{wide();sfx('iron',.06,.34)});
S(he,gm,()=>{const q=cl((T-he)/(gm-he));c.save();put('rack',1.66+.03*q,300,1316,540,1010);marks([20,1030,556,1615],eo(cl((T-he-.08)/.16)),W);c.restore();topdark(215,470);fadeB(1700,1900);HEADQ();sfx('plates',he+.02,.34)});
S(gm,wh,()=>{wide();sfx('es_click',gy+.34,.28)});
S(wh,t2,()=>{const q=cl((T-wh)/(t2-wh));c.save();put('rack',1.86+.05*q,640,1196,520,1000);c.restore();fadeB(1640,1900);sfx('grip',wh+.02,.5)});

// 2 more than weight: the same dumbbell, now in his hand; one controlled move back to the press position
const near2=()=>{const q=eio(cl((T-t2)/.85));put(T<t3-.12?'light_a':'light_m',Math.exp(lp(Math.log(1.7),Math.log(1.34),q)),lp(262,460,q),lp(772,600,q),lp(470,540,q),lp(1000,440,q))};
S(t2,t3,()=>{c.save();near2();const a=eio(cl((T-co)/.55)),o=1-cl((T-t3+.34)/.18);
 if(a>0&&o>0)for(const P of DEL){c.save();c.beginPath();c.rect(0,830,1080,112*a);c.clip();al(.55*o,()=>{c.save();shapeP(P);c.clip();c.globalCompositeOperation='color';c.fillStyle=CY;c.fillRect(200,800,520,200);c.restore()});al(.95*o,()=>{shapeP(P);c.strokeStyle=CY;c.lineWidth=2.6;c.stroke()});c.restore()}c.restore();fadeB(1500,1860);
 // the weight tag on the dumbbell: shown, then it loses its importance
 const g=eo(cl((T-t2-.75)/.18)),f=sm((T-dn)/.35);if(g>0)al(g*lp(1,.0,sm((T-co)/.25)),()=>{const x=212,y=488;c.strokeStyle='#d7dbe2';c.lineWidth=4;c.beginPath();c.moveTo(x,y+48);c.lineTo(x,y+118);c.stroke();c.fillStyle='#0b0c0f';c.strokeStyle='#fff';c.lineWidth=6;c.beginPath();c.moveTo(x-82,y-26);c.lineTo(x-60,y-50);c.lineTo(x+60,y-50);c.lineTo(x+82,y-26);c.lineTo(x+82,y+50);c.lineTo(x-82,y+50);c.closePath();c.fill();c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(x,y-32,7,0,7);c.fill();al(lp(1,.35,f),()=>text(x,y+14,64,'A',[['KG',W]]));if(f>0){c.strokeStyle=W;c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(x-64,y+34);c.lineTo(x-64+128*f,y+34-50*f);c.stroke()}});
 head1([['MORE THAN ',W,A(2,'actually')-.06],['WEIGHT',Y,co+.04]],t3-.16);sfx('iron',t2+.02,.12);sfx('es_click',t2+.76,.20);sfx('es_click',co+.05,.30)});

// 3 a challenging set: fixed camera, one normal repetition, then a slower one
S(t3,t4,()=>{const a=t3,K=[[0,'light_b'],[a+.42,'light_m'],[a+.60,'light_a'],[a+1.02,'light_m'],[a+1.20,'light_b'],[a+1.62,'light_m'],[a+1.80,'light_a'],[ne-.28,'light_m'],[ne+.42,'light_b'],[ne+1.04,'light_m'],[t4-.14,'light_a']];c.save();put(pose(K),1,540,960,612,930);c.restore();fadeB(1770,1880);
 const n=6,b0=a+.25,b1=A(3,'end')+.20;for(let i=0;i<n;i++){const t=lp(b0,b1,i/(n-1)),q=eo(cl((T-t)/.20)),h=70+i*i*9+i*14,x=84+i*33,last=i>n-3;c.fillStyle='#23262d';c.fillRect(x,1450-h,22,h);if(q>0){c.fillStyle=last?Y:W;c.fillRect(x,1450-h*q,22,h*q)}}
 al(eo(cl((T-a-.25)/.2)),()=>text(84,1500,46,'A',[['EFFORT',W]],{left:1}));
 head1([['A ',W,hd],['CHALLENGING ',Y,hd],['SET',W,hd+.18]],t4-.12);sfx('iron',a+1.20,.12);sfx('iron',ne+.44,.16);sfx('es_click',b1,.25)});

// 4 two loads, one camera: first the heavy pair, then the light one
const card=(t0,t1)=>{const q=eo(cl((T-t0)/.17))*(t1?1-cl((T-t1)/.14):1);if(q<=0)return;al(q,()=>{F(34,'M');const s='RESEARCH REVIEW — 2017',w=c.measureText(s).width+48;c.fillStyle='#15171c';c.strokeStyle='#8d94a1';c.lineWidth=3;rr(90,236,w,62,10);c.fill();c.stroke();F(34,'M');c.textBaseline='middle';c.fillStyle=W;c.fillText(s,114,268)})};
S(t4,99,()=>{const a=t4,K=[[0,'heavy_a'],[a+.30,'heavy_m'],[a+.52,'heavy_b'],[li,'light_b'],[li+.48,'light_m'],[li+.68,'light_a'],[li+1.12,'light_m'],[li+1.32,'light_b']],L=T>=li;c.save();put(pose(K),1.12,500,900,532,1024);c.restore();fadeB(1560,1860);card(a+.06);
 if(!L)head1([['HEAVIER',W,a+.04]],0,204,880,124);else head1([['LIGHTER',W,li]],0,204,880,124);
 const q=eio(cl((T-(L?li:a)-.10)/.35)),x0=(F(124,'A'),90+c.measureText(L?'LIGHTER':'HEAVIER').width+34);if(q>0){c.strokeStyle=Y;c.fillStyle=Y;c.lineWidth=12;c.lineCap='butt';const x1=lp(x0,900,q);c.beginPath();c.moveTo(x0,154);c.lineTo(x1-20,154);c.stroke();c.beginPath();c.moveTo(x1-26,126);c.lineTo(x1+18,154);c.lineTo(x1-26,182);c.fill()}
 sfx('plates',a+.02,.34);sfx('plates',a+.54,.20);sfx('iron',li,.20);sfx('es_click',li+.02,.22)});
function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

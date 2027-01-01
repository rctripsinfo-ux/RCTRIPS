// SHORT 39 "Lower back hurts on deadlifts? Stop doing this". Two-pose method, black style, kit of short38. Voice H = coach, M = the guy.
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

/** the car faces right, hinge at the right end of the door. th = opening angle in degrees, the free edge comes towards us */
const CAR={hx:969,fx:586,sole:1015},hor=640;
function car(X,Y,k,th){const p=(u,v)=>[X+(u-CAR.hx)*k,Y+(v-CAR.sole)*k],b=IM.car_body,d=IM.door;contact(p(140,0)[0],p(330,0)[0],Y-2,20);contact(p(925,0)[0],p(1130,0)[0],Y-2,20);c.drawImage(b,...p(0,0),b.width*k,b.height*k);
 const a=th*Math.PI/180,N=96,W0=CAR.hx-CAR.fx+12,u0=CAR.hx-10;let px=null;for(let j=0;j<N;j++){const f=q=>{const w=q*W0,z=1/(1-w*Math.sin(a)*.00062);return[CAR.hx-w*Math.cos(a)*z,z]};const[x0,z0]=f(j/N),[x1]=f((j+1)/N);const sx=u0-(j+1)/N*W0,sw=W0/N,y0=hor+(0-hor)*z0;const l=p(Math.min(x0,x1),y0),r=p(Math.max(x0,x1),y0);c.drawImage(d,sx,0,sw,d.height,l[0]-.6,l[1],r[0]-l[0]+1.4,d.height*z0*k)}
 const z=1/(1-W0*Math.sin(a)*.00062),ex=CAR.hx-W0*Math.cos(a)*z;if(th>3){const t=p(ex,hor+(440-hor)*z),q=p(ex,hor+(888-hor)*z);c.strokeStyle='#15161a';c.lineWidth=(6+10*Math.sin(a))*k;c.beginPath();c.moveTo(...t);c.lineTo(...q);c.stroke()}return{p,edge:p(ex,0)[0]}}

// ---------------- times
const t2=A(2)-.14,t3=A(3)-.12,t4=A(4)-.12,t5=A(5)-.12,t6=A(6)-.12,t7=A(7)-.12,t8=A(8)-.14,t9=A(9)-.12,t10=A(10)-.14;
const LB=[306,742],HAM=[254,1040];

// 1 HOOK: the bad rep, straight to the lower back
{const ta=A(1,'feeling')-.10,tb=A(1,'lower')-.16,tc=A(1,'legs')-.22;
S(0,tb,()=>{const n=st([[0,1],[.55,0],[1.02,1]],'click_soft'),z=T<.55||T>ta,k=z?1.32:.92,X=z?455:500,Y0=z?1760:1700;if(z)sfx('whoosh_fast',ta,.25);floor(Y0,k);const P=fig(n?'bad':'stand_db',X,Y0,k,n?.55+.45*Math.sin(T*9)*.5+.2:0);sfx('es_impact',.02,.5);sfx('es_thud',1.02,.35);
 if(n&&T>1.02){curve(SP_BAD.map(q=>P(...q)),eo(cl((T-1.25)/.5)),R,15);const b=P(...LB);if(T>ta)ring2(b[0],b[1],118,R,ta,13)}else if(n){const b=P(...LB);ring2(b[0],b[1],118,R,.10,13)}
 head2([['LOWER BACK',W]],[['HURTS?',R]],-.1,{y0:140,y1:312,s0:150,s1:170})});
S(tb,tc,()=>{const k=2.25+.10*(T-tb),q=eo(cl((T-tb)/.3)),X=540+(FT[0]-330)*k,Yy=1120+(FT[1]-745)*k;const P=fig('bad',X,Yy,k,.88+.12*Math.sin(T*10));sfx('whoosh_fast',tb,.35);sfx('es_impact',tb+.04,.45);const b=P(...LB);curve(SP_BAD.slice(0,6).map(z=>P(...z)),eo(cl((T-tb-.12)/.5)),R,26);ring2(b[0],b[1],225,R,tb+.06,18);topdark(430,560);head2([['LOWER BACK',R]],null,tb+.02,{y0:250,s0:190})});
S(tc,t2,()=>{const k=1.75,X=540+(FT[0]-330)*k,Yy=1040+(FT[1]-1130)*k,P=fig('bad',X,Yy,k);sfx('whoosh_fast',tc,.3);const a=P(300,1060);ring2(a[0]+6,a[1],200,G,tc+.06,16);topdark(430,560);head2([['NOT YOUR',W]],[['LEGS?',G]],tc+.02,{y0:170,y1:350,s1:190})})}

// 2 TOUCH THE FLOOR?
{const a=A(2,'touch')-.10,f=A(2,'floor')-.06;
S(t2,t3,()=>{const k=.98,X=440,Y0=1690,n=st([[t2,0],[a,1]],'click_soft');floor(Y0,k);const P=fig(n?'bad':'stand_db',X,Y0,k);sfx('whoosh_soft',t2,.3);
 if(!n)head2([['I HAD TO...',W]],null,t2+.05,{y0:190,s0:130});else{const d=P(640,1290);bubble(560,440,860,280,[['TOUCH THE ',DK],['FLOOR',R]],118,P(735,800),a+.04);if(T>f){const q=pr(f,.25,back);sfx('es_error',f,.25);c.save();c.translate(985,250);c.rotate(.14);c.scale(q,q);text(0,0,300,'A',[['?',R]],{stroke:26});c.restore()}
  arrow(d[0]+150,d[1]-330,Y0-14,Y,a+.12,null,{lw:38});line([d[0]+20,Y0+6],[d[0]+290,Y0+6],Y,12,[26,18])}})}

// 3 STOP OVERREACHING -> red to green wipe
{const w=A(3,'try')-.10;
S(t3,t4,()=>{const k=.98,X=440,Y0=1690,q=eio(cl((T-w)/.42)),x=-60+1200*q;
 const side=(n,col,m)=>{c.fillStyle='#000';c.fillRect(0,0,1080,1920);const g=c.createRadialGradient(540,1100,100,540,1100,900);g.addColorStop(0,col+'40');g.addColorStop(1,col+'00');c.fillStyle=g;c.fillRect(0,0,1080,1920);floor(Y0,k);return fig(n,X,Y0,k,m)};
 c.save();if(q<1)c.filter='saturate(.35)';const sh=T<t3+.25?8*Math.sin(T*90)*(1-(T-t3)/.25):0;c.translate(sh,0);const P=side('bad',R,0);c.restore();sfx('es_impact',t3,.5);
 if(q<1)curve(SP_BAD.map(z=>P(...z)),1,R,15);if(T<w){head2([['STOP',R]],[['OVERREACHING',W]],t3,{y0:160,y1:340,s0:190,s1:150});const u=P(500,1060);cross(u[0],u[1],520,620,A(3,'exercise')-.12,null,34,'slap')}
 if(q>0){c.save();c.beginPath();c.rect(0,0,Math.max(0,x),1920);c.clip();const Q=side('hinge',G,0);curve(SP_OK.map(z=>Q(...z)),eo(cl((T-w-.35)/.5)),G,15);c.restore();c.fillStyle='#fff';c.shadowColor=G;c.shadowBlur=40;if(x<1080)c.fillRect(x-7,0,14,1920);c.shadowBlur=0;sfx('whoosh_swipe',w,.45);if(T>w+.25)head2([['TRY THIS',W]],[['INSTEAD',G]],w+.25,{t1:A(3,'instead')-.10});if(T>A(3,'instead')+.05)tick(900,1500,80,A(3,'instead')+.05)}})}

// 4 SLIGHT KNEE BEND
{const z=A(4,'knees')-.12;
S(t4,z,()=>{const k=.98,X=440,Y0=1690;floor(Y0,k);const P=fig('stand_db',X,Y0,k),a=P(318,1120);ring2(a[0],a[1],120,CY,t4+.06,13);sfx('whoosh_soft',t4,.3);head2([['START',W]],[['TALL',CY]],t4+.02)});
S(z,t5,()=>{const s=A(4,'slightly')-.10,n=st([[z,0],[s,1]],'click_soft'),k=1.95,X=540+(FT[0]-330)*k,Yy=1130+(FT[1]-1170)*k,P=fig(n?'hinge':'stand_db',X,Yy,k);sfx('whoosh_fast',z,.3);
 const h=n?[262,900]:[318,900],kn=n?[335,1150]:[330,1150],an=[352,1420];line(P(...kn),P(...h),CY,13);line(P(...kn),P(...an),CY,13);for(const q of[h,kn,an])jt(P(...q),q==kn?Y:CY,20);
 if(n){const a=P(...kn);arc(a[0],a[1],300,300,-.75,.55,Y,eo(cl((T-s)/.4)),16)}topdark(430,560);head2([['SLIGHT',W]],[['KNEE BEND',Y]],z+.02,{t1:s})})}

// 5 THE CAR DOOR: he closes it with his hips, hands full of dumbbells. Then the same hinge is the exercise
{const hp=A(5,'hips')-.10,b1=A(5,'back')-.08,up=A(5,'like')-.15,sh=A(5,'car')-.02,hit=sh+.24,tr=A(5,'with')+.08,K={X:648,Y:1668,k:.86};
S(t5,t6,()=>{const n=st([[t5,0],[b1,1],[up,0],[sh,1],[tr+.75,0],[tr+1.15,1]],'click_soft'),q=eo(cl((T-t5)/.40)),out=eio(cl((T-tr)/.55));
 const th=T<b1?56:T<up?56-8*eo(cl((T-b1)/.14)):T<sh?48+8*eio(cl((T-up)/.5)):T<hit?56*(1-Math.pow(cl((T-sh)/(hit-sh)),1.7)):0;
 const s=T>hit&&T<hit+.35?Math.exp(-(T-hit)*11)*Math.sin((T-hit)*70)*15:0;floor(K.Y,K.k,{h1:130});let e=null;
 if(out<1){c.save();c.translate(-1500*(1-q)-1700*out-s,0);e=car(905,1632,1.62,th);c.restore()}sfx('whoosh_fast',t5,.4);sfx('es_squeak',t5+.30,.12);sfx('es_squeak',b1,.16);sfx('car_door',hit-.02,1);if(out>0)sfx('whoosh_swipe',tr,.35);
 const P=fig(n?'hinge':'stand_db',K.X,K.Y,K.k);const hip=P(n?158:220,820);
 if(T>hp&&T<hit)larrow(hip[0]-18,hip[0]-(n?190:250),hip[1],Y,hp);
 if(T>=hit&&T<tr+.1){const o=[150,1120],qq=cl((T-hit)/.3);al(1-qq*.7,()=>{for(let i=0;i<9;i++){const a=-2.5+i*.62,r0=150+120*eo(qq),r1=r0+110*(1-qq)+20;line([o[0]+60+r0*Math.cos(a),o[1]+r0*Math.sin(a)],[o[0]+60+r1*Math.cos(a),o[1]+r1*Math.sin(a)],Y,14)}});const z=pr(hit,.2,back);c.save();c.translate(250,760);c.rotate(-.12);c.scale(z,z);text(0,0,170,'A',[['SLAM!',Y]],{stroke:24});c.restore()}
 if(T>tr+.5){const h2=P(n?158:220,820);larrow(h2[0]-18,h2[0]-210,h2[1],Y,tr+.5)}
 topdark(330,470);head2([['HIPS',W]],[['BACK!',Y]],hp,{t1:b1,y0:140,y1:318,s0:160,s1:190});
 if(T<hp)pop(540,200,150,[['PUSH...',W]],t5+.05)})}

// 6 WEIGHTS CLOSE
{const g=A(6,'close')-.10,w=A(6,'weights')-.12;
S(t6,t7,()=>{const n=st([[t6,0],[w+.02,1],[g-.02,0],[g+.55,1]],'click_soft'),k=1.55,X=540+(FT[0]-430)*k,Yy=1120+(FT[1]-1130)*k,P=fig(n?'hinge':'stand_db',X,Yy,k);sfx('whoosh_fast',t6,.3);
 const far=T<g;if(far){curve([[420,760],[560,900],[650,1060],[668,1220],[620,1400]].map(q=>P(...q)),eo(cl((T-t6-.15)/.5)),R,14,{dash:[30,26],head:1});const x=P(690,830);if(T>w+.15){const q=pr(w+.15,.2,back);sfx('es_error',w+.15,.22);c.save();c.translate(...x);c.scale(q,q);c.strokeStyle=R;c.lineWidth=26;c.lineCap='round';for(const d of[-1,1]){c.beginPath();c.moveTo(-44,-44*d);c.lineTo(44,44*d);c.stroke()}c.restore()}}
 else{curve([[418,760],[418,900],[418,1100],[418,1330]].map(q=>P(...q)),eo(cl((T-g)/.4)),G,20,{head:1});if(T>A(6,'legs')+.05)tick(900,1380,80,A(6,'legs')+.05)}
 topdark(430,560);head2([['KEEP WEIGHTS',W]],[['CLOSE',G]],t6+.02,{s0:140,s1:190,t1:g})})}

// 7 RANGE: stretch first, then the neutral back
{const s=A(7,'stretch')-.14,z=A(7,'thighs')-.55,w=A(7,'without')-.12;
S(t7,z,()=>{const n=st([[t7,0],[A(7,'until')-.05,1]],'click_soft'),k=.90,X=450,Y0=1710;floor(Y0,k);const m=pr(s,.3)*(.8+.2*Math.sin(T*8)),P=fig(n?'hinge':'stand_db',X,Y0,k,m);sfx('whoosh_soft',t7,.3);if(!n){const d=P(600,930);arrow(d[0]+90,d[1]-60,d[1]+190,Y,t7+.05,null,{lw:30})}if(T>s){const h=P(...HAM);ring2(h[0],h[1],125,Y,s+.05,13)}
 if(T<s)head2([['LOWER',W]],[['SLOWLY',CY]],t7+.02);else head2([['FEEL THE',W]],[['STRETCH',Y]],s)});
S(z,w,()=>{const k=1.9+.08*(T-z),X=540+(FT[0]-300)*k,Yy=1150+(FT[1]-1030)*k,P=fig('hinge',X,Yy,k,.85+.15*Math.sin(T*8));sfx('whoosh_fast',z,.3);const h=P(...HAM);arrow(h[0]-190,h[1]-150,h[1]-330,Y,z+.15,null,{lw:24});arrow(h[0]-190,h[1]+30,h[1]+210,Y,z+.15,null,{lw:24});topdark(430,560);head2([['FEEL THE',W]],[['STRETCH',Y]],z-1);label(540,1640,74,[['BACK OF THE THIGHS',W]],Y,z+.12)});
S(w,t8,()=>{const k=1.22,X=470,Yy=1790,P=fig('hinge',X,Yy,k,.45);sfx('whoosh_fast',w,.3);curve(SP_OK.map(q=>P(...q)),eo(cl((T-w-.1)/.5)),G,20,{});if(T>A(7,'back',2)+.02)tick(160,1180,84,A(7,'back',2)+.02);topdark(330,470);head2([['BACK STAYS',W]],[['NEUTRAL',G]],w+.02,{t1:A(7,'rounding')-.08})})}

// 8 THAT'S BETTER
S(t8,t9,()=>{const d=.62,n=st([[t8,0],[t8+.5,1],[t8+1.12,0],[t8+1.62,1]],'click_soft'),k=.90,X=450,Y0=1710;floor(Y0,k);const P=fig(n?'hinge':'stand_db',X,Y0,k,n?.9:0);sfx('whoosh_soft',t8,.3);if(n)ring2(P(...HAM)[0],P(...HAM)[1],125,G,t8+.5,13);const b=A(8,'legs')-.15;
 if(T<b)bubble(n?330:790,n?470:330,n?520:460,220,[['WOW!',DK]],140,n?P(690,520):P(480,290),t8+.03);else{head2([["THAT'S",W]],[['BETTER!',G]],b);sfx('es_chime',b+.1,.35);tick(900,1480,88,b+.2)}});

// 9 SIDE BY SIDE
S(t9,t10,()=>{const q=eio(cl((T-t9)/.45)),xs=1080-540*q,Y0=1420,k=.74;const half=(x0,x1,n,col,pts,a)=>{if(x1-x0<4)return;c.save();c.beginPath();c.rect(x0,0,x1-x0,1920);c.clip();c.fillStyle='#000';c.fillRect(x0,0,x1-x0,1920);const g=c.createLinearGradient(0,420,0,1700);g.addColorStop(0,col+'00');g.addColorStop(.6,col+'38');g.addColorStop(1,col+'00');c.fillStyle=g;c.fillRect(x0,420,x1-x0,1280);floor(Y0,k,{x0,x1});const P=fig(n,a,Y0,k,.9);curve(pts.map(z=>P(...z)),eo(cl((T-t9-.35)/.5)),col,13);c.restore()};
 half(0,xs,'bad',R,SP_BAD,lp(440,232,q));half(xs,1080,'hinge',G,SP_OK,lp(980,778,q));c.fillStyle='#fff';c.fillRect(xs-4,420,8,1280);sfx('whoosh_swipe',t9,.4);
 head2([['BETTER',W]],[['CONTROL',G]],A(9,'better')-.10,{out:A(9,'better',2)-.14,t1:A(9,'control')-.10});if(T>A(9,'better',2)-.12)head2([['BETTER',W]],[['TECHNIQUE',G]],A(9,'better',2)-.10,{t1:A(9,'technique')-.10});
 const lb=(x,col,a,b,t0)=>{if(T<t0)return;sfx('pop_soft',t0,.4);al(pr(t0,.18),()=>{text(x,1580,78,'A',[[a,W]]);text(x,1676,78,'A',[[b,col]])})};lb(270,R,'EXCESSIVE','REACH',t9+.45);lb(810,G,'CONTROLLED','HIP HINGE',t9+.75)});

// 10 BACK OR LEGS?
S(t10,99,()=>{const k=.80,i=IM.back2,X=540-480*k,Yy=440,P=(u,v)=>[X+u*k,Yy+v*k],b=A(10,'back')-.10,l=A(10,'legs')-.10;c.drawImage(i,X,Yy,i.width*k,i.height*k);sfx('whoosh_soft',t10,.3);
 const pu=(x,y,w,h,col,a)=>al(a,()=>{c.globalCompositeOperation='lighter';c.translate(x,y);c.scale(w,h);const g=c.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill()});const B=P(480,530),L1=P(372,980),L2=P(588,980);
 pu(...B,170,190,'rgba(255,40,40,.5)',.5+.4*Math.sin(T*6)+(T>b?.1:0));for(const q of[L1,L2])pu(...q,110,150,'rgba(40,220,80,.45)',.5-.4*Math.sin(T*6));
 if(T<A(10,'comment')-.1)head2([['WHERE DO YOU',W]],[['FEEL IT?',Y]],t10+.02,{s0:130,s1:160,t1:A(10,'feel')-.1});else head2([['BACK ',R],['OR ',W],['LEGS?',G]],null,A(10,'comment')-.08,{y0:230,s0:168});
 const tg=(x,y,tx,col,t0,to)=>{if(T<t0)return;sfx('pop',t0,.5);const q=pr(t0,.22,back);line([x,y],to,col,7);c.save();c.translate(x,y);c.scale(q,q);rr(-135,-70,270,140,34);c.fillStyle=col;c.fill();text(0,4,96,'A',[[tx,'#fff']]);c.restore()};tg(165,1330,'BACK',R,b,[B[0]-70,B[1]+20]);tg(915,1330,'LEGS',G,l,[L2[0]+40,L2[1]])});

function render(t){T=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,1080,1920);for(const s of SC)if(T>=s.a&&T<s.b){c.save();s.fn();c.restore()}}

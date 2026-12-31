// typography, labels, light and transitions over the rendered 3D frames. Everything is a pure function of the film second T.
const FPS=30,DUR=62.5,SH=[['A',0,169],['B',5.625,245],['C',13.75,189],['D',20,151],['E',25,301],['F',35,226],['G',42.5,413],['H',56.25,189]];
const RED='#a3141f',BUR='#4a0a11',GOLD='#b88a4a',INK='#2a1a1a';let c,T=0;const IM={};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),4),ei=x=>Math.pow(cl(x),3),lp=(a,b,q)=>a+(b-a)*q;
const load=s=>IM[s]?Promise.resolve(IM[s]):new Promise(r=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>r(null);i.src=s});
const font=(s,f,w='')=>c.font=`${w?w+' ':''}${s}px ${f}`;
/** a line that rises letter by letter out of an invisible edge, breathes with slow tracking and leaves softly */
function line(txt,x,y,s,t0,t1,o={}){const a=T-t0,b=t1-T;if(a<0||b<0)return;const f=o.f||'Mar',tr=(o.tr??.04)*s,al=cl(b/(o.out??.35));c.save();font(s,f,o.w);const g=[...txt];c.letterSpacing='0px';const w=g.map(q=>c.measureText(q).width);const spread=tr*(1+.10*sm(a/3));const W=w.reduce((p,q)=>p+q,0)+spread*(g.length-1);let X=o.al=='l'?x:x-W/2;
 c.textBaseline='alphabetic';if(o.sh){c.shadowColor=o.sh;c.shadowBlur=o.sb??34;c.shadowOffsetY=2}
 g.forEach((q,i)=>{const e=eo((a-i*(o.st??.022))/(o.d??.75));if(e>0){c.save();c.globalAlpha=al*cl(e*1.6);const dy=(1-e)*s*.42;if(1-e>.02)c.filter=`blur(${((1-e)*9).toFixed(1)}px)`;c.fillStyle=o.c||'#fff';c.fillText(q,X,y+dy);c.restore()}X+=w[i]+spread});c.restore();return W}
const rule=(x,y,w,t0,t1,col=GOLD)=>{const e=eo((T-t0)/.9),b=cl((t1-T)/.35);if(e<=0||b<=0)return;c.globalAlpha=b;c.fillStyle=col;c.fillRect(x-w/2*e,y,w*e,2.5);c.globalAlpha=1};
const grad=(y0,y1,c0,c1,a=1)=>{const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,c0);g.addColorStop(1,c1);c.globalAlpha=cl(a);c.fillStyle=g;c.fillRect(0,Math.min(y0,y1),1080,Math.abs(y1-y0));c.globalAlpha=1};
const wash=(col,a)=>{if(a<=0)return;c.globalAlpha=cl(a);c.fillStyle=col;c.fillRect(0,0,1080,1920);c.globalAlpha=1};
const pulse=(t,at,up,dn)=>T<at?ei((T-at+up)/up):1-sm((T-at)/dn);        // 0..1..0 around a cut
/** warm light leak that sweeps across a cut */
function leak(at,col='255,214,170',s=1){const a=(T-at+.45)/1.1;if(a<=0||a>=1)return;const x=lp(-500,1600,a),g=c.createRadialGradient(x,760,20,x,760,1050);g.addColorStop(0,`rgba(${col},${.75*s*Math.sin(a*Math.PI)})`);g.addColorStop(1,`rgba(${col},0)`);c.save();c.globalCompositeOperation='screen';c.fillStyle=g;c.fillRect(0,0,1080,1920);c.restore()}
async function render(t){T=t;const f=Math.round(t*FPS);let k=SH.length-1;while(k>0&&t<SH[k][1]-1e-6)k--;const [n,s,N]=SH[k],i=Math.min(N-1,Math.max(0,f-Math.round(s*FPS)));
 const im=await load(`../render/${n}/${n}_${String(i).padStart(4,'0')}.jpg`);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';c.globalCompositeOperation='source-over';c.fillStyle='#fff';c.fillRect(0,0,1080,1920);if(im)c.drawImage(im,0,0,1080,1920);
 const W3='rgba(40,8,10,.45)';
 if(n=='F'&&t>39.6){ // photographs step back so that the red letters read from far away
  const q=sm((t-39.7)/1.2)*.62,d=c.getImageData(0,0,1080,1920),p=d.data;for(let j=0;j<p.length;j+=4){const r=p[j],g=p[j+1],b=p[j+2],m=cl((r-Math.max(g,b)*1.55-8)/60),k2=q*(1-m),l=250;p[j]=r+(l-r)*k2;p[j+1]=g+(l-3-g)*k2;p[j+2]=b+(l-7-b)*k2;if(m>.3){p[j]=lp(r,168,q*.6);p[j+1]=lp(g,18,q*.7);p[j+2]=lp(b,30,q*.7)}}c.putImageData(d,0,0)}
 // A ------------------------------------------------ 
 if(n=='A'){grad(0,760,'rgba(60,110,165,.42)','rgba(60,110,165,0)',sm((t-.9)/.6)*cl((5-t)/.5));line('A YEAR OF',540,330,62,1.0,4.75,{tr:.22,sh:W3});line('EXTRAORDINARY',540,452,112,1.25,4.75,{tr:.03,sh:W3});line('JOURNEYS',540,574,112,1.55,4.75,{tr:.10,sh:W3});wash('#fff',ei((t-5.0)/.62))}
 // B
 if(n=='B'){wash('#fff',1-sm((t-5.625)/.55));line('ACROSS',540,300,70,7.35,9.15,{c:BUR,tr:.26});line('BORDERS',540,424,132,7.6,9.15,{c:RED,tr:.05});line('BEYOND',540,300,70,9.2,11.15,{c:BUR,tr:.26});line('EXPECTATIONS',540,420,112,9.45,11.15,{c:RED,tr:.03});line('EXTRAORDINARY',540,300,82,11.3,13.6,{c:BUR,tr:.08});line('EXPERIENCES',540,420,118,11.9,13.6,{c:RED,tr:.04});
  line('THE WORLD',540,300,70,5.95,7.25,{c:BUR,tr:.26});line('WE CONNECTED',540,414,104,6.15,7.25,{c:RED,tr:.03});
  const t0={DELHI:0,GOA:44,TASHKENT:57,SINGAPORE:70,GUANGZHOU:83,SHANGHAI:96,OSAKA:109,FRANKFURT:122};for(const q in CITY){const[x,y,z]=CITY[q][i];const a=sm((i-t0[q]-(q=='DELHI'?6:0))/10)*(q=='SINGAPORE'?cl((116-i)/8):1)*sm((z-.12)/.18)*cl((13.4-t)/.4);if(a<=.01||x<.02||x>.98)continue;const D=q=='DELHI',s=D?30:25;c.save();c.globalAlpha=a;font(s,'Jo','500');c.letterSpacing='3px';const w=c.measureText(q).width,X=x*1080,Y=y*1920-(D?40:26),rgt=X+w+30<1060;c.fillStyle='rgba(255,255,255,.88)';c.beginPath();c.roundRect(rgt?X+4:X-w-22,Y-s*.92,w+18,s*1.35,3);c.fill();c.fillStyle=D?RED:INK;c.fillText(q,rgt?X+13:X-w-13,Y);c.restore()}}
 // C
 if(n=='C'){wash('#fff',1-sm((t-13.75)/.4));line('CONNECTING',540,276,64,14.35,18.0,{c:BUR,tr:.24});line('INDIAN BUSINESSES',540,384,84,14.8,18.0,{c:RED,tr:.02});line('WITH GLOBAL OPPORTUNITIES',540,462,38,16.1,18.0,{c:BUR,tr:.14,f:'Jo',w:'500'});line('EXPLORING',540,276,64,18.3,19.85,{c:BUR,tr:.24});line('NEW MARKETS',540,396,108,18.6,19.85,{c:RED,tr:.04})}
 // D
 if(n=='D'){leak(20,'255,250,240');const e=23.25;line('CHINAPLAS 2026',540,300,62,20.35,e,{c:BUR,tr:.16});line('INDIAN DELEGATES',540,418,88,20.75,e,{c:RED,tr:.03});rule(540,470,300,21.1,e);line('CHINAPLAS 2026',540,250,50,23.45,24.9,{c:BUR,tr:.20});line('DISTINCTION OF THE YEAR',540,470,54,23.9,24.9,{c:RED,tr:.10})}
 // E
 if(n=='E'){wash('#ffe2c2',pulse(t,25,.01,.5)*.9);leak(25.2,'255,196,130');grad(1250,1920,'rgba(50,10,8,0)','rgba(50,10,8,.62)',sm((t-25.3)/.6));const o={sh:'rgba(30,4,4,.7)'};line('MORE THAN BUSINESS',540,1560,78,25.6,28.55,{...o,tr:.05});line('MEMORIES THAT STAY FOREVER',540,1640,42,26.5,28.55,{...o,tr:.12,f:'Jo',w:'500',c:'#ffe7cf'});
  line('YOUR TRUST',540,1580,104,31.35,32.75,{...o,tr:.05});line('YOUR AMBITION',540,1580,100,32.8,34.0,{...o,tr:.04});line('OUR COMMITMENT',540,1580,92,34.05,35.0,{...o,tr:.04,d:.5});line('BEHIND EVERY SUCCESSFUL JOURNEY',540,1580,44,28.95,31.25,{...o,tr:.10,f:'Jo',w:'500'});wash('#fff',ei((t-34.72)/.28))}
 // F
 if(n=='F'){wash('#fff',1-sm((t-35)/.45));const a=sm((t-35.5)/.5)*cl((41-t)/.5);grad(1180,1920,'rgba(255,255,255,0)','rgba(255,255,255,.97)',a);const L=[['OUR CLIENTS',35.75,37.0],['OUR TRAVELLERS',37.05,38.25],['OUR PARTNERS',38.3,39.45],['OUR INCREDIBLE TEAM',39.5,40.85]];line('TO',540,1560,48,35.6,40.85,{c:BUR,tr:.3});L.forEach(([s,p,q])=>line(s,540,1690,s.length>16?78:100,p,q,{c:RED,tr:.03,d:.55,out:.18}));wash('#7d0d17',ei((t-42.12)/.38))}
 // G
 if(n=='G'){wash('#7d0d17',1-sm((t-42.5)/.5));grad(0,700,'rgba(40,60,100,.40)','rgba(40,60,100,0)',sm((t-43)/.6));const o={sh:'rgba(60,20,10,.55)'};line('NOW, A NEW CHAPTER',540,330,70,43.2,45.35,{...o,tr:.08});line('BEGINS',540,452,118,44.2,45.35,{...o,tr:.12});
  line('NEW',540,310,64,45.7,47.2,{...o,tr:.3});line('DESTINATIONS',540,432,118,45.9,47.2,{...o,tr:.03});line('NEW',540,310,64,47.3,48.85,{...o,tr:.3});line('MARKETS',540,436,138,47.5,48.85,{...o,tr:.06});line('NEW',540,310,64,49.0,51.6,{...o,tr:.3});line('POSSIBILITIES',540,432,116,49.5,51.6,{...o,tr:.03});
  line("TOGETHER, LET'S MAKE",540,372,72,51.95,55.7,{...o,tr:.12});line('EXTRAORDINARY',540,1600,108,54.1,55.75,{...o,tr:.04,sh:'rgba(40,0,4,.75)'});leak(49.4,'255,205,150',.8);wash('#fffaf2',ei((t-55.55)/.7))}
 // H
 if(n=='H'){wash('#fffdf9',1-sm((t-56.25)/.7));grad(0,1150,'rgba(255,255,255,.80)','rgba(255,255,255,.35)');const a=sm((t-56.55)/.8),L=300;c.save();c.globalAlpha=a;c.imageSmoothingQuality='high';c.drawImage(IM.logo,540-L/2,232+(1-a)*18,L,L);c.restore();
  line('HAPPY NEW YEAR',540,700,92,57.5,99,{c:BUR,tr:.07});line('2027',540,930,236,58.0,99,{c:RED,f:'Bod',tr:.02,st:.09,d:1});rule(540,985,360,58.6,99);line('ROLLING OUT THE RED CARPET',540,1062,44,58.9,99,{c:BUR,tr:.09,f:'Jo',w:'500'});line('TO NEW POSSIBILITIES',540,1124,44,59.15,99,{c:BUR,tr:.09,f:'Jo',w:'500'});
  const b=sm((t-59.6)/.8);c.save();c.globalAlpha=b;c.drawImage(IM.rct,540-187.5,1520+(1-b)*16,375,130.5);c.restore();line('www.rctrips.com',540,1744,54,59.9,99,{tr:.05,f:'Jo',w:'500',sh:'rgba(50,0,4,.6)'})}
 // finishing: very soft vignette in the bright scenes, fine and constant
 const v=c.createRadialGradient(540,960,700,540,960,1250);v.addColorStop(0,'rgba(60,20,16,0)');v.addColorStop(1,'rgba(60,20,16,.16)');c.fillStyle=v;c.fillRect(0,0,1080,1920)}
async function init(){await Promise.all(['50px Mar','50px Bod','500 50px Jo','300 50px Jo'].map(f=>document.fonts.load(f)));c=document.getElementById('k').getContext('2d',{willReadFrequently:true});c.imageSmoothingQuality='high';IM.logo=await load('../brand/red-carpet-logo.png');IM.rct=await load('../brand/rctrips-logo.png')}
async function shot(t,q=.95){await render(t);const b=await new Promise(r=>c.canvas.toBlob(r,'image/jpeg',q)),u=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}

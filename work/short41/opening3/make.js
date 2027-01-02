// node make.js : the two static keyframes of "The Interrupted Rest"
const {chromium}=require('playwright'),fs=require('fs');const H=`<style>@font-face{font-family:Anton;src:url(../../fonts/anton.woff2)}body{margin:0}</style><canvas id=k width=1080 height=1920></canvas><script>
const c=k.getContext('2d'),W='#fff',Y='#FFC629';const im=n=>new Promise((s,j)=>{const i=new Image;i.onload=()=>s(i);i.onerror=j;i.src=n+'.png'});
const T=(y,s,t,f)=>{c.font=s+'px Anton';c.fillStyle=f;c.fillText(t,70,y)};
const P=i=>{c.fillStyle='#000';c.fillRect(0,0,1080,1920);c.drawImage(i,65,24,950,1689)}; // whole scene a little smaller and higher: hands and dumbbells stay above the app's title area
const D={async keyframe_1(){P(await im('sit'));T(205,142,'RUSHING',W);T(367,142,'YOUR REST?',Y)},async keyframe_2(){P(await im('reach'));T(205,142,'30',Y);T(367,142,'SECONDS?',W);}};
const go=async n=>{await document.fonts.load('50px Anton');await D[n]();return k.toDataURL('image/png')}</script>`;
(async()=>{fs.writeFileSync(__dirname+'/p.html',H);const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+__dirname+'/p.html');for(const n of['keyframe_1','keyframe_2'])fs.writeFileSync(__dirname+'/'+n+'.png',Buffer.from((await p.evaluate(n=>go(n),n)).split(',')[1],'base64'));await b.close();fs.unlinkSync(__dirname+'/p.html')})()

import React,{useEffect,useRef,useState} from 'react';import {continueRender,delayRender,staticFile} from 'remotion';
/** real 2.5D camera on a still photograph: every pixel moves by its own distance (depth map), with optional depth of field */
export type Cam={x?:number;y?:number;dolly?:number;zoom?:number;focus?:number;dof?:number;px?:number;py?:number};
const V=`attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}`;
const F=`precision highp float;varying vec2 u;uniform sampler2D I,D;uniform vec2 c,pv;uniform float dl,zm,fo,df,ga;
float d(vec2 q){return texture2D(D,clamp(q,0.,1.)).r;}
vec2 mp(vec2 q){vec2 b=pv+(q-pv)/zm;vec2 s=b;for(int i=0;i<9;i++){float e=d(s)-fo;s=.45*s+.55*(pv+(b-pv)/(1.+dl*e)-c*e);}return s;}
void main(){vec2 s=mp(u);float r=abs(d(s)-fo)*df;vec4 o=vec4(0.);if(r<.0006){o=texture2D(I,clamp(s,0.,1.));}else{float n=0.;for(int i=0;i<34;i++){float k=float(i),a=k*2.39996,m=sqrt((k+.5)/34.);vec2 q=s+vec2(cos(a),sin(a)*.5625)*m*r;o+=texture2D(I,clamp(q,0.,1.));n+=1.;}o/=n;}gl_FragColor=o;}`;
export const DepthScene:React.FC<{src:string;depth:string;cam:Cam;style?:React.CSSProperties}>=({src,depth,cam,style})=>{
 const ref=useRef<HTMLCanvasElement>(null),gl=useRef<any>(null);const [h]=useState(()=>delayRender('depth '+src,{timeoutInMilliseconds:60000}));const [ok,set]=useState(false);
 useEffect(()=>{const g=ref.current!.getContext('webgl',{preserveDrawingBuffer:true,premultipliedAlpha:true,alpha:true})!;
  const sh=(t:number,s:string)=>{const x=g.createShader(t)!;g.shaderSource(x,s);g.compileShader(x);if(!g.getShaderParameter(x,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(x)||'');return x;};
  const P=g.createProgram()!;g.attachShader(P,sh(g.VERTEX_SHADER,V));g.attachShader(P,sh(g.FRAGMENT_SHADER,F));g.linkProgram(P);g.useProgram(P);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);const l=g.getAttribLocation(P,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
  const tx=(url:string,k:number)=>new Promise<void>((res,rej)=>{const m=new Image();m.onload=()=>{g.activeTexture(g.TEXTURE0+k);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,k===0);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,m);for(const [a,b] of [[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);res();};m.onerror=rej;m.src=staticFile(url.includes('/')?url:'img/'+url);});
  Promise.all([tx(src,0),tx(depth,1)]).then(()=>{gl.current={g,P};set(true);});},[]);
 useEffect(()=>{if(!ok)return;const {g,P}=gl.current,u=(n:string)=>g.getUniformLocation(P,n);g.uniform1i(u('I'),0);g.uniform1i(u('D'),1);g.uniform2f(u('c'),cam.x??0,cam.y??0);g.uniform2f(u('pv'),cam.px??.5,cam.py??.5);g.uniform1f(u('dl'),cam.dolly??0);g.uniform1f(u('zm'),cam.zoom??1);g.uniform1f(u('fo'),cam.focus??.4);g.uniform1f(u('df'),cam.dof??0);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.drawArrays(g.TRIANGLE_STRIP,0,4);g.finish();continueRender(h);});
 return <canvas ref={ref} width={1080} height={1920} style={{position:'absolute',inset:0,width:1080,height:1920,...style}}/>;};

import React from 'react';
import {staticFile,useCurrentFrame,interpolate,Easing,continueRender,delayRender} from 'remotion';
import W from './words.json';import {FPS,VO_OFFSET,C,AD} from './config';
export type Word={t:string;p:number;g:number;a:number;b:number};export const words=(W as Word[]).map(w=>({...w,a:w.a+VO_OFFSET,b:w.b+VO_OFFSET}));
export const at=(re:RegExp,n=1)=>words.filter(w=>re.test(w.t))[n-1].a;
export const f=(s:number)=>Math.round(s*FPS);
export const ease=Easing.bezier(.22,.8,.2,1);export const io=Easing.bezier(.6,0,.25,1);
export const ip=(t:number,a:number,b:number,x:number,y:number,e=io)=>interpolate(t,[a,b],[x,y],{extrapolateLeft:'clamp',extrapolateRight:'clamp',easing:e});
export const useT=(start=0)=>useCurrentFrame()/FPS+start;                 // absolute seconds of the advertisement
const h=delayRender('fonts');Promise.all([new FontFace('Mont',`url(${staticFile('fonts/Montserrat.ttf')})`,{weight:'100 900'}).load(),new FontFace('Inter',`url(${staticFile('fonts/inter-600.woff2')})`,{weight:'600'}).load()]).then(fs=>{fs.forEach(x=>document.fonts.add(x));continueRender(h);});
/** masked reveal: the word rises out of an invisible edge with a short motion blur */
export const Reveal:React.FC<{t:number;at:number;out?:number;children:React.ReactNode;dy?:number}>=({t,at:a,out,children,dy=110})=>{
 const q=ip(t,a,a+.28,0,1,ease),o=out?ip(t,out,out+.16,0,1):0;if(t<a||o>=1)return null;
 return <div style={{overflow:'hidden',padding:'8px 14px',margin:'-8px -14px'}}><div style={{transform:`translateY(${(1-q)*dy-o*dy}%)`,filter:`blur(${(1-q)*7+o*6}px)`}}>{children}</div></div>;};
export const Subtitles:React.FC<{t:number;end?:number}>=({t,end=999})=>{
 const G:Word[][]=[];words.forEach(w=>{(G[w.g]??=[]).push(w);});                       // phrases: script/subtitles.txt
 const i=G.findIndex((g,k)=>t>=g[0].a-.05&&t<(G[k+1]?Math.min(G[k+1][0].a-.05,g[g.length-1].b+.45):end));if(i<0)return null;
 return <div style={{position:'absolute',left:90,right:90,top:1352,textAlign:'center',fontFamily:'Mont',fontWeight:800,fontSize:52,lineHeight:1.22,letterSpacing:-.4,color:'#fff',textShadow:'0 2px 5px rgba(0,10,30,.85),0 4px 22px rgba(0,10,30,.75)'}}>
  {G[i].map((w,k)=><span key={k} style={{opacity:t>=w.a-.05?1:.42,color:AD.highlight.test(w.t)&&t>=w.a-.05?C.yellow:'#fff'}}>{w.t}{' '}</span>)}</div>;};
/** quick camera move between two shots: q 0..1 */
export const punch=(t:number,cut:number,d=.16)=>{const o=ip(t,cut-d,cut,0,1,Easing.in(Easing.cubic)),i=ip(t,cut,cut+d*1.6,1,0,Easing.out(Easing.cubic));return t<cut?{s:1+.22*o,b:14*o}:{s:1+.16*i,b:12*i};};

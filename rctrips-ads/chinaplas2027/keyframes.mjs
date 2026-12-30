// node keyframes.mjs outdir K1 K2 ... : static keyframes as PNG
import {bundle} from '@remotion/bundler';import {selectComposition,renderStill} from '@remotion/renderer';
const [out,...ks]=process.argv.slice(2),o={browserExecutable:'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell',chromeMode:'headless-shell',chromiumOptions:{gl:'swangle'}},u=await bundle({entryPoint:'src/index.ts'});
await Promise.all(ks.map(async k=>renderStill({composition:await selectComposition({serveUrl:u,id:k,...o}),serveUrl:u,output:`${out}/${k}.png`,imageFormat:'png',...o})));process.exit(0);

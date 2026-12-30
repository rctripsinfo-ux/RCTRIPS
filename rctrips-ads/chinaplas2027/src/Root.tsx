import React from 'react';import {Composition,Still} from 'remotion';import {Full,R,Cover} from './Rest';
import * as KF from './Keyframes';
export const Root:React.FC=()=><><Composition id="Ad" component={Full} durationInFrames={Math.round(R.total*30)} fps={30} width={1080} height={1920}/><Still id="Cover" component={Cover} width={1080} height={1920}/>{(['K1','K2','K3','K4','K5','K6','K7'] as const).map(k=><Still key={k} id={k} component={KF[k]} width={1080} height={1920}/>)}</>;

import React from 'react';import {Composition,Still} from 'remotion';import {Ad,A} from './Ad';
import {Preview,K as PK} from './Preview';
import * as KF from './Keyframes';
export const Root:React.FC=()=><><Composition id="Preview" component={Preview} durationInFrames={Math.round(PK.end*30)} fps={30} width={1080} height={1920}/><Composition id="Ad" component={Ad} durationInFrames={Math.round(A.end*30)} fps={30} width={1080} height={1920}/>{(['KSol','KSup','KDin','KProof','KRev','KCta'] as const).map(k=><Still key={k} id={k} component={KF[k]} width={1080} height={1920}/>)}</>;

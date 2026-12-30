import React from 'react';import {Composition,Still} from 'remotion';import {Full,R,Cover} from './Rest';
export const Root:React.FC=()=><><Composition id="Ad" component={Full} durationInFrames={Math.round(R.total*30)} fps={30} width={1080} height={1920}/><Still id="Cover" component={Cover} width={1080} height={1920}/></>;

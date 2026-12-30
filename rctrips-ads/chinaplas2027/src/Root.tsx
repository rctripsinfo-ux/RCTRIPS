import React from 'react';import {Composition} from 'remotion';import {Opening,K} from './Opening';
export const Root:React.FC=()=><Composition id="Opening" component={Opening} durationInFrames={Math.round(K.end*30)} fps={30} width={1080} height={1920}/>;

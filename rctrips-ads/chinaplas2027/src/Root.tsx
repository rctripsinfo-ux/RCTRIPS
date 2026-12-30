import React from 'react';import {Composition} from 'remotion';import {Demo,CUT} from './Demo';
export const Root:React.FC=()=><Composition id="Demo" component={Demo} durationInFrames={Math.round(CUT.end*30)} fps={30} width={1080} height={1920}/>;

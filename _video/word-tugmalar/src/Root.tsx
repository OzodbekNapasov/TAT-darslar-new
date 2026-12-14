import React from 'react';
import {AbsoluteFill, Composition, Series} from 'remotion';
import {FONT, FPS} from './theme';
import {TOTAL, scenes} from './timeline';
import {Background, GlobalProgress, SceneSwitch} from './Scenes';

const Main: React.FC = () => (
  <AbsoluteFill style={{fontFamily: FONT}}>
    <Background />
    <Series>
      {scenes.map((s) => (
        <Series.Sequence key={s.key} durationInFrames={s.dur} name={s.key}>
          <SceneSwitch s={s} />
        </Series.Sequence>
      ))}
    </Series>
    <GlobalProgress />
  </AbsoluteFill>
);

export const RemotionRoot: React.FC = () => (
  <Composition id="WordTugmalar" component={Main} durationInFrames={TOTAL} fps={FPS} width={1920} height={1080} />
);

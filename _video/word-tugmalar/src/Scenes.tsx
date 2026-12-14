import React from 'react';
import {AbsoluteFill, Audio, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, CAT, FONT, R, clamp01, pulse} from './theme';
import {AUDIO_DELAY, PRESS_KEY, PRESS_MOUSE, SceneDef, TOTAL, shortcuts} from './timeline';
import {Keycap, MOUSE, MouseIcon, PRESSES, Plus} from './Keys';
import {WordWindow} from './word/Word';
import {getWordState} from './word/variants';

/* ---------- Umumiy fon ---------- */
export const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const shift = (frame * 0.4) % 60;
  return (
    <AbsoluteFill style={{background: `radial-gradient(1200px 800px at 15% 10%, #1d3f78 0%, transparent 60%), radial-gradient(1000px 700px at 90% 90%, #23336b 0%, transparent 60%), linear-gradient(160deg, ${C.bg1}, ${C.bg2})`}}>
      <AbsoluteFill
        style={{
          backgroundImage: 'radial-gradient(rgba(255,255,255,.07) 1.5px, transparent 1.5px)',
          backgroundSize: '60px 60px',
          backgroundPosition: `${shift}px ${shift}px`,
        }}
      />
    </AbsoluteFill>
  );
};

export const GlobalProgress: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <div style={{position: 'absolute', left: 0, bottom: 0, height: 6, width: '100%', background: 'rgba(255,255,255,.08)'}}>
      <div style={{height: '100%', width: `${(frame / TOTAL) * 100}%`, background: `linear-gradient(90deg, ${C.accent}, #7ee0ff)`}} />
    </div>
  );
};

const Fade: React.FC<{dur: number; children: React.ReactNode}> = ({dur, children}) => {
  const f = useCurrentFrame();
  const o = Math.min(R(f, 0, 9), 1 - R(f, dur - 9, 9));
  return <AbsoluteFill style={{opacity: o}}>{children}</AbsoluteFill>;
};

const Voice: React.FC<{k: string}> = ({k}) => (
  <Sequence from={AUDIO_DELAY} layout="none">
    <Audio src={staticFile(`audio/${k}.wav`)} />
  </Sequence>
);

const Sfx: React.FC<{at: number; src: string; volume?: number}> = ({at, src, volume = 0.5}) =>
  at < 0 ? null : (
    <Sequence from={at} layout="none" durationInFrames={30}>
      <Audio src={staticFile(`audio/${src}`)} volume={volume} />
    </Sequence>
  );

const Footer: React.FC = () => (
  <div style={{position: 'absolute', left: 64, bottom: 24, fontSize: 20, color: 'rgba(255,255,255,.55)', fontFamily: FONT}}>
    10-dars · Tibbiyotda axborot texnologiyalari · Shahrisabz tibbiyot texnikumi
  </div>
);

/* ---------- Amal sahnasi ---------- */
export const ItemScene: React.FC<{s: SceneDef}> = ({s}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const it = s.item!;
  const cat = CAT[it.cat];
  const isMouse = it.cat === 'sichqoncha';
  const press = isMouse ? PRESS_MOUSE : PRESS_KEY;
  const f = frame - press;
  const st = getWordState(it.id, f);
  const enter = spring({frame, fps, config: {damping: 200}, durationInFrames: 18});
  const ap = (d: number) => spring({frame: frame - d, fps, config: {damping: 14, stiffness: 140}});

  const presses = PRESSES[it.id] ?? [0];
  const mouse = MOUSE[it.id];
  const resultAt = 20;
  const stepOn = [1, f >= 0 ? 1 : 0, f >= resultAt ? 1 : 0];
  const cur = f >= resultAt ? 2 : f >= 0 ? 1 : 0;

  // Tugmalar
  let keysRow: React.ReactNode;
  if (!isMouse) {
    const keys = it.keys;
    keysRow = keys.map((k, i) => {
      const isMod = i < keys.length - 1;
      const down = Math.max(...presses.map((p) => (isMod ? pulse(f, p - 4, 20) : pulse(f, p, 10))));
      return (
        <React.Fragment key={k + i}>
          {i > 0 ? <Plus appear={ap(10 + i * 5)} /> : null}
          <Keycap k={k} down={down} appear={ap(8 + i * 5)} color={cat.color} />
        </React.Fragment>
      );
    });
  } else {
    keysRow = (
      <>
        {mouse.mods.map((k, i) => (
          <React.Fragment key={k}>
            <Keycap k={k} down={f >= -18 && f < 26 ? clamp01((f + 18) / 3) : 0} appear={ap(8)} color={cat.color} />
            <Plus appear={ap(12)} />
          </React.Fragment>
        ))}
        <MouseIcon f={f} clicks={mouse.clicks} wheel={mouse.wheel} color={cat.color} appear={ap(14)} />
        <div style={{marginLeft: 26, fontSize: 30, color: C.sub, fontWeight: 600, maxWidth: 260, lineHeight: 1.2, opacity: ap(18)}}>{mouse.label}</div>
      </>
    );
  }

  return (
    <AbsoluteFill style={{fontFamily: FONT, color: C.text}}>
      <Voice k={it.id} />
      {!isMouse ? presses.map((p) => <Sfx key={p} at={press + p} src="key.wav" volume={0.55} />) : null}
      {isMouse ? mouse.clicks.map((c) => <Sfx key={c} at={press + c} src="click.wav" volume={0.6} />) : null}
      <Sfx at={press + resultAt} src="ding.wav" volume={0.1} />

      {/* Yuqori qator */}
      <div style={{position: 'absolute', left: 64, top: 48, display: 'flex', alignItems: 'center', gap: 18, opacity: enter}}>
        <div style={{padding: '10px 22px', borderRadius: 40, background: cat.color + '2e', border: `2px solid ${cat.color}`, fontSize: 26, fontWeight: 700, color: '#fff'}}>
          {cat.n}-bo‘lim · {cat.name}
        </div>
      </div>
      <div style={{position: 'absolute', right: 64, top: 50, fontSize: 30, fontWeight: 700, color: C.sub, opacity: enter}}>
        <span style={{color: '#fff', fontSize: 40}}>{(s.index ?? 0) + 1}</span> / {shortcuts.length}
      </div>

      {/* Word oynasi */}
      <div style={{position: 'absolute', left: 44, top: 150, transform: `translateY(${(1 - enter) * 60}px)`, opacity: enter}}>
        <WordWindow s={st} />
      </div>

      {/* O'ng panel */}
      <div style={{position: 'absolute', left: 1182, top: 160, width: 690}}>
        <div style={{display: 'flex', alignItems: 'center', minHeight: 210}}>{keysRow}</div>
        <div style={{marginTop: 26, fontSize: 52, fontWeight: 800, lineHeight: 1.12, opacity: ap(16), transform: `translateX(${(1 - ap(16)) * 40}px)`}}>{it.title}</div>
        <div style={{marginTop: 16, fontSize: 29, lineHeight: 1.4, color: C.sub, opacity: ap(22)}}>{it.desc}</div>
        <div style={{marginTop: 22, display: 'flex', gap: 12, alignItems: 'baseline', opacity: ap(28)}}>
          <span style={{flexShrink: 0, padding: '4px 14px', borderRadius: 8, background: 'rgba(255,255,255,.1)', fontSize: 22, fontWeight: 700, color: cat.color}}>Qachon?</span>
          <span style={{fontSize: 25, color: '#e8eefb', lineHeight: 1.35}}>{it.when}</span>
        </div>
        {/* 3 qadam */}
        <div style={{marginTop: 30, display: 'flex', flexDirection: 'column', gap: 12, opacity: ap(32)}}>
          {it.steps.map((t, i) => {
            const active = i === cur;
            const done = stepOn[i] === 1 && i < cur;
            return (
              <div
                key={i}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: 16,
                  padding: '12px 18px',
                  borderRadius: 14,
                  background: active ? cat.color + '30' : 'rgba(255,255,255,.05)',
                  border: `2px solid ${active ? cat.color : 'rgba(255,255,255,.08)'}`,
                  opacity: stepOn[i] ? 1 : 0.45,
                  transform: `scale(${active ? 1.02 : 1})`,
                  transformOrigin: '0 50%',
                }}
              >
                <div style={{width: 40, height: 40, flexShrink: 0, borderRadius: 20, background: done || (active && i === 2) ? C.ok : active ? cat.color : 'rgba(255,255,255,.15)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 800, fontSize: 21}}>
                  {done || (active && i === 2) ? '✓' : i + 1}
                </div>
                <div style={{fontSize: 23, lineHeight: 1.3, color: '#fff'}}>{t}</div>
              </div>
            );
          })}
        </div>
      </div>
      <Footer />
    </AbsoluteFill>
  );
};

/* ---------- Bo'lim sahnasi ---------- */
export const SectionScene: React.FC<{s: SceneDef}> = ({s}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const cat = CAT[s.cat!];
  const items = shortcuts.filter((x) => x.cat === s.cat);
  const a = spring({frame, fps, config: {damping: 13}});
  return (
    <AbsoluteFill style={{fontFamily: FONT, color: '#fff', alignItems: 'center', justifyContent: 'center'}}>
      <Voice k={s.key} />
      <div style={{width: 230, height: 230, borderRadius: 115, background: cat.color, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 140, fontWeight: 900, transform: `scale(${a})`, boxShadow: `0 0 120px ${cat.color}88`}}>{cat.n}</div>
      <div style={{marginTop: 40, fontSize: 30, letterSpacing: 6, color: C.sub, fontWeight: 600, opacity: R(frame, 6, 10)}}>{cat.n}-BO‘LIM</div>
      <div style={{marginTop: 8, fontSize: 82, fontWeight: 800, opacity: R(frame, 8, 12), transform: `translateY(${(1 - R(frame, 8, 12)) * 30}px)`}}>{cat.name}</div>
      <div style={{marginTop: 34, display: 'flex', flexWrap: 'wrap', gap: 14, justifyContent: 'center', maxWidth: 1500}}>
        {items.map((x, i) => (
          <div key={x.id} style={{padding: '10px 20px', borderRadius: 12, background: 'rgba(255,255,255,.08)', border: `2px solid ${cat.color}88`, fontSize: 28, fontWeight: 700, opacity: R(frame, 16 + i * 2, 8), transform: `translateY(${(1 - R(frame, 16 + i * 2, 8)) * 20}px)`}}>
            {x.keys.join(' + ')}
          </div>
        ))}
      </div>
      <div style={{marginTop: 30, fontSize: 28, color: C.sub, opacity: R(frame, 20, 10)}}>{cat.count} ta amal</div>
    </AbsoluteFill>
  );
};

/* ---------- Kirish ---------- */
const FLOAT = [
  {k: 'Ctrl', x: 170, y: 170, r: -10},
  {k: 'S', x: 1640, y: 150, r: 8},
  {k: 'Z', x: 1700, y: 760, r: -6},
  {k: 'B', x: 230, y: 760, r: 12},
  {k: 'F12', x: 1450, y: 900, r: -4},
  {k: 'C', x: 470, y: 920, r: 6},
  {k: 'V', x: 1380, y: 280, r: -12},
];

export const IntroScene: React.FC<{s: SceneDef}> = ({s}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = spring({frame, fps, config: {damping: 14}});
  return (
    <AbsoluteFill style={{fontFamily: FONT, color: '#fff', alignItems: 'center', justifyContent: 'center'}}>
      <Voice k="intro" />
      {FLOAT.map((x, i) => {
        const ap = spring({frame: frame - 6 - i * 4, fps, config: {damping: 12}});
        const bob = Math.sin((frame + i * 20) / 22) * 12;
        const down = Math.floor((frame + i * 37) / 70) % 3 === 0 && ((frame + i * 37) % 70) < 10 ? 1 : 0;
        return (
          <div key={x.k} style={{position: 'absolute', left: x.x, top: x.y + bob, transform: `rotate(${x.r}deg)`, opacity: 0.85}}>
            <Keycap k={x.k} down={down} appear={ap} color={C.accent} scale={0.85} />
          </div>
        );
      })}
      <div style={{padding: '10px 26px', borderRadius: 40, border: `2px solid ${C.accent}`, background: 'rgba(91,147,255,.15)', fontSize: 28, fontWeight: 700, letterSpacing: 2, opacity: R(frame, 4, 10)}}>10-DARS · TAT</div>
      <div style={{marginTop: 28, fontSize: 118, fontWeight: 900, letterSpacing: -2, transform: `scale(${0.8 + 0.2 * a})`, opacity: a, textShadow: '0 10px 40px rgba(0,0,0,.4)'}}>
        Microsoft <span style={{color: '#7fb0ff'}}>Word</span>
      </div>
      <div style={{fontSize: 56, fontWeight: 700, marginTop: 6, opacity: R(frame, 12, 12), transform: `translateY(${(1 - R(frame, 12, 12)) * 30}px)`}}>Tezkor klavishlar va sichqoncha amallari</div>
      <div style={{display: 'flex', gap: 18, marginTop: 44}}>
        {['33 ta amal', '4 bo‘lim', 'Rus tilidagi Word oynasida'].map((t, i) => (
          <div key={t} style={{padding: '12px 26px', borderRadius: 14, background: 'rgba(255,255,255,.09)', fontSize: 30, fontWeight: 600, opacity: R(frame, 24 + i * 6, 10)}}>
            {t}
          </div>
        ))}
      </div>
      <div style={{position: 'absolute', bottom: 60, fontSize: 26, color: C.sub, opacity: R(frame, 40, 14)}}>Shahrisabz tibbiyot texnikumi · O‘qituvchi: O.Z. Napasov</div>
    </AbsoluteFill>
  );
};

/* ---------- Yakun ---------- */
export const OutroScene: React.FC<{s: SceneDef}> = ({s}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = spring({frame, fps, config: {damping: 12}});
  return (
    <AbsoluteFill style={{fontFamily: FONT, color: '#fff', alignItems: 'center', paddingTop: 90}}>
      <Voice k="outro" />
      <div style={{fontSize: 110, fontWeight: 900, transform: `scale(${a})`}}>Barakalla! 🎉</div>
      <div style={{fontSize: 40, color: C.sub, marginTop: 10, opacity: R(frame, 10, 12)}}>33 ta tezkor amalni ko‘rib chiqdingiz</div>
      <div style={{marginTop: 50, display: 'flex', flexWrap: 'wrap', gap: 14, justifyContent: 'center', width: 1640}}>
        {shortcuts.map((x, i) => {
          const c = CAT[x.cat].color;
          const t = R(frame, 20 + i * 2, 8);
          return (
            <div key={x.id} style={{padding: '10px 18px', borderRadius: 12, background: 'rgba(255,255,255,.08)', border: `2px solid ${c}`, fontSize: 24, fontWeight: 700, opacity: t, transform: `scale(${0.6 + 0.4 * t})`}}>
              {x.keys.join(' + ')}
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', bottom: 90, display: 'flex', gap: 22, opacity: R(frame, 110, 14)}}>
        <div style={{padding: '16px 34px', borderRadius: 16, background: C.accent, fontSize: 34, fontWeight: 800}}>⌨ Trenajyorda mashq qiling</div>
        <div style={{padding: '16px 34px', borderRadius: 16, background: C.ok, fontSize: 34, fontWeight: 800}}>✓ 10 talik testni yeching</div>
      </div>
    </AbsoluteFill>
  );
};

export const SceneSwitch: React.FC<{s: SceneDef}> = ({s}) => (
  <Fade dur={s.dur}>
    {s.kind === 'intro' ? <IntroScene s={s} /> : s.kind === 'section' ? <SectionScene s={s} /> : s.kind === 'outro' ? <OutroScene s={s} /> : <ItemScene s={s} />}
  </Fade>
);

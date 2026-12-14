import timingJson from './timing.json';
import shortcutsJson from './shortcuts.json';
import {FPS} from './theme';

export type Shortcut = {
  id: string;
  cat: string;
  keys: string[];
  mouse: string | null;
  title: string;
  desc: string;
  when: string;
  after: string;
  steps: string[];
};

const timing = timingJson as Record<string, number>;
export const shortcuts = shortcutsJson as Shortcut[];

export const AUDIO_DELAY = 8;
/** Tugma bosiladigan kadr (sahna boshidan) */
export const PRESS_KEY = 40;
export const PRESS_MOUSE = 54;

export type SceneDef = {
  kind: 'intro' | 'section' | 'item' | 'outro';
  key: string;
  dur: number;
  item?: Shortcut;
  cat?: string;
  index?: number;
};

const fr = (s: number) => Math.ceil(s * FPS);

export const scenes: SceneDef[] = [];
scenes.push({kind: 'intro', key: 'intro', dur: AUDIO_DELAY + fr(timing.intro) + 30});
let last = '';
shortcuts.forEach((s, i) => {
  if (s.cat !== last) {
    scenes.push({kind: 'section', key: 'sec_' + s.cat, cat: s.cat, dur: AUDIO_DELAY + fr(timing['sec_' + s.cat]) + 22});
    last = s.cat;
  }
  scenes.push({kind: 'item', key: s.id, item: s, index: i, dur: Math.max(170, AUDIO_DELAY + fr(timing[s.id]) + 28)});
});
scenes.push({kind: 'outro', key: 'outro', dur: AUDIO_DELAY + fr(timing.outro) + 75});

export const TOTAL = scenes.reduce((a, s) => a + s.dur, 0);

/** Har bir sahnaning boshlanish kadri (tekshirish uchun) */
export const sceneStarts: Record<string, number> = {};
{
  let acc = 0;
  for (const s of scenes) {
    sceneStarts[s.key] = acc;
    acc += s.dur;
  }
}

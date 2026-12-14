import {Easing} from 'remotion';

export const FPS = 30;
export const FONT = '"Segoe UI", "Segoe UI Variable Text", Arial, sans-serif';
export const DOCFONT = '"Times New Roman", Times, serif';

export const C = {
  bg1: '#0a1530',
  bg2: '#15305c',
  accent: '#5b93ff',
  word: '#2b579a',
  wordDark: '#1e4a8a',
  ok: '#22c55e',
  yellow: '#ffe45c',
  text: '#ffffff',
  sub: '#c3d1ea',
  sel: 'rgba(0, 120, 215, 0.30)',
  red: '#e5484d',
};

export const CAT: Record<string, {n: number; name: string; color: string; count: number}> = {
  fayl: {n: 1, name: 'Fayl va umumiy amallar', color: '#5b93ff', count: 12},
  formatlash: {n: 2, name: 'Matnni formatlash', color: '#b07cff', count: 7},
  tahrirlash: {n: 3, name: 'Tahrirlash va harakatlanish', color: '#f5a524', count: 6},
  sichqoncha: {n: 4, name: 'Sichqoncha amallari', color: '#1fc98e', count: 8},
};

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
const ease = Easing.inOut(Easing.cubic);
/** f kadrida start dan boshlanib len kadr davom etadigan 0..1 silliq o'tish */
export const R = (f: number, start: number, len: number) => ease(clamp01((f - start) / Math.max(1, len)));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
/** Tugma bosilishi: tez pastga, biroz ushlab turish, qo'yib yuborish */
export const pulse = (f: number, at: number, hold = 12) => {
  if (f < at) return 0;
  if (f < at + 3) return (f - at) / 3;
  if (f < at + 3 + hold) return 1;
  return clamp01(1 - (f - at - 3 - hold) / 6);
};

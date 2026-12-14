import React from 'react';
import {C, FONT, pulse} from './theme';

const label = (k: string) => (k === 'Backspace' ? '⌫ Backspace' : k === 'Enter' ? 'Enter ↵' : k);

export const Keycap: React.FC<{k: string; down: number; appear: number; color: string; scale?: number}> = ({k, down, appear, color, scale = 1}) => {
  const text = label(k);
  const w = (text.length <= 2 ? 128 : text.length * 30 + 76) * scale;
  const h = 118 * scale;
  return (
    <div
      style={{
        width: w,
        height: h,
        position: 'relative',
        opacity: appear,
        transform: `translateY(${(1 - appear) * 50}px) scale(${0.7 + 0.3 * appear})`,
      }}
    >
      {/* tag qismi */}
      <div style={{position: 'absolute', left: 0, right: 0, top: 10 * scale, bottom: 0, borderRadius: 20 * scale, background: '#8d9ab3', boxShadow: `0 ${16 * scale}px ${30 * scale}px rgba(0,0,0,.45), 0 0 ${down * 60}px ${color}`}} />
      {/* ustki qismi */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          top: down * 9 * scale,
          height: h - 12 * scale,
          borderRadius: 20 * scale,
          background: down > 0.3 ? `linear-gradient(180deg, #ffffff, ${color}33)` : 'linear-gradient(180deg, #ffffff 0%, #e3e9f3 100%)',
          border: `${3 * scale}px solid ${down > 0.3 ? color : '#d3dbe8'}`,
          boxSizing: 'border-box',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontFamily: FONT,
          fontSize: (text.length <= 2 ? 52 : 40) * scale,
          fontWeight: 700,
          color: '#1b2a44',
        }}
      >
        {text}
      </div>
    </div>
  );
};

export const Plus: React.FC<{appear: number}> = ({appear}) => (
  <div style={{fontSize: 56, color: C.sub, fontWeight: 300, opacity: appear, margin: '0 6px', transform: 'translateY(-4px)'}}>+</div>
);

/** Sichqoncha belgisi: clicks - bosish kadrlari, wheel - g'ildirak animatsiyasi */
export const MouseIcon: React.FC<{f: number; clicks: number[]; wheel?: boolean; color: string; appear: number}> = ({f, clicks, wheel, color, appear}) => {
  const lit = Math.max(0, ...clicks.map((c) => pulse(f, c, 3)));
  const n = clicks.filter((c) => f >= c).length;
  const wheelOn = wheel && f >= 0 && f < 44;
  const off = wheelOn ? (f * 3) % 24 : 0;
  return (
    <div style={{position: 'relative', width: 140, height: 200, opacity: appear, transform: `translateY(${(1 - appear) * 50}px)`}}>
      <svg width="140" height="200" viewBox="0 0 140 200" style={{filter: `drop-shadow(0 16px 24px rgba(0,0,0,.45)) drop-shadow(0 0 ${lit * 30}px ${color})`}}>
        <defs>
          <clipPath id="mbody">
            <rect x="6" y="6" width="128" height="188" rx="62" />
          </clipPath>
        </defs>
        <rect x="6" y="6" width="128" height="188" rx="62" fill="#eef2f8" stroke="#c8d2e2" strokeWidth="4" />
        <g clipPath="url(#mbody)">
          <rect x="6" y="6" width="64" height="80" fill={lit > 0.2 ? color : '#ffffff'} opacity={lit > 0.2 ? 0.9 : 1} />
          <rect x="70" y="6" width="64" height="80" fill="#ffffff" />
        </g>
        <line x1="70" y1="6" x2="70" y2="86" stroke="#c8d2e2" strokeWidth="3" />
        <line x1="6" y1="86" x2="134" y2="86" stroke="#c8d2e2" strokeWidth="3" />
        <rect x="60" y="26" width="20" height="40" rx="10" fill={wheelOn ? color : '#9aa7bd'} />
        {wheelOn ? (
          <g fill={color}>
            <path d={`M70 ${98 + off} l-10 -12 h20 z`} transform="rotate(180 70 104)" opacity={1 - off / 24} />
          </g>
        ) : null}
      </svg>
      {n > 0 && clicks.length > 1 ? (
        <div style={{position: 'absolute', right: -24, top: -14, width: 58, height: 58, borderRadius: 29, background: color, color: '#fff', fontFamily: FONT, fontWeight: 800, fontSize: 28, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 6px 16px rgba(0,0,0,.4)'}}>
          {n}×
        </div>
      ) : null}
    </div>
  );
};

export const MOUSE: Record<string, {mods: string[]; clicks: number[]; wheel?: boolean; label: string}> = {
  m_click: {mods: [], clicks: [0], label: '1 marta chap tugma'},
  m_dbl: {mods: [], clicks: [0, 6], label: '2 marta tez bosish'},
  m_tpl: {mods: [], clicks: [0, 6, 12], label: '3 marta tez bosish'},
  m_line: {mods: [], clicks: [0], label: 'Chap hoshiyada bosish'},
  m_shift: {mods: ['Shift'], clicks: [0], label: 'Shift + bosish'},
  m_ctrl: {mods: ['Ctrl'], clicks: [0], label: 'Ctrl + bosish'},
  m_scroll: {mods: [], clicks: [], wheel: true, label: 'G‘ildirakni aylantirish'},
  m_zoom: {mods: ['Ctrl'], clicks: [], wheel: true, label: 'Ctrl + g‘ildirak'},
};

/** Tugma bosilish vaqtlari (bosish kadriga nisbatan) */
export const PRESSES: Record<string, number[]> = {f4: [0, 30]};

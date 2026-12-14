import React from 'react';
import {Img, staticFile, useCurrentFrame} from 'remotion';
import {C, DOCFONT, FONT} from '../theme';

/* Word 2021 (rus interfeysi) oynasi. Lenta: haqiqiy skrinshotdan (public/word/ribbon.png, 1366x154).
   Sarlavha va holat qatorlari skrinshot o'lchamida (1366 px) chiziladi va S ga kichraytiriladi. */
export const S = 0.8;
export const WIN_W = Math.round(1366 * S); // 1093
export const WIN_H = 740;
const TITLE_H = 48 * S;
const RIBBON_H = 154 * S;
const STATUS_H = 28 * S;
export const DOC_H = WIN_H - TITLE_H - RIBBON_H - STATUS_H;
export const PAGE_W = 680;
export const PAGE_LEFT = (WIN_W - PAGE_W) / 2;
export const CHROME_TOP = TITLE_H; // Backstage oynasi shu yerdan boshlanadi

export type WordState = {
  docName: string;
  dirty?: boolean;
  saveText?: string; // sarlavhadagi "Сохранено" / "Сохранение..."
  content: React.ReactNode;
  overlay?: React.ReactNode; // hujjat maydoni ustida (koordinata: hujjat maydoni)
  windowOverlay?: React.ReactNode; // sarlavha qatoridan pastdagi butun oyna ustida
  active?: string[]; // lentadagi yoritilgan tugmalar
  hi?: string[]; // sarlavha qatoridagi (save/undo/redo) yoritish
  status?: React.ReactNode;
  page?: string;
  words?: number;
  zoom?: number;
  hidePage?: number;
  ribbonDim?: number;
  leftPane?: React.ReactNode;
  leftW?: number;
  rightPane?: React.ReactNode;
  rightW?: number;
  pageScale?: number;
  scrollY?: number;
  pages?: React.ReactNode[];
  scrollThumb?: number;
};

/* Lentadagi tugmalar joylashuvi (skrinshot koordinatalari, lenta tepasidan) */
const RIB: Record<string, [number, number, number, number]> = {
  paste: [16, 34, 64, 84],
  cut: [76, 34, 26, 24],
  copy: [76, 59, 26, 24],
  B: [119, 73, 25, 25],
  I: [145, 73, 25, 25],
  U: [171, 73, 36, 25],
  left: [431, 73, 25, 25],
  center: [457, 73, 25, 25],
  right: [483, 73, 25, 25],
  justify: [509, 73, 25, 25],
  find: [1053, 34, 92, 24],
  replace: [1053, 60, 92, 24],
  selall: [1053, 86, 92, 24],
};

/* Yorliqlar va ularning x joylashuvi (skrinshotdagi kabi) */
const TABS: [string, number][] = [
  ['Файл', 16],
  ['Главная', 67],
  ['Вставить', 140],
  ['Конструктор', 215],
  ['Макет', 313],
  ['Ссылки', 372],
  ['Рассылки', 440],
  ['Рецензирование', 520],
  ['Вид', 642],
  ['Разработчик', 687],
  ['Надстройки', 787],
];

const Ico: React.FC<{d: string; size?: number; stroke?: string}> = ({d, size = 22, stroke = '#fff'}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={stroke} strokeWidth={1.6} strokeLinecap="round" strokeLinejoin="round">
    <path d={d} />
  </svg>
);

const TitleBar: React.FC<{s: WordState}> = ({s}) => {
  const hi = new Set(s.hi ?? []);
  const hb = (k: string): React.CSSProperties => ({
    width: 34,
    height: 34,
    borderRadius: 4,
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    background: hi.has(k) ? 'rgba(255,255,255,.35)' : 'transparent',
    boxShadow: hi.has(k) ? '0 0 18px #fff, 0 0 0 2px #fff' : 'none',
  });
  const name = s.docName === 'Word' ? 'Word' : `${s.docName}${s.dirty ? '' : s.saveText ? '  •  ' + s.saveText : s.docName.startsWith('Документ') ? ' - Word' : '  •  Сохранено'}`;
  return (
    <div style={{position: 'relative', width: 1366, height: 48, background: C.word, color: '#fff', fontFamily: FONT, fontSize: 15}}>
      {/* Word belgisi */}
      <div style={{position: 'absolute', left: 13, top: 13, width: 22, height: 22, borderRadius: 3, border: '1.6px solid #fff', boxSizing: 'border-box'}}>
        <div style={{position: 'absolute', left: 3, top: 4, right: 3, height: 1.6, background: '#fff'}} />
        <div style={{position: 'absolute', left: 3, top: 9, right: 3, height: 1.6, background: '#fff'}} />
        <div style={{position: 'absolute', left: 3, top: 14, right: 6, height: 1.6, background: '#fff'}} />
      </div>
      <div style={{position: 'absolute', left: 44, top: 15, fontSize: 13.5}}>Автосохранение</div>
      <div style={{position: 'absolute', left: 144, top: 13, width: 40, height: 20, borderRadius: 10, border: '1.5px solid #fff', boxSizing: 'border-box'}}>
        <div style={{position: 'absolute', left: 4, top: 3.5, width: 10, height: 10, borderRadius: 5, background: '#fff'}} />
      </div>
      <div style={{position: 'absolute', left: 190, top: 7, display: 'flex', gap: 4}}>
        <div style={hb('save')}>
          <Ico d="M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6" />
        </div>
        <div style={hb('undo')}>
          <Ico d="M9 7L5 11l4 4M5 11h9a5 5 0 010 10h-2" />
        </div>
        <div style={hb('redo')}>
          <Ico d="M15 7l4 4-4 4M19 11h-9a5 5 0 000 10h2" />
        </div>
        <div style={hb('print')}>
          <Ico d="M7 9V4h10v5M6 18H4v-8h16v8h-2M7 14h10v6H7z" />
        </div>
        <div style={{...hb('x'), width: 20}}>
          <Ico d="M8 10l4 4 4-4" size={18} />
        </div>
      </div>
      <div style={{position: 'absolute', left: 360, top: 14, maxWidth: 220, whiteSpace: 'nowrap', overflow: 'hidden'}}>{name}</div>
      <div style={{position: 'absolute', left: 585, top: 8, width: 367, height: 32, borderRadius: 4, background: 'rgba(255,255,255,.22)', color: '#fff', display: 'flex', alignItems: 'center', gap: 10, paddingLeft: 12, boxSizing: 'border-box'}}>
        <Ico d="M10 17a7 7 0 110-14 7 7 0 010 14zM15 15l6 6" stroke="#fff" size={18} />
        Поиск
      </div>
      <div style={{position: 'absolute', left: 1164, top: 13, width: 48, height: 22, background: '#dcdcdc', color: '#222', fontSize: 14, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>Вход</div>
      <div style={{position: 'absolute', left: 1238, top: 23, width: 14, height: 1.4, background: '#fff'}} />
      <div style={{position: 'absolute', left: 1287, top: 17, width: 12, height: 12, border: '1.4px solid #fff'}} />
      <div style={{position: 'absolute', left: 1333, top: 10, fontSize: 22, fontWeight: 300}}>✕</div>
    </div>
  );
};

const StatusBar: React.FC<{s: WordState}> = ({s}) => {
  const zoom = s.zoom ?? 100;
  return (
    <div style={{position: 'relative', width: 1366, height: 28, background: '#f3f2f1', borderTop: '1px solid #e1dfdd', color: '#333', fontFamily: FONT, fontSize: 14, display: 'flex', alignItems: 'center', boxSizing: 'border-box'}}>
      <span style={{position: 'absolute', left: 12}}>{s.page ?? 'Страница 1 из 1'}</span>
      <span style={{position: 'absolute', left: 118}}>Число слов: {s.words ?? 36}</span>
      <span style={{position: 'absolute', left: 285}}>русский</span>
      <span style={{position: 'absolute', left: 430}}>{s.status ?? 'Специальные возможности: не поддерживаются'}</span>
      <span style={{position: 'absolute', left: 985}}>Фокусировка</span>
      <span style={{position: 'absolute', left: 1080, display: 'flex', gap: 18, color: '#555'}}>▤ ▣ ▥</span>
      <span style={{position: 'absolute', left: 1195, top: 13, width: 110, height: 1.5, background: '#777'}} />
      <span style={{position: 'absolute', left: 1195 + Math.min(1, (zoom - 10) / 190) * 104, top: 7, width: 4, height: 13, background: '#444'}} />
      <span style={{position: 'absolute', left: 1182, top: 3}}>–</span>
      <span style={{position: 'absolute', left: 1310, top: 3}}>+</span>
      <span style={{position: 'absolute', left: 1326, fontWeight: zoom !== 100 ? 700 : 400, color: zoom !== 100 ? C.word : '#333'}}>{zoom} %</span>
    </div>
  );
};

const Page: React.FC<{children: React.ReactNode; mt?: number}> = ({children, mt = 0}) => (
  <div
    style={{
      width: PAGE_W,
      minHeight: 640,
      marginTop: mt,
      background: '#fff',
      boxShadow: '0 0 0 1px #d6d6d6, 0 2px 6px rgba(0,0,0,.12)',
      padding: '54px 64px',
      boxSizing: 'border-box',
      fontFamily: DOCFONT,
      fontSize: 20,
      lineHeight: 1.5,
      color: '#111',
      position: 'relative',
    }}
  >
    {children}
  </div>
);

export const WordWindow: React.FC<{s: WordState}> = ({s}) => {
  const active = s.active ?? [];
  const leftW = s.leftW ?? 0;
  const rightW = s.rightW ?? 0;
  return (
    <div
      style={{
        width: WIN_W,
        height: WIN_H,
        borderRadius: 10,
        overflow: 'hidden',
        background: '#fff',
        boxShadow: '0 40px 90px rgba(0,0,0,.55), 0 0 0 1px rgba(255,255,255,.08)',
        fontFamily: FONT,
        position: 'relative',
        color: '#222',
      }}
    >
      {/* Sarlavha + lenta (1366 px o'lchamda chizilib, S ga kichraytiriladi) */}
      <div style={{width: WIN_W, height: TITLE_H + RIBBON_H, overflow: 'hidden', position: 'relative'}}>
        <div style={{width: 1366, transform: `scale(${S})`, transformOrigin: '0 0'}}>
          <TitleBar s={s} />
          <div style={{position: 'relative', width: 1366, height: 154, opacity: 1 - (s.ribbonDim ?? 0) * 0.5}}>
            <Img src={staticFile('word/ribbon.png')} style={{width: 1366, height: 154, display: 'block'}} />
            {/* Ko'k yorliqlar qatori (Word "Цветная" mavzusi) */}
            <div style={{position: 'absolute', left: 0, top: 0, width: 1366, height: 30, background: C.word, fontFamily: FONT, fontSize: 14.5, color: '#fff'}}>
              {TABS.map(([t, x]) => (
                <div
                  key={t}
                  style={{
                    position: 'absolute',
                    left: x - 10,
                    top: 3,
                    height: 27,
                    padding: '0 10px',
                    display: 'flex',
                    alignItems: 'center',
                    background: t === 'Главная' ? '#fff' : 'transparent',
                    color: t === 'Главная' ? C.word : '#fff',
                    fontWeight: t === 'Главная' ? 600 : 400,
                    borderRadius: '3px 3px 0 0',
                  }}
                >
                  {t}
                </div>
              ))}
              <div style={{position: 'absolute', left: 1232, top: 4, height: 22, padding: '0 10px', border: '1px solid rgba(255,255,255,.8)', borderRadius: 3, display: 'flex', alignItems: 'center', fontSize: 14}}>
                Общий доступ
              </div>
            </div>
            {active.map((k) => {
              const r = RIB[k];
              if (!r) return null;
              return (
                <div
                  key={k}
                  style={{
                    position: 'absolute',
                    left: r[0],
                    top: r[1],
                    width: r[2],
                    height: r[3],
                    borderRadius: 4,
                    background: 'rgba(91,147,255,.22)',
                    border: '2px solid #3b7bf0',
                    boxShadow: '0 0 18px rgba(59,123,240,.9)',
                  }}
                />
              );
            })}
          </div>
        </div>
      </div>
      {/* Hujjat maydoni */}
      <div style={{position: 'relative', height: DOC_H, background: '#efefed', display: 'flex', overflow: 'hidden'}}>
        {leftW > 0 ? (
          <div style={{width: leftW, height: '100%', background: '#fff', borderRight: '1px solid #d6d6d6', overflow: 'hidden', flexShrink: 0}}>
            <div style={{width: 270}}>{s.leftPane}</div>
          </div>
        ) : null}
        <div style={{flex: 1, position: 'relative', overflow: 'hidden'}}>
          <div
            style={{
              position: 'absolute',
              left: '50%',
              top: 22,
              width: PAGE_W,
              marginLeft: -PAGE_W / 2,
              transform: `translateY(${-(s.scrollY ?? 0)}px) scale(${s.pageScale ?? 1})`,
              transformOrigin: '50% 0',
              opacity: 1 - (s.hidePage ?? 0),
            }}
          >
            <Page>{s.content}</Page>
            {(s.pages ?? []).map((p, i) => (
              <Page key={i} mt={22}>
                {p}
              </Page>
            ))}
          </div>
          {s.scrollThumb !== undefined ? (
            <div style={{position: 'absolute', right: 3, top: 6, bottom: 6, width: 10, background: '#dedede', borderRadius: 5}}>
              <div style={{position: 'absolute', left: 1, width: 8, height: 110, borderRadius: 4, background: '#8a8a8a', top: `calc(${s.scrollThumb * 100}% - ${s.scrollThumb * 110}px)`}} />
            </div>
          ) : null}
          {s.overlay}
        </div>
        {rightW > 0 ? (
          <div style={{width: rightW, height: '100%', background: '#fff', borderLeft: '1px solid #d6d6d6', overflow: 'hidden', flexShrink: 0}}>
            <div style={{width: 300}}>{s.rightPane}</div>
          </div>
        ) : null}
      </div>
      <div style={{width: WIN_W, height: STATUS_H, overflow: 'hidden'}}>
        <div style={{transform: `scale(${S})`, transformOrigin: '0 0'}}>
          <StatusBar s={s} />
        </div>
      </div>
      {s.windowOverlay ? <div style={{position: 'absolute', left: 0, right: 0, top: TITLE_H, bottom: 0, overflow: 'hidden'}}>{s.windowOverlay}</div> : null}
    </div>
  );
};

/* ---------- Backstage ("Файл" sahifasi) ---------- */
const NAV_TOP = ['Главная', 'Создать', 'Открыть'];
const NAV_MID = ['Сведения', 'Сохранить', 'Сохранить как', 'Журнал', 'Печать', 'Общий доступ', 'Экспорт', 'Закрыть'];
const NAV_BOT = ['Учетная запись', 'Параметры'];

export const Backstage: React.FC<{active: string; appear: number; children: React.ReactNode}> = ({active, appear, children}) => {
  const item = (t: string) => (
    <div
      key={t}
      style={{
        position: 'relative',
        padding: '7px 0 7px 26px',
        fontSize: 15.5,
        color: t === 'Журнал' ? 'rgba(255,255,255,.5)' : '#fff',
        background: t === active ? C.wordDark : 'transparent',
        fontWeight: t === active ? 600 : 400,
      }}
    >
      {t === active ? <div style={{position: 'absolute', left: 0, top: 4, bottom: 4, width: 4, background: '#fff'}} /> : null}
      {t}
    </div>
  );
  return (
    <div style={{position: 'absolute', inset: 0, display: 'flex', background: '#fff', fontFamily: FONT, color: '#222', transform: `translateX(${(appear - 1) * 100}%)`}}>
      <div style={{width: 150, background: C.word, paddingTop: 14, flexShrink: 0}}>
        <div style={{padding: '0 0 14px 18px', fontSize: 26, color: '#fff'}}>⊖</div>
        {NAV_TOP.map(item)}
        <div style={{height: 1, background: 'rgba(255,255,255,.3)', margin: '10px 18px'}} />
        {NAV_MID.map(item)}
        <div style={{height: 1, background: 'rgba(255,255,255,.3)', margin: '10px 18px'}} />
        {NAV_BOT.map(item)}
      </div>
      <div style={{flex: 1, position: 'relative', overflow: 'hidden'}}>{children}</div>
    </div>
  );
};

/* ---------- Yordamchi elementlar ---------- */

export const Caret: React.FC<{show?: boolean}> = ({show = true}) => {
  const frame = useCurrentFrame();
  const vis = show && Math.floor(frame / 15) % 2 === 0;
  return <span style={{display: 'inline-block', width: 2, height: '1.15em', background: '#111', verticalAlign: 'text-bottom', margin: '0 1px', opacity: vis ? 1 : 0}} />;
};

export const Sel: React.FC<{on: number; children: React.ReactNode; style?: React.CSSProperties}> = ({on, children, style}) => (
  <span style={{background: `rgba(0,120,215,${0.3 * on})`, ...style}}>{children}</span>
);

export const Dialog: React.FC<{title: string; x: number; y: number; w: number; appear: number; children: React.ReactNode}> = ({title, x, y, w, appear, children}) => (
  <div
    style={{
      position: 'absolute',
      left: x,
      top: y,
      width: w,
      background: '#fff',
      borderRadius: 6,
      boxShadow: '0 18px 50px rgba(0,0,0,.35), 0 0 0 1px rgba(0,0,0,.15)',
      opacity: appear,
      transform: `scale(${0.9 + 0.1 * appear})`,
      transformOrigin: '50% 30%',
      fontFamily: FONT,
      fontSize: 15,
      color: '#222',
      overflow: 'hidden',
    }}
  >
    <div style={{height: 32, display: 'flex', alignItems: 'center', padding: '0 12px', background: '#fff'}}>
      <span style={{flex: 1}}>{title}</span>
      <span style={{color: '#666', fontSize: 13}}>?</span>
      <span style={{color: '#666', marginLeft: 18}}>✕</span>
    </div>
    <div style={{padding: '6px 14px 14px'}}>{children}</div>
  </div>
);

export const DlgBtn: React.FC<{primary?: boolean; pressed?: number; children: React.ReactNode}> = ({primary, pressed = 0, children}) => (
  <div
    style={{
      padding: '5px 18px',
      borderRadius: 3,
      background: pressed > 0.3 ? '#cce4f7' : '#fdfdfd',
      color: '#222',
      border: primary ? '2px solid #0067c0' : '1px solid #adadad',
      transform: `scale(${1 - pressed * 0.05})`,
      boxShadow: pressed > 0 ? `0 0 0 ${3 * pressed}px rgba(91,147,255,.6)` : 'none',
      fontSize: 15,
    }}
  >
    {children}
  </div>
);

export const Toast: React.FC<{appear: number; children: React.ReactNode; color?: string}> = ({appear, children, color = C.ok}) => (
  <div
    style={{
      position: 'absolute',
      left: '50%',
      bottom: 26,
      transform: `translate(-50%, ${(1 - appear) * 30}px) scale(${0.9 + 0.1 * appear})`,
      opacity: appear,
      background: color,
      color: '#fff',
      padding: '10px 22px',
      borderRadius: 30,
      fontFamily: FONT,
      fontSize: 20,
      fontWeight: 600,
      boxShadow: '0 10px 30px rgba(0,0,0,.3)',
      whiteSpace: 'nowrap',
      zIndex: 30,
    }}
  >
    ✓ {children}
  </div>
);

/** Sichqoncha ko'rsatkichi: (x,y) nisbiy siljish, kind: arrow | ibeam | right */
export const Pointer: React.FC<{x: number; y: number; kind?: 'arrow' | 'ibeam' | 'right'; clicks?: number[]; f: number}> = ({x, y, kind = 'ibeam', clicks = [], f}) => {
  const ripples = clicks.filter((c) => f >= c && f < c + 14);
  return (
    <span style={{position: 'absolute', left: x, top: y, width: 0, height: 0, zIndex: 20, pointerEvents: 'none'}}>
      {ripples.map((c) => {
        const t = (f - c) / 14;
        return (
          <span
            key={c}
            style={{
              position: 'absolute',
              left: -30 * t - 6,
              top: -30 * t - 6,
              width: 60 * t + 12,
              height: 60 * t + 12,
              borderRadius: '50%',
              border: `3px solid rgba(255,140,0,${1 - t})`,
              background: `rgba(255,170,0,${0.25 * (1 - t)})`,
            }}
          />
        );
      })}
      {kind === 'ibeam' ? (
        <svg width="22" height="40" viewBox="0 0 22 40" style={{position: 'absolute', left: -11, top: -6, filter: 'drop-shadow(0 0 2px #fff)'}}>
          <path d="M4 2h5l2 2 2-2h5M11 4v32M4 38h5l2-2 2 2h5" stroke="#000" strokeWidth="2.6" fill="none" />
        </svg>
      ) : kind === 'right' ? (
        <svg width="34" height="40" viewBox="0 0 34 40" style={{position: 'absolute', left: -34, top: -4, transform: 'scaleX(-1)', transformOrigin: '17px 20px'}}>
          <path d="M2 2 L2 32 L10 25 L16 38 L21 36 L15 23 L26 23 Z" fill="#fff" stroke="#000" strokeWidth="2" />
        </svg>
      ) : (
        <svg width="34" height="40" viewBox="0 0 34 40" style={{position: 'absolute', left: -2, top: -2}}>
          <path d="M2 2 L2 32 L10 25 L16 38 L21 36 L15 23 L26 23 Z" fill="#fff" stroke="#000" strokeWidth="2" />
        </svg>
      )}
    </span>
  );
};

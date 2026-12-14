import React from 'react';
import {C, DOCFONT, FONT, R, lerp} from '../theme';
import {Backstage, Caret, Dialog, DlgBtn, PAGE_LEFT, Pointer, Sel, Toast, WordState} from './Word';

/* Hujjat matnlari */
const P: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => <p style={{margin: '0 0 14px', ...style}}>{children}</p>;
const H: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <p style={{margin: '0 0 18px', fontSize: 28, fontWeight: 700, color: C.word, ...style}}>{children}</p>
);

const Epikriz: React.FC = () => (
  <>
    <H>EPIKRIZ</H>
    <P>Bemor Karimov Jasur Aliyevich, 45 yosh, 12-dekabr kuni shifoxonaga yotqizildi.</P>
    <P>Tashxis: o‘tkir bronxit, o‘rta og‘ir daraja.</P>
    <P>Davolash: paratsetamol 500 mg, kuniga 3 mahal, iliq suyuqlik, yotoq rejimi.</P>
  </>
);

const Wavy: React.FC<{children: React.ReactNode; color?: string}> = ({children, color = C.red}) => (
  <span style={{textDecoration: `underline wavy ${color}`, textUnderlineOffset: 5}}>{children}</span>
);

/** Ichida ko'rsatkich bor nishon (span) */
const Target: React.FC<{children: React.ReactNode; ptr?: React.ReactNode; style?: React.CSSProperties}> = ({children, ptr, style}) => (
  <span style={{position: 'relative', ...style}}>
    {children}
    {ptr}
  </span>
);

/** Ko'rsatkich harakati: f=-42..-10 orasida (sx,sy) dan (ex,ey) ga */
const move = (f: number, sx: number, sy: number, ex = 0, ey = 0) => {
  const t = R(f, -42, 32);
  return {x: lerp(sx, ex, t), y: lerp(sy, ey, t)};
};

/** Bufer vidjeti */
const Clipboard: React.FC<{count: number; glow: number; item?: string}> = ({count, glow, item}) => (
  <div
    style={{
      position: 'absolute',
      right: 18,
      top: 16,
      width: 210,
      background: '#fff',
      borderRadius: 10,
      fontFamily: FONT,
      fontSize: 14,
      boxShadow: `0 8px 24px rgba(0,0,0,.25), 0 0 ${glow * 30}px ${C.accent}`,
      border: `2px solid ${glow > 0.3 ? C.accent : '#ddd'}`,
      overflow: 'hidden',
    }}
  >
    <div style={{background: C.word, color: '#fff', padding: '6px 10px', display: 'flex'}}>
      <span style={{flex: 1}}>📋 Буфер обмена</span>
      <b>{count}</b>
    </div>
    <div style={{padding: '8px 10px', minHeight: 26, color: '#333'}}>{item ?? <span style={{color: '#999'}}>bo‘sh</span>}</div>
  </div>
);

/** Uchib boruvchi matn nusxasi (hujjat maydoni koordinatalarida) */
const Ghost: React.FC<{t: number; from: [number, number]; to: [number, number]; text: string}> = ({t, from, to, text}) =>
  t <= 0 || t >= 1 ? null : (
    <div
      style={{
        position: 'absolute',
        left: lerp(from[0], to[0], t),
        top: lerp(from[1], to[1], t) - Math.sin(t * Math.PI) * 60,
        transform: `scale(${1 - 0.35 * t})`,
        transformOrigin: '0 0',
        background: 'rgba(91,147,255,.95)',
        color: '#fff',
        padding: '4px 10px',
        borderRadius: 6,
        fontSize: 20,
        fontFamily: FONT,
        boxShadow: '0 8px 20px rgba(0,0,0,.3)',
        whiteSpace: 'nowrap',
      }}
    >
      {text}
    </div>
  );

/** Tekislash: p=0 -> from, p=1 -> to (0=chap, .5=o'rta, 1=o'ng) */
const AlignLine: React.FC<{from: number; to: number; p: number; children: React.ReactNode; style?: React.CSSProperties}> = ({from, to, p, children, style}) => {
  const v = lerp(from, to, p);
  return (
    <div style={{width: '100%', ...style}}>
      <span style={{display: 'inline-block', position: 'relative', left: `${v * 100}%`, transform: `translateX(${-v * 100}%)`}}>{children}</span>
    </div>
  );
};

const flash = (f: number, at: number) => {
  const t = R(f, at, 4) * (1 - R(f, at + 10, 16));
  return `rgba(34,197,94,${0.45 * t})`;
};

export const getWordState = (id: string, f: number): WordState => {
  switch (id) {
    /* ================= FAYL ================= */
    case 'ctrl_n': {
      const t = R(f, 2, 14);
      return {
        docName: t > 0.5 ? 'Документ2' : 'Документ1',
        content: <Epikriz />,
        words: t > 0.5 ? 0 : 36,
        overlay: (
          <>
            <div
              style={{
                position: 'absolute',
                left: PAGE_LEFT,
                top: 22,
                width: 680,
                height: 640,
                background: '#fff',
                boxShadow: '0 4px 30px rgba(0,0,0,.35)',
                transform: `translateX(${(1 - t) * 900}px)`,
                padding: '54px 64px',
                boxSizing: 'border-box',
                fontSize: 20,
              }}
            >
              <Caret />
            </div>
            <Toast appear={R(f, 18, 8)}>Yangi hujjat: Документ2</Toast>
          </>
        ),
      };
    }
    case 'ctrl_o': {
      const t = R(f, 0, 10) * (1 - R(f, 30, 8));
      const pick = f >= 14;
      const loaded = R(f, 32, 10);
      const files: [string, string][] = [
        ['Epikriz_2026.docx', 'Документы › TAT'],
        ['Ariza.docx', 'Документы › TAT'],
        ['Hisobot.docx', 'Рабочий стол'],
        ['Retsept.docx', 'Документы › TAT'],
      ];
      return {
        docName: f >= 32 ? 'Epikriz_2026.docx' : 'Документ1',
        content: loaded > 0 ? <div style={{opacity: loaded}}><Epikriz /></div> : <Caret />,
        words: f >= 32 ? 36 : 0,
        windowOverlay:
          t > 0 ? (
            <Backstage active="Открыть" appear={t}>
              <div style={{padding: '22px 30px'}}>
                <div style={{fontSize: 34, fontWeight: 300, marginBottom: 18}}>Открыть</div>
                <div style={{display: 'flex', gap: 30}}>
                  <div style={{width: 220, fontSize: 15.5}}>
                    {['Последние', 'Общий доступ', 'OneDrive', 'Этот компьютер', 'Добавление места', 'Обзор'].map((x) => (
                      <div key={x} style={{padding: '10px 12px', background: x === 'Последние' ? '#e1dfdd' : 'transparent', borderRadius: 2}}>
                        {x}
                      </div>
                    ))}
                  </div>
                  <div style={{flex: 1, fontSize: 15}}>
                    <div style={{display: 'flex', gap: 24, borderBottom: '1px solid #e1dfdd', paddingBottom: 8, marginBottom: 6}}>
                      <span style={{fontWeight: 600, borderBottom: `2px solid ${C.word}`, paddingBottom: 6}}>Документы</span>
                      <span style={{color: '#666'}}>Папки</span>
                    </div>
                    <div style={{color: '#666', fontSize: 13.5, margin: '10px 0 4px'}}>Сегодня</div>
                    {files.map(([n, p]) => {
                      const on = pick && n === 'Epikriz_2026.docx';
                      return (
                        <div key={n} style={{display: 'flex', alignItems: 'center', gap: 12, padding: '8px 10px', background: on ? '#cde6f7' : 'transparent', boxShadow: on ? `0 0 0 2px ${C.accent}` : 'none'}}>
                          <span style={{width: 22, height: 26, background: C.word, borderRadius: 3, color: '#fff', fontSize: 13, textAlign: 'center', lineHeight: '26px', fontWeight: 700}}>W</span>
                          <div>
                            <div>{n}</div>
                            <div style={{fontSize: 12.5, color: '#666'}}>{p}</div>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              </div>
            </Backstage>
          ) : null,
        overlay: <Toast appear={R(f, 40, 8)}>Epikriz_2026.docx ochildi</Toast>,
      };
    }
    case 'ctrl_s': {
      const saving = f >= 0 && f < 22;
      const done = f >= 22;
      return {
        docName: 'Hisobot.docx',
        dirty: f < 0,
        saveText: saving ? 'Сохранение...' : done ? 'Сохранено в: этот компьютер' : undefined,
        hi: saving ? ['save'] : [],
        content: <Epikriz />,
        overlay: <Toast appear={R(f, 22, 8)}>Hujjat saqlandi</Toast>,
      };
    }
    case 'f12': {
      const d = R(f, 0, 8) * (1 - R(f, 38, 8));
      const add = '_2026';
      const n = Math.max(0, Math.min(add.length, Math.floor((f - 8) / 3)));
      const name = 'Hisobot' + add.slice(0, n) + '.docx';
      return {
        docName: f >= 40 ? 'Hisobot_2026.docx' : 'Hisobot.docx',
        content: <Epikriz />,
        overlay: (
          <>
            {d > 0 ? (
              <Dialog title="Сохранение документа" x={150} y={60} w={560} appear={d}>
                <div style={{display: 'grid', gridTemplateColumns: '120px 1fr', rowGap: 12, alignItems: 'center'}}>
                  <span style={{color: '#555'}}>Папка:</span>
                  <span>📁 Документы › TAT</span>
                  <span style={{color: '#555'}}>Имя файла:</span>
                  <span style={{border: `2px solid ${C.accent}`, padding: '5px 8px', borderRadius: 4, fontSize: 17}}>
                    {name}
                    <Caret />
                  </span>
                  <span style={{color: '#555'}}>Тип файла:</span>
                  <span>Документ Word (*.docx)</span>
                </div>
                <div style={{display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 18}}>
                  <DlgBtn primary pressed={R(f, 30, 3) * (1 - R(f, 35, 4))}>Сохранить</DlgBtn>
                  <DlgBtn>Отмена</DlgBtn>
                </div>
              </Dialog>
            ) : null}
            <Toast appear={R(f, 42, 8)}>Nusxa: Hisobot_2026.docx</Toast>
          </>
        ),
      };
    }
    case 'ctrl_p': {
      const t = R(f, 0, 12);
      const opts: [string, string][] = [
        ['Напечатать все страницы', 'Все сразу'],
        ['Односторонняя печать', 'Печатать только на одной с...'],
        ['Книжная ориентация', ''],
        ['A4', '21 см x 29,7 см'],
        ['Обычные поля', 'Верх: 2 см снизу: 2 см слев...'],
      ];
      return {
        docName: 'Epikriz_2026.docx',
        content: <Epikriz />,
        windowOverlay:
          t > 0 ? (
            <Backstage active="Печать" appear={t}>
              <div style={{display: 'flex', height: '100%'}}>
                <div style={{width: 290, padding: '20px 22px', fontSize: 14.5}}>
                  <div style={{fontSize: 30, fontWeight: 300, marginBottom: 14}}>Печать</div>
                  <div style={{display: 'flex', gap: 16, alignItems: 'center', marginBottom: 14}}>
                    <div style={{width: 72, height: 72, border: '1px solid #c8c6c4', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 4, boxShadow: f > 22 ? `0 0 0 3px ${C.accent}` : 'none'}}>
                      <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#444" strokeWidth="1.4"><path d="M7 9V4h10v5M6 18H4v-8h16v8h-2M7 14h10v6H7z" /></svg>
                      <span style={{fontSize: 13}}>Печать</span>
                    </div>
                    <span>Копии:</span>
                    <span style={{border: '1px solid #c8c6c4', padding: '2px 8px', width: 50}}>1</span>
                  </div>
                  <div style={{fontWeight: 700, fontSize: 16, marginBottom: 6}}>Принтер</div>
                  <div style={{border: '1px solid #c8c6c4', padding: '6px 10px', marginBottom: 12}}>
                    Microsoft Print to PDF
                    <div style={{fontSize: 13, color: '#555'}}>Готов</div>
                  </div>
                  <div style={{fontWeight: 700, fontSize: 16, marginBottom: 6}}>Параметры</div>
                  {opts.map(([a, b]) => (
                    <div key={a} style={{border: '1px solid #c8c6c4', padding: '5px 10px', marginBottom: 6}}>
                      {a}
                      {b ? <div style={{fontSize: 12.5, color: '#555'}}>{b}</div> : null}
                    </div>
                  ))}
                </div>
                <div style={{flex: 1, background: '#f3f2f1', display: 'flex', alignItems: 'center', justifyContent: 'center', borderLeft: '1px solid #e1dfdd'}}>
                  <div style={{width: 330, height: 466, background: '#fff', boxShadow: '0 0 0 1px #ccc, 0 4px 14px rgba(0,0,0,.18)', padding: '34px 34px', boxSizing: 'border-box', fontSize: 10.5, lineHeight: 1.5, fontFamily: DOCFONT}}>
                    <div style={{fontSize: 15, fontWeight: 700, textAlign: 'center', marginBottom: 10}}>EPIKRIZ</div>
                    <p style={{margin: '0 0 6px'}}>Bemor Karimov Jasur Aliyevich, 45 yosh, 12-dekabr kuni shifoxonaga yotqizildi.</p>
                    <p style={{margin: '0 0 6px'}}>Tashxis: o‘tkir bronxit, o‘rta og‘ir daraja.</p>
                    <p style={{margin: 0}}>Davolash: paratsetamol 500 mg, kuniga 3 mahal, iliq suyuqlik, yotoq rejimi.</p>
                  </div>
                </div>
              </div>
            </Backstage>
          ) : null,
      };
    }
    case 'ctrl_w': {
      const t = R(f, 2, 12);
      return {
        docName: t > 0.6 ? 'Word' : 'Ariza.docx',
        hidePage: t,
        ribbonDim: t,
        words: t > 0.6 ? 0 : 58,
        content: (
          <>
            <H style={{textAlign: 'center'}}>ARIZA</H>
            <P>Shahrisabz tibbiyot texnikumi direktoriga 2-kurs talabasi tomonidan</P>
            <P>Menga 15-dekabr kuni oilaviy sababga ko‘ra javob berishingizni so‘rayman.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 16, 8)}>Hujjat yopildi, Word ochiq qoldi</Toast>,
      };
    }
    case 'ctrl_z': {
      const t = R(f, 2, 8);
      return {
        docName: 'Epikriz_2026.docx',
        hi: f >= 0 && f < 18 ? ['undo'] : [],
        content: (
          <>
            <H>EPIKRIZ</H>
            <P>Bemor Karimov Jasur Aliyevich, 45 yosh, 12-dekabr kuni shifoxonaga yotqizildi.</P>
            <P>
              Tashxis: o‘tkir{' '}
              <span style={{display: 'inline-block', maxWidth: t * 120, overflow: 'hidden', verticalAlign: 'bottom', whiteSpace: 'nowrap', background: flash(f, 4)}}>bronxit</span>
              {t < 0.5 ? <Caret /> : null}, o‘rta og‘ir daraja.
            </P>
          </>
        ),
        overlay: <Toast appear={R(f, 14, 8)}>“bronxit” joyiga qaytdi</Toast>,
      };
    }
    case 'ctrl_y': {
      const t = R(f, 2, 10);
      return {
        docName: 'Epikriz_2026.docx',
        hi: f >= 0 && f < 18 ? ['redo'] : [],
        content: (
          <>
            <p style={{margin: '0 0 18px', fontSize: lerp(20, 30, t), fontWeight: t > 0.4 ? 700 : 400, color: `rgb(${lerp(17, 43, t)},${lerp(17, 87, t)},${lerp(17, 154, t)})`, letterSpacing: t * 2}}>EPIKRIZ</p>
            <P>Bemor Karimov Jasur Aliyevich, 45 yosh, 12-dekabr kuni shifoxonaga yotqizildi.</P>
            <P>Tashxis: o‘tkir bronxit, o‘rta og‘ir daraja.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 16, 8)}>Sarlavha bezagi qaytdi</Toast>,
      };
    }
    case 'f4': {
      const items = ['Umumiy qon tahlili', 'Siydik tahlili', 'EKG', 'Rentgenografiya'];
      const fmt = [1, R(f, 2, 6), R(f, 32, 6), 0];
      const sel = [0, f < 22 ? 1 : 0, f >= 22 ? 1 : 0, 0];
      return {
        docName: 'Tekshiruvlar.docx',
        content: (
          <>
            <P style={{fontWeight: 700}}>Tekshiruvlar rejasi:</P>
            {items.map((x, i) => (
              <P key={x}>
                <Sel on={sel[i]}>
                  <span style={{color: `rgb(${lerp(17, 30, fmt[i])},${lerp(17, 90, fmt[i])},${lerp(17, 200, fmt[i])})`, fontWeight: fmt[i] > 0.4 ? 700 : 400}}>
                    {i + 1}. {x}
                  </span>
                </Sel>
              </P>
            ))}
          </>
        ),
        overlay: <Toast appear={R(f, 40, 8)}>Format takrorlandi</Toast>,
      };
    }
    case 'ctrl_f': {
      const w = R(f, 0, 10) * 270;
      const q = 'bemor'.slice(0, Math.max(0, Math.min(5, Math.floor((f - 6) / 2))));
      const hl = (at: number) => ({background: `rgba(255,228,92,${R(f, at, 4)})`, borderRadius: 3});
      return {
        docName: 'Kasallik_tarixi.docx',
        active: f >= 0 ? ['find'] : [],
        leftW: w,
        leftPane: (
          <div style={{padding: 14, fontFamily: FONT, fontSize: 15}}>
            <div style={{fontSize: 20, marginBottom: 10}}>Навигация</div>
            <div style={{border: `2px solid ${C.accent}`, padding: '5px 8px', borderRadius: 4, marginBottom: 8}}>
              🔍 {q}
              <Caret />
            </div>
            <div style={{color: '#555', marginBottom: 10, opacity: R(f, 18, 6)}}>Результаты: 3</div>
            {['…Bemor 12-dekabr…', '…shifokor bemorni…', '…bemor kartasiga…'].map((x, i) => (
              <div key={x} style={{padding: '6px 8px', borderBottom: '1px solid #e5e5e5', opacity: R(f, 18 + i * 4, 5), fontSize: 14}}>
                {x}
              </div>
            ))}
          </div>
        ),
        content: (
          <>
            <H>KASALLIK TARIXI</H>
            <P>
              <span style={hl(18)}>Bemor</span> 12-dekabr kuni qabul bo‘limiga murojaat qildi.
            </P>
            <P>
              Navbatchi shifokor <span style={hl(22)}>bemor</span>ni ko‘rikdan o‘tkazdi va tahlillar buyurdi.
            </P>
            <P>
              Barcha tavsiyalar <span style={hl(26)}>bemor</span> kartasiga yozildi.
            </P>
          </>
        ),
      };
    }
    case 'ctrl_h': {
      const d = R(f, 0, 8) * (1 - R(f, 44, 8));
      const rep = (at: number) => {
        const t = R(f, at, 6);
        return t < 0.5 ? (
          <Wavy>pasiyent</Wavy>
        ) : (
          <span style={{background: flash(f, at + 3), color: '#14772f', fontWeight: 600}}>bemor</span>
        );
      };
      return {
        docName: 'Kasallik_tarixi.docx',
        active: f >= 0 && f < 46 ? ['replace'] : [],
        content: (
          <>
            <H>KASALLIK TARIXI</H>
            <P>{rep(22)} 12-dekabr kuni qabul bo‘limiga murojaat qildi.</P>
            <P>Navbatchi shifokor {rep(25)}ni ko‘rikdan o‘tkazdi.</P>
            <P>Barcha tavsiyalar {rep(28)} kartasiga yozildi.</P>
          </>
        ),
        overlay:
          d > 0 ? (
            <Dialog title="Найти и заменить" x={430} y={250} w={420} appear={d}>
              <div style={{display: 'flex', gap: 16, marginBottom: 10, fontSize: 14}}>
                <span style={{color: '#777'}}>Найти</span>
                <span style={{borderBottom: `2px solid ${C.word}`, fontWeight: 600}}>Заменить</span>
                <span style={{color: '#777'}}>Перейти</span>
              </div>
              <div style={{display: 'grid', gridTemplateColumns: '100px 1fr', rowGap: 8, alignItems: 'center'}}>
                <span>Найти:</span>
                <span style={{border: '1px solid #bbb', padding: '3px 6px'}}>pasiyent</span>
                <span>Заменить на:</span>
                <span style={{border: '1px solid #bbb', padding: '3px 6px'}}>bemor</span>
              </div>
              <div style={{display: 'flex', justifyContent: 'flex-end', gap: 8, marginTop: 12, alignItems: 'center'}}>
                <span style={{flex: 1, color: '#178a3e', fontSize: 14, opacity: R(f, 30, 6)}}>Выполнено замен: 3</span>
                <DlgBtn primary pressed={R(f, 16, 3) * (1 - R(f, 21, 4))}>
                  Заменить все
                </DlgBtn>
              </div>
            </Dialog>
          ) : null,
      };
    }
    case 'f1': {
      const w = R(f, 0, 12) * 300;
      return {
        docName: 'Epikriz_2026.docx',
        content: <Epikriz />,
        rightW: w,
        rightPane: (
          <div style={{padding: 14, fontFamily: FONT, fontSize: 15}}>
            <div style={{fontSize: 22, marginBottom: 12, display: 'flex'}}>
              <span style={{flex: 1}}>Справка</span>✕
            </div>
            <div style={{border: '1px solid #bbb', padding: '6px 8px', borderRadius: 4, marginBottom: 14, color: '#777'}}>🔍 Поиск справки</div>
            {['Начало работы', 'Создание документа', 'Форматирование текста', 'Сохранение и печать', 'Сочетания клавиш'].map((x, i) => (
              <div key={x} style={{padding: '9px 6px', borderBottom: '1px solid #e5e5e5', color: C.word, opacity: R(f, 10 + i * 3, 5)}}>
                ▸ {x}
              </div>
            ))}
          </div>
        ),
        overlay: <Toast appear={R(f, 24, 8)}>Yordam paneli ochildi</Toast>,
      };
    }

    /* ================= FORMATLASH ================= */
    case 'ctrl_b': {
      const t = R(f, 1, 4);
      return {
        docName: 'Epikriz_2026.docx',
        active: f >= 0 ? ['B'] : [],
        content: (
          <>
            <H>EPIKRIZ</H>
            <P>
              <Sel on={1}>
                <span style={{fontWeight: t > 0.5 ? 700 : 400, display: 'inline-block', transform: `scale(${1 + 0.12 * Math.sin(t * Math.PI)})`}}>TASHXIS:</span>
              </Sel>{' '}
              o‘tkir respirator virusli infeksiya (O‘RVI), o‘rta og‘ir daraja.
            </P>
            <P>Davolash: yotoq rejimi, iliq suyuqlik, vitamin C.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 14, 8)}>Qalin (Ж) bo‘ldi</Toast>,
      };
    }
    case 'ctrl_i': {
      const t = R(f, 1, 8);
      return {
        docName: 'Retsept.docx',
        active: f >= 0 ? ['I'] : [],
        content: (
          <>
            <H>RETSEPT</H>
            <P>
              Rp.:{' '}
              <Sel on={1}>
                <span style={{display: 'inline-block', transform: `skewX(${-12 * t}deg)`, fontStyle: t > 0.95 ? 'italic' : 'normal'}}>Paracetamoli</span>
              </Sel>{' '}
              0,5
            </P>
            <P>D.t.d. N. 10 in tabulettis</P>
            <P>S. 1 tabletkadan kuniga 3 mahal.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 14, 8)}>Kursiv (К) bo‘ldi</Toast>,
      };
    }
    case 'ctrl_u': {
      const t = R(f, 2, 10);
      return {
        docName: 'Eslatma.docx',
        active: f >= 0 ? ['U'] : [],
        content: (
          <>
            <H>BEMORGA ESLATMA</H>
            <P>
              <Sel on={1}>
                <span style={{position: 'relative', display: 'inline-block'}}>
                  Muhim eslatma:
                  <span style={{position: 'absolute', left: 0, bottom: 2, height: 2.5, width: `${t * 100}%`, background: '#111'}} />
                </span>
              </Sel>{' '}
              dori ovqatdan keyin ichiladi.
            </P>
            <P>Kun davomida 2 litr suv iching.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 16, 8)}>Tagiga chiziq (Ч) tortildi</Toast>,
      };
    }
    case 'ctrl_e': {
      const t = R(f, 2, 14);
      return {
        docName: 'Ariza.docx',
        active: f >= 0 ? ['center'] : [],
        content: (
          <>
            <AlignLine from={0} to={0.5} p={t} style={{marginBottom: 18}}>
              <Sel on={1}>
                <span style={{fontSize: 28, fontWeight: 700}}>ARIZA</span>
              </Sel>
            </AlignLine>
            <P>Menga 15-dekabr kuni oilaviy sababga ko‘ra darsdan javob berishingizni so‘rayman.</P>
            <div style={{position: 'absolute', left: '50%', top: 40, bottom: 40, borderLeft: `2px dashed rgba(91,147,255,${0.7 * R(f, 0, 6) * (1 - R(f, 30, 10))})`}} />
          </>
        ),
        overlay: <Toast appear={R(f, 18, 8)}>Sarlavha markazda</Toast>,
      };
    }
    case 'ctrl_l': {
      const t = R(f, 2, 14);
      const lines = ['Qabul bo‘limi navbatchi hamshirasi', 'Bemor harorati: 37,8 °C', 'Qon bosimi: 120/80 mm sim. ust.'];
      return {
        docName: 'Qayd.docx',
        active: f >= 0 ? ['left'] : [],
        content: (
          <>
            <H>QAYD VARAQASI</H>
            {lines.map((x) => (
              <AlignLine key={x} from={1} to={0} p={t} style={{marginBottom: 8}}>
                <Sel on={1}>{x}</Sel>
              </AlignLine>
            ))}
          </>
        ),
        overlay: <Toast appear={R(f, 18, 8)}>Chapga tekislandi</Toast>,
      };
    }
    case 'ctrl_r': {
      const t = R(f, 2, 14);
      return {
        docName: 'Ariza.docx',
        active: f >= 0 ? ['right'] : [],
        content: (
          <>
            <H style={{textAlign: 'center'}}>ARIZA</H>
            <P>Menga 15-dekabr kuni oilaviy sababga ko‘ra darsdan javob berishingizni so‘rayman.</P>
            <div style={{height: 30}} />
            <AlignLine from={0} to={1} p={t} style={{marginBottom: 6}}>
              <Sel on={1}>Sana: 12.12.2026</Sel>
            </AlignLine>
            <AlignLine from={0} to={1} p={t}>
              <Sel on={1}>Imzo: ____________</Sel>
            </AlignLine>
          </>
        ),
        overlay: <Toast appear={R(f, 18, 8)}>O‘ng chetga o‘tdi</Toast>,
      };
    }
    case 'ctrl_j': {
      const t = R(f, 2, 12);
      const txt =
        'Shahrisabz tibbiyot texnikumida talabalar zamonaviy axborot texnologiyalarini chuqur o‘rganmoqdalar. Bu ko‘nikmalar shifoxonalarda elektron tibbiy kartalar bilan ishlashda katta yordam beradi.';
      const g = R(f, 0, 6) * (1 - R(f, 36, 10));
      return {
        docName: 'Maqola.docx',
        active: f >= 0 ? ['justify'] : [],
        content: (
          <>
            <H>KIRISH</H>
            <div style={{position: 'relative'}}>
              <p style={{margin: 0, textAlign: 'left', opacity: 1 - t, background: 'rgba(0,120,215,.3)'}}>{txt}</p>
              <p style={{margin: 0, textAlign: 'justify', opacity: t, position: 'absolute', inset: 0, background: 'rgba(0,120,215,.3)'}}>{txt}</p>
              <div style={{position: 'absolute', left: -6, top: -6, bottom: -6, borderLeft: `2px dashed rgba(229,72,77,${g})`}} />
              <div style={{position: 'absolute', right: -6, top: -6, bottom: -6, borderLeft: `2px dashed rgba(229,72,77,${g})`}} />
            </div>
          </>
        ),
        overlay: <Toast appear={R(f, 16, 8)}>Ikki chet teng</Toast>,
      };
    }

    /* ================= TAHRIRLASH ================= */
    case 'ctrl_c': {
      const t = R(f, 2, 16);
      return {
        docName: 'Retsept.docx',
        active: f >= 0 && f < 24 ? ['copy'] : [],
        content: (
          <>
            <H>DORILAR</H>
            <P>
              <Sel on={1}>Paratsetamol 500 mg</Sel>
            </P>
            <P>Ambroksol 30 mg</P>
            <P>Vitamin C 500 mg</P>
          </>
        ),
        overlay: (
          <>
            <Clipboard count={f >= 18 ? 1 : 0} glow={R(f, 16, 3) * (1 - R(f, 24, 10))} item={f >= 18 ? 'Paratsetamol 500 mg' : undefined} />
            <Ghost t={t} from={[PAGE_LEFT + 64, 22 + 54 + 60]} to={[620, 60]} text="Paratsetamol 500 mg" />
            <Toast appear={R(f, 22, 8)}>Asl matn joyida, nusxa buferda</Toast>
          </>
        ),
      };
    }
    case 'ctrl_x': {
      const t = R(f, 2, 16);
      const c = R(f, 2, 10);
      return {
        docName: 'Reja.docx',
        active: f >= 0 && f < 24 ? ['cut'] : [],
        content: (
          <>
            <H>DAVOLASH REJASI</H>
            <P>1-bo‘lim: Shikoyatlar</P>
            <div style={{maxHeight: (1 - c) * 44, opacity: 1 - c, overflow: 'hidden'}}>
              <P>
                <Sel on={1}>2-bo‘lim: Davolash</Sel>
              </P>
            </div>
            <P>3-bo‘lim: Tavsiyalar</P>
          </>
        ),
        overlay: (
          <>
            <Clipboard count={f >= 18 ? 1 : 0} glow={R(f, 16, 3) * (1 - R(f, 24, 10))} item={f >= 18 ? '2-bo‘lim: Davolash' : undefined} />
            <Ghost t={t} from={[PAGE_LEFT + 64, 22 + 54 + 60 + 44]} to={[620, 60]} text="2-bo‘lim: Davolash" />
            <Toast appear={R(f, 22, 8)}>Satr kesildi va buferda</Toast>
          </>
        ),
      };
    }
    case 'ctrl_v': {
      const t = R(f, 2, 16);
      const show = R(f, 16, 6);
      return {
        docName: 'Retsept.docx',
        active: f >= 0 && f < 24 ? ['paste'] : [],
        content: (
          <>
            <H>TAVSIYA</H>
            <P>Tavsiya etilgan dori:</P>
            <P>
              <span style={{display: 'inline-block', maxWidth: show * 300, overflow: 'hidden', whiteSpace: 'nowrap', verticalAlign: 'bottom', background: flash(f, 18)}}>Paratsetamol 500 mg</span>
              <Caret />
            </P>
            <P>Qabul: kuniga 3 mahal, ovqatdan keyin.</P>
          </>
        ),
        overlay: (
          <>
            <Clipboard count={1} glow={R(f, 0, 3) * (1 - R(f, 8, 8))} item="Paratsetamol 500 mg" />
            <Ghost t={t} from={[640, 60]} to={[PAGE_LEFT + 64, 22 + 54 + 60 + 44]} text="Paratsetamol 500 mg" />
            <Toast appear={R(f, 22, 8)}>Matn kursor joyiga qo‘yildi</Toast>
          </>
        ),
      };
    }
    case 'ctrl_a': {
      const s = (i: number) => R(f, 1 + i * 2, 3);
      return {
        docName: 'Epikriz_2026.docx',
        active: f >= 0 ? ['selall'] : [],
        content: (
          <>
            <H>
              <Sel on={s(0)}>EPIKRIZ</Sel>
            </H>
            <P>
              <Sel on={s(1)}>Bemor Karimov Jasur Aliyevich, 45 yosh, 12-dekabr kuni shifoxonaga yotqizildi.</Sel>
            </P>
            <P>
              <Sel on={s(2)}>Tashxis: o‘tkir bronxit, o‘rta og‘ir daraja.</Sel>
            </P>
            <P>
              <Sel on={s(3)}>Davolash: paratsetamol 500 mg, kuniga 3 mahal, iliq suyuqlik, yotoq rejimi.</Sel>
            </P>
            <P>
              <Sel on={s(4)}>Shifokor: ____________</Sel>
            </P>
          </>
        ),
        overlay: <Toast appear={R(f, 16, 8)}>Butun hujjat belgilandi</Toast>,
      };
    }
    case 'ctrl_bs': {
      const t = R(f, 1, 5);
      return {
        docName: 'Qayd.docx',
        content: (
          <>
            <H>QAYD</H>
            <P>
              Bemorning holati{' '}
              <span style={{display: 'inline-block', maxWidth: (1 - t) * 160, opacity: 1 - t, overflow: 'hidden', whiteSpace: 'nowrap', verticalAlign: 'bottom', background: `rgba(229,72,77,${0.25 * R(f, 0, 2)})`}}>
                <Wavy>yuqoriiiii</Wavy>
              </span>
              <Caret />
            </P>
            <P>Harorat 36,7 °C, qon bosimi me’yorda.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 12, 8)}>Butun so‘z bir zarbada o‘chdi</Toast>,
      };
    }
    case 'ctrl_enter': {
      const t = R(f, 4, 18);
      return {
        docName: 'Hisobot.docx',
        page: f >= 4 ? 'Страница 2 из 2' : 'Страница 1 из 1',
        scrollY: t * 520,
        content: (
          <>
            <H>HISOBOT</H>
            <P>1-bo‘lim. Bo‘lim faoliyati: 2026-yil davomida 1 240 nafar bemor qabul qilindi.</P>
            <P>
              Ulardan 980 nafari ambulator sharoitda davolandi.
              {f < 4 ? <Caret /> : null}
            </P>
            <div style={{position: 'absolute', left: 64, right: 64, bottom: 30, borderTop: '1.5px dashed #9ab', textAlign: 'center', fontSize: 13, color: '#678', fontFamily: FONT, opacity: R(f, 0, 4)}}>
              ··········· Разрыв страницы ···········
            </div>
          </>
        ),
        pages: [
          <>
            <Caret />
            <div style={{position: 'absolute', top: 14, right: 20, fontFamily: FONT, fontSize: 14, color: C.word, fontWeight: 700, opacity: R(f, 16, 6)}}>2-sahifa</div>
          </>,
        ],
        overlay: <Toast appear={R(f, 22, 8)}>Toza 2-sahifa ochildi</Toast>,
      };
    }

    /* ================= SICHQONCHA ================= */
    case 'm_click': {
      const m = move(f, -300, 140);
      const after = f >= 0;
      return {
        docName: 'Epikriz_2026.docx',
        content: (
          <>
            <H>EPIKRIZ</H>
            <P>
              {!after ? <Caret /> : null}Bemor Karimov Jasur Aliyevich 12-dekabr kuni{' '}
              <Target ptr={<Pointer x={m.x} y={m.y} f={f} clicks={[0]} />}>{after ? <Caret /> : null}</Target>
              shifoxonaga yotqizildi.
            </P>
            <P>Tashxis: o‘tkir bronxit, o‘rta og‘ir daraja.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 10, 8)}>Kursor shu nuqtaga o‘tdi</Toast>,
      };
    }
    case 'm_dbl': {
      const m = move(f, 260, 160, 40, 6);
      return {
        docName: 'Tahlil.docx',
        content: (
          <>
            <H>TAHLIL NATIJALARI</H>
            <P>
              Laboratoriya{' '}
              <Target ptr={<Pointer x={m.x} y={m.y} f={f} clicks={[0, 6]} />}>
                <Sel on={R(f, 6, 3)}>diagnostika</Sel>
              </Target>{' '}
              natijalari tayyor bo‘ldi.
            </P>
            <P>Gemoglobin: 128 g/l, leykotsitlar: 7,2.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 14, 8)}>Faqat bitta so‘z belgilandi</Toast>,
      };
    }
    case 'm_tpl': {
      const m = move(f, 320, 200, 120, 6);
      const on = R(f, 12, 3);
      return {
        docName: 'Epikriz_2026.docx',
        content: (
          <>
            <H>EPIKRIZ</H>
            <P>
              <Sel on={on}>
                Bemor Karimov Jasur Aliyevich, 45 yosh,{' '}
                <Target ptr={<Pointer x={m.x} y={m.y} f={f} clicks={[0, 6, 12]} />}>12-dekabr</Target> kuni shifoxonaga yotqizildi. Ahvoli o‘rta og‘ir.
              </Sel>
            </P>
            <P>Tashxis: o‘tkir bronxit, o‘rta og‘ir daraja.</P>
            <P>Davolash: paratsetamol 500 mg, kuniga 3 mahal.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 18, 8)}>Butun abzats belgilandi</Toast>,
      };
    }
    case 'm_line': {
      const m = move(f, 200, 140, -26, 14);
      const lines = ['Ism-familiya: Karimov Jasur', 'Yoshi: 45', 'Qon guruhi: II (A) Rh+', 'Allergiya: yo‘q'];
      return {
        docName: 'Karta.docx',
        content: (
          <>
            <H>BEMOR KARTASI</H>
            {lines.map((x, i) => (
              <div key={x} style={{position: 'relative', marginBottom: 8}}>
                {i === 1 ? <Pointer x={m.x} y={m.y} f={f} clicks={[0]} kind={m.x < 0 ? 'right' : 'arrow'} /> : null}
                <Sel on={i === 1 ? R(f, 0, 3) : 0} style={{display: 'block'}}>
                  {x}
                </Sel>
              </div>
            ))}
            <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: 60, background: `rgba(255,228,92,${0.25 * R(f, -12, 6) * (1 - R(f, 20, 10))})`}} />
          </>
        ),
        overlay: <Toast appear={R(f, 10, 8)}>2-qator to‘liq belgilandi</Toast>,
      };
    }
    case 'm_shift': {
      const m = move(f, -380, 80, 70, 4);
      const on = R(f, 0, 4);
      return {
        docName: 'Epikriz_2026.docx',
        content: (
          <>
            <H>EPIKRIZ</H>
            <P>
              Kecha{' '}
              <Sel on={on}>
                {f < 0 ? <Caret /> : null}
                bemorning qon tahlili, siydik tahlili va EKG natijalari{' '}
                <Target ptr={<Pointer x={m.x} y={m.y} f={f} clicks={[0]} />}>tayyor</Target>
              </Sel>{' '}
              bo‘ldi.
            </P>
            <P>Shifokor xulosasi keyingi sahifada.</P>
          </>
        ),
        overlay: <Toast appear={R(f, 10, 8)}>Ikki nuqta oralig‘i belgilandi</Toast>,
      };
    }
    case 'm_ctrl': {
      const m = move(f, 280, 180, 40, 6);
      const on = R(f, 0, 4);
      return {
        docName: 'Epikriz_2026.docx',
        content: (
          <>
            <H>EPIKRIZ</H>
            <P>
              Bemor 12-dekabr kuni yotqizildi.{' '}
              <Sel on={on}>
                Unga <Target ptr={<Pointer x={m.x} y={m.y} f={f} clicks={[0]} />}>paratsetamol</Target> va iliq suyuqlik buyurildi.
              </Sel>{' '}
              Ahvoli yaxshilanmoqda.
            </P>
          </>
        ),
        overlay: <Toast appear={R(f, 10, 8)}>Faqat 2-gap belgilandi</Toast>,
      };
    }
    case 'm_scroll': {
      const t = R(f, 0, 44);
      const rows = Array.from({length: 22}, (_, i) => `${i + 1}. Bemor ${['Aliyev', 'Karimova', 'Toshev', 'Rahimova', 'Nazarov', 'Sobirova'][i % 6]} — palata ${(i % 8) + 1}, holati barqaror.`);
      return {
        docName: 'Bemorlar_royxati.docx',
        scrollY: t * 520,
        scrollThumb: t * 0.75,
        page: t > 0.5 ? 'Страница 2 из 2' : 'Страница 1 из 2',
        content: (
          <>
            <H>BEMORLAR RO‘YXATI</H>
            {rows.map((r) => (
              <P key={r} style={{margin: '0 0 6px', fontSize: 18}}>
                {r}
              </P>
            ))}
          </>
        ),
        overlay: <Toast appear={R(f, 34, 8)}>Hujjat pastga surildi</Toast>,
      };
    }
    case 'm_zoom': {
      const t = R(f, 0, 30);
      const z = Math.round(lerp(100, 150, t) / 10) * 10;
      return {
        docName: 'Epikriz_2026.docx',
        zoom: z,
        pageScale: lerp(1, 1.5, t),
        content: <Epikriz />,
        overlay: <Toast appear={R(f, 30, 8)}>Masshtab: 150% (shrift o‘zgarmadi)</Toast>,
      };
    }
  }
  return {docName: 'Документ1', content: <Caret />};
};

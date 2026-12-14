"""variants.tsx ichida ctrl_o, ctrl_s, ctrl_p qismlarini Word 2021 Backstage ko'rinishiga almashtiradi."""
import io, os, re

P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "word", "variants.tsx")
s = io.open(P, encoding="utf-8").read()

CTRL_O = r"""    case 'ctrl_o': {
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
"""

CTRL_S = r"""    case 'ctrl_s': {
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
"""

CTRL_P = r"""    case 'ctrl_p': {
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
"""


def replace_case(src, name, new):
    start = src.index(f"    case '{name}': {{")
    m = re.compile(r"\n    case '|\n    /\* =====").search(src, start + 10)
    return src[:start] + new + src[m.start() + 1:]


s = replace_case(s, "ctrl_o", CTRL_O)
s = replace_case(s, "ctrl_s", CTRL_S)
s = replace_case(s, "ctrl_p", CTRL_P)
s = s.replace(
    "import {Caret, Dialog, DlgBtn, PAGE_LEFT, Pointer, Sel, Toast, WordState} from './Word';",
    "import {Backstage, Caret, Dialog, DlgBtn, PAGE_LEFT, Pointer, Sel, Toast, WordState} from './Word';",
)
s = s.replace("import {C, FONT, R, lerp} from '../theme';", "import {C, DOCFONT, FONT, R, lerp} from '../theme';")
io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("ok")

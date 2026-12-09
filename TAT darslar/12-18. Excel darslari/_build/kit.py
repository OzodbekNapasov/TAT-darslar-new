"""HTML yordamchilari: 13-18-darslar sahifalarini yig'ish (kit.page)."""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
VC = ["#22c55e", "#38bdf8", "#f59e0b", "#f43f5e"]
ICON_GRID = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="3" x2="9" y2="21"/></svg>'
ICON_CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 11 12 14 22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>'
ICON_CLOCK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>'
ICON_OK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11l3 3L22 4"/></svg>'
ICON_CHAT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'


# ------------------------------------------------------------------ kichik elementlar
def K(combo):
    """'Ctrl+Shift+L' -> <span class="key-cap">Ctrl</span>+..."""
    return "+".join(f'<span class="key-cap">{escape(p)}</span>' for p in combo.split("+"))


def crumb(*parts):
    return '<span class="crumb">' + " › ".join(f"<b>{p}</b>" for p in parts) + "</span>"


def sub(title, icon=""):
    return f'<h3 class="sub-title">{icon} {title}</h3>'


def callout(html, warn=False):
    return f'<div class="callout{" warn" if warn else ""} xc"><b>{html[0]}</b> {html[1]}</div>' if isinstance(html, tuple) \
        else f'<div class="callout{" warn" if warn else ""} xc">{html}</div>'


def table(headers, rows):
    th = "".join(f"<th>{h}</th>" for h in headers)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-container"><table class="ext-table"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def fig(img, cap):
    return (f'<figure class="xshot"><img src="./images/{img}" alt="{escape(re.sub("<[^>]+>", "", cap))}" loading="lazy" '
            f'width="1180" height="700"><figcaption>{cap}</figcaption></figure>')


def figs(*items):
    return '<div class="xshot-2">' + "".join(fig(i, c) for i, c in items) + "</div>"


def opcard(icon, color, title, rows):
    """rows: [(klass 'mouse'|'keys', label, html)]"""
    r = "".join(f'<div class="op-row"><span class="op-label {k}">{l}</span><span>{t}</span></div>' for k, l, t in rows)
    return f'<div class="op-card"><div class="op-head"><div class="card-icon {color}">{icon}</div><h4>{title}</h4></div>{r}</div>'


def grid2(*cards):
    return '<div class="grid-2">' + "".join(cards) + "</div>"


def terms(items):
    """items: [(ikon, nom, inglizcha, matn)]"""
    h = "".join(f'<div class="xl-term"><div class="xl-term-ic">{i}</div><h4>{n}</h4><div class="xl-en">{e}</div><p>{t}</p></div>'
                for i, n, e, t in items)
    return f'<div class="xl-terms">{h}</div>'


# ------------------------------------------------------------------ interaktiv komponentlar
def xz(slides, w=1180, h=700, label=""):
    """Haqiqiy skrinshot ustida yaqinlashtirib tushuntirish. slides: [{img, rect, t, en, h}]"""
    data = json.dumps({"w": w, "h": h, "slides": slides}, ensure_ascii=False).replace("</", "<\\/")
    first = slides[0]["img"]
    return f'''<div class="xz">
<div class="xz-bar">
  <button type="button" class="nav-btn xz-prev" title="Oldingi (←)">◀ Oldingi</button>
  <span class="xz-count">Tanlanmagan</span>
  <button type="button" class="nav-btn nav-btn-primary xz-next" title="Keyingi (→)">Keyingi ▶</button>
  <span class="xz-sep"></span>
  <label class="xz-tog"><input type="checkbox" class="xz-zoom" checked> 🔍 Yaqinlashtirish</label>
  <button type="button" class="nav-btn xz-all" title="Butun rasm (0)">⤢ Butun rasm</button>
  <button type="button" class="nav-btn xz-full" title="To‘liq ekran (F)">⛶ To‘liq ekran</button>
</div>
<div class="xw-layout">
<div class="xz-stage"><div class="xs-wrap"><img src="./images/{first}" alt="{escape(label or 'Haqiqiy Excel skrinshoti')}" width="{w}" height="{h}"></div></div>
<div class="xw-info"><h4>Rasmning qismini bosing</h4><p>Bu — <b>haqiqiy Excel</b> oynasi (rus tilidagi interfeys). Qizil raqamli joyni bosing yoki <b>Keyingi ▶</b> bilan birma-bir ko‘ring — tanlangan qism <b>kattalashib</b> ko‘rsatiladi. Qayta bossangiz — butun rasm.</p><p class="xz-keys">Klaviatura: <span class="key-cap">←</span> <span class="key-cap">→</span> qadamlar, <span class="key-cap">0</span> butun rasm, <span class="key-cap">F</span> to‘liq ekran, <span class="key-cap">Esc</span> chiqish.</p></div>
</div>
<div class="xw-legend"></div>
<script type="application/json" class="xz-data">{data}</script>
</div>'''


def xc(img_a, img_b, label_a="Oldin", label_b="Keyin", cap=""):
    """Oldin/keyin: ikkita haqiqiy skrinshot, sudraladigan chiziq."""
    return f'''<figure class="xc" style="--p:50%"><div class="xc-stage">
<img class="xc-a" src="./images/{img_a}" alt="{label_a}" loading="lazy" width="1180" height="700">
<img class="xc-b" src="./images/{img_b}" alt="{label_b}" loading="lazy" width="1180" height="700">
<span class="xc-tag xc-tag-a">{label_a}</span><span class="xc-tag xc-tag-b">{label_b}</span><span class="xc-line"></span></div>
<div class="xc-ctrl"><button type="button" class="nav-btn" data-to="100">◀ {label_a}</button><input type="range" class="xc-range" min="0" max="100" value="50" aria-label="Oldin va keyin"><button type="button" class="nav-btn" data-to="0">{label_b} ▶</button></div>
<figcaption>{cap}</figcaption></figure>'''


def quiz(items, title="10 ta savol", sub_text="Javobni bosing — darhol to‘g‘ri yoki noto‘g‘ri ekani va izohi chiqadi."):
    data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    return f'''<div class="xq">
  <div class="xq-top"><span class="xq-step">1 / {len(items)}</span><span class="xq-bar"><i class="xq-fill"></i></span><span class="xq-ball">0 ball</span></div>
  <div class="xq-q"></div><div class="xq-opts"></div><div class="xq-exp"></div>
  <div class="xq-nav"><button type="button" class="nav-btn nav-btn-primary xq-next" disabled>Keyingi savol →</button></div>
  <script type="application/json" class="xq-data">{data}</script>
</div>'''


def fxgame(items):
    """items: [{q, a:[javoblar], hint, exp}]"""
    data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    return f'''<div class="xfx">
  <div class="xfx-top"><b>Formulani o‘zingiz yozing</b><span class="xfx-score">0 ball</span></div>
  <div class="xfx-task"></div>
  <div class="xfx-row"><span class="xw-fx">fx</span><input type="text" class="xfx-input" value="=" autocomplete="off" spellcheck="false" aria-label="Formula"><button type="button" class="nav-btn nav-btn-primary xfx-check">Tekshirish</button><button type="button" class="nav-btn xfx-next" disabled>Keyingi →</button></div>
  <div class="xfx-res"></div>
  <script type="application/json" class="xfx-data">{data}</script>
</div>'''


# ------------------------------------------------------------------ bo'limlar
def sec(sid, title, desc, inner, teacher=False, style=""):
    cls = "section-block teacher-only" if teacher else "section-block"
    tag = "@@N@@" + (" • Faqat o‘qituvchi" if teacher else "")
    st = f' style="{style}"' if style else ""
    return (f'<section id="{sid}" class="{cls}"{st}>\n<div class="section-head">\n<span class="section-num">{tag}</span>\n'
            f'<h2 class="section-title">{title}</h2>\n<p class="section-desc">{desc}</p>\n</div>\n{inner}\n</section>\n')


def trainer_section(mod):
    inner = quiz(mod.QUIZ)
    return sec("sec-train", "Trenajyor: o‘zingizni tekshiring", f"{len(mod.QUIZ)} ta savol. Javobni bosing — darhol to‘g‘ri yoki noto‘g‘ri ekani va izohi chiqadi.", inner)


def practice_section(mod):
    P = mod.PRACTICE
    n = mod.N
    vars_html = ""
    for i, (title, cols, sheet) in enumerate(P["vars"]):
        sh = f'<span class="xp-sheet">{sheet}</span>' if sheet else ""
        vars_html += (f'<div class="xp-var" style="--vc:{VC[i]}"><div class="xp-num">{i + 1}</div><div><h4>{title}</h4>'
                      f'<p>{cols}</p>{sh}</div></div>')
    pdf = f"./{n}-dars - variantlar (talabaga).pdf"
    htm = f"./{n}-dars - variantlar (talabaga).html"
    key = f"./{n}-dars - javoblar (o'qituvchi).xlsx"
    start = f"./{n}-dars - boshlang'ich fayl (talabaga).xlsx"
    links = (f'<a href="{pdf}" class="nav-btn nav-btn-primary" target="_blank"><span>Variantlar — PDF (chop etish uchun)</span></a>'
             f'<a href="{htm}" class="nav-btn" target="_blank"><span>Variantlarni brauzerda ochish</span></a>')
    if P.get("start"):
        links += f'<a href="{start}" class="nav-btn nav-btn-primary" download><span>Boshlang‘ich fayl (.xlsx, talabaga)</span></a>'
    links += f'<a href="{key}" class="nav-btn teacher-only" download><span>O‘qituvchi kaliti (tayyor .xlsx)</span></a>'
    steps = "".join(f'<label><input type="checkbox"> <span>{s}</span></label>\n  ' for s in P["steps"])
    rub = table(["Mezon", "Ball", "Qanday tekshiriladi"], P["rubric"])
    head = P.get("intro") or (f'Har bir talaba o‘z variantidagi vazifani Excel’da <strong>aynan namunadagidek</strong> bajaradi. Varaqcha A4 ning yarmida: '
                              f'bitta A4 dan ikki talaba uchun variant chiqadi (qirqish chizig‘i ✂ bo‘yicha). Vaqt: <b>{P.get("minutes", 25)} daqiqa</b>.')
    inner = f'''<div class="xp-vars">{vars_html}</div>
<div class="var-all">{links}</div>
{P.get("before", "")}
{sub("Bajarish tartibi — bajarganingizni belgilang", ICON_CHECK)}
<div class="xp-steps" id="xp-steps">
  {steps}</div>
<div class="xp-progress"><span class="xq-bar"><i id="xp-fill"></i></span><b id="xp-count">0 / {len(P["steps"])}</b></div>
{sub(f"Ish qanday baholanadi? ({P.get('ball', 5)} ball)", ICON_OK)}
{rub}'''
    return sec("sec-practice", P.get("title", f"Amaliy ish: {len(P['vars'])} variant"), head, inner)


def teacher_sections(mod):
    T = mod.TEACHER
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in T["plan"])
    plan = (f'<div class="table-container"><table class="ext-table plan-table"><thead><tr><th>Daqiqa</th><th>Blok</th>'
            f'<th>O‘qituvchi nima qiladi</th><th>Talaba nima qiladi</th></tr></thead><tbody>{rows}</tbody></table></div>')
    say = "".join(f'<div class="say-box"><h4>{h}</h4><ul>' + "".join(f"<li>{li}</li>" for li in lis) + "</ul></div>\n" for h, lis in T["say"])
    out = sec("sec-plan", "Darsni qanday o‘tkazish: reja va tushuntirish", T["plan_intro"], plan + say, teacher=True)
    cards = "".join(
        opcard(c[1], c[2], c[0], c[3]) for c in T["check"])
    out += sec("sec-check", "Ishlarni tekshirish va baholash", T["check_intro"], grid2(cards) if cards else "", teacher=True)
    qa_inner = ('<div class="qa-toolbar"><span class="qa-count" id="qa-count">ta savol</span>\n'
                '<button type="button" class="nav-btn" id="qa-toggle" onclick="toggleAllAnswers()"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" '
                'stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>'
                '<span>Barcha javoblarni ochish</span></button></div>\n<div class="qa-list" id="qa-list"></div>')
    out += sec("sec-qa", "Nazorat savollari va javoblari", "Savol ustiga bosing, javobi ochiladi. Avval javobni o‘zingiz eslashga harakat qiling, so‘ng tekshiring.",
               qa_inner, teacher=True, style="margin-bottom: 1rem;")
    return out


# ------------------------------------------------------------------ sahifa
def page(mod):
    n = mod.N
    sections = list(mod.SECTIONS)  # (id, chip, title, desc, inner)
    body_secs = "".join(sec(s[0], s[2], s[3], s[4]) for s in sections)
    body_secs += trainer_section(mod) + practice_section(mod) + teacher_sections(mod)
    cnt = [0]

    def num(_m):
        cnt[0] += 1
        return f"{cnt[0]}-Qism"
    body_secs = re.sub(r"@@N@@", num, body_secs)

    chips = [(s[0], s[1], "", False) for s in sections]
    chips += [("sec-train", "Trenajyor", "", False), ("sec-practice", f"Amaliy ish: {len(mod.PRACTICE['vars'])} variant", " chip-practice", False),
              ("sec-plan", "Dars rejasi", "", True), ("sec-check", "Tekshirish", "", True), ("sec-qa", "Savol-javob", "", True)]
    icons = {"sec-practice": ICON_CHECK, "sec-train": ICON_CHECK, "sec-plan": ICON_CLOCK, "sec-check": ICON_OK, "sec-qa": ICON_CHAT}
    chip_html = ""
    for i, (sid, label, cls, tch) in enumerate(chips):
        chip_html += (f'<a href="#{sid}" class="hero-chip{cls}{" teacher-only" if tch else ""}">{icons.get(sid, ICON_GRID)} {i + 1}. {label}</a>\n')

    nav_arrow = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>'
    back = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>'
    badge_ic = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="3" y1="15" x2="21" y2="15"/><line x1="9" y1="3" x2="9" y2="21"/></svg>'

    common_js = (HERE / "common.js").read_text(encoding="utf-8")
    qa_json = json.dumps(mod.QA, ensure_ascii=False).replace("</", "<\\/")
    lesson_js = getattr(mod, "JS", "")
    return f'''<body>

  <!-- MUQOVA -->
  <div class="splash-overlay" id="splash" onclick="scrollToLesson()">
    <div class="splash-content">
      <div class="splash-kicker">{mod.KICKER}</div>
      <h1 class="splash-title">{mod.SPLASH}</h1>
      <p class="splash-date" id="splash-date-text">Bugun</p>
    </div>
  </div>

  <!-- YUQORI MENYU -->
  <header class="top-nav" id="lesson-start">
    <div class="container">
      <div class="nav-inner">
        <a href="../../index.html" class="nav-brand" title="Bosh Mundarijaga qaytish">
          <div class="nav-logo-box"><img src="./images/excel.svg" alt=""></div>
          <div class="nav-title-block">
            <h1>{n}-Dars: {mod.NAV}</h1>
            <p>Shahrisabz Tibbiyot Texnikumi • Hamshiralik ishi</p>
          </div>
        </a>
        <div class="nav-actions">
          <a href="../../index.html" class="nav-btn">{back}<span>Mundarija</span></a>
          <a href="#sec-practice" class="nav-btn nav-btn-primary"><span>Amaliy ish</span>{nav_arrow}</a>
        </div>
      </div>
    </div>
  </header>

  <!-- HERO -->
  <div class="hero">
    <div class="container">
      <div class="hero-badge-row">
        <span class="hero-badge">{badge_ic} {n}-Dars • Excel {n - 11}-dars</span>
        <span class="hero-date" id="hero-live-date">Bugun</span>
      </div>
      <h1 class="hero-title">{mod.H1}</h1>
      <p class="hero-desc">{mod.HERO}</p>
      <div class="hero-quick-links">
{chip_html}      </div>
    </div>
  </div>

  <main>
    <div class="container">
{body_secs}
    </div>
  </main>

  <div class="xlb" id="xlb" hidden><img alt=""><p></p></div>

  <!-- FOOTER -->
  <footer>
    <div class="container">
      <div class="footer-inner">
        <div><strong>Shahrisabz Tibbiyot Texnikumi</strong> — Tibbiyotda axborot texnologiyalari fani</div>
        <div><span>100% Offline rejim • {n}-Dars</span> • <a href="../../index.html">Mundarija</a></div>
      </div>
    </div>
  </footer>

  <script>
    window.LESSON = {{ id: "{n}", key: "tat-{n}-qadamlar" }};
    var QA = {qa_json};
{common_js}
{lesson_js}
  </script>
</body>
</html>
'''

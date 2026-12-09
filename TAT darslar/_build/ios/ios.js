/* TAT darslari: iOS qatlami (rejim, navigatsiya paneli, katta sarlavha, bo'limlar varag'i).
   Manba: _build/ios/ios.js. Sahifaga <head> ichida inline joylanadi; sozlama window.TAT_IOS dan olinadi. */
(function () {
  var C = window.TAT_IOS || {};
  var d = document.documentElement;
  var KEY = 'tat-ios-theme';
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  d.setAttribute('data-ios', '');
  if (C.pal) d.setAttribute('data-ios-pal', C.pal);  // sahifaning eski palitrasi (masalan 'slate': --bg, --card, --text)

  function mode() { try { return localStorage.getItem(KEY) || 'system'; } catch (e) { return 'system'; } }
  function resolved() { var m = mode(); return m === 'system' ? (mq && mq.matches ? 'dark' : 'light') : m; }
  function apply() {
    var t = resolved();
    d.setAttribute('data-theme', t);
    d.classList.toggle('dark', t === 'dark');
    d.classList.toggle('light', t === 'light');
    d.style.colorScheme = t;
    /* Next.js darslari (1-4) va 5-dars o'z kalitini o'qiydi: ular ham shu rejimga moslanadi */
    try { localStorage.setItem('tat-theme', t); localStorage.setItem('tat_theme', t); } catch (e) {}
    return t;
  }
  apply();
  /* boshqa skript (yoki Next.js/React qayta chizishi) data-theme, data-ios yoki nav'ni o'chirsa, qaytariladi */
  var built = false, pending = 0;
  function ensure() {
    pending = 0;
    if (!d.hasAttribute('data-ios')) d.setAttribute('data-ios', '');
    if (C.pal && !d.hasAttribute('data-ios-pal')) d.setAttribute('data-ios-pal', C.pal);
    if (d.getAttribute('data-theme') !== resolved()) apply();
    if (built && document.body && !C.noNav && !document.getElementById('ios-nav')) {
      document.querySelectorAll('#ios-head, .ios-dim, .ios-menu, .ios-sheet').forEach(function (x) { x.remove(); });
      build();
    }
  }
  function later() { if (!pending) pending = setTimeout(ensure, 30); }
  if (window.MutationObserver) {
    new MutationObserver(later).observe(d, { attributes: true, attributeFilter: ['data-theme', 'data-ios'], childList: true });
  }

  var SVG = {
    back: '<svg viewBox="0 0 13 21" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="11 2 2.5 10.5 11 19"/></svg>',
    list: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="9" y1="6" x2="20" y2="6"/><line x1="9" y1="12" x2="20" y2="12"/><line x1="9" y1="18" x2="20" y2="18"/><circle cx="4.5" cy="6" r="1.2" fill="currentColor"/><circle cx="4.5" cy="12" r="1.2" fill="currentColor"/><circle cx="4.5" cy="18" r="1.2" fill="currentColor"/></svg>',
    sun: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4"/></svg>',
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/></svg>',
    auto: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor"/></svg>',
    check: '<svg class="ck" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>'
  };

  function el(tag, attrs, html) {
    var n = document.createElement(tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (html != null) n.innerHTML = html;
    return n;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- kunduzgi rejimda o'qilmay qoladigan qattiq ranglarni tuzatish ---------- */
  var KEEP = '.page, .sheet, .ww-page, .sample-doc, .a4-demo, .fmt-paper, .sel-paper, svg, img, video, canvas, iframe, #ios-nav, #ios-head, .ios-sheet, .ios-menu, [data-ios-keep]';
  function rgba(s) {
    var m = s && s.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    var p = m[1].split(/[ ,/]+/).filter(Boolean).map(parseFloat);
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  }
  function lum(c) {
    function f(v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
  }
  function bgLum(n) {
    while (n && n.nodeType === 1) {
      var st = getComputedStyle(n), c = rgba(st.backgroundColor);
      if (c && c.a >= 0.5) return lum(c);
      if (/gradient/.test(st.backgroundImage)) {  // gradientli tugma: ranglarning o'rtachasi
        var cols = st.backgroundImage.match(/rgba?\([^)]+\)/g) || [], sum = 0, cnt = 0;
        cols.forEach(function (x) { var q = rgba(x); if (q && q.a >= 0.5) { sum += lum(q); cnt++; } });
        if (cnt) return sum / cnt;
      }
      n = n.parentElement;
    }
    return 1;
  }
  function unfix() {
    document.querySelectorAll('[data-ios-fx]').forEach(function (n) {
      n.style.removeProperty('color'); n.style.removeProperty('background-color'); n.style.removeProperty('background-image');
      n.removeAttribute('data-ios-fx');
    });
  }
  function fix() {
    unfix();
    if (C.noFix || d.getAttribute('data-theme') !== 'light' || !document.body) return;  // noFix: sahifaning o'z kunduzgi rejimi bor
    var all = document.body.getElementsByTagName('*');
    var i, n, cs, c;
    for (i = 0; i < all.length; i++) {
      n = all[i];
      if (n.closest(KEEP)) continue;
      cs = getComputedStyle(n);
      c = rgba(cs.backgroundColor);
      var darkBg = c && c.a >= 0.5 && lum(c) < 0.03;
      var darkGrad = /gradient/.test(cs.backgroundImage) && /rgba?\((?:[0-2]?\d|3[0-2]),\s*(?:[0-2]?\d|3[0-2]),\s*(?:[0-3]?\d|4[0-2])(?:,\s*0?\.[5-9]\d*|,\s*1)?\)/.test(cs.backgroundImage);
      if (darkBg || darkGrad) {
        n.style.setProperty('background-color', 'var(--ios-card)', 'important');
        if (darkGrad) n.style.setProperty('background-image', 'none', 'important');
        n.setAttribute('data-ios-fx', '');
      }
    }
    for (i = 0; i < all.length; i++) {
      n = all[i];
      if (n.closest(KEEP)) continue;
      var txt = false;
      for (var k = 0; k < n.childNodes.length; k++) {
        if (n.childNodes[k].nodeType === 3 && /\S/.test(n.childNodes[k].nodeValue)) { txt = true; break; }
      }
      if (!txt && n.tagName !== 'INPUT' && n.tagName !== 'TEXTAREA' && n.tagName !== 'SELECT') continue;
      c = rgba(getComputedStyle(n).color);
      if (c && lum(c) > 0.62 && bgLum(n) > 0.55) {
        n.style.setProperty('color', 'var(--ios-label)', 'important');
        n.setAttribute('data-ios-fx', '');
      }
    }
  }

  function setMode(m) {
    try { if (m === 'system') localStorage.removeItem(KEY); else localStorage.setItem(KEY, m); } catch (e) {}
    apply(); paintToggle(); fix();
  }
  var tbTheme, menu, dim, sheet;
  function paintToggle() {
    if (!tbTheme) return;
    var m = mode();
    tbTheme.innerHTML = m === 'system' ? SVG.auto : (m === 'dark' ? SVG.moon : SVG.sun);
    if (menu) menu.querySelectorAll('button').forEach(function (b) { b.classList.toggle('sel', b.getAttribute('data-m') === m); });
  }
  function closeAll() { [menu, sheet, dim].forEach(function (x) { if (x) x.classList.remove('on'); }); }

  function sections() {
    var out = [];
    document.querySelectorAll(C.sections || 'section[id], .section-block[id]').forEach(function (s) {
      if (s.offsetParent === null && getComputedStyle(s).position !== 'fixed') return;
      var h = s.querySelector(C.sectionTitle || '.section-title, h2');
      if (!h) return;
      out.push({ id: s.id, t: h.textContent.trim(), n: String(out.length + 1) });
    });
    return out;
  }

  function build() {
    if (document.getElementById('ios-nav') || C.noNav) { fix(); return; }
    var b = document.body;
    if (!built && window.MutationObserver) new MutationObserver(later).observe(b, { childList: true });
    built = true;
    var title = C.title || (document.title || '').split(/[—|]/)[0];
    var nav = el('nav', { id: 'ios-nav', 'aria-label': 'Navigatsiya' });
    nav.innerHTML = '<div class="ios-in"><div class="ios-left"><a class="ios-back" href="' + esc(C.back || '../index.html') + '">' + SVG.back +
      '<span>' + esc(C.backLabel || 'Mundarija') + '</span></a></div><div class="ios-mid">' + esc(title) + '</div><div class="ios-right"></div></div>';
    var right = nav.querySelector('.ios-right');
    var secs = sections();
    if (secs.length > 1) {
      var tbList = el('button', { 'class': 'ios-tb', type: 'button', title: "Bo'limlar", 'aria-label': "Bo'limlar" }, SVG.list);
      right.appendChild(tbList);
      sheet = el('div', { 'class': 'ios-sheet', role: 'dialog', 'aria-label': "Bo'limlar" });
      sheet.innerHTML = '<div class="gr"></div><div class="hd"><b>Bo\'limlar</b><button type="button">Tayyor</button></div><ul>' +
        secs.map(function (s) { return '<li><a href="#' + esc(s.id) + '"><small>' + esc(s.n) + '</small>' + esc(s.t) + '</a></li>'; }).join('') + '</ul>';
      sheet.querySelector('.hd button').addEventListener('click', closeAll);
      sheet.addEventListener('click', function (e) { if (e.target.closest('a')) closeAll(); });
      tbList.addEventListener('click', function () { dim.classList.add('on'); sheet.classList.add('on'); });
    }
    tbTheme = el('button', { 'class': 'ios-tb', type: 'button', title: 'Kun / tun rejimi', 'aria-label': 'Kun / tun rejimi' });
    right.appendChild(tbTheme);
    menu = el('div', { 'class': 'ios-menu', role: 'menu' });
    menu.innerHTML = [['system', 'Avtomatik', SVG.auto], ['light', 'Kunduzgi', SVG.sun], ['dark', 'Tungi', SVG.moon]].map(function (x) {
      return '<button type="button" role="menuitemradio" data-m="' + x[0] + '"><span style="display:flex;gap:10px;align-items:center">' + SVG.check + x[1] + '</span>' + x[2] + '</button>';
    }).join('');
    menu.addEventListener('click', function (e) { var t = e.target.closest('button'); if (t) { setMode(t.getAttribute('data-m')); closeAll(); } });
    tbTheme.addEventListener('click', function () { var on = !menu.classList.contains('on'); closeAll(); if (on) { menu.classList.add('on'); dim.classList.add('on'); } });
    dim = el('div', { 'class': 'ios-dim' });
    dim.addEventListener('click', closeAll);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });

    // noHead: sahifaning o'z katta sarlavhasi bor (masalan Excel tarqatma paneli), iOS sarlavhasi qo'shilmaydi
    var head = C.noHead ? null : el('header', { id: 'ios-head' });
    if (head) head.innerHTML = (C.num ? '<p class="ios-cap">' + esc(C.num) + '</p>' : '') + '<h1>' + esc(title) + '</h1>';
    var anchor = C.after ? document.querySelector(C.after) : null, first = head || nav;
    if (anchor) { anchor.parentNode.insertBefore(first, anchor.nextSibling); if (head) anchor.parentNode.insertBefore(nav, head); }
    else { b.insertBefore(first, b.firstChild); if (head) b.insertBefore(nav, head); }
    [dim, menu, sheet].forEach(function (x) { if (x) b.appendChild(x); });
    paintToggle();

    var h1 = head ? head.querySelector('h1') : (document.querySelector(C.titleEl || 'h1') || nav);
    function onScroll() { nav.classList.toggle('on', h1.getBoundingClientRect().bottom < 52); }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
    // katta sarlavhani sahifadagi birinchi bo'lim sarlavhasi bilan bir chiziqqa tekislash
    function align() {
      if (!head) return;
      var t = null, hs = document.querySelectorAll('main h2, section h2, .section h2, h2');
      for (var i = 0; i < hs.length; i++) { if (!hs[i].closest('#ios-head, #ios-nav, .ios-sheet, .ios-menu') && hs[i].offsetParent) { t = hs[i]; break; } }
      head.style.paddingLeft = head.style.paddingRight = '';
      if (!t) return;
      var d = t.getBoundingClientRect().left - h1.getBoundingClientRect().left;
      if (Math.abs(d) > 1 && Math.abs(d) < 40) {
        var p = parseFloat(getComputedStyle(head).paddingLeft) + d;
        if (p >= 8) head.style.paddingLeft = head.style.paddingRight = p + 'px';
      }
    }
    align();
    window.addEventListener('resize', align);
    window.addEventListener('load', align);
    fix();
  }

  if (mq) {
    var onSys = function () { if (mode() === 'system') { apply(); paintToggle(); fix(); } };
    if (mq.addEventListener) mq.addEventListener('change', onSys); else if (mq.addListener) mq.addListener(onSys);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build); else build();
  window.addEventListener('load', function () { fix(); });
  window.TAT_IOS_FIX = fix;
})();

    // ======================================================================
    // Umumiy kod: 13–18-darslar (Excel)
    // Har dars oldindan e'lon qiladi:  window.LESSON = {id, key};  var QA = [...];
    // ======================================================================

    // Jonli sana (hero va muqova)
    (function () {
      var now = new Date();
      var months = ['yanvar','fevral','mart','aprel','may','iyun','iyul','avgust','sentyabr','oktyabr','noyabr','dekabr'];
      var days = ['Yakshanba','Dushanba','Seshanba','Chorshanba','Payshanba','Juma','Shanba'];
      var str = now.getFullYear() + '-yil ' + now.getDate() + '-' + months[now.getMonth()] + ', ' + days[now.getDay()];
      ['hero-live-date', 'splash-date-text'].forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.textContent = str;
      });
    })();

    function scrollToLesson() {
      var t = document.getElementById('lesson-start');
      if (t) t.scrollIntoView({ behavior: 'smooth' });
    }

    // Skrinshotni kattalashtirib ko'rish
    (function () {
      var lb = document.getElementById('xlb');
      if (!lb) return;
      var im = lb.querySelector('img'), tx = lb.querySelector('p');
      document.addEventListener('click', function (e) {
        var img = e.target.closest('.xshot img');
        if (!img) return;
        im.src = img.src; im.alt = img.alt;
        var cap = img.parentNode.querySelector('figcaption');
        tx.innerHTML = cap ? cap.innerHTML : '';
        lb.hidden = false;
      });
      lb.addEventListener('click', function () { lb.hidden = true; });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape') lb.hidden = true; });
    })();

    // ======================================================================
    // XZ: haqiqiy Excel skrinshoti ustida yaqinlashtirib tushuntirish
    //   slaydlar: {img, rect:[x,y,w,h]|null, t, en, h}.  Bitta rasm ustida bir nechta joy (xarita)
    //   yoki har xil rasmlar ketma-ketligi (qadamlar galereyasi) bo'lishi mumkin.
    // ======================================================================
    (function () {
      var boxes = document.querySelectorAll('.xz');
      var all = [];
      boxes.forEach(function (box) {
        var data = JSON.parse(box.querySelector('.xz-data').textContent);
        var S = data.slides, W = data.w || 1180, H = data.h || 700, base = data.base || './images/';
        var stage = box.querySelector('.xz-stage'), xw = box.querySelector('.xs-wrap'), img = xw.querySelector('img');
        var info = box.querySelector('.xw-info'), cnt = box.querySelector('.xz-count');
        var zoomEl = box.querySelector('.xz-zoom'), legend = box.querySelector('.xw-legend');
        var fsBtn = box.querySelector('.xz-full');
        var cur = -1, curImg = S[0].img;
        stage.style.aspectRatio = W + ' / ' + H;
        function src(n) { return base + n; }
        S.forEach(function (s) { if (!s.img) s.img = S[0].img; });
        function build() {
          xw.querySelectorAll('.xs-spot').forEach(function (b) { b.remove(); });
          S.forEach(function (s, i) {
            if (!s.rect || s.img !== curImg) return;
            var b = document.createElement('button');
            b.type = 'button'; b.className = 'xs-spot'; b.setAttribute('data-i', i);
            b.style.left = (s.rect[0] / W * 100) + '%'; b.style.top = (s.rect[1] / H * 100) + '%';
            b.style.width = (s.rect[2] / W * 100) + '%'; b.style.height = (s.rect[3] / H * 100) + '%';
            b.innerHTML = '<i class="xs-pin">' + (i + 1) + '</i>';
            xw.appendChild(b);
          });
        }
        function zoomTo(i) {
          var w = stage.clientWidth, h = stage.clientHeight;
          var s = i >= 0 ? S[i] : null;
          if (!s || !s.rect || !zoomEl.checked || !w) { xw.style.transform = ''; xw.style.setProperty('--zs', 1); return; }
          var l = s.rect[0] / W * 100, t = s.rect[1] / H * 100, rw = s.rect[2] / W * 100, rh = s.rect[3] / H * 100;
          var sc = Math.min(100 / (rw + 14), 100 / (rh + 14), 3.4);
          if (sc < 1.15) sc = 1;
          var cx = (l + rw / 2) / 100 * w, cy = (t + rh / 2) / 100 * h;
          var x = Math.min(0, Math.max(w - sc * w, w / 2 - sc * cx));
          var y = Math.min(0, Math.max(h - sc * h, h / 2 - sc * cy));
          xw.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + sc + ')';
          xw.style.setProperty('--zs', sc);
        }
        function show(i) {
          if (i < 0 || i >= S.length) return;
          var s = S[i];
          if (s.img !== curImg) { curImg = s.img; img.src = src(curImg); img.alt = s.alt || ''; }
          build();
          cur = i;
          var sp = xw.querySelector('.xs-spot[data-i="' + i + '"]');
          if (sp) sp.classList.add('hl');
          cnt.textContent = (i + 1) + ' / ' + S.length;
          zoomTo(i);
          info.innerHTML = '<h4>' + (i + 1) + '. ' + s.t + '</h4>' + (s.en ? '<div class="xl-en">' + s.en + '</div>' : '') + '<div class="xz-text">' + s.h + '</div>';
          legend.querySelectorAll('button').forEach(function (b, k) { b.classList.toggle('on', k === i); });
          if (S[i + 1] && S[i + 1].img !== curImg) { var pre = new Image(); pre.src = src(S[i + 1].img); }
        }
        function step(d) { var n = cur + d; if (n < 0) n = S.length - 1; if (n >= S.length) n = 0; show(n); }
        function reset() { cur = -1; xw.querySelectorAll('.hl').forEach(function (e) { e.classList.remove('hl'); }); zoomTo(-1); cnt.textContent = 'Tanlanmagan'; }
        legend.innerHTML = S.map(function (s, i) { return '<button type="button" data-i="' + i + '"><i>' + (i + 1) + '</i>' + s.t + '</button>'; }).join('');
        legend.addEventListener('click', function (e) { var b = e.target.closest('button[data-i]'); if (b) show(+b.getAttribute('data-i')); });
        xw.addEventListener('click', function (e) {
          var b = e.target.closest('.xs-spot'); if (!b) return;
          var i = +b.getAttribute('data-i');
          if (cur === i && xw.style.transform) { reset(); return; }
          show(i);
        });
        box.querySelector('.xz-prev').addEventListener('click', function () { step(-1); });
        box.querySelector('.xz-next').addEventListener('click', function () { step(1); });
        box.querySelector('.xz-all').addEventListener('click', reset);
        zoomEl.addEventListener('change', function () { zoomTo(zoomEl.checked ? cur : -1); });
        function setFs(on) {
          box.classList.toggle('xz-fs', on);
          document.body.classList.toggle('xz-lock', on);
          fsBtn.textContent = on ? '✕ Chiqish' : '⛶ To‘liq ekran';
          setTimeout(function () { zoomTo(cur); }, 80);
        }
        fsBtn.addEventListener('click', function () {
          var on = !box.classList.contains('xz-fs');
          if (on) { setFs(true); if (box.requestFullscreen) { var pr = box.requestFullscreen(); if (pr && pr.catch) pr.catch(function () {}); } }
          else { if (document.fullscreenElement) document.exitFullscreen(); setFs(false); }
        });
        document.addEventListener('fullscreenchange', function () {
          if (!document.fullscreenElement && box.classList.contains('xz-fs')) setFs(false);
          else setTimeout(function () { zoomTo(cur); }, 80);
        });
        window.addEventListener('resize', function () { zoomTo(cur); });
        all.push({ box: box, step: step, reset: reset, fs: fsBtn, setFs: setFs });
        img.src = src(curImg);
        build();
      });
      // Klaviatura: ekranda ko'rinib turgan (yoki to'liq ekrandagi) xarita uchun
      document.addEventListener('keydown', function (e) {
        if (e.target.closest && e.target.closest('input[type=text], textarea')) return;
        var t = null, best = 0;
        all.forEach(function (a) {
          if (a.box.classList.contains('xz-fs')) { t = a; best = 1e9; return; }
          var r = a.box.getBoundingClientRect();
          var vis = Math.min(r.bottom, innerHeight) - Math.max(r.top, 0);
          if (vis > best && vis > innerHeight * 0.4) { best = vis; t = a; }
        });
        if (!t) return;
        if (e.key === 'ArrowRight') { t.step(1); e.preventDefault(); }
        else if (e.key === 'ArrowLeft') { t.step(-1); e.preventDefault(); }
        else if (e.key === '0') t.reset();
        else if (e.key === 'f' || e.key === 'F') t.fs.click();
        else if (e.key === 'Escape' && t.box.classList.contains('xz-fs') && !document.fullscreenElement) t.setFs(false);
      });
    })();

    // ======================================================================
    // XC: oldin / keyin (ikkita haqiqiy skrinshot, sudraladigan chiziq)
    // ======================================================================
    (function () {
      document.querySelectorAll('figure.xc').forEach(function (box) {
        var r = box.querySelector('.xc-range');
        function set() { box.style.setProperty('--p', r.value + '%'); }
        r.addEventListener('input', set); set();
        box.querySelectorAll('[data-to]').forEach(function (b) {
          b.addEventListener('click', function () { r.value = b.getAttribute('data-to'); set(); });
        });
      });
    })();

    // ======================================================================
    // XQ: trenajyor / tanlash o'yinlari  (.xq[data-quiz], ma'lumot: <script class="xq-data">)
    // ======================================================================
    (function () {
      document.querySelectorAll('.xq').forEach(function (root) {
        var Q = JSON.parse(root.querySelector('.xq-data').textContent);
        var i = 0, ball = 0, done = false;
        var qEl = root.querySelector('.xq-q'), oEl = root.querySelector('.xq-opts'), eEl = root.querySelector('.xq-exp');
        var nBtn = root.querySelector('.xq-next'), stEl = root.querySelector('.xq-step');
        var bEl = root.querySelector('.xq-ball'), fEl = root.querySelector('.xq-fill');
        function render() {
          var q = Q[i];
          stEl.textContent = (i + 1) + ' / ' + Q.length; fEl.style.width = (i / Q.length * 100) + '%';
          qEl.innerHTML = q[0]; eEl.innerHTML = ''; nBtn.disabled = true;
          nBtn.textContent = i === Q.length - 1 ? 'Natijani ko‘rish →' : 'Keyingi savol →';
          oEl.innerHTML = '';
          q[1].forEach(function (t, k) {
            var b = document.createElement('button'); b.type = 'button'; b.innerHTML = String.fromCharCode(65 + k) + ')  ' + t;
            b.addEventListener('click', function () { answer(k); });
            oEl.appendChild(b);
          });
        }
        function answer(k) {
          var q = Q[i], bs = oEl.querySelectorAll('button');
          for (var j = 0; j < bs.length; j++) { bs[j].disabled = true; if (j === q[2]) bs[j].classList.add('right'); }
          if (k === q[2]) { ball++; eEl.innerHTML = '✅ <b>To‘g‘ri.</b> ' + q[3]; }
          else { bs[k].classList.add('wrong'); eEl.innerHTML = '❌ <b>Noto‘g‘ri.</b> ' + q[3]; }
          bEl.textContent = ball + ' ball'; nBtn.disabled = false;
        }
        nBtn.addEventListener('click', function () {
          if (done) { done = false; i = 0; ball = 0; bEl.textContent = '0 ball'; render(); return; }
          i++;
          if (i < Q.length) { render(); return; }
          fEl.style.width = '100%';
          var p = ball / Q.length, baho = p >= 0.9 ? 5 : p >= 0.7 ? 4 : p >= 0.5 ? 3 : 2;
          qEl.innerHTML = ''; oEl.innerHTML = '<div class="xq-final"><b>' + ball + ' / ' + Q.length + '</b>Baho: <strong>' + baho + '</strong></div>';
          eEl.innerHTML = ball === Q.length ? 'Ajoyib! Hammasi to‘g‘ri.' : 'Xato qilgan savollaringiz bo‘yicha tegishli qismni qayta ko‘rib chiqing.';
          nBtn.textContent = 'Qaytadan boshlash ↺'; nBtn.disabled = false; done = true;
        });
        render();
      });
    })();

    // ======================================================================
    // XFX: "formulani o'zingiz yozing" o'yini (.xfx, ma'lumot: <script class="xfx-data">)
    //   javoblar lotin yoki kirill funksiya nomlari bilan qabul qilinadi (SUM = СУММ)
    // ======================================================================
    (function () {
      var FN = [['СЧЁТЗ', 'COUNTA'], ['СЧЕТЗ', 'COUNTA'], ['СЧЁТ', 'COUNT'], ['СЧЕТ', 'COUNT'], ['СУММ', 'SUM'], ['СРЗНАЧ', 'AVERAGE'], ['МАКС', 'MAX'], ['МИН', 'MIN']];
      var LOOK = { 'А': 'A', 'В': 'B', 'С': 'C', 'Е': 'E', 'Н': 'H', 'К': 'K', 'М': 'M', 'О': 'O', 'Р': 'P', 'Т': 'T', 'Х': 'X' };
      function norm(s) {
        s = String(s).toUpperCase().replace(/\s+/g, '').replace(/;/g, ',').replace(/\$/g, '').replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-');
        FN.forEach(function (p) { s = s.split(p[0]).join(p[1]); });
        return s.replace(/[АВСЕНКМОРТХ]/g, function (c) { return LOOK[c]; });
      }
      document.querySelectorAll('.xfx').forEach(function (root) {
        var Q = JSON.parse(root.querySelector('.xfx-data').textContent);
        var i = 0, ok = 0, checked = false;
        var task = root.querySelector('.xfx-task'), inp = root.querySelector('.xfx-input'), res = root.querySelector('.xfx-res');
        var score = root.querySelector('.xfx-score'), chk = root.querySelector('.xfx-check'), nxt = root.querySelector('.xfx-next');
        function render() {
          var q = Q[i];
          task.innerHTML = '<span class="xfx-n">' + (i + 1) + ' / ' + Q.length + '</span>' + q.q;
          inp.value = '='; inp.disabled = false; inp.focus && inp.blur();
          res.className = 'xfx-res'; res.innerHTML = q.hint ? '<span class="xfx-hint">Maslahat: ' + q.hint + '</span>' : '';
          nxt.disabled = true; chk.disabled = false; checked = false;
          nxt.textContent = i === Q.length - 1 ? 'Natija' : 'Keyingi →';
        }
        function check() {
          if (checked) return;
          var q = Q[i], v = norm(inp.value), good = q.a.some(function (a) { return norm(a) === v; });
          checked = true; inp.disabled = true; chk.disabled = true; nxt.disabled = false;
          if (good) { ok++; res.className = 'xfx-res good'; res.innerHTML = '✅ <b>To‘g‘ri!</b> ' + (q.exp || ''); }
          else { res.className = 'xfx-res bad'; res.innerHTML = '❌ To‘g‘ri javob: <code>' + q.a[0] + '</code>. ' + (q.exp || ''); }
          score.textContent = ok + ' ball';
        }
        chk.addEventListener('click', check);
        inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') check(); });
        nxt.addEventListener('click', function () {
          i++;
          if (i < Q.length) { render(); return; }
          task.innerHTML = '<b>Natija: ' + ok + ' / ' + Q.length + '</b>';
          res.className = 'xfx-res'; res.innerHTML = ok === Q.length ? 'Ajoyib!' : 'Xatolarni tekshirib, qayta urinib ko‘ring.';
          inp.style.display = 'none'; chk.style.display = 'none'; nxt.textContent = 'Qaytadan ↺';
          nxt.onclick = function () { i = 0; ok = 0; score.textContent = '0 ball'; inp.style.display = ''; chk.style.display = ''; nxt.onclick = null; render(); };
        });
        render();
      });
    })();

    // ======================================================================
    // AMALIY ISH QADAMLARI (localStorage)
    // ======================================================================
    (function () {
      var box = document.getElementById('xp-steps');
      if (!box) return;
      var KEY = (window.LESSON && window.LESSON.key) || 'tat-excel-qadamlar';
      var cbs = box.querySelectorAll('input[type=checkbox]');
      var saved = [];
      try { saved = JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) {}
      function upd() {
        var n = 0, st = [];
        for (var i = 0; i < cbs.length; i++) {
          cbs[i].parentNode.classList.toggle('done', cbs[i].checked);
          if (cbs[i].checked) n++;
          st.push(cbs[i].checked ? 1 : 0);
        }
        document.getElementById('xp-count').textContent = n + ' / ' + cbs.length;
        document.getElementById('xp-fill').style.width = (n / cbs.length * 100) + '%';
        try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {}
      }
      for (var i = 0; i < cbs.length; i++) { cbs[i].checked = !!saved[i]; cbs[i].addEventListener('change', upd); }
      upd();
    })();

    // ======================================================================
    // NAZORAT SAVOLLARI (o'qituvchi)
    // ======================================================================
    (function () {
      var list = document.getElementById('qa-list');
      if (!list || typeof QA === 'undefined') return;
      var chevron = '<svg class="qa-chevron" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"/></svg>';
      var html = '';
      for (var i = 0; i < QA.length; i++) {
        html += '<details class="qa-item"><summary><span class="qa-num">' + (i + 1) + '</span><span class="qa-q">' + QA[i][0] + '</span>' + chevron + '</summary>' +
                '<div class="qa-a"><span class="qa-label">Javob</span>' + QA[i][1] + '</div></details>';
      }
      list.innerHTML = html;
      var el = document.getElementById('qa-count');
      if (el) el.textContent = QA.length + ' ta savol';
    })();

    function toggleAllAnswers() {
      var items = document.querySelectorAll('#qa-list .qa-item');
      var anyClosed = false;
      for (var i = 0; i < items.length; i++) if (!items[i].open) { anyClosed = true; break; }
      for (var j = 0; j < items.length; j++) items[j].open = anyClosed;
      var label = document.querySelector('#qa-toggle span');
      if (label) label.textContent = anyClosed ? 'Barcha javoblarni yopish' : 'Barcha javoblarni ochish';
    }

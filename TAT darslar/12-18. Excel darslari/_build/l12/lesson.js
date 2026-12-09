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

    // ======================================================================
    // 1. EXCEL OYNASI XARITASI
    // ======================================================================
    (function () {
      var xw = document.getElementById('xw');
      if (!xw) return;
      var info = document.getElementById('xw-info');
      var P = {
        title:   [1, 'Sarlavha satri', 'Title Bar / Строка заголовка', 'Fayl nomini ko‘rsatadi. Yangi faylda — <b>Книга1</b> (Kitob1 / Book1). Chapda <b>tezkor kirish paneli</b>: saqlash 💾, bekor qilish ↶, qaytarish ↷. O‘ngda — yig‘ish, kattalashtirish, yopish.'],
        tabs:    [2, 'Lenta yorliqlari', 'Ribbon Tabs / Вкладки', 'Buyruqlar mavzular bo‘yicha guruhlangan: <b>Главная</b> — Bosh sahifa (shrift, tekislash, son formati), <b>Вставка</b> — Qo‘shish (diagramma, rasm), <b>Формулы</b> — Formulalar, <b>Данные</b> — Ma’lumotlar (saralash, filtr). Eng ko‘p ishlatiladigani — <b>Главная</b>.'],
        file:    [2, 'Fayl menyusi', 'File / Файл', '<b>Файл</b> menyusida: saqlash, <b>Boshqacha saqlash</b> (Сохранить как), ochish, yangi kitob, chop etish (<b>Ctrl+P</b>) va Excel parametrlari shu yerda.'],
        ribbon:  [3, 'Lenta (buyruqlar paneli)', 'Ribbon / Лента', 'Tanlangan yorliqning tugmalari. Tugmalar <b>guruhlarga</b> bo‘lingan: Буфер обмена (Bufer), Шрифт (Shrift), Выравнивание (Tekislash), Число (Son), Редактирование (Tahrirlash). Lentani yashirish/ko‘rsatish — <b>Ctrl+F1</b>.'],
        name:    [4, 'Nom maydoni', 'Name Box / Поле имени', '<b>Faol katakning manzili</b>ni ko‘rsatadi: hozir <b>B4</b>. Bu yerga manzil yozib <b>Enter</b> bossangiz, Excel shu katakka o‘tadi. Diapazon belgilansa, uning o‘lchamini ham ko‘rsatadi.'],
        fx:      [5, 'Funksiya qo‘yish tugmasi', 'Insert Function / Вставить функцию', '<b>fx</b> bosilsa, funksiyalar ro‘yxati ochiladi (SUM, AVERAGE…). Funksiyalar 15-darsda.'],
        formula: [5, 'Formula qatori', 'Formula Bar / Строка формул', 'Faol katak ichida <b>aslida nima yozilgan</b>ini ko‘rsatadi. Katakda natija (masalan 5), formula qatorida esa formula (=2+3) ko‘rinadi. Uzun matnni shu yerda tahrirlash qulay.'],
        corner:  [6, 'Hammasini belgilash tugmasi', 'Select All / Выделить всё', 'Ustun va qator sarlavhalari kesishgan burchak. Bossangiz <b>butun varaq</b> belgilanadi (<b>Ctrl+A</b>).'],
        colhead: [6, 'Ustun sarlavhasi', 'Column Header / Заголовок столбца', 'Ustunlar <b>harflar</b> bilan nomlanadi: A, B, C … Z, AA, AB … XFD (16 384 ta). Harfni bossangiz butun ustun belgilanadi. Ikki harf orasidagi chegaraga <b>2 marta bosish</b> — kenglikni matnga moslash.'],
        rowhead: [7, 'Qator raqami', 'Row Header / Номер строки', 'Qatorlar <b>raqamlar</b> bilan nomlanadi: 1, 2, 3 … 1 048 576. Raqamni bossangiz butun qator belgilanadi.'],
        active:  [8, 'Faol katak', 'Active Cell / Активная ячейка', 'Hozir ishlayotgan katak — <b>yashil ramka</b> bilan ajratilgan. Siz yozgan narsa shu katakka tushadi. Manzili: ustun harfi + qator raqami = <b>B4</b>. Uning ustun sarlavhasi (B) va qator raqami (4) ham ajralib turadi.'],
        cells:   [8, 'Katak', 'Cell / Ячейка', 'Ustun va qator kesishgan joy. Bitta katakka bitta qiymat yoziladi: matn, son, sana yoki formula. Bosilsa — faol katakka aylanadi.'],
        handle:  [8, 'Avtoto‘ldirish markeri', 'Fill Handle / Маркер заполнения', 'Faol katakning o‘ng pastki burchagidagi <b>kichik kvadrat</b>. Sichqoncha ustida <b>qora +</b> bo‘ladi. Tortsangiz, Excel qiymatni nusxalaydi yoki ketma-ketlikni davom ettiradi (1, 2, 3…; Dushanba, Seshanba…).'],
        sheets:  [9, 'Varaq yorliqlari', 'Sheet Tabs / Ярлыки листов', 'Kitobdagi varaqlar: <b>Bemorlar</b> (nomi o‘zgartirilgan) va <b>Лист3</b>. Nomini o‘zgartirish — yorliqqa <b>2 marta bosing</b>. Yangi varaq — <b>⊕</b>. Varaqlar orasida o‘tish — <b>Ctrl+PageUp / PageDown</b>.'],
        status:  [10, 'Holat satri', 'Status Bar / Строка состояния', 'Excel holatini ko‘rsatadi: <b>Готово</b> (Tayyor), <b>Ввод</b> (Kiritish), <b>Правка</b> (Tahrirlash). Sonlar belgilansa, bu yerda ularning <b>yig‘indisi, o‘rtachasi va soni</b> avtomatik chiqadi.'],
        zoom:    [10, 'Ko‘rinish rejimlari va masshtab', 'Views & Zoom / Масштаб', 'Oddiy, Sahifa maketi, Sahifa bo‘yicha ko‘rinish tugmalari va masshtab slayderi (rasmda <b>130%</b>). <b>Ctrl + sichqoncha g‘ildiragi</b> bilan ham kattalashtiriladi.']
      };
      var stage = document.getElementById('xz-stage'), box = document.getElementById('xz');
      var zoomEl = document.getElementById('xz-zoom'), cnt = document.getElementById('xz-count');
      var order = ['title', 'file', 'tabs', 'ribbon', 'name', 'fx', 'formula', 'corner', 'colhead', 'rowhead', 'active', 'handle', 'cells', 'sheets', 'status', 'zoom'];
      var cur = -1;
      function pct(el, k) { return parseFloat(el.style[k]) || 0; }
      // Tanlangan qismni "kamera" kabi kattalashtirish
      function zoomTo(el) {
        var W = stage.clientWidth, H = stage.clientHeight;
        if (!el || !zoomEl.checked || !W) { xw.style.transform = ''; xw.style.setProperty('--zs', 1); return; }
        var l = pct(el, 'left'), t = pct(el, 'top'), w = pct(el, 'width'), h = pct(el, 'height');
        var sc = Math.min(100 / (w + 14), 100 / (h + 14), 3.4);
        if (sc < 1.15) sc = 1;
        var cx = (l + w / 2) / 100 * W, cy = (t + h / 2) / 100 * H;
        var x = Math.min(0, Math.max(W - sc * W, W / 2 - sc * cx));
        var y = Math.min(0, Math.max(H - sc * H, H / 2 - sc * cy));
        xw.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + sc + ')';
        xw.style.setProperty('--zs', sc);
      }
      function clearHl() {
        var prev = xw.querySelectorAll('.hl');
        for (var i = 0; i < prev.length; i++) prev[i].classList.remove('hl');
      }
      function show(key, el) {
        var d = P[key]; if (!d) return;
        clearHl();
        el = el || xw.querySelector('[data-p="' + key + '"]');
        if (el) el.classList.add('hl');
        cur = order.indexOf(key);
        cnt.textContent = (cur + 1) + ' / ' + order.length;
        zoomTo(el);
        info.innerHTML = '<h4>' + d[0] + '. ' + d[1] + '</h4><div class="xl-en">' + d[2] + '</div><p>' + d[3] + '</p>';
        var lb = document.querySelectorAll('#xw-legend button');
        for (var j = 0; j < lb.length; j++) lb[j].classList.toggle('on', lb[j].getAttribute('data-k') === key);
      }
      function step(dir) {
        var n = cur + dir;
        if (n < 0) n = order.length - 1;
        if (n >= order.length) n = 0;
        show(order[n]);
      }
      function reset() { clearHl(); zoomTo(null); }
      xw.addEventListener('click', function (e) {
        var el = e.target.closest('[data-p]');
        if (!el) return;
        e.stopPropagation();
        if (el.classList.contains('hl') && zoomEl.checked && xw.style.transform) { reset(); return; }  // qayta bosilsa — butun oyna
        show(el.getAttribute('data-p'), el);
      });
      document.getElementById('xz-prev').addEventListener('click', function () { step(-1); });
      document.getElementById('xz-next').addEventListener('click', function () { step(1); });
      document.getElementById('xz-all').addEventListener('click', reset);
      zoomEl.addEventListener('change', function () { zoomTo(zoomEl.checked ? xw.querySelector('.hl') : null); });

      // To'liq ekran (proyektor uchun)
      var fsBtn = document.getElementById('xz-full');
      function setFs(on) {
        box.classList.toggle('xz-fs', on);
        document.body.classList.toggle('xz-lock', on);
        fsBtn.textContent = on ? '✕ Chiqish' : '⛶ To‘liq ekran';
        setTimeout(function () { zoomTo(xw.querySelector('.hl')); }, 80);
      }
      fsBtn.addEventListener('click', function () {
        var on = !box.classList.contains('xz-fs');
        if (on) {
          setFs(true);
          if (box.requestFullscreen) { var pr = box.requestFullscreen(); if (pr && pr.catch) pr.catch(function () {}); }
        } else {
          if (document.fullscreenElement) document.exitFullscreen();
          setFs(false);
        }
      });
      document.addEventListener('fullscreenchange', function () {
        if (!document.fullscreenElement && box.classList.contains('xz-fs')) setFs(false);
        else setTimeout(function () { zoomTo(xw.querySelector('.hl')); }, 80);
      });
      window.addEventListener('resize', function () { zoomTo(xw.querySelector('.hl')); });

      // Klaviatura: bo'lim ekranda ko'rinib turganda yoki to'liq ekranda
      document.addEventListener('keydown', function (e) {
        if (e.target.closest && e.target.closest('input[type=text], textarea')) return;
        var r = box.getBoundingClientRect();
        var visible = box.classList.contains('xz-fs') || (r.top < innerHeight * 0.6 && r.bottom > innerHeight * 0.4);
        if (!visible) return;
        if (e.key === 'ArrowRight') { step(1); e.preventDefault(); }
        else if (e.key === 'ArrowLeft') { step(-1); e.preventDefault(); }
        else if (e.key === '0') reset();
        else if (e.key === 'f' || e.key === 'F' || e.key === 'а' || e.key === 'А') fsBtn.click();
        else if (e.key === 'Escape' && box.classList.contains('xz-fs') && !document.fullscreenElement) setFs(false);
      });

      var legend = document.getElementById('xw-legend');
      var html = '';
      order.forEach(function (k) { html += '<button type="button" data-k="' + k + '"><i>' + P[k][0] + '</i>' + P[k][1] + '</button>'; });
      legend.innerHTML = html;
      legend.addEventListener('click', function (e) {
        var b = e.target.closest('button[data-k]');
        if (b) show(b.getAttribute('data-k'));
      });
    })();

    // Skrinshotlarni kattalashtirib ko'rish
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
    // 2. KATAK MANZILI O'YINI
    // ======================================================================
    (function () {
      var grid = document.getElementById('xa-grid');
      if (!grid) return;
      var COLS = 'ABCDEFG', ROWS = 9;
      var target = '', ok = 0, tries = 0, locked = false;
      var h = '<tr><th></th>';
      for (var c = 0; c < COLS.length; c++) h += '<th data-c="' + c + '">' + COLS[c] + '</th>';
      h += '</tr>';
      for (var r = 1; r <= ROWS; r++) {
        h += '<tr><th data-r="' + r + '">' + r + '</th>';
        for (var c2 = 0; c2 < COLS.length; c2++) h += '<td data-a="' + COLS[c2] + r + '" data-c="' + c2 + '" data-r="' + r + '"></td>';
        h += '</tr>';
      }
      grid.innerHTML = h;
      var tEl = document.getElementById('xa-target'), sEl = document.getElementById('xa-score');
      var mEl = document.getElementById('xa-msg'), nEl = document.getElementById('xa-name');
      function next() {
        var a;
        do { a = COLS[Math.floor(Math.random() * COLS.length)] + (1 + Math.floor(Math.random() * ROWS)); } while (a === target);
        target = a; tEl.textContent = a; locked = false;
        var tds = grid.querySelectorAll('td');
        for (var i = 0; i < tds.length; i++) { tds[i].className = ''; tds[i].textContent = ''; }
      }
      function mark(c, r) {
        var ths = grid.querySelectorAll('th');
        for (var i = 0; i < ths.length; i++) {
          var on = ths[i].getAttribute('data-c') === String(c) || ths[i].getAttribute('data-r') === String(r);
          ths[i].classList.toggle('sel', on);
        }
      }
      grid.addEventListener('click', function (e) {
        var td = e.target.closest('td');
        if (!td || locked) return;
        var a = td.getAttribute('data-a');
        nEl.textContent = a; mark(td.getAttribute('data-c'), td.getAttribute('data-r'));
        tries++;
        if (a === target) {
          ok++; locked = true; td.className = 'ok'; td.textContent = '✓';
          mEl.className = 'xa-msg good'; mEl.textContent = 'To‘g‘ri! ' + a + ' — ' + a[0] + ' ustun va ' + a.slice(1) + '-qator.';
          setTimeout(next, 900);
        } else {
          td.className = 'bad'; td.textContent = a;
          mEl.className = 'xa-msg err'; mEl.textContent = 'Bu ' + a + '. Kerakli katak: ' + target + ' — avval ' + target[0] + ' ustunni toping, keyin ' + target.slice(1) + '-qatorga tushing.';
        }
        sEl.textContent = ok + ' / ' + tries;
      });
      next();
    })();

    // ======================================================================
    // 3. MA'LUMOT KIRITISH SIMULYATORI
    // ======================================================================
    (function () {
      var inp = document.getElementById('xi-input');
      if (!inp) return;
      var out = document.getElementById('xi-out'), res = document.getElementById('xi-res');
      function analyze(v) {
        var s = v.trim();
        if (s === '') { out.textContent = ''; out.style.textAlign = ''; res.innerHTML = 'Katak bo‘sh.'; return; }
        var m;
        if (s[0] === '=') {
          var expr = s.slice(1).replace(/,/g, '.');
          if (/^[\d\s.+\-*/()]+$/.test(expr)) {
            var val;
            try { val = Function('"use strict";return (' + expr + ')')(); } catch (e) { val = null; }
            if (typeof val === 'number' && isFinite(val)) {
              out.textContent = String(Math.round(val * 1e6) / 1e6).replace('.', ','); out.style.textAlign = 'right';
              res.innerHTML = '<span class="tag t-f">Formula</span>Katakda <b>natija</b> (' + out.textContent + '), formula qatorida esa <b>' + s + '</b> ko‘rinadi. Formulalar 14-darsda batafsil.';
              return;
            }
          }
          out.textContent = '#NAME?'; out.style.textAlign = 'left';
          res.innerHTML = '<span class="tag t-f">Formula</span>“=” belgisi bilan boshlansa, Excel uni <b>formula</b> deb hisoblaydi. Bu ifodani tushunmadi — xato chiqdi.';
          return;
        }
        if ((m = s.match(/^(\d{1,2})\.(\d{1,2})\.(\d{2}|\d{4})$/))) {
          var d = +m[1], mo = +m[2], y = +m[3]; if (m[3].length === 2) y += (y < 30 ? 2000 : 1900);
          var dt = new Date(y, mo - 1, d);
          if (dt.getDate() === d && dt.getMonth() === mo - 1) {
            out.textContent = (d < 10 ? '0' : '') + d + '.' + (mo < 10 ? '0' : '') + mo + '.' + y; out.style.textAlign = 'right';
            var serial = Math.round((Date.UTC(y, mo - 1, d) - Date.UTC(1899, 11, 30)) / 86400000);
            res.innerHTML = '<span class="tag t-date">Sana</span><b>O‘ngga</b> tekislandi — Excel buni sana deb tanidi. Ichida u <b>' + serial + '</b> soni sifatida saqlanadi (1900-yildan beri kunlar). Shuning uchun sanalarni ayirish va saralash mumkin.';
            return;
          }
          out.textContent = s; out.style.textAlign = 'left';
          res.innerHTML = '<span class="tag t-text">Matn</span>Bunday sana yo‘q (kun yoki oy noto‘g‘ri) — Excel uni oddiy <b>matn</b> deb qoldirdi va <b>chapga</b> tekisladi.';
          return;
        }
        if (/^\d{1,2}\/\d{1,2}\/\d{2,4}$/.test(s)) {
          out.textContent = s; out.style.textAlign = 'left';
          res.innerHTML = '<span class="tag t-text">Matn?</span>Qiya chiziq (/) bilan sana — Windows sozlamasiga bog‘liq. O‘zbek/rus sozlamada ko‘pincha <b>matn</b> bo‘lib qoladi yoki kun va oy almashib ketadi. Xavfsiz yo‘l: <b>05.03.1985</b>.';
          return;
        }
        if (/^-?\d+(,\d+)?$/.test(s) || /^-?\d{1,3}( \d{3})+(,\d+)?$/.test(s)) {
          out.textContent = s; out.style.textAlign = 'right';
          res.innerHTML = '<span class="tag t-num">Son</span><b>O‘ngga</b> tekislandi — bu son, uni hisoblash mumkin. O‘zbek/rus sozlamada kasr <b>vergul</b> bilan yoziladi: 36,6.';
          return;
        }
        if (/^-?\d+\.\d+$/.test(s)) {
          out.textContent = s; out.style.textAlign = 'left';
          res.innerHTML = '<span class="tag t-text">Matn</span>O‘zbek/rus Windows sozlamasida kasr ajratgichi — <b>vergul</b>. Nuqta bilan yozilgan <b>' + s + '</b> matn bo‘lib qoladi (chapga tekislandi) yoki hatto sanaga aylanib ketadi. To‘g‘risi: <b>' + s.replace('.', ',') + '</b>. (Ingliz sozlamada aksincha — nuqta.)';
          return;
        }
        out.textContent = s; out.style.textAlign = 'left';
        var extra = /\d/.test(s) ? ' Ichida son bor, lekin harf ham bor — Excel uni <b>hisoblay olmaydi</b>. Birlikni (kg, sm, so‘m) ustun nomiga yozing: “Vazni (kg)”, katakka esa faqat son.' : '';
        res.innerHTML = '<span class="tag t-text">Matn</span><b>Chapga</b> tekislandi — bu matn.' + extra;
      }
      inp.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') { analyze(inp.value); inp.select(); }
        if (e.key === 'Escape') { inp.value = ''; res.innerHTML = '<b>Esc</b> — kiritish bekor qilindi, katak avvalgi holida qoldi.'; }
      });
      var exs = document.querySelectorAll('.xi-ex');
      for (var i = 0; i < exs.length; i++) exs[i].addEventListener('click', function () { inp.value = this.textContent; analyze(inp.value); });

      // ##### namoyishi
      var hb = document.getElementById('xi-hash-btn'), hw = document.getElementById('xi-hash');
      var hc = document.getElementById('xi-hash-cell'), ht = document.getElementById('xi-hash-txt');
      var narrow = false;
      hb.addEventListener('click', function () {
        narrow = !narrow;
        hw.classList.toggle('narrow', narrow);
        hc.textContent = narrow ? '#####' : '24.07.1972';
        ht.textContent = narrow ? 'Ustun toraydi → ##### (sana joyida, yo‘qolmagan)' : 'Ustun kengligi yetarli — sana to‘liq ko‘rinadi';
        hb.textContent = narrow ? 'Ustunni kengaytirish' : 'Ustunni toraytirish';
      });
      hb.textContent = 'Ustunni toraytirish';
    })();

    // ======================================================================
    // 4. AVTOTO'LDIRISH LABORATORIYASI
    // ======================================================================
    (function () {
      var tbl = document.getElementById('xf-table');
      if (!tbl) return;
      var DAYS = ['Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота', 'Воскресенье'];
      var MONS = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь'];
      function pad(n) { return (n < 10 ? '0' : '') + n; }
      var S = {
        n1: { src: ['1'], r: true, gen: function (i, ctrl) { return ctrl ? String(i + 1) : '1'; },
              info: function (ctrl) { return ctrl ? '<h4>1, 2, 3 … — Ctrl bilan</h4><p>Bitta son + <b>Ctrl</b> → Excel har qatorda 1 qo‘shadi. Amaliy ishdagi № ustuni aynan shunday to‘ldiriladi.</p>' : '<h4>1, 1, 1 … — Ctrl siz</h4><p>Bitta sonni oddiy tortsangiz Excel uni <b>nusxalaydi</b>. Ketma-ketlik kerak bo‘lsa — <b>Ctrl</b> ni bosib turing yoki ⊞ tugmasidan <b>To‘ldirish (Fill Series)</b>.</p>'; } },
        n12: { src: ['1', '2'], r: true, gen: function (i) { return String(i + 1); },
              info: function () { return '<h4>Ikki katak — qadam</h4><p>Ikkita katakni (1 va 2) birga belgilab torting: Excel <b>farqni</b> (qadamni) o‘zi hisoblaydi va davom ettiradi. 5 va 10 yozsangiz — 15, 20, 25…</p>'; } },
        day: { src: ['Понедельник'], gen: function (i) { return DAYS[i % 7]; },
              info: function () { return '<h4>Hafta kunlari</h4><p>Excel hafta kunlarini <b>o‘z tilida</b> taniydi: rus tilidagi Excel’da <b>Понедельник, Вторник…</b>, Воскресеньедан keyin yana Понедельник.</p><p>“Dushanba” deb yozsangiz, Excel uni tanimaydi va shunchaki <b>nusxalaydi</b>. O‘zbekcha kunlar uchun ro‘yxatni bir marta qo‘shish kerak: <b>Файл › Параметры › Дополнительно › Изменить списки</b>.</p>'; } },
        mon: { src: ['Январь'], gen: function (i) { return MONS[i % 12]; },
              info: function () { return '<h4>Oylar</h4><p>Oylar ham avtomatik davom etadi: Январь, Февраль, Март… (ingliz tilidagi Excel’da January…). Oylik hisobot jadvalining sarlavhalari bir harakatda tayyor.</p>'; } },
        date: { src: ['01.12.2026'], r: true, gen: function (i) { var d = new Date(2026, 11, 1 + i); return pad(d.getDate()) + '.' + pad(d.getMonth() + 1) + '.' + d.getFullYear(); },
              info: function () { return '<h4>Sanalar</h4><p>Sana tortilsa, har qatorda <b>1 kun</b> qo‘shiladi va oy almashishi to‘g‘ri hisoblanadi (31.12 → 01.01). Harorat varag‘i uchun ideal.</p>'; } },
        txtn: { src: ['Palata 1'], gen: function (i) { return 'Palata ' + (i + 1); },
              info: function () { return '<h4>Matn + son</h4><p>Matn oxirida son bo‘lsa, Excel <b>sonni</b> oshiradi, matnni o‘zgartirmaydi: Palata 1, Palata 2… (Bemor 1, Bemor 2…).</p>'; } },
        txt: { src: ['Hamshira'], gen: function () { return 'Hamshira'; },
              info: function () { return '<h4>Oddiy matn — nusxa</h4><p>Excel tanimaydigan matn shunchaki <b>nusxalanadi</b>. Bir xil lavozim yoki bo‘lim nomini ko‘p qatorga yozishning eng tez yo‘li.</p>'; } }
      };
      var cur = 'n1', N = 8, timer = null;
      var ctrlEl = document.getElementById('xf-ctrl'), nEl = document.getElementById('xf-n'), nvEl = document.getElementById('xf-nv');
      var infoEl = document.getElementById('xf-info');
      function draw(filled) {
        var s = S[cur], h = '<tr><th></th><th>A</th></tr>';
        for (var i = 0; i < N; i++) {
          var cls = [], val = '';
          if (i < s.src.length) { val = s.src[i]; cls.push('src'); }
          else if (i < filled) { val = s.gen(i, ctrlEl.checked); cls.push('new'); }
          else if (filled === 0) cls.push('drag');
          if (s.r) cls.push('r');
          h += '<tr><th>' + (i + 1) + '</th><td class="' + cls.join(' ') + '">' + val + '</td></tr>';
        }
        tbl.innerHTML = h;
      }
      function select(k) {
        cur = k; clearInterval(timer);
        var bs = document.querySelectorAll('#xf-starts button');
        for (var i = 0; i < bs.length; i++) bs[i].classList.toggle('on', bs[i].getAttribute('data-s') === k);
        draw(0);
        infoEl.innerHTML = '<h4>Boshlang‘ich qiymat tayyor</h4><p>Endi <b>“Markerni torting”</b> tugmasini bosing — Excel nima qilishini ko‘ring.</p>';
      }
      function go() {
        clearInterval(timer);
        var s = S[cur], k = s.src.length;
        draw(k);
        timer = setInterval(function () {
          k++; draw(k);
          if (k >= N) { clearInterval(timer); infoEl.innerHTML = s.info(ctrlEl.checked); }
        }, 120);
      }
      document.getElementById('xf-starts').addEventListener('click', function (e) {
        var b = e.target.closest('button[data-s]'); if (b) select(b.getAttribute('data-s'));
      });
      document.getElementById('xf-go').addEventListener('click', go);
      nEl.addEventListener('input', function () { N = +nEl.value; nvEl.textContent = N; select(cur); });
      ctrlEl.addEventListener('change', function () { select(cur); });
      select('n1');
    })();

    // ======================================================================
    // 5. TRENAJYOR
    // ======================================================================
    (function () {
      var root = document.getElementById('xq');
      if (!root) return;
      var Q = [
        ['Excel faylining kengaytmasi qaysi?', ['.docx', '.xlsx', '.pptx', '.txt'], 1, 'Excel kitobi — <b>.xlsx</b>. (.docx — Word, .pptx — PowerPoint.)'],
        ['D7 katagi qayerda joylashgan?', ['7-ustun va D-qator kesishmasida', 'D ustun va 7-qator kesishmasida', 'D7 varag‘ida', 'Formula qatorida'], 1, 'Manzil: avval <b>ustun harfi</b>, keyin <b>qator raqami</b>.'],
        ['Faol katakning manzili qayerda ko‘rinadi?', ['Holat satrida', 'Varaq yorlig‘ida', 'Nom maydonida', 'Sarlavha satrida'], 2, '<b>Nom maydoni</b> (Name Box) — formula qatorining chap tomonida.'],
        ['Katakka “36.6” yozildi va u chapga tekislandi (o‘zbek sozlama). Bu nimani bildiradi?', ['Hammasi to‘g‘ri, bu son', 'Excel uni matn deb qabul qildi', 'Bu sana', 'Bu formula'], 1, 'Chapga tekislangan — <b>matn</b>. O‘zbek/rus sozlamada kasr vergul bilan: <b>36,6</b>.'],
        ['Sanani qaysi ko‘rinishda yozish to‘g‘ri?', ['05,03,1985', '05 03 1985', '05.03.1985', '5-mart 1985'], 2, '<b>kun.oy.yil</b> nuqta bilan. Qolganlari matn bo‘lib qoladi.'],
        ['Katakda ##### ko‘rinyapti. Sababi?', ['Ma’lumot o‘chib ketgan', 'Ustun juda tor', 'Formula xato', 'Fayl buzilgan'], 1, 'Son yoki sana ustunga <b>sig‘madi</b>. Ustun chegarasiga 2 marta bosing.'],
        ['A4 ga 1 yozib, markerni A11 gacha 1, 2 … 8 chiqishi uchun qanday tortish kerak?', ['Shift bosib turib', 'Alt bosib turib', 'Ctrl bosib turib', 'Hech narsa bosmasdan'], 2, '<b>Ctrl</b> bosib turilsa, Excel ketma-ketlik yaratadi. Ctrl siz — hammasi 1.'],
        ['Katakdagi matnni o‘chirmasdan tuzatish uchun qaysi tugma?', ['F2', 'F12', 'Delete', 'Esc'], 0, '<b>F2</b> — tahrirlash rejimi, kursor matn oxirida paydo bo‘ladi.'],
        ['Varaq nomini o‘zgartirishning eng tez yo‘li?', ['Fayl › Saqlash', 'Varaq yorlig‘iga 2 marta bosish', 'Ctrl+N', 'Nom maydoniga yozish'], 1, 'Yorliqqa <b>2 marta bosing</b>, yangi nomni yozing, Enter.'],
        ['A3:E11 yozuvi nimani bildiradi?', ['A3 va E11 — ikkita katak', 'A3 dan E11 gacha bo‘lgan barcha kataklar', 'A3 ni E11 ga bo‘lish', '3-dan 11-gacha varaqlar'], 1, 'Ikki nuqta (:) — <b>diapazon</b>: “dan … gacha” to‘rtburchak (5 ustun × 9 qator = 45 katak).']
      ];
      var i = 0, ball = 0;
      var qEl = document.getElementById('xq-q'), oEl = document.getElementById('xq-opts'), eEl = document.getElementById('xq-exp');
      var nBtn = document.getElementById('xq-next'), stEl = document.getElementById('xq-step');
      var bEl = document.getElementById('xq-ball'), fEl = document.getElementById('xq-fill');
      function render() {
        var q = Q[i];
        stEl.textContent = (i + 1) + ' / ' + Q.length; fEl.style.width = (i / Q.length * 100) + '%';
        qEl.textContent = q[0]; eEl.innerHTML = ''; nBtn.disabled = true;
        nBtn.textContent = i === Q.length - 1 ? 'Natijani ko‘rish →' : 'Keyingi savol →';
        oEl.innerHTML = '';
        q[1].forEach(function (t, k) {
          var b = document.createElement('button'); b.type = 'button'; b.textContent = String.fromCharCode(65 + k) + ')  ' + t;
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
      var finished = false;
      nBtn.addEventListener('click', function () {
        if (finished) { finished = false; i = 0; ball = 0; bEl.textContent = '0 ball'; render(); return; }
        i++;
        if (i < Q.length) { render(); return; }
        fEl.style.width = '100%';
        var baho = ball >= 9 ? 5 : ball >= 7 ? 4 : ball >= 5 ? 3 : 2;
        qEl.innerHTML = ''; oEl.innerHTML = '<div class="xq-final"><b>' + ball + ' / ' + Q.length + '</b>Baho: <strong>' + baho + '</strong></div>';
        eEl.innerHTML = ball === Q.length ? 'Ajoyib! Siz amaliy ishga tayyorsiz.' : 'Xato qilgan savollaringiz bo‘yicha tegishli qismni qayta ko‘rib chiqing.';
        nBtn.textContent = 'Qaytadan boshlash ↺'; nBtn.disabled = false;
        finished = true;
      });
      render();
    })();

    // ======================================================================
    // 6. AMALIY ISH QADAMLARI (localStorage)
    // ======================================================================
    (function () {
      var box = document.getElementById('xp-steps');
      if (!box) return;
      var KEY = 'tat-12-qadamlar';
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
    // 7. NAZORAT SAVOLLARI (o'qituvchi)
    // ======================================================================
    var QA = [
      ['Excel nima va u Word’dan nimasi bilan farq qiladi?', '<p><b>Excel</b> — elektron jadvallar dasturi. Word matnli hujjat uchun, Excel esa ustun va qatorlarga bo‘lingan ma’lumotni saqlash, <b>hisoblash, saralash, filtrlash</b> va diagramma chizish uchun. Fayli — <b>.xlsx</b>.</p>'],
      ['Ish kitobi, varaq va katak nima?', '<ul><li><b>Ish kitobi</b> (Workbook) — Excel fayli;</li><li><b>Varaq</b> (Sheet) — kitob ichidagi jadval sahifasi, pastda yorliq ko‘rinishida;</li><li><b>Katak</b> (Cell) — ustun va qator kesishgan joy.</li></ul>'],
      ['Ustun va qatorlar qanday belgilanadi?', '<p>Ustunlar — <b>harflar</b> bilan (A, B … Z, AA … XFD, jami 16 384 ta), qatorlar — <b>raqamlar</b> bilan (1 … 1 048 576).</p>'],
      ['Katak manzili qanday yoziladi? Misol keltiring.', '<p>Avval ustun harfi, keyin qator raqami: <b>C5</b> — C ustun va 5-qator. <b>5C</b> deb yozilmaydi.</p>'],
      ['Nom maydoni va formula qatori nima uchun kerak?', '<p><b>Nom maydoni</b> — faol katak manzilini ko‘rsatadi; unga manzil yozib Enter bossangiz, shu katakka o‘tasiz. <b>Formula qatori</b> — katak ichida aslida nima yozilganini (matn, son yoki formula) ko‘rsatadi va tahrirlashga imkon beradi.</p>'],
      ['Diapazon nima? A3:E11 nechta katakdan iborat?', '<p>Diapazon — to‘rtburchak shakldagi kataklar guruhi. <b>A3:E11</b> — 5 ustun (A–E) × 9 qator (3–11) = <b>45 ta</b> katak.</p>'],
      ['Excel matn, son va sanani qanday ajratadi?', '<p>Kiritilganda: <b>matn chapga</b>, <b>son va sana o‘ngga</b> tekislanadi (format o‘zgartirilmagan bo‘lsa). Son chapga tekislansa — u matn sifatida kiritilgan.</p>'],
      ['Sanani qanday kiritish kerak va nega sana o‘rniga son chiqishi mumkin?', '<p><b>kun.oy.yil</b> — 05.03.1985. Excel sanani 1900-yil 1-yanvardan beri o‘tgan kunlar <b>soni</b> sifatida saqlaydi; agar katak formati “Umumiy/Son” bo‘lsa, shu son ko‘rinadi. Yechim: <b>Bosh sahifa › Son › Qisqa sana</b>.</p>'],
      ['Katakda ##### chiqsa nima qilish kerak?', '<p>Son yoki sana ustunga sig‘magan. Ustun chegarasiga <b>2 marta bosing</b> (avtomatik moslash) yoki chegarani torting.</p>'],
      ['Kiritishni tasdiqlash, bekor qilish va tahrirlash tugmalari?', '<p><b>Enter</b>/<b>Tab</b> — tasdiqlash (pastga/o‘ngga o‘tish); <b>Esc</b> — bekor qilish; <b>F2</b> — tahrirlash; <b>Delete</b> — tozalash; <b>Alt+Enter</b> — katak ichida yangi qator.</p>'],
      ['Avtoto‘ldirish markeri nima va qanday ishlaydi?', '<p>Faol katakning o‘ng pastki burchagidagi kichik kvadrat. Tortilganda Excel qiymatni nusxalaydi yoki ketma-ketlikni davom ettiradi: sonlar (Ctrl bilan yoki ikki katak orqali), hafta kunlari, oylar, sanalar, “Palata 1, Palata 2…”.</p>'],
      ['1 dan 8 gacha raqamlashning ikki usulini ayting.', '<ul><li>A4 ga 1 yozib, markerni <b>Ctrl</b> bosib turib tortish;</li><li>A4 ga 1, A5 ga 2 yozib, ikkalasini belgilab tortish.</li></ul><p>Uchinchi usul: Ctrl siz tortib, ⊞ tugmasidan <b>To‘ldirish (Fill Series)</b> tanlash.</p>'],
      ['Varaq nomi qanday o‘zgartiriladi, yangi varaq qanday qo‘shiladi?', '<p>Yorliqqa <b>2 marta bosish</b> yoki o‘ng tugma › <b>Nomini o‘zgartirish</b>. Yangi varaq — <b>⊕</b> tugmasi yoki <b>Shift+F11</b>.</p>'],
      ['Faylni birinchi marta qanday saqlaymiz?', '<p><b>Ctrl+S</b> (yoki <b>F12</b>) → Ko‘rib chiqish → papka → fayl nomi (Familiya_12-dars) → tur: <b>Excel kitobi (*.xlsx)</b> → Saqlash.</p>']
    ];
    (function () {
      var list = document.getElementById('qa-list');
      if (!list) return;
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

from kit import *

N = 13
TITLE = "13-Dars: Formatlash va Smart jadval — jadvalni bezash"
DESC = "Excel’da jadvalni formatlash: katakchalarni birlashtirish, shrift, Smart jadval (Ctrl+T), son va sana formati, chegara."
KICKER = "13-mavzu • Microsoft Excel • 2-dars"
SPLASH = "Formatlash va Smart jadval:<br>jadvalni chiroyli qilish"
NAV = "Formatlash va Smart jadval"
H1 = "<span>Formatlash</span> va Smart jadval: jadvalni chiroyli qilish"
HERO = ("Kiritilgan ma’lumot tayyor, endi uni <strong>o‘qish oson</strong> qilamiz: sarlavhani o‘rtaga qo‘yamiz, jadvalni <strong>Smart jadval</strong>ga "
        "aylantiramiz (<b>Ctrl+T</b>), narxga <b>«so‘m»</b>, sanaga <b>kun.oy.yil</b> formatini beramiz. Hamma rasmlar — <b>haqiqiy Excel</b>dan.")

SECTIONS = []

SECTIONS.append(("sec-why", "Nega formatlash", "Nega formatlash kerak?",
 "Ikkalasida ham <b>bir xil ma’lumot</b>. Farqi — ko‘rinishida. Chiziqni sudrab ko‘ring.",
 xc("13-xom.png", "13-tayyor.png", "Oldin: xom jadval", "Keyin: formatlangan", "Chapda — formatlanmagan, o‘ngda — Smart jadval, narx va sana formati bilan.")
 + callout(("Eslab qoling:", "formatlash ma’lumotni o‘zgartirmaydi. Katakdagi <b>19600</b> son o‘z holicha qoladi, faqat ekranda <b>19 600 so‘m</b> bo‘lib ko‘rinadi. Formula qatoriga qarasangiz, asl son turadi."))))

SECTIONS.append(("sec-merge", "Sarlavha va shrift", "Sarlavha: birlashtirish va shrift",
 "Jadval nomi odatda jadval kengligi bo‘yicha <b>o‘rtada</b> turadi.",
 fig("13-birlash.png", "A1:E1 belgilanib, <b>Главная › Объединить и поместить в центре</b> bosildi, shrift 14, qalin (Ж).")
 + grid2(
    opcard("🔗", "green", "Birlashtirish", [("mouse", "Sichqoncha", "A1:E1 ni belgilang → <b>Главная</b> → <b>Объединить и поместить в центре</b>"),
                                           ("keys", "Natija", "5 ta katak <b>bitta</b> katakka aylanadi, matn o‘rtada")]),
    opcard("🅰", "blue", "Shrift", [("mouse", "Hajmi", "<b>Главная › Шрифт</b> ro‘yxatidan 14 ni tanlang"),
                                   ("keys", "Qalin", K("Ctrl+B") + " yoki tugma <b>Ж</b>")]))
 + callout(("Ehtiyot bo‘ling:", "birlashtirilgan katak keyin saralash va filtrni buzishi mumkin. Shuning uchun faqat <b>jadval ustidagi sarlavha</b>ni birlashtiring, jadval ichidagi kataklarni emas."), warn=True)))

SECTIONS.append(("sec-table", "Smart jadval", "Smart jadval: Ctrl+T",
 "Oddiy katakchalar to‘plamini <b>aqlli jadval</b>ga aylantirish — bir tugma.",
 grid2(
    opcard("⌨", "green", "Qanday yaratiladi", [("keys", "Tugma", "Jadvalni belgilang (A3:E11) → " + K("Ctrl+T")),
                                                ("mouse", "Oyna", "«<b>Создать таблицу</b>» oynasida <b>Таблица с заголовками</b> belgisi turishi kerak → <b>OK</b>")]),
    opcard("✨", "blue", "Nima beradi", [("keys", "1", "Chiroyli rang, qatorlar navbatma-navbat bo‘yaladi"),
                                         ("keys", "2", "Har ustun sarlavhasida <b>filtr tugmasi</b> (▼)"),
                                         ("keys", "3", "Yangi qator qo‘shsangiz jadval o‘zi <b>kengayadi</b>")]))
 + fig("13-ctrlt.png", "A3:E11 belgilangan, <b>Ctrl+T</b> bosilgan: «Создать таблицу» oynasi. Manzil <code>$A$3:$E$11</code>, «Таблица с заголовками» belgilangan.")
 + sub("Tayyor Smart jadval: qismlarni bosib ko‘ring", ICON_GRID)
 + xz([
   {"img": "13-tayyor.png", "rect": [940, 38, 145, 26], "t": "Konstruktor yorlig‘i", "en": "Table Design / Конструктор таблиц",
    "h": "Smart jadval ichidagi katakni bossangiz, lentada <b>Конструктор таблиц</b> yorlig‘i paydo bo‘ladi. Jadval nomi, uslublar, <b>Строка итогов</b> shu yerda."},
   {"img": "13-tayyor.png", "rect": [8, 92, 124, 26], "t": "Jadval nomi", "en": "Table Name / Имя таблицы",
    "h": "Excel jadvalga o‘zi nom beradi: <b>Таблица1</b>. Keyinroq formulalarda shu nomdan foydalanish mumkin."},
   {"img": "13-tayyor.png", "rect": [44, 330, 900, 26], "t": "Sarlavha qatori va filtr", "en": "Header Row / Строка заголовков",
    "h": "Sarlavha qatori ajralib turadi, har ustunda <b>▼ filtr tugmasi</b> bor. Ularni 16-darsda ishlatamiz."},
   {"img": "13-tayyor.png", "rect": [44, 356, 900, 208], "t": "Navbatma-navbat bo‘yalgan qatorlar", "en": "Banded Rows / Чередующиеся строки",
    "h": "Qatorlar och ko‘k va oq rangda almashadi — ko‘z bir qatordan boshqasiga adashmaydi. Bu <b>Чередующиеся строки</b> belgisi bilan boshqariladi."},
   {"img": "13-tayyor.png", "rect": [366, 356, 175, 208], "t": "Narx ustuni: «so'm» formati", "en": "Number Format / Формат",
    "h": "Katakdagi son <b>19600</b>, ko‘rinishi <b>19 600 so'm</b>. O‘ngga tekislangan — son ekanining belgisi."},
   {"img": "13-tayyor.png", "rect": [700, 356, 245, 208], "t": "Sana ustuni", "en": "Short Date / Краткий формат даты",
    "h": "Sanalar <b>kun.oy.yil</b> ko‘rinishida. Ular ham o‘ngga tekislangan — chunki Excel ularni <b>sana</b> deb biladi."},
  ], label="Smart jadval")))

SECTIONS.append(("sec-numfmt", "Son va sana formati", "Son va sana formati",
 "Katakdagi son o‘zgarmaydi — faqat <b>ko‘rinish</b> o‘zgaradi. Format: <b>Главная › Число</b> ro‘yxati yoki <b>Формат ячеек</b> oynasi.",
 figs(("13-son-spisok.png", "<b>Главная › Число</b> ro‘yxati: Общий, Числовой, Денежный, <b>Краткий формат даты</b>, Процентный ... «<b>Другие числовые форматы...</b>» — to‘liq oyna."),
      ("13-format-yacheek.png", "<b>Формат ячеек › Число › (все форматы)</b>: o‘zingiz yozgan format <b>Тип</b> maydonida, natija <b>Образец</b> da ko‘rinadi."))
 + table(["Maqsad", "Format kodi", "19600 qanday ko‘rinadi"],
         [["Probel bilan ajratilgan son", "<code># ##0</code>", "19 600"],
          ["Narx, «so‘m» qo‘shimchasi bilan", "<code># ##0\" so'm\"</code>", "19 600 so'm"],
          ["Sana (kun.oy.yil)", "«Краткий формат даты»", "23.10.2026"],
          ["Foiz", "<code>0%</code>", "0,25 → 25%"]])
 + callout(("Muhim farq:", "«so'm» oldidagi bo‘sh joy ham <b>qo‘shtirnoq ichida</b> bo‘ladi: <code># ##0\" so'm\"</code>. Agar <code># ##0 \"so'm\"</code> deb yozsangiz (qo‘shtirnoqdan oldin probel), Excel 19600 ni <b>20</b> deb ko‘rsatadi — chunki raqamdan keyingi probel «mingga bo‘lish» belgisi."), warn=True)
 + sub("O‘zingiz sinab ko‘ring: format kodi tekshirgichi", ICON_GRID)
 + '''<div class="xfmt"><div class="xfmt-row"><label>Son:</label><input type="text" id="xfmt-val" value="19600" inputmode="numeric" spellcheck="false">
<label>Format kodi:</label><input type="text" id="xfmt-code" value="# ##0&quot; so'm&quot;" spellcheck="false"></div>
<div class="xfmt-quick"><button type="button" class="nav-btn" data-c="# ##0"># ##0</button><button type="button" class="nav-btn" data-c="# ##0&quot; so'm&quot;"># ##0" so'm" (to‘g‘ri)</button><button type="button" class="nav-btn" data-c="# ##0 &quot;so'm&quot;"># ##0 "so'm" (xato)</button><button type="button" class="nav-btn" data-c="0,00">0,00</button><button type="button" class="nav-btn" data-c="0%">0%</button></div>
<div class="xfmt-out"><span>Katakda ko‘rinadi:</span><b id="xfmt-res">19 600 so'm</b></div><p class="xfmt-note" id="xfmt-note"></p></div>'''))

SECTIONS.append(("sec-border", "Chegara", "Chegara va ustun kengligi",
 "Bosib chiqarilganda jadval chiziqlari ko‘rinishi uchun <b>chegara</b> beriladi.",
 grid2(
   opcard("▦", "green", "Chegara berish", [("mouse", "Belgilang", "A3:E11 ni belgilang"),
                                            ("mouse", "Tugma", "<b>Главная › Границы</b> (shrift ostidagi katakcha belgisi) → <b>Все границы</b>")]),
   opcard("↔", "blue", "Ustun kengligi", [("mouse", "Tez", "Ustun sarlavhalari orasidagi chegarani <b>ikki marta bosing</b> — kenglik matnga moslashadi"),
                                           ("keys", "Belgi", "<b>#####</b> chiqsa — ustun tor, kengaytiring")]))
 + callout(("Smart jadvalda:", "rang tayyor uslub bilan keladi, lekin <b>chop etish</b>da chiziqlar aniq ko‘rinishi uchun ko‘pincha <b>Все границы</b> ham beriladi."))))

QUIZ = [
 ["Smart jadval yaratish uchun qaysi tugmalar bosiladi?", ["Ctrl+S", "Ctrl+T", "Ctrl+N", "Ctrl+B"], 1, "Jadvalni belgilab <b>Ctrl+T</b> bosiladi, «Создать таблицу» oynasi ochiladi."],
 ["«Объединить и поместить в центре» tugmasi nima qiladi?", ["Matnni qalin qiladi", "Belgilangan kataklarni bittaga birlashtirib, matnni o‘rtaga qo‘yadi", "Jadvalni o‘chiradi", "Sahifani chop etadi"], 1, "Sarlavha jadval kengligida o‘rtada turishi uchun ishlatiladi."],
 ["Katak formatini o‘zgartirsak, ichidagi son…", ["o‘zgaradi", "o‘chadi", "o‘zgarmaydi, faqat ko‘rinishi o‘zgaradi", "matnga aylanadi"], 2, "Formula qatorida asl son turadi."],
 ["19600 ni «19 600 so'm» ko‘rinishida ko‘rsatadigan to‘g‘ri format kodi qaysi?", ["# ##0 \"so'm\"", "# ##0\" so'm\"", "0,00", "0%"], 1, "Probel qo‘shtirnoq ichida bo‘lsin. Aks holda raqamdan keyingi probel mingga bo‘ladi va «20so'm» chiqadi."],
 ["Smart jadval ichidagi katakni bossak, lentada qaysi yorliq paydo bo‘ladi?", ["Рецензирование", "Конструктор таблиц", "Вид", "Файл"], 1, "Unda jadval nomi va uslublari bor."],
 ["Katakda ##### ko‘rinsa, sabab nima?", ["Son noto‘g‘ri", "Ustun tor", "Formula xato", "Fayl buzilgan"], 1, "Ustun chegarasini ikki marta bosing yoki kengaytiring."],
 ["Sana ustuniga qaysi format beriladi?", ["Краткий формат даты", "Процентный", "Текстовый", "Дробный"], 0, "Natija: 23.10.2026."],
 ["Smart jadvalning har bir ustun sarlavhasida nima paydo bo‘ladi?", ["Rasm", "Filtr tugmasi (▼)", "Chiziq", "Hech narsa"], 1, "Filtr va saralash 16-darsda."],
 ["Birlashtirilgan katakni jadval ichida ishlatish…", ["tavsiya etiladi", "saralash va filtrni buzishi mumkin", "majburiy", "ruxsat etilmagan"], 1, "Faqat jadval ustidagi sarlavha uchun ishlating."],
 ["«Все границы» nima qiladi?", ["Hamma kataklarga chiziq chizadi", "Hamma kataklarni o‘chiradi", "Faqat tashqi chiziqni o‘chiradi", "Rangni o‘zgartiradi"], 0, "Belgilangan sohadagi har bir katak chegaralanadi."],
]

PRACTICE = dict(
  vars=[("Dorixona zaxirasi", "Dori nomi · Dozasi · Narxi · Soni · Yaroqlilik muddati", "8 qator"),
        ("Tibbiy jihozlar", "Jihoz nomi · Modeli · Narxi · Soni · Xarid sanasi", "8 qator"),
        ("Laboratoriya reaktivlari", "Reaktiv nomi · Hajmi · Narxi · Soni · Yaroqlilik muddati", "8 qator"),
        ("Bog‘lov materiallari", "Material nomi · O‘lchami · Narxi · Soni · Yaroqlilik muddati", "8 qator")],
  steps=["A1 ga sarlavhani yozing, <b>A1:E1</b> ni belgilab <b>«Объединить и поместить в центре»</b> bosing; shrift <b>14</b>, qalin.",
         "3-qatordan boshlab jadvalni kiriting (variantdagidek).",
         "<b>A3:E11</b> ni belgilab " + K("Ctrl+T") + " bosing; «<b>Таблица с заголовками</b>» belgisi turishini tekshiring → <b>OK</b>.",
         "<b>Narxi</b> ustuniga son formati bering: <b>Формат ячеек › (все форматы)</b> → <code># ##0\" so'm\"</code>.",
         "<b>Sana</b> ustuniga <b>«Краткий формат даты»</b> formatini bering.",
         "Jadvalga <b>«Все границы»</b> chegarasini bering, sarlavha qatorini qalin qiling.",
         "Ustunlar kengligini matnga moslang (<b>#####</b> qolmasin).",
         "Faylni <b>Familiya_13-dars.xlsx</b> nomi bilan saqlang (" + K("Ctrl+S") + ")."],
  rubric=[["Sarlavha A1:E1 birlashtirilgan, o‘rtada, shrift 14, qalin", "1", "A1 ni bosib formula qatori va Shrift ko‘riladi"],
          ["Smart jadval yaratilgan (filtr tugmalari bor)", "1", "Sarlavha qatorida ▼ belgilari"],
          ["Narx ustunida «so'm» formati to‘g‘ri (19 600 so'm)", "1", "Katakni bosganda formula qatorida faqat son"],
          ["Sana ustuni sana formatida", "1", "Sanalar o‘ngga tekislangan"],
          ["Chegara, ustun kengligi, fayl nomi", "1", "Ko‘z bilan; ##### yo‘q"]],
)

TEACHER = dict(
  plan_intro="Dars <b>80 daqiqa</b>: 12-dars takrorlanadi, keyin formatlash. Maqsad — talaba <b>Ctrl+T</b>, son va sana formatini mustaqil bajarsin.",
  plan=[["0–10", "Takrorlash", "12-dars savollari: katak manzili, Tab/Enter, sana kiritish", "Javob beradi"],
        ["10–25", "Sarlavha va shrift", "«Oldin/Keyin» sliderini ko‘rsatadi; birlashtirishni namoyish qiladi", "Excel’da A1:E1 ni birlashtiradi"],
        ["25–40", "Smart jadval", "Ctrl+T, xaritadagi bo‘laklarni birma-bir tushuntiradi", "Jadvalni kiritib, Ctrl+T bosadi"],
        ["40–55", "Son va sana formati", "Format kodi tekshirgichida «so'm» xatosini ko‘rsatadi", "Formatlarni sinab ko‘radi"],
        ["55–60", "Trenajyor", "Sinfda 10 ta savolni birga yechadi", "Telefon/kompyuterda yechadi"],
        ["60–80", "Amaliy ish", "Variantlarni tarqatadi, yurib tekshiradi", "Variantni bajarib saqlaydi"]],
  say=[("Albatta aytib o‘ting", [
         "Formatlash — <b>ko‘rinish</b>, ma’lumot o‘zgarmaydi (formula qatoriga qarang).",
         "Smart jadval — faqat chiroyli emas, <b>aqlli</b>: filtr, kengayish, nom.",
         "Birlashtirishni faqat sarlavhada ishlating.",
         "Format kodida «so'm» oldidagi probel qo‘shtirnoq ichida bo‘lsin."])],
  check_intro="Ishni 5 mezon bo‘yicha tekshiring (har biri 1 ball). Eng ko‘p uchraydigan xatolar quyida.",
  check=[("Eng ko‘p xatolar", "⚠", "red", [("keys", "1", "Probel qo‘shtirnoqdan tashqarida — narx «20so'm» bo‘lib qoladi"),
                                          ("keys", "2", "Sana matn sifatida kiritilgan (chapga tekislangan)"),
                                          ("keys", "3", "Jadval ichida birlashtirish ishlatilgan"),
                                          ("keys", "4", "Ctrl+T bosishdan oldin jadval belgilanmagan")])],
)

QA = [
 ["Smart jadval oddiy jadvaldan nimasi bilan farq qiladi?", "Filtr tugmalari, tayyor uslub, nomi bor, yangi qator qo‘shilsa avtomatik kengayadi, formulalarni nom bilan yozish mumkin."],
 ["Narx «20so'm» bo‘lib qoldi, nima qilish kerak?", "Format kodida qo‘shtirnoqdan oldingi probelni qo‘shtirnoq ichiga olib o‘ting: <code># ##0\" so'm\"</code>."],
 ["Birlashtirilgan katakni qanday bekor qilish mumkin?", "Katakni belgilang va yana «Объединить и поместить в центре» ni bosing."],
 ["Smart jadvalni oddiy diapazonga qanday qaytarish mumkin?", "<b>Конструктор таблиц › Преобразовать в диапазон</b>."],
 ["Sana nega 45000 ko‘rinishida chiqdi?", "Katak formati «Общий». «Краткий формат даты» ni tanlang."],
 ["Formatlash formulalarga ta’sir qiladimi?", "Yo‘q, ma’lumot o‘zgarmaydi."],
 ["Chegara berish va jadval uslubi bir narsami?", "Yo‘q. Uslub — fon va qator ranglari, chegara — chiziqlar. Ikkalasini ham berish mumkin."],
 ["Ctrl+T bosganda «Создать таблицу» oynasi chiqmasa?", "Jadval belgilanmagan yoki katak bo‘sh joyda turibdi. Avval A3:E11 ni belgilang."],
]

JS = r'''
(function () {
  var val = document.getElementById('xfmt-val'), code = document.getElementById('xfmt-code'), res = document.getElementById('xfmt-res'), note = document.getElementById('xfmt-note');
  if (!val) return;
  function group(n) { return String(Math.abs(Math.round(n))).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }
  function render() {
    var n = parseFloat(String(val.value).replace(/\s/g, '').replace(',', '.'));
    var c = code.value;
    if (isNaN(n)) { res.textContent = '—'; note.textContent = 'Son kiriting.'; return; }
    var tokens = [], re = /"([^"]*)"|([^"]+)/g, m;
    while ((m = re.exec(c))) tokens.push(m[1] !== undefined ? { lit: m[1] } : { fmt: m[2] });
    var scale = 0;
    tokens.forEach(function (t) { if (t.fmt !== undefined && /[0#]\s+$/.test(t.fmt)) scale = 1; });
    var v = n / Math.pow(1000, scale), out = '';
    tokens.forEach(function (t) {
      if (t.lit !== undefined) { out += t.lit; return; }
      var f = t.fmt;
      if (/%/.test(f)) { out += Math.round(v * 100) + '%'; return; }
      if (/0,0+/.test(f)) { out += v.toFixed(f.split(',')[1].length).replace('.', ','); return; }
      if (/#\s?##0/.test(f)) { out += group(v) + (/\s+$/.test(f) && !scale ? ' ' : ''); return; }
      if (/[0#]/.test(f)) { out += String(Math.round(v)); return; }
      out += f;
    });
    res.textContent = out;
    note.textContent = scale ? 'Diqqat: raqamdan keyin qo‘shtirnoqsiz probel turibdi — Excel sonni 1000 ga bo‘ladi!' : '';
  }
  val.addEventListener('input', render); code.addEventListener('input', render);
  document.querySelectorAll('.xfmt-quick button').forEach(function (b) { b.addEventListener('click', function () { code.value = b.getAttribute('data-c'); render(); }); });
  render();
})();
'''

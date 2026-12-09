from kit import *

N = 16
TITLE = "16-Dars: Saralash, filtr, shartli formatlash va kiritishni tekshirish"
DESC = "Excel’da ma’lumotni saralash, filtrlash (Ctrl+Shift+L), shartli formatlash, ro‘yxat (Проверка данных) va sarlavhani qotirish."
KICKER = "16-mavzu • Microsoft Excel • 5-dars"
SPLASH = "Saralash va filtr:<br>kerakli ma’lumotni topish"
NAV = "Saralash va filtr"
H1 = "<span>Saralash</span> va filtr: kerakli ma’lumotni topish"
HERO = ("30 ta bemor ro‘yxatida <strong>eng kattasini</strong>, <strong>faqat xirurgiya</strong>dagilarni, <strong>harorati baland</strong> bo‘lganlarni qanday tez topamiz? "
        "<b>Saralash</b>, <b>filtr</b>, <b>shartli formatlash</b>, <b>ro‘yxat</b> va <b>qotirish</b> — bu darsning 5 ta asosiy asbobi. Hamma rasmlar — <b>haqiqiy Excel</b>dan.")

SECTIONS = []

SECTIONS.append(("sec-sort", "Saralash", "Saralash: tartibga solish",
 "Jadvalni biror ustun bo‘yicha <b>o‘sish</b> yoki <b>kamayish</b> tartibida joylashtirish. Hamma qator o‘zi bilan birga ko‘chadi.",
 fig("16-sort-dialog.png", "<b>Данные › Сортировка</b>: «Сортировать по» da ustunni, «Порядок» da tartibni tanlang. «<b>Мои данные содержат заголовки</b>» belgisi turishi kerak.")
 + fig("16-saralandi.png", "«Yoshi» ustuni bo‘yicha <b>kamayish</b> tartibida saralangan: eng keksa bemor (84) birinchi.")
 + grid2(
   opcard("↕", "green", "Tezkor usul", [("mouse", "Belgilang", "Saralanadigan ustundagi bitta katakni bosing (masalan C4)"),
                                        ("mouse", "Tugma", "<b>Данные</b> → <b>А→Я</b> (o‘sish) yoki <b>Я→А</b> (kamayish)")]),
   opcard("⚙", "blue", "Oyna orqali", [("mouse", "1", "Jadval ichida katakni bosing → <b>Данные › Сортировка</b>"),
                                       ("mouse", "2", "<b>Сортировать по</b> → «Yoshi», <b>Порядок</b> → «От большего к меньшему»"),
                                       ("keys", "3", "<b>OK</b>")]))
 + callout(("Muhim:", "saralashda <b>butun jadvalni</b> belgilang (yoki bitta katak). Faqat bitta ustunni belgilab saralasangiz, boshqa ustunlar joyida qoladi va ma’lumot <b>aralashib ketadi</b>."), warn=True)))

SECTIONS.append(("sec-filter", "Filtr", "Filtr: faqat kerakli qatorlar",
 "Filtr ortiqcha qatorlarni <b>vaqtincha yashiradi</b>. O‘chirmaydi.",
 figs(("16-filtr.png", "<b>Ctrl+Shift+L</b> bosildi: har ustun sarlavhasida <b>▼</b> tugmasi paydo bo‘ldi."),
      ("16-filtr-menyu.png", "«Bo‘lim» ▼ tugmasi ochildi: faqat kerakli bo‘limni belgilab <b>OK</b> bosish mumkin."))
 + fig("16-filtr-natija.png", "Ikkita shart: <b>Bo‘lim = Xirurgiya</b> va <b>Yoshi &gt; 60</b>. Natija: 30 tadan <b>1</b> ta qator (holat satrida «<b>Найдено записей: 1 из 30</b>»). Filtr qo‘yilgan ustun sarlavhasida <b>voronka</b> belgisi.")
 + grid2(opcard("🔍", "green", "Filtrni qo‘yish va olib tashlash", [("keys", "Yoqish", K("Ctrl+Shift+L") + " (yoki <b>Данные › Фильтр</b>)"),
                                                                     ("mouse", "Sonli shart", "▼ → <b>Числовые фильтры</b> → <b>Больше…</b> → 60"),
                                                                     ("mouse", "Tozalash", "<b>Данные › Очистить</b> — filtr olib tashlanadi, hamma qator qaytadi")]))
 + callout(("Eslab qoling:", "filtr natijasida qatorlar raqami <b>ko‘k</b> bo‘ladi va ba’zi raqamlar tushib qoladi (17, 18 ...). Bu yashirilgan qatorlar — ular o‘chmagan."))))

SECTIONS.append(("sec-cf", "Shartli formatlash", "Shartli formatlash: rangli ogohlantirish",
 "Harorat <b>37,5</b> dan baland bo‘lsa katak <b>qizilga</b> bo‘yaladi — qo‘lda emas, <b>avtomatik</b>.",
 fig("16-shartli.png", "<b>Главная › Условное форматирование › Правила выделения ячеек › Больше…</b>: 37,5 dan katta harorat qizil. Qiymat o‘zgarsa, rang ham o‘zgaradi.")
 + grid2(opcard("🎨", "red", "Qadamlar", [("mouse", "1", "<b>Harorat</b> ustunini belgilang (E4:E33)"),
                                         ("mouse", "2", "<b>Главная › Условное форматирование › Правила выделения ячеек › Больше…</b>"),
                                         ("keys", "3", "<b>37,5</b> ni yozing, rangni tanlang (qizil to‘ldirish) → <b>OK</b>")]))))

SECTIONS.append(("sec-list", "Ro‘yxat", "Ro‘yxat: kiritishni tekshirish",
 "Bo‘lim nomini har safar yozish o‘rniga <b>ro‘yxatdan tanlash</b>: xatolar kamayadi.",
 figs(("16-validatsiya.png", "<b>Данные › Проверка данных</b>: «Тип данных» — <b>Список</b>, «Источник» da qiymatlar <b>nuqta-vergul (;)</b> bilan ajratilgan."),
      ("16-spisok.png", "Natija: D6 katakda <b>▼</b>; ro‘yxatdan bo‘limni tanlash mumkin. Ro‘yxatda yo‘q so‘zni yozib bo‘lmaydi."))
 + callout(("Muhim:", "ro‘yxat elementlarini <b>;</b> (nuqta-vergul) bilan yozing — rus tilidagi Excel’da ajratuvchi shu. Ingliz Excel’da vergul."), warn=True)))

SECTIONS.append(("sec-freeze", "Qotirish", "Sarlavhani qotirish",
 "Jadval uzun bo‘lsa, pastga tushganda <b>ustun nomlari</b> ko‘zdan yo‘qoladi. Qotirsak — doim tepada turadi.",
 fig("16-zakrep.png", "A4 belgilanib <b>Вид › Закрепить области › Закрепить области</b> bosildi. 18-qatorga tushganda ham sarlavha (1–3 qatorlar) yuqorida turibdi.")
 + grid2(opcard("📌", "green", "Qanday qotiriladi", [("mouse", "1", "Sarlavhadan <b>keyingi</b> qatorning birinchi katagini tanlang (A4)"),
                                                      ("mouse", "2", "<b>Вид › Закрепить области › Закрепить области</b>"),
                                                      ("mouse", "3", "Bekor qilish: <b>Вид › Закрепить области › Снять закрепление областей</b>")]))
 + sub("Ro‘yxatni o‘zingiz saralab ko‘ring", ICON_GRID)
 + '''<div class="xsrt"><p class="xsrt-note">Bu — kichik mashq (haqiqiy Excel emas). Sarlavhani bossangiz jadval shu ustun bo‘yicha saralanadi; filtr sozlamalari quyida.</p>
<div class="xsrt-ctrl"><label>Bo‘lim:</label><select id="xsrt-dep"><option value="">Hammasi</option><option>Terapiya</option><option>Kardiologiya</option><option>Pediatriya</option><option>Nevrologiya</option><option>Xirurgiya</option></select>
<label>Yoshi &gt;</label><input type="number" id="xsrt-age" value="0" min="0" max="120"><label>Harorat &gt;</label><input type="number" id="xsrt-t" value="0" step="0.1" min="0" max="45"></div>
<div class="table-container"><table class="ext-table xsrt-table"><thead><tr><th data-k="0">№</th><th data-k="1">F.I.Sh.</th><th data-k="2">Yoshi</th><th data-k="3">Bo‘lim</th><th data-k="4">Harorat</th><th data-k="5">Puls</th></tr></thead><tbody id="xsrt-body"></tbody></table></div>
<p class="xsrt-count" id="xsrt-count"></p></div>'''))

QUIZ = [
 ["Saralash qaysi lenta yorlig‘ida?", ["Главная", "Данные", "Вид", "Вставка"], 1, "<b>Данные › Сортировка</b> (yoki А→Я, Я→А tugmalari)."],
 ["Filtrni tezda yoqish uchun?", ["Ctrl+Shift+L", "Ctrl+T", "F2", "Ctrl+P"], 0, "Ctrl+Shift+L — filtrni yoqadi va o‘chiradi."],
 ["Filtr qatorlarni…", ["o‘chiradi", "vaqtincha yashiradi", "saralaydi", "bo‘yaydi"], 1, "Yashirilgan qatorlar fayldan o‘chmaydi."],
 ["Saralashda faqat bitta ustun belgilansa nima bo‘lishi mumkin?", ["Hech narsa", "Boshqa ustunlar joyida qolib, ma’lumot aralashadi", "Fayl o‘chadi", "Rang o‘zgaradi"], 1, "Butun jadval bilan saralang."],
 ["37,5 dan yuqori haroratni qizil qilish qaysi asbob bilan?", ["Сортировка", "Фильтр", "Условное форматирование", "Закрепить области"], 2, "Shartli formatlash qiymatga qarab rang beradi."],
 ["Ochiladigan ro‘yxat qaysi asbob bilan yaratiladi?", ["Проверка данных", "Условное форматирование", "Фильтр", "Закрепить области"], 0, "<b>Данные › Проверка данных › Список</b>."],
 ["Ro‘yxat elementlari rus Excel’da nima bilan ajratiladi?", ["Vergul", "Nuqta-vergul (;)", "Nuqta", "Probel"], 1, "Rus interfeysida — ;"],
 ["Sarlavhani qotirish uchun qaysi katak tanlanadi?", ["Sarlavha katagi", "Sarlavhadan keyingi qatordagi katak", "Oxirgi katak", "Istalgan"], 1, "Tanlangan katakdan <b>yuqori</b> qatorlar qotadi."],
 ["Filtr natijasida holat satrida nima ko‘rinadi?", ["Найдено записей: 1 из 30", "Готово", "Режим ввода", "Нет"], 0, "Nechta qator topilgani yoziladi."],
 ["Filtrni tozalab hamma qatorni qaytarish?", ["Данные › Очистить", "Ctrl+Z ko‘p marta", "Faylni yopish", "Qatorlarni o‘chirish"], 0, "«Очистить» tugmasi."],
]

PRACTICE = dict(
  start=True,
  vars=[("Statsionar bemorlari", "№ · F.I.Sh. · Yoshi · Bo‘lim · Harorat · Puls", "30 qator, «1-variant» varag‘i"),
        ("Dorixona ombori", "№ · Dori · Narxi · Qoldiq · Bo‘lim", "30 qator, «2-variant» varag‘i"),
        ("Qon tahlili", "№ · Bemor · Gemoglobin · Leykotsit · Natija", "30 qator, «3-variant» varag‘i"),
        ("Shifoxona xodimlari", "№ · F.I.Sh. · Lavozim · Staj · Oylik", "30 qator, «4-variant» varag‘i")],
  steps=["<b>Boshlang‘ich fayl</b>ni oching, o‘z variantingiz varag‘ini tanlang (jadval tayyor).",
         "Jadvalni <b>kamayish</b> tartibida saralang (<b>Данные › Сортировка</b>), masalan «Yoshi» bo‘yicha.",
         K("Ctrl+Shift+L") + " bilan filtr qo‘ying; variantdagi 2 ta shart bo‘yicha qatorlarni toping va <b>javobni yozing</b>. Keyin filtrni tozalang.",
         "<b>Harorat</b> (yoki o‘z ustuningiz) bo‘yicha <b>shartli formatlash</b> bering (variantdagi shart, qizil rang).",
         "Matnli ustunga <b>ro‘yxat</b> qo‘ying: <b>Данные › Проверка данных › Список</b> (qiymatlar <b>;</b> bilan).",
         "Sarlavhani qotiring: <b>A4</b> ni tanlab <b>Вид › Закрепить области</b>.",
         "Faylni <b>Familiya_16-dars.xlsx</b> nomi bilan saqlang."],
  rubric=[["Jadval to‘g‘ri tartibda saralangan", "1", "birinchi 6 qatorni namuna bilan solishtirish"],
          ["Filtr savoliga javob to‘g‘ri", "1", "o‘qituvchi kalitida javob bor"],
          ["Shartli formatlash berilgan", "1", "qiymat o‘zgarsa rang o‘zgaradi"],
          ["Ro‘yxat (Проверка данных) ishlaydi", "1", "katakda ▼ tugmasi bor"],
          ["Sarlavha qotirilgan, fayl nomi to‘g‘ri", "1", "pastga tushganda sarlavha turadi"]],
)

TEACHER = dict(
  plan_intro="Dars <b>80 daqiqa</b>. Talabalarga <b>boshlang‘ich fayl</b> beriladi — ular jadvalni qayta yozmaydi, faqat 5 asbobni ishlatadi.",
  plan=[["0–10", "Takrorlash", "Funksiyalar (15-dars) savollari", "Javob beradi"],
        ["10–25", "Saralash va filtr", "Rasmlar va mashq jadvalidan namoyish", "Faylda saralaydi, filtr qo‘yadi"],
        ["25–40", "Shartli formatlash", "Rangli harorat misoli", "Shart yaratadi"],
        ["40–50", "Ro‘yxat va qotirish", "Проверка данных, Закрепить области", "Ro‘yxat va qotirishni bajaradi"],
        ["50–60", "Trenajyor", "10 ta savol", "Yechadi"],
        ["60–80", "Amaliy ish", "Variantlarni tarqatadi, boshlang‘ich fayl", "Variantni bajaradi"]],
  say=[("Albatta aytib o‘ting", [
         "Saralashda <b>butun jadval</b> ishtirok etsin, aks holda ma’lumot aralashadi.",
         "Filtr qatorlarni <b>o‘chirmaydi</b>, yashiradi.",
         "Shartli formatlash — qiymatga qarab <b>avtomatik</b> rang.",
         "Rus Excel’da ro‘yxat elementlari <b>;</b> bilan yoziladi."])],
  check_intro="5 mezon, har biri 1 ball.",
  check=[("Eng ko‘p xatolar", "⚠", "red", [("keys", "1", "Faqat bitta ustun saralangan — ma’lumot aralashgan"),
                                          ("keys", "2", "Filtr tozalanmagan, javob esa to‘liq jadvalga yozilgan"),
                                          ("keys", "3", "Ro‘yxat elementlari vergul bilan yozilgan (bitta element bo‘lib qoladi)"),
                                          ("keys", "4", "Qotirishda noto‘g‘ri katak tanlangan (sarlavha ham qotmagan)")])],
)

QA = [
 ["Saralash va filtrning farqi nima?", "Saralash qatorlar tartibini o‘zgartiradi. Filtr kerak bo‘lmagan qatorlarni yashiradi."],
 ["Filtr qo‘yganimda ba’zi qatorlar yo‘qoldi, o‘chdimi?", "Yo‘q, yashirilgan. «Очистить» ni bosing."],
 ["Saralagandan keyin № tartibi buzildi?", "Normal. Tartibni qaytarish uchun № bo‘yicha o‘sish tartibida saralang."],
 ["Shartli formatlashni qanday olib tashlash mumkin?", "<b>Условное форматирование › Удалить правила › Удалить правила из выделенных ячеек</b>."],
 ["Ro‘yxatda ▼ ko‘rinmayapti?", "Katakni bosing — ▼ faqat belgilangan katakda ko‘rinadi."],
 ["Qotirishni qanday bekor qilish mumkin?", "<b>Вид › Закрепить области › Снять закрепление областей</b>."],
 ["Ikkita shart bilan filtr qanday qilinadi?", "Har ustundagi ▼ dan alohida shart bering. Shartlar <b>va</b> bilan birlashadi."],
 ["Smart jadvalda saralash va filtr o‘zi bormi?", "Ha: har sarlavhada ▼ tayyor (13-dars)."],
]

JS = r'''
(function () {
  var body = document.getElementById('xsrt-body'); if (!body) return;
  var D = [[12,'Toshmatov Dilshod',84,'Kardiologiya',38.9,59],[3,'Hasanov Javohir',81,'Pediatriya',37.6,100],[15,'Yusupov Sherzod',80,'Pediatriya',37.1,59],
    [27,'Yusupova Madina',78,'Kardiologiya',38.0,92],[2,'Rahimova Sevara',73,'Pediatriya',39.1,97],[8,'Xolmatova Madina',73,'Nevrologiya',38.3,70],
    [17,'Saidov Otabek',68,'Xirurgiya',37.2,92],[19,'Rustamova Kamola',66,'Terapiya',38.8,71],[25,'Qodirova Malika',64,'Kardiologiya',37.1,110],
    [1,'Qodirova Sevara',56,'Pediatriya',36.7,61],[22,'Mirzayeva Shahnoza',55,'Terapiya',37.5,87],[5,'Hasanova Sevara',54,'Terapiya',39.0,71],
    [24,'Xolmatov Akmal',53,'Nevrologiya',38.0,61],[18,'Usmonova Feruza',51,'Xirurgiya',39.1,98],[20,'Yusupov Sardor',50,'Nevrologiya',38.2,65],
    [30,'Sobirov Bekzod',44,'Kardiologiya',36.8,103],[10,'Karimov Anvar',43,'Xirurgiya',36.4,92],[7,'Hasanov Otabek',39,'Kardiologiya',36.4,101],
    [6,'Ismoilov Otabek',31,'Kardiologiya',37.6,91],[21,'Ergashev Dilshod',29,'Kardiologiya',36.1,67],[11,'Toshmatova Feruza',26,'Xirurgiya',38.2,106],
    [9,'Rustamov Bekzod',23,'Xirurgiya',38.6,109],[14,'Toshmatova Shahnoza',23,'Nevrologiya',36.1,58],[23,'Xolmatova Feruza',22,'Terapiya',38.5,93],
    [29,'Toshmatova Sherzod',22,'Terapiya',36.3,63],[16,'Hasanov Otabek',16,'Kardiologiya',38.1,70],[4,'Xolmatova Gulnora',14,'Nevrologiya',38.8,69]];
  var dep = document.getElementById('xsrt-dep'), age = document.getElementById('xsrt-age'), tmp = document.getElementById('xsrt-t'), cnt = document.getElementById('xsrt-count');
  var key = 2, dir = -1;
  function render() {
    var a = parseFloat(age.value) || 0, t = parseFloat(tmp.value) || 0;
    var rows = D.filter(function (r) { return (!dep.value || r[3] === dep.value) && r[2] > a && r[4] > t; });
    rows.sort(function (x, y) { var p = x[key], q = y[key]; return (p > q ? 1 : p < q ? -1 : 0) * dir; });
    body.innerHTML = rows.map(function (r) { return '<tr>' + r.map(function (v, i) { return '<td' + (i === 4 && v > 37.5 ? ' style="color:#9c0006;background:#ffc7ce"' : '') + '>' + (i === 4 ? String(v).replace('.', ',') : v) + '</td>'; }).join('') + '</tr>'; }).join('');
    cnt.textContent = 'Найдено записей: ' + rows.length + ' из ' + D.length;
  }
  document.querySelectorAll('.xsrt-table th').forEach(function (th) {
    th.style.cursor = 'pointer'; th.title = 'Shu ustun bo‘yicha saralash';
    th.addEventListener('click', function () { var k = +th.getAttribute('data-k'); if (k === key) dir = -dir; else { key = k; dir = 1; } render(); });
  });
  [dep, age, tmp].forEach(function (e) { e.addEventListener('input', render); });
  render();
})();
'''

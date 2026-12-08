# -*- coding: utf-8 -*-
"""19-dars: Word chop etish panelining interaktiv tushuntirishi.
Rasm: images/panel-pechat.png (293 x 646 px). Tugmalar rasm ustiga joylashtirilgan sohalar (px bo'yicha)."""
import json

WORD_SIZE = (293, 646)
EXCEL_SIZE = (255, 595)
PPT_SIZE = (255, 550)

# id, soha (x, y, eni, bo'yi), rus yozuvi, sarlavha, nima qiladi, hayotiy misollar, maslahat
WORD = [
    dict(id="print", r=(30, 54, 82, 86), ru="Печать", t="Chop etish tugmasi",
         what="Yuqoridagi hamma sozlamalar bilan hujjatni printerga yuboradi. Printer sifatida \"Microsoft Print to PDF\" tanlangan bo'lsa, qog'oz o'rniga PDF fayl yaratadi.",
         ex=["Ariza yozdingiz, ko'rinish oynasida hammasi joyida: shundan keyingina bosasiz.",
             "Hisobotni qog'ozsiz topshirish kerak: printerni \"Print to PDF\" qilib shu tugmani bosasiz, PDF tayyor."],
         tip="Bosilgan zahoti qog'oz chiqa boshlaydi, qaytarib bo'lmaydi. Avval to'rtta tekshiruvni (printer, bet soni, ko'rinish, nusxa) o'tkazing."),
    dict(id="copies", r=(126, 54, 120, 26), ru="Копии", t="Nusxalar soni",
         what="Hujjatdan nechta nusxa chiqishini belgilaydi. Raqamni yozasiz yoki strelkalar bilan o'zgartirasiz.",
         ex=["Guruhda 25 talaba bor, tarqatma uchun 25 nusxa kerak: maydonga 25 yozasiz.",
             "Ariza ikki nusxa: biri qabul qilinadi, ikkinchisi imzo bilan sizda qoladi. Nusxa: 2."],
         tip="Katta son (50, 100) yozishdan oldin bitta nusxani chiqarib, tekshirib oling: xato bo'lsa, ortiqcha qog'oz ketadi."),
    dict(id="printer", r=(30, 176, 229, 43), ru="Принтер", t="Printer tanlash",
         what="Hujjat qaysi qurilmaga ketishini tanlaydi. Pastida holat yoziladi: \"Готово\" (tayyor) yoki \"Не подключен\" (ulanmagan).",
         ex=["Texnikumdagi Canon printeriga chiqarish: shuni ro'yxatdan tanlaysiz.",
             "PDF fayl kerak: \"Microsoft Print to PDF\" ni tanlaysiz."],
         tip="Noto'g'ri printer tanlansa, hujjat boshqa xonadagi printerga chiqib ketishi mumkin. Har gal printer nomini o'qing."),
    dict(id="props", r=(148, 226, 108, 15), ru="Свойства принтера", t="Printer xossalari",
         what="Printerning o'z sozlamalari oynasini ochadi: bosma sifati (qoralama yoki oddiy), rangli yoki oq-qora, qog'oz turi.",
         ex=["Qoralamani chiqaryapsiz: sifatni pasaytirsangiz, toner tejaladi.",
             "Matn oq-qora: rangli bo'yoqni ishlatmaslik uchun \"oq-qora\" ni tanlaysiz."],
         tip="Umumiy kompyuterda oldingi foydalanuvchining sozlamalari qolgan bo'lishi mumkin: rangli chiqib ketmasligi uchun shu yerni tekshiring."),
    dict(id="range", r=(30, 272, 229, 43), ru="Напечатать все страницы", t="Nimani chiqarish",
         what="Hujjatning qaysi qismi chiqishini tanlaydi: hammasi, belgilangan matn, faqat joriy bet yoki o'zingiz yozgan betlar.",
         ex=["12 betlik referatdan ekranda turgan bitta betni olish kerak: \"Напечатать текущую страницу\".",
             "Katta matndan bitta abzatsni belgilab, faqat o'shani chiqarish: \"Напечатать выделенный фрагмент\"."],
         tip="\"Настраиваемая печать\" ni tanlasangiz, betlarni o'zingiz yozasiz (pastdagi \"Страницы\" maydoni)."),
    dict(id="pages", r=(30, 321, 215, 23), ru="Страницы", t="Bet raqamlari",
         what="Aniq betlarni yozish uchun maydon. Bitta bet: 2. Oraliq: 1-3. Alohida betlar: 1,3,5. Oxirigacha: 2-.",
         ex=["7-bet printerda g'ijimlanib qoldi: maydonga 7 yozib, faqat o'shani qayta chiqarasiz.",
             "Titul bet kerak emas, qolgani kerak: 2- yozasiz."],
         tip="Maydon bo'sh bo'lsa, \"Все страницы\" ishlaydi. Bet raqami yozilmasa, ro'yxatdan \"Настраиваемая печать\" tanlangan bo'lsin."),
    dict(id="sides", r=(30, 345, 229, 43), ru="Односторонняя печать", t="Bir yoki ikki tomonlama",
         what="Qog'ozning bir tomoniga yoki ikkala tomoniga chiqarishni tanlaydi. Qo'lda ikki tomonlama rejimda Word bir tomonni chiqaradi, so'ng qog'ozni teskari solishni so'raydi.",
         ex=["Parvarish yo'riqnomasi 8 bet: ikki tomonlama bilan 4 varaq ketadi, qog'oz tejaladi.",
             "Rasmiy ariza yoki bemor kartasi: bir tomonlama."],
         tip="Bizning printerda avtomatik ikki tomonlama yo'q: faqat \"Печать вручную на обеих сторонах\" mavjud."),
    dict(id="collate", r=(30, 392, 229, 43), ru="Разобрать по копиям", t="Nusxalarni to'plam qilib tartiblash",
         what="Bir nechta nusxa chiqarganda betlarning tartibini belgilaydi. \"1,2,3  1,2,3  1,2,3\": har bir nusxa tayyor to'plam (1, 2, 3-bet ketma-ket). \"Не разбирать\" bo'lsa: 1,1,1  2,2,2  3,3,3: avval hamma nusxaning 1-beti, keyin 2-beti.",
         ex=["3 betlik tarqatmani 10 talabaga: \"Разобрать\" tanlansa, 10 ta tayyor to'plam chiqadi, qo'lda terish shart emas.",
             "Bir betlik e'lonni 30 nusxa chiqarish: farqi yo'q, ikkalasi ham bir xil."],
         tip="Ko'p betli hujjatni ko'p nusxada chiqarayotgan bo'lsangiz, odatda \"Разобрать по копиям\" qoldiriladi."),
    dict(id="orient", r=(30, 438, 229, 43), ru="Книжная ориентация", t="Varaq yo'nalishi",
         what="Varaq tik (kitob) yoki yotiq (albom) turishini tanlaydi.",
         ex=["Ariza, xat, hisobot: kitob ko'rinishida (tik).",
             "Keng jadval (ko'p ustunli Excel) yoki harorat grafigi: albom (yotiq) ko'rinishida."],
         tip="Yo'nalishni o'zgartirgach, o'ng tomondagi ko'rinishni qaytadan tekshiring: bet soni o'zgargan bo'lishi mumkin."),
    dict(id="size", r=(30, 484, 229, 43), ru="A4", t="Qog'oz o'lchami",
         what="Hujjat qanday o'lchamdagi qog'ozga mo'ljallanganini bildiradi. A4 standart: 21 x 29,7 sm.",
         ex=["Rasmiy hujjat: A4 (eng ko'p ishlatiladi).",
             "Xonaga osiladigan plakat: A3. Kichik buklet: A5 (A4 ning yarmi)."],
         tip="Printerga solingan qog'oz bilan shu yerdagi o'lcham bir xil bo'lsin, aks holda hujjat siljiydi yoki kesiladi."),
    dict(id="margins", r=(30, 530, 229, 43), ru="Обычные поля", t="Maydonlar (varaq chetidagi bo'sh joy)",
         what="Matn bilan varaq cheti orasidagi masofani belgilaydi. Ro'yxatdan tayyor variant tanlanadi: \"Обычные\", \"Узкие\" (tor), \"Широкие\" (keng).",
         ex=["Rasmiy hujjatda chap tomonda 3 sm qoladi (tikib qo'yish uchun), o'ngda 1,5 sm, tepa va pastda 2 sm (9-dars).",
             "Jadval o'ngdan kesilyapti: \"Узкие\" ni tanlab, uni sig'dirasiz."],
         tip="Maydonni toraytirsangiz, matn betga ko'proq sig'adi va bet soni kamayishi mumkin."),
    dict(id="perpage", r=(30, 576, 229, 43), ru="1 страница на листе", t="Bir varaqqa nechta bet",
         what="Bir qog'oz varag'iga hujjatning nechta beti sig'dirilishini tanlaydi: 1, 2, 4, 6, 8 yoki 16.",
         ex=["Qoralamani ko'rib chiqish uchun 4 betni bitta varaqqa joylash: qog'oz 4 marta tejaladi.",
             "Ariza yoki bemor ma'lumoti: har doim 1 bet (matn aniq o'qilsin)."],
         tip="Bir varaqqa ko'p bet joylansa, matn kichik bo'ladi: rasmiy hujjat uchun yaramaydi."),
    dict(id="setup", r=(134, 622, 122, 16), ru="Параметры страницы", t="Sahifa parametrlari (to'liq oyna)",
         what="Hamma sahifa sozlamalari bitta oynada: maydonlarni aniq santimetrda yozish, qog'oz o'lchami va yo'nalishi, kolontitul joylashuvi.",
         ex=["Maydonlarni rasmiy talab bo'yicha aniq qo'yish: chap 3, o'ng 1,5, tepa va past 2 sm.",
             "Tayyor ro'yxatda kerakli maydon yo'q: shu oynada o'zingiz yozasiz."],
         tip="Bu oynadagi o'zgarish butun hujjatga tegishli bo'ladi: o'zgartirgandan keyin ko'rinishni tekshiring."),
]

CSS = """
<style>
.pp-wrap { display: grid; grid-template-columns: minmax(260px, 340px) minmax(0, 1fr); gap: 1.4rem; align-items: start; margin: 1rem 0 1.2rem; }
@media (max-width: 820px) { .pp-wrap { grid-template-columns: 1fr; } .pp-img { margin: 0 auto; } }
.pp-img { position: relative; width: 100%; max-width: 340px; border-radius: 12px; overflow: hidden; border: 1px solid var(--border-color); background: #f3f3f3; }
.pp-img img { display: block; width: 100%; height: auto; }
.pp-hot { position: absolute; margin: 0; padding: 0; background: transparent; border: 2px solid transparent; border-radius: 6px; cursor: pointer; transition: background .12s, border-color .12s; }
.pp-hot:hover { background: rgba(0, 120, 212, 0.14); border-color: rgba(0, 120, 212, 0.5); }
.pp-hot:focus-visible { outline: 2px solid var(--folder); outline-offset: 1px; }
.pp-hot.on { background: rgba(0, 120, 212, 0.18); border-color: #0078d4; }
.pp-hot::after { content: attr(data-n); position: absolute; right: 4px; top: 50%; transform: translateY(-50%); min-width: 20px; height: 20px; padding: 0 4px; border-radius: 10px; background: #0078d4; color: #fff; font: 700 11px/20px var(--font-sans); text-align: center; }
.pp-hot.sm::after { right: -2px; top: -9px; transform: none; }
.pp-info { background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 14px; padding: 1.1rem 1.2rem; position: sticky; top: 76px; }
.pp-info .pp-hint { color: var(--text-muted); line-height: 1.7; }
.pp-info h3 { font-size: 1.15rem; margin: 0 0 0.35rem; }
.pp-ru { display: inline-block; font-size: 0.8rem; color: var(--text-muted); border: 1px solid var(--border-color); border-radius: 8px; padding: 0.05rem 0.5rem; margin-bottom: 0.7rem; }
.pp-info h4 { font-size: 0.78rem; letter-spacing: .04em; text-transform: uppercase; color: var(--folder); margin: 0.9rem 0 0.3rem; }
.pp-info p { line-height: 1.65; margin: 0; }
.pp-info ul { margin: 0; padding-left: 1.1rem; line-height: 1.65; }
.pp-info li { margin-bottom: 0.3rem; }
.pp-tip { margin-top: 0.9rem; padding: 0.65rem 0.85rem; border-radius: 10px; background: rgba(245, 158, 11, 0.1); border: 1px solid rgba(245, 158, 11, 0.3); color: #fde68a; font-size: 0.92rem; line-height: 1.55; }
.pp-list { display: flex; flex-wrap: wrap; gap: 0.4rem; margin: 0 0 1rem; }
.pp-list button { font: inherit; font-size: 0.85rem; color: var(--text-main); background: rgba(255,255,255,0.04); border: 1px solid var(--border-color); border-radius: 999px; padding: 0.25rem 0.7rem; cursor: pointer; }
.pp-list button:hover, .pp-list button.on { border-color: var(--folder); color: #fff; }
</style>
"""

JS = """
<script>
(function () {
  var root = document.getElementById('ppw-__KEY__');
  var DATA = __DATA__;
  var info = root.querySelector('.pp-info');
  var hots = root.querySelectorAll('.pp-hot'), chips = root.querySelectorAll('.pp-list button');
  function esc(t) { var d = document.createElement('div'); d.textContent = t; return d.innerHTML; }
  function show(id) {
    var it = null;
    DATA.forEach(function (x) { if (x.id === id) it = x; });
    if (!it) return;
    hots.forEach(function (h) { h.classList.toggle('on', h.dataset.id === id); });
    chips.forEach(function (c) { c.classList.toggle('on', c.dataset.id === id); });
    info.innerHTML = '<h3>' + esc(it.t) + '</h3><span class="pp-ru">' + esc(it.ru) + '</span>' +
      '<h4>Nima qiladi</h4><p>' + esc(it.what) + '</p>' +
      '<h4>Hayotiy misollar</h4><ul>' + it.ex.map(function (e) { return '<li>' + esc(e) + '</li>'; }).join('') + '</ul>' +
      '<div class="pp-tip"><b>Maslahat.</b> ' + esc(it.tip) + '</div>';
  }
  hots.forEach(function (h) { h.addEventListener('click', function () { show(h.dataset.id); }); });
  chips.forEach(function (c) { c.addEventListener('click', function () { show(c.dataset.id); }); });
})();
</script>
"""


def widget(key, img, size, items, alt, css=True):
    W, H = size
    hot, chips = [], []
    for n, it in enumerate(items, 1):
        x, y, w, h = it["r"]
        cls = "pp-hot sm" if w < 130 and h < 30 else "pp-hot"
        hot.append('<button type="button" class="%s" data-id="%s" data-n="%d" aria-label="%s" style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%"></button>'
                   % (cls, it["id"], n, it["t"], x / W * 100, y / H * 100, w / W * 100, h / H * 100))
        chips.append('<button type="button" data-id="%s">%d. %s</button>' % (it["id"], n, it["t"]))
    data = json.dumps([{k: v for k, v in it.items() if k != "r"} for it in items], ensure_ascii=False)
    return ((CSS if css else "") +
            '<div id="ppw-%s"><div class="pp-list">%s</div>' % (key, "".join(chips)) +
            '<div class="pp-wrap"><div class="pp-img"><img src="%s" alt="%s">%s</div>'
            '<div class="pp-info"><p class="pp-hint"><b>Rasmdagi tugmani bosing</b> (yoki tepadagi ro&#39;yxatdan tanlang): '
            'uning vazifasi, hayotiy misollar va maslahat shu yerda chiqadi. Raqamli belgilar bosiladigan joylarni ko&#39;rsatadi.</p></div></div></div>'
            % (img, alt, "".join(hot))
            + JS.replace("__KEY__", key).replace("__DATA__", data))


SITUATIONS = [
    ["Guruhga 3 betlik tarqatma, 25 talaba", "Копии: <b>25</b>; <b>Разобрать по копиям</b> (1,2,3); bir tomonlama yoki ikki tomonlama (qog'oz tejash)"],
    ["Rasmiy ariza, 2 nusxa", "Копии: <b>2</b>; <b>1 страница на листе</b>; bir tomonlama; A4; kitob; maydonlar 3 / 1,5 / 2 / 2 sm"],
    ["Keng Excel jadvali (10 ustun)", "<b>Альбомная ориентация</b>; Excel'da \"Вписать все столбцы на одну страницу\" (4-qism)"],
    ["Uzun referat, faqat 5-bet qayta chiqishi kerak", "<b>Напечатать текущую страницу</b> yoki <b>Страницы: 5</b>"],
    ["Qoralama, tonerni tejash", "<b>4 страницы на листе</b> (yoki 2); <b>Свойства принтера</b>: qoralama, oq-qora"],
    ["Qog'ozsiz topshirish (elektron)", "<b>Принтер: Microsoft Print to PDF</b>, keyin <b>Печать</b>"],
]


# ---------------------------------------------------------------- Excel
EXCEL = [
    dict(id="print", r=(15, 46, 82, 86), ru="Печать", t="Chop etish tugmasi",
         what="Tanlangan sozlamalar bilan varaqni printerga yuboradi. Printer \"Microsoft Print to PDF\" bo'lsa, PDF fayl yaratadi.",
         ex=["Dorixona ombori jadvali \"из 1\" bo'ldi va ko'rinishda hamma ustun bor: shundan keyin bosasiz.",
             "Hisobotni elektron topshirish: printerni PDF qilib shu tugmani bosasiz."],
         tip="Excel jadvallari ko'pincha kutilganidan ko'p betga chiqadi. Bosishdan oldin pastdagi \"из ...\" yozuviga qarang."),
    dict(id="copies", r=(113, 46, 115, 24), ru="Копии", t="Nusxalar soni",
         what="Hujjatning nechta nusxasi chiqishini belgilaydi.",
         ex=["Dorixona ombori ro'yxati 3 mas'ul xodimga: Копии: 3.",
             "Shifokorlar qabul jadvali 6 ta bo'limga osib qo'yiladi: Копии: 6."],
         tip="Excel'da ko'p betli jadvalni ko'p nusxada chiqarsangiz, \"Разобрать по копиям\" ni tekshiring (pastda)."),
    dict(id="printer", r=(15, 169, 229, 42), ru="Принтер", t="Printer tanlash",
         what="Jadval qaysi qurilmaga ketishini tanlaydi. Pastida holat turadi: \"Готово\" yoki \"Не подключен\" (ulanmagan).",
         ex=["Printer ulanmagan: \"Не подключен\" yozuvi ko'rinadi, kabelni tekshirasiz.",
             "PDF kerak: \"Microsoft Print to PDF\" tanlanadi."],
         tip="Printer nomini har gal o'qing: kompyuterda bir nechta printer ro'yxatda bo'lishi mumkin."),
    dict(id="props", r=(133, 217, 109, 14), ru="Свойства принтера", t="Printer xossalari",
         what="Printerning o'z sozlamalari: sifat (qoralama yoki oddiy), rangli yoki oq-qora chop etish.",
         ex=["Jadval oddiy ro'yxat: rang kerak emas, oq-qora tanlanadi, rangli toner tejaladi.",
             "Ichki foydalanish uchun qoralama sifati yetarli."],
         tip="Bu sozlamalar printerga tegishli: boshqa printerga o'tsangiz, qaytadan tekshiring."),
    dict(id="range", r=(15, 264, 229, 43), ru="Напечатать активные листы", t="Nimani chiqarish: varaq, kitob yoki tanlov",
         what="Excel faylida bir nechta varaq bo'lishi mumkin. Bu tugma faqat ochiq (aktiv) varaqni, butun kitobni (hamma varaqni) yoki belgilangan katakchalarni chiqarishni tanlaydi.",
         ex=["Faylda \"Dorixona\", \"Ombor\", \"Xarajat\" varaqlari bor, faqat \"Dorixona\" kerak: \"Напечатать активные листы\".",
             "Katta jadvaldan 5 qatorni belgilab, faqat o'shani chiqarish: \"Напечатать выделенный фрагмент\"."],
         tip="\"Всю книгу\" ni tanlasangiz, hamma varaq chiqadi: yashirin varaqlar ham chiqib ketmasligiga e'tibor bering."),
    dict(id="pages", r=(15, 311, 229, 25), ru="Страницы", t="Bet oralig'i (dan - gacha)",
         what="Ikkita maydon: qaysi betdan qaysi betgacha chiqarish. Masalan, 1 va 2 yozilsa, faqat 1-2 betlar chiqadi. Word'dan farqi: bu yerda alohida betlarni vergul bilan yozib bo'lmaydi, faqat oraliq.",
         ex=["Jadval 5 betga chiqdi, faqat birinchi 2 bet kerak: dan 1, gacha 2.",
             "Faqat 4-bet qayta chiqishi kerak: dan 4, gacha 4."],
         tip="Maydonlarni bo'sh qoldirsangiz, hamma betlar chiqadi."),
    dict(id="collate", r=(15, 338, 229, 42), ru="Разобрать по копиям", t="Nusxalarni to'plam qilib tartiblash",
         what="Ko'p betli jadvalni bir necha nusxada chiqarganda tartibni belgilaydi: \"1,2,3  1,2,3\" (har nusxa tayyor to'plam) yoki \"1,1  2,2  3,3\" (avval hamma 1-betlar).",
         ex=["3 betli oylik hisobotni 4 mas'ulga: \"Разобрать\" bilan 4 ta tayyor to'plam chiqadi.",
             "Bir betli ro'yxat bo'lsa, farqi yo'q."],
         tip="Ko'p betli hujjat va ko'p nusxada odatda \"Разобрать по копиям\" qoldiriladi."),
    dict(id="orient", r=(15, 384, 229, 42), ru="Книжная ориентация", t="Varaq yo'nalishi",
         what="Varaq tik (kitob) yoki yotiq (albom) bo'lishini tanlaydi.",
         ex=["Ko'p ustunli jadval (10 ustun, dorixona ombori): albom, shunda ustunlar bitta betga sig'adi.",
             "2-3 ustunli kichik ro'yxat: kitob."],
         tip="Jadval o'ngdan kesilsa, avval \"Альбомная ориентация\", keyin masshtabni tanlab ko'ring."),
    dict(id="size", r=(15, 430, 229, 42), ru="A4", t="Qog'oz o'lchami",
         what="Qog'oz o'lchamini belgilaydi: A4 (21 x 29,7 sm) standart.",
         ex=["Oddiy hisobot, ro'yxat: A4.",
             "Devorga osiladigan katta jadval: A3 (printer qo'llab-quvvatlasa)."],
         tip="Printerdagi qog'oz bilan shu yerdagi o'lcham mos bo'lsin."),
    dict(id="margins", r=(15, 475, 229, 42), ru="Настраиваемые поля", t="Maydonlar",
         what="Jadval bilan varaq cheti orasidagi bo'sh joyni tanlaydi. Ro'yxatda \"Обычные\", \"Широкие\", \"Узкие\" va \"Настраиваемые\" (o'zingiz belgilagan) bor.",
         ex=["Jadval varaqqa deyarli sig'adi, bir ustun qolib ketdi: \"Узкие\" maydonlar yordam beradi.",
             "Hisobotni papkaga tikish kerak: chap maydon kengroq qilinadi."],
         tip="Maydon torayganda masshtabsiz ham ko'proq ustun sig'adi."),
    dict(id="scale", r=(15, 522, 229, 42), ru="Без масштабирования", t="Masshtab: jadvalni qog'ozga sig'dirish",
         what="Eng muhim tugma. \"Без масштабирования\": jadval haqiqiy o'lchamda chiqadi (katta bo'lsa, bir necha betga bo'linadi). Ro'yxatdan \"Вписать лист на одну страницу\" yoki \"Вписать все столбцы на одну страницу\" ni tanlasangiz, Excel jadvalni kichraytirib sig'diradi.",
         ex=["Dorixona ombori (10 ustun) o'ng tomondan kesilyapti: \"Вписать все столбцы на одну страницу\" bilan hammasi bitta betda.",
             "Kichik jadval, bitta betga sig'adi: \"Вписать лист на одну страницу\" tanlansa, hammasi aniq sig'adi."],
         tip="Masshtab ko'p kichraytirilsa, matn mayda bo'ladi: \"из 1\" chiqqach, ko'rinishda matn o'qilishini tekshiring."),
    dict(id="setup", r=(118, 566, 124, 16), ru="Параметры страницы", t="Sahifa parametrlari (to'liq oyna)",
         what="Alohida oyna: Страница (yo'nalish, masshtab), Поля (aniq santimetr), Колонтитулы va Лист yorliqlari. \"Лист\" yorlig'ida har betda takrorlanadigan sarlavha qatori (\"Печатать заголовки\") va katakcha to'ri (setka) chop etilishi sozlanadi.",
         ex=["Jadval 4 betga chiqadi, har betda ustun nomlari ko'rinsin: \"Лист\" > \"сквозные строки\" ga 3-qatorni yozasiz.",
             "Katak chiziqlari qog'ozda ham ko'rinsin: \"Сетка\" belgilanadi."],
         tip="Excel'da chiziqlar (to'r) odatda chop etilmaydi: jadvalga chegarani o'zingiz bering."),
]

EXCEL_SITUATIONS = [
    ["Keng jadval (10 ustun) o'ngdan kesilyapti", "Yo'nalish: <b>Альбомная</b>; masshtab: <b>Вписать все столбцы на одну страницу</b>"],
    ["Faylda ko'p varaq, faqat bittasi kerak", "<b>Напечатать активные листы</b> (kerakli varaq ochiq turgan bo'lsin)"],
    ["Jadval 5 betga chiqdi, faqat 1-2 bet kerak", "<b>Страницы: 1 - 2</b>"],
    ["Har betda ustun nomlari ko'rinsin", "<b>Параметры страницы > Лист > сквозные строки</b>"],
    ["Ro'yxat qog'ozda katak chiziqli bo'lsin", "Jadvalga <b>chegara</b> bering yoki <b>Лист > Сетка</b> ni belgilang"],
    ["Qog'ozsiz topshirish", "<b>Принтер: Microsoft Print to PDF</b> > <b>Печать</b>"],
]

# ---------------------------------------------------------------- PowerPoint
PPT = [
    dict(id="print", r=(15, 46, 82, 86), ru="Печать", t="Chop etish tugmasi",
         what="Slaydlarni tanlangan maket va sozlamalar bilan printerga yuboradi. Printer PDF bo'lsa, PDF fayl yaratadi.",
         ex=["Ma'ruza oldidan tarqatma tayyor: ko'rinishda \"3 слайда\" maketi, shundan keyin bosasiz.",
             "Taqdimotni PDF qilib pochta orqali yuborish: printer PDF, keyin Печать."],
         tip="Slaydlarni har birini alohida varaqqa chiqarish juda ko'p qog'oz ketkazadi: avval maketni tanlang."),
    dict(id="copies", r=(113, 46, 115, 24), ru="Копии", t="Nusxalar soni",
         what="Tanlangan slaydlarning nechta nusxasi chiqishini belgilaydi.",
         ex=["Seminarda 20 ishtirokchi: tarqatma uchun Копии: 20.",
             "O'zingiz uchun bitta nusxa (qo'lda izoh yozish uchun): Копии: 1."],
         tip="Ko'p nusxa kerak bo'lsa, avval 1 nusxani chiqarib tekshiring."),
    dict(id="printer", r=(15, 169, 229, 42), ru="Принтер", t="Printer tanlash",
         what="Slaydlar qaysi qurilmaga ketishini tanlaydi: haqiqiy printer yoki \"Microsoft Print to PDF\".",
         ex=["Qog'oz tarqatma: texnikum printeri.",
             "Elektron variant: \"Microsoft Print to PDF\", natija PDF fayl."],
         tip="Rasmda \"Microsoft Print to PDF\" va \"Готово\" ko'rinib turibdi: bu qog'ozsiz, xavfsiz tanlov."),
    dict(id="props", r=(133, 217, 109, 14), ru="Свойства принтера", t="Printer xossalari",
         what="Printerning o'z sozlamalari: sifat, rang va qog'oz turi.",
         ex=["Slaydlar to'q fonli, ko'p toner ketadi: oq-qora yoki qoralama rejimini tanlash mumkin.",
             "Fotosurat bor slaydlar: sifatni yuqori qiling."],
         tip="To'q fonli slaydlarni qog'ozga chiqarish juda ko'p toner ishlatadi: chop etish uchun och fonli tema yaxshiroq."),
    dict(id="range", r=(15, 264, 229, 43), ru="Напечатать все слайды", t="Qaysi slaydlarni chiqarish",
         what="Hamma slaydni, tanlangan slaydlarni, joriy slaydni yoki o'zingiz yozgan oraliqni chiqarishni tanlaydi (ro'yxatdagi variantlar).",
         ex=["Taqdimot 12 slayd, hamma kerak: \"Напечатать все слайды\".",
             "Faqat ekranda turgan slayd kerak: \"текущий слайд\" variantini tanlaysiz."],
         tip="\"Настраиваемый диапазон\" bilan slayd raqamlarini pastdagi maydonga yozasiz."),
    dict(id="slides", r=(15, 310, 215, 25), ru="Слайды", t="Slayd raqamlari",
         what="Aniq slaydlar uchun maydon: 3 (bitta), 1-5 (oraliq), 2,4,6 (alohida slaydlar).",
         ex=["Faqat birinchi 3 slayd (kirish qismi) kerak: 1-3.",
             "Faqat jadvalli 4-slayd va diagrammali 5-slayd: 4,5."],
         tip="Bu maydon faqat \"Настраиваемый диапазон\" tanlanganda ishlaydi."),
    dict(id="layout", r=(15, 338, 229, 42), ru="Слайды размером во всю страницу", t="Maket: bir varaqqa nechta slayd",
         what="Eng foydali tugma. \"Слайды размером во всю страницу\": har slayd alohida varaqda. Ro'yxatdan \"Раздаточные материалы\" (tarqatma) ni tanlasangiz, bir varaqqa 1, 2, 3, 4, 6 yoki 9 slayd joylanadi. \"Страницы заметок\" slayd va izohni birga chiqaradi, \"Структура\" faqat matnni.",
         ex=["Ma'ruza tarqatmasi: \"3 слайда\": chap tomonda slaydlar, o'ng tomonda yozib borish uchun chiziqlar.",
             "Qog'oz tejash: \"6 слайдов\" bitta varaqda; ma'ruzachi uchun \"Страницы заметок\"."],
         tip="Ko'p slayd bir varaqqa joylansa, ular kichik bo'ladi: 4 va 6 slayd maketida matn o'qilishini tekshiring."),
    dict(id="collate", r=(15, 384, 229, 42), ru="Разобрать по копиям", t="Nusxalarni to'plam qilib tartiblash",
         what="Ko'p nusxa chiqarganda: \"1,2,3  1,2,3\" (har nusxa tayyor to'plam) yoki alohida betlar guruhi.",
         ex=["6 betli tarqatmani 20 kishiga: \"Разобрать\" bilan 20 ta tayyor to'plam chiqadi.",
             "Bitta betlik e'lon: farqi yo'q."],
         tip="Ko'p betli tarqatma uchun odatda \"Разобрать по копиям\" qoldiriladi."),
    dict(id="color", r=(15, 430, 229, 42), ru="Цветная", t="Rang rejimi",
         what="Slaydlar rangli, kulrang (oq-qora gradatsiya) yoki sof oq-qora chiqishini tanlaydi.",
         ex=["Rangli diagramma bor slayd: \"Цветная\", aks holda ranglar farqi yo'qoladi.",
             "Faqat matnli tarqatma: \"Оттенки серого\" yoki \"Черно-белая\" tanlansa, toner tejaladi."],
         tip="To'q fonli slaydlarni oq-qora chiqarishda ko'rinishni tekshiring: ba'zan matn fonga qo'shilib ketadi."),
    dict(id="footer", r=(110, 477, 130, 16), ru="Изменить колонтитулы", t="Kolontitul (raqam, sana, pastki yozuv)",
         what="Slaydlarga yoki tarqatmaga sahifa raqami, sana va qo'shimcha yozuv (masalan, texnikum nomi) qo'shadi.",
         ex=["Tarqatmaning har betida texnikum nomi va sana turishi uchun.",
             "Slaydlarga raqam qo'yish: qaysi slayd haqida gaplashilayotganini aytish oson."],
         tip="Tarqatma va slaydlar uchun kolontitul alohida yorliqlarda sozlanadi: ikkalasini ham tekshiring."),
]

PPT_SITUATIONS = [
    ["Ma'ruza tarqatmasi, yozib borish uchun joy", "Maket: <b>Раздаточные материалы > 3 слайда</b>"],
    ["Qog'ozni tejash (qoralama)", "<b>6 слайдов</b> bitta varaqda; oq-qora; qoralama sifat"],
    ["Faqat bir nechta slayd kerak", "<b>Настраиваемый диапазон</b> va <b>Слайды: 2,4</b>"],
    ["Ma'ruzachining o'z varag'i (slayd + izoh)", "Maket: <b>Страницы заметок</b>"],
    ["Qog'ozsiz, elektron yuborish", "<b>Принтер: Microsoft Print to PDF</b> > <b>Печать</b>"],
    ["Tarqatmaga texnikum nomi va sana", "<b>Изменить колонтитулы</b>"],
]

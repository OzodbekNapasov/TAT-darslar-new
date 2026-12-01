from kit import *

N = 18
TITLE = "18-Dars: Yakuniy amaliy ish — Excel bo‘yicha oraliq nazorat"
DESC = "Excel bo‘limi yakuni: jadval, formatlash, formulalar, funksiyalar, saralash, filtr, shartli formatlash va diagramma — A, B, C darajali vazifalar."
KICKER = "18-mavzu • Microsoft Excel • 7-dars"
SPLASH = "Yakuniy amaliy ish:<br>Excel bo‘yicha oraliq nazorat"
NAV = "Yakuniy amaliy ish"
H1 = "<span>Yakuniy</span> amaliy ish: Excel bo‘yicha oraliq nazorat"
HERO = ("Bu darsda yangi mavzu yo‘q: <strong>12–17-darslarda</strong> o‘rganganlaringiz <strong>bitta jadvalda</strong> birlashadi. "
        "Vazifa <b>3 darajada</b>: <b>A («3»)</b> — jadval va oddiy formula, <b>B («4»)</b> — funksiyalar, saralash, filtr, <b>C («5»)</b> — shartli formatlash va diagramma. "
        "Quyida — <b>haqiqiy Excel</b>da tayyorlangan namuna.")

SECTIONS = []

SECTIONS.append(("sec-levels", "Darajalar", "3 ta daraja: nima talab qilinadi",
 "Har daraja oldingisini <b>o‘z ichiga oladi</b>: «5» olish uchun A va B ni ham bajarish kerak.",
 table(["Daraja", "Baho", "Vazifa", "Qaysi dars"],
       [["<b>A</b>", "«3»", "Jadval tuzish, A1:F1 birlashtirish, chegara, narxga son formati, <code>F4: =D4*E4</code> va F11 gacha ko‘chirish", "12, 13, 14"],
        ["<b>B</b>", "«4»", "<code>F13: =СУММ(F4:F11)</code>, <code>F14: =СРЗНАЧ(F4:F11)</code>; «Jami» bo‘yicha kamayish tartibida saralash; filtr", "15, 16"],
        ["<b>C</b>", "«5»", "<code>F15: =МАКС(...)</code>, <code>F16: =МИН(...)</code>; o‘rtachadan katta summalarni qizil qilish; ustunli diagramma (B va F)", "15, 16, 17"]])
 + callout(("Qoida:", "ish <b>Familiya_18-dars_N-variant.xlsx</b> nomi bilan saqlanadi. Formulalar <b>qo‘lda hisoblangan son emas</b>, aynan formula bo‘lishi shart."))))

SECTIONS.append(("sec-a", "A daraja", "A daraja: jadval va formula",
 "Oddiy, ammo <b>tartibli</b> jadval.",
 fig("18-xom.png", "Boshlang‘ich holat: ma’lumotlar kiritilgan (A3:E11), sarlavha A1:F1 birlashtirilgan, narx ustuniga ming ajratilgan format berilgan. <b>Jami</b> ustuni hali bo‘sh.")
 + fig("18-A.png", "<b>A daraja natijasi:</b> F4 da <code>=D4*E4</code>, markerni F11 gacha tortilgan, jadvalga <b>Все границы</b> berilgan, narx va jami «Числовой» formatda.")
 + grid2(opcard("✅", "green", "A daraja tekshiruvi", [("keys", "1", "Sarlavha A1:F1 birlashtirilgan, o‘rtada, shrift 14"),
                                                      ("keys", "2", "Chegara berilgan, ustunlar kengligi mos"),
                                                      ("keys", "3", "F4 da <code>=D4*E4</code> (qiymat emas!), F11 gacha ko‘chirilgan")]))))

SECTIONS.append(("sec-b", "B daraja", "B daraja: funksiyalar, saralash, filtr",
 "Yig‘indi, o‘rtacha, tartiblash.",
 fig("18-B.png", "<b>B daraja natijasi:</b> F13 da <code>=СУММ(F4:F11)</code> = 925 000, F14 da <code>=СРЗНАЧ(F4:F11)</code> = 115 625. Jadval «Jami» bo‘yicha <b>kamayish</b> tartibida saralangan va <b>filtr</b> (▼) qo‘yilgan.")
 + callout(("Diqqat:", "saralashda <b>sarlavhani ham</b> belgilab, «Мои данные содержат заголовки» belgisi turishini tekshiring. Sarlavha tartibga qo‘shilib ketmasin."), warn=True)))

SECTIONS.append(("sec-c", "C daraja", "C daraja: shartli formatlash va diagramma",
 "Eng yuqori baho uchun — hammasi birga. Rasmning qismlarini bosib ko‘ring.",
 xz([
   {"img": "18-C.png", "rect": [38, 308, 735, 182], "t": "Tayyor jadval", "en": "Table",
    "h": "Jadval «Jami» bo‘yicha kamayish tartibida: eng katta summa (240 000) yuqorida. Filtr tugmalari sarlavhada."},
   {"img": "18-C.png", "rect": [640, 330, 133, 102], "t": "O‘rtachadan katta — qizil", "en": "Conditional Formatting",
    "h": "F ustunida <b>o‘rtacha (115 625)</b> dan katta summalar qizil: <b>Условное форматирование › Больше…</b> va katakka <code>=$F$14</code> manzili berilgan."},
   {"img": "18-C.png", "rect": [38, 508, 735, 82], "t": "Natijalar bloki (F13:F16)", "en": "Summary",
    "h": "<b>Umumiy</b> — <code>=СУММ</code>, <b>o‘rtacha</b> — <code>=СРЗНАЧ</code>, <b>eng katta</b> — <code>=МАКС</code>, <b>eng kichik</b> — <code>=МИН</code>. Hammasi F4:F11 diapazonida."},
   {"img": "18-C.png", "rect": [826, 282, 332, 330], "t": "Ustunli diagramma", "en": "Column Chart / Гистограмма",
    "h": "B (bemor) va F (jami) ustunlari bo‘yicha: <b>Bemorlar bo‘yicha tahlil summasi</b>. Ikkita alohida ustunni belgilash uchun <span class=\"key-cap\">Ctrl</span> ni bosib turing."},
  ], label="C daraja natijasi")
 + callout(("Maslahat:", "alohida turgan ikki ustunni (B va F) belgilash: avval B3:B11, so‘ng <b>Ctrl</b> tugmasini bosib turib F3:F11."))))

SECTIONS.append(("sec-mistakes", "Xatolar", "Eng ko‘p uchraydigan xatolar",
 "Topshirishdan oldin shularni tekshiring.",
 table(["Xato", "Qanday tuzatiladi"],
       [["Jami ustunida formula o‘rniga qo‘lda yozilgan son", "F4 ni bosib formula qatorini tekshiring: <code>=D4*E4</code> bo‘lishi kerak"],
        ["Funksiya nomi lotin harfida (<code>=SUM</code>)", "Ruscha nom yozing: <code>=СУММ(...)</code>"],
        ["Saralashda faqat bitta ustun belgilangan", "Butun jadvalni (A3:F11) belgilab qayta saralang"],
        ["Diagrammada sarlavha yo‘q", "Diagramma sarlavhasiga bosib nom yozing"],
        ["Shartli formatlash o‘rtachaga emas, tayyor songa asoslangan", "Qoida manzilini <code>=$F$14</code> qiling, shunda o‘zgarsa ham ishlaydi"]])))

QUIZ = [
 ["A darajada Jami ustuni qaysi formula bilan hisoblanadi?", ["=D4+E4", "=D4*E4", "=D4-E4", "=D4/E4"], 1, "Narx × soni."],
 ["F4 dagi formulani F11 gacha tez ko‘chirish?", ["Markerni tortish", "Qayta yozish", "Ctrl+T", "F2"], 0, "Marker — o‘ng pastki burchak."],
 ["Umumiy summani qaysi funksiya beradi?", ["МАКС", "СУММ", "СЧЁТ", "МИН"], 1, "СУММ."],
 ["O‘rtacha summani qaysi funksiya beradi?", ["СРЗНАЧ", "СУММ", "МИН", "СЧЁТЗ"], 0, "СРЗНАЧ."],
 ["Eng kichik summa uchun?", ["МАКС", "МИН", "СУММ", "СРЗНАЧ"], 1, "МИН."],
 ["Jadvalni «Jami» bo‘yicha kamayish tartibida saralash qayerda?", ["Данные › Сортировка", "Вид › Масштаб", "Главная › Шрифт", "Файл › Печать"], 0, "Данные › Сортировка (Я→А)."],
 ["Filtrni tezda yoqish?", ["Ctrl+Shift+L", "Ctrl+T", "Alt+=", "F4"], 0, "Ctrl+Shift+L."],
 ["O‘rtachadan katta summalarni qizil qilish uchun?", ["Условное форматирование", "Закрепить области", "Сортировка", "Фильтр"], 0, "Qiymatga qarab avtomatik rang."],
 ["B va F ustunlari bo‘yicha diagramma uchun alohida ustunlarni belgilashda qaysi tugma bosib turiladi?", ["Shift", "Ctrl", "Alt", "Tab"], 1, "Ctrl bilan qo‘shimcha diapazon belgilanadi."],
 ["Yakuniy fayl qanday nom bilan saqlanadi?", ["Familiya_18-dars_N-variant.xlsx", "yangi.xlsx", "kitob1", "ish"], 0, "Familiya, dars va variant raqami bilan."],
]

PRACTICE = dict(
  title="Amaliy ish: A, B, C daraja (4 variant)",
  intro="Har bir talaba <b>o‘z variantidagi</b> vazifani Excel’da bajaradi. <b>Jami</b> ustuni va natijalar blokini <b>formula bilan</b> o‘zingiz hisoblaysiz. Vaqt: <b>45 daqiqa</b>.",
  minutes=45,
  ball=5,
  vars=[("Laboratoriya: qon tahlillari", "№ · Bemor · Tahlil turi · Narxi · Soni · Jami", "A, B, C daraja"),
        ("Dorixona: kunlik savdo", "№ · Dori · Narxi · Soni · Jami", "A, B, C daraja"),
        ("Statsionar davolash xarajati", "№ · Bemor · Xizmat · Narxi · Soni · Jami", "A, B, C daraja"),
        ("Emlash xonasi: oylik hisobot", "№ · Emlash turi · Narxi · Soni · Jami", "A, B, C daraja")],
  steps=["<b>A:</b> jadvalni tuzing, <b>A1:F1</b> ni birlashtiring, chegara bering, narxga son formati bering.",
         "<b>A:</b> <code>F4: =D4*E4</code> yozing va F11 gacha torting.",
         "<b>B:</b> <code>F13: =СУММ(F4:F11)</code>, <code>F14: =СРЗНАЧ(F4:F11)</code>.",
         "<b>B:</b> jadvalni «Jami» bo‘yicha kamayish tartibida saralang, filtr qo‘ying (" + K("Ctrl+Shift+L") + ").",
         "<b>C:</b> <code>F15: =МАКС(F4:F11)</code>, <code>F16: =МИН(F4:F11)</code>.",
         "<b>C:</b> F ustunida o‘rtachadan katta summalarni qizil qiling (<b>Условное форматирование</b>).",
         "<b>C:</b> B va F ustunlari bo‘yicha <b>ustunli diagramma</b> qo‘shing, sarlavha yozing.",
         "Faylni <b>Familiya_18-dars_N-variant.xlsx</b> nomi bilan saqlang."],
  rubric=[["A: jadval, birlashtirish, chegara, format", "1", "ko‘z bilan"],
          ["A: Jami ustuni formula bilan (F4 → F11)", "1", "F4, F11 ni bosib tekshirish"],
          ["B: СУММ va СРЗНАЧ to‘g‘ri; saralash va filtr", "1", "F13, F14 va tartib"],
          ["C: МАКС, МИН va shartli formatlash", "1", "F15, F16; qizil kataklar"],
          ["C: diagramma sarlavhali; fayl nomi to‘g‘ri", "1", "diagramma va fayl nomi"]],
)

TEACHER = dict(
  plan_intro="<b>2 soat (80–90 daqiqa)</b>. Talaba kamida <b>A darajani</b> bajarsa «3», B gacha — «4», C gacha — «5». Dars boshida baholash mezonini tushuntiring.",
  plan=[["0–10", "Tushuntirish", "3 daraja, mezonlar, nom bilan saqlash qoidasi", "Variantini oladi"],
        ["10–15", "Namuna", "Sahifadagi A, B, C namunalarni ko‘rsatadi", "Ko‘radi"],
        ["15–60", "Mustaqil ish", "Yurib tekshiradi, faqat so‘ralganda yordam beradi", "Bajaradi, saqlaydi"],
        ["60–75", "Topshirish", "Fayllarni yig‘adi", "Topshiradi"],
        ["75–90", "Tahlil", "Eng ko‘p xatolarni sinfda bayon qiladi", "Savollar beradi"]],
  say=[("Boshida aytib o‘ting", [
         "Formula bo‘lmasa — ball yo‘q: qo‘lda yozilgan son hisoblanmaydi.",
         "Ruscha funksiya nomlari (<b>СУММ</b>, <b>СРЗНАЧ</b>, <b>МАКС</b>, <b>МИН</b>).",
         "Avval A ni tugating, keyin B va C ga o‘ting.",
         "Faylni nomi bilan saqlashni unutmang."])],
  check_intro="Har bir mezon 1 ball (jami 5 ball). Baho: 1–2 ball — «3», 3 ball — «4», 4–5 ball — «5». O‘qituvchi kalitida (.xlsx) har varianting tayyor yechimi bor.",
  check=[("Eng ko‘p xatolar", "⚠", "red", [("keys", "1", "Jami ustunida qo‘lda yozilgan sonlar"),
                                          ("keys", "2", "Saralashda sarlavha tartibga kirib ketgan"),
                                          ("keys", "3", "Shartli formatlash tayyor songa (115625) asoslangan, o‘rtachaga emas"),
                                          ("keys", "4", "Diagrammada faqat F ustuni belgilangan (bemor nomlari yo‘q)")])],
)

QA = [
 ["Baho qanday qo‘yiladi?", "A daraja bajarilsa — «3», A+B — «4», A+B+C — «5». Rubrika 5 mezondan iborat (har biri 1 ball)."],
 ["Talaba faqat C ni qilib A ni qilmagan bo‘lsa?", "Daraja oldingilarni o‘z ichiga oladi: A bo‘lmasa C hisoblanmaydi."],
 ["Variantlar bir-biridan qanday farq qiladi?", "Ma’lumotlar va ustun nomlari boshqa, vazifa tuzilishi bir xil."],
 ["Qaysi mezon eng ko‘p ball yo‘qotishga olib keladi?", "Formula o‘rniga tayyor son yozish."],
 ["Talaba <code>=SUM(...)</code> yozgan bo‘lsa?", "Rus Excel’da ishlamaydi (#ИМЯ?). Ruscha nom kerakligini ayting; xato topilsa ball kamaytiriladi."],
 ["Diagrammada nomlar ko‘rinmasa?", "Faqat F ustuni belgilangan. B va F ni Ctrl bilan birga belgilash kerak."],
 ["Fayl nomi noto‘g‘ri bo‘lsa?", "Mezon 5 dagi nom qismi uchun ball kamayadi; tuzatib qayta topshirishga ruxsat berish mumkin."],
 ["Vaqt yetmasa?", "A va B ni tugatganlarga «4» qo‘yiladi, C — qo‘shimcha ball uchun."],
]

'use strict';
const $=s=>document.querySelector(s);
const root=document.documentElement, entry=$('#entry'), modal=$('#modal'), content=$('#content');
const paths={
book:'M2 5q6-2 10 2q4-4 10-2v13q-6-2-10 2q-4-4-10-2ZM12 7v13',
home:'M3 10l9-8 9 8v11h-6v-7H9v7H3Z',
tests:'M8 5H4v17h16V5h-4M8 3h8v4H8zM8 13l3 3 5-5',
settings:'M3 6h5m4 0h9M3 18h10m4 0h4M3 12h11m4 0h3M8 4h4v4H8zM14 10h4v4h-4zM13 16h4v4h-4z',
results:'M3 20h18M6 16v-5m6 5V3m6 13V7',
right:'M9 5l7 7-7 7',railHide:'M3 5h18v14H3zM9 5v14M17 9l-3 3 3 3',railShow:'M3 5h18v14H3zM9 5v14M14 9l3 3-3 3',arrow:'M3 12h17m-7-7 7 7-7 7',
moon:'M21 14A9 9 0 0 1 10 3a9 9 0 1 0 11 11Z',
sun:'M17 12a5 5 0 1 0-10 0a5 5 0 1 0 10 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1',
search:'M17 10a7 7 0 1 0-14 0a7 7 0 1 0 14 0M15 15l6 6',close:'M6 6l12 12M6 18 18 6',
user:'M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2M12 11a4 4 0 1 0 0-8a4 4 0 0 0 0 8',
globe:'M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20',
spark:'M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2Z',
type:'M4 7V4h16v3M9 20h6M12 4v16',
motion:'M3 12h4l3-7 4 14 3-7h4',
shuffle:'M16 3h5v5M4 20 21 3M21 16v5h-5M15 15l6 6M4 4l5 5',
chev:'M6 9l6 6 6-6',
check:'M5 12.5l4.5 4.5L19 7.5'};
const icon=k=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[k]}"/></svg>`;
function chip(id){
 const tracks=Array.from({length:9},(_,j)=>{
  const y=184+29*j,dy=(j-4)*20,x=149-Math.abs(j-4)*12,end=22+(j%3)*15;
  return `<path d="M182 ${y}H${x}l${-Math.abs(dy)} ${dy}H${end}"/><circle cx="${end}" cy="${y+dy}" r="4"/>`
 }).join('');
 const side=Array.from({length:4},(_,j)=>`<g transform="rotate(${j*90} 300 300)">${tracks}</g>`).join('');
 return `<svg viewBox="0 0 600 600" fill="none" aria-hidden="true">
 <defs><linearGradient id="${id}" x1="0" x2="1" y2="1"><stop stop-color="#76ffcc"/><stop offset=".52" stop-color="#159997"/><stop offset="1" stop-color="#71e8ff"/></linearGradient></defs>
 <circle cx="300" cy="300" r="285" stroke="#7ff8d8" stroke-opacity=".27" stroke-dasharray="2 11"/>
 <g stroke="#4bcdba" stroke-width="2" opacity=".62">${side}</g><g class="flow" stroke-width="3">${side}</g>
 <rect x="171" y="171" width="258" height="258" rx="42" fill="#0b353b" stroke="url(#${id})" stroke-width="5"/>
 <rect x="187" y="187" width="226" height="226" rx="32" stroke="#66f8d9" stroke-opacity=".55" fill="#022127"/>
 <rect x="205" y="205" width="190" height="190" rx="23" fill="url(#${id})" fill-opacity=".2" stroke="#6ceadc"/>
 <path d="M279 232h42v47h47v42h-47v47h-42v-47h-47v-42h47Z" fill="url(#${id})" opacity=".95"/>
 <path d="M211 300h55l14-22 21 49 15-40 11 13h62" stroke="#fff" stroke-width="5"/></svg>`
}
function taperLine(uid,pos,wide=920,thick=2.8){
 const cy=8;
 return `<svg class="taper ${pos}" viewBox="0 0 ${wide} 16" preserveAspectRatio="none" aria-hidden="true">
 <defs><linearGradient id="tl_${uid}_${pos}" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#fff" stop-opacity="0"/>
 <stop offset=".16" stop-color="#e0f7ff" stop-opacity=".42"/>
 <stop offset=".5" stop-color="#fff" stop-opacity="1"/>
 <stop offset=".84" stop-color="#e0f7ff" stop-opacity=".42"/>
 <stop offset="1" stop-color="#fff" stop-opacity="0"/>
 </linearGradient></defs>
 <path d="M0 ${cy} Q${wide/2} ${cy-thick} ${wide} ${cy} Q${wide/2} ${cy+thick} 0 ${cy} Z" fill="url(#tl_${uid}_${pos})"/></svg>`;
}
function buildEntryArt(){
 const sky=$('.entry-sky'),hor=$('.entry-horizon'),cl=$('.entry-cta-lines');
 if(sky){
  const pal=['#38bdf8','#c084fc','#34d399','#fb923c','#f472b6','#7ff8d8','#facc15','#60a5fa'];
  const w=1280,h=800,pts=[];
  let s=11*9301+49297;
  const rand=()=>{s=(s*9301+49297)%233280;return s/233280};
  for(let i=0;i<58;i++)pts.push({x:rand()*w,y:rand()*h,r:0.9+rand()*2.1,c:pal[i%pal.length],d:(rand()*3).toFixed(2)});
  let lines='';
  for(let i=0;i<pts.length;i++){
   for(let j=i+1;j<pts.length;j++){
    const dist=Math.hypot(pts[i].x-pts[j].x,pts[i].y-pts[j].y);
    if(dist<160)lines+=`<line x1="${pts[i].x.toFixed(1)}" y1="${pts[i].y.toFixed(1)}" x2="${pts[j].x.toFixed(1)}" y2="${pts[j].y.toFixed(1)}" stroke="rgba(148,163,184,${((1-dist/160)*0.24).toFixed(2)})" stroke-width="1"/>`;
   }
  }
  const dots=pts.map((p,i)=>`<circle class="${i%3===0?'tw':''}" style="animation-delay:${p.d}s" cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="${p.r.toFixed(1)}" fill="${p.c}"/>`).join('');
  sky.innerHTML=`<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="xMidYMid slice">${lines}${dots}</svg>`;
 }
 if(hor){
  const wave='M0 150 H280 l32-32 30 68 36-136 38 188 36-92 28 4 H860 l28-28 26 58 28-112 32 154 30-74 24 2 H1440';
  hor.innerHTML=`<svg viewBox="0 0 1440 300" fill="none" preserveAspectRatio="xMidYMid slice"><path d="${wave}" stroke="#38bdf8" stroke-opacity=".28" stroke-width="3"/><path class="ecg-glow" d="${wave}" stroke="#7ff8d8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
 }
 if(cl)cl.innerHTML=taperLine('cta','top',440,2.2)+taperLine('cta','bot',440,2.2);
}
buildEntryArt();
let storageOK=true;
function read(k,d){try{return JSON.parse(localStorage.getItem('tat:'+k))??d}catch{return d}}
function save(k,v){try{localStorage.setItem('tat:'+k,JSON.stringify(v))}catch{storageOK=false}}
const savedPrefs=read('prefs',{});
const cfg={theme:'dark',lang:'uz',reduced:false,large:false,shuffle:true,...savedPrefs};
try{
 const storedTheme=localStorage.getItem('tat-ios-theme');
 if(storedTheme)cfg.theme=storedTheme;
 else if(!savedPrefs.theme)cfg.theme='dark';
 localStorage.setItem('tat-role','student');
 localStorage.removeItem('tat-teacher-device-trusted');
}catch{storageOK=false}
const topics=['','Axborot asoslari','Sanoq sistemalari va xavfsizlik','Axborot xavfsizligi va avtomatlashtirish','Klaviatura va sichqoncha','Kompyuter qurilmalari','Windows','Fayllar va arxivlash','Microsoft Office va Word','Matn va rasmiy hujjatlar','Word tezkor tugmalari','Rasm, shakl va WordArt','Excel asoslari','Formatlash va Smart jadval','Sodda formulalar','Excel funksiyalari','Saralash va filtr','Diagrammalar','Excel yakuniy ish','Chop etish','Skanerlash va PDF','PowerPoint · Slaydlar','PowerPoint · Obyektlar','PowerPoint · Animatsiya','Chrome va Telegram','Sun’iy intellekt'];
const ruTopics=['','Основы информации','Системы счисления и безопасность','Безопасность и автоматизация','Клавиатура и мышь','Устройства компьютера','Windows','Файлы и архивирование','Microsoft Office и Word','Текст и документы','Горячие клавиши Word','Рисунки, фигуры и WordArt','Основы Excel','Форматирование и таблицы','Простые формулы','Функции Excel','Сортировка и фильтры','Диаграммы','Итоговая работа Excel','Печать','Сканирование и PDF','PowerPoint · Слайды','PowerPoint · Объекты','PowerPoint · Анимация','Chrome и Telegram','Искусственный интеллект'];
const t=(uz,ru,en)=>cfg.lang==='ru'?ru:cfg.lang==='en'?en:uz;
const english=['','Information basics','Number systems and safety','Security and automation','Keyboard and mouse','Computer hardware','Windows','Files and archives','Microsoft Office and Word','Text and documents','Word shortcuts','Images, shapes and WordArt','Excel basics','Formatting and tables','Simple formulas','Excel functions','Sorting and filtering','Charts','Excel final assignment','Printing','Scanning and PDF','PowerPoint · Slides','PowerPoint · Objects','PowerPoint · Animation','Chrome and Telegram','Artificial intelligence'];
const topic=n=>t(topics,ruTopics,english)[n];
const screens=['home','tests','settings','results'];
const labels=()=>t(['Asosiy','Testlar','Sozlamalar','Natijalarim'],['Главная','Тесты','Настройки','Мои результаты'],['Home','Tests','Settings','My results']);
const GROUPS=['26-02','26-03','26-04','26-05','26-06'];
function readProfile(){try{return JSON.parse(localStorage.getItem('tat-talaba')||'{}')||{}}catch{return {}}}
function saveProfile(p){try{localStorage.setItem('tat-talaba',JSON.stringify(p))}catch{storageOK=false}}
const titles=()=>[t('Darslar mundarijasi','Оглавление уроков','Lesson catalog'),...labels().slice(1)];
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const nums=Object.keys(catalog.bank).map(Number);
const all=nums.flatMap(n=>catalog.bank[n].map((_,j)=>[n,j]));
const total=(n)=>n?catalog.bank[n].length:all.length;
const amount=v=>t(v+' ta savol','Вопросов: '+v,v+' questions');
const themeName=()=>t(['Avtomatik','Kunduzgi','Tungi'],['Авто','Светлая','Тёмная'],['Automatic','Light','Dark']);
const mq=matchMedia('(prefers-color-scheme: dark)');
function paint(){
 const dark=cfg.theme==='system'?mq.matches:cfg.theme!=='light';
 root.classList.toggle('dark',dark);
 root.classList.toggle('light',!dark);
 root.classList.toggle('reduce',cfg.reduced);
 root.style.fontSize=cfg.large?'115%':'100%';
 root.lang=cfg.lang;
 root.classList.toggle('rail-mini',!!cfg.railMini);
 const rt=$('#rail-toggle');
 rt.innerHTML=icon('right');
 rt.title=cfg.railMini?t('Panelni ochish','Развернуть панель','Expand sidebar'):t('Panelni yig‘ish','Свернуть панель','Collapse sidebar');
 rt.setAttribute('aria-label',rt.title);
 rt.setAttribute('aria-expanded',String(!cfg.railMini));
 root.classList.toggle('rail-off',!!cfg.railOff);
 [['#rail-hide','railHide',t('Panelni butunlay yashirish','Скрыть панель','Hide sidebar')],['#rail-show','railShow',t('Panelni ko‘rsatish','Показать панель','Show sidebar')]].forEach(([s,ic,l])=>{
  const b=$(s);b.innerHTML=icon(ic);b.title=l;b.setAttribute('aria-label',l)
 });
 $('#dock-grip').setAttribute('aria-label',cfg.railOff?t('Menyuni ko‘rsatish','Показать меню','Show menu'):t('Menyuni yashirish','Скрыть меню','Hide menu'));
 $('#dock-grip').setAttribute('aria-expanded',String(!cfg.railOff));
 $('#theme').innerHTML=icon(dark?'sun':'moon');
 $('#theme').setAttribute('aria-label',themeName()[dark?1:2]);
 $('meta[name=theme-color]').content=dark?'#070b18':'#eef4ff';
 if(window.TAT_STAR_SYNC)window.TAT_STAR_SYNC()
}
/* Saqlash paint() dan alohida: boshqa varaqdan kelgan o'zgarishni ko'rsatganda (syncState) xotiraga qayta yozilmaydi,
   aks holda ikki ochiq varaq bir-birining sozlamasini cheksiz almashtiradi. */
function savePrefs(){
 try{localStorage.setItem('tat-ios-theme',cfg.theme)}catch{storageOK=false}
 save('prefs',cfg)
}
mq.addEventListener('change',paint);
/* ---------- yon panel (kompyuter) ----------
   Panel shakli SVG yo'li: tanlangan bo'lim o'rni o'ng chetgacha kesib olinadi, u yerdan orqadagi yulduzli fon ko'rinadi. */
/* Telefonda (900px gacha) o'sha yo'l pastdagi menyuni chizadi: tanlangan belgi tagida chuqurcha. railY u yerda gorizontal o'rin. */
const rail=$('aside'),railPath=$('.rail-bg path'),railWide=matchMedia('(min-width:901px)');
let railY=null,railRaf=0;
const railPos=b=>railWide.matches?b.offsetTop:b.offsetLeft+b.offsetWidth/2;
function railDraw(){
 const b=rail.querySelector('[aria-current]');
 if(!b||railY===null)return;
 if(!railWide.matches){
  const c=railY,w=rail.offsetWidth+2,h=rail.offsetHeight+4;
  railPath.setAttribute('d',`M-2 1H${c-48}C${c-34} 1 ${c-33} 9 ${c-29} 17C${c-22} 31 ${c-11} 36 ${c} 36C${c+11} 36 ${c+22} 31 ${c+29} 17C${c+33} 9 ${c+34} 1 ${c+48} 1H${w}V${h}H-2Z`);
  return
 }
 const o=.75,w=rail.offsetWidth-o,h=rail.offsetHeight-o,R=28,f=16,x=b.offsetLeft,y=railY,r=b.offsetHeight/2,q=y+2*r;
 railPath.setAttribute('d',`M${R} ${o}H${w-R}A${R-o} ${R-o} 0 0 1 ${w} ${R}V${y-f}A${f} ${f} 0 0 1 ${w-f} ${y}H${x+r}A${r} ${r} 0 0 0 ${x+r} ${q}H${w-f}A${f} ${f} 0 0 1 ${w} ${q+f}V${h-R}A${R-o} ${R-o} 0 0 1 ${w-R} ${h}H${R}A${R-o} ${R-o} 0 0 1 ${o} ${h-R}V${R}A${R-o} ${R-o} 0 0 1 ${R} ${o}Z`)
}
function railTo(){
 const b=rail.querySelector('[aria-current]');
 cancelAnimationFrame(railRaf);
 if(!b)return;
 const from=railY,to=railPos(b),t0=performance.now();
 if(from===null||from===to||cfg.reduced||matchMedia('(prefers-reduced-motion: reduce)').matches){railY=to;return railDraw()}
 railRaf=requestAnimationFrame(function step(now){
  const k=Math.min(1,Math.max(0,(now-t0)/340));
  railY=from+(to-from)*(1-Math.pow(1-k,3));railDraw();
  if(k<1)railRaf=requestAnimationFrame(step)
 })
}
new ResizeObserver(()=>{const b=rail.querySelector('[aria-current]');if(b){cancelAnimationFrame(railRaf);railY=railPos(b);railDraw()}}).observe(rail);
const railOff=v=>{root.classList.add('rail-anim');cfg.railOff=v;savePrefs();paint();$(v?'#rail-show':'#rail-hide').focus({preventScroll:true})};
$('#rail-hide').onclick=()=>railOff(true);
$('#rail-show').onclick=()=>railOff(false);
$('#dock-grip').onclick=()=>{if(!dockSwiped)railOff(!cfg.railOff)};
/* telefonda menyuni pastga surib yashirish, chiziqchani tepaga surib qaytarish */
let dockY=null,dockSwiped=false;
[rail,$('#dock-grip')].forEach(el=>el.addEventListener('pointerdown',e=>{dockSwiped=false;dockY=railWide.matches?null:e.clientY}));
window.addEventListener('pointercancel',()=>{dockY=null});
window.addEventListener('pointerup',e=>{
 if(dockY===null)return;
 const d=e.clientY-dockY;dockY=null;
 dockSwiped=Math.abs(d)>18;
 if(d>18&&!cfg.railOff)railOff(true);else if(d<-18&&cfg.railOff)railOff(false)
});
$('#rail-toggle').onclick=()=>{root.classList.add('rail-anim');cfg.railMini=!cfg.railMini;savePrefs();paint();document.querySelectorAll('nav button').forEach((b,i)=>cfg.railMini?b.title=labels()[i]:b.removeAttribute('title'))};
$('#theme').onclick=()=>{cfg.theme=root.classList.contains('dark')?'light':'dark';savePrefs();paint();if(page==='settings')render()};
let page='home',attempt=read('attempt',null),historyRows=read('scores',[]),last=read('last',0);
function lessonName(i){
 if(cfg.lang==='uz')return catalog.links[i][1];
 if(i===7)return 'Microsoft Office';
 if(i===8)return 'Microsoft Word';
 if(i>=26)return i===26?t('','Практика Word','Word practice'):t('','Игровой центр','Game center');
 return topic(i<8?i+1:i)
}
const short=n=>String(n).padStart(2,'0');
const num=i=>i===7?'8a':i===8?'8b':i>25?['W','G'][i-26]:short(i<8?i+1:i);
const lessonLabel=i=>i>25?t('Qo‘shimcha','Дополнительно','Extra'):t(num(i)+'-dars','Урок '+num(i),'Lesson '+num(i));
const tile=(code,title,sub,attr)=>`<button class="tile" ${attr}><span class="icon">${code}</span><span><small>${sub}</small>${esc(title)}</span>${icon('right')}</button>`;
const section=s=>`<h3 class="section">${s}</h3>`;
const hero=(s,title,button,attr)=>`<section class="hero"><div><small>${s}</small><h3>${esc(title)}</h3><button class="primary" ${attr}>${button} ${icon('arrow')}</button></div><div class="chip">${chip('miniChip')}</div></section>`;
const start=()=>t('Boshlash','Начать','Start'),resume=()=>t('Davom ettirish','Продолжить','Resume');
const close=()=>t('Yopish','Закрыть','Close');
function show(title,body){
 $('#modalContent').innerHTML=`<div class="row"><h3>${esc(title)}</h3><button class="close" data-do="close" aria-label="${close()}">${icon('close')}</button></div>${body}`;
 if(!modal.open)modal.showModal()
}
function openLink(url,lesson){
 if(lesson!==undefined){last=lesson;save('last',last);save('visited',true)}
 try{sessionStorage.setItem('tat-return','yes');sessionStorage.setItem('tat-from-portal','yes')}catch{}
 location.href=url
}
function formatHeroDate(count){
 const d=new Date();
 const uzM=['yanvar','fevral','mart','aprel','may','iyun','iyul','avgust','sentyabr','oktyabr','noyabr','dekabr'];
 const dateStr=cfg.lang==='uz'
  ?`${d.getFullYear()}-yil ${d.getDate()}-${uzM[d.getMonth()]}`
  :d.toLocaleDateString(t('uz-UZ','ru-RU','en-GB'),{year:'numeric',month:'long',day:'numeric'});
 const countStr=t(`${count} ta material`,`Материалов: ${count}`,`${count} materials`);
 return `${dateStr} • ${countStr}`;
}
function home(){
 content.innerHTML=`<div class="search-wrapper"><div class="search-input-pill"><input type="text" id="course-search" placeholder="${t('Mavzu yoki kalit so‘zni qidiring...','Поиск по теме или ключевому слову...','Search by topic or keyword...')}" autocomplete="off"><span class="search-icon-right">${icon('search')}</span></div></div>
 <div class="empty-search-msg" id="empty-search">${t('Mavzu topilmadi. Boshqa so‘z bilan qidirib ko‘ring.','Тема не найдена. Попробуйте другое слово.','No matching topic found. Try another keyword.')}</div>
 <div class="cards-grid" id="cards-container"></div>`;
 const container=$('#cards-container');
 const tpl=$('#orig-cards');
 if(tpl)container.appendChild(tpl.content.cloneNode(true));
 const wrappers=[...container.querySelectorAll('.taskello-card-wrapper')];
 if(cfg.lang!=='uz'){
  wrappers.forEach((w,i)=>{
   const titleEl=w.querySelector('.folder-main-title');
   if(titleEl)titleEl.textContent=lessonName(i);
  });
 }
 container.addEventListener('pointermove',e=>{
  const card=e.target.closest('.taskello-card');
  if(!card)return;
  const r=card.getBoundingClientRect();
  card.style.setProperty('--x',(e.clientX-r.left)+'px');
  card.style.setProperty('--y',(e.clientY-r.top)+'px');
 });
 const search=$('#course-search'),empty=$('#empty-search');
 search.addEventListener('input',()=>{
  const q=search.value.trim().toLowerCase();
  let vis=0;
  wrappers.forEach((w,i)=>{
   const a=w.querySelector('.taskello-card');
   const hay=[a?.dataset.search||'',w.textContent||'',lessonName(i),lessonLabel(i)].join(' ').toLowerCase();
   const match=!q||hay.includes(q);
   w.style.display=match?'':'none';
   if(match)vis++;
  });
  empty.style.display=vis===0?'block':'none';
 });
}
function tests(){
 const name=t('Barcha savollar','Все вопросы','All questions');
 content.innerHTML=(attempt?hero(amount(attempt.ids.length),testName(attempt),resume()+' · '+(attempt.at+1),'data-do="resume"'):hero(amount(all.length),name,start(),'data-test="0"'))+
 '<div class="actions">'+(attempt?`<button class="secondary" data-test="0">${name}</button>`:'')+
 `<button class="secondary" data-test="-1">${t('Aralash test · 20 savol','Смешанный тест · 20 вопросов','Mixed test · 20 questions')}</button></div>`+
 section(t('Mavzulashtirilgan testlar','По темам','By topic'))+'<div class="grid">'+nums.map(n=>tile(short(n),topic(n),amount(total(n)),`data-test="${n}"`)).join('')+'</div>'+
 section(t('Darslardagi asl testlar','Исходные тесты уроков','Original lesson tests'))+
 `<div class="actions">${Object.keys(catalog.tests).map(n=>`<button class="secondary" data-original="${n}">${short(n)} · ${topic(+n)}</button>`).join('')}</div>`
}
function closeDropdowns(except){
 document.querySelectorAll('.dd.open').forEach(el=>{
  if(el===except)return;
  el.classList.remove('open');
  const b=el.querySelector('.dd-btn');
  if(b)b.setAttribute('aria-expanded','false');
 });
}
function settings(){
 const p=readProfile();
 const dark=root.classList.contains('dark');
 const dropdown=(ic,label,sub,key,values,names)=>{
  const curIdx=Math.max(0,values.indexOf(cfg[key]));
  return `<div class="set-row"><div class="set-info"><span class="set-ic">${icon(ic)}</span><div class="set-txt"><strong>${label}</strong><small>${sub}</small></div></div>`+
  `<div class="dd" data-dd="${key}"><button type="button" class="dd-btn" data-dd-toggle="${key}" aria-haspopup="listbox" aria-expanded="false"><span>${names[curIdx]}</span>${icon('chev')}</button>`+
  `<div class="dd-menu" role="listbox">${values.map((val,j)=>`<button type="button" class="dd-opt" role="option" data-pref-key="${key}" data-pref-val="${val}" aria-selected="${val===cfg[key]}"><span>${names[j]}</span>${val===cfg[key]?icon('check'):''}</button>`).join('')}</div></div></div>`;
 };
 const toggleRow=(ic,label,sub,key)=>`<label class="set-row set-toggle-row"><div class="set-info"><span class="set-ic">${icon(ic)}</span><div class="set-txt"><strong>${label}</strong><small>${sub}</small></div></div>`+
  `<span class="toggle"><input data-pref="${key}" type="checkbox" role="switch" ${cfg[key]?'checked':''}><span class="toggle-track"><span class="toggle-thumb"></span></span></span></label>`;
 content.innerHTML=`<div class="settings-wrap">`+
 `<div class="panel set-card"><div class="set-card-head"><span class="set-ic">${icon('user')}</span><h3>${t('Talaba profili','Профиль студента','Student profile')}</h3></div>`+
 `<div class="field-grid">`+
 `<label class="field"><span class="field-lbl">${t('Ism va familiya','Имя и фамилия','Full name')}</span><input type="text" data-profile="ism" maxlength="60" autocomplete="name" placeholder="${t('Masalan: Aliyev Vali','Например: Алиев Вали','e.g. Ali Valiyev')}" value="${esc(p.ism||'')}"></label>`+
 `<label class="field"><span class="field-lbl">${t('Guruh','Группа','Group')}</span><input type="text" data-profile="guruh" maxlength="12" list="tat-groups" autocomplete="off" placeholder="26-02" value="${esc(p.guruh||'')}"><datalist id="tat-groups">${GROUPS.map(g=>`<option value="${g}">`).join('')}</datalist></label>`+
 `</div><p class="set-note">${t('Darslardagi asl testlarni ochganda avtomatik to‘ldiriladi.','Автоматически заполняется при открытии тестов уроков.','Automatically pre-fills original lesson tests.')}</p></div>`+
 `<div class="panel set-card">`+
 dropdown('globe',t('Interfeys tili','Язык интерфейса','Interface language'),t('Darslar va savollar o‘zbek tilida.','Уроки и вопросы на узбекском языке.','Lessons and questions are in Uzbek.'),'lang',['uz','ru','en'],['O‘zbekcha','Русский','English'])+
 dropdown(dark?'moon':'sun',t('Ekran rejimi','Оформление','Appearance'),t('Yulduzli tungi yoki kunduzgi ko‘rinish','Звёздная тёмная или светлая тема','Starry dark or light appearance'),'theme',['dark','light','system'],[themeName()[2],themeName()[1],themeName()[0]])+
 `</div>`+
 `<div class="panel set-card">`+
 toggleRow('type',t('Yirik matn','Крупный текст','Large text'),t('Matn o‘lchamini kattalashtirish','Увеличить размер текста','Increase interface text size'),'large')+
 toggleRow('motion',t('Animatsiyalarni kamaytirish','Меньше движения','Reduce motion'),t('Yulduzlar va harakatlarni sekinlashtirish','Отключить лишнюю анимацию','Minimize stars and motion effects'),'reduced')+
 toggleRow('shuffle',t('Savollarni aralashtirish','Перемешивать вопросы','Shuffle questions'),t('Test savollarini tasodifiy tartibda berish','Показывать вопросы в случайном порядке','Randomize test question order'),'shuffle')+
 `</div>`+
 `<button type="button" class="panel set-action" data-do="entry"><div class="set-info"><span class="set-ic">${icon('spark')}</span><div class="set-txt"><strong>${t('Kirish oynasini ko‘rish','Заставка','Preview welcome screen')}</strong><small>${t('Boshlang‘ich animatsiyali ekranni ochish','Открыть стартовый экран с анимацией','Open the animated intro screen')}</small></div></div>${icon('right')}</button>`+
 `</div>`
}
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeDropdowns()});
function updateProfile(key,val){
 const p=readProfile();p[key]=String(val||'').trim().replace(/\s+/g,' ');
 if(key==='ism'){const parts=p.ism.split(' ');p.fam=parts[0]||'';p.first=parts.slice(1).join(' ')}
 saveProfile(p)
}
document.addEventListener('input',e=>{const pk=e.target.dataset.profile;if(pk)updateProfile(pk,e.target.value)});
document.addEventListener('change',e=>{
 const pk=e.target.dataset.profile;if(pk){updateProfile(pk,e.target.value);return}
 const key=e.target.dataset.pref;if(!key)return;
 cfg[key]=e.target.type==='checkbox'?e.target.checked:e.target.value;savePrefs();paint();render()
});
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[a[j],a[i]]=[a[i],a[j]]}return a}
function testName(a){
 if(a.original){const base=(a.n&&topic(a.n))||a.title||t('Dars testi','Тест урока','Lesson test');const suf=a.label||t('Dars testi','Тест урока','Lesson test');return base+' · '+suf}
 return a.n===0?t('Barcha savollar','Все вопросы','All questions'):a.n===-1?t('Aralash test','Смешанный тест','Mixed test'):topic(a.n)
}
function begin(n){
 let ids=all.filter(([k])=>n<=0||n===k);
 if(cfg.shuffle||n===-1)shuffle(ids);
 if(n===-1)ids=ids.slice(0,20);
 attempt={n,ids,at:0,answers:[],order:ids.map(([k,j])=>shuffle(catalog.bank[k][j][1].map((_,i)=>i)))};
 save('attempt',attempt);modal.close();navigate('quiz')
}
function question(){
 if(!attempt)return tests();
 const {at,ids,answers,order}=attempt,[n,j]=ids[at],[q,opts,ans,exp]=catalog.bank[n][j],picked=answers[at],done=picked!=null;
 const lastQ=at+1===ids.length;
 content.innerHTML=`<article class="panel"><div class="row"><small>${topic(n)} · ${at+1} / ${ids.length}</small><button class="close" data-do="pause" aria-label="${close()}">${icon('close')}</button></div>
 <div class="q-bar" role="progressbar" aria-valuemin="0" aria-valuemax="${ids.length}" aria-valuenow="${answers.length}"><i class="q-fill" style="width:${Math.round(100*answers.length/ids.length)}%"></i></div>
 <h3 class="question">${esc(q)}</h3><div class="stack">${order[at].map((o,k)=>`<button data-answer="${o}" ${done?'disabled':''} class="option ${done?(o===ans?'good':o===picked?'wrong':''):''}"><span>${'ABCDEF'[k]}</span>${esc(opts[o])}</button>`).join('')}</div>
 ${done?`<div role="status" class="notice ${picked===ans?'good':'wrong'}"><b>${picked===ans?t('To‘g‘ri','Верно','Correct'):t('To‘g‘ri javob','Верный ответ','Correct answer')+' — '+esc(opts[ans])}</b> ${esc(exp)}</div>`:''}
 <div class="actions">${at?`<button class="secondary" data-do="prev">${t('Oldingi','Назад','Back')}</button>`:''}<button class="primary" data-do="next" ${done?'':'disabled'}>${lastQ?t('Yakunlash','Завершить','Finish'):t('Keyingi','Далее','Next')} ${icon('arrow')}</button></div></article>`
}
function finish(){
 const a=attempt;if(!a||a.answers.length!==a.ids.length)return;
 let missed=a.ids.flatMap(([k,j],i)=>a.answers[i]===catalog.bank[k][j][2]?[]:[[k,j,a.answers[i]]]);
 let result={date:Date.now(),n:a.n,correct:a.ids.length-missed.length,total:a.ids.length,missed};
 historyRows.unshift(result);save('scores',historyRows);attempt=null;save('attempt',null);history.replaceState(null,'','#results');page='results';render();window.scrollTo(0,0);detail(0)
}
const percent=r=>Math.round(100*r.correct/r.total);
const date=r=>new Date(r.date).toLocaleString(t('uz-UZ','ru-RU','en-GB'),{dateStyle:'short',timeStyle:'short'});
function detail(i){
 const r=historyRows[i];
 show(testName(r),`<div class="stat">${percent(r)}% · ${r.correct} / ${r.total}</div><small>${date(r)}</small>`+
 (r.original?(catalog.tests[r.n]?`<div class="actions"><button class="primary" data-original="${r.n}">${t('Qayta ishlash','Пройти снова','Try again')}</button></div>`:r.url?`<div class="actions"><button class="primary" data-url="${esc(r.url)}">${t('Qayta ishlash','Пройти снова','Try again')}</button></div>`:''):`<div class="actions"><button class="primary" data-test="${r.n}">${t('Qayta ishlash','Пройти снова','Try again')}</button></div>`)+
 (r.missed?.length?section(t('Xatolar tahlili','Разбор ошибок','Review mistakes'))+r.missed.map(([n,j,p])=>{
 const [q,o,a,e]=catalog.bank[n][j];return `<div class="notice wrong"><b>${esc(q)}</b><p>× ${esc(o[p])}</p><p class="notice good">✓ ${esc(o[a])}</p><small>${esc(e)}</small></div>`
 }).join(''):''))
}
function results(){
 const len=historyRows.length,avg=len?Math.round(historyRows.reduce((s,r)=>s+percent(r),0)/len):0;
 const best=historyRows.reduce((mx,r)=>Math.max(mx,percent(r)),0);
 const items=[[len,''],[avg,'%'],[best,'%']];
 content.innerHTML=`<div class="stats">${items.map(([v,suf],i)=>`<div class="panel"><div class="stat" data-target="${v}" data-suf="${suf}">${v}${suf}</div><small>${t(['Testlar','O‘rtacha','Eng yaxshi'],['Тесты','Среднее','Лучший'],['Tests','Average','Best'])[i]}</small></div>`).join('')}</div>
 <p class="muted">${t('Natijalar shu brauzerda saqlanadi.','Результаты сохраняются в этом браузере.','Results are saved in this browser.')}</p>`+
 (len?section(t('Testlar tarixi','История тестов','Test history'))+'<div class="stack">'+historyRows.map((r,i)=>`<button class="line" data-result="${i}"><span>${esc(testName(r))}<small>${date(r)} · ${r.correct}/${r.total}</small></span><b>${percent(r)}%</b></button>`).join('')+'</div><div class="actions"><button class="secondary danger" data-do="clear">'+t('Tarixni tozalash','Очистить историю','Clear history')+'</button></div>':
 section(t('Hali natijalar yo‘q','Пока нет результатов','No results yet'))+'<button class="primary" data-page="tests">'+labels()[1]+'</button>');
 if(!cfg.reduced&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const start=performance.now(),dur=420;
  const els=[...content.querySelectorAll('.stats .stat[data-target]')];
  function tick(now){
   const k=Math.min(1,(now-start)/dur),ease=1-Math.pow(1-k,3);
   els.forEach(el=>{el.textContent=Math.round(+el.dataset.target*ease)+el.dataset.suf});
   if(k<1)requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
 }
}
function pageSubtitle(active){
 if(active==='home')return formatHeroDate(catalog.links.length);
 if(active==='tests')return `${amount(all.length)} • ${t(nums.length+' ta mavzu','Тем: '+nums.length,nums.length+' topics')}`;
 if(active==='settings')return t('Ko‘rinish, til va talaba profili','Оформление, язык и профиль','Appearance, language & profile');
 return historyRows.length
  ?t(historyRows.length+' ta yakunlangan test','Завершено тестов: '+historyRows.length,historyRows.length+' completed tests')
  :t('Shaxsiy natijalar tarixi','История ваших результатов','Your test results history');
}
function syncTopbar(){
 const tb=$('#topbar');
 if(tb)tb.classList.toggle('scrolled',page==='quiz'||window.scrollY>40);
}
window.addEventListener('scroll',syncTopbar,{passive:true});
let prevPage=null;
function stagger(sel){content.querySelectorAll(sel).forEach((el,i)=>el.style.setProperty('--i',i))}
function render(){
 const active=page==='quiz'?'tests':page;
 const titleText=page==='quiz'&&attempt?testName(attempt):titles()[screens.indexOf(active)];
 const brand=$('#brand-name');
 if(brand)brand.textContent=t('Axborot Texnologiyalari','Информационные технологии','Information Technology');
 const eye=$('#tb-eyebrow');
 if(eye)eye.textContent=t('SHAHRISABZ · AXBOROT TEXNOLOGIYALARI','ШАХРИСАБЗ · ИНФ. ТЕХНОЛОГИИ','SHAHRISABZ · INFORMATION TECHNOLOGY');
 /* tugmalar faqat til o'zgarganda qayta yaratiladi, aks holda tanlov silliq ko'chadi */
 const nav=$('nav'),navKey=labels().join();
 if(nav.dataset.key!==navKey){
  nav.dataset.key=navKey;
  nav.innerHTML=screens.map((k,i)=>`<button data-page="${k}" aria-label="${labels()[i]}"><i class="nav-ic">${icon(k)}</i><span class="tab-full">${labels()[i]}</span></button>`).join('')
 }
 nav.querySelectorAll('button').forEach((b,i)=>{
  if(b.dataset.page===active)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current');
  if(cfg.railMini)b.title=labels()[i];else b.removeAttribute('title')
 });
 railTo();
 $('#page-title').textContent=titleText;
 $('#tb-compact').textContent=titleText;
 $('#page-sub').textContent=page==='quiz'?(attempt?amount(attempt.ids.length):''):pageSubtitle(active);
 const heroEl=$('#page-hero');
 heroEl.hidden=page==='quiz';
 heroEl.classList.toggle('home',page==='home');
 if(page!==prevPage){
  heroEl.classList.remove('anim');
  void heroEl.offsetWidth;
  heroEl.classList.add('anim');
  prevPage=page;
 }
 $('#title').textContent=t('Axborot Texnologiyalari darsligi','Информационные технологии. Учебник','Information Technology textbook');
 const ec=$('.entry-cta-txt');if(ec)ec.textContent=t('Darsni boshlash','Начать урок','Start learning');
 ({home,tests,settings,results,quiz:question})[page]();
 stagger('.taskello-card-wrapper, .tile, .set-card, .set-action, .line, .stats .panel');
 syncTopbar();
 if(!storageOK)content.insertAdjacentHTML('afterbegin','<p class="notice wrong">'+t('Brauzer ma’lumotlarni saqlay olmadi.','Не удалось сохранить данные.','Could not save data.')+'</p>')
}
function route(){
 page=location.hash.slice(1);
 if(!screens.includes(page)&&!(page==='quiz'&&attempt))page=page==='quiz'?'tests':'home';
 modal.close();render();window.scrollTo(0,0);syncTopbar()
}
function navigate(k){if(location.hash==='#'+k)route();else location.hash=k}
window.addEventListener('hashchange',route);
document.addEventListener('click',e=>{
 const cardLink=e.target.closest('a.taskello-card');
 if(!e.target.closest('.dd'))closeDropdowns();
 if(cardLink){
  e.preventDefault();
  const i=+cardLink.dataset.lesson;
  if(i===2)return show(lessonName(i),`<div class="stack section"><button class="primary" data-do="local">${t('Darsni ochish','Открыть урок','Open lesson')}</button><a class="secondary" target="_blank" rel="noopener" href="https://ozodbeknapasov.github.io/3-dars-uchun/">${t('Onlayn mashg‘ulot','Онлайн-занятие','Online practice')} ↗</a></div>`);
  return openLink(cardLink.getAttribute('href'),i);
 }
 const b=e.target.closest('button');if(!b)return;
 const d=b.dataset;
 if(d.ddToggle){
  const dd=b.closest('.dd'),open=!dd.classList.contains('open');
  closeDropdowns(dd);
  dd.classList.toggle('open',open);
  b.setAttribute('aria-expanded',String(open));
  return;
 }
 if(d.prefKey){
  cfg[d.prefKey]=d.prefVal;
  closeDropdowns();
  savePrefs();paint();render();
  return;
 }
 if(d.page)return navigate(d.page);
 if(d.lesson!=null){
  const i=+d.lesson;
  if(i===2)return show(lessonName(i),`<div class="stack section"><button class="primary" data-do="local">${t('Darsni ochish','Открыть урок','Open lesson')}</button><a class="secondary" target="_blank" rel="noopener" href="https://ozodbeknapasov.github.io/3-dars-uchun/">${t('Onlayn mashg‘ulot','Онлайн-занятие','Online practice')} ↗</a></div>`);
  return openLink(catalog.links[i][0],i)
 }
 if(d.original)return openLink(catalog.tests[d.original]);
 if(d.url)return openLink(d.url);
 if(d.result!=null)return detail(+d.result);
 if(d.test!=null){
  if(attempt)return show(t('Tugallanmagan test bor','Есть незавершённый тест','Unfinished test'),`<p class="section">${t('Yangi test avvalgi urinishni almashtiradi.','Новый тест заменит текущую попытку.','A new test replaces your current attempt.')}</p><button class="primary" data-do="resume">${resume()}</button><button class="secondary section" data-new="${d.test}">${t('Yangi test','Новый тест','Start new test')}</button>`);
  return begin(+d.test)
 }
 if(d.new!=null)return begin(+d.new);
 if(d.answer!=null&&attempt&&attempt.answers[attempt.at]==null){
  attempt.answers[attempt.at]=+d.answer;save('attempt',attempt);question();$('[data-do=next]').focus({preventScroll:true});return
 }
 switch(d.do){
 case 'local':return openLink(catalog.links[2][0],2);
 case 'pause':return navigate('tests');
 case 'resume':return navigate('quiz');
 case 'close':return modal.close();
 case 'entry':return entry.showModal();
 case 'prev':case 'next':
  if(d.do==='next'&&attempt.at===attempt.ids.length-1)return finish();
  attempt.at+=d.do==='next'?1:-1;save('attempt',attempt);question();scrollTo(0,0);break;
 case 'clear':show(t('Barcha natijalar o‘chirilsinmi?','Удалить все результаты?','Delete all results?'),'<button class="secondary section danger" data-do="erase">'+t('O‘chirish','Удалить','Delete')+'</button>');break;
 case 'erase':historyRows=[];save('scores',[]);modal.close();render();break
 }
});

/* ====================================================================== */
/* YULDUZLI ORQA FON (#star-sky)                                          */
/* ====================================================================== */
(function(){
 const cv=$('#star-sky');
 if(!cv||!cv.getContext)return;
 const ctx=cv.getContext('2d');
 let W=0,H=0,pts=[],raf=0;
 const mouse={x:-999,y:-999};
 const sysReduce=matchMedia('(prefers-reduced-motion: reduce)');
 const tpl=$('#orig-cards');
 const colors=[];
 if(tpl){
  tpl.content.querySelectorAll('.taskello-card-wrapper').forEach(w=>{
   const m=(w.getAttribute('style')||'').match(/--c:\s*([^;]+)/);
   colors.push(m?m[1].trim():'#93c5fd');
  });
 }
 if(!colors.length)colors.push('#93c5fd');
 const isReduced=()=>cfg.reduced||sysReduce.matches;
 function size(){
  W=cv.width=window.innerWidth;
  H=cv.height=window.innerHeight;
  const count=Math.min(110,Math.round(W*H/14000));
  pts=[];
  for(let i=0;i<count;i++){
   pts.push({
    x:Math.random()*W,y:Math.random()*H,
    vx:(Math.random()-0.5)*0.35,vy:(Math.random()-0.5)*0.35,
    r:Math.random()*1.6+0.6,c:colors[i%colors.length],
    ph:Math.random()*Math.PI*2,tw:0.0012+Math.random()*0.0022
   });
  }
 }
 function draw(time=0){
  raf=0;
  ctx.clearRect(0,0,W,H);
  const light=root.classList.contains('light');
  const red=isReduced();
  for(let i=0;i<pts.length;i++){
   const p=pts[i];
   if(!red){
    p.x+=p.vx;p.y+=p.vy;
    if(p.x<0||p.x>W)p.vx*=-1;
    if(p.y<0||p.y>H)p.vy*=-1;
   }
   for(let j=i+1;j<pts.length;j++){
    const q=pts[j],dx=p.x-q.x,dy=p.y-q.y,dd=dx*dx+dy*dy;
    if(dd<13000){
     ctx.strokeStyle=light
      ?'rgba(71,85,105,'+(0.14*(1-dd/13000))+')'
      :'rgba(148,163,184,'+(0.22*(1-dd/13000))+')';
     ctx.lineWidth=0.8;
     ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();
    }
   }
   const mx=p.x-mouse.x,my=p.y-mouse.y,md=mx*mx+my*my;
   if(md<26000){
    ctx.strokeStyle=light
     ?'rgba(79,70,229,'+(0.32*(1-md/26000))+')'
     :'rgba(165,180,252,'+(0.5*(1-md/26000))+')';
    ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(mouse.x,mouse.y);ctx.stroke();
   }
   const shimmer=red?1:(0.58+0.42*Math.sin(time*p.tw+p.ph));
   ctx.globalAlpha=shimmer;
   ctx.fillStyle=p.c;
   if(!light){ctx.shadowColor=p.c;ctx.shadowBlur=9*shimmer}
   else{ctx.shadowBlur=0}
   ctx.beginPath();ctx.arc(p.x,p.y,p.r*(red?1:0.85+0.25*shimmer),0,6.283);ctx.fill();
   ctx.shadowBlur=0;
   ctx.globalAlpha=1;
  }
  if(!red)raf=requestAnimationFrame(draw);
 }
 window.TAT_STAR_SYNC=()=>{
  if(raf){cancelAnimationFrame(raf);raf=0}
  draw();
 };
 window.addEventListener('resize',()=>{size();window.TAT_STAR_SYNC()});
 window.addEventListener('pointermove',e=>{mouse.x=e.clientX;mouse.y=e.clientY});
 sysReduce.addEventListener('change',window.TAT_STAR_SYNC);
 size();
 draw();
})();

savePrefs();paint();route();
let returning=false;
try{returning=sessionStorage.getItem('tat-return')==='yes';sessionStorage.removeItem('tat-return')}catch{}
if(!returning&&!location.hash&&performance.getEntriesByType('navigation')[0]?.type!=='back_forward')entry.showModal();
function syncState(){
 Object.assign(cfg,read('prefs',{}));
 try{cfg.theme=localStorage.getItem('tat-ios-theme')||cfg.theme}catch{}
 historyRows=read('scores',historyRows);attempt=read('attempt',null);paint();render()
}
window.addEventListener('storage',e=>{if(!e.key||/^(tat:|tat-ios-theme)/.test(e.key))syncState()});
window.addEventListener('pageshow',e=>{
 try{sessionStorage.removeItem('tat-return')}catch{}
 if(e.persisted)syncState()
});

  /* ---------- Probel yoki Enter: ekrandagi "boshlash" tugmasi ----------
     Yozish maydoni, trenajyor va klaviatura bilan tanlangan tugmalarga tegilmaydi. */
  (function () {
    var clicked = null, held = false;
    function seen(b) {
      if (!b || b.disabled) return false;
      var r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
      if (!r.width || x < 0 || y < 0 || x > innerWidth || y > innerHeight) return false;
      var top = document.elementFromPoint(x, y);
      return !!top && (b === top || b.contains(top));
    }
    function pick(sel, ok) { return Array.prototype.filter.call(document.querySelectorAll(sel), function (b) { return (!ok || ok(b)) && seen(b); })[0]; }
    function find() { return pick('.entry-cta, .hero .primary'); }
    document.addEventListener('click', function (e) { clicked = e.detail ? document.activeElement : null; }, true);
    window.addEventListener('keyup', function () { held = false; });
    window.addEventListener('keydown', function (e) {
      if ((e.key !== ' ' && e.key !== 'Enter') || e.ctrlKey || e.altKey || e.metaKey || e.shiftKey || e.isComposing || e.defaultPrevented) return;
      if (e.repeat) { if (held) e.preventDefault(); return; }
      var a = e.target, free = a === document.body || a === document.documentElement || a.nodeName === 'DIALOG';
      /* sichqoncha bilan bosilgan tugmada qolib ketgan fokus boshlashga xalaqit bermasin */
      var stale = !free && a === clicked && /^(BUTTON|A)$/.test(a.nodeName);
      if (!free && !stale) return;
      var b = find(e.key === 'Enter' && free);
      if (!b || b === a) return;
      e.preventDefault();
      held = true;
      if (stale) a.blur();
      b.click();
    });
  })();

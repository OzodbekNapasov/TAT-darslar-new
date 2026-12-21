'use strict';
const $=s=>document.querySelector(s);
const root=document.documentElement, entry=$('#entry'), modal=$('#modal'), content=$('#content');
const paths={
book:'M2 5q6-2 10 2q4-4 10-2v13q-6-2-10 2q-4-4-10-2ZM12 7v13',
home:'M3 10l9-8 9 8v11h-6v-7H9v7H3Z',
tests:'M8 5H4v17h16V5h-4M8 3h8v4H8zM8 13l3 3 5-5',
settings:'M3 6h5m4 0h9M3 18h10m4 0h4M3 12h11m4 0h3M8 4h4v4H8zM14 10h4v4h-4zM13 16h4v4h-4z',
results:'M3 20h18M6 16v-5m6 5V3m6 13V7',
right:'M9 5l7 7-7 7',arrow:'M3 12h17m-7-7 7 7-7 7',
moon:'M21 14A9 9 0 0 1 10 3a9 9 0 1 0 11 11Z',
sun:'M17 12a5 5 0 1 0-10 0a5 5 0 1 0 10 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1',
search:'M17 10a7 7 0 1 0-14 0a7 7 0 1 0 14 0M15 15l6 6',close:'M6 6l12 12M6 18 18 6'};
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
document.querySelectorAll('.logo').forEach(el=>el.innerHTML=icon('book'));
$('.chip').innerHTML=chip('entryChip');
let storageOK=true;
function read(k,d){try{return JSON.parse(localStorage.getItem('tat:'+k))??d}catch{return d}}
function save(k,v){try{localStorage.setItem('tat:'+k,JSON.stringify(v))}catch{storageOK=false}}
const cfg={theme:'system',lang:'uz',reduced:false,large:false,shuffle:true,...read('prefs',{})};
try{cfg.theme=localStorage.getItem('tat-ios-theme')||cfg.theme;localStorage.setItem('tat-role','student');localStorage.removeItem('tat-teacher-device-trusted')}catch{storageOK=false}
const topics=['','Axborot asoslari','Sanoq sistemalari va xavfsizlik','Axborot xavfsizligi va avtomatlashtirish','Klaviatura va sichqoncha','Kompyuter qurilmalari','Windows','Fayllar va arxivlash','Microsoft Office va Word','Matn va rasmiy hujjatlar','Word tezkor tugmalari','Rasm, shakl va WordArt','Excel asoslari','Formatlash va Smart jadval','Sodda formulalar','Excel funksiyalari','Saralash va filtr','Diagrammalar','Excel yakuniy ish','Chop etish','Skanerlash va PDF','PowerPoint · Slaydlar','PowerPoint · Obyektlar','PowerPoint · Animatsiya','Chrome va Telegram','Sun’iy intellekt'];
const ruTopics=['','Основы информации','Системы счисления и безопасность','Безопасность и автоматизация','Клавиатура и мышь','Устройства компьютера','Windows','Файлы и архивирование','Microsoft Office и Word','Текст и документы','Горячие клавиши Word','Рисунки, фигуры и WordArt','Основы Excel','Форматирование и таблицы','Простые формулы','Функции Excel','Сортировка и фильтры','Диаграммы','Итоговая работа Excel','Печать','Сканирование и PDF','PowerPoint · Слайды','PowerPoint · Объекты','PowerPoint · Анимация','Chrome и Telegram','Искусственный интеллект'];
const t=(uz,ru,en)=>cfg.lang==='ru'?ru:cfg.lang==='en'?en:uz;
const english=['','Information basics','Number systems and safety','Security and automation','Keyboard and mouse','Computer hardware','Windows','Files and archives','Microsoft Office and Word','Text and documents','Word shortcuts','Images, shapes and WordArt','Excel basics','Formatting and tables','Simple formulas','Excel functions','Sorting and filtering','Charts','Excel final assignment','Printing','Scanning and PDF','PowerPoint · Slides','PowerPoint · Objects','PowerPoint · Animation','Chrome and Telegram','Artificial intelligence'];
const topic=n=>t(topics,ruTopics,english)[n];
const screens=['home','tests','settings','results'];
const labels=()=>t(['Asosiy','Testlar','Sozlamalar','Mening natijalarim'],['Главная','Тесты','Настройки','Мои результаты'],['Home','Tests','Settings','My results']);
const titles=()=>[t('Darslar','Уроки','Lessons'),...labels().slice(1)];
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const nums=Object.keys(catalog.bank).map(Number);
const all=nums.flatMap(n=>catalog.bank[n].map((_,j)=>[n,j]));
const total=(n)=>n?catalog.bank[n].length:all.length;
const amount=v=>t(v+' ta savol','Вопросов: '+v,v+' questions');
const themeName=()=>t(['Avtomatik','Kunduzgi','Tungi'],['Авто','Светлая','Тёмная'],['Automatic','Light','Dark']);
const mq=matchMedia('(prefers-color-scheme: dark)');
function paint(){
 const dark=cfg.theme==='system'?mq.matches:cfg.theme==='dark';
 root.classList.toggle('dark',dark);root.classList.toggle('reduce',cfg.reduced);
 root.style.fontSize=cfg.large?'115%':'100%';root.lang=cfg.lang;
 $('#theme').innerHTML=icon(dark?'sun':'moon');$('#theme').setAttribute('aria-label',themeName()[dark?1:2]);
 $('meta[name=theme-color]').content=dark?'#081519':'#f1f6f6';
 try{localStorage.setItem('tat-ios-theme',cfg.theme)}catch{storageOK=false}
 save('prefs',cfg)
}
mq.addEventListener('change',paint);
$('#theme').onclick=()=>{cfg.theme=root.classList.contains('dark')?'light':'dark';paint();if(page==='settings')render()};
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
 try{sessionStorage.setItem('tat-return','yes')}catch{}
 location.href=url
}
function home(){
 const has=read('visited',false);
 content.innerHTML=hero(lessonLabel(last),lessonName(last),has?resume():start(),`data-lesson="${last}"`)+section(t('Barcha darslar','Все уроки','All lessons'))+
 `<label class="search">${icon('search')}<input type="search" placeholder="${t('Mavzu yoki dars raqamini izlang','Поиск по теме или номеру','Find a lesson by title or number')}"></label><div class="grid" id="lessons"></div>`;
 const list=q=>{
  $('#lessons').innerHTML=catalog.links.map(([path,name],i)=>[name,path,lessonName(i),lessonLabel(i)].join(' ').toLowerCase().includes(q)?tile(num(i),lessonName(i),lessonLabel(i),`data-lesson="${i}"`):'').join('')||t('Dars topilmadi','Урок не найден','No matching lesson')
 };list('');$('.search input').oninput=e=>list(e.target.value.trim().toLowerCase())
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
function settings(){
 const select=(label,key,values,names)=>`<label class="switch">${label}<select data-pref="${key}">${values.map((val,j)=>`<option value="${val}" ${val===cfg[key]?'selected':''}>${names[j]}</option>`).join('')}</select></label>`;
 const toggle=(label,key)=>`<label class="switch">${label}<input data-pref="${key}" type="checkbox" ${cfg[key]?'checked':''}></label>`;
 content.innerHTML='<div class="panel">'+select(t('Interfeys tili','Язык интерфейса','Interface language'),'lang',['uz','ru','en'],['O‘zbekcha','Русский','English'])+
 '<small>'+t('Darslar va savollar o‘zbek tilida.','Уроки и вопросы на узбекском языке.','Lessons and questions are in Uzbek.')+'</small>'+
 select(t('Ekran rejimi','Оформление','Appearance'),'theme',['system','light','dark'],themeName())+
 toggle(t('Yirik matn','Крупный текст','Large text'),'large')+toggle(t('Animatsiyalarni kamaytirish','Меньше движения','Reduce motion'),'reduced')+
 toggle(t('Savollarni aralashtirish','Перемешивать вопросы','Shuffle questions'),'shuffle')+'</div>'+
 '<div class="actions"><button class="secondary" data-do="entry">'+t('Kirish oynasini ko‘rish','Заставка','Preview welcome screen')+'</button></div>'
}
document.addEventListener('change',e=>{
 const key=e.target.dataset.pref;if(!key)return;
 cfg[key]=e.target.type==='checkbox'?e.target.checked:e.target.value;paint();render()
});
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[a[j],a[i]]=[a[i],a[j]]}return a}
function testName(a){return a.original?topic(a.n)+' · '+t('Dars testi','Тест урока','Lesson test'):a.n===0?t('Barcha savollar','Все вопросы','All questions'):a.n===-1?t('Aralash test','Смешанный тест','Mixed test'):topic(a.n)}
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
 <progress max="${ids.length}" value="${answers.length}"></progress>
 <h3 class="question">${esc(q)}</h3><div class="stack">${order[at].map((o,k)=>`<button data-answer="${o}" ${done?'disabled':''} class="option ${done?(o===ans?'good':o===picked?'wrong':''):''}"><span>${'ABCDEF'[k]}</span>${esc(opts[o])}</button>`).join('')}</div>
 ${done?`<div role="status" class="notice ${picked===ans?'good':'wrong'}"><b>${picked===ans?t('To‘g‘ri','Верно','Correct'):t('To‘g‘ri javob','Верный ответ','Correct answer')+' — '+esc(opts[ans])}</b> ${esc(exp)}</div>`:''}
 <div class="actions">${at?`<button class="secondary" data-do="prev">${t('Oldingi','Назад','Back')}</button>`:''}<button class="primary" data-do="next" ${done?'':'disabled'}>${lastQ?t('Yakunlash','Завершить','Finish'):t('Keyingi','Далее','Next')} ${icon('arrow')}</button></div></article>`
}
function finish(){
 const a=attempt;if(!a||a.answers.length!==a.ids.length)return;
 let missed=a.ids.flatMap(([k,j],i)=>a.answers[i]===catalog.bank[k][j][2]?[]:[[k,j,a.answers[i]]]);
 let result={date:Date.now(),n:a.n,correct:a.ids.length-missed.length,total:a.ids.length,missed};
 historyRows.unshift(result);save('scores',historyRows);attempt=null;save('attempt',null);navigate('results');detail(0)
}
const percent=r=>Math.round(100*r.correct/r.total);
const date=r=>new Date(r.date).toLocaleString(t('uz-UZ','ru-RU','en-GB'),{dateStyle:'short',timeStyle:'short'});
function detail(i){
 const r=historyRows[i];
 show(testName(r),`<div class="stat">${percent(r)}% · ${r.correct} / ${r.total}</div><small>${date(r)}</small>
 <div class="actions"><button class="primary" ${r.original?'data-original':'data-test'}="${r.n}">${t('Qayta ishlash','Пройти снова','Try again')}</button></div>`+
 (r.missed?.length?section(t('Xatolar tahlili','Разбор ошибок','Review mistakes'))+r.missed.map(([n,j,p])=>{
 const [q,o,a,e]=catalog.bank[n][j];return `<div class="notice wrong"><b>${esc(q)}</b><p>× ${esc(o[p])}</p><p class="notice good">✓ ${esc(o[a])}</p><small>${esc(e)}</small></div>`
 }).join(''):''))
}
function results(){
 const len=historyRows.length,avg=len?Math.round(historyRows.reduce((s,r)=>s+percent(r),0)/len):0;
 content.innerHTML=`<div class="stats">${[len,avg+'%',historyRows.reduce((best,r)=>Math.max(best,percent(r)),0)+'%'].map((v,i)=>`<div class="panel"><div class="stat">${v}</div><small>${t(['Testlar','O‘rtacha','Eng yaxshi'],['Тесты','Среднее','Лучший'],['Tests','Average','Best'])[i]}</small></div>`).join('')}</div>
 <p class="muted">${t('Natijalar shu brauzerda saqlanadi.','Результаты сохраняются в этом браузере.','Results are saved in this browser.')}</p>`+
 (len?section(t('Testlar tarixi','История тестов','Test history'))+'<div class="stack">'+historyRows.map((r,i)=>`<button class="line" data-result="${i}"><span>${esc(testName(r))}<small>${date(r)} · ${r.correct}/${r.total}</small></span><b>${percent(r)}%</b></button>`).join('')+'</div><div class="actions"><button class="secondary danger" data-do="clear">'+t('Tarixni tozalash','Очистить историю','Clear history')+'</button></div>':
 section(t('Hali natijalar yo‘q','Пока нет результатов','No results yet'))+'<button class="primary" data-page="tests">'+labels()[1]+'</button>')
}
function render(){
 const active=page==='quiz'?'tests':page;
 $('nav').innerHTML=screens.map((k,i)=>`<button data-page="${k}" ${k===active?'aria-current="page"':''}>${icon(k)}${labels()[i]}</button>`).join('');
 $('header h2').textContent=page==='quiz'&&attempt?testName(attempt):titles()[screens.indexOf(active)];
 $('#title').innerHTML=t('Axborot <span>Texnalogiyalari</span>','Информационные <span>технологии</span>','Information <span>Technology</span>');
 $('.intro p').textContent=t('darsligi','Учебник','Textbook');
 $('.intro button').innerHTML=t('Darsni boshlash','Начать урок','Start learning')+icon('arrow');
 ({home,tests,settings,results,quiz:question})[page]();
 if(!storageOK)content.insertAdjacentHTML('afterbegin','<p class="notice wrong">'+t('Brauzer ma’lumotlarni saqlay olmadi.','Не удалось сохранить данные.','Could not save data.')+'</p>')
}
function route(){
 page=location.hash.slice(1);
 if(!screens.includes(page)&&!(page==='quiz'&&attempt))page=page==='quiz'?'tests':'home';
 modal.close();render();window.scrollTo(0,0)
}
function navigate(k){if(location.hash==='#'+k)route();else location.hash=k}
window.addEventListener('hashchange',route);
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return;
 const d=b.dataset;
 if(d.page)return navigate(d.page);
 if(d.lesson!=null){
  const i=+d.lesson;
  if(i===2)return show(lessonName(i),`<div class="stack section"><button class="primary" data-do="local">${t('Darsni ochish','Открыть урок','Open lesson')}</button><a class="secondary" target="_blank" rel="noopener" href="https://ozodbeknapasov.github.io/3-dars-uchun/">${t('Onlayn mashg‘ulot','Онлайн-занятие','Online practice')} ↗</a></div>`);
  return openLink(catalog.links[i][0],i)
 }
 if(d.original)return openLink(catalog.tests[d.original]);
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
paint();route();
let returning=false;
try{returning=sessionStorage.getItem('tat-return')==='yes';sessionStorage.removeItem('tat-return')}catch{}
if(!returning&&!location.hash&&performance.getEntriesByType('navigation')[0]?.type!=='back_forward')entry.showModal();
window.addEventListener('pageshow',e=>{
 try{sessionStorage.removeItem('tat-return');cfg.theme=localStorage.getItem('tat-ios-theme')||cfg.theme}catch{}
 if(e.persisted){historyRows=read('scores',historyRows);attempt=read('attempt',null);paint();route()}
});


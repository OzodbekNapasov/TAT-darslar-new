// Sahna boshlanish kadrlari (timeline.ts mantiqining nusxasi)
const t=require('../src/timing.json'), sc=require('../src/shortcuts.json');
const fr=s=>Math.ceil(s*30), D=8; let acc=0, out={}, last='';
const add=(k,d)=>{out[k]=[acc,d];acc+=d;};
add('intro',D+fr(t.intro)+30);
sc.forEach(s=>{ if(s.cat!==last){add('sec_'+s.cat,D+fr(t['sec_'+s.cat])+22);last=s.cat;} add(s.id,Math.max(170,D+fr(t[s.id])+28)); });
add('outro',D+fr(t.outro)+75);
out.TOTAL=[acc,0];
console.log(JSON.stringify(out));

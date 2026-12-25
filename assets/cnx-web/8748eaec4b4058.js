(()=>{
'use strict';
const q=(s,r=document)=>r.querySelector(s),all=(s,r=document)=>[...r.querySelectorAll(s)],nav=q('.nav'),menu=q('.hamb'),viewer=q('.viewer');
const reset=()=>{menu.setAttribute('aria-expanded','false');nav.classList.remove('open')};
const slides=all('.feature');let slide=0;
function show(n){slide=(n+slides.length)%slides.length;slides.forEach((el,i)=>{el.hidden=i!==slide});all('[data-show]').forEach((el,i)=>el.setAttribute('aria-pressed',String(i===slide)));q('.shifter span').textContent=String(slide+1).padStart(2,'0')+' / 06'}
const select=q('.model');let cat='all';
function filter(){
 const model=select.value;
 let total=0;
 all('[data-cat]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.cat===cat)));
 all('[data-group]').forEach(g=>{
 let count=0;
 all('.sc',g).forEach(t=>{const visible=(cat==='all'||cat===g.dataset.group)&&(!model||t.dataset.models.split(' ').includes(model));t.hidden=!visible;if(visible)count++});
 g.hidden=!count;total+=count
 });q('.empty').hidden=!!total;q('.counter').textContent=total+' / 18'
}
select?.addEventListener('change',filter);
function resetFilter(){cat='all';select.value='';filter()}
// Pictures of the view on screen: the overview, or the full write-up.
let images=[],position=0;
const album=b=>all('.zoom').filter(x=>!x.closest('[data-brief-omitted]')===!b.closest('[data-brief-omitted]'));
function expand(n){
 position=(n+images.length)%images.length;
 const pic=q('img',images[position]),big=q('img',viewer);
 big.src=pic.src;big.alt=pic.alt;
 q('p',viewer).textContent=(position+1)+' / '+images.length+'　'+pic.alt;
 all('button[data-move]',viewer).forEach(b=>b.hidden=images.length<2);
 viewer.setAttribute('aria-label',big.alt);if(!viewer.open)viewer.showModal()
}
const entries=all('.toc a:not(.back)');
function mark(){
 if(!entries.length)return;
 let hit=entries.filter(t=>document.getElementById(t.hash.slice(1))?.getBoundingClientRect().top<210).at(-1)||entries[0];
 entries.forEach(a=>a.classList.toggle('now',hit===a))
}
function reveal(){
 if(location.hash==='#inquiry'||document.body.dataset.view==='contact')q('.brief details').open=true;
 if(select&&/^#scene-\d+$/.test(location.hash)&&document.getElementById(location.hash.slice(1))?.closest('[hidden]')){resetFilter();document.getElementById(location.hash.slice(1))?.scrollIntoView()}
}
document.addEventListener('click',ev=>{
 const t=ev.target.closest('button,a');
 if(t===menu){let open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));return}reset();
 if(ev.target===viewer)viewer.close();
 if(!t)return;
 let d=t.dataset;
 if(t.matches('[data-turn]'))show(slide+Number(d.turn));
 if(t.matches('[data-show]'))show(Number(d.show));
 if(d.cat){cat=d.cat;filter()}
 if(t.hasAttribute('data-reset'))resetFilter();
 if(t.matches('.zoom')){images=album(t);expand(images.indexOf(t))}
 if(t.hasAttribute('data-exit'))viewer.close();
 if(d.move)expand(position+Number(d.move));
 if(t.getAttribute('href')==='#inquiry'){q('.brief details').open=true;if(d.purpose){const x=q('.brief [name="purpose"]');x.value=d.purpose;x.dispatchEvent(new Event('change',{bubbles:true}))}}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')reset();if(viewer.open&&['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();expand(position+(e.key==='ArrowRight'?1:-1))}});
window.addEventListener('hashchange',reveal);
window.addEventListener('scroll',mark,{passive:true});reveal();mark()
})();

;
;(function improvedBrief(){
 const root=document.getElementById('inquiry'),form=root.querySelector('form'),box=root.querySelector('[data-brief]');
 const q=s=>form.querySelector(s),field=k=>form.elements.namedItem(k);
 const messages=q('[data-message]'),feedback=q('[data-transfer]'),output=q('.brief-result');
 const scene=field('scene'),purpose=field('purpose'),product=field('product'),notes=field('notes');
 const prompts=JSON.parse(form.dataset.questions),labels=[...form.querySelectorAll('[data-question]')];
 const cache=new Map();
 const site=q('.site-data');
 const params=new URLSearchParams(location.search);
 const fromMonitor=params.get('source')==='monitor';
 let active=null,shared='',generation=0;

 // Only the unmodified calculator output is shared. Never seed another scene
 // from the textarea, which may also contain private site-specific notes.
 function reset(){
  generation++;
  output.hidden=true;output.value='';
  messages.textContent='';messages.removeAttribute('data-error');
 }
 function pick(el,v){if([...el.options].some(o=>o.value===v))el.value=v}
 function remember(){
  if(!active)return;
  active.notes=notes.value;
  active.product=product.value;
  active.purpose=purpose.value;
  active.open=site.open;
  active.answers=labels.map((_,i)=>field('answer'+(i+1)).value);
 }
 function createScene(code){
  return {
   code,notes:'',answers:[],open:false,inserted:'',
   purpose:fromMonitor?'supply':(['06','12'].includes(code)?'pilot':'evaluation'),
   product:code==='12'?'charging':code==='05'?'fc-6000':'other'
  };
 }
 function addSummary(state,text){
  const old=state.inserted;
  if(old&&state.notes.includes(old)){
   state.notes=state.notes.replace(old,()=>text);
  }else if(!state.notes.includes(text)){
   state.notes+= (state.notes ? '\n\n' : '')+text;
  }
  state.inserted=text;
 }
 function renderNotes(){
  notes.value=active.notes;
  notes.rows=Math.max(4,Math.min(9,notes.value.split('\n').length+1));
  feedback.textContent=active.inserted&&notes.value.includes(active.inserted)
    ?'已帶入試算摘要。補充或修改的文字只會留在目前場景。':'';
 }
 function changeScene(){
  const code=scene.value;
  if(active?.code===code)return;
  remember();
  if(!cache.has(code))cache.set(code,createScene(code));
  active=cache.get(code);
  // A blank after a deletion is intentional. Revisit the exact draft, even
  // after a new calculation in another scene, until explicitly imported again.
  if(shared&&!active.inserted)addSummary(active,shared);
  purpose.value=active.purpose;
  product.value=active.product;
  site.open=active.open;
  labels.forEach((el,i)=>{
   el.textContent=(prompts[Number(code)]||prompts[0])[i];
   field('answer'+(i+1)).value=active.answers[i]||'';
  });
  renderNotes();reset();
 }
 function show(){box.open=true;root.scrollIntoView({block:'start',behavior:'instant'})}
 function attach(value,portable=false){
  const text=value.trim().replace(/\r\n?/g,'\n');
  if(!text)return;
  changeScene();remember();
  if(portable)shared=text;
  addSummary(active,text);
  renderNotes();reset();show();
 }
 pick(scene,(params.get('scene')||'').replace(/^scene-/i,'').padStart(2,'0'));
 changeScene();
 const prod=(params.get('product')||'').toLowerCase(),goal=(params.get('purpose')||'').toLowerCase().split(',')[0];
 pick(product,({generator:'h2-5000','uav-power':'fc-6000','hc-5000':'charging'})[prod]||prod);
 pick(purpose,({trial:'pilot',poc:'pilot',maintenance:'supply',service:'supply',purchase:'quote',dealership:'partner'})[goal]||goal);
 if(location.hash==='#inquiry'||params.get('scene')||prod||goal)box.open=true;
 if(fromMonitor){
  let x;
  try{
   if(window.cnRoute&&parent!==window){x=parent.cnxMeterTransfer;delete parent.cnxMeterTransfer}
   else{const key='cnx-meter-transfer';x=JSON.parse(sessionStorage.getItem(key)||'null');sessionStorage.removeItem(key)}
  }catch{}
  purpose.value='supply';
  if(typeof x?.value==='string'&&x.value.startsWith('氫瓶換瓶試算')&&x.value.length<800&&Math.abs(Date.now()-x.time)<180000)attach(x.value,true);
  else feedback.textContent='請填寫供氫需求，或貼上已複製的試算摘要。';
 }
 scene.addEventListener('change',changeScene);
 window.addEventListener('hashchange',()=>{if(location.hash==='#inquiry')show()});
 // The shared menu script writes data-purpose before its bubbling click
 // reaches this handler. Save the current choice before that write so that a
 // scene CTA cannot overwrite either the previous or an existing draft.
 const priorPurpose=new WeakMap();
 document.addEventListener('click',e=>{
  if(e.target.closest('a[href="#inquiry"][data-purpose]'))priorPurpose.set(e,purpose.value);
 },true);
 document.addEventListener('click',e=>{
  const a=e.target.closest('a[href="#inquiry"]');
  if(!a)return;
  if(priorPurpose.has(e))purpose.value=priorPurpose.get(e);
  if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  const d=a.dataset;
  if(d.ask){
   pick(scene,d.ask);changeScene();
  }else{
   // Standalone purpose buttons intentionally change the current draft.
   if(d.product)pick(product,d.product);
   if(d.purpose)pick(purpose,d.purpose);
  }
  reset();box.open=true;
 });
 document.addEventListener('estimate-ready',e=>{if(typeof e.detail==='string')attach(e.detail,true)});
 document.querySelector('[data-take]')?.addEventListener('click',()=>{
   const section=document.getElementById('plan'),calc=section.querySelector('.calc');
   const choice=section.querySelector('[data-pick][aria-pressed=true]').textContent.trim();
   const data=['方案 '+String(document.body.dataset.scene).padStart(2,'0')+'｜'+choice+'（假設情境，非實測）'];
   if(calc){
     const invalid=calc.querySelector('[aria-invalid="true"],input:invalid');
     if(invalid){invalid.focus();invalid.reportValidity();return}
     const units=[...calc.querySelectorAll('label')].map(l=>l.querySelector('span').textContent+' '+l.querySelector('input').value+' '+l.querySelector('b').textContent);
     data.push(calc.querySelector('h3').textContent,units.join('，'),calc.querySelector('.result-head strong').textContent+' '+calc.querySelector('.num').textContent+' '+calc.querySelector('.unit').textContent);
     const status=calc.querySelector('.message').textContent;
     if(status)data.push(status);
   }else{
     const r=section.querySelector('.schedule').dataset.route;
     data.push(section.querySelector('.conclusion.'+r+' h3').textContent);
   }
   pick(scene,String(document.body.dataset.scene).padStart(2,'0'));changeScene();
   attach(data.join('\n'));
 });
 function mark(el,why){
  el.setAttribute('aria-invalid',String(!!why));
  q('#error-'+el.name).textContent=why;
 }
 form.addEventListener('input',e=>{
  reset();
  if(e.target===notes)feedback.textContent='';
  if(e.target.required)mark(e.target,'');
 });
 form.addEventListener('change',reset);
 function compose(){
  reset();changeScene();
  const person=field('contact'),email=field('email');
  mark(person,person.value.trim()?'':'請填寫聯絡人姓名。');
  mark(email,!email.value.trim()?'請填寫電子郵件。':email.validity.valid?'':'請確認電子郵件格式。');
  const bad=q('[aria-invalid="true"]');if(bad){bad.focus();return null}
  const value=k=>field(k).value.trim();
  const rows=[];
  for(const k of ['scene','product','purpose','contact','email','company','country']){
   const el=field(k),v=el.selectedOptions?el.selectedOptions[0].textContent:value(k);
   if(v)rows.push(el.closest('label').querySelector('span').firstChild.textContent+'　'+v);
  }
  labels.forEach((l,i)=>{const v=value('answer'+(i+1));if(v)rows.push('',l.textContent,v)});
  if(notes.value.trim())rows.push('','補充需求與試算結果',notes.value.trim());
  const subject=['崇瀚動能',purpose.selectedOptions[0].textContent,scene.value?scene.selectedOptions[0].textContent:'',value('company')||value('contact')].filter(Boolean).join('｜').replace(/[\r\n]/g,' ');
  const text=rows.join('\n').replace(/\r?\n/g,'\r\n');
  return {subject,text,all:subject+'\r\n\r\n'+text};
 }
 function manual(draft,why){
  output.hidden=false;output.value=draft.all;output.focus();output.select();
  messages.textContent=why+'請複製下方完整內容，貼入郵件後自行寄送。';
 }
 form.addEventListener('submit',e=>{
  e.preventDefault();const d=compose();if(!d)return;
  const uri='mailto:'+['benson','worldwidetw.com'].join('@')+'?subject='+encodeURIComponent(d.subject)+'&body='+encodeURIComponent(d.text);
  if(uri.length>1900){manual(d,'草稿較長，為避免截斷，');return}
  messages.textContent='請在郵件程式核對並寄出。若未開啟，請使用「複製詢價內容」。';
  location.href=uri;
 });
 q('[data-copy]').addEventListener('click',async()=>{
   const d=compose();if(!d)return;
   const token=generation;
   try{await navigator.clipboard.writeText(d.all);if(token===generation)messages.textContent='已複製詢價內容。請貼入郵件，確認後自行寄送。'}
   catch{if(token===generation)manual(d,'瀏覽器未允許自動複製。')}
 });
})();



;(()=>{
const one=(q,el=document)=>el.querySelector(q);
const plan=one('#plan .schedule');
for(const btn of plan.querySelectorAll('[data-pick]')){
 btn.addEventListener('click',()=>{
   plan.dataset.route=btn.dataset.pick;
   plan.querySelectorAll('[data-pick]').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
 });
}
const calc=one('.calc');
if(!calc)return;
const fields=[...calc.querySelectorAll('input')],op=calc.dataset.op;
const result=one('.num',calc), hint=one('.message',calc), unit=one('.unit',calc);
const f=new Intl.NumberFormat('zh-TW',{maximumFractionDigits:3});
const operations={
 sumHr:(x,y,z)=>(x+y)*z, margin:(x,y,z)=>x-y-z, mul:(x,y,z)=>x*y*z,
 percent:(x,y)=>100*x/y, plus:(x,y,z)=>x*y+z, shift:(x,y)=>Math.min(x,y),
 gap:(x,y,z)=>Math.max(0,x+y-z),charge:(x,y)=>x*y/60,
 net:(x,y,z)=>(x-y)*z,extend:(x,y,z)=>x*Math.max(z-y,0)
};
function refresh(){
 const v=fields.map(el=>el.valueAsNumber);
 let error='';
 fields.forEach((el,i)=>{
   let bad=!el.validity.valid||!(v[i]>=0);
   if(bad&&!error){
      let t=one('span',el.parentElement).textContent;
      error=!Number.isFinite(v[i])?'請填寫「'+t+'」。':el.validity.stepMismatch?'「'+t+'」須填整數。':el.validity.rangeOverflow?'「'+t+'」不能超過 '+el.max+'。':'「'+t+'」最小值為 '+el.min+'。';
   }
   el.setAttribute('aria-invalid',String(bad));
 });
 if(!error&&op==='percent'&&v[0]>v[1]){
    error='可供複查的張數不能超過抽查總張數。';
    fields[0].setAttribute('aria-invalid','true');
 }
 const x=operations[op](...v);
 if(!error&&!Number.isFinite(x))error='請重新輸入可計算的數值。';
 result.textContent=error?'—':(Math.abs(x)>0&&Math.abs(x)<0.0005?(x<0?'−':'')+'<0.0005':f.format(Number(x.toFixed(3))));
 unit.hidden=!!error;
 hint.textContent=error||(!x&&op==='margin'?'剛好銜接，未留時間餘裕。':x<0&&op==='margin'?'時間不足，需重新評估接手安排。':x<0&&op==='net'?(calc.dataset.number==='13'?'處理用電超過發電量。':calc.dataset.number==='16'?'調整後反而增加用電。':'新配置較費時。'):'');
 hint.hidden=!hint.textContent;
}
calc.addEventListener('input',refresh);
one('.restore',calc).addEventListener('click',()=>{fields.forEach(el=>el.value=el.defaultValue);refresh()});
refresh();
})();

;(()=>{document.addEventListener('submit',e=>e.preventDefault());

})();

(()=>{
'use strict';
const q=(s,r=document)=>r.querySelector(s),all=(s,r=document)=>[...r.querySelectorAll(s)],nav=q('.nav'),menu=q('.hamb'),viewer=q('.viewer');
const reset=()=>{menu.setAttribute('aria-expanded','false');nav.classList.remove('open')};
const slides=all('.feature');let slide=0;
function show(n){slide=(n+slides.length)%slides.length;slides.forEach((el,i)=>{el.hidden=i!==slide});all('[data-show]').forEach((el,i)=>el.setAttribute('aria-pressed',String(i===slide)));q('.shifter span').textContent=String(slide+1).padStart(2,'0')+' / 06'}
const select=q('.model');let cat='all';
function filter(){
 const model=select.value;
 const keyword=document.body.dataset.mode==='new'?document.querySelector('#app-query').value.trim().toLowerCase().split(/\s+/):[''];
 let total=0;
 all('[data-cat]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.cat===cat)));
 all('[data-group]').forEach(g=>{
 let count=0;
 all('.sc',g).forEach(t=>{const visible=keyword.every(k=>t.dataset.search.includes(k))&&(cat==='all'||cat===g.dataset.group)&&(!model||t.dataset.models.split(' ').includes(model));t.hidden=!visible;if(visible)count++});
 g.hidden=!count;total+=count
 });q('.empty').hidden=!!total;
 const compact=document.body.dataset.mode==='new'&&(model!=='' || keyword.some(k=>k!==''));
 q('.sectorlist').classList.toggle('matches',compact);
 q('.sectorlist').dataset.count=String(total);
 q('.clear').hidden=total===18||total===0;q('.counter').textContent=total+' / 18'
}
select?.addEventListener('change',filter);q('#app-query').addEventListener('input',filter);document.addEventListener('mode-filter',filter);
function resetFilter(){q('#app-query').value='';cat='all';select.value='';filter()}
const images=all('.zoom');let position=0;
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
 if(t.matches('.zoom'))expand(images.indexOf(t));
 if(t.hasAttribute('data-exit'))viewer.close();
 if(d.move)expand(position+Number(d.move));
 if(t.getAttribute('href')==='#inquiry'){q('.brief details').open=true;if(d.purpose){const x=q('.brief [name="purpose"]');x.value=d.purpose;x.dispatchEvent(new Event('change',{bubbles:true}))}}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')reset();if(viewer?.open&&['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();expand(position+(e.key==='ArrowRight'?1:-1))}});
window.addEventListener('hashchange',reveal);
window.addEventListener('scroll',mark,{passive:true});reveal();mark()
})();

;
;(function activate(translations){
  document.querySelectorAll('.estimator').forEach(root=>{
    const el=root.querySelector('.es-wrap');
    if(!el||el.dataset.initialized)return;
    el.dataset.initialized='true';
    const t=translations[el.dataset.locale]||translations.zh;
    const inputs=Array.from(el.querySelectorAll('input'));
    const outputs=Array.from(el.querySelectorAll('output'));
    const copy=el.querySelector('[data-action=copy]'),send=el.querySelector('[data-action=inquiry]'),status=el.querySelector('.es-status'),fallback=el.querySelector('.es-manual');
    const locale=el.lang==='zh-Hant'?'zh-TW':el.lang;
    const fmt=n=>n===null?'—':n.toLocaleString(locale,Math.abs(n)>=1e12 || (n!==0&&Math.abs(n)<0.0001)?{notation:'scientific',maximumSignificantDigits:5}:{maximumFractionDigits:6});
    const value=(n,unit)=>n===null?t.empty:fmt(n)+' '+unit;
    let summary='';
    function calc(){
      fallback.hidden=true;
      fallback.value='';
      let invalid=false,missing=false;
      const vars=inputs.map((input,i)=>{
        const blank=input.value==='',x=input.valueAsNumber;
        const bad=input.validity.badInput || (!blank && (!Number.isFinite(x) || (i===1?x<0:x<=0) || (i===2&&x>24) || (i===3&&!Number.isSafeInteger(x))));
        if(bad)input.setAttribute('aria-invalid','true');else input.removeAttribute('aria-invalid');
        if(bad)invalid=true;
        if(blank&&i<4)missing=true;
        return blank?null:x;
      });
      let result=[null,null,null,null];
      if(!missing&&!invalid){
        const [load,supply,hours,days,peak,rate]=vars;
        const gap=Math.max(0,load-supply);
        const energy=gap*hours*days;
        result=[gap,peak===null?null:Math.max(0,peak-supply),energy,rate===null?null:energy*rate];
        if(result.some(x=>x!==null&&!Number.isFinite(x))){invalid=true;result.fill(null)}
      }
      outputs.forEach((o,i)=>o.textContent=fmt(result[i]));
      copy.disabled=send.disabled=missing||invalid;
      status.dataset.error=String(invalid);
      status.textContent=invalid?t.invalid:missing?t.missing:t.ready;
      summary=copy.disabled?'':[t.report,...vars.map((x,i)=>t.fields[i]+'  '+value(x,t.units[i])),...result.map((x,i)=>t.labels[i]+'  '+value(x,['kW','kW','kWh','kg'][i])),t.note].join('\n');
    }
    el.addEventListener('input',calc);
    el.addEventListener('change',calc);
    send.addEventListener('click',()=>{
      if(summary)document.dispatchEvent(new CustomEvent('estimate-ready',{detail:summary}));
    });
    copy.addEventListener('click',async()=>{
      const txt=summary;
      if(!txt)return;
      try{
        await navigator.clipboard.writeText(txt);
        if(summary===txt)status.textContent=t.copied;
      }catch{
        if(summary!==txt)return;
        fallback.hidden=false;
        fallback.value=txt;
        fallback.select();
        status.textContent=t.manual;
      }
    });
    calc();
  });
})({"zh":{"title":"供電需求試算","intro":"輸入同一時段的用電與現場可用電力，先看需要補多少電。資料只在這台裝置上計算。","fields":["持續負載","現場可用電力","每天運轉時數","使用天數","啟動時總功率","實測淨發電耗氫率"],"optional":"選填","units":["kW","kW","小時","天","kW","kg/kWh"],"hint":"離網時可用電力填 0。啟動功率請填當下所有設備合計值。耗氫率須來自相近負載下、以交付端淨電量計算的實測紀錄。","results":"需補充的電力","labels":["持續功率缺口","啟動功率缺口","全期需補電量","預估運轉耗氫量"],"note":"假設每天負載和可用電力固定，電量不含啟動瞬間。耗氫量按持續缺口全由氫能發電估算，未計啟停、備用量或額外儲能損失。機型與供電能力須另行驗證。","copy":"複製試算結果","inquiry":"帶入詢價","copied":"已複製試算結果","manual":"請選取下方文字並複製。","invalid":"請確認負載、啟動總功率和耗氫率大於 0，可用電力不小於 0。每天運轉時數須大於 0 且不超過 24，天數須為正整數。","missing":"填妥前四欄即可試算","ready":"已按輸入條件估算","empty":"未提供","report":"供電需求初估"},"en":{"title":"Estimate your power needs","intro":"Enter demand and available supply for the same period. Calculations run on your device.","fields":["Running load","Available site power","Operating hours per day","Operating days","Total load at startup","Measured hydrogen use per net kWh"],"optional":"Optional","units":["kW","kW","h","days","kW","kg/kWh"],"hint":"Enter 0 for an off-grid site. Include all simultaneous loads at startup. Use a hydrogen consumption rate measured at a similar load, based on net electricity delivered.","results":"Supplemental power","labels":["Running shortfall","Startup shortfall","Energy for the full period","Estimated hydrogen use"],"note":"Assumes constant demand and supply each day. Energy excludes startup peaks. Fuel assumes hydrogen generation covers the full running shortfall, excluding starts, shutdowns, reserves and extra storage losses. Verify equipment ratings separately.","copy":"Copy results","inquiry":"Use in inquiry","copied":"Results copied","manual":"Select and copy the text below.","invalid":"Use positive values for load, startup power and fuel rate. Supply can be zero. Enter more than 0 and up to 24 hours per day and a whole number of days above 0.","missing":"Fill in the first four fields to begin","ready":"Estimate based on your inputs","empty":"Not supplied","report":"Preliminary power estimate"},"ja":{"title":"必要な電力を試算","intro":"同じ時間帯の負荷と使用可能な電力から、不足分を見積もります。計算はお使いの端末内で行います。","fields":["連続負荷","現地で使える電力","1日あたりの運転時間","運転日数","始動時の合計電力","正味発電量あたりの水素消費量（実測）"],"optional":"任意","units":["kW","kW","時間","日","kW","kg/kWh"],"hint":"独立電源のみで賄う場合、現地で使える電力は0としてください。始動時は同時に動く機器の合計電力を、水素消費量は同等の負荷で需要端の正味電力量に基づく実測値を入力してください。","results":"補うべき電力","labels":["連続運転時の不足電力","始動時の不足電力","全期間の不足電力量","水素消費量の目安"],"note":"負荷と供給余力が毎日一定と仮定し、始動時のピークは電力量に含めません。水素消費量は連続運転時の不足分をすべて水素で賄う場合の概算です。起動・停止時の消費、予備分、追加の蓄電損失を除きます。機器の適合性は別途確認が必要です。","copy":"結果をコピー","inquiry":"問い合わせに反映","copied":"結果をコピーしました","manual":"下の文章を選択し、コピーしてください。","invalid":"連続負荷、始動時の合計電力、水素消費量は正の数、供給電力は0以上としてください。1日の運転時間は0を超え24以下、日数は1以上の整数で入力してください。","missing":"最初の4項目を入力してください","ready":"入力条件による試算値","empty":"未入力","report":"電力需要の概算"}});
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


;
(()=>{
 const get=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
 const examples=all('button[data-example]');
 document.dispatchEvent(new Event('mode-filter'));
 examples.forEach((btn,i)=>{
   btn.addEventListener('click',()=>examples.forEach(b=>{
      const current=b===btn;
      b.setAttribute('aria-pressed',String(current));
      document.getElementById(b.getAttribute('aria-controls')).hidden=!current;
   }));
   btn.addEventListener('keydown',e=>{
     if(!['ArrowRight','ArrowLeft'].includes(e.key))return;
     e.preventDefault();
     const pick=examples[(i+examples.length+(e.key==='ArrowLeft'?-1:1))%examples.length];
     pick.focus();pick.click();
   });
 });

})();

;(()=>{document.addEventListener('submit',e=>e.preventDefault());

})();
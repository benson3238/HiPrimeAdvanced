(()=>{
'use strict';
const q=(s,r=document)=>r.querySelector(s),all=(s,r=document)=>[...r.querySelectorAll(s)],nav=q('.nav'),menu=q('.hamb'),viewer=q('.viewer');
const reset=()=>{if(!menu||!nav)return;menu.setAttribute('aria-expanded','false');nav.classList.remove('open')};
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
 if(menu&&nav&&t===menu){let open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));return}reset();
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
})({"zh":{"title":"供電需求試算","intro":"輸入同一時段的用電與現場可用電力，先看需要補多少電。資料只在這台裝置上計算。","fields":["持續負載","現場可用電力","每天運轉時數","使用天數","啟動時總功率","實測淨發電耗氫率"],"optional":"選填","units":["kW","kW","小時","天","kW","kg/kWh"],"hint":"離網時可用電力填 0。啟動功率請填當下所有設備合計值。耗氫率須來自相近負載下、以交付端淨電量計算的實測紀錄。","results":"需補充的電力","labels":["持續功率缺口","啟動功率缺口","全期需補電量","預估運轉耗氫量"],"note":"假設每天負載和可用電力固定，電量不含啟動瞬間。耗氫量按持續缺口全由氫能發電估算，未計啟停、備用量或額外儲能損失。機型與供電能力須另行驗證。","copy":"複製試算結果","inquiry":"帶入詢價","copied":"已複製試算結果","manual":"請選取下方文字並複製。","invalid":"請確認負載、啟動總功率和耗氫率大於 0，可用電力不小於 0。每天運轉時數須大於 0 且不超過 24，天數須為正整數。","missing":"填妥前四欄即可試算","ready":"已按輸入條件估算","empty":"未提供","report":"供電需求初估"},"en":{"title":"How much extra power do you need?","intro":"Compare your load with the power available at the site during the same hours.","fields":["Running load","Available site power","Hours per day","Number of days","Total startup load","Hydrogen use per net kWh"],"optional":"Optional","units":["kW","kW","h","days","kW","kg/kWh"],"hint":"Enter 0 if the site has no power. For startup, include everything running at the same time. Use a measured hydrogen consumption rate for a similar load.","results":"Additional power and energy","labels":["Running power gap","Startup power gap","Total energy gap","Estimated hydrogen use"],"note":"This estimate assumes a steady load and supply each day. It excludes startup peaks from energy use. Hydrogen use assumes fuel cells cover the full running power gap. It excludes startup and shutdown fuel, reserves and extra storage losses. Check equipment ratings separately.","copy":"Copy results","inquiry":"Add to inquiry","copied":"Results copied.","manual":"Copy the selected text below.","invalid":"Use positive values for load, startup power and fuel rate. Supply can be zero. Enter more than 0 and up to 24 hours per day and a whole number of days above 0.","missing":"Enter the first four values to see your estimate.","ready":"Estimate based on your entries.","empty":"Not supplied","report":"Preliminary power estimate"},"ja":{"title":"必要な電力を試算する","intro":"同じ時間帯の消費電力と、現場で確保できる電力を入力してください。","fields":["運転時の消費電力","現場で確保できる電力","1日あたりの運転時間","運転日数","起動時の合計消費電力","正味発電量1kWhあたりの水素消費量"],"optional":"任意","units":["kW","kW","時間","日","kW","kg/kWh"],"hint":"現場に電源がない場合は、確保できる電力に「0」を入力してください。起動時は同時に動く機器の電力を合計します。水素消費量は同程度の負荷での実測値をお使いください。","results":"不足する電力と必要な水素量","labels":["運転時の不足電力","起動時の不足電力","期間中の不足電力量","水素消費量の目安"],"note":"毎日の負荷と供給電力が一定と仮定し、起動時のピークを除いて電力量を求めます。水素消費量は運転時の不足分をすべて燃料電池で補う場合の概算です。起動・停止時の消費量、予備分、保管による追加損失は含みません。機器の定格は別途ご確認ください。","copy":"結果をコピー","inquiry":"結果を問い合わせに追加","copied":"試算結果をコピーしました。","manual":"下の文章をコピーしてください。","invalid":"連続負荷、始動時の合計電力、水素消費量は正の数、供給電力は0以上としてください。1日の運転時間は0を超え24以下、日数は1以上の整数で入力してください。","missing":"最初の4項目を入力すると、試算結果が表示されます。","ready":"入力条件に基づく概算です。","empty":"未入力","report":"電力の不足分と水素消費量の試算"}});
;
;(function activateInquiries(){
  document.querySelectorAll('.brief details[data-brief]').forEach(function(d){
    const f=d.querySelector('form'),root=d.closest('.brief');
    const el=name=>f.elements.namedItem(name);
    const state=f.querySelector('.brief-state'),result=f.querySelector('.brief-result');
    const t=JSON.parse(f.dataset.text),prompts=JSON.parse(f.dataset.questions),addr=['benson','worldwidetw.com'].join('@');
    const msg=(s,error=false)=>{state.textContent=s;state.toggleAttribute('data-error',error)};
    const url=new URLSearchParams(location.search),scene=el('scene');
    const setOption=(name,value)=>{
      const field=el(name);
      if(value&&Array.from(field.options).some(x=>x.value===value)){field.value=value;return true}
      return false;
    };
    const rawScene=(url.get('scene')||'').replace(/^scene-/i,'').padStart(2,'0');
    const presetScene=setOption('scene',rawScene);
    const product=(url.get('product')||'').toLowerCase(),purpose=(url.get('purpose')||'').toLowerCase().split(',')[0];
    const presetProduct=setOption('product',({generator:'h2-5000','uav-power':'fc-6000','hc-5000':'charging'})[product]||product);
    const presetPurpose=setOption('purpose',({trial:'pilot',poc:'pilot',maintenance:'supply',service:'supply',purchase:'quote',dealership:'partner'})[purpose]||purpose);
    let active=null;
    const answers=new Map(),questions=Array.from(f.querySelectorAll('[data-question]'));
    function refresh(){
      if(active===scene.value)return;
      if(active!==null)answers.set(active,questions.map((q,k)=>el('answer'+(k+1)).value));
      active=scene.value;
      const qs=prompts[Number(active)]||prompts[0],a=answers.get(active)||[];
      questions.forEach((q,k)=>{q.textContent=qs[k];el('answer'+(k+1)).value=a[k]||''});
    }
    refresh();
    const atInquiry=()=>location.hash==='#inquiry'||location.hash==='#'+root.id&&!!root.id;
    if(atInquiry()||presetScene||presetProduct||presetPurpose)d.open=true;
    window.addEventListener('hashchange',()=>{if(atInquiry())d.open=true});
    d.addEventListener('toggle',()=>{if(d.open)refresh()});
    f.noValidate=true;
    state.id=state.id||'inquiry-feedback';
    for(const field of f.querySelectorAll('[required]'))field.setAttribute('aria-describedby',state.id);
    const reset=()=>{msg('');result.hidden=true;result.value=''};
    scene.addEventListener('change',()=>{refresh();reset()});
    f.addEventListener('input',ev=>{ev.target.removeAttribute('aria-invalid');reset()});
    f.addEventListener('invalid',ev=>{ev.target.setAttribute('aria-invalid','true');msg(t.invalid,true)},true);
    document.addEventListener('estimate-ready',ev=>{
      if(typeof ev.detail!=='string'||!ev.detail.trim())return;
      const value=ev.detail.trim(),field=el('notes');
      if(!field.value.includes(value))field.value=(field.value.trim()?field.value.trim()+'\n\n':'')+value;
      d.open=true;
      reset();msg(t.estimate);
      root.scrollIntoView({block:'start',behavior:'instant'});
    });
    // Only consume transfers in this tab, for the requested route and language.
    if(url.get('source')==='monitor' && presetPurpose && el('purpose').value==='supply'){
      const key='chonex.meter.v1';
      let data;
      try{data=JSON.parse(sessionStorage.getItem(key)||'null');sessionStorage.removeItem(key)}catch{}
      if(data && data.to===location.pathname && typeof data.value==='string' && data.expires>=Date.now()){
        const notes=el('notes');
        if(!notes.value.includes(data.value))notes.value=[notes.value.trim(),data.value].filter(Boolean).join('\n\n');
        msg(t.estimate);
      }else if(!el('notes').value)msg(t.missing,true);
    }
    function prepare(){
      refresh();reset();
      for(const field of f.querySelectorAll('[required]')){
        if(!field.value.trim()||!field.checkValidity()){
          field.setAttribute('aria-invalid','true');
          msg(t.invalid,true);
          field.focus();return null;
        }
      }
      const value=key=>el(key).value.trim(),label=key=>el(key).closest('label').querySelector('span').firstChild.textContent;
      const sep=/^ja\b/i.test(document.documentElement.lang)?'：':' — ';
      const rows=['scene','product','purpose','company','contact','country','email','phone','when','qty'].filter(k=>el(k)&&value(k)).map(k=>{
        const field=el(k);
        return label(k).trim()+sep+(field.selectedOptions?field.selectedOptions[0].textContent:value(k));
      });
      questions.forEach((q,k)=>{const answer=value('answer'+(k+1));if(answer)rows.push('',q.textContent,answer)});
      if(value('notes'))rows.push('',t.notes,value('notes'));
      const subject=[t.subject,value('company'),value('product')!=='other'?el('product').selectedOptions[0].textContent:scene.value?scene.selectedOptions[0].textContent:''].filter(Boolean).join(' | ').replace(/[\r\n]/g,' ');
      return {subject,body:rows.join('\r\n')};
    }
    f.addEventListener('submit',ev=>{
      ev.preventDefault();
      const draft=prepare();if(!draft)return;
      const path='mailto:'+addr+'?subject='+encodeURIComponent(draft.subject)+'&body='+encodeURIComponent(draft.body);
      if(path.length>1950){
        result.value=draft.subject+'\r\n\r\n'+draft.body;
        result.hidden=false;result.focus();result.select();msg(t.long);return;
      }
      msg(t.sent);
      location.href=path;
    });
    f.querySelector('[data-copy]').addEventListener('click',async()=>{
      const draft=prepare();if(!draft)return;
      const body=draft.subject+'\r\n\r\n'+draft.body;
      try{await navigator.clipboard.writeText(body);msg(t.copied)}
      catch{result.value=body;result.hidden=false;result.focus();result.select();msg(t.manual)}
    });
  })
})();
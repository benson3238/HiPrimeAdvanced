(function(){
'use strict';
const one=(sel,root=document)=>root.querySelector(sel),all=(sel,root=document)=>[...root.querySelectorAll(sel)];
const core=one('#cnx-core'),overview=one('#overview'),sections=all('.detail',core),dialog=one('dialog',core),panel=one('.large',core);
const lang=/^ja\b/i.test(document.documentElement.lang)?2:/^en\b/i.test(document.documentElement.lang)?1:0;
const h2Words=JSON.parse(one('#h2-labels').textContent);
const model={onhand:25,threshold:30,rate:0.5,lead:3};
let sim=null;
const word=(k,p={})=>h2Words[k][lang].replace(/\{(\w+)\}/g,(_,v)=>p[v]);
const fmtTime=m=>[m>=2880?['第 '+(1+Math.floor(m/1440))+' 天 ','Day '+(1+Math.floor(m/1440))+' ',(1+Math.floor(m/1440))+'日目 '][lang]:m>=1440?word('after'):'',String(Math.floor(m/60)%24).padStart(2,'0'),':',String(m%60).padStart(2,'0')].join('');
const spanTime=m=>[m>=60?Math.floor(m/60)+' '+word('hours'):'',m%60||!m?m%60+' '+word('minutes'):''].filter(Boolean).join(' ');
const level=()=>Math.round(sim.kg*100)/10;
const left=()=>Math.floor(sim.kg*60/sim.cfg.rate+1e-7);
const weight=()=>Number(sim.kg.toFixed(2))+' kg';
function begin(cfg=model){
 sim={cfg:{...cfg},kg:cfg.onhand/10,tm:480,live:true,task:null,closed:null};
 readMeter();
}
function readMeter(){
 if(sim.live&&!sim.task&&!sim.closed){
   const low=level()<=sim.cfg.threshold;
   const early=left()<=sim.cfg.lead*60+60;
   if(low||early){
     sim.task={start:sim.tm,ack:null,finished:null,reason:low?'reasonLow':'reasonEarly',initial:level(),due:sim.tm+Math.max(0,Math.min(sim.cfg.lead*60,left()-60)),escalation:null}
   }
 }
 const job=sim.task;
 if(job&&job.due<=sim.tm&&job.escalation==null)job.escalation=sim.tm;
}
function act(k){
 if(k==='reset'){begin();mountMeter();return}
 if(k==='tick'&&!sim.closed&&(sim.kg>0||!sim.live||(sim.task&&sim.tm<=sim.task.due))){
  sim.tm+=60;sim.kg=Math.max(0,Math.round((sim.kg-sim.cfg.rate)*100)/100);
 }else if(k==='cut'&&!sim.closed)sim.live=!sim.live;
 else if(k==='accept'&&sim.live&&sim.task&&!sim.task.ack)sim.task.ack=sim.tm;
 else if(k==='replace'&&sim.live&&sim.task?.ack){
   sim.task.finished=sim.tm;sim.closed=sim.task;sim.task=null;sim.kg=10;
 }
 readMeter();paintMeter();
}
function mountMeter(){
 if(!sim)begin();
 const w=word,host=one('#monitor');
 const slider=(key,min,max,step)=>'<label class="h-range"><span>'+w(key)+'<output id="out-'+key+'" for="sim-'+key+'"></output></span><input type="range" min="'+min+'" max="'+max+'" step="'+step+'" id="sim-'+key+'" value="'+sim.cfg[key]+'" data-param="'+key+'" aria-label="'+w(key)+'"></label>';
 const control=(k,cl='')=>'<button class="sim-act '+cl+'" type="button" data-act="'+k+'">'+w(k)+'</button>';
 const datum=k=>'<div><span>'+w(k)+'</span><strong id="val-'+k+'"></strong></div>';
 host.innerHTML='<div class="hd-row"><h2>'+w('title')+'</h2><span>'+w('label')+'</span></div><p class="hd-caption">'+w('sample')+'</p>'+
 '<div class="meter-board"><section class="monitor-left"><div class="meter-head"><b>'+w('name')+'</b><span id="sim-clock"></span></div>'+
 '<div class="meter-data">'+datum('remaining')+datum('duration')+datum('deadline')+'</div>'+
 '<div class="meter-line"><i></i><b></b></div><div class="meter-key"><span id="h-kg"></span><span id="h-mark"></span></div>'+
 '<div class="sim-message" aria-live="polite" aria-atomic="true"><div class="msg-head"><strong>'+w('mobile')+'</strong><span id="sim-state"></span></div><b id="sim-owner"></b><p id="h-body"></p><small id="sim-timeline"></small></div>'+
 '<div class="sim-actions">'+control('accept','main-act')+control('replace','main-act')+control('tick')+control('cut')+'</div></section>'+
 '<section class="meter-options"><div class="opts-head"><h3>'+w('settings')+'</h3>'+control('reset','reset-sim')+'</div>'+
 slider('onhand',0,100,1)+slider('threshold',5,95,1)+slider('rate',0.1,2,0.1)+slider('lead',1,12,1)+'<p class="hint">'+w('restart')+'</p></section></div>'+
 '<details class="meter-conditions"><summary>'+w('model')+'</summary><p>'+w('basis')+'</p><p>'+w('logic')+'</p><h3>'+w('real')+'</h3><p>'+w('realBody')+'</p></details><p class="meter-caution">'+w('caution')+'</p>';
 // A summary contains only simulated readings. It never leaves the browser automatically.
 if(lang && h2Words.report){
   const destination=(lang===2?'/jp':'/en')+'/applications/';
   host.setAttribute('aria-label',w('title'));
   host.insertAdjacentHTML('beforeend','<div class="sim-actions"><button class="sim-act" id="meter-copy" type="button">'+w('copy')+'</button>'+
     '<a class="sim-act main-act" id="meter-send" href="'+destination+'?purpose=supply&amp;source=monitor#inquiry">'+w('send')+' ↗</a></div>'+
     '<p class="meter-caution" id="meter-feedback" role="status" aria-live="polite"></p><textarea id="meter-text" hidden readonly rows="6" style="width:100%" aria-label="'+w('report')+'"></textarea>');
   const get=id=>one('#'+id,host),field=get('meter-text'),feedback=get('meter-feedback');
   const summary=()=>{
     const txt=id=>get(id).textContent.trim();
     const row=(key,id)=>w(key)+(lang===2?'：':' — ')+txt(id);
     return [w('report'),...['onhand','threshold','rate','lead'].map(key=>row(key,'out-'+key)),
       txt('sim-clock')+' · '+txt('sim-state'),sim.live?row('remaining','h-kg'):'',sim.live?row('duration','val-duration'):'',
       txt('val-deadline')==='—'?'':row('deadline','val-deadline')].filter(Boolean).join('\n');
   };
   const manual=value=>{field.hidden=false;field.value=value;field.focus();field.select();feedback.textContent=w('manual')};
   get('meter-copy').onclick=async()=>{
     const value=summary();
     try{await navigator.clipboard.writeText(value);if(value===summary()){feedback.textContent=w('copied');field.hidden=true}}
     catch{if(value===summary())manual(value)}
   };
   get('meter-send').onclick=e=>{
     if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
     const value=summary(),key='chonex.meter.v1';
     try{sessionStorage.setItem(key,JSON.stringify({value,to:destination,expires:Date.now()+60000}))}
     catch{if(field.hidden){e.preventDefault();manual(value)}}
   };
 }
 for(let el of all('[data-param]',host))el.oninput=()=>{begin({...sim.cfg,[el.dataset.param]:+el.value});paintMeter()};
 for(let el of all('[data-act]',host))el.onclick=()=>act(el.dataset.act);
 paintMeter()
}
function paintMeter(){
 const {cfg,tm,live,task:j,closed:c}=sim,w=word,host=one('#monitor');
 const set=(q,t)=>one(q,host).textContent=t,btn=k=>one('[data-act="'+k+'"]',host);
 const field=one('#meter-text',host);
 if(field){field.hidden=true;field.value='';set('#meter-feedback','')}
 const now=fmtTime(tm),due=j&&tm>=j.due,late=j&&tm>j.due;
 const state= !live?'offline':c?'done':!sim.kg?'exhaust':late?'later':due?'due':j?.ack?'accepted':j?(j.reason==='reasonLow'?'ready':'early'):'normal';
 const urgent=due||!sim.kg;
 host.dataset.mode=!live?'offline':urgent?'urgent':j?'warn':'normal';
 set('#sim-clock',w('clock')+' '+now);
 set('#val-remaining',live?level()+'%':'—');
 set('#val-duration',live?spanTime(left()):'—');
 set('#val-deadline',j?fmtTime(j.due):'—');
 set('#h-kg',live?weight()+' / 10 kg':w('blank'));
 set('#h-mark',w('threshold')+' '+cfg.threshold+'%');
 one('.meter-line i',host).style.width=(live?level():0)+'%';
 one('.meter-line b',host).style.left=cfg.threshold+'%';
 for(let key of Object.keys(cfg)){
 const unit=key==='rate'?' kg/h':key==='lead'?' '+w('hours'):'%';
 const txt=cfg[key]+unit;set('#out-'+key,txt);one('#sim-'+key,host).setAttribute('aria-valuetext',txt);
 }
 set('#sim-state',w(state));
 const team=due?'escalated':'type';
 set('#sim-owner',j||!live?w('name')+' · '+w(team):'');
 const lines=[];
 if(!live){lines.push(w('outage'));if(j)lines.push(w('keep'));if(due)lines.push(w('overdue'))}
 else if(c)lines.push(w('closed'));
 else if(!j)lines.push(w('noalert'));
 else{
  lines.push(w(j.reason,{pct:j.initial+'%',limit:cfg.threshold+'%'}));
  if(j.due===j.start&&tm===j.start)lines.push(w('fast'));
  else if(due)lines.push(w('overdue'));
  else lines.push(w('request',{time:fmtTime(j.due)}));
 }
 set('#h-body',lines.join(' '));
 const rec=j||c;
 const history=rec?['start','ack','escalation','finished'].filter(k=>rec[k]!=null).sort((x,y)=>rec[x]-rec[y]).map(k=>w(({start:'when',ack:'ack',escalation:'escalate',finished:'verify'})[k])+' '+fmtTime(rec[k])).join(' · '):'';
 set('#sim-timeline',history);btn('accept').hidden=!j||!!j.ack;btn('replace').hidden=!j?.ack;
 btn('replace').disabled=!live;btn('accept').disabled=!live;
 btn('tick').disabled=!!c||(!sim.kg&&live&&(!j||tm>j.due));btn('cut').disabled=!!c;
 btn('cut').textContent=w(live?'cut':'back')
}
let active=-1;
function showSection(move){
  const fragment=location.hash.slice(1),target=document.getElementById(fragment);
  const section=target?.closest('.detail'),index=sections.indexOf(section);
  const change=index!==active;
  if(dialog.open)dialog.close();
  active=index;
  sections.forEach((s,j)=>s.hidden=(index!==j));
  overview.hidden=index!==-1;
  if(one('#monitor')&&!one('#sim-clock')&&(fragment==='monitor'||section?.contains(one('#monitor'))))mountMeter();
  for(const a of all('.locales a'))a.hash=target&&core.contains(target)?fragment:'';
  if(!move&&!fragment)return;
  if(section&&(target===section||target.classList.contains('legacy-top'))){
   one('.detail-hero h2',section).focus({preventScroll:true});
   window.scrollTo({top:0,behavior:'instant'});
  }else if(target&&core.contains(target)){
   for(let d=target.closest('details');d;d=d.parentElement.closest('details'))d.open=true;
   target.scrollIntoView({behavior:'instant',block:'start'});
   if(target.classList.contains('card'))one('.chapter-go',target).focus({preventScroll:true});
  }else if(change||!fragment||fragment==='top')window.scrollTo({top:0,behavior:'instant'});
}
function showPhoto(button){
  const img=one('img',button),copy=img.cloneNode();
  copy.removeAttribute('aria-describedby');copy.loading='eager';
  const isScene=button.classList.contains('media');
  one('#dialog-title',core).textContent=(isScene?one('h2',button.closest('.card')):one('.eng-figtitle',button.closest('.equipment'))).textContent;
  one('.tools small',dialog).textContent=isScene?one('.caption',button).textContent:one('.eng-sim',button.closest('.equipment')).textContent;
  panel.classList.remove('zoomed');panel.replaceChildren(copy);dialog.showModal();
  panel.scrollTop=panel.scrollLeft=0;one('.tools button',dialog).focus({preventScroll:true})
}
all('.media,.product-pic',core).forEach(b=>b.addEventListener('click',()=>showPhoto(b)));
one('.tools button',dialog).onclick=()=>dialog.close();
panel.onclick=ev=>{if(ev.target.tagName==='IMG'){const r=ev.target.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width,y=(ev.clientY-r.top)/r.height;panel.classList.toggle('zoomed');panel.scrollLeft=x*panel.scrollWidth-panel.clientWidth/2;panel.scrollTop=y*panel.scrollHeight-panel.clientHeight/2}};
dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}});
dialog.addEventListener('close',()=>panel.replaceChildren());
window.addEventListener('hashchange',()=>showSection(true));
core.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash){e.preventDefault();showSection(true)}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!dialog.open&&!document.body.classList.contains('menu-open')&&active>=0&&e.target.closest('#cnx-core'))location.hash='card-'+active});
showSection(false);
})();

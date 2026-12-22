
// 手機與平板選單：複製桌機導覽列的連結，不必在每頁重寫一份
(function () {
  var wrap = document.querySelector('.site-header .wrap');
  var nav = wrap && wrap.querySelector('.nav');
  if (!nav) return;

  var btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'menu-btn';
  btn.setAttribute('aria-expanded', 'false');
  btn.setAttribute('aria-controls', 'm-menu');
  btn.setAttribute('aria-label', '開啟選單');
  btn.innerHTML =
    '<svg class="bars" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>' +
    '<svg class="x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  wrap.appendChild(btn);

  var menu = document.createElement('nav');
  menu.id = 'm-menu';
  menu.className = 'm-menu';
  menu.setAttribute('aria-label', '主選單');
  menu.hidden = true;
  nav.querySelectorAll('a').forEach(function (a) {
    var l = a.cloneNode(true);
    l.className = 'm-link';
    menu.appendChild(l);
  });
  var cta = wrap.querySelector('.btn-primary');
  if (cta) {
    var c = document.createElement('a');
    c.className = 'm-cta';
    c.href = cta.getAttribute('href');
    c.textContent = cta.textContent;
    menu.appendChild(c);
  }
  var note = document.createElement('p');
  note.className = 'm-note';
  note.textContent = '台灣台南・中文／English／日本語服務';
  menu.appendChild(note);
  document.body.appendChild(menu);

  function setOpen(open) {
    menu.hidden = !open;
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? '關閉選單' : '開啟選單');
    document.body.classList.toggle('menu-open', open);
  }
  btn.addEventListener('click', function () { setOpen(menu.hidden); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !menu.hidden) { setOpen(false); btn.focus(); }
  });
  window.matchMedia('(min-width:1081px)').addEventListener('change', function (m) { if (m.matches) setOpen(false); });
})();


document.querySelectorAll('.cx-toggle').forEach(function(group){
 const controls = group.querySelectorAll('button');
 controls.forEach(function(control){
   control.addEventListener('click',function(){
     controls.forEach(function(btn){
       const selected = btn === control;
       btn.setAttribute('aria-pressed',String(selected));
       document.getElementById(btn.getAttribute('aria-controls')).hidden = !selected;
     });
   });
 });
});

;(()=>{const lang=0, one=(s,r=document)=>r.querySelector(s),all=(s,r=document)=>[...r.querySelectorAll(s)],h2Words={"intro": "遠端查看每組氫瓶還能供電多久。當氫量偏低，或補給時間快要不夠時，可依現場設定通知指定人員，並追蹤到換瓶完成。", "label": "模擬資料，未連接設備或發送通知", "title": "氫瓶換瓶試算", "sample": "以 10 kg 可用氫量為例，調整耗氫量與配送時限，推估還能供電多久、何時要換瓶。", "name": "示範站 A　／　02 號瓶組", "clock": "模擬時間", "mobile": "通知預覽", "remaining": "可用氫量", "duration": "預估可供電時間", "deadline": "最晚換瓶時間", "onhand": "起始氫量", "threshold": "低量通知門檻", "lead": "換瓶時限", "rate": "平均耗氫量", "settings": "調整補給條件", "restart": "每次調整都從 08:00 重新試算。換瓶時限含配送與現場作業時間。", "hours": "小時", "minutes": "分鐘", "after": "次日 ", "type": "站點維運人員", "escalated": "值班主管及站點維運人員", "team": "通知對象", "normal": "供應正常", "low": "氫量已達通知門檻", "early": "需提前補給", "due": "已到換瓶期限", "later": "換瓶已逾時", "ready": "等待接單", "done": "換瓶完成", "accepted": "已接單，待換瓶", "offline": "連線中斷", "blank": "待確認", "immediate": "立即確認", "exhaust": "預估可用量已用盡", "reasonLow": "發出要求時，剩餘氫量為 {pct}，通知門檻為 {limit}。", "reasonEarly": "發出要求時，剩餘氫量仍有 {pct}，但按目前用量推算，已需預留配送及換瓶時間。", "request": "請於 {time} 前完成換瓶，並回報更換後的氫量。", "fast": "剩餘時間不足，請立即聯絡現場負責人，確認供氣及備援安排。", "overdue": "尚未收到換瓶完成回報，請值班主管立即確認現場供氣及補給進度。", "noalert": "目前不需通知。可降低起始氫量，或推進示範時間，查看何時需要換瓶。", "outage": "無法取得最新讀值，已暫停餘量與時數估算。請由現場人員核對瓶組狀態及通訊。", "keep": "原換瓶要求仍有效。", "closed": "已確認新瓶組讀值，這筆換瓶要求已結案。", "tick": "推進 1 小時", "accept": "模擬接單", "replace": "模擬換瓶並核對讀值", "cut": "模擬斷線", "back": "恢復連線", "reset": "重設示範", "when": "發出要求", "ack": "接單", "verify": "核對完成", "escalate": "轉知主管", "model": "試算條件", "basis": "本例假設一組氫瓶扣除不可用殘量及預留量後，可用氫量為 10 kg。以剩餘可用氫量除以平均耗氫量估算供電時數。實際負載改變時，估算結果也會改變。", "logic": "本例在剩餘氫量達到或低於門檻，或預估供電時間只剩「換瓶時限加 1 小時」時提醒。從通知時刻起算，最晚換瓶時間會取設定時限與預估可用量耗盡前 1 小時兩者中的較早時間。這 1 小時是示範用的調度緩衝。每次推進 1 小時，試算會逐分鐘檢查通知條件。到期仍未完成換瓶，就在到期時轉知主管。斷線期間只追蹤已發出的要求，恢復連線後再依最新讀值判斷是否需要通知。", "real": "現場如何取得氫量？", "realBody": "可由現場控制器回傳瓶組壓力及溫度，搭配瓶組容積與氫氣物性換算存量，或以充填紀錄和累計耗氫量核對。設定通知前，須確認資料更新頻率、配送時間、換瓶負責人與備援聯絡人。", "caution": "遠端補給提醒僅供調度。現場洩漏偵測、警報和緊急切斷仍須獨立運作。"};
const model={onhand:25,threshold:30,rate:0.5,lead:3};
let sim=null;
const word=(k,p={})=>h2Words[k].replace(/\{(\w+)\}/g,(_,v)=>p[v]);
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
   const low=sim.kg<=sim.cfg.threshold/10;
   const early=left()<=sim.cfg.lead*60+60;
   if(low||early){
     sim.task={start:sim.tm,ack:null,finished:null,reason:low?'reasonLow':'reasonEarly',initial:level(),due:sim.tm+Math.max(0,Math.min(sim.cfg.lead*60,left()-60)),escalation:null}
   }
 }
 const job=sim.task;
 if(job&&job.due<=sim.tm&&job.escalation==null)job.escalation=job.due;
}
function act(k){
 if(k==='reset'){begin();mountMeter();return}
 if(k==='tick'&&!sim.closed&&(sim.kg>0||!sim.live||(sim.task&&sim.tm<=sim.task.due))){
  const supply=Math.round(sim.kg*600),perMinute=Math.round(sim.cfg.rate*10);
  for(let minute=1;minute<=60;minute++){
    sim.tm++;
    sim.kg=Math.max(0,supply-minute*perMinute)/600;
    if(minute<60)readMeter();
  }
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
 host.innerHTML='<div class="hd-row"><h2 id="meter-title">'+w('title')+'</h2><span>'+w('label')+'</span></div><p class="hd-caption">'+w('sample')+'</p>'+
 '<div class="meter-board"><section class="monitor-left"><div class="meter-head"><b>'+w('name')+'</b><span id="sim-clock"></span></div>'+
 '<div class="meter-data">'+datum('remaining')+datum('duration')+datum('deadline')+'</div>'+
 '<div class="meter-line"><i></i><b></b></div><div class="meter-key"><span id="h-kg"></span><span id="h-mark"></span></div>'+
 '<div class="sim-message" aria-live="polite" aria-atomic="true"><div class="msg-head"><strong>'+w('mobile')+'</strong><span id="sim-state"></span></div><b id="sim-owner"></b><p id="h-body"></p><small id="sim-timeline"></small></div>'+
 '<div class="sim-actions">'+control('accept','main-act')+control('replace','main-act')+control('tick')+control('cut')+'</div></section>'+
 '<section class="meter-options"><div class="opts-head"><h3>'+w('settings')+'</h3>'+control('reset','reset-sim')+'</div>'+
 slider('onhand',0,100,1)+slider('threshold',5,95,1)+slider('rate',0.1,2,0.1)+slider('lead',1,12,1)+'<p class="hint">'+w('restart')+'</p></section></div>'+
 '<details class="meter-conditions"><summary>'+w('model')+'</summary><p>'+w('basis')+'</p><p>'+w('logic')+'</p><h3>'+w('real')+'</h3><p>'+w('realBody')+'</p></details><p class="meter-caution">'+w('caution')+'</p>';
 for(let el of all('[data-param]',host))el.oninput=()=>{begin({...sim.cfg,[el.dataset.param]:+el.value});paintMeter()};
 for(let el of all('[data-act]',host))el.onclick=()=>act(el.dataset.act);
 paintMeter()
}
function paintMeter(){
 const {cfg,tm,live,task:j,closed:c}=sim,w=word,host=one('#monitor');
 const set=(q,t)=>one(q,host).textContent=t,btn=k=>one('[data-act="'+k+'"]',host);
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
 const history=rec?['start','escalation','ack','finished'].filter(k=>rec[k]!=null).sort((x,y)=>rec[x]-rec[y]).map(k=>w(({start:'when',ack:'ack',escalation:'escalate',finished:'verify'})[k])+' '+fmtTime(rec[k])).join(' · '):'';
 set('#sim-timeline',history);btn('accept').hidden=!j||!!j.ack;btn('replace').hidden=!j?.ack;
 btn('replace').disabled=!live;btn('accept').disabled=!live;
 btn('tick').disabled=!!c||(!sim.kg&&live&&(!j||tm>j.due));btn('cut').disabled=!!c;
 btn('cut').textContent=w(live?'cut':'back')
}

mountMeter();
const transfer=one('#meter-send'),copy=one('#meter-copy'),feedback=one('#meter-feedback'),field=one('#meter-text');
function summary(){
 const {cfg}=sim;
 const get=id=>one('#'+id).textContent.trim();
 return ['氫瓶換瓶試算（模擬資料，非設備實測）',
 '瓶組可用容量 10 kg，起始氫量 '+cfg.onhand+'%，低量通知門檻 '+cfg.threshold+'%',
 '平均耗氫量 '+cfg.rate+' kg/h，換瓶時限 '+cfg.lead+' 小時',
 get('sim-clock')+'，'+get('sim-state'),
 sim.live?'可用氫量 '+get('h-kg')+'，預估可供電 '+get('val-duration'):'連線中斷，餘量與供電時間待現場核對',
 get('val-deadline')!=='—'?'本次最晚換瓶時間 '+get('val-deadline'):'',
 '希望討論現場耗氫量、配送班次與備援安排。'].filter(Boolean).join('\n');
}
const fallback=txt=>{field.hidden=false;field.value=txt;field.focus();field.select();feedback.textContent='請複製下方文字，貼入詢價內容。'};
copy.addEventListener('click',async()=>{
 const txt=summary();
 try{await navigator.clipboard.writeText(txt);feedback.textContent='已複製模擬條件與結果。';field.hidden=true}catch{fallback(txt)}
});
function clear(){field.hidden=true;feedback.textContent='';field.value=''}
one('#monitor').addEventListener('input',clear);
one('#monitor').addEventListener('click',e=>{if(e.target.closest('button'))clear()});
transfer.addEventListener('click',e=>{
 if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
 const value=summary();
 try{
  const item={value,time:Date.now()};
  if(window.cnRoute&&parent!==window)parent.cnxMeterTransfer=item;
  else sessionStorage.setItem('cnx-meter-transfer',JSON.stringify(item));
 }catch{
  if(!field.hidden)return;
  e.preventDefault();e.stopPropagation();fallback(value);feedback.textContent='瀏覽器不允許自動帶入。請先複製摘要，再按一次「帶入供氫詢價」填寫表單。';
 }
});
function showReference(){
 const anchor=location.hash.slice(1);
 if(['selection','sources','faq'].includes(anchor)){
   const el=document.getElementById(anchor);el.open=true;el.scrollIntoView({block:'start',behavior:'instant'});
 }
}
window.addEventListener('hashchange',showReference);showReference();

})();

;(()=>{document.addEventListener('submit',e=>e.preventDefault());

})();
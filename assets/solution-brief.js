(() => {
'use strict';
const $=(s,r=document)=>r.querySelector(s), all=(s,r=document)=>Array.from(r.querySelectorAll(s));
const shell=()=>$('.book-shell'), get=id=>document.getElementById(id);
const state=new Map();
const label=a=>$('span',a)?.textContent || a.textContent;
const pad=n=>String(n).padStart(2,'0');
// Only traverse a known site entry. A link opened in a new tab has no
// catalogue history, so it uses the same hierarchy as the menus.
const isSiteURL=value=>{
 try{
  const u=new URL(value);
  return u.origin===location.origin && /^\/(?:[a-z0-9-]+\/)*(?:index\.html)?$/i.test(u.pathname);
 }catch{return false}
};
// On browsers without the Navigation API, only an actual same-tab link
// click can establish cross-document back navigation. Never persist a form
// field, query string, fragment or browsing log.
const handoff='chonex:catalog:next';
const oldBrowser=!window.navigation?.currentEntry;
function followedLink(){
 if(!oldBrowser)return false;
 try{
  const path=sessionStorage.getItem(handoff);
  sessionStorage.removeItem(handoff);
  return path===location.pathname && isSiteURL(document.referrer);
 }catch{return false}
}
const linked=followedLink();
function inSiteHistory(){
 const nav=window.navigation;
 if(nav?.currentEntry && nav.currentEntry.index>=0){
  const prior=nav.entries()[nav.currentEntry.index-1];
  return !!prior && isSiteURL(prior.url) && prior.url!==location.href;
 }
 // Older browsers do not expose the previous entry. Carry a per-entry
 // marker for hash navigation, without storing form values or query strings.
 return history.length>1 && (history.state?.cnxView?.back ?? linked);
}
if(!shell()){
 const errorBack=$('[data-error-back]');
 if(errorBack && inSiteHistory()){
  errorBack.hidden=false;
  errorBack.addEventListener('click',()=>history.back());
 }
 return;
}

function saveEntry(data){
 try{
  history.replaceState({...history.state,cnxView:{...history.state?.cnxView,...data}},'');
 }catch{} // Embedded viewers may disallow writing history.
}
let previousLocation=location.href, usingParent=false;
function sectionRoot(s){
 if(s.dataset.part==='inquiry'||s.dataset.part==='details')return '#overview';
 if(s.hasAttribute("data-entry"))return s.dataset.up;
 if(s.dataset.view==='chapter')return $('.book-back',s).getAttribute('href');
 if(s.dataset.group!=='contents')return '#contents';
 return s.dataset.type==='home'?'':s.dataset.parent;
}
function updatePrevious(s){
 if(!history.state?.cnxView){
  const arrived=location.href!==previousLocation && isSiteURL(previousLocation);
  saveEntry({back:!usingParent && (arrived||inSiteHistory())});
 }
 previousLocation=location.href;
 usingParent=false;
 const previous=$('.book-previous',s);
 const language=document.documentElement.lang;
 const title=language.startsWith('zh')?'上一頁':language==='ja'?'戻る':'Back';
 if(previous.textContent!==title)previous.textContent=title;
 previous.hidden=!sectionRoot(s) && !inSiteHistory();
 s.classList.toggle('has-previous',!previous.hidden);
}
function returnOne(){
 const s=shell();
 if(s.dataset.part==='inquiry'||s.dataset.part==='details'){
   // Reuse the overview entry so a second Back cannot reopen the form or the write-up.
   if(history.state?.cnxView?.fromBrief && inSiteHistory())history.back();
   else location.replace('#overview');
   return;
 }
 if(inSiteHistory()){history.back();return}
 const parent=sectionRoot(s);
 if(!parent)return;
 // Do not add the child to the history again on a direct-entry fallback.
 usingParent=true;
 location.replace(parent);
}
function rememberPosition(anchor){
 const s=shell(),menu=$('.book-menu',s),side=$('.book-side',s);
 if(oldBrowser && anchor && anchor.pathname!==location.pathname && isSiteURL(anchor.href)){
  try{sessionStorage.setItem(handoff,anchor.pathname)}catch{}
 }
 const row=anchor?.closest('[data-book-list]');
 saveEntry({spot:{
  view:s.dataset.view,key:s.dataset.activeKey,
  choice:row?all('a',row).indexOf(anchor):-1,
  menu:menu.scrollTop,side:side?.scrollTop||0,content:$('.book-content',s).scrollTop
 }});
}
function restorePosition(s,spot){
 if(!spot||spot.key!==s.dataset.activeKey||spot.view!==s.dataset.view)return;
 requestAnimationFrame(()=>{
  if(spot.key!==s.dataset.activeKey||spot.view!==s.dataset.view)return;
  if(spot.view==='menu'){
   $('.book-menu',s).scrollTop=spot.menu;
   const side=$('.book-side',s);
   if(side)side.scrollTop=spot.side;
  }else{
   $('.book-content',s).scrollTop=spot.content;
   bookSteps();
  }
 });
}
let flash=0;
function cover(src) {
 const img=$('.book-image img');
 if(!img||!src||src===img.getAttribute('src'))return;
 const id=++flash, temp=new Image();
 temp.onload=()=>{if(flash===id){img.src=src;img.classList.remove('swap');void img.offsetWidth;img.classList.add('swap')}};
 temp.src=src;
}
function showGroup(group, chosen) {
 const s=shell(),menu=$('.book-menu',s),title=$('.book-heading h1,.book-heading .tri-original',s);
 const current=group.dataset.bookList,home=current==='contents';
 const opts=all('a',group),total=opts.length;
 for(const row of all('.book-rows',s))row.hidden=row!==group;
 // Keep seven choices together at any viewport size. Split longer lists
 // evenly so neither rotation nor returning from a topic strands one item.
 const pages=Math.max(1,Math.ceil(total/7));
 let n=state.get(s.dataset.type+current)||0;
 if(chosen>=0&&chosen<total)n=Math.floor(chosen*pages/total);
 if(n>=pages)n=0;
 function draw(){
   const start=Math.ceil(n*total/pages),end=Math.ceil((n+1)*total/pages);
   opts.forEach((el,i)=>el.hidden=i<start||i>=end);
   state.set(s.dataset.type+current,n);
   const paging=$('.book-pager',s);
   paging.hidden=pages===1;
   $('span',paging).textContent=pages===1?'':pad(start+1)+' – '+pad(end)+' / '+pad(total);
   $('[data-prev]',paging).disabled=n===0;
   $('[data-next]',paging).disabled=n+1>=pages;
   $('[data-prev]',paging).onclick=()=>{if(n>0){n--;draw()}};
   $('[data-next]',paging).onclick=()=>{if(n+1<pages){n++;draw()}};
   menu.style.setProperty('--count',end-start);
   menu.dataset.rows=end-start;
   s.dataset.more=pages>1?'yes':'no';
 }
 s.dataset.group=current;
 title.textContent=home?s.dataset.heading:group.dataset.title;
 $('.book-heading p',s).hidden=!home;
 const back=$('.book-back',s);
 back.href='#contents';back.textContent='←　'+back.dataset.caption;
 s.dataset.view='menu';
 draw();cover(group.dataset.cover||menu.dataset.cover);
}
// The whole write-up on one scrolling page, opened by the button on the
// overview or by any fragment that points inside it, such as #faq.
const inWriteUp=id=>id==='details'||!!(id&&get(id)?.closest('[data-brief-omitted]'));
const besidePrevious=()=>previousLocation!==location.href &&
 new URL(previousLocation).pathname===location.pathname && !history.state?.cnxView;
function openWriteUp(id){
 const s=shell(),content=$('.book-content',s),target=id==='details'?null:get(id);
 const spot=history.state?.cnxView?.spot,arrived=s.dataset.part!=='details';
 s.classList.remove('nav-open');$('.book-drawer',s).setAttribute('aria-expanded','false');
 s.dataset.activeKey=id;s.dataset.view='chapter';s.dataset.part='details';
 window.chonexPart='details';
 for(const el of all('[data-book-path],[data-book-on]',s)){el.removeAttribute('data-book-path');el.removeAttribute('data-book-on')}
 for(const el of all('.toc,[data-brief-omitted]',content)){
  el.setAttribute('data-book-on','');
  for(let parent=el.parentElement;parent&&parent!==content;parent=parent.parentElement)parent.setAttribute('data-book-path','');
 }
 for(const note of all('[data-brief-omitted] details[data-read-now]',s))note.open=true;
 const next=$('.book-next',s);
 next.setAttribute('href','#inquiry');$('span',next).textContent=$('.solution-ask',s).textContent.trim();
 $('.book-counter',s).textContent='';$('.book-breadcrumb span',s).textContent='';
 const steps=$('.book-steps',s);
 if(steps){steps.hidden=true;$('.book-breadcrumb',s).classList.remove('has-steps')}
 const fromBrief=besidePrevious();
 updatePrevious(s);
 if(fromBrief)saveEntry({fromBrief:true});
 triDisplay(s,{id:'details'});
 if(arrived){content.scrollTop=0;content.scrollLeft=0}
 const settle=()=>{
  if(s.dataset.part!=='details')return;
  if(target)content.scrollTop+=target.getBoundingClientRect().top-content.getBoundingClientRect().top-writeUpOffset(s);
  markWriteUp();bookSteps();
 };
 requestAnimationFrame(settle);
 restorePosition(s,spot);
 document.documentElement.scrollTop=0;document.body.scrollTop=0;s.scrollTop=0;
}
// On phones the section links stay above the text as one sliding row.
function writeUpOffset(s){
 const toc=$('.toc',s),content=$('.book-content',s);
 return toc&&toc.offsetWidth>content.clientWidth*.6?toc.offsetHeight-1:0;
}
function markWriteUp(){
 const s=shell(),toc=$('.toc',s);
 if(s.dataset.part!=='details'||!toc)return;
 const content=$('.book-content',s),edge=content.getBoundingClientRect().top+writeUpOffset(s)+40;
 const links=all('a[href^="#"]',toc).map(a=>[a,get(a.hash.slice(1))]).filter(([,el])=>el);
 let now=links[0]?.[0];
 for(const [a,el] of links)if(el.getBoundingClientRect().top<=edge)now=a;
 if(content.scrollTop>=content.scrollHeight-content.clientHeight-2)now=links.at(-1)?.[0];
 for(const [a] of links){
  const on=a===now;
  if(on===a.classList.contains('now'))continue;
  a.classList.toggle('now',on);
  if(on){a.setAttribute('aria-current','true');toc.scrollLeft=a.offsetLeft-toc.offsetLeft-16}else a.removeAttribute('aria-current');
 }
}
function open(id,replace=false){
 const s=shell();
 if(!s)return;
 // The overview is the public landing view. The inquiry form and the full
 // write-up open from it, or from a fragment on another page.
 const directQuote=!id&&/(?:purpose|product|scene|source)=/.test(location.search);
 if(id!=='inquiry'&&!directQuote&&inWriteUp(id)){openWriteUp(id);return}
 id=(id==='inquiry'||directQuote)?'inquiry':'overview';
 let target=get(id),content=$('.book-content',s),kind=s.dataset.type;
 if(replace&&id&&id!==location.hash.slice(1))history.replaceState(history.state,'','#'+id);
 if(!id && /(?:purpose|product|scene|source)=/.test(location.search) && ['contact','solution','applications'].includes(kind)){id='inquiry';target=get(id)}
 if(id==='top'||id==='main'||id==='book')id='contents';
 if(target?.closest('[data-book-group]') && id.startsWith('scene-'))id=target.closest('[data-book-group]').dataset.bookGroup;
 if(s.dataset.type==='applications'&&(/^sector-[A-F]$/.test(id)||id==='tools')){
   const oldGroup=id;
   id='contents';
   target=get(id);
   if(oldGroup!=='tools')requestAnimationFrame(()=>get('topic-'+oldGroup)?.scrollIntoView({block:'nearest'}));
 }
 if(s.dataset.entry && (!id||id==='contents'||(!target&&!['inquiry','monitor'].includes(id)))){id=s.dataset.entry;target=get(id)}
 const group=all('.book-rows',s).find(el=>el.dataset.bookList===id);
 let part=target?.closest('[data-book-part]');
 if(!part && target && content.contains(target)) part=$('[data-book-part]',target);
 if(!part && id==='inquiry')part=$('[data-book-part="inquiry"]',s);
 if(!part && id==='overview'&&kind==='technology')id='contents';
 const first=$('.book-rows',s);
 const last=s.dataset.activeKey;
 const spot=history.state?.cnxView?.spot;
 const home=id==='contents'||!id||(!part&&!group);
 s.classList.remove('nav-open');$('.book-drawer',s).setAttribute('aria-expanded','false');
 s.dataset.activeKey=id;
 for(const el of all('[data-book-path],[data-book-on]',s)){el.removeAttribute('data-book-path');el.removeAttribute('data-book-on')}
 if(home||group){
   const row=group||first,oldChoice=all('a',row).findIndex(a=>a.getAttribute('href')==='#'+last);
   window.chonexPart='';
   const savedChoice=spot?.key===id && spot?.choice>=0 ? spot.choice : oldChoice;
   showGroup(row,savedChoice);
 }else{
   window.chonexPart=part.id;
   s.dataset.view='chapter';s.dataset.part=part.id;
   function reveal(el){
     el.setAttribute('data-book-on','');
     for(let parent=el.parentElement;parent&&parent!==content;parent=parent.parentElement){
       parent.setAttribute('data-book-path','');
     }
   }
   reveal(part);
   for(const extra of all('[data-book-extra]',s))if(extra.dataset.bookExtra===part.id)reveal(extra);
   const link=all('.book-rows a',s).find(a=>a.getAttribute('href')==='#'+id || a.getAttribute('href')==='#'+part.id);
   const row=link?link.parentElement:first;
   const entries=all('a',row);
   let idx=entries.indexOf(link);
   const next=$('.book-next',s),back=$('.book-back',s);
   back.href='#'+row.dataset.bookList; back.textContent='←　'+back.dataset.caption;
   $('.book-counter',s).textContent=idx>=0?pad(idx+1)+' / '+pad(entries.length):'';
   let to=entries[idx+1];
   if(!to&&id!=='inquiry'&&part.id!=='inquiry'){
     next.setAttribute('href',s.dataset.quote);$('span',next).textContent=next.dataset.end;
   }else{
     if(!to)to=entries[0];
     next.setAttribute('href',to.getAttribute('href'));$('span',next).textContent=label(to);
   }
   const badge=$('.book-breadcrumb span',s);
   badge.textContent=idx>=0?pad(idx+1)+' / '+pad(entries.length):'';
   if(part.matches('details'))part.open=true;
   // A menu selection opens its reading material, even on a return visit.
   // Leave optional form fields and calculator controls to the visitor.
   for(const note of all('details[data-read-now]',part))note.open=true;
   if(part.id==='inquiry' || id==='inquiry'){
    const panel=$('details[data-brief]',part);
    if(panel)panel.open=true;
   }
   content.scrollTop=0;content.scrollLeft=0;
   if(target && part!==target && id!=='monitor' && part.contains(target)){
     if(target.matches('details'))target.open=true;
     requestAnimationFrame(()=>{if(content.contains(target))content.scrollTop+=target.getBoundingClientRect().top-content.getBoundingClientRect().top-12});
   }
 }
 const fromBrief=s.dataset.part==='inquiry' && previousLocation!==location.href &&
   new URL(previousLocation).pathname===location.pathname &&
   new URL(previousLocation).hash!=='#inquiry' && !history.state?.cnxView;
 updatePrevious(s);
 if(fromBrief)saveEntry({fromBrief:true});
 triDisplay(s,part);
 restorePosition(s,spot);
 document.documentElement.scrollTop=0;document.body.scrollTop=0;
 requestAnimationFrame(bookSteps);
 s.scrollTop=0;
}
// Give long tables, forms and illustrations their own local page controls.
// Native scrolling stays available at large font sizes and for focus changes.
let lastFrame=0;
function bookSteps(){
 const s=shell(),b=$('.book-breadcrumb',s),c=$('.book-content',s);
 if(!c||s.dataset.view!=='chapter'||s.dataset.part==='overview'||s.dataset.part==='details')return;
 let group=$('.book-steps',b);
 const zh=document.documentElement.lang.startsWith('zh'),jp=document.documentElement.lang==='ja';
 if(!group){
   group=document.createElement('div');group.className='book-steps';
   group.innerHTML='<button type="button">↑</button><i></i><button type="button">↓</button>';
   b.appendChild(group);
   const [up,down]=all('button',group);
   up.setAttribute('aria-label',zh?'本節上一段':jp?'前の段落':'Previous part');
   down.setAttribute('aria-label',zh?'本節下一段':jp?'次の段落':'Next part');
   c.addEventListener('scroll',()=>{cancelAnimationFrame(lastFrame);lastFrame=requestAnimationFrame(bookSteps)},{passive:true});
   const move=dir=>{const dest=c.scrollTop+(c.clientHeight-36)*dir;c.scrollTo({top:dest,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'})};
   up.onclick=()=>move(-1);down.onclick=()=>move(1);
 }
 const gap=c.scrollHeight-c.clientHeight;
 const more=gap>5&&c.clientHeight>95;
 group.hidden=!more;
 b.classList.toggle('has-steps',more);
 if(!more)return;
 const [up,down]=all('button',group);
 const n=Math.max(2,Math.ceil(gap/(c.clientHeight-36))+1),at=Math.round(c.scrollTop/gap*(n-1))+1;
 up.disabled=c.scrollTop<2;down.disabled=c.scrollTop>=gap-2;
 $('i',group).textContent=(zh?'本節 ':jp?'本文 ':'Part ')+at+' / '+n;
}
$('.book-content').addEventListener('scroll',()=>{if(shell().dataset.part==='details')requestAnimationFrame(markWriteUp)},{passive:true});
document.addEventListener('toggle',()=>requestAnimationFrame(bookSteps),true);
document.addEventListener('input',()=>requestAnimationFrame(bookSteps));
document.addEventListener('load',e=>{if(e.target.matches?.('img'))requestAnimationFrame(bookSteps)},true);
window.addEventListener('resize',()=>requestAnimationFrame(bookSteps));
function hash(){try{return decodeURIComponent(location.hash.slice(1))}catch{return ''}}
window.chonexOpen=open;
function transfer(){
 const form=get('inquiry');
 if(!form||shell()?.dataset.part==='inquiry')return;
 if(hash()!=='inquiry'){
  rememberPosition();history.pushState(null,'','#inquiry');
 }
 open('inquiry');
}
document.addEventListener('estimate-ready',()=>queueMicrotask(transfer));
document.addEventListener('click',event=>{
 if(event.target.closest('[data-take]')&&!document.querySelector('#plan .calc [aria-invalid="true"],#plan .calc input:invalid'))queueMicrotask(transfer);
});
function triDisplay(s,part){
 const back=$('.book-back',s);
 back.setAttribute('href','#overview');
 back.textContent='←　'+s.dataset.returnBrief;
 const headline=$('.book-breadcrumb b',s);
 headline.textContent=s.dataset.heading;
 if(part?.id==='inquiry') {
   const title=$('h2',part);
   if(title){title.setAttribute('tabindex','-1');title.focus({preventScroll:true})}
 } else if(part?.id==='details') {
   if(document.activeElement?.closest('#overview,#inquiry'))$('.book-content',s).focus({preventScroll:true});
 } else if (document.activeElement?.closest('#inquiry,.book-foot')) {
   $('#headline',s).focus({preventScroll:true});
 }
}
function sync(){open(hash())}
document.documentElement.classList.add('book-ready');
sync();
window.addEventListener('hashchange',sync);
window.addEventListener('pageshow',sync);
let resizer;
window.addEventListener('resize',()=>{clearTimeout(resizer);resizer=setTimeout(()=>{if(shell().dataset.view==='menu')sync()},120)});
for(const type of ['mouseover','focusin','mouseout','focusout'])document.addEventListener(type,e=>{
 const a=e.target.closest('.book-rows a');
 if(!a || a.contains(e.relatedTarget))return;
 if(e.type==='mouseout'||e.type==='focusout'){
  if(!e.relatedTarget?.closest?.('.book-rows a'))cover(a.parentElement.dataset.cover||$('.book-menu').dataset.cover);
 }else if(matchMedia('(hover:hover)').matches||e.type==='focusin') cover(a.dataset.img);
});
document.addEventListener('click',e=>{
 const a=e.target.closest('a'),s=shell();
 if(e.target.closest('.book-drawer')){
  const b=$('.book-drawer',s);b.setAttribute('aria-expanded',String(s.classList.toggle('nav-open')));return
 }
 if(e.target.closest('.book-previous') ||
  (['inquiry','details'].includes(s.dataset.part) && e.target.closest('.book-back') && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey)){
  e.preventDefault();returnOne();return;
 }
 if(!a)return;
 if(a.origin===location.origin && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey && a.target!=='_blank' && a.href!==location.href)rememberPosition(a);
 if(a.closest('.book-nav'))s.classList.remove('nav-open');
 // Moving between sections reuses one history entry, so Back returns to the overview.
 if(a.closest('.toc')&&a.getAttribute('href').startsWith('#')&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey){
  e.preventDefault();
  saveEntry({spot:null});history.replaceState(history.state,'',a.hash);previousLocation=location.href;
  openWriteUp(a.hash.slice(1));return;
 }
 if(a.closest('.book-top')&&a.matches('[hreflang]')&&s.dataset.type!=='manufacturing'&&s.dataset.view==='chapter' && a.pathname!==location.pathname){
   if(['contact','applications','solution'].includes(s.dataset.type)&&window.chonexPart==='inquiry')a.hash='inquiry';
   else if(s.dataset.type==='solution')a.hash=window.chonexPart==='details'?'details':'';
 }
 if(a.getAttribute('href')?.startsWith('#')&&!a.hasAttribute('data-lang')){
   let dest=a.hash.slice(1);
   if(!dest)return;
   if(dest===hash())open(dest);
   if(a.closest('.book-shell')&&!a.closest('.book-content')&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey){
    e.preventDefault();if(hash()!==dest)location.hash=dest;
    else open(dest);
   }
 }
},true);
document.addEventListener('keydown',e=>{
 if(e.key==='Escape' && shell().classList.contains('nav-open')){
  shell().classList.remove('nav-open');$('.book-drawer').setAttribute('aria-expanded','false');return;
 }
 if(e.defaultPrevented||e.altKey||e.ctrlKey||e.metaKey||e.target.closest('input,button,textarea,select,summary,[contenteditable]')||$('dialog[open]'))return;
 const s=shell();

 if(s.dataset.view==='chapter'&&e.key==='ArrowLeft'){e.preventDefault();returnOne()}
});
let gesture=null;
document.addEventListener('touchstart',e=>{
 if(e.touches.length!==1||e.target.closest('input,button,textarea,select,a,dialog,table,.matrix,.calc,details,.schedule,.toc'))return;
 gesture=[e.touches[0].clientX,e.touches[0].clientY];
},{passive:true});
document.addEventListener('touchend',e=>{
 if(!gesture)return;
 const [x,y]=gesture;gesture=null;
 const dx=e.changedTouches[0].clientX-x, dy=e.changedTouches[0].clientY-y;
 if(Math.abs(dx)<85||Math.abs(dx)<Math.abs(dy)*2||$('dialog[open]'))return;
 if(shell().dataset.view==='chapter'){if(dx>0)returnOne()}
 else if(!$('.book-pager').hidden)$(dx>0?'[data-prev]':'[data-next]',$('.book-pager')).click();
},{passive:true});
})();

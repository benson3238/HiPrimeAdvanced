(function(){
  'use strict';
  const pick=document.querySelector('.eng-picker select'),toc=document.querySelector('.eng-toc');
  const tabs=[...document.querySelectorAll('.eng-tabs a')];
  const parts=[...document.querySelectorAll('.eng-part,#engineering-deliverables,#faq,#sources,#consult')];
  const known=pick?Array.from(pick.options,x=>x.value):[];
  function point(){
    const limit=toc.getBoundingClientRect().bottom+80;
    let id='overview';
    for(const node of parts){if(node.getBoundingClientRect().top<=limit)id=node.id}
    if(!pick.matches(':focus'))pick.value=id;
    for(const a of tabs){
      if(a.hash==='#'+id)a.setAttribute('aria-current','location');
      else a.removeAttribute('aria-current');
    }
  }
  let waiting=false;
  function sync(){
    if(waiting)return;
    waiting=true;
    requestAnimationFrame(function(){waiting=false;point()});
  }
  if(pick&&toc){
    pick.addEventListener('change',function(){
      if(known.includes(pick.value)){
        const id=pick.value;
        pick.blur();
        if(location.hash==='#'+id)document.getElementById(id).scrollIntoView();
        else location.hash=id;
      }
    });
    window.addEventListener('scroll',sync,{passive:true});
    window.addEventListener('resize',sync,{passive:true});
    window.addEventListener('load',point);
    point();
  }
  function languageLinks(){
    const hash=location.hash;
    const target=hash&&document.getElementById(hash.slice(1));
    for(const a of document.querySelectorAll('.site-header .locales a')){
      a.hash=target&&(known.includes(target.id)||target.classList.contains('eng-alias')||target.classList.contains('sys-section'))?hash:'';
    }
  }
  languageLinks();
  window.addEventListener('hashchange',languageLinks);
  const dlg=document.querySelector('.eng-dialog');
  if(!dlg||!dlg.showModal)return;
  const canvas=dlg.querySelector('.eng-canvas'),zoom=dlg.querySelector('input'),close=dlg.querySelector('button');
  let caller=null;
  function scale(){
    const el=canvas.querySelector('svg,img');
    if(!el)return;
    const vb=el.tagName==="IMG"?{width:+el.getAttribute("width"),height:+el.getAttribute("height")}:el.viewBox.baseVal;
    const fit=Math.min(canvas.clientWidth,(parseFloat(getComputedStyle(canvas).maxHeight)||innerHeight)*vb.width/vb.height,(window.innerHeight*.94-dlg.querySelector('.eng-tools').offsetHeight-(dlg.querySelector('.eng-caption')?.offsetHeight||0)-25)*vb.width/vb.height);
    el.style.width=Math.max(150,fit)*Number(zoom.value)/100+'px';
  }
  document.body.classList.add('eng-enhanced');
  for(const photo of document.querySelectorAll('figure.equipment img')){photo.addEventListener('click',()=>photo.closest('figure').querySelector('.eng-enlarge').click())}
  document.querySelectorAll('.eng-enlarge').forEach(button=>{
    button.addEventListener('click',()=>{
      const fig=button.closest('figure');
      const visible=[...fig.querySelectorAll('.eng-board svg')].find(s=>s.getBoundingClientRect().width>0);
      const drawing=visible||fig.querySelector(".eng-board img, .eng-board svg");if(!drawing)return;
      caller=button;
      dlg.querySelector('strong').textContent=fig.dataset.name;
      dlg.toggleAttribute('data-detail',fig.classList.contains('equipment'));
      const svg=drawing.cloneNode(true);if(svg.tagName==='IMG'){svg.loading='eager';svg.removeAttribute('srcset');svg.removeAttribute('sizes');}
      for(const node of [svg,...svg.querySelectorAll('*')]){
        for(const attr of ['id','href','fill','stroke','marker-end','marker-start','clip-path','mask','filter','aria-labelledby']){
          const s=node.getAttribute(attr);
          if(!s)continue;
          if(attr==='id'||attr==='aria-labelledby')node.setAttribute(attr,'zoom-'+s);
          else if(s.includes('url(#')||attr==='href')node.setAttribute(attr,s.replace('#','#zoom-'));
        }
      }
      zoom.value=100;
      canvas.replaceChildren(svg);dlg.showModal();dlg.dispatchEvent(new CustomEvent('eng-open',{detail:fig}));scale();
      if(fig.classList.contains("sys-figure")&&innerWidth<780){zoom.value=220;scale()}canvas.scrollTop=canvas.scrollLeft=0;
      close.focus();
    });
  });
  zoom.addEventListener('input',scale);
  close.addEventListener('click',()=>dlg.close());
  dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
  dlg.addEventListener('close',()=>{canvas.replaceChildren();if(caller)caller.focus({preventScroll:true})});
  window.addEventListener('resize',()=>{if(dlg.open)scale()});
})();

(function(){
'use strict';
const dialog=document.querySelector('.eng-dialog'), caption=dialog.querySelector('.eng-caption');
const select=(root,key,panel,record)=>{
  for(const node of root.querySelectorAll('g[data-unit]'))node.setAttribute('aria-pressed',String(node.dataset.unit===key));
  const name=document.createElement('strong'),body=document.createElement('p');
  name.textContent=record.querySelector('summary').textContent;
  body.textContent=record.querySelector('p').textContent;
  panel.replaceChildren(name,body);
};
function wire(fig,root,panel){
 const items=new Map([...fig.querySelectorAll('.sys-card')].map(node=>[node.dataset.key,node]));
 const gs=[...root.querySelectorAll('g[data-unit]')];
 if(!gs.length)return;
 function activate(node){
  const k=node.dataset.unit;
  select(root,k,panel,items.get(k));
  if(root!==fig)select(fig,k,fig.querySelector('.unit-current'),items.get(k));
 }
 for(const g of gs){
   const name=items.get(g.dataset.unit).querySelector('summary').textContent;
   g.closest('svg').setAttribute('role','group');
   g.setAttribute('tabindex','0');
   g.setAttribute('role','button');
   g.setAttribute('aria-label',name);
   g.addEventListener('click',()=>activate(g));
   g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();activate(g)}});
 }
 const initial=gs.find(g=>g.getAttribute('aria-pressed')==='true')||gs.find(g=>g.dataset.unit===items.keys().next().value)||gs[0];activate(initial);
}
for(const fig of document.querySelectorAll('figure.has-units')){
 wire(fig,fig,fig.querySelector('.unit-current'));
 fig.classList.add('unit-ready');
}
dialog.addEventListener('eng-open',e=>{
 const fig=e.detail;
 caption.hidden=!fig.classList.contains('has-units');
 if(!caption.hidden)wire(fig,dialog.querySelector('.eng-canvas'),caption);
});
dialog.addEventListener('close',()=>{caption.hidden=true;caption.replaceChildren()});
})();

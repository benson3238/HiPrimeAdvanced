(function(){
  'use strict';
  const pick=document.querySelector('.eng-picker select'),toc=document.querySelector('.eng-toc');
  const tabs=[...document.querySelectorAll('.eng-tabs a')];
  const parts=[...document.querySelectorAll('.eng-part,#faq,#sources,#consult')];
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
      a.hash=target&&(known.includes(target.id)||target.classList.contains('eng-alias'))?hash:'';
    }
  }
  languageLinks();
  window.addEventListener('hashchange',languageLinks);
  const dlg=document.querySelector('.eng-dialog');
  if(!dlg||!dlg.showModal)return;
  const canvas=dlg.querySelector('.eng-canvas'),zoom=dlg.querySelector('input'),close=dlg.querySelector('button');
  let caller=null;
  function scale(){
    const el=canvas.querySelector('svg');
    if(!el)return;
    const vb=el.viewBox.baseVal;
    const fit=Math.min(canvas.clientWidth,(window.innerHeight*.94-dlg.querySelector('.eng-tools').offsetHeight-25)*vb.width/vb.height);
    el.style.width=Math.max(150,fit)*Number(zoom.value)/100+'px';
  }
  document.body.classList.add('eng-enhanced');
  document.querySelectorAll('.eng-enlarge').forEach(button=>{
    button.addEventListener('click',()=>{
      const fig=button.closest('figure');
      const visible=[...fig.querySelectorAll('.eng-board svg')].find(s=>s.getBoundingClientRect().width>0);
      if(!visible)return;
      caller=button;
      dlg.querySelector('strong').textContent=fig.dataset.name;
      dlg.toggleAttribute('data-detail',fig.classList.contains('equipment'));
      const svg=visible.cloneNode(true);
      for(const node of [svg,...svg.querySelectorAll('*')]){
        for(const attr of ['id','href','fill','stroke','marker-end','marker-start','clip-path','mask','filter','aria-labelledby']){
          const s=node.getAttribute(attr);
          if(!s)continue;
          if(attr==='id'||attr==='aria-labelledby')node.setAttribute(attr,'zoom-'+s);
          else if(s.includes('url(#')||attr==='href')node.setAttribute(attr,s.replace('#','#zoom-'));
        }
      }
      zoom.value=100;
      canvas.replaceChildren(svg);dlg.showModal();scale();
      canvas.scrollTop=canvas.scrollLeft=0;
      close.focus();
    });
  });
  zoom.addEventListener('input',scale);
  close.addEventListener('click',()=>dlg.close());
  dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
  dlg.addEventListener('close',()=>{canvas.replaceChildren();if(caller)caller.focus({preventScroll:true})});
  window.addEventListener('resize',()=>{if(dlg.open)scale()});
})();

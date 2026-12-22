// Transfer the visible RFQ between matching language pages in this tab only.
// No URL payload, persistent profile, third party requests, or auto-submission.
(() => {
  'use strict';
  const key = 'chonex.rfq.handoff.1';
  const form = document.querySelector('form#inquiry,#inquiry form');
  if (!form) return;
  const route = p => p.replace(/^\/(?:en|jp)\//, '/');
  const contact = route(location.pathname) === '/contact/';
  const chinese = contact && !!form.querySelector('[name="message"]');
  const field = k => form.elements.namedItem(k);
  const change = el => el.dispatchEvent(new Event('change', {bubbles:true}));
  const fields = ['scene','purpose','product','notes','contact','email','company','country',
    'answer1','answer2','answer3','oemScope','oemProduct','oemQty','oemStage',
    'oemSupplied','oemTesting','oemDestination','oemNda','when','qty','phone'];
  const ref = k => field(chinese ? ({contact:'name',notes:'message'}[k] || k) : k);
  const choices = () => Array.from(form.querySelectorAll('input[name=purpose]'));
  const labels = {
    zh:['電話','需求時間','數量','洽談項目','應用情境'],
    en:['Phone','Timing','Quantity','Additional requests','Application'],
    ja:['電話番号','希望時期','数量','その他のご要望','用途']
  };
  let extra = {}, suffix = '', retained = [], firstPurpose;
  let dirty = false;
  function capture() {
    const values = {...extra};
    for (const k of fields) {
      const el = ref(k);
      if (!el || k === 'purpose') continue;
      if (el.matches(':disabled')) { delete values[k]; continue; }
      values[k] = el.value;
    }
    if (suffix && values.notes.endsWith(suffix)) values.notes = values.notes.slice(0,-suffix.length);
    const purposes = chinese
      ? choices().filter(c=>c.checked).map(c=>c.value)
      : [field('purpose').value];
    if (purposes.join() === firstPurpose) purposes.push(...retained);
    values.purpose = Array.from(new Set(purposes));
    if (field('scene')) {
      values.sceneLabel = field('scene').selectedOptions[0]?.textContent.trim();
      values.questions = Array.from(form.querySelectorAll('[data-question]'), n=>n.textContent.trim());
    }
    return values;
  }
  function hydrate(values) {
    const lang = document.documentElement.lang.split('-')[0];
    const names = labels[lang] || labels.en;
    const lines = [];
    const add = (name,value) => { if (value) lines.push(name + ' — ' + value); };
    const assign = (k,v) => {
      const el = ref(k);
      if (!el || typeof v !== 'string') return;
      if (el.options && !Array.from(el.options).some(o=>o.value===v)) return;
      el.value = v;
      if (k==='scene' || k==='purpose') change(el);
    };
    assign('scene',values.scene);
    let wanted = values.purpose;
    if (chinese) {
      const available = choices().map(c=>c.value);
      retained = wanted.filter(k=>!available.includes(k));
      if (retained.length && !wanted.some(k=>available.includes(k))) wanted = ['other'];
      for (const c of choices()) c.checked = wanted.includes(c.value);
      change(choices().find(c=>c.value==='oem'));
      firstPurpose = choices().filter(c=>c.checked).map(c=>c.value).join();
    } else {
      const primary = wanted.includes('oem') ? 'oem' : wanted[0];
      assign('purpose',primary);
      firstPurpose = field('purpose').value;
      retained = wanted.filter(k=>k!==firstPurpose);
    }
    for (const k of fields) {
      if (['notes','scene','purpose'].includes(k)) continue;
      assign(k,values[k]);
      if (!ref(k) && values[k]) extra[k] = values[k];
    }
    // Fields unique to a locale must also be visible in the outgoing draft.
    if (contact) {
      if (chinese) {
        extra.scene = values.scene;
        extra.sceneLabel = values.sceneLabel;
        extra.questions = values.questions;
        if (values.scene) add(names[4],values.sceneLabel);
        for (const n of [1,2,3]) add(values.questions?.[n-1] || String(n), values['answer'+n]);
      } else {
        ['phone','when','qty'].forEach((k,i)=>{if(!ref(k))add(names[i],values[k])});
      }
      if (retained.length) add(names[3],retained.map(k=>chinese && k==='supply'?'供氫與維護':Array.from(field('purpose').options || []).find(o=>o.value===k)?.textContent || k).join(' / '));
    }
    suffix = lines.length ? (values.notes ? '\n\n' : '') + lines.join('\n') : '';
    assign('notes',(values.notes || '') + suffix);
    const details = form.closest('details');
    if (details) details.open = true;
    if (values.answer1 || values.answer2 || values.answer3) {
      const panel = form.querySelector('.site-data'); if (panel) panel.open = true;
    }
    dirty = true;
    requestAnimationFrame(()=>document.getElementById('inquiry')?.scrollIntoView({block:'start',behavior:'instant'}));
  }
  function consume() {
    let raw;
    try {
      raw = sessionStorage.getItem(key);
      sessionStorage.removeItem(key);
      if (!raw) return;
      const data = JSON.parse(raw);
      if (data.to !== location.pathname || route(data.from)!==route(location.pathname) ||
          data.from===location.pathname || Date.now()>data.expires ||
          !Array.isArray(data.values?.purpose) || location.hash!=='#inquiry') return;
      hydrate(data.values);
    } catch { /* Storage may be unavailable in a private browser. */ }
  }
  function init() {
    consume();
    for (const type of ['input','change']) form.addEventListener(type,()=>{dirty=true});
    document.addEventListener('click',e=>{
      const a = e.target.closest('a[hreflang][lang]');
      if (!a || e.defaultPrevented || e.button!==0 || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      const target = new URL(a.href,location.href);
      if (target.origin!==location.origin || target.pathname===location.pathname ||
          route(target.pathname)!==route(location.pathname)) return;
      const values = capture();
      if (!(dirty || values.notes || values.email || values.contact || values.company ||
          form.closest('details')?.open || location.hash==='#inquiry' || location.search)) return;
      try {
        sessionStorage.setItem(key,JSON.stringify({
          from:location.pathname,to:target.pathname,expires:Date.now()+45000,values
        }));
      } catch {
        // Keep the edited tab intact when the browser blocks handoff storage.
        a.target='_blank'; a.rel='noopener noreferrer'; return;
      }
      target.hash = 'inquiry';
      a.href = target.href;
      a.removeAttribute('target');
      setTimeout(()=>{try{sessionStorage.removeItem(key)}catch{}},45000);
    });
  }
  if (document.readyState==='loading') document.addEventListener('DOMContentLoaded',init);
  else init();
})();

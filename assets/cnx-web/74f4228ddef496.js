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

;

;(() => {
  'use strict';
  const form = document.getElementById('inquiry');
  const find = selector => form.querySelector(selector);
  const field = key => form.elements.namedItem(key);
  const purpose = Array.from(form.querySelectorAll('input[name="purpose"]'));
  const oem = purpose.find(choice => choice.value === 'oem');
  const panel = find('.oem-spec');
  const product = field('product');
  const state = find('.oem-msg');
  const result = find('.oem-result');
  const address = 'mailto:'+['benson','worldwidetw.com'].join('@');
  const submit = find('[type="submit"]');
  const copy = find('[data-copy]');
  const lead = document.querySelector('.c-side .lead');
  const initialLead = lead.textContent;
  const initialHint = field('message').placeholder;
  const initialItem = product.options[0].textContent;
  const locales = Array.from(document.querySelectorAll('.locales a[hreflang="en"],.locales a[hreflang="ja"]'),
    link => [link, link.getAttribute('href')]);
  const params = new URLSearchParams(location.search);
  const aliases = new Map([
    ['generator', 'h2-5000'], ['uav-power', 'fc-6000'], ['hc-5000', 'charging'],
    ['trial', 'pilot'], ['poc', 'pilot'], ['purchase', 'quote'], ['dealership', 'partner']
  ]);
  const normalize = key => aliases.get(key) || key;
  const sku = normalize((params.get('product') || '').trim().toLowerCase());
  if (Array.from(product.options).some(option => option.value === sku)) product.value = sku;
  const intents = params.getAll('purpose').join(',').toLowerCase().split(',').map(t => normalize(t.trim()));
  purpose.forEach(input => { if (intents.includes(input.value)) input.checked = true; });

  let generation = 0;
  function clearResult() {
    generation++;
    state.textContent = '';
    state.removeAttribute('data-error');
    result.value = '';
    result.hidden = true;
  }
  function sync() {
    const on = oem.checked;
    panel.hidden = panel.disabled = !on;
    lead.textContent = on ? '請先概述想委託崇瀚製造的產品與工作範圍。圖面、測試規格等機密資料，可在確認保密條件後再提供。' : initialLead;
    field('message').placeholder = on ? '想委託哪些工序？目前是打樣、試產或量產階段？' : initialHint;
    product.options[0].textContent = on ? '其他／尚未確定' : initialItem;
    find('#cq-when').textContent = on ? '希望交期' : '預計採購時間';
    find('#cq-qty').textContent = on ? '首批數量' : '預計需求數量';
    for (const [link, original] of locales) {
      link.setAttribute('href', on ? original.split(/[?#]/)[0] + '?purpose=oem#inquiry' : original);
    }
    clearResult();
  }
  function mark(input, invalid) {
    if (invalid) input.setAttribute('aria-invalid', 'true');
    else input.removeAttribute('aria-invalid');
    const message = input.name === 'purpose' ? '#purpose-err' : '#cq-' + input.name + '-error';
    find(message).hidden = !invalid;
  }
  function clearInput(e) {
    if (e.target.name === 'purpose') mark(purpose[0], false);
    if (e.target.required) mark(e.target, false);
    clearResult();
  }
  function draft() {
    clearResult();
    const selected = purpose.filter(c => c.checked);
    mark(purpose[0], !selected.length);
    let first = selected.length ? null : purpose[0];
    for (const input of [field('name'), field('email')]) {
      const invalid = !input.value.trim() || !input.validity.valid;
      mark(input, invalid);
      if (invalid && !first) first = input;
    }
    if (first) {
      state.textContent = '請先確認標示的必填欄位。';
      state.setAttribute('data-error', '');
      first.focus({preventScroll:true});
      first.closest('fieldset, label').scrollIntoView({block:'center',behavior:'instant'});
      return null;
    }
    const project = oem.checked ? '委託製造詢價' : '技術詢價';
    const item = product.selectedOptions[0].textContent;
    const labels = selected.map(input => input.nextElementSibling.textContent).join('、');
    const target = (oem.checked && field('oemProduct').value.trim()) || (product.value !== 'other' ? item : labels);
    const subject = [project, target, field('company').value.trim() || field('name').value.trim()]
      .filter(Boolean).join(' ｜ ').replace(/[\r\n]/g, ' ');
    const body = ['洽談項目　' + labels, '相關產品　' + item];
    function include(input) {
      if (!input.value.trim() || input.matches(':disabled')) return;
      const label = input.closest('label').querySelector('span').firstChild.textContent.trim();
      const value = input.selectedOptions ? input.selectedOptions[0].textContent : input.value.trim();
      body.push(label + '　' + value);
    }
    include(field('message'));
    if (oem.checked) panel.querySelectorAll('[name]').forEach(include);
    body.push('');
    ['name','email','company','country','phone','when','qty'].forEach(key => include(field(key)));
    const text = body.join('\n').replace(/\r?\n/g, '\r\n');
    return {subject, text, full:subject + '\r\n\r\n' + text};
  }
  function manual(data, message) {
    state.textContent = message;
    result.hidden = false;
    result.value = data.full;
    result.focus({preventScroll:true});
    result.select();
    result.scrollIntoView({block:'center',behavior:'instant'});
  }
  form.addEventListener('submit', event => {
    event.preventDefault();
    const data = draft();
    if (!data) return;
    const link = address + '?subject=' + encodeURIComponent(data.subject) + '&body=' + encodeURIComponent(data.text);
    if (link.length > 1900) {
      manual(data, '內容較長，為避免郵件程式截斷文字，請複製下方完整內容，貼入郵件後自行寄出。');
      return;
    }
    state.textContent = '請到郵件程式確認內容並寄出。若草稿未開啟，請改用「複製詢價內容」。';
    location.href = link;
  });
  copy.addEventListener('click', async () => {
    const data = draft();
    if (!data) return;
    const token = generation;
    try {
      await navigator.clipboard.writeText(data.full);
      if (token === generation) state.textContent = '已複製詢價內容，請貼入郵件，確認後自行寄出。';
    } catch {
      if (token === generation) manual(data, '瀏覽器無法自動複製。請手動複製下方文字，貼入郵件後自行寄出。');
    }
  });
  form.addEventListener('input', clearInput);
  form.addEventListener('change', clearInput);
  oem.addEventListener('change', sync);
  window.addEventListener('pageshow', sync);
  sync();
  submit.disabled = copy.disabled = false;
  find('.cq-fallback').hidden = true;
})();

;(()=>{document.addEventListener('submit',e=>e.preventDefault());

})();
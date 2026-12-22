
  const fb=[...document.querySelectorAll('.filter button')],items=[...document.querySelectorAll('.news')];
  fb.forEach(b=>b.addEventListener('click',()=>{fb.forEach(x=>x.setAttribute('aria-pressed',x===b));items.forEach(n=>n.hidden=b.dataset.f!=='all'&&n.dataset.c!==b.dataset.f)}));

;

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

;(()=>{document.addEventListener('submit',e=>e.preventDefault());

})();
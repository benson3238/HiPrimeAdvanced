(() => {
  const album = document.querySelector('.album');
  if (!album) return;
  const sets = Array.from(album.querySelectorAll('.group'));
  const links = Array.from(album.querySelectorAll('.switcher a'));
  const box = document.querySelector('.lightbox');
  let photos = [], position = 0;
  function showSet() {
    const selected = sets.find(el => '#' + el.id === location.hash) || sets[0];
    if (box.open) box.close();
    sets.forEach(el => { el.hidden = el !== selected; });
    links.forEach(el => {
      if (el.hash === '#' + selected.id) el.setAttribute('aria-current', 'true');
      else el.removeAttribute('aria-current');
    });
    photos = Array.from(selected.querySelectorAll('.enlarge'));
    for (const a of photos.slice(0, 2)) {
      const img = a.querySelector('img');
      img.fetchPriority = 'high';
      img.loading = 'eager';
    }
    album.classList.add('ready');
  }
  showSet();
  window.addEventListener('hashchange', () => {
    showSet();
    if (sets.some(el => '#' + el.id === location.hash)) {
      window.scrollTo({top:0, behavior:'instant'});
    }
  });
  links.forEach(link => link.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    if (link.hash !== location.hash) history.pushState(null, '', link.hash);
    showSet();
  }));
  if (!box.showModal) return;
  const photo = box.querySelector('img');
  function render(n) {
    position = (n + photos.length) % photos.length;
    const a = photos[position], caption = a.nextElementSibling;
    box.querySelector('h2').textContent = caption.querySelector('h3').textContent;
    box.querySelector('p').textContent = caption.querySelector('p').textContent;
    photo.src = a.href;
    photo.alt = a.querySelector('img').alt;
    box.querySelector('.original').href = a.href;
    box.querySelector('.counter').textContent = (position+1) + ' / ' + photos.length;
    box.querySelector('.controls').hidden = photos.length < 2;
    if (!box.open) box.showModal();
    box.scrollTop = 0;
  }
  album.addEventListener('click', e => {
    const a = e.target.closest('.enlarge');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    render(photos.indexOf(a));
  });
  box.querySelector('.close').onclick = () => box.close();
  box.querySelector('.prev').onclick = () => render(position-1);
  box.querySelector('.next-photo').onclick = () => render(position+1);
  box.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
      e.preventDefault();
      render(position + (e.key === 'ArrowRight' ? 1 : -1));
    }
  });
  box.addEventListener('click', e => {
    const r = box.getBoundingClientRect();
    if (e.target === box && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) box.close();
  });
  let start;
  photo.addEventListener('touchstart', e => { start = e.touches.length === 1 ? e.touches[0] : null; }, {passive:true});
  photo.addEventListener('touchend', e => {
    if (!start || e.touches.length || window.visualViewport?.scale > 1) return;
    const x = e.changedTouches[0].clientX - start.clientX;
    const y = e.changedTouches[0].clientY - start.clientY;
    if (Math.abs(x)>55 && Math.abs(x)>1.8*Math.abs(y)) render(position + (x < 0 ? 1 : -1));
    start = null;
  }, {passive:true});
})();

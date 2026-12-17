/* CHONEX cnxpwr.com — compose an email locally, never submit form data to the site. */
(function () {
  // Resolve legacy homepage bookmarks to their independent, same-language pages.
  if (document.getElementById('products')) {
    var guide = document.querySelector('.nav a[href$="/applications/"]');
    var news = document.querySelector('.nav a[href$="/news/"]');
    var openLegacy = function () {
      var target = location.hash === '#applications' && !document.getElementById('applications') ? guide :
        ['#news', '#tests'].includes(location.hash) ? news : null;
      if (target) location.replace(target.href);
    };
    openLegacy();
    window.addEventListener('hashchange', openLegacy);
  }

  var menu = document.querySelector('.mnav');
  if (menu) {
    document.addEventListener('click', function (event) {
      if (!menu.contains(event.target) || event.target.closest('a')) menu.open = false;
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && menu.open) {
        menu.open = false;
        menu.querySelector('summary').focus();
      }
    });
    document.addEventListener('focusin', function (event) {
      if (!menu.contains(event.target)) menu.open = false;
    });
  }

  var chooser = document.querySelector('.thumbs');
  if (chooser) {
    var buttons = Array.from(chooser.querySelectorAll('button'));
    function select(button) {
      buttons.forEach(function (b) {
        var current = b === button;
        b.setAttribute('aria-pressed', String(current));
        document.getElementById(b.getAttribute('aria-controls')).hidden = !current;
      });
    }
    buttons.forEach(function (button, index) {
      button.addEventListener('click', function () {select(button);});
      button.addEventListener('keydown', function (event) {
        if (!['ArrowLeft','ArrowRight'].includes(event.key)) return;
        event.preventDefault();
        var next = buttons[(index + (event.key === 'ArrowLeft' ? -1 : 1) + buttons.length) % buttons.length];
        next.focus();
        select(next);
      });
    });
    chooser.hidden = false;
  }


  var form = document.getElementById('inquiry');
  if (!form) return;
  var cfg = JSON.parse(form.dataset.cfg);
  var params = new URLSearchParams(location.search);
  var product = form.elements.namedItem('product');
  var boxes = Array.from(form.querySelectorAll('input[name="purpose"]'));
  var err = document.getElementById('purpose-err');

  // Accept only the options rendered by the generator. Never copy free text from the URL.
  var prod = params.get('product');
  var purpose = params.get('purpose');
  if (prod && Array.from(product.options).some(function (o) { return o.value === prod; })) {
    product.value = prod;
  }
  boxes.forEach(function (box) {
    if (box.value === purpose) box.checked = true;
    box.addEventListener('change', function () {
      if (box.checked) {
        err.hidden = true;
        boxes[0].removeAttribute('aria-invalid');
      }
    });
  });

  // Keep only valid product/purpose presets when changing the inquiry language.
  var preset = new URLSearchParams();
  if (prod && product.value === prod) preset.set('product', prod);
  if (boxes.some(function (box) { return box.value === purpose; })) preset.set('purpose', purpose);
  if (preset.toString()) {
    document.querySelectorAll('.langs a').forEach(function (link) {
      link.search = preset.toString();
    });
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    form.querySelectorAll('input[required]').forEach(function (input) {
      input.value = input.value.trim();
    });
    if (!form.reportValidity()) return;

    var checked = boxes.filter(function (box) { return box.checked; });
    if (!checked.length) {
      err.hidden = false;
      boxes[0].setAttribute('aria-invalid', 'true');
      boxes[0].focus();
      err.closest('fieldset').scrollIntoView({ block: 'center' });
      return;
    }
    var L = cfg.labels;
    var productText = product.options[product.selectedIndex].text;
    var purposes = checked.map(function (c) { return c.parentNode.textContent.trim(); }).join(' / ');
    var lines = [
      L.company + ': ' + form.company.value,
      L.country + ': ' + form.country.value,
      L.name + ': ' + form.elements.namedItem('name').value,
      L.email + ': ' + form.email.value,
      L.product + ': ' + productText,
      L.purpose + ': ' + purposes,
      L.when + ': ' + form.when.value,
      L.qty + ': ' + form.qty.value,
      L.phone + ': ' + form.phone.value,
      '',
      L.message + ':',
      form.message.value,
      '',
      '— ' + location.origin + location.pathname
    ];
    var subject = cfg.subject.replace('{product}', productText);
    var body = lines.join('\n').replace(/\r?\n/g, '\r\n');
    location.href = 'mailto:' + cfg.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  });
  // Keep native validation available via reportValidity after trimming whitespace.
  form.noValidate = true;
  form.querySelector('button[type="submit"]').disabled = false;
})();

/* CHONEX cnxpwr.com — inquiry form (phase 1: composes an email; no data stored on the site). */
(function () {
  var form = document.getElementById('inquiry');
  if (!form) return;
  var cfg = JSON.parse(form.getAttribute('data-cfg'));
  var params = new URLSearchParams(location.search);
  var allowedProducts = ['generator', 'microgrid', 'uav-power', 'motor', 'other'];
  var allowedPurposes = ['quote', 'datasheet', 'evaluation', 'partner', 'other'];

  var prod = params.get('product');
  if (prod && allowedProducts.indexOf(prod) >= 0) form.product.value = prod;
  var purp = params.get('purpose');
  if (purp && allowedPurposes.indexOf(purp) >= 0) {
    var box = form.querySelector('input[name="purpose"][value="' + purp + '"]');
    if (box) box.checked = true;
  }

  var err = document.getElementById('purpose-err');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var checked = Array.prototype.slice.call(form.querySelectorAll('input[name="purpose"]:checked'));
    err.hidden = checked.length > 0;
    if (!form.checkValidity() || checked.length === 0) {
      form.reportValidity();
      if (checked.length === 0) err.focus && err.scrollIntoView({ block: 'center' });
      return;
    }
    var L = cfg.labels;
    var productText = form.product.options[form.product.selectedIndex].text;
    var purposes = checked.map(function (c) { return c.parentNode.textContent.trim(); }).join(' / ');
    var lines = [
      L.company + ': ' + form.company.value,
      L.country + ': ' + form.country.value,
      L.name + ': ' + form.name.value,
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
      '— ' + location.href.split('?')[0]
    ];
    var subject = cfg.subject.replace('{product}', productText);
    location.href = 'mailto:' + cfg.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
  });
})();

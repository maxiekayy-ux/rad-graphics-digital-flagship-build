(function () {
  var cfg = window.RAD_STORE || {}, prods = cfg.products || {};
  function apply(rootEl) {
    rootEl.querySelectorAll('[data-store-link]').forEach(function (a) {
      var p = prods[a.getAttribute('data-store-link')];
      a.href = (p && p.url) || cfg.storeUrl || a.href;
    });
    rootEl.querySelectorAll('[data-price-slug]').forEach(function (el) {
      var p = prods[el.getAttribute('data-price-slug')];
      if (p && p.price) { el.textContent = p.price; el.hidden = false; }
    });
  }
  apply(document);
  var nl = cfg.newsletter || {};
  if (nl.action) document.querySelectorAll('[data-nl]').forEach(function (f) {
    f.action = nl.action; f.querySelector('input[type=email]').name = nl.emailField || 'email'; f.hidden = false;
  });
  // Rad World panel: send people to the product page instead of a cart
  var link = document.getElementById('pp-link');
  if (link) link.textContent = 'View this tee →';
})();

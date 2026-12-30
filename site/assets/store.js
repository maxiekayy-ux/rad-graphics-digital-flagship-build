(function () {
  var cfg = window.RAD_STORE || {}, prods = cfg.products || {};
  var base = (cfg.storeUrl || '').replace(/\/+$/, '');
  function onSale(slug) { var p = prods[slug]; return !!(base && p && p.onSale); }
  function apply(rootEl) {
    rootEl.querySelectorAll('[data-store-link]').forEach(function (a) {
      var slug = a.getAttribute('data-store-link');
      if (!slug) { if (base) a.href = base; return; }          // header / footer: the store front
      if (onSale(slug)) { a.href = base + (cfg.productPath || '/products/') + slug; return; }
      // Not on sale in the store yet: no working buy link.
      a.removeAttribute('href'); a.removeAttribute('target'); a.removeAttribute('rel');
      a.removeAttribute('data-track');                         // do not log a store click that goes nowhere
      a.setAttribute('aria-disabled', 'true'); a.classList.add('is-soon');
      a.textContent = 'Coming soon';
    });
    rootEl.querySelectorAll('[data-price-slug]').forEach(function (el) {
      var p = prods[el.getAttribute('data-price-slug')];
      if (p && p.onSale && p.from > 0 && cfg.currency) {
        try {
          el.textContent = 'From ' + new Intl.NumberFormat('en', { style: 'currency', currency: cfg.currency, maximumFractionDigits: 0 }).format(p.from);
          el.hidden = false;
        } catch (e) { /* unknown currency code: show no price */ }
      }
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

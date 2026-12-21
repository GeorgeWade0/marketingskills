// Fettl site concept: shared behaviour. No dependencies.
(function () {
  document.documentElement.classList.add('js');

  // Reveal on scroll, and fill [data-w] bars when they come into view.
  var els = document.querySelectorAll('[data-reveal], .bar>i[data-w]');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var t = e.target;
        if (t.hasAttribute('data-w')) t.style.width = t.getAttribute('data-w');
        t.classList.add('in');
        io.unobserve(t);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) {
      el.classList.add('in');
      if (el.hasAttribute('data-w')) el.style.width = el.getAttribute('data-w');
    });
  }

  // Segmented buttons: [data-seg] container, buttons with aria-pressed.
  document.querySelectorAll('[data-seg]').forEach(function (g) {
    g.addEventListener('click', function (ev) {
      var b = ev.target.closest('button');
      if (!b) return;
      g.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      g.dispatchEvent(new CustomEvent('segchange', { detail: b.value, bubbles: true }));
    });
  });

  // Concept site: forms do not send anything. Show a thank-you note instead.
  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var done = document.getElementById(f.getAttribute('data-demo'));
      f.style.display = 'none';
      if (done) done.style.display = 'block';
    });
  });

  // Money formatting helper for page scripts.
  window.fettlMoney = function (n) {
    if (n >= 1e6) return '£' + (n / 1e6).toFixed(n % 1e6 === 0 ? 0 : 1).replace(/\.0$/, '') + 'M';
    if (n >= 1e3) return '£' + Math.round(n / 1e3) + 'k';
    return '£' + Math.round(n);
  };
})();

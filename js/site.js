// Mobile menu closes on link, outside tap or Escape. The fixed button waits until the page header is out of view.
(function () {
  var menu = document.querySelector('.mnav');
  if (menu) {
    document.addEventListener('click', function (e) { if (menu.open && (!menu.contains(e.target) || e.target.closest('.panel a'))) menu.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });
  }
  var bar = document.querySelector('.mbar'), top = document.querySelector('.hw');
  if (bar && top && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (e) { bar.classList.toggle('off', e[0].isIntersecting); }).observe(top);
  }
})();

// Reveals blocks as they scroll into view.
(function () {
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (calm || !('IntersectionObserver' in window)) return;
  var grids = '.g4,.g3,.g6,.svc';
  var items = [];
  document.querySelectorAll('main ' + grids).forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (el, i) { el.style.setProperty('--i', i % 4); items.push(el); });
  });
  document.querySelectorAll('main .stack > *, main .svcp > h2, main .srow, main form, main .split > *').forEach(function (el) {
    if (!el.matches(grids) && !el.querySelector(grids) && !el.closest('.rv')) items.push(el);
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  items.forEach(function (el) { el.classList.add('rv'); io.observe(el); });
})();

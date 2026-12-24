// Reveals blocks as they scroll into view, and moves the hero building slightly with the scroll.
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
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  items.forEach(function (el) { el.classList.add('rv'); io.observe(el); });

  var b = document.querySelector('.bldg'), tick = false;
  if (b) window.addEventListener('scroll', function () {
    if (tick) return; tick = true;
    requestAnimationFrame(function () { b.style.translate = '-50% ' + Math.min(window.scrollY * 0.08, 60) + 'px'; tick = false; });
  }, { passive: true });
})();

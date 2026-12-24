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
  var grids = '.g4,.g3,.svc,.steps';
  var items = [];
  document.querySelectorAll('main ' + grids).forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (el, i) { el.style.setProperty('--i', i % 4); items.push(el); });
  });
  document.querySelectorAll('main .stack > *, main .svcp > h2, main .rail, main form, main .split > *').forEach(function (el) {
    if (!el.matches(grids) && !el.querySelector(grids) && !el.closest('.rv')) items.push(el);
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  items.forEach(function (el) { el.classList.add('rv'); io.observe(el); });

  // Icons move only while they are on screen.
  var live = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { e.target.classList.toggle('live', e.isIntersecting); });
  }, { threshold: 0.15 });
  document.querySelectorAll('[data-live]').forEach(function (el) { live.observe(el); });
})();

// Services rail: swipe, mouse drag, arrows and keyboard. Right to left, so "next" scrolls to the left.
(function () {
  var rail = document.querySelector('.rail'), arr = document.querySelector('.arr');
  if (!rail || !arr) return;
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var prev = arr.querySelector('[data-go="-1"]'), next = arr.querySelector('[data-go="1"]');
  var max = function () { return rail.scrollWidth - rail.clientWidth; };
  var pos = function () { return Math.abs(rail.scrollLeft); };
  var step = function () { return rail.children[0].getBoundingClientRect().width + 20; };
  var to = function (x) { rail.scrollTo({ left: -Math.max(0, Math.min(max(), x)), behavior: calm ? 'auto' : 'smooth' }); };
  var paint = function () {
    arr.hidden = max() < 8;
    prev.disabled = pos() < 8;
    next.disabled = pos() > max() - 8;
  };
  arr.addEventListener('click', function (e) {
    var b = e.target.closest('button');
    if (b) to(b.dataset.go === '1' ? (Math.floor(pos() / step() + 0.05) + 1) * step() : (Math.ceil(pos() / step() - 0.05) - 1) * step());
  });
  rail.addEventListener('scroll', paint, { passive: true });
  window.addEventListener('resize', paint);
  paint();

  var x0 = null, s0 = 0, moved = false, timer;
  rail.addEventListener('pointerdown', function (e) {
    if (e.pointerType !== 'mouse' || e.button) return;
    x0 = e.clientX; s0 = rail.scrollLeft; moved = false; clearTimeout(timer);
  });
  window.addEventListener('pointermove', function (e) {
    if (x0 === null) return;
    if (!moved && Math.abs(e.clientX - x0) < 6) return;
    moved = true; rail.classList.add('drag');
    rail.scrollLeft = s0 - (e.clientX - x0);
  });
  var end = function (e) {
    if (x0 === null) return;
    var d = e.clientX - x0; x0 = null;
    if (!moved) return;
    to((d > 0 ? Math.ceil(pos() / step() - 0.15) : Math.floor(pos() / step() + 0.15)) * step());
    timer = setTimeout(function () { rail.classList.remove('drag'); }, 600);
  };
  window.addEventListener('pointerup', end);
  window.addEventListener('pointercancel', end);
  rail.addEventListener('dragstart', function (e) { e.preventDefault(); });
  rail.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
})();

// Values: the chosen one lights its part of the report. They take turns while on screen,
// wait under the mouse or focus, and stop for good once the visitor picks one.
// Phones show plain panels, so the words are buttons on wider screens only.
document.querySelectorAll('.vr').forEach(function (box) {
  var rows = Array.prototype.slice.call(box.querySelectorAll('li')), zones = box.querySelectorAll('.vr-z');
  var wide = window.matchMedia('(min-width: 761px)');
  var now = 0, held = window.matchMedia('(prefers-reduced-motion: reduce)').matches, over = false;
  var show = function (n) {
    now = n;
    rows.forEach(function (row, i) {
      row.classList.toggle('sel', i === n);
      zones[i].classList.toggle('sel', i === n);
      var b = row.querySelector('button');
      if (b) b.setAttribute('aria-pressed', String(i === n));
    });
  };
  var dress = function () {
    rows.forEach(function (row) {
      var h = row.querySelector('h3'), word = h.textContent;
      h.textContent = '';
      if (!wide.matches) { h.textContent = word; return; }
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = word;
      h.appendChild(b);
    });
    show(now);
  };
  dress();
  wide.addEventListener('change', dress);
  rows.forEach(function (row, i) {
    row.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') show(i); });
    row.addEventListener('focusin', function () { show(i); });
    row.addEventListener('click', function () { held = true; show(i); });
  });
  box.addEventListener('pointerenter', function (e) { over = e.pointerType === 'mouse'; });
  box.addEventListener('pointerleave', function () { over = false; });
  setInterval(function () {
    if (wide.matches && !held && !over && box.classList.contains('live') && !box.contains(document.activeElement)) show((now + 1) % rows.length);
  }, 3600);
});

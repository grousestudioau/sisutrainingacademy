// SISU: shared behaviour for every page.
(function () {
  var yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();

  // One fade, once.
  var io = 'IntersectionObserver' in window && new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.reveal').forEach(function (el) { io ? io.observe(el) : el.classList.add('in'); });

  // Coming up: place the "this week" line. Hidden if today is outside the planner's range.
  document.querySelectorAll('.planner[data-start]').forEach(function (p) {
    var start = new Date(p.dataset.start + 'T00:00:00'), days = p.dataset.weeks * 7;
    var at = (Date.now() - start) / 864e5 / days, line = p.querySelector('.now');
    if (line && at >= 0 && at <= 1) { p.style.setProperty('--at', at); line.hidden = false; }
  });

  // Headings: Ironstrike caps are wide, so a long word (BLUEPRINT, BASKETBALL) can be wider than its column.
  // Words never split; if one doesn't fit, scale that heading down until it does.
  var heads = document.querySelectorAll('h1, h2');
  function fit() {
    heads.forEach(function (h) {
      h.style.fontSize = '';
      var w = h.clientWidth, sw = h.scrollWidth;
      if (w && sw > w + 1) h.style.fontSize = (parseFloat(getComputedStyle(h).fontSize) * w / sw * 0.97) + 'px';
    });
  }
  fit();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(fit, 150); });

  // Forms: <form data-endpoint="https://formspree.io/f/..."> followed by a .form-done block.
  document.querySelectorAll('form[data-endpoint]').forEach(function (form) {
    var btn = form.querySelector('button[type="submit"]');
    var label = btn.textContent;
    var err = form.querySelector('.form-error');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      btn.disabled = true; btn.textContent = 'Sending…';
      if (err) err.hidden = true;
      fetch(form.dataset.endpoint, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          form.hidden = true;
          var done = form.nextElementSibling;
          if (done && done.classList.contains('form-done')) { done.hidden = false; done.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
        })
        .catch(function () {
          if (err) err.hidden = false;
          btn.disabled = false; btn.textContent = label;
        });
    });
  });
})();

// Background videos fade in over the photo underneath once they're playing.
// Reduced-motion visitors keep the photo, and the video is removed so it never downloads.
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('video.bg-img').forEach(v => {
    if (still) return v.remove();
    const on = () => v.classList.add('on');
    if (!v.paused && v.readyState > 2) on(); else v.addEventListener('playing', on, { once: true });
  });
})();

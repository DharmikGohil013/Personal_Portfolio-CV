/* Blog pages: reading progress, TOC scroll-spy, copy-link. Menu, search and lightbox live in site.js. */
(function () {
  'use strict';

  /* ---------- Reading progress ---------- */
  var bar = document.querySelector('.read-progress > i');
  var article = document.querySelector('.article-body') || document.querySelector('.post-shell');
  if (bar && article) {
    var ticking = false;
    var update = function () {
      var r = article.getBoundingClientRect();
      var total = r.height - window.innerHeight * 0.6;
      var done = Math.min(Math.max(-r.top + window.innerHeight * 0.2, 0), total);
      bar.style.transform = 'scaleX(' + (total > 0 ? done / total : 0) + ')';
      ticking = false;
    };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  /* ---------- TOC scroll-spy ---------- */
  var heads = Array.prototype.slice.call(document.querySelectorAll('.article-body h2[id]'));
  var links = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
  if (heads.length && links.length && 'IntersectionObserver' in window) {
    var byId = {};
    links.forEach(function (a) { var id = a.getAttribute('href').slice(1); (byId[id] = byId[id] || []).push(a); });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          links.forEach(function (a) { a.classList.remove('is-active'); });
          (byId[en.target.id] || []).forEach(function (a) { a.classList.add('is-active'); });
        }
      });
    }, { rootMargin: '-10% 0px -75% 0px' });
    heads.forEach(function (h) { spy.observe(h); });
  }

  /* ---------- Copy link ---------- */
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var label = btn.querySelector('span');
      var url = btn.getAttribute('data-copy');
      var done = function () { if (label) { var old = label.textContent; label.textContent = 'Copied!'; setTimeout(function () { label.textContent = old; }, 1800); } };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, done);
      else { var ta = document.createElement('textarea'); ta.value = url; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); } catch (e) {} ta.remove(); done(); }
    });
  });
})();

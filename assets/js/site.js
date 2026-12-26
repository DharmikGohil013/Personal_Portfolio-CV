/* Shared site chrome: project/blog menus, mobile menu, search, lightbox, project filters.
   Loaded on every page. Markup comes from tools/blog/chrome.py. */
(function () {
  'use strict';
  var base = new URL('../../', document.currentScript.src).href;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- Desktop menus: hover, click and keyboard ---------- */
  var canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var items = $$('[data-menu]');
  function setItem(item, open) {
    item.classList.toggle('is-open', open);
    $('.sh-caret', item).setAttribute('aria-expanded', String(open));
  }
  items.forEach(function (item) {
    var caret = $('.sh-caret', item), openedAt = 0, timer;
    function open() { clearTimeout(timer); items.forEach(function (i) { if (i !== item) setItem(i, false); }); if (!item.classList.contains('is-open')) openedAt = Date.now(); setItem(item, true); }
    if (canHover) {
      item.addEventListener('mouseenter', open);
      item.addEventListener('mouseleave', function () { timer = setTimeout(function () { setItem(item, false); }, 140); });
    }
    caret.addEventListener('click', function () {
      // A click right after hover opened the menu should keep it open.
      if (item.classList.contains('is-open') && Date.now() - openedAt > 350) setItem(item, false); else open();
    });
    item.addEventListener('focusout', function (e) { if (!item.contains(e.relatedTarget)) setItem(item, false); });
    item.addEventListener('keydown', function (e) { if (e.key === 'Escape' && item.classList.contains('is-open')) { setItem(item, false); caret.focus(); } });
  });
  document.addEventListener('pointerdown', function (e) { items.forEach(function (i) { if (!i.contains(e.target)) setItem(i, false); }); });

  /* ---------- Dialogs: mobile menu + search ---------- */
  var menu = $('#siteMenu'), search = $('#siteSearch');
  function show(dialog) { if (dialog && dialog.showModal && !dialog.open) { dialog.showModal(); document.documentElement.classList.add('has-dialog'); } }
  [menu, search].forEach(function (d) {
    if (!d) return;
    d.addEventListener('close', function () { if (!$('dialog[open]')) document.documentElement.classList.remove('has-dialog'); });
    d.addEventListener('click', function (e) { if (e.target === d || e.target.closest('[data-close]')) d.close(); });
  });
  $$('[data-open-menu]').forEach(function (b) { b.addEventListener('click', function () { show(menu); }); });
  if (menu) $$('.masthead-lang-trigger', menu).forEach(function (b) { b.addEventListener('click', function () { menu.close(); }); });
  if (menu) window.matchMedia('(min-width: 1100px)').addEventListener('change', function (e) { if (e.matches && menu.open) menu.close(); });

  /* ---------- Search ---------- */
  var input = $('#siteSearchInput'), results = $('#siteSearchResults'), index = null;
  // A search field uses the first Escape to clear itself; close the dialog instead.
  if (search) search.addEventListener('keydown', function (e) { if (e.key === 'Escape') { e.preventDefault(); search.close(); } });
  function openSearch() {
    if (menu && menu.open) menu.close();
    show(search);
    input.focus(); input.select();
    if (index) return render();
    results.innerHTML = '<p class="ss-note">Loading…</p>';
    fetch(base + 'assets/site-index.json').then(function (r) { if (!r.ok) throw r; return r.json(); })
      .then(function (data) { index = data; render(); })
      .catch(function () { results.innerHTML = '<p class="ss-note">Search is unavailable right now. <a href="' + base + 'sitemap-page.html">Browse every page</a></p>'; });
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function score(item, words) {
    var title = item.t.toLowerCase(), rest = (item.d + ' ' + (item.k || '')).toLowerCase(), total = 0;
    for (var i = 0; i < words.length; i++) {
      var w = words[i], at = title.indexOf(w);
      if (at === 0) total += 12; else if (at > 0 && /\W/.test(title[at - 1])) total += 9; else if (at > 0) total += 5;
      else if (rest.indexOf(w) >= 0) total += 2; else return 0;
    }
    return total;
  }
  function render() {
    if (!index) return;
    var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    var list = words.length
      ? index.map(function (it) { return { it: it, s: score(it, words) }; }).filter(function (x) { return x.s; }).sort(function (a, b) { return b.s - a.s; }).slice(0, 14).map(function (x) { return x.it; })
      : index.filter(function (it) { return it.top; });
    if (!list.length) { results.innerHTML = '<p class="ss-note">Nothing found for “' + esc(input.value) + '”. <a href="' + base + 'sitemap-page.html">Browse every page</a></p>'; return; }
    results.innerHTML = (words.length ? '' : '<p class="ss-note">Popular pages</p>') + list.map(function (it) {
      return '<a class="ss-hit" href="' + (/^https?:/.test(it.u) ? it.u : base + it.u) + '"><span class="ss-type">' + esc(it.c) + '</span><strong>' + esc(it.t) + '</strong><span class="ss-desc">' + esc(it.d) + '</span></a>';
    }).join('');
  }
  if (search && input) {
    $$('[data-open-search]').forEach(function (b) { b.addEventListener('click', openSearch); });
    input.addEventListener('input', render);
    search.addEventListener('keydown', function (e) {
      var hits = $$('.ss-hit', results), at = hits.indexOf(document.activeElement);
      if (e.key === 'ArrowDown' && hits.length) { e.preventDefault(); hits[Math.min(at + 1, hits.length - 1)].focus(); }
      else if (e.key === 'ArrowUp' && at >= 0) { e.preventDefault(); (at ? hits[at - 1] : input).focus(); }
      else if (e.key === 'Enter' && e.target === input && hits.length && input.value.trim()) { e.preventDefault(); hits[0].click(); }
    });
    document.addEventListener('keydown', function (e) {
      var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.target.isContentEditable;
      if ((e.key.toLowerCase() === 'k' && (e.ctrlKey || e.metaKey)) || (e.key === '/' && !typing)) { e.preventDefault(); openSearch(); }
    });
  }

  /* ---------- Project filters (portfolio) ---------- */
  var bar = $('[data-filters]');
  if (bar) {
    var cards = $$('[data-tags]'), status = $('[data-filter-status]'), buttons = $$('button', bar);
    var apply = function (key, push) {
      if (!buttons.some(function (b) { return b.value === key; })) key = 'all';
      var shown = 0;
      cards.forEach(function (c) { var ok = key === 'all' || c.dataset.tags.split(' ').indexOf(key) >= 0; c.hidden = !ok; if (ok) shown++; });
      buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.value === key)); });
      if (status) status.textContent = shown + ' of ' + cards.length;
      if (push) history.replaceState(null, '', key === 'all' ? location.pathname : '#' + key);
    };
    bar.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) apply(b.value, true); });
    window.addEventListener('hashchange', function () { apply(location.hash.slice(1)); });
    apply(location.hash.slice(1) || 'all');
  }

  /* ---------- Gameplay clips on project cards: load and play only while on screen ---------- */
  var clips = $$('video[data-clip]');
  var saveData = navigator.connection && navigator.connection.saveData;
  if (clips.length && 'IntersectionObserver' in window && !saveData && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var watch = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting) { if (!v.src) { v.src = v.dataset.clip; v.addEventListener('playing', function () { v.classList.add('is-on'); }, { once: true }); } v.play().catch(function () {}); } else v.pause();
      });
    }, { threshold: .4 });
    clips.forEach(function (v) { watch.observe(v); });
  }

  /* ---------- Contact form ---------- */
  var form = $('[data-contact-form]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var send = $('button[type="submit"]', form), note = $('.form-status', form);
      send.disabled = true; note.textContent = 'Sending your message…';
      fetch('https://sheetdb.io/api/v1/w3gl81d8t5uld', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ data: [{ name: form.elements.name.value, email: form.elements.email.value, message: form.elements.message.value, timestamp: new Date().toISOString() }] })
      }).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        form.reset(); note.textContent = 'Message sent. I will reply within 24 hours.';
      }).catch(function () {
        note.textContent = 'That did not send. Please try again, or email dharmikgohil.work@gmail.com.';
      }).then(function () { send.disabled = false; });
    });
  }

  /* ---------- Lightbox ---------- */
  window.addEventListener('load', function () {
    if (window.GLightbox && $('.glightbox')) window.GLightbox({ selector: '.glightbox', touchNavigation: true, loop: true });
  });
})();

/* ==========================================================================
   THEME BOOTSTRAP: Editorial Ink light / dark
   Loaded synchronously at the very top of <head> (see tools/blog/patch_theme.py)
   so `data-theme` is on <html> before the first paint. No white flash.
   After DOMContentLoaded it injects the masthead toggle button.
   ========================================================================== */
(function () {
  'use strict';

  var KEY = 'dg-theme';                       // localStorage key: 'light' | 'dark'
  var root = document.documentElement;
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  var META_COLOR = { light: '#f4f1ea', dark: '#121110' };

  function readStored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; } // private mode / blocked storage
  }
  function store(value) {
    try { localStorage.setItem(KEY, value); } catch (e) { /* non-fatal: choice lasts this page only */ }
  }
  function systemTheme() {
    return mq && mq.matches ? 'dark' : 'light';
  }

  /**
   * Decide which theme a page should open in.
   * @param {string|null} stored  what localStorage holds (may be null, 'light', 'dark' or junk)
   * @param {'light'|'dark'} system  what the OS / browser prefers right now
   * @returns {'light'|'dark'}
   */
  function resolveInitialTheme(stored, system) {
    // TODO(human)
  }

  function current() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }

  function apply(theme) {
    theme = theme === 'dark' ? 'dark' : 'light';
    root.setAttribute('data-theme', theme);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', META_COLOR[theme]);
    syncButton();
  }

  function syncButton() {
    var btn = document.getElementById('theme-toggle');
    if (!btn) return;
    var dark = current() === 'dark';
    btn.setAttribute('aria-pressed', String(dark));
    btn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    btn.setAttribute('title', dark ? 'Switch to light mode' : 'Switch to dark mode');
    var label = btn.querySelector('.theme-toggle-text');
    if (label) label.textContent = dark ? 'Light' : 'Dark';
  }

  function toggle() {
    var next = current() === 'dark' ? 'light' : 'dark';
    // Cross-fade only on a deliberate switch, never on first paint.
    root.classList.add('theme-anim');
    apply(next);
    store(next);
    window.setTimeout(function () { root.classList.remove('theme-anim'); }, 400);
  }

  var ICONS =
    '<svg class="theme-icon theme-icon--moon" viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" focusable="false">' +
      '<path fill="currentColor" d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>' +
    '<svg class="theme-icon theme-icon--sun" viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" focusable="false">' +
      '<circle cx="12" cy="12" r="4.5" fill="currentColor"/>' +
      '<g stroke="currentColor" stroke-width="2" stroke-linecap="square">' +
      '<path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3M4.6 4.6l2.1 2.1M17.3 17.3l2.1 2.1M4.6 19.4l2.1-2.1M17.3 6.7l2.1-2.1"/></g></svg>';

  function mountButton() {
    if (document.getElementById('theme-toggle')) return syncButton();
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.id = 'theme-toggle';
    btn.className = 'theme-toggle';
    btn.innerHTML = ICONS + '<span class="theme-toggle-text"></span>';
    btn.addEventListener('click', toggle);

    // Direct child of the nav bar so it stays visible when the social links
    // collapse below 1200px (index.css positions it per breakpoint).
    var host = document.querySelector('.masthead .masthead-nav-bar') ||
               document.querySelector('.masthead-nav-bar');
    if (host) {
      host.appendChild(btn);
    } else {
      btn.classList.add('theme-toggle--floating');
      document.body.appendChild(btn);
    }
    syncButton();
  }

  // 1. Before first paint.
  apply(resolveInitialTheme(readStored(), systemTheme()));

  // 2. Once the DOM exists: toggle button + meta[theme-color] (which sits below this script).
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { apply(current()); mountButton(); });
  } else {
    mountButton();
  }

  // 3. Follow OS changes and other tabs using the same policy.
  function reconcile() { apply(resolveInitialTheme(readStored(), systemTheme())); }
  if (mq) {
    if (mq.addEventListener) mq.addEventListener('change', reconcile);
    else if (mq.addListener) mq.addListener(reconcile);
  }
  window.addEventListener('storage', function (e) { if (e.key === KEY) reconcile(); });
})();

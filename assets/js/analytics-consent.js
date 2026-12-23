(() => {
  'use strict';
  if (window.__portfolioAnalyticsConsent) return;
  window.__portfolioAnalyticsConsent = true;
  const key = 'portfolio-analytics-consent-v1';
  const stream = 'G-KHJXN2DGEE';
  const container = 'GTM-TJ67XB5B';
  const isPortfolioHost = ['dharmikgohil.xyz', 'www.dharmikgohil.xyz'].includes(location.hostname);
  const isPublicPage = isPortfolioHost && !/^\/protected-access(?:\.html)?\/?$/i.test(location.pathname || '/');
  let choice = '';
  try { choice = localStorage.getItem(key) || ''; } catch {}
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  const prefs = (allowed) => ({
    analytics_storage: allowed ? 'granted' : 'denied',
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'
  });
  window['ga-disable-' + stream] = !isPublicPage || choice !== 'allow';
  window.gtag('consent', 'default', prefs(false));
  let loaded = false;
  function enable() {
    if (!isPublicPage) return;
    window['ga-disable-' + stream] = false;
    window.gtag('consent', 'update', prefs(true));
    if (loaded) return;
    loaded = true;
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtm.js?id=' + container;
    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    document.head.appendChild(script);
  }
  function deny() {
    window['ga-disable-' + stream] = true;
    window.gtag('consent', 'update', prefs(false));
    for (const cookie of document.cookie.split(';')) {
      const name = cookie.trim().split('=')[0];
      if (!/^_ga(?:_[A-Z0-9]+)?$/.test(name)) continue;
      document.cookie = name + '=; Max-Age=0; Path=/';
      document.cookie = name + '=; Max-Age=0; Path=/; Domain=' + location.hostname;
      if (isPortfolioHost) document.cookie = name + '=; Max-Age=0; Path=/; Domain=dharmikgohil.xyz';
    }
  }
  if (choice === 'allow') enable();
  function render() {
    const settings = document.createElement('details');
    settings.className = 'portfolio-analytics-footer';
    const summary = document.createElement('summary');
    summary.textContent = 'Privacy settings';
    const panel = document.createElement('div');
    panel.className = 'portfolio-analytics-panel';
    const description = document.createElement('p');
    description.textContent = 'Google Analytics is optional. Allow it to help measure and improve this portfolio, or leave it off.';
    const status = document.createElement('p');
    status.setAttribute('aria-live', 'polite');
    const allow = document.createElement('button');
    allow.type = 'button'; allow.textContent = 'Allow analytics';
    const decline = document.createElement('button');
    decline.type = 'button'; decline.textContent = 'Keep analytics off';
    function update() {
      status.textContent = choice === 'allow' ? 'Analytics is on.' : 'Analytics is off.';
      allow.setAttribute('aria-pressed', String(choice === 'allow'));
      decline.setAttribute('aria-pressed', String(choice === 'deny'));
    }
    function choose(value) {
      choice = value;
      try { localStorage.setItem(key, value); } catch {}
      if (value === 'allow') enable(); else deny();
      update();
    }
    allow.addEventListener('click', () => choose('allow'));
    decline.addEventListener('click', () => choose('deny'));
    const actions = document.createElement('div');
    actions.className = 'portfolio-analytics-actions';
    actions.append(allow, decline);
    panel.append(description, status, actions);
    settings.append(summary, panel);
    let footer = document.querySelector('footer');
    if (!footer) {
      footer = document.createElement('footer');
      document.body.append(footer);
    }
    footer.append(settings);
    update();
  }
  if (document.body) render();
  else document.addEventListener('DOMContentLoaded', render, { once: true });
})();

(() => {
  'use strict';
  if (window.__portfolioAnalyticsConsent) return;
  window.__portfolioAnalyticsConsent = true;
  const key = 'portfolio-analytics-consent-v1';
  const stream = 'G-KHJXN2DGEE';
  const tag = 'G-B2T6PJQMCJ';
  let choice = '';
  try { choice = localStorage.getItem(key) || ''; } catch {}
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  const prefs = (allowed) => ({
    analytics_storage: allowed ? 'granted' : 'denied',
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'
  });
  window['ga-disable-' + stream] = choice !== 'allow';
  window.gtag('consent', 'default', prefs(false));
  let loaded = false;
  function enable() {
    window['ga-disable-' + stream] = false;
    window.gtag('consent', 'update', prefs(true));
    if (loaded) return;
    loaded = true;
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + tag;
    window.gtag('js', new Date());
    window.gtag('config', stream, { allow_google_signals: false, allow_ad_personalization_signals: false });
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
    }
  }
  if (choice === 'allow') enable();
  function render() {
    const panel = document.createElement('section');
    panel.className = 'portfolio-analytics-panel';
    panel.setAttribute('aria-labelledby', 'portfolio-analytics-heading');
    const heading = document.createElement('p');
    heading.id = 'portfolio-analytics-heading';
    heading.textContent = 'Optional analytics';
    const description = document.createElement('p');
    description.textContent = 'Allow Google Analytics to measure visits and improve this portfolio. You can change your choice anytime.';
    const allow = document.createElement('button');
    allow.type = 'button'; allow.textContent = 'Allow analytics';
    const decline = document.createElement('button');
    decline.type = 'button'; decline.textContent = 'Keep analytics off';
    const settings = document.createElement('button');
    settings.type = 'button';
    settings.className = 'portfolio-analytics-settings';
    settings.textContent = 'Analytics settings';
    function update() {
      panel.hidden = choice === 'allow' || choice === 'deny';
      settings.hidden = !panel.hidden;
      allow.setAttribute('aria-pressed', String(choice === 'allow'));
      decline.setAttribute('aria-pressed', String(choice === 'deny'));
    }
    function choose(value) {
      choice = value;
      try { localStorage.setItem(key, value); } catch {}
      if (value === 'allow') enable(); else deny();
      update(); settings.focus();
    }
    allow.addEventListener('click', () => choose('allow'));
    decline.addEventListener('click', () => choose('deny'));
    settings.addEventListener('click', () => {
      panel.hidden = false; settings.hidden = true; allow.focus();
    });
    panel.append(heading, description, allow, decline);
    document.body.append(panel, settings);
    update();
  }
  if (document.body) render();
  else document.addEventListener('DOMContentLoaded', render, { once: true });
})();

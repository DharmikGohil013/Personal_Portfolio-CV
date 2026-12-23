const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync('assets/js/analytics-consent.js', 'utf8');
function boot(host, stored = '', pathname = '/') {
  const scripts = [], buttons = [], cookieWrites = [];
  let preference = stored;
  const element = tag => ({ tag, children: [], attrs: {}, append(...children) { this.children.push(...children); },
    setAttribute(k,v) { this.attrs[k]=v; }, addEventListener(k,fn) { this[k]=fn; } });
  const footer = element('footer');
  const document = {
    head: { appendChild(s) { scripts.push(s.src); } }, body: element('body'),
    createElement(tag) { const e = element(tag); if(tag==='button') buttons.push(e); return e; },
    querySelector() { return footer; }, get cookie() { return '_ga=1; other=2; _ga_AB123=3'; },
    set cookie(v) { cookieWrites.push(v); }
  };
  const window={};
  vm.runInNewContext(source, {window,document,location:{hostname:host,pathname},localStorage:{getItem(){return preference},setItem(k,v){preference=v}}});
  return {scripts, buttons, cookieWrites, window, preference:()=>preference};
}
const url='https://www.googletagmanager.com/gtm.js?id=GTM-TJ67XB5B';
const disabled='ga-disable-G-KHJXN2DGEE';
const fresh=boot('dharmikgohil.xyz');
assert.equal(fresh.scripts.length,0);
assert.equal(fresh.window[disabled],true);
assert.equal(fresh.window.dataLayer[0][2].analytics_storage,'denied');
fresh.buttons[0].click();
assert.deepEqual(fresh.scripts,[url]);
assert.equal(fresh.window[disabled],false);
assert.equal(fresh.preference(),'allow');
assert.equal(fresh.window.dataLayer[1][2].analytics_storage,'granted');
assert.equal(fresh.window.dataLayer[1][2].ad_user_data,'denied');
assert.equal(fresh.window.dataLayer[2].event,'gtm.js');
fresh.buttons[0].click();
assert.equal(fresh.scripts.length,1);
fresh.buttons[1].click();
assert.equal(fresh.window[disabled],true);
assert.equal(fresh.preference(),'deny');
assert.ok(fresh.cookieWrites.every(c=>c.startsWith('_ga')));
fresh.buttons[0].click();
assert.equal(fresh.scripts.length,1);
assert.deepEqual(boot('dharmikgohil.xyz','allow').scripts,[url]);
assert.equal(boot('dharmikgohil.xyz','deny').scripts.length,0);
for(const host of ['localhost','dharmikgohil.fun','dharmikgohil.art','preview.example']) {
  const preview=boot(host,'allow'); preview.buttons[0].click(); assert.equal(preview.scripts.length,0); assert.equal(preview.window[disabled],true);
}
assert.equal(boot('dharmikgohil.xyz','allow','/protected-access.html').scripts.length,0);
console.log('PASS: opt-in, withdrawal, repeat consent, persisted choices, host isolation, advertising denied');

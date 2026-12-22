/* Keyboard/touch parity for the existing editorial navigation. */
(() => {
  const dropdowns = [...document.querySelectorAll('.masthead .nav-dropdown')];
  const setOpen = (item, open) => {
    item.classList.toggle('is-open', open);
    item.classList.toggle('is-dismissed', !open);
    item.querySelector('button.dropdown-trigger')?.setAttribute('aria-expanded', String(open));
  };
  dropdowns.forEach(item => {
    const trigger = item.querySelector('button.dropdown-trigger');
    if (!trigger) return;
    trigger.addEventListener('click', () => {
      const next = trigger.getAttribute('aria-expanded') !== 'true';
      dropdowns.forEach(other => setOpen(other, other === item && next));
    });
    item.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') setOpen(item, true); });
    item.addEventListener('pointerleave', event => { if (event.pointerType === 'mouse' && !item.contains(document.activeElement)) setOpen(item, false); });
    item.addEventListener('focusout', event => { if (!item.contains(event.relatedTarget)) setOpen(item, false); });
    item.addEventListener('keydown', event => {
      if (event.key === 'Escape') { setOpen(item, false); trigger.focus(); }
      if (event.key === 'ArrowDown' && event.target === trigger) {
        event.preventDefault(); setOpen(item, true); item.querySelector('.dropdown-content a')?.focus();
      }
    });
  });
  document.addEventListener('click', event => { dropdowns.forEach(item => { if (!item.contains(event.target)) setOpen(item, false); }); });
  const drawer = document.getElementById('mobileDrawer');
  drawer?.addEventListener('keydown', event => {
    if (event.key !== 'Tab' || !drawer.classList.contains('open')) return;
    const controls = [...drawer.querySelectorAll('a[href],button:not([disabled])')].filter(el => el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden');
    const first = controls[0], last = controls[controls.length - 1];
    if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last?.focus(); }
    else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first?.focus(); }
  });
})();

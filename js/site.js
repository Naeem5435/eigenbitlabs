'use strict';

// Preserve links shared before the change to separate pages.
const legacy = { '#about': 'about.html', '#contact': 'contact.html', '#process': 'services.html#process' };
if (document.querySelector('.hero') && Object.hasOwn(legacy, location.hash)) {
  location.replace(legacy[location.hash]);
}

const menu = document.querySelector('.toggle');
const header = menu.closest('header');
const mobile = matchMedia('(max-width: 760px)');
function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  header.classList.toggle('open', open);
}
menu.hidden = false;
header.classList.add('interactive');
menu.addEventListener('click', () => setMenu(!header.classList.contains('open')));
// Keep the tab order in sync with the position of the menu on narrow screens.
const nav = header.querySelector('nav');
function placeMenu() {
  setMenu(false);
  if (mobile.matches) menu.after(nav);
  else header.querySelector('.brand').after(nav);
}
mobile.addEventListener('change', placeMenu);
placeMenu();
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && header.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});
document.addEventListener('click', e => {
  if (!header.contains(e.target) || e.target.closest('a')) setMenu(false);
});
header.addEventListener('focusout', e => {
  if (e.relatedTarget && !header.contains(e.relatedTarget)) setMenu(false);
});
const filters = document.querySelector('.filters');
if (filters) {
  const tabs = [...filters.querySelectorAll('button')];
  const cards = [...document.querySelectorAll('.card')];
  function update() {
    const hash = location.hash.slice(1);
    const category = tabs.some(tab => tab.dataset.filter === hash) ? hash : 'all';
    tabs.forEach(tab => tab.setAttribute('aria-pressed', String(tab.dataset.filter === category)));
    cards.forEach(card => { card.hidden = category !== 'all' && card.dataset.group !== category; });
    const count = cards.filter(card => !card.hidden).length;
    document.getElementById('result-count').textContent = count + (count === 1 ? ' project' : ' projects');
  }
  tabs.forEach(tab => tab.addEventListener('click', () => { location.hash = tab.dataset.filter; }));
  window.addEventListener('hashchange', update);
  filters.hidden = false;
  update();
}

const copy = document.getElementById('copy');
if (copy && navigator.clipboard) {
  copy.hidden = false;
  let timeout;
  copy.addEventListener('click', async () => {
    const link = copy.previousElementSibling;
    const status = document.getElementById('copy-status');
    clearTimeout(timeout);
    try {
      await navigator.clipboard.writeText(link.textContent);
      copy.classList.add('copied');
      status.textContent = 'Email copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(link);
      getSelection().removeAllRanges();
      getSelection().addRange(range);
      status.textContent = 'Address selected. Use Copy.';
    }
    timeout = setTimeout(() => { copy.classList.remove('copied'); status.textContent = ''; }, 2500);
  });
}

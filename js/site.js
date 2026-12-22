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
    const visible = cards.filter(card => !card.hidden);
    const count = visible.length;
    cards.forEach(card => card.classList.toggle('featured', card === visible[0] && count % 2 === 1));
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

// Store an explicit choice, otherwise follow the device's appearance.
const theme = document.querySelector('.theme');
const preference = matchMedia('(prefers-color-scheme: dark)');
function applyTheme(mode) {
  document.documentElement.dataset.theme = mode;
  theme.setAttribute('aria-pressed', String(mode === 'dark'));
  theme.title = mode === 'dark' ? 'Switch to light mode' : 'Switch to dark mode';
}
theme.hidden = false;
applyTheme(document.documentElement.dataset.theme);
theme.addEventListener('click', () => {
  const mode = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(mode);
  try { localStorage.setItem('eigenbit-theme', mode); } catch {}
});
function syncTheme() {
  let mode;
  try { mode = localStorage.getItem('eigenbit-theme'); } catch {}
  applyTheme(mode || (preference.matches ? 'dark' : 'light'));
}
preference.addEventListener('change', syncTheme);
window.addEventListener('storage', syncTheme);
window.addEventListener('pageshow', syncTheme);

// Keep a direct image link as the fallback for browsers without dialog support.
const viewer = document.querySelector('.viewer');
if (viewer && viewer.showModal) {
  const trigger = document.querySelector('.case-body figure a');
  const pan = viewer.querySelector('.pan');
  const image = viewer.querySelector('img');
  const zoom = viewer.querySelector('.zoom');
  function setZoom(on, x = .5, y = .5) {
    pan.classList.toggle('zoomed', on);
    zoom.setAttribute('aria-label', on ? 'Zoom out' : 'Zoom in');
    if (on) {
      pan.scrollLeft = x * pan.scrollWidth - pan.clientWidth / 2;
      pan.scrollTop = y * pan.scrollHeight - pan.clientHeight / 2;
    }
  }
  trigger.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    setZoom(false);
    viewer.showModal();
    pan.scrollTo(0, 0);
  });
  zoom.addEventListener('click', () => setZoom(!pan.classList.contains('zoomed')));
  image.addEventListener('click', e => {
    setZoom(!pan.classList.contains('zoomed'), e.offsetX / image.width, e.offsetY / image.height);
  });
  viewer.querySelector('.dismiss').addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', e => { if (e.target === viewer) viewer.close(); });
}

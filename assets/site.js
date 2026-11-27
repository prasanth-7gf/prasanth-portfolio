const themeButton = document.querySelector('.theme-button');
const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
function savedTheme() {
  try { return localStorage.getItem('portfolio-theme'); } catch { return null; }
}
function applyTheme(value) {
  document.documentElement.dataset.theme = value;
  themeButton.setAttribute('aria-pressed', String(value === 'dark'));
}
function syncTheme() {
  const value = savedTheme();
  applyTheme(['dark', 'light'].includes(value) ? value : (systemTheme.matches ? 'dark' : 'light'));
}
syncTheme();
themeButton.addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(next);
  try { localStorage.setItem('portfolio-theme', next); } catch { /* In-memory selection still works. */ }
});
systemTheme.addEventListener('change', syncTheme);
window.addEventListener('storage', e => { if (e.key === 'portfolio-theme') syncTheme(); });

const disclosures = [...document.querySelectorAll('.disclose')];
function setMenu(button, open) {
  button.setAttribute('aria-expanded', String(open));
  document.getElementById(button.getAttribute('aria-controls')).hidden = !open;
}
function closeMenus(except) {
  disclosures.filter(button => button !== except).forEach(button => setMenu(button, false));
}
disclosures.forEach(button => {
  button.addEventListener('click', () => {
    const open = button.getAttribute('aria-expanded') === 'false';
    closeMenus(button);
    setMenu(button, open);
  });
  button.parentElement.addEventListener('focusout', e => {
    if (!button.parentElement.contains(e.relatedTarget)) setMenu(button, false);
  });
});
document.addEventListener('click', e => { if (!e.target.closest('.nav-item')) closeMenus(); });
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  const open = disclosures.find(button => button.getAttribute('aria-expanded') === 'true');
  if (open) { setMenu(open, false); open.focus(); }
});

const filters = document.querySelector('[data-filters]');
if (filters) {
  filters.hidden = false;
  const search = document.getElementById('search'), category = document.getElementById('category');
  const cards = [...document.querySelectorAll('.study')];
  function filterStudies() {
    const words = search.value.toLowerCase().trim().split(/\s+/);
    let count = 0;
    for (const card of cards) {
      const text = (card.textContent + ' ' + card.dataset.keywords).toLowerCase();
      card.hidden = (category.value && category.value !== card.dataset.category) || !words.every(word => text.includes(word));
      if (!card.hidden) count++;
    }
    document.getElementById('result').textContent = count + (count === 1 ? ' case study' : ' case studies');
    document.getElementById('no-results').hidden = count > 0;
  }
  search.addEventListener('input', filterStudies);
  category.addEventListener('change', filterStudies);
  document.querySelector('.reset').addEventListener('click', () => {
    search.value = ''; category.value = ''; filterStudies(); search.focus();
  });
  filterStudies();
}

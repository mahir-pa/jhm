const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#site-nav');

function closeMenu() {
  menu.setAttribute('aria-expanded', 'false');
  nav.removeAttribute('data-open');
}
menu.addEventListener('click', () => {
  const opening = menu.getAttribute('aria-expanded') !== 'true';
  menu.setAttribute('aria-expanded', String(opening));
  nav.toggleAttribute('data-open', opening);
});
document.addEventListener('click', event => {
  if (!event.target.closest('.site-header')) {
    closeMenu();
    document.querySelector('.nav-more').open = false;
  }
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  const wasOpen = menu.getAttribute('aria-expanded') === 'true';
  closeMenu();
  const details = document.querySelector('.nav-more');
  if (details.open) {
    details.open = false;
    details.querySelector('summary').focus();
  } else if (wasOpen) menu.focus();
});
nav.addEventListener('click', event => {
  if (event.target.closest('a')) closeMenu();
});
matchMedia('(min-width: 801px)').addEventListener('change', closeMenu);

const filters = [...document.querySelectorAll('[data-filter]')];
filters.forEach(button => button.addEventListener('click', () => {
  const category = button.dataset.filter;
  let count = 0;
  filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  document.querySelectorAll('[data-category]').forEach(project => {
    project.hidden = category !== 'all' && project.dataset.category !== category;
    if (!project.hidden) count++;
  });
  document.querySelector('#filter-status').textContent = count + ' projects shown';
}));

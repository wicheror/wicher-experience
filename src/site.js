'use strict';

// Every page and project remains readable when JavaScript is unavailable.
const menuButton = document.querySelector('.menu-toggle');
const mobileNav = document.querySelector('#mobile-nav');
if (menuButton && mobileNav) {
  mobileNav.hidden = true;
  menuButton.hidden = false;
}
function closeMenu() {
  if (!menuButton || !mobileNav) return;
  menuButton.setAttribute('aria-expanded', 'false');
  mobileNav.hidden = true;
}
menuButton?.addEventListener('click', () => {
  const expanded = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!expanded));
  mobileNav.hidden = expanded;
});
mobileNav?.querySelectorAll('a').forEach(a => a.addEventListener('click', closeMenu));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menuButton?.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    menuButton.focus();
  }
});
window.matchMedia('(min-width: 801px)').addEventListener('change', event => {
  if (event.matches) closeMenu();
});

const filterContainer = document.querySelector('.filters');
const filters = [...document.querySelectorAll('[data-filter]')];
const projects = [...document.querySelectorAll('.project-card')];
if (filterContainer && filters.length) {
  filterContainer.hidden = false;
  filters.forEach(button => button.addEventListener('click', () => {
    const category = button.dataset.filter;
    document.querySelector('.project-grid').dataset.filter = category;
    filters.forEach(filter => filter.setAttribute('aria-pressed', String(filter === button)));
    projects.forEach(project => {
      project.hidden = category !== 'all' && project.dataset.category !== category;
    });
    const status = document.querySelector('.filter-status');
    status.textContent = `${status.dataset.prefix} ${projects.filter(p => !p.hidden).length}`;
  }));
}

document.querySelectorAll('.copy-email').forEach(button => {
  // Hide this optional action when the browser cannot copy, including some file: contexts.
  if (!navigator.clipboard?.writeText) return;
  button.hidden = false;
  button.addEventListener('click', async () => {
    const status = button.closest('.contact-copy').querySelector('.copy-status');
    try {
      await navigator.clipboard.writeText(button.dataset.email);
      status.textContent = button.dataset.copied;
    } catch {
      status.textContent = button.dataset.error;
    }
  });
});

// Language changes retain the section on the home page; case studies link to their translation.
document.querySelectorAll('.languages a').forEach(anchor => {
  anchor.addEventListener('click', () => {
    if (location.hash && document.querySelector('.hero')) {
      const url = new URL(anchor.href);
      url.hash = location.hash;
      anchor.href = url.href;
    }
  });
});

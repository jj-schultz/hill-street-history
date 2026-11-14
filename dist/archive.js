const filters = [...document.querySelectorAll('[data-filter]')];
const archiveEntries = document.querySelector('#archive-entries');
const entries = [...archiveEntries.querySelectorAll('[data-kind]')];
const notes = [...document.querySelectorAll('[data-context]')];
const archive = document.querySelector('#archive');
const sections = new Set(filters.map(filter => filter.dataset.filter));

entries.sort((a, b) => b.dataset.date.localeCompare(a.dataset.date));
archiveEntries.append(...entries);

function showArchive() {
  const fragment = location.hash.slice(1);
  const category = sections.has(fragment) ? fragment : 'all';

  for (const entry of entries) {
    entry.hidden = category !== 'all' && entry.dataset.kind !== category;
  }

  for (const note of notes) {
    note.hidden = category !== 'all' && note.dataset.context !== category;
  }

  for (const filter of filters) {
    if (filter.dataset.filter === category) filter.setAttribute('aria-current', 'true');
    else filter.removeAttribute('aria-current');
  }

  if (sections.has(fragment)) archive.scrollIntoView();
  else if (fragment) document.getElementById(fragment)?.scrollIntoView();
}

window.addEventListener('hashchange', showArchive);
showArchive();

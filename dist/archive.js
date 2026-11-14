const archive = document.querySelector('#archive');
const archiveEntries = document.querySelector('#archive-entries');
const entries = [...archiveEntries.querySelectorAll('[data-kind]')];
const notes = [...document.querySelectorAll('[data-context]')];
const categories = new Set(['all', ...entries.map(entry => entry.dataset.kind)]);
const decadeList = document.querySelector('#decade-links');
const decadeLinks = new Map();

entries.sort((a, b) => a.dataset.date.localeCompare(b.dataset.date));
archiveEntries.append(...entries);

for (const entry of entries) {
  const date = entry.querySelector('.entry-date');
  const heading = entry.querySelector('h3, figcaption strong, figcaption');
  const decade = Math.floor(Number(entry.dataset.date.slice(0, 4)) / 10) * 10;
  const decadeId = `decade-${decade}`;

  if (!entry.id) {
    const slug = (heading?.textContent || entry.dataset.date)
      .toLowerCase()
      .normalize('NFKD')
      .replace(/\p{M}/gu, '')
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-|-$/g, '');
    const base = `entry-${slug}`;
    let id = base;
    for (let suffix = 2; document.getElementById(id); suffix += 1) id = `${base}-${suffix}`;
    entry.id = id;
  }

  const permalink = document.createElement('a');
  permalink.href = `#${entry.id}`;
  permalink.textContent = date.textContent;
  if (heading) permalink.setAttribute('aria-label', `${date.textContent} — ${heading.textContent.trim()}`);
  date.replaceChildren(permalink);

  if (!decadeLinks.has(decadeId)) {
    const item = document.createElement('li');
    const link = document.createElement('a');
    link.href = `#${decadeId}`;
    link.textContent = `${decade}s`;
    item.append(link);
    decadeList.append(item);
    date.id = decadeId;
    decadeLinks.set(decadeId, link);
  }
}

function showArchive() {
  const fragment = location.hash.slice(1);
  const category = categories.has(fragment) ? fragment : 'all';

  for (const entry of entries) {
    entry.hidden = category !== 'all' && entry.dataset.kind !== category;
  }

  for (const note of notes) {
    note.hidden = category !== 'all' && note.dataset.context !== category;
  }

  for (const [id, link] of decadeLinks) {
    if (id === fragment) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }

  if (categories.has(fragment)) archive.scrollIntoView();
  else if (fragment) document.getElementById(fragment)?.scrollIntoView();
}

window.addEventListener('hashchange', showArchive);
showArchive();

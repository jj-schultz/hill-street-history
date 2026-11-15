const archive = document.querySelector('#archive');
const archiveEntries = document.querySelector('#archive-entries');
const entries = [...archiveEntries.querySelectorAll('[data-kind]')];
const notes = [...document.querySelectorAll('[data-context]')];
const categories = new Set(['all', ...entries.map(entry => entry.dataset.kind)]);
const decadeList = document.querySelector('#decade-links');
const decadeLinks = new Map();
const chapters = new Map(
  [...archiveEntries.querySelectorAll('.archive-decade')].map(chapter => [chapter.id, chapter])
);

entries.sort((a, b) => a.dataset.date.localeCompare(b.dataset.date));

for (const entry of entries) {
  const date = entry.querySelector('.entry-date');
  const heading = entry.querySelector('h3, h4, figcaption strong') ?? entry.querySelector('figcaption');
  const decade = Math.floor(Number(entry.dataset.date.slice(0, 4)) / 10) * 10;
  const decadeId = `decade-${decade}`;

  let chapter = chapters.get(decadeId);
  if (!chapter) {
    chapter = document.createElement('section');
    chapter.className = 'archive-decade';
    chapter.id = decadeId;
    const title = document.createElement('h3');
    title.id = `heading-${decade}`;
    title.textContent = `${decade}s`;
    chapter.setAttribute('aria-labelledby', title.id);
    chapter.append(title);
    chapters.set(decadeId, chapter);
  }
  chapter.append(entry);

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
    decadeLinks.set(decadeId, link);
  }
}

archiveEntries.append(...[...chapters.values()].sort((a, b) => a.id.localeCompare(b.id)));

const cultureBookmarks = new Set([
  'entry-artists-television-access-valencia',
  'entry-atmosphere-films-at-viracocha',
  'entry-captured-accidents-valencia-street-live',
  'entry-chuck-prophet-live-at-make-out-room',
  'entry-con-brio-films-at-viracocha',
  'entry-crackers-at-la-rondalla',
  'entry-devs-at-21st-and-san-carlos',
  'entry-erin-brazill-films-at-viracocha',
  'entry-forever-drag-at-22nd-and-valencia',
  'entry-hbo-looking-valencia',
  'entry-ill-be-around-at-artists-television-access',
  'entry-it-came-from-aquarius-records',
  'entry-live-at-radio-valencia',
  'entry-madeline-tasquin-live-at-viracocha',
  'entry-new-mission-opening-night',
  'entry-new-monsoon-at-12-galaxies',
  'entry-noh-mercy-at-992-valencia',
  'entry-old-wives-tales-valencia',
  'entry-shit-and-champagne-on-mission',
  'entry-sony-balls-at-hill-and-sanchez',
  'entry-susan-cervantes-coffee-dons-mural',
  'entry-tales-of-the-city-valencia',
  'entry-the-invite-at-make-out-room',
  'entry-tom-heyman-the-mission-is-on-fire',
  'entry-valencia-tool-and-die',
  'entry-wolf-larsen-films-at-viracocha',
  'entry-writers-with-drinks-at-make-out-room',
  'entry-york-street-collective-at-lucca-ravioli',
]);

function showArchive() {
  const fragment = location.hash.slice(1);
  if (cultureBookmarks.has(fragment)) {
    location.replace('culture.html' + location.hash);
    return;
  }
  const category = categories.has(fragment) ? fragment : 'all';

  for (const entry of entries) {
    entry.hidden = category !== 'all' && entry.dataset.kind !== category;
  }

  for (const chapter of chapters.values()) {
    chapter.hidden = !chapter.querySelector('article:not([hidden])');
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

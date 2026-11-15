const archive = document.querySelector('#archive');
const archiveEntries = document.querySelector('#archive-entries');
const entries = [...archiveEntries.querySelectorAll('[data-kind]')];
const categories = new Set(['all', ...entries.map(entry => entry.dataset.kind)]);
const decadeList = document.querySelector('#decade-links');
const decadeNavigation = decadeList.parentElement;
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

const orderedChapters = [...chapters.values()].sort((a, b) => a.id.localeCompare(b.id));
archiveEntries.append(...orderedChapters);

let currentDecadeLink;
let decadeUpdateFrame = 0;

function updateCurrentDecade() {
  decadeUpdateFrame = 0;
  const topPadding = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop);
  const readingLine = Math.min(topPadding + 1, window.innerHeight - 1);
  let currentChapter;

  for (const chapter of orderedChapters) {
    if (chapter.hidden) continue;
    if (currentChapter && chapter.getBoundingClientRect().top > readingLine) break;
    currentChapter = chapter;
  }

  const nextLink = decadeLinks.get(currentChapter?.id);
  if (nextLink === currentDecadeLink) return;
  currentDecadeLink?.removeAttribute('aria-current');
  currentDecadeLink = nextLink;
  if (!nextLink) return;
  nextLink.setAttribute('aria-current', 'location');

  // Scroll the decade column without moving the article the reader is viewing.
  const rail = decadeNavigation.getBoundingClientRect();
  const link = nextLink.getBoundingClientRect();
  if (link.top < rail.top) decadeNavigation.scrollTop += link.top - rail.top;
  else if (link.bottom > rail.bottom) decadeNavigation.scrollTop += link.bottom - rail.bottom;
}

function scheduleDecadeUpdate() {
  if (!decadeUpdateFrame) decadeUpdateFrame = requestAnimationFrame(updateCurrentDecade);
}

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

  for (const chapter of orderedChapters) {
    chapter.hidden = !chapter.querySelector('article:not([hidden])');
  }

  if (categories.has(fragment)) archive.scrollIntoView();
  else if (fragment) document.getElementById(fragment)?.scrollIntoView();
  scheduleDecadeUpdate();
}

window.addEventListener('hashchange', showArchive);
window.addEventListener('scroll', scheduleDecadeUpdate, { passive: true });
window.addEventListener('resize', scheduleDecadeUpdate);
const layoutObserver = new ResizeObserver(scheduleDecadeUpdate);
layoutObserver.observe(archiveEntries);
layoutObserver.observe(document.querySelector('.mast'));
showArchive();

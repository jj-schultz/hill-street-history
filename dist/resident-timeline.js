const unitFilters = [...document.querySelectorAll('.timeline-legend button')];
const timelineRows = [...document.querySelectorAll('#resident-timeline-rows > li')];
const timelineStatus = document.getElementById('resident-timeline-status');
const residentStories = [...document.querySelectorAll('.archive-view > article')]
  .filter(story => timelineRows.some(row => row.querySelector('a').hash === `#${story.id}`));
const earlierHistoryHeading = document.querySelector('.archive-view > .view-section-title');
const earlierHistory = [];
for (let element = earlierHistoryHeading; element; element = element.nextElementSibling) {
  earlierHistory.push(element);
}

function toggleUnitFilter(event) {
  const filter = event.currentTarget;
  const wasPressed = filter.getAttribute('aria-pressed') === 'true';
  filter.setAttribute('aria-pressed', String(!wasPressed));

  const selectedUnits = new Set(
    unitFilters.filter(button => button.getAttribute('aria-pressed') === 'true')
      .map(button => button.dataset.unit)
  );
  let visibleCount = 0;

  for (const row of timelineRows) {
    row.hidden = selectedUnits.size > 0 && !selectedUnits.has(row.dataset.unit);
    if (!row.hidden) visibleCount++;
  }

  for (const story of residentStories) {
    story.hidden = selectedUnits.size > 0 && !timelineRows.some(row =>
      row.querySelector('a').hash === `#${story.id}` && selectedUnits.has(row.dataset.unit)
    );
  }

  for (const element of earlierHistory) {
    element.hidden = selectedUnits.size > 0;
  }

  timelineStatus.textContent = selectedUnits.size === 0
    ? `Showing all ${timelineRows.length} timeline entries.`
    : `Showing ${visibleCount} of ${timelineRows.length} timeline entries.`;
}

for (const filter of unitFilters) {
  filter.addEventListener('click', toggleUnitFilter);
  filter.disabled = false;
}

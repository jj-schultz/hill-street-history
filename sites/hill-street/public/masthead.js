const masthead = document.querySelector('.mast');

function updateMastheadHeight() {
  document.documentElement.style.setProperty('--mast-height', `${Math.ceil(masthead.getBoundingClientRect().height)}px`);
}

updateMastheadHeight();
new ResizeObserver(updateMastheadHeight).observe(masthead);

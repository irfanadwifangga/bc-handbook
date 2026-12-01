// Pastikan tabel yang overflow horizontal dapat diakses dengan keyboard.
(() => {
  const sync = () => {
    for (const table of document.querySelectorAll('.sl-markdown-content table')) {
      const overflows = table.scrollWidth > table.clientWidth + 1;
      if (overflows) {
        if (!table.hasAttribute('tabindex')) {
          table.setAttribute('tabindex', '0');
          table.dataset.bcScrollable = 'true';
        }
      } else if (table.dataset.bcScrollable === 'true') {
        table.removeAttribute('tabindex');
        delete table.dataset.bcScrollable;
      }
    }
  };

  let queued = false;
  const schedule = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => {
      queued = false;
      sync();
    });
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', sync);
  } else {
    sync();
  }
  document.addEventListener('astro:page-load', sync);
  window.addEventListener('resize', schedule);
  document.fonts?.ready.then(schedule);
})();

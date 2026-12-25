(function () {
  if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.documentElement.dataset.enter = 'pending';
  }
  // Apply a saved dark theme before the first paint, so the page does not flash white
  try {
    if (localStorage.getItem('theme') === 'dark') document.documentElement.classList.add('dark-mode');
  } catch (e) {}
})();

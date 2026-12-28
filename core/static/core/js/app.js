// Small progressive enhancement: focus the first form field on form pages.
document.addEventListener('DOMContentLoaded', () => {
  const firstInput = document.querySelector('.stack-form input:not([type=hidden])');
  if (firstInput && window.matchMedia('(min-width: 800px)').matches) firstInput.focus({preventScroll: true});
});

/** Recherche explicite, sans action de partage, pour l'interface Hermes. */

const enhanceHermesSearch = () => {
  document.querySelectorAll('.md-search__form').forEach((form) => {
    const input = form.querySelector('.md-search__input');
    const options = form.querySelector('.md-search__options');
    if (!input || form.dataset.hermesSearchEnhanced === 'true') return;

    form.dataset.hermesSearchEnhanced = 'true';
    input.setAttribute('aria-label', 'Rechercher dans le guide');

    const submit = document.createElement('button');
    submit.type = 'button';
    submit.className = 'hermes-search-submit';
    submit.title = 'Rechercher';
    submit.setAttribute('aria-label', 'Rechercher');
    submit.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 3A6.5 6.5 0 0 1 16 9.5c0 1.61-.59 3.09-1.56 4.23l.27.27h.79l5 5-1.5 1.5-5-5v-.79l-.27-.27A6.52 6.52 0 0 1 9.5 16 6.5 6.5 0 0 1 3 9.5 6.5 6.5 0 0 1 9.5 3m0 2C7 5 5 7 5 9.5S7 14 9.5 14 14 12 14 9.5 12 5 9.5 5"/></svg><span>Rechercher</span>';
    submit.addEventListener('click', () => {
      input.focus();
      input.dispatchEvent(new Event('input', { bubbles: true }));
    });

    form.insertBefore(submit, options);

    const syncQueryState = () => {
      form.classList.toggle('hermes-search-has-query', input.value.trim().length > 0);
    };
    input.addEventListener('input', syncQueryState);
    input.addEventListener('change', syncQueryState);
    syncQueryState();
  });
};

document$.subscribe(enhanceHermesSearch);

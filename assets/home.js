// All destinations stay in the HTML. Searching does not send text or fetch files.
(() => {
  const field = document.querySelector('#search');
  const count = document.querySelector('#count');
  const empty = document.querySelector('#empty');
  const tabs = [...document.querySelectorAll('[data-filter]')];
  const normalise = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const cards = [...document.querySelectorAll('#projects > li')].map(node => ({
    node,
    groups: node.dataset.groups.split(' '),
    words: normalise([
      node.querySelector('h2').textContent, node.querySelector('.platform').textContent,
      node.querySelector('p').textContent, node.dataset.terms, node.dataset.repo,
    ].join(' ')),
  }));
  let group = 'all';

  function filter() {
    const words = normalise(field.value).split(' ');
    let visible = 0;
    for (const card of cards) {
      const match = group === 'all' || card.groups.includes(group);
      card.node.hidden = !match || !words.every(word => card.words.includes(word));
      if (!card.node.hidden) visible++;
    }
    count.textContent = `${visible} project${visible === 1 ? '' : 's'}`;
    empty.hidden = visible !== 0;
    for (const tab of tabs) {
      tab.setAttribute('aria-pressed', String(tab.dataset.filter === group));
    }
  }

  for (const tab of tabs) {
    tab.addEventListener('click', () => {
      group = tab.dataset.filter;
      filter();
    });
  }
  field.addEventListener('input', filter);
  document.querySelector('#clear').addEventListener('click', () => {
    field.value = '';
    group = 'all';
    filter();
    field.focus();
  });
  document.querySelector('.search').hidden = false;
  document.querySelector('.filters').hidden = false;
  window.addEventListener('pageshow', filter);
  filter();
})();

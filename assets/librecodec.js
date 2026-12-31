// Everything on these pages works without this file. It adds three small things.
(() => {
  'use strict';

  // The command for PowerShell goes to the clipboard.
  for (const button of document.querySelectorAll('[data-copy]')) {
    button.hidden = false;
    button.addEventListener('click', async () => {
      const label = button.textContent;
      try {
        await navigator.clipboard.writeText(document.getElementById(button.dataset.copy).textContent.trim());
        button.textContent = button.dataset.done;
        setTimeout(() => { button.textContent = label; }, 2000);
      } catch {
        getSelection().selectAllChildren(document.getElementById(button.dataset.copy));
      }
    });
  }

  // The files are shown as Windows sees them alone, then with LibreCodec. The inline script beside them has chosen the first.
  const after = document.getElementById('demo-with');
  if (after && document.documentElement.dataset.demo === 'plays') {
    const timer = setTimeout(() => { after.checked = true; }, 1600);
    for (const input of document.querySelectorAll('.demo-switch input')) {
      input.addEventListener('change', () => clearTimeout(timer), { once: true });
    }
  }

  // Somebody who reads another of our languages is told that the page exists in it.
  const hint = document.getElementById('language-choice') || document.getElementById('hint');
  if (hint) {
    const here = document.documentElement.lang.slice(0, 2);
    const offers = JSON.parse(hint.dataset.offers);
    const wanted = (navigator.languages || [navigator.language]).map((name) => name.slice(0, 2));
    const best = wanted.find((name) => name === here || offers[name]);
    if (best && best !== here) {
      const link = document.createElement('a');
      link.lang = best;
      link.href = offers[best].href;
      link.textContent = offers[best].text;
      hint.querySelector('p').replaceChildren(link);
      hint.hidden = false;
    }
  }
})();

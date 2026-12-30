// The formulas of the calculators for riders. No library, and nothing leaves the page.
(() => {
  'use strict';

  /** Reads a number as it is written in Italian: 1.234,56 or 1234,56, and also 1234.56. */
  function read(text) {
    let clean = String(text).replace(/[^\d.,-]/g, '');
    if (clean.includes(',')) clean = clean.replace(/\./g, '').replace(',', '.');
    else if (/^-?\d{1,3}(\.\d{3})+$/.test(clean)) clean = clean.replace(/\./g, '');
    const value = Number.parseFloat(clean);
    return Number.isFinite(value) && value > 0 ? value : 0;
  }

  /** Regime forfettario: the contributions are taken from the income before the tax is calculated. */
  function withVat({ gross, fuel, rates, taxRate, inpsRate, inpsFixed }) {
    const income = gross * rates.profit;
    const inps = inpsFixed ?? income * inpsRate;
    const tax = Math.max(0, income - inps) * taxRate;
    return { inps, tax, aside: inps + tax, net: gross - fuel - inps - tax };
  }

  /** Prestazione occasionale: a fifth is withheld, and may come back with the tax return. */
  function occasional({ gross, fuel, rates }) {
    const withheld = gross * rates.withholding;
    return { tax: withheld, transfer: gross - withheld, net: gross - withheld - fuel };
  }

  const fuelCost = ({ distance, economy, price }) => (economy > 0 ? (distance / economy) * price : 0);

  if (typeof module !== 'undefined') {
    module.exports = { read, withVat, occasional, fuelCost };
    return;
  }

  const form = document.getElementById('calculator');
  if (!form) return;
  const rates = JSON.parse(form.dataset.rates);
  const kind = form.dataset.kind;
  const store = `rider-${kind}`;
  const money = new Intl.NumberFormat('it-IT', { style: 'currency', currency: 'EUR', useGrouping: 'always' });
  const show = (name, value) => {
    const place = document.querySelector(`[data-out="${name}"]`);
    if (place) place.textContent = typeof value === 'string' ? value : money.format(value);
  };

  function update() {
    const field = (name) => read(form.elements[name]?.value ?? '');
    const electric = form.elements.electric.checked;
    for (const name of ['economy', 'price']) form.elements[name].disabled = electric;

    const gross = field('gross');
    const fuel = electric ? 0 : fuelCost({ distance: field('distance'), economy: field('economy'), price: field('price') });
    let outcome;
    if (kind === 'vat') {
      const choice = form.elements.inps.value;
      document.getElementById('inps-amount').hidden = choice !== 'fixed';
      outcome = withVat({
        gross, fuel, rates,
        taxRate: Number(form.elements.tax.value),
        inpsRate: choice === 'fixed' ? 0 : Number(choice),
        inpsFixed: choice === 'fixed' ? field('inpsFixed') : undefined,
      });
      show('aside', outcome.aside);
      show('inps', outcome.inps);
    } else {
      outcome = occasional({ gross, fuel, rates });
      show('transfer', outcome.transfer);
    }
    show('gross', gross);
    show('fuel', fuel);
    show('tax', outcome.tax);
    show('net', outcome.net);
    show('net-row', outcome.net);

    const hours = field('hours');
    show('hour', hours > 0 && gross > 0 ? `${money.format(outcome.net / hours)} ${form.dataset.perHour}` : '');

    const share = { fuel, inps: outcome.inps ?? 0, tax: outcome.tax, net: Math.max(0, outcome.net) };
    const sum = Object.values(share).reduce((total, value) => total + value, 0) || 1;
    for (const [name, value] of Object.entries(share)) {
      const part = document.querySelector(`.strip .${name}`);
      if (part) part.style.width = `${(value / sum) * 100}%`;
    }

    try {
      const values = {};
      for (const input of form.elements) {
        if (!input.name) continue;
        if (input.type === 'checkbox') values[input.name] = input.checked;
        else if (input.type !== 'radio' || input.checked) values[input.name] = input.value;
      }
      localStorage.setItem(store, JSON.stringify(values));
    } catch { /* Private windows may refuse: the calculator works all the same. */ }
  }

  try {
    const values = JSON.parse(localStorage.getItem(store)) ?? {};
    for (const [name, value] of Object.entries(values)) {
      const input = form.elements[name];
      if (!input) continue;
      if (input.type === 'checkbox') input.checked = value;
      else input.value = value;
    }
  } catch { /* As above. */ }

  form.addEventListener('input', update);
  form.addEventListener('submit', (event) => event.preventDefault());
  form.addEventListener('reset', () => setTimeout(update));
  update();
})();

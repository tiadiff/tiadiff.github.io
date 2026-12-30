// Entirely local helpers. No access to video, sound, controllers or network.
(() => {
  'use strict';

  function toSeconds(value) {
    const parts = /^(\d{1,2}):([0-5]\d):([0-5]\d)$/.exec(value.trim());
    if (!parts || Number(parts[1]) > 23) return null;
    return Number(parts[1]) * 3600 + Number(parts[2]) * 60 + Number(parts[3]);
  }

  function clock(seconds) {
    const units = [Math.floor(seconds / 3600), Math.floor(seconds / 60) % 60, seconds % 60];
    return units.map(value => String(value).padStart(2, '0')).join(':');
  }

  function clip(start, end) {
    const from = toSeconds(start);
    const to = toSeconds(end);
    if (from === null || to === null) {
      return {error: 'Use HH:MM:SS, from 00:00:00 to 23:59:59.', startInvalid: from === null, endInvalid: to === null};
    }
    if (from >= to) {
      return {error: 'End must be later than start.', startInvalid: false, endInvalid: true};
    }
    const scale = Math.ceil(to / 60) * 60;
    return {text: clock(to - from), from: 100 * from / scale, width: 100 * (to - from) / scale};
  }

  function setUpClock(section) {
    const start = section.querySelector('#clip-in');
    const end = section.querySelector('#clip-out');
    const result = section.querySelector('output');
    const range = section.querySelector('.timeline span');
    function update() {
      const plan = clip(start.value, end.value);
      start.setAttribute('aria-invalid', String(Boolean(plan.startInvalid)));
      end.setAttribute('aria-invalid', String(Boolean(plan.endInvalid)));
      range.hidden = Boolean(plan.error);
      result.classList.toggle('invalid', Boolean(plan.error));
      result.textContent = plan.error || `Clip length: ${plan.text}`;
      if (!plan.error) {
        range.style.left = `${plan.from}%`;
        range.style.width = `${plan.width}%`;
      }
    }
    for (const field of [start, end]) field.addEventListener('input', update);
    section.querySelector('#example').addEventListener('click', () => {
      start.value = start.defaultValue;
      end.value = end.defaultValue;
      update();
      start.focus();
    });
    update();
    section.parentElement.querySelector('figcaption').hidden = true;
    section.hidden = false;
  }

  function gainPosition(db) {
    return 50 + (100 * db / 30);
  }

  function setUpPresets(section) {
    const holder = section.parentElement;
    const table = holder.querySelector('#gains');
    const frequencies = Array.from(table.tHead.rows[0].cells).slice(1).map(cell => Number(cell.textContent));
    const selector = section.querySelector('select');
    const presets = new Map();
    for (const row of table.tBodies[0].rows) {
      const gains = Array.from(row.cells).slice(1).map(cell => Number(cell.textContent));
      if (gains.length !== frequencies.length || gains.some(db => !Number.isFinite(db) || Math.abs(db) > 15)) return;
      presets.set(row.cells[0].textContent, gains);
    }
    if (!presets.has('Bass Booster')) return;
    for (const name of presets.keys()) selector.add(new Option(name, name));
    const tracks = frequencies.map(hz => {
      const channel = document.createElement('div');
      const value = document.createElement('b');
      const rail = document.createElement('span');
      const dot = document.createElement('i');
      const label = document.createElement('small');
      label.textContent = hz < 1000 ? String(hz) : `${hz / 1000}k`;
      rail.append(dot);
      channel.append(value, rail, label);
      section.querySelector('.bands').append(channel);
      return {value, dot};
    });
    function showPreset() {
      const values = presets.get(selector.value);
      if (!values) return;
      const list = values.map((gain, index) => {
        const sign = gain > 0 ? '+' : '';
        tracks[index].value.textContent = sign + gain;
        tracks[index].dot.style.bottom = `${gainPosition(gain)}%`;
        return `${frequencies[index]} Hz: ${sign}${gain} dB`;
      });
      section.querySelector('#gain-readout').textContent = `${selector.value}. ${list.join('; ')}.`;
    }
    selector.addEventListener('change', showPreset);
    selector.value = 'Bass Booster';
    showPreset();
    holder.querySelector('img').hidden = true;
    holder.querySelector('figcaption').hidden = true;
    section.hidden = false;
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {toSeconds, clock, clip, gainPosition};
    return;
  }
  const planner = document.querySelector('#clip-clock');
  const presets = document.querySelector('#preset-view');
  if (planner) setUpClock(planner);
  if (presets) setUpPresets(presets);
})();

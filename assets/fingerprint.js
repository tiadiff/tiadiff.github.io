// The browser fingerprint test. It makes the same ID as PrivacyPrint Inspector:
// https://github.com/tiadiff/UserFingerPrint/blob/main/utils/fingerprinting.ts
// Nothing is read before the button is pressed, and nothing is stored or sent.
(() => {
  'use strict';

  // Browsers wrap the name of the same graphics card in different words.
  function cleanName(name) {
    if (!name) return 'unknown_gpu';
    return name.toLowerCase().replace(/angle|direct3d|opengl|[()]/g, '').trim();
  }

  function idSource(device) {
    return [
      `${device.width}x${device.height}`, device.colorDepth,
      cleanName(device.maker), cleanName(device.card),
      device.processors, device.platform, device.timeZone, device.memory || 'mem_na',
    ].join('|||');
  }

  async function visitorId(device) {
    const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(idSource(device)));
    return Array.from(new Uint8Array(bytes), byte => byte.toString(16).padStart(2, '0')).join('');
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {cleanName, idSource, visitorId};
    return;
  }

  function graphicsCard() {
    const gl = document.createElement('canvas').getContext('webgl');
    if (!gl) return ['N/A', 'N/A'];
    const names = gl.getExtension('WEBGL_debug_renderer_info');
    if (!names) return ['Unknown', 'Unknown'];
    return [gl.getParameter(names.UNMASKED_VENDOR_WEBGL), gl.getParameter(names.UNMASKED_RENDERER_WEBGL)];
  }

  function readDevice() {
    const [maker, card] = graphicsCard();
    return {
      width: screen.width, height: screen.height, colorDepth: screen.colorDepth, maker, card,
      processors: navigator.hardwareConcurrency || 1, memory: navigator.deviceMemory,
      platform: navigator.platform || 'unknown',
      timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone,
    };
  }

  const test = document.getElementById('fingerprint');

  function show(device, id) {
    const rows = [
      ['Screen', `${device.width} × ${device.height}, ${device.colorDepth} bit`],
      ['Graphics card', device.card],
      ['Its maker', device.maker],
      ['Logical processors', device.processors],
      ['Memory', device.memory ? `${device.memory} GB, rounded by the browser` : 'Not told by this browser'],
      ['Platform', device.platform],
      ['Time zone', device.timeZone],
    ];
    test.querySelector('#signals').replaceChildren(...rows.map(([label, value]) => {
      const row = document.createElement('div');
      const name = document.createElement('dt');
      const reading = document.createElement('dd');
      name.textContent = label;
      reading.textContent = value;
      row.append(name, reading);
      return row;
    }));
    test.querySelector('#short-id').textContent = id.slice(0, 8);
    test.querySelector('#whole-id').textContent = id;
    test.querySelector('#reading').hidden = false;
  }

  const button = test.querySelector('#show-id');
  button.addEventListener('click', async () => {
    const device = readDevice();
    show(device, await visitorId(device));
    button.textContent = 'Read again';
  });
  test.hidden = false;
})();

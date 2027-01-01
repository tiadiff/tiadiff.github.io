// Header-only inspection. A result is a declaration in a file, never a playback test.
// Brand and sample entry registry: https://mp4ra.org/registered-types/brands and /codecs.
(() => {
  'use strict';

  const HEVC = 'HEVC (H.265)';
  const VIDEO = new Map([
    ['hvc1', HEVC], ['hev1', HEVC], ['dvh1', 'HEVC · Dolby Vision'], ['dvhe', 'HEVC · Dolby Vision'],
    ['avc1', 'H.264 (AVC)'], ['avc3', 'H.264 (AVC)'], ['av01', 'AV1'], ['vp09', 'VP9'],
    ['apco', 'Apple ProRes'], ['apcs', 'Apple ProRes'], ['apcn', 'Apple ProRes'],
    ['apch', 'Apple ProRes'], ['ap4h', 'Apple ProRes'], ['ap4x', 'Apple ProRes']
  ]);
  const MAX_BYTES = 8192;
  const MAX_BOXES = 192;
  const unknown = () => ({kind: 'unknown'});
  class Inconclusive extends Error {}

  function code(data, offset = 0) {
    return String.fromCharCode(...data.subarray(offset, offset + 4));
  }

  function uint(data, offset = 0) {
    return new DataView(data.buffer, data.byteOffset, data.byteLength).getUint32(offset);
  }

  // Only return fixed labels and known identifiers. Never include filenames or arbitrary metadata.
  function imageSignature(data, size) {
    const starts = (...bytes) => bytes.every((value, index) => value === data[index]);
    if (size >= 12 && starts(0xff, 0xd8, 0xff) && data[3] >= 0xc0 && data[3] !== 0xff) {
      return {kind: 'image', format: 'JPEG'};
    }
    if (size >= 33 && starts(137, 80, 78, 71, 13, 10, 26, 10) && uint(data, 8) === 13 && code(data, 12) === 'IHDR') {
      return {kind: 'image', format: 'PNG'};
    }
    if (size >= 13 && ['GIF87a', 'GIF89a'].includes(String.fromCharCode(...data.subarray(0, 6)))) {
      return {kind: 'image', format: 'GIF'};
    }
    if (size >= 20 && code(data) === 'RIFF' && code(data, 8) === 'WEBP' && ['VP8 ', 'VP8L', 'VP8X'].includes(code(data, 12))) {
      const bytes = new DataView(data.buffer, data.byteOffset, data.byteLength).getUint32(4, true);
      if (bytes >= 12 && bytes + 8 <= size) return {kind: 'image', format: 'WebP'};
    }
    if ((size >= 12 && starts(0xff, 0x0a)) ||
        (size >= 20 && starts(0, 0, 0, 12, 74, 88, 76, 32, 13, 10, 135, 10))) {
      return {kind: 'image', format: 'JPEG XL'};
    }
    return null;
  }

  function identifyBrands(data) {
    if (data.length < 8 || data.length % 4) throw new Inconclusive();
    const ids = [code(data)];
    // The second word is a minor version, not another brand.
    for (let offset = 8; offset < data.length; offset += 4) ids.push(code(data, offset));
    const heic = ids.find(tag => ['heic', 'heix', 'hevc', 'hevx'].includes(tag));
    const avif = ids.find(tag => tag === 'avif' || tag === 'avis');
    if (avif && heic) throw new Inconclusive();
    if (avif) return {kind: 'avif', format: 'AVIF', codec: 'AV1', tag: avif};
    if (heic) return {kind: 'heic', format: 'HEIC', codec: HEVC, tag: heic};
    const heif = ids.find(tag => ['mif1', 'mif2', 'msf1'].includes(tag));
    if (heif) return {kind: 'heif', format: 'HEIF', tag: heif};
    if (ids.includes('qt  ')) return {kind: 'container', format: 'MOV'};
    if (ids.some(tag => ['mp41', 'mp42', 'M4V ', 'M4A '].includes(tag))) return {kind: 'container', format: 'MP4'};
    if (ids.some(tag => /^(?:iso[m1-9]|avc1|dash)$/.test(tag))) return {kind: 'container', format: 'ISO BMFF'};
    return null;
  }

  // Each box is bounded by its parent. Seek past mdat, even if the movie index is at the end.
  async function inspect(file, current = () => true) {
    let remaining = MAX_BYTES;
    let boxesLeft = MAX_BOXES;
    const size = file.size;
    if (!Number.isSafeInteger(size) || size < 12) return unknown();

    async function read(offset, count) {
      if (!current() || offset < 0 || count <= 0 || count > remaining || offset > size - count) {
        throw new Inconclusive();
      }
      remaining -= count;
      const data = new Uint8Array(await file.slice(offset, offset + count).arrayBuffer());
      if (data.length !== count) throw new Inconclusive();
      return data;
    }

    async function* boxes(parent) {
      let start = parent.body;
      while (start < parent.end) {
        if (--boxesLeft < 0 || parent.end - start < 8) throw new Inconclusive();
        const header = await read(start, 8);
        const type = code(header, 4);
        let total = uint(header);
        let body = start + 8;
        if (total === 1) {
          if (parent.end - body < 8) throw new Inconclusive();
          const large = await read(body, 8);
          total = uint(large) * 0x100000000 + uint(large, 4);
          body += 8;
        } else if (total === 0) {
          total = size - start;
        }
        if (!Number.isSafeInteger(total) || total < body - start || total > parent.end - start) {
          throw new Inconclusive();
        }
        const end = start + total;
        yield {type, body, end};
        start = end;
      }
    }

    async function child(parent, name) {
      if (!parent) return null;
      for await (const box of boxes(parent)) {
        if (box.type === name) return box;
      }
      return null;
    }

    async function firstVideo(movie, container) {
      for await (const track of boxes(movie)) {
        if (track.type !== 'trak') continue;
        const media = await child(track, 'mdia');
        const handler = await child(media, 'hdlr');
        if (!handler || handler.end - handler.body < 12) continue;
        if (code(await read(handler.body + 8, 4)) !== 'vide') continue;
        // Only the first video track and its first visual sample description, never sound or subtitles.
        const info = await child(media, 'minf');
        const table = await child(info, 'stbl');
        const descriptions = await child(table, 'stsd');
        if (!descriptions || descriptions.end - descriptions.body < 16) return container;
        const prefix = await read(descriptions.body, 8);
        if (prefix[0] !== 0 || uint(prefix, 4) === 0) return container;
        for await (const entry of boxes({body: descriptions.body + 8, end: descriptions.end})) {
          if (entry.end - entry.body < 78 || !VIDEO.has(entry.type)) return container;
          const codec = VIDEO.get(entry.type);
          const kind = codec.startsWith('HEVC') ? 'hevc' : 'video';
          return {kind, format: container.format, codec, tag: entry.type};
        }
        return container;
      }
      return container;
    }

    try {
      const signature = imageSignature(await read(0, Math.min(size, 16)), size);
      if (signature) return signature;
      let declared = null;
      for await (const box of boxes({body: 0, end: size})) {
        if (box.type === 'ftyp') {
          if (declared || box.end - box.body > 2048) return unknown();
          declared = identifyBrands(await read(box.body, box.end - box.body));
          if (!declared) return unknown();
        } else if (declared && declared.kind !== 'container') {
          if (['meta', 'moov'].includes(box.type) && box.end - box.body >= 12) return declared;
        } else if (box.type === 'moov') {
          const video = await firstVideo(box, declared || {kind: 'container', format: 'MP4 / MOV'});
          return (declared || video.codec) ? video : unknown();
        }
      }
      return declared?.kind === 'container' ? declared : unknown();
    } catch (error) {
      return error instanceof Inconclusive ? unknown() : {kind: 'unreadable'};
    }
  }

  const demo = {
    HEIC: {kind: 'heic', format: 'HEIC', codec: HEVC, tag: 'heic'},
    JPEG: {kind: 'image', format: 'JPEG'},
    JXL: {kind: 'image', format: 'JPEG XL'},
    MOV: {kind: 'hevc', format: 'MOV', codec: HEVC, tag: 'hvc1'},
    MP4: {kind: 'video', format: 'MP4', codec: VIDEO.get('avc1'), tag: 'avc1'},
    AV1: {kind: 'video', format: 'MP4', codec: VIDEO.get('av01'), tag: 'av01'}
  };

  // Only a video track should show AV1 playback advice. AVIF photos have their own explanation.
  function topic({kind, format, codec}) {
    if (format === 'JPEG XL') return 'jxl';
    if (kind === 'video' && codec === 'AV1') return 'av1';
    return kind;
  }

  function guides(info) {
    const key = topic(info);
    if (key === 'av1') return ['av1', 'sound'];
    if (key === 'video') return ['sound'];
    if (key === 'heif') return ['heic'];
    return ['heic', 'hevc', 'jxl'].includes(key) ? [key] : [];
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {inspect, guides, topic, demo, MAX_BYTES, MAX_BOXES};
    return;
  }

  const main = document.querySelector('.file-check');
  if (!main || typeof Blob === 'undefined' || typeof Blob.prototype.arrayBuffer !== 'function') return;
  const words = JSON.parse(main.dataset.labels);
  const element = id => document.getElementById(id);
  const field = element('local-file');
  const area = element('drop-area');
  const clear = element('reset-check');
  const finding = element('finding');
  const samples = main.querySelectorAll('[data-example]');
  const steps = main.querySelectorAll('[data-next]');
  let selection = 0;

  function present(info, example) {
    const {kind, format, codec, tag} = info;
    finding.setAttribute('aria-busy', 'true');
    finding.dataset.kind = kind;
    finding.dataset.origin = example ? 'example' : 'selection';
    element('mode').textContent = example ? words.demo : words.actual;
    clear.hidden = Boolean(example);
    element('file-format').textContent = format || words[kind];
    element('encoding').textContent = codec || '';
    const marker = kind === 'hevc' || kind === 'video' ? 'stsd' : 'ftyp';
    element('tag').textContent = tag ? `${marker} · ${tag}` : '';
    element('codec-row').hidden = !codec;
    element('tag-row').hidden = !tag;
    element('reading').textContent = words.advice[topic(info)] || words.advice[kind] || '';
    const next = guides(info);
    for (const step of steps) step.hidden = !next.includes(step.dataset.next);
    for (const sample of samples) {
      sample.setAttribute('aria-pressed', String(sample.dataset.example === example));
    }
    finding.setAttribute('aria-busy', String(kind === 'busy'));
  }

  function example(name) {
    if (!demo[name]) return;
    selection++;
    field.value = '';
    present(demo[name], name);
  }

  async function choose(files) {
    if (!files.length) return;
    const turn = ++selection;
    const file = files.length === 1 ? files[0] : null;
    field.value = '';
    present({kind: 'busy'});
    const answer = file ? await inspect(file, () => selection === turn) : {kind: 'single'};
    if (turn !== selection) return;
    present(answer);
    const rect = finding.getBoundingClientRect();
    if (rect.bottom > innerHeight || rect.top < 0) {
      finding.scrollIntoView({block: 'nearest', behavior: 'instant'});
    }
  }

  // Prevent the browser from navigating to an accidentally dropped file. Only the target accepts files.
  function fileDrag(event) {
    return Array.from(event.dataTransfer?.types || []).includes('Files');
  }
  document.addEventListener('dragover', event => {
    if (fileDrag(event)) event.preventDefault();
  });
  document.addEventListener('drop', event => {
    if (fileDrag(event)) event.preventDefault();
    area.classList.remove('over');
  });
  area.addEventListener('dragover', event => {
    if (!fileDrag(event)) return;
    event.preventDefault();
    event.dataTransfer.dropEffect = 'copy';
    area.classList.add('over');
  });
  area.addEventListener('dragleave', event => {
    if (!area.contains(event.relatedTarget)) area.classList.remove('over');
  });
  area.addEventListener('drop', event => {
    event.preventDefault();
    choose(event.dataTransfer.files);
  });
  field.addEventListener('change', () => choose(field.files));
  clear.addEventListener('click', () => {
    example('HEIC');
    field.focus();
  });
  for (const button of samples) {
    button.addEventListener('click', () => example(button.dataset.example));
  }
  window.addEventListener('pagehide', () => example('HEIC'));
  field.value = '';
  element('fallback').hidden = true;
  element('examples').hidden = false;
  area.hidden = false;
})();

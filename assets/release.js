// The build supplies a complete, verified fallback. Only replace it with a matching, published ZIP.
(() => {
  'use strict';
  const project = 'tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS';
  const api = `https://api.github.com/repos/${project}/releases/latest`;
  const version = /^(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}$/;

  function compare(left, right) {
    const a = left.split('.').map(Number);
    const b = right.split('.').map(Number);
    return a[0] - b[0] || a[1] - b[1] || a[2] - b[2];
  }

  function candidate(info, current) {
    if (info?.draft !== false || info.prerelease !== false || !Array.isArray(info.assets)) return;
    if (typeof info.tag_name !== 'string' || !info.tag_name.startsWith('v')) return;
    const tag = info.tag_name.slice(1);
    if (!version.test(tag) || !version.test(current) || compare(tag, current) < 0) return;
    const date = info.published_at;
    if (typeof date !== 'string' || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$/.test(date)) return;
    if (!Number.isFinite(Date.parse(date)) || new Date(date).toISOString() !== date.slice(0, -1) + '.000Z') return;
    const filename = `HEVC-HEIC-and-More-LibreCodec-${tag}.zip`;
    const url = `https://github.com/${project}/releases/download/v${tag}/${filename}`;
    const matches = info.assets.filter(item => item?.name === filename);
    if (matches.length !== 1) return;
    const file = matches[0];
    if (file.state !== 'uploaded' || file.browser_download_url !== url) return;
    if (!Number.isSafeInteger(file.size) || file.size <= 0) return;
    return {tag, date: date.slice(0, 10), url, bytes: file.size};
  }

  function megabytes(bytes, language = 'en') {
    const tenths = Math.floor((bytes + 50000) / 100000);
    const point = ['en', 'ja', 'ko'].includes(language) ? '.' : ',';
    return `${Math.floor(tenths / 10)}${point}${tenths % 10}`;
  }

  function apply(doc, info) {
    const buttons = [...doc.querySelectorAll('[data-download]')];
    if (!buttons.length) return;
    const item = candidate(info, buttons[0].dataset.download);
    if (!item) return;
    const {tag, url, date, bytes} = item;
    const language = doc.documentElement.lang.slice(0, 2);
    const metadata = [];
    for (const script of doc.querySelectorAll('script[type="application/ld+json"]')) {
      const data = JSON.parse(script.textContent);
      const app = data['@graph']?.find(node => node['@type'] === 'SoftwareApplication' && node.name === 'LibreCodec');
      if (!app) continue;
      Object.assign(app, {
        softwareVersion: tag, datePublished: date, downloadUrl: url, fileSize: `${megabytes(bytes)} MB`
      });
      metadata.push([script, JSON.stringify(data).replaceAll('<', '\\u003c')]);
    }
    for (const button of buttons) {
      button.href = url;
      button.dataset.download = tag;
      button.dataset.bytes = String(bytes);
    }
    for (const place of doc.querySelectorAll('[data-version]')) {
      place.textContent = place.dataset.version.replace('{version}', tag);
    }
    for (const place of doc.querySelectorAll('[data-release-size]')) {
      place.textContent = megabytes(bytes, language);
    }
    for (const [script, updated] of metadata) script.textContent = updated;
  }

  if (typeof module === 'object' && module.exports) {
    module.exports = {candidate, compare, megabytes, apply};
    return;
  }
  if (!document.querySelector('[data-download]') || typeof fetch !== 'function') return;
  const options = {credentials: 'omit', referrerPolicy: 'no-referrer', cache: 'no-store'};
  if (typeof AbortSignal !== 'undefined' && AbortSignal.timeout) options.signal = AbortSignal.timeout(7000);
  fetch(api, options)
    .then(response => response.ok ? response.json() : null)
    .then(info => apply(document, info))
    .catch(() => {}); // Keep the complete static release on network, quota or parsing errors.
})();

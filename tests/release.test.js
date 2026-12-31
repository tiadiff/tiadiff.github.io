const {test} = require('node:test');
const assert = require('node:assert/strict');
const {apply, candidate, compare, megabytes} = require('../assets/release.js');

function record(tag = '0.16.0') {
  const name = `HEVC-HEIC-and-More-LibreCodec-${tag}.zip`;
  return {
    tag_name: 'v' + tag, draft: false, prerelease: false, published_at: '2026-12-31T06:07:08Z',
    assets: [
      {name: name.slice(0, -4) + '-symbols.zip', state: 'uploaded'},
      {name, state: 'uploaded', size: 23450000,
       browser_download_url: `https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/releases/download/v${tag}/${name}`}
    ]
  };
}

function view(lang = 'it') {
  const graph = [{'@type': 'SoftwareApplication', name: 'LibreCodec', softwareVersion: '0.15.0'}, {'@type': 'WebSite'}];
  const fields = {
    '[data-download]': [{dataset: {download: '0.15.0'}, href: 'old'}, {dataset: {download: '0.15.0'}, href: 'old'}],
    '[data-version]': [{dataset: {version: 'Versione {version}'}}],
    '[data-release-size]': [{textContent: '19,2'}],
    'script[type="application/ld+json"]': [{textContent: JSON.stringify({'@graph':graph})}]
  };
  return {fields, documentElement: {lang}, querySelectorAll: name => fields[name]};
}

test('stable versions compare numerically; candidates cannot silently roll back a page', () => {
  assert.ok(compare('0.10.0', '0.9.99') > 0);
  assert.ok(compare('1.0.0', '0.16.0') > 0);
  assert.equal(candidate(record(), '0.16.1'), undefined);
  assert.equal(candidate(record(), '0.16.0').tag, '0.16.0');
  assert.equal(candidate(record('1.0.0'), '0.16.0').tag, '1.0.0');
});

test('malformed, draft, partial or ambiguous responses leave the whole page intact', () => {
  const original = record();
  const changed = [null, {}, {draft:true}, {draft:null}, {prerelease:true}, {tag_name:'v0.16.0-rc.1'},
    {tag_name:'v0.016.0'}, {tag_name:'v1.0.0'}, {published_at:'2026-02-30T00:00:00Z'},
    {assets:[]}, {assets: original.assets.slice(0,1)}, {assets: original.assets.concat(original.assets)}];
  const url = original.assets[1].browser_download_url;
  for (const change of [{state:'new'}, {size:0}, {size:-1}, {size:'12'}, {size:Infinity}, {size:12.5},
    {browser_download_url:url.replace('github.com','example.org')}, {browser_download_url:url + '?other'},
    {browser_download_url:url.replace('v0.16','v0.15')}]) {
    changed.push({assets: [{...original.assets[1], ...change}]});
  }
  for (const item of changed) {
    const doc = view();
    const before = JSON.stringify(doc.fields);
    apply(doc, !item || !Object.keys(item).length ? item : {...original, ...item});
    assert.equal(JSON.stringify(doc.fields), before);
  }
});

test('update every download, localized labels and only the LibreCodec data together', () => {
  const doc = view();
  const release = record();
  apply(doc, release);
  const url = release.assets[1].browser_download_url;
  for (const button of doc.fields['[data-download]']) {
    assert.equal(button.href, url);
    assert.deepEqual(button.dataset, {bytes:'23450000', download:'0.16.0'});
  }
  assert.equal(doc.fields['[data-version]'][0].textContent, 'Versione 0.16.0');
  assert.equal(doc.fields['[data-release-size]'][0].textContent, '23,5');
  const graph = JSON.parse(doc.fields['script[type="application/ld+json"]'][0].textContent)['@graph'];
  assert.deepEqual(graph[0], {'@type':'SoftwareApplication', name:'LibreCodec', softwareVersion:'0.16.0',
    fileSize:'23.5 MB', datePublished:'2026-12-31', downloadUrl:url});
  assert.deepEqual(graph[1], {'@type':'WebSite'});
  release.assets[1].size = 29877700;
  apply(doc, release);
  assert.equal(doc.fields['[data-release-size]'][0].textContent, '29,9');
  apply(doc, record('0.15.0'));
  assert.equal(doc.fields['[data-release-size]'][0].textContent, '29,9');
});

test('catalog and all translations share the same precision', () => {
  for (const language of ['it','de','es','pt','fr','nl','pl']) assert.equal(megabytes(19151025, language), '19,2');
  for (const language of ['en','ko','ja']) assert.equal(megabytes(19151025, language), '19.2');
  assert.equal(megabytes(23350000), '23.4');
  assert.equal(megabytes(23349999), '23.3');
});

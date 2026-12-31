const {test} = require('node:test');
const assert = require('node:assert/strict');
const {cleanName, idSource, visitorId} = require('../assets/fingerprint.js');

const pc = {
  width: 2560, height: 1440, colorDepth: 24, maker: 'Google Inc. (NVIDIA)',
  card: 'ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 (0x00002504) Direct3D11 vs_5_0 ps_5_0, D3D11)',
  processors: 16, memory: 32, platform: 'Win32', timeZone: 'Europe/Rome',
};
const mac = {
  width: 1512, height: 982, colorDepth: 30, maker: 'Apple Inc.', card: 'Apple GPU',
  processors: 8, memory: undefined, platform: 'MacIntel', timeZone: 'America/New_York',
};

test('Same ID as PrivacyPrint Inspector for the same device', async () => {
  // Calculated with generateVisitorId in utils/fingerprinting.ts of tiadiff/UserFingerPrint.
  assert.equal(await visitorId(pc), '0cddd7aa3770e4b36b3532a2f862a4d0823573e079b08d7fd5c502059af45cff');
  assert.equal(await visitorId(mac), '922da0eb447596847ca1eaddb9e3bd19afa63c0c4b2fe7ba91bd999a6fbc5fdf');
});

test('Words of the browser are removed from the graphics card', () => {
  assert.equal(cleanName('ANGLE (Apple, OpenGL)'), 'apple,');
  assert.equal(cleanName(''), 'unknown_gpu');
});

test('Every signal is part of the ID', async () => {
  const original = await visitorId(pc);
  for (const key of Object.keys(pc)) {
    assert.notEqual(await visitorId({...pc, [key]: key === 'maker' || key === 'card' ? 'Other' : 7}), original, key);
  }
  assert.ok(idSource(mac).endsWith('|||mem_na'));
});

// Run with node --test tests/format-check.test.js. All samples here are generated in memory.
const test = require('node:test');
const assert = require('node:assert/strict');
const {inspect, guides, topic, demo, MAX_BYTES, MAX_BOXES} = require('../assets/format-check.js');

function number32(n) {
  const bytes = Buffer.alloc(4);
  bytes.writeUInt32BE(n);
  return bytes;
}

function box(type, ...payload) {
  const contents = Buffer.concat([Buffer.from(type), ...payload]);
  return Buffer.concat([number32(contents.length + 4), contents]);
}

function format(major, ...others) {
  return box('ftyp', Buffer.from(major), number32(0), Buffer.from(others.join('')));
}

function track(handler, ...entries) {
  const types = entries.map(type => box(type, Buffer.alloc(78)));
  const description = box('stsd', number32(0), number32(entries.length), ...types);
  const handle = box('hdlr', Buffer.alloc(8), Buffer.from(handler), Buffer.alloc(12));
  return box('trak', box('mdia', handle, box('minf', box('stbl', description))));
}

const metadata = box('meta', Buffer.alloc(24));
const mp4 = format('isom', 'mp42');
const movie = box('moov', track('vide', 'hvc1'));
const file = (...parts) => new Blob(parts);

test('image brands can be primary or compatible; ignore the minor version', async () => {
  for (const brand of ['heic', 'heix', 'hevc', 'hevx']) {
    const record = await inspect(file(format('mif1', brand), metadata));
    assert.deepEqual(record, {kind:'heic', format:'HEIC', codec:'HEVC (H.265)', tag:brand});
  }
  const generic = box('ftyp', Buffer.from('mif1heic'));
  assert.deepEqual(await inspect(file(generic, metadata)), {kind:'heif', format:'HEIF', tag:'mif1'});
  assert.equal((await inspect(file(format('avif', 'mif1'), metadata))).codec, 'AV1');
  assert.equal((await inspect(file(format('avis'), metadata))).kind, 'avif');
  assert.equal((await inspect(file(format('avif', 'heic'), metadata))).kind, 'unknown');
});

test('the file name and MIME type are not used', async () => {
  const photo = new Blob([format('heic'), metadata], {type:'image/jpeg'});
  photo.name = 'not-trusted.jpg';
  assert.equal((await inspect(photo)).format, 'HEIC');
  assert.equal((await inspect(file(Buffer.from('a name like movie.hevc is not a header')))).kind, 'unknown');
});

test('recognise common image signatures, including both JPEG XL representations', async () => {
  const formats = [
    ['ffd8ffe0', 'JPEG'], ['89504e470d0a1a0a0000000d49484452', 'PNG'], ['474946383961', 'GIF'],
    ['524946461c0000005745425056503858', 'WebP'], ['ff0a', 'JPEG XL'],
    ['0000000c4a584c200d0a870a', 'JPEG XL']
  ];
  for (const [prefix, expected] of formats) {
    const result = await inspect(file(Buffer.from(prefix,'hex'), Buffer.alloc(64)));
    assert.equal(result.format, expected);
  }
});

test('look at a video description, not the container brand or words in mdat', async () => {
  const media = box('mdat', Buffer.from('hvc1 av01 hev1 heic'));
  const audio = track('soun', 'mp4a');
  const video = track('vide', 'avc1');
  const result = await inspect(file(mp4, media, box('moov', audio, video)));
  assert.equal(result.codec, 'H.264 (AVC)');
  assert.equal(result.format, 'MP4');
  assert.equal((await inspect(file(mp4, media, box('moov', audio)))).kind, 'container');
  assert.equal((await inspect(file(format('qt  '), movie, media))).format, 'MOV');
});

test('only report the first entry of the first video track', async () => {
  const multiple = box('moov', track('vide','av01','hvc1'),track('vide','avc1'));
  assert.equal((await inspect(file(mp4, multiple))).codec, 'AV1');
  const unsupported = box('moov', track('vide','othr'),track('vide','hvc1'));
  assert.deepEqual(await inspect(file(mp4, unsupported)), {kind:'container',format:'MP4'});
});

test('recognise commonly used video sample entries', async () => {
  const tags = new Map([
    ['hev1','HEVC (H.265)'], ['hvc1','HEVC (H.265)'], ['avc3','H.264 (AVC)'],
    ['av01','AV1'], ['apch','Apple ProRes'], ['ap4h','Apple ProRes'], ['vp09','VP9'],
    ['dvhe','HEVC · Dolby Vision']
  ]);
  for (const [tag, codec] of tags) {
    const info = await inspect(file(mp4, box('moov',track('vide',tag))));
    assert.equal(info.codec, codec);
    assert.equal(info.tag, tag);
  }
});

test('jump over a 64-bit media box to a trailing movie header without loading its content', async () => {
  const length = 5 * 1024 ** 3;
  const largeSize = Buffer.alloc(8);
  largeSize.writeBigUInt64BE(BigInt(length));
  const prefix = Buffer.concat([mp4,number32(1),Buffer.from('mdat'),largeSize]);
  const offset = mp4.length + length;
  let requested = 0;
  const sparseFile = {
    size: offset + movie.length,
    slice(from, end) {
      requested += end - from;
      if (end <= prefix.length) return file(prefix.subarray(from,end));
      assert.ok(from >= offset && end <= this.size);
      return file(movie.subarray(from-offset,end-offset));
    }
  };
  assert.equal((await inspect(sparseFile)).codec, 'HEVC (H.265)');
  assert.ok(requested <= MAX_BYTES);
});

test('do not infer a video codec from a truncated box or unsupported file', async () => {
  for (const sample of [file(),file('short'),file(mp4,movie.subarray(0,35)),file(format('heic')),
    file(format('isom'),number32(5),'moov'),file(format('zzzz'),metadata)]) {
    assert.equal((await inspect(sample)).kind, 'unknown');
  }
});

test('bound the number of sections, and handle cancellation and read failures', async () => {
  const long = file(mp4,...Array(MAX_BOXES + 5).fill(box('free')),movie);
  assert.equal((await inspect(long)).kind,'unknown');
  let count = 0;
  const access = {
    size: 500,
    slice() {
      count++;
      throw new Error('Unavailable');
    }
  };
  assert.equal((await inspect(access, () => false)).kind,'unknown');
  assert.equal(count,0);
  assert.equal((await inspect(access)).kind,'unreadable');
  assert.equal(count,1);
});
test('lead from a result to the guides of that format', async () => {
  const jxl = await inspect(file(Buffer.from('ff0a','hex'), Buffer.alloc(64)));
  assert.deepEqual(guides(jxl), ['jxl']);
  const film = tag => inspect(file(mp4, box('moov', track('vide', tag))));
  assert.deepEqual(guides(await film('av01')), ['av1', 'sound']);
  assert.deepEqual(guides(await film('avc1')), ['sound']);
  assert.deepEqual(guides(await film('hvc1')), ['hevc']);
  assert.deepEqual(guides({kind:'heif', format:'HEIF'}), ['heic']);
  // AVIF uses AV1 too, but it is a picture. No guide is better than the wrong one.
  assert.deepEqual(guides({kind:'avif', format:'AVIF', codec:'AV1'}), []);
  for (const kind of ['image', 'container', 'unknown', 'unreadable', 'single', 'busy']) {
    assert.deepEqual(guides({kind}), []);
  }
});


test('all six examples agree with the labels obtained from file headers', async () => {
  const bytes = {
    HEIC: file(format('heic', 'mif1'), metadata),
    JPEG: file(Buffer.from('ffd8ffe0','hex'), Buffer.alloc(48)),
    JXL: file(Buffer.from('ff0a','hex'), Buffer.alloc(48)),
    MOV: file(format('qt  '), box('moov', track('vide', 'hvc1'))),
    MP4: file(mp4, box('moov', track('vide', 'avc1'))),
    AV1: file(mp4, box('moov', track('vide', 'av01')))
  };
  assert.deepEqual(Object.keys(demo), Object.keys(bytes));
  for (const [sample, data] of Object.entries(bytes)) {
    assert.deepEqual(await inspect(data), demo[sample], sample);
  }
});

test('distinguish av01 from avc1 and video AV1 from an AVIF still', async () => {
  assert.equal(topic(demo.AV1), 'av1');
  assert.equal(topic(demo.MP4), 'video');
  assert.equal(topic(demo.JXL), 'jxl');
  assert.equal(topic(demo.JPEG), 'image');
  assert.equal(topic(await inspect(file(format('avif', 'mif1'), metadata))), 'avif');
});

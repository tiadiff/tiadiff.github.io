const {test} = require('node:test');
const assert = require('node:assert/strict');
const {toSeconds, clock, clip, gainPosition} = require('../assets/guide-tools.js');

test('Example, hour boundary and single second', () => {
  assert.equal(clip('00:00:12', '00:00:41').text, '00:00:29');
  assert.equal(clip('0:59:58', '01:00:03').text, '00:00:05');
  assert.equal(clip('23:59:58', '23:59:59').text, '00:00:01');
});

test('Whole-second input matches the two-digit time fields', () => {
  for (const seconds of [0,1,59,60,3599,3600,43201,86399]) {
    assert.equal(toSeconds(clock(seconds)), seconds);
  }
  for (const value of ['','no','00:10','24:00:00','00:60:00','00:00:60','01:00:01.1','-1:00:00']) {
    assert.equal(toSeconds(value), null);
  }
});

test('Incorrect start and end times are marked, not silently rounded', () => {
  assert.ok(clip('not a time','00:00:01').startInvalid);
  assert.ok(clip('00:00:01','00:00:01').endInvalid);
  assert.ok(clip('01:00:00','00:59:59').endInvalid);
  assert.equal(clip('00:00:00','00:01:00').width, 100);
});

test('Gain display spans the documented slider range', () => {
  assert.equal(gainPosition(-15), 0);
  assert.equal(gainPosition(0), 50);
  assert.equal(gainPosition(15), 100);
  assert.ok(gainPosition(-4) < gainPosition(4));
});

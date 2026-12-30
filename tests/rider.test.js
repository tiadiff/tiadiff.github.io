'use strict';

// node --test tests
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { read, withVat, occasional, fuelCost } = require('../assets/rider.js');

const rates = { profit: 0.67, withholding: 0.2 };
const cents = (value) => Math.round(value * 100) / 100;

test('the example of the program for the partita IVA', () => {
  const outcome = withVat({ gross: 246, fuel: 60.07, rates, taxRate: 0.05, inpsRate: 0.2607 });
  assert.equal(cents(outcome.inps), 42.97);
  assert.equal(cents(outcome.tax), 6.09);
  assert.equal(cents(outcome.aside), 49.06);
  assert.equal(cents(outcome.net), 136.87);
});

test('the example of the program for the prestazione occasionale', () => {
  const outcome = occasional({ gross: 169, fuel: 41.18, rates });
  assert.equal(cents(outcome.tax), 33.8);
  assert.equal(cents(outcome.transfer), 135.2);
  assert.equal(cents(outcome.net), 94.02);
});

test('contributions with a fixed amount are taken from the income, and the tax is never negative', () => {
  const outcome = withVat({ gross: 1000, fuel: 0, rates, taxRate: 0.15, inpsRate: 0, inpsFixed: 400 });
  assert.equal(cents(outcome.tax), 40.5);
  assert.equal(cents(outcome.net), 559.5);
  assert.equal(withVat({ gross: 100, fuel: 0, rates, taxRate: 0.15, inpsRate: 0, inpsFixed: 400 }).tax, 0);
});

test('fuel', () => {
  assert.equal(cents(fuelCost({ distance: 1100, economy: 35, price: 1.75 })), 55);
  assert.equal(fuelCost({ distance: 1100, economy: 0, price: 1.75 }), 0);
});

test('numbers as people write them', () => {
  assert.equal(read('1.234,56'), 1234.56);
  assert.equal(read('1234,56'), 1234.56);
  assert.equal(read('1234.56'), 1234.56);
  assert.equal(read('1.234'), 1234);
  assert.equal(read('1,75'), 1.75);
  assert.equal(read('1.75'), 1.75);
  assert.equal(read('€ 600'), 600);
  assert.equal(read(''), 0);
  assert.equal(read('-5'), 0);
  assert.equal(read('abc'), 0);
});

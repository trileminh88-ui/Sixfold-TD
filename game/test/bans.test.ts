import test from 'node:test';
import assert from 'node:assert/strict';
import { banList, familyOf, isBig } from '../src/bans.ts';
import * as E from '../src/engine.ts';
import { TOWERS, UPGRADES } from '../src/towers.ts';

test('the same number draws the same bans, as many as the original', () => {
  assert.deepEqual(banList('off', 7), []);
  assert.equal(banList('double', 7).length, 5);
  assert.deepEqual(banList('double', 7), banList('double', 7));
  assert.equal(banList('all', 7).length, 12);
});

test('every triple that is left can still be built', () => {
  const triples = Object.values(TOWERS).filter((t) => t.elements.length === 3 && t.id.endsWith('1'));
  assert.equal(triples.length, 20);
  for (let seed = 1; seed <= 500; seed++) {
    const out = new Set(banList('all', seed));
    assert.equal(out.size, 12);
    for (const t of triples) {
      if (out.has(familyOf(t.id))) continue;
      assert.ok(Object.keys(UPGRADES).some((from) => UPGRADES[from].includes(t.id) && !out.has(familyOf(from))), `${t.id} seed ${seed}`);
    }
  }
});

test('a banned tower cannot be evolved into', () => {
  const g = E.createGame({ seed: 1, banned: ['kylan'] });
  assert.ok(E.banned(g, 'kylan1'));
  assert.ok(!E.banned(g, 'bachtri1'));
  assert.ok(!E.unlocked(g, 'kylan1'));
});

test('only triples, pure towers and the Periodic Tower are news', () => {
  assert.deepEqual(['giong1', 'periodic', 'L5', 'kylan3', 'L4', 'arrow1', 'nothing'].map(isBig), [true, true, true, false, false, false, false]);
});

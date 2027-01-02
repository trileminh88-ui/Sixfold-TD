import test from 'node:test';
import assert from 'node:assert/strict';
import { ELEMENTS, WAVES_FULL, WAVES_QUICK } from '../src/data.ts';
import { TOWERS, UPGRADES, lineOf, upgradePrice } from '../src/towers.ts';
import * as E from '../src/engine.ts';
import { spots } from './measure.ts';

// buildable cells next to the entrance
const near = spots(6).filter((c) => c.y < 6).sort((a, b) => a.y - b.y || a.x - b.x);
const [A, B, C] = near.map(({ x, y }) => ({ x, y }));

const lines = (n: number) => [...new Set(Object.values(TOWERS).filter((t) => t.elements.length === n && !t.id.includes('-')).map((t) => lineOf(t.id)))];

test('the tree has every tower of the original', () => {
  assert.equal(lines(1).length, 6);
  assert.equal(lines(2).length, 15);
  assert.equal(lines(3).length, 20);
  assert.equal(new Set(lines(3).map((l) => [...TOWERS[`${l}1`].elements].sort().join(''))).size, 20);
  assert.equal(new Set(lines(2).map((l) => [...TOWERS[`${l}1`].elements].sort().join(''))).size, 15);
  assert.equal(WAVES_QUICK.length, 20);
  assert.equal(WAVES_FULL.length, 60);
});

test('every tower can be reached, and upgrades cost more', () => {
  const seen = new Set<string>();
  const walk = (id: string) => {
    for (const next of UPGRADES[id]) {
      assert.ok(upgradePrice(id, next) > 0, `${id} -> ${next}`);
      if (!seen.has(next)) { seen.add(next); walk(next); }
    }
  };
  walk('');
  assert.equal(seen.size, Object.keys(TOWERS).length);
});

test('a double grows from either single, a triple from three doubles that share its elements', () => {
  for (const line of lines(2)) {
    const parents = Object.keys(UPGRADES).filter((id) => UPGRADES[id].includes(`${line}1`));
    assert.deepEqual(parents.sort(), TOWERS[`${line}1`].elements.map((e) => `${e}2`).sort());
    assert.equal(upgradePrice(parents[0], `${line}1`), 200);
  }
  for (const line of lines(3)) {
    const def = TOWERS[`${line}1`];
    const parents = Object.keys(UPGRADES).filter((id) => UPGRADES[id].includes(def.id));
    assert.equal(parents.length, 3, line);
    for (const p of parents) {
      assert.ok(TOWERS[p].elements.every((e) => def.elements.includes(e)), `${p} -> ${line}`);
      assert.equal(upgradePrice(p, def.id), 675);
    }
  }
});

const rich = (config = {}) => {
  const g = E.createGame({ seed: 1, ...config });
  g.gold = 100000;
  for (const e of ELEMENTS) g.levels[e] = 3;
  return g;
};

test('building and upgrading need the element levels', () => {
  const g = E.createGame({ seed: 1 });
  g.gold = 100000;
  assert.equal(E.apply(g, { t: 'build', ...A, id: 'L1' }), false);
  g.levels.L = 1;
  assert.equal(E.apply(g, { t: 'build', ...A, id: 'L1' }), true);
  const t = g.towers[0];
  assert.equal(E.apply(g, { t: 'upgrade', uid: t.uid, id: 'L2' }), true);
  assert.equal(E.apply(g, { t: 'upgrade', uid: t.uid, id: 'hotinh1' }), false);
  g.levels.D = 1;
  assert.equal(E.apply(g, { t: 'upgrade', uid: t.uid, id: 'hotinh1' }), true);
  assert.equal(g.gold, 100000 - 325);
  assert.equal(E.apply(g, { t: 'build', ...B, id: 'periodic' }), false);
});

test('every tower attacks without breaking the game', () => {
  for (const id of Object.keys(TOWERS)) {
    const g = rich();
    const s = TOWERS[id].skill;
    g.towers.push({ uid: g.nextId++, x: C.x, y: C.y, id, cooldown: 0, oldSpend: 0, newSpend: 0, target: 0, stacks: 0, count: 0, power: 0, ability: 0, ammo: s?.t === 'reload' ? s.shots : 0, moveWait: 0 });
    // a buff or clone tower needs a neighbour to work on
    assert.ok(E.apply(g, { t: 'build', ...A, id: 'arrow1' }));
    E.apply(g, { t: 'start' });
    for (let i = 0; i < 300; i++) E.step(g);
    assert.ok((g.dealt[lineOf(id)] ?? 0) > 0, `${id} did no damage`);
    assert.ok(g.creeps.every((c) => Number.isFinite(c.hp) && c.dist >= 0), id);
    assert.ok(Number.isFinite(g.gold), id);
  }
});

test('buffs reach a neighbour and clones copy the best tower', () => {
  for (const [id, check] of [['trauvang1', 'damage'], ['bachxa1', 'speed'], ['hotinh1', 'ghost']] as const) {
    const g = rich();
    E.apply(g, { t: 'build', ...A, id: 'arrow1' });
    E.apply(g, { t: 'build', ...B, id: 'L1' });
    E.apply(g, { t: 'upgrade', uid: g.towers[1].uid, id: 'L2' });
    E.apply(g, { t: 'upgrade', uid: g.towers[1].uid, id: id.startsWith('bachxa') ? 'hotinh1' : 'L3' });
    g.towers.push({ uid: g.nextId++, x: C.x, y: C.y, id, cooldown: 0, oldSpend: 0, newSpend: 0, target: 0, stacks: 0, count: 0, power: 0, ability: 0, ammo: 0, moveWait: 0 });
    E.apply(g, { t: 'start' });
    E.step(g);
    const strongest = g.towers[1];
    if (check === 'ghost') {
      const ghost = g.towers.find((t) => t.ghost && t.id === strongest.id)!;
      assert.ok(ghost);
      // on a free cell of its own, never on top of a tower
      assert.ok(E.canBuildOn(ghost.x, ghost.y));
      assert.equal(g.towers.filter((t) => t.x === ghost.x && t.y === ghost.y).length, 1);
    }
    else assert.ok(g.towers.some((t) => t[check]), id);
  }
});

test('creep traits of the original', () => {
  const run = (trait: 'revive' | 'shield' | 'fast' | 'heal' | 'decoy') => {
    const g = E.createGame({ seed: 3, length: 'full' });
    g.waves[0] = { armor: 'C', trait };
    E.apply(g, { t: 'start' });
    E.step(g);
    return { g, c: g.creeps[0] };
  };
  let { g, c } = run('revive');
  c.hp = 0;
  E.step(g);
  assert.ok(g.creeps.includes(c) && c.hp > 0 && c.revived);
  ({ g, c } = run('shield'));
  for (let i = 0; i < 400 && c.immune <= g.ticks; i++) E.step(g);
  assert.ok(c.immune > g.ticks);
  ({ g, c } = run('fast'));
  for (let i = 0; i < 100 && c.fast <= g.ticks; i++) E.step(g);
  assert.ok(c.fast > g.ticks);
  ({ g, c } = run('heal'));
  for (let i = 0; i < 20; i++) E.step(g);
  const [a, b] = g.creeps;
  b.hp = 1;
  a.hp = 0;
  E.step(g);
  assert.ok(b.hp > 1);
  ({ g, c } = run('decoy'));
  c.hp -= 1;
  for (let i = 0; i < 500 && !g.creeps.some((x) => x.decoy); i++) E.step(g);
  assert.ok(g.creeps.some((x) => x.decoy));
});

test('the same seed and the same commands give the same game', () => {
  const play = () => {
    const g = E.createGame({ seed: 42, length: 'full', randomElements: true, randomWaves: true });
    const cells = spots(6);
    let x = 0;
    const put = (id: string) => { const { x: cx, y } = cells[x++ % cells.length]; E.apply(g, { t: 'build', x: cx, y, id }); };
    while ((g.phase === 'prep' || g.phase === 'wave') && g.wave <= 14) {
      if (g.phase === 'prep') {
        for (const e of ELEMENTS) if (g.levels[e]) put(`${e}1`);
        put('cannon1');
        E.apply(g, { t: 'start' });
      } else {
        E.step(g);
        if (g.ticks % 400 === 0) put('arrow1');
      }
    }
    return g;
  };
  const a = play(), b = play();
  assert.equal(E.fingerprint(a), E.fingerprint(b));
  const c = E.replay(a.config, JSON.parse(JSON.stringify(a.log)), a.ticks);
  assert.equal(E.fingerprint(c), E.fingerprint(a));
});

test('interest due is what the wave end pays, and says when it is at the limit', () => {
  const g = E.createGame({ seed: 3 });
  assert.deepEqual(E.interestDue(g), { amount: 4, capped: false });
  g.gold = 500;
  assert.deepEqual(E.interestDue(g), { amount: 7, capped: true });
});

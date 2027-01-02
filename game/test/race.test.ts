import test from 'node:test';
import assert from 'node:assert/strict';
import * as E from '../src/engine.ts';
import { RULES } from '../src/data.ts';

const race = (player = 1) => E.createGame({ seed: 11, player, race: true, randomElements: true, randomWaves: true });
const run = (g: E.Game, ticks: number) => { for (let i = 0; i < ticks && E.active(g); i++) E.step(g); };

test('a called wave overlaps the one still on the board, and each keeps its own numbers', () => {
  const g = race();
  g.lives = 1000;
  E.apply(g, { t: 'start' });
  run(g, 100);
  assert.equal(E.apply(g, { t: 'start' }), true);
  assert.deepEqual([g.wave, g.open, g.queued], [2, [1, 2], [2]]);
  run(g, 900);
  assert.deepEqual(new Set(g.creeps.map((c) => c.wave)), new Set([1, 2]));
  assert.equal(E.clearedWaves(g), 0);
  run(g, 100_000);
  assert.equal(g.phase, 'prep');
  assert.equal(E.clearedWaves(g), 2);
});

test('a roll depends on the seat, not on how the fight went; waves are shared; the log replays', () => {
  const games = [race(), race()];
  for (const [i, g] of games.entries()) {
    g.lives = 10_000;
    for (let w = 1; w <= 6; w++) {
      E.apply(g, { t: 'start' });
      run(g, i ? 200 : 60_000);
    }
  }
  assert.equal(games[0].lastSummon, games[1].lastSummon);
  assert.notEqual(games[0].lastSummon, null);
  // eight seats do not all draw the same thing, and all meet the same waves
  const seats = Array.from({ length: 8 }, (_, i) => {
    const s = race(i + 1);
    s.lives = 10_000;
    for (let w = 1; w <= 6; w++) { E.apply(s, { t: 'start' }); run(s, 60_000); }
    return s;
  });
  assert.ok(new Set(seats.map((s) => s.lastSummon)).size > 1);
  assert.equal(new Set(seats.map((s) => JSON.stringify(s.waves))).size, 1);
  const g = race();
  E.apply(g, { t: 'start' });
  run(g, 150);
  E.apply(g, { t: 'start' });
  run(g, 300);
  assert.equal(E.fingerprint(E.replay(g.config, g.log, g.ticks)), E.fingerprint(g));
});

test('solo games still refuse a second wave while one is running', () => {
  const g = E.createGame({ seed: 1 });
  E.apply(g, { t: 'start' });
  assert.equal(E.apply(g, { t: 'start' }), false);
});

test('a watcher who gets the log in pieces sees the same board', () => {
  const g = race();
  g.lives = 10_000;
  g.gold = 500;
  const w = race();
  w.lives = 10_000;
  w.gold = 500;
  let next = 0, cell = 0;
  const free = Array.from({ length: E.COLS * E.ROWS }, (_, i) => [i % E.COLS, Math.floor(i / E.COLS)]).filter(([x, y]) => E.canBuildOn(x, y));
  for (let second = 0; second < 300; second++) {
    if (second % 40 === 0) E.apply(g, { t: 'start' });
    if (second % 25 === 3) E.apply(g, { t: 'build', x: free[cell][0], y: free[cell++][1], id: 'arrow1' });
    const seen = g.log.length, ticks = g.ticks;
    next = E.follow(w, g.log.slice(0, seen), next, ticks);
    run(g, 30);
  }
  next = E.follow(w, g.log, next, g.ticks);
  assert.equal(next, g.log.length);
  assert.equal(E.fingerprint(w), E.fingerprint(g));
});

test('a reloaded page rebuilds the same board from its own commands', () => {
  const config = { difficulty: 'normal', seed: 11, randomElements: true, randomWaves: true, race: true } as const;
  const live = E.createGame(config);
  E.apply(live, { t: 'start' });
  for (let i = 0; i < 300; i++) E.step(live);
  const log = live.log.slice(), ticks = live.ticks;
  // the page goes away for 20 seconds; the second wave falls due after 5 of them
  const back = E.createGame(config);
  E.rejoin(back, log, ticks, 20_000, [-10_000, 5_000]);
  for (let i = 0; i < Math.floor(20 / RULES.tick); i++) {
    if (i === Math.ceil(5 / RULES.tick)) E.apply(live, { t: 'start' });
    E.step(live);
  }
  assert.equal(E.fingerprint(back), E.fingerprint(live));
});

test('a finished board is borne out by its log, and a padded result is not', () => {
  const config = { difficulty: 'normal', seed: 11, randomElements: true, randomWaves: true, race: true } as const;
  const g = E.createGame(config);
  E.apply(g, { t: 'start' });
  for (let i = 0; i < 4000; i++) E.step(g);
  const claim = { ticks: g.ticks, lives: g.lives, gold: g.gold, cleared: E.clearedWaves(g) };
  assert.equal(E.bearsOut(config, g.log, claim), true);
  assert.equal(E.bearsOut(config, g.log, { ...claim, lives: claim.lives + 1 }), false);
  assert.equal(E.bearsOut(config, g.log, { ...claim, gold: claim.gold + 100 }), false);
});

test('the guardian comes out when the break starts, once, and the log still replays', () => {
  const g = race();
  g.lives = 10_000;
  for (let w = 1; w <= 5; w++) {
    assert.equal(E.apply(g, { t: 'break' }), false);
    E.apply(g, { t: 'start' });
    run(g, 100_000);
  }
  assert.equal(E.apply(g, { t: 'break' }), true);
  const rolled = g.lastSummon;
  assert.notEqual(rolled, null);
  assert.deepEqual([g.wave, g.phase], [6, 'prep']);
  assert.equal(g.creeps.filter((c) => c.boss).length, rolled === 'interest' ? 0 : 1);
  assert.equal(E.apply(g, { t: 'break' }), false);
  run(g, 100);
  E.apply(g, { t: 'start' });
  assert.equal(g.lastSummon, rolled);
  assert.ok(g.creeps.filter((c) => c.boss).length <= 1);
  run(g, 200);
  const again = race();
  again.lives = 10_000;
  E.follow(again, g.log, 0, g.ticks);
  assert.equal(E.fingerprint(again), E.fingerprint(g));
});

test('a board still fighting when the break starts gets the same guardian', () => {
  const slow = race(), quick = race();
  for (const g of [slow, quick]) {
    g.lives = 10_000;
    for (let w = 1; w <= 4; w++) { E.apply(g, { t: 'start' }); run(g, 100_000); }
    E.apply(g, { t: 'start' });
  }
  run(slow, 100);
  run(quick, 100_000);
  assert.equal(E.apply(slow, { t: 'break' }), true);
  assert.equal(E.apply(quick, { t: 'break' }), true);
  assert.equal(slow.lastSummon, quick.lastSummon);
  assert.deepEqual([slow.phase, slow.wave], ['wave', 5]);
});

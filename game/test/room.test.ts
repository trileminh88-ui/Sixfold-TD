import test from 'node:test';
import assert from 'node:assert/strict';
import * as R from '../server/room.ts';

const seat = (r: R.Room, name: string, now = 0) => R.join(r, name, null, `tok-${name}`, now) as R.Player;
function race() {
  const r = R.newRoom('ABCDE'), a = seat(r, 'Tri'), b = seat(r, 'An');
  R.ready(r, b.id, true);
  assert.equal(R.start(r, a.id, 7, 1000), true);
  return { r, a, b };
}

test('lobby: names, seats, host and start', () => {
  const r = R.newRoom('ABCDE'), a = seat(r, 'Tri');
  assert.equal(R.join(r, 'tri', null, 'x', 0), 'name');
  assert.equal(R.start(r, a.id, 1, 0), false);
  const b = seat(r, 'An');
  assert.equal(R.start(r, a.id, 1, 0), false, 'guest not ready');
  assert.equal(R.configure(r, b.id, { difficulty: 'hard' }), false);
  for (let i = 0; i < 6; i++) seat(r, `p${i}`);
  assert.equal(R.join(r, 'late', null, 'x', 0), 'full');
  R.leave(r, a.id, 0);
  assert.equal(r.host, b.id);
});

test('first clear starts one countdown; a long break follows wave 5', () => {
  const { r, a, b } = race();
  assert.equal(r.waveAt, 1000 + R.FIRST_WAVE_MS);
  R.cleared(r, a.id, 1, 2000);
  assert.equal(r.wave, 1, 'nothing can be cleared before it starts');
  R.cleared(r, a.id, 1, 40_000);
  R.cleared(r, b.id, 1, 45_000);
  assert.deepEqual([r.wave, r.waveAt], [2, 40_000 + R.COUNTDOWN_MS.normal]);
  let now = 100_000;
  for (let w = 2; w <= 5; w++, now += 60_000) R.cleared(r, a.id, w, now);
  assert.equal(r.waveAt, now - 60_000 + R.BREAK_MS);
});

test('rejoin inside two minutes, out after; ranking by survival, lives, gold', () => {
  const { r, a, b } = race();
  R.leave(r, b.id, 5000);
  assert.equal((R.join(r, '', b.token, 'x', 60_000) as R.Player).id, b.id);
  R.report(r, a.id, { wave: 1, lives: 18, gold: 50 }, 6000);
  R.report(r, b.id, { wave: 1, lives: 19, gold: 10 }, 6000);
  assert.deepEqual(R.ranking(r), [b.id, a.id]);
  R.leave(r, b.id, 70_000);
  R.sweep(r, 70_000 + R.REJOIN_MS);
  assert.deepEqual(R.ranking(r), [a.id, b.id]);
  R.report(r, a.id, { wave: 1, lives: 0, gold: 0 }, 200_000);
  assert.equal(r.phase, 'done');
  assert.ok(!JSON.stringify(R.view(r, 0)).includes('tok-'));
});

test('only the host removes a player, only in the lobby, and they stay out', () => {
  const r = R.newRoom('ABCDE');
  const a = R.join(r, 'A', null, 'tok-a', 0) as R.Player, b = R.join(r, 'B', null, 'tok-b', 0) as R.Player;
  assert.equal(R.kick(r, b.id, a.id), false);
  assert.equal(R.kick(r, a.id, a.id), false);
  assert.equal(R.kick(r, a.id, b.id), true);
  assert.equal(r.players.length, 1);
  assert.equal(R.join(r, 'B', 'tok-b', 'x', 0), 'kicked');
  const started = race();
  assert.equal(R.kick(started.r, started.a.id, started.b.id), false);
});

test('settings chosen at creation: seat limit and the lobby line', () => {
  const r = R.newRoom('ABCDE');
  R.configure(r, r.host, { maxPlayers: 2, public: true, elements: 'same', order: 'fixed' });
  assert.equal(R.listing(r), null, 'nobody there yet');
  const a = seat(r, 'Tri');
  seat(r, 'An');
  assert.equal(R.join(r, 'Lan', null, 'x', 0), 'full');
  assert.deepEqual([R.listing(r)?.host, R.listing(r)?.count, R.listing(r)?.max, R.listing(r)?.live], ['Tri', 2, 2, false]);
  R.configure(r, a.id, { public: false });
  assert.equal(R.listing(r), null);
});

test('the host changes settings in the open room', () => {
  const r = R.newRoom('ABCDE');
  const a = seat(r, 'Tri'), b = seat(r, 'An');
  seat(r, 'Lan');
  R.ready(r, b.id, true);
  R.configure(r, a.id, { maxPlayers: 2, public: true });
  assert.deepEqual([r.settings.maxPlayers, b.ready], [8, true], 'no fewer seats than people; seats and listing keep ready');
  R.configure(r, a.id, { difficulty: 'hard' });
  assert.equal(b.ready, false, 'new rules: agree again');
});

test('command log: appended once, gaps reported, junk stripped', () => {
  const log: R.Entry[] = [];
  const e = (tick: number) => ({ tick, cmd: { t: 'start', evil: 'x' } });
  assert.equal(R.appendLog(log, 0, [e(1), e(2)])!.length, 2);
  assert.equal(R.appendLog(log, 1, [e(2), e(3)])!.length, 1, 'only the new part');
  assert.equal(R.appendLog(log, 9, [e(9)]), null);
  assert.deepEqual(log.map((x) => x.tick), [1, 2, 3]);
  assert.deepEqual(log[0].cmd, { t: 'start' });
});

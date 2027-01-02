import test from 'node:test';
import assert from 'node:assert/strict';
import * as E from '../src/engine.ts';
import * as R from '../server/room.ts';
import { BALANCE_VERSION } from '../src/data.ts';
import { report, type Row } from './matches.ts';

test('a recorded match holds no names or tokens and replays into a balance report', () => {
  const room = R.newRoom('ABCDE');
  R.join(room, 'Tri', '', 'token-1', 0);
  R.join(room, 'Khoa', '', 'token-2', 0);
  R.ready(room, 2, true);
  assert.equal(R.start(room, 1, 11, 1000), true);
  const logs = new Map<number, R.Entry[]>();
  for (const p of room.players) {
    const g = E.createGame({ seed: 11, player: p.id, race: true, randomElements: true, randomWaves: true, banned: [] });
    assert.equal(E.apply(g, { t: 'build', x: 0, y: 0, id: 'arrow1' }) || E.apply(g, { t: 'start' }), true);
    E.apply(g, { t: 'start' });
    for (let i = 0; i < 100_000 && E.active(g); i++) E.step(g);
    logs.set(p.id, g.log as unknown as R.Entry[]);
    Object.assign(p, { lives: g.lives, gold: g.gold, ticks: g.ticks, cleared: E.clearedWaves(g) });
  }
  R.sweep(room, 2000);
  room.phase = 'done';
  const rec = R.matchRecord(room, logs, 5000);
  assert.equal(rec.match.version, BALANCE_VERSION);
  assert.doesNotMatch(JSON.stringify(rec), /Tri|Khoa|token/);
  const rows = rec.players.map((p) => ({ ...rec.match, match_id: rec.match.id, ...p })) as unknown as Row[];
  const out = report(rows);
  assert.deepEqual([out.matches, out.boards, out.skipped.mismatch], [1, 2, 0]);
  assert.equal(report(rows, '9.9').skipped.otherVersion, 2);
});

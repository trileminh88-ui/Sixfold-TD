// How much damage each tower really does on the path, against its budget. Prints the correction factors for towers.ts.
//   node --experimental-strip-types test/measure.ts
import { CALIBRATION, TOWERS, lineOf } from '../src/towers.ts';
import * as E from '../src/engine.ts';

/** The buildable cells that see the most path, best first. */
export function spots(range: number) {
  const cells: { x: number; y: number; n: number }[] = [];
  for (let y = 0; y < E.ROWS; y++) for (let x = 0; x < E.COLS; x++) {
    if (!E.canBuildOn(x, y)) continue;
    let n = 0;
    for (let d = 0; d <= E.PATH_LENGTH; d += 0.5) { const p = E.pointAt(d); if ((p.x - x - 0.5) ** 2 + (p.y - y - 0.5) ** 2 <= range * range) n++; }
    cells.push({ x, y, n });
  }
  return cells.sort((a, b) => b.n - a.n);
}

/** Damage per second while there is something to shoot, against a normal stream of creeps. */
export function measured(id: string, cellRank: number) {
  const def = TOWERS[id];
  const g = E.createGame({ seed: 7 });
  g.waves[0] = { armor: 'C' };
  const cell = spots(E.rangeOf(id))[cellRank];
  g.towers.push({ uid: g.nextId++, x: cell.x, y: cell.y, id, cooldown: 0, oldSpend: 0, newSpend: 0, target: 0, stacks: 0, count: 0, power: 0, ability: 0, ammo: def.skill?.t === 'reload' ? def.skill.shots : 0, moveWait: 0 });
  g.lives = 1e9;
  E.apply(g, { t: 'start' });
  g.toSpawn = 60;
  const hp = def.dps * 2.5; // one creep takes a few seconds of fire
  let busy = 0, seen = 0;
  while (g.phase === 'wave') {
    const before = g.creeps.length;
    E.step(g);
    for (const c of g.creeps.slice(before)) if (!c.decoy && c.uid > seen) { c.hp = c.maxHp = hp; seen = c.uid; }
    const from = { x: cell.x + 0.5, y: cell.y + 0.5 };
    if (g.creeps.some((c) => { const p = E.pointAt(c.dist); return Math.hypot(p.x - from.x, p.y - from.y) <= E.rangeOf(id); })) busy++;
  }
  const dealt = g.dealt[lineOf(id)] ?? 0;
  return dealt / (busy / 30) / (def.attack === 'C' ? 1 : 0.8);
}

if (process.argv[1]?.endsWith('measure.ts')) {
  const out: Record<string, number> = {};
  for (const k of Object.keys(CALIBRATION)) delete CALIBRATION[k];
  for (const def of Object.values(TOWERS)) {
    const line = lineOf(def.id);
    if (line in out || def.id.includes('-')) continue;
    const got = [0, 12, 40].reduce((s, r) => s + measured(def.id, r), 0) / 3;
    out[line] = Math.round(Math.max(0.25, Math.min(4, def.dps / got)) * 100) / 100;
  }
  console.log(JSON.stringify(out));
}

// Headless bots play the real engine, to check that a whole match can be played and is neither free nor impossible.
//   node --experimental-strip-types test/playtest.ts [quick|full] [games]
import { DIFFICULTY, ELEMENTS, type Difficulty, type Element, type Length } from '../src/data.ts';
import { TOWERS, lineOf } from '../src/towers.ts';
import * as E from '../src/engine.ts';
import { spots } from './measure.ts';

const ranked = new Map<number, ReturnType<typeof spots>>();
const freeSpot = (g: E.Game, id: string) => {
  const range = E.rangeOf(id);
  if (!ranked.has(range)) ranked.set(range, spots(range));
  return ranked.get(range)!.find((s) => !E.towerAt(g, s.x, s.y));
};

/** Buy the most damage per gold. Like a player, it saves for a better buy that is about one wave of income away. */
export function spend(g: E.Game, taste: Record<string, number>) {
  for (let guard = 0; guard < 200; guard++) {
    const armor = E.armorOf(g);
    const worth = (id: string) => TOWERS[id].dps * (E.multiplier(TOWERS[id].attack, armor) + 2) / 3 * (taste[lineOf(id)] ?? 1);
    // once the defence stands, look ahead: anything affordable after the next wave is worth waiting for
    const budget = g.towers.length < 8 ? g.gold : g.gold + E.bounty(g, g.wave) * 30;
    let best: { value: number; price: number; cmd: E.Command } | undefined;
    const offer = (value: number, price: number, cmd: E.Command) => { if (value > 0 && (!best || value > best.value)) best = { value, price, cmd }; };
    for (const o of E.optionsFor(g, '')) {
      if (o.missing.length || o.price > budget) continue;
      const spot = freeSpot(g, o.id);
      if (spot) offer(worth(o.id) / o.price, o.price, { t: 'build', x: spot.x, y: spot.y, id: o.id });
    }
    for (const t of g.towers) {
      if (t.ghost) continue;
      for (const o of E.optionsFor(g, t.id)) {
        if (o.missing.length || o.price > budget) continue;
        // upgrading keeps the cell, which is worth something once the good cells are taken
        offer(((worth(o.id) - worth(t.id)) / o.price) * 1.15, o.price, { t: 'upgrade', uid: t.uid, id: o.id });
      }
    }
    if (!best || best.price > g.gold || !E.apply(g, best.cmd)) return;
  }
}

export function play(length: Length, difficulty: Difficulty, seed: number, random: boolean) {
  const g = E.createGame({ seed, length, difficulty, randomElements: random, randomWaves: random });
  // each bot favours different towers, so that many of them get built
  let s = seed;
  const taste: Record<string, number> = {};
  for (const def of Object.values(TOWERS)) taste[lineOf(def.id)] ??= 0.7 + ((s = (s * 48271) % 2147483647) % 1000) / 1000;
  const order = [...ELEMENTS].sort(() => ((s = (s * 48271) % 2147483647) % 3) - 1);
  const team = order.slice(0, 2 + (seed % 2));
  const plan: Element[] = length === 'quick' ? [team[0], team[1], team[2] ?? team[0]] : [...team, ...team, ...team, ...order.slice(team.length), ...order.slice(team.length)];
  let n = 0;
  while (g.phase !== 'won' && g.phase !== 'lost') {
    if (g.phase === 'pick') {
      const e = plan.slice(n).find((x) => E.pledged(g, x) < 3);
      n++;
      E.apply(g, { t: 'pick', choice: e ?? 'interest' });
    } else if (g.phase === 'prep') {
      for (const x of [...g.waiting]) E.apply(g, { t: 'call', element: x });
      spend(g, taste);
      if (g.creeps.length) E.step(g);
      else E.apply(g, { t: 'start' });
    } else {
      E.step(g);
      if (g.ticks % 90 === 0) spend(g, taste);
    }
  }
  return g;
}

if (process.argv[1]?.endsWith('playtest.ts')) {
  const length = (process.argv[2] ?? 'quick') as Length;
  const games = Number(process.argv[3] ?? 30);
  for (const random of [false, true]) for (const d of Object.keys(DIFFICULTY) as Difficulty[]) {
    const lives: number[] = [], lostAt: number[] = [], built = new Set<string>();
    for (let seed = 1; seed <= games; seed++) {
      const g = play(length, d, seed, random);
      for (const t of g.towers) built.add(lineOf(t.id));
      if (g.phase === 'won') lives.push(g.lives);
      else lostAt.push(g.wave);
    }
    lives.sort((a, b) => a - b); lostAt.sort((a, b) => a - b);
    console.log(`${random ? 'ngẫu nhiên' : 'tự chọn '} ${DIFFICULTY[d].vi.padEnd(6)}: thắng ${Math.round((lives.length / games) * 100)}%, mạng còn (trung vị) ${lives[lives.length >> 1] ?? '-'}, khi thua ở đợt ${lostAt[lostAt.length >> 1] ?? '-'}, số loại trụ đã dùng ${built.size}`);
  }
}

// Balance report from the match log: plays every recorded board again and adds up what happened.
//   npx wrangler d1 execute sixfold-matches --remote --json --command "SELECT * FROM matches m JOIN match_players p ON p.match_id = m.id" > rows.json
//   npm run matches -- rows.json
import { readFileSync } from 'node:fs';
import * as E from '../src/engine.ts';
import { BALANCE_VERSION } from '../src/data.ts';
import { banList } from '../src/bans.ts';

export interface Row {
  match_id: string; version: string; status: string; seed: number; settings: string;
  seat: number; rank: number; cleared: number; lives: number; gold: number; ticks: number; left: number; log: string;
}

/** Plays one board to its last report, noting the wave on which each life was lost. */
export function playBack(row: Row) {
  const s = JSON.parse(row.settings);
  const g = E.createGame({
    difficulty: s.difficulty, leak: s.leak, length: s.length, seed: row.seed, randomElements: true, randomWaves: s.order !== 'fixed',
    race: true, player: s.elements === 'same' ? undefined : row.seat, banned: banList(s.ban, s.banSeed ?? 0),
  });
  const log: E.Game['log'] = JSON.parse(row.log), leaks: Record<number, number> = {};
  let next = 0, lives = g.lives;
  for (let t = 30; ; t += 30) {
    next = E.follow(g, log, next, Math.min(t, row.ticks));
    if (g.lives < lives) leaks[g.wave] = (leaks[g.wave] ?? 0) + lives - g.lives;
    lives = g.lives;
    if (t >= row.ticks) break;
  }
  return { g, leaks, matches: g.lives === row.lives && g.gold === row.gold };
}

interface Tally { boards: number; first: number; cleared: number; share: number }
const add = (into: Map<string, Tally>, key: string, row: Row, share = 0) => {
  const t = into.get(key) ?? { boards: 0, first: 0, cleared: 0, share: 0 };
  t.boards++; t.first += Number(row.rank === 1); t.cleared += row.cleared; t.share += share;
  into.set(key, t);
};

export function report(rows: Row[], version = BALANCE_VERSION) {
  const elements = new Map<string, Tally>(), towers = new Map<string, Tally>();
  const leaks: Record<number, number> = {}, skipped = { otherVersion: 0, leftEarly: 0, mismatch: 0 };
  const used = new Set<string>();
  let boards = 0;
  for (const row of rows) {
    // old numbers only replay on old code; a player who walked away says nothing about strength
    if (row.version !== version) { skipped.otherVersion++; continue; }
    if (row.left) { skipped.leftEarly++; continue; }
    const back = playBack(row);
    if (!back.matches) { skipped.mismatch++; continue; }
    boards++;
    used.add(row.match_id);
    const { g } = back;
    add(elements, Object.entries(g.levels).filter(([, n]) => n > 0).map(([e]) => e).sort().join('+') || '-', row);
    const total = Object.values(g.dealt).reduce((a, b) => a + b, 0) || 1;
    for (const [line, done] of Object.entries(g.dealt)) add(towers, line, row, done / total);
    for (const [w, n] of Object.entries(back.leaks)) leaks[Number(w)] = (leaks[Number(w)] ?? 0) + n;
  }
  const table = (m: Map<string, Tally>) => [...m].map(([key, t]) => ({
    key, boards: t.boards, firstRate: +(t.first / t.boards).toFixed(2), avgCleared: +(t.cleared / t.boards).toFixed(1), damageShare: +(t.share / t.boards).toFixed(2),
  })).sort((a, b) => b.boards - a.boards);
  return {
    version, matches: used.size, boards, skipped, elements: table(elements), towers: table(towers),
    livesLostPerBoardByWave: Object.fromEntries(Object.entries(leaks).map(([w, n]) => [w, +(n / (boards || 1)).toFixed(2)])),
  };
}

if (process.argv[1]?.endsWith('matches.ts')) {
  const file = process.argv[2];
  if (!file) throw new Error('usage: npm run matches -- rows.json [version]');
  const data = JSON.parse(readFileSync(file, 'utf8'));
  const out = report(data[0]?.results ?? data, process.argv[3]);
  console.log(`version ${out.version}: ${out.matches} matches, ${out.boards} boards, skipped`, out.skipped);
  console.log('\nElement teams'); console.table(out.elements.map(({ damageShare: _, ...x }) => x));
  console.log('Tower lines'); console.table(out.towers);
  console.log('Lives lost per board, by wave', out.livesLostPerBoardByWave);
}

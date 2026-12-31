// How often the bot wins with random elements and random wave order.
import { BASIC, DIFFICULTY, ELEMENTS, RULES, type Difficulty, type Kind } from '../src/data.ts';
import * as E from '../src/engine.ts';
import { clearElementals, spend } from './playtest.ts';

const GAMES = Number(process.argv[2] ?? 200);
for (const d of Object.keys(DIFFICULTY) as Difficulty[]) {
  const lives: number[] = [], lostAt: number[] = [];
  for (let seed = 1; seed <= GAMES; seed++) {
    const g = E.createGame(d, 'remove', { randomElements: true, randomWaves: true, seed });
    while (g.phase === 'prep' || g.phase === 'wave') {
      if (g.phase === 'prep') {
        const kinds = (): Kind[] => [...ELEMENTS.filter((e) => g.levels[e] > 0), ...BASIC];
        spend(g, kinds());
        clearElementals(g, kinds, 1 / 20);
        spend(g, kinds());
        E.startWave(g);
      } else E.step(g, 1 / 20);
    }
    if (g.phase === 'won') lives.push(g.lives);
    else lostAt.push(g.wave);
  }
  lives.sort((a, b) => a - b); lostAt.sort((a, b) => a - b);
  console.log(`${DIFFICULTY[d].name}: thắng ${Math.round((lives.length / GAMES) * 100)}%, mạng còn (trung vị) ${lives[lives.length >> 1] ?? '-'}/${RULES.lives}, khi thua thường ở wave ${lostAt[lostAt.length >> 1] ?? '-'}`);
}

// Balance tool. For each pure build it finds, wave by wave, the most health a creep can have
// without any leaking ("capacity"), then scales each tower kind until the builds are equal.
import { BASIC, DIFFICULTY, ELEMENTS, INFO, RULES, rebuildTiers, type Element, type Kind } from '../src/data.ts';
import * as E from '../src/engine.ts';
import { clearElementals, spend } from './playtest.ts';

const DT = 1 / 20;
const HP_GROWTH = RULES.hpGrowth;
export type Build = { name: string; picks: (Element | 'interest')[]; arrows?: boolean };
export const PURE: Build[] = ELEMENTS.map((e) => ({ name: e, picks: [e, e, e] }));
export const ARROWS: Build = { name: 'A', picks: ['interest', 'interest', 'interest'], arrows: true };

/** The towers the bot owns at each wave. Health 1 means nothing leaks, so income is as in a clean game. */
function snapshots(b: Build): E.Game[] {
  Object.assign(RULES, { baseHp: 1, hpGrowth: 1 });
  const g = E.createGame('hard'), out: E.Game[] = [];
  let n = 0;
  while (g.phase !== 'won' && g.phase !== 'lost') {
    if (g.phase === 'pick') E.pick(g, b.picks[n++] ?? 'interest');
    else if (g.phase === 'prep') {
      const kinds = (): Kind[] => (b.arrows ? BASIC : [...ELEMENTS.filter((e) => g.levels[e] > 0), ...BASIC]);
      clearElementals(g, kinds, DT);
      spend(g, kinds());
      out.push(structuredClone(g));
      E.startWave(g);
    } else E.step(g, DT);
  }
  return out;
}

function holds(snap: E.Game, hp: number) {
  Object.assign(RULES, { baseHp: hp, hpGrowth: 1 });
  const g = structuredClone(snap);
  E.startWave(g);
  const wave = g.wave;
  while (g.phase === 'wave' && g.wave === wave && g.lives === RULES.lives) E.step(g, DT);
  return g.lives === RULES.lives;
}

export function capacity(b: Build): number[] {
  let last = 100;
  return snapshots(b).map((snap) => {
    let lo = last * 0.6, hi = last * 2;
    while (!holds(snap, lo)) { hi = lo; lo /= 2; }
    while (holds(snap, hi)) { lo = hi; hi *= 2; }
    while (hi / lo > 1.04) { const mid = Math.sqrt(lo * hi); if (holds(snap, mid)) lo = mid; else hi = mid; }
    return (last = lo);
  });
}

export const geomean = (a: number[]) => Math.exp(a.reduce((s, x) => s + Math.log(x), 0) / a.length);

if (process.argv[1]?.endsWith('balance.ts')) {
  const rounds = Number(process.argv[2] ?? 4);
  for (const [k, v] of Object.entries(JSON.parse(process.argv[3] ?? '{}'))) INFO[k as Kind].power = v as number;
  for (let r = 1; r <= rounds; r++) {
    rebuildTiers();
    const caps = PURE.map(capacity), scores = caps.map(geomean), target = geomean(scores);
    const arrow = geomean(capacity(ARROWS));
    console.log(`vòng ${r}  lệch ${(Math.max(...scores) / Math.min(...scores)).toFixed(2)}  `
      + ELEMENTS.map((e, i) => `${e}=${(scores[i] / target).toFixed(2)}@${INFO[e].power.toFixed(2)}`).join(' ')
      + `  cung=${(arrow / target).toFixed(2)}@${INFO.A.power.toFixed(2)}`);
    console.log('  theo chặng', ELEMENTS.map((e, i) => e + ':' + [0, 5, 10, 15].map((s) => (geomean(caps[i].slice(s, s + 5)) / geomean(caps.flatMap((c) => c.slice(s, s + 5)))).toFixed(2)).join('/')).join(' '));
    console.log('  máu chịu được (trung vị)', caps[0].map((_, w) => Math.round(geomean(caps.map((c) => c[w])))).join(' '));
    if (r === rounds) break;
    ELEMENTS.forEach((e, i) => { INFO[e].power *= (target / scores[i]) ** 0.8; });
    INFO.A.power *= ((target * 0.65) / arrow) ** 0.8;
  }
  console.log(JSON.stringify(Object.fromEntries(Object.entries(INFO).map(([k, v]) => [k, +v.power.toFixed(2)]))));
}

/** Second pass, on whole games: the highest base health at which a build still ends with `lives`. */
export function breakpoint(b: Build, lives: number): number {
  let lo = 20, hi = 300;
  while (hi / lo > 1.02) {
    const mid = Math.sqrt(lo * hi);
    Object.assign(RULES, { baseHp: mid, hpGrowth: HP_GROWTH });
    const g = E.createGame('hard');
    let n = 0;
    while (g.phase !== 'won' && g.phase !== 'lost') {
      if (g.phase === 'pick') E.pick(g, b.picks[n++] ?? 'interest');
      else if (g.phase === 'prep') {
        const kinds = (): Kind[] => (b.arrows ? BASIC : [...ELEMENTS.filter((e) => g.levels[e] > 0), ...BASIC]);
        spend(g, kinds());
        clearElementals(g, kinds, DT);
        spend(g, kinds());
        E.startWave(g);
      } else E.step(g, DT);
    }
    if (g.phase === 'won' && g.lives >= lives) lo = mid; else hi = mid;
  }
  return lo;
}
export const gameScore = (b: Build) => geomean([1, 10, 18].map((l) => breakpoint(b, l)));

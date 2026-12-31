// Headless bots play the real engine to check that 20 waves are winnable and not free.
import { DIFFICULTY, ELEMENTS, BASIC, INFO, TIERS, isBasic, type Difficulty, type Element, type Kind, type LeakRule } from '../src/data.ts';
import * as E from '../src/engine.ts';

const coverage = (x: number, y: number, range: number) => {
  let n = 0;
  for (let d = 0; d <= E.PATH_LENGTH; d += 0.5) {
    const p = E.pointAt(d);
    if (Math.hypot(p.x - x - 0.5, p.y - y - 0.5) <= range) n++;
  }
  return n;
};
const cells = [...Array(E.COLS * E.ROWS).keys()]
  .map((i) => ({ x: i % E.COLS, y: Math.floor(i / E.COLS) }))
  .filter((c) => E.canBuildOn(c.x, c.y));
const ranked = new Map<Kind, typeof cells>();
const spotsFor = (k: Kind) => {
  if (!ranked.has(k)) ranked.set(k, [...cells].sort((a, b) => coverage(b.x, b.y, E.rangeOf(k)) - coverage(a.x, a.y, E.rangeOf(k))));
  return ranked.get(k)!;
};

/** Buy the most damage per gold until nothing is affordable. */
export function spend(g: E.Game, kinds: Kind[]) {
  for (;;) {
    const next = E.armorOf(g);
    const options: { value: number; run: () => boolean }[] = [];
    for (const k of kinds) {
      const tier = E.tiersOf(k)[0];
      const spot = spotsFor(k).find((s) => !E.towerAt(g, s.x, s.y));
      if (spot && g.gold >= tier.cost && (isBasic(k) || g.levels[k] >= 1))
        options.push({ value: (tier.dps * E.multiplier(k, next)) / tier.cost, run: () => E.build(g, spot.x, spot.y, k) });
    }
    for (const t of g.towers) {
      const cost = E.upgradeCost(t);
      if (cost === null || g.gold < cost) continue;
      const tiers = E.tiersOf(t.kind);
      if (!isBasic(t.kind) && g.levels[t.kind] < tiers[t.tier + 1].level) continue;
      options.push({ value: ((tiers[t.tier + 1].dps - tiers[t.tier].dps) * E.multiplier(t.kind, next)) / cost, run: () => E.upgrade(g, t) });
    }
    options.sort((a, b) => b.value - a.value);
    if (!options.length || !options[0].run()) return;
  }
}

/** Between waves: call every waiting elemental and fight it before the next wave. */
export function clearElementals(g: E.Game, kinds: () => Kind[], dt = 1 / 30) {
  while (g.phase === 'prep') {
    for (const x of [...g.waiting]) E.callElemental(g, x);
    if (!g.creeps.length) return;
    spend(g, kinds());
    E.step(g, dt);
  }
}

export function play(picks: (Element | 'interest')[], arrows = false, idle = false, difficulty: Difficulty = 'normal', leak: LeakRule = 'remove') {
  const g = E.createGame(difficulty, leak);
  let n = 0;
  while (g.phase !== 'won' && g.phase !== 'lost') {
    if (g.phase === 'pick') E.pick(g, picks[n++] ?? 'interest');
    else if (g.phase === 'prep') {
      const kinds = (): Kind[] => (arrows ? BASIC : [...ELEMENTS.filter((e) => g.levels[e] > 0), ...BASIC]);
      if (!idle) spend(g, kinds());
      clearElementals(g, kinds);
      if (!idle) spend(g, kinds());
      E.startWave(g);
    } else E.step(g, 1 / 30);
  }
  return `${g.phase === 'won' ? 'THẮNG' : 'thua '} wave ${String(g.wave).padStart(2)}  mạng ${String(g.lives).padStart(2)}  vàng dư ${g.gold}`;
}

if (process.argv[1]?.endsWith('playtest.ts')) {
console.log('dps theo bậc', Object.entries(TIERS).map(([k, v]) => `${k} ${v.map((x) => Math.round(x.dps)).join('/')}`).join(' | '));
for (const d of Object.keys(DIFFICULTY) as Difficulty[])
  for (const leak of ['remove', 'loop'] as LeakRule[]) {
    console.log(`\n== ${DIFFICULTY[d].name}, quái lọt: ${leak}`);
    console.log('không xây    ', play(['L'], false, true, d, leak));
    console.log('chỉ cung     ', play(['L'], true, false, d, leak));
    for (const e of ELEMENTS) console.log(`thuần ${INFO[e].name.padEnd(6)}`, play([e, e, e], false, false, d, leak));
  }
}

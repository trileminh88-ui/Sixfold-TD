// Banned towers of a race, as in the original's elimination modes: 5 duals, or 5 duals and 7 triples.
// Drawn from a number the room keeps, so every device gets the same list.
import { TOWERS, UPGRADES } from './towers.ts';

export type BanMode = 'off' | 'double' | 'all';
export const familyOf = (id: string) => id.replace(/\d+$/, '');
export const BAN_COUNT = { double: 5, triple: 7 };

const firsts = (elements: number) => Object.values(TOWERS).filter((t) => t.elements.length === elements && t.id.endsWith('1') && t.id.length > 2).map((t) => familyOf(t.id));
const parents = (triple: string) => Object.keys(UPGRADES).filter((from) => UPGRADES[from].includes(`${triple}1`)).map(familyOf);

function draw(list: string[], n: number, rand: () => number) {
  const pool = [...list], out: string[] = [];
  while (out.length < n && pool.length) out.push(pool.splice(Math.floor(rand() * pool.length), 1)[0]);
  return out;
}

export function banList(mode: BanMode | undefined, seed: number): string[] {
  if (mode !== 'double' && mode !== 'all') return [];
  let s = seed >>> 0;
  const rand = () => { s = (s + 0x6d2b79f5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const duals = draw(firsts(2), BAN_COUNT.double, rand);
  if (mode === 'double') return duals;
  const triples = firsts(3);
  // a triple that stays must still have a dual to grow from: draw again if one lost all three
  for (let tries = 0; tries < 100; tries++) {
    const d = tries ? draw(firsts(2), BAN_COUNT.double, rand) : duals;
    const t = draw(triples, BAN_COUNT.triple, rand);
    if (triples.every((x) => t.includes(x) || parents(x).some((p) => !d.includes(p)))) return [...d, ...t];
  }
  return duals;
}

/** The towers worth telling the room about: a triple, a pure tower or the Periodic Tower. */
export const isBig = (id: string) => !!TOWERS[id] && (id === 'periodic' || TOWERS[id].elements.length === 3 || TOWERS[id].cost === 9100);

// Every balance number lives here. Tower damage starts from the round-2 rule in sim/, then times `power`:
// dps = 1.73 * cost * (cost / 50) ^ 0.2
export type Element = 'L' | 'D' | 'W' | 'F' | 'N' | 'E';
export type Kind = Element | 'A' | 'B'; // A = arrow tower, B = cannon tower: the two basic towers, always buildable

export const ELEMENTS: Element[] = ['L', 'D', 'W', 'F', 'N', 'E'];
export const BASIC: Kind[] = ['A', 'B'];
export const isBasic = (k: Kind): k is 'A' | 'B' => k === 'A' || k === 'B';

/**
 * Balanced for the web version (tuned with test/balance.ts); the original map's values are in the comments.
 * range and splash are in map units (128 = one tower). splash = [full damage radius, half damage radius].
 * A splash tower deals dps / share to a creep in the full radius; share is about how many creeps it catches.
 * power scales the tower's damage.
 */
export const INFO: Record<Kind, { name: string; glyph: string; color: string; cooldown: number; range: number; splash: [number, number] | null; share: number; power: number }> = {
  L: { name: 'Quang', glyph: 'Q', color: '#f2d15c', cooldown: 0.66, range: 1100, splash: null, share: 1, power: 0.74 }, // original range 1500
  D: { name: 'Ám', glyph: 'Á', color: '#9b6bd6', cooldown: 1.5, range: 1000, splash: null, share: 1, power: 0.71 }, // 1125
  W: { name: 'Thủy', glyph: 'T', color: '#4aa8ee', cooldown: 0.31, range: 800, splash: [140, 220], share: 3, power: 1.19 }, // 700, 100/200
  F: { name: 'Hỏa', glyph: 'H', color: '#ef6b4a', cooldown: 0.31, range: 700, splash: [200, 320], share: 4, power: 1.45 }, // 500, 150/300
  N: { name: 'Mộc', glyph: 'M', color: '#57b86b', cooldown: 0.66, range: 900, splash: null, share: 1, power: 0.91 }, // 900
  E: { name: 'Thổ', glyph: 'Đ', color: '#b88a5a', cooldown: 1.0, range: 750, splash: [180, 300], share: 4, power: 1.23 }, // 700, 150/300
  A: { name: 'Cung', glyph: '↑', color: '#b9c0cc', cooldown: 1.0, range: 700, splash: null, share: 1, power: 0.57 }, // 600
  B: { name: 'Pháo', glyph: 'P', color: '#d490b5', cooldown: 1.0, range: 700, splash: [100, 200], share: 2, power: 0.57 }, // 600, 100/200
};

// Cost is cumulative. `level` is the element level needed for that tier.
const singleDps = (cost: number) => 1.73 * cost * (cost / 50) ** 0.2;
const ELEMENT_TIERS = [
  { cost: 50, level: 1 },
  { cost: 125, level: 1 },
  { cost: 450, level: 2 },
  { cost: 1500, level: 3 },
].map((t) => ({ ...t, dps: singleDps(t.cost) }));
// Arrow and cannon share costs and rated damage; the cannon splits its damage over a group.
const BASIC_TIERS = [
  { cost: 7, level: 0, dps: 10 },
  { cost: 13, level: 0, dps: 17 },
  { cost: 37, level: 0, dps: 48 },
];
const scaled = (kind: Kind) => (isBasic(kind) ? BASIC_TIERS : ELEMENT_TIERS).map((t) => ({ ...t, dps: t.dps * INFO[kind].power }));
export const TIERS = {} as Record<Kind, { cost: number; level: number; dps: number }[]>;
/** Call again after changing a power value. */
export const rebuildTiers = () => { for (const k of Object.keys(INFO) as Kind[]) TIERS[k] = scaled(k); };
rebuildTiers();

/** counters[attack] = armour it beats (x2) and armour that resists it (x0.5) */
export const CYCLE: Record<Element, { beats: Element; weak: Element }> = {
  L: { beats: 'D', weak: 'E' },
  D: { beats: 'W', weak: 'L' },
  W: { beats: 'F', weak: 'D' },
  F: { beats: 'N', weak: 'W' },
  N: { beats: 'E', weak: 'F' },
  E: { beats: 'L', weak: 'N' },
};

export type Armor = Element | 'C'; // C = composite
export const WAVE_ARMOR: Armor[] = [
  'C', 'C', 'C', 'L', 'D', 'W', 'F', 'N', 'E', 'C',
  'D', 'F', 'E', 'L', 'W', 'N', 'F', 'D', 'E', 'C',
];

export type Difficulty = 'easy' | 'normal' | 'hard';
/** Difficulty only changes creep health. */
export const DIFFICULTY: Record<Difficulty, { name: string; hp: number }> = {
  easy: { name: 'Dễ', hp: 0.78 },
  normal: { name: 'Thường', hp: 0.93 },
  hard: { name: 'Khó', hp: 1.0 },
};
/** What happens to a creep that reaches the end: it is gone, or it walks the path again. */
export type LeakRule = 'remove' | 'loop';

export const RULES = {
  waves: WAVE_ARMOR.length,
  creepsPerWave: 30,
  spawnGap: 0.45,
  creepSpeed: 300, // map units per second, as in the original
  startGold: 100,
  lives: 20,
  pickEvery: 5,
  maxElementLevel: 3,
  // Random elements (the original's All Random): earliest wave at which element level 1, 2, 3 can be rolled.
  randomLevelWave: [1, 7, 14],
  // Random wave order (the original's Chaos Mode): this many waves at the start and end stay in place.
  fixedFirstWaves: 4,
  fixedLastWaves: 2,
  earlyHp: 0.95, // creeps are softer before the first element arrives, so that one extra arrow shot does not decide a game
  randomHardHp: 1.1, // extra creep health on Hard with random elements, once elements arrive
  // Elementals: as in the original, a new element level is earned by killing one. It laps the path until it dies.
  bossHp: [10, 16, 24], // times the current wave's creep health, for element level 1, 2, 3
  bossLeakLives: 3,
  baseHp: 64,
  hpGrowth: 1.165,
  bountyGrowth: 1.097,
  interestBase: 0.04,
  interestStep: 0.02,
  interestCapOfBounty: 0.25,
  refundOld: 0.75,
};

// Rules and shared numbers. Tower stats are in towers.ts.
export type Element = 'L' | 'D' | 'W' | 'F' | 'N' | 'E';
export const ELEMENTS: Element[] = ['L', 'D', 'W', 'F', 'N', 'E'];
export type Attack = Element | 'C'; // C = composite (no element)
export type Armor = Element | 'C';

export const ELEMENT_INFO: Record<Element, { vi: string; en: string; color: string }> = {
  L: { vi: 'Quang', en: 'Light', color: '#f2d15c' },
  D: { vi: 'Ám', en: 'Darkness', color: '#9b6bd6' },
  W: { vi: 'Thủy', en: 'Water', color: '#4aa8ee' },
  F: { vi: 'Hỏa', en: 'Fire', color: '#ef6b4a' },
  N: { vi: 'Mộc', en: 'Nature', color: '#57b86b' },
  E: { vi: 'Thổ', en: 'Earth', color: '#b88a5a' },
};

/** counters[attack] = armour it beats (x2) and armour that resists it (x0.5) */
export const CYCLE: Record<Element, { beats: Element; weak: Element }> = {
  L: { beats: 'D', weak: 'E' },
  D: { beats: 'W', weak: 'L' },
  W: { beats: 'F', weak: 'D' },
  F: { beats: 'N', weak: 'W' },
  N: { beats: 'E', weak: 'F' },
  E: { beats: 'L', weak: 'N' },
};

/** Creep traits of the original map (its unit classifications). */
export type Trait = 'revive' | 'shield' | 'fast' | 'heal' | 'decoy';
export const TRAIT_INFO: Record<Trait, { vi: string; en: string; help: { vi: string; en: string } }> = {
  revive: { vi: 'Sống lại 1 lần', en: 'Revives once', help: { vi: 'Bị hạ thì đứng dậy một lần với 1/3 máu.', en: 'Gets up once with a third of its health.' } },
  shield: { vi: 'Thỉnh thoảng bật khiên', en: 'Raises a shield', help: { vi: 'Cứ 12 giây chúng bật khiên 3 giây, bắn không mất máu.', en: 'Every 12 seconds a 3 second shield blocks all damage.' } },
  fast: { vi: 'Thỉnh thoảng chạy nhanh', en: 'Speeds up at times', help: { vi: 'Cứ 3 giây chúng chạy nhanh gấp đôi trong 1 giây.', en: 'Every 3 seconds it runs twice as fast for 1 second.' } },
  heal: { vi: 'Chết thì quái gần hồi máu', en: 'Heals creeps on death', help: { vi: 'Khi một con quái chết, quái đứng gần được hồi 20% máu.', en: 'When one dies, creeps close to it get 20% health back.' } },
  decoy: { vi: 'Tạo phân thân', en: 'Makes copies', help: { vi: 'Con bị thương thỉnh thoảng tạo phân thân để đỡ đạn thay.', en: 'A hurt creep sometimes makes a copy that takes shots for it.' } },
};
export const TRAITS = {
  reviveHp: 1 / 3,
  shieldEvery: 12, shieldFor: 3,
  fastEvery: 3, fastFor: 1, fastBoost: 2,
  healRange: 250, healPart: 0.2,
  decoyEvery: 15, decoyFor: 5,
};

export interface Wave { armor: Armor; trait?: Trait }
const short = 'CCCLDWFNECDFELWNFDEC';
/** Quick match: the 20 waves of the first version, no traits. */
export const WAVES_QUICK: Wave[] = [...short].map((a) => ({ armor: a as Armor }));
// Full match: armour and traits of waves 1-60 of the original map. r revive, s shield, f fast, h heal, d decoy.
const full = 'C C C C C E W F Nr L Ef D Wd Fh L Dr N Cf Lh Es Fr C Nd Ws Df F Ld Nh D Er Wf Cs N F Dh W Ls Cd E Nf Wr Dd Eh Lf C Fs W Lr Dd Ns Ed Ff L N Wh Cr Fd Ds E Ch';
const CODE: Record<string, Trait> = { r: 'revive', s: 'shield', f: 'fast', h: 'heal', d: 'decoy' };
export const WAVES_FULL: Wave[] = full.split(' ').map((w) => ({ armor: w[0] as Armor, ...(w[1] ? { trait: CODE[w[1]] } : {}) }));

export type Length = 'quick' | 'full';
export const LENGTHS: Record<Length, { vi: string; en: string; waves: Wave[]; baseHp: number; hpGrowth: number; bountyGrowth: number }> = {
  quick: { vi: 'Nhanh (20 đợt)', en: 'Quick (20 waves)', waves: WAVES_QUICK, baseHp: 64, hpGrowth: 1.17, bountyGrowth: 1.097 },
  full: { vi: 'Chuẩn (60 đợt)', en: 'Standard (60 waves)', waves: WAVES_FULL, baseHp: 64, hpGrowth: 1.138, bountyGrowth: 1.097 },
};

export type Difficulty = 'easy' | 'normal' | 'hard';
/** Difficulty only changes creep health. */
export const DIFFICULTY: Record<Difficulty, { vi: string; en: string; hp: number }> = {
  easy: { vi: 'Dễ', en: 'Easy', hp: 0.78 },
  normal: { vi: 'Thường', en: 'Normal', hp: 0.93 },
  hard: { vi: 'Khó', en: 'Hard', hp: 1.0 },
};
/** What happens to a creep that reaches the end: it is gone, or it walks the path again. */
export type LeakRule = 'remove' | 'loop';

/** Stamped on every recorded match. Raise it with any change to numbers or rules, and note the commit in docs/balance-log.md. */
export const BALANCE_VERSION = '1.1';

export const RULES = {
  tick: 1 / 30, // the simulation only ever advances by this much, so that every device gets the same result
  creepsPerWave: 30,
  spawnGap: 0.45,
  creepSpeed: 300, // map units per second, as in the original
  startGold: 100,
  lives: 20,
  pickEvery: 5,
  /** Races pause this long after every fifth wave; the guardian comes out as the pause starts. */
  breakMs: 30_000,
  maxElementLevel: 3,
  // Random elements (the original's All Random): earliest wave at which element level 1, 2, 3 can be rolled.
  randomLevelWave: [1, 7, 14],
  // Random wave order (the original's Chaos Mode): this many waves at the start and end stay in place.
  fixedFirstWaves: 4,
  fixedLastWaves: 2,
  earlyHp: [0.55, 0.62, 0.72, 0.82, 0.92], // creep health in waves 1-5: a gentle opening, before elements arrive
  randomHardHp: 1.03,
  // Elementals: as in the original, a new element level is earned by killing one. It laps the path until it dies.
  bossHp: [10, 16, 24], // times the current wave's creep health, for element level 1, 2, 3
  bossLeakLives: 3,
  interestBase: 0.04,
  interestStep: 0.02,
  interestCapOfBounty: 0.25,
  refundOld: 0.75,
  armorFactor: 0.94, // armour shred: damage multiplier is 2 - armorFactor^points, as in Warcraft 3
};

// Game rules only: no DOM, no canvas, no clock, no Math.random. The browser, the tests and later the server all use this.
// The same config and the same command log always give the same game, which is what multiplayer checks against.
import { BUILD_ROWS, COLS, ROWS, UNITS_PER_CELL, WAYPOINTS } from './map.ts';
import { CYCLE, DIFFICULTY, ELEMENTS, LENGTHS, RULES, TRAITS, type Armor, type Attack, type Difficulty, type Element, type LeakRule, type Length, type Trait, type Wave } from './data.ts';
import { CALIBRATION, TOWERS, UPGRADES, lineOf, upgradePrice, type Skill, type TowerDef } from './towers.ts';

export { COLS, ROWS, UNITS_PER_CELL };

const SEGMENTS = WAYPOINTS.slice(1).map((b, i) => {
  const a = WAYPOINTS[i];
  return { a, b, len: Math.abs(b[0] - a[0]) + Math.abs(b[1] - a[1]) };
});
export const PATH_LENGTH = SEGMENTS.reduce((s, x) => s + x.len, 0);

/** Position (in cell units, cell centres) after walking `dist` cells. */
export function pointAt(dist: number): { x: number; y: number } {
  let left = dist;
  for (const s of SEGMENTS) {
    if (left <= s.len) {
      const k = left / s.len;
      return { x: s.a[0] + (s.b[0] - s.a[0]) * k, y: s.a[1] + (s.b[1] - s.a[1]) * k };
    }
    left -= s.len;
  }
  const end = WAYPOINTS[WAYPOINTS.length - 1];
  return { x: end[0], y: end[1] };
}

export const canBuildOn = (x: number, y: number) => BUILD_ROWS[y]?.[x] === '.';

// ---- State ----
export interface Tower {
  uid: number; x: number; y: number; id: string;
  cooldown: number; // seconds
  oldSpend: number; newSpend: number;
  target: number; // uid of the last creep hit
  stacks: number; // ramping skills
  count: number; // attacks or kills, for skills that fire every n-th time
  power: number; // charge level
  ability: number; // seconds until the buff or clone can be cast again
  ammo: number;
  moveWait: number;
  damage?: { amount: number; until: number; by?: number }; // buffs received (until = tick; `by` is for the drawing only)
  speed?: { amount: number; until: number; by?: number };
  ghost?: { born: number; until: number; scale: number }; // a clone, on a cell of its own
  firedAt?: number; // tick of the last attack and where it was aimed, for the drawing only
  aim?: Pos;
  aimUid?: number;
}
export interface Creep {
  uid: number; hp: number; maxHp: number; dist: number;
  wave: number; // the wave it came with: armour, health and bounty follow it
  boss?: Element;
  trait?: Trait;
  timer: number; // trait timer, seconds
  immune: number; fast: number; // until tick
  slow?: { amount: number; until: number };
  amp?: { amount: number; until: number };
  shred?: { amount: number; until: number };
  dots: { by: number; dps: number; attack: Attack; share: number; until: number }[];
  napalm: { damage: number; radius: number; attack: Attack; share: number; until: number }[];
  loans: { hp: number; at: number }[]; // health taken for a while
  revived?: boolean;
  decoy?: number; // a fake copy, gone at this tick
  lastBy: number;
}
export type Zone =
  | { t: 'blast'; at: number; x: number; y: number; radius: number; damage: number; attack: Attack; share: number; by: number }
  | { t: 'tornado'; by: number; x: number; y: number; radius: number; dps: number; slow: number; attack: Attack; share: number; until: number };
export interface Fx { kind: 'shot' | 'line' | 'ring'; x1: number; y1: number; x2: number; y2: number; r: number; attack: Attack; until: number }

export interface Config { difficulty: Difficulty; leak: LeakRule; length: Length; randomElements: boolean; randomWaves: boolean; seed: number; race?: boolean; player?: number; banned?: string[] }
export type Command =
  | { t: 'build'; x: number; y: number; id: string }
  | { t: 'upgrade'; uid: number; id: string }
  | { t: 'sell'; uid: number }
  | { t: 'move'; uid: number; x: number; y: number }
  | { t: 'reload'; uid: number }
  | { t: 'pick'; choice: Element | 'interest' }
  | { t: 'call'; element: Element }
  | { t: 'start' }
  | { t: 'break' }; // races: the pause before a roll wave has begun

export interface Game {
  config: Config;
  phase: 'pick' | 'prep' | 'wave' | 'won' | 'lost';
  ticks: number; // advances only while something moves
  log: { tick: number; cmd: Command }[];
  wave: number; // 1-based: the wave being prepared or fought
  gold: number;
  goldPart: number; // fraction of a coin not yet paid out
  lives: number;
  levels: Record<Element, number>;
  invest: number;
  towers: Tower[];
  creeps: Creep[];
  zones: Zone[];
  fx: Fx[]; // for drawing only
  toSpawn: number; // left to come out of the wave now spawning
  spawnTimer: number;
  spawning: number;
  queued: number[]; // races only: waves called before the last one finished coming out
  open: number[]; // waves started and not yet cleared
  lastInterest: number;
  interestPaid: number; // all of it so far; the screen announces each rise
  waves: Wave[];
  rng: number;
  nextId: number;
  lastSummon: Element | 'interest' | null;
  randomInterest: boolean; // random mode grants interest at most once
  rolled: number; // races: the last wave whose element roll has happened
  waiting: Element[]; // elementals picked but not yet called
  dealt: Record<string, number>; // damage done per tower line, for balancing and the end screen
  kills: number;
}

function random(g: Game): number {
  g.rng = (g.rng + 0x6d2b79f5) | 0;
  let t = Math.imul(g.rng ^ (g.rng >>> 15), 1 | g.rng);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
}
const ticksFor = (seconds: number) => Math.round(seconds / RULES.tick);

export function createGame(config: Partial<Config> & { seed: number }): Game {
  const c: Config = { difficulty: 'normal', leak: 'remove', length: 'quick', randomElements: false, randomWaves: false, ...config };
  const g: Game = {
    config: c, phase: 'prep', ticks: 0, log: [], wave: 1, gold: RULES.startGold, goldPart: 0, lives: RULES.lives,
    levels: Object.fromEntries(ELEMENTS.map((e) => [e, 0])) as Record<Element, number>,
    invest: 0, towers: [], creeps: [], zones: [], fx: [], toSpawn: 0, spawnTimer: 0, spawning: 0, queued: [], open: [], lastInterest: 0, interestPaid: 0,
    waves: LENGTHS[c.length].waves.map((w) => ({ ...w })), rng: c.seed | 0, nextId: 1, lastSummon: null, randomInterest: false, rolled: 0, waiting: [], dealt: {}, kills: 0,
  };
  if (c.randomWaves) {
    const first = RULES.fixedFirstWaves, last = g.waves.length - RULES.fixedLastWaves - 1;
    for (let i = last; i > first; i--) {
      const j = first + Math.floor(random(g) * (i - first + 1));
      [g.waves[i], g.waves[j]] = [g.waves[j], g.waves[i]];
    }
  }
  return g;
}

// ---- Numbers ----
const grow = (base: number, factor: number, times: number) => { for (let i = 0; i < times; i++) base *= factor; return base; };
export const totalWaves = (g: Game) => g.waves.length;
export function creepHp(g: Game, wave = g.wave) {
  const len = LENGTHS[g.config.length];
  return Math.round(grow(len.baseHp, len.hpGrowth, wave - 1) * DIFFICULTY[g.config.difficulty].hp * (RULES.earlyHp[wave - 1] ?? 1)
    * (g.config.randomElements && g.config.difficulty === 'hard' && wave > RULES.pickEvery ? RULES.randomHardHp : 1));
}
export const bounty = (g: Game, wave = g.wave) => Math.floor(grow(1, LENGTHS[g.config.length].bountyGrowth, wave - 1));
export const interestRate = (g: Game) => RULES.interestBase + RULES.interestStep * g.invest;
export const waveOf = (g: Game, wave = g.wave): Wave => g.waves[wave - 1];
export const armorOf = (g: Game, wave = g.wave): Armor => waveOf(g, wave).armor;

export function multiplier(attack: Attack, armor: Armor): number {
  if (attack === 'C') return 1;
  if (armor === 'C') return 0.8;
  return CYCLE[attack].beats === armor ? 2 : CYCLE[attack].weak === armor ? 0.5 : 1;
}
export const defOf = (t: Tower): TowerDef => TOWERS[t.id];
export const rangeOf = (id: string) => TOWERS[id].range / UNITS_PER_CELL;

// ---- Building ----
export const towerAt = (g: Game, x: number, y: number) => g.towers.find((t) => t.x === x && t.y === y && !t.ghost);
const towerById = (g: Game, uid: number) => g.towers.find((t) => t.uid === uid && !t.ghost);
const canEdit = (g: Game) => g.phase === 'prep' || g.phase === 'wave';
/** Element levels still missing for a tower. */
export const missing = (g: Game, id: string) => TOWERS[id].elements.filter((e) => g.levels[e] < TOWERS[id].level).map((e) => ({ element: e, level: TOWERS[id].level }));
/** Taken out of this match: no dual or triple of that name can be evolved into. */
export const banned = (g: Game, id: string) => !!g.config.banned?.includes(id.replace(/\d+$/, ''));
export const unlocked = (g: Game, id: string) => !banned(g, id) && missing(g, id).length === 0;
/** What an empty cell ('') or a tower can become, with price and what is missing. */
export const optionsFor = (g: Game, from: string) => (UPGRADES[from] ?? []).map((id) => ({ id, price: upgradePrice(from, id), missing: missing(g, id), banned: banned(g, id) }));

const newTower = (g: Game, x: number, y: number, id: string, spend: number): Tower => ({
  uid: g.nextId++, x, y, id, cooldown: 0, oldSpend: 0, newSpend: spend, target: 0, stacks: 0, count: 0, power: 0, ability: 0, ammo: 0, moveWait: 0,
});
function ready(t: Tower) {
  const s = TOWERS[t.id].skill;
  if (s?.t === 'reload') t.ammo = s.shots;
}

/** A clone never holds a cell against a real tower. */
const clearClone = (g: Game, x: number, y: number) => { g.towers = g.towers.filter((t) => !t.ghost || t.x !== x || t.y !== y); };

function build(g: Game, x: number, y: number, id: string): boolean {
  if (!canEdit(g) || !UPGRADES[''].includes(id) || !canBuildOn(x, y) || towerAt(g, x, y)) return false;
  const price = upgradePrice('', id);
  if (g.gold < price || !unlocked(g, id)) return false;
  g.gold -= price;
  clearClone(g, x, y);
  const t = newTower(g, x, y, id, price);
  ready(t);
  g.towers.push(t);
  return true;
}

function upgrade(g: Game, uid: number, id: string): boolean {
  const t = towerById(g, uid);
  if (!canEdit(g) || !t || !UPGRADES[t.id].includes(id)) return false;
  const price = upgradePrice(t.id, id);
  if (g.gold < price || !unlocked(g, id)) return false;
  g.gold -= price;
  t.newSpend += price;
  t.id = id;
  t.stacks = 0;
  ready(t);
  return true;
}

/** Money spent since the last wave started is refunded in full, the rest at 75% (100% with random elements, as in the original). */
export const sellValue = (g: Game, t: Tower) => t.newSpend + Math.floor(t.oldSpend * (g.config.randomElements ? 1 : RULES.refundOld));

function sell(g: Game, uid: number): boolean {
  const t = towerById(g, uid);
  if (!canEdit(g) || !t) return false;
  g.gold += sellValue(g, t);
  g.towers.splice(g.towers.indexOf(t), 1);
  return true;
}

function move(g: Game, uid: number, x: number, y: number): boolean {
  const t = towerById(g, uid);
  const s = t && TOWERS[t.id].skill;
  if (!canEdit(g) || !t || s?.t !== 'move' || t.moveWait > 0 || !canBuildOn(x, y) || towerAt(g, x, y)) return false;
  clearClone(g, x, y);
  t.x = x;
  t.y = y;
  t.moveWait = g.phase === 'wave' ? s.every : 0;
  return true;
}

function reload(g: Game, uid: number): boolean {
  const t = towerById(g, uid);
  const s = t && TOWERS[t.id].skill;
  // tapping shortens the wait; it does nothing when the gun is full or already nearly ready
  if (!canEdit(g) || !t || s?.t !== 'reload' || t.ammo >= s.shots || (t.ammo === 0 && t.cooldown <= s.manual)) return false;
  t.ammo = 0;
  t.cooldown = s.manual;
  return true;
}

// ---- Elements and waves ----
/** The level an element will have once every elemental already picked for it is dead. */
export const pledged = (g: Game, x: Element) => g.levels[x] + g.waiting.filter((w) => w === x).length + g.creeps.filter((c) => c.boss === x).length;

function take(g: Game, choice: Element | 'interest'): boolean {
  if (g.phase !== 'pick') return false;
  if (choice === 'interest') g.invest++;
  else {
    if (!ELEMENTS.includes(choice) || pledged(g, choice) >= RULES.maxElementLevel) return false;
    g.waiting.push(choice);
  }
  g.phase = 'prep';
  return true;
}

const newCreep = (g: Game, hp: number, dist = 0, wave = g.wave): Creep => ({ uid: g.nextId++, hp, maxHp: hp, dist, wave, timer: 0, immune: 0, fast: 0, dots: [], napalm: [], loans: [], lastBy: 0 });

function call(g: Game, x: Element): boolean {
  const i = g.waiting.indexOf(x);
  if (i < 0 || (g.phase !== 'prep' && g.phase !== 'wave')) return false;
  const level = pledged(g, x) - g.waiting.filter((w) => w === x).length;
  const c = newCreep(g, creepHp(g) * RULES.bossHp[Math.min(level, RULES.bossHp.length - 1)]);
  c.boss = x;
  g.waiting.splice(i, 1);
  g.creeps.push(c);
  return true;
}

/** In a race each player rolls their own, from the room's seed, their seat and the wave, so others can check it. */
const raceRoll = (g: Game) => random({ rng: (g.config.seed ^ Math.imul(g.wave, 0x9e3779b1) ^ Math.imul(g.config.player ?? 0, 0x85ebca6b)) | 0 } as Game);

/** Random mode: the pick is rolled for the player. */
function summon(g: Game, roll?: number) {
  const choices: (Element | 'interest')[] = ELEMENTS.filter((x) => pledged(g, x) < RULES.maxElementLevel && g.wave >= RULES.randomLevelWave[pledged(g, x)]);
  if (!g.randomInterest) choices.push('interest');
  if (!choices.length) { g.phase = 'prep'; return; }
  const choice = choices[Math.floor((roll ?? random(g)) * choices.length)];
  if (choice === 'interest') g.randomInterest = true;
  take(g, choice);
  g.lastSummon = choice;
  if (choice !== 'interest') call(g, choice); // random elementals come at once, as in the original
}

/** In a race the next wave can be called while earlier ones are still on the board. */
function start(g: Game): boolean {
  const early = !!g.config.race && g.phase === 'wave';
  if (g.phase !== 'prep' && !early) return false;
  if (early) {
    if (g.wave >= totalWaves(g)) return false;
    g.wave++;
  }
  g.phase = 'wave';
  if (g.toSpawn > 0) g.queued.push(g.wave);
  else spawn(g, g.wave);
  g.open.push(g.wave);
  for (const t of g.towers) { t.oldSpend += t.newSpend; t.newSpend = 0; }
  roll(g, g.wave); // normally done already, when the break began
  return true;
}

/** Races have no pause to pick in: the roll for every fifth wave's element is made by the machine. */
function roll(g: Game, wave: number): boolean {
  if (!g.config.race || wave <= 1 || (wave - 1) % RULES.pickEvery !== 0 || g.rolled === wave || wave > totalWaves(g)) return false;
  const { phase, wave: now } = g;
  // the guardian is as strong as the wave it comes before
  g.wave = wave;
  g.phase = 'pick';
  summon(g, raceRoll(g));
  g.wave = now;
  g.phase = phase;
  g.rolled = wave;
  return true;
}

/** As in the original map, the guardian comes out when the break starts, ahead of the next wave. */
function rest(g: Game): boolean {
  if (g.phase !== 'prep' && g.phase !== 'wave') return false;
  return roll(g, (g.phase === 'wave' ? g.wave : g.wave - 1) + 1);
}

function spawn(g: Game, wave: number) {
  g.spawning = wave;
  g.toSpawn = RULES.creepsPerWave;
  g.spawnTimer = 0;
}

/** Waves cleared in order; a later wave finished first waits for the earlier ones. */
export const clearedWaves = (g: Game) => (g.open.length ? g.open[0] - 1 : g.phase === 'prep' || g.phase === 'pick' ? g.wave - 1 : g.wave);

/** What a wave would pay in interest on the gold held now; `capped` when holding more would add nothing. */
export function interestDue(g: Game, wave = g.open[0] ?? g.wave) {
  const cap = Math.floor(bounty(g, wave) * RULES.creepsPerWave * RULES.interestCapOfBounty);
  const raw = Math.floor(g.gold * interestRate(g));
  return { amount: Math.min(raw, cap), capped: raw >= cap };
}

function endWave(g: Game, wave: number) {
  g.lastInterest = interestDue(g, wave).amount;
  g.interestPaid += g.lastInterest;
  g.gold += g.lastInterest;
  g.open.splice(g.open.indexOf(wave), 1);
  g.creeps = g.creeps.filter((c) => !c.decoy || c.wave !== wave);
  if (g.open.length) return;
  g.zones = [];
  g.towers = g.towers.filter((t) => !t.ghost);
  if (g.wave >= totalWaves(g)) { g.phase = 'won'; return; }
  g.phase = !g.config.race && g.wave % RULES.pickEvery === 0 ? 'pick' : 'prep';
  g.wave++;
  if (g.phase === 'pick' && g.config.randomElements) summon(g);
}

/** The only way a player changes a game. Accepted commands are logged. */
export function apply(g: Game, cmd: Command): boolean {
  const done = cmd.t === 'build' ? build(g, cmd.x, cmd.y, cmd.id)
    : cmd.t === 'upgrade' ? upgrade(g, cmd.uid, cmd.id)
    : cmd.t === 'sell' ? sell(g, cmd.uid)
    : cmd.t === 'move' ? move(g, cmd.uid, cmd.x, cmd.y)
    : cmd.t === 'reload' ? reload(g, cmd.uid)
    : cmd.t === 'pick' ? take(g, cmd.choice)
    : cmd.t === 'call' ? call(g, cmd.element)
    : cmd.t === 'break' ? rest(g)
    : start(g);
  if (done) g.log.push({ tick: g.ticks, cmd });
  return done;
}

export const active = (g: Game) => g.phase === 'wave' || (g.phase === 'prep' && g.creeps.length > 0);

/** Rebuild a game from its log; `until` runs the clock on after the last command. */
export function replay(config: Config, log: Game['log'], until = 0): Game {
  const g = createGame(config);
  for (const { tick, cmd } of log) {
    while (g.ticks < tick && active(g)) step(g);
    if (g.ticks !== tick || !apply(g, cmd)) throw new Error(`replay diverged at tick ${g.ticks} (${cmd.t})`);
  }
  while (g.ticks < until && active(g)) step(g);
  return g;
}

/** Plays a growing log forward for someone watching: never past `until`, so a command still on its way fits in. */
export function follow(g: Game, log: Game['log'], next: number, until: number): number {
  for (;;) {
    const e = log[next], due = !!e && e.tick <= until;
    while (g.ticks < (due ? e.tick : until) && active(g)) step(g);
    if (!due) return next;
    try { apply(g, e.cmd); } catch { /* a broken entry must not stop the picture */ }
    next++;
  }
}

/** Bring a fresh board back to where a reloaded page left it: its own commands up to `ticks`, then
 * the `away` milliseconds since, starting each wave that fell due (`starts`, ms after the page was last seen). */
export function rejoin(g: Game, log: Game['log'], ticks: number, away: number, starts: number[]) {
  follow(g, log, 0, ticks);
  const step_ms = RULES.tick * 1000, steps = Math.floor(Math.min(away, 600_000) / step_ms);
  const called = () => (g.phase === 'wave' ? g.wave : g.wave - 1);
  for (let i = 0; i <= steps; i++) {
    while (called() < starts.length && starts[called()] <= i * step_ms && g.phase !== 'won' && apply(g, { t: 'start' })) { /* due */ }
    // a break that began while the page was away brings its guardian out too (refused for other waves)
    if (called() < starts.length && starts[called()] - RULES.breakMs <= i * step_ms) apply(g, { t: 'break' });
    if (i < steps) step(g);
  }
}

/** Does a board's own command log, played to `ticks`, give the numbers its owner reported? */
export function bearsOut(config: Partial<Config> & { seed: number }, log: Game['log'], claim: { ticks: number; lives: number; gold: number; cleared: number }) {
  const g = createGame(config);
  follow(g, log, 0, claim.ticks);
  return g.lives === claim.lives && g.gold === claim.gold && clearedWaves(g) >= claim.cleared;
}

/** Short fingerprint of everything that matters, for comparing two devices. */
export function fingerprint(g: Game): string {
  const text = JSON.stringify([g.ticks, g.wave, g.phase, g.gold, g.lives, g.rng, g.levels, g.towers.map((t) => [t.id, t.x, t.y]), g.creeps.map((c) => [c.uid, Math.round(c.hp), Math.round(c.dist * 1000)])]);
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 0x01000193);
  return (h >>> 0).toString(16);
}

// ---- Combat ----
type Pos = { x: number; y: number };
const between = (a: Pos, b: Pos) => Math.sqrt((a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y)) * UNITS_PER_CELL;
/** Distance from p to the segment a-b, in map units. */
function offLine(p: Pos, a: Pos, b: Pos) {
  const dx = b.x - a.x, dy = b.y - a.y, len = dx * dx + dy * dy;
  const k = len ? Math.max(0, Math.min(1, ((p.x - a.x) * dx + (p.y - a.y) * dy) / len)) : 0;
  return between(p, { x: a.x + dx * k, y: a.y + dy * k });
}
const alive = (c: Creep) => c.hp > 0 && c.dist <= PATH_LENGTH;
const on = <T extends { until: number }>(g: Game, b: T | undefined) => (b && b.until > g.ticks ? b : undefined);
/** Keep the stronger of two effects; equal strength refreshes the time. */
const stronger = (g: Game, old: { amount: number; until: number } | undefined, amount: number, seconds: number) => {
  const now = on(g, old);
  return now && now.amount > amount ? now : { amount, until: g.ticks + ticksFor(seconds) };
};

/** Every creep within radius of a point (map units). */
function around(g: Game, p: Pos, radius: number) {
  return g.creeps.filter((c) => alive(c) && between(pointAt(c.dist), p) <= radius);
}

// 0.94 to the power of the armour points; whole and half points only, by multiplication so every device agrees
const shredKept = (points: number) => grow(1, RULES.armorFactor, Math.floor(points)) * (points % 1 ? Math.sqrt(RULES.armorFactor) : 1);

/**
 * `share` is how many creeps the attack is meant to catch. An elemental stands alone,
 * so a group attack lands on it in full.
 */
function hurt(g: Game, c: Creep, amount: number, attack: Attack, share: number, by: number, line: string) {
  if (c.hp <= 0 || c.immune > g.ticks) return 0;
  const armor = c.boss ?? armorOf(g, c.wave);
  // Armour shred and damage amplifiers do not multiply each other: the stronger one counts.
  const shred = on(g, c.shred), amp = on(g, c.amp);
  const extra = Math.max(amp?.amount ?? 0, shred ? 1 - shredKept(shred.amount) : 0);
  const done = amount * (c.boss ? share : 1) * multiplier(attack, armor) * (1 + extra);
  g.dealt[line] = (g.dealt[line] ?? 0) + Math.min(done, c.hp);
  c.hp -= done;
  c.lastBy = by;
  return done;
}

const drawFx = (g: Game, kind: Fx['kind'], a: Pos, b: Pos, r: number, attack: Attack, seconds = 0.08) =>
  g.fx.push({ kind, x1: a.x, y1: a.y, x2: b.x, y2: b.y, r: r / UNITS_PER_CELL, attack, until: g.ticks + Math.max(1, ticksFor(seconds)) });

const BUFFERS = new Set(['buff', 'clone']);

/** Buffs and clones are cast by themselves, on the most valuable tower within reach. */
function cast(g: Game, t: Tower, s: Extract<Skill, { t: 'buff' | 'clone' }>) {
  const from = { x: t.x + 0.5, y: t.y + 0.5 };
  const reach = s.t === 'buff' ? s.range : TOWERS[t.id].range;
  let best: Tower | undefined;
  for (const o of g.towers) {
    if (o === t || o.ghost || BUFFERS.has(TOWERS[o.id].skill?.t ?? '') || between(from, { x: o.x + 0.5, y: o.y + 0.5 }) > reach) continue;
    if (s.t === 'buff') {
      const old = on(g, s.stat === 'damage' ? o.damage : o.speed);
      if (old && old.amount >= s.amount) continue;
    }
    if (!best || TOWERS[o.id].cost > TOWERS[best.id].cost) best = o;
  }
  if (!best) return;
  if (s.t === 'buff') {
    t.ability = s.every;
    const buff = { amount: s.amount, until: g.ticks + ticksFor(s.lasts) };
    if (s.stat === 'damage') best.damage = { ...buff, by: t.uid };
    else best.speed = { ...buff, by: t.uid };
    return;
  }
  // The clone is as strong as its caster's budget, never stronger than the original.
  const free: { x: number; y: number }[] = [];
  for (let y = 0; y < ROWS; y++) for (let x = 0; x < COLS; x++)
    if (canBuildOn(x, y) && !g.towers.some((o) => o.x === x && o.y === y) && between(from, { x: x + 0.5, y: y + 0.5 }) <= reach) free.push({ x, y });
  if (!free.length) return; // no room: try again later
  const cell = free[Math.floor(random(g) * free.length)];
  t.ability = s.every;
  const ghost = newTower(g, cell.x, cell.y, best.id, 0);
  ghost.ghost = { born: g.ticks, until: g.ticks + ticksFor(Math.min(s.lasts, s.every)), scale: Math.min(1, TOWERS[t.id].dps / TOWERS[best.id].dps) };
  ready(ghost);
  g.towers.push(ghost);
}

/** One attack of one tower at creep `c`. */
function attack(g: Game, t: Tower, c: Creep) {
  const def = TOWERS[t.id], s: Skill = def.skill ?? { t: 'plain' }, line = lineOf(t.id);
  const from = { x: t.x + 0.5, y: t.y + 0.5 }, at = pointAt(c.dist);
  const damage = (def.dps * def.cooldown / def.share) * (CALIBRATION[line] ?? 1) * (1 + (on(g, t.damage)?.amount ?? 0)) * (t.ghost?.scale ?? 1);
  const hit = (v: Creep, part = 1) => hurt(g, v, damage * part, def.attack, def.share, t.uid, line);
  const area = (p: Pos, radius: number, part = 1) => { for (const v of around(g, p, radius)) hit(v, part); drawFx(g, 'ring', p, p, radius, def.attack); };
  const splash = () => {
    if (!def.splash) { hit(c); return; }
    const [full, half] = def.splash;
    for (const v of g.creeps) {
      if (!alive(v)) continue;
      const away = between(pointAt(v.dist), at);
      if (away <= full) hit(v, 1);
      else if (away <= half) hit(v, 0.5);
    }
    drawFx(g, 'ring', at, at, half, def.attack);
  };
  const later = (seconds: number, p: Pos, radius: number, part: number) =>
    g.zones.push({ t: 'blast', at: g.ticks + ticksFor(seconds), x: p.x, y: p.y, radius, damage: damage * part, attack: def.attack, share: def.share, by: t.uid });
  // a point `length` map units from the tower, through the target
  const beyond = (length: number) => {
    const d = between(from, at) || 1;
    return { x: from.x + ((at.x - from.x) * length) / d, y: from.y + ((at.y - from.y) * length) / d };
  };
  const along = (end: Pos, width: number) => {
    for (const v of g.creeps) if (alive(v) && offLine(pointAt(v.dist), from, end) <= width) hit(v);
    drawFx(g, 'line', from, end, width, def.attack, 0.12);
  };
  const dot = (v: Creep, total: number, seconds: number) => {
    v.dots = v.dots.filter((d) => d.by !== t.uid);
    v.dots.push({ by: t.uid, dps: total / seconds, attack: def.attack, share: def.share, until: g.ticks + ticksFor(seconds) });
  };
  const same = t.target === c.uid;
  t.target = c.uid;
  // the screen draws the shot from `firedAt` and `aim`; extra targets still need their own line
  if (def.skill?.t === 'multi') drawFx(g, 'shot', from, at, 0, def.attack);

  switch (s.t) {
    case 'ramp': t.stacks = same ? Math.min(s.max, t.stacks + 1) : 0; hit(c, 1 + s.step * t.stacks); break;
    case 'helix': { const end = beyond(def.range); along(end, s.width); area(end, s.radius); break; }
    case 'chain': {
      const done = new Set([c.uid]);
      let last = c;
      hit(c);
      for (let i = 1; i <= s.bounces; i++) {
        const p = pointAt(last.dist);
        const next = around(g, p, s.jump).filter((v) => !done.has(v.uid)).sort((a, b) => between(pointAt(a.dist), p) - between(pointAt(b.dist), p))[0];
        if (!next) break;
        done.add(next.uid);
        drawFx(g, 'shot', p, pointAt(next.dist), 0, def.attack);
        hit(next, 1 + s.gain * i);
        last = next;
      }
      break;
    }
    case 'fragments': {
      area(at, s.radius);
      // the two small bombs fall along the path, ahead and behind
      for (const side of [-1, 1]) later(0.3, pointAt(Math.max(0, c.dist + (side * s.spread) / UNITS_PER_CELL)), s.radius, 1);
      break;
    }
    case 'growing': t.stacks = same ? t.stacks + 1 : 0; area(at, Math.min(s.max, s.base + s.step * t.stacks)); break;
    case 'aftershock': area(at, s.radius); later(0.5, at, s.radius / 2, s.second); break;
    case 'toss': hit(c); if (random(g) < s.chance) later(1, at, s.radius, 1); break;
    case 'missing': hit(c, Math.min(s.cap, c.maxHp / Math.max(1, c.hp))); break;
    case 'burn': for (const v of around(g, at, s.radius)) dot(v, damage, s.lasts); drawFx(g, 'ring', at, at, s.radius, def.attack, 0.3); break;
    case 'boomerang': along(beyond(s.reach), s.width); break;
    case 'frenzy': splash(); t.stacks++; break;
    case 'quake': splash(); if (random(g) < s.chance) { area(at, s.radius, s.bonus); t.count++; } break; // counted for the screen
    case 'near': hit(c, Math.max(0.4, Math.min(3, 600 / Math.max(1, between(from, at))))); break;
    case 'far': hit(c, Math.max(0.2, Math.min(1.6, between(from, at) / 700))); break;
    case 'reload': splash(); t.ammo--; break;
    case 'polar': {
      hit(c);
      if (c.hp > 0 && !c.boss && !c.loans.length && c.immune <= g.ticks) {
        const taken = c.hp * s.cut;
        c.hp -= taken;
        c.loans.push({ hp: taken, at: g.ticks + ticksFor(s.lasts) });
      }
      c.amp = stronger(g, c.amp, s.amp, s.lasts);
      break;
    }
    case 'kill': {
      const done = hit(c);
      // elementals cannot be killed outright
      if (done && c.hp > 0 && !c.boss && random(g) < Math.min(s.cap, done / c.hp)) { g.dealt[line] += c.hp; c.hp = 0; }
      break;
    }
    case 'orbs': for (const v of around(g, from, s.radius)) hit(v); drawFx(g, 'ring', from, from, s.radius, def.attack, 0.25); break;
    case 'napalm': {
      splash();
      for (const v of around(g, at, def.splash?.[1] ?? 100)) {
        v.napalm = v.napalm.filter((n) => n.until > g.ticks).slice(-19);
        v.napalm.push({ damage: damage * s.share, radius: s.radius, attack: def.attack, share: def.share, until: g.ticks + ticksFor(s.lasts) });
      }
      break;
    }
    case 'curse': hit(c); for (const v of around(g, at, s.radius)) v.amp = stronger(g, v.amp, s.amp, s.lasts); break;
    case 'slow': for (const v of around(g, at, s.radius)) { hit(v); v.slow = stronger(g, v.slow, s.slow, s.lasts); } drawFx(g, 'ring', at, at, s.radius, def.attack); break;
    case 'shred': {
      for (const v of around(g, at, s.radius)) {
        v.shred = stronger(g, v.shred, s.armor, s.lasts);
        if (s.dot) dot(v, damage, s.lasts);
      }
      if (!s.dot) splash();
      else drawFx(g, 'ring', at, at, s.radius, def.attack, 0.3);
      break;
    }
    case 'roots': for (const v of around(g, at, s.radius)) { dot(v, damage, s.lasts); v.slow = stronger(g, v.slow, s.slow, s.lasts); } drawFx(g, 'ring', at, at, s.radius, def.attack, 0.3); break;
    case 'tornado': {
      g.zones = g.zones.filter((z) => !(z.t === 'tornado' && z.by === t.uid));
      g.zones.push({ t: 'tornado', by: t.uid, x: at.x, y: at.y, radius: s.radius, dps: damage / def.cooldown, slow: s.slow, attack: def.attack, share: def.share, until: g.ticks + ticksFor(s.lasts) });
      break;
    }
    case 'charge': {
      hit(c);
      if (++t.count % s.every === 0) {
        t.power = Math.min(s.levels, t.power + 1);
        area(at, s.radius, 3 + t.power / 2);
      }
      break;
    }
    default: splash();
  }
}

function fire(g: Game) {
  const dt = RULES.tick;
  for (const t of [...g.towers]) {
    const def = TOWERS[t.id], s = def.skill;
    if (t.moveWait > 0) t.moveWait -= dt;
    if (s && (s.t === 'buff' || s.t === 'clone') && !t.ghost) {
      if (t.ability > 0) t.ability -= dt;
      if (t.ability <= 0) cast(g, t, s);
    }
    t.cooldown -= dt * (1 + (on(g, t.speed)?.amount ?? 0)) * (s?.t === 'frenzy' ? 1 + Math.min(s.max, t.stacks * s.step) : 1);
    if (t.cooldown > 0) continue;
    if (s?.t === 'reload' && t.ammo <= 0) t.ammo = s.shots;
    const from = { x: t.x + 0.5, y: t.y + 0.5 };
    const inReach = g.creeps.filter((c) => alive(c) && between(pointAt(c.dist), from) <= def.range);
    if (!inReach.length) { t.cooldown = 0; if (s?.t === 'frenzy') t.stacks = 0; continue; }
    // Furthest along first. A tower that builds up on one creep stays on it.
    inReach.sort((a, b) => b.dist - a.dist || a.uid - b.uid);
    const held = (s?.t === 'ramp' || s?.t === 'growing') && inReach.find((c) => c.uid === t.target);
    const targets = s?.t === 'multi' ? inReach.slice(0, s.targets) : [held || inReach[0]];
    t.firedAt = g.ticks;
    t.aim = pointAt(targets[0].dist);
    t.aimUid = targets[0].uid;
    for (const c of targets) attack(g, t, c);
    t.cooldown += def.cooldown;
    if (s?.t === 'reload' && t.ammo <= 0) t.cooldown = s.time;
  }
}

/** Damage that is not a tower attacking: delayed blasts, tornados, burning. */
function linger(g: Game) {
  const byTower = (uid: number) => { const t = g.towers.find((o) => o.uid === uid); return t ? lineOf(t.id) : 'gone'; };
  g.zones = g.zones.filter((z) => {
    if (z.t === 'blast') {
      if (z.at > g.ticks) return true;
      for (const c of around(g, z, z.radius)) hurt(g, c, z.damage, z.attack, z.share, z.by, byTower(z.by));
      drawFx(g, 'ring', z, z, z.radius, z.attack, 0.12);
      return false;
    }
    if (z.until <= g.ticks) return false;
    for (const c of around(g, z, z.radius)) {
      hurt(g, c, z.dps * RULES.tick, z.attack, z.share, z.by, byTower(z.by));
      c.slow = stronger(g, c.slow, z.slow, 0.2);
    }
    return true;
  });
  for (const c of g.creeps) {
    c.dots = c.dots.filter((d) => d.until > g.ticks);
    for (const d of c.dots) hurt(g, c, d.dps * RULES.tick, d.attack, d.share, d.by, byTower(d.by));
    c.loans = c.loans.filter((l) => {
      if (l.at > g.ticks) return true;
      if (c.hp > 0) c.hp = Math.min(c.maxHp, c.hp + l.hp);
      return false;
    });
  }
}

function traits(g: Game) {
  const born: Creep[] = [];
  for (const c of g.creeps) {
    if (!c.trait || c.hp <= 0) continue;
    c.timer += RULES.tick;
    if (c.trait === 'shield' && c.timer >= TRAITS.shieldEvery) { c.timer = 0; c.immune = g.ticks + ticksFor(TRAITS.shieldFor); }
    if (c.trait === 'fast' && c.timer >= TRAITS.fastEvery) { c.timer = 0; c.fast = g.ticks + ticksFor(TRAITS.fastFor); }
    // a creep that has been hit leaves a fake copy behind, which draws fire
    if (c.trait === 'decoy' && c.timer >= TRAITS.decoyEvery && c.hp < c.maxHp) {
      c.timer = 0;
      const copy = newCreep(g, c.hp, c.dist, c.wave);
      copy.decoy = g.ticks + ticksFor(TRAITS.decoyFor);
      born.push(copy);
    }
  }
  g.creeps.push(...born);
}

function deaths(g: Game) {
  // Napalm and healing can change who is alive, so repeat until nothing else dies.
  for (;;) {
    const dead = g.creeps.filter((c) => c.hp <= 0);
    if (!dead.length) return;
    for (const c of dead) {
      if (c.trait === 'revive' && !c.revived) {
        c.revived = true;
        c.hp = c.maxHp * TRAITS.reviveHp;
        c.dots = [];
        continue;
      }
      g.creeps.splice(g.creeps.indexOf(c), 1);
      const killer = g.towers.find((t) => t.uid === c.lastBy);
      const p = pointAt(c.dist);
      for (const n of c.napalm) if (n.until > g.ticks) {
        for (const v of around(g, p, n.radius)) hurt(g, v, n.damage, n.attack, n.share, c.lastBy, killer ? lineOf(killer.id) : 'gone');
        drawFx(g, 'ring', p, p, n.radius, n.attack, 0.12);
      }
      if (c.decoy) continue;
      g.kills++;
      if (c.trait === 'heal') for (const v of around(g, p, TRAITS.healRange)) v.hp = Math.min(v.maxHp, v.hp + v.maxHp * TRAITS.healPart);
      if (c.boss) { g.levels[c.boss]++; continue; }
      const s = killer && TOWERS[killer.id].skill;
      g.goldPart += bounty(g, c.wave) * (s?.t === 'bounty' ? s.extra : 0);
      const extra = Math.floor(g.goldPart);
      g.goldPart -= extra;
      g.gold += bounty(g, c.wave) + extra;
      if (s?.t === 'lives' && killer && ++killer.count % s.every === 0) g.lives++;
      if (s?.t === 'bounty' && killer) killer.count++; // counted for the screen
    }
  }
}

/** One tick of the game clock. */
export function step(g: Game) {
  // the clock stands still between waves, so a beam or ring would stay on the field for good
  g.fx = active(g) ? g.fx.filter((f) => f.until > g.ticks) : [];
  if (!active(g)) return;
  g.ticks++;
  const dt = RULES.tick;
  const fighting = g.phase === 'wave';
  if (fighting) g.spawnTimer -= dt;
  if (fighting && g.toSpawn > 0 && g.spawnTimer <= 0) {
    const c = newCreep(g, creepHp(g, g.spawning), 0, g.spawning);
    c.trait = waveOf(g, g.spawning).trait;
    // creeps do not all use their trick at the same moment
    if (c.trait === 'shield') c.timer = random(g) * TRAITS.shieldEvery;
    if (c.trait === 'decoy') c.timer = random(g) * TRAITS.decoyEvery;
    g.creeps.push(c);
    g.toSpawn--;
    g.spawnTimer += RULES.spawnGap;
  }
  if (fighting && g.toSpawn === 0 && g.queued.length) spawn(g, g.queued.shift()!);
  for (const c of g.creeps) {
    const slow = on(g, c.slow)?.amount ?? 0;
    c.dist += (RULES.creepSpeed / UNITS_PER_CELL) * dt * (1 - slow) * (c.fast > g.ticks ? TRAITS.fastBoost : 1);
  }
  g.towers = g.towers.filter((t) => !t.ghost || t.ghost.until > g.ticks);
  traits(g);
  fire(g);
  linger(g);
  deaths(g);

  const left: Creep[] = [];
  for (const c of g.creeps) {
    if (c.decoy) { if (c.decoy > g.ticks && c.dist <= PATH_LENGTH) left.push(c); continue; }
    if (c.dist <= PATH_LENGTH) left.push(c);
    else if (c.boss) {
      g.lives -= RULES.bossLeakLives;
      c.dist = 0;
      left.push(c);
    } else {
      g.lives--;
      if (g.config.leak === 'loop') { c.dist = 0; left.push(c); } // costs a life every lap
    }
  }
  g.creeps = left;
  if (g.lives <= 0) { g.lives = 0; g.phase = 'lost'; return; }
  if (!fighting) return;
  for (const w of [...g.open]) {
    const coming = (g.toSpawn > 0 && g.spawning === w) || g.queued.includes(w);
    if (!coming && !g.creeps.some((c) => c.wave === w && !c.boss && !c.decoy)) endWave(g, w);
  }
}

// Game rules only: no DOM, no canvas. The browser and the headless playtest both use this.
import { BUILD_ROWS, COLS, ROWS, UNITS_PER_CELL, WAYPOINTS } from './map.ts';
import { CYCLE, DIFFICULTY, ELEMENTS, INFO, TIERS, isBasic, RULES, WAVE_ARMOR, type Armor, type Difficulty, type Element, type Kind, type LeakRule } from './data.ts';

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
/** Range in cells. */
export const rangeOf = (kind: Kind) => INFO[kind].range / UNITS_PER_CELL;

export interface Tower { x: number; y: number; kind: Kind; tier: number; cooldown: number; oldSpend: number; newSpend: number }
export interface Creep { hp: number; maxHp: number; dist: number; boss?: Element }
export interface Shot { x1: number; y1: number; x2: number; y2: number; kind: Kind; ttl: number }
export interface Game {
  phase: 'pick' | 'prep' | 'wave' | 'won' | 'lost';
  wave: number; // 1-based: the wave being prepared or fought
  gold: number;
  lives: number;
  levels: Record<Element, number>;
  invest: number;
  towers: Tower[];
  creeps: Creep[];
  shots: Shot[];
  toSpawn: number;
  spawnTimer: number;
  lastInterest: number;
  difficulty: Difficulty;
  leak: LeakRule;
  armors: Armor[]; // armour of each wave in this game
  randomElements: boolean;
  randomWaves: boolean;
  rng: number;
  lastSummon: Element | 'interest' | null;
  randomInterest: boolean; // random mode grants interest at most once
  waiting: Element[]; // elementals picked but not yet called
}
export interface Modes { randomElements?: boolean; randomWaves?: boolean; seed?: number }

/** Seeded, so that a game can be restored or replayed. */
function random(g: Game): number {
  g.rng = (g.rng + 0x6d2b79f5) | 0;
  let t = Math.imul(g.rng ^ (g.rng >>> 15), 1 | g.rng);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
}

function shuffleWaves(g: Game) {
  const first = RULES.fixedFirstWaves, last = g.armors.length - RULES.fixedLastWaves - 1;
  for (let i = last; i > first; i--) {
    const j = first + Math.floor(random(g) * (i - first + 1));
    [g.armors[i], g.armors[j]] = [g.armors[j], g.armors[i]];
  }
}

/** Random mode: the pick is rolled for the player. */
function summon(g: Game) {
  const choices: (Element | 'interest')[] = ELEMENTS.filter((x) => pledged(g, x) < RULES.maxElementLevel && g.wave >= RULES.randomLevelWave[pledged(g, x)]);
  if (!g.randomInterest) choices.push('interest');
  if (!choices.length) { g.phase = 'prep'; return; }
  const choice = choices[Math.floor(random(g) * choices.length)];
  if (choice === 'interest') g.randomInterest = true;
  pick(g, choice);
  g.lastSummon = choice;
  if (choice !== 'interest') callElemental(g, choice); // random elementals come at once, as in the original
}

export function createGame(difficulty: Difficulty = 'normal', leak: LeakRule = 'remove', modes: Modes = {}): Game {
  const g: Game = {
    phase: 'prep', wave: 1, gold: RULES.startGold, lives: RULES.lives,
    levels: Object.fromEntries(ELEMENTS.map((e) => [e, 0])) as Record<Element, number>,
    invest: 0, towers: [], creeps: [], shots: [], toSpawn: 0, spawnTimer: 0, lastInterest: 0, difficulty, leak,
    armors: [...WAVE_ARMOR], randomElements: !!modes.randomElements, randomWaves: !!modes.randomWaves,
    rng: modes.seed ?? Math.floor(Math.random() * 2 ** 31), lastSummon: null, randomInterest: false, waiting: [],
  };
  if (g.randomWaves) shuffleWaves(g);
  return g;
}

export const tiersOf = (kind: Kind) => TIERS[kind];
export const creepHp = (g: Game) =>
  Math.round(RULES.baseHp * RULES.hpGrowth ** (g.wave - 1) * DIFFICULTY[g.difficulty].hp * (g.wave <= RULES.pickEvery ? RULES.earlyHp : 1)
    * (g.randomElements && g.difficulty === 'hard' && g.wave > RULES.pickEvery ? RULES.randomHardHp : 1));
export const bounty = (wave: number) => Math.floor(RULES.bountyGrowth ** (wave - 1));
export const interestRate = (g: Game) => RULES.interestBase + RULES.interestStep * g.invest;
export const armorOf = (g: Game, wave = g.wave): Armor => g.armors[wave - 1];

export function multiplier(kind: Kind, armor: Armor): number {
  if (isBasic(kind)) return 1;
  if (armor === 'C') return 0.8;
  return CYCLE[kind].beats === armor ? 2 : CYCLE[kind].weak === armor ? 0.5 : 1;
}

/** The level an element will have once every elemental already picked for it is dead. */
export const pledged = (g: Game, x: Element) => g.levels[x] + g.waiting.filter((w) => w === x).length + g.creeps.filter((c) => c.boss === x).length;

/**
 * Spend the lumber earned after every fifth wave, as in the original: an element, or interest.
 * An element level is won by killing its elemental, which the player calls when ready.
 */
export function pick(g: Game, choice: Element | 'interest'): boolean {
  if (g.phase !== 'pick') return false;
  if (choice === 'interest') g.invest++;
  else {
    if (pledged(g, choice) >= RULES.maxElementLevel) return false;
    g.waiting.push(choice);
  }
  g.phase = 'prep';
  return true;
}

/** Send a waiting elemental down the path. */
export function callElemental(g: Game, x: Element): boolean {
  const i = g.waiting.indexOf(x);
  if (i < 0 || (g.phase !== 'prep' && g.phase !== 'wave')) return false;
  const hp = creepHp(g) * RULES.bossHp[pledged(g, x) - g.waiting.filter((w) => w === x).length];
  g.waiting.splice(i, 1);
  g.creeps.push({ hp, maxHp: hp, dist: 0, boss: x });
  return true;
}

const canEdit = (g: Game) => g.phase === 'prep' || g.phase === 'wave';
export const towerAt = (g: Game, x: number, y: number) => g.towers.find((t) => t.x === x && t.y === y);

export function build(g: Game, x: number, y: number, kind: Kind): boolean {
  const tier = tiersOf(kind)[0];
  if (!canEdit(g) || !canBuildOn(x, y) || towerAt(g, x, y)) return false;
  if (g.gold < tier.cost || (!isBasic(kind) && g.levels[kind] < tier.level)) return false;
  g.gold -= tier.cost;
  g.towers.push({ x, y, kind, tier: 0, cooldown: 0, oldSpend: 0, newSpend: tier.cost });
  return true;
}

export function upgradeCost(t: Tower): number | null {
  const tiers = tiersOf(t.kind);
  return t.tier + 1 < tiers.length ? tiers[t.tier + 1].cost - tiers[t.tier].cost : null;
}

export function upgrade(g: Game, t: Tower): boolean {
  const cost = upgradeCost(t);
  if (!canEdit(g) || cost === null || g.gold < cost) return false;
  if (!isBasic(t.kind) && g.levels[t.kind] < tiersOf(t.kind)[t.tier + 1].level) return false;
  g.gold -= cost;
  t.newSpend += cost;
  t.tier++;
  return true;
}

/** Money spent since the last wave started is refunded in full, the rest at 75% (100% with random elements, as in the original). */
export const sellValue = (g: Game, t: Tower) => t.newSpend + Math.floor(t.oldSpend * (g.randomElements ? 1 : RULES.refundOld));

export function sell(g: Game, t: Tower): boolean {
  const i = g.towers.indexOf(t);
  if (!canEdit(g) || i < 0) return false;
  g.gold += sellValue(g, t);
  g.towers.splice(i, 1);
  return true;
}

export function startWave(g: Game): boolean {
  if (g.phase !== 'prep') return false;
  g.phase = 'wave';
  g.toSpawn = RULES.creepsPerWave;
  g.spawnTimer = 0;
  for (const t of g.towers) { t.oldSpend += t.newSpend; t.newSpend = 0; }
  return true;
}

function endWave(g: Game) {
  const cap = Math.floor(bounty(g.wave) * RULES.creepsPerWave * RULES.interestCapOfBounty);
  g.lastInterest = Math.min(Math.floor(g.gold * interestRate(g)), cap);
  g.gold += g.lastInterest;
  g.shots = [];
  if (g.wave >= RULES.waves) { g.phase = 'won'; return; }
  g.phase = g.wave % RULES.pickEvery === 0 ? 'pick' : 'prep';
  g.wave++;
  if (g.phase === 'pick' && g.randomElements) summon(g);
}

export function step(g: Game, dt: number) {
  for (const s of g.shots) s.ttl -= dt;
  g.shots = g.shots.filter((s) => s.ttl > 0);
  // Only elementals can be on the path between waves.
  const fighting = g.phase === 'wave';
  if (!fighting && !(g.phase === 'prep' && g.creeps.length)) return;

  if (fighting) g.spawnTimer -= dt;
  if (fighting && g.toSpawn > 0 && g.spawnTimer <= 0) {
    const hp = creepHp(g);
    g.creeps.push({ hp, maxHp: hp, dist: 0 });
    g.toSpawn--;
    g.spawnTimer += RULES.spawnGap;
  }
  for (const c of g.creeps) c.dist += (RULES.creepSpeed / UNITS_PER_CELL) * dt;

  const armor = armorOf(g);
  const at = g.creeps.map((c) => pointAt(c.dist));
  for (const t of g.towers) {
    t.cooldown -= dt;
    if (t.cooldown > 0) continue;
    const info = INFO[t.kind], tx = t.x + 0.5, ty = t.y + 0.5;
    let best = -1;
    g.creeps.forEach((c, i) => {
      if (c.hp > 0 && c.dist <= PATH_LENGTH && Math.hypot(at[i].x - tx, at[i].y - ty) <= rangeOf(t.kind) && (best < 0 || c.dist > g.creeps[best].dist)) best = i;
    });
    if (best < 0) { t.cooldown = 0; continue; }
    // A splash tower deals less to each creep but hits several.
    const base = (tiersOf(t.kind)[t.tier].dps * info.cooldown) / info.share;
    // An elemental wears its own element as armour.
    // A splash tower's damage is shared out for groups; on an elemental it lands in full.
    const hit = (c: Creep, part: number) => { c.hp -= base * part * (c.boss ? info.share : 1) * multiplier(t.kind, c.boss ?? armor); };
    if (info.splash) {
      const [full, half] = info.splash;
      g.creeps.forEach((c, i) => {
        const away = Math.hypot(at[i].x - at[best].x, at[i].y - at[best].y) * UNITS_PER_CELL;
        if (away <= full) hit(c, 1);
        else if (away <= half) hit(c, 0.5);
      });
    } else hit(g.creeps[best], 1);
    g.shots.push({ x1: tx, y1: ty, x2: at[best].x, y2: at[best].y, kind: t.kind, ttl: 0.08 });
    t.cooldown += info.cooldown;
  }

  const alive: Creep[] = [];
  for (const c of g.creeps) {
    if (c.hp <= 0) {
      if (c.boss) g.levels[c.boss]++;
      else g.gold += bounty(g.wave);
    } else if (c.dist <= PATH_LENGTH) alive.push(c);
    else if (c.boss) {
      g.lives -= RULES.bossLeakLives;
      c.dist = 0;
      alive.push(c);
    } else {
      g.lives--;
      if (g.leak === 'loop') { c.dist = 0; alive.push(c); } // costs a life every lap
    }
  }
  g.creeps = alive;
  if (g.lives <= 0) { g.lives = 0; g.phase = 'lost'; return; }
  if (fighting && g.toSpawn === 0 && !g.creeps.some((c) => !c.boss)) endWave(g);
}

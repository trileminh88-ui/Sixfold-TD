import { BALANCE_VERSION, RULES } from '../src/data.ts';

// Rules of one race room, with no network in it: the Durable Object feeds it messages and a clock.
export const MAX_PLAYERS = 8;
export const REJOIN_MS = 120_000;
export const FIRST_WAVE_MS = 30_000;
export const BREAK_MS = RULES.breakMs; // after every 5th wave
/** Countdown started by the first player to clear a wave. */
export const COUNTDOWN_MS = { easy: 20_000, normal: 15_000, hard: 10_000 } as const;

export type Difficulty = keyof typeof COUNTDOWN_MS;
export interface Settings {
  difficulty: Difficulty; leak: 'remove' | 'loop'; length: 'quick' | 'full';
  maxPlayers: 2 | 4 | 6 | 8;
  /** Each player rolls their own elements, or everyone gets the same roll. */
  elements: 'own' | 'same';
  order: 'random' | 'fixed';
  /** Towers taken out of the match, drawn from `banSeed`, which the server picks with the room. */
  ban?: 'off' | 'double' | 'all';
  banSeed?: number;
  /** Listed in the lobby; otherwise only the code gets you in. */
  public: boolean;
}
export const WAVES = { quick: 20, full: 60 } as const;

export interface Player {
  id: number; token: string; name: string; ready: boolean;
  offlineAt: number | null;
  wave: number; cleared: number; lives: number; gold: number;
  towers: [string, number, number][];
  out: boolean; outAt: number;
  /** Knocked out for staying away, not by the creeps. */
  left?: boolean;
  /** Board clock at the last report, and when it came: what a reloaded page rebuilds from. */
  ticks?: number; seenAt?: number;
}
export interface Room {
  code: string; phase: 'lobby' | 'race' | 'done';
  settings: Settings; players: Player[]; host: number; nextId: number;
  seed: number;
  /** Seats the host has removed; their tokens stay out of this room. */
  banned?: string[];
  /** The wave scheduled or running, and when it starts. */
  wave: number; waveAt: number;
  /** When each wave was or will be started, first wave first. */
  starts?: number[];
  /** Balance version the match started on, and whether it has been written to the match log. */
  version?: string; recorded?: boolean;
}

export const newRoom = (code: string): Room => ({
  code, phase: 'lobby', settings: { difficulty: 'normal', leak: 'remove', length: 'quick', maxPlayers: 8, elements: 'own', order: 'random', public: false, ban: 'off' }, players: [], host: 0, nextId: 1, seed: 0, wave: 0, waveAt: 0,
});

export const cleanName = (raw: unknown) => String(raw ?? '').replace(/[\u0000-\u001f<>&"']/g, '').trim().slice(0, 16);

export type Refusal = 'full' | 'started' | 'name' | 'kicked';

/** A returning token takes its seat back; anyone else may only join a lobby. */
export function join(r: Room, name: unknown, token: unknown, newToken: string, now: number): Player | Refusal {
  sweep(r, now);
  if (r.banned?.includes(String(token))) return 'kicked';
  const old = r.players.find((p) => p.token === token);
  if (old) { old.offlineAt = null; return old; }
  if (r.phase !== 'lobby') return 'started';
  if (r.players.length >= (r.settings.maxPlayers ?? MAX_PLAYERS)) return 'full';
  const n = cleanName(name);
  if (!n || r.players.some((p) => p.name.toLowerCase() === n.toLowerCase())) return 'name';
  const p: Player = { id: r.nextId++, token: newToken, name: n, ready: false, offlineAt: null, wave: 1, cleared: 0, lives: 20, gold: 0, towers: [], out: false, outAt: 0 };
  r.players.push(p);
  if (r.players.length === 1) r.host = p.id;
  return p;
}

function passHost(r: Room) {
  if (r.players.some((p) => p.id === r.host && p.offlineAt === null)) return;
  r.host = (r.players.find((p) => p.offlineAt === null) ?? r.players[0])?.id ?? 0;
}

export function leave(r: Room, id: number, now: number) {
  const p = r.players.find((x) => x.id === id);
  if (p) p.offlineAt = now;
  passHost(r);
}

/** Drops seats nobody came back to: removed in the lobby, knocked out in a race. */
export function sweep(r: Room, now: number) {
  const gone = r.players.filter((p) => p.offlineAt !== null && now - p.offlineAt >= REJOIN_MS);
  if (!gone.length) return;
  if (r.phase === 'lobby') r.players = r.players.filter((p) => !gone.includes(p));
  else if (r.phase === 'race') for (const p of gone) if (!p.out) { p.out = true; p.outAt = now; p.left = true; }
  passHost(r);
  finish(r);
}

export function configure(r: Room, id: number, s: Partial<Settings>): boolean {
  if (r.phase !== 'lobby' || id !== r.host) return false;
  const rules = () => [r.settings.difficulty, r.settings.leak, r.settings.length, r.settings.elements, r.settings.order].join();
  const before = rules();
  if (s.difficulty && s.difficulty in COUNTDOWN_MS) r.settings.difficulty = s.difficulty;
  if (s.leak === 'remove' || s.leak === 'loop') r.settings.leak = s.leak;
  if (s.length && s.length in WAVES) r.settings.length = s.length;
  if ([2, 4, 6, 8].includes(s.maxPlayers!) && s.maxPlayers! >= r.players.length) r.settings.maxPlayers = s.maxPlayers!;
  if (s.elements === 'own' || s.elements === 'same') r.settings.elements = s.elements;
  if (s.order === 'random' || s.order === 'fixed') r.settings.order = s.order;
  if (typeof s.public === 'boolean') r.settings.public = s.public;
  if ((s.ban === 'off' || s.ban === 'double' || s.ban === 'all') && s.ban !== r.settings.ban) {
    r.settings.ban = s.ban;
    for (const p of r.players) p.ready = false; // the towers on offer changed: everyone agrees again
  }
  if (rules() !== before) for (const p of r.players) p.ready = false; // a different match: agree again
  return true;
}

/** The host may remove anyone else while the room is still waiting. */
export function kick(r: Room, id: number, target: number): boolean {
  const p = r.players.find((x) => x.id === target);
  if (!p || r.phase !== 'lobby' || id !== r.host || target === id) return false;
  (r.banned ??= []).push(p.token);
  r.players = r.players.filter((x) => x !== p);
  return true;
}

export function ready(r: Room, id: number, on: boolean) {
  const p = r.players.find((x) => x.id === id);
  if (p && r.phase === 'lobby') p.ready = on;
}

/** The host starts once everyone else who is connected is ready. */
export function start(r: Room, id: number, seed: number, now: number): boolean {
  const here = r.players.filter((p) => p.offlineAt === null);
  if (r.phase !== 'lobby' || id !== r.host || here.length < 2 || here.some((p) => p.id !== r.host && !p.ready)) return false;
  r.players = here;
  r.phase = 'race';
  r.seed = seed;
  r.version = BALANCE_VERSION;
  r.wave = 1;
  r.waveAt = now + FIRST_WAVE_MS;
  r.starts = [r.waveAt];
  return true;
}

const int = (v: unknown, lo: number, hi: number) => Math.max(lo, Math.min(hi, Math.floor(Number(v) || 0)));

/** A player's report of their own board. Lives only go down, save for the few that skills give back. */
export function report(r: Room, id: number, m: Record<string, unknown>, now: number) {
  const p = r.players.find((x) => x.id === id);
  if (!p || r.phase !== 'race' || p.out) return;
  p.wave = int(m.wave, p.wave, r.wave + 1);
  p.lives = int(m.lives, 0, p.lives + 2);
  p.gold = int(m.gold, 0, 1_000_000);
  p.ticks = int(m.ticks, 0, 10_000_000);
  p.seenAt = now;
  if (Array.isArray(m.towers)) p.towers = m.towers.slice(0, 200).map((t) => [String(t?.[0]).slice(0, 12), int(t?.[1], 0, 63), int(t?.[2], 0, 63)]);
  if (p.lives === 0) { p.out = true; p.outAt = now; finish(r); }
}

/** The first clear of the running wave starts the countdown to the next one. */
export function cleared(r: Room, id: number, wave: number, now: number) {
  const p = r.players.find((x) => x.id === id);
  if (!p || r.phase !== 'race' || p.out || wave !== p.cleared + 1 || wave > r.wave || now < r.waveAt && wave === r.wave) return;
  p.cleared = wave;
  if (wave === r.wave && wave < WAVES[r.settings.length]) {
    r.wave++;
    r.waveAt = now + (wave % 5 === 0 ? BREAK_MS : COUNTDOWN_MS[r.settings.difficulty]);
    (r.starts ??= [])[r.wave - 1] = r.waveAt;
  }
  finish(r);
}

function finish(r: Room) {
  if (r.phase !== 'race') return;
  const last = WAVES[r.settings.length];
  if (r.players.every((p) => p.out || p.cleared >= last)) r.phase = 'done';
}

/** Survivors first by lives then gold; the fallen by how far they got. */
export const ranking = (r: Room) => [...r.players].sort((a, b) =>
  Number(a.out) - Number(b.out) || (a.out ? b.cleared - a.cleared || b.outAt - a.outAt : b.lives - a.lives || b.gold - a.gold)).map((p) => p.id);

/** What a reloaded page needs to carry its board on. Times are relative to its last report. */
export function resume(r: Room, id: number, log: Entry[], now: number) {
  const p = r.players.find((x) => x.id === id)!;
  const seen = p.seenAt ?? r.starts?.[0] ?? now;
  return {
    t: 'resume' as const, seed: r.seed, settings: r.settings, log,
    ticks: Math.max(p.ticks ?? 0, log.at(-1)?.tick ?? 0), away: Math.max(0, now - seen),
    starts: (r.starts ?? []).map((s) => s - seen), cleared: p.cleared, out: p.out,
  };
}

/** What the other devices need to check each board once the race is over. */
export const claims = (r: Room) => r.players.filter((p) => p.ticks !== undefined)
  .map((p) => ({ id: p.id, ticks: p.ticks!, lives: p.lives, gold: p.gold, cleared: p.cleared }));

/** What everyone may see: no tokens. */
export const view = (r: Room, now: number) => ({
  t: 'room' as const, code: r.code, phase: r.phase, host: r.host, settings: r.settings, wave: r.wave, waveIn: Math.max(0, r.waveAt - now),
  players: r.players.map(({ token: _, offlineAt, outAt: __, ticks: ___, seenAt: ____, ...p }) => ({ ...p, online: offlineAt === null })),
  ranking: r.phase === 'done' ? ranking(r) : undefined,
});

/** The room's line in the lobby list, or null when it should not be shown. */
export function listing(r: Room) {
  const here = r.players.filter((p) => p.offlineAt === null);
  if (!r.settings.public || r.phase === 'done' || !here.length) return null;
  return {
    code: r.code, host: r.players.find((p) => p.id === r.host)?.name ?? here[0].name,
    difficulty: r.settings.difficulty, elements: r.settings.elements, length: r.settings.length,
    count: r.players.length, max: r.settings.maxPlayers, live: r.phase === 'race',
    wave: r.wave, alive: r.players.filter((p) => !p.out).length,
  };
}
export type Listing = NonNullable<ReturnType<typeof listing>>;

/** One finished or abandoned match, as kept for balancing: enough to play every board again. No names, no seat tokens. */
export function matchRecord(r: Room, logs: Map<number, Entry[]>, now: number) {
  const order = ranking(r);
  return {
    match: {
      id: `${r.code}-${r.starts?.[0] ?? now}`, at: now, version: r.version ?? BALANCE_VERSION,
      status: r.phase === 'done' ? 'done' : 'abandoned', seed: r.seed, settings: JSON.stringify(r.settings),
      wave: r.wave, players: r.players.length, starts: JSON.stringify((r.starts ?? []).map((s) => s - r.starts![0])),
    },
    players: r.players.map((p) => ({
      seat: p.id, rank: order.indexOf(p.id) + 1, cleared: p.cleared, lives: p.lives, gold: p.gold, ticks: p.ticks ?? 0,
      out: Number(p.out), left: Number(!!p.left || p.offlineAt !== null && !p.out && r.phase !== 'done'),
      towers: JSON.stringify(p.towers), log: JSON.stringify(logs.get(p.id) ?? []),
    })),
  };
}
export type MatchRecord = ReturnType<typeof matchRecord>;

export interface Entry { tick: number; cmd: Record<string, string | number> }
export const LOG_LIMIT = 6000;

/** Adds the new part of a player's command log. `from` past the end means something was missed. */
export function appendLog(log: Entry[], from: unknown, entries: unknown): Entry[] | null {
  const at = int(from, 0, LOG_LIMIT);
  if (at > log.length || !Array.isArray(entries)) return null;
  const added: Entry[] = [];
  for (const e of entries.slice(log.length - at, log.length - at + LOG_LIMIT - log.length)) {
    const cmd: Entry['cmd'] = {};
    for (const k of ['t', 'x', 'y', 'id', 'uid', 'choice', 'element']) {
      const v = e?.cmd?.[k];
      if (typeof v === 'number' || typeof v === 'string') cmd[k] = typeof v === 'string' ? v.slice(0, 12) : v;
    }
    added.push({ tick: int(e?.tick, 0, 10_000_000), cmd });
  }
  log.push(...added);
  return added;
}

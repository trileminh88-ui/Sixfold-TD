// The match log in D1. The tables are made on first use, so a new database needs no setup step.
import type { MatchRecord } from './room.ts';

/* eslint-disable @typescript-eslint/no-explicit-any */
export const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS matches (id TEXT PRIMARY KEY, at INTEGER, version TEXT, status TEXT, seed INTEGER, settings TEXT, wave INTEGER, players INTEGER, starts TEXT)`,
  `CREATE TABLE IF NOT EXISTS match_players (match_id TEXT, seat INTEGER, rank INTEGER, cleared INTEGER, lives INTEGER, gold INTEGER, ticks INTEGER, out INTEGER, "left" INTEGER, towers TEXT, log TEXT, PRIMARY KEY (match_id, seat))`,
];

const insert = (db: any, table: string, row: Record<string, unknown>) => {
  const keys = Object.keys(row);
  return db.prepare(`INSERT OR REPLACE INTO ${table} (${keys.map((k) => `"${k}"`).join(', ')}) VALUES (${keys.map(() => '?').join(', ')})`).bind(...Object.values(row));
};

export async function saveMatch(db: any, { match, players }: MatchRecord) {
  await db.batch(SCHEMA.map((sql) => db.prepare(sql)));
  await db.batch([insert(db, 'matches', match), ...players.map((p) => insert(db, 'match_players', { match_id: match.id, ...p }))]);
}

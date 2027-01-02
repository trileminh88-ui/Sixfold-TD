// One Durable Object per room. The static game is served by Workers assets; only /api/* reaches this code.
import * as R from './room.ts';
import { saveMatch } from './matches.ts';

/* eslint-disable @typescript-eslint/no-explicit-any */
declare const WebSocketPair: any;

const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json' } });
const random32 = () => crypto.getRandomValues(new Uint32Array(1))[0];
const CODE = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';
const newCode = () => Array.from(crypto.getRandomValues(new Uint8Array(5)), (b) => CODE[b % CODE.length]).join('');

export default {
  async fetch(req: Request, env: any): Promise<Response> {
    const url = new URL(req.url);
    const stub = (code: string) => env.ROOMS.get(env.ROOMS.idFromName(code));
    const lobby = () => env.LOBBY.get(env.LOBBY.idFromName('lobby'));
    if (url.pathname === '/api/rooms' && req.method === 'GET') return lobby().fetch('https://lobby/list');
    if (url.pathname === '/api/rooms' && req.method === 'POST') {
      const settings = (await req.text()).slice(0, 1000);
      for (let i = 0; i < 5; i++) {
        const code = newCode();
        if ((await stub(code).fetch(`https://room/create?code=${code}`, { method: 'POST', body: settings })).ok) return json({ code });
      }
      return json({ error: 'busy' }, 503);
    }
    const m = /^\/api\/rooms\/([A-Z0-9]{5})\/ws$/.exec(url.pathname);
    if (m) return req.headers.get('upgrade') === 'websocket' ? stub(m[1]).fetch(req) : json({ error: 'websocket only' }, 426);
    return json({ error: 'not found' }, 404);
  },
};

/** One object for the whole game: the public rooms, as each room last described itself. */
export class Lobby {
  ctx: any;
  constructor(ctx: any) { this.ctx = ctx; }

  async fetch(req: Request): Promise<Response> {
    const path = new URL(req.url).pathname;
    if (path === '/put') {
      const room = await req.json() as R.Listing;
      await this.ctx.storage.put(room.code, { ...room, at: Date.now() });
    } else if (path === '/drop') await this.ctx.storage.delete(await req.text());
    else {
      const rooms: (R.Listing & { at: number })[] = [], stale: string[] = [];
      for (const [code, room] of await this.ctx.storage.list({ limit: 200 }) as Map<string, R.Listing & { at: number }>) {
        // a live room reports every two minutes at least; anything older was abandoned
        if (Date.now() - room.at > 5 * 60_000) stale.push(code); else rooms.push(room);
      }
      if (stale.length) await this.ctx.storage.delete(stale.slice(0, 128));
      return json({ rooms: rooms.sort((a, b) => b.at - a.at).map(({ at: _, ...room }) => room) });
    }
    return json({ ok: true });
  }
}

export class RaceRoom {
  ctx: any;
  env: any;
  listed = ''; // what the lobby was last told, and when
  listedAt = 0;
  ticks = new Map<number, number>();
  constructor(ctx: any, env: any) { this.ctx = ctx; this.env = env; }

  async publish(room: R.Room, now: number) {
    if (!room.settings.public) return;
    const line = R.listing(room), text = line ? JSON.stringify(line) : room.code;
    if (text === this.listed && now - this.listedAt < 60_000) return;
    this.listed = text;
    this.listedAt = now;
    const lobby = this.env.LOBBY.get(this.env.LOBBY.idFromName('lobby'));
    await lobby.fetch(`https://lobby/${line ? 'put' : 'drop'}`, { method: 'POST', body: text });
  }

  /** Writes the match to the log once. A failure never stops the game; the next call tries again. */
  async record(room: R.Room, now: number) {
    if (room.recorded || !this.env.MATCHES) return;
    try {
      const logs = new Map<number, R.Entry[]>();
      for (const p of room.players) logs.set(p.id, (await this.ctx.storage.get(`log:${p.id}`)) ?? []);
      await saveMatch(this.env.MATCHES, R.matchRecord(room, logs, now));
      room.recorded = true;
      await this.ctx.storage.put('room', room);
    } catch (e) { console.error('match not recorded', e); }
  }

  load = async (): Promise<R.Room | undefined> => this.ctx.storage.get('room');

  async fetch(req: Request): Promise<Response> {
    const url = new URL(req.url);
    if (url.pathname === '/create') {
      if (await this.load()) return json({ error: 'taken' }, 409);
      const room = R.newRoom(url.searchParams.get('code')!);
      room.settings.banSeed = random32() >>> 0;
      try { R.configure(room, room.host, await req.json() as Partial<R.Settings>); } catch { /* defaults */ }
      await this.ctx.storage.put('room', room);
      await this.ctx.storage.setAlarm(Date.now() + 10 * 60_000);
      return json({ ok: true });
    }
    const pair = new WebSocketPair();
    this.ctx.acceptWebSocket(pair[1]);
    return new Response(null, { status: 101, webSocket: pair[0] } as any);
  }

  async save(room: R.Room) {
    const now = Date.now();
    await this.ctx.storage.put('room', room);
    const text = JSON.stringify(R.view(room, now));
    for (const ws of this.ctx.getWebSockets()) if (ws.deserializeAttachment()) ws.send(text);
    await this.publish(room, now);
    if (room.phase === 'done') await this.record(room, now);
    // wake again to drop absent players, or to delete an abandoned room
    await this.ctx.storage.setAlarm(now + (this.ctx.getWebSockets().length ? R.REJOIN_MS : 10 * 60_000));
  }

  async webSocketMessage(ws: any, raw: string | ArrayBuffer) {
    if (typeof raw !== 'string' || raw.length > 16_000) return;
    let m: any;
    try { m = JSON.parse(raw); } catch { return; }
    const room = await this.load(), now = Date.now();
    if (!room) { ws.send(JSON.stringify({ t: 'refused', why: 'missing' })); return ws.close(1000); }
    const me: number | undefined = ws.deserializeAttachment()?.id;
    if (m.t === 'watch') {
      // only a listed room with a match running can be watched
      if (!room.settings.public || room.phase === 'lobby') return ws.send(JSON.stringify({ t: 'refused', why: 'missing' }));
      ws.serializeAttachment({ watch: true });
      await this.sendBoards(ws, room);
      return ws.send(JSON.stringify(R.view(room, now)));
    }
    if (m.t === 'audit') {
      // anyone in a finished room may replay its boards and compare
      if (room.phase !== 'done' || !ws.deserializeAttachment()) return;
      const boards = [];
      for (const c of R.claims(room)) boards.push({ ...c, log: (await this.ctx.storage.get(`log:${c.id}`)) ?? [] });
      return ws.send(JSON.stringify({ t: 'audit', seed: room.seed, settings: room.settings, boards }));
    }
    if (m.t === 'join') {
      const p = R.join(room, m.name, m.token, crypto.randomUUID(), now);
      if (typeof p === 'string') return ws.send(JSON.stringify({ t: 'refused', why: p }));
      ws.serializeAttachment({ id: p.id });
      ws.send(JSON.stringify({ t: 'welcome', you: p.id, token: p.token, seed: room.phase === 'lobby' ? undefined : room.seed }));
      // a page that was reloaded rebuilds its board from its own commands; one that only lost the link ignores this
      if (room.phase !== 'lobby') ws.send(JSON.stringify(R.resume(room, p.id, (await this.ctx.storage.get(`log:${p.id}`)) ?? [], now)));
    } else if (me === undefined) return;
    else if (m.t === 'look') {
      ws.serializeAttachment({ id: me, watch: !!m.on });
      if (m.on && room.phase !== 'lobby') await this.sendBoards(ws, room);
      return;
    } else if (m.t === 'log') return this.log(ws, room, me, m);
    else if (m.t === 'kick') {
      if (!R.kick(room, me, Number(m.id))) return;
      for (const s of this.ctx.getWebSockets()) if (s.deserializeAttachment()?.id === Number(m.id)) {
        s.send(JSON.stringify({ t: 'refused', why: 'kicked' }));
        s.serializeAttachment(null);
        s.close(1000);
      }
    }
    else if (m.t === 'ban') { if (!R.configure(room, me, { ban: m.mode })) return; }
    else if (m.t === 'settings') { if (!R.configure(room, me, (m.settings ?? {}) as Partial<R.Settings>)) return; }
    else if (m.t === 'ready') R.ready(room, me, !!m.on);
    else if (m.t === 'start') {
      if (R.start(room, me, random32() | 0, now)) for (const s of this.ctx.getWebSockets()) if (s.deserializeAttachment()?.id !== undefined) s.send(JSON.stringify({ t: 'begin', seed: room.seed, settings: room.settings }));
    } else if (m.t === 'report') R.report(room, me, m, now);
    else if (m.t === 'cleared') R.cleared(room, me, Number(m.wave), now);
    else return;
    await this.save(room);
  }

  /** Each player's command log, from which a watcher's device rebuilds the board. */
  async log(ws: any, room: R.Room, id: number, m: any) {
    if (room.phase !== 'race') return;
    const key = `log:${id}`, log: R.Entry[] = (await this.ctx.storage.get(key)) ?? [];
    const from = log.length, added = R.appendLog(log, m.from, m.entries);
    if (!added) return ws.send(JSON.stringify({ t: 'logfrom', n: from }));
    if (added.length) await this.ctx.storage.put(key, log);
    // the clock is only kept in memory: the next message renews it after a sleep
    const ticks = Math.max(0, Math.floor(Number(m.ticks) || 0));
    this.ticks.set(id, ticks);
    const text = JSON.stringify({ t: 'log', id, from, entries: added, ticks });
    for (const s of this.ctx.getWebSockets()) if (s.deserializeAttachment()?.watch) s.send(text);
  }

  async sendBoards(ws: any, room: R.Room) {
    ws.send(JSON.stringify({ t: 'seed', seed: room.seed, settings: room.settings }));
    for (const p of room.players) {
      const log: R.Entry[] = (await this.ctx.storage.get(`log:${p.id}`)) ?? [];
      ws.send(JSON.stringify({ t: 'log', id: p.id, from: 0, entries: log, ticks: this.ticks.get(p.id) ?? log.at(-1)?.tick ?? 0 }));
    }
  }

  async webSocketClose(ws: any) { await this.drop(ws); }
  async webSocketError(ws: any) { await this.drop(ws); }

  async drop(ws: any) {
    const room = await this.load(), id = ws.deserializeAttachment()?.id;
    ws.serializeAttachment(null);
    if (!room || id === undefined) return;
    // a newer connection may already hold the same seat
    if (this.ctx.getWebSockets().some((s: any) => s !== ws && s.deserializeAttachment()?.id === id)) return;
    R.leave(room, id, Date.now());
    await this.save(room);
  }

  async alarm() {
    const room = await this.load();
    if (!room) return;
    if (!this.ctx.getWebSockets().length) {
      // everyone has gone: a match left half way is kept too
      if (room.phase !== 'lobby') await this.record(room, Date.now());
      await this.publish({ ...room, players: [] }, Date.now());
      return this.ctx.storage.deleteAll();
    }
    R.sweep(room, Date.now());
    await this.save(room);
  }
}

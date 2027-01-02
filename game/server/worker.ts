// One Durable Object per room. The static game is served by Workers assets; only /api/* reaches this code.
import * as R from './room.ts';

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
    if (url.pathname === '/api/rooms' && req.method === 'POST') {
      for (let i = 0; i < 5; i++) {
        const code = newCode();
        if ((await stub(code).fetch(`https://room/create?code=${code}`)).ok) return json({ code });
      }
      return json({ error: 'busy' }, 503);
    }
    const m = /^\/api\/rooms\/([A-Z0-9]{5})\/ws$/.exec(url.pathname);
    if (m) return req.headers.get('upgrade') === 'websocket' ? stub(m[1]).fetch(req) : json({ error: 'websocket only' }, 426);
    return json({ error: 'not found' }, 404);
  },
};

export class RaceRoom {
  ctx: any;
  constructor(ctx: any) { this.ctx = ctx; }

  load = async (): Promise<R.Room | undefined> => this.ctx.storage.get('room');

  async fetch(req: Request): Promise<Response> {
    const url = new URL(req.url);
    if (url.pathname === '/create') {
      if (await this.load()) return json({ error: 'taken' }, 409);
      await this.ctx.storage.put('room', R.newRoom(url.searchParams.get('code')!));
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
    if (m.t === 'join') {
      const p = R.join(room, m.name, m.token, crypto.randomUUID(), now);
      if (typeof p === 'string') return ws.send(JSON.stringify({ t: 'refused', why: p }));
      ws.serializeAttachment({ id: p.id });
      ws.send(JSON.stringify({ t: 'welcome', you: p.id, token: p.token, seed: room.phase === 'lobby' ? undefined : room.seed }));
    } else if (me === undefined) return;
    else if (m.t === 'settings') R.configure(room, me, m);
    else if (m.t === 'kick') {
      if (!R.kick(room, me, Number(m.id))) return;
      for (const s of this.ctx.getWebSockets()) if (s.deserializeAttachment()?.id === Number(m.id)) {
        s.send(JSON.stringify({ t: 'refused', why: 'kicked' }));
        s.serializeAttachment(null);
        s.close(1000);
      }
    }
    else if (m.t === 'ready') R.ready(room, me, !!m.on);
    else if (m.t === 'start') {
      if (R.start(room, me, random32() | 0, now)) for (const s of this.ctx.getWebSockets()) s.send(JSON.stringify({ t: 'begin', seed: room.seed, settings: room.settings }));
    } else if (m.t === 'report') R.report(room, me, m, now);
    else if (m.t === 'cleared') R.cleared(room, me, Number(m.wave), now);
    else return;
    await this.save(room);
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
    if (!this.ctx.getWebSockets().length) return this.ctx.storage.deleteAll();
    R.sweep(room, Date.now());
    await this.save(room);
  }
}

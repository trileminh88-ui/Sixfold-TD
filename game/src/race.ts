// Multiplayer client: talks to the room server, draws the lobby, and keeps this player's board on the room's clock.
// The screens here are a working first pass; the design-system styling comes after.
import * as E from './engine.ts';
import type { Room, Settings } from '../server/room.ts';
import type { view } from '../server/room.ts';

type View = ReturnType<typeof view>;
type T = (vi: string, en: string) => string;

const store = (k: string, v?: string) => { try { if (v !== undefined) localStorage.setItem(k, v); return localStorage.getItem(k) ?? ''; } catch { return ''; } };

export const race = {
  open: false, // the multiplayer screens are showing
  room: null as View | null,
  you: 0,
  name: store('sixfold-name'),
  code: '',
  error: '' as '' | 'net' | 'full' | 'started' | 'name' | 'missing' | 'kicked',
  asked: 0, // the seat the host tapped once to remove
  busy: false,
};
let ws: WebSocket | null = null;
let game: E.Game | null = null;
let onBegin: (g: E.Game) => void = () => {};
let deadline = 0; // when the scheduled wave is due, on this device's clock
let sent = 0; // waves already reported as cleared
let reportedAt = 0;

const send = (m: object) => { if (ws?.readyState === 1) ws.send(JSON.stringify(m)); };
const tokenKey = (code: string) => `sixfold-seat-${code}`;
const seat = (code: string, v?: string) => { try { if (v !== undefined) sessionStorage.setItem(tokenKey(code), v); return sessionStorage.getItem(tokenKey(code)); } catch { return null; } };

export const begin = (fn: (g: E.Game) => void) => { onBegin = fn; };
export const inRace = () => !!race.room && race.room.phase !== 'lobby';

export function quit() {
  const old = ws;
  ws = null;
  old?.close();
  game = null;
  Object.assign(race, { room: null, you: 0, error: '', busy: false, asked: 0 });
}

function connect(code: string) {
  const url = `${location.protocol === 'https:' ? 'wss' : 'ws'}://${location.host}/api/rooms/${code}/ws`;
  let sock: WebSocket;
  try { sock = new WebSocket(url); } catch { race.error = 'net'; race.busy = false; return; }
  ws = sock;
  sock.onopen = () => send({ t: 'join', name: race.name, token: seat(code) });
  sock.onmessage = (e) => { if (ws === sock) receive(code, JSON.parse(String(e.data))); };
  sock.onclose = () => {
    if (ws !== sock) return;
    // a dropped link keeps its seat for two minutes: keep trying while the board runs on
    if (race.room) setTimeout(() => { if (ws === sock) connect(code); }, 2000);
    else { ws = null; race.busy = false; race.error ||= 'net'; }
  };
}

/* eslint-disable @typescript-eslint/no-explicit-any */
function receive(code: string, m: any) {
  if (m.t === 'welcome') { race.you = m.you; race.busy = false; race.error = ''; seat(code, m.token); }
  else if (m.t === 'refused') { race.error = m.why; race.busy = false; race.room = null; const old = ws; ws = null; old?.close(); }
  else if (m.t === 'begin') {
    const s = m.settings as Settings;
    game = E.createGame({ ...s, seed: m.seed, randomElements: true, randomWaves: true, race: true, player: race.you });
    sent = 0;
    onBegin(game);
  } else if (m.t === 'room') {
    race.room = m as View;
    deadline = performance.now() + m.waveIn;
  }
}

export async function create() {
  if (!race.name.trim()) { race.error = 'name'; return; }
  race.busy = true;
  race.error = '';
  try {
    const res = await fetch('/api/rooms', { method: 'POST' });
    const { code } = (await res.json()) as { code: string };
    if (!code) throw new Error('no code');
    race.code = code;
    connect(code);
  } catch { race.busy = false; race.error = 'net'; }
}

export function enter() {
  if (!race.name.trim()) { race.error = 'name'; return; }
  const code = race.code.trim().toUpperCase();
  if (!/^[A-Z0-9]{5}$/.test(code)) { race.error = 'missing'; return; }
  race.busy = true;
  race.error = '';
  connect(code);
}

export function setName(v: string) { race.name = v.slice(0, 16); store('sixfold-name', race.name); }
export const ready = (on: boolean) => send({ t: 'ready', on });
export const configure = (s: Partial<Room['settings']>) => send({ t: 'settings', ...s });
export const start = () => send({ t: 'start' });
/** Two taps on the same seat remove it. */
export function kick(id: number) {
  if (race.asked !== id) { race.asked = id; return; }
  race.asked = 0;
  send({ t: 'kick', id });
}

/** Waves called so far on this board. */
const called = (g: E.Game) => (g.phase === 'wave' ? g.wave : g.wave - 1);

/** Call every frame: starts the waves the room has scheduled and reports the board. */
export function tick(g: E.Game | null, now: number) {
  const room = race.room;
  if (!g || g !== game || !room || room.phase !== 'race' || g.phase === 'lost') {
    if (g && g === game && g.phase === 'lost' && reportedAt) { report(g); reportedAt = 0; }
    return;
  }
  const due = now >= deadline ? room.wave : room.wave - 1;
  while (called(g) < due && g.phase !== 'won' && E.apply(g, { t: 'start' })) { /* catch up */ }
  const cleared = E.clearedWaves(g);
  while (sent < cleared) send({ t: 'cleared', wave: ++sent });
  if (now - reportedAt > 1000) { report(g); reportedAt = now; }
}

const report = (g: E.Game) => send({ t: 'report', wave: g.wave, lives: g.lives, gold: g.gold, towers: g.towers.filter((t) => !t.ghost).map((t) => [t.id, t.x, t.y]) });

/** Seconds until the next wave, or 0 when none is counting down. */
export const countdown = (g: E.Game) => (race.room && called(g) < race.room.wave ? Math.max(0, Math.ceil((deadline - performance.now()) / 1000)) : 0);

const trash = (label: string) => `<svg viewBox="0 0 24 24" width="18" height="18" role="img" aria-label="${label}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5"/></svg>`;

const esc = (s: string) => s.replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const standing = (room: View) => [...room.players].sort((a, b) => Number(a.out) - Number(b.out) || b.lives - a.lives || b.gold - a.gold);

/** Small cards for the other players, and this player's place. */
export function rivalsHtml(t: T) {
  const room = race.room;
  if (!room) return '';
  const order = standing(room);
  const mine = order.findIndex((p) => p.id === race.you) + 1;
  return `<div class="rivals"><span class="place">${t('Hạng', 'Rank')} <b>${mine}/${order.length}</b></span>${order.filter((p) => p.id !== race.you).map((p) =>
    `<span class="rival${p.out ? ' out' : ''}"><b>${esc(p.name)}</b><small>${p.out ? t('thua', 'out') : `♥ ${p.lives} · ${t('đợt', 'w')} ${p.wave}`}${p.online ? '' : ` · ${t('mất mạng', 'offline')}`}</small></span>`).join('')}</div>`;
}

export function resultHtml(t: T) {
  const room = race.room!;
  const ids = room.ranking ?? standing(room).map((p) => p.id);
  const rows = ids.map((id, i) => {
    const p = room.players.find((x) => x.id === id)!;
    return `<li class="${id === race.you ? 'me-row' : ''}"><span>${i + 1}. ${esc(p.name)}</span><span>${p.out ? `${t('qua', 'cleared')} ${p.cleared} ${t('đợt', 'waves')}` : `♥ ${p.lives} · ${p.gold} ${t('vàng', 'gold')}`}</span></li>`;
  }).join('');
  return `<h2>${room.phase === 'done' ? t('Kết quả', 'Results') : t('Đang chờ người khác', 'Waiting for the others')}</h2><ol class="board">${rows}</ol>`;
}

const ERRORS: Record<Exclude<typeof race.error, ''>, [string, string]> = {
  net: ['Không kết nối được máy chủ.', 'Cannot reach the server.'],
  full: ['Phòng đã đủ 8 người.', 'This room already has 8 players.'],
  started: ['Phòng này đã bắt đầu.', 'This race has already started.'],
  name: ['Nhập tên, và không trùng người trong phòng.', 'Enter a name nobody in the room is using.'],
  missing: ['Không có phòng với mã này.', 'There is no room with this code.'],
  kicked: ['Bạn đã bị xóa khỏi phòng.', 'You were removed from this room.'],
};

type Btn = (act: string, label: string, opt?: { on?: boolean; off?: boolean; cls?: string }) => string;

/** The entry screen, or the room's waiting screen. */
export function lobbyHtml(t: T, btn: Btn, levels: { lengths: [string, string][]; difficulties: [string, string][] }) {
  const err = race.error ? `<p class="err" role="alert">${t(...ERRORS[race.error])}</p>` : '';
  const room = race.room;
  if (!room) {
    return `<div class="page"><h1>${t('Chơi nhiều người', 'Multiplayer')}</h1><p>${t('Đua sống sót, tối đa 8 người.', 'Survival race for up to 8 players.')}</p>
      <label>${t('Tên của bạn', 'Your name')}<input data-field="name" maxlength="16" autocomplete="nickname"></label>
      <div class="row">${btn('mp:create', t('Tạo phòng', 'Create a room'), { cls: 'go wide', off: race.busy })}</div>
      <label>${t('Mã phòng', 'Room code')}<input data-field="code" maxlength="5" autocapitalize="characters" autocomplete="off"></label>
      <div class="row">${btn('mp:join', t('Vào phòng', 'Join'), { cls: 'wide', off: race.busy })}</div>${err}
      <div class="row">${btn('mp:back', t('Quay lại', 'Back'))}</div></div>`;
  }
  const host = room.host === race.you;
  const me = room.players.find((p) => p.id === race.you);
  const waiting = room.players.filter((p) => p.online && p.id !== room.host && !p.ready).length;
  const canStart = room.players.filter((p) => p.online).length >= 2 && !waiting;
  const s = room.settings;
  const pick = (act: string, list: [string, string][], cur: string) => `<div class="row">${list.map(([k, label]) => btn(`${act}:${k}`, label, { on: k === cur, off: !host })).join('')}</div>`;
  return `<div class="page"><h2>${t('Mã phòng', 'Room code')}</h2><p class="code">${room.code}</p><p>${t('Gửi mã này cho bạn bè.', 'Share this code with your friends.')}</p>
    <ul class="board">${room.players.map((p) => `<li class="${p.id === race.you ? 'me-row' : ''}"><span>${esc(p.name)}</span><span>${p.id === room.host ? t('chủ phòng', 'host') : p.ready ? t('sẵn sàng', 'ready') : t('chờ', 'waiting')}${host && p.id !== race.you ? ' ' + btn(`mpkick:${p.id}`, trash(t('Xóa khỏi phòng', 'Remove from room')) + (race.asked === p.id ? ' ?' : ''), { cls: race.asked === p.id ? 'kick danger' : 'kick' }) : ''}</span></li>`).join('')}</ul>
    ${pick('mplen', levels.lengths, s.length)}${pick('mpdiff', levels.difficulties, s.difficulty)}
    ${pick('mpleak', [['remove', t('Quái lọt: biến mất', 'Leaks vanish')], ['loop', t('Đi lại từ đầu', 'Walk again')]], s.leak)}
    <div class="row">${host ? btn('mp:start', canStart ? t('Bắt đầu', 'Start') : room.players.length < 2 ? t('Cần ít nhất 2 người', 'Needs 2 players') : t('Chờ mọi người sẵn sàng', 'Waiting for ready'), { cls: 'go wide', off: !canStart }) : btn('mp:ready', me?.ready ? t('Bỏ sẵn sàng', 'Not ready') : t('Sẵn sàng', 'Ready'), { cls: 'go wide' })}</div>
    <div class="row">${btn('mp:leave', t('Rời phòng', 'Leave room'))}</div></div>`;
}

// Multiplayer client: talks to the room server, draws the lobby, and keeps this player's board on the room's clock.
// The screens here are a working first pass; the design-system styling comes after.
import { mark, type Mark } from './marks';
import logoUrl from './icons/logo.png';
import * as E from './engine.ts';
import { RULES } from './data.ts';
import { banList, familyOf, isBig, type BanMode } from './bans.ts';
import { TOWERS } from './towers.ts';
import sceneUrl from './map/lobby.webp';
import type { Listing, Settings, view } from '../server/room.ts';

type View = ReturnType<typeof view>;
const mk = (m: Mark, t: T) => mark(m, t('vi', 'en') === 'vi');
type T = (vi: string, en: string) => string;

const store = (k: string, v?: string) => { try { if (v !== undefined) localStorage.setItem(k, v); return localStorage.getItem(k) ?? ''; } catch { return ''; } };

const invite = (() => { try { return (new URLSearchParams(location.search).get('room') ?? '').toUpperCase().slice(0, 5); } catch { return ''; } })();

export const race = {
  screen: 'entry' as 'entry' | 'solo' | 'lobby' | 'create',
  tab: 'waiting' as 'waiting' | 'live',
  level: 'all' as 'all' | Settings['difficulty'],
  openOnly: true,
  page: 0,
  list: [] as Listing[],
  draft: { maxPlayers: 8, difficulty: 'normal', length: 'quick', elements: 'own', order: 'random', leak: 'remove', public: false } as Settings,
  copied: false,
  sharing: false, // opened the room to send it to friends
  edit: null as Settings | null, // the host is changing the settings of the open room
  watcher: false, // in a room only to watch it
  watching: 0, // the seat whose board is on screen
  doubt: [] as number[], // seats whose result this device could not reproduce
  room: null as View | null,
  you: 0,
  name: store('sixfold-name'),
  code: invite,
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
let logSent = 0; // commands of our own board already sent
/** What is known of the other boards, and the copy being played back. */
const feeds = new Map<number, { log: E.Game['log']; ticks: number; next: number; bank: number; game: E.Game | null }>();
let match: { seed: number; settings: Settings } | null = null;
let audited = false; // the finished room's boards have been asked for
/** Big towers of the others already told, and the ones waiting to be shown. */
const told = new Set<string>();
let primed = false; // the first look at a running race is taken as already known
let news: { pid: number; name: string; id: string; got: number; shown?: number }[] = [];
const NEWS_MS = 4000;
let listedAt = 0; // when the lobby list was last asked for

/** The room this tab is playing in, so that a reload goes back to it. */
const stay = (code?: string) => { try { if (code !== undefined) sessionStorage.setItem('sixfold-room', code); return sessionStorage.getItem('sixfold-room') ?? ''; } catch { return ''; } };

const send = (m: object) => { if (ws?.readyState === 1) ws.send(JSON.stringify(m)); };
const tokenKey = (code: string) => `sixfold-seat-${code}`;
const seat = (code: string, v?: string) => { try { if (v !== undefined) sessionStorage.setItem(tokenKey(code), v); return sessionStorage.getItem(tokenKey(code)); } catch { return null; } };

export const begin = (fn: (g: E.Game) => void) => { onBegin = fn; };
export const inRace = () => !!race.room && race.room.phase !== 'lobby';

export function quit() {
  race.sharing = false;
  stay('');
  const old = ws;
  ws = null;
  old?.close();
  game = null;
  feeds.clear();
  match = null;
  audited = false;
  forget();
  Object.assign(race, { doubt: [], watcher: false, watching: 0, room: null, you: 0, error: '', busy: false, asked: 0, copied: false });
  listedAt = 0;
}

function connect(code: string) {
  race.edit = null;
  const url = `${location.protocol === 'https:' ? 'wss' : 'ws'}://${location.host}/api/rooms/${code}/ws`;
  let sock: WebSocket;
  try { sock = new WebSocket(url); } catch { race.error = 'net'; race.busy = false; return; }
  ws = sock;
  sock.onopen = () => {
    if (race.watcher) return send({ t: 'watch' });
    send({ t: 'join', name: race.name, token: seat(code) });
    if (race.watching) send({ t: 'look', on: true });
  };
  sock.onmessage = (e) => { if (ws === sock) receive(code, JSON.parse(String(e.data))); };
  sock.onclose = () => {
    if (ws !== sock) return;
    // a dropped link keeps its seat for two minutes: keep trying while the board runs on
    if (race.room) setTimeout(() => { if (ws === sock) connect(code); }, 2000);
    else { ws = null; race.busy = false; race.error ||= 'net'; }
  };
}

const config = (s: Settings, seed: number, player: number) => ({ difficulty: s.difficulty, leak: s.leak, length: s.length, seed, randomElements: true, randomWaves: s.order !== 'fixed', race: true, player: s.elements === 'same' ? undefined : player, banned: banList(s.ban, s.banSeed ?? 0) });
const newBoard = (s: Settings, seed: number) => E.createGame(config(s, seed, race.you));

/** After a reload, go straight back to the room this tab was in. */
export function recover() {
  const code = stay();
  if (!code || !race.name.trim()) return;
  Object.assign(race, { screen: 'lobby', code, busy: true });
  connect(code);
}

/* eslint-disable @typescript-eslint/no-explicit-any */
function receive(code: string, m: any) {
  if (m.t === 'welcome') { race.you = m.you; race.busy = false; race.error = ''; seat(code, m.token); if (!race.watcher) stay(code); }
  else if (m.t === 'refused') { stay(''); race.error = m.why; race.busy = false; race.room = null; const old = ws; ws = null; old?.close(); }
  else if (m.t === 'seed') match = { seed: m.seed, settings: m.settings };
  else if (m.t === 'logfrom') logSent = m.n;
  else if (m.t === 'log') {
    const f = feed(m.id);
    if (m.from <= f.log.length) f.log.push(...(m.entries as E.Game['log']).slice(f.log.length - m.from));
    f.ticks = m.ticks;
  } else if (m.t === 'begin') {
    const s = m.settings as Settings;
    game = newBoard(s, m.seed);
    sent = 0;
    logSent = 0;
    feeds.clear();
    audited = false;
    forget();
    race.doubt = [];
    match = { seed: m.seed, settings: s };
    onBegin(game);
  } else if (m.t === 'audit') {
    race.doubt = (m.boards as ({ id: number; log: E.Game['log'] } & Parameters<typeof E.bearsOut>[2])[])
      .filter((b) => b.id !== race.you && !E.bearsOut(config(m.settings, m.seed, b.id), b.log, b)).map((b) => b.id);
  } else if (m.t === 'resume') {
    if (game) return; // only the link dropped: this board never stopped
    const s = m.settings as Settings, log = m.log as E.Game['log'];
    game = newBoard(s, m.seed);
    E.rejoin(game, log, m.ticks, m.away, m.starts);
    if (m.out) game.phase = 'lost';
    sent = m.cleared;
    logSent = log.length;
    match = { seed: m.seed, settings: s };
    onBegin(game);
  } else if (m.t === 'room') {
    race.room = m as View;
    if (race.room.phase === 'done' && !audited) { audited = true; send({ t: 'audit' }); }
    if (race.watcher) {
      race.busy = false;
      race.error = '';
      if (!race.watching) race.watching = race.room.players.find((p) => !p.out)?.id ?? race.room.players[0]?.id ?? 0;
    }
    deadline = performance.now() + m.waveIn;
    if (race.room.phase === 'race') spread(race.room);
  }
}

function forget() { told.clear(); news = []; primed = false; }
/** Picks out of the others' boards what is new and worth telling: once per player and tower. */
function spread(room: View) {
  for (const p of room.players) {
    if (p.id === race.you) continue;
    for (const [id] of p.towers) {
      const key = `${p.id}:${familyOf(id)}`;
      if (!isBig(id) || told.has(key)) continue;
      told.add(key);
      if (primed) news.push({ pid: p.id, name: p.name, id, got: performance.now() });
    }
  }
  primed = true;
}
/** The one notice on screen now, if any. */
export function notice(now: number) {
  news = news.filter((n) => (n.shown ? now - n.shown < NEWS_MS : now - n.got < 20_000));
  const n = news[0];
  if (n) n.shown ??= now;
  return n;
}
export const newsHtml = (t: T, art: string, tower: string) => {
  const n = news[0];
  return n ? `<button data-act="mpsee:${n.pid}" class="sx-news">${art}<span><span><b>${esc(n.name)}</b> ${t('vừa có', 'just got')} <b>${tower}</b></span><small>${t('Chạm để xem sân', 'Tap to see the board of')} ${esc(n.name)}</small></span></button>` : '';
};

export const setBan = (mode: BanMode) => send({ t: 'ban', mode });
/** The towers this room has taken out, for the waiting room. */
function banHtml(t: T, btn: Btn, bits: Bits, s: Settings, host: boolean) {
  const mode = s.ban ?? 'off';
  const pick = host ? `<div class="sx-seg">${([['off', t('Tắt', 'Off')], ['double', t('5 trụ đôi', '5 duals')], ['all', t('Đôi + 7 trụ ba', 'Duals + 7 triples')]] as const).map(([k, label]) => btn(`mpban:${k}`, label, { on: mode === k })).join('')}</div>` : '';
  const out = banList(s.ban, s.banSeed ?? 0);
  const list = out.length ? `<div class="sx-bans">${out.map((f) => { const d = TOWERS[`${f}1`]; return `<span>${bits.art(`${f}1`)}<b>${bits.lang === 'vi' ? d.vi : d.en}</b></span>`; }).join('')}</div><small class="dim">${t('Cả phòng giống nhau.', 'The same for everyone.')}</small>` : '';
  return pick || list ? `<div class="sx-field"><span class="dim">${t('Cấm trụ', 'Banned towers')}</span>${pick}${list}</div>` : '';
}
export async function create() {
  if (!race.name.trim()) { race.error = 'name'; return; }
  race.busy = true;
  race.error = '';
  try {
    const res = await fetch('/api/rooms', { method: 'POST', body: JSON.stringify(race.draft) });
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

/** Watch a listed match from the lobby. */
export function watch(code: string) {
  race.watcher = true;
  race.error = '';
  connect(code);
}
/** Put another player's board on screen; 0 goes back to one's own. */
export function look(id: number) {
  if (!race.watcher && !!id !== !!race.watching) send({ t: 'look', on: !!id });
  race.watching = id;
}
export const spectating = () => race.watching !== 0 && race.room?.phase === 'race';

function feed(id: number) {
  let f = feeds.get(id);
  if (!f) feeds.set(id, (f = { log: [], ticks: 0, next: 0, bank: 0, game: null }));
  return f;
}
/** The watched board, played up to what its owner last reported. */
export function board(seconds: number): E.Game | null {
  if (!spectating() || !match) return null;
  const f = feed(race.watching), s = match.settings;
  f.game ??= E.createGame(config(s, match.seed, race.watching));
  const lag = f.ticks - f.game.ticks;
  f.bank = Math.min(f.bank + seconds / RULES.tick, 30);
  // in step with the owner; further behind than three seconds, hurry
  const run = lag > 90 ? Math.min(lag - 30, 3000) : Math.max(0, Math.min(lag, Math.floor(f.bank)));
  f.bank -= Math.floor(f.bank);
  f.next = E.follow(f.game, f.log, f.next, f.game.ticks + run);
  return f.game;
}

/** Past the name screen: into the lobby, or straight into the room an invite link named. */
export function sign() {
  if (!race.name.trim()) { race.error = 'name'; return; }
  race.screen = 'lobby';
  race.error = '';
  listedAt = 0;
  if (race.code.length === 5) enter();
}
async function refresh() {
  try { race.list = ((await (await fetch('/api/rooms')).json()) as { rooms: Listing[] }).rooms; } catch { /* the next try may work */ }
}
/** A room by code only, ready to send to friends. */
export async function inviteFriends() {
  if (race.busy) return;
  race.draft.public = false;
  race.sharing = true;
  await create();
}

/** The phone's share sheet where there is one, the clipboard otherwise. */
export async function share() {
  const url = `${location.origin}/?room=${race.room?.code}`;
  if (!navigator.share) return copyLink();
  try { await navigator.share({ title: 'Lục Linh', url }); } catch { /* closed: the buttons are still there */ }
}

export async function copyLink() {
  try { await navigator.clipboard.writeText(`${location.origin}/?room=${race.room?.code}`); race.copied = true; } catch { /* the code is on screen */ }
}
export const start = () => send({ t: 'start' });
export function editSettings() { if (race.room) race.edit = { ...race.room.settings }; }
export function closeSettings() { race.edit = null; }
export function saveSettings() {
  if (!race.edit) return;
  const { maxPlayers, difficulty, length, elements, order, leak, public: open } = race.edit;
  send({ t: 'settings', settings: { maxPlayers, difficulty, length, elements, order, leak, public: open } });
  race.edit = null;
}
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
  if (!g && !race.room && race.screen === 'lobby' && (!listedAt || now - listedAt > 5000)) { listedAt = now; void refresh(); }
  const room = race.room;
  if (room?.phase === 'done' && !race.watcher) race.watching = 0;
  if (!g || g !== game || !room || room.phase !== 'race' || g.phase === 'lost') {
    if (g && g === game && g.phase === 'lost' && reportedAt) { sendLog(g); report(g); reportedAt = 0; }
    return;
  }
  const due = now >= deadline ? room.wave : room.wave - 1;
  while (called(g) < due && g.phase !== 'won' && E.apply(g, { t: 'start' })) { /* catch up */ }
  // the next wave is scheduled but not due: if it follows a break, its guardian comes out now
  if (due < room.wave && called(g) === due) E.apply(g, { t: 'break' });
  const cleared = E.clearedWaves(g);
  // the numbers go first: the last clear closes the room, and results are read from its last report
  if (sent < cleared) { sendLog(g); report(g); reportedAt = now; }
  while (sent < cleared) send({ t: 'cleared', wave: ++sent });
  if (g.log.length > logSent || now - reportedAt > 1000) { sendLog(g); report(g); reportedAt = now; }
}

const report = (g: E.Game) => send({ t: 'report', ticks: g.ticks, wave: g.wave, lives: g.lives, gold: g.gold, towers: g.towers.filter((t) => !t.ghost).map((t) => [t.id, t.x, t.y]) });

function sendLog(g: E.Game) {
  do {
    const part = g.log.slice(logSent, logSent + 100), more = logSent + part.length < g.log.length;
    send({ t: 'log', from: logSent, entries: part, ticks: more ? part[part.length - 1].tick : g.ticks });
    logSent += part.length;
  } while (logSent < g.log.length);
}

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
    `<button data-act="mpsee:${p.id}" class="rival${p.out ? ' out' : ''}"><b>${esc(p.name)}</b><small>${p.out ? t('thua', 'out') : `${mk('lives', t)}${p.lives} · ${mk('wave', t)}${p.wave}`}${p.online ? '' : ` · ${t('mất mạng', 'offline')}`}</small></button>`).join('')}</div>`;
}

const COLORS = ['water', 'fire', 'nature', 'light', 'dark', 'earth', 'cannon', 'arrow'];
const color = (i: number) => (i < 6 ? `var(--el-${COLORS[i]})` : `var(--tw-${COLORS[i]})`);
/** Under a watched board (beside it when wide): whose it is to see next, and the way out. */
export function watchHtml(t: T, wide: boolean) {
  const room = race.room!;
  return `<div class="sx-watch"><nav class="sx-watch-list${wide ? ' sx-watch-list--rows' : ''}">${room.players.map((p, i) => {
    const me = p.id === race.you;
    return `<button data-act="mpsee:${me ? 0 : p.id}" aria-pressed="${p.id === race.watching}" class="sx-watch-player${p.out ? ' sx-watch-player--out' : ''}"><b style="background:${color(i)}">${esc(Array.from(p.name)[0]?.toUpperCase() ?? '')}</b><span>${me ? t('Bạn', 'You') : esc(p.name)} ${p.out ? t('thua', 'out') : `${mk('lives', t)}${p.lives}`}</span><i>${p.out ? `${mk('wave', t)}${p.wave}` : `${mk('gold', t)}${p.gold}`}</i></button>`;
  }).join('')}</nav><button data-act="${race.watcher ? 'mp:leave' : 'mpsee:0'}" class="sx-watch-back">${race.watcher ? t('Rời trận', 'Stop watching') : t('Về sân của tôi', 'Back to my board')}</button></div>`;
}
export const watchedName = () => esc(race.room?.players.find((p) => p.id === race.watching)?.name ?? '');

export function resultHtml(t: T) {
  const room = race.room!, done = room.phase === 'done';
  const ids = room.ranking ?? standing(room).map((p) => p.id);
  const mine = ids.indexOf(race.you) + 1;
  const winner = room.players.find((p) => p.id === ids[0]);
  const title = !done ? t('Đang chờ người khác', 'Waiting for the others') : winner?.id === race.you ? t('Bạn thắng', 'You win') : `${esc(winner?.name ?? '')} ${t('thắng', 'wins')}`;
  const rows = ids.map((id, i) => {
    const at = room.players.findIndex((x) => x.id === id), p = room.players[at];
    const fate = p.out ? `${t('Bị loại', 'Out')} ${mk('wave', t)}${p.wave}` : done ? `${t('Sống hết', 'Survived')} ${mk('wave', t)}${p.cleared} · ${mk('lives', t)}${p.lives}` : `${mk('wave', t)}${p.wave} · ${mk('lives', t)}${p.lives}`;
    return `<li class="sx-item${id === race.you ? ' sx-item--me' : ''}"><b class="sx-rank">${i + 1}</b><span class="sx-dot sx-dot--lg" style="background:${color(at)}"></span><span class="sx-grow">${esc(p.name)}${id === race.you ? ` (${t('bạn', 'you')})` : ''}${race.doubt.includes(id) ? ` <small class="doubt">⚠ ${t('chưa khớp', 'not verified')}</small>` : ''}</span><small>${fate}</small></li>`;
  }).join('');
  return `<h1>${title}</h1>${mine ? `<p class="dim">${t('Bạn đứng thứ', 'You are')} ${mine} ${t('trên', 'of')} ${ids.length}</p>` : ''}<ol class="sx-board">${rows}</ol>`;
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
export interface Bits { art: (id: string) => string; lang: string; lengths: [string, string][]; difficulties: [string, string][] }

const back = (t: T, btn: Btn, act: string) => btn(act, `<svg viewBox="0 0 24 24" width="20" height="20" role="img" aria-label="${t('Quay lại', 'Back')}" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 5l-7 7 7 7"/></svg>`, { cls: 'sx-icon' });
const other = (btn: Btn, lang: string) => btn(`lang:${lang === 'vi' ? 'en' : 'vi'}`, lang === 'vi' ? 'EN' : 'VI', { cls: 'sx-icon' });
const guideBtn = (t: T, btn: Btn) => btn('guide:open', t('Cẩm nang', 'Guidebook'), { cls: 'wide' });
const help = (t: T, btn: Btn) => btn('mphelp', '?', { cls: 'sx-icon' });
const errorLine = (t: T) => (race.error ? `<p class="err" role="alert">${t(...ERRORS[race.error])}</p>` : '');
const LOGO = `<img class="logo" src="${logoUrl}" width="128" height="128" alt="">`;
const DOTS = ['water', 'fire', 'nature', 'light', 'dark', 'earth', 'water', 'fire'];
const PAGE = 5;

const elementsName = (t: T, e: Settings['elements']) => (e === 'same' ? t('bốc giống nhau', 'same rolls') : t('bốc riêng', 'own rolls'));

function entryHtml(t: T, btn: Btn, bits: Bits) {
  return `<div class="page col"><div class="sx-row end">${help(t, btn)}${other(btn, bits.lang)}</div>
    <div class="hero">${LOGO}<h1>${t('Lục Linh', 'Six Spirits')}</h1><p class="dim">${t('Đua thủ thành, tối đa 8 người', 'Tower defense race, up to 8 players')}</p></div>
    <label>${t('Tên khi chơi', 'Player name')}<input data-field="name" maxlength="16" autocomplete="nickname" placeholder="${t('Ví dụ: Minh', 'Example: Minh')}"></label>
    ${race.code.length === 5 ? `<p class="dim">${t('Bạn được mời vào phòng', 'You are invited to room')} <b>${esc(race.code)}</b></p>` : ''}
    ${btn('mp:sign', t('Vào sảnh đua', 'Race lobby'), { cls: 'go wide' })}${errorLine(t)}
    <div class="sx-grow"></div>${guideBtn(t, btn)}${btn('mp:solo', t('Chơi đơn', 'Play solo'), { cls: 'wide' })}</div>`;
}

function lobbyListHtml(t: T, btn: Btn, bits: Bits) {
  const waiting = race.list.filter((r) => !r.live), live = race.list.filter((r) => r.live);
  const rooms = (race.tab === 'live' ? live : waiting)
    .filter((r) => (race.level === 'all' || r.difficulty === race.level) && (race.tab === 'live' || !race.openOnly || r.count < r.max));
  const pages = Math.max(1, Math.ceil(rooms.length / PAGE));
  race.page = Math.min(race.page, pages - 1);
  const level = (d: string) => bits.difficulties.find(([k]) => k === d)?.[1] ?? d;
  const row = (r: Listing) => {
    const words = `<span class="sx-grow"><b>${t('Phòng của', 'Room of')} ${esc(r.host)}</b><small>${level(r.difficulty)} · ${r.live ? `${mk('wave', t)}${r.wave}` : elementsName(t, r.elements)}</small></span>`;
    return r.live ? btn(`mpwatch:${r.code}`, `${words}<small>${t('còn', 'left')} ${r.alive}/${r.count}</small><span class="sx-go">${t('Xem', 'Watch')}</span>`, { cls: 'room' })
      : btn(`mpgo:${r.code}`, `${words}<b>${r.count}/${r.max}</b><span class="sx-go">${t('Vào', 'Join')}</span>`, { cls: 'room', off: race.busy || r.count >= r.max });
  };
  const empty = race.tab === 'live' ? t('Chưa có trận nào đang đấu.', 'No race is running.') : t('Chưa có phòng công khai. Tạo một phòng đi.', 'No public rooms yet. Create one.');
  return `<div class="page col"><img class="sx-scene" src="${sceneUrl}" alt=""><div class="sx-row"><h1 class="sx-grow">${t('Sảnh', 'Lobby')}</h1>${btn('mp:rename', esc(race.name))}${help(t, btn)}${other(btn, bits.lang)}</div>
    <div class="sx-row">${btn('mp:invite', t('Mời bạn đua', 'Invite friends to race'), { cls: 'go wide tall', off: race.busy })}</div>
    <div class="sx-row">${btn('mp:new', t('Tạo phòng', 'Create room'))}<input class="sx-grow" data-field="code" maxlength="5" autocapitalize="characters" autocomplete="off" aria-label="${t('Nhập mã phòng', 'Room code')}" placeholder="${t('Nhập mã phòng', 'Room code')}">${btn('mp:join', t('Vào', 'Join'), { off: race.busy })}</div>${errorLine(t)}
    <nav class="sx-tabs">${btn('mptab:waiting', `${t('Đang chờ', 'Waiting')} · ${waiting.length}`, { on: race.tab === 'waiting' })}${btn('mptab:live', `${t('Đang đấu', 'Playing')} · ${live.length}`, { on: race.tab === 'live' })}</nav>
    <div class="sx-row"><div class="sx-seg sx-grow">${[['all', t('Tất cả', 'All')], ...bits.difficulties].map(([k, label]) => btn(`mplevel:${k}`, label, { on: race.level === k })).join('')}</div>${race.tab === 'waiting' ? btn('mp:open', `${race.openOnly ? '✓ ' : ''}${t('Còn chỗ', 'Open')}`, { on: race.openOnly }) : ''}</div>
    ${rooms.length ? `<div class="sx-list">${rooms.slice(race.page * PAGE, (race.page + 1) * PAGE).map(row).join('')}</div>` : `<p class="dim">${empty}</p>`}
    <div class="sx-grow"></div>
    <div class="sx-row between">${btn('mp:prev', `‹ ${t('Trước', 'Prev')}`, { off: race.page === 0 })}<span class="dim">${t('Trang', 'Page')} ${race.page + 1} / ${pages}</span>${btn('mp:next', `${t('Sau', 'Next')} ›`, { off: race.page >= pages - 1 })}</div>
    <div class="sx-row">${guideBtn(t, btn)}${btn('mp:solo', t('Chơi đơn', 'Play solo'), { cls: 'wide' })}</div></div>`;
}

/** The settings of a new room, or of the open one when its host changes them. */
function createHtml(t: T, btn: Btn, bits: Bits, room?: View) {
  const d = room ? race.edit! : race.draft;
  const field = (label: string, key: keyof Settings, list: [string, string][]) =>
    `<div class="sx-field"><span class="dim">${label}</span><div class="sx-seg">${list.map(([k, text]) => btn(`mpset:${key}=${k}`, text, { on: String(d[key]) === k, off: key === 'maxPlayers' && Number(k) < (room?.players.length ?? 0) })).join('')}</div></div>`;
  return `<div class="page col"><div class="sx-row">${back(t, btn, room ? 'mp:unedit' : 'mp:lobby')}<h1 class="sx-grow">${room ? t('Đổi cài đặt', 'Change settings') : t('Tạo phòng', 'Create room')}</h1>${help(t, btn)}${other(btn, bits.lang)}</div>
    ${field(t('Số người tối đa', 'Players'), 'maxPlayers', [['2', '2'], ['4', '4'], ['6', '6'], ['8', '8']])}
    ${field(t('Độ dài', 'Length'), 'length', bits.lengths)}
    ${field(t('Độ khó', 'Difficulty'), 'difficulty', bits.difficulties)}
    ${field(t('Nguyên tố', 'Elements'), 'elements', [['own', t('Bốc riêng', 'Own rolls')], ['same', t('Bốc giống nhau', 'Same rolls')]])}
    ${field(t('Thứ tự đợt (giống nhau cả phòng)', 'Wave order (same for all)'), 'order', [['random', t('Ngẫu nhiên', 'Random')], ['fixed', t('Cố định', 'Fixed')]])}
    ${field(t('Quái lọt hết đường', 'A creep that gets through'), 'leak', [['remove', t('Biến mất', 'Is gone')], ['loop', t('Đi lại từ đầu', 'Walks again')]])}
    ${field(t('Ai vào được', 'Who can join'), 'public', [['false', t('Có mã', 'With the code')], ['true', t('Công khai', 'Public')]])}
    ${room ? `<p class="dim">${t('Đổi cách chơi thì mọi người cần bấm Sẵn sàng lại.', 'Changing the rules asks everyone to get ready again.')}</p>` : ''}
    ${errorLine(t)}<div class="sx-grow"></div>${room ? btn('mp:save', t('Lưu', 'Save'), { cls: 'go wide' }) : btn('mp:create', t('Tạo phòng', 'Create room'), { cls: 'go wide', off: race.busy })}</div>`;
}

function roomHtml(t: T, btn: Btn, bits: Bits, room: View) {
  const host = room.host === race.you;
  const me = room.players.find((p) => p.id === race.you);
  const s = room.settings;
  const name = room.players.find((p) => p.id === room.host)?.name ?? '';
  const ready = room.players.filter((p) => p.id === room.host || p.ready).length;
  const canStart = room.players.filter((p) => p.online).length >= 2 && !room.players.some((p) => p.online && p.id !== room.host && !p.ready);
  const label = (list: [string, string][], k: string) => list.find(([key]) => key === k)?.[1] ?? k;
  const rows = room.players.map((p, i) => `<li class="sx-item${p.id === race.you ? ' sx-item--me' : ''}"><span class="sx-dot sx-dot--lg" style="background:var(--el-${DOTS[i]})"></span><span class="sx-grow">${esc(p.name)}${p.id === race.you ? ` (${t('bạn', 'you')})` : ''}</span><span class="${p.ready && p.id !== room.host ? 'ok' : 'dim'}">${p.id === room.host ? t('Chủ phòng', 'Host') : p.ready ? t('Sẵn sàng', 'Ready') : t('Chưa sẵn sàng', 'Not ready')}</span>${host && p.id !== race.you ? btn(`mpkick:${p.id}`, trash(t('Xóa khỏi phòng', 'Remove from room')) + (race.asked === p.id ? ' ?' : ''), { cls: race.asked === p.id ? 'kick danger' : 'kick' }) : ''}</li>`).join('');
  const empty = `<li class="sx-item sx-item--empty">${t('Chỗ trống', 'Empty seat')}</li>`.repeat(Math.max(0, s.maxPlayers - room.players.length));
  const go = host
    ? btn('mp:start', canStart ? t('Bắt đầu', 'Start') : room.players.length < 2 ? t('Cần ít nhất 2 người', 'Needs 2 players') : `${t('Chờ mọi người sẵn sàng', 'Waiting for ready')} (${ready}/${room.players.length})`, { cls: 'go wide', off: !canStart })
    : btn('mp:ready', me?.ready ? t('Bỏ sẵn sàng', 'Not ready') : t('Sẵn sàng', 'Ready'), { cls: 'go wide' });
  return `<div class="page col"><div class="sx-row">${back(t, btn, 'mp:leave')}<h1 class="sx-grow">${t('Phòng của', 'Room of')} ${esc(name)}</h1>${help(t, btn)}${other(btn, bits.lang)}</div>
    <div class="card sx-row"><div class="sx-grow"><span class="dim">${t('Mã phòng', 'Room code')}</span><b class="code">${room.code}</b></div>${btn('mp:copy', race.copied ? t('Đã chép', 'Copied') : t('Chép liên kết', 'Copy link'))}</div>
    ${race.sharing ? btn('mp:share', t('Gửi liên kết cho bạn', 'Send the link to friends'), { cls: 'go wide' }) : ''}
    <p class="dim">${[label(bits.difficulties, s.difficulty), label(bits.lengths, s.length), elementsName(t, s.elements), s.order === 'fixed' ? t('đợt cố định', 'fixed waves') : t('đợt ngẫu nhiên', 'random waves'), s.leak === 'loop' ? t('quái đi lại', 'leaks walk again') : t('quái lọt biến mất', 'leaks vanish'), s.public ? t('công khai', 'public') : t('có mã', 'code only')].join(' · ')}</p>
    ${host ? btn('mp:edit', t('Đổi cài đặt', 'Change settings'), { cls: 'wide' }) : ''}
    ${banHtml(t, btn, bits, s, host)}<ul class="sx-board">${rows}${empty}</ul>${errorLine(t)}<div class="sx-grow"></div>${go}</div>`;
}

/** The screen for wherever the player is outside a match. */
export function lobbyHtml(t: T, btn: Btn, bits: Bits) {
  const room = race.room;
  if (room && race.edit && room.phase === 'lobby' && room.host === race.you) return createHtml(t, btn, bits, room);
  if (room) return roomHtml(t, btn, bits, room);
  return race.screen === 'lobby' ? lobbyListHtml(t, btn, bits) : race.screen === 'create' ? createHtml(t, btn, bits) : entryHtml(t, btn, bits);
}

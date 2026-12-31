// Browser front end: draws the engine state and turns taps into engine calls.
import { BASIC, CYCLE, DIFFICULTY, ELEMENTS, INFO, RULES, isBasic, type Armor, type Difficulty, type Element, type Kind, type LeakRule } from './data.ts';
import * as E from './engine.ts';
import './style.css';

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
const canvas = $<HTMLCanvasElement>('c');
const board = $('board');
const ctx = canvas.getContext('2d')!;
const panel = $('panel');

let game: E.Game | null = null;
let difficulty: Difficulty = 'normal';
let leak: LeakRule = 'remove';
let randomElements = true;
let randomWaves = true;
let selected: { x: number; y: number } | null = null;
let speed = 1;
let paused = false;
let shown = '';
let armed: Kind | null = null; // tower picked from the palette, waiting to be placed
/** An ongoing press that previews a placement. `cell` is null when off the map. */
let drag: { kind: Kind; id: number; cell: { x: number; y: number } | null; sx: number; sy: number; moved: boolean; fromPalette: boolean } | null = null;
const TOUCH_LIFT = 56; // px: the preview sits above the finger so it is not hidden

const colorOf = (a: Armor) => (a === 'C' ? '#8d97a8' : INFO[a].color);
const armorName = (a: Armor) => (a === 'C' ? 'Tổng hợp' : INFO[a].name);
const dot = (color: string) => `<span class="dot" style="background:${color}"></span>`;
const btn = (act: string, label: string, opts: { off?: boolean; on?: boolean; cls?: string } = {}) =>
  `<button data-act="${act}" class="${opts.cls ?? ''}" ${opts.off ? 'disabled' : ''} ${opts.on === undefined ? '' : `aria-pressed="${opts.on}"`}>${label}</button>`;

function counterHint(a: Armor) {
  if (a === 'C') return 'Trụ nguyên tố chỉ gây 80%, trụ Cung và Pháo gây đủ.';
  const best = ELEMENTS.find((e) => CYCLE[e].beats === a)!;
  const bad = ELEMENTS.find((e) => CYCLE[e].weak === a)!;
  return `${INFO[best].name} gây ×2, ${INFO[bad].name} gây ×0,5.`;
}

function reachText(kind: Kind) {
  const { range, splash } = INFO[kind];
  return `tầm ${range}${splash ? `, nổ ${splash[0]} (đủ) / ${splash[1]} (một nửa)` : ''}`;
}

function panelHtml(): string {
  if (!game) {
    return `<h2>Sixfold TD <small>(bản chơi thử)</small></h2><p>Độ khó</p><div class="row">${(Object.keys(DIFFICULTY) as Difficulty[])
      .map((d) => btn(`diff:${d}`, DIFFICULTY[d].name, { on: d === difficulty })).join('')}</div>
      <p>Quái đi hết đường thì mất 1 mạng và…</p><div class="row">${btn('leak:remove', 'biến mất', { on: leak === 'remove' })}${btn('leak:loop', 'đi lại từ đầu (map gốc)', { on: leak === 'loop' })}</div>
      <p>Nguyên tố</p><div class="row">${btn('el:random', 'ngẫu nhiên (All Random)', { on: randomElements })}${btn('el:pick', 'tự chọn', { on: !randomElements })}</div>
      <p>Thứ tự wave</p><div class="row">${btn('order:random', 'ngẫu nhiên (Chaos)', { on: randomWaves })}${btn('order:fixed', 'cố định', { on: !randomWaves })}</div>
      <div class="row">${btn('new', 'Bắt đầu', { cls: 'go' })}</div>`;
  }
  const g = game;
  if (g.phase === 'won' || g.phase === 'lost') {
    return `<h2>${g.phase === 'won' ? 'Thắng!' : 'Thua'}</h2><p>Wave ${g.wave}/${RULES.waves}, còn ${g.lives} mạng.</p><div class="row">${btn('menu', 'Ván mới', { cls: 'go' })}</div>`;
  }
  if (g.phase === 'pick') {
    return `<h2>Chọn 1: thêm cấp nguyên tố hoặc tăng lãi</h2><p>Hạ boss mới được cấp. Wave ${g.wave}: giáp ${armorName(E.armorOf(g))}. Cấp 2 mở trụ 450, cấp 3 mở trụ 1500.</p><div class="row">${ELEMENTS.map((e) =>
      btn(`pick:${e}`, `${dot(INFO[e].color)}${INFO[e].name} ${E.pledged(g, e)}→${Math.min(E.pledged(g, e) + 1, RULES.maxElementLevel)}`, { off: E.pledged(g, e) >= RULES.maxElementLevel })).join('')}${btn('pick:interest', 'Lãi +2%')}</div>`;
  }

  const armor = E.armorOf(g);
  // Elements arrive after every fifth wave.
  const interestNews = g.randomElements && g.phase === 'prep' && g.wave > 1 && (g.wave - 1) % RULES.pickEvery === 0 && g.lastSummon === 'interest';
  const news = interestNews ? '<b>Được tăng lãi.</b> ' : g.wave === 1 ? `<b>Nguyên tố đầu tiên sau wave ${RULES.pickEvery}.</b> ` : '';
  const boss = g.creeps.find((c) => c.boss)?.boss;
  const bossNews = boss ? `<b>Boss ${INFO[boss].name} đang đi: hạ để nhận cấp, lọt mất ${RULES.bossLeakLives} mạng.</b> ` : '';
  const after = g.randomWaves && g.wave < RULES.waves ? ` Wave sau: giáp ${armorName(E.armorOf(g, g.wave + 1))}.` : '';
  const tower = selected && E.towerAt(g, selected.x, selected.y);
  // Counters mean nothing until an element is owned or on its way.
  const hasElement = !!boss || g.waiting.length > 0 || ELEMENTS.some((e) => g.levels[e] > 0);
  // With a tower selected, its details take the place of the wave hint so the buttons stay on screen.
  let html = `${tower ? '' : `<p>${dot(colorOf(armor))}${bossNews}${news}Wave ${g.wave}: giáp ${armorName(armor)}.${hasElement ? ` ${counterHint(armor)}` : ''}${after}</p>`}<div class="row">`;
  html += g.phase === 'prep' ? btn('start', `Gọi wave ${g.wave}`, { cls: 'go' }) : '';
  if (g.phase === 'wave' || boss) html += btn('pause', paused ? 'Tiếp tục' : 'Tạm dừng');
  html += [...new Set(g.waiting)].map((x) => btn(`call:${x}`, `${dot(INFO[x].color)}Gọi boss ${INFO[x].name}`)).join('');
  html += [1, 2, 4].map((s) => btn(`speed:${s}`, `${s}×`, { on: speed === s })).join('') + '</div>';

  const kinds: Kind[] = [...BASIC, ...ELEMENTS.filter((e) => g.levels[e] > 0)];
  html += `<div class="row">${kinds.map((k) => {
    const cost = E.tiersOf(k)[0].cost;
    return `<button data-tower="${k}" aria-pressed="${armed === k}" ${g.gold < cost ? 'disabled' : ''}>${dot(INFO[k].color)}${INFO[k].name} ${cost}${INFO[k].splash ? ' · lan' : ''}</button>`;
  }).join('')}</div>`;
  if (armed) {
    html += `<p>${INFO[armed].name}: ${reachText(armed)}. Giữ và kéo trên bản đồ, thả để xây.</p>`;
  } else if (tower) {
    const tiers = E.tiersOf(tower.kind);
    const cost = E.upgradeCost(tower);
    const need = cost !== null && !isBasic(tower.kind) ? tiers[tower.tier + 1].level : 0;
    const locked = !isBasic(tower.kind) && g.levels[tower.kind] < need;
    html += `<p>${dot(INFO[tower.kind].color)}Trụ ${INFO[tower.kind].name} cấp ${tower.tier + 1}: ${Math.round(tiers[tower.tier].dps)} sát thương/giây, ${reachText(tower.kind)}.</p><div class="row">`;
    if (cost !== null) html += btn('up', locked ? `Nâng cấp (cần ${INFO[tower.kind].name} cấp ${need})` : `Nâng cấp ${cost} vàng`, { off: locked || g.gold < cost });
    html += btn('sell', `Bán +${E.sellValue(g, tower)}`) + '</div>';
  } else if (!g.waiting.length) {
    html += `<p>Kéo trụ lên bản đồ để xây. Chạm trụ đã xây để nâng cấp hoặc bán.${g.lastInterest ? ` Lãi vừa nhận: ${g.lastInterest} vàng.` : ''}</p>`;
  }
  return html;
}

panel.addEventListener('click', (ev) => {
  const el = (ev.target as HTMLElement).closest('button');
  if (!el) return;
  if (el.dataset.tower) {
    // Pointer presses are handled below; this covers the keyboard.
    if (ev.detail === 0) arm(el.dataset.tower as Kind);
    return;
  }
  const [act, arg] = el.dataset.act!.split(':');
  const g = game;
  const tower = g && selected ? E.towerAt(g, selected.x, selected.y) : undefined;
  if (act === 'diff') difficulty = arg as Difficulty;
  else if (act === 'leak') leak = arg as LeakRule;
  else if (act === 'el') randomElements = arg === 'random';
  else if (act === 'order') randomWaves = arg === 'random';
  else if (act === 'new') { game = E.createGame(difficulty, leak, { randomElements, randomWaves }); selected = null; armed = null; paused = false; }
  else if (act === 'menu') { game = null; selected = null; armed = null; }
  else if (act === 'speed') speed = Number(arg);
  else if (act === 'pause') paused = !paused;
  else if (g && act === 'pick') E.pick(g, arg as Element | 'interest');
  else if (g && act === 'start') { paused = false; E.startWave(g); }
  else if (g && act === 'call') { paused = false; E.callElemental(g, arg as Element); }
  else if (tower && act === 'up') E.upgrade(g!, tower);
  else if (tower && act === 'sell') E.sell(g!, tower);
});

function arm(kind: Kind) {
  armed = armed === kind ? null : kind;
  selected = null;
}

function cellAt(ev: PointerEvent) {
  const r = canvas.getBoundingClientRect();
  const lift = ev.pointerType === 'touch' ? TOUCH_LIFT : 0;
  const x = Math.floor(((ev.clientX - r.left) / r.width) * E.COLS);
  const y = Math.floor(((ev.clientY - lift - r.top) / r.height) * E.ROWS);
  return x >= 0 && y >= 0 && x < E.COLS && y < E.ROWS ? { x, y } : null;
}

const canPlace = (x: number, y: number) => !!game && E.canBuildOn(x, y) && !E.towerAt(game, x, y);

/** The tower closest to the press, within a finger's width: cells are small on a phone. */
function towerNear(ev: PointerEvent) {
  const r = canvas.getBoundingClientRect(), cell = r.width / E.COLS;
  const px = (ev.clientX - r.left) / cell, py = (ev.clientY - r.top) / cell;
  let best: E.Tower | undefined, bestAway = Math.max(0.75, 20 / cell);
  for (const t of game?.towers ?? []) {
    const away = Math.hypot(t.x + 0.5 - px, t.y + 0.5 - py);
    if (away <= bestAway) { best = t; bestAway = away; }
  }
  return best;
}

function startDrag(ev: PointerEvent, kind: Kind, fromPalette: boolean) {
  // Touch pointers are captured by the pressed element; release so moves reach the window.
  const el = ev.target as HTMLElement;
  if (el.hasPointerCapture?.(ev.pointerId)) el.releasePointerCapture(ev.pointerId);
  drag = { kind, id: ev.pointerId, cell: fromPalette ? null : cellAt(ev), sx: ev.clientX, sy: ev.clientY, moved: false, fromPalette };
}

panel.addEventListener('pointerdown', (ev) => {
  const el = (ev.target as HTMLElement).closest('button');
  if (el?.dataset.tower && !el.disabled && !drag) startDrag(ev, el.dataset.tower as Kind, true);
});

canvas.addEventListener('pointerdown', (ev) => {
  if (!game || drag || (game.phase !== 'prep' && game.phase !== 'wave')) return;
  // While placing, only a press right on a tower selects it; otherwise its neighbours could not be filled.
  const at = cellAt(ev);
  const tower = armed ? at && E.towerAt(game, at.x, at.y) : towerNear(ev);
  if (tower) {
    armed = null;
    selected = selected?.x === tower.x && selected.y === tower.y ? null : { x: tower.x, y: tower.y };
  } else if (armed) startDrag(ev, armed, false);
  else selected = null;
});

window.addEventListener('pointermove', (ev) => {
  if (!drag || ev.pointerId !== drag.id) return;
  if (Math.hypot(ev.clientX - drag.sx, ev.clientY - drag.sy) > 8) drag.moved = true;
  // A press on the palette shows nothing until it has really moved.
  if (drag.moved) selected = null;
  if (!drag.fromPalette || drag.moved) drag.cell = cellAt(ev);
});

window.addEventListener('pointerup', (ev) => {
  if (!drag || ev.pointerId !== drag.id) return;
  const d = drag;
  drag = null;
  if (d.fromPalette && !d.moved) return arm(d.kind);
  const cell = cellAt(ev);
  if (game && cell && E.build(game, cell.x, cell.y, d.kind)) { armed = null; selected = null; }
});
window.addEventListener('pointercancel', (ev) => { if (drag?.id === ev.pointerId) drag = null; });

/** The one circle shown for a tower is its range; the dots are the stretch of path it can hit. */
function drawReach(kind: Kind, x: number, y: number, cell: number) {
  const info = INFO[kind], cx = x + 0.5, cy = y + 0.5, range = E.rangeOf(kind);
  ctx.fillStyle = 'rgba(232,237,244,.22)';
  for (let d = 0; d <= E.PATH_LENGTH; d += 0.25) {
    const p = E.pointAt(d);
    if (Math.hypot(p.x - cx, p.y - cy) <= range) ctx.fillRect((p.x - 0.12) * cell, (p.y - 0.12) * cell, 0.24 * cell, 0.24 * cell);
  }
  ctx.fillStyle = 'rgba(232,237,244,.10)';
  ctx.strokeStyle = info.color;
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.arc(cx * cell, cy * cell, range * cell, 0, Math.PI * 2);
  ctx.fill();
  ctx.stroke();
}

function draw() {
  // The map keeps its shape and fills whatever room the panel leaves.
  const box = board.getBoundingClientRect(), ratio = window.devicePixelRatio || 1;
  const w = Math.floor(Math.min(box.width, (box.height * E.COLS) / E.ROWS));
  const cell = w / E.COLS;
  if (canvas.width !== Math.round(w * ratio)) {
    canvas.width = Math.round(w * ratio);
    canvas.height = Math.round(cell * E.ROWS * ratio);
    canvas.style.width = `${w}px`;
    canvas.style.height = `${cell * E.ROWS}px`;
  }
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  ctx.fillStyle = '#141a22';
  ctx.fillRect(0, 0, w, cell * E.ROWS);
  for (let y = 0; y < E.ROWS; y++)
    for (let x = 0; x < E.COLS; x++) {
      if (!E.canBuildOn(x, y)) continue;
      ctx.fillStyle = (x + y) % 2 ? '#27402f' : '#2b4634';
      ctx.fillRect(x * cell, y * cell, cell + 0.5, cell + 0.5);
    }
  const lane = (width: number, color: string) => {
    ctx.strokeStyle = color;
    ctx.lineWidth = width * cell;
    ctx.lineJoin = 'miter';
    ctx.lineCap = 'butt';
    ctx.beginPath();
    for (let d = 0; d <= E.PATH_LENGTH; d += 0.25) {
      const p = E.pointAt(d);
      d ? ctx.lineTo(p.x * cell, p.y * cell) : ctx.moveTo(p.x * cell, p.y * cell);
    }
    ctx.stroke();
  };
  lane(2, '#2a2620');
  lane(1, '#4a4034');
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.font = `600 ${cell * 0.7}px system-ui`;
  ctx.fillStyle = '#e8edf4';
  const start = E.pointAt(0), end = E.pointAt(E.PATH_LENGTH);
  ctx.fillText('VÀO', start.x * cell, (start.y - 0.6) * cell);
  ctx.fillText('RA', end.x * cell, (end.y - 0.6) * cell);
  if (!game) return;

  if (selected) {
    const t = E.towerAt(game, selected.x, selected.y);
    ctx.strokeStyle = '#e8edf4';
    ctx.lineWidth = 2;
    ctx.strokeRect(selected.x * cell + 1, selected.y * cell + 1, cell - 2, cell - 2);
    if (t) drawReach(t.kind, t.x, t.y, cell);
  }
  for (const t of game.towers) {
    const cx = (t.x + 0.5) * cell, cy = (t.y + 0.5) * cell;
    ctx.fillStyle = INFO[t.kind].color;
    ctx.beginPath();
    ctx.arc(cx, cy, cell * 0.48, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = '#11151c';
    ctx.font = `700 ${cell * 0.6}px system-ui`;
    ctx.fillText(INFO[t.kind].glyph, cx, cy - cell * 0.03);
    for (let i = 0; i <= t.tier; i++) ctx.fillRect(cx - cell * 0.28 + i * cell * 0.16, cy + cell * 0.22, cell * 0.1, cell * 0.1);
  }
  const armor = E.armorOf(game);
  for (const c of game.creeps) {
    const p = E.pointAt(c.dist);
    ctx.fillStyle = colorOf(c.boss ?? armor);
    ctx.beginPath();
    ctx.arc(p.x * cell, p.y * cell, cell * (c.boss ? 0.75 : 0.36), 0, Math.PI * 2);
    ctx.fill();
    if (c.boss) { ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke(); }
    ctx.fillStyle = '#000a';
    ctx.fillRect((p.x - 0.3) * cell, (p.y - 0.42) * cell, 0.6 * cell, 3);
    ctx.fillStyle = '#7ddc8a';
    ctx.fillRect((p.x - 0.3) * cell, (p.y - 0.42) * cell, 0.6 * cell * Math.max(0, c.hp / c.maxHp), 3);
  }
  ctx.lineWidth = 2;
  for (const s of game.shots) {
    ctx.strokeStyle = INFO[s.kind].color;
    ctx.beginPath();
    ctx.moveTo(s.x1 * cell, s.y1 * cell);
    ctx.lineTo(s.x2 * cell, s.y2 * cell);
    ctx.stroke();
    const splash = INFO[s.kind].splash;
    if (splash) {
      ctx.globalAlpha = 0.16;
      ctx.fillStyle = INFO[s.kind].color;
      ctx.beginPath();
      ctx.arc(s.x2 * cell, s.y2 * cell, (splash[1] / E.UNITS_PER_CELL) * cell, 0, Math.PI * 2);
      ctx.fill();
      ctx.globalAlpha = 1;
    }
  }

  // Placement preview, drawn last so it sits above towers and creeps.
  if (drag?.cell) {
    const { x, y } = drag.cell;
    const ok = canPlace(x, y) && game.gold >= E.tiersOf(drag.kind)[0].cost;
    if (ok) drawReach(drag.kind, x, y, cell);
    ctx.globalAlpha = 0.75;
    ctx.fillStyle = ok ? INFO[drag.kind].color : '#e5484d';
    ctx.fillRect(x * cell + 1, y * cell + 1, cell - 2, cell - 2);
    ctx.globalAlpha = 1;
    ctx.fillStyle = '#11151c';
    ctx.font = `700 ${cell * 0.55}px system-ui`;
    ctx.fillText(ok ? INFO[drag.kind].glyph : '✕', (x + 0.5) * cell, (y + 0.5) * cell);
  }
}

let last = performance.now();
let bank = 0;
function frame(now: number) {
  const STEP = 1 / 30;
  bank += Math.min((now - last) / 1000, 0.25); // a hidden tab does not fast-forward
  last = now;
  while (bank >= STEP) {
    if (game && !paused) for (let i = 0; i < speed; i++) E.step(game, STEP);
    bank -= STEP;
  }
  $('h-wave').textContent = game ? `${game.wave}/${RULES.waves}` : '–';
  $('h-lives').textContent = game ? String(game.lives) : '–';
  $('h-gold').textContent = game ? String(game.gold) : '–';
  $('h-rate').textContent = game ? `${Math.round(E.interestRate(game) * 100)}%` : '–';
  if (game && game.phase !== 'prep' && game.phase !== 'wave') { drag = null; armed = null; }
  canvas.style.touchAction = armed ? 'none' : 'manipulation';
  panel.classList.toggle('menu', !game || game.phase === 'pick'); // start and pick screens need more room than the in-game bar
  const html = panelHtml();
  // The palette is not rebuilt under a finger that is dragging from it.
  if (!drag && html !== shown) panel.innerHTML = shown = html;
  draw();
  requestAnimationFrame(frame);
}

// Keep the game in progress when a new version of the page is published.
type Saved = { game: E.Game | null; difficulty: Difficulty; leak: LeakRule; randomElements: boolean; randomWaves: boolean };
const hot = (window as unknown as { claude?: { hot?: { snapshot(f: () => Saved): void; data?: Saved } } }).claude?.hot;
hot?.snapshot(() => ({ game, difficulty, leak, randomElements, randomWaves }));
if (hot?.data?.game?.waiting) ({ game, difficulty, leak, randomElements, randomWaves } = hot.data);
requestAnimationFrame(frame);

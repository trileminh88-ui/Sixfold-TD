// Browser front end: draws the engine state and turns taps into commands. Art here is temporary.
import { CYCLE, DIFFICULTY, ELEMENTS, ELEMENT_INFO, LENGTHS, RULES, TRAIT_INFO, type Armor, type Attack, type Difficulty, type Element, type LeakRule, type Length, type Trait } from './data.ts';
import * as E from './engine.ts';
import { TOWERS, UPGRADES, upgradePrice } from './towers.ts';
import './style.css';

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
const canvas = $<HTMLCanvasElement>('c');
const board = $('board');
const ctx = canvas.getContext('2d')!;
const panel = $('panel');

type Lang = 'vi' | 'en';
type Setup = { difficulty: Difficulty; leak: LeakRule; length: Length; randomElements: boolean; randomWaves: boolean };
let lang: Lang = 'vi';
try { lang = localStorage.getItem('sixfold-lang') === 'en' ? 'en' : 'vi'; } catch { /* storage can be blocked */ }
const setup: Setup = { difficulty: 'normal', leak: 'remove', length: 'quick', randomElements: true, randomWaves: true };
let game: E.Game | null = null;
let selected: number | null = null; // uid of the tower tapped
let moving = false;
let speed = 1;
let paused = false;
let shown = '';
let armed: string | null = null; // tower picked from the build list, waiting to be placed
/** An ongoing press that previews a placement. `cell` is null when off the map. */
let drag: { id: string; pointer: number; cell: { x: number; y: number } | null; sx: number; sy: number; moved: boolean; fromList: boolean } | null = null;
const TOUCH_LIFT = 56; // px: the preview sits above the finger so it is not hidden

const T = (vi: string, en: string) => (lang === 'vi' ? vi : en);
const ROMAN = ['', 'I', 'II', 'III', 'IV', 'V'];
const GREY = '#b9c0cc';
const colorOf = (a: Armor | Attack) => (a === 'C' ? GREY : ELEMENT_INFO[a].color);
const elementName = (e: Element) => ELEMENT_INFO[e][lang];
const armorName = (a: Armor) => (a === 'C' ? T('Tổng hợp', 'Composite') : elementName(a));
const towerName = (id: string) => `${TOWERS[id][lang]}${Object.hasOwn(TOWERS, id.replace(/\d+$/, '2')) ? ` ${ROMAN[TOWERS[id].tier]}` : ''}`;
const dot = (color: string) => `<span class="dot" style="background:${color}"></span>`;
const dots = (id: string) => (TOWERS[id].elements.length ? TOWERS[id].elements.map((e) => dot(ELEMENT_INFO[e].color)).join('') : dot(GREY));
const btn = (act: string, label: string, opts: { off?: boolean; on?: boolean; cls?: string } = {}) =>
  `<button data-act="${act}" class="${opts.cls ?? ''}" ${opts.off ? 'disabled' : ''} ${opts.on === undefined ? '' : `aria-pressed="${opts.on}"`}>${label}</button>`;
const langButtons = () => btn('lang:vi', 'Tiếng Việt', { on: lang === 'vi' }) + btn('lang:en', 'English', { on: lang === 'en' });

function waveText(g: E.Game, wave: number) {
  const w = E.waveOf(g, wave);
  return `${T('giáp', 'armour')} ${armorName(w.armor)}${w.trait ? `, ${TRAIT_INFO[w.trait][lang].toLowerCase()}` : ''}`;
}

function counterHint(a: Armor) {
  if (a === 'C') return T('Đòn nguyên tố chỉ gây 80%.', 'Elemental attacks deal 80%.');
  const best = ELEMENTS.find((e) => CYCLE[e].beats === a)!;
  const bad = ELEMENTS.find((e) => CYCLE[e].weak === a)!;
  return `${elementName(best)} ×2, ${elementName(bad)} ×0${T(',', '.')}5.`;
}

function towerHtml(g: E.Game, t: E.Tower): string {
  const def = TOWERS[t.id];
  const splash = def.splash ? T(', nổ lan', ', splash') : '';
  let html = `<p>${dots(t.id)}<b>${towerName(t.id)}</b> · ${Math.round(def.dps)} ${T('sát thương/giây', 'damage/s')}${splash}. ${def.desc?.[lang] ?? ''}</p><div class="row">`;
  html += btn('close', '✕');
  html += btn('sell', `${T('Bán', 'Sell')} +${E.sellValue(g, t)}`);
  if (def.skill?.t === 'reload') html += btn('reload', `${T('Nạp đạn', 'Reload')} ${t.ammo}/${def.skill.shots}`, { off: t.ammo >= def.skill.shots });
  if (def.skill?.t === 'move') html += btn('move', t.moveWait > 0 ? T('Đang hồi', 'Cooling down') : moving ? T('Chạm ô muốn tới', 'Tap a new cell') : T('Di chuyển', 'Move'), { off: t.moveWait > 0, on: moving });
  html += '</div><div class="row">';
  for (const o of E.optionsFor(g, t.id)) {
    const need = o.missing.map((m) => `${elementName(m.element)} ${m.level}`).join(', ');
    html += btn(`up:${o.id}`, `${dots(o.id)}${towerName(o.id)} ${o.price}${need ? `<small> · ${T('cần', 'needs')} ${need}</small>` : ''}`, { off: !!need || g.gold < o.price });
  }
  return `${html}</div>`;
}

function buildHtml(g: E.Game): string {
  const ids = UPGRADES[''].filter((id) => E.unlocked(g, id));
  let html = `<div class="row">${ids.map((id) => {
    const cost = upgradePrice('', id);
    return `<button data-tower="${id}" aria-pressed="${armed === id}" ${g.gold < cost ? 'disabled' : ''}>${dots(id)}${towerName(id)} ${cost}</button>`;
  }).join('')}</div>`;
  if (armed) html += `<p><b>${towerName(armed)}</b>: ${TOWERS[armed].desc?.[lang] ?? ''} ${T('Chạm ô để xây, xây liên tiếp được. Chạm lại tên trụ để thôi.', 'Tap cells to build, one after another. Tap the tower name again to stop.')}</p>`;
  else if (!g.waiting.length) html += `<p>${T('Chọn trụ rồi chạm ô để xây. Chạm trụ đã xây để nâng cấp.', 'Pick a tower, then tap a cell. Tap a built tower to upgrade it.')}${g.lastInterest ? ` ${T('Lãi vừa nhận', 'Interest received')}: ${g.lastInterest}.` : ''}</p>`;
  return html;
}

function panelHtml(): string {
  const g = game;
  if (!g) {
    return `<h2>Sixfold TD</h2><div class="row">${langButtons()}</div>
      <p>${T('Độ dài', 'Length')}</p><div class="row">${(Object.keys(LENGTHS) as Length[]).map((l) => btn(`len:${l}`, LENGTHS[l][lang], { on: l === setup.length })).join('')}</div>
      <p>${T('Độ khó', 'Difficulty')}</p><div class="row">${(Object.keys(DIFFICULTY) as Difficulty[]).map((d) => btn(`diff:${d}`, DIFFICULTY[d][lang], { on: d === setup.difficulty })).join('')}</div>
      <p>${T('Quái đi hết đường thì mất 1 mạng và…', 'A creep that gets through costs 1 life and…')}</p><div class="row">${btn('leak:remove', T('biến mất', 'is gone'), { on: setup.leak === 'remove' })}${btn('leak:loop', T('đi lại từ đầu', 'walks again'), { on: setup.leak === 'loop' })}</div>
      <p>${T('Nguyên tố', 'Elements')}</p><div class="row">${btn('el:random', T('ngẫu nhiên', 'random'), { on: setup.randomElements })}${btn('el:pick', T('tự chọn', 'pick'), { on: !setup.randomElements })}</div>
      <p>${T('Thứ tự đợt', 'Wave order')}</p><div class="row">${btn('order:random', T('ngẫu nhiên', 'random'), { on: setup.randomWaves })}${btn('order:fixed', T('cố định', 'fixed'), { on: !setup.randomWaves })}</div>
      <div class="row">${btn('new', T('Bắt đầu', 'Start'), { cls: 'go' })}</div>`;
  }
  if (g.phase === 'won' || g.phase === 'lost') {
    return `<h2>${g.phase === 'won' ? T('Thắng!', 'Victory!') : T('Thua', 'Defeat')}</h2><p>${T('Đợt', 'Wave')} ${g.wave}/${E.totalWaves(g)}, ${T('còn', 'with')} ${g.lives} ${T('mạng', 'lives')}.</p><div class="row">${btn('menu', T('Ván mới', 'New game'), { cls: 'go' })}</div>`;
  }
  if (g.phase === 'pick') {
    return `<h2>${T('Chọn 1: thêm cấp nguyên tố hoặc tăng lãi', 'Pick one: an element level or more interest')}</h2>
      <p>${T('Hạ hộ vệ nguyên tố mới được cấp.', 'Kill its guardian to earn the level.')} ${T('Đợt', 'Wave')} ${g.wave}: ${waveText(g, g.wave)}.</p><div class="row">${ELEMENTS.map((e) =>
        btn(`pick:${e}`, `${dot(ELEMENT_INFO[e].color)}${elementName(e)} ${E.pledged(g, e)}→${Math.min(E.pledged(g, e) + 1, RULES.maxElementLevel)}`, { off: E.pledged(g, e) >= RULES.maxElementLevel })).join('')}${btn('pick:interest', T('Lãi +2%', 'Interest +2%'))}</div>`;
  }

  const armor = E.armorOf(g);
  const tower = g.towers.find((t) => t.uid === selected);
  const boss = g.creeps.find((c) => c.boss)?.boss;
  const hasElement = !!boss || g.waiting.length > 0 || ELEMENTS.some((e) => g.levels[e] > 0);
  const news = [
    boss ? `<b>${T(`Hộ vệ ${elementName(boss)} đang đi: hạ để nhận cấp.`, `The ${elementName(boss)} guardian is out: kill it to earn the level.`)}</b>` : '',
    g.config.randomElements && g.phase === 'prep' && g.wave > 1 && (g.wave - 1) % RULES.pickEvery === 0 && g.lastSummon === 'interest' ? `<b>${T('Được tăng lãi.', 'Interest went up.')}</b>` : '',
    g.wave === 1 ? `<b>${T(`Nguyên tố đầu tiên sau đợt ${RULES.pickEvery}.`, `First element after wave ${RULES.pickEvery}.`)}</b>` : '',
    `${T('Đợt', 'Wave')} ${g.wave}: ${waveText(g, g.wave)}.`,
    hasElement ? counterHint(armor) : '',
    g.wave < E.totalWaves(g) ? `${T('Đợt sau', 'Next')}: ${waveText(g, g.wave + 1)}.` : '',
  ].filter(Boolean).join(' ');
  // With a tower selected, its details take the place of the wave hint so the buttons stay on screen.
  // In the opening, gold left unspent is the usual way to lose.
  const spare = Math.floor(g.gold / upgradePrice('', 'arrow1'));
  const remind = g.phase === 'prep' && g.wave <= RULES.earlyHp.length && spare > 0
    ? `<p class="warn">${T(`Còn ${g.gold} vàng, đủ ${spare} trụ Cung. Xây thêm rồi hãy gọi đợt.`, `${g.gold} gold left, enough for ${spare} Arrow towers. Build before calling the wave.`)}</p>` : '';
  let html = `${tower ? '' : `${remind}<p>${dot(colorOf(armor))}${news}</p>`}<div class="row">`;
  if (g.phase === 'prep') html += btn('start', `${T('Gọi đợt', 'Call wave')} ${g.wave}`, { cls: 'go' });
  if (E.active(g)) html += btn('pause', paused ? T('Tiếp tục', 'Resume') : T('Tạm dừng', 'Pause'));
  html += [...new Set(g.waiting)].map((x) => btn(`call:${x}`, `${dot(ELEMENT_INFO[x].color)}${T('Gọi hộ vệ', 'Summon guardian')} ${elementName(x)}`)).join('');
  html += [1, 2, 4].map((s) => btn(`speed:${s}`, `${s}×`, { on: speed === s })).join('') + btn('menu', T('Thoát', 'Quit')) + '</div>';
  return html + (tower ? towerHtml(g, tower) : buildHtml(g));
}

const deselect = () => { selected = null; moving = false; };

panel.addEventListener('click', (ev) => {
  const el = (ev.target as HTMLElement).closest('button');
  if (!el) return;
  if (el.dataset.tower) {
    // Pointer presses are handled below; this covers the keyboard.
    if (ev.detail === 0) arm(el.dataset.tower);
    return;
  }
  const [act, arg] = el.dataset.act!.split(':');
  const g = game;
  if (act === 'lang') {
    lang = arg as Lang;
    try { localStorage.setItem('sixfold-lang', lang); } catch { /* not kept */ }
  } else if (act === 'len') setup.length = arg as Length;
  else if (act === 'diff') setup.difficulty = arg as Difficulty;
  else if (act === 'leak') setup.leak = arg as LeakRule;
  else if (act === 'el') setup.randomElements = arg === 'random';
  else if (act === 'order') setup.randomWaves = arg === 'random';
  else if (act === 'new') { game = E.createGame({ ...setup, seed: Math.floor(Math.random() * 2 ** 31) }); deselect(); armed = null; paused = false; }
  else if (act === 'menu') { game = null; deselect(); armed = null; }
  else if (act === 'speed') speed = Number(arg);
  else if (act === 'pause') paused = !paused;
  else if (act === 'close') deselect();
  else if (act === 'move') moving = !moving;
  else if (!g) return;
  else if (act === 'pick') E.apply(g, { t: 'pick', choice: arg as Element | 'interest' });
  else if (act === 'start') { paused = false; E.apply(g, { t: 'start' }); }
  else if (act === 'call') { paused = false; E.apply(g, { t: 'call', element: arg as Element }); }
  else if (selected !== null && act === 'up') E.apply(g, { t: 'upgrade', uid: selected, id: arg });
  else if (selected !== null && act === 'sell') { E.apply(g, { t: 'sell', uid: selected }); deselect(); }
  else if (selected !== null && act === 'reload') E.apply(g, { t: 'reload', uid: selected });
});

function arm(id: string) {
  armed = armed === id ? null : id;
  deselect();
}

function cellAt(ev: PointerEvent, lifted = true) {
  const r = canvas.getBoundingClientRect();
  const lift = lifted && ev.pointerType === 'touch' ? TOUCH_LIFT : 0;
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
    if (t.ghost) continue;
    const away = Math.hypot(t.x + 0.5 - px, t.y + 0.5 - py);
    if (away <= bestAway) { best = t; bestAway = away; }
  }
  return best;
}

function startDrag(ev: PointerEvent, id: string, fromList: boolean) {
  // Touch pointers are captured by the pressed element; release so moves reach the window.
  const el = ev.target as HTMLElement;
  if (el.hasPointerCapture?.(ev.pointerId)) el.releasePointerCapture(ev.pointerId);
  drag = { id, pointer: ev.pointerId, cell: fromList ? null : cellAt(ev, false), sx: ev.clientX, sy: ev.clientY, moved: false, fromList };
}

panel.addEventListener('pointerdown', (ev) => {
  const el = (ev.target as HTMLElement).closest('button');
  if (el?.dataset.tower && !el.disabled && !drag) startDrag(ev, el.dataset.tower, true);
});

canvas.addEventListener('pointerdown', (ev) => {
  if (!game || drag || (game.phase !== 'prep' && game.phase !== 'wave')) return;
  if (moving && selected !== null) {
    const to = cellAt(ev, false);
    if (to && E.apply(game, { t: 'move', uid: selected, ...to })) { moving = false; return; }
  }
  // While placing, only a press right on a tower selects it; otherwise its neighbours could not be filled.
  const at = cellAt(ev, false);
  const tower = armed ? at && E.towerAt(game, at.x, at.y) : towerNear(ev);
  if (tower) {
    armed = null;
    moving = false;
    selected = selected === tower.uid ? null : tower.uid;
  } else if (armed) startDrag(ev, armed, false);
  else deselect();
});

window.addEventListener('pointermove', (ev) => {
  if (!drag || ev.pointerId !== drag.pointer) return;
  if (Math.hypot(ev.clientX - drag.sx, ev.clientY - drag.sy) > (ev.pointerType === 'touch' ? 14 : 8)) drag.moved = true;
  // A press on the build list shows nothing until it has really moved.
  if (drag.moved) deselect();
  // a tap builds where it lands; only a real drag lifts the preview above the finger
  if (!drag.fromList || drag.moved) drag.cell = cellAt(ev, drag.moved);
});

window.addEventListener('pointerup', (ev) => {
  if (!drag || ev.pointerId !== drag.pointer) return;
  const d = drag;
  drag = null;
  if (d.fromList && !d.moved) return arm(d.id);
  const cell = cellAt(ev, d.moved);
  if (game && cell && E.apply(game, { t: 'build', ...cell, id: d.id })) {
    // the tower stays picked so that the next tap builds another, as long as there is gold for it
    armed = game.gold >= upgradePrice('', d.id) ? d.id : null;
    deselect();
  }
});
window.addEventListener('pointercancel', (ev) => { if (drag?.pointer === ev.pointerId) drag = null; });

/** The one circle shown for a tower is its range; the dots are the stretch of path it can hit. */
function drawReach(id: string, x: number, y: number, cell: number) {
  const cx = x + 0.5, cy = y + 0.5, range = E.rangeOf(id);
  ctx.fillStyle = 'rgba(232,237,244,.22)';
  for (let d = 0; d <= E.PATH_LENGTH; d += 0.25) {
    const p = E.pointAt(d);
    if (Math.hypot(p.x - cx, p.y - cy) <= range) ctx.fillRect((p.x - 0.12) * cell, (p.y - 0.12) * cell, 0.24 * cell, 0.24 * cell);
  }
  ctx.fillStyle = 'rgba(232,237,244,.10)';
  ctx.strokeStyle = colorOf(TOWERS[id].attack);
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.arc(cx * cell, cy * cell, range * cell, 0, Math.PI * 2);
  ctx.fill();
  ctx.stroke();
}

const disc = (x: number, y: number, r: number, color: string, from = 0, to = Math.PI * 2) => {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.arc(x, y, r, from, to);
  ctx.fill();
};

/** Temporary shapes: one slice per element, a letter for the name, one mark per tier. */
function drawTower(t: E.Tower, cell: number) {
  const def = TOWERS[t.id], cx = (t.x + 0.5) * cell, cy = (t.y + 0.5) * cell;
  ctx.globalAlpha = t.ghost ? 0.5 : 1;
  const colors = def.elements.length ? def.elements.map((e) => ELEMENT_INFO[e].color) : [GREY];
  colors.forEach((color, i) => disc(cx, cy, cell * 0.48, color, (i / colors.length - 0.25) * Math.PI * 2, ((i + 1) / colors.length - 0.25) * Math.PI * 2));
  ctx.fillStyle = '#11151c';
  ctx.font = `700 ${cell * 0.55}px system-ui`;
  ctx.fillText(def[lang][0], cx, cy - cell * 0.03);
  for (let i = 0; i < def.tier; i++) ctx.fillRect(cx - cell * 0.28 + i * cell * 0.13, cy + cell * 0.24, cell * 0.09, cell * 0.09);
  ctx.globalAlpha = 1;
  if (t.damage || t.speed) { ctx.strokeStyle = '#fff8'; ctx.lineWidth = 1; ctx.strokeRect(t.x * cell + 1, t.y * cell + 1, cell - 2, cell - 2); }
}

const TRAIT_MARK: Record<Trait, string> = { revive: '+', shield: '', fast: '»', heal: '♥', decoy: '?' };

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
  ctx.fillText(T('VÀO', 'IN'), start.x * cell, (start.y - 0.6) * cell);
  ctx.fillText(T('RA', 'OUT'), end.x * cell, (end.y - 0.6) * cell);
  if (!game) return;

  for (const z of game.zones) {
    if (z.t !== 'tornado') continue;
    ctx.globalAlpha = 0.14;
    disc(z.x * cell, z.y * cell, (z.radius / E.UNITS_PER_CELL) * cell, colorOf(z.attack));
    ctx.globalAlpha = 1;
  }
  const chosen = game.towers.find((t) => t.uid === selected);
  if (chosen) {
    ctx.strokeStyle = '#e8edf4';
    ctx.lineWidth = 2;
    ctx.strokeRect(chosen.x * cell + 1, chosen.y * cell + 1, cell - 2, cell - 2);
    drawReach(chosen.id, chosen.x, chosen.y, cell);
  }
  for (const t of game.towers) drawTower(t, cell);
  const armor = E.armorOf(game), trait = E.waveOf(game).trait;
  for (const c of game.creeps) {
    const p = E.pointAt(c.dist), r = cell * (c.boss ? 0.75 : 0.36);
    ctx.globalAlpha = c.decoy ? 0.45 : 1;
    disc(p.x * cell, p.y * cell, r, colorOf(c.boss ?? armor));
    if (c.boss || c.immune > game.ticks) {
      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(p.x * cell, p.y * cell, r + (c.immune > game.ticks ? 2 : 0), 0, Math.PI * 2);
      ctx.stroke();
    }
    if (!c.boss && trait && TRAIT_MARK[trait]) {
      ctx.fillStyle = '#11151c';
      ctx.font = `700 ${cell * 0.5}px system-ui`;
      ctx.fillText(TRAIT_MARK[trait], p.x * cell, p.y * cell);
    }
    ctx.fillStyle = '#000a';
    ctx.fillRect((p.x - 0.3) * cell, (p.y - 0.42) * cell, 0.6 * cell, 3);
    ctx.fillStyle = '#7ddc8a';
    ctx.fillRect((p.x - 0.3) * cell, (p.y - 0.42) * cell, 0.6 * cell * Math.max(0, Math.min(1, c.hp / c.maxHp)), 3);
    ctx.globalAlpha = 1;
  }
  for (const f of game.fx) {
    ctx.strokeStyle = colorOf(f.attack);
    if (f.kind === 'ring') {
      ctx.globalAlpha = 0.16;
      disc(f.x1 * cell, f.y1 * cell, f.r * cell, colorOf(f.attack));
      ctx.globalAlpha = 1;
      continue;
    }
    ctx.globalAlpha = f.kind === 'line' ? 0.5 : 1;
    ctx.lineWidth = f.kind === 'line' ? Math.max(2, f.r * cell) : 2;
    ctx.beginPath();
    ctx.moveTo(f.x1 * cell, f.y1 * cell);
    ctx.lineTo(f.x2 * cell, f.y2 * cell);
    ctx.stroke();
    ctx.globalAlpha = 1;
  }

  // Placement preview, drawn last so it sits above towers and creeps.
  if (drag?.cell) {
    const { x, y } = drag.cell;
    const ok = canPlace(x, y) && game.gold >= upgradePrice('', drag.id);
    if (ok) drawReach(drag.id, x, y, cell);
    ctx.globalAlpha = 0.75;
    ctx.fillStyle = ok ? colorOf(TOWERS[drag.id].attack) : '#e5484d';
    ctx.fillRect(x * cell + 1, y * cell + 1, cell - 2, cell - 2);
    ctx.globalAlpha = 1;
    ctx.fillStyle = '#11151c';
    ctx.font = `700 ${cell * 0.55}px system-ui`;
    ctx.fillText(ok ? TOWERS[drag.id][lang][0] : '✕', (x + 0.5) * cell, (y + 0.5) * cell);
  }
}

let last = performance.now();
let bank = 0;
function frame(now: number) {
  bank += Math.min((now - last) / 1000, 0.25); // a hidden tab does not fast-forward
  last = now;
  while (bank >= RULES.tick) {
    if (game && !paused) for (let i = 0; i < speed; i++) E.step(game);
    bank -= RULES.tick;
  }
  document.documentElement.lang = lang;
  $('l-wave').textContent = T('Đợt', 'Wave');
  $('l-lives').textContent = T('Mạng', 'Lives');
  $('l-gold').textContent = T('Vàng', 'Gold');
  $('l-rate').textContent = T('Lãi/đợt', 'Interest');
  $('h-wave').textContent = game ? `${game.wave}/${E.totalWaves(game)}` : '–';
  $('h-lives').textContent = game ? String(game.lives) : '–';
  $('h-gold').textContent = game ? String(game.gold) : '–';
  $('h-rate').textContent = game ? `${Math.round(E.interestRate(game) * 100)}%` : '–';
  if (game && game.phase !== 'prep' && game.phase !== 'wave') { drag = null; armed = null; deselect(); }
  canvas.style.touchAction = armed || moving ? 'none' : 'manipulation';
  panel.classList.toggle('menu', !game || game.phase === 'pick'); // start and pick screens need more room than the in-game bar
  const html = panelHtml();
  // The list is not rebuilt under a finger that is dragging from it.
  if (!drag && html !== shown) panel.innerHTML = shown = html;
  draw();
  requestAnimationFrame(frame);
}

// Keep the game in progress when a new version of the page is published.
type Saved = { game: E.Game | null; setup: Setup };
const hot = (window as unknown as { claude?: { hot?: { snapshot(f: () => Saved): void; data?: Saved } } }).claude?.hot;
hot?.snapshot(() => ({ game, setup }));
if (hot?.data?.game?.config) { game = hot.data.game; Object.assign(setup, hot.data.setup); }
requestAnimationFrame(frame);

/// <reference types="vite/client" />
// Browser front end: draws the engine state and turns taps into commands. Art here is temporary.
import { mark, type Mark } from './marks';
import { COUNTDOWN_MS } from '../server/room.ts';
import { CYCLE, DIFFICULTY, ELEMENTS, ELEMENT_INFO, LENGTHS, RULES, TRAIT_INFO, type Armor, type Attack, type Difficulty, type Element, type LeakRule, type Length, type Trait } from './data.ts';
import * as E from './engine.ts';
import * as MP from './race.ts';
import { CALIBRATION, TOWERS, UPGRADES, lineOf, upgradePrice } from './towers.ts';
import { familyOf, isBig, type BanMode } from './bans.ts';
import { clampView, onBoard, pinched, resetView, view, type Point, type View } from './zoom.ts';
import { drawAura, drawBuff, drawCreeps, drawHeart, drawMotes, drawOrbs, drawPips, drawPosed, drawRipple, drawShots, drawUpgrade, resetAnim, seeAttack, upgradeHop } from './anim.ts';
import { ambience, play, setSound, soundOn, unlock } from './sound.ts';
import { MAP_ART, drawWater, drawLand, landReady, waterFrame, SKY_CELLS } from './board.ts';
import './style.css';
import belowUrl from './map/below.webp';
import iconL from './icons/el-light.png';
import iconD from './icons/el-dark.png';
import iconW from './icons/el-water.png';
import iconF from './icons/el-fire.png';
import iconN from './icons/el-nature.png';
import iconE from './icons/el-earth.png';

const ICON: Record<Element, string> = { L: iconL, D: iconD, W: iconW, F: iconF, N: iconN, E: iconE };

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
const canvas = $<HTMLCanvasElement>('c');
const app = $('app');
const ctx = canvas.getContext('2d')!;
const ui = { top: $('top'), dock: $('dock'), sheet: $('sheet'), screen: $('screen') };

type Lang = 'vi' | 'en';
type Setup = { difficulty: Difficulty; leak: LeakRule; length: Length; randomElements: boolean; randomWaves: boolean };
let lang: Lang = 'vi';
try { lang = localStorage.getItem('sixfold-lang') === 'en' ? 'en' : 'vi'; } catch { /* storage can be blocked */ }
const setup: Setup = { difficulty: 'normal', leak: 'remove', length: 'quick', randomElements: true, randomWaves: true };
try { Object.assign(setup, JSON.parse(localStorage.getItem('sixfold-setup') ?? '{}')); } catch { /* nothing kept */ }
let custom = false; // the setup page's folded options
let callAsked = false; // the early-wave "you still have gold" question
let game: E.Game | null = null;
let selected: number | null = null; // uid of the tower tapped
let moving = false;
let speed = 1;
let paused = false;
let armed: string | null = null; // tower picked from the build list, waiting to be placed
let noted: { id: string | null; until: number } = { id: null, until: 0 };
/** An ongoing press that previews a placement. `cell` is null when off the map. */
let drag: { id: string; pointer: number; cell: { x: number; y: number } | null; sx: number; sy: number; moved: boolean; fromList: boolean } | null = null;
const EARLY_ASK_WAVES = 3, EARLY_ASK_GOLD = 50;
const TOUCH_LIFT = 56; // px: the preview sits above the finger so it is not hidden

const T = (vi: string, en: string) => (lang === 'vi' ? vi : en);
const ROMAN = ['', 'I', 'II', 'III', 'IV', 'V'];
const GREY = '#b9c0cc';
const colorOf = (a: Armor | Attack) => (a === 'C' ? GREY : ELEMENT_INFO[a].color);
const elementName = (e: Element) => ELEMENT_INFO[e][lang];
const armorName = (a: Armor) => (a === 'C' ? T('Tổng hợp', 'Composite') : elementName(a));
const towerName = (id: string) => `${TOWERS[id][lang]}${Object.hasOwn(TOWERS, id.replace(/\d+$/, '2')) ? ` ${ROMAN[TOWERS[id].tier]}` : ''}`;
const dot = (color: string) => `<span class="dot" style="background:${color}"></span>`;
/** Names that fit one HUD cell; the card behind it keeps the full wording. */
const TRAIT_SHORT: Record<Trait, [string, string]> = {
  revive: ['Hồi sinh', 'Revives'], shield: ['Bật khiên', 'Shields'], fast: ['Tăng tốc', 'Speeds up'], heal: ['Hồi máu bầy', 'Heals pack'], decoy: ['Phân thân', 'Copies'],
};
const mk = (m: Mark) => mark(m, lang === 'vi');
const icon = (e: Element) => `<img class="el" src="${ICON[e]}" alt="${elementName(e)}">`;
const icons = (id: string) => TOWERS[id].elements.map(icon).join('');
const below = Object.assign(new Image(), { src: belowUrl });
// The board is painted in three layers, so that a frame only pays for what moved: water (7 times a second),
// the land over it (when the screen changes size), and on top of both the towers, creeps and effects.
const layer = () => {
  const el = document.createElement('canvas');
  el.setAttribute('aria-hidden', 'true');
  el.style.pointerEvents = 'none';
  canvas.before(el);
  return { el, ctx: el.getContext('2d')!, key: '' };
};
const waterLayer = layer(), landLayer = layer();
const SPRITE_FILES = import.meta.glob<string>('./sprites/*.png', { eager: true, query: '?inline', import: 'default' });
/** Drawn art has three forms for single and dual towers, two for triples, and a fifth for pure towers.
 *  Level 4 reuses form 3 (with the flag). */
function spriteUrl(id: string): string | undefined {
  const line = id.replace(/\d+$/, ''), n = Number(id.slice(line.length));
  const base = /^(arrow|cannon|periodic)/.exec(id)?.[0]; // one drawing for every level
  if (base) return SPRITE_FILES[`./sprites/${base}.png`];
  return SPRITE_FILES[`./sprites/${line}${n}.png`] ?? SPRITE_FILES[`./sprites/${line}${Math.min(n, 3)}.png`];
}
const images = new Map<string, HTMLImageElement>();
function sprite(id: string) {
  const url = spriteUrl(id);
  if (!url) return undefined;
  let img = images.get(url);
  if (!img) { img = new Image(); img.src = url; images.set(url, img); }
  return img.complete ? img : undefined;
}

/** A clone wears its original's picture washed in purple. */
const washed = new Map<HTMLImageElement, HTMLImageElement>();
function cloneArt(img: HTMLImageElement) {
  let out = washed.get(img);
  if (!out) {
    const c = Object.assign(document.createElement('canvas'), { width: img.naturalWidth, height: img.naturalHeight });
    const x = c.getContext('2d')!;
    x.drawImage(img, 0, 0);
    x.globalCompositeOperation = 'source-atop';
    x.fillStyle = '#a45cff8c';
    x.fillRect(0, 0, c.width, c.height);
    out = Object.assign(c, { naturalWidth: c.width, naturalHeight: c.height }) as unknown as HTMLImageElement;
    washed.set(img, out);
  }
  return out;
}
const CLONE_SIZE = 0.75; // as in the original

/** The tower's picture. A tower with no picture shows a disc with its first letter. */
function badge(id: string) {
  const url = spriteUrl(id);
  if (url) return `<img class="art" src="${url}" alt="">`;
  const colors = TOWERS[id].elements.length ? TOWERS[id].elements.map((e) => ELEMENT_INFO[e].color) : [GREY];
  const slices = colors.map((c, i) => `${c} ${(i / colors.length) * 360}deg ${((i + 1) / colors.length) * 360}deg`).join(',');
  return `<span class="badge" style="background:conic-gradient(${slices})">${TOWERS[id][lang][0]}</span>`;
}
const btn = (act: string, label: string, opts: { off?: boolean; on?: boolean; cls?: string } = {}) =>
  `<button data-act="${act}" class="${opts.cls ?? ''}" ${opts.off ? 'disabled' : ''} ${opts.on === undefined ? '' : `aria-pressed="${opts.on}"`}>${label}</button>`;
const langButtons = () => btn('lang:vi', 'Tiếng Việt', { on: lang === 'vi' }) + btn('lang:en', 'English', { on: lang === 'en' });

// ---- What is open on screen ----
let building = false; // the build tray
let help = false;
let helpTab: 'guide' | 'towers' = 'guide';
let lobbyHelp = false; // the "?" page over the screens outside a match
let guide: 'how' | 'towers' | null = null; // the guidebook, opened from the first screen and the lobby
let guidePage = 0;
let opened: string[] = []; // towers opened in the guide's tree, newest last
let finding: Element[] = []; // elements picked in the tower guide, oldest first
let info: 'now' | 'next' | null = null; // the wave explanation card
let choice: string | null = null; // upgrade highlighted in the tree
let boughtAt = 0; // when the button last upgraded
let tappedAt = 0; // when a branch was last tapped, to tell a double tap
const DOUBLE_TAP = 500;
let quitAsked = false;
let sellAsked = false;
let leftHand = false;
try { leftHand = localStorage.getItem('sixfold-side') === 'left'; } catch { /* storage can be blocked */ }
let toast: { title: string; text: string; until: number } | null = null;
const told = new Set<string>(); // notices already shown this game

const tint = (e: Element) => `<b style="color:${ELEMENT_INFO[e].color}">${icon(e)} ${elementName(e)}</b>`;
/** What the match added up to: gold, time, kills, towers, elements and the three towers that did the most damage. */
function recap(g: E.Game) {
  const line = (label: string, value: string) => `<li class="sx-item"><span class="sx-grow">${label}</span><small>${value}</small></li>`;
  const secs = Math.round(g.ticks * RULES.tick);
  const owned = ELEMENTS.filter((e) => g.levels[e]).map((e) => `${icon(e)} ${g.levels[e]}`).join(' &nbsp;');
  const top = Object.entries(g.dealt).filter(([id]) => TOWERS[id] ?? TOWERS[`${id}1`]).sort((a, b) => b[1] - a[1]).slice(0, 3);
  const all = Object.values(g.dealt).reduce((a, b) => a + b, 0);
  const best = top.map(([id, done]) => {
    const key = TOWERS[id] ? id : `${id}1`;
    return `<li class="sx-item">${badge(key)}<span class="sx-grow">${TOWERS[key][lang]}</span><small>${Math.round((done / all) * 100)}%</small></li>`;
  }).join('');
  return `<ol class="sx-board recap">${line(T('Vàng còn lại', 'Gold left'), `${mk('gold')}${g.gold}`)}${line(T('Thời gian đánh', 'Battle time'), `${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, '0')}`)}${line(T('Quái đã hạ', 'Creeps killed'), String(g.kills))}${line(T('Số trụ', 'Towers'), String(g.towers.filter((t) => !t.ghost).length))}${owned ? line(T('Nguyên tố', 'Elements'), owned) : ''}</ol>
    ${best ? `<h2>${T('Trụ mạnh nhất', 'Top towers')}</h2><ol class="sx-board recap">${best}</ol>` : ''}`;
}

const armorTag = (a: Armor) => (a === 'C' ? `<b>${T('Giáp', 'Armour')} ${armorName(a)}</b>` : `<b style="color:${ELEMENT_INFO[a].color}">${icon(a)} ${T(`Giáp ${elementName(a)}`, `${elementName(a)} armour`)}</b>`);

/** Which elements hit this armour harder or softer. The rest deal normal damage. */
function damageLine(a: Armor) {
  if (a === 'C') return `<span class="nowrap">${T('Nguyên tố', 'Elements')} ×${lang === 'vi' ? '0,8' : '0.8'}</span>`;
  return ELEMENTS.map((e) => [e, E.multiplier(e, a)] as const).filter(([, m]) => m !== 1).sort((p, q) => q[1] - p[1])
    .map(([e, m]) => `<span class="nowrap">${icon(e)}×${m.toLocaleString(lang === 'vi' ? 'vi-VN' : 'en-US')}</span>`).join(' ');
}

/** Armour means nothing to a player who has no element yet. */
const hasElement = (g: E.Game) => ELEMENTS.some((e) => E.pledged(g, e) > 0);
const armorShort = (a: Armor) => `${mk('armor')}${a === 'C' ? '' : icon(a)}`;
const plain = () => T('Quái thường', 'Normal creeps');

function infoHtml(g: E.Game, wave: number) {
  const w = E.waveOf(g, wave), trait = w.trait ? TRAIT_INFO[w.trait] : null;
  return `<div class="card"><h3>${T('Đợt', 'Wave')} ${wave}${trait ? `: ${trait[lang]}` : ''}</h3>${trait ? `<p>${trait.help[lang]}</p>` : ''}${hasElement(g) ? `<p>${armorTag(w.armor)}. ${T('Sát thương', 'Damage')}: ${damageLine(w.armor)}</p>` : trait ? '' : `<p>${plain()}.</p>`}</div>`;
}

/** The elements a board holds, or the wave its first one comes; shown on one's own board and a watched one. */
function ownHtml(g: E.Game) {
  return hasElement(g)
    ? `<span class="cell own" role="group" aria-label="${T('Nguyên tố đang sở hữu', 'Elements owned')}">${ELEMENTS.map((e) => `<i class="${g.levels[e] ? '' : 'none'}">${icon(e)}<b>${g.levels[e] || '–'}</b></i>`).join('')}</span>`
    : `<span class="cell"><small>${T('Hệ sau', 'Element after')}</small><b>${mk('wave')}${Math.ceil(g.wave / RULES.pickEvery) * RULES.pickEvery}</b></span>`;
}

function topHtml(g: E.Game) {
  const w = E.waveOf(g), next = g.wave < E.totalWaves(g) ? E.waveOf(g, g.wave + 1) : null;
  const know = hasElement(g);
  const own = ownHtml(g);
  const due = E.interestDue(g), rate = Math.round(E.interestRate(g) * 100);
  const counts = `<span class="cell top"><b class="gold">${mk('wave')}${g.wave}/${E.totalWaves(g)}</b></span>
    <span class="cell top"><b>${mk('lives')}${g.lives}</b></span>
    <span class="cell top money"><b>${mk('gold')}${g.gold}</b><small${due.capped ? ' class="capped"' : ''} aria-label="${T('lãi', 'interest')} ${rate}%, +${due.amount}${due.capped ? T(', tối đa', ', at the limit') : ''}">${rate}% (${mk('gold')}+${due.amount})</small></span>
    <button data-act="help" class="cell help" aria-label="${T('Cách chơi', 'How to play')}" aria-pressed="${help}">?</button>`;
  const trait = (t?: Trait) => (t ? T(...TRAIT_SHORT[t]) : '');
  const armorWord = (a: Armor) => armorName(a);
  const now = `<button data-act="info:now" class="cell now"${know ? ` style="border-color:${colorOf(w.armor)}"` : ''}>${know
    ? `<small>${armorShort(w.armor)} ${trait(w.trait) || armorWord(w.armor)}</small><span class="dmg">${damageLine(w.armor)}</span>`
    : `<small>${T('Đợt này', 'This wave')} ⓘ</small><b>${trait(w.trait) || plain()}</b>`}</button>`;
  const later = next ? `<button data-act="info:next" class="cell next"><small>${T('Tiếp', 'Next')} ${mk('wave')}${g.wave + 1}</small><b>${know ? (next.trait ? `${next.armor === 'C' ? '' : icon(next.armor)}${trait(next.trait)}` : `${armorShort(next.armor)} ${armorWord(next.armor)}`) : trait(next.trait) || plain()}</b></button>` : '<span></span>';
  const heard = g.config.race ? MP.notice(performance.now()) : undefined;
  const newsLine = heard ? MP.newsHtml(T, badge(heard.id), towerName(heard.id).replace(/ I$/, '')) : '';
  const rest = `${newsLine}
    ${info && (info === 'now' || next) ? infoHtml(g, g.wave + (info === 'next' ? 1 : 0)) : toast ? `<div class="card toast"><h3>${toast.title}</h3><p>${toast.text}</p></div>` : ''}`;
  // Equal cells on one grid. A phone shows mine on top, then elements and the two waves.
  if (!isWide()) return `<div class="hud strip">${counts}${own}${now}${later}</div>${rest}${noteHtml()}${unzoomHtml()}`;
  return `<div class="chips hud">${counts}</div><div class="side-head">${own}<div class="strip">${now}${later}</div>${rest}${noteHtml()}</div>${unzoomHtml()}`;
}

/** Back to the whole board; shown only while zoomed in. */
const unzoomHtml = () => (view.k > 1 ? `<button data-act="unzoom" class="sx-unzoom">${T('Thu nhỏ', 'Zoom out')}</button>` : '');

/** Notices that appear by themselves for a few seconds; the game keeps running. */
function notices(g: E.Game, now: number) {
  const say = (key: string, title: string, text: string) => {
    if (told.has(key)) return;
    told.add(key);
    toast = { title, text, until: now + 6000 };
  };
  const trait = E.waveOf(g).trait;
  if (trait) say(`trait:${trait}`, `${T('Quái mới', 'New creep')}: ${TRAIT_INFO[trait][lang]}`, TRAIT_INFO[trait].help[lang]);
  if (g.config.randomElements && g.phase === 'prep' && g.wave > 1 && (g.wave - 1) % RULES.pickEvery === 0 && g.lastSummon === 'interest')
    say(`interest:${g.wave}`, T('Được tăng lãi', 'Interest went up'), T('Lần này không có hộ vệ.', 'No guardian this time.'));
  const boss = g.creeps.find((c) => c.boss);
  if (boss?.boss) say(`boss:${boss.uid}`, T(`Hộ vệ ${elementName(boss.boss)} đã ra sân`, `The ${elementName(boss.boss)} guardian is out`), T('Hạ được thì nhận cấp nguyên tố.', 'Kill it to earn the element level.'));
  if (toast && now > toast.until) toast = null;
}

const levelsHtml = (g: E.Game) => ELEMENTS.filter((e) => g.levels[e] > 0).map((e) => `<span>${icon(e)} ${g.levels[e]}</span>`).join('') || `<span class="dim">${T('chưa có nguyên tố', 'no elements yet')}</span>`;

/** What the picked tower does, shown for a few seconds under the wave strip. */
function noteHtml() {
  if (armed !== noted.id) noted = { id: armed, until: performance.now() + 4000 };
  if (!armed || performance.now() > noted.until) return '';
  return `<p class="note"><b>${towerName(armed)}</b>: ${TOWERS[armed].desc?.[lang] ?? ''} ${counterLine(armed)}${T('Chạm ô để xây.', 'Tap a cell to build.')}${/^(arrow|cannon)/.test(armed) && game && hasElement(game) ? `<br>${T('Mẹo', 'Tip')}: ${T(...WEAK_BASIC)}` : ''}</p>`;
}

function dockHtml(g: E.Game) {
  const spare = Math.floor(g.gold / upgradePrice('', 'arrow1'));
  const remind = g.phase === 'prep' && g.wave <= RULES.earlyHp.length && spare > 0;
  const ask = callAsked && g.phase === 'prep';
  const calls = [...new Set(g.waiting)].map((x) => `<button data-act="call:${x}" class="boss">${icon(x)} ${T('Gọi hộ vệ', 'Summon')} ${elementName(x)}</button>`).join('');
  const main = g.phase === 'prep'
    ? `<button data-act="start" class="${ask ? 'danger ask' : 'go'}">${ask ? `${T('Còn', 'Left:')} ${mk('gold')}${g.gold}` : `${T('Gọi đợt', 'Call wave')} ${g.wave}`}${ask ? `<small>${T('chạm lần nữa để gọi', 'tap again to call')}</small>` : remind ? `<small>${T('còn', 'left:')} ${mk('gold')}${g.gold}</small>` : ''}</button>`
    : `<span class="left"><span>${mk('wave')}${g.wave}</span><small>${T('còn', 'left')} ${g.toSpawn + g.creeps.filter((c) => !c.boss && !c.decoy).length} ${T('quái', 'creeps')}</small></span>`;
  const wait = g.config.race ? MP.countdown(g) : 0;
  const next = !g.config.race ? `<button class="icon" data-act="pause" aria-label="${T('Tạm dừng', 'Pause')}" aria-pressed="${paused}">${paused ? '▶' : '❚❚'}</button><button class="icon" data-act="speed" aria-label="${T('Tốc độ', 'Speed')}">${speed}×</button>${main}`
    : wait ? `<span class="left"><span>${mk('wave')}${MP.race.room!.wave}</span><small>${T('ra sau', 'in')} ${wait}s</small></span>`
      : `<span class="left"><span>${mk('wave')}${g.wave}</span><small>${T('còn', 'left')} ${g.toSpawn + g.creeps.filter((c) => !c.boss && !c.decoy).length} ${T('quái', 'creeps')}</small></span>`;
  const rivals = g.config.race ? MP.rivalsHtml(T) : '';
  if (isWide()) return `${rivals}<div class="foot">${calls}<div class="ctl">${next}</div></div>`;
  return `${rivals}${calls}<div class="ctl">${next}<button data-act="build" class="build" aria-pressed="${building}">${T('Xây', 'Build')}</button></div>`;
}

/** Damage per second on one creep, before counters. */
const short = (n: number) => (n < 10000 ? `${Math.round(n)}` : `${Math.round(n / 1000)}k`);
/** What a tower really does each second: the engine scales every line by its balance factor. */
const realDps = (id: string) => TOWERS[id].dps * (CALIBRATION[lineOf(id)] ?? 1);
const atk = (id: string) => `<span class="atk">${mk('damage')}${short(realDps(id))}</span>`;
const WEAK_BASIC: [string, string] = ['Trụ nguyên tố mạnh hơn nhiều so với Cung, Pháo cùng số vàng.', 'Element towers hit far harder than Arrows and Cannons for the same gold.'];

/** The same for every level of a tower, "6/10/27", for the tower lists. */
function atkLevels(id: string) {
  const line = id.replace(/\d+$/, ''), all: string[] = [];
  for (let n = 1; Object.hasOwn(TOWERS, `${line}${n}`); n++) {
    all.push(short(realDps(`${line}${n}`)));
  }
  return `<span class="atk">${mk('damage')}${all.join('/') || short(realDps(id))}</span>`;
}

const counterLine = (id: string) => {
  const e = TOWERS[id].elements.length === 1 ? TOWERS[id].elements[0] : undefined;
  return e ? `${T('Khắc', 'Beats')} ${tint(CYCLE[e].beats)}. ` : '';
};

function trayHtml(g: E.Game) {
  const slots = UPGRADES[''].filter((id) => E.unlocked(g, id)).map((id) => {
    const cost = upgradePrice('', id);
    const e = TOWERS[id].elements[0];
    const tip = e ? `${T('khắc', 'beats')} ${icon(CYCLE[e].beats)}` : T('không hệ', 'no element');
    return `<button data-tower="${id}" class="slot" aria-pressed="${armed === id}" ${g.gold < cost ? 'disabled' : ''}>${e ? `<span class="mine">${icon(e)}</span>` : ''}${badge(id)}<b>${id.startsWith('F') ? T('Ngựa', 'Horse') : id.startsWith('periodic') ? T('Ngũ Hành', 'Periodic') : towerName(id).replace(/ I$/, '')}</b><span class="beats">${tip}</span>${atk(id)}<small>${mk('gold')}${short(cost)}</small></button>`;
  }).join('');
  return `<div class="tray"><div class="slots">${slots}</div><button data-act="build" class="x" aria-label="${T('Đóng', 'Close')}">✕</button></div>`;
}

/** The tower's sheet: upgrades branch upward from the tower as it is now. */
function towerHtml(g: E.Game, t: E.Tower) {
  if (moving) return `<div class="bar"><b>${T('Chạm ô muốn dời tới', 'Tap the new cell')}</b><button data-act="move">${T('Thôi', 'Cancel')}</button></div>`;
  const def = TOWERS[t.id];
  const options = E.optionsFor(g, t.id);
  const pickd = options.find((o) => o.id === choice) ?? (options.length === 1 ? options[0] : undefined);
  const ready = pickd && !pickd.banned && !pickd.missing.length && g.gold >= pickd.price;
  const need = (o: (typeof options)[number]) => o.missing.map((m) => `${elementName(m.element)} ${m.level}`).join(', ');
  // "Cung Quang IV" under "Cung III" only needs to say "Quang IV"
  const base = /^(arrow|cannon)/.test(t.id) ? towerName(t.id).split(' ')[0] : '';
  const short = (id: string) => (base ? towerName(id).replace(base, '').trim() : towerName(id));
  const nodes = options.map((o) => `<button data-act="choose:${o.id}" class="node${o.missing.length || o.banned ? ' off' : ''}" aria-pressed="${o === pickd}">${badge(o.id)}<b>${options.length === 1 ? towerName(o.id) : short(o.id)}</b><span>${icons(o.id)}</span><small>${o.banned ? `<em>${T('bị cấm', 'banned')}</em>` : o.missing.length ? `<em>${T('thiếu', 'needs')} ${need(o)}</em>` : `${mk('gold')}${o.price}`}</small></button>`).join('');
  const dps = (id: string) => Math.round(realDps(id));
  const about = pickd
    ? `${T('Lên', 'To')} ${towerName(pickd.id)}: ${T('sát thương', 'damage')} <strong>${dps(t.id)} → ${dps(pickd.id)}</strong>${T('/giây', '/s')}. ${TOWERS[pickd.id].desc?.[lang] ?? ''}`
    : `${dps(t.id)} ${T('sát thương/giây', 'damage/s')}${def.splash ? T(', nổ lan', ', splash') : ''}. ${def.desc?.[lang] ?? ''}`;
  const up = !options.length ? '' : `<button data-act="upgrade" class="up" ${ready ? '' : 'disabled'}>${!pickd ? T('Chọn một nhánh', 'Pick a branch') : pickd.banned ? T('Bị cấm trận này', 'Banned this match') : pickd.missing.length ? `${T('Cần', 'Needs')} ${need(pickd)}` : ready ? `${T('Nâng cấp', 'Upgrade')} · ${mk('gold')}${pickd.price}` : `${T('Cần', 'Need')} ${mk('gold')}${pickd.price}`}</button>`;
  // Nothing to choose between: a slim bar keeps the board and the range in view.
  const slim = !isWide() && options.length <= 1;
  const acts = [
    up,
    def.skill?.t === 'reload' ? `<button data-act="reload" ${t.ammo >= def.skill.shots ? 'disabled' : ''}>${T('Nạp đạn', 'Reload')} ${t.ammo}/${def.skill.shots}</button>` : '',
    def.skill?.t === 'move' ? `<button data-act="move" ${t.moveWait > 0 ? 'disabled' : ''}>${t.moveWait > 0 ? T('Đang hồi', 'Cooling down') : T('Dời trụ', 'Move tower')}</button>` : '',
    `<button data-act="sell"${sellAsked ? ' class="danger"' : ''}>${T('Bán', 'Sell')} +${mk('gold')}${E.sellValue(g, t)}${sellAsked ? `?<small>${T('chạm lần nữa', 'tap again')}</small>` : ''}</button>`,
  ].join('');
  if (slim) {
    const head = pickd ? `<b>${towerName(t.id)} → ${towerName(pickd.id)}</b> ${icons(pickd.id)} · ${T('sát thương', 'damage')} <strong>${dps(t.id)} → ${dps(pickd.id)}</strong>${T('/giây', '/s')}`
      : `<b>${towerName(t.id)}</b> ${icons(t.id)} · <strong>${dps(t.id)}</strong> ${T('sát thương/giây', 'damage/s')}`;
    return `<div class="sheet slim"><header><div class="sx-grow">${head}<small>${TOWERS[(pickd ?? t).id].desc?.[lang] ?? ''}</small></div><button data-act="close" class="x" aria-label="${T('Đóng', 'Close')}">✕</button></header><div class="acts">${acts}</div></div>`;
  }
  return `<div class="sheet"><header class="levels"><small>${T('Nguyên tố', 'Elements')}</small>${levelsHtml(g)}<button data-act="close" class="x" aria-label="${T('Đóng', 'Close')}">✕</button></header>
    <div class="body">${nodes ? `<div class="tree${options.length === 4 ? ' four' : ''}${options.length <= 3 ? ' few' : ''}">${nodes}</div><div class="link"></div>` : ''}
    <div class="me">${badge(t.id)}<div><b>${towerName(t.id)}</b> ${icons(t.id)}<small>${about}</small></div></div>
    ${options.length ? `<p class="tip">${T('Mẹo: chạm đúp vào nhánh để nâng ngay', 'Tip: double-tap a branch to upgrade at once')}</p>` : ''}</div>
    <div class="acts">${acts}</div></div>`;
}

/** One tower line opened up: its levels in one frame, what it can turn into in the next. */
function treeHtml(id: string) {
  const line = id.replace(/\d+$/, '');
  const levels: string[] = [];
  for (let n = 1; Object.hasOwn(TOWERS, `${line}${n}`); n++) levels.push(`${line}${n}`);
  const next = [...new Set(levels.flatMap((l) => UPGRADES[l] ?? []))].filter((o) => !o.startsWith(line));
  const roman = ['I', 'II', 'III', 'IV', T('Thuần', 'Pure')];
  const step = (l: string, i: number) => `<div>${badge(l)}<b>${roman[i]}</b><small>${mk('gold')}${TOWERS[l].cost}</small></div>`;
  const card = (o: string) => `<button data-act="tree:${o}">${badge(o)}<span>${TOWERS[o][lang]}</span><span>${icons(o)}</span></button>`;
  const first = TOWERS[levels[0]];
  return `<div class="tree-top">${btn('treeback', `‹ ${T('Quay lại', 'Back')}`)}<div><b>${first[lang]}</b> ${icons(levels[0])}</div></div>
    <div class="frame">${atkLevels(levels[0])}<small>${first.desc?.[lang] ?? ''}</small><div class="steps">${levels.map(step).join('<i>›</i>')}</div></div>
    ${next.length ? `<div class="frame"><h4>${first.elements.length === 1 ? T('Thêm 1 hệ thành trụ đôi', 'Add an element: dual towers') : T('Thêm 1 hệ thành trụ ba', 'Add an element: triple towers')}</h4><div class="kids">${next.map(card).join('')}</div></div>` : ''}`;
}

/** The tower guide: pick up to three elements and see what they build. */
function findHtml() {
  if (opened.length) return treeHtml(opened[opened.length - 1]);
  const first = Object.values(TOWERS).filter((t) => t.tier === 1 && /1$/.test(t.id) && !/^(arrow|cannon|periodic)/.test(t.id));
  const of = (n: number) => first.filter((t) => t.elements.length === n && (n < 3 && finding.length > n
    ? t.elements.every((e) => finding.includes(e)) : finding.every((e) => t.elements.includes(e))));
  const row = (id: string) => `<button class="found" data-act="tree:${id}">${badge(id)}<div><b>${TOWERS[id][lang]}</b> ${icons(id)} ${atkLevels(id)}${game && E.banned(game, id) ? ` <em class="banned">${T('bị cấm', 'banned')}</em>` : ''}<small>${TOWERS[id].desc?.[lang] ?? ''}</small></div></button>`;
  const group = (title: string, list: { id: string }[]) => (list.length ? `<h4>${title}</h4>${list.map((t) => row(t.id)).join('')}` : '');
  const n = finding.length;
  const hint = [
    T('<b>Chạm 1 đến 3 hệ</b> bên dưới để xem trụ ghép được.', '<b>Tap 1 to 3 elements</b> below to see what they build.'),
    T('<b>Đã chọn 1/3 hệ.</b> Chạm thêm để lọc.', '<b>1 of 3 picked.</b> Tap more to narrow down.'),
    T('<b>Đã chọn 2/3 hệ.</b> Chạm thêm 1 hệ để lọc trụ ba.', '<b>2 of 3 picked.</b> Tap one more to narrow the triples.'),
    T('<b>Đã chọn 3/3 hệ.</b>', '<b>3 of 3 picked.</b>'),
  ][n];
  const singles = of(1);
  return `<div class="hint"><span>${hint}</span>${n ? btn('findclear', T('Xoá', 'Clear')) : ''}</div>
    <div class="picks">${ELEMENTS.map((e) => btn(`find:${e}`, `${icon(e)}<span>${elementName(e)}</span>`, { on: finding.includes(e) })).join('')}</div>
    ${n === 0 ? `<h4>${T('Trụ đơn', 'Single towers')}</h4><div class="singles">${singles.map((t) => `<button data-act="tree:${t.id}">${badge(t.id)}<span>${TOWERS[t.id][lang]}</span>${icons(t.id)}${atkLevels(t.id)}</button>`).join('')}</div>`
      : `${group(T('Trụ đơn', 'Single towers'), n === 1 ? singles : [])}${group(T('Trụ đôi', 'Dual towers'), n === 3 ? [] : of(2))}${group(T('Trụ ba', 'Triple towers'), of(3))}${group(T('Nâng từ một trong các trụ đôi', 'Built from one of these duals'), n === 3 ? of(2) : [])}`}`;
}

const helpTabs = () => `<div class="tabs">${btn('tab:guide', T('Chung', 'General'), { on: helpTab === 'guide' })}${btn('tab:towers', T('Tra cứu trụ', 'Tower guide'), { on: helpTab === 'towers' })}</div>`;

function helpHtml(g: E.Game) {
  const head = `<header>${helpTabs()}<button data-act="help" class="x" aria-label="${T('Đóng', 'Close')}">✕</button></header>`;
  if (helpTab === 'towers') return `<div class="sheet lookup">${head}<div class="body">${findHtml()}</div></div>`;
  return `<div class="sheet">${head}<div class="body">
    <p>${isWide() ? '' : T('Bấm Xây. ', 'Press Build. ')}${T('Chọn trụ rồi chạm ô cỏ. Xong thì bấm Gọi đợt. Chạm trụ đã xây để nâng cấp hoặc bán. Đừng để quái đi hết đường.', 'Pick a tower and tap a grass cell, then press Call wave. Tap a built tower to upgrade or sell it. Do not let creeps reach the end.')}</p>
    <p>${T('Theo chiều mũi tên đau gấp đôi, ngược chiều còn một nửa', 'Double damage along the arrow, half against it')}:<br>${ELEMENTS.map((e) => `<span class="nowrap">${tint(e)} → ${armorName(CYCLE[e].beats)}</span>`).join(' · ')}</p>
    <p class="legend">${(['wave', 'lives', 'gold', 'armor', 'damage'] as Mark[]).map((m) => `<span class="nowrap">${mk(m)} ${{ wave: T('Đợt', 'Wave'), lives: T('Mạng', 'Lives'), gold: T('Vàng', 'Gold'), armor: T('Giáp', 'Armour'), damage: T('Sát thương/giây', 'Damage/s') }[m]}</span>`).join(' · ')}</p>
    <p class="levels">${T('Đang có', 'You have')}: ${levelsHtml(g)}</p>
    <div class="row">${langButtons()}</div>
    <div class="row">${soundButtons()}</div>
    ${isWide() ? '' : `<div class="row">${btn('side:right', T('Nút bên phải', 'Buttons right'), { on: !leftHand })}${btn('side:left', T('Nút bên trái', 'Buttons left'), { on: leftHand })}</div>`}
    <div class="row">${btn('menu', quitAsked ? T('Chạm lần nữa để thoát ván', 'Tap again to quit') : T('Thoát ván', 'Quit game'), { cls: 'danger' })}</div></div></div>`;
}

function sheetHtml(g: E.Game) {
  if (g.phase !== 'prep' && g.phase !== 'wave') return '';
  const tower = g.towers.find((t) => t.uid === selected);
  if (isWide()) return trayHtml(g) + (help ? helpHtml(g) : tower ? towerHtml(g, tower) : '');
  return help ? helpHtml(g) : tower ? towerHtml(g, tower) : building ? trayHtml(g) : '';
}

/** The strip over a watched board. */
function watchTopHtml(g: E.Game, wide: boolean) {
  const w = E.waveOf(g);
  const wave = `<b>${mk('wave')}${g.wave}/${E.totalWaves(g)}</b><small>${hasElement(g) ? armorTag(w.armor) : plain()}</small>`;
  const whose = `<b>${T('Sân của', 'Board of')} ${MP.watchedName()}</b>`;
  if (wide) return `<div class="side-head">${ownHtml(g)}<div class="card">${wave}</div><div class="card">${whose}<small>${mk('lives')}${g.lives} · ${mk('gold')}${g.gold}</small></div></div>${unzoomHtml()}`;
  return `<div class="chips watch"><span>${wave}</span><span><b>${mk('lives')}${g.lives}</b></span><span>${whose}<small>${mk('gold')}${g.gold}</small></span>${ownHtml(g)}</div>${unzoomHtml()}`;
}

/** "?" outside a match: how a race works, and the tower guide. */
function lobbyHelpHtml() {
  const head = `<div class="sx-row"><div class="sx-grow">${helpTabs()}</div><button data-act="mphelp" class="sx-icon" aria-label="${T('Đóng', 'Close')}">✕</button></div>`;
  if (helpTab === 'towers') return `<div class="page col help">${head}<div class="lookup">${findHtml()}</div></div>`;
  const wait = (d: Difficulty) => `${DIFFICULTY[d][lang]} ${COUNTDOWN_MS[d] / 1000}s`;
  return `<div class="page col help">${head}
    <h2>${T('Đua nhiều người', 'Racing')}</h2>
    <p>${T('2 đến 8 người, mỗi người một sân giống nhau, cùng đợt quái.', '2 to 8 players, each on the same board against the same waves.')}</p>
    <p>${T('Đợt tự chạy, không tạm dừng. Ai dọn sạch đợt trước thì đếm ngược cho cả phòng', 'Waves run by themselves, with no pause. The first to clear one starts a countdown for everyone')} (${(['easy', 'normal', 'hard'] as Difficulty[]).map(wait).join(', ')}). ${T('Sau mỗi 5 đợt nghỉ 30 giây.', 'A 30 second break follows every fifth wave.')}</p>
    <p>${T('Hết mạng là thua. Người còn trụ lại xếp theo mạng, rồi vàng.', 'No lives left and you are out. Survivors are ranked by lives, then gold.')}</p>
    <p>${T('Rớt mạng hay tải lại trang: vào lại trong 2 phút, sân vẫn chạy.', 'Lost the link or reloaded? Come back within 2 minutes; your board keeps running.')}</p>
    <h2>${T('Xây trụ', 'Building')}</h2>
    <p>${T('Chọn trụ rồi chạm ô cỏ. Chạm trụ đã xây để nâng cấp hoặc bán.', 'Pick a tower and tap a grass cell. Tap a built tower to upgrade or sell it.')}</p>
    <p>${T('Theo chiều mũi tên đau gấp đôi, ngược chiều còn một nửa', 'Double damage along the arrow, half against it')}:<br>${ELEMENTS.map((e) => `<span class="nowrap">${tint(e)} → ${armorName(CYCLE[e].beats)}</span>`).join(' · ')}</p>
    <div class="row">${soundButtons()}</div></div>`;
}

/** The guidebook: four picture pages for a newcomer, and the tower guide. */
const GUIDE_PAGES = 4;
function guideHtml() {
  const tab = (key: 'how' | 'towers', label: string) => btn(`guide:${key}`, label, { on: guide === key });
  const head = `<div class="sx-row"><div class="sx-grow"><div class="tabs">${tab('how', T('Cách chơi', 'How to play'))}${tab('towers', T('Trụ', 'Towers'))}</div></div><button data-act="guide:close" class="sx-icon" aria-label="${T('Đóng', 'Close')}">✕</button></div>`;
  if (guide === 'towers') return `<div class="page col">${head}<div class="lookup">${findHtml()}</div></div>`;
  const basics = Object.values(TOWERS).filter((t) => t.tier === 1 && /1$/.test(t.id) && t.elements.length < 2 && !/^periodic/.test(t.id));
  const pages: [string, string][] = [
    [T('Bản đồ', 'The map'), `<div class="guide-map" role="img" aria-label="${T('Bản đồ', 'The map')}"><i style="background-image:url(${MAP_ART.water})"></i><img src="${MAP_ART.land}" alt=""></div>
      <p>${T('Quái ra từ sóng nước, đi theo sông tới cổng thành.<br>Đặt trụ trên bãi cỏ.', 'Creeps come out of the wave and follow the river to the gate.<br>Build towers on the grass.')}</p>`],
    [T('Cách chơi', 'The rules'), `<p>${T('Bạn có 20 mạng. Quái lọt cổng trừ 1 mạng, hộ vệ nguyên tố trừ 3. Còn mạng đến đợt cuối là thắng.', 'You have 20 lives. A creep that gets through costs 1, an elemental guardian 3. Keep one to the last wave to win.')}</p>
      <p>${T('Cứ qua 5 đợt, bạn được 1 nguyên tố hoặc tăng lãi (ngẫu nhiên thì máy bốc, tự chọn thì bạn chọn). Được nguyên tố thì hạ hộ vệ để mở trụ.', 'Every 5 waves you get an element or more interest (rolled in random mode, your choice otherwise). Kill the guardian to unlock towers.')}</p>
      <h2>${T('Khắc hệ', 'Counters')}</h2>
      <p>${ELEMENTS.map((e) => `<span class="nowrap">${tint(e)} → ${tint(CYCLE[e].beats)}</span>`).join('<br>')}</p>
      <p>${T('Bắn theo chiều mũi tên: x2. Ngược chiều: một nửa.', 'Along the arrow: x2 damage. Against it: half.')}</p>`],
    [T('Trụ cơ bản', 'Basic towers'), `<p>${mk('damage')} ${T('Sát thương mỗi giây lên 1 quái theo từng cấp, chưa tính khắc hệ.', 'Damage per second on one creep at each level, before counters.')}</p>` + basics.map((t) => `<div class="found">${badge(t.id)}<div><b>${TOWERS[t.id][lang]}</b> ${icons(t.id)} <span class="dim">${mk('gold')}${t.cost}</span> ${atkLevels(t.id)}<small>${t.desc?.[lang] ?? ''}</small></div></div>`).join('') + `<p><b>${T('Mẹo', 'Tip')}:</b> ${T(...WEAK_BASIC)}</p>`],
    [T('Trụ nâng cao', 'Advanced towers'), `<div class="guide-three">${['W2', 'ngutinh1', 'thuytinh1'].map((id) => (Object.hasOwn(TOWERS, id) ? badge(id) : '')).join('<b>→</b>')}</div>
      <p>${T('Nâng trụ đơn lên cấp 2. Có thêm hệ thứ hai thì tiến hoá thành trụ đôi.', 'Upgrade a single tower to level 2. With a second element it evolves into a dual tower.')}</p>
      <p>${T('Có hệ thứ ba thì trụ đôi lên trụ ba.', 'With a third element the dual becomes a triple.')}</p>
      ${btn('guide:towers', T('Thử ghép theo hệ', 'Try combining elements'), { cls: 'go wide' })}`],
  ];
  const [title, body] = pages[guidePage];
  return `<div class="page col guide">${head}<div class="guide-page"><h2>${title} · ${guidePage + 1}/${GUIDE_PAGES}</h2>${body}</div>
    <div class="sx-row between">${btn('guide:prev', `‹ ${T('Trước', 'Prev')}`, { off: guidePage === 0 })}<span class="dim">${pages.map((_, i) => (i === guidePage ? '●' : '○')).join(' ')}</span>${btn('guide:next', `${T('Sau', 'Next')} ›`, { off: guidePage === GUIDE_PAGES - 1 })}</div></div>`;
}

/** Start, element pick and end screens. */
function screenHtml() {
  const g = game;
  const group = (label: string, body: string) => `<p>${label}</p><div class="row">${body}</div>`;
  if (MP.race.watcher && MP.race.room) {
    return MP.race.room.phase === 'done' ? `<div class="page col">${MP.resultHtml(T)}<div class="sx-grow"></div>${btn('mp:leave', T('Về sảnh', 'Back to lobby'), { cls: 'go wide' })}</div>` : '';
  }
  if (MP.spectating()) return '';
  if (!MP.inRace() && (MP.race.room || (!g && MP.race.screen !== 'solo'))) {
    if (guide) return guideHtml();
    if (lobbyHelp) return lobbyHelpHtml();
    return MP.lobbyHtml(T, btn, {
      lang,
      art: badge,
      lengths: (Object.keys(LENGTHS) as Length[]).map((l) => [l, LENGTHS[l][lang]]),
      difficulties: (Object.keys(DIFFICULTY) as Difficulty[]).map((d) => [d, DIFFICULTY[d][lang]]),
    });
  }
  if (!g) {
    const summary = `${LENGTHS[setup.length][lang]} · ${DIFFICULTY[setup.difficulty][lang]}<br>${setup.randomElements ? T('Nguyên tố ngẫu nhiên', 'Random elements') : T('Tự chọn nguyên tố', 'Pick your elements')} · ${setup.randomWaves ? T('đợt ngẫu nhiên', 'random waves') : T('đợt cố định', 'fixed waves')}${setup.leak === 'loop' ? `<br>${T('Quái lọt đi lại từ đầu', 'Leaked creeps walk again')}` : ''}`;
    const more = !custom ? '' : `${group(T('Độ dài', 'Length'), (Object.keys(LENGTHS) as Length[]).map((l) => btn(`len:${l}`, LENGTHS[l][lang], { on: l === setup.length })).join(''))}
      ${group(T('Độ khó', 'Difficulty'), (Object.keys(DIFFICULTY) as Difficulty[]).map((d) => btn(`diff:${d}`, DIFFICULTY[d][lang], { on: d === setup.difficulty })).join(''))}
      ${group(T('Quái đi hết đường thì mất 1 mạng và…', 'A creep that gets through costs 1 life and…'), btn('leak:remove', T('biến mất', 'is gone'), { on: setup.leak === 'remove' }) + btn('leak:loop', T('đi lại từ đầu', 'walks again'), { on: setup.leak === 'loop' }))}
      ${group(T('Nguyên tố', 'Elements'), btn('el:random', T('ngẫu nhiên', 'random'), { on: setup.randomElements }) + btn('el:pick', T('tự chọn', 'pick'), { on: !setup.randomElements }))}
      ${group(T('Thứ tự đợt', 'Wave order'), btn('order:random', T('ngẫu nhiên', 'random'), { on: setup.randomWaves }) + btn('order:fixed', T('cố định', 'fixed'), { on: !setup.randomWaves }))}`;
    return `<div class="page"><h1>${T('Chơi đơn', 'Solo')}</h1><div class="card summary">${summary}</div>
      <div class="row">${btn('new', T('Bắt đầu', 'Start'), { cls: 'go wide tall' })}</div>
      <div class="row">${btn('custom', `${T('Tuỳ chỉnh', 'Customize')} ${custom ? '▴' : '▾'}`, { cls: 'wide' })}</div>${more}
      <div class="row">${btn('mp:home', T('Quay lại', 'Back'), { cls: 'wide' })}</div></div>`;
  }
  if (MP.inRace() && (g.phase === 'won' || g.phase === 'lost')) {
    const others = MP.race.room!.players.find((p) => p.id !== MP.race.you && !p.out);
    const see = MP.race.room!.phase === 'race' && others ? btn(`mpsee:${others.id}`, T('Xem trận', 'Watch'), { cls: 'wide' }) : '';
    return `<div class="page col">${MP.resultHtml(T)}${recap(g)}<div class="sx-grow"></div>${see}${btn('menu', T('Về sảnh', 'Back to lobby'), { cls: 'go wide' })}</div>`;
  }
  if (g.phase === 'won' || g.phase === 'lost') {
    const won = g.phase === 'won';
    const advice = won ? '' : `<div class="card summary">${g.gold >= EARLY_ASK_GOLD
      ? T(`Bạn còn <b class="gold">${mk('gold')}${g.gold}</b> chưa dùng. Xây thêm trụ dọc khúc cua rồi hãy gọi đợt.`, `You still had <b class="gold">${mk('gold')}${g.gold}</b> unspent. Build more towers along the bends before calling a wave.`)
      : T('Đặt trụ ở khúc cua để bắn được lâu hơn, và nâng cấp khi có vàng.', 'Put towers on the bends so they shoot longer, and upgrade when you have gold.')}</div>`;
    return `<div class="page"><h1>${won ? T('Thắng!', 'Victory!') : T(`Thua ở đợt ${g.wave}`, `Lost on wave ${g.wave}`)}</h1><p class="score">${mk('wave')}${g.wave}/${E.totalWaves(g)} &nbsp; ${mk('lives')}${g.lives}</p>${advice}${recap(g)}
      <div class="row">${btn('new', T('Chơi lại', 'Play again'), { cls: 'go wide' })}</div><div class="row">${btn('menu', T('Đổi cài đặt', 'Change settings'), { cls: 'wide' })}</div><div class="row">${btn('home', T('Về sảnh', 'Back to lobby'), { cls: 'wide' })}</div></div>`;
  }
  if (g.phase === 'pick') {
    return `<div class="page low"><h2>${T('Chọn 1: cấp nguyên tố hoặc tăng lãi', 'Pick one: an element level or more interest')}</h2>
      <p>${T('Hạ hộ vệ nguyên tố mới được cấp.', 'Kill its guardian to earn the level.')} ${T('Đợt', 'Wave')} ${g.wave}: ${armorTag(E.waveOf(g).armor)}.</p><div class="row">${ELEMENTS.map((e) =>
        btn(`pick:${e}`, `${icon(e)} ${elementName(e)} ${E.pledged(g, e)}→${Math.min(E.pledged(g, e) + 1, RULES.maxElementLevel)}`, { off: E.pledged(g, e) >= RULES.maxElementLevel })).join('')}${btn('pick:interest', T('Lãi +2%', 'Interest +2%'))}</div></div>`;
  }
  return '';
}

/** One tap shows the branch; a double tap upgrades without reaching for the button. */
function choose(id: string, at: number) {
  const twice = choice === id && at - tappedAt < DOUBLE_TAP;
  tappedAt = at;
  sellAsked = false;
  if (twice && game && selected !== null && E.apply(game, { t: 'upgrade', uid: selected, id })) choice = null;
  else choice = id;
}

// A branch is picked from the pointer itself: phones do not always send a click for the second tap.
let branchDown: { id: number; x: number; y: number } | null = null;
app.addEventListener('pointerdown', (ev) => { branchDown = (ev.target as HTMLElement).closest('button.node') ? { id: ev.pointerId, x: ev.clientX, y: ev.clientY } : null; });
app.addEventListener('pointerup', (ev) => {
  const el = (ev.target as HTMLElement).closest<HTMLElement>('button.node'), down = branchDown;
  branchDown = null;
  if (el && down?.id === ev.pointerId && Math.hypot(ev.clientX - down.x, ev.clientY - down.y) < 14) choose(el.dataset.act!.split(':')[1], ev.timeStamp);
});

const deselect = () => { selected = null; moving = false; choice = null; sellAsked = false; };

app.addEventListener('click', (ev) => {
  const el = (ev.target as HTMLElement).closest('button');
  if (!el) return;
  if (el.dataset.tower) {
    // Pointer presses are handled below; this covers the keyboard.
    if (ev.detail === 0) arm(el.dataset.tower);
    return;
  }
  const [act, arg] = el.dataset.act!.split(':');
  const g = game;
  if (act === 'unzoom') return resetView();
  if (act !== 'menu') quitAsked = false;
  if (act !== 'sell') sellAsked = false;
  if (act !== 'start') callAsked = false;
  if (act === 'lang') {
    lang = arg as Lang;
    try { localStorage.setItem('sixfold-lang', lang); } catch { /* not kept */ }
    toast = null;
  } else if (act === 'sound') {
    unlock();
    setSound(arg === 'on');
  } else if (act === 'side') {
    leftHand = arg === 'left';
    try { localStorage.setItem('sixfold-side', arg); } catch { /* not kept */ }
  } else if (act === 'custom') custom = !custom;
  else if (act === 'len') setup.length = arg as Length;
  else if (act === 'diff') setup.difficulty = arg as Difficulty;
  else if (act === 'leak') setup.leak = arg as LeakRule;
  else if (act === 'el') setup.randomElements = arg === 'random';
  else if (act === 'order') setup.randomWaves = arg === 'random';
  else if (act === 'new') { try { localStorage.setItem('sixfold-setup', JSON.stringify(setup)); } catch { /* not kept */ } game = E.createGame({ ...setup, seed: Math.floor(Math.random() * 2 ** 31) }); reset(); }
  else if (act === 'home') { game = null; MP.race.screen = 'entry'; reset(); }
  else if (act === 'menu') {
    if (g && (g.phase === 'prep' || g.phase === 'wave') && !quitAsked) quitAsked = true;
    else { if (MP.inRace()) { MP.quit(); MP.race.screen = 'lobby'; } game = null; reset(); }
  } else if (act === 'mp') {
    const mp = MP.race;
    if (arg === 'sign') MP.sign();
    else if (arg === 'edit') MP.editSettings();
    else if (arg === 'unedit') MP.closeSettings();
    else if (arg === 'save') MP.saveSettings();
    else if (arg === 'solo') mp.screen = 'solo';
    else if (arg === 'home' || arg === 'rename') { mp.screen = 'entry'; mp.code = ''; mp.error = ''; }
    else if (arg === 'lobby') { mp.screen = 'lobby'; mp.error = ''; }
    else if (arg === 'new') { mp.screen = 'create'; mp.error = ''; }
    else if (arg === 'leave') { MP.quit(); mp.screen = 'lobby'; mp.code = ''; }
    else if (arg === 'create') void MP.create();
    else if (arg === 'join') MP.enter();
    else if (arg === 'copy') void MP.copyLink();
    else if (arg === 'invite') void MP.inviteFriends();
    else if (arg === 'share') void MP.share();
    else if (arg === 'start') MP.start();
    else if (arg === 'ready') MP.ready(!mp.room?.players.find((p) => p.id === mp.you)?.ready);
    else if (arg === 'open') mp.openOnly = !mp.openOnly;
    else if (arg === 'prev') mp.page--;
    else if (arg === 'next') mp.page++;
  } else if (act === 'mphelp') lobbyHelp = !lobbyHelp;
  else if (act === 'guide') {
    if (arg === 'close') guide = null;
    else if (arg === 'prev' || arg === 'next') guidePage = Math.max(0, Math.min(GUIDE_PAGES - 1, guidePage + (arg === 'next' ? 1 : -1)));
    else { opened = []; if (arg === 'open') { guidePage = 0; finding = []; } guide = arg === 'towers' ? 'towers' : 'how'; }
  }
  else if (act === 'mpkick') MP.kick(Number(arg));
  else if (act === 'mpban') MP.setBan(arg as BanMode);
  else if (act === 'mpwatch') MP.watch(arg);
  else if (act === 'mpsee') { MP.look(Number(arg)); armed = null; drag = null; building = false; help = false; info = null; deselect(); }
  else if (act === 'mpgo') { MP.race.code = arg; MP.enter(); }
  else if (act === 'mptab') { MP.race.tab = arg as 'waiting' | 'live'; MP.race.page = 0; }
  else if (act === 'mplevel') { MP.race.level = arg as typeof MP.race.level; MP.race.page = 0; }
  else if (act === 'mpset') {
    const [key, value] = arg.split('=');
    Object.assign(MP.race.edit ?? MP.race.draft, { [key]: key === 'maxPlayers' ? Number(value) : key === 'public' ? value === 'true' : value });
  }
  else if (act === 'mpnone') return; else if (act === 'speed') speed = speed === 1 ? 2 : speed === 2 ? 4 : 1;
  else if (act === 'pause') paused = !paused;
  else if (act === 'help') { help = !help; info = null; deselect(); }
  else if (act === 'tab') { helpTab = arg as typeof helpTab; opened = []; }
  else if (act === 'tree') opened.push(arg);
  else if (act === 'treeback') opened.pop();
  else if (act === 'find') {
    const e = arg as Element;
    finding = finding.includes(e) ? finding.filter((x) => x !== e) : [...finding, e].slice(-3);
  } else if (act === 'findclear') finding = [];
  else if (act === 'info') { info = info === arg ? null : (arg as 'now' | 'next'); toast = null; }
  else if (act === 'build') { building = !building; armed = null; help = false; info = null; deselect(); }
  else if (act === 'close') deselect();
  else if (act === 'move') moving = !moving;
  else if (!g) return;
  // Fingers and mice are handled on the lift below; this covers the keyboard.
  else if (act === 'choose') { if (ev.detail === 0) choose(arg, ev.timeStamp); }
  else if (act === 'upgrade') {
    const tower = g.towers.find((t) => t.uid === selected);
    const only = tower ? E.optionsFor(g, tower.id) : [];
    const id = choice ?? (only.length === 1 ? only[0].id : null);
    // a second tap on the button straight after an upgrade must not buy the next level too
    const now = performance.now();
    if (now - boughtAt >= DOUBLE_TAP && id && selected !== null && E.apply(g, { t: 'upgrade', uid: selected, id })) { choice = null; boughtAt = now; }
  }
  else if (act === 'pick') E.apply(g, { t: 'pick', choice: arg as Element | 'interest' });
  else if (act === 'start') {
    if (g.phase === 'prep' && g.wave <= EARLY_ASK_WAVES && g.gold >= EARLY_ASK_GOLD && !callAsked) callAsked = true;
    else { callAsked = false; paused = false; info = null; E.apply(g, { t: 'start' }); }
  }
  else if (act === 'call') { paused = false; E.apply(g, { t: 'call', element: arg as Element }); }
  else if (selected !== null && act === 'sell') {
    if (!sellAsked) sellAsked = true;
    else { E.apply(g, { t: 'sell', uid: selected }); deselect(); }
  }
  else if (selected !== null && act === 'reload') E.apply(g, { t: 'reload', uid: selected });
});

// A sideways swipe turns the guidebook's page.
let swipe: { x: number; y: number } | null = null;
app.addEventListener('pointerdown', (ev) => { swipe = (ev.target as HTMLElement).closest('.guide-page') ? { x: ev.clientX, y: ev.clientY } : null; });
app.addEventListener('pointerup', (ev) => {
  const dx = swipe ? ev.clientX - swipe.x : 0;
  if (swipe && Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(ev.clientY - swipe.y))
    app.querySelector<HTMLElement>(`[data-act="guide:${dx < 0 ? 'next' : 'prev'}"]`)?.click();
  swipe = null;
});

app.addEventListener('input', (ev) => {
  const el = ev.target as HTMLInputElement;
  if (el.dataset.field === 'name') MP.setName(el.value);
  else if (el.dataset.field === 'code') MP.race.code = el.value.toUpperCase();
});
MP.begin((g) => { game = g; lobbyHelp = false; guide = null; reset(); });
MP.recover();

function reset() {
  deselect();
  armed = null; callAsked = false; custom = false; speed = 1; paused = false; building = false; help = false; info = null; toast = null; quitAsked = false;
  told.clear();
  resetAnim();
  resetView();
}

function arm(id: string) {
  armed = armed === id ? null : id;
  deselect();
}

function cellAt(ev: PointerEvent, lifted = true) {
  const r = canvas.getBoundingClientRect();
  const lift = lifted && ev.pointerType === 'touch' ? TOUCH_LIFT : 0;
  const p = onBoard({ x: ev.clientX - r.left, y: ev.clientY - lift - r.top });
  const x = Math.floor((p.x / r.width) * E.COLS);
  const y = Math.floor(p.y / (r.width / E.COLS) - SKY_CELLS); // the canvas runs on below the map
  return x >= 0 && y >= 0 && x < E.COLS && y < E.ROWS ? { x, y } : null;
}

const canPlace = (x: number, y: number) => !!game && E.canBuildOn(x, y) && !E.towerAt(game, x, y);

/** The tower closest to the press, within a finger's width: cells are small on a phone. */
function towerNear(ev: PointerEvent) {
  const r = canvas.getBoundingClientRect(), cell = r.width / E.COLS;
  const p = onBoard({ x: ev.clientX - r.left, y: ev.clientY - r.top });
  const px = p.x / cell, py = p.y / cell - SKY_CELLS;
  let best: E.Tower | undefined, bestAway = Math.max(0.75, 20 / (cell * view.k));
  for (const t of game?.towers ?? []) {
    if (t.ghost) continue;
    const away = Math.hypot(t.x + 0.5 - px, t.y + 0.3 - py); // the figure stands taller than its cell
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

ui.sheet.addEventListener('pointerdown', (ev) => {
  const el = (ev.target as HTMLElement).closest('button');
  if (el?.dataset.tower && !el.disabled && !drag) startDrag(ev, el.dataset.tower, true);
});

// Fingers on the board. A tap acts when it lifts, so that a second finger (zoom) or a slide (look around)
// can still call it off. A tower being placed keeps one finger for itself.
const fingers = new Map<number, Point>();
let press: { id: number; at: Point; from: View; panned: boolean } | null = null;
let pinch: { ids: [number, number]; a: Point; b: Point; from: View } | null = null;
const local = (ev: PointerEvent): Point => {
  const r = canvas.getBoundingClientRect();
  return { x: ev.clientX - r.left, y: ev.clientY - r.top };
};
const look = (to: View) => Object.assign(view, clampView(canvas.clientWidth, canvas.clientHeight, to));

canvas.addEventListener('pointerdown', (ev) => {
  fingers.set(ev.pointerId, local(ev));
  if (fingers.size === 2) {
    const [[i, a], [j, b]] = [...fingers];
    pinch = { ids: [i, j], a, b, from: { ...view } };
    press = null;
    drag = null;
    return;
  }
  if (fingers.size > 2) return;
  press = { id: ev.pointerId, at: local(ev), from: { ...view }, panned: false };
  if (MP.spectating() || !game || drag || moving || !armed || (game.phase !== 'prep' && game.phase !== 'wave')) return;
  // While placing, only a press right on a tower selects it; otherwise its neighbours could not be filled.
  const at = cellAt(ev, false);
  if (at && E.towerAt(game, at.x, at.y)) return;
  press = null;
  info = null;
  help = false;
  startDrag(ev, armed, false);
});

function tap(ev: PointerEvent) {
  if (MP.spectating() || !game || drag || (game.phase !== 'prep' && game.phase !== 'wave')) return;
  if (moving && selected !== null) {
    const to = cellAt(ev, false);
    if (to && E.apply(game, { t: 'move', uid: selected, ...to })) { moving = false; return; }
  }
  info = null;
  help = false;
  const at = cellAt(ev, false);
  const tower = armed ? at && E.towerAt(game, at.x, at.y) : towerNear(ev);
  if (tower) {
    armed = null;
    moving = false;
    choice = null;
    sellAsked = false;
    selected = selected === tower.uid ? null : tower.uid;
  } else deselect();
}

window.addEventListener('pointermove', (ev) => {
  if (!fingers.has(ev.pointerId)) return;
  const at = local(ev);
  fingers.set(ev.pointerId, at);
  if (pinch) {
    const a = fingers.get(pinch.ids[0]), b = fingers.get(pinch.ids[1]);
    if (a && b) look(pinched(pinch.from, pinch.a, pinch.b, a, b));
    return;
  }
  if (press?.id !== ev.pointerId) return;
  const dx = at.x - press.at.x, dy = at.y - press.at.y;
  if (Math.hypot(dx, dy) > (ev.pointerType === 'touch' ? 14 : 8)) press.panned = true;
  if (press.panned && view.k > 1) look({ k: view.k, x: press.from.x + dx, y: press.from.y + dy });
});

const lift = (ev: PointerEvent, cancelled: boolean) => {
  if (!fingers.delete(ev.pointerId)) return;
  if (pinch?.ids.includes(ev.pointerId)) pinch = null;
  if (press?.id !== ev.pointerId) return;
  const p = press;
  press = null;
  if (!cancelled && !(p.panned && view.k > 1)) tap(ev);
};
window.addEventListener('pointerup', (ev) => lift(ev, false));
window.addEventListener('pointercancel', (ev) => lift(ev, true));

window.addEventListener('pointermove', (ev) => {
  if (!drag || ev.pointerId !== drag.pointer) return;
  if (Math.hypot(ev.clientX - drag.sx, ev.clientY - drag.sy) > (ev.pointerType === 'touch' ? 14 : 8)) drag.moved = true;
  // A press on the build list shows nothing until it has really moved.
  if (drag.moved) deselect();
  // Only a tower dragged out of the list is lifted above the finger. A press on the field keeps its cell until it really slides.
  if (drag.moved) drag.cell = cellAt(ev, drag.fromList);
});

window.addEventListener('pointerup', (ev) => {
  if (!drag || ev.pointerId !== drag.pointer) return;
  const d = drag;
  drag = null;
  if (d.fromList && !d.moved) return arm(d.id);
  // a finger rolls a little as it lifts off, so a tap builds where it first touched
  const cell = d.moved ? cellAt(ev, d.fromList) : d.fromList ? cellAt(ev, false) : d.cell;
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

/** Screen height of a 64 px sprite in cells: the stone base fills one cell, the figure rises above it. */
const ART_CELLS = 1.7;

function drawArt(img: HTMLImageElement, x: number, y: number, cell: number) {
  const k = (cell * ART_CELLS) / 64, w = img.naturalWidth * k, h = img.naturalHeight * k;
  ctx.imageSmoothingEnabled = false;
  ctx.drawImage(img, (x + 0.5) * cell - w / 2, (y + 1) * cell - h, w, h);
}

// ---- A triple, a pure tower or the Periodic Tower arriving: a short show on the field itself ----
const EVOLVE_MS = 1200;
let seenBig: { game: E.Game; had: Set<string> } | null = null; // what this board already held
let evolve: { uid: number; id: string; at: number } | null = null;
function watchEvolve(g: E.Game, now: number) {
  const first = seenBig?.game !== g; // a new or rebuilt board is taken as already seen
  if (first) { seenBig = { game: g, had: new Set() }; evolve = null; }
  for (const t of g.towers) {
    const key = `${t.uid}:${familyOf(t.id)}`;
    if (t.ghost || !isBig(t.id) || seenBig!.had.has(key)) continue;
    seenBig!.had.add(key);
    if (first) continue;
    evolve = { uid: t.uid, id: t.id, at: now };
    if (selected === t.uid) deselect(); // the sheet would hide the show
  }
}
/** The field dims, light fans out behind the tower, and its name stands under it. Nothing is paused. */
function drawEvolve(g: E.Game, cell: number, width: number, now: number) {
  const t = evolve && g === seenBig?.game ? g.towers.find((x) => x.uid === evolve!.uid) : undefined;
  const u = evolve ? (now - evolve.at) / EVOLVE_MS : 1;
  if (!t || u >= 1) return;
  const fade = Math.min(1, u * 6, (1 - u) * 4), grow = 1 + 2.4 * Math.min(1, u * 4);
  ctx.save();
  ctx.globalAlpha = 0.4 * fade;
  ctx.fillStyle = '#0a0806';
  ctx.fillRect(0, -SKY_CELLS * cell, width, (E.ROWS + SKY_CELLS + 8) * cell);
  // kept whole at the edges of the board
  const cx = Math.min(width - cell * 3, Math.max(cell * 3, (t.x + 0.5) * cell)), foot = Math.max(cell * 4, (t.y + 1) * cell);
  ctx.translate(cx, foot - cell * 2);
  ctx.globalAlpha = 0.45 * fade;
  ctx.fillStyle = '#ffd35a';
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2 + u * 0.8, r = cell * (3 + 2 * u);
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.arc(0, 0, r, a, a + 0.14);
    ctx.fill();
  }
  ctx.restore();
  ctx.save();
  ctx.globalAlpha = fade;
  const img = sprite(evolve!.id);
  if (img) {
    const k = (cell * ART_CELLS * grow) / 64, w = img.naturalWidth * k, h = img.naturalHeight * k;
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(img, cx - w / 2, foot - h + cell * 0.4, w, h);
  }
  const name = towerName(evolve!.id).replace(/ I$/, '');
  ctx.font = `700 ${Math.max(14, cell * 0.8)}px system-ui`;
  const wide = ctx.measureText(name).width + cell, high = Math.max(24, cell * 1.4), y = foot + cell * 0.6;
  ctx.fillStyle = '#221b14';
  ctx.fillRect(cx - wide / 2, y, wide, high);
  ctx.strokeStyle = '#ffd35a';
  ctx.lineWidth = 2;
  ctx.strokeRect(cx - wide / 2, y, wide, high);
  ctx.fillStyle = '#f3e8d2';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(name, cx, y + high / 2);
  ctx.restore();
}

/** The five-colour festival flag of level 4. */
function drawFlag(x: number, y: number, cell: number) {
  const px = (x + 0.9) * cell, py = (y - 0.35) * cell, u = cell * 0.09;
  ctx.fillStyle = '#6b4a2c';
  ctx.fillRect(px, py, u * 0.7, cell * 1.05);
  ['#e0453a', '#f2d15c', '#57b86b', '#4aa8ee', '#f3e8d2'].forEach((c, i) => { ctx.fillStyle = c; ctx.fillRect(px + u * 0.7, py + i * u, u * (5 - i * 0.5), u); });
}

function drawTower(t: E.Tower, cell: number) {
  const now = performance.now();
  if (t.firedAt !== undefined && t.aim) {
    // what the burst should show: hits stacked on one creep, or how badly the target is hurt
    const mark = TOWERS[t.id].skill?.t === 'missing' ? game!.creeps.find((c) => c.uid === t.aimUid) : undefined;
    const skill = TOWERS[t.id].skill;
    const power = skill?.t === 'missing' ? (mark ? 1 - mark.hp / mark.maxHp : 1)
      : skill?.t === 'far' ? Math.hypot(t.aim.x - t.x - 0.5, t.aim.y - t.y - 0.5) * E.UNITS_PER_CELL / 700
      : skill?.t === 'charge' ? Math.floor(t.count / skill.every)
      : skill?.t === 'quake' || skill?.t === 'bounty' ? t.count
      : t.stacks;
    seeAttack(t.uid, t.id, t.firedAt, t.x, t.y, t.aim, now, t.aimUid, power);
  }
  const def = TOWERS[t.id], cx = (t.x + 0.5) * cell, cy = (t.y + 0.5) * cell;
  const img = sprite(t.id);
  ctx.globalAlpha = t.ghost ? 0.85 : 1;
  if (img && t.ghost) {
    // smaller, purple, on its own ring; a second ring flashes as it appears
    const age = (game!.ticks - t.ghost.born) * RULES.tick, fy = (t.y + 0.88) * cell;
    const ring = (r: number, alpha: number) => {
      ctx.strokeStyle = `rgba(196,140,255,${alpha})`; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.ellipse(cx, fy, r, r * 0.45, 0, 0, Math.PI * 2); ctx.stroke();
    };
    ring(cell * 0.5, 0.9);
    if (age < 0.6) ring(cell * (0.5 + age), 1 - age / 0.6);
    ctx.save();
    ctx.translate(cx, fy); ctx.scale(CLONE_SIZE, CLONE_SIZE); ctx.translate(-cx, -fy);
    drawPosed(ctx, cloneArt(img), t.uid, t.x, t.y, cell, ART_CELLS, now);
    ctx.restore();
  } else if (img) {
    if (def.tier === 4) drawMotes(ctx, t.id, t.x, t.y, cell, now, false);
    drawAura(ctx, t.uid, t.id, t.x, t.y, cell, ART_CELLS, now);
    drawPosed(ctx, img, t.uid, t.x, t.y - upgradeHop(t.uid, t.id, now), cell, ART_CELLS, now);
    if (def.tier === 4) { drawFlag(t.x, t.y, cell); drawMotes(ctx, t.id, t.x, t.y, cell, now, true); }
    drawUpgrade(ctx, t.uid, t.x, t.y, cell, now);
    // level marks, once there is more than one level
    if (def.tier > 1) {
      ctx.fillStyle = '#ffd35a';
      for (let i = 0; i < def.tier; i++) ctx.fillRect(cx - (def.tier * 0.16 - 0.06) * cell / 2 + i * cell * 0.16, (t.y + 0.92) * cell, cell * 0.1, cell * 0.1);
    }
  } else {
    const colors = def.elements.length ? def.elements.map((e) => ELEMENT_INFO[e].color) : [GREY];
    colors.forEach((color, i) => disc(cx, cy, cell * 0.48, color, (i / colors.length - 0.25) * Math.PI * 2, ((i + 1) / colors.length - 0.25) * Math.PI * 2));
    ctx.fillStyle = '#11151c';
    ctx.font = `700 ${cell * 0.55}px system-ui`;
    ctx.fillText(def[lang][0], cx, cy - cell * 0.03);
    for (let i = 0; i < def.tier; i++) ctx.fillRect(cx - cell * 0.28 + i * cell * 0.13, cy + cell * 0.24, cell * 0.09, cell * 0.09);
  }
  ctx.globalAlpha = 1;
  if (((t.damage?.until ?? 0) > game!.ticks || (t.speed?.until ?? 0) > game!.ticks) && E.active(game!)) { ctx.strokeStyle = '#fff8'; ctx.lineWidth = 1; ctx.strokeRect(t.x * cell + 1, t.y * cell + 1, cell - 2, cell - 2); }
}

const TRAIT_MARK: Record<Trait, string> = { revive: '+', shield: '', fast: '»', heal: '♥', decoy: '?' };

// Held sideways (tablet, desktop): the map on the left, a side column for the tray and sheets.
const wideScreen = matchMedia('(orientation: landscape) and (min-width: 900px) and (min-height: 600px)');
// a watched board keeps the wide layout even when its owner is out
const isWide = () => wideScreen.matches && (MP.spectating() || (!!game && game.phase !== 'won' && game.phase !== 'lost'));

/** Places the columns of the wide layout and returns the width of the map. */
function columns(room: number) {
  const gap = 8, side = game!.config.race && !MP.spectating() ? (app.clientWidth >= 1180 ? 250 : 180) : 0;
  const byHeight = Math.floor((room * E.COLS) / (E.ROWS + SKY_CELLS));
  const panel = Math.min(390, Math.max(320, app.clientWidth - side - byHeight - 3 * gap));
  const w = Math.min(byHeight, app.clientWidth - side - panel - 3 * gap);
  const x = Math.max(0, Math.floor((app.clientWidth - (side ? side + gap : 0) - w - gap - panel) / 2));
  const mapX = x + (side ? side + gap : 0);
  const set = (name: string, px: number) => app.style.setProperty(name, `${px}px`);
  set('--side-x', x); set('--side-w', side); set('--map-x', mapX); set('--map-w', w); set('--panel-x', mapX + w + gap); set('--panel-w', panel);
  set('--head-h', (ui.top.querySelector('.side-head')?.getBoundingClientRect().bottom ?? 0) + 6);
  set('--foot-h', (ui.dock.querySelector<HTMLElement>('.foot')?.offsetHeight ?? 0) + 12);
  return { w, mapX };
}

function draw() {
  // The board takes the whole screen below the chips; the controls float over its lower edge.
  // pixel art gains nothing above 2x, and a 3x screen would cost 2.25 times the fill
  const ratio = Math.min(window.devicePixelRatio || 1, 2);
  const aside = isWide();
  const top = game && !aside ? ui.top.querySelector('.strip')?.getBoundingClientRect().bottom ?? 0 : 0;
  const room = app.clientHeight - top - (aside ? 8 : 4);
  const cols = aside ? columns(room) : null;
  const w = cols ? cols.w : Math.floor(Math.min(app.clientWidth, (room * E.COLS) / (E.ROWS + SKY_CELLS)));
  const cell = w / E.COLS;
  // on a tall phone the scenery carries on below the map, down to the bottom of the screen
  const boardH = cell * (E.ROWS + SKY_CELLS), fullH = game ? Math.max(boardH, room) : boardH;
  if (canvas.width !== Math.round(w * ratio) || canvas.height !== Math.round(fullH * ratio)) {
    canvas.width = Math.round(w * ratio);
    canvas.height = Math.round(fullH * ratio);
    canvas.style.width = `${w}px`;
    canvas.style.height = `${fullH}px`;
  }
  // If a sheet would hide the chosen tower, the board slides up.
  const chosenTower = game?.towers.find((t) => t.uid === selected);
  const sheet = ui.sheet.firstElementChild;
  const hidden = chosenTower && sheet && !moving && !aside && !MP.spectating() && view.k === 1 ? top + (chosenTower.y + 4 + SKY_CELLS) * cell - sheet.getBoundingClientRect().top : 0;
  // With the build tray open (or on a short screen) it also slides up so the buttons never cover the bottom lane.
  const dock = !aside && (!sheet || sheet.classList.contains('tray')) ? ui.dock.firstElementChild : null;
  const edge = app.getBoundingClientRect().left + (app.clientWidth - w) / 2;
  const box = dock ? ui.dock.getBoundingClientRect() : null;
  // a watched board slides up the same way, clear of the player list: only painted sky leaves the screen
  const list = MP.spectating() && !aside ? sheet?.getBoundingClientRect().top : undefined;
  const covered = list !== undefined ? 4 + boardH + app.getBoundingClientRect().top - list
    : game && box && box.left < edge + w && box.right > edge ? top + 4 + boardH - box.top : 0;
  const left = `${cols ? cols.mapX : (app.clientWidth - w) / 2}px`, high = `${top + 4 - Math.max(0, hidden, covered)}px`;
  for (const el of [waterLayer.el, landLayer.el, canvas]) Object.assign(el.style, { left, top: high });
  clampView(w, fullH);
  const size = `${canvas.width}x${canvas.height}:${w}:${view.k}:${view.x}:${view.y}`;
  const zoomed = (c: CanvasRenderingContext2D) => c.setTransform(ratio * view.k, 0, 0, ratio * view.k, ratio * view.x, ratio * view.y);
  /** Repaints a still layer only when its key changes. */
  const repaint = (on: typeof waterLayer, key: string, paint: (c: CanvasRenderingContext2D) => void) => {
    if (on.key === key) return;
    on.key = key;
    if (on.el.width !== canvas.width || on.el.height !== canvas.height) Object.assign(on.el, { width: canvas.width, height: canvas.height });
    Object.assign(on.el.style, { width: `${w}px`, height: `${fullH}px` });
    on.ctx.setTransform(1, 0, 0, 1, 0, 0);
    on.ctx.clearRect(0, 0, canvas.width, canvas.height);
    zoomed(on.ctx);
    paint(on.ctx);
  };
  const frame = waterFrame(performance.now());
  repaint(waterLayer, `${size}:${frame}`, (c) => {
    c.fillStyle = '#17120e';
    c.fillRect(0, 0, w, fullH);
    drawWater(c, w, cell, frame);
  });
  // the land, banks and scenery are one painted layer with holes for the water
  repaint(landLayer, `${size}:${landReady()}:${below.complete}`, (c) => {
    drawLand(c, w, cell);
    if (fullH <= boardH) return;
    c.fillStyle = '#524632'; // painted scenery for screens taller than the map
    c.fillRect(0, boardH, w, fullH - boardH);
    if (below.complete) c.drawImage(below, 0, boardH, w, (w * below.naturalHeight) / below.naturalWidth);
  });
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  zoomed(ctx);
  ctx.translate(0, SKY_CELLS * cell); // from here on, (0, 0) is the first map cell
  if (armed || drag || moving) {
    ctx.strokeStyle = '#fff3';
    ctx.lineWidth = 1;
    for (let y = 0; y < E.ROWS; y++)
      for (let x = 0; x < E.COLS; x++) if (E.canBuildOn(x, y)) ctx.strokeRect(x * cell + 0.5, y * cell + 0.5, cell - 1, cell - 1);
  }
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.font = `600 ${cell * 0.7}px system-ui`;
  ctx.fillStyle = '#e8edf4';
  const start = E.pointAt(0), end = E.pointAt(E.PATH_LENGTH);
  ctx.lineWidth = 3;
  ctx.strokeStyle = '#17120e';
  for (const [label, q] of [[T('VÀO', 'IN'), start], [T('RA', 'OUT'), end]] as const) {
    ctx.strokeText(label, q.x * cell, (q.y + 0.4) * cell);
    ctx.fillText(label, q.x * cell, (q.y + 0.4) * cell);
  }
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
  // back rows first, so a tall figure overlaps the row behind it
  for (const t of [...game.towers].sort((a, b) => a.y - b.y)) drawTower(t, cell);
  for (const t of game.towers) {
    const skill = TOWERS[t.id].skill;
    if (skill?.t === 'charge') drawPips(ctx, t.count % skill.every, skill.every, t, cell, false);
    if (skill?.t === 'reload') drawPips(ctx, t.ammo, skill.shots, t, cell, true);
    if (skill?.t === 'orbs' && game.phase !== 'prep') drawOrbs(ctx, t, E.rangeOf(t.id), skill.time, cell, performance.now());
  }
  // after every tower, so a tall neighbour cannot hide the sword
  for (const t of game.towers) {
    const from = t.damage && t.damage.until > game.ticks && game.towers.find((o) => o.uid === t.damage!.by);
    if (from) drawBuff(ctx, t.uid, t.damage!.until, TOWERS[from.id].tier - 1, from, t, cell, ART_CELLS, performance.now());
    const by = t.speed && t.speed.until > game.ticks && game.towers.find((o) => o.uid === t.speed!.by);
    if (by && by.id.startsWith('bachxa')) drawRipple(ctx, t.uid, t.speed!.until, TOWERS[by.id].tier - 1, t, cell, ART_CELLS, performance.now());
    const skill = TOWERS[t.id].skill;
    if (skill?.t === 'lives') drawHeart(ctx, t.uid, Math.floor(t.count / skill.every), t, cell, ART_CELLS, performance.now());
  }
  const views = game.creeps.map((c) => {
    const armor = E.armorOf(game!, c.wave);
    const p = E.pointAt(c.dist);
    return { uid: c.uid, key: c.boss ? (c.boss === 'W' ? 'B' : 'B' + c.boss) : armor === 'C' ? 'X' : armor, x: p.x, y: p.y, dist: c.dist, hp: c.hp, maxHp: c.maxHp, right: E.pointAt(c.dist + 0.05).x > p.x + 0.001, alpha: c.decoy ? 0.45 : 1 };
  });
  drawCreeps(ctx, views, cell, E.PATH_LENGTH, performance.now());
  for (const c of game.creeps) {
    const p = E.pointAt(c.dist), shielded = c.immune > game.ticks;
    if (shielded) {
      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(p.x * cell, p.y * cell, cell * (c.boss ? 1.3 : 0.7), 0, Math.PI * 2);
      ctx.stroke();
    }
    const trait = E.waveOf(game, c.wave).trait;
    if (!c.boss && trait && TRAIT_MARK[trait]) {
      ctx.font = `700 ${cell * 0.5}px system-ui`;
      ctx.lineWidth = 3;
      ctx.strokeStyle = '#11151c';
      ctx.strokeText(TRAIT_MARK[trait], p.x * cell, (p.y - 0.85) * cell);
      ctx.fillStyle = '#fff';
      ctx.fillText(TRAIT_MARK[trait], p.x * cell, (p.y - 0.85) * cell);
    }
  }
  drawShots(ctx, cell, ART_CELLS, performance.now(), (uid) => {
    const c = game!.creeps.find((v) => v.uid === uid);
    return c && E.pointAt(c.dist);
  });
  for (const f of game.fx) {
    if (f.kind === 'line') continue; // the drawn attack already shows the line
    ctx.strokeStyle = colorOf(f.attack);
    if (f.kind === 'ring') {
      ctx.globalAlpha = 0.07;
      disc(f.x1 * cell, f.y1 * cell, f.r * cell, colorOf(f.attack));
      ctx.globalAlpha = 1;
      continue;
    }
    ctx.lineWidth = 2;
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
    const art = ok ? sprite(drag.id) : undefined;
    if (art) drawArt(art, x, y, cell);
    else {
      ctx.fillStyle = '#11151c';
      ctx.font = `700 ${cell * 0.55}px system-ui`;
      ctx.fillText(ok ? TOWERS[drag.id][lang][0] : '✕', (x + 0.5) * cell, (y + 0.5) * cell);
    }
  }
  drawEvolve(game, cell, w, performance.now());
}

let last = performance.now();
let bank = 0;
// What changed since the last frame decides which sounds to play.
let heard: { game: E.Game; lives: number; towers: Map<number, string>; boss: number } | null = null;
function listen(g: E.Game | null) {
  ambience(!!g && (g.phase === 'prep' || g.phase === 'wave' || g.phase === 'pick'),
    g?.creeps.some((c) => c.boss) ? 'boss' : g?.creeps.length || g?.phase === 'wave' ? 'fight' : 'calm');
  if (!g) { heard = null; return; }
  const towers = new Map(g.towers.filter((t) => !t.ghost).map((t) => [t.uid, t.id]));
  const boss = g.creeps.find((c) => c.boss)?.uid ?? 0;
  if (heard?.game === g) {
    if (g.lives < heard.lives) play('leak');
    for (const [uid, id] of towers) {
      const old = heard.towers.get(uid);
      if (old === undefined) play('build'); else if (old !== id) play('upgrade');
    }
    if (boss && boss !== heard.boss) play('boss');
  }
  heard = { game: g, lives: g.lives, towers, boss };
}
const soundButtons = () => btn('sound:on', T('Bật tiếng', 'Sound on'), { on: soundOn() }) + btn('sound:off', T('Tắt tiếng', 'Sound off'), { on: !soundOn() });
addEventListener('pointerdown', unlock);
addEventListener('keydown', unlock);
addEventListener('click', unlock);

let onScreen: E.Game | null = null;

// Interest arriving, or its rate going up: the gold box lights up and the news drops out of it. It lives
// outside the HUD, which is rebuilt on every coin and would restart the animation.
let paidSeen: { game: E.Game; total: number; invest: number } | null = null;
function payday(g: E.Game | null) {
  const seen = g && paidSeen?.game === g ? paidSeen : null;
  let got = seen ? g!.interestPaid - seen.total : 0, raised = seen ? g!.invest - seen.invest : 0;
  paidSeen = g && { game: g, total: g.interestPaid, invest: g.invest };
  const cell = ui.top.querySelector('.money');
  if (!cell) { app.querySelector('.payday')?.remove(); return; }
  if (got <= 0 && raised <= 0) return;
  // the two can land a frame apart: what is still on screen is said again with the new one
  const old = app.querySelector<HTMLElement>('.payday');
  got += Number(old?.dataset.got ?? 0);
  raised += Number(old?.dataset.raised ?? 0);
  old?.remove();
  const at = cell.getBoundingClientRect(), base = app.getBoundingClientRect();
  const percent = (invest: number) => Math.round((RULES.interestBase + RULES.interestStep * invest) * 100);
  const lines = [
    got > 0 ? `${mk('gold')}+${got}` : '',
    raised > 0 ? `<span>${T('Lãi', 'Interest')} ${percent(g!.invest - raised)}% → ${percent(g!.invest)}%</span>` : '',
  ].filter(Boolean).join('<br>');
  const fx = Object.assign(document.createElement('div'), { className: 'payday', innerHTML: `<b>${lines}</b>` });
  Object.assign(fx.dataset, { got: String(got), raised: String(raised) });
  Object.assign(fx.style, { left: `${at.left - base.left}px`, top: `${at.top - base.top}px`, width: `${at.width}px`, height: `${at.height}px` });
  app.append(fx);
  setTimeout(() => fx.remove(), 1800);
}
function frame(now: number) {
  // a hidden tab does not fast-forward a solo game, but a race goes on without its player
  const seconds = Math.min((now - last) / 1000, 0.25);
  bank += Math.min((now - last) / 1000, game?.config.race ? 120 : 0.25);
  last = now;
  while (bank >= RULES.tick) {
    if (game && (!paused || game.config.race)) for (let i = 0; i < (game.config.race ? 1 : speed); i++) E.step(game);
    bank -= RULES.tick;
  }
  MP.tick(game, now);
  if (game) watchEvolve(game, performance.now());
  document.documentElement.lang = lang;
  if (game && game.phase !== 'prep' && game.phase !== 'wave') { drag = null; armed = null; help = false; info = null; deselect(); }
  if (game && (game.phase === 'prep' || game.phase === 'wave')) notices(game, now);
  canvas.style.touchAction = 'none'; // two fingers zoom the board, not the page
  const screen = screenHtml();
  const watched = MP.board(seconds);
  if (watched !== onScreen) { resetAnim(); resetView(); onScreen = watched; }
  if (watched) {
    // one's own board keeps running underneath; only the picture changes
    const own = game;
    game = watched;
    const wide = wideScreen.matches;
    app.classList.toggle('wide', wide);
    show(ui.top, watchTopHtml(watched, wide));
    show(ui.sheet, MP.watchHtml(T, wide));
    show(ui.dock, '');
    show(ui.screen, screen);
    listen(null);
    payday(null);
    draw();
    game = own;
    requestAnimationFrame(frame);
    return;
  }
  const inMatch = game && game.phase !== 'won' && game.phase !== 'lost';
  show(ui.top, inMatch ? topHtml(game!) : '');
  // The list is not rebuilt under a finger that is dragging from it.
  if (!drag) show(ui.sheet, inMatch ? sheetHtml(game!) : '');
  const open = ui.sheet.firstElementChild;
  app.classList.toggle('wide', isWide());
  ui.dock.className = leftHand ? 'left' : '';
  show(ui.dock, inMatch && game!.phase !== 'pick' && (isWide() || !open || open.classList.contains('note') || open.classList.contains('tray') || open.classList.contains('bar')) ? dockHtml(game!) : '');
  ui.dock.style.bottom = open && !isWide() ? `${ui.sheet.offsetHeight + 8}px` : '';
  show(ui.screen, screen);
  // typed text survives a redraw of the screen
  for (const el of ui.screen.querySelectorAll<HTMLInputElement>('input[data-field]')) {
    const v = el.dataset.field === 'name' ? MP.race.name : MP.race.code;
    if (el !== document.activeElement && el.value !== v) el.value = v;
  }
  listen(game);
  payday(inMatch ? game : null);
  draw();
  requestAnimationFrame(frame);
}

const shown = new Map<HTMLElement, string>();
/** Replaces a region only when it changed, so buttons are not rebuilt under a tap. */
function show(el: HTMLElement, html: string) {
  if (shown.get(el) !== html) { el.innerHTML = html; shown.set(el, html); }
}

// Keep the game in progress when a new version of the page is published.
type Saved = { game: E.Game | null; setup: Setup };
const hot = (window as unknown as { claude?: { hot?: { snapshot(f: () => Saved): void; data?: Saved } } }).claude?.hot;
hot?.snapshot(() => ({ game, setup }));
if (hot?.data?.game?.config) { game = hot.data.game; Object.assign(setup, hot.data.setup); }
requestAnimationFrame(frame);

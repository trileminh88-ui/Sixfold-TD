import { play } from './sound.ts';
// Tower animation: the sprite breathes and recoils, a shot flies, and an impact strip plays on the target.
// Everything here is cosmetic and runs on wall-clock time, so 4× speed stays readable.
import META from './flight/meta.json';
import { TOWERS } from './towers.ts';
import { UNITS_PER_CELL } from './map.ts';

const FX_FILES = import.meta.glob<string>('./fx/*.{png,webp}', { eager: true, query: '?inline', import: 'default' });
const strips = new Map<string, HTMLImageElement>();
function strip(key: string) {
  const url = FX_FILES[`./fx/${key}.png`] ?? FX_FILES[`./fx/${key}.webp`];
  if (!url) return undefined;
  let img = strips.get(key);
  if (!img) { img = new Image(); img.src = url; strips.set(key, img); }
  return img.complete ? img : undefined;
}
for (const path of Object.keys(FX_FILES)) strip(path.slice(5, path.lastIndexOf('.')));

// approved attacks in the air: [width, height, frames, mouth x, y, target x, y] in art pixels
const AIR = META as Record<string, number[]>;
const AIR_FILES = import.meta.glob<string>('./flight/*.webp', { eager: true, query: '?inline', import: 'default' });
const AURA_FILES = import.meta.glob<string>('./aura/*.webp', { eager: true, query: '?inline', import: 'default' });
const pictures = new Map<string, HTMLImageElement>();
function picture(files: Record<string, string>, path: string) {
  const url = files[path];
  if (!url) return undefined;
  let img = pictures.get(path);
  if (!img) { img = new Image(); img.src = url; pictures.set(path, img); }
  return img.complete ? img : undefined;
}
for (const path of Object.keys(AIR_FILES)) picture(AIR_FILES, path);
for (const path of Object.keys(AURA_FILES)) picture(AURA_FILES, path);

/** Plays the drawn attack from the tower to its target. Beams reach across; solid things fly at their own size. */
function travel(ctx: CanvasRenderingContext2D, s: Shot, key: string, u: number, cell: number, p: number, longest = p * 3) {
  const img = picture(AIR_FILES, `./flight/${key}.webp`);
  if (!img) return;
  const [w, h, n, mx, my, tx, ty, mode, ...mid] = AIR[key];
  const ax = (s.x - s.fromX) * cell, ay = (s.y - s.fromY) * cell;
  const f = Math.min(n - 1, Math.floor(u * n)), right = ax > 0;
  // drawn flying leftwards: mirrored, never upside down, when the target is to the right
  const turn = Math.atan2(ay, ax) - Math.atan2(ty - my, (tx - mx) * (right ? -1 : 1));
  ctx.save();
  ctx.imageSmoothingEnabled = false;
  if (mode === 0) {
    ctx.translate(s.fromX * cell, s.fromY * cell);
    ctx.rotate(turn);
    const reach = Math.max(p * 0.6, Math.min(longest, Math.hypot(ax, ay) / Math.hypot(tx - mx, ty - my)));
    ctx.scale(right ? -reach : reach, p);
    ctx.drawImage(img, f * w, 0, w, h, -mx, -my, w, h);
  } else {
    const at = (f + 0.5) / n;
    ctx.translate(s.fromX * cell + ax * at, s.fromY * cell + ay * at);
    if (mode === 2) ctx.rotate(turn);
    ctx.scale(right ? -p : p, p);
    ctx.drawImage(img, f * w, 0, w, h, -mid[f * 2], -mid[f * 2 + 1], w, h);
  }
  ctx.restore();
}

const AURA = 750; // ms the pure tower's emblem stands behind it
export function drawAura(ctx: CanvasRenderingContext2D, uid: number, id: string, x: number, y: number, cell: number, size: number, now: number) {
  const img = picture(AURA_FILES, `./aura/${id}.webp`), u = (now - (last.get(uid)?.at ?? -1e9)) / AURA;
  if (!img || u >= 1) return;
  const p = (cell * size) / 64, n = img.naturalWidth / SIZE;
  ctx.imageSmoothingEnabled = false;
  ctx.drawImage(img, Math.floor(u * n) * SIZE, 0, SIZE, SIZE, (x + 0.5) * cell - 48 * p, (y + 0.15) * cell - 48 * p, SIZE * p, SIZE * p);
}

const FLIGHT = 230, FRAME = 65, SIZE = 96; // ms, ms, px of one impact frame (its centre is the target)
const PAL: Record<string, [string, string, string]> = {
  L: ['#c8820c', '#ffcc34', '#fff8c8'], D: ['#1c0c38', '#8454d0', '#e0c8ff'], W: ['#0c3a6a', '#48c0f0', '#e8fcff'],
  F: ['#9a1a10', '#f05a18', '#ffec80'], N: ['#14401c', '#5cbc3c', '#c8f070'], E: ['#3a1c0a', '#b8823c', '#fff0c0'], X: ['#3a3f4a', '#b9c0cc', '#ffffff'],
};

interface Shot { id: string; fromX: number; fromY: number; x: number; y: number; at: number; target?: number; power: number; plain: boolean; line?: { kind: 'helix' | 'boomerang'; hitX: number; hitY: number } }
const last = new Map<number, { tick: number; at: number; id: string; ux: number; uy: number }>(); // per tower: last attack seen
let shots: Shot[] = [];
// towers whose big burst belongs to one moment only: a quake, a full charge, a bounty paid
const RARE = /^(giong|longquan|thachsung)/;
const procs = new Map<number, number>();

export function resetAnim() { last.clear(); shots = []; procs.clear(); seen.clear(); dying = []; grown.clear(); buffs.clear();
  ripples.clear();
  hearts.clear(); }

/** Note a new attack. Positions are in cells. */
export function seeAttack(uid: number, id: string, tick: number, x: number, y: number, aim: { x: number; y: number }, now: number, target?: number, power = 0) {
  const seen = last.get(uid);
  if (seen && seen.tick === tick) return;
  // a fast tower would stutter if every attack restarted the pose
  const restart = !seen || now - seen.at > 240;
  const far = Math.hypot(aim.x - x - 0.5, aim.y - y - 0.5) || 1;
  last.set(uid, { tick, at: restart ? now : seen.at, id, ux: (aim.x - x - 0.5) / far, uy: (aim.y - y - 0.5) / far });
  if (restart) { const el = TOWERS[id].attack; play(el !== 'C' ? el : id.startsWith('cannon') ? 'cannon' : 'arrow'); }
  const rare = RARE.test(id), proc = rare && power > (procs.get(uid) ?? 0);
  if (rare) procs.set(uid, power);
  if (!(restart || proc) || shots.length >= 120) return;
  const shot: Shot = { id, fromX: x + 0.5, fromY: y - 0.1, x: aim.x, y: aim.y, at: now, target, power, plain: rare && !proc };
  // these two strike a whole line: the drawing goes to the end of the reach, not just to the creep
  const skill = TOWERS[id].skill;
  if (skill?.t === 'helix' || skill?.t === 'boomerang') {
    const reach = (skill.t === 'helix' ? TOWERS[id].range : skill.reach) / UNITS_PER_CELL / far;
    shot.line = { kind: skill.t, hitX: aim.x, hitY: aim.y };
    shot.x = x + 0.5 + (aim.x - x - 0.5) * reach;
    shot.y = y + 0.5 + (aim.y - y - 0.5) * reach;
    shot.target = undefined;
  }
  shots.push(shot);
}

// sprites drawn looking to one side turn to face their target; the rest look straight ahead
const FACES_LEFT = /^(E[235]|F[1235]|W[123]|bachxa[23]|chimlac\d|bachtri[23]|kylan[23]|ngutinh[23]|giong\d|phuonglua[23]|vanganh2|caolo\d)$/;
const FACES_RIGHT = /^arrow/;
const CHARGE = 90, RELEASE = 170, SETTLE = 300; // ms after an attack starts

function flash(ctx: CanvasRenderingContext2D, x: number, y: number, r: number, color: string) {
  ctx.fillStyle = color;
  ctx.beginPath();
  for (let i = 0; i < 12; i++) {
    const a = (i * Math.PI) / 6, q = i % 2 ? r * 0.42 : r;
    ctx.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q);
  }
  ctx.fill();
  bit(ctx, x, y, r * 0.38, '#fffff0');
}

/** Draws the sprite in three horizontal parts: the base stays, the body bobs and flaps. An attack
 *  squashes the body, throws it back from the target, flashes at the front and leaves a puff of dust. */
export function drawPosed(ctx: CanvasRenderingContext2D, img: HTMLImageElement, uid: number, x: number, y: number, cell: number, size: number, now: number) {
  const k = (cell * size) / 64, w = img.naturalWidth, h = img.naturalHeight;
  const cx = (x + 0.5) * cell, left = cx - (w * k) / 2, top = (y + 1) * cell - h * k;
  const cut = Math.round(h * 0.77), side = Math.round(w * 0.28), foot = top + cut * k;
  const shot = last.get(uid), age = now - (shot?.at ?? -1e9);
  const phase = (now / 80 + uid * 3) % 8;
  const dy = phase >= 2 && phase < 6 ? -1 : 0, flap = [0, 0, 1, 0, 0, 0, -1, 0][Math.floor(phase)];
  const id = shot?.id ?? '', ux = shot?.ux ?? 0, uy = shot?.uy ?? 0;
  const mirror = (ux > 0 && FACES_LEFT.test(id)) || (ux < 0 && FACES_RIGHT.test(id)) ? -1 : 1;
  const color = id.startsWith('cannon') ? '#ffa028' : id.startsWith('arrow') ? '#fff0c8' : id ? PAL[TOWERS[id].attack === 'C' ? 'X' : TOWERS[id].attack][1] : '';
  let sx = 1, sy = 1, back = 0;
  if (age < CHARGE) { const t = age / CHARGE; sx = 1 + 0.18 * t; sy = 1 - 0.2 * t; back = 3 * t; }
  else if (age < RELEASE) { sx = 0.88; sy = 1.18; back = 9; }
  else if (age < SETTLE) { const t = 1 - (age - RELEASE) / (SETTLE - RELEASE); back = 9 * t; sy = 1 + 0.06 * t; }
  ctx.imageSmoothingEnabled = false;

  if (age < CHARGE) { // a ring closing in: this one is about to fire
    ctx.strokeStyle = color;
    ctx.lineWidth = Math.max(1, 3 * k);
    const r = (30 - 12 * (age / CHARGE)) * k;
    ctx.beginPath();
    ctx.ellipse(cx, foot - 2 * k, r, r * 0.45, 0, 0, Math.PI * 2);
    ctx.stroke();
  }
  ctx.drawImage(img, 0, cut, w, h - cut, left, foot, w * k, (h - cut) * k);

  const ox = -ux * back * k, oy = (dy - uy * back) * k;
  // a lifted body would leave a gap above the base: the row under the cut fills it
  if (oy < 0) ctx.drawImage(img, 0, cut - 1, w, 1, left, foot + oy, w * k, -oy + 0.4);
  ctx.save();
  ctx.translate(cx + ox, foot + oy);
  ctx.scale(mirror * sx, sy);
  const part = (from: number, wide: number, move: number) =>
    ctx.drawImage(img, from, 0, wide, cut, (from - w / 2) * k, (move - cut) * k, wide * k + 0.4, cut * k + 0.4);
  part(0, side, flap);
  part(side, w - 2 * side, 0);
  part(w - side, side, flap);
  ctx.restore();

  if (age >= CHARGE && age < RELEASE) flash(ctx, cx + ux * 22 * k, foot - 22 * k + uy * 14 * k, (17 - (8 * (age - CHARGE)) / (RELEASE - CHARGE)) * k, color);
  if (age >= 130 && age < 420) {
    const t = (age - 130) / 290;
    for (let i = 0; i < 4; i++) bit(ctx, cx - ux * (20 + t * 22) * k + (i - 1.5) * 9 * k, foot - (uy * 10 + (i % 2) * 5 + t * 10) * k, (5 - t * 3) * k, `rgba(225,220,205,${0.85 * (1 - t)})`);
  }
}

const bit = (ctx: CanvasRenderingContext2D, x: number, y: number, r: number, color: string) => {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.arc(x, y, r, 0, Math.PI * 2);
  ctx.fill();
};

// ---- the cannon and the basic owl are drawn in code, bright enough to read on a phone ----
const HIT = 6; // impact frames, FRAME ms each

/** One projectile at `u` (0 to 1) of its flight; `p` is one art pixel on screen. */
function cannonBall(ctx: CanvasRenderingContext2D, at: (v: number) => { x: number; y: number }, u: number, p: number) {
  const up = (v: number) => { const q = at(v); return { x: q.x, y: q.y - Math.sin(v * Math.PI) * 14 * p }; };
  for (let i = 6; i > 0; i--) if (u - i * 0.06 > 0) { const q = up(u - i * 0.06); bit(ctx, q.x, q.y, (9 - i) * p, `rgba(235,232,222,${0.9 - i * 0.11})`); }
  const h = up(u);
  bit(ctx, h.x, h.y, 10 * p, '#ff9a1e');
  bit(ctx, h.x, h.y, 8 * p, '#1e1a24');
  bit(ctx, h.x, h.y, 6 * p, '#4a4450');
  bit(ctx, h.x - 2 * p, h.y - 2 * p, 2 * p, '#ffe6a0');
}

function owlOrb(ctx: CanvasRenderingContext2D, at: (v: number) => { x: number; y: number }, u: number, p: number) {
  for (let i = 6; i > 0; i--) if (u - i * 0.07 > 0) { const q = at(u - i * 0.07); bit(ctx, q.x, q.y, (10 - i) * p, `rgba(190,120,255,${0.82 - i * 0.11})`); }
  const h = at(u);
  bit(ctx, h.x, h.y, 11 * p, '#2a0c58');
  bit(ctx, h.x, h.y, 9 * p, '#b070ff');
  bit(ctx, h.x, h.y, 5 * p, '#f4e8ff');
  for (const side of [-1, 1]) bit(ctx, h.x + side * 3.2 * p, h.y - p, 1.6 * p, '#ffd23c'); // the owl's eyes
}

function cannonHit(ctx: CanvasRenderingContext2D, x: number, y: number, i: number, p: number) {
  if (i < 3) {
    bit(ctx, x, y, (13 + i * 5) * p, `rgba(255,122,30,${0.94 - i * 0.16})`);
    bit(ctx, x, y, (9 + i * 3) * p, `rgba(255,200,60,${1 - i * 0.16})`);
    if (i < 2) bit(ctx, x, y, (7 - i * 3) * p, '#fffbe0');
  } else for (let n = 0; n < 7; n++) {
    const a = n * 0.9, r = (10 + i * 3) * p;
    bit(ctx, x + Math.cos(a) * r * 0.8, y + Math.sin(a) * r * 0.6 - (i - 2) * 3 * p, (9 - i) * p * 1.2, `rgba(90,84,92,${0.9 - i * 0.12})`);
  }
  for (let n = 0; n < 8; n++) {
    const a = (n * Math.PI) / 4 + 0.3, r = (10 + i * 7) * p, fall = (i / (HIT - 1)) ** 2 * 14 * p;
    ctx.fillStyle = n % 2 ? '#4a2c14' : '#ffb030';
    ctx.fillRect(x + Math.cos(a) * r - 2.5 * p, y + Math.sin(a) * r * 0.8 + fall - 2.5 * p, 5 * p, 5 * p);
  }
}

function owlHit(ctx: CanvasRenderingContext2D, x: number, y: number, i: number, p: number) {
  if (i < 2) { bit(ctx, x, y, (12 + i * 8) * p, `rgba(210,160,255,${0.9 - i * 0.35})`); bit(ctx, x, y, (6 + i * 2) * p, '#fff'); }
  ctx.strokeStyle = '#f0dcff';
  ctx.lineWidth = Math.max(1, (6 - i) * p);
  for (const arm of [0, Math.PI]) {
    ctx.beginPath();
    ctx.ellipse(x, y, (10 + i * 5) * p, (10 + i * 5) * p * 0.8, 0, arm + i * 0.9, arm + i * 0.9 + 2.1);
    ctx.stroke();
  }
  for (let n = 0; n < 6; n++) { // feathers drifting off
    const a = (n * Math.PI) / 3 + i * 0.35, r = (8 + i * 6) * p;
    const fx = x + Math.cos(a) * r, fy = y + Math.sin(a) * r * 0.7 + i * i * 0.6 * p;
    ctx.fillStyle = n % 2 ? '#c894ff' : '#5a2ca0';
    ctx.beginPath();
    ctx.moveTo(fx, fy - 5 * p); ctx.lineTo(fx + 2.5 * p, fy); ctx.lineTo(fx, fy + 5 * p); ctx.lineTo(fx - 2.5 * p, fy);
    ctx.fill();
  }
}

const ICE_FLIGHT = 340, LEAF_FLIGHT = 620; // ms

/** Mộc Tinh's leaf ring: spins out to the end of its reach and comes back. */
function leafRing(ctx: CanvasRenderingContext2D, s: Shot, key: string, u: number, cell: number, p: number) {
  const img = picture(AIR_FILES, `./flight/${key}.webp`);
  if (!img) return;
  const [w, h, , , , , , , ...mid] = AIR[key];
  const f = 4; // the clean three-leaf frame
  ctx.imageSmoothingEnabled = false;
  for (const back of [0.09, 0.045, 0]) { // two fading copies behind it
    const v = u - back;
    if (v < 0) continue;
    const out = Math.sin(v * Math.PI), side = Math.sin(v * Math.PI * 2) * 0.35;
    const ax = s.x - s.fromX, ay = s.y - s.fromY, d = Math.hypot(ax, ay) || 1;
    ctx.save();
    ctx.globalAlpha = back ? 0.35 : 1;
    ctx.translate((s.fromX + ax * out - (ay / d) * side) * cell, (s.fromY + ay * out + (ax / d) * side) * cell);
    ctx.rotate(v * Math.PI * 10);
    ctx.scale(p * 1.8, p * 1.8);
    ctx.drawImage(img, f * w, 0, w, h, -mid[f * 2], -mid[f * 2 + 1], w, h);
    ctx.restore();
  }
}

/** Towers with no drawn projectile: an arrow, a rolling rock, or an orb in their colour. */
function flight(ctx: CanvasRenderingContext2D, s: Shot, u: number, cell: number, p: number) {
  const attack = TOWERS[s.id].attack, pal = PAL[attack === 'C' ? 'X' : attack];
  const at = (v: number) => ({ x: (s.fromX + (s.x - s.fromX) * v) * cell, y: (s.fromY + (s.y - s.fromY) * v) * cell });
  const head = at(u);
  if (s.id.startsWith('arrow')) {
    const tail = at(Math.max(0, u - 0.22));
    ctx.strokeStyle = '#f0e0b8';
    ctx.lineWidth = 1.6 * p;
    ctx.beginPath();
    ctx.moveTo(tail.x, tail.y);
    ctx.lineTo(head.x, head.y);
    ctx.stroke();
    bit(ctx, head.x, head.y, 2 * p, '#c9d2dc');
    bit(ctx, tail.x, tail.y, 1.8 * p, '#e0453a');
    return;
  }
  if (s.id.startsWith('cannon')) return cannonBall(ctx, at, u, p);
  if (s.id === 'D1') return owlOrb(ctx, at, u, p);
  for (let i = 3; i >= 1; i--) if (u - i * 0.09 > 0) { const q = at(u - i * 0.09); bit(ctx, q.x, q.y, (4 - i * 0.7) * p, pal[1]); }
  bit(ctx, head.x, head.y, 4.2 * p, pal[1]);
  bit(ctx, head.x, head.y, 2.1 * p, pal[2]);
}

/** Shots in flight, then their impact from the approved strips; towers without one get a plain burst. */
export function drawShots(ctx: CanvasRenderingContext2D, cell: number, size: number, now: number, where: (uid: number) => { x: number; y: number } | undefined) {
  const p = (cell * size) / 64;
  shots = shots.filter((s) => {
    const age = now - s.at - 90; // the wind-up comes first
    if (age < 0) return true;
    const key = s.id.replace(/4$/, '3');
    // the shot and its burst stay on the creep while it lives, also at 2x and 4x
    const q = s.target === undefined ? undefined : where(s.target);
    if (q) { s.x = q.x; s.y = q.y; }
    if (s.line?.kind === 'boomerang') {
      if (age >= LEAF_FLIGHT) return false;
      leafRing(ctx, s, key, age / LEAF_FLIGHT, cell, p);
      const j = Math.floor((age - 90) / FRAME), burst = strip(key); // it cuts the creep on the way out
      if (burst && j >= 0 && j < burst.naturalWidth / SIZE) ctx.drawImage(burst, j * SIZE, 0, SIZE, SIZE, s.line.hitX * cell - 48 * p, s.line.hitY * cell - 68 * p, SIZE * p, SIZE * p);
      return true;
    }
    const flying = s.line ? ICE_FLIGHT : FLIGHT;
    if (age < flying) {
      if (s.line) { travel(ctx, s, key, age / flying, cell, p * 1.5, Infinity); return true; }
      if (AIR[key] && key !== 'D1') travel(ctx, s, key, age / FLIGHT, cell, p);
      else if (s.id !== 'L5') flight(ctx, s, age / FLIGHT, cell, p); // the pure elephant strikes from the sky
      return true;
    }
    const i = Math.floor((age - flying) / FRAME);
    if (s.id.startsWith('cannon') || s.id === 'D1') {
      if (i >= HIT) return false;
      (s.id === 'D1' ? owlHit : cannonHit)(ctx, s.x * cell, s.y * cell, i, p);
      return true;
    }
    const img = s.plain ? undefined : strip(key);
    if (img) {
      // the bat swarm has three moods in one strip: pick the one that fits the creep's health
      const mood = s.id.startsWith('doi') ? [[0, 4], [4, 3], [7, 4]][s.power < 0.4 ? 0 : s.power < 0.7 ? 1 : 2] : [0, img.naturalWidth / SIZE];
      // the coconut rolls further, and swells more, the further off its target is
      const roll = s.id.startsWith('sodua') ? (s.power < 0.6 ? [0, 6] : s.power < 1.1 ? [0, 1, 2, 6] : null) : null;
      if (i >= (roll ? roll.length : mood[1])) return false;
      const frame = roll ? roll[i] : mood[0] + i;
      ctx.imageSmoothingEnabled = false;
      // approved effects arrive from the right; turn them round when the tower stands on the left
      const flip = s.fromX < s.x && !/^(thachsung|sodua)|^[LDWFNE]5$/.test(s.id);
      ctx.save();
      ctx.translate(s.x * cell, s.y * cell);
      if (flip) ctx.scale(-1, 1);
      const tier = Math.min(2, Number(s.id.slice(-1)) - 1);
      if (s.id.startsWith('coctia')) poison(ctx, p, Math.min(2, s.power), tier, age);
      if (s.id.startsWith('kylan')) { // every blow on the same creep makes the stone glow bigger
        const n = Math.min(4, s.power);
        glow(ctx, p, n, tier);
        const big = 1 + n * 0.2;
        ctx.translate(0, -10 * p);
        ctx.scale(big, big);
        ctx.translate(0, 10 * p);
      }
      // approved as drawn but hard to make out on a phone
      if (/^(L1|N1|thienloi|langlieu|kylan)/.test(s.id)) {
        ctx.translate(0, -8 * p);
        ctx.scale(1.4, 1.4);
        ctx.translate(0, 8 * p);
      }
      ctx.drawImage(img, frame * SIZE, 0, SIZE, SIZE, -48 * p, -68 * p, SIZE * p, SIZE * p);
      ctx.restore();
      return true;
    }
    if (i >= 3) return false;
    const attack = TOWERS[s.id].attack;
    ctx.strokeStyle = PAL[attack === 'C' ? 'X' : attack][1];
    ctx.lineWidth = Math.max(1, (3 - i) * p);
    ctx.beginPath();
    ctx.arc(s.x * cell, s.y * cell, (5 + i * 5) * p, 0, Math.PI * 2);
    ctx.stroke();
    return true;
  });
}

// ---- creeps: strips of 96 px frames (8 moving, 1 hit, 10 dying), drawn from the approved aquatic set ----
const CREEP_FILES = import.meta.glob<string>('./creeps/*.png', { eager: true, query: '?inline', import: 'default' });
const creepImgs: Record<string, HTMLImageElement> = {};
for (const [path, url] of Object.entries(CREEP_FILES)) {
  const img = new Image();
  img.src = url;
  creepImgs[path.slice(9, -4)] = img;
}

interface Seen { key: string; x: number; y: number; dist: number; hp: number; hitAt: number; flip: boolean; frame: number; alpha: number }
const seen = new Map<number, Seen>();
let dying: (Seen & { at: number })[] = [];
const DIE_FRAME = 80;

function creepFrame(ctx: CanvasRenderingContext2D, key: string, frame: number, x: number, y: number, k: number, flip: boolean) {
  const img = creepImgs[key];
  if (!img?.complete) return false;
  const foot = key.startsWith('B') ? 88 : 86;
  ctx.save();
  ctx.imageSmoothingEnabled = false;
  ctx.translate(x, y);
  if (flip) ctx.scale(-1, 1);
  ctx.drawImage(img, frame * 96, 0, 96, 96, -48 * k, -foot * k, 96 * k, 96 * k);
  ctx.restore();
  return true;
}

export interface CreepView { uid: number; key: string; x: number; y: number; dist: number; hp: number; maxHp: number; right: boolean; alpha: number }

/** Draws the living creeps and the ones that just died. Positions are in cells. */
export function drawCreeps(ctx: CanvasRenderingContext2D, list: CreepView[], cell: number, pathEnd: number, now: number) {
  const k = cell / 33;
  const alive = new Set<number>();
  for (const c of [...list].sort((a, b) => a.y - b.y)) {
    alive.add(c.uid);
    const old = seen.get(c.uid);
    let hitAt = old?.hitAt ?? -1e9;
    if (old && c.hp < old.hp && now - hitAt > 420) hitAt = now;
    const hit = now - hitAt < 90;
    const frame = hit ? 8 : Math.floor(now / 100 + c.uid * 3) % 8;
    // each creep splashes about once a second, each at its own moment
    if (Math.floor((now + c.uid * 370) / 1200) !== Math.floor((now - 16 + c.uid * 370) / 1200)) play('swim');
    seen.set(c.uid, { key: c.key, x: c.x, y: c.y, dist: c.dist, hp: c.hp, hitAt, flip: c.right, frame, alpha: c.alpha });
    const x = c.x * cell, y = (c.y + 0.4) * cell;
    // health is the ring under the feet
    const rx = cell * (c.key.startsWith('B') ? 1.1 : 0.55), ry = rx * 0.4, part = Math.max(0, Math.min(1, c.hp / c.maxHp));
    ctx.lineWidth = Math.max(2, cell * 0.14);
    ctx.strokeStyle = '#0a1016aa';
    ctx.beginPath();
    ctx.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.strokeStyle = part > 0.5 ? '#7ddc8a' : part > 0.25 ? '#ffd24a' : '#ff6a52';
    ctx.beginPath();
    ctx.ellipse(x, y, rx, ry, 0, Math.PI / 2, Math.PI / 2 + Math.PI * 2 * part);
    ctx.stroke();
    ctx.globalAlpha = c.alpha;
    creepFrame(ctx, c.key, frame, x, y, k, c.right);
    ctx.globalAlpha = 1;
  }
  for (const [uid, s] of seen) {
    if (alive.has(uid)) continue;
    seen.delete(uid);
    if (s.dist < pathEnd - 0.5 && dying.length < 60) { dying.push({ ...s, at: now }); play('die'); } // it did not walk out
  }
  dying = dying.filter((s) => {
    const i = Math.floor((now - s.at) / DIE_FRAME);
    if (i >= 10) return false;
    ctx.globalAlpha = s.alpha;
    creepFrame(ctx, s.key, 9 + i, s.x * cell, (s.y + 0.4) * cell, k, s.flip);
    ctx.globalAlpha = 1;
    return true;
  });
}

// ---- level 4 motes, and the light that marks an upgrade ----
const grown = new Map<number, { id: string; at: number }>();
const UPGRADE = 700;

/** Notes a change of tower and returns how far it hops, in cells. */
export function upgradeHop(uid: number, id: string, now: number) {
  const old = grown.get(uid);
  if (!old) { grown.set(uid, { id, at: -1e9 }); return 0; }
  if (old.id !== id) grown.set(uid, { id, at: now });
  const u = (now - grown.get(uid)!.at) / UPGRADE;
  return u < 0.5 ? Math.sin(u * 2 * Math.PI) * 0.3 : 0;
}

export function drawUpgrade(ctx: CanvasRenderingContext2D, uid: number, x: number, y: number, cell: number, now: number) {
  const u = (now - (grown.get(uid)?.at ?? -1e9)) / UPGRADE;
  if (u >= 1) return;
  const cx = (x + 0.5) * cell, foot = (y + 0.9) * cell, w = cell * 1.1 * Math.sin(Math.min(1, u * 1.4) * Math.PI);
  ctx.globalAlpha = 0.45;
  ctx.fillStyle = '#ffd35a';
  ctx.fillRect(cx - w / 2, foot - cell * 3, w, cell * 3);
  ctx.globalAlpha = 0.8;
  ctx.fillStyle = '#fff8c8';
  ctx.fillRect(cx - w / 5, foot - cell * 3, w / 2.5, cell * 3);
  ctx.globalAlpha = 1;
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2, r = cell * (0.4 + u * 1.2), q = cell * 0.18 * (1 - u);
    const px = cx + Math.cos(a) * r, py = foot - cell * 0.6 + Math.sin(a) * r * 0.6;
    ctx.fillStyle = i % 2 ? '#ffd35a' : '#fff';
    ctx.fillRect(px - q, py - q / 3, q * 2, q * 0.66);
    ctx.fillRect(px - q / 3, py - q, q * 0.66, q * 2);
  }
}

/** Bits of the tower's element rising round a level 4 tower; half behind it, half in front. */
export function drawMotes(ctx: CanvasRenderingContext2D, id: string, x: number, y: number, cell: number, now: number, front: boolean) {
  const pal = PAL[id[0]] ?? PAL.X;
  for (let k = front ? 0 : 1; k < 8; k += 2) {
    const ph = (now / 1900 + k / 8) % 1;
    if (ph > 0.9) continue;
    const side = k % 4 < 2 ? -1 : 1;
    const px = (x + 0.5 + side * (0.45 + ((k * 7) % 5) * 0.07) + Math.sin(ph * 6.28 + k) * 0.08) * cell;
    const py = (y + 0.85 - ph * 1.4) * cell, r = cell * (ph < 0.55 ? 0.11 : 0.07);
    bit(ctx, px, py, r, pal[1]);
    bit(ctx, px, py, r * 0.45, pal[2]);
  }
}

// ---- Trâu Vàng's buff, as approved: the wooden bell rings across to the friend, and a golden sword rises there ----
const buffs = new Map<number, { until: number; at: number }>(); // per buffed tower: the buff last seen
const RING = 400, SWORD = 900; // ms

export function drawBuff(ctx: CanvasRenderingContext2D, uid: number, until: number, level: number,
  from: { x: number; y: number }, to: { x: number; y: number }, cell: number, size: number, now: number) {
  let seen = buffs.get(uid);
  if (seen?.until !== until) buffs.set(uid, (seen = { until, at: now }));
  const age = now - seen.at;
  if (age >= RING + SWORD) return;
  const p = (cell * size) / 40, gold = '#ffd02c', edge = '#6a3a06', light = '#fff6b0';
  const cx = (to.x + 0.5) * cell, foot = (to.y + 0.9) * cell;
  if (age < RING) { // three arcs of sound travelling from the bell to the friend
    const ax = (from.x + 0.5) * cell, ay = (from.y + 0.2) * cell, ty = (to.y + 0.2) * cell;
    const turn = Math.atan2(ty - ay, cx - ax);
    for (let j = 0; j < 3; j++) {
      const u = age / RING * 1.5 - j * 0.25;
      if (u < 0 || u > 1) continue;
      ctx.strokeStyle = j === 1 ? light : gold;
      ctx.lineWidth = Math.max(1.5, 2 * p);
      ctx.beginPath();
      ctx.arc(ax + (cx - ax) * u, ay + (ty - ay) * u, (4 + u * 6) * p, turn - 0.9, turn + 0.9);
      ctx.stroke();
    }
    return;
  }
  const u = (age - RING) / SWORD, h = (11 + level * 2) * p;
  const x = cx, y = (to.y - 0.35) * cell - Math.min(1, u * 3) * 8 * p;
  ctx.globalAlpha = u > 0.75 ? (1 - u) * 4 : 1;
  ctx.strokeStyle = gold;
  ctx.lineWidth = Math.max(1.5, 2 * p);
  ctx.beginPath();
  ctx.ellipse(cx, foot, (18 + Math.sin(u * 18) * 2) * p, (18 + Math.sin(u * 18) * 2) * p * 0.45, 0, 0, Math.PI * 2);
  ctx.stroke();
  const shape = (points: number[][], fill: string) => {
    ctx.fillStyle = fill;
    ctx.strokeStyle = edge;
    ctx.lineWidth = Math.max(1, p);
    ctx.beginPath();
    for (const [dx, dy] of points) ctx.lineTo(x + dx * p, y + dy * p);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
  };
  const tip = h / p;
  shape([[0, -tip], [3, 4 - tip], [3, 3], [-3, 3], [-3, 4 - tip]], gold); // blade
  ctx.fillStyle = light;
  ctx.fillRect(x - p * 0.6, y - h + 3 * p, p * 1.2, h - 2 * p);
  shape([[-6, 3], [6, 3], [6, 6], [-6, 6]], '#d8960c'); // guard
  shape([[-1.5, 6], [1.5, 6], [1.5, 11], [-1.5, 11]], '#96541e'); // grip
  for (let i = 0; i < 3 + level; i++) { // sparks rising
    const v = (u * 1.6 + i / (3 + level)) % 1, sx = cx + (i / (2 + level) - 0.5) * 30 * p, sy = foot - v * 34 * p;
    ctx.fillStyle = i % 2 ? light : gold;
    ctx.fillRect(sx - 2.5 * p, sy - 0.8 * p, 5 * p, 1.6 * p);
    ctx.fillRect(sx - 0.8 * p, sy - 2.5 * p, 1.6 * p, 5 * p);
  }
  ctx.globalAlpha = 1;
}

// Bach Xa: water rings spread on the friend, then drops swirl up with two speed arrows
const ripples = new Map<number, { until: number; at: number }>();
const SPREAD = 450, SWIRL = 850; // ms

export function drawRipple(ctx: CanvasRenderingContext2D, uid: number, until: number, level: number,
  to: { x: number; y: number }, cell: number, size: number, now: number) {
  let seen = ripples.get(uid);
  if (seen?.until !== until) ripples.set(uid, (seen = { until, at: now }));
  const age = now - seen.at;
  if (age >= SPREAD + SWIRL) return;
  const p = (cell * size) / 40, edge = '#123a78', blue = '#2e82d0', pale = '#74c4f4', light = '#eefaff';
  const cx = (to.x + 0.5) * cell, foot = (to.y + 0.9) * cell;
  ctx.lineWidth = Math.max(1.5, 2 * p);
  for (let j = 0; j < 3; j++) {
    const u = age / SPREAD - j * 0.25;
    if (u <= 0 || u >= 1) continue;
    ctx.globalAlpha = 1 - u * u;
    ctx.strokeStyle = j === 1 ? pale : blue;
    ctx.beginPath();
    ctx.ellipse(cx, foot, (5 + u * 18) * p, (5 + u * 18) * p * 0.45, 0, 0, Math.PI * 2);
    ctx.stroke();
  }
  const v = (age - SPREAD * 0.5) / SWIRL;
  if (v > 0) {
    ctx.globalAlpha = v > 0.75 ? Math.max(0, (1 - v) * 4) : 1;
    const drops = 4 + level;
    for (let i = 0; i < drops; i++) {
      const u = (v * 1.2 + i / drops) % 1, turn = u * 9 + i * 2;
      const x = cx + Math.cos(turn) * (16 - u * 5) * p, y = foot - u * 30 * p + Math.sin(turn) * 3 * p;
      const r = (1.8 + level * 0.3) * p;
      ctx.fillStyle = i % 2 ? pale : blue;
      ctx.strokeStyle = edge;
      ctx.lineWidth = Math.max(1, p * 0.7);
      ctx.beginPath();
      ctx.moveTo(x, y - r * 2.2);
      ctx.arc(x, y, r, -0.2, Math.PI + 0.2);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }
    for (const side of [-1, 1]) {
      const x = cx + side * 15 * p, y = foot - (16 + v * 14 + (side > 0 ? 3 : 0)) * p;
      ctx.fillStyle = light;
      ctx.strokeStyle = blue;
      ctx.lineWidth = Math.max(1, p);
      ctx.beginPath();
      for (const [dx, dy] of [[-4, 3], [0, -3], [4, 3], [0, 0.5]]) ctx.lineTo(x + dx * p, y + dy * p);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }
  }
  ctx.globalAlpha = 1;
}

// Vang Anh: a heart rises from the bird only when its kills earn a life
const hearts = new Map<number, { earned: number; at: number }>();
const RISE = 1100; // ms
const HEART = ['.11.11.', '1231221', '1322221', '1222221', '.12221.', '..121..', '...1...'];
const PINK = ['', '#8a2450', '#ff9cc0', '#ffe4ee'];

export function drawHeart(ctx: CanvasRenderingContext2D, uid: number, earned: number,
  from: { x: number; y: number }, cell: number, size: number, now: number) {
  let seen = hearts.get(uid);
  if (!seen) hearts.set(uid, (seen = { earned, at: -RISE }));
  if (earned > seen.earned) seen.at = now;
  seen.earned = earned;
  const u = (now - seen.at) / RISE;
  if (u >= 1) return;
  const q = (cell * size) / 40 * (u < 0.15 ? 1 + u * 4 : 1.6);
  const x = (from.x + 0.5) * cell - 3.5 * q, y = from.y * cell - u * cell * 0.7;
  ctx.globalAlpha = u > 0.7 ? (1 - u) / 0.3 : 1;
  HEART.forEach((row, j) => [...row].forEach((c, i) => {
    if (c === '.') return;
    ctx.fillStyle = PINK[+c];
    ctx.fillRect(x + i * q, y + j * q, q + 0.5, q + 0.5);
  }));
  ctx.globalAlpha = 1;
}

function oval(ctx: CanvasRenderingContext2D, x: number, y: number, rx: number, ry: number) {
  ctx.beginPath();
  ctx.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2);
}

// Coc Tia: the poison cloud widens while the toad keeps licking the same creep
function poison(ctx: CanvasRenderingContext2D, p: number, n: number, tier: number, age: number) {
  const r = ([8, 13, 19][n] + tier * 2) * p, turn = age / 400;
  ctx.fillStyle = 'rgba(70,190,120,0.4)';
  for (let i = 0; i < 9; i++) {
    const a = (i * Math.PI * 2) / 9 + turn, size = r * 0.34 + Math.sin(turn * 6 + i) * p;
    oval(ctx, Math.cos(a) * r * 0.72, 3 * p + Math.sin(a) * r * 0.36, size, size);
    ctx.fill();
  }
  ctx.fillStyle = 'rgba(150,80,190,0.28)';
  oval(ctx, 0, 3 * p, r * 0.8, r * 0.42);
  ctx.fill();
  ctx.strokeStyle = 'rgba(92,220,150,0.7)';
  ctx.lineWidth = Math.max(1, p);
  oval(ctx, 0, 4 * p, r + p, (r + p) * 0.45);
  ctx.stroke();
}

function glow(ctx: CanvasRenderingContext2D, p: number, n: number, tier: number) {
  if (!n) return;
  const r = (8 + n * 4 + tier * 2) * p;
  const shine = ctx.createRadialGradient(0, -10 * p, 0, 0, -10 * p, r);
  shine.addColorStop(0, 'rgba(255,240,150,0.75)');
  shine.addColorStop(1, 'rgba(255,190,40,0)');
  ctx.fillStyle = shine;
  oval(ctx, 0, -10 * p, r, r);
  ctx.fill();
}

/** How far a charge or a clip has got: dots for the dragon's charge, leaves for the axe's clip. */
export function drawPips(ctx: CanvasRenderingContext2D, lit: number, of: number, t: { x: number; y: number }, cell: number, leaf: boolean) {
  const step = (cell * (leaf ? 1.9 : 2.2)) / of, r = step * 0.48, y = (t.y - 0.95) * cell;
  const from = (t.x + 0.5) * cell - (step * (of - 1)) / 2;
  ctx.fillStyle = 'rgba(12,20,14,0.75)';
  ctx.fillRect(from - step / 2 - 2, y - r - 1.5, step * of + 4, r * 2 + 3);
  ctx.lineWidth = 1;
  ctx.strokeStyle = '#0c1c10';
  for (let i = 0; i < of; i++) {
    const x = from + i * step;
    ctx.fillStyle = i < lit ? (leaf ? '#8ee05a' : '#c8fff0') : '#2a3a2c';
    ctx.beginPath();
    for (const [dx, dy] of leaf ? [[-1, 0], [0, -0.8], [1, 0], [0, 0.8]] : [[-0.8, -0.8], [0.8, -0.8], [0.8, 0.8], [-0.8, 0.8]]) ctx.lineTo(x + dx * r, y + dy * r);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
  }
}

/** Two balls of lightning going round the tower, as far out as they hit. */
export function drawOrbs(ctx: CanvasRenderingContext2D, t: { x: number; y: number }, radius: number, time: number, cell: number, now: number) {
  const turn = (now / 1000 / time) * Math.PI * 2;
  const p = cell / 14;
  for (let k = 0; k < 2; k++) {
    for (let tail = 5; tail >= 0; tail--) {
      const a = turn + k * Math.PI - tail * 0.09;
      const x = (t.x + 0.5 + Math.cos(a) * radius) * cell, y = (t.y + 0.5 + Math.sin(a) * radius) * cell;
      ctx.globalAlpha = 1 - tail * 0.16;
      ctx.fillStyle = tail ? '#5ab4f0' : '#e8fbff';
      ctx.beginPath();
      ctx.arc(x, y, (tail ? 2.6 - tail * 0.35 : 3.4) * p, 0, Math.PI * 2);
      ctx.fill();
      if (!tail) { ctx.strokeStyle = '#2e82d0'; ctx.lineWidth = Math.max(1, p); ctx.stroke(); }
    }
  }
  ctx.globalAlpha = 1;
}
